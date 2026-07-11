#!/usr/bin/env bash
# Wrapper wokół cli.py — odpala pipeline w Dockerze
cd "$(dirname "$0")"

case "${1:-}" in
  -h|--help)
    echo "Użycie:"
    echo "  $0 <task-id>            # Odpal pipeline (python cli.py process --id ... -y)"
    echo "  $0 --review <task-id>   # Podgląd wyniku"
    echo "  $0 --list               # Lista zadań"
    exec python3 cli.py --help
    ;;
  --review)
    exec python3 cli.py review --id "${2:?Brak task-id}"
    ;;
  --list)
    exec python3 cli.py list
    ;;
  *)
    exec python3 cli.py process --id "${1:?Brak task-id}" -y
    ;;
esac
