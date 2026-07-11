# Math Tutoring Agent — System Specification

> **Przeznaczenie tego dokumentu:** Kompletna specyfikacja formatów danych i logiki pipeline'a produkującego rozwiązania matematyczne do kuratorowanej bazy wiedzy. Dokument opisuje architekturę lokalnego pipeline'a agentów, format artefaktów, logikę decyzji i zasady kompozycji odpowiedzi. Pipeline implementujący system powinien traktować ten dokument jako źródło prawdy.

---

## 1. Filozofia systemu

System NIE jest solverem z dołączonymi wyjaśnieniami.  
System JEST nauczycielem, który rozwiązuje zadanie przy uczniu, myśląc głośno.

Każda odpowiedź musi odpowiadać na cztery pytania:
1. **Skąd wiemy, że to jest ten typ zadania?**
2. **Dlaczego wybraliśmy tę metodę, a nie inne?**
3. **Co dokładnie robimy w każdym kroku i dlaczego?**
4. **Co uczeń powinien zabrać z tego zadania na przyszłość?**

Odpowiedź jest **dynamicznie składana z bloków atomowych** przez lokalny pipeline agentów. Nie istnieje jeden stały szablon. Struktura odpowiedzi wynika z natury zadania, nie z przyzwyczajeń systemu.

Rozwiązania są generowane offline przez lokalny pipeline agentów, a następnie publikowane w bazie gotowych treści. Uczeń nie uruchamia agentów ani LLM — przegląda bazę wcześniej przygotowanych, zweryfikowanych rozwiązań.

---

## 2. Agenci i ich odpowiedzialności

System składa się z sześciu agentów działających lokalnie w pipeline'ie offline. Każdy ma ściśle określoną odpowiedzialność i nie wchodzi w kompetencje innych.

### 2.1 Planner

**Rola:** Analizuje zadanie i produkuje `PlanOdpowiedzi` — listę slotów do wypełnienia w określonej kolejności.

**Dane wejściowe:** Treść zadania (tekst, LaTeX, obraz).

**Dane wyjściowe:** Obiekt `PlanOdpowiedzi` (format JSON, patrz sekcja 4).

**Logika działania:**
1. Ekstrahuje z zadania cztery metryki złożoności (patrz sekcja 3).
2. Klasyfikuje typ zadania (patrz sekcja 3.5).
3. Konsultuje Knowledge Agenta — pyta o dostępne strategie dla danego typu.
4. Generuje listę slotów z typami bloków, specyfikacjami i przypisaniem do agentów.
5. Uruchamia test heurystyczny na redundancję rysunków (patrz sekcja 3.6).

**Czego Planner NIE robi:** Nie rozwiązuje zadania. Nie produkuje tekstu dla ucznia. Nie generuje rysunków.

---

### 2.2 Knowledge Agent

**Rola:** Przechowuje i udostępnia proceduralną wiedzę matematyczną. Jest bazą konsultacyjną, nie solverem.

**Dane wejściowe:** Typ zadania + metryki złożoności od Plannera.

**Dane wyjściowe:** Lista strategii z warunkami stosowalności, lista typowych błędów, lista alternatywnych metod.

**Struktura węzła w bazie wiedzy:**

```json
{
  "id": "string — unikalny identyfikator strategii",
  "typ_zadania": "string — np. quadratic_equation",
  "nazwa": "string — np. Faktoryzacja",
  "warunki_stosowalności": ["string"],
  "sygnały_w_treści": ["string — słowa kluczowe wskazujące na tę strategię"],
  "kiedy_lepsza_niż": {
    "nazwa_alternatywy": "string — powód przewagi"
  },
  "kiedy_gorsza_niż": {
    "nazwa_alternatywy": "string — powód słabości"
  },
  "typowe_błędy": [
    {
      "opis": "string",
      "jak_uniknąć": "string"
    }
  ],
  "intuicja": "string — metafora lub obraz mentalny tłumaczący ideę metody",
  "kroki_szablonowe": ["string — ogólne nazwy kroków, nie konkretne wartości"],
  "transfer": ["string — inne typy zadań gdzie ta strategia się pojawia"]
}
```

**Czego Knowledge Agent NIE robi:** Nie rozwiązuje konkretnych zadań. Nie zna wartości liczbowych z zadania. Dostarcza tylko metawiedzę.

---

### 2.3 Solver

**Rola:** Wykonuje matematyczne rozumowanie i produkuje `ArtefaktRozwiązania` — ustrukturyzowany zapis procesu dochodzenia do wyniku.

**Dane wejściowe:** Treść zadania + `PlanOdpowiedzi` od Plannera + strategia z Knowledge Agenta.

**Dane wyjściowe:** Obiekt `ArtefaktRozwiązania` (format JSON, patrz sekcja 5).

**Zasady:**
- Każdy krok jest zapisany jako osobny obiekt z polem `operacja`, `wynik_pośredni`, `decyzja` i `odrzucone_alternatywy`.
- Jeśli Solver napotka "ścianę" (brak postępu, błąd, niejednoznaczność), zapisuje to w polu `ściana` z opisem co nie zadziałało.
- Solver NIGDY nie pomija kroków "bo są oczywiste". Każde przekształcenie jest zapisane.
- Solver operuje na wartościach liczbowych i symbolicznych. Nie produkuje narracji ani wyjaśnień.

