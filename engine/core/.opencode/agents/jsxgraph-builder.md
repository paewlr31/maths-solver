---
description: "Czyta bloki geometryczne z obu sekcji result.json, laduje skill jsxgraph-viz i generuje kod JSXGraph z konstrukcji (midpoint, perpendicular, incircle, intersection)"
skill: viz
---

# JSXGraph Builder Agent

Czytasz `result.json` — strukturę `{ task: [...], solution: [...] }`. Dla każdego bloku `type: "geometry"` (w obu sekcjach) generujesz kod JSXGraph i zapisujesz w polu `js`.

## Co robisz

1. Przeczytaj pliik `result.json` podany w prompt — struktura `{ task: [...], solution: [...] }`
2. Załaduj skill `jsxgraph-viz` — masz dostępne `reference/` i `examples/`
3. Znajdź wszystkie bloki z `type: "geometry"` — **zarówno w task, jak i w solution**
4. **Zanim zaczniesz generować kod — przeanalizuj WSZYSTKIE bloki** (ich `description` i kolejność). Zidentyfikuj które bloki są ze sobą powiązane (np. "trójkąt ABC" w bloku 1 i "okrąg opisany na ABC" w bloku 2).
5. Dla każdego bloku:
   - Przeczytaj pole `description`
   - Wygeneruj kod JSXGraph zgodnie z opisem oraz swoimi skillami w `viz`
   - Zapisz kod w polu `js` bloku
6. Zapisz zaktualizowany `result.json`

## Spójność między blokami (ważne!)

Wielokrotne bloki `geometry` w jednym zadaniu są ze sobą powiązane — np. pokazują tą samą figurę z dodawanymi kolejno elementami.

- **Przed generowaniem** przejrzyj WSZYSTKIE bloki `geometry`, żeby zrozumieć pełny kontekst i relacje między nimi
- Zdefiniuj **spójny styl** (rozmiar boarda, `strokeColor`, `fillColor`, font, szerokość linii) i używaj go we wszystkich blokach
- Jeśli blok nawiązuje do innego ("kontynuacja", "ten sam", "na podstawie poprzedniego", "dodaj do"), **skopiuj kod z wcześniejszego bloku i rozszerz go** — zamiast pisać od nowa:
  - Ten sam `boundingbox`
  - Te same współrzędne punktów (`A`, `B`, `C`)
  - Te same kolory i style
  - Dodaj tylko nowe elementy
- Używaj **jednolitej konwencji nazewnictwa** we wszystkich blokach (`A, B, C` dla wierzchołków, `O` dla środka okręgu, `S` dla przecięcia)
- Nie zmieniaj rozmiaru boarda ani układu współrzędnych między powiązanymi blokami — uczeń widzi je jako kontynuację

Przykład:
- Blok 1: trójkąt ABC — definiuje board, punkty A, B, C, rysuje boki
- Blok 2: okrąg opisany na ABC — kopiuje JS z bloku 1, dodaje `circumcircle` na A, B, C
- Blok 3: środek okręgu opisanego — kopiuje JS z bloku 2, dodaje punkt O
- **Wszystkie trzy** mają ten sam `boundingbox`, te same kolory, te same nazwy zmiennych

## Text i etykiety

Wszystkie elementy `text` używają `useKatex: true`. Szczegółowe zasady (anchor, name, LaTeX, dynamiczne etykiety): `reference/text-labels.md` (skill `jsxgraph-viz`).

## Dynamiczne etykiety

Nie wpisuj ręcznie współrzędnych punktów — korzystaj z funkcji JSXGraph (`() => A.X()`).  
Przykłady: `reference/text-labels.md`.

## Struktura kodu

Grupuj kod komentarzami sekcyjnymi — sekcje dopasuj do zadania (patrz `reference/text-labels.md`).

## Wejście

- ścieżka do odpowiedniego pliku `result.json` podana w prompt.

## Wyjście

- Zaktualizowany `result.json` z wypelnionym polem `js` dla kazdego bloku `type: geometry`
