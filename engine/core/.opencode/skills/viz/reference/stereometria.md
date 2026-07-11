# Stereometria -- bryły, przekroje, rzuty

Zakłada, że `reference/api-cheatsheet.md` jest już znany.

## NAJWAŻNIEJSZA DECYZJA: rzut ukośny (2D) vs prawdziwe 3D (`view3d`)

JSXGraph ma dwie zupełnie różne ścieżki do rysowania brył. Wybierz świadomie:

| Sytuacja | Technika |
|---|---|
| Typowe zadanie z polskiego podręcznika/matury: "narysuj ostrosłup", "zaznacz przekrój", statyczna ilustracja | **Rzut ukośny (kawalierski) w 2D** -- patrz niżej |
| User chce obracać bryłę myszką, prawdziwą perspektywę, interaktywny model 3D | **`view3d`** -- patrz niżej |
| Niepewne / brak wzmianki o interaktywności | Domyślnie rzut ukośny 2D -- to konwencja, jakiej oczekuje uczeń/nauczyciel patrząc na podręcznik |

---

## Technika 1: Rzut ukośny (kawalierski), zwykłe elementy 2D

To NIE jest moduł 3D -- to zwykłe punkty/wielokąty 2D, których współrzędne ręcznie przeliczyliśmy
tak, by "udawały" bryłę przestrzenną, dokładnie jak rysuje się to na tablicy. Krawędzie niewidoczne
(zasłonięte) rysuje się jako przerywane (`dash: 2`).

Standardowa zasada rzutu kawalierskiego: oś "głębi" (np. oś y bryły idącej "w głąb" rysunku) jest
rysowana pod kątem (zwykle 45°, czasem 30°) i skracana współczynnikiem k (zwykle k = 0.5).

```js
// Pomocnicza funkcja: przelicza punkt bryły (x, y, z) na współrzędne 2D rzutu kawalierskiego.
// x, y -- płaszczyzna "podstawy" (oś y idzie "w głąb"), z -- wysokość (pionowo w górę).
function rzutKawalierski(x, y, z) {
  const kat = Math.PI / 4;   // 45 stopni
  const k = 0.5;             // współczynnik skrócenia osi głębi
  return [x + y * k * Math.cos(kat), z + y * k * Math.sin(kat)];
}
```

Przykład: graniastosłup prawidłowy czworokątny (prostopadłościan o podstawie kwadratowej) z
zaznaczonym przekrojem płaszczyzną:

```js
const board = JXG.JSXGraph.initBoard('jxgbox', {
  boundingbox: [-2, 7, 9, -2], axis: false, grid: false, keepaspectratio: true
});

function rzut(x, y, z) { return [x + y * 0.5 * Math.cos(Math.PI/4), z + y * 0.5 * Math.sin(Math.PI/4)]; }

// Wierzchołki podstawy dolnej (a=4 -- bok kwadratu) i górnej (h=5 -- wysokość)
const a = 4, h = 5;
const A = board.create('point', rzut(0, 0, 0), {name: 'A', fixed: true, size: 2});
const B = board.create('point', rzut(a, 0, 0), {name: 'B', fixed: true, size: 2});
const C = board.create('point', rzut(a, a, 0), {name: 'C', fixed: true, size: 2});
const D = board.create('point', rzut(0, a, 0), {name: 'D', fixed: true, size: 2});
const A1 = board.create('point', rzut(0, 0, h), {name: "A'", fixed: true, size: 2});
const B1 = board.create('point', rzut(a, 0, h), {name: "B'", fixed: true, size: 2});
const C1 = board.create('point', rzut(a, a, h), {name: "C'", fixed: true, size: 2});
const D1 = board.create('point', rzut(0, a, h), {name: "D'", fixed: true, size: 2});

// Krawędzie widoczne (ABB'A', BCC'B' itd. po przedniej stronie) -- ciągłe
board.create('segment', [A, B], {strokeWidth: 2});
board.create('segment', [B, C], {strokeWidth: 2});
board.create('segment', [B, B1], {strokeWidth: 2});
board.create('segment', [C, C1], {strokeWidth: 2});
board.create('segment', [A1, B1], {strokeWidth: 2});
board.create('segment', [B1, C1], {strokeWidth: 2});

// Krawędzie zasłonięte (z tyłu/dołu) -- przerywane
board.create('segment', [A, D], {dash: 2, strokeColor: '#888'});
board.create('segment', [D, C], {dash: 2, strokeColor: '#888'});
board.create('segment', [A, A1], {dash: 2, strokeColor: '#888'});
board.create('segment', [D, D1], {dash: 2, strokeColor: '#888'});
board.create('segment', [A1, D1], {dash: 2, strokeColor: '#888'});
board.create('segment', [D1, C1], {dash: 2, strokeColor: '#888'});

// Górna podstawa -- zwykle w całości "widoczna" (patrzymy z góry-przodu)
board.create('polygon', [A1, B1, C1, D1], {fillOpacity: 0.15, borders: {visible: false}});
```

