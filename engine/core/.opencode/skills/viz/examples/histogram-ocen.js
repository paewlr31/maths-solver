// PRZYKŁAD: histogram (wykres słupkowy) rozkładu ocen z klasówki
// Wymaga: <div id="jxgbox" class="jxgbox" style="width:500px; height:400px;"></div>

const board = JXG.JSXGraph.initBoard('jxgbox', {
  boundingbox: [-1, 12, 7, -2], axis: true, grid: false,
  showCopyright: false, showNavigation: false
});

const oceny = [1, 2, 3, 4, 5, 6];
const liczbaUczniow = [1, 3, 8, 10, 6, 2];

board.create('chart', [oceny, liczbaUczniow], {
  chartStyle: 'bar',
  width: 0.8,
  labels: liczbaUczniow,
  colors: ['#3388ff']
});

const n = liczbaUczniow.reduce((a, b) => a + b, 0);
const srednia = oceny.reduce((sum, ocena, i) => sum + ocena * liczbaUczniow[i], 0) / n;

board.create('text', [0.5, 11, () => `Liczba uczniów: ${n}`], {fontSize: 13});
board.create('text', [0.5, 10, () => `Średnia ocena: ${srednia.toFixed(2)}`], {fontSize: 13});