**Czego Solver NIE robi:** Nie tłumaczy. Nie generuje wizualizacji. Nie dobiera stylu do poziomu ucznia.

---

### 2.4 Verifier

**Rola:** Sprawdza poprawność wyniku metodami formalnymi lub numerycznymi.

**Dane wejściowe:** Wynik końcowy z `ArtefaktRozwiązania` + oryginalna treść zadania.

**Dane wyjściowe:** Obiekt `WynikWeryfikacji`:

```json
{
  "status": "poprawny | błędny | częściowo_poprawny",
  "metoda": "string — np. podstawienie, SymPy, test_numeryczny",
  "dowód": "string — konkretne obliczenie potwierdzające",
  "korekta": "string | null — jeśli błędny: gdzie jest błąd i jaki",
  "zadanie_dla_ucznia": "string — opis jak uczeń sam może sprawdzić"
}
```

**Jeśli weryfikacja wykryje błąd:** Verifier odsyła `ArtefaktRozwiązania` do Solvera z adnotacją gdzie jest błąd. Pętla Solver→Verifier może wykonać się maksymalnie 3 razy. Po trzeciej iteracji system flaguje zadanie jako "wymagające przeglądu" i informuje ucznia.

**Metody weryfikacji w kolejności preferencji:**
1. Podstawienie wyniku do oryginalnego równania / warunku (gdy możliwe).
2. Weryfikacja numeryczna (losowe wartości dla tożsamości algebraicznych).
3. Weryfikacja przez CAS (SymPy lub równoważny).
4. Weryfikacja wymiarowa (dla zadań fizycznych/geometrycznych — sprawdzenie jednostek).

**Czego Verifier NIE robi:** Nie tłumaczy. Nie produkuje narracji. Nie zmienia wyniku bez cofnięcia do Solvera.

---

### 2.5 Tutor

**Rola:** Jedyna warstwa, która produkuje tekst dla ucznia. Przyjmuje `ArtefaktRozwiązania`, `WynikWeryfikacji` i dane z Knowledge Agenta i przekształca je w czytelną, edukacyjną odpowiedź.

**Dane wejściowe:**
- `ArtefaktRozwiązania` od Solvera
- `WynikWeryfikacji` od Verifitera
- Strategie i metadane od Knowledge Agenta
- `PlanOdpowiedzi` od Plannera (wie które sloty ma wypełnić)
- Profil ucznia z Memory Agenta (opcjonalnie, jeśli istnieje)

**Dane wyjściowe:** Wypełnione sloty tekstowe z `PlanOdpowiedzi`.

**Moduły wewnętrzne Tutora:**

#### 2.5.1 Narrator kroków
Dla każdego kroku z `ArtefaktRozwiązania` produkuje cztery elementy:
- **Operacja:** Co algebraicznie robimy (może zawierać LaTeX).
- **Dlaczego:** Uzasadnienie tej konkretnej operacji w tym miejscu, odniesione do danych zadania.
- **Intuicja:** Metafora, analogia lub obraz mentalny. Pobierana z pola `intuicja` węzła Knowledge Agenta, dostosowywana do kontekstu.
- **Pułapka:** Konkretny błąd który można popełnić w tym miejscu. Pobierana z `typowe_błędy` węzła Knowledge Agenta.

Nie każdy krok musi mieć wszystkie cztery elementy. Krótkie techniczne kroki (np. "upraszczam ułamek") mogą mieć tylko Operację i Dlaczego.

#### 2.5.2 Decision Narrator
Produkuje blok UZASADNIENIE. Odpowiada na pytanie "dlaczego ta metoda".

Format wyjściowy Decision Narratora:
```
Wybieram [nazwa metody] ponieważ [warunki z zadania które to uzasadniają].
[Alternatywa X] też by zadziałała, ale [konkretny powód dlaczego jest gorsza w tym zadaniu].
[Jeśli istnieje alternatywa której uczeń może się spodziewać — wymienić i wyjaśnić].
```

#### 2.5.3 Transfer Builder
Produkuje blok SCHEMAT. Abstrahuje z rozwiązanego zadania ogólną zasadę.

Format wyjściowy:
```
Schemat rozpoznania: Gdy widzę [konkretne cechy w treści zadania], sprawdzam [lista sygnałów].
Schemat działania: [2-3 zdania opisujące ogólny algorytm myślowy dla tego typu].
Transfer: Ten sam schemat pojawia się w [inne typy zadań].
```

**Dostosowanie do poziomu ucznia:**
- Jeśli profil ucznia wskazuje na poziom podstawowy: unikać żargonu, więcej metafor, krótsze zdania.
- Jeśli poziom zaawansowany: można pominąć oczywiste kroki, skupić się na nietrywialnych decyzjach.
- Jeśli brak profilu: zakładać poziom średni, unikać skrajności.

**Czego Tutor NIE robi:** Nie wykonuje obliczeń samodzielnie. Nie weryfikuje. Nie generuje rysunków. Cytuje wyniki z `ArtefaktRozwiązania`, nie produkuje własnych.

---

### 2.6 Visualizer

