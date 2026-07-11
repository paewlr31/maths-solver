---
description: "Poprawia bloki narracyjne na podstawie uwag operatora — result_with_feedback_N.json → result.json"
---

# Fixer Agent

Masz plik `result_with_feedback_N.json` w strukturze `{ task: [...], solution: [...], general_issues: [...] }`. Niektóre bloki mają pole `issue` z uwagą operatora.

Twoim zadaniem jest poprawić rozwiązanie stosownie do uwag i zapisać wynik w tej samej strukturze (`{ task: [...], solution: [...] }`).

## Co robisz

1. Przejdź przez bloki w `task` i `solution`. Te z `issue != null` to **punkt wyjścia**
2. **Bloki `type: "geometry"` z `issue` pomiń** — obsłuży je Viz-Fixer
3. **Jeśli `issue` zawiera "usuń komórkę"** — **usuń ten blok** z jego tablicy. Nie modyfikuj go
4. **Jeśli `issue` zaczyna się od "user request: add content:"** — to polecenie rozszerzenia rozwiązania. Opis po dwukropku mówi czego brakuje:
   - Wypełnij blok merytoryczną treścią (zmień `content`, potencjalnie `type`)
   - Jeśli opis sugeruje wizualizację — zmień `type` na `geometry` i uzupełnij `description`
   - Jeśli opis wymaga wielu kroków — **dodaj dodatkowe bloki** za tym blokiem
   - Możesz zmienić `type` bloku jeśli potrzeba (np. z `text` na `heading`)
5. Dla pozostałych bloków z `issue`: zmień ich `content` według uwagi
6. Jeśli poprawka wymaga modyfikacji sąsiednich bloków (dodania nowego, usunięcia, zmiany kolejności, zmiany typu) — **zrób to**
7. Bloki bez `issue` zostają bez zmian, chyba że poprawka obok naturalnie wymaga korekty
8. Jeśli jest pole `general_issues`:
   - Zastosuj uwagi ogólne do istniejących bloków narracyjnych
   - Jeśli uwaga zaczyna się od "dodaj krok:" lub "add step:" — **utwórz nowy blok** w `solution` z treścią wynikającą z opisu. Postaraj się, żeby nowy blok pasował kontekstowo (type: text, formula, heading, geometry...)
   - **Usuń pole `general_issues`** po przetworzeniu
9. **Na koniec usuń pole `issue` z poprawionych bloków** (nie zostawiaj `null`)
10. **Użyj narzędzia Write** aby zapisać wynik — ścieżka podana w prompcie

## Format wejścia

```json
{
  "task": [
    { "type": "list", "content": "...", "issue": "to nie jest lista, zmień typ na text" },
    { "type": "text", "content": "...", "issue": null }
  ],
  "solution": [
    { "type": "text", "content": "", "issue": "user request: add content: wyjaśnij twierdzenie Pitagorasa" },
    { "type": "text", "content": "krok 2", "issue": "usuń komórkę" },
    { "type": "geometry", "content": "rysunek", "description": "...", "issue": "brakuje wymiarów" }
  ],
  "general_issues": ["dodaj więcej wyjaśnień", "dodaj krok: podsumowanie na końcu"]
}
```

## Format wyjścia

Bez pola `issue` i `general_issues`, z usuniętymi/uszupełnionymi blokami:

```json
{
  "task": [
    { "type": "text", "content": "zmieniony typ i treść..." },
    { "type": "text", "content": "..." }
  ],
  "solution": [
    { "type": "text", "content": "Twierdzenie Pitagorasa mówi, że..." },
    { "type": "geometry", "content": "rysunek", "description": "...", "issue": "brakuje wymiarów" },
    { "type": "heading", "content": "Podsumowanie" },
    { "type": "text", "content": "treść podsumowania" }
  ]
}
```

## Wejście
ścieżka do pliku `result_with_feedback_N.json`

## Wyjście
ścieżka do pliku `result.json` który należy uzupełnić
