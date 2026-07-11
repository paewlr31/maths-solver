# PLAN.md — Math Tutor: Plan Implementacji

> **Model działania:** Ty rozwiązujesz zadania lokalnie przez OpenCode + agentów → zatwierdzasz i wrzucasz gotowe rozwiązania do bazy → uczeń przegląda bazę gotowych, pięknie przygotowanych rozwiązań.
> **Serwer NIE uruchamia żadnych agentów.** Serwer tylko przechowuje i serwuje gotowe treści.
> **Stack:** FastAPI (Python) · React (TypeScript) · PostgreSQL

---

## Spis treści

1. [Jak to działa — przepływ danych](#1-jak-to-działa--przepływ-danych)
2. [Dwie osobne aplikacje](#2-dwie-osobne-aplikacje)
3. [Schemat bazy danych](#3-schemat-bazy-danych)
4. [Backend — FastAPI](#4-backend--fastapi)
5. [Frontend ucznia — React](#5-frontend-ucznia--react)
6. [Lokalny pipeline agentów (OpenCode)](#6-lokalny-pipeline-agentów-opencode)
7. [Format danych — jak agenci zapisują rozwiązanie](#7-format-danych--jak-agenci-zapisują-rozwiązanie)
8. [Plan implementacji — fazy](#8-plan-implementacji--fazy)
9. [Struktura projektu](#9-struktura-projektu)
10. [Zmienne środowiskowe](#10-zmienne-środowiskowe)
11. [Decyzje technologiczne i uzasadnienia](#11-decyzje-technologiczne-i-uzasadnienia)
12. [Decyzje do podjęcia przed startem](#12-decyzje-do-podjęcia-przed-startem)
13. [prepare_tasks — ekstrakcja treści z obrazków](prepare_tasks.md) — osobny dokument

---

## 1. Jak to działa — przepływ danych

```
TY (lokalnie)                          SERWER                      UCZEŃ
─────────────────────────────          ──────────────────          ──────────────────────

Bierzesz zadanie matematyczne
          ↓
Uruchamiasz lokalny pipeline
agentów przez OpenCode:
  - Planner klasyfikuje
  - Solver rozwiązuje
  - Verifier sprawdza (SymPy)
  - Tutor pisze narrację
  - Visualizer generuje SVG
          ↓
Przeglądasz wynik lokalnie
(JSON + bloki + rysunki)
          ↓
Zatwierdzasz jeśli dobre  ──POST /api/admin/solutions──→  Baza danych PostgreSQL
Odrzucasz jeśli złe                                                  ↓
Edytujesz ręcznie jeśli                                   przechowuje gotowe
trzeba poprawić                                            rozwiązania jako JSON
                                                                     ↓
                                       ←──GET /api/solutions────  Uczeń pyta
                                                                  o zadania
                                                                     ↓
                                                                  Uczeń widzi
                                                                  gotowe bloki,
                                                                  rysunki, narrację
```

Kluczowa zasada: **agenci działają tylko lokalnie u Ciebie**. Serwer i frontend ucznia nie wiedzą nawet że LLM istnieje. To baza wiedzy z kuratorowanymi rozwiązaniami, nie system rozwiązujący on-demand.

---

## 2. Dwie osobne aplikacje

System składa się z **dwóch niezależnych aplikacji**, które łączy tylko baza danych:

### Aplikacja A: Lokalny pipeline agentów (u Ciebie)

- Skrypty Python uruchamiane przez OpenCode
- Produkują gotowe rozwiązanie w formacie JSON
- Masz CLI do przeglądania, edycji i zatwierdzania
- Po zatwierdzeniu: `POST` na serwer API

Nie jest to aplikacja webowa. To narzędzie wyłącznie dla Ciebie.

### Aplikacja B: Serwer + UI dla ucznia

- FastAPI serwuje gotowe rozwiązania z bazy
- React wyświetla bloki atomowe uczniowi
- Zero LLM, zero agentów, zero streamingu
- Prosty read-heavy API — CRUD + serwowanie treści

---

## 3. Schemat bazy danych

### Tabela: `tasks`

Metadane zadania — treść, typ, poziom trudności.

```sql
CREATE TABLE tasks (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title           TEXT,
    content         TEXT NOT NULL,          -- treść zadania, może zawierać LaTeX
    task_type       TEXT NOT NULL,          -- np. trojkat_prostokaty, rownanie_kwadratowe
    difficulty      SMALLINT CHECK (difficulty BETWEEN 1 AND 5),
    source          TEXT,                   -- podręcznik, egzamin, własne
    tags            TEXT[],
    is_published    BOOLEAN DEFAULT false,  -- false = draft, true = widoczne dla ucznia
    created_at      TIMESTAMPTZ DEFAULT now(),
    updated_at      TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX ON tasks (task_type);
CREATE INDEX ON tasks (is_published);
CREATE INDEX ON tasks USING gin (tags);
```

### Tabela: `solutions`

Gotowe rozwiązanie — lista bloków atomowych jako JSONB.

```sql
CREATE TABLE solutions (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    task_id         UUID NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
    version         SMALLINT DEFAULT 1,         -- możliwość wielu wersji rozwiązania
    is_active       BOOLEAN DEFAULT true,        -- które rozwiązanie jest aktywne
    strategy_used   TEXT NOT NULL,               -- nazwa strategii (z węzła knowledge)
    blocks          JSONB NOT NULL,              -- lista bloków atomowych (patrz sekcja 7)
    metadata        JSONB DEFAULT '{}',          -- czas generowania, model LLM, itp.
    created_at      TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX ON solutions (task_id);
CREATE INDEX ON solutions (is_active);
```

### Tabela: `assets`

Pliki wizualne — SVG rysunki powiązane z blokami.

```sql
CREATE TABLE assets (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    solution_id     UUID NOT NULL REFERENCES solutions(id) ON DELETE CASCADE,
    slot_id         TEXT NOT NULL,              -- np. "s02" — który slot używa tego assetu
    asset_type      TEXT NOT NULL,              -- svg | plotly_json | three_json
    content         TEXT NOT NULL,              -- SVG string lub JSON dla Plotly/Three
    created_at      TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX ON assets (solution_id);
```

SVG trzymamy jako string bezpośrednio w tabeli — pliki SVG mają zwykle <50KB, Postgres daje radę bez zewnętrznego storage.

### Tabela: `strategy_nodes`

Węzły grafu strategii — baza wiedzy proceduralnej. Modyfikowana ręcznie lub przez pipeline z zatwierdzeniem.

```sql
CREATE TABLE strategy_nodes (
    id                      TEXT PRIMARY KEY,           -- np. quadratic_factoring
    task_type               TEXT NOT NULL,
    name                    TEXT NOT NULL,
    applicability_conditions JSONB NOT NULL,            -- lista warunków jako tablica stringów
    content_signals         TEXT[],                     -- słowa kluczowe w treści zadania
    better_than             JSONB DEFAULT '{}',         -- {nazwa: powód_przewagi}
    worse_than              JSONB DEFAULT '{}',         -- {nazwa: powód_słabości}
    typical_errors          JSONB DEFAULT '[]',         -- [{opis, jak_uniknąć}]
    intuition               TEXT,
    template_steps          TEXT[],
    transfer_types          TEXT[],
    created_at              TIMESTAMPTZ DEFAULT now(),
    updated_at              TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX ON strategy_nodes (task_type);
```

### Tabela: `student_progress`

Opcjonalna — co uczeń już przerobił.

```sql
CREATE TABLE student_progress (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    student_id      TEXT NOT NULL,              -- na start: UUID z localStorage
    task_id         UUID REFERENCES tasks(id),
    viewed_at       TIMESTAMPTZ DEFAULT now(),
    marked_done     BOOLEAN DEFAULT false
);

CREATE INDEX ON student_progress (student_id);
CREATE INDEX ON student_progress (task_id);
```

---

## 4. Backend — FastAPI

### Rola backendu

Backend jest **prostym read-heavy API**. Nie uruchamia agentów. Nie liczy nic. Serwuje dane z bazy i obsługuje upload nowych rozwiązań od Ciebie.

### Struktura aplikacji

```python
# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.database import init_db
from app.routes import tasks, solutions, progress, admin

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(title="Math Tutor API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "https://twoja-domena.com"],
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

app.include_router(tasks.router,    prefix="/api/tasks")
app.include_router(solutions.router, prefix="/api/solutions")
app.include_router(progress.router, prefix="/api/progress")
app.include_router(admin.router,    prefix="/api/admin")
```

### Endpointy REST

```
# Publiczne — dla ucznia
GET  /api/tasks                          # lista opublikowanych zadań z filtrowaniem
GET  /api/tasks/{id}                     # szczegóły zadania
GET  /api/tasks/{id}/solution            # gotowe rozwiązanie z blokami + assetami
GET  /api/tasks/by-type/{task_type}      # zadania konkretnego typu
GET  /api/tasks/search?q=...&tags=...    # wyszukiwanie po tytule i tagach

# Progress ucznia
POST /api/progress                       # zapisz postęp (viewed, marked_done)
GET  /api/progress/{student_id}          # co uczeń już przerobił

# Admin (zabezpieczone kluczem API w nagłówku x-api-key)
POST   /api/admin/solutions              # wgraj task + solution w jednym żądaniu
PUT    /api/admin/solutions/{id}         # edytuj bloki rozwiązania
POST   /api/admin/solutions/{id}/publish # opublikuj (is_published = true)
DELETE /api/admin/solutions/{id}         # usuń rozwiązanie (np. błędne)

GET    /api/admin/tasks                  # lista wszystkich (draft + published)
PUT    /api/admin/tasks/{id}             # edytuj metadane zadania

GET    /api/admin/strategies             # lista węzłów strategii
POST   /api/admin/strategies             # dodaj węzeł
PUT    /api/admin/strategies/{id}        # edytuj węzeł
```

### Zabezpieczenie endpointów admina

Prosty API key w headerze — wystarczy przy użytku własnym:

```python
# dependencies.py
from fastapi import Header, HTTPException
from app.config import settings

async def require_admin(x_api_key: str = Header(...)):
    if x_api_key != settings.ADMIN_API_KEY:
        raise HTTPException(status_code=403, detail="Forbidden")
```

### Endpoint pobierania rozwiązania

`GET /api/tasks/{id}/solution` zwraca zadanie, bloki i assety w jednym żądaniu, żeby frontend nie musiał robić trzech osobnych requestów:

```json
{
  "task": {
    "id": "...",
    "title": "Trójkąt prostokątny — pole i przeciwprostokątna",
    "content": "Dany jest trójkąt prostokątny...",
    "task_type": "trojkat_prostokaty",
    "difficulty": 2
  },
  "solution": {
    "id": "...",
    "strategy_used": "bezposrednie_wzory",
    "blocks": [ ... ],
    "metadata": { "model": "qwen2.5-coder:32b", "generated_at": "..." }
  },
  "assets": {
    "s02": { "asset_type": "svg", "content": "<svg>...</svg>" },
    "s07": { "asset_type": "svg", "content": "<svg>...</svg>" }
  }
}
```

---

## 5. Frontend ucznia — React

### Co widzi uczeń

Uczeń nie wpisuje zadań. Uczeń **przegląda bazę** gotowych rozwiązań.

```
Strona główna
├── Filtry: typ zadania | trudność | tagi | status (przerobione/nie)
├── Liczniki: ile zadań per typ, ile przerobione
└── Lista kart zadań
        ↓ kliknięcie
Strona zadania
├── Treść zadania (z LaTeX przez KaTeX)
├── Nawigacja: poprzednie / następne w tym typie
└── Gotowe rozwiązanie — lista bloków atomowych:
    ├── BlockRecognition      — dlaczego to ten typ
    ├── BlockMethodMap        — tabela metod z porównaniem
    ├── BlockJustification    — dlaczego wybrana metoda
    ├── BlockAlgebraicStep    — kroki z narracją (×n, przeplatane wizualizacjami)
    ├── BlockVisualization    — SVG / wykres (×m)
    ├── BlockConnector        — łącznik między sekcjami
    ├── BlockVerification     — jak sprawdzić wynik
    ├── BlockAlternatives     — odrzucone ścieżki i dlaczego
    ├── BlockSchema           — schemat działania na przyszłość
    └── BlockTraps            — typowe pułapki i błędy
```

### Kluczowe komponenty

```
src/
├── pages/
│   ├── TaskListPage.tsx        # lista z filtrami
│   └── TaskDetailPage.tsx      # zadanie + rozwiązanie
├── components/
│   ├── blocks/                 # jeden komponent per typ bloku
│   │   ├── BlockRecognition.tsx
│   │   ├── BlockMethodMap.tsx
│   │   ├── BlockJustification.tsx
│   │   ├── BlockAlgebraicStep.tsx
│   │   ├── BlockVisualization.tsx
│   │   ├── BlockVerification.tsx
│   │   ├── BlockAlternatives.tsx
│   │   ├── BlockSchema.tsx
│   │   ├── BlockConnector.tsx
│   │   └── BlockTraps.tsx
│   ├── AnswerComposer.tsx      # iteruje po blocks[], renderuje komponent per typ
│   ├── TaskCard.tsx            # karta na liście zadań
│   ├── FilterBar.tsx           # filtry: typ, trudność, tagi
│   └── LatexRenderer.tsx       # KaTeX wrapper
├── hooks/
│   ├── useTasks.ts             # GET /api/tasks z filtrami (TanStack Query)
│   └── useSolution.ts          # GET /api/tasks/{id}/solution
├── lib/
│   └── api.ts                  # klient REST
└── types/
    └── blocks.ts               # typy TS dla bloków atomowych
```

### AnswerComposer — serce UI

```tsx
// AnswerComposer.tsx
const BLOCK_COMPONENTS: Record<string, React.FC<any>> = {
  ROZPOZNANIE:        BlockRecognition,
  DEKOMPOZYCJA:       BlockDecomposition,
  MAPA_METOD:         BlockMethodMap,
  UZASADNIENIE:       BlockJustification,
  KROK_ALGE:          BlockAlgebraicStep,
  LACZE:              BlockConnector,
  RYSUNEK_BAZOWY:     BlockVisualization,
  RYSUNEK_ETAPU:      BlockVisualization,
  RYSUNEK_3D:         BlockVisualization,
  WYKRES_FUNKCJI:     BlockVisualization,
  DIAGRAM_DECYZJI:    BlockVisualization,
  WERYFIKACJA:        BlockVerification,
  ALTERNATYWY:        BlockAlternatives,
  SCHEMAT:            BlockSchema,
  PULAPKI:            BlockTraps,
};

export function AnswerComposer({
  blocks,
  assets,
}: {
  blocks: AtomicBlock[];
  assets: Record<string, Asset>;
}) {
  return (
    <div className="space-y-6">
      {blocks.map((block, i) => {
        const Component = BLOCK_COMPONENTS[block.type];
        if (!Component) return null;
        return (
          <Component
            key={block.slot_id ?? i}
            data={block.content}
            asset={assets[block.slot_id]}
          />
        );
      })}
    </div>
  );
}
```

### Renderowanie matematyki i wizualizacji

| Co | Biblioteka | Dlaczego |
|---|---|---|
| LaTeX inline i blokowy | `react-katex` + KaTeX | Szybsze niż MathJax, wystarczające dla szkoły |
| SVG rysunki geometryczne | `dangerouslySetInnerHTML` | SVG string z bazy — zero zależności w frontend |
| Wykresy funkcji | Plotly.js | Lokalne, pełna kontrola, dane jako JSON z bazy |
| Bryły 3D | Three.js | Proste graniastosłupy i ostrosłupy — Three.js wystarczy |

Wszystkie dane wizualne są **pregenerowane przez lokalny Visualizer** i zapisane w bazie. Frontend tylko je renderuje.

---

## 6. Lokalny pipeline agentów (OpenCode)

To jest **Twoje prywatne narzędzie**. Uruchamiane lokalnie, nigdy nie deployowane.

### Jak pipeline produkuje rozwiązanie

```python
# pipeline.py (uproszczony)

async def run_pipeline(task_content: str) -> SolutionPayload:

    # 1. Planner klasyfikuje i generuje plan
    plan = await PlannerAgent().run(task_content)

    # 2. Knowledge Agent pobiera strategię z lokalnej kopii strategy_nodes
    strategy = await KnowledgeAgent().get_strategy(plan.task_type, plan.dimensions)

    # 3. Solver rozwiązuje i produkuje ArtefaktRozwiązania
    artifact = await SolverAgent().run(task_content, strategy)

    # 4. Verifier sprawdza przez SymPy (pętla maks. 3x)
    verification = await VerifierAgent().verify(artifact, task_content)
    iterations = 1
    while verification.status != "poprawny" and iterations < 3:
        artifact = await SolverAgent().run(
            task_content, strategy, hint=verification.korekta
        )
        verification = await VerifierAgent().verify(artifact, task_content)
        iterations += 1

    # 5. Tutor produkuje narrację dla każdego slotu tekstowego
    text_blocks = await TutorAgent().fill_slots(plan, artifact, verification, strategy)

    # 6. Visualizer generuje SVG/JSON dla slotów wizualnych
    visual_blocks = await VisualizerAgent().fill_slots(plan, artifact)

    # 7. Composer scala bloki w kolejności z planu
    blocks = compose_blocks(plan, text_blocks, visual_blocks)

    return SolutionPayload(
        plan=plan,
        artifact=artifact,
        verification=verification,
        blocks=blocks,
        metadata={
            "model": settings.OPENCODE_MODEL,
            "solver_iterations": iterations,
            "generated_at": datetime.utcnow().isoformat(),
        }
    )
```

### CLI — jak tego używasz

```bash
# 1. Rozwiąż zadanie
python cli.py solve "Dany jest trójkąt prostokątny o przyprostokątnych a=6 i b=8. Oblicz pole."

# 2. Przejrzyj wynik (podgląd JSON + bloków w terminalu lub przeglądarce)
python cli.py review --last

# 3. Edytuj ręcznie jeśli potrzeba (otwiera JSON w edytorze)
python cli.py edit --last

# 4. Wyślij na serwer po zatwierdzeniu
python cli.py publish --last --task-type trojkat_prostokaty --difficulty 2 --tags geometria,pole

# 5. Wyślij jako draft (bez publikacji — widoczne tylko dla admina)
python cli.py publish --last --task-type trojkat_prostokaty --difficulty 2 --draft
```

### Kolejność budowania agentów

Zbuduj w tej kolejności — minimalizuje zależności i ułatwia testowanie:

```
1. Verifier      — deterministyczny, SymPy, bez LLM — najłatwiejszy do testowania
2. Solver        — LLM + JSON output, izolowany, testowalny na przykładach
3. Planner       — klasyfikacja zadania, można testować bez Knowledge Agenta
4. Knowledge     — prosta baza JSON lokalna, bez LLM
5. Tutor         — największa złożoność, zależy od 1–4
6. Visualizer    — niezależny od narracji, potrzebuje tylko planu i artefaktu
```

### Verifier — jedyny agent bez LLM

```python
# agents/verifier.py
import sympy as sp

class VerifierAgent:
    """
    NIE używa LLM. Weryfikuje przez:
    1. Podstawienie wyniku do oryginalnego wyrażenia (SymPy)
    2. Test numeryczny (losowe wartości)
    3. Sprawdzenie wymiarowe (jeśli zadanie geometryczne)
    """

    async def verify(self, artifact, task_content) -> WynikWeryfikacji:
        result = await self._verify_by_substitution(artifact, task_content)
        if result.status != "poprawny":
            result = await self._verify_numerically(artifact, task_content)
        return result
```

### Uploader — wysyłanie na serwer

```python
# uploader.py
import httpx
from pipeline.config import settings

async def upload_solution(
    task_content: str,
    task_type: str,
    difficulty: int,
    payload: SolutionPayload,
    tags: list[str] = [],
    publish: bool = False,
) -> str:
    """Tworzy task + solution w jednym żądaniu. Zwraca task_id."""

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{settings.SERVER_URL}/api/admin/solutions",
            headers={"x-api-key": settings.ADMIN_API_KEY},
            json={
                "task": {
                    "content": task_content,
                    "task_type": task_type,
                    "difficulty": difficulty,
                    "tags": tags,
                    "is_published": publish,
                },
                "solution": {
                    "strategy_used": payload.plan.strategy,
                    "blocks": [b.dict() for b in payload.blocks],
                    "metadata": payload.metadata,
                },
                "assets": [
                    {
                        "slot_id": a.slot_id,
                        "asset_type": a.asset_type,
                        "content": a.content,
                    }
                    for a in payload.assets
                ],
            }
        )
        response.raise_for_status()
        return response.json()["task_id"]
```

### Prompty per agent

Każdy agent ma osobny plik `.md` z szablonem promptu w `pipeline/llm/prompts/`. Prompty nie są hardkodowane w kodzie — można iterować bez dotykania Pythona.

Przykład struktury promptu dla Solvera (`llm/prompts/solver.md`):

```
# Solver Agent — System Prompt

Jesteś Solverem matematycznym. Twoim jedynym zadaniem jest wykonanie
obliczeń i zapisanie każdego kroku jako JSON.

NIE tłumaczysz. NIE generujesz narracji. Tylko obliczenia i decyzje.

## Wymagany format wyjściowy

Zwróć WYŁĄCZNIE obiekt JSON zgodny ze schematem ArtefaktRozwiązania.
Żadnego tekstu przed ani po JSON. Żadnych znaczników markdown.

## Zadanie do rozwiązania
{task_content}

## Wybrana strategia
{strategy_name}: {strategy_description}

## Schemat wyjściowy
{artifact_schema}
```

---

## 7. Format danych — jak agenci zapisują rozwiązanie

Pole `blocks` w tabeli `solutions` to lista obiektów JSON. Każdy obiekt to jeden blok atomowy.

### Format bloku atomowego

```json
{
  "slot_id": "s03",
  "type": "KROK_ALGE",
  "content": {
    "nr": 1,
    "title": "Obliczam pole trójkąta",
    "operation": "P = \\frac{a \\cdot b}{2} = \\frac{6 \\cdot 8}{2}",
    "why": "Znam obie przyprostokątne, a wzór na pole trójkąta prostokątnego to połowa iloczynu przyprostokątnych.",
    "intuition": "Wyobraź sobie prostokąt o bokach 6 i 8 — trójkąt prostokątny to dokładnie połowa tego prostokąta.",
    "trap": "Częsty błąd: podstawienie przeciwprostokątnej zamiast przyprostokątnej."
  }
}
```

```json
{
  "slot_id": "s04",
  "type": "RYSUNEK_ETAPU",
  "content": {
    "asset_ref": "s04",
    "caption": "Trójkąt z zaznaczoną przeciwprostokątną c = 10 cm",
    "asset_type": "svg"
  }
}
```

```json
{
  "slot_id": "s01",
  "type": "ROZPOZNANIE",
  "content": {
    "text": "Widzę dwie przyprostokątne i kąt prosty — to trójkąt prostokątny. Mam podane a=6 i b=8, szukam pola i przeciwprostokątnej.",
    "signals": ["przyprostokątne", "kąt prosty", "pole", "przeciwprostokątna"]
  }
}
```

### Przykład pełnej listy `blocks` dla prostego zadania

```json
[
  { "slot_id": "s01", "type": "ROZPOZNANIE",    "content": { ... } },
  { "slot_id": "s02", "type": "RYSUNEK_BAZOWY", "content": { "asset_ref": "s02", ... } },
  { "slot_id": "s03", "type": "UZASADNIENIE",   "content": { ... } },
  { "slot_id": "s04", "type": "KROK_ALGE",      "content": { "nr": 1, ... } },
  { "slot_id": "s05", "type": "LACZE",          "content": { "text": "P = 24 cm². Teraz wyznaczam c." } },
  { "slot_id": "s06", "type": "KROK_ALGE",      "content": { "nr": 2, ... } },
  { "slot_id": "s07", "type": "RYSUNEK_ETAPU",  "content": { "asset_ref": "s07", ... } },
  { "slot_id": "s08", "type": "WERYFIKACJA",    "content": { ... } },
  { "slot_id": "s09", "type": "SCHEMAT",        "content": { ... } }
]
```

Assety (SVG, Plotly JSON) są w tabeli `assets` połączone z `solution_id` i `slot_id`. Backend zwraca je razem z blokami w endpoincie `GET /api/tasks/{id}/solution` — mapa `slot_id → asset`.

---

## 8. Plan implementacji — fazy

```
Faza 1 (2–3 tyg.)           Faza 2 (2–3 tyg.)           Faza 3 (2–3 tyg.)
───────────────────          ───────────────────          ───────────────────
Baza danych                  Lokalny pipeline             Wizualizacje
FastAPI CRUD                 Verifier (SymPy)             SVG geometria płaska
Admin upload endpoint        Solver Agent                 SVG bryły 3D
Autentykacja admina          Planner Agent                Wykresy (Plotly)
React lista zadań            Knowledge Agent (JSON)       Three.js (opcjonalnie)
React widok zadania          Tutor Agent                  Wyszukiwanie pełnotekstowe
LatexRenderer (KaTeX)        Visualizer (SVG basic)       Profil ucznia / postęp
Podstawowe bloki UI          CLI + Uploader               Filtry zaawansowane
Seed: 5 ręcznych zadań       10 zadań przez pipeline      Dark mode + responsywność
```

### Faza 1 — szczegółowe zadania

**Backend:**
- [ ] PostgreSQL setup (docker-compose z pgvector/pgvector:pg16)
- [ ] Alembic: migracje dla `tasks`, `solutions`, `assets`, `strategy_nodes`, `student_progress`
- [ ] Pydantic schematy dla bloków atomowych (`blocks.py`)
- [ ] `GET /api/tasks` z filtrowaniem po `task_type`, `difficulty`, `tags`, `is_published`
- [ ] `GET /api/tasks/{id}/solution` — task + bloki + assety w jednej odpowiedzi
- [ ] `POST /api/admin/solutions` — przyjmuje task + solution + assets w jednym żądaniu
- [ ] `POST /api/admin/solutions/{id}/publish` — zmienia `is_published = true`
- [ ] `PUT /api/admin/solutions/{id}` — edycja bloków
- [ ] Zależność `require_admin` przez `x-api-key`
- [ ] Seed bazy: 3–5 ręcznie wpisanych rozwiązań (bez pipeline) dla testu

**Frontend:**
- [ ] Vite + React + TypeScript + TanStack Query
- [ ] `TaskListPage` — lista kart z filtrowaniem po typie i trudności
- [ ] `TaskDetailPage` — treść zadania + `AnswerComposer`
- [ ] `AnswerComposer` — renderuje listę bloków
- [ ] Komponenty tekstowe dla wszystkich typów bloków (bez SVG na razie)
- [ ] `LatexRenderer` (KaTeX) — używany w każdym bloku gdzie jest LaTeX
- [ ] Routing: `/` → lista, `/tasks/:id` → szczegóły
- [ ] `student_id` generowany przy pierwszym wejściu i trzymany w localStorage

**Testy Fazy 1:**
- [ ] Ręcznie dodaj 5 zadań przez `POST /api/admin/solutions`
- [ ] Sprawdź czy UI renderuje wszystkie bloki poprawnie
- [ ] Sprawdź LaTeX w każdym typie bloku
- [ ] Sprawdź filtrowanie na liście

### Faza 2 — szczegółowe zadania

**Lokalny pipeline:**
- [ ] `LLMClient` — wrapper na OpenCode (OpenAI-compatible API)
- [ ] `parse_llm_json` — defensywny parser JSON z LLM (usuwa ```json fences)
- [ ] Pydantic schematy: `PlanOdpowiedzi`, `ArtefaktRozwiązania`, `WynikWeryfikacji`
- [ ] `VerifierAgent` — SymPy: podstawienie + test numeryczny (bez LLM)
- [ ] `SolverAgent` — produkuje `ArtefaktRozwiązania` w JSON
- [ ] `PlannerAgent` — klasyfikuje zadanie, generuje listę slotów
- [ ] `KnowledgeAgent` — czyta lokalnie z `data/strategy_nodes.json`
- [ ] `TutorAgent` — Narrator, Decision Narrator, Transfer Builder (osobne prompty)
- [ ] `VisualizerAgent` — podstawowe SVG (trójkąt, prostokąt, okrąg)
- [ ] `pipeline.py` — pełna sekwencja agentów z pętlą Solver→Verifier
- [ ] `uploader.py` — `POST` na serwer przez httpx
- [ ] `cli.py` — komendy: `solve`, `review`, `edit`, `publish`

**Seed strategii:**
- [ ] Wypełnij `data/strategy_nodes.json` dla 10 najpopularniejszych typów zadań
- [ ] Zaimportuj do bazy przez endpoint admin

**Testy Fazy 2:**
- [ ] Uruchom pipeline na 10 zadaniach różnych typów
- [ ] Sprawdź artefakt JSON każdego agenta osobno
- [ ] Wyślij 10 rozwiązań na serwer, sprawdź UI
- [ ] Sprawdź pętlę Solver→Verifier (zadanie gdzie Solver popełnia błąd)

### Faza 3 — szczegółowe zadania

**Wizualizacje:**
- [ ] SVG generator dla geometrii płaskiej: trójkąty, czworokąty, okręgi, wielokąty z oznaczeniami
- [ ] SVG generator dla brył: graniastosłup, ostrosłup (rzut aksonometryczny, linie ukryte przerywane)
- [ ] Plotly JSON generator dla wykresów funkcji (kwadratowe, liniowe, trygonometryczne)
- [ ] `BlockVisualization` w React: SVG inline + Plotly embed
- [ ] Three.js dla brył 3D (opcjonalnie jeśli Plotly niewystarczające)

**UX ucznia:**
- [ ] Wyszukiwanie pełnotekstowe po treści zadania (`GET /api/tasks/search?q=...`)
- [ ] Filtr: "tylko nierozwiązane przeze mnie" (porównanie z `student_progress`)
- [ ] Oznaczanie zadania jako "przerobione" (`POST /api/progress`)
- [ ] Licznik zadań per typ na stronie głównej
- [ ] Nawigacja poprzednie/następne zadanie w danym typie
- [ ] Dark mode

---

## 9. Struktura projektu

```
math-tutor/
│
├── server/                          # Aplikacja B — serwer dla ucznia
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database/
│   │   │   ├── connection.py        # SQLAlchemy async engine
│   │   │   ├── models.py            # ORM modele
│   │   │   └── migrations/          # Alembic
│   │   ├── routes/
│   │   │   ├── tasks.py
│   │   │   ├── solutions.py
│   │   │   ├── progress.py
│   │   │   └── admin.py
│   │   ├── schemas/
│   │   │   ├── task.py
│   │   │   ├── solution.py
│   │   │   └── blocks.py            # typy bloków atomowych (Pydantic)
│   │   └── dependencies.py          # require_admin
│   ├── pyproject.toml
│   └── Dockerfile
│
├── pipeline/                        # Aplikacja A — lokalny pipeline (tylko u Ciebie)
│   ├── agents/
│   │   ├── planner.py
│   │   ├── solver.py
│   │   ├── verifier.py              # SymPy, bez LLM
│   │   ├── tutor.py
│   │   └── visualizer.py
│   ├── llm/
│   │   ├── client.py                # wrapper na OpenCode API
│   │   ├── parser.py                # defensywny JSON parser
│   │   └── prompts/
│   │       ├── planner.md
│   │       ├── solver.md
│   │       ├── tutor_narrator.md
│   │       ├── tutor_decision.md
│   │       └── tutor_transfer.md
│   ├── schemas/
│   │   ├── plan.py                  # PlanOdpowiedzi (Pydantic)
│   │   ├── artifact.py              # ArtefaktRozwiązania (Pydantic)
│   │   └── blocks.py                # te same typy co w server/schemas/blocks.py
│   ├── data/
│   │   └── strategy_nodes.json      # lokalna kopia węzłów strategii
│   ├── pipeline.py                  # główna sekwencja agentów
│   ├── uploader.py                  # POST gotowego rozwiązania na serwer
│   ├── cli.py                       # solve | review | edit | publish
│   └── pyproject.toml
│
├── frontend/                        # UI dla ucznia
│   ├── src/
│   │   ├── main.tsx
│   │   ├── App.tsx
│   │   ├── pages/
│   │   │   ├── TaskListPage.tsx
│   │   │   └── TaskDetailPage.tsx
│   │   ├── components/
│   │   │   ├── blocks/
│   │   │   │   ├── BlockRecognition.tsx
│   │   │   │   ├── BlockMethodMap.tsx
│   │   │   │   ├── BlockJustification.tsx
│   │   │   │   ├── BlockAlgebraicStep.tsx
│   │   │   │   ├── BlockVisualization.tsx
│   │   │   │   ├── BlockVerification.tsx
│   │   │   │   ├── BlockAlternatives.tsx
│   │   │   │   ├── BlockSchema.tsx
│   │   │   │   ├── BlockConnector.tsx
│   │   │   │   └── BlockTraps.tsx
│   │   │   ├── AnswerComposer.tsx
│   │   │   ├── TaskCard.tsx
│   │   │   ├── FilterBar.tsx
│   │   │   └── LatexRenderer.tsx
│   │   ├── hooks/
│   │   │   ├── useTasks.ts
│   │   │   └── useSolution.ts
│   │   ├── lib/
│   │   │   └── api.ts
│   │   └── types/
│   │       └── blocks.ts
│   ├── index.html
│   ├── vite.config.ts
│   └── package.json
│
├── docker-compose.yml               # postgres + server + frontend
├── .env.example
└── README.md
```

---

## 10. Zmienne środowiskowe

### Serwer (`server/.env`)

```bash
DATABASE_URL=postgresql+asyncpg://mathtutor:password@localhost:5432/mathtutor
ADMIN_API_KEY=zmien-na-dlugi-losowy-klucz
ALLOWED_ORIGINS=http://localhost:5173,https://twoja-domena.com
DEBUG=true
```

### Lokalny pipeline (`pipeline/.env`)

```bash
# OpenCode / lokalne LLM
OPENCODE_BASE_URL=http://localhost:11434
OPENCODE_MODEL=qwen2.5-coder:32b
OPENCODE_TIMEOUT=120

# Serwer docelowy
SERVER_URL=http://localhost:8000
ADMIN_API_KEY=ten-sam-klucz-co-w-serwerze

# Agenci
VERIFIER_MAX_ITERATIONS=3
```

### `docker-compose.yml`

```yaml
services:
  db:
    image: pgvector/pgvector:pg16
    environment:
      POSTGRES_DB: mathtutor
      POSTGRES_USER: mathtutor
      POSTGRES_PASSWORD: password
    ports:
      - "5432:5432"
    volumes:
      - pgdata:/var/lib/postgresql/data

  server:
    build: ./server
    ports:
      - "8000:8000"
    env_file: ./server/.env
    depends_on:
      - db

  frontend:
    build: ./frontend
    ports:
      - "5173:5173"
    environment:
      - VITE_API_URL=http://localhost:8000

volumes:
  pgdata:
```

---

## 11. Decyzje technologiczne i uzasadnienia

### Baza danych: PostgreSQL (bez pgvector na start)

Dane są relacyjne: zadanie → rozwiązanie → bloki → assety. PostgreSQL jest oczywistym wyborem. pgvector nie jest potrzebny w tym modelu — nie szukamy podobnych zadań przez embeddingi, bo uczeń przegląda kuratowaną bazę a nie wpisuje pytania. Można go dodać później jeśli pojawi się potrzeba (np. "pokaż podobne zadania").

### Brak Redis

W modelu read-heavy bez streamingu Redis nie jest potrzebny. FastAPI + PostgreSQL + odpowiedni indeks wystarczy dla setek zadań. Dodaj Redis tylko jeśli pojawi się bottleneck.

### Brak WebSocketów

Uczeń przegląda gotowe treści — nie ma potrzeby strumieniowania. REST wystarczy.

### SymPy jako Verifier

Lokalnie dostępny, deterministyczny, nie wymaga LLM. Verifier jest jedynym agentem który NIE używa LLM — celowy wybór architektoniczny dla niezawodności.

### SVG w bazie zamiast systemu plików

SVG tekstowe są małe (<50KB). Trzymanie ich jako string w JSONB Postgresa upraszcza deployment (nie ma potrzeby S3 ani wolumenu), ułatwia backup (dump bazy = wszystko) i pozwala atomowe transakcje (solution + assets w jednym commicie).

---

## 12. Decyzje do podjęcia przed startem

### Decyzja 1: Który model lokalny przez OpenCode?

Masz **dwa zadania dla LLM** w lokalnym pipeline:
- Solver + Planner: potrzebuje precyzji matematycznej i JSON output
- Tutor: potrzebuje dobrej polskiej narracji

Rekomendacja przy ograniczonych zasobach: **jeden model Qwen2.5-Coder 32B** do wszystkiego, z różnymi promptami. Jeśli VRAM pozwala na dwa modele jednocześnie — Qwen2.5-Coder 32B dla Solvera, Qwen2.5 32B lub Llama 3.3 70B dla Tutora.

### Decyzja 2: Wykresy funkcji — Plotly vs Desmos

- **Plotly.js** — lokalne, pełna kontrola, dane generujesz w pipeline jako JSON i zapisujesz w bazie. Uczeń nie potrzebuje internetu.
- **Desmos** — najpiękniejszy UI dla wykresów, ale wymaga internetu (iframe embed z desmos.com).

Rekomendacja: **Plotly.js**. Zachowujesz lokalność danych i brak zależności od zewnętrznych serwisów.

### Decyzja 3: Geometria płaska — SVG string vs biblioteka JS

- **SVG string generowany przez Visualizer w pipeline** — najprostsze, zapisujesz string do bazy, renderujesz przez `dangerouslySetInnerHTML`. Testowalnie, zero zależności w frontend.
- **Konva.js na froncie** — interaktywność (drag, zoom), ale dane muszą być inaczej zorganizowane i jest więcej kodu.

Rekomendacja Faza 2: **SVG string z pipeline**. Interaktywność dodaj w Fazie 3 tylko jeśli będzie konkretna potrzeba.

### Decyzja 4: Autentykacja

Na start: brak autentykacji dla ucznia — `student_id` generowany przy pierwszym wejściu i przechowywany w localStorage. Admin ma tylko `x-api-key`. Dodaj JWT tylko jeśli system trafi do więcej niż jednego użytkownika z osobnymi kontami.

### Decyzja 5: Co robić gdy Verifier nie może zweryfikować

Nie każde zadanie da się zweryfikować przez SymPy (np. zadania tekstowe, zadania z geometrią analityczną gdzie wynik jest opisem). Opcje:

- `verification.status = "niezweryfikowalny"` — akceptujesz i sprawdzasz ręcznie przed publikacją
- `verification.status = "numerycznie_poprawny"` — weryfikacja przez test numeryczny bez symbolicznego sprawdzenia
- `verification.status = "pomijany"` — dla typów zadań gdzie weryfikacja nie ma sensu

Rekomendacja: implementuj wszystkie trzy statusy w schemacie, podejmij decyzję per typ zadania na etapie pisania promptów.