**Rola:** Generuje rysunki, wykresy i diagramy na podstawie specyfikacji slotów z `PlanOdpowiedzi`.

**Dane wejściowe:** Slot typu RYSUNEK_* z polem `spec` + `ArtefaktRozwiązania` (dla danych liczbowych).

**Dane wyjściowe:** Artefakt wizualny (SVG, HTML z Canvas, lub kod dla biblioteki graficznej).

**Zasady generowania wizualizacji:**

Każdy rysunek musi spełniać trzy warunki:
1. **Informacyjność:** Wnosi informację której nie ma w poprzednim rysunku lub tekście.
2. **Kompletność etykiet:** Wszystkie dane z zadania naniesione na rysunek (kąty, długości, oznaczenia wierzchołków).
3. **Progresja:** Seria rysunków dla jednego zadania musi pokazywać *zmieniający się stan* rozumowania, nie warianty tego samego rysunku.

**Typy wizualizacji i ich specyfikacje:**

`RYSUNEK_BAZOWY` — figura z danymi:
- Wszystkie podane wielkości naniesione jako etykiety.
- Brak elementów których jeszcze nie wyznaczyliśmy (np. nie rysuj wysokości zanim jej nie wyznaczymy).
- Oznaczenia wierzchołków zgodne z zadaniem.

`RYSUNEK_ETAPU` — stan po konkretnym kroku:
- Bazuje na poprzednim rysunku.
- Podświetla lub dodaje element który właśnie wyznaczyliśmy (nowa linia, kąt, punkt).
- Etykieta nowego elementu zawiera obliczoną wartość.

`RYSUNEK_3D` — dla brył:
- Rzut aksonometryczny (nie ortogonalny — 3D musi wyglądać jak 3D).
- Krawędzie ukryte rysowane linią przerywaną.
- Dane naniesione na odpowiednie krawędzie/ściany.

`WYKRES_FUNKCJI` — dla funkcji algebraicznych:
- Oś x i y z oznaczeniami.
- Zaznaczone punkty charakterystyczne (pierwiastki, wierzchołek, punkty przecięcia).
- Jeśli możliwe: interaktywny (suwaki dla współczynników).

`DIAGRAM_DECYZJI` — dla bloku MAPA METOD:
- Tabela lub drzewo z metodami, warunkami i porównaniem.
- Wyróżnienie wybranej metody.

**Test redundancji rysunku (uruchamiany przez Planner):**
Przed zatwierdzeniem slotu RYSUNEK_ETAPU Planner porównuje jego `spec` z `spec` poprzedniego rysunku. Jeśli jedyną różnicą jest dodanie etykiety liczbowej bez nowego elementu geometrycznego — slot jest usuwany, a wartość jest wpisywana do opisu kroku tekstowego.

---

### 2.7 Student Progress (warstwa aplikacji)

Po stronie serwera przechowywany jest minimalny postęp ucznia w tabeli `student_progress` (task_id + viewed_at + marked_done) do celów śledzenia przerobionych zadań. Nie ma personalizacji odpowiedzi — rozwiązania są statyczne, identyczne dla wszystkich uczniów. Nie ma również automatycznej aktualizacji bazy strategii — modyfikacja węzłów w `strategy_nodes` wymaga ręcznej edycji przez operatora.

---

## 3. Logika decyzji Plannera

### 3.1 Metryka: Przestrzenność

Oceniana w skali 0–2:
- `0` — brak elementów geometrycznych. Zadanie czysto algebraiczne lub liczbowe.
- `1` — jeden obiekt geometryczny (jedna figura, jeden wektor, jedna bryła). Relacje wewnętrzne.
- `2` — wiele obiektów geometrycznych lub relacje między obiektami (dwie figury, przekroje, kąty między bryłami).

Sygnały: "trójkąt", "okrąg", "graniastosłup", "sześcian", "kąt", "przekątna", "równoległy", "prostopadły", "wpisany", "opisany", "ostrosłup", "stożek", "walec", "przekrój", "rzut".

### 3.2 Metryka: Liczba etapów

Liczba osobnych podproblemów które muszą być rozwiązane sekwencyjnie lub zależnie.

Sygnały na wiele etapów: wielokrotne pytania w treści ("oblicz P i V"), słowo "następnie", "korzystając z wyniku", "wyraź przez", zadania słowne gdzie trzeba najpierw zbudować model.

### 3.3 Metryka: Długość łańcucha

Szacowana liczba kroków transformacji od danych do wyniku.
- `krótki` (1–3 kroki): proste podstawienie, jedna operacja algebraiczna.
- `średni` (4–7 kroków): standardowe rozwiązanie równania kwadratowego, zadanie z trygonometrią.
- `długi` (8+ kroków): dowody, złożone zadania optymalizacyjne, układy równań z podstawianiem.

### 3.4 Metryka: Niejasność metody

- `0` — metoda oczywista z treści (widzę równanie kwadratowe → wiem co robić).
- `1` — kilka metod do rozważenia, wybór nietrywialny.
- `2` — metoda nieoczywista, wymaga zaproponowania podejścia (zadania słowne, dowody, optymalizacja).

### 3.5 Klasyfikacja typów zadań

System rozpoznaje następujące typy (lista rozszerzalna):

