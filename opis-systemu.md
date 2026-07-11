# Opis systemu Math Solver

## 1. Architektura ogólna

System Math Solver to platforma do automatycznego rozwiązywania zadań maturalnych
z matematyki przy użyciu modeli językowych (LLM) z zachowaniem mechanizmu
nadzoru ludzkiego (human-in-the-loop). Rozwiązania są generowane przez lokalny
pipeline agentów AI, zatwierdzane przez operatora (nauczyciela), a następnie
udostępniane uczniom poprzez interfejs webowy.

Kluczową cechą architektury jest to, że serwer NIGDY nie uruchamia agentów ani
modeli językowych — służy wyłącznie do przechowywania i serwowania
wcześniej wygenerowanych treści. Wszystkie obliczenia z użyciem LLM wykonują się
lokalnie na maszynie operatora, w izolowanym środowisku Docker.

---

## 2. Znaczenie terminu "OpenCode" w projekcie

W projekcie termin "OpenCode" występuje w dwóch znaczeniach:

### 2.1 OpenCode jako narzędzie CLI

OpenCode (opencode-ai) to terminalowe narzędzie AI wspomagające programowanie,
podobne do Claude Code. Zostało zainstalowane lokalnie (npm install -g opencode-ai)
oraz w obrazie Docker. Narzędzie to komunikuje się z API OpenCode, które
proxy'uje zapytania do modelu DeepSeek. Domyślny model to
`opencode/deepseek-v4-flash-free` (wersja globalna) lub
`deepseek/deepseek-v4-flash` (wersja engine w Dockerze).

OpenCode CLI umożliwia definiowanie agentów — wyspecjalizowanych promptów
zapisanych jako pliki .md, które wykonują konkretne zadania (np. rozwiązywanie
zadania, formatowanie wyniku, generowanie kodu JSXGraph). Każdy agent ma
zdefiniowane wejście, wyjście oraz reguły walidacji.

### 2.2 Dwie instancje OpenCode

Zgodnie z dokumentacją AGENTS.md, projekt wykorzystuje dwie osobne instancje
OpenCode:

1. **Globalna** — dla rozwoju projektu (edycja kodu, refaktoring, code review).
   Działa na maszynie dewelopera. Model: opencode/deepseek-v4-flash-free.
   Zawiera agenta code-reviewer do przeglądu kodu FastAPI/Python i React/TypeScript.

2. **Engine** — dla pipeline'a matematycznego. Działa w kontenerze Docker.
   Model: deepseek/v4-flash. Zawiera 10 agentów realizujących rozwiązywanie
   zadań, formatowanie, wizualizację, walidację i zarządzanie bazą wiedzy.

Rozdzielenie to zapewnia izolację kontekstów — rozwój projektu nie zakłóca
działania pipeline'a i vice versa.

---

## 3. Wykorzystane modele językowe

### 3.1 DeepSeek (via OpenCode API)

Główny model używany przez pipeline agentów. Model DeepSeek v4 Flash jest
wywoływany pośrednio — narzędzie OpenCode CLI komunikuje się z API OpenCode,
które kieruje zapytania do odpowiedniego modelu. Nie ma bezpośredniego klucza
API do DeepSeek — cała komunikacja odbywa się przez warstwę abstrakcji OpenCode.

Modele używane:
- Wersja globalna: `opencode/deepseek-v4-flash-free` (darmowy, limitowany)
- Wersja engine (Docker): `deepseek/deepseek-v4-flash` (płatny, szybszy)

### 3.2 Google Gemini

Wykorzystywany wyłącznie do ekstrakcji treści zadań matematycznych z obrazków
(zdjęcia lub skany). Proces ten jest niezależny od głównego pipeline'a.

- Model: `gemini-3.1-flash-lite` (lekki, szybki)
- Klucz API: GEMINI_API_KEY (przechowywany w pliku .env)
- Biblioteka: google-genai (Python)
- Plik: engine/prepare_tasks/gemini_client.py

Systemowy prompt dla Gemini nakazuje dokładne przepisanie treści zadania bez
jego rozwiązywania, z zachowaniem formatu LaTeX dla wyrażeń matematycznych
oraz markerów #vis-start/#vis-end dla geometrii.

