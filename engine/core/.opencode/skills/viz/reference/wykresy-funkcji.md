# Wykresy funkcji

Zakłada, że `reference/api-cheatsheet.md` jest już znany.

## Konfiguracja planszy

Dla wykresów zwykle `axis: true, grid: true` (siatka pomaga odczytać wartości), `keepaspectratio`
zależy od zadania -- `true` jeśli kąty/proporcje mają znaczenie (np. styczna pod określonym kątem),
`false` jeśli chodzi tylko o kształt wykresu.

## Podstawowy wykres funkcji

```js
const f = (x) => x * x - 4 * x + 3;   // ZAWSZE zwykła funkcja JS, nie string do parsowania
const wykres = board.create('functiongraph', [f, -2, 6], {strokeWidth: 2, strokeColor: '#3388ff'});
```

`functiongraph` przyjmuje funkcję JS jako pierwszy parametr, a opcjonalnie `xmin, xmax`. Unikaj
przekazywania funkcji jako string (JSXGraph ma własny parser przez `board.jc.snippet`, ale jest to
mniej przewidywalne niż zwykła funkcja JS -- nie używaj go, chyba że zadanie wymaga interpretowania
wyrażenia podanego przez użytkownika w runtime).

## Pochodna i styczna w punkcie

```js
const f = (x) => x * x - 4 * x + 3;
const fPochodna = JXG.Math.Numerics.D(f);   // numeryczna pochodna -- zwraca nową funkcję

const x0 = 1;
const P = board.create('point', [x0, f(x0)], {name: 'P', fixed: true, size: 2});

// Styczna jako prosta o danym współczynniku kierunkowym przechodząca przez P:
const a = fPochodna(x0);
const styczna = board.create('line', [
  P,
  board.create('point', [() => x0 + 1, () => f(x0) + a], {visible: false})
], {strokeColor: 'red'});
```

Alternatywnie, gdy styczna ma być interaktywna (punkt styczności przesuwalny po krzywej):

```js
const glide = board.create('glider', [1, f(1), wykres], {name: 'P'});
const styczna2 = board.create('tangent', [glide], {strokeColor: 'red'});
```

`tangent` wymaga glidera na krzywej jako rodzica -- nie działa na zwykłym, swobodnym punkcie.

## Ekstrema (przybliżenie numeryczne, gdy nie liczysz analitycznie)

Dla funkcji kwadratowej `ax^2+bx+c` wierzchołek to `x0 = -b/(2a)` -- licz analitycznie gdy to
możliwe (dokładniejsze, prostsze niż szukanie numeryczne).

## Całka oznaczona / pole pod krzywą

```js
const calka = board.create('integral', [[0, 3], wykres], {
  fillColor: '#3388ff', fillOpacity: 0.3
});
```

`integral` tworzy zacieniowany obszar MIĘDZY krzywą a osią OX na przedziale `[a, b]` i pokazuje
(domyślnie) przeciągalne uchwyty granic całkowania oraz wyliczoną wartość liczbową. Jeśli granice
mają być stałe (nie do przeciągania), ustaw `fixed: true` na wewnętrznych punktach granic --
zwykle prościej jest zostawić domyślne zachowanie, chyba że zadanie wymaga w pełni statycznego
rysunku.

## Asymptoty

JSXGraph nie ma gotowego elementu "asymptota" -- rysuj jako zwykłą przerywaną prostą/linię:

```js
// asymptota pionowa x = 2
board.create('line', [[2, -10], [2, 10]], {dash: 2, strokeColor: '#999', fixed: true});
// asymptota pozioma y = 1
board.create('line', [[-10, 1], [10, 1]], {dash: 2, strokeColor: '#999', fixed: true});
```

## Przecięcia wykresu z osiami / inną krzywą

```js
const osX = board.create('line', [[-10,0],[10,0]], {visible:false});
const miejsceZerowe = board.create('intersection', [wykres, osX, 0], {name: 'x₁'});
```

Indeks (`0`, `1`, ...) wybiera który z możliwych punktów przecięcia -- jeśli krzywa przecina linię
w kilku miejscach, twórz osobny element `intersection` dla każdego indeksu.

## Suwak na parametr funkcji (np. "jak zmienia się wykres dla różnych a")

```js
const slider = board.create('slider', [[-4, 5], [2, 5], [-3, 1, 3]], {name: 'a'});
const fParam = (x) => slider.Value() * x * x;
board.create('functiongraph', [fParam, -5, 5]);
```

## Typowe błędy do unikania

- Przekazywanie funkcji jako string zamiast zwykłej funkcji JS.
- `tangent` na zwykłym punkcie zamiast na `glider` -- nie zadziała.
- Zapomniany dobór `boundingbox` obejmujący zarówno miejsca zerowe, jak i ekstrema funkcji.
