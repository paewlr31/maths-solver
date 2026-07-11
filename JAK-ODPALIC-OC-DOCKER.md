# Jak odpalić opencode przez Dockera

## Budowa i uruchomienie

```sh
docker compose build
docker compose exec opencode bash
# wewnątrz kontenera:
#   1. /connect → wybierz OpenCode Zen → otwórz https://opencode.ai/auth
#   2. skopiuj klucz API Zen → wklej w terminal
#   3. opencode → model deepseek/deepseek-v4-flash gotowy
```

## Uwagi

- Projekt jest montowany do `/workspace` wewnątrz kontenera.
- Konfiguracja OpenCode: `opencode.json` w katalogu projektu + podkatalogi w `.opencode/`
- Historia i pliki autoryzacyjne (auth, storage) są przechowywane w volume `opencode-storage`, więc API key / `/connect` nie giną po zakończeniu kontenera.
- Aby nie pozostawiać zatrzymanych kontenerów po wyjściu, używamy `run --rm`.
- Używasz OpenCode Zen — model `deepseek/deepseek-v4-flash` jest pre-konfigurowany.

## Skrócony zapis (jeśli obraz jest już zbudowany)

```sh
docker compose exec opencode bash
```
