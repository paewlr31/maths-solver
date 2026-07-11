# Proces odpalania zadań (Engine)

## Struktura

```
tasks/
├── queue/          ← wrzucasz .md z treścią
│   └── trojkat-6-8.md
├── results/        ← output per zadanie
│   └── trojkat-6-8/
│       ├── input.md
│       ├── output/
│       ├── artifact.json
│       └── verification.json
└── processed/      ← .md przeniesione po udanym procesie
```

## Workflow

Pipeline leci w izolowanym kontenerze Docker.

### Sposób 1 — docker-run.sh (skrót)

```bash
cd engine

cat > tasks/queue/moje-zadanie.md << 'EOF'
Treść zadania...
EOF

./docker-run.sh moje-zadanie
./docker-run.sh --review moje-zadanie
```

### Sposób 2 — cli.py (więcej opcji)

```bash
cd engine

# dodaj do kolejki
python cli.py queue "Treść..." --id moje-zadanie

# przetwórz (w Dockerze)
python cli.py process --id moje-zadanie

# podgląd
python cli.py review --id moje-zadanie
python cli.py list
```

## Pipeline

Solver → Verifier(pętla) → Reviewer → Composer → Parallel Review(Clarity+Correctness) → Wiki update.
