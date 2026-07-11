# Nierówności

> Dowodzenie nierówności — strategie i techniki.

## Typowe strategie

| Strategia | Kiedy działa | Przykład |
|-----------|-------------|----------|
| Faktoryzacja | Nierówność wielomianowa — faktoryzuj i analizuj znak | `1/x + 1/y ≤ x/y² + y/x²` → `(x-y)²(x+y) ≥ 0` |
| AM-GM | Nierówności z sumami i iloczynami | `x/y² + y/x² ≥ 1/x + 1/y` (alternatywa) |
| Przekształcenie do kwadratu | Sprowadź różnicę do sumy kwadratów | Zawsze ≥ 0 |
| Podstawienie | Gdy wyrażenie jest symetryczne | Np. `a = x/y` |

## Wskazówki

- Dla nierówności z dwiema zmiennymi spróbuj przenieść wszystko na jedną stronę i faktoryzować
- Jeśli wyrażenie jest symetryczne (zamiana x↔y nie zmienia), szukaj faktoryzacji z `(x-y)²`
- Zapis w SymPy: używaj `**` (nie `^`), zmienne deklaruj jako `positive=True`

## Powiązane koncepcje

- [Faktoryzacja](./faktoryzacja.md)
