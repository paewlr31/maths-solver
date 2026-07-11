# jsxgraph-viz -- skill dla opencode

Skill generujący kod JSXGraph (fragmenty JS) do wizualizacji zadań matematycznych: planimetria,
stereometria, wykresy funkcji, trygonometria, statystyka.

`SKILL.md` to plik wejściowy czytany przez agenta -- to on, nie ten README, steruje zachowaniem AI.
Ten README jest tylko dla Ciebie (człowieka).

## Instalacja

Skopiuj cały folder `jsxgraph-viz/` do jednej z lokalizacji, które skanuje opencode:

```
# w konkretnym projekcie (zalecane, łatwo wersjonować w git):
twoj-projekt/.opencode/skills/jsxgraph-viz/

# globalnie, dla wszystkich projektów:
~/.config/opencode/skills/jsxgraph-viz/

# alternatywnie (kompatybilność z Claude Code):
twoj-projekt/.claude/skills/jsxgraph-viz/
```

Struktura musi zostać zachowana dokładnie tak (nazwa folderu = `name` z frontmatter w SKILL.md):

```
jsxgraph-viz/
├── SKILL.md
├── reference/
│   ├── api-cheatsheet.md
│   ├── planimetria.md
│   ├── stereometria.md
│   ├── wykresy-funkcji.md
│   ├── trygonometria.md
│   └── statystyka.md
└── examples/
    ├── trojkat-z-okregiem-opisanym.js
    ├── przekroj-ostroslupa-rzut-ukosny.js
    ├── parabola-styczna.js
    ├── okrag-jednostkowy-kat.js
    └── histogram-ocen.js
```

## Użycie

W sesji opencode po prostu opisz zadanie, np.:

> Narysuj trójkąt wpisany w okrąg z zaznaczonym kątem wpisanym.
> Pokaż przekrój ostrosłupa płaszczyzną przez przekątną podstawy.
> Wykres funkcji f(x) = x^2 - 4x + 3 ze styczną w punkcie x=1.

Agent sam wykryje skill (po opisie w `description`), wczyta odpowiednie pliki z `reference/` i
zwróci gotowy fragment JS do wklejenia na stronę zawierającą JSXGraph (patrz CDN w SKILL.md).

## Rozbudowa

- Dodaj nowy plik w `reference/` dla nowej domeny (np. `kombinatoryka.md`) i dopisz wiersz w tabeli
  routingu w `SKILL.md`.
- Dodaj nowy przykład w `examples/` -- agent sam go znajdzie i potraktuje jako wzorzec.
- Możesz dodać `validate.js` w przyszłości jeśli zechcesz automatycznie sprawdzać składnię
  generowanego kodu przed zwróceniem (`node --check`) -- obecnie nie jest to wymagane.
