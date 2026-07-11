import asyncio, json, os, subprocess, sys, uuid, io, shutil
from datetime import datetime, timezone
from contextlib import asynccontextmanager
from pathlib import Path

DEBUG = True

from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi import UploadFile, File, Form
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from db import init_db, get_session, async_session
from models import Task

CORE_DIR = Path(__file__).resolve().parent.parent / "core"
PROCESSING_DIR = CORE_DIR / "tasks" / "processing"
WIKI_DIR = CORE_DIR / "wiki"
WIKI_QUEUE_DIR = WIKI_DIR / "unprocessed_queue"

PREPARE_DIR = Path(__file__).resolve().parent.parent / "prepare_tasks"
PREPARE_QUEUE = PREPARE_DIR / "queue"
PREPARE_RESULTS = PREPARE_DIR / "results"
sys.path.insert(0, str(PREPARE_DIR))
from gemini_client import call_gemini, GeminiError

timers: dict[str, asyncio.Task] = {}
processes: dict[str, subprocess.Popen | None] = {}
log_buffers: dict[str, list[str]] = {}
ws_clients: dict[str, list[WebSocket]] = {}
MAX_LOG_LINES = 10000

async def _notify_ws(task_id: str, line: str):
    clients = ws_clients.get(task_id, [])
    if not clients:
        return
    dead = []
    for ws in clients:
        try:
            await ws.send_text(line)
        except Exception:
            dead.append(ws)
    if dead:
        ws_clients[task_id] = [w for w in clients if w not in dead]


@asynccontextmanager
async def lifespan(_app: FastAPI):
    await init_db()
    yield


