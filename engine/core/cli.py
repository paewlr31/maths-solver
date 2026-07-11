#!/usr/bin/env python3
"""
CLI dla pipeline'a Math Tutor.

Użycie:
  python cli.py queue "treść" --id nazwa    # dodaj zadanie do kolejki
  python cli.py process [--id nazwa]         # przetwórz w Dockerze
  python cli.py review --id nazwa            # podgląd wyniku
  python cli.py list                         # lista zadań w processing/
"""

import sys, os, json, argparse, subprocess, shutil
from pathlib import Path
import re

ENGINE_DIR   = Path(__file__).resolve().parent
PROCESSING_DIR  = ENGINE_DIR / "tasks" / "processing"
WIKI_DIR     = ENGINE_DIR / "wiki"
DOCKER_IMAGE = "math-engine"

PROCESSING_DIR.mkdir(parents=True, exist_ok=True)


# ── helpers ───────────────────────────────────────────────────────────────

def _read_text(p):
    return p.read_text(encoding='utf-8')


def _ensure_docker_image(rebuild=False):
    import subprocess as sp
    r = sp.run(["docker", "images", "-q", DOCKER_IMAGE], capture_output=True, text=True)
    if not r.stdout.strip() or rebuild:
        print(f"  Building Docker image '{DOCKER_IMAGE}'...")
        sp.run(["docker", "build", "-t", DOCKER_IMAGE, "."], cwd=ENGINE_DIR, check=True)


