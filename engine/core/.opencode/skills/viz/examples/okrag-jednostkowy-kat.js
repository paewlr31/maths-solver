// PRZYKŁAD: okrąg jednostkowy z zaznaczonym kątem α = 60° i rzutami sin/cos
// Wymaga: <div id="jxgbox" class="jxgbox" style="width:500px; height:500px;"></div>

const board = JXG.JSXGraph.initBoard('jxgbox', {
  boundingbox: [-1.5, 1.5, 1.5, -1.5], axis: true, grid: false, keepaspectratio: true,
  showCopyright: false, showNavigation: false
});

const O = board.create('point', [0, 0], {name: 'O', fixed: true, size: 1});
board.create('circle', [O, 1], {strokeColor: '#333'});

const alfa = Math.PI / 3; // 60 stopni
const P = board.create('point', [Math.cos(alfa), Math.sin(alfa)], {name: 'P', fixed: true, size: 2});
board.create('segment', [O, P]);

const rzutX = board.create('point', [Math.cos(alfa), 0], {visible: false});
const rzutY = board.create('point', [0, Math.sin(alfa)], {visible: false});
board.create('segment', [P, rzutX], {dash: 2, strokeColor: 'red'});
board.create('segment', [P, rzutY], {dash: 2, strokeColor: 'blue'});

board.create('text', [Math.cos(alfa) + 0.08, Math.sin(alfa) / 2, '\\sin \\alpha'], {fontSize: 12, color: 'red', useKatex: true});
board.create('text', [Math.cos(alfa) / 2 - 0.15, -0.18, '\\cos \\alpha'], {fontSize: 12, color: 'blue', useKatex: true});

const Px = board.create('point', [1, 0], {visible: false});
board.create('angle', [Px, O, P], {name: 'α', radius: 0.3, fillColor: '#ff9900', fillOpacity: 0.3});