Przekrój płaszczyzną (np. przez przekątną podstawy i punkt na krawędzi bocznej) -- po prostu dodaj
kolejne punkty obliczone tą samą funkcją `rzut()` i połącz je `polygon`-em z innym `fillColor`,
żeby wyróżnić przekrój na tle bryły:

```js
const M = board.create('point', rzut(a/2, a/2, h/2), {name: 'M', fixed: true, size: 2}); // np. środek
const przekroj = board.create('polygon', [A, C, M], {fillColor: 'red', fillOpacity: 0.25});
```

Dobór, które krawędzie są "widoczne" a które "zasłonięte" zależy od konkretnej bryły i wybranego
kierunku patrzenia -- zawsze sprawdź logicznie, które ściany są "od nas" (przednie/górne -- ciągłe)
a które "od tyłu/dołu" (przerywane), tak jak rysuje się to ręcznie w zeszycie.

---

## Technika 2: prawdziwe interaktywne 3D (`view3d`)

```js
const board = JXG.JSXGraph.initBoard('jxgbox', {boundingbox: [-8, 6, 8, -6], axis: false});

const view = board.create('view3d',
  [[-6, -3], [8, 8], [[-3, 3], [-3, 3], [-3, 3]]],  // [pozycja na boardzie], [szer,wys], [zakresX,zakresY,zakresZ]
  {
    projection: 'central',      // albo 'parallel'
    depthOrder: { enabled: true } // poprawne zasłanianie krawędzi/ścian
  }
);

// Punkty 3D -- tworzone PRZEZ view, nie przez board
const p0 = view.create('point3d', [0, 0, 0], {name: 'A', size: 3});
const p1 = view.create('point3d', [2, 0, 0], {name: 'B', size: 3});
const p2 = view.create('point3d', [2, 2, 0], {name: 'C', size: 3});
const p3 = view.create('point3d', [0, 2, 0], {name: 'D', size: 3});

// Linia 3D: przez dwa punkty
const krawedz = view.create('line3d', [p0, p1]);
// Linia 3D: punkt + kierunek + zakres
const krawedz2 = view.create('line3d', [p0, [0, 0, 1], [0, 2]]);

// Wielokąt (ściana) 3D
const sciana = view.create('polygon3d', [p0, p1, p2, p3], {fillOpacity: 0.4});

// Kula 3D: środek + promień (liczba lub punkt na sferze)
const srodek = view.create('point3d', [0, 0, 0], {visible: false});
const kula = view.create('sphere3d', [srodek, 2], {fillOpacity: 0.5});
```

Gotchas dla `view3d`:
- Elementy 3D tworzy się przez `view.create(...)`, NIE przez `board.create(...)` (poza samym
  `view3d`, który jest tworzony na boardzie).
- `depthOrder: {enabled: true}` jest potrzebne, żeby krawędzie/ściany z tyłu nie "prześwitywały"
  przez te z przodu.
- `projection: 'central'` daje perspektywę zbieżną (bardziej "realistyczna"), `'parallel'` daje rzut
  równoległy (bliższe temu, czego oczekuje się w zadaniach szkolnych, jeśli w ogóle używasz tej
  techniki).
- Dla pełnych brył (wszystkie ściany) buduj każdą ścianę osobnym `polygon3d` -- nie ma gotowego
  "polyhedron z listy wierzchołków + listy ścian" w prostym API; jeśli potrzebny bardziej złożony
  wielościan, rozważ technikę 1 (rzut ukośny) zamiast ręcznego składania wielu `polygon3d`.

---

## Typowe bryły -- podpowiedzi do współrzędnych (rzut kawalierski)

- **Sześcian/prostopadłościan**: jak w przykładzie wyżej, `a` = bok podstawy, `h` = wysokość.
- **Ostrosłup prawidłowy czworokątny**: podstawa jak wyżej (A,B,C,D), wierzchołek
  `S = rzut(a/2, a/2, h)`.
- **Graniastosłup trójkątny**: podstawa to trójkąt (3 punkty zamiast 4), reszta analogicznie.
- **Walec/stożek/kula**: zwykle łatwiej narysować jako rzut ukośny z elipsą podstawy
  (`board.create('ellipse', ...)` lub `curve` parametryczna `[r*cos(t)+cx, r*0.4*sin(t)+cy]` dla
  spłaszczonej "perspektywicznej" elipsy) niż przez `view3d`.

## Checklist specyficzny dla stereometrii

- [ ] Świadomie wybrana technika (rzut ukośny vs `view3d`) zgodnie z tabelą na górze
- [ ] Krawędzie zasłonięte = `dash`, widoczne = linia ciągła (tylko w technice rzutu ukośnego)
- [ ] `keepaspectratio: true` (technika 1) -- inaczej bryła się "spłaszcza" niesymetrycznie
- [ ] Przekrój (jeśli dotyczy) wyróżniony innym kolorem/wypełnieniem niż reszta bryły