### 3.3 Brak innych modeli

W projekcie NIE są używane bezpośrednio modele takie jak Claude (Anthropic),
GPT-4 (OpenAI), Llama (Meta) ani żadne inne. Wszelkie zapytania do LLM
przechodzą przez OpenCode CLI, które używa wyłącznie modeli DeepSeek.
Wyjątkiem jest Google Gemini, używany tylko do ekstrakcji obrazów.

---

## 4. Agenci pipeline'a

### 4.1 Agenci głównego pipeline'a (5 kroków)

| Krok | Agent | Wejście | Wyjście | Opis |
|------|-------|---------|---------|------|
| 1 | Solver | input.md + wiki | solution.md | Rozwiązuje zadanie krok po kroku, jak nauczyciel |
| 2 | Formatter | input.md + solution.md | result.json | Dzieli na bloki według typu (text, formula, heading, geometry itd.) |
| 3 | Visualizer | result.json | result.json (zmodyfikowany) | Analizuje rozwiązanie, dodaje bloki geometrii tam gdzie pomagają |
| 4 | JSXGraph Builder | result.json | result.json + kod JS | Dla każdego bloku geometry generuje kod JSXGraph z konstrukcji |
| 5 | JSON Fixer | result.json | result.json (zwalidowany) | Sprawdza poprawność JSON, naprawia jeśli trzeba |

Dodatkowo w pipeline'ie występuje Wiki Checker (sprawdza rozwiązanie względem
reguł z bazy wiedzy) — obecnie zakomentowany w kodzie.

### 4.2 Agenci poprawkowi (Fix Flow — 3 kroki)

Po otrzymaniu feedbacku od operatora uruchamiany jest osobny pipeline:

| Krok | Agent | Opis |
|------|-------|------|
| 1 | Fixer | Czyta result_with_feedback_N.json, poprawia bloki narracyjne |
| 2 | Viz-Fixer | Poprawia description bloków geometrycznych z issue |
| 3 | JSON Fixer | Waliduje końcowy JSON |

Następnie Viz-Fixer przekazuje geometrię do JSXGraph Buildera, który regeneruje
kod JavaScript dla zmienionych bloków.

### 4.3 Wiki Organizer

Agent wsadowy (batch) uruchamiany poleceniem `python cli.py organize`:
- Czyta pliki feedbacku z `wiki/unprocessed_queue/`
- Analizuje powtarzające się błędy i wzorce
- Generuje reguły do `wiki/rules/`
- Aktualizuje `wiki/index.md`, `wiki/patterns.md`, `wiki/pitfalls.md`

### 4.4 Viz Builder

Narzędzie standalone do generowania wizualizacji JSXGraph z markerów
#vis-start/#vis-end. Używane poza głównym pipeline'em.

### 4.5 Podsumowanie agentów

Łącznie system posiada 10 zdefiniowanych agentów:

1. Solver (primary) — rozwiązuje zadania
2. Formatter — dzieli na bloki
3. Visualizer — dodaje geometrię
4. JSXGraph Builder — generuje kod JSXGraph
5. Wiki Checker — waliduje z regułami wiki
6. JSON Fixer — waliduje JSON
7. Fixer — poprawia narrację
8. Viz-Fixer — poprawia geometrię
9. Wiki Organizer — aktualizuje bazę wiedzy
10. Viz Builder — standalone narzędzie do wizualizacji

---

## 5. Baza wiedzy (Wiki)

Wiki to systemowa baza wiedzy zarządzana przez agentów. Znajduje się
w katalogu `engine/core/wiki/` i zawiera:

- `index.md` — spis treści, generowany automatycznie
- `patterns.md` — wzorce które działały (udane rozwiązania)
- `pitfalls.md` — błędy do unikania (nieudane podejścia)
- `concepts/` — strony tematyczne per koncept matematyczny
- `rules/` — reguły wyciągnięte przez Wiki Organizera z feedbacków
- `unprocessed_queue/` — feedback czekający na przetworzenie
- `processed/` — feedback po przetworzeniu