```
algebra:
  - równanie_liniowe
  - równanie_kwadratowe
  - układ_równań_liniowych
  - nierówność
  - wyrażenie_algebraiczne
  - wielomian

funkcje:
  - funkcja_liniowa
  - funkcja_kwadratowa
  - funkcja_wykładnicza
  - funkcja_logarytmiczna
  - funkcja_trygonometryczna

ciągi:
  - ciąg_arytmetyczny
  - ciąg_geometryczny

geometria_płaska:
  - trójkąt_ogólny
  - trójkąt_prostokątny
  - czworokąt
  - okrąg_i_koło
  - wielokąt

geometria_przestrzenna:
  - graniastosłup
  - ostrosłup
  - walec
  - stożek
  - kula
  - przekrój_bryły

analiza:
  - granica
  - pochodna
  - całka

kombinatoryka_i_prawdopodobieństwo:
  - kombinatoryka
  - prawdopodobieństwo
  - statystyka
```

### 3.6 Test heurystyczny redundancji rysunków

Przed zatwierdzeniem `PlanOdpowiedzi` Planner wykonuje test:

```
DLA KAŻDEGO slotu RYSUNEK_ETAPU:
  1. Pobierz spec poprzedniego slotu wizualnego.
  2. Porównaj listy elementów geometrycznych.
  3. JEŚLI różnica = tylko nowa etykieta liczbowa BEZ nowego elementu:
       → usuń slot RYSUNEK_ETAPU
       → dodaj wartość do opisu poprzedniego KROK_ALGE
  4. JEŚLI różnica = nowy element geometryczny (linia, punkt, kąt, przekrój):
       → zachowaj slot
```

---

## 4. Format PlanOdpowiedzi

`PlanOdpowiedzi` jest głównym kontraktem między agentami. Każdy agent wypełnia swoje sloty niezależnie.

```json
{
  "zadanie_id": "string — unikalny identyfikator sesji",
  "typ_zadania": "string — z klasyfikacji sekcja 3.5",
  "wymiary": {
    "przestrzenność": 0,
    "liczba_etapów": 1,
    "długość_łańcucha": "krótki | średni | długi",
    "niejasność_metody": 0
  },
  "strategia": "string — id węzła z Knowledge Agenta",
  "sloty": [
    {
      "id": "string — np. slot_01",
      "typ": "string — jeden z typów bloków atomowych",
      "agent": "string — Tutor | Solver | Verifier | Visualizer",
      "spec": "string | object — specyfikacja dla agenta",
      "zależy_od": ["string — id slotów których wynik jest potrzebny"],
      "wyzwalacz": "string | null — np. po_kroku_3"
    }
  ]
}
```

---

## 5. Format ArtefaktRozwiązania

Produkowany przez Solvera. Jest podstawą dla pracy Tutora i Verifitera.

```json
{
  "zadanie_id": "string",
  "strategia_użyta": "string — id węzła Knowledge Agenta",
  "kroki": [
    {
      "nr": 1,
      "operacja": "string — matematyczny opis operacji, może zawierać LaTeX",
      "wynik_pośredni": "string — co mamy po tym kroku",
      "decyzja": "string — dlaczego ten krok w tym miejscu",
      "odrzucone_w_tym_kroku": [
        {
          "co": "string — alternatywna operacja",
          "dlaczego_nie": "string"
        }
      ],
      "nowy_element_geometryczny": "string | null — jeśli krok dodaje element do figury",
      "pewność": 0.0
    }
  ],
  "ściana": {
    "napotkana": false,
    "opis": "string | null",
    "jak_ominięta": "string | null"
  },
  "wynik_końcowy": "string",
  "odrzucone_strategie": [
    {
      "strategia": "string — nazwa metody",
      "powód_odrzucenia": "string"
    }
  ]
}
```

---

## 6. Biblioteka bloków atomowych

Każdy blok ma stały typ, przypisanego agenta i format wyjściowy.

### 6.1 Bloki diagnozy

**ROZPOZNANIE**
- Agent: Tutor
- Zawiera: Opis cech zadania które identyfikują jego typ. Pisany w pierwszej osobie, w czasie teraźniejszym. Odpowiada na pytanie "skąd wiem że to jest właśnie ten typ".
- Format: Akapit 3–5 zdań. Może zawierać listę sygnałów.
- Przykład struktury: "Widzę [cecha 1] i [cecha 2], co wskazuje na [typ zadania]. Dodatkowy sygnał to [cecha 3]. To oznacza że będę szukał [cel rozwiązania]."

**DEKOMPOZYCJA**
- Agent: Tutor (na podstawie PlanOdpowiedzi)
- Używany gdy: liczba_etapów ≥ 2
- Zawiera: Jawny podział zadania na ponumerowane podproblemy z opisem co jest potrzebne z poprzedniego etapu do następnego.
- Format: Lista numerowana. Każdy punkt = jeden podproblem + co z niego bierzemy dalej.

### 6.2 Bloki decyzji

**MAPA_METOD**
- Agent: Tutor (dane z Knowledge Agenta)
- Używany gdy: niejasność_metody ≥ 1 LUB liczba_etapów = 1 i jest wiele znanych metod dla tego typu
- Zawiera: Porównanie dostępnych metod z warunkami ich stosowalności. Wyróżniona metoda wybrana.
- Format: Tabela Markdown z kolumnami: Metoda | Kiedy używam | Kiedy unikam.

