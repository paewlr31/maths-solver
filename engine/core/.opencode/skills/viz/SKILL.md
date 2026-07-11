---
name: jsxgraph-viz
description: Generates JSXGraph (JXG) JavaScript code for interactive math visualizations -- planimetria (trojkaty, okregi, czworokaty, konstrukcje geometryczne), stereometria (bryly, przekroje, rzut ukosny, prawdziwe 3D), wykresy funkcji (parabola, pochodna, styczna, calka, asymptoty), trygonometria (okrag jednostkowy, sin/cos/tg, katy) oraz statystyka (histogramy, dane, regresja). Output is a pasteable JS fragment (no HTML wrapper), not a full file. Use whenever the user describes a math problem, diagram, or visualization to draw and wants JSXGraph/JXG code, in Polish or English -- e.g. "narysuj trojkat wpisany w okrag", "wykres funkcji kwadratowej ze styczna", "przekroj ostroslupa", "kolo jednostkowe z katem alfa", "histogram ocen z klasowki".
license: MIT
compatibility: opencode
metadata:
  library: jsxgraph
  output-format: js-fragment
  primary-language: pl
---

## Cel

Ten skill zamienia opis zadania matematycznego (po polsku lub angielsku) na gotowy do wklejenia
fragment kodu JavaScript korzystający z biblioteki JSXGraph. Pokrywa pięć domen: planimetrię,
stereometrię, wykresy funkcji, trygonometrię i statystykę.

## KONTRAKT WYJŚCIOWY -- przestrzegaj zawsze

1. **Generuj wyłącznie fragment JS.** Bez `<html>`, `<head>`, `<body>`, bez tagu `<script>` wokół
   kodu, bez markdown code fence w finalnej odpowiedzi do wklejenia na stronę (fence jest ok tylko
   w Twojej odpowiedzi czatowej dla czytelności).
2. **Zakładaj, że host strony już ma:**
   - wczytaną bibliotekę JSXGraph (CDN -- patrz sekcja "CDN" niżej),
   - kontener `<div id="jxgbox" class="jxgbox" style="width:500px; height:500px;"></div>`.
   Jeśli nie jesteś pewien czy te elementy istnieją, dodaj komentarz na górze kodu przypominający
   o wymaganiach, ale NIE generuj samego `<div>` ani `<script src>` jako część "wykonywalnego" JS.
3. **Pierwsza linia działania:** inicjalizacja boarda --
   `const board = JXG.JSXGraph.initBoard('jxgbox', { ...opcje... });`
   Jeśli użytkownik podał inne id kontenera, użyj go. W przeciwnym razie domyślnie `'jxgbox'` i
   zaznacz to komentarzem `// zakładany id kontenera: jxgbox -- zmień jeśli inny`.
4. **Komentarze w kodzie po polsku**, krótkie, tylko przy nietrywialnych krokach (np. wyliczenie
   współrzędnych z twierdzenia cosinusów, wybór rzutu ukośnego, itp.). Nie komentuj oczywistości.
5. **Etykiety (`name`)** elementów -- zgodnie z konwencją zadania (A, B, C, α, S, h, itd.), po polsku
   gdy to nazwy opisowe.
6. **Elementy konstrukcyjne mają `fixed: true`** (uczeń nie powinien móc zepsuć gotowej konstrukcji
   przesuwając punkt), CHYBA że zadanie wprost prosi o interaktywność (suwaki, swobodne punkty,
   "niech uczeń może zmieniać...", "interaktywny", "z suwakiem").
7. **Dobierz `boundingbox`** tak, by wszystkie elementy mieściły się z marginesem ~10-15%.
   Pamiętaj o formacie `[xmin, ymax, xmax, ymin]` (lewy-górny, prawy-dolny róg!) -- to częste źródło
   błędów.
8. Domyślnie współrzędne **liczbowe i statyczne** (konkretne rozwiązanie zadania), a nie zależne od
   suwaków/swobodnych punktów -- chyba że interaktywność jest celem.
9. Jeśli kod ma być wstrzykiwany wielokrotnie (np. SPA, re-render), wspomnij w komentarzu o
   `JXG.JSXGraph.freeBoard(board)` przed ponowną inicjalizacją -- ale nie dodawaj tego domyślnie do
   prostych, jednorazowych wizualizacji.

## WORKFLOW -- wykonaj te kroki

