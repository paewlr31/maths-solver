# Statystyka -- histogramy, dane, regresja

Zakłada, że `reference/api-cheatsheet.md` jest już znany. Element kluczowy: `chart`.

## Konfiguracja planszy

Zwykle `axis: true`, `grid: false` lub lekka siatka pozioma, `keepaspectratio: false` (dane rzadko
wymagają zachowania proporcji 1:1).

## Wykres słupkowy (bar) -- np. histogram ocen

```js
const board = JXG.JSXGraph.initBoard('jxgbox', {
  boundingbox: [-1, 12, 7, -2], axis: true, grid: false
});

// Dane: liczba uczniów z ocenami 1-6
const oceny = [1, 2, 3, 4, 5, 6];
const liczbaUczniow = [1, 3, 8, 10, 6, 2];

board.create('chart', [oceny, liczbaUczniow], {
  chartStyle: 'bar',
  width: 0.8,                 // szerokość słupka (jednostki osi X)
  labels: liczbaUczniow,      // etykiety nad słupkami
  colors: ['#3388ff']
});
```

Sygnatura `chart`: `[parents]` może być:
- `[y1, y2, ...]` -- same wartości Y, X automatycznie 1,2,3,...
- `[[y1, y2, ...]]` -- jak wyżej, zagnieżdżone
- `[[x1,x2,...], [y1,y2,...]]` -- jawne pary X/Y (zalecane, gdy oś X ma sensowne etykiety jak
  "ocena 1..6" zamiast domyślnego indeksu)

## Wiele kolorów / serii danych

```js
const kolory = ['#e63946', '#f1a208', '#2a9d8f', '#264653'];
board.create('chart', [kategorie, wartosci], {chartStyle: 'bar', width: 0.7, colors: kolory});
board.create('legend', [5, 9], {labels: kategorie, colors: kolory});
```

## Wykres liniowy danych w czasie

```js
board.create('chart', [lata, wartosci], {chartStyle: 'line', strokeWidth: 3, strokeColor: '#3388ff'});
```

## Linia regresji (trend)

```js
board.create('chart', [xDane, yDane], {chartStyle: 'point'});       // punkty danych
board.create('chart', [xDane, yDane], {chartStyle: 'fit', degree: 1, strokeColor: 'red'});
// degree: 1 = regresja liniowa, 2 = paraboliczna, itd.
```

Można połączyć kilka stylów jednocześnie: `chartStyle: 'point,line'`.

## Wykres kołowy

```js
board.create('chart', [wartosci], {
  chartStyle: 'pie',
  colors: ['#e63946', '#f1a208', '#2a9d8f', '#264653'],
  labels: etykiety
});
```

## Ręczne obliczenia statystyczne (gdy zadanie pyta o średnią/medianę/odchylenie)

JSXGraph nie ma gotowego widgetu "policz średnią" -- policz w zwykłym JS i pokaż wynik tekstem:

```js
const dane = [3, 4, 4, 5, 6, 6, 6, 7];
const srednia = dane.reduce((a, b) => a + b, 0) / dane.length;
board.create('text', [1, 10, () => `Średnia: ${srednia.toFixed(2)}`]);
```

## Typowe błędy do unikania

- Mylenie `[[x...],[y...]]` (jawne pary) z `[y...]` (auto-indeksowane X) -- sprawdź, czy oś X
  ma mieć sensowne wartości (np. lata, kategorie) czy wystarczy domyślny indeks 1,2,3...
- Zbyt ciasny `boundingbox` ucinający najwyższy słupek lub etykiety nad nim.
