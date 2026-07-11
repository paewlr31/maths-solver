# Planimetria -- geometria płaska

Zakłada, że `reference/api-cheatsheet.md` jest już znany.

## Konfiguracja planszy

Zawsze `keepaspectratio: true`, zwykle `grid: false, axis: false` (osie współrzędnych rzadko są
potrzebne w czystej planimetrii -- chyba że zadanie podaje współrzędne wierzchołków na płaszczyźnie
kartezjańskiej).

## Trójkąt -- szkielet

```js
const A = board.create('point', [0, 0], {name: 'A', fixed: true, size: 2});
const B = board.create('point', [6, 0], {name: 'B', fixed: true, size: 2});
const C = board.create('point', [2, 4], {name: 'C', fixed: true, size: 2});
const trojkat = board.create('polygon', [A, B, C], {
  fillColor: '#3388ff', fillOpacity: 0.1, vertices: {visible: false}
});
```

Długości boków jako tekst (przydatne, gdy zadanie podaje konkretne miary):

```js
board.create('text', [
  () => (A.X() + B.X()) / 2, () => (A.Y() + B.Y()) / 2 - 0.3,
  () => `${A.Dist(B).toFixed(2)}`
]);
```

## Okrąg opisany / wpisany -- użyj gotowych elementów (nie licz ręcznie)

```js
const opisany = board.create('circumcircle', [A, B, C], {strokeColor: '#888', dash: 1});
const O = board.create('circumcenter', [A, B, C], {name: 'O', size: 2});

const wpisany = board.create('incircle', [A, B, C], {strokeColor: '#888', dash: 1});
const I = board.create('incenter', [A, B, C], {name: 'I', size: 2});
```

To znacznie bardziej niezawodne niż ręczne wyliczanie środka i promienia -- JSXGraph robi to
poprawnie matematycznie z dowolnych trzech punktów.

## Kąty

```js
// Kąt ABC, wierzchołek w B, mierzony od BA do BC przeciwnie do ruchu wskazówek zegara (CCW)
const kat = board.create('angle', [A, B, C], {
  name: 'β', radius: 0.8, fillColor: '#ff9900', fillOpacity: 0.3
});
```

UWAGA: kolejność punktów ma znaczenie -- `angle(P1,P2,P3)` mierzy kąt CCW od promienia P2->P1 do
promienia P2->P3. Jeśli kąt rysuje się "na zewnątrz" trójkąta zamiast wewnątrz, zamień kolejność
P1 i P3.

Kąt wpisany / środkowy w okręgu: zbuduj punkty na okręgu i użyj zwykłego `angle` z wierzchołkiem
odpowiednio na okręgu (kąt wpisany) lub w środku (kąt środkowy).

## Czworokąty

```js
const rownolegobok = board.create('polygon', [A, B, C, D], {fillOpacity: 0.1});
// przekątne:
const AC = board.create('segment', [A, C], {dash: 2});
const BD = board.create('segment', [B, D], {dash: 2});
```

## Symetria, jednokładność, podobieństwo (transformacje)

```js
// symetria względem prostej k
const k = board.create('line', [P1, P2]);
const A2 = board.create('mirrorelement', [A, k]);

// symetria względem punktu O
const A3 = board.create('reflection', [A, O]);

// jednokładność o skali s ze środkiem O -- przez transform + scale
const t = board.create('transform', [s, s], {type: 'scale'});
const tTranslateToOrigin = board.create('transform', [-O.X(), -O.Y()], {type: 'translate'});
const tBack = board.create('transform', [O.X(), O.Y()], {type: 'translate'});
const A4 = board.create('point', [A, [tTranslateToOrigin, t, tBack]]); // złożenie transformacji
```

Dla jednokładności o środku w (0,0) wystarczy sam `scale`. Powyższy wzorzec "translate-scale-translate"
jest potrzebny tylko gdy środek jednokładności nie jest w (0,0).

## Twierdzenie Talesa -- typowy układ

```js
const board0 = board.create('point', [0, 0], {name: 'O', fixed: true});
const k1 = board.create('line', [board0, board.create('point', [5, 2], {visible:false})]);
const k2 = board.create('line', [board0, board.create('point', [5, -3], {visible:false})]);
const A1 = board.create('glider', [2, 0.8, k1], {name: 'A', fixed: true});
const A2 = board.create('glider', [4, 1.6, k1], {name: 'B', fixed: true});
// analogicznie punkty na k2, potem segmenty równoległe AA'/BB'
```

(Tu zamiast `glider` ze `fixed:true` można też po prostu użyć zwykłych `point` leżących na
obliczonych współrzędnych prostej -- prostsze, gdy konstrukcja ma być w pełni statyczna.)

## Podobieństwo figur

Pokaż dwa wielokąty obok siebie ze wspólnym współczynnikiem skali zaznaczonym tekstem, lub nałożone
przez transformację `scale` -- w zależności od tego, co lepiej ilustruje treść zadania.

## Typowe błędy do unikania

- Brak `keepaspectratio: true` -> koło wygląda jak elipsa, kąty "kłamią" wizualnie.
- Ręczne liczenie środka okręgu opisanego/wpisanego zamiast użycia `circumcenter`/`incenter`.
- Zapomniany `fixed: true` na punktach konstrukcyjnych -> uczeń może "rozjechać" rysunek.
- Zła kolejność punktów w `angle` -> kąt rysuje się po złej stronie.