1. **Sklasyfikuj domenę** zadania według tabeli routingu niżej. Zadanie może łączyć kilka domen
    (np. "wykres paraboli i kąt nachylenia stycznej" = wykresy-funkcji + trygonometria) -- wtedy
    wczytaj kilka plików referencyjnych.
2. **Wczytaj `reference/api-cheatsheet.md`** jeśli jeszcze nie znasz go z bieżącej sesji -- zawiera
    podstawy initBoard, typowe atrybuty, gotchas.
3. **Wczytaj odpowiedni plik z `reference/`** dla rozpoznanej domeny (patrz tabela).
4. **Sprawdź `examples/`** -- jeśli istnieje gotowy wzorzec bliski temu zadaniu, użyj go jako bazy
    (skopiuj strukturę, podmień dane/współrzędne) zamiast wymyślać konstrukcję od zera.
5. **Sięgnij po API docs** jeśli potrzebujesz szczegółów konkretnego elementu -- pełna dokumentacja
    JSXGraph w `reference/jsxgraph-api/INDEX.md`.
6. **Wygeneruj kod** zgodnie z kontraktem wyżej -- zasady dla text/label w `reference/text-labels.md`.
7. **Self-check** przed zwróceniem (checklist niżej).

## Tabela routingu

| Słowa kluczowe w zadaniu                                                                 | Plik referencyjny                  |
|---|---|
| trójkąt, czworokąt, okrąg wpisany/opisany, kąt wpisany/środkowy, tw. Talesa, jednokładność, symetria, podobieństwo, pole figury | `reference/planimetria.md`         |
| graniastosłup, ostrosłup, sześcian, czworościan, walec, stożek, kula, przekrój bryły, rzut ukośny, siatka, kąt dwuścienny | `reference/stereometria.md`        |
| wykres funkcji, parabola, funkcja liniowa/kwadratowa/wykładnicza/logarytmiczna/wymierna, pochodna, styczna, ekstremum, całka, pole pod krzywą, asymptota | `reference/wykresy-funkcji.md`     |
| okrąg jednostkowy, sin, cos, tg, ctg, radiany, kąt skierowany, tożsamość trygonometryczna | `reference/trygonometria.md`       |
| histogram, dane, regresja, średnia, mediana, wykres słupkowy/kołowy, rozkład, próba       | `reference/statystyka.md`          |
| oś, siatka, układ współrzędnych, ticki, etykiety osi, oś x, oś y, defaultAxes            | `reference/uklad-wspolrzednych.md` |
| text, label, etykieta, KaTeX, useKatex, anchor, name                                     | `reference/text-labels.md`         |

## Checklist przed zwróceniem kodu

- [ ] Kod to czysty fragment JS, bez `<html>`/`<script>` wokół
- [ ] `boundingbox` mieści wszystkie elementy z marginesem
- [ ] punkty konstrukcyjne mają `fixed: true` (chyba że interaktywność była celem)
- [ ] etykiety się nie nakładają (w razie ryzyka -- offset etykiety albo `label: {offset: [dx, dy]}`)
- [ ] nazwy zmiennych JS sensowne, unikalne, bez konfliktów
- [ ] obliczenia matematyczne (np. współrzędne z prawa cosinusów) są poprawne i skomentowane
- [ ] jeśli zadanie 3D: świadomie wybrana technika -- rzut ukośny 2D (typowy dla polskich
      podręczników) vs prawdziwe interaktywne 3D (`view3d`) -- patrz `reference/stereometria.md`
- [ ] jeśli rysujesz osie: użyj `defaultAxes` w `initBoard` lub elementu `axis` z tickami
      zamiast ręcznych segmentów+textów; sprawdź czy etykiety mieszczą się w `boundingbox`
- [ ] Text elementy: do wyrównania używaj `anchorX`/`anchorY`, NIGDY `anchor` z wartością stringową
      (anchor to referencja do elementu JSXGraph, nie wyrównanie)
- [ ] Text elements zgodne z `reference/text-labels.md` (useKatex, anchor, nazewnictwo)
- [ ] Jeśli w zadaniu pojawiają się `display` lub `description` bloki, używają one LaTeX (`$...$`)
      dla wyrażeń matematycznych, nie plain text.

## LaTeX w JSXGraph — kluczowe rozróżnienie

JSXGraph obsługuje KaTeX i MathJax, ale każdy z nich ma INNĄ składnię w text elementach:

