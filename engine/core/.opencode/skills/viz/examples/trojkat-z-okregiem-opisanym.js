// PRZYKŁAD: trójkąt ABC z okręgiem opisanym i zaznaczonym kątem wpisanym
// Wymaga: <div id="jxgbox" class="jxgbox" style="width:500px; height:500px;"></div>
// oraz wczytanej biblioteki JSXGraph (patrz SKILL.md -> sekcja CDN)

const board = JXG.JSXGraph.initBoard('jxgbox', {
  boundingbox: [-2, 6, 8, -2],
  axis: false, grid: false, keepaspectratio: true,
  showCopyright: false, showNavigation: false
});

const A = board.create('point', [0, 0], {name: 'A', fixed: true, size: 2});
const B = board.create('point', [6, 0], {name: 'B', fixed: true, size: 2});
const C = board.create('point', [2, 4], {name: 'C', fixed: true, size: 2});

board.create('polygon', [A, B, C], {
  fillColor: '#3388ff', fillOpacity: 0.08, vertices: {visible: false}, borders: {strokeWidth: 2}
});

// Okrąg opisany -- gotowy element, nie liczymy ręcznie środka/promienia
const opisany = board.create('circumcircle', [A, B, C], {strokeColor: '#888', dash: 1});
const O = board.create('circumcenter', [A, B, C], {name: 'O', size: 2, strokeColor: '#888'});

// Kąt wpisany przy wierzchołku C
board.create('angle', [A, C, B], {name: 'γ', radius: 0.6, fillColor: '#ff9900', fillOpacity: 0.3});

// Długości boków jako etykiety
board.create('text', [(A.X()+B.X())/2, (A.Y()+B.Y())/2 - 0.4, () => A.Dist(B).toFixed(2)]);
board.create('text', [(B.X()+C.X())/2 + 0.2, (B.Y()+C.Y())/2, () => B.Dist(C).toFixed(2)]);
board.create('text', [(A.X()+C.X())/2 - 0.4, (A.Y()+C.Y())/2, () => A.Dist(C).toFixed(2)]);