app = FastAPI(lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


# ── helpers ──────────────────────────────────────────────────────────────

async def _read_json(path: Path):
    try:
        return json.loads(path.read_text(encoding='utf-8'))
    except (FileNotFoundError, json.JSONDecodeError):
        return None


async def _read_file(path: Path):
    try:
        return path.read_text(encoding='utf-8')
    except FileNotFoundError:
        return None


def _now():
    return datetime.now(timezone.utc)


def _sanitize_name(name: str) -> str:
    return "".join(c if c.isalnum() or c in "-_" else "_" for c in name).strip("_").lower() or "unnamed"


# ── POST /api/tasks — dodaj zadanie ──────────────────────────────────────

@app.post("/api/tasks")
async def create_task(content: str = Query(...), name: str | None = Query(None), db: AsyncSession = Depends(get_session)):
    task = Task(content=content, name=name, status="pending")
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return {"id": task.id, "name": task.name, "content": task.content, "status": task.status}


# ── GET /api/tasks — lista zadań ─────────────────────────────────────────

@app.get("/api/tasks")
async def list_tasks(status: str | None = None, db: AsyncSession = Depends(get_session)):
    q = select(Task).order_by(Task.created_at.desc())
    if status:
        q = q.where(Task.status == status)
    result = await db.execute(q)
    tasks = result.scalars().all()
    return [
        {
            "id": t.id,
            "name": t.name,
            "content": t.content[:100],
            "status": t.status,
            "result_id": t.result_id,
            "created_at": t.created_at.isoformat() if t.created_at else None,
        }
        for t in tasks
    ]


# ── GET /api/tasks/:id — szczegóły ──────────────────────────────────────

@app.get("/api/tasks/{task_id}")
async def get_task(task_id: str, db: AsyncSession = Depends(get_session)):
    task = await db.get(Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")

    result = {"task": {"id": task.id, "name": task.name, "content": task.content, "status": task.status,
                        "result_id": task.result_id, "feedback": task.feedback,
                        "insert_blocks": task.insert_blocks,
                        "error_log": task.error_log,
                        "created_at": task.created_at.isoformat() if task.created_at else None,
                        "updated_at": task.updated_at.isoformat() if task.updated_at else None}}

    if task.result_id:
        rdir = PROCESSING_DIR / task.result_id
        result["blocks"] = await _read_json(rdir / "result.json")
        svgs = {}
        assets_dir = rdir / "assets"
        if assets_dir.exists():
            for f in sorted(assets_dir.glob("*.svg")):
                svgs[f.stem] = f.read_text(encoding='utf-8')
        result["svgs"] = svgs

    return result


# ── POST /api/prepare/upload — ekstrakcja z obrazków przez Gemini ───────

ALLOWED_IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".webp", ".pdf"}
MAX_FILE_SIZE = 20 * 1024 * 1024


@app.post("/api/prepare/upload")
async def upload_images(
    images: list[UploadFile] = File(...),
    name_prefix: str | None = Form(None),
    db: AsyncSession = Depends(get_session),
):
    if not images:
        raise HTTPException(400, "Nie przesłano żadnych plików")

    PREPARE_QUEUE.mkdir(parents=True, exist_ok=True)
    PREPARE_RESULTS.mkdir(parents=True, exist_ok=True)

    tasks_created: list[dict] = []
    failed: list[dict] = []

    for img in images:
        if not img.filename:
            failed.append({"image": "?", "error": "Brak nazwy pliku"})
            continue

        ext = Path(img.filename).suffix.lower()
        if ext not in ALLOWED_IMAGE_EXTS:
            failed.append({"image": img.filename, "error": f"Niewspierany format: {ext}"})
            continue

        file_id = str(uuid.uuid4())[:8]
        stem = Path(img.filename).stem
        queue_name = f"{stem}_{file_id}{ext}"
        queue_path = PREPARE_QUEUE / queue_name

        content = await img.read()
        if len(content) > MAX_FILE_SIZE:
            failed.append({"image": img.filename, "error": "Plik zbyt duży (max 20MB)"})
            continue

        queue_path.write_bytes(content)

        try:
            text = await asyncio.to_thread(call_gemini, queue_path)
        except GeminiError as e:
            failed.append({"image": img.filename, "error": str(e)})
            continue
        except Exception as e:
            failed.append({"image": img.filename, "error": f"Błąd: {e}"})
            continue

        result_name = f"{stem}_{file_id}.md"
        result_path = PREPARE_RESULTS / result_name
        result_path.write_text(text + "\n", encoding="utf-8")

        queue_path.unlink(missing_ok=True)

        task_name = f"{name_prefix}_{stem}" if name_prefix else stem
        task = Task(content=text, name=task_name, status="pending")
        db.add(task)
        await db.commit()
        await db.refresh(task)

        tasks_created.append({
            "id": task.id,
            "name": task.name,
            "content_preview": text[:100],
            "status": task.status,
        })

    return {"tasks": tasks_created, "failed": failed}


# ── POST /api/tasks/:id/queue — uruchom engine ──────────────────────────

async def _run_engine(task_id: str, result_id: str, fix_mode: bool = False, suggested_approach: str = ""):
    # ──────────────────────────────────────────────────────────────────────
    # _run_engine: wywołuje cli.py jako subproces, pushuje linie do
    # log_buffers[task_id] i notify'uje wszystkie podłączone WebSockety.
    #
    # Na koniec aktualizuje status w DB i wysyła "__DONE__" przez WS.
    # Nie jest generatorem — działa jako background task.
    #
    # Windows workaround: asyncio.create_subprocess_exec rzuca NotImplementedError
    # na ProactorEventLoop. Używamy subprocess.Popen w thread pool executorze,
    # co działa WSZĘDZIE (Windows, Linux, macOS).
    # ──────────────────────────────────────────────────────────────────────
    loop = asyncio.get_event_loop()
    log_path = PROCESSING_DIR / result_id / "engine.log"
    log_lines = []
    process = None
    try:
        # Guard: sprawdź czy proces już żyje (reconnect)
        existing = processes.get(task_id)
        if existing and existing.returncode is None:
            if DEBUG: print(f"[DEBUG] _run_engine: proces już działa dla {task_id} — pomijam")
            await _notify_ws(task_id, "__DONE__")
            return

        # Inicjalizuj buffer
        if task_id not in log_buffers:
            log_buffers[task_id] = []

        if fix_mode:
            cmd = [sys.executable, "-u", str(CORE_DIR / "cli.py"),
                   "fix", "--id", result_id]
        else:
            cmd = [sys.executable, "-u", str(CORE_DIR / "cli.py"),
                   "process", "--id", result_id, "-y"]
            if suggested_approach:
                cmd += ["--suggested-approach", suggested_approach]
        if DEBUG:
            print(f"[DEBUG] _run_engine: start {' '.join(cmd)}")
            print(f"[DEBUG] _run_engine: cwd={CORE_DIR}")

        process = await loop.run_in_executor(
            None, lambda: subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                cwd=str(CORE_DIR),
                bufsize=0,
                text=True,
                encoding="utf-8",
                errors="replace",
                env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            )
        )
        processes[task_id] = process

        if DEBUG: print(f"[DEBUG] _run_engine: rozpoczęto czytanie stdout, pid={process.pid}")

        returncode: int | None = None

        while True:
            # Check if process już exitnął (poll nie blokuje)
            ret = process.poll()
            if ret is not None:
                if DEBUG: print(f"[DEBUG] _run_engine: process.poll() = {ret} — czytam resztkę outputu")
                remaining = await loop.run_in_executor(None, process.stdout.read)
                if remaining:
                    for raw_line in remaining.splitlines():
                        line = raw_line.rstrip("\r\n")
                        if line == "__ENGINE_DONE__":
                            continue
                        log_lines.append(line)
                        buf = log_buffers[task_id]
                        buf.append(line)
                        if len(buf) > MAX_LOG_LINES:
                            buf[:1000] = []
                        if DEBUG:
                            try:
                                print(f"[DEBUG] _run_engine > {line}")
                            except:
                                print(f"[DEBUG] _run_engine > (encoding error, {len(line)} bytes)")
                        await _notify_ws(task_id, line)
                returncode = ret
                if DEBUG: print(f"[DEBUG] _run_engine: exit code z poll = {returncode}")
                break

            # readline z timeoutem 15s
            try:
                line = await asyncio.wait_for(
                    loop.run_in_executor(None, process.stdout.readline),
                    timeout=15.0
                )
            except asyncio.TimeoutError:
                if DEBUG: print(f"[DEBUG] _run_engine: readline timeout (15s) — pętla dalej")
                continue

            if not line:
                if DEBUG: print(f"[DEBUG] _run_engine: EOF na stdout")
                break

            line = line.rstrip("\r\n")
            if line == "__ENGINE_DONE__":
                if DEBUG: print(f"[DEBUG] _run_engine: marker __ENGINE_DONE__ — koniec")
                break

            log_lines.append(line)

            buf = log_buffers[task_id]
            buf.append(line)
            if len(buf) > MAX_LOG_LINES:
                buf[:1000] = []

            if DEBUG:
                try:
                    print(f"[DEBUG] _run_engine > {line}")
                except:
                    print(f"[DEBUG] _run_engine > (encoding error, {len(line)} bytes)")

            await _notify_ws(task_id, line)

        # Safety net — wait z timeoutem, na wypadek gdyby poll nie zadziałał
        if returncode is None:
            if DEBUG: print(f"[DEBUG] _run_engine: call process.wait() z timeoutem 30s")
            try:
                returncode = await asyncio.wait_for(
                    loop.run_in_executor(None, process.wait),
                    timeout=30.0
                )
            except asyncio.TimeoutError:
                if DEBUG: print(f"[DEBUG] _run_engine: process.wait() timeout — zabijam")
                try: process.kill()
                except: pass
                returncode = await loop.run_in_executor(None, process.wait)

        exit_line = f"[exit code: {returncode}]"
        log_lines.append(exit_line)
        buf = log_buffers[task_id]
        buf.append(exit_line)
        if len(buf) > MAX_LOG_LINES:
            buf[:1000] = []
        if DEBUG: print(f"[DEBUG] _run_engine: exit code = {returncode}")

        # ── aktualizacja statusu w bazie ──
        async with async_session() as db:
            task = await db.get(Task, task_id)
            if task:
                rdir = PROCESSING_DIR / result_id
                if (rdir / "result.json").exists() and await _read_json(rdir / "result.json"):
                    if fix_mode and returncode != 0:
                        task.status = "failed"
                        log_text = await _read_file(rdir / "engine.log")
                        task.error_log = (task.error_log or "") + f"\nFix failed with exit code: {returncode}\n{log_text or ''}"
                    else:
                        task.status = "reviewing"
                        task.feedback = []
                        asyncio.create_task(_maybe_run_organizer(task_id))
                elif returncode and returncode != 0:
                    task.status = "failed"
                    log_text = await _read_file(rdir / "engine.log")
                    task.error_log = (task.error_log or "") + f"\nEngine exit code: {returncode}\n{log_text or ''}"
                else:
                    task.status = "failed"
                    log_text = await _read_file(rdir / "engine.log")
                    task.error_log = (task.error_log or "") + f"\nEngine zakończone bez outputu\n{log_text or ''}"
                task.updated_at = _now()
                await db.commit()
                if DEBUG: print(f"[DEBUG] _run_engine: task {task_id} status={task.status}")

        await _notify_ws(task_id, "__DONE__")

    except Exception as e:
        import traceback
        tb = traceback.format_exc()
        if DEBUG:
            print(f"[DEBUG] _run_engine ERROR: {e}")
            print(f"[DEBUG] _run_engine TRACEBACK:\n{tb}")
        log_lines.append(f"[_run_engine ERROR] {e}\n{tb}")
        await _notify_ws(task_id, f"[ERROR] {e}")
        async with async_session() as db:
            task = await db.get(Task, task_id)
            if task:
                task.status = "failed"
                task.error_log = (task.error_log or "") + f"\n{str(e)}"
                task.updated_at = _now()
                await db.commit()
        await _notify_ws(task_id, "__DONE__")
    finally:
        proc = processes.pop(task_id, None)
        if proc is None:
            proc = process
        if proc and proc.returncode is None:
            try: proc.kill()
            except: pass
        log_path.parent.mkdir(parents=True, exist_ok=True)
        log_path.write_text("\n".join(log_lines), encoding="utf-8")
        if DEBUG: print(f"[DEBUG] _run_engine: log zapisany do {log_path}")
        timeout_task = timers.pop(task_id, None)
        if timeout_task:
            timeout_task.cancel()


