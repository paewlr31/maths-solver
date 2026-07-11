# PLAN.md — prepare_tasks: Obraz → .md (Gemini API)

> **Cel:** Narzędzie do konwersji zdjęć/skanów zadań matematycznych na pliki `.md`.
> Wykorzystuje Google Gemini API (vision) do odczytania obrazka.
> Wynikowe `.md` potem trafiają do istniejącego pipeline'u (`core/tasks/queue/` → `cli.py process`).

---

## 1. Przepływ danych

```
TY (operator)
─────────────────────────────

1. Wrzucasz zdjęcie do queue/
   (engine/prepare_tasks/queue/zadanie1.jpg)

2. export GEMINI_API_KEY="klucz"

3. python prepare.py extract --all
         ↓
4. Python wysyła obrazek do Gemini API (vision)
   → Gemini odczytuje i przepisuje treść zadania
         ↓
5. Zapisuje jako .md w results/
   (engine/prepare_tasks/results/zadanie1.md)

6. Operator przenosi .md do core/tasks/queue/
   i odpala: python core/cli.py process --id zadanie1
```

## 2. Architektura

```
engine/prepare_tasks/              # ← katalog roboczy
├── prepare.py                     # Python CLI
├── requirements.txt               # google-genai
├── queue/                         # ← wrzucasz obrazki
└── results/                       # → gotowe .md
```

**Żadnego Dockera, żadnego opencode.** Python bezpośrednio woła Gemini API.

## 3. CLI — komendy

| Komenda | Opis |
|---------|------|
| `python prepare.py list` | Pokaż co jest w queue/ i results/ |
| `python prepare.py extract --id nazwa` | Przetwórz jeden obrazek |
| `python prepare.py extract --all` | Przetwórz wszystkie obrazki |
| `python prepare.py extract --all -y` | Auto-akceptuj wszystkie |

## 4. Wymagania

- Python 3.11+
- `pip install google-genai`
- Klucz API Gemini z [Google AI Studio](https://aistudio.google.com) (free tier, bez karty)
- Zmienna środowiskowa: `export GEMINI_API_KEY="klucz"`

## 5. Model Gemini

| Model | Cena | Vision | Uwagi |
|------|:----:|:------:|-------|
| `gemini-3.1-flash-lite` | FREE | ✅ | Domyślny. Szybki, wystarczający dla zadań tekstowych |
| `gemini-3-flash-preview` | FREE | ✅ | Wyższa jakość, też darmowy |
| `gemini-3.1-pro-preview` | płatny | ✅ | Tylko jeśli potrzebujesz najwyższej jakości |

Limit free tiera: ~1500 zapytań/dzień (model zależy od projektu w AI Studio).

## 6. Prompt do Gemini

Agent dostaje obrazek + instrukcję:

> Przepisz DOKŁADNIE treść zadania matematycznego z obrazka.
> - Zachowaj wartości, jednostki, oznaczenia
> - Wzory w LaTeX: `$...$`
> - Rysunki opisz słownie
> - Nie rozwiązuj zadania — tylko przepisz treść
> - Output: czysty Markdown

## 7. Plan implementacji

### Setup
- [x] Struktura katalogów
- [x] `PLAN.md`
- [x] `prepare.py` — CLI z Gemini API
- [x] `requirements.txt`

### Użycie
1. `pip install -r requirements.txt`
2. Uzyskaj klucz API: https://aistudio.google.com
3. `export GEMINI_API_KEY="klucz"`
4. Wrzuć obrazek do `queue/`
5. `python prepare.py extract --all`
6. Wynik w `results/zadanie.md`