def _docker_run_batch(steps, tid, timeout=900):
    rdir = PROCESSING_DIR / tid
    rdir.mkdir(parents=True, exist_ok=True)

    batch_input = {"tid": tid, "steps": steps}
    batch_file = ENGINE_DIR / "tasks" / f"_batch_input_{tid}.json"
    batch_file.write_text(json.dumps(batch_input, ensure_ascii=False), encoding='utf-8')

    docker_cmd = [
        "docker", "run", "--rm",
        "-v", f"{ENGINE_DIR / 'tasks'}:/workspace/tasks",
        "-v", f"{ENGINE_DIR / 'wiki'}:/workspace/wiki",
        "-v", f"{ENGINE_DIR / '.opencode'}:/workspace/.opencode",
        "--entrypoint", "python3",
        DOCKER_IMAGE,
        "/workspace/tasks/_batch.py", tid
    ]
    proc = subprocess.Popen(docker_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")
    log_path = rdir / "engine.log"
    stdout_lines: list[str] = []
    for line in iter(proc.stdout.readline, ''):
        if not line: break
        print(line, end='', flush=True)
        stdout_lines.append(line)
    stderr_text = proc.stderr.read() if proc.stderr else ''
    try:
        proc.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait()
        msg = f"\n[TIMEOUT] Przekroczono limit {timeout}s — batch zabity"
        stderr_text += msg
        print(f"  ✗ TIMEOUT po {timeout}s — batch zabity")
    with open(log_path, "a", encoding='utf-8') as f:
        f.write(f"\n## batch={','.join(s['agent'] for s in steps)}\nSTDOUT:\n{''.join(stdout_lines)}\nSTDERR:\n{stderr_text}\n")
    batch_file.unlink(missing_ok=True)
    if proc.returncode != 0:
        print(f"  ⚠️  docker: batch exit={proc.returncode}")
        if stderr_text.strip():
            print(f"  stderr: {stderr_text.strip()}")
        return False
    print(f"  ✓ batch ({len(steps)} steps)")
    return True


def _run_tool(cmd: list) -> subprocess.CompletedProcess:
    """Uruchamia narzędzie lokalnie (nie w Dockerze)."""
    return subprocess.run(cmd, capture_output=True, text=True, cwd=ENGINE_DIR, encoding="utf-8", errors="replace", timeout=60)


# ── queue ─────────────────────────────────────────────────────────────────

def cmd_queue(args):
    qid = args.id
    rdir = PROCESSING_DIR / qid
    rdir.mkdir(parents=True, exist_ok=True)
    path = rdir / "input.md"
    if path.exists() and not args.force:
        print(f"  ✗ {qid} już istnieje w processing/. Użyj --force by nadpisać.")
        sys.exit(1)
    path.write_text(args.task.strip(), encoding='utf-8')
    print(f"  ✓ {qid} → processing/{qid}/input.md")


# ── process ───────────────────────────────────────────────────────────────

def cmd_process(args):
    if args.id:
        _process_one(args.id, rebuild=args.rebuild, suggested_approach=args.suggested_approach or "")
    else:
        tasks = sorted([d for d in PROCESSING_DIR.iterdir() if d.is_dir()
                        and (d / "input.md").exists()
                        and not (d / "result.json").exists()])
        if not tasks:
            print("  Brak zadań oczekujących w processing/.")
            print("__ENGINE_DONE__")
            return
        done = []
        for d in tasks:
            tid = d.name
            print(f"\n{'='*60}\n  ▶ {tid}")
            _process_one(tid, rebuild=args.rebuild)
            done.append(tid)
        print(f"\n  ✓ Przetworzono: {', '.join(done)}")
    print("__ENGINE_DONE__")


def _process_one(tid, rebuild=False, suggested_approach=""):
    _ensure_docker_image(rebuild=rebuild)

    rdir = PROCESSING_DIR / tid
    rdir.mkdir(parents=True, exist_ok=True)

    # Jeśli suggested_approach — czyścimy stare wyniki, zachowując input.md
    if suggested_approach:
        for f in rdir.iterdir():
            if f.name != "input.md":
                if f.is_dir():
                    shutil.rmtree(f)
                else:
                    f.unlink()

    solver_prompt = (
        f"INPUT DIRECTORY: tasks/processing/{tid}/input.md.\n"
        f"OUTPUT DIRECTORY: tasks/processing/{tid}/solution.md"
    )
    if suggested_approach:
        solver_prompt += (
            f"\n\nSUGGESTED APPROACH:\n"
            f"{suggested_approach}\n\n"
            f"Follow the suggested approach closely when solving the problem."
        )

    # ── Pipeline: Solver → Formatter → Visualizer → JSXGraph Builder ───
    print("\n  ─── Pipeline: Solver → Formatter → Visualizer → Builder (1 kontener) ───")
    ok = _docker_run_batch([
        {
            "agent": "solver",
            "prompt": solver_prompt,
            "validate": 
                {
                    "file_exists": "solution.md", 
                    "file_not_empty": "solution.md"
                }
        },
        {
            "agent": "formatter",
            "prompt": f"INPUT DIRECTORY: tasks/processing/{tid}/input.md + tasks/processing/{tid}/solution.md\nOUTPUT DIRECTORY: tasks/processing/{tid}/result.json",
            "validate": {
                "file_exists": "result.json",
                "has_keys": ("result.json", ["task", "solution"])
            }
        },
        {
            "agent": "visualizer",
            "prompt": 
                f"INPUT DIRECTORY: tasks/processing/{tid}/result.json.\n"
                f"OUTPUT DIRECTORY: tasks/processing/{tid}/result.json\n"
                f"CONTEXT: If you create multiple geometry blocks, link them in description (e.g. 'Kontynuacja — ten sam trójkąt co w bloku 1, z dorysowanym okręgiem opisanym').",
        },
        {
            "agent": "jsxgraph-builder",
            "prompt": 
                f"INPUT DIRECTORY: tasks/processing/{tid}/result.json.\n"
                f"OUTPUT DIRECTORY: tasks/processing/{tid}/result.json\n"
                f"CONTEXT: All geometry blocks are part of the same task. Generate consistent JS across blocks — same style, same naming, same boundingbox for related figures.",
            "validate": {
                "is_valid_json": "result.json",
                "all_geo_have_js": "result.json"
            }
        },
        {
            "agent": "json-fixer",
            "prompt": f"INPUT DIRECTORY: tasks/processing/{tid}/result.json.\nOUTPUT DIRECTORY: tasks/processing/{tid}/result.json",
            "validate": {
                "is_valid_json": "result.json"
            }
        }
    ], tid)
    if not ok:
        sys.exit(1)

# ── review ────────────────────────────────────────────────────────────────

def cmd_review(args):
    rdir = PROCESSING_DIR / args.id
    if not rdir.exists():
        print(f"  ✗ Brak tasks/processing/{args.id}/")
        sys.exit(1)
    _show_summary(args.id)


# ── list ──────────────────────────────────────────────────────────────────

def cmd_list(args):
    results = sorted([d for d in PROCESSING_DIR.iterdir() if d.is_dir()])

    if results:
        print(f"  Wyniki ({len(results)}):")
        for d in results:
            ok = (d / "result.json").exists()
            icon = "✓" if ok else "…"
            inp = _read_text(d / "input.md").strip()[:60] if (d / "input.md").exists() else ""
            print(f"    {icon} {d.name}  — {inp}")

    if not results:
        print("  Brak zadań.")


# ── fix ──────────────────────────────────────────────────────────────────

def cmd_fix(args):
    tid = args.id
    rdir = PROCESSING_DIR / tid
    if not rdir.exists():
        print(f"  ✗ Brak tasks/processing/{tid}/")
        sys.exit(1)
    _fix_one(tid)
    print("__ENGINE_DONE__")


def _fix_one(tid):
    _ensure_docker_image()
    rdir = PROCESSING_DIR / tid
    candidates = sorted(rdir.glob("result_with_feedback_*.json"))
    if not candidates:
        print("  ! Brak result_with_feedback_*.json — nie ma czego poprawiać")
        return

    latest = candidates[-1]
    print(f"  ▶ Użyto {latest.name}")

    print("\n  ─── Fixer + Viz-Fixer (batch) ───")
    print("  Poprawia bloki narracyjne → geometryczne (description + kod JSXGraph)")
    ok = _docker_run_batch([
        {
            "agent": "feedback-fixer",
            "prompt": 
                f"INPUT DIRECTORY: tasks/processing/{tid}/{latest.name}. "
                f"OUTPUT DIRECTORY: tasks/processing/{tid}/result.json.",
            "validate": 
                {"is_valid_json": "result.json"}
        },
        {
            "agent": "vizualizer-fixer",
            "prompt": 
                f"Otwórz tasks/processing/{tid}/result.json i popraw bloki type: geometry z polem issue. "
                f"Wygeneruj też kod JSXGraph dla zmienionych bloków. "
                f"Użyj narzędzia Write do zapisu wyniku do tego samego pliku.",
         "validate": {
              "is_valid_json": "result.json",
              "all_geo_have_js": "result.json"
          }},
        {
            "agent": "json-fixer",
            "prompt": f"INPUT DIRECTORY: tasks/processing/{tid}/result.json.\nOUTPUT DIRECTORY: tasks/processing/{tid}/result.json",
            "validate": {
                "is_valid_json": "result.json"
            }
        }
    ], tid)

    if not ok:
        print(f"\n  ✗ Fix nie powiódł się → tasks/processing/{tid}/")
        sys.exit(1)

    # SKIP FOR NOW
    # _docker_run_batch([{"agent": "wiki-checker",
    #     "prompt": f"INPUT: wiki/index.md\nTARGET: tasks/processing/{tid}/result.json"}], tid)

    print(f"\n  ✅ Poprawki wprowadzone → tasks/processing/{tid}/")


def _show_summary(tid):
    rdir = PROCESSING_DIR / tid

    if not rdir.exists():
        print(f"  ? Brak outputu.")
        return

    res = rdir / "result.json"
    if res.exists():
        bd = json.loads(_read_text(res))
        task = bd.get("task", [])
        solution = bd.get("solution", [])
        print(f"  Task: {len(task)} bloków")
        print(f"  Solution: {len(solution)} bloków")

        geo_task = [b for b in task if isinstance(b, dict) and b.get("type") == "geometry"]
        geo_solution = [b for b in solution if isinstance(b, dict) and b.get("type") == "geometry"]
        all_geo = geo_task + geo_solution
        if all_geo:
            print(f"  Bloki geometryczne: {len(all_geo)} (task: {len(geo_task)}, solution: {len(geo_solution)})")
            for i, b in enumerate(all_geo):
                has_js = "tak" if b.get("js") else "nie"
                print(f"    · Wizualizacjia {i + 1} — kod JSXGraph: {has_js}")

    print()


# ── organize ─────────────────────────────────────────────────────────────

def cmd_organize(args):
    _organize(full=args.full)


def _organize(full=False):
    queue_dir = WIKI_DIR / "unprocessed_queue"
    candidates = sorted(queue_dir.glob("*.json"))
    if not candidates:
        print("  Kolejka unprocessed_queue pusta.")
        return

    print(f"\n  ▶ Liczba plików w kolejce: {len(candidates)}")
    _ensure_docker_image()

    print("\n  ─── Wiki Organizer ───")
    print("  Analizuje feedbacki, aktualizuje reguły wiki")
    ok = _docker_run_batch([{
        "agent": "wiki-organizer",
        "prompt": "Przeanalizuj pliki z wiki/unprocessed_queue/ i zaktualizuj wiki zgodnie z instrukcjami."
    }], "organizer")
    if not ok:
        print(f"\n  ✗ Organizer nie powiódł się")
        sys.exit(1)

    if (WIKI_DIR / "log.md").exists():
        print(f"\n  ✅ Wiki zaktualizowana")
    else:
        print(f"\n  ? Organizer nie zapisał log.md")


# ── entry point ─────────────────────────────────────────────────────────

def main():
    p = argparse.ArgumentParser(description="Math Tutor — pipeline rozwiązywania zadań")
    s = p.add_subparsers(dest="command", required=True)

    q = s.add_parser("queue", help="Dodaj zadanie do kolejki")
    q.add_argument("task", help="Treść zadania")
    q.add_argument("--id", required=True, help="Nazwa pliku .md w kolejce")
    q.add_argument("--force", action="store_true")

    r = s.add_parser("process", help="Przetwórz zadania z processing/ (w Dockerze)")
    r.add_argument("--id", help="Tylko to zadanie (bez → wszystkie)")
    r.add_argument("--yes", "-y", action="store_true", help="Auto-akceptuj wszystkie")
    r.add_argument("--rebuild", action="store_true", help="Wymuś rebuild obrazu Docker")
    r.add_argument("--suggested-approach", help="Sugerowane podejście do rozwiązania (dla reprocess)")

    v = s.add_parser("review", help="Pokaż rozwiązanie")
    v.add_argument("--id", required=True)

    f = s.add_parser("fix", help="Popraw istniejące rozwiązanie (Fixer + Wiki Checker)")
    f.add_argument("--id", required=True)

    o = s.add_parser("organize", help="Przetwórz kolejkę feedbacków → aktualizuj reguły wiki")
    o.add_argument("--full", action="store_true", help="Pełna reorganizacja (merge + archive + rebuild)")

    s.add_parser("list", help="Pokaż kolejkę i wyniki")

    args = p.parse_args()
    os.chdir(ENGINE_DIR)

    {
        "queue": cmd_queue,
        "process": cmd_process,
        "review": cmd_review,
        "fix": cmd_fix,
        "organize": cmd_organize,
        "list": cmd_list,
    }[args.command](args)


if __name__ == "__main__":
    main()