async def _engine_timeout(task_id: str, timeout: int = 1800):
    await asyncio.sleep(timeout)
    async with async_session() as db:
        task = await db.get(Task, task_id)
        if task and task.status in ("running", "fixing"):
            task.status = "failed"
            task.error_log = (task.error_log or "") + "\nTIMEOUT po 30 min"
            await db.commit()


async def _maybe_run_organizer(task_id: str):
    """Odpala cli.py organize w tle jeśli próg osiągnięty."""
    try:
        queue_files = sorted(WIKI_QUEUE_DIR.glob("*.json")) if WIKI_QUEUE_DIR.exists() else []
        # Wyklucz .gitkeep
        queue_files = [f for f in queue_files if f.name != ".gitkeep"]
        threshold = 5  # domyślny próg
        if len(queue_files) < threshold:
            if DEBUG: print(f"[DEBUG] _maybe_run_organizer: {len(queue_files)} plików, próg {threshold} — pomijam")
            return
        if DEBUG: print(f"[DEBUG] _maybe_run_organizer: {len(queue_files)} plików, próg {threshold} — odpalam")
        cmd = [sys.executable, "-u", str(CORE_DIR / "cli.py"), "organize"]
        process = await asyncio.create_subprocess_exec(
            *cmd, cwd=str(CORE_DIR),
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.STDOUT,
        )
        stdout, _ = await process.communicate()
        log_path = WIKI_DIR / "organizer.log"
        log_path.parent.mkdir(parents=True, exist_ok=True)
        log_path.write_text(stdout.decode("utf-8", errors="replace"), encoding="utf-8")
        if DEBUG: print(f"[DEBUG] _maybe_run_organizer: exit code = {process.returncode}, log → {log_path}")
    except Exception as e:
        if DEBUG: print(f"[DEBUG] _maybe_run_organizer: ERROR {e}")