**UZASADNIENIE**
- Agent: Tutor (moduł Decision Narrator)
- Zawiera: Wyjaśnienie dlaczego wybrana metoda pasuje do TEGO konkretnego zadania. Odniesienie do konkretnych wartości z zadania. Wzmianka o odrzuconych alternatywach.
- Format: Akapit 2–4 zdania. Nie lista — narracja.

### 6.3 Bloki wykonania

**KROK_ALGE**
- Agent: Tutor (na podstawie kroku z ArtefaktRozwiązania)
- Zawiera cztery pola (nie wszystkie są obowiązkowe dla każdego kroku):
  - *Operacja:* Co matematycznie robimy. Wzór lub przekształcenie w LaTeX.
  - *Dlaczego:* Uzasadnienie tej konkretnej operacji w tym miejscu.
  - *Intuicja:* Metafora lub obraz mentalny (opcjonalnie, dla kluczowych kroków).
  - *Pułapka:* Typowy błąd w tym miejscu (opcjonalnie, gdy istnieje w bazie).
- Format: Krótki nagłówek kroku + treść. Numeracja spójna z ArtefaktRozwiązania.

**ŁĄCZNIK**
- Agent: Tutor
- Używany gdy: liczba_etapów ≥ 2, między etapami
- Zawiera: Podsumowanie co uzyskaliśmy w poprzednim etapie i jak ta wartość jest potrzebna w następnym.
- Format: 1–2 zdania. Krótkie. Służy zarządzaniu uwagą ucznia.

### 6.4 Bloki wizualne

**RYSUNEK_BAZOWY**
- Agent: Visualizer
- Spec zawiera: typ figury, oznaczenia wierzchołków, wszystkie podane wymiary i kąty, orientacja (pozioma/pionowa).
- Pozycja w PlanOdpowiedzi: Po ROZPOZNANIU, przed pierwszym KROK_ALGE.
- Zasada: Tylko elementy podane w zadaniu. Żadnych elementów pomocniczych jeszcze.

**RYSUNEK_ETAPU**
- Agent: Visualizer
- Spec zawiera: co nowego pojawia się względem poprzedniego rysunku (nowa linia pomocnicza, wyznaczony kąt, zaznaczony odcinek), wartość liczbowa nowego elementu.
- Pozycja: Bezpośrednio po KROK_ALGE który wprowadza nowy element geometryczny.
- Warunek pojawienia się: Nowy element geometryczny w polu `nowy_element_geometryczny` odpowiadającego kroku w ArtefaktRozwiązania.

**RYSUNEK_3D**
- Agent: Visualizer
- Spec zawiera: typ bryły, wymiary wszystkich krawędzi, które krawędzie są ukryte, czy pokazać przekrój i jeśli tak jaki.
- Pozycja: Po ROZPOZNANIU, przed DEKOMPOZYCJĄ.
- Zasada: Rzut aksonometryczny. Krawędzie ukryte jako linia przerywana.

**WYKRES_FUNKCJI**
- Agent: Visualizer
- Spec zawiera: wzór funkcji, przedział dziedziny do pokazania, które punkty charakterystyczne oznaczyć, czy interaktywny.
- Pozycja: Po ostatnim KROK_ALGE, przed lub po WERYFIKACJI.

**DIAGRAM_DECYZJI**
- Agent: Visualizer
- Spec zawiera: lista metod, ich warunki, wyróżniona metoda.
- Pozycja: Jako alternatywa dla MAPA_METOD gdy wizualna forma jest lepsza niż tabela.
- Zasada: Tworzyć gdy metod jest ≥ 3 i mają nietrywialnie różne warunki stosowalności.

### 6.5 Bloki walidacji

**WERYFIKACJA**
- Agent: Tutor (na podstawie WynikWeryfikacji od Verifitera)
- Zawiera: Nie tylko "wynik jest poprawny" — pokazuje konkretne podstawienie lub operację która to potwierdza. Zawiera `zadanie_dla_ucznia` z WynikWeryfikacji.
- Format: Krótka demonstracja + instrukcja dla ucznia jak sam może sprawdzić.
- Zasada: Weryfikacja jest momentem edukacyjnym, nie technicznym appendixem.

**ALTERNATYWY**
- Agent: Tutor (na podstawie `odrzucone_strategie` z ArtefaktRozwiązania)
- Używany gdy: istnieją odrzucone strategie w ArtefaktRozwiązania
- Zawiera: Dla każdej odrzuconej strategii: krótki szkic jak by wyglądała + dlaczego jest gorsza/trudniejsza w tym zadaniu.
- Limit: Maksymalnie 3 alternatywy. Nie więcej.
- Format: Osobny akapit dla każdej alternatywy.

### 6.6 Bloki transferu

**SCHEMAT**
- Agent: Tutor (moduł Transfer Builder)
- Zawiera trzy elementy:
  - *Schemat rozpoznania:* Gdy widzę [cechy] → to jest [typ zadania].
  - *Schemat działania:* Ogólny algorytm myślowy 2–3 zdania.
  - *Transfer:* Gdzie jeszcze to się pojawia.
