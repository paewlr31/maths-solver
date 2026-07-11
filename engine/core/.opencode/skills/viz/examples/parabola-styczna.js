// PRZYKŁAD: parabola y = x^2 - 4x + 3 ze styczną w punkcie x0 = 1
// Wymaga: <div id="jxgbox" class="jxgbox" style="width:500px; height:500px;"></div>

const board = JXG.JSXGraph.initBoard('jxgbox', {
  boundingbox: [-2, 6, 6, -3], axis: true, grid: true,
  showCopyright: false, showNavigation: false
});

const f = (x) => x * x - 4 * x + 3;
const wykres = board.create('functiongraph', [f, -2, 6], {strokeWidth: 2, strokeColor: '#3388ff'});

// Pochodna numeryczna -- współczynnik kierunkowy stycznej
const fPochodna = JXG.Math.Numerics.D(f);

const x0 = 1;
const P = board.create('point', [x0, f(x0)], {name: 'P', fixed: true, size: 2});

const a = fPochodna(x0); // współczynnik kierunkowy stycznej w P
const Q = board.create('point', [x0 + 1, f(x0) + a], {visible: false});
const styczna = board.create('line', [P, Q], {strokeColor: 'red', strokeWidth: 2});

board.create('text', [-1.5, 5, () => `f'(${x0}) = ${a.toFixed(2)}`], {fontSize: 14});

// Miejsca zerowe (dla x^2-4x+3 = (x-1)(x-3) -- policzone analitycznie)
board.create('point', [1, 0], {name: 'x₁', fixed: true, size: 2, fillColor: 'green'});
board.create('point', [3, 0], {name: 'x₂', fixed: true, size: 2, fillColor: 'green'});
