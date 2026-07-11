# API Cheatsheet -- podstawy JSXGraph

Wczytuj ten plik raz na sesję, jako pierwszy plik referencyjny.

## Inicjalizacja planszy

```js
const board = JXG.JSXGraph.initBoard('jxgbox', {
  boundingbox: [-5, 5, 5, -5],   // [xmin, ymax, xmax, ymin] -- UWAGA na kolejność!
  axis: true,                     // pokaż osie (custom ticki/etykiety -> zob. reference/uklad-wspolrzednych.md)
  grid: false,                    // siatka -- zwykle false dla zadań geometrycznych, true dla wykresów
  keepaspectratio: true,          // WAŻNE dla geometrii (koła mają wyglądać jak koła, nie elipsy)
  showCopyright: false,
  showNavigation: false,
  pan: { enabled: false },        // wyłącz przesuwanie planszy myszką dla statycznych zadań
  zoom: { enabled: false }
});
```

Gotchas:
- `boundingbox` to `[xmin, ymax, xmax, ymin]` -- **lewy-górny, prawy-dolny róg**, nie `[xmin,xmax,ymin,ymax]`.
- `keepaspectratio: true` jest krytyczne dla planimetrii/stereometrii/trygonometrii -- bez tego koło
  wygląda jak elipsa, kąty są zniekształcone. Dla samych wykresów funkcji często lepiej `false`,
  żeby wykorzystać szerokość kontenera.
- Jeśli na stronie jest więcej niż jeden board, każdy potrzebuje unikalnego id kontenera i osobnej
  zmiennej (`board1`, `board2`, ...).

## Wzorzec tworzenia elementu

```js
board.create(typElementu, [rodzice], { atrybuty });
```

`rodzice` zależą od typu -- współrzędne, inne elementy (punkty/proste), funkcje.

## Najczęstsze typy elementów

| Typ | Przykład | Uwaga |
|---|---|---|
| `point` | `board.create('point', [1, 2], {name:'A'})` | współrzędne lub funkcje zwracające liczbę |
| `segment` | `board.create('segment', [A, B])` | odcinek między dwoma punktami |
| `line` | `board.create('line', [A, B])` | prosta nieskończona przechodząca przez A, B |
| `circle` | `board.create('circle', [center, radius])` | `radius` to liczba albo punkt na okręgu |
| `polygon` | `board.create('polygon', [A, B, C])` | wypełniony wielokąt, ma `.Area()` |
| `regularpolygon` | `board.create('regularpolygon', [A, B, 6])` | wielokąt foremny o n bokach |
| `angle` | `board.create('angle', [A, B, C], {name:'α', radius:0.8})` | kąt ABC (wierzchołek w B), CCW |
| `midpoint` | `board.create('midpoint', [A, B])` | środek odcinka AB |
| `perpendicular` | `board.create('perpendicularsegment', [P, line])` | rzut prostopadły |
| `parallel` | `board.create('parallel', [P, line])` | prosta równoległa przez P |
| `intersection` | `board.create('intersection', [obj1, obj2, 0])` | przecięcie, indeks wybiera który punkt |
| `glider` | `board.create('glider', [x, y, curve])` | punkt przesuwalny TYLKO po krzywej/odcinku |
| `slider` | `board.create('slider', [[x1,y1],[x2,y2],[min,start,max]], {name:'a'})` | suwak liczbowy |
| `text` | `board.create('text', [x, y, 'treść'])` | tekst, treść może być funkcją zwracającą string |
| `functiongraph` | `board.create('functiongraph', [f, xmin, xmax])` | `f` to funkcja JS `function(x){...}` |
| `circumcircle` | `board.create('circumcircle', [A, B, C])` | okrąg opisany na trójkącie ABC |
| `incircle` | `board.create('incircle', [A, B, C])` | okrąg wpisany w trójkąt ABC |
| `circumcenter` | `board.create('circumcenter', [A, B, C])` | sam środek okręgu opisanego (bez okręgu) |
| `incenter` | `board.create('incenter', [A, B, C])` | sam środek okręgu wpisanego (bez okręgu) |
| `chart` | `board.create('chart', [dane], {chartStyle:'bar'})` | patrz `statystyka.md` |

## Text — wyrównanie (`anchorX`, `anchorY`)

Tekst można wyrównywać względem punktu zaczepienia:

```js
board.create('text', [x, y, 'treść'], {
    anchorX: 'left',   // 'left' | 'middle' | 'right'
    anchorY: 'middle'  // 'top' | 'middle' | 'bottom'
});
```

⚠️ **anchor i anchorX/anchorY nie są ze sobą powiązane** — to dwa niezależne mechanizmy:

- `anchor` (bez X/Y) → referencja do istniejącego elementu JSXGraph (np. punktu), do którego tekst jest „doczepiony". Tekst będzie przesuwał się razem z tym elementem.
- `anchorX` / `anchorY` → wyrównanie tekstu względem jego punktu położenia (x, y).

Najczęstsza pomyłka — mylenie `anchor` (element JSXGraph) z `anchorX` / `anchorY` (wyrównanie):