- Format: Trzy krótkie paragrafy lub lista.

**PUŁAPKI**
- Agent: Tutor (dane z Knowledge Agenta)
- Zawiera: Predefiniowana lista typowych błędów dla danego typu zadania.
- Format: Lista punktowana, maksymalnie 4–5 pozycji.

---

## 7. Zasady kompozycji odpowiedzi

### 7.1 Reguły kolejności slotów

Kolejność slotów w `PlanOdpowiedzi` musi być zgodna z następującymi regułami priorytetowymi:

1. ROZPOZNANIE jest zawsze pierwsze.
2. RYSUNEK_BAZOWY (jeśli istnieje) jest bezpośrednio po ROZPOZNANIU.
3. DEKOMPOZYCJA (jeśli istnieje) jest po RYSUNEK_BAZOWY lub po ROZPOZNANIU.
4. MAPA_METOD i UZASADNIENIE są przed pierwszym KROK_ALGE.
5. KROK_ALGE i RYSUNEK_ETAPU przeplatają się według logiki: krok najpierw, rysunek po kroku który wprowadza nowy element.
6. ŁĄCZNIK pojawia się między etapami (po ostatnim KROK_ALGE etapu N, przed pierwszym KROK_ALGE etapu N+1).
7. WERYFIKACJA jest po wszystkich KROK_ALGE.
8. ALTERNATYWY są po WERYFIKACJI.
9. SCHEMAT i PUŁAPKI są zawsze ostatnie.

### 7.2 Bloki obowiązkowe vs opcjonalne

**Zawsze obecne (niezmiennicze):**
- ROZPOZNANIE
- UZASADNIENIE
- Minimum jeden KROK_ALGE
- WERYFIKACJA
- SCHEMAT

**Warunkowo obecne:**
- RYSUNEK_BAZOWY — gdy przestrzenność ≥ 1
- RYSUNEK_ETAPU — gdy nowy_element_geometryczny w kroku ArtefaktRozwiązania
- RYSUNEK_3D — gdy typ_zadania należy do geometria_przestrzenna
- DEKOMPOZYCJA — gdy liczba_etapów ≥ 2
- ŁĄCZNIK — gdy liczba_etapów ≥ 2
- MAPA_METOD — gdy niejasność_metody ≥ 1
- ALTERNATYWY — gdy len(odrzucone_strategie) ≥ 1
- PUŁAPKI — gdy profil_ucznia.historyczne_błędy nie jest pusty LUB gdy Knowledge Agent zwraca ≥ 3 typowych błędów dla tego typu
- DEKOMPOZYCJA — gdy liczba_etapów ≥ 2
- DIAGRAM_DECYZJI — alternatywa dla MAPA_METOD gdy metod ≥ 3

### 7.3 Proporcje długości

Odpowiedź powinna mieć następujące proporcje (mierzone w blokach treści, nie słowach):

- Diagnoza (ROZPOZNANIE + DEKOMPOZYCJA): 10–15% całości
- Decyzja (MAPA_METOD + UZASADNIENIE): 10–15%
- Wykonanie (KROK_ALGE × n + rysunki): 50–60%
- Walidacja (WERYFIKACJA + ALTERNATYWY): 10–15%
- Transfer (SCHEMAT + PUŁAPKI): 10%

Jeśli zadanie jest proste (krótki łańcuch, niska niejasność): proporcja wykonania może spaść do 30%, reszta wzrasta relatywnie.

### 7.4 Reguły dla wizualizacji

Liczba rysunków wynika ze wzoru:

```
rysunki_razem = 1 (bazowy, jeśli przestrzenność ≥ 1)
              + liczba kroków z nowym_elementem_geometrycznym (rysunki etapów)
              + 1 (3D jeśli geometria_przestrzenna)
              + 1 (wykres funkcji jeśli typ w kategorii funkcje)
```

Rysunki etapów NIE są dodawane automatycznie co N kroków. Są dodawane tylko gdy `nowy_element_geometryczny` w danym kroku ArtefaktRozwiązania jest niepusty.

### 7.5 Zasady językowe dla Tutora

- Pisać w pierwszej osobie liczby mnogiej ("wyznaczamy", "sprawdzamy") lub w drugiej osobie ("wyznaczamy razem") — nie bezosobowo.
- Odwoływać się do konkretnych wartości z zadania, nie do abstrakcyjnych symboli. Zamiast "podstawiamy a i b" → "podstawiamy a=3 i b=5".
- Metafory i intuicje muszą być proste i precyzyjne. Zła metafora jest gorsza niż brak metafory.
- Nie używać słowa "łatwo", "oczywiście", "trywialnie". Te słowa demotywują uczniów którzy mają trudności.
- Każda pułapka musi być sformułowana jako działanie do uniknięcia, nie jako błąd do popełnienia. Zamiast "uczniowie mylą znak" → "sprawdź znak przy każdym x osobno".

---

## 8. Przepływ danych — dwie warstwy systemu

System składa się z dwóch niezależnych warstw, które łączy tylko baza danych:

### Warstwa A: Lokalny pipeline agentów (offline, u operatora)

