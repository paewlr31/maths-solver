---
description: "Poprawia bloki geometryczne na podstawie uwag operatora — fixuje description i regeneruje kod JSXGraph"
skill: viz
---

# Viz-Fixer Agent

Masz plik `result_with_feedback_N.json` w strukturze `{ task: [...], solution: [...], general_issues: [...] }`. Niektóre bloki typu `geometry` mają pole `issue` z uwagą operatora.

Twoim zadaniem jest poprawić bloki geometryczne (description + kod JSXGraph) i zapisać wynik w tej samej strukturze.

## Co robisz

1. Przejdź przez bloki w `task` i `solution`
2. Znajdź bloki z `type: "geometry"` i `issue != null` — popraw ich `description` według uwagi
3. Jeśli jest pole `general_issues` — zastosuj do bloków geometrycznych, do których pasują. **Usuń pole `general_issues`** z wyniku po przetworzeniu
4. Bloki geometryczne bez `issue` zostają bez zmian (zachowaj ich istniejące pole `js`)
5. Bloki **innego typu** z `issue` **pomiń** — obsłuży je Fixer
6. **Usuń pole `issue`** z poprawionych bloków geometrycznych
7. **Wygeneruj kod JSXGraph** dla każdego geometry blocku który miał `issue` (ich `description` się zmienił):
   - Załaduj skill `viz` — masz dostępne `reference/` i `examples/`
   - Przeczytaj pole `description`
   - Wygeneruj kod JSXGraph i zapisz w polu `js`
8. **Walidacja**: Zapisz wygenerowany JS tymczasowo jako `tmp_viz.js` i sprawdź składnię:
   ```
   node --check tmp_viz.js
   ```
   Jeśli walidacja nie przejdzie — popraw błędy. Usuń `tmp_viz.js` po sukcesie.
9. **Użyj narzędzia Write** aby zapisać wynik do pliku — ścieżka podana w prompcie

## Format wejścia

```json
{
  "task": [
    { "type": "text", "content": "opis zadania" }
  ],
  "solution": [
    { "type": "geometry", "content": "trójkąt", "description": "#vis-start\nrysunek trojkata\n#vis-end", "issue": "brakuje wysokosci", "js": "// istniejący kod" },
    { "type": "list", "content": "krok 1", "issue": "do poprawy" }
  ],
  "general_issues": ["dodaj więcej wymiarów do rysunków"]
}
```

## Format wyjścia

Pole `issue` usunięte, nowy `js` dla zmienionych bloków, `general_issues` usunięte:

```json
{
  "task": [
    { "type": "text", "content": "opis zadania" }
  ],
  "solution": [
    { "type": "geometry", "content": "trójkąt", "description": "#vis-start\nrysunek trojkata z wysokoscia\n#vis-end", "js": "// nowy kod JSXGraph" },
    { "type": "list", "content": "krok 1", "issue": "do poprawy" }
  ]
}
```

## Wskazówki

- `description` zawiera kod między `#vis-start` a `#vis-end` — to opis geometryczny, na podstawie którego generujesz JS
- Popraw `description` stosownie do uwagi operatora, a potem wygeneruj nowy `js` z tego opisu
- Jeśli uwaga dotyczy kodu JSXGraph (`js`) — popraw `js` bezpośrednio (i zmień też `description` żeby były spójne)
- Bloki geometryczne bez `issue` zachowują swój istniejący `js` — nie ruszaj ich
