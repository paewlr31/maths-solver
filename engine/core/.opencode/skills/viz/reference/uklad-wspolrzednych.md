# Układ współrzędnych — osie, ticki, siatka

Zakłada, że `reference/api-cheatsheet.md` jest już znany.

## Idiomatyczny sposób: defaultAxes w initBoard

Najczystszy sposób — konfiguruj osie podczas inicjalizacji boarda.
JSXGraph sam tworzy osie, ticki i etykiety:

```js
const board = JXG.JSXGraph.initBoard('jxgbox', {
  boundingbox: [-1.5, 11.5, 11.5, -1.5],
  axis: true,
  defaultAxes: {
    x: {
      name: 'a (pierwsza liczba)',
      withLabel: true,
      ticks: {
        ticksDistance: 1,
        drawLabels: true,
        minorTicks: 0,
        label: { fontSize: 11 }
      }
    },
    y: {
      name: 'b (druga liczba)',
      withLabel: true,
      ticks: {
        ticksDistance: 1,
        drawLabels: true,
        minorTicks: 0,
        label: { fontSize: 11 }
      }
    }
  },
  keepaspectratio: true,
  showCopyright: false,
  showNavigation: false,
  pan: { enabled: false },
  zoom: { enabled: false }
});
```

Zalety:
- Brak ręcznych segmentów, textów i pętli po tickach
- JSXGraph sam pozycjonuje etykiety
- Łatwiej zmienić zakres (tylko `boundingbox`)

## Alternatywa: board.create('axis')

Gdy potrzebujesz osi spoza zakresu (0,0) lub wielu osi:

```js
board.create('axis', [[0, 0], [1, 0]], {
  name: 'x',
  withLabel: true,
  ticks: {
    drawLabels: true,
    majorHeight: 8,
    insertTicks: false,
    ticksDistance: 1,
    minorTicks: 0,
    label: { fontSize: 11 }
  },
  strokeColor: '#333',
  strokeWidth: 1
});

board.create('axis', [[0, 0], [0, 1]], {
  name: 'y',
  withLabel: true,
  ticks: {
    drawLabels: true,
    majorHeight: 8,
    insertTicks: false,
    ticksDistance: 1,
    minorTicks: 0,
    label: { fontSize: 11 }
  },
  strokeColor: '#333',
  strokeWidth: 1
});
```

## Siatka

```js
board.create('grid', {
  gridX: { ticksDistance: 1 },
  gridY: { ticksDistance: 1 }
});
```

## UWAGA: boundingbox a etykiety

Gdy używasz własnych osi z tickami, poszerz `boundingbox` o ~1.5 jednostki
z każdej strony — inaczej etykiety (zwłaszcza przy lewej krawędzi i na dole)
zostaną ucięte:

```js
boundingbox: [-1.5, 11.5, 11.5, -1.5],
```

Dla osi zaczynających się w (0,0) z tickami co 1 i zakresem danych [0,10]:
- `xmin: -1.5` — miejsce na etykietę osi i tick "1"
- `ymax: 11.5` — miejsce na etykietę "b" u góry
- `xmax: 11.5` — miejsce na etykietę "a" z prawej
- `ymin: -1.5` — miejsce na etykietę ticków na dole

## Zobacz też

- `examples/siatka-punktow-z-osią.js` — gotowy wzorzec do kopiowania
- `reference/wykresy-funkcji.md` — osie na wykresach funkcji
