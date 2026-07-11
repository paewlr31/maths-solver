# ENGINE.md — Silnik rozwiązywania zadań

> **Cel:** Zdefiniować architekturę core'u — lokalnego pipeline'a agentów który rozwiązuje zadania matematyczne.
> Silnik jest uruchamiany przez osobne OpenCode (nie globalne) i widzi tylko `engine/core/`.

---

## 1. Filozofia

Silnik to **zbiór agentów OpenCode + skryptów Python** działających w Dockerze, orkiestrowanych przez `cli.py`.

**Kluczowe założenia:**
- Każdy agent działa w osobnym kontenerze Docker (`_docker_run_agent`) — izolacja, brak konfliktu kontekstu
- Pipeline jest liniowy — 5 kroków, bez pętli i bez martwych agentów
- Wynik to `result.json` z strukturą `{ task: [...], solution: [...] }`
- Geometria: **JSXGraph** (interaktywny, WebGL), generowany przez Builder z konstrukcji geometrycznych
- **Two opencode instances**: globalne (rozwój projektu) i engine (runner pipeline'a w Dockerze)

---

## 2. Architektura

```
engine/core/
├── cli.py                         # Orkiestrator — queue / process / fix / review / list / organize
├── Dockerfile                     # Obraz z Python + Node + opencode-ai
├── tasks/
│   ├── queue/{tid}.md             # Kolejka zadań (task text)
│   ├── results/{tid}/             # Wyniki per zadanie
│   │   ├── input.md               # Treść zadania (z #vis markerami jeśli geometria)
│   │   ├── solution.md            # Rozwiązanie (pisane przez Solver)
│   │   └── output/
│   │       ├── result.json        # { task: [...], solution: [...] }
│   │       └── blocks_with_feedback_N.json  # Feedback do fix flow
│   └── processed/                 # Queue przeniesione po sukcesie
├── wiki/
│   ├── index.md                   # Spis treści reguł
│   ├── patterns.md                # Wzorce
│   ├── pitfalls.md                # Błędy
│   ├── concepts/                  # Strony tematyczne
│   ├── reference/                 # JSXGraph API docs (część skill-a)
│   ├── examples/                  # JSXGraph przykłady (część skill-a)
│   ├── rules/                     # Reguły wiki-organizera
│   ├── unprocessed_queue/         # Feedback czekający na organizera
│   └── processed/                 # Feedback po organizacji
├── viz/                           # jsxgraph-viz skill (referencje + przykłady)
├── .opencode/
│   ├── opencode.jsonc             # 10 agentów + konfiguracja
│   └── agents/                    # 10 agentów (.md)
└── tools/
    └── verifier.py                # SymPy (deprecated — nieużywany)
```

---

## 3. Pipeline (5 kroków)

```
Solver ──→ solution.md
             │
Formatter ──→ result.json  { task: [...], solution: [...] }
             │             (input.md → task, solution.md → solution,
                           #vis-start/#vis-end z input → geometry block w task)
Visualizer ──→ result.json
             │             (analizuje solution, dodaje geometry blocks gdzie pomagają)
JSXGraph Builder ──→ result.json
                    │   (generuje js dla wszystkich geometry bloków w task + solution)
Wiki Checker ──→ result.json
                │   (sprawdza solution względem reguł z wiki)
Finalize
    │
    ▼
queue → processed/
```

| Krok | Agent | Wejście | Wyjście | Opis |
|------|-------|---------|---------|------|
| 1 | **Solver** | input.md | solution.md | Rozwiązuje zadanie krok po kroku (jak nauczyciel) |
| 2 | **Formatter** | input.md + solution.md | output/result.json | Dzieli na bloki według typu. Tworzy geometry block z `#vis-start` z input |
| 3 | **Visualizer** | result.json | result.json (zmodyfikowany) | Analizuje solution, dodaje geometry blocks tam gdzie wizualizacja pomaga |
| 4 | **JSXGraph Builder** | result.json | result.json (z js) | Dla każdego geometry block: generuje kod JSXGraph z konstrukcji |
| 5 | **Wiki Checker** | result.json + wiki/index.md | result.json (poprawiony) | Sprawdza solution względem reguł z wiki |

---

## 4. Fix Flow (poprawki po human feedback)

```
POST /api/tasks/:id/fix  (z frontendu)
            │
            ▼
Server: flatten {task, solution} → flat {blocks}
       dodaje issue per slot_id
       uwagi ogólne → blok { type: "general", slot_id: "[ogólne]" }
            │
            ▼  blocks_with_feedback_N.json
            │
Fixer ──→ poprawia narrację, pomija geometry
Viz-Fixer ──→ poprawia description geometrii, usuwa [ogólne]
Visualizer ──→ dodaje nowe geometrie do solution (opcjonalnie)
JSXGraph Builder ──→ regeneruje js
Wiki Checker ──→ waliduje
```

---

## 5. result.json — format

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
      "content": "..."
    },
    {
      "slot_id": "s03",
      "type": "formula",
      "content": "$$E=mc^2$$"
    },
    {
      "slot_id": "s04",
      "type": "question",
      "content": "❓ Pytanie",
      "answer": "Odpowiedź"
    },
    {
      "slot_id": "s05",
      "type": "warning",
      "content": "⚠️ Typowy błąd"
    },
    {
      "slot_id": "s06",
      "type": "list",
      "content": "- punkt 1\n- punkt 2"
    },
    {
      "slot_id": "g01",
      "type": "geometry",
      "content": "Wykres funkcji",
      "description": "#vis-start\n...\n#vis-end",
      "js": "function renderViz(boardId) { ... }"
    }
  ]
}
```

### Typy bloków

| Typ | content | Dodatkowe pola |
|-----|---------|----------------|
| `heading` | Nagłówek (`## ...`) | — |
| `text` | Akapit | — |
| `formula` | LaTeX `$...$` lub `$$...$$` | — |
| `question` | Treść pytania | `answer` |
| `warning` | Ostrzeżenie | — |
| `list` | Markdown list | — |
| `geometry` | Krótki opis rysunku | `description` (#vis-start/#vis-end), `js` (JSXGraph) |

### Plik feedbackowy (`blocks_with_feedback_N.json`)

```json
{
  "blocks": [
    {
      "slot_id": "s01",
      "type": "heading",
      "content": "## Krok 1",
      "issue": "za krótki opis"
    },
    {
      "slot_id": "g01",
      "type": "geometry",
      "description": "#vis-start\n...",
      "issue": "brakuje wysokosci"
    },
    {
      "slot_id": "[ogólne]",
      "type": "general",
      "content": "[ogólne] za trudne zadanie + zle narysowany trojkat",
      "issue": "[ogólne] za trudne zadanie + zle narysowany trojkat"
    }
  ]
}
```

---

## 6. Agenci (10 aktywnych)

| Agent | Wejście | Wyjście | Opis |
|-------|---------|---------|------|
| **Solver** (primary) | input.md + wiki | solution.md | Rozwiązuje zadanie jak nauczyciel |
| **Formatter** | input.md + solution.md | output/result.json | Dzieli na bloki według typu, tworzy geometrię z #vis |
| **Visualizer** | result.json | result.json | Dodaje geometrię do solution |
| **JSXGraph Builder** | result.json | result.json (z js) | Generuje kod JSXGraph z konstrukcji |
| **Wiki Checker** | result.json + wiki | result.json (poprawiony) | Egzekwuje reguły z wiki |
| **Fixer** | blocks_with_feedback_N.json | result.json | Poprawia narrację z issue |
| **Viz-Fixer** | result.json (z issue) | result.json (bez issue) | Poprawia geometrię z issue |
| **Wiki** | — | wiki/ | (SKIP_WIKI=True) Utrzymuje wiki |
| **Wiki Organizer** | unprocessed_queue/ | wiki/rules/ | Batch — reguły z feedbacków |
| **Viz Builder** | #vis-start/#vis-end | desc.json + viz.js | Standalone narzędzie |

**Usunięci:** reviewer, clarity, correctness — były zakomentowane, nieużywane.

---

## 7. Polecenia CLI

```bash
python cli.py queue "tekst zadania" --id nazwa    # Dodaj do kolejki
python cli.py process [--id nazwa]                  # Przetwórz w Dockerze
python cli.py review --id nazwa                     # Pokaż podsumowanie
python cli.py fix --id nazwa                        # Popraw po feedbacku
python cli.py organize [--full]                     # Wiki organizer batch
python cli.py list                                  # Pokaż kolejkę + wyniki
```

---

## 8. Docker

- Obraz: `python:3.11-slim` + Node.js 22.x + `opencode-ai` (npm global) + `sympy` (pip)
- Entrypoint: `opencode`
- Każdy agent uruchamiany jako: `docker run --rm -v $PWD/tasks:/workspace/tasks -v $PWD/wiki:/workspace/wiki -v $PWD/viz:/workspace/viz -v $PWD/.opencode:/workspace/.opencode opencode-agent run --agent <name> "<prompt>"`
- Montowane woluminy: `tasks/`, `wiki/`, `viz/`, `.opencode/`

---

## 9. JSXGraph — geometria interaktywna

Zamiast statycznych SVG (stare podejście), geometria jest generowana jako **kod JSXGraph** (interaktywny, WebGL).

**Podwójne źródło geometrii:**
1. **Task** (zadanie): `#vis-start/#vis-end` w `input.md` → Formatter tworzy blok geometry w task
2. **Solution** (rozwiązanie): Visualizer analizuje bloki rozwiązania i dodaje geometrię tam gdzie diagram pomaga

**Skill:** `jsxgraph-viz` — współdzielona baza wiedzy (referencje + przykłady), ładowana przez agentów visualizer, jsxgraph-builder, viz-fixer.

---

## 10. Wiki — baza wiedzy

- `wiki/index.md` — spis treści, generowany przez `wiki.md`
- `wiki/patterns.md` — wzorce które działały
- `wiki/pitfalls.md` — błędy do unikania
- `wiki/concepts/` — strony tematyczne per koncept
- `wiki/rules/` — reguły wyciągnięte przez organizera z feedbacków
- **Wiki Organizer** — batch agent (`python cli.py organize`), czyta `unprocessed_queue/`, wyciąga reguły do `rules/`

---

## 11. Zmiany w stosunku do starej architektury

| Stare | Nowe |
|-------|------|
| `rozwiazanie.md` + `artifact.json` | `solution.md` (jeden plik) |
| `output/blocks.json` (flat) | `output/result.json` (`{ task, solution }`) |
| Pipeline 8+ kroków (Solver → Formatter → Splitter → Visualizer → Builder → Checker → Wiki → Final) | Pipeline 5 kroków (Solver → Formatter → Visualizer → Builder → Checker) |
| `_split_task_solution()` Python hack | Zlikwidowany — Formatter produkuje finalną strukturę |
| Task = jeden surowy blok `text` | Task = sformatowane bloki (heading, text, formula) |
| Geometria tylko w task (Visualizer) | Geometria w task (z input) + solution (Visualizer analizuje) |
| Reviewer, Clarity, Correctness (zakomentowane) | Usunięte — nieużywane od dawna |
| `tools/visualizer.py` SVG | `jsxgraph-viz` skill + GeometryBlock.tsx (frontend) |
