# Trygonometria

Zakłada, że `reference/api-cheatsheet.md` jest już znany.

## Konfiguracja planszy dla okręgu jednostkowego

```js
const board = JXG.JSXGraph.initBoard('jxgbox', {
  boundingbox: [-1.5, 1.5, 1.5, -1.5],
  axis: true, grid: false, keepaspectratio: true   // KONIECZNE -- inaczej okrąg = elipsa
});
```

## Okrąg jednostkowy ze statycznym kątem (zadanie z konkretną wartością kąta)

```js
const O = board.create('point', [0, 0], {name: 'O', fixed: true, size: 1});
const okrag = board.create('circle', [O, 1], {strokeColor: '#333'});

const alfa = Math.PI / 3;   // 60 stopni -- konkretna wartość z treści zadania
const P = board.create('point', [Math.cos(alfa), Math.sin(alfa)], {name: 'P', fixed: true, size: 2});

// Promień OP
board.create('segment', [O, P]);

// Rzuty na osie pokazujące sin/cos jako odcinki
const rzutX = board.create('point', [Math.cos(alfa), 0], {visible: false});
const rzutY = board.create('point', [0, Math.sin(alfa)], {visible: false});
board.create('segment', [P, rzutX], {dash: 2, strokeColor: 'red'});    // pionowy = sin α
board.create('segment', [P, rzutY], {dash: 2, strokeColor: 'blue'});   // poziomy = cos α

board.create('text', [Math.cos(alfa) + 0.1, Math.sin(alfa)/2, '\\sin \\alpha'], {useKatex: true, fontSize: 12});
board.create('text', [Math.cos(alfa)/2, -0.15, '\\cos \\alpha'], {useKatex: true, fontSize: 12});

// Kąt zaznaczony łukiem
const Px = board.create('point', [1, 0], {visible: false});
board.create('angle', [Px, O, P], {name: 'α', radius: 0.3});
```

## Wersja interaktywna z suwakiem kąta (gdy user prosi o interaktywność)

```js
const slider = board.create('slider', [[-1.4, -1.2], [1.4, -1.2], [0, Math.PI/3, 2*Math.PI]], {
  name: 'α'
});
const P = board.create('point', [
  () => Math.cos(slider.Value()),
  () => Math.sin(slider.Value())
], {name: 'P', size: 2});
```

Klucz: gdy punkt ma być zależny od suwaka, współrzędne podaje się jako FUNKCJE (strzałki `() => ...`),
nie jako gotowe liczby -- inaczej punkt nie będzie się aktualizował przy ruchu suwaka.

## Wykres funkcji trygonometrycznej

```js
const board = JXG.JSXGraph.initBoard('jxgbox', {
  boundingbox: [-1, 2, 7, -2], axis: true, grid: true
});
board.create('functiongraph', [(x) => Math.sin(x), -1, 7], {strokeColor: '#3388ff'});

// Ticki na osi X w jednostkach π -- opcjonalnie, jeśli zadanie tego wymaga
board.create('text', [Math.PI, -0.2, '\\pi'], {useKatex: true});
board.create('text', [2*Math.PI, -0.2, '2\\pi'], {useKatex: true});
```

## Tangens -- pamiętaj o asymptotach

```js
board.create('functiongraph', [(x) => Math.tan(x), -Math.PI/2 + 0.05, Math.PI/2 - 0.05]);
```

Tangens ma asymptoty pionowe co `π/2 + kπ` -- zawsze ogranicz `xmin/xmax` funkcji TAK, by nie
przechodzić przez samą asymptotę (jak wyżej, `+0.05`/`-0.05`), inaczej wykres "strzela" do
nieskończoności wizualnie zniekształcając skalę.

## Typowe błędy do unikania

- Brak `keepaspectratio: true` na okręgu jednostkowym.
- Statyczne współrzędne punktu zależnego od suwaka (powinny być funkcjami, nie liczbami).
- Rysowanie tangensa bez ograniczenia przedziału wokół asymptot.
