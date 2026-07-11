#!/usr/bin/env python3
"""Runner dla batcha agentów w jednym kontenerze.
Użycie: python3 _batch.py <tid>
Czyta _batch_input_{tid}.json, wykonuje sekwencyjnie opencode run --agent ..."""
import subprocess, sys, json, re
from pathlib import Path

TASKS = Path("/workspace/tasks")

_ANSI_RE = re.compile(r'\x1b\[[0-9;]*[a-zA-Z]')

def _strip_ansi(s: str) -> str:
    return _ANSI_RE.sub('', s)

def _validate(step_name, checks, rdir) -> bool:
    ok = True
    for check_name, arg in checks.items():
        if check_name == "file_exists":
            if not (rdir / arg).exists():
                print(f"  ✗ {step_name}: brak {arg}"); sys.exit(1)
        elif check_name == "file_not_empty":
            if (rdir / arg).stat().st_size == 0:
                print(f"  ✗ {step_name}: {arg} jest pusty"); sys.exit(1)
        elif check_name == "is_valid_json":
            try:
                json.loads((rdir / arg).read_text())
            except (FileNotFoundError, json.JSONDecodeError):
                print(f"  ⚠ {step_name}: {arg} nie jest poprawnym JSON"); ok = False
        elif check_name == "has_keys":
            path, keys = arg
            try:
                data = json.loads((rdir / path).read_text())
                for k in keys:
                    if k not in data:
                        print(f"  ⚠ {step_name}: brak klucza '{k}' w {path}"); ok = False
            except (FileNotFoundError, json.JSONDecodeError):
                print(f"  ⚠ {step_name}: {path} nie jest poprawnym JSON"); ok = False
        elif check_name == "all_geo_have_js":
            try:
                data = json.loads((rdir / arg).read_text())
                for section in ["task", "solution"]:
                    for b in data.get(section, []):
                        if isinstance(b, dict) and b.get("type") == "geometry" and not b.get("js"):
                            print(f"  ⚠ {step_name}: blok geometryczny w {section} nie ma kodu JS"); ok = False
            except (FileNotFoundError, json.JSONDecodeError):
                print(f"  ⚠ {step_name}: {arg} nie jest poprawnym JSON"); ok = False
    if ok:
        print(f"  ✓ {step_name}: validate OK")
    return ok

def main():
    tid = sys.argv[1]
    inp = json.loads((TASKS / f"_batch_input_{tid}.json").read_text(encoding='utf-8'))
    log_path = TASKS / "processing" / tid / "engine.log"
    rdir = TASKS / "processing" / tid

    for s in inp["steps"]:
        print(f"\n--- {s['agent']} ---", flush=True)
        proc = subprocess.Popen(
            ["opencode", "run", "--agent", s["agent"], s["prompt"]],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True
        )
        stdout_lines: list[str] = []
        for line in iter(proc.stdout.readline, ''):
            if not line: break
            clean = _strip_ansi(line)
            sys.stdout.write(clean); sys.stdout.flush()
            stdout_lines.append(clean)
        proc.wait(timeout=300)
        with open(log_path, "a") as f:
            f.write(f"\n## agent={s['agent']}\nOUTPUT:\n{''.join(stdout_lines)}\n")
        if proc.returncode != 0:
            print(f"FAILED: {s['agent']} exit={proc.returncode}", file=sys.stderr)
            sys.exit(proc.returncode)
        print(f"OK: {s['agent']}", flush=True)
        if s.get("validate"):
            if not _validate(s["agent"], s["validate"], rdir):
                print(f"  ⚠ {s['agent']}: walidacja wykryła problemy (ale kontynuuję)")

if __name__ == "__main__":
    main()
