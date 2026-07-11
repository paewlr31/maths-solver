# Co szło źle i jak poprawić

> Błędy i korekty. Szczegóły per-koncepcja w [concepts/](./concepts/).

---

## Błędy ogólne

| Błąd | Korekta | Jak unikać |
|------|---------|------------|
| Kroki zbyt ogólne ("Obliczamy pole" bez liczb) | Dodaj konkretne wartości: `(6·8)/2 = 48/2 = 24` | Każdy krok algebraiczny musi mieć `=` — patrz [SymPy weryfikacja](./concepts/sympy-weryfikacja.md) |
| `^` zamiast `**` w SymPy | Używaj `**` dla potęg | SymPy traktuje `^` jako XOR (operator bitowy) |
| Brak `=` w `wynik_posredni` | Dodaj pełne równanie: `x³ - x²y = x²(x - y)` | Verifier potrzebuje `=` by wyodrębnić pary wyrażeń |
| Tekst zamiast wyrażeń w `operacja` | Używaj czystych wyrażeń matematycznych | `operacja`: "x³ - x²y = x²(x - y)", nie "Wyciągam x²" |
| Pominięcie podkroku (brak pełnego zapisu pośredniego) | Dziel operację na podkroki: najpierw zapisz operację na obu stronach, potem uprość | Zamiast tylko `x - 5x = 10`, zapisz `x - 5x = 5x + 10 - 5x`, a potem `-4x = 10` — patrz [Równania liniowe](./concepts/rownania-liniowe.md) |
| Brak wyjaśnienia "dlaczego" w krokach 3–5 | Po każdym przekształceniu dodaj zdanie motywujące: cel operacji, a nie tylko opis | "Skracamy ułamek, żeby wynik był w najprostszej postaci" zamiast samego "Skracamy ułamek przez 2" |
| Powtórzenie `x =` w kroku skracania ułamka | Gdy $x$ jest już wyznaczone, przekształcaj sam ułamek, nie powtarzaj `x =` | Zamiast `$x = -\frac{10}{4} = -\frac{5}{2}$` napisz `$-\frac{10}{4} = -\frac{5}{2}$` |

## Powiązane koncepcje

- [SymPy weryfikacja](./concepts/sympy-weryfikacja.md)
- [Równania liniowe](./concepts/rownania-liniowe.md)
