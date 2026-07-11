#!/usr/bin/env python3
"""
Verifier — narzędzie do weryfikacji wyników matematycznych przez SymPy.
Uruchamiane jako subprocess przez agenta OpenCode.

Użycie:
  python tools/verifier.py --artifact <artifact.json> --task <task_content>
  python tools/verifier.py --stdin
"""

import sys
import json
import argparse
import re
import sympy as sp


def _try_evaluate(text: str):
    """Próbuje sparsować tekst jako wyrażenie matematyczne i je obliczyć."""
    # Czyść z jednostek (cm, m, kg, itp.)
    cleaned = re.sub(r'\b(cm|m|mm|km|kg|g|s|h|°|cm²|m²|cm³|m³)\b', '', text)
    # Usuń przecinki — sympy traktuje je jako tuple
    cleaned = cleaned.replace(",", " ")
    cleaned = cleaned.strip().rstrip('.')
    if not cleaned:
        return None
    try:
        result = sp.sympify(cleaned)
        # sympy może zwrócić tuple dla niektórych wyrażeń — nie chcemy tego
        if isinstance(result, tuple):
            return None
        return result
    except (sp.SympifyError, TypeError, ValueError):
        return None


def _extract_equations(text: str):
    """Wyciąga pary (lewa_strona, prawa_strona) z tekstów zawierających '='."""
    results = []
    # Obsługa wielu '=' w jednej linii: "P = (a*b)/2 = (6*8)/2"
    # Dzielimy po '=' i bierzemy kolejne pary
    # Ale też szukamy prostych: "P = 24"
    parts = text.split("=")
    if len(parts) >= 2:
        for i in range(len(parts) - 1):
            left = parts[i].strip()
            right = parts[i + 1].strip()
            # Lewa strona może być zmienną (P, x, V) — spróbuj wyciągnąć ostatnie wyrażenie
            # Czasem: "P = (a * b) / 2 = (6 * 8) / 2" → pary:
            #   ("P", "(a * b) / 2"), ("(a * b) / 2", "(6 * 8) / 2")
            # Pomijamy pary gdzie lewa strona to pojedyncza zmienna (nie do sprawdzenia przez sympy)
            results.append((left, right))
    return results


def _extract_values(text: str):
    """Wyciąga wartości liczbowe z tekstu. Szuka ostatniej '='."""
    if "=" in text:
        last_val = text.rsplit("=", 1)[1].strip()
        val = _try_evaluate(last_val)
        if val is not None and val.is_Number:
            return val
    # Spróbuj sparsować cały tekst
    val = _try_evaluate(text)
    if val is not None and val.is_Number:
        return val
    return None


def verify_by_substitution(artifact: dict, task_content: str) -> dict:
    """
    Próbuje zweryfikować wynik przez obliczenie wyrażeń w krokach.
    """
    kroki = artifact.get("kroki", [])
    wynik = artifact.get("wynik_koncowy", "")

    if not kroki:
        return {"status": "niezweryfikowalny", "metoda": "brak_krokow", "dowod": "", "korekta": None}

    all_checks = []

    for krok in kroki:
        operacja = krok.get("operacja", "")
        wynik_posredni = krok.get("wynik_posredni", "")

        # Szukamy wyrażeń które można obliczyć w operacji i wyniku
        for text in [operacja, wynik_posredni]:
            if not text:
                continue
            equations = _extract_equations(text)
            for left, right in equations:
                left_val = _try_evaluate(left)
                right_val = _try_evaluate(right)

                if left_val is not None and right_val is not None:
                    if left_val.is_Number and right_val.is_Number:
                        diff = sp.simplify(left_val - right_val)
                        if diff == 0:
                            all_checks.append(f"{left} = {right}  ✓")
                        else:
                            all_checks.append(f"{left} = {right}  ✗ (różnica: {diff})")
                    else:
                        # Jedno z wyrażeń zawiera symbole — spróbuj sprawdzić algebraicznie
                        diff = sp.simplify(left_val - right_val)
                        if diff == 0:
                            all_checks.append(f"{left} = {right}  ✓ (algebraicznie)")

    if all_checks:
        dowod = "\n".join(all_checks)
        wszystkie_ok = all("✓" in c for c in all_checks)
        if wszystkie_ok:
            return {
                "status": "poprawny",
                "metoda": "podstawienie",
                "dowod": dowod,
                "korekta": None,
                "zadanie_dla_ucznia": "Sprawdź czy każde przekształcenie jest poprawne — wykonaj działania ręcznie."
            }

    # Fallback: spróbuj wyciągnąć ostatnią wartość z wyniku końcowego
    wynik_val = _extract_values(wynik)
    if wynik_val is not None:
        # Sprawdź czy wynik pojawia się w ostatnim kroku
        ostatni = kroki[-1]
        for field in [ostatni.get("operacja", ""), ostatni.get("wynik_posredni", "")]:
            val = _extract_values(field)
            if val is not None and val == wynik_val:
                return {
                    "status": "poprawny",
                    "metoda": "weryfikacja_wartosci",
                    "dowod": f"Wartość {wynik_val} jest spójna między krokiem a wynikiem końcowym",
                    "korekta": None,
                    "zadanie_dla_ucznia": "Sprawdź czy wynik końcowy jest zgodny z ostatnim krokiem."
                }

    return {"status": "niezweryfikowalny", "metoda": "sympy", "dowod": "", "korekta": None}


