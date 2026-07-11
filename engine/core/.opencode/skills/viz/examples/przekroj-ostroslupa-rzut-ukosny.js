// PRZYKŁAD: ostrosłup prawidłowy czworokątny w rzucie ukośnym (kawalierskim)
// z zaznaczonym przekrojem przez przekątną podstawy i wierzchołek krawędzi bocznej.
// Wymaga: <div id="jxgbox" class="jxgbox" style="width:500px; height:500px;"></div>

const board = JXG.JSXGraph.initBoard('jxgbox', {
  boundingbox: [-2, 7, 8, -2], axis: false, grid: false, keepaspectratio: true,
  showCopyright: false, showNavigation: false
});

// Rzut kawalierski: (x,y,z) bryły -> (X,Y) na płaszczyźnie rysunku.
// Oś "głębi" y rysowana pod 45°, skrócona współczynnikiem 0.5.
function rzut(x, y, z) {
  const kat = Math.PI / 4, k = 0.5;
  return [x + y * k * Math.cos(kat), z + y * k * Math.sin(kat)];
}

const a = 4, h = 5; // bok podstawy, wysokość ostrosłupa

const A = board.create('point', rzut(0, 0, 0), {name: 'A', fixed: true, size: 2});
const B = board.create('point', rzut(a, 0, 0), {name: 'B', fixed: true, size: 2});
const C = board.create('point', rzut(a, a, 0), {name: 'C', fixed: true, size: 2});
const D = board.create('point', rzut(0, a, 0), {name: 'D', fixed: true, size: 2});
const S = board.create('point', rzut(a/2, a/2, h), {name: 'S', fixed: true, size: 2});

// Krawędzie widoczne -- ciągłe
board.create('segment', [A, B], {strokeWidth: 2});
board.create('segment', [B, C], {strokeWidth: 2});
board.create('segment', [B, S], {strokeWidth: 2});
board.create('segment', [C, S], {strokeWidth: 2});

// Krawędzie zasłonięte -- przerywane
board.create('segment', [A, D], {dash: 2, strokeColor: '#888'});
board.create('segment', [D, C], {dash: 2, strokeColor: '#888'});
board.create('segment', [A, S], {dash: 2, strokeColor: '#888'});
board.create('segment', [D, S], {dash: 2, strokeColor: '#888'});

// Przekrój: płaszczyzna przez przekątną BD i wierzchołek S -- trójkąt BDS
const przekroj = board.create('polygon', [B, D, S], {
  fillColor: 'red', fillOpacity: 0.25, borders: {strokeColor: 'red', strokeWidth: 2}
});

board.create('text', [rzut(a/2, a, h*0.3)[0], rzut(a/2, a, h*0.3)[1], 'przekrój BDS'], {
  fontSize: 13, color: '#cc0000'
});