```js
// ❌ Niepoprawnie — JSXGraph szuka elementu o nazwie 'middle' i woła .addChild na stringu
board.create('text', [2, 3, 'Pole = 25'], { anchor: 'middle' });

// ✅ Poprawnie — tekst wyśrodkowany w punkcie (2,3)
board.create('text', [2, 3, 'Pole = 25'], {
    anchorX: 'middle',
    anchorY: 'middle',
    fontSize: 12
});
```

⚠️ **Math w tekstach:** Gdy tekst zawiera wyrażenia matematyczne, używaj LaTeX z `useKatex: true` **bez `$...$` delimiterów**:

```js
board.create('text', [2, 3, 'a^2 + b^2 = c^2'], {useKatex: true});
```

## LaTeX w text elementach

JSXGraph wspiera renderowanie wyrażeń matematycznych przez KaTeX w elementach `text`:

```js
board.create('text', [2, 3, '\\frac{a}{b}'], {useKatex: true});
```

🔴 **Ważne — częsty błąd:** Przy `useKatex: true` NIE używaj `$...$` ani `$$...$$`.
JSXGraph przekazuje string do `katex.renderToString()` które akceptuje wyłącznie czysty kod LaTeX.
Delimitery zostaną wyrenderowane dosłownie jako znaki `$`.

```js
// ❌ ŹLE — $ będzie widoczne na planszy
board.create('text', [2, 3, '$\\alpha$'], {useKatex: true});
// ✅ DOBRZE — czysty LaTeX
board.create('text', [2, 3, '\\alpha'], {useKatex: true});
```

- HTML encje (`&alpha;`, `&beta;`) nie działają z KaTeX — zastąp je LaTeX (`\\alpha`, `\\beta`).
- W stringach JS **podwajaj backslashe**: `\\alpha` zamiast `\alpha`, `\\frac` zamiast `\frac`.

**Uwaga:** Zwykłe etykiety (nazwy punktów A, B, C, opisy `Średnia: 5.2`) nie wymagają LaTeX — używaj zwykłego tekstu bez `useKatex`.

## Najczęstsze atrybuty

```js
{
  name: 'A',                 // etykieta
  withLabel: true,           // czy w ogóle pokazać etykietę
  label: { offset: [8, 8] }, // przesunięcie etykiety, gdy nachodzi na element
  size: 3,                   // rozmiar punktu (px)
  fixed: true,               // zablokuj przed przeciąganiem -- domyślnie używaj dla konstrukcji
  visible: true,
  strokeColor: '#0000ff',
  fillColor: '#ff0000',
  fillOpacity: 0.3,
  strokeWidth: 2,
  dash: 2                    // linia przerywana (np. niewidoczne krawędzie w stereometrii)
}
```

## Dostęp do współrzędnych i obliczeń

```js
A.X(); A.Y();          // bieżące współrzędne punktu (po ewentualnym przeciągnięciu)
A.Dist(B);             // odległość euklidesowa A-B
polygon.Area();        // pole wielokąta
JXG.Math.Numerics.D(f);// numeryczna pochodna funkcji f -- zwraca nową funkcję
```

## Transformacje (symetrie, jednokładności, obroty)

```js
const t = board.create('transform', [dx, dy], {type: 'translate'});
const t2 = board.create('transform', [Math.PI / 3], {type: 'rotate'});       // wokół (0,0)
const t3 = board.create('transform', [Math.PI / 3, P], {type: 'rotate'});    // wokół punktu P
const t4 = board.create('transform', [k, k], {type: 'scale'});               // jednokładność, środek (0,0)
const A2 = board.create('point', [A, t]);                                    // zastosuj transformację
```

## Domyślna strategia dla statycznego zadania (nie-interaktywnego)

Współrzędne podawaj jako konkretne liczby (wyliczone wcześniej z treści zadania), a nie jako
swobodne punkty -- to częsty błąd przy generowaniu "ilustracji do zadania" zamiast "narzędzia
edukacyjnego". Swobodne punkty/suwaki dodawaj tylko gdy user prosi o interaktywność.

## Sprzątanie przy wielokrotnym renderowaniu (SPA / dynamiczna podmiana)

```js
if (typeof board !== 'undefined') { JXG.JSXGraph.freeBoard(board); }
const board = JXG.JSXGraph.initBoard('jxgbox', { /* ... */ });
```

Dodawaj to TYLKO gdy z kontekstu wynika, że kod będzie wykonywany wielokrotnie na tej samej stronie
(np. React/Vue komponent, przycisk "generuj ponownie").

## Typowe błędy

| Błąd | Dlaczego nie działa | Poprawnie |
|---|---|---|
| `anchor: 'middle'` | JSXGraph szuka elementu JSXGraph o takiej nazwie, woła `addChild` na stringu | `anchorX: 'middle'` |
| `anchor: 'center'` | j.w. | `anchorX: 'middle'` |
| `anchor: {x:2, y:3}` | anchor przyjmuje element JSXGraph, nie obiekt | usuń `anchor`, podaj `x, y` jako pierwsze argumenty |
| `board.create('text', [punkt, 'etykieta'])` | tekst zanchorowany do punktu (zwykle niepotrzebny, a punkt może być tablicą współrzędnych) | `board.create('text', [x, y, 'etykieta'])` z osobnymi współrzędnymi |
