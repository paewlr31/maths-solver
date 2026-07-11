# JSXGraph 1.12.2 API Reference

Pełna dokumentacja API JSXGraph. Każdy plik odpowiada jednemu elementowi lub klasie.

---

## 00-core — Inicjalizacja i konfiguracja

| Plik | Opis |
|------|------|
| `init-board.md` | `JXG.JSXGraph.initBoard()` — tworzenie planszy, boundingbox, opcje |
| `board.md` | `JXG.Board` — zarządzanie boardem, `board.create()`, atrybuty |
| `options.md` | `JXG.Options` — globalne domyślne opcje (warstwy, precyzja) |

## 01-elements — Elementy geometryczne 2D

| Plik | Opis |
|------|------|
| `point.md` | Punkt — współrzędne, `fixed`, `face`, `size`, `snapToGrid` |
| `line.md` | Prosta — `straightFirst`/`straightLast`, `lastArrow`, `firstArrow` |
| `segment.md` | Odcinek — wrapper dla line z `straightFirst:false` |
| `circle.md` | Okrąg — środek + promień/point, `Radius()`, `Area()` |
| `polygon.md` | Wielokąt — wypełniony, `Area()`, `borders`, `vertices` |
| `angle.md` | Kąt — 3 punkty (wierzchołek środkowy), CCW |
| `arc.md` | Łuk okręgu — przez 3 punkty |
| `text.md` | ★ **Tekst** — `useKatex`, `anchorX`/`anchorY`, `display`, `katexMacros` |
| `label.md` | Etykieta — dla punktów, linii, okręgów |
| `glider.md` | Punkt na krzywej/lini/okręgu |
| `intersection.md` | Punkt przecięcia dwóch elementów 1D |
| `midpoint.md` | Środek odcinka |
| `perpendicular.md` | Prosta prostopadła przez punkt |
| `perpendicular-segment.md` | Odcinek prostopadły (rzut) |
| `parallel.md` | Prosta równoległa przez punkt |
| `circumcircle.md` | Okrąg opisany na trójkącie |
| `circumcenter.md` | Środek okręgu opisanego |
| `incircle.md` | Okrąg wpisany w trójkąt |
| `incenter.md` | Środek okręgu wpisanego |
| `regular-polygon.md` | Wielokąt foremny (n boków) |
| `arrow.md` | Odcinek ze strzałką |
| `slider.md` | Suwak liczbowy |
| `image.md` | Obrazek zewnętrzny |
| `group.md` | Grupa punktów/obrazków do przesuwania |
| `hatch.md` | Kreskowanie (znaki równości) |
| `measurement.md` | Wyświetlanie miar elementów |
| `tapemeasure.md` | Miarka odległości |
| `smartlabel.md` | Inteligentne etykiety z pomiarami |

## 02-functions — Wykresy funkcji

| Plik | Opis |
|------|------|
| `functiongraph.md` | Wykres funkcji `x → f(x)` |
| `curve.md` | Krzywa parametryczna/ dyskretna |
| `derivative.md` | Krzywa pochodnej numerycznej |
| `integral.md` | Krzywa funkcji całkowej |
| `riemannsum.md` | Wizualizacja sum Riemanna |
| `slopefield.md` | Pole kierunków równania różniczkowego |
| `slopetriangle.md` | Trójkąt nachylenia stycznej |

## 03-axes — Osie, siatka, ticki

| Plik | Opis |
|------|------|
| `axis.md` | Oś — linia + ticki + etykiety |
| `ticks.md` | Ticki na osi — `ticksDistance`, etykiety |
| `grid.md` | Siatka — pionowe/poziome linie |

## 04-3d — Stereometria (3D)

| Plik | Opis |
|------|------|
| `view3d.md` | Kontener 3D — `Dx`, `Dy`, `Dz`, interakcja |
| `point3d.md` | Punkt 3D `[x, y, z]` |
| `line3d.md` | Linia 3D |
| `polygon3d.md` | Wielokąt 3D |
| `polyhedron3d.md` | Wielościan 3D — `faces` |
| `sphere3d.md` | Sfera 3D |
| `plane3d.md` | Płaszczyzna 3D |
| `face3d.md` | Ściana 3D |
| `curve3d.md` | Krzywa 3D |
| `functiongraph3d.md` | Wykres `(x,y) → f(x,y)` 3D |
| `circle3d.md` | Okrąg 3D |
| `axes3d.md` | Osie 3D (Axes3D) |
| `ticks3d.md` | Ticki 3D |

## 05-charts — Statystyka i wykresy danych

| Plik | Opis |
|------|------|
| `chart.md` | Wykresy danych — bar/line/pie/spline/fit |
| `boxplot.md` | Wykres pudełkowy (box plot) |
| `legend.md` | Legenda dla chart |

## 06-math — Narzędzia matematyczne

| Plik | Opis |
|------|------|
| `numerics.md` | `JXG.Math.Numerics` — `D(f)`, `I(f)`, `root`, `fzero`, `riemann`, `rungeKutta` |
| `geometry.md` | `JXG.Math.Geometry` — odległości, kąty, rzuty |
| `statistics.md` | `JXG.Math.Statistics` — średnia, mediana, regresja |
| `coords.md` | `JXG.Coords` — transformacje współrzędnych user ↔ screen |

## 07-transforms — Transformacje geometryczne

| Plik | Opis |
|------|------|
| `transformation.md` | Transformacje 2D — translate, rotate, scale, reflect |
| `transformation3d.md` | Transformacje 3D |
| `reflection.md` | Odbicie elementu względem prostej |
| `mirror-element.md` | Odbicie punktu/linii/okręgu przez punkt |
| `mirror-point.md` | MirrorPoint — specjalny przypadek MirrorElement |

---

> Oficjalna dokumentacja online: https://jsxgraph.org/docs/
