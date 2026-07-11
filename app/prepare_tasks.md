# prepare_tasks — Integracja z engine/app

> **Cel:** Użytkownik wkleja zdjęcia przez aplikację webową → backend wysyła do Gemini → ekstrahowana treść ląduje jako Task w SQLite → użytkownik dalej przetwarza przez istniejący pipeline (cli.py).

---

## 1. Przepływ danych

```
UŻYTKOWNIK (frontend)
─────────────────────────────
1. Wchodzi na /prepare
2. Wybiera zdjęcia (wiele naraz)
3. Kliknie "Wyślij i ekstrahuj"
         ↓
SERWER (FastAPI)
─────────────────────────────
4. Zapisuje obrazki do prepare_tasks/queue/
5. Woła Gemini API (async, nie blokuje serwera)
         ↓
6. Gemini zwraca treść zadania jako .md
7. Zapisuje .md do prepare_tasks/results/
8. Tworzy Task w SQLite (content = treść .md)
         ↓
UŻYTKOWNIK
─────────────────────────────
9. Widzi nowe Taski w Kanban (/)
10. Kliknie "Uruchom" → istniejący pipeline (cli.py)
```

## 2. Architektura (zmiany w plikach)

```
engine/
├── prepare_tasks/
│   ├── gemini_client.py      ← NOWY: _call_gemini() + SYSTEM_PROMPT
│   ├── prepare.py            ← zmieniony: CLI, importuje gemini_client
│   ├── queue/
│   └── results/
│
└── app/
    ├── server.py              ← + POST /api/prepare/upload
    ├── requirements.txt       ← + python-multipart, google-genai
    └── frontend/src/
        ├── api.ts             ← + uploadImages()
        ├── Prepare.tsx        ← NOWY: strona uploadu
        └── App.tsx            ← + /prepare route
```

## 3. API — nowy endpoint

### `POST /api/prepare/upload`

**Request:** `multipart/form-data`

| Pole | Typ | Opis |
|:-----|:----|:-----|
| `images` | File[] | Pliki graficzne (.jpg, .png, .pdf, ...) |
| `name_prefix` | str? | Opcjonalny prefiks nazwy Taska |

**Flow:**
1. Walidacja: sprawdź format, rozmiar (< 20MB)
2. Dla każdego obrazka:
   a. Zapisz do `prepare_tasks/queue/{uuid}.{ext}`
   b. `await asyncio.to_thread(_call_gemini, path)`
   c. Zapisz wynik do `prepare_tasks/results/{uuid}.md`
   d. Stwórz `Task(content=treść_z_md, name=name_prefix, status="pending")` w SQLite
3. Zwróć listę Tasków + ewentualne błędy

**Response:**
```json
{
  "tasks": [
    {
      "id": "uuid",
      "name": "matura_zad1",
      "content_preview": "Dany jest trójkąt...",
      "status": "pending"
    }
  ],
  "failed": [
    { "image": "skan.jpg", "error": "unsupported format" }
  ]
}
```

## 4. Frontend — nowa zakładka /prepare

**Plik:** `frontend/src/Prepare.tsx`

**Elementy:**
- Input file z `accept="image/*"` i `multiple`
- Lista wybranych plików (nazwa, rozmiar)
- Pole "Nazwa zadania" (opcjonalny prefiks)
- Przycisk "Wyślij i ekstrahuj"
- Loading spinner podczas ekstrakcji
- Lista wynikowych Tasków z linkami do `/tasks/{id}`
- Sekcja błędów (failed)

**Routing w `App.tsx`:**
```tsx
<Route path="/prepare" element={<Prepare />} />
```

**Nawigacja:** dodać link `Przygotuj` obok istniejących.

**API (`api.ts`):**
```typescript
export async function uploadImages(files: File[], namePrefix?: string): Promise<UploadResult>
```

## 5. Backend — szczegóły implementacji

### `gemini_client.py` (NOWY)

Wyciągnąć z `prepare.py`:
- `SYSTEM_PROMPT` (stała)
- `_call_gemini(image_path, model)` → zwraca `str` (treść .md)
- `_get_mime(path)` → helper
- Import google-genai wewnątrz funkcji (lazy import)

### `server.py` — zmiany

```python
from prepare_tasks.gemini_client import _call_gemini

PREPARE_DIR = CORE_DIR.parent / "prepare_tasks"
PREPARE_QUEUE = PREPARE_DIR / "queue"
PREPARE_RESULTS = PREPARE_DIR / "results"

@app.post("/api/prepare/upload")
async def upload_images(
    images: list[UploadFile] = File(...),
    name_prefix: str | None = Form(None),
    db: AsyncSession = Depends(get_session),
):
    ...
```

### `prepare.py` — zmiany

```python
from gemini_client import _call_gemini

# cała reszta CLI bez zmian
# usunąć duplikację SYSTEM_PROMPT i _call_gemini
```

## 6. Obsługa błędów

| Sytuacja | HTTP | Reakcja |
|:---------|:----:|:--------|
| Brak GEMINI_API_KEY | 400 | `{"error": "GEMINI_API_KEY not configured"}` |
| Nieznany format pliku | 200 | `failed[].error = "unsupported format"` |
| Plik > 20MB | 200 | `failed[].error = "file too large"` |
| Gemini timeout / 429 | 200 | `failed[].error = "rate limit / timeout"` |
| Gemini blokada (safety) | 200 | `failed[].error = "content blocked"` |
| Błąd zapisu pliku | 500 | `{"error": "write failed"}` |

## 7. Wymagane zależności

W `engine/app/requirements.txt`:
```
python-multipart>=0.0.9     # upload plików przez FastAPI
google-genai>=1.0.0          # klient Gemini API
```

## 8. Kolejność implementacji

1. **Utworzyć `gemini_client.py`** — wyciąć `_call_gemini()` i `SYSTEM_PROMPT` z `prepare.py`, zaimportować w `prepare.py`
2. **Dodać endpoint** `POST /api/prepare/upload` w `server.py`
3. **Dodać zależności** w `requirements.txt` app
4. **Stworzyć `Prepare.tsx`** — upload + lista wyników
5. **Dodać routing** w `App.tsx` i nawigację
6. **Test**: wysłać obrazek → Task w DB → przejść do Kanban → "Uruchom"