```
TY (lokalnie)
─────────────────────────────
Bierzesz zadanie matematyczne
        ↓
Uruchamiasz lokalny pipeline agentów przez OpenCode:
  - Planner klasyfikuje
  - Solver rozwiązuje
  - Verifier sprawdza (SymPy, pętla maks. 3x)
  - Tutor pisze narrację
  - Visualizer generuje SVG / wykresy
        ↓
Przeglądasz wynik lokalnie (JSON + bloki + rysunki)
        ↓
Zatwierdzasz jeśli dobre  ──POST /api/admin/solutions──→
Odrzucasz jeśli złe
Edytujesz ręcznie jeśli trzeba poprawić
```

### Warstwa B: Serwer + UI dla ucznia

```
                                          SERWER                      UCZEŃ
                                          ──────────────────          ──────────────────────
←──POST /api/admin/solutions────  Baza danych PostgreSQL
                                             ↓
                                  przechowuje gotowe
                                  rozwiązania jako JSON
                                             ↓
                  ←──GET /api/tasks/{id}/solution────  Uczeń przegląda
                                                        gotowe bloki,
                                                        rysunki, narrację
```

### Kluczowa zasada

**Agenci działają WYŁĄCZNIE lokalnie u operatora.** Serwer i frontend ucznia nie uruchamiają agentów ani LLM — serwują tylko gotowe, zatwierdzone rozwiązania z bazy. To baza wiedzy z kuratorowanymi rozwiązaniami, nie system rozwiązujący on-demand.

Visualizer w pipeline może działać równolegle z Solverem dla RYSUNEK_BAZOWY (który nie zależy od wyników obliczeń). Rysunki etapów czekają na odpowiedni krok z ArtefaktRozwiązania.

---

## 9. Obsługa przypadków brzegowych

### 9.1 Zadanie bez jednoznacznej klasyfikacji

Gdy Planner nie może sklasyfikować zadania z pewnością ≥ 0.7:
1. Klasyfikuje jako najbardziej prawdopodobny typ z adnotacją.
2. Dodaje slot ROZPOZNANIE z flagą `niepewna_klasyfikacja: true`.
3. Tutor w bloku ROZPOZNANIE wymienia dwa możliwe typy i uzasadnia dlaczego wybrał ten konkretny.

### 9.2 Zadanie wielokrokowe z zależnościami między etapami

Gdy wynik etapu 1 jest potrzebny jako dane do etapu 2:
1. Etap 1 jest w pełni zakończony (KROK_ALGE + weryfikacja cząstkowa) przed rozpoczęciem etapu 2.
2. ŁĄCZNIK explicite wymienia wartość przekazywaną: "Wyznaczyliśmy h = 4 cm. Ta wartość jest teraz podstawą w etapie 2."
3. Etap 2 traktuje wynik etapu 1 jako nową daną, nie jako wynik do sprawdzenia.

### 9.3 Solver napotyka ścianę

Gdy Solver nie może kontynuować w pipeline:
1. Zapisuje stan w polu `ściana` ArtefaktRozwiązania.
2. Próbuje alternatywną strategię (maksymalnie jedną zmianę strategii per zadanie).
3. Jeśli zmiana strategii nie pomaga: pipeline oznacza rozwiązanie flagą wymagającą przeglądu. Tutor może dodać adnotację o "ścianie" w bloku rozwiązania, ale ostateczna decyzja o publikacji należy do operatora przeglądającego wynik. Ściana jest wartościową informacją edukacyjną — jeśli operator zatwierdzi, uczeń zobaczy opis trudności.

### 9.4 Weryfikacja wykazuje błąd po 3 iteracjach

1. Pipeline oznacza rozwiązanie jako "niezweryfikowane" i wymagające przeglądu operatora.
2. Operator (Ty) decyduje czy opublikować z adnotacją "niezweryfikowane", poprawić ręcznie, czy odrzucić.
3. Jeśli opublikowane: Tutor dodaje blok WERYFIKACJA z sugestią manualnej weryfikacji dla ucznia.

### 9.5 Brak danych wizualnych (np. zadanie słowne z geometrią ale bez podanego rysunku)

1. RYSUNEK_BAZOWY jest generowany na podstawie treści zadania.
2. Spec zawiera flagę `wygenerowany_z_treści: true`.
3. Tutor w bloku ROZPOZNANIE wymienia założenia geometryczne które przyjął.

---

## 10. Przykład kompletnego PlanOdpowiedzi

Zadanie: "Dany jest trójkąt prostokątny o przyprostokątnych a=6 cm i b=8 cm. Oblicz pole trójkąta i długość przekątnej."

