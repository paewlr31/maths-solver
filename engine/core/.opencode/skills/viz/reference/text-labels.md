# Text & Labels — JSXGraph

Dotyczy wszystkich elementów `board.create('text', ...)` w kodzie JSXGraph.

## useKatex: true — WSZYSTKIE teksty

Każdy element `text` MUSI mieć `useKatex: true`. Bez wyjątku.

```js
// ✅ Poprawnie
board.create('text', [0.7, -1.3, 'A=(1,-1)'], { useKatex: true });

// ❌ Niepoprawnie — brak useKatex (label nie będzie spójny stylistycznie)
board.create('text', [0.7, -1.3, 'A=(1,-1)'], { fontSize: 11 });
```

## Delimitory — NIE używaj $...$ w useKatex

JSXGraph przekazuje string do `katex.renderToString()` — czysty LaTeX, bez delimiterów.

```js
// ❌ $ zostanie wyrenderowane jako znak
board.create('text', [2, 3, '$\\frac{a}{b}$'], { useKatex: true });

// ✅ czysty LaTeX
board.create('text', [2, 3, '\\frac{a}{b}'], { useKatex: true });
```

Mieszany tekst: `\\text{Pole} = 25` (wszystko idzie do KaTeX jako jeden wzór).

## Pole `name` vs osobny element text

Pole `name` w punktach NIE wspiera LaTeX — używa zwykłych liter:

```js
// name — tylko proste litery
const S = board.create('midpoint', [A, B], { name: 'S', fixed: true });

// Indeks dolny w osobnym tekście
board.create('text', [x, y, 'S_{AB}=\\left(\\frac52,-\\frac12\\right)'], { useKatex: true });
```

Konwencja: `name: 'A'`, `name: 'B'`, `name: 'C'`, `name: 'S'`, `name: 'O'`.

## Anchor

- Używaj `anchorX` / `anchorY` z wartościami `'left'`, `'middle'`, `'right'`, `'top'`, `'bottom'`
- **NIGDY** `{ anchor: 'middle' }` — `anchor` (bez X/Y) przyjmuje referencję do istniejącego elementu JSXGraph (punktu), a nie string. To spowoduje `TypeError: this.element.addChild is not a function`.

```js
// ❌ Niepoprawnie
board.create('text', [2, 3, 'ABC'], { anchor: 'middle' });

// ✅ Poprawnie — wyśrodkowany
board.create('text', [2, 3, 'ABC'], { anchorX: 'middle', anchorY: 'middle' });

// ✅ Poprawnie — domyślne wyrównanie
board.create('text', [2, 3, 'ABC']);
```

## Dynamiczne etykiety punktów

Nie wpisuj współrzędnych ręcznie — używaj funkcji JSXGraph. Dzięki temu zmiana punktu automatycznie aktualizuje etykietę.

```js
// ❌ ręcznie (zepsuje się gdy zmienisz punkt)
board.create('text', [0.7, -1.3, 'A=(1,-1)'], { useKatex: true });

// ✅ dynamicznie z obiektu punktu
board.create('text', [
  () => A.X() + 0.3,
  () => A.Y() - 0.2,
  () => `A=\\left(${A.X()},${A.Y()}\\right)`
], { useKatex: true });
```

## Struktura kodu

Grupuj kod komentarzami sekcyjnymi — sekcje dopasuj do zadania:

```js
// =======================
// Punkty
// =======================

// =======================
// [sekcja zależna od typu zadania]
// =======================
```

Przykładowe sekcje w zależności od domeny:
- **planimetria**: `Odcinki i boki`, `Elementy pomocnicze (symetralne, dwusieczne)`, `Opisy i etykiety`
- **stereometria**: `Ściany`, `Krawędzie`, `Widoczność (linie przerywane)`
- **wykresy funkcji**: `Funkcja`, `Styczna`, `Punkty charakterystyczne`
- **statystyka**: `Dane`, `Osie`, `Słupki / wykres`