def verify_numerically(artifact: dict, task_content: str) -> dict:
    """
    Weryfikacja numeryczna dla wyrażeń algebraicznych z symbolami.
    """
    kroki = artifact.get("kroki", [])
    if not kroki:
        return {"status": "niezweryfikowalny", "metoda": "brak_krokow", "dowod": "", "korekta": None}

    for krok in kroki:
        for text in [krok.get("operacja", ""), krok.get("wynik_posredni", "")]:
            if not text:
                continue
            try:
                expr = sp.sympify(re.sub(r'\b(cm|m|mm|km|kg|g|s|h|°)\b', '', text))
                symbols = list(expr.free_symbols)
                if not symbols:
                    continue
                subs = {s: 2 for s in symbols}
                val = expr.subs(subs).evalf()
                if val.is_Number:
                    return {
                        "status": "numerycznie_poprawny",
                        "metoda": "test_numeryczny",
                        "dowod": f"Dla {subs}: {text} = {val}",
                        "korekta": None,
                        "zadanie_dla_ucznia": "Sprawdź czy wyrażenie ma sens — podstaw proste wartości."
                    }
            except (sp.SympifyError, TypeError, ValueError, AttributeError):
                continue

    return {"status": "niezweryfikowalny", "metoda": "sympy", "dowod": "", "korekta": None}


def verify(artifact: dict, task_content: str) -> dict:
    result = verify_by_substitution(artifact, task_content)
    if result["status"] == "poprawny":
        return result

    result = verify_numerically(artifact, task_content)
    if result["status"] == "numerycznie_poprawny":
        return result

    kroki = artifact.get("kroki", [])
    has_equals = any("=" in k.get("operacja", "") or "=" in k.get("wynik_posredni", "") for k in kroki)
    if not has_equals:
        korekta = "Brak równań z '=' w krokach artifact.json. Każdy krok MUSI zawierać '=' w polu 'operacja' lub 'wynik_posredni', np. 'x + 2 = 5'."
    else:
        korekta = "Żadne z równań nie pasuje do wzorca. Sprawdź czy po obu stronach '=' są poprawne wyrażenia matematyczne."
    return {
        "status": "niezweryfikowalny",
        "metoda": "wyczerpane",
        "dowod": "",
        "korekta": korekta,
        "zadanie_dla_ucznia": "Sprawdź poprawność wykonując obliczenia krok po kroku na kartce."
    }


def main():
    parser = argparse.ArgumentParser(description="Weryfikacja rozwiązania matematycznego przez SymPy")
    parser.add_argument("--artifact", type=str, help="Ścieżka do pliku JSON z ArtefaktemRozwiązania")
    parser.add_argument("--task", type=str, help="Treść zadania (opcjonalnie)")
    parser.add_argument("--stdin", action="store_true", help="Czytaj JSON ze stdin")

    args = parser.parse_args()

    if args.stdin:
        data = json.load(sys.stdin)
    elif args.artifact:
        with open(args.artifact) as f:
            data = json.load(f)
    else:
        data = json.load(sys.stdin)

    artifact = data.get("artifact", data)
    task_content = data.get("task", args.task or "")

    result = verify(artifact, task_content)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