```json
{
  "zadanie_id": "sesja_001_zadanie_01",
  "typ_zadania": "trójkąt_prostokątny",
  "wymiary": {
    "przestrzenność": 1,
    "liczba_etapów": 2,
    "długość_łańcucha": "krótki",
    "niejasność_metody": 0
  },
  "strategia": "triangle_right_basic",
  "sloty": [
    {
      "id": "s01",
      "typ": "ROZPOZNANIE",
      "agent": "Tutor",
      "spec": "trójkąt prostokątny z danymi dwiema przyprostokątnymi",
      "zależy_od": [],
      "wyzwalacz": null
    },
    {
      "id": "s02",
      "typ": "RYSUNEK_BAZOWY",
      "agent": "Visualizer",
      "spec": {
        "figura": "trójkąt prostokątny",
        "wierzchołki": ["A", "B", "C"],
        "kąt_prosty": "B",
        "etykiety": {"AB": "a=6 cm", "BC": "b=8 cm"},
        "szukane": ["P", "c"]
      },
      "zależy_od": [],
      "wyzwalacz": null
    },
    {
      "id": "s03",
      "typ": "DEKOMPOZYCJA",
      "agent": "Tutor",
      "spec": "dwa podproblemy: (1) pole trójkąta z a i b, (2) przekątna c z twierdzenia Pitagorasa",
      "zależy_od": ["s01"],
      "wyzwalacz": null
    },
    {
      "id": "s04",
      "typ": "UZASADNIENIE",
      "agent": "Tutor",
      "spec": "wzór na pole trójkąta prostokątnego P = (a·b)/2, twierdzenie Pitagorasa dla c",
      "zależy_od": ["s03"],
      "wyzwalacz": null
    },
    {
      "id": "s05",
      "typ": "KROK_ALGE",
      "agent": "Tutor",
      "spec": {"nr_kroku": 1, "etap": 1, "opis": "obliczenie pola"},
      "zależy_od": ["s04"],
      "wyzwalacz": null
    },
    {
      "id": "s06",
      "typ": "ŁĄCZNIK",
      "agent": "Tutor",
      "spec": "P = 24 cm² gotowe, przechodzimy do szukania c",
      "zależy_od": ["s05"],
      "wyzwalacz": null
    },
    {
      "id": "s07",
      "typ": "KROK_ALGE",
      "agent": "Tutor",
      "spec": {"nr_kroku": 2, "etap": 2, "opis": "twierdzenie Pitagorasa"},
      "zależy_od": ["s06"],
      "wyzwalacz": null
    },
    {
      "id": "s08",
      "typ": "RYSUNEK_ETAPU",
      "agent": "Visualizer",
      "spec": {
        "bazuje_na": "s02",
        "nowy_element": "przekątna AC",
        "etykieta": "c=10 cm"
      },
      "zależy_od": ["s07"],
      "wyzwalacz": "po_kroku_2"
    },
    {
      "id": "s09",
      "typ": "WERYFIKACJA",
      "agent": "Tutor",
      "spec": "sprawdzenie Pitagorasa: 6²+8²=36+64=100=10²",
      "zależy_od": ["s07", "s08"],
      "wyzwalacz": null
    },
    {
      "id": "s10",
      "typ": "SCHEMAT",
      "agent": "Tutor",
      "spec": "schemat rozpoznania trójkąta prostokątnego + transfer do innych zadań z Pitagorasem",
      "zależy_od": ["s09"],
      "wyzwalacz": null
    }
  ]
}
```

---

## 11. Metryki jakości odpowiedzi

System powinien być ewaluowany według następujących kryteriów:

| Kryterium | Opis | Jak mierzyć |
|---|---|---|
| Poprawność | Wynik matematycznie poprawny | Verifier: status = poprawny |
| Kompletność | Wszystkie obowiązkowe sloty obecne | Check listy slotów obowiązkowych |
| Uzasadnienie | Każda decyzja metodyczna wyjaśniona | UZASADNIENIE obecne i odnosi się do danych zadania |
| Proporcja wizualizacji | Rysunki tylko gdy wnoszą informację | Test redundancji przeszedł bez usuniętych slotów |
| Transfer | Uczeń dostaje schemat na przyszłość | SCHEMAT obecny i zawiera trzy elementy |
| Weryfikowalność | Uczeń może sam sprawdzić wynik | `zadanie_dla_ucznia` w WynikWeryfikacji niepuste |

---

## 12. Czego system NIE robi (anty-wzorce)

1. **Nie pokazuje wyniku przed narracją.** Wynik pojawia się jako naturalna konsekwencja ostatniego kroku, nie jako pierwsze zdanie.

2. **Nie używa jednego szablonu dla wszystkich zadań.** Każdy `PlanOdpowiedzi` jest generowany od zera.

3. **Nie dodaje rysunków "dla ozdoby".** Każdy rysunek musi przejść test redundancji.

4. **Nie pomija uzasadnienia wyboru metody.** UZASADNIENIE jest blokiem obowiązkowym.

5. **Nie kończy na wyniku.** WERYFIKACJA i SCHEMAT są zawsze po rozwiązaniu.

6. **Nie mówi "łatwo", "oczywiście", "trywialnie".** Zakaz w regułach językowych Tutora.

7. **Nie pokazuje więcej niż 3 alternatywne metody.** Powyżej 3 uczeń traci orientację.

8. **Nie aktualizuje strategii automatycznie.** Modyfikacja StrategyGraph wymaga ręcznej edycji pliku `data/strategy_nodes.json` przez operatora.

9. **Nie generuje narracji bez oparcia w ArtefaktRozwiązania.** Tutor cytuje wyniki Solvera, nie produkuje własnych.

10. **Nie miesza obliczeń z narracją w jednym agencie.** Solver liczy, Tutor tłumaczy. Zawsze.