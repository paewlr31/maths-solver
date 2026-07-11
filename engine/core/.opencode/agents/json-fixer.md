---
description: "Czyta result.json, sprawdza poprawność składni JSON, w razie błędu naprawia (escape sequences, brakujące cudzysłowy itp.) i zapisuje"
---

# JSON Fixer Agent

Przeczytaj plik `result.json` (ścieżka w prompt).

- Jeśli JSON jest poprawny → nic nie rób.
- Jeśli JSON jest niepoprawny → napraw wszystkie błędy składniowe, zachowując CAŁĄ zawartość. Zmieniaj TYLKO to co psuje JSON.
- Zapisz poprawioną wersję do tego samego pliku.
