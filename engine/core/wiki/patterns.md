# Schematy które działają

> Ogólne wzorce rozwiązań. Szczegółowe strategie per-koncepcja w [concepts/](./concepts/).

---

## Strategie ogólne

- **Dzielenie na małe kroki**: Identyfikacja → wzór → podstawienie → obliczenie → wynik. Każdy krok zawiera konkretne wartości.
- **Weryfikowalność**: Każdy krok MUSI zawierać `=` — patrz [SymPy weryfikacja](./concepts/sympy-weryfikacja.md).
- **Równania liniowe**: Standardowa strategia 5 kroków — przeniesienie, redukcja, dzielenie, skrócenie — patrz [Równania liniowe](./concepts/rownania-liniowe.md).
- **Nierówności algebraiczne**: Faktoryzacja do kwadratu różnicy — patrz [Nierówności](./concepts/nierownosci.md).
- **Jednostki**: Wyraźnie oddzielać jednostki (cm dla długości, cm² dla pola).

## Powiązane koncepcje

- [Faktoryzacja](./concepts/faktoryzacja.md)
- [Nierówności](./concepts/nierownosci.md)
- [Równania liniowe](./concepts/rownania-liniowe.md)
- [SymPy weryfikacja](./concepts/sympy-weryfikacja.md)
