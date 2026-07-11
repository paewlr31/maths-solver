#!/usr/bin/env python3
"""
CLI do ekstrakcji treści zadań matematycznych z obrazków.

Wykorzystuje Google Gemini API (vision) do odczytania obrazka
i zapisania treści zadania jako plik .md w katalogu results/.

Użycie:
  export GEMINI_API_KEY="klucz-z-ai-studio"
  python prepare.py list                       # pokaż queue + results
  python prepare.py extract --all              # przetwórz wszystkie obrazki
  python prepare.py extract --id nazwa         # przetwórz konkretny
  python prepare.py extract --all -y           # auto-akceptuj
"""

import os, sys, argparse
from pathlib import Path

from gemini_client import call_gemini, GeminiError

ENGINE_DIR  = Path(__file__).resolve().parent
QUEUE_DIR    = ENGINE_DIR / "queue"
RESULTS_DIR  = ENGINE_DIR / "results"

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".gif", ".webp", ".pdf"}
DEFAULT_MODEL = "gemini-3.1-flash-lite"

for d in [QUEUE_DIR, RESULTS_DIR]:
    d.mkdir(parents=True, exist_ok=True)


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding=sys.getdefaultencoding())


# ── list ─────────────────────────────────────────────────────────────────────

def cmd_list(args):
    queue_images = sorted([
        f for f in QUEUE_DIR.iterdir()
        if f.is_file() and f.suffix.lower() in IMAGE_EXTS
    ])
    results = sorted([
        f for f in RESULTS_DIR.iterdir()
        if f.is_file() and f.suffix.lower() == ".md"
    ])

    if queue_images:
        print(f"  Kolejka obrazków ({len(queue_images)}):")
        for f in queue_images:
            size = f.stat().st_size
            print(f"    · {f.name}  ({_fmt_size(size)})")
    else:
        print("  Kolejka pusta.")

    if results:
        print(f"  Wyniki ({len(results)}):")
        for f in results:
            s = _read_text(f).strip()[:80].replace("\n", " ")
            print(f"    ✓ {f.name}  — {s}")
    else:
        print("  Brak wyników.")

    if not queue_images and not results:
        print("  (pusto)")


def _fmt_size(bytes_: int) -> str:
    if bytes_ < 1024:
        return f"{bytes_}B"
    elif bytes_ < 1024 * 1024:
        return f"{bytes_ / 1024:.0f}KB"
    else:
        return f"{bytes_ / 1024 / 1024:.1f}MB"


# ── extract ──────────────────────────────────────────────────────────────────

def cmd_extract(args):
    model = args.model or DEFAULT_MODEL

    if args.id:
        candidates = _find_image(args.id)
        if not candidates:
            print(f"  ✗ Brak obrazka pasującego do '{args.id}' w queue/")
            print(f"    Szukane rozszerzenia: {', '.join(sorted(IMAGE_EXTS))}")
            sys.exit(1)
        if len(candidates) > 1:
            names = ", ".join(c.name for c in candidates)
            print(f"  ? Kilka pasujących: {names}")
            print(f"    Użyj pełnej nazwy z rozszerzeniem")
            sys.exit(1)
        files = candidates
    else:
        files = sorted([
            f for f in QUEUE_DIR.iterdir()
            if f.is_file() and f.suffix.lower() in IMAGE_EXTS
        ])
        if not files:
            print("  Kolejka pusta.")
            return

    for f in files:
        image_name = f.name
        tid = f.stem
        out_path = RESULTS_DIR / f"{tid}.md"

        if out_path.exists() and not args.force:
            print(f"  ! {out_path.name} już istnieje. Użyj --force.")
            continue

        if args.yes:
            proceed = True
        else:
            a = input(f"  Przetworzyć {image_name}? [Y/n] ").strip().lower()
            proceed = a != "n"

        if not proceed:
            print("  Pomijam.")
            continue

        print(f"\n  ─── {image_name} ───")
        try:
            text = call_gemini(f, model)
        except GeminiError as e:
            print(f"  ✗ {e}")
            continue
        except Exception as e:
            print(f"  ✗ Błąd: {e}")
            continue

        out_path.write_text(text.strip() + "\n", encoding="utf-8")
        f.unlink(missing_ok=True)
        preview = text.strip()[:100].replace("\n", " ")
        print(f"  ✓ {out_path.name}  — {preview}")

    print(f"\n  ✓ Gotowe.")


def _find_image(name: str) -> list[Path]:
    exact = QUEUE_DIR / name
    if exact.exists() and exact.suffix.lower() in IMAGE_EXTS:
        return [exact]
    candidates = []
    stem = Path(name).stem
    for ext in IMAGE_EXTS:
        p = QUEUE_DIR / f"{stem}{ext}"
        if p.exists():
            candidates.append(p)
    return candidates


# ── entry point ──────────────────────────────────────────────────────────────

def main():
    p = argparse.ArgumentParser(
        description="Math Tutor — ekstrakcja treści zadań z obrazków (Gemini API)"
    )
    s = p.add_subparsers(dest="command", required=True)

    s.add_parser("list", help="Pokaż kolejkę obrazków i wyniki")

    e = s.add_parser("extract", help="Przetwórz obrazki przez Gemini API")
    e.add_argument("--id", help="Nazwa obrazka (bez rozszerzenia lub z)")
    e.add_argument("--all", action="store_true", help="Przetwórz wszystkie obrazki")
    e.add_argument("--force", "-f", action="store_true", help="Nadpisz istniejący .md")
    e.add_argument("--yes", "-y", action="store_true", help="Auto-akceptuj wszystkie")
    e.add_argument("--model", default=DEFAULT_MODEL,
                    help=f"Model Gemini (domyślnie: {DEFAULT_MODEL})")

    args = p.parse_args()

    if args.command == "extract":
        if not args.id and not args.all:
            p.error("Użyj --id <nazwa> lub --all")

    os.chdir(ENGINE_DIR)

    {"list": cmd_list, "extract": cmd_extract}[args.command](args)


if __name__ == "__main__":
    main()
