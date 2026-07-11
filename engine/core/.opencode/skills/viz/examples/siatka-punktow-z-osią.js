// PRZYKŁAD: siatka 9x9 punktów z osiami i wyróżnionymi punktami
// Wymaga: <div id="jxgbox" class="jxgbox" style="width:500px; height:500px;"></div>
// oraz wczytanej biblioteki JSXGraph (patrz SKILL.md -> sekcja CDN)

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

board.create('grid', {
  gridX: { ticksDistance: 1 },
  gridY: { ticksDistance: 1 }
});

// Wszystkie 81 punktów — szare kropki
const points = [];
for (let a = 1; a <= 9; a++) {
  for (let b = 1; b <= 9; b++) {
    points.push(
      board.create('point', [a, b], {
        size: 2,
        fixed: true,
        withLabel: false,
        color: '#bbbbbb'
      })
    );
  }
}

// Cztery punkty sprzyjające — wyróżnione
[[3,8], [4,6], [6,4], [8,3]].forEach(([a, b]) => {
  board.create('point', [a, b], {
    size: 8,
    fixed: true,
    name: `(${a},${b})`,
    color: '#cc0000',
    label: { offset: [14, -10] }
  });
});

// Legenda
board.create('text', [1.5, 9.3, 'wszystkie pary (81 wyników)'], {
  fontSize: 11, color: '#888'
});
board.create('text', [1.5, 8.7, 'iloczyn = 24 (zdarzenie A)'], {
  fontSize: 11, color: '#cc0000'
});
