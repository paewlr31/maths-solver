# Weryfikacja przez SymPy

> Jak przygotować artifact.json żeby Verifier mógł zweryfikować rozwiązanie.

## Zasady

1. **Każdy krok MUSI zawierać `=`** w polu `operacja` lub `wynik_posredni`
2. Po obu stronach `=` muszą być poprawne wyrażenia SymPy
3. Używaj `**` zamiast `^` (SymPy traktuje `^` jako XOR)
4. Zmienne symboliczne muszą być zadeklarowane

## Przykład działającego kroku

```json
{
  "nr": 3,
  "operacja": "x³ - x²y = x²(x - y)",
  "wynik_posredni": "x³ - x²y = x²(x - y)",
  "decyzja": "Wyciągnięcie x² przed nawias"
}
```

## Przykład NIEdziałającego kroku

```json
{
  "nr": 3,
  "operacja": "Wyciągam x² przed nawias z x³ - x²y",
  "wynik_posredni": "x²(x - y)",
  "decyzja": "Wyciągnięcie x² przed nawias"
}
```
⛔ Brak `=` — Verifier zwróci `niezweryfikowalny`

## Statusy weryfikacji

| Status | Znaczenie |
|--------|-----------|
| `poprawny` | Wszystkie kroki zweryfikowane algebraicznie |
| `numerycznie_poprawny` | Wyrażenie sprawdzone na przykładowych wartościach |
| `niezweryfikowalny` | Brak `=` lub SymPy nie może sparsować wyrażeń |

## Powiązane

- [Faktoryzacja](./faktoryzacja.md)
- [Nierówności](./nierownosci.md)