@app.post("/api/tasks/{task_id}/queue")
async def queue_task(task_id: str, db: AsyncSession = Depends(get_session)):
    task = await db.get(Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")

    # Jeśli failed — czyścimy i reużywamy ten sam katalog
    if task.status == "failed" and task.result_id:
        result_id = task.result_id
        rdir = PROCESSING_DIR / result_id
        if rdir.exists():
            for f in rdir.iterdir():
                if f.name != "input.md":
                    if f.is_dir():
                        shutil.rmtree(f)
                    else:
                        f.unlink()
    else:
        base_name = _sanitize_name(task.name) if task.name else task_id[:8]
        result_id = base_name
        suffix = 1
        while (PROCESSING_DIR / result_id).exists():
            suffix += 1
            result_id = f"{base_name}_{suffix}"

    task.status = "queued"
    task.result_id = result_id
    task.error_log = None
    task.feedback = []
    task.updated_at = _now()
    await db.commit()

    rdir = PROCESSING_DIR / result_id
    rdir.mkdir(parents=True, exist_ok=True)
    (rdir / "input.md").write_text(task.content + "\n", encoding='utf-8')

    async with async_session() as ws_db:
        task = await ws_db.get(Task, task_id)
        task.status = "running"
        task.updated_at = _now()
        await ws_db.commit()

    # Uruchamiamy engine jako background task — pushuje logi do buffera i notify WS
    asyncio.create_task(_run_engine(task_id, result_id, fix_mode=False))

    # Timer (30 min) — safety net, _run_engine go zdejmuje po zakończeniu
    timeout_task = asyncio.create_task(_engine_timeout(task_id))
    timers[task_id] = timeout_task
    if DEBUG: print(f"[DEBUG] queue_task: task_id={task_id}, result_id={result_id}, engine + timer uruchomiony")

    return {"status": "queued", "result_id": result_id}


# ── WS /ws/tasks/:id — live log ─────────────────────────────────────────

@app.websocket("/ws/tasks/{task_id}")
async def ws_task(websocket: WebSocket, task_id: str):
    # ──────────────────────────────────────────────────────────────────────
    # WebSocket endpoint: live log z procesu engine dla danego zadania.
    #
    # 1. Akceptujemy połączenie
    # 2. Wysyłamy historię logów z log_buffers (nawet jeśli pipeline już działa)
    # 3. Rejestrujemy klienta do live notify
    # 4. Utrzymujemy połączenie (czekamy na disconnect)
    #
    # Pipeline działa osobno jako background task i pushuje linie do
    # log_buffers + notify wszystkich WS. Dzięki temu:
    #   - WS disconnect NIE zabija pipeline'a
    #   - Wielu klientów może oglądać ten sam task
    #   - Klient który podłączy się po fakcie dostaje historię z buffera
    # ──────────────────────────────────────────────────────────────────────
    if DEBUG: print(f"[DEBUG] WS /ws/tasks/{task_id} — nowe połączenie")
    await websocket.accept()
    if DEBUG: print(f"[DEBUG] WS /ws/tasks/{task_id} — zaakceptowano")

    # Wyślij historię z buffera
    buf = log_buffers.get(task_id, [])
    for line in buf:
        try:
            await websocket.send_text(line)
        except Exception:
            if DEBUG: print(f"[DEBUG] WS /ws/tasks/{task_id} — send history failed, zamykam")
            try: await websocket.close()
            except: pass
            return

    # Zarejestruj do live notify
    if task_id not in ws_clients:
        ws_clients[task_id] = []
    ws_clients[task_id].append(websocket)
    if DEBUG: print(f"[DEBUG] WS /ws/tasks/{task_id} — zarejestrowano, {len(ws_clients[task_id])} klientów")

    try:
        # Utrzymuj połączenie — czekaj na disconnect
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        if DEBUG: print(f"[DEBUG] WS /ws/tasks/{task_id} — klient rozłączony")
    except Exception as e:
        if DEBUG: print(f"[DEBUG] WS /ws/tasks/{task_id} — błąd: {e}")
    finally:
        if task_id in ws_clients:
            ws_clients[task_id] = [w for w in ws_clients[task_id] if w is not websocket]
            if DEBUG: print(f"[DEBUG] WS /ws/tasks/{task_id} — wyrejestrowano, {len(ws_clients[task_id])} klientów")
        try:
            await websocket.close()
        except RuntimeError:
            pass


# ── POST /api/tasks/:id/feedback ─────────────────────────────────────────

@app.post("/api/tasks/{task_id}/feedback")
async def add_feedback(task_id: str, body: dict, db: AsyncSession = Depends(get_session)):
    task = await db.get(Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    feedback = list(task.feedback or [])
    feedback.append({"krok": body.get("krok"), "tresc": body.get("tresc")})
    task.feedback = feedback
    task.status = "reviewing"
    task.updated_at = _now()
    await db.commit()
    return {"status": "ok"}


@app.delete("/api/tasks/{task_id}/feedback")
async def remove_feedback(task_id: str, body: dict, db: AsyncSession = Depends(get_session)):
    task = await db.get(Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    feedback = list(task.feedback or [])
    idx = body.get("index")
    if idx is None or idx < 0 or idx >= len(feedback):
        raise HTTPException(400, "Invalid index")
    feedback.pop(idx)
    task.feedback = feedback
    task.updated_at = _now()
    await db.commit()
    return {"status": "ok"}


# ── POST /api/tasks/:id/insert-block — dodaj blok jako feedback (do fix pipeline) ──

@app.post("/api/tasks/{task_id}/insert-block")
async def add_insert_block(task_id: str, body: dict, db: AsyncSession = Depends(get_session)):
    task = await db.get(Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")

    insert_after = body.get("insert_after")
    description = (body.get("description") or "").strip()
    if insert_after is None or not description:
        raise HTTPException(400, "insert_after and description are required")

    inserts = list(task.insert_blocks or [])
    entry = {
        "id": str(uuid.uuid4()),
        "insert_after": insert_after,
        "description": description,
        "created_at": _now().isoformat(),
    }
    inserts.append(entry)
    task.insert_blocks = inserts
    task.updated_at = _now()
    await db.commit()
    return entry


@app.delete("/api/tasks/{task_id}/insert-block")
async def delete_insert_block(task_id: str, body: dict, db: AsyncSession = Depends(get_session)):
    task = await db.get(Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")

    block_id = body.get("id")
    if not block_id:
        raise HTTPException(400, "id is required")

    inserts = list(task.insert_blocks or [])
    before = len(inserts)
    inserts = [i for i in inserts if i.get("id") != block_id]
    if len(inserts) == before:
        raise HTTPException(404, "Insert block not found")
    task.insert_blocks = inserts
    task.updated_at = _now()
    await db.commit()
    return {"status": "ok"}


# ── PATCH /api/tasks/:id/block/:index — inline edycja bloku ─────────────

@app.patch("/api/tasks/{task_id}/block/{block_index}")
async def update_block(task_id: str, block_index: int, body: dict, db: AsyncSession = Depends(get_session)):
    task = await db.get(Task, task_id)
    if not task or not task.result_id:
        raise HTTPException(404, "Task not found")
    rdir = PROCESSING_DIR / task.result_id
    raw = await _read_json(rdir / "result.json")
    if not raw:
        raise HTTPException(400, "No result.json")

    all_blocks = raw.get("task", []) + raw.get("solution", [])
    if block_index < 0 or block_index >= len(all_blocks):
        raise HTTPException(400, "Invalid block index")

    target = all_blocks[block_index]
    new_content = body.get("content")
    if new_content is not None:
        target["content"] = new_content
    new_js = body.get("js")
    if new_js is not None:
        target["js"] = new_js

    write_json(rdir / "result.json", raw)

    # Usuń matching feedback z DB — user ręcznie poprawił
    if task.feedback:
        task.feedback = [fb for fb in task.feedback if fb.get("krok") != block_index]
        task.updated_at = _now()
        await db.commit()

    return target


def write_json(path: Path, data: dict):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')


# ── POST /api/tasks/:id/fix — pętla naprawcza ────────────────────────────

@app.post("/api/tasks/{task_id}/fix")
async def fix_task(task_id: str, db: AsyncSession = Depends(get_session)):
    task = await db.get(Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    if not task.result_id:
        raise HTTPException(400, "No result to fix")

    rdir = PROCESSING_DIR / task.result_id
    rdir.mkdir(parents=True, exist_ok=True)

    raw = await _read_json(rdir / "result.json")
    if not raw:
        raise HTTPException(400, "No blocks.json found for this task")

    task_blocks = list(raw.get("task", []))
    solution_blocks = list(raw.get("solution", []))

    # Zbierz feedback — krok to indeks w spłaszczonej tablicy (task + solution)
    general_issues: list[str] = []
    feedback_by_block_index: dict[int, str] = {}
    for fb in (task.feedback or []):
        idx = fb.get("krok")
        tresc = fb.get("tresc", "")
        if idx is not None and isinstance(idx, int):
            feedback_by_block_index[idx] = tresc
        else:
            general_issues.append(tresc)

    # Wstrzyknij issue do istniejących bloków (przed insert_block, bo indeksy feedback to oryginalne flat index)
    all_blocks = task_blocks + solution_blocks
    for i, block in enumerate(all_blocks):
        issue = feedback_by_block_index.get(i)
        if issue:
            block["issue"] = issue

    # Procesuj insert_blocks — wstaw placeholdery z issue do solution
    inserts = sorted(task.insert_blocks or [], key=lambda x: x.get("insert_after", 0))
    offset = 0
    for ins in inserts:
        insert_after = ins.get("insert_after")
        desc = ins.get("description", "")
        if insert_after is None:
            continue
        # Pozycja w solution: insert_after - len(task_blocks) + 1 + offset
        sol_idx = insert_after - len(task_blocks) + 1 + offset
        sol_idx = max(0, min(sol_idx, len(solution_blocks)))
        placeholder = {
            "type": "text",
            "content": "",
            "issue": f"user request: add content: {desc}" if desc else "user request: add content"
        }
        solution_blocks.insert(sol_idx, placeholder)
        offset += 1

    # Wyczyść insert_blocks w DB
    task.insert_blocks = []

    # Numer wersji
    existing = sorted(rdir.glob("result_with_feedback_*.json"))
    version = 1
    if existing:
        last = existing[-1]
        try:
            version = int(last.stem.rsplit("_", 1)[1]) + 1
        except (ValueError, IndexError):
            version = len(existing) + 1

    out_data: dict = {
        "task": task_blocks,
        "solution": solution_blocks,
    }
    if general_issues:
        out_data["general_issues"] = general_issues

    feedback_path = rdir / f"result_with_feedback_{version}.json"
    feedback_path.write_text(json.dumps(out_data, ensure_ascii=False, indent=2), encoding='utf-8')

    WIKI_QUEUE_DIR.mkdir(parents=True, exist_ok=True)
    queue_copy = WIKI_QUEUE_DIR / f"{task.result_id}_{version}.json"
    queue_copy.write_text(json.dumps(out_data, ensure_ascii=False, indent=2), encoding='utf-8')

    task.status = "fixing"
    task.updated_at = _now()
    await db.commit()

    # Engine jako background task — pushuje logi do buffera i notify WS
    asyncio.create_task(_run_engine(task_id, task.result_id, fix_mode=True))

    # Timer — safety net
    timeout_task = asyncio.create_task(_engine_timeout(task_id))
    timers[task_id] = timeout_task

    return {"status": "fixing", "version": version}


# ── POST /api/tasks/:id/reprocess — rozwiązanie od nowa z suggested approach ──

@app.post("/api/tasks/{task_id}/reprocess")
async def reprocess_task(task_id: str, body: dict, db: AsyncSession = Depends(get_session)):
    task = await db.get(Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    if task.status not in ("reviewing", "published", "failed"):
        raise HTTPException(400, f"Nie można reprocess w statusie {task.status}")

    suggested_approach = (body.get("suggested_approach") or "").strip()

    result_id = task.result_id
    if result_id:
        rdir = PROCESSING_DIR / result_id
        if rdir.exists():
            for f in rdir.iterdir():
                if f.name != "input.md":
                    if f.is_dir():
                        shutil.rmtree(f)
                    else:
                        f.unlink()
    else:
        base_name = _sanitize_name(task.name) if task.name else task_id[:8]
        result_id = base_name
        suffix = 1
        while (PROCESSING_DIR / result_id).exists():
            suffix += 1
            result_id = f"{base_name}_{suffix}"

    task.status = "queued"
    task.result_id = result_id
    task.error_log = None
    task.feedback = []
    task.insert_blocks = []
    task.updated_at = _now()
    await db.commit()

    rdir = PROCESSING_DIR / result_id
    rdir.mkdir(parents=True, exist_ok=True)
    (rdir / "input.md").write_text(task.content + "\n", encoding='utf-8')

    async with async_session() as ws_db:
        t = await ws_db.get(Task, task_id)
        t.status = "running"
        t.updated_at = _now()
        await ws_db.commit()

    asyncio.create_task(_run_engine(task_id, result_id, fix_mode=False, suggested_approach=suggested_approach))

    timeout_task = asyncio.create_task(_engine_timeout(task_id))
    timers[task_id] = timeout_task

    return {"status": "queued", "result_id": result_id, "suggested_approach": suggested_approach}


# ── POST /api/tasks/:id/publish ──────────────────────────────────────────

@app.post("/api/tasks/{task_id}/publish")
async def publish_task(task_id: str, db: AsyncSession = Depends(get_session)):
    task = await db.get(Task, task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    task.status = "published"
    task.updated_at = _now()
    await db.commit()
    return {"status": "published"}


# ── entry point ──────────────────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("server:app", host="0.0.0.0", port=8000, reload=True)
