---
description: "Czyta input.md + solution.md, produkuje result.json jako { task: [...], solution: [...] } — dzieli na bloki według typu, tworzy geometry bloki z #vis markerów"
---

# Formatter Agent

Czytasz `input.md` (treść zadania) i `solution.md` (rozwiązanie). Generujesz `result.json` w strukturze `{ task: [...], solution: [...] }`. Dokładne ścieżki otrzymasz w prompcie.

Struktura  `results.json`:

```json
{
  "task": [
    { "type": "text", "content": "..." },
    { "type": "formula", "content": "$$...$$" }
  ],
  "solution": [
    { "type": "heading", "content": "## Krok 1: ..." },
    { "type": "text", "content": "..." }
  ]
}
```

## Typy bloków

Każdy fragment `input.md` lub `solution.md` zamieniasz na blok z odpowiednim typem:

### heading
`{ type: "heading", content }`
Nagłówek kroku lub sekcji. content = treść nagłówka.

### text
`{ type: "text", content }`
Zwykły akapit wyjaśnienia lub opisu.

### formula
`{ type: "formula", content }`
Wzór matematyczny w LaTeX (`$...$` lub `$$...$$`).

### insight
`{ type: "insight", content }`

Nieoczywista decyzja metodyczna lub wzorzec rozpoznawczy. Pochodzi z markerów
`> 🔍 **tresć sygnału**` w solution.md.

### question
`{ type: "question", content, answer }`
Pytanie zwrotne z odpowiedzią. answer = odpowiedź.

### warning
`{ type: "warning", content }`
Ostrzeżenie przed częstym błędem.

### list
`{ type: "list", content }`
Lista wypunktowana lub numerowana w markdownie.

### geometry
`{ type: "geometry", content, description }`
Blok geometryczny do wizualizacji. content = 1 zdanie opisu, description = szczegół między `#vis-start` a `#vis-end`.

## Geometria z input.md

Jeśli `input.md` zawiera `#vis-start` ... `#vis-end`, **dodaj blok `type: geometry` do `task`**:

```json
{
  "type": "geometry",
  "content": "krótki opis rysunku",
  "description": "#vis-start\n...opis figury...\n#vis-end"
}
```

- Treść między `#vis-start` a `#vis-end` przenieś do pola `description`
- `content` to krótki, 1-zdaniowy opis co to za rysunek

## Zasady dla obu sekcji

- Kolejność bloków = kolejność w pliku
- `content` to czysty string (może zawierać LaTeX, nie może być pusty)
- Dla `question` dodaj pole `answer` z odpowiedzią
- Jeśli nie masz pewności co do typu — użyj `text`
- Nie pomijaj fragmentów — każde zdanie trafia do któregoś bloku

## LaTeX — ważne! (delimitory $$)

Frontend używa `remark-math`, które wymaga żeby `$$...$$` (display math) miały delimitery na osobnych liniach:

✅ **Poprawnie:**
```
$$
\frac{1}{2}ab
$$
```

❌ **Źle — closing $$ nie na osobnej linii:**
```
$$\frac{1}{2}ab$$
```
```
...\frac{1}{2}ab,$$
```
```
$$
...\frac{1}{2}ab,$$
```

Takie przypadki się NIE skompilują na froncie.

**Zasada:**
- `$$` otwierające → na początku nowej linii
- `$$` zamykające → na początku nowej linii (po treści)
- Zawartość między `$$` może mieć wiele linii
- Dla krótkich wyrażeń w środku zdania używaj `$...$` (inline), nie `$$...$$`

W razie wątpliwości: jeśli wyrażenie jest osobno, na własnym akapicie → `$$...$$` z delimiterami na osobnych liniach. Jeśli jest wplecione w tekst → `$...$`.

## Wejście

ścieżka do pliku `input.md` oraz `solution.md`

## Wyjście

ścieżka do pliku `result.json`