Mechanizm działania:
1. Operator wysyła feedback → trafia do unprocessed_queue/
2. Operator uruchamia `python cli.py organize`
3. Wiki Organizer analizuje feedbacki, wyciąga reguły
4. Reguły są dodawane do wiki/rules/
5. Wiki Checker używa tych reguł w kolejnych pipeline'ach

---

## 6. Format danych wynikowych

Głównym formatem danych jest plik `result.json` o strukturze:

```json
{
  "task": [
    {
      "slot_id": "t01",
      "type": "text",
      "content": "treść zadania"
    },
    {
      "slot_id": "g01",
      "type": "geometry",
      "content": "krótki opis",
      "description": "#vis-start\n...opis figury...\n#vis-end",
      "js": "function renderViz(boardId) { ... }"
    }
  ],
  "solution": [
    {
      "slot_id": "s01",
      "type": "heading",
      "content": "## Krok 1: ..."
    },
    {
      "slot_id": "s02",
      "type": "text",
      "content": "akapit"
    },
    {
      "slot_id": "s03",
      "type": "formula",
      "content": "$$E = mc^2$$"
    },
    {
      "slot_id": "s04",
      "type": "question",
      "content": "❓ Pytanie?",
      "answer": "Odpowiedź"
    },
    {
      "slot_id": "s05",
      "type": "warning",
      "content": "⚠️ Typowy błąd"
    }
  ]
}
```

Dostępne typy bloków:

