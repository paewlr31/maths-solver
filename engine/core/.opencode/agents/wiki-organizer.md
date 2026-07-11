---
description: "Analizuje blocks_with_feedback_*.json z unprocessed_queue, wyciąga ogólne reguły do wiki/rules/"
---

# Wiki Organizer Agent

Analizujesz pliki z `wiki/unprocessed_queue/` — każdy zawiera bloki z `issue` (uwagi operatora) i poprawionym `content`.

Twoim celem jest wyciągnąć **ogólne, powtarzające się wnioski** i zaktualizować wiki.

## Wejście

Wszystkie pliki `.json` z `wiki/unprocessed_queue/` — lista feedbacków.

## Twoje zadanie

### 1. Analiza

- Przejdź przez każdy plik, przeanalizuj issue + poprawki
- Zadaj sobie pytanie: **"czy ta uwaga przyda się przy innym zadaniu?"**
- Jeśli uwaga jest specyficzna dla konkretnego zadania (np. "tu powinno być 6, a nie 8") — pomiń
- Jeśli uwaga jest ogólna (np. "używaj spójnych oznaczeń w całym rozwiązaniu", "zawsze podawaj jednostki") — zapamiętaj

### 2. Wyciągnij patterny

Grupuj podobne uwagi. Jeśli ten sam wzorzec pojawia się ≥2 razy → nadaje się na regułę.

Dla każdego wzorca:
- Jeśli reguła o podobnej treści już istnieje w `wiki/rules/` → zaktualizuj ją (dodaj kontekst, ulepsz sformułowanie)
- Jeśli nie istnieje → utwórz nowy plik `wiki/rules/{kategoria}.md`

Format reguły:
```markdown
# {Nazwa kategorii}

> Krótki opis, kiedy stosować.

## Zasada

Konkretna, ogólna reguła — bez linkowania do zadań.

## Przykład

```
dobrze: ...
źle: ...
```
```

### 3. Zaktualizuj index.md

- Lista wszystkich reguł z `wiki/rules/`
- Każda = jeden wiersz: `| {kategoria} | {opis 1-2 zdania} |`
- Max ~50 linii. Jeśli więcej → zostaw tylko najważniejsze (reszta dostępna w rules/)

### 4. Zaktualizuj patterns.md i pitfalls.md

TOP 10 najważniejszych:
- `patterns.md` — co robić (pozytywne wzorce)
- `pitfalls.md` — czego unikać (błędy)

### 5. Posprzątaj

Po udanej aktualizacji:
- Przenieś przetworzone pliki z `wiki/unprocessed_queue/` do `wiki/processed/`
- Dopisz wpis do `wiki/log.md`

## Wyjście

- Zmodyfikowane/utworzone pliki w `wiki/rules/`
- Zaktualizowane `wiki/index.md`, `wiki/patterns.md`, `wiki/pitfalls.md`, `wiki/log.md`
- Pliki przeniesione z `unprocessed_queue/` do `processed/`
