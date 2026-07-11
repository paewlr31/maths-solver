import matplotlib.pyplot as plt

# Dane bazowe
zadania = [413, 422, 611, 612, 621, 622, 631, 651, 652, 1016,
           1332, 1362, 1371, 1521, 1522, 1712, 1721, 1911, 1912, 1921]

max_punkty = [2, 3, 4, 3, 3, 2, 5, 4, 6, 8,
              5, 3, 4, 4, 4, 5, 4, 5, 6, 5]

# Konwersja numerów zadań na tekst dla osi X
zadania_kategorie = [str(z) for z in zadania]

def policz_wynik(opisy, max_punkty):
    wyniki = []
    for opis, max_pkt in zip(opisy, max_punkty):
        opis = str(opis).strip().lower()
        
        if opis == "full":
            wyniki.append(max_pkt)
        elif "na" in opis:  # np. "2 na 4"
            # Wyciągamy samą konstrukcję "X na Y" ignorując komentarze dookoła
            try:
                fragment = opis.split("na")
                a = int(''.join(filter(str.isdigit, fragment[0])))
                b = int(''.join(filter(str.isdigit, fragment[1])))
                wyniki.append((a / b) * max_pkt)
            except:
                wyniki.append(0)
        elif "/" in opis:  # np. "2/5"
            # Wyciągamy samą konstrukcję "X/Y"
            try:
                fragment = opis.split("/")
                a = int(''.join(filter(str.isdigit, fragment[0])))
                b = int(''.join(filter(str.isdigit, fragment[1])))
                wyniki.append((a / b) * max_pkt)
            except:
                wyniki.append(0)
        else:
            try:
                wyniki.append(float(opis))
            except ValueError:
                wyniki.append(0)
    return wyniki

# --- SŁOWNIKI Z DANYMI WEJŚCIOWYMI ---

modele_opisy = {
    "autorski_system_agentowy": [
        "full", "full", "2", "full", "full",
        "full", "3", "full", "full", "full",
        "full", "1", "full", "full", "full",
        "full", "full", "full", "full", "full"
    ],
    "chatgpt": [
        "full", "full", "2", "full", "full",
        "2", "2", "3", "2", "6",
        "full", "1", "1", "full", "full",
        "0", "full", "full", "4", "full"
    ],
    "gemini": [
        "full", "full", "full", "full", "full",
        "full", "2", "full", "2", "7",
        "full", "full", "full", "full", "full",
        "full", "full", "full", "5", "full"
    ],
    "claude": [
        "full", "full", "full", "full", "full",
        "full", "3", "full", "full", "full",
        "full", "1", "full", "full", "0",
        "full", "full", "full", "full", "full"
    ],
    "deepseek": [
        "full", "full", "0", "full", "full",
        "full", "1", "full", "5", "6",
        "full", "0", "full", "full", "full",
        "full", "full", "full", "5", "full"
    ]
}

# Przeliczenie opisów na realne punkty
modele_wyniki = {nazwa: policz_wynik(opisy, max_punkty) for nazwa, opisy in modele_opisy.items()}

# Kolory dla poszczególnych modeli
kolory = {
    "autorski_system_agentowy": "#1f77b4",  # mocny niebieski
    "chatgpt": "#ff7f0e",                   # pomarańczowy
    "gemini": "#2ca02c",                    # zielony
    "claude": "#9467bd",                    # fioletowy
    "deepseek": "#D62728"                   # różowy
}

# --- 1. GENEROWANIE POJEDYNCZYCH WYKRESÓW ---

for nazwa, wyniki in modele_wyniki.items():
    plt.figure(figsize=(12, 6))
    
    # Wykres punktów modelu
    plt.plot(zadania_kategorie, wyniki, marker='o', linewidth=2, 
             color=kolory[nazwa], label=f'Zdobyte punkty ({nazwa})')
    
    # Linia odniesienia max punktów
    plt.plot(zadania_kategorie, max_punkty, linestyle='--', color='#d62728', alpha=0.5, label='Maksymalna liczba punktów')
    
    plt.xlabel("Numer zadania")
    plt.ylabel("Liczba punktów")
    plt.title(f"Wyniki modelu: {nazwa.replace('_', ' ').title()}")
    plt.ylim(0, max(max_punkty) + 1)
    plt.xticks(rotation=45)
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.legend()
    plt.tight_layout()
    
    # Zapis pliku
    plt.savefig(f"{nazwa}.png", dpi=300)
    plt.close()  # zamknięcie wykresu, żeby nie marnować pamięci

print("Zapisano pojedyncze wykresy punktowe.")

# --- 2. GENEROWANIE WYKRESU PORÓWNAWCZEGO (WSZYSTKO NA RAZ) ---

plt.figure(figsize=(14, 8))

# Definiujemy unikalne style linii, żeby nakładające się wykresy były widoczne
style_linii = {
    "autorski_system_agentowy": "-",       # Ciągła linia (będzie najgrubsza)
    "chatgpt": "--",                       # Przerywana
    "gemini": "-.",                        # Kropka-kreska
    "claude": ":",                         # Kropkowana
    "deepseek": (0, (3, 1, 1, 1))          # Specyficzna przerywana
}

# Słownik z grubościami – Twój system dajemy na sam spód jako grubą bazę
grubosc_linii = {
    "autorski_system_agentowy": 5,
    "chatgpt": 2.5,
    "gemini": 2.5,
    "claude": 2.5,
    "deepseek": 2.5
}

# Słownik z przezroczystością – chaty lekko wtapiamy w tło, żeby Twój system przebijał
przezroczystosc = {
    "autorski_system_agentowy": 1.0,
    "chatgpt": 0.8,
    "gemini": 0.8,
    "claude": 0.8,
    "deepseek": 0.8
}

# Rysujemy najpierw Twój system, żeby stanowił podkład, a potem resztę ze stylami
for nazwa, wyniki in modele_wyniki.items():
    plt.plot(
        zadania_kategorie, 
        wyniki, 
        marker='o', 
        markersize=6 if nazwa != "autorski_system_agentowy" else 9, # większy marker dla Twojego systemu
        linewidth=grubosc_linii[nazwa], 
        linestyle=style_linii[nazwa],
        color=kolory[nazwa], 
        alpha=przezroczystosc[nazwa],
        label=nazwa.replace('_', ' ').title()
    )

# Linia max punktów jako tło (gruba, czarna przerywana na samym spodzie - z-order wymusza kolejność warstw)
plt.plot(zadania_kategorie, max_punkty, linestyle='--', color='black', alpha=0.2, linewidth=3, label='Maksimum punktów', zorder=1)

plt.xlabel("Numer zadania", fontsize=12)
plt.ylabel("Liczba punktów", fontsize=12)
plt.title("Porównanie wszystkich modeli – Autorski System vs Komercyjne Chaty", fontsize=14, fontweight='bold')
plt.ylim(0, max(max_punkty) + 1)
plt.xticks(rotation=45)
plt.grid(True, linestyle=':', alpha=0.6)

# Umieszczenie legendy w dogodnym miejscu
plt.legend(loc='upper right', bbox_to_anchor=(1, 1))
plt.tight_layout()

# Zapis wykresu zbiorczego
plt.savefig("porownanie_modeli.png", dpi=300)
plt.show()

print("Zapisano czytelny wykres porównawczy: porownanie_modeli.png")