| Typ | Zawartość | Dodatkowe pola |
|-----|-----------|----------------|
| text | Akapit tekstu | — |
| heading | Nagłówek (## ...) | — |
| formula | LaTeX ($...$ lub $$...$$) | — |
| question | Pytanie interaktywne | answer |
| warning | Ostrzeżenie | — |
| list | Lista Markdown | — |
| geometry | Opis rysunku | description, js (JSXGraph) |

---

## 7. Przepływ danych (pipeline krok po kroku)

### 7.1 Pipeline główny

```
input.md ──→ Solver ──→ solution.md
                            │
                    Formatter ──→ result.json { task: [...], solution: [...] }
                            │
                    Visualizer ──→ + geometry blocks w solution
                            │
                    JSXGraph Builder ──→ + kod JS do geometry blocks
                            │
                    JSON Fixer ──→ walidacja i naprawa JSON
                            │
                            ▼
                    final result.json
```

### 7.2 Fix Flow (po feedbacku operatora)

```
result.json + feedback ──→ result_with_feedback_N.json
                            │
                    Fixer ──→ poprawione bloki narracyjne
                            │
                    Viz-Fixer ──→ poprawiona geometria
                            │
                    JSXGraph Builder ──→ zregenerowany kod JS
                            │
                    JSON Fixer ──→ walidacja
```

### 7.3 Ekstrakcja obrazów

```
Zdjęcie/skan zadania
    │
    ▼
Google Gemini (gemini-3.1-flash-lite)
    │
    ▼
Treść zadania w Markdown (z LaTeX + #vis markers)
    │
    ▼
Zapis jako Task w SQLite
    │
    ▼
Operator klika "Uruchom" → pipeline główny
```

---

## 8. Aplikacja webowa (Admin)

### 8.1 Backend (FastAPI)

- Framework: FastAPI (Python)
- Baza danych: SQLite via SQLAlchemy (asynchronicznie)
- Endpointy REST + WebSocket dla logów pipeline'a
- Proxy do subprocess (uruchamianie cli.py)
- Integracja z Gemini API dla ekstrakcji obrazów

Kluczowe endpointy REST:

| Metoda | Endpoint | Opis |
|--------|----------|------|
| POST | /api/tasks | Utwórz zadanie |
| GET | /api/tasks | Lista zadań (filtrowanie po status) |
| GET | /api/tasks/:id | Szczegóły zadania + bloki |
| POST | /api/tasks/:id/queue | Kolejkuj → uruchom pipeline |
| WS | /ws/tasks/:id | Live log z pipeline'a |
| POST | /api/tasks/:id/feedback | Dodaj feedback |
| PATCH | /api/tasks/:id/block/:index | Edytuj blok inline |
| POST | /api/tasks/:id/fix | Uruchom fix pipeline |
| POST | /api/tasks/:id/publish | Opublikuj rozwiązanie |
| POST | /api/prepare/upload | Upload obrazu → Gemini → Task |

### 8.2 Frontend (React)

- Framework: React 18 + TypeScript
- Build tool: Vite
- Data fetching: TanStack Query (React Query)
- Matematyka: KaTeX (react-katex) + remark-math + rehype-katex
- Geometria: JSXGraph (interaktywna, WebGL)
- Styling: Tailwind CSS

Strony:
- `/` — Kanban board (kolumny: pending, running, fixing, reviewing, published, failed)
- `/tasks/:id` — Szczegóły zadania z blokami rozwiązania, inline editing, feedback, WebSocket logs
- `/prepare` — Upload zdjęć i ekstrakcja treści przez Gemini

### 8.3 Baza danych (SQLite)

Tabela `tasks`:

| Kolumna | Typ | Opis |
|---------|-----|------|
| id | String (UUID) | Klucz główny |
| name | String? | Nazwa zadania |
| content | Text | Treść zadania |
| status | String | pending/queued/running/reviewing/published/failed |
| result_id | String? | Katalog w tasks/processing/ |
| feedback | JSON? | Tablica {krok, tresc} |
| insert_blocks | JSON? | Tablica {id, insert_after, description} |
| error_log | Text? | Log błędów |
| created_at | DateTime | Auto-generowany |
| updated_at | DateTime | Auto-aktualizowany |

---

## 9. Docker

System używa Docker do izolacji pipeline'a LLM:

- Obraz: `math-engine` (python:3.11-slim + Node.js 22.x + opencode-ai npm + sympy pip)
- Entrypoint: `opencode`
- Montowane woluminy: `tasks/`, `wiki/`, `.opencode/`
- Każde uruchomienie pipeline'a tworzy nowy kontener (`docker run --rm`)
- Polecenia CLI: `queue`, `process`, `fix`, `organize`, `review`, `list`

Obraz Docker zawiera:
- Python 3.11 (dla skryptów pomocniczych i SymPy)
- Node.js 22.x (dla opencode-ai)
- opencode-ai (npm global) — narzędzie CLI do uruchamiania agentów
- sympy (pip) — biblioteka do weryfikacji matematycznej

---

## 10. Weryfikacja rozwiązań

System wspiera weryfikację rozwiązań na kilka sposobów:

1. **SymPy** — deterministyczna weryfikacja matematyczna (obecnie nieaktywna,
   kod w engine/core/tools/verifier.py). Działa przez podstawienie, weryfikację
   numeryczną i porównanie algebraicne.

2. **Wiki Checker** — walidacja rozwiązania względem reguł zgromadzonych w bazie
   wiedzy. Agent LLM sprawdza czy rozwiązanie nie popełnia znanych błędów.

3. **Human-in-the-loop** — operator recenzuje każde rozwiązanie przed publikacją.
   Może dodać feedback, edytować bloki inline, uruchomić fix pipeline.

4. **Fix pipeline** — automatyczna poprawa na podstawie feedbacku operatora,
   z regeneracją kodu JSXGraph.

---

## 11. Podsumowanie architektury

System składa się z trzech głównych warstw:

1. **Silnik rozwiązywania** (engine/core/) — pipeline agentów OpenCode w Dockerze
2. **Panel administracyjny** (engine/app/) — FastAPI + React do zarządzania zadaniami
3. **System studencki** (app/ — planowany) — publiczny interfejs dla uczniów

Model danych przepływa od treści zadania (input.md), przez rozwiązanie (solution.md),
sformatowane bloki (result.json), aż po opublikowane rozwiązanie z interaktywną
geometrią JSXGraph.

Wykorzystane modele językowe:
- **DeepSeek v4 Flash** — główny model dla agentów pipeline'a (przez OpenCode API)
- **Google Gemini 3.1 Flash Lite** — ekstrakcja treści z obrazów

Wykorzystane technologie pomocnicze:
- **SymPy** — weryfikacja matematyczna (nieaktywna)
- **JSXGraph** — interaktywna geometria WebGL (aktywna)
- **KaTeX** — renderowanie LaTeX (aktywne)