| Kontekst | Delimitery LaTeX | Renderowane przez |
|---|---|---|
| `result.json` bloki (`content`/`description`) | `$...$` / `$$...$$` | react-katex (frontend) |
| JSXGraph text (`useKatex: true`) | **BRAK** — czysty LaTeX | `katex.renderToString()` |
| JSXGraph text (`useMathJax: true`) | `$...$` / `$$...$$` / `\(...\)` | MathJax |

**W `useKatex: true` NIE używaj `$...$` ani `$$...$$`.**  
JSXGraph przekazuje string bezpośrednio do `katex.renderToString(text)`, które oczekuje wyłącznie
kodu LaTeX bez otaczających delimiterów. Jeśli dodasz `$`, KaTeX wyrenderuje je dosłownie.

```js
// ❌ Niepoprawnie — $ zostanie wyświetlone jako znak
board.create('text', [2, 3, '$\\frac{a}{b}$'], {useKatex: true});

// ✅ Poprawnie — czysty LaTeX bez delimiterów
board.create('text', [2, 3, '\\frac{a}{b}'], {useKatex: true});

// ❌ Niepoprawnie — display math delimiter
board.create('text', [2, 3, '$$x^2$$'], {useKatex: true});

// ✅ Poprawnie — bez delimiterów, a display vs inline nie ma znaczenia
board.create('text', [2, 3, 'x^2'], {useKatex: true});
```

**Mieszany tekst + LaTeX:** Cały string trafia do KaTeX jako jeden wzór. Użyj `\\text{}` do
wyodrębnienia fragmentów plain text:

```js
// "Pole wynosi 25" renderowane jako tekst z wzorem
board.create('text', [0, 1, 'Pole = 25'], {useKatex: true});
// → KaTeX: Pole = 25 (zmienne w italic, liczba normalnie)
```

Jeśli potrzebujesz plain text bez math mode, użyj `\\text{}`:

```js
board.create('text', [0, 1, '\\text{Pole} = 25'], {useKatex: true});
```

**GDZIE używać LaTeX:**
- W text elementach `useKatex: true` — dla wzorów, ułamków, pierwiastków, indeksów, granic, całek
- W blokach `content` i `description` — z `$...$` (dla react-katex na froncie)

**GDZIE NIE używać LaTeX:**
- Etykiety punktów (A, B, C) — zwykły `name: 'A'`
- Opisy osi (oś X, Y) — zwykły `name: 'oś X'`
- Wartości ticków na osiach — tylko liczby
- Wszędzie gdzie nie ma wyrażeń matematycznych

**Podwójne backslashe:** W JS stringu `\\` to pojedynczy backslash. Zatem LaTeX `\frac` zapisuj jako `\\frac`, `\alpha` jako `\\alpha`.

**Wymagane zależności** (CDN — host strony musi załadować przed JSXGraph):
```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" />
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
```

JSXGraph używa `window.katex` — jeśli KaTeX jest załadowany i `useKatex: true`, tekst jest
automatycznie renderowany przez `katex.renderToString()`.

## CDN (do wzmianki w komentarzu, nie generuj jako wykonywalny JS)

```html
<!-- KaTeX (required for math rendering) -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" />
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<!-- JSXGraph -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/jsxgraph/distrib/jsxgraph.css" />
<script src="https://cdn.jsdelivr.net/npm/jsxgraph/distrib/jsxgraphcore.js"></script>
```

Pełna dokumentacja API: `reference/jsxgraph-api/INDEX.md` (offline)

## Pliki w tym skillu

- `reference/text-labels.md` -- text/label: useKatex, anchor, dynamiczne etykiety, nazewnictwo
- `reference/api-cheatsheet.md` -- initBoard, podstawowe typy elementów, atrybuty, najczęstsze błędy
- `reference/planimetria.md` -- geometria płaska: konstrukcje, okręgi wpisane/opisane, kąty, podobieństwo
- `reference/stereometria.md` -- bryły: rzut ukośny (kawalierski) vs `view3d`, przekroje
- `reference/wykresy-funkcji.md` -- functiongraph, pochodna, styczna, całka, asymptoty
- `reference/trygonometria.md` -- okrąg jednostkowy, animacja kąta, projekcje sin/cos
- `reference/statystyka.md` -- element `chart` (bar/line/pie/spline/fit), legendy
- `examples/*.js` -- gotowe, zweryfikowane wzorce do naśladowania/kopiowania
