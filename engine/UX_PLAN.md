# UX Plan — Task Board (Faza 1)

## Zasada działania

**Engine (core/)** — w Dockerze, izoluje LLMy.

**Aplikacja (app/)** — na hoście, FastAPI + React. Ma dostęp do Dockera i do `core/tasks/`.

```
Host (twój komputer)
│
├── engine/app/server.py          ← FastAPI, localhost:8000
│   └── subprocess                ← woła docker run / cli.py
│       └── docker run math-engine ← LLM w izolacji
│
├── engine/app/frontend/          ← React, localhost:5173
│
└── engine/core/tasks/            ← wspólny folder
    ├── queue/
    ├── results/{id}/
    │   ├── rozwiazanie.md
    │   ├── artifact.json
    │   └── output/blocks.json
    └── processed/
```

## Struktura katalogów

```
engine/
├── core/                     ← obecny engine
│   ├── cli.py
│   ├── docker-run.sh
│   ├── Dockerfile
│   ├── .opencode/
│   ├── tools/
│   ├── tasks/
│   ├── wiki/
│   └── pyproject.toml
├── app/                      ← nowe — webówka admina
│   ├── server.py             ← FastAPI + WebSocket
│   ├── db.py                 ← SQLite
│   ├── models.py             ← SQLAlchemy
│   ├── requirements.txt
│   └── frontend/             ← React (Vite)
│       ├── src/
│       │   ├── App.tsx
│       │   ├── Kanban.tsx
│       │   ├── TaskDetail.tsx
│       │   └── api.ts
│       ├── package.json
│       └── vite.config.ts
├── UX_PLAN.md
└── README.md
```

## Uruchomienie

```bash
# terminal 1 — backend
cd engine/app
pip install -r requirements.txt
python server.py

# terminal 2 — frontend
cd engine/app/frontend
npm install
npm run dev
```

Core nie wymaga osobnego uruchomienia — `server.py` woła `docker run` przez subprocess.

## Engine integration

`server.py` woła engine przez subprocess:

```python
# app/server.py
import asyncio, subprocess

async def run_engine(task_id: str):
    process = await asyncio.create_subprocess_exec(
        "python3", "../core/cli.py", "process",
        "--id", task_id, "-y",
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.STDOUT,
        cwd="../core/"
    )
    async for line in process.stdout:
        yield line.decode().strip()
    await process.wait()
```

Ponieważ `server.py` działa na hoście:
- **Docker CLI** jest dostępny — `cli.py process` woła `docker run` normalnie
- **tasks/** jest na lokalnym FS — `../core/tasks/results/{id}/` działa bez volume mountów
- **Brak Docker socket** — nie potrzebny, bo nie ma "Docker in Docker"
- **Brak `--headless`** — `subprocess.Popen` przechwytuje stdout z terminala, `-it` zamieniane na `-t` w cli.py gdy brak interaktywnego TTY

### Obsługa błędów

- Engine zwraca exit code ≠ 0 → backend ustawia `status=failed` + log
- Timeout (domyślnie 10 min) → backend zabija proces, status=failed
- WebSocket wysyła logi na żywo — błąd widoczny w UI

## WebSocket

FastAPI — natywny WebSocket.

```
Frontend                    Backend                    Engine (Docker)
   │                          │                            │
   │ POST /queue ────────────→│                            │
   │                          │ subprocess.Popen(cli.py)   │
   │◄──── WS /ws/tasks/:id ───┤                            │
   │   "Solver: reading..."   │◄── stdout ────────────────│
   │   "Verifier: checking..."│                            │
   │   "blocks.json ready"    │                            │
   │   "__DONE__"             │                            │
   │                          │                            │
   │── GET /tasks/:id ────────→│←── czyta blocks.json ─────│
   │←── bloki + SVG ──────────│                            │
```

```python
@ws.websocket("/ws/tasks/{id}")
async def ws_task(ws, id):
    await ws.accept()
    async for line in run_engine(id):
        await ws.send_text(line)
    await ws.send_text("__DONE__")
```

## Baza danych (SQLite na start)

```sql
tasks
  id          uuid PK
  name        text?             ← nazwa zadania (np. "zad_2", ustawia użytkownik)
  content     text              ← treść zadania
  status      enum(pending | queued | running | reviewing | published | failed)
  result_id   text?             ← nazwa pliku wyników (sanitized name, z suffixem _2 _3...)
  feedback    json?             ← [{krok, tresc}]
  error_log   text?             ← log błędu jeśli failed
  created_at  datetime
  updated_at  datetime
```

## API Endpoints

| Metoda | Endpoint | Co robi |
|---|---|---|
| `POST` | `/api/tasks` | Dodaje zadanie |
| `GET` | `/api/tasks?status=` | Lista zadań z filtrem |
| `GET` | `/api/tasks/:id` | Szczegóły + bloki + SVG |
| `POST` | `/api/tasks/:id/queue` | → queued → odpal engine |
| `WS` | `/ws/tasks/:id` | Live log z pipeline'u |
| `POST` | `/api/tasks/:id/feedback` | Dodaj komentarz → reviewing |
| `POST` | `/api/tasks/:id/fix` | Odpal pętlę naprawczą |
| `POST` | `/api/tasks/:id/publish` | → published |

Publish zmienia tylko status w DB. Gotowe zadanie czeka na osobny mechanizm (np. migracja do frontendu studenckiego).

## Frontend (React) — widoki

### 1. Dashboard — Kanban

```
┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐
│ Pending  │  │ Running  │  │ Review   │  │Published │
│──────────│  │──────────│  │──────────│  │──────────│
│ zad. 1   │  │ zad. 2   │  │ zad. 3   │  │ zad. 4   │
│ zad. 5   │  │          │  │          │  │          │
└──────────┘  └──────────┘  └──────────┘  └──────────┘
```

Kolumna Running pokazuje live log z WebSocket obok karty zadania.

### 2. Nowe zadanie
Formularz z polem "Nazwa zadania" + polem "Treść zadania" + przycisk "Dodaj".
Nazwa jest sanitizowana (lowercase, spacje→_, usunięte znaki specjalne) i używana jako nazwa pliku w `tasks/results/`.
Jeśli nazwa się powtarza, dostaje suffix (`_2`, `_3`...).

### 3. Podgląd zadania
- Kroki rozwiązania (KaTeX)
- Pod każdym krokiem textarea → komentarz
- Panel boczny: live log z WebSocket
- Przyciski: "Popraw" (fix loop), "Publikuj"

## Kolejność implementacji

| Faza | Co | Czas |
|---|---|---|
| **0** | Przebudowa: `engine/core/` + `engine/app/` | ~1h |
| **1** | FastAPI + SQLite + CRUD | ~1 dzień |
| **2** | WebSocket + engine integration (subprocess) | ~1 dzień |
| **3** | React — kanban + formularz | ~2 dni |
| **4** | React — podgląd/feedback/fix | ~2 dni |
| **5** | Publish + obsługa błędów / timeout | ~0.5 dnia |
| **6** | Uruchomienie + test | ~0.5 dnia |
