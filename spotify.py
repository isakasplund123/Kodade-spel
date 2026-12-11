# ==========================================
# SPOTIFY ADMIN PANEL v0.1 (UNSTABLE)
# Skriven av: Linus (på semester)
# ==========================================

# --- TESTDATA ---
användare = ["Janne", "Linus", "Sara", "Alex"]
användar_åldrar = [27, 24, 19, 31]

låtar = [
    "The Weeknd - Blinding Lights",
    "Avicii - Levels",
    "ABBA - Dancing Queen",
    "Darude - Sandstorm"
]
låt_längder = [200, 199, 230, 225]  # Längd i sekunder

min_spellista = []
min_spellista_längder = []

rabattkoder = {
    "WRAPPED26": 0.8,
    "STUDENT": 0.5,
    "INGEN": 1.0
}

def validera_ny_användare(namn, ålder):
    if namn.strip() == "":
        raise ValueError("Namnet kan inte vara tomt.")
    if ålder < 13:
        raise ValueError("Du måste vara minst 13 år för att gå med")

    användare.append(namn)
    användar_åldrar.append(ålder)


def beräkna_royalty(antal_spelningar, antal_artister, år):
    if år < 2006:
        raise ValueError("Ogiltigt årtal. Spotify grundades 2006.")
    if antal_artister <= 0:
        raise ZeroDivisionError("Antal artister måste vara minst 1.")

    total_pott = antal_spelningar * 0.04
    return total_pott / antal_artister


def visa_användare():
    while True:
        try:
            print("\n--- Registrerade användare ---")
            for i in range(len(användare)):
                print(f"{i}: {användare[i]}")
                
            val = int(input("Välj index för att se ålder: "))
            if val < 0:
                raise IndexError
            print(f"{användare[val]} är {användar_åldrar[val]} år gammal.")
            break
        except ValueError:
            print(f"Du måste skriva ett nummer 0-{len(användare)-1}: ")
        except IndexError:
            print("Detta index finns inte, försök igen: ")


def skapa_användare():
    while True:
        try:
            namn = input("Ange namn på ny användare: ")
            ålder = int(input("Ange ålder: "))
            validera_ny_användare(namn, ålder)
            print(f"Användaren {namn} har lagts till!")
            break
        except ValueError as fel:
            if "invalid literal for int()" in str(fel):
                print("Du måste skriva en riktig ålder (siffra).")
            else:
                print(fel)


def lägg_till_i_spellista():
    print("\n--- Tillgängliga låtar ---")
    for i in range(len(låtar)):
        print(f"{i}: {låtar[i]} ({låt_längder[i]} sek)")
    while True:
        try:
            val = int(input("Välj låtnummer att lägga till: "))
            if val < 0:
                raise IndexError
            min_spellista.append(låtar[val])
            min_spellista_längder.append(låt_längder[val])
            print(f"La till '{låtar[val]}' i din spellista.")
            break
        except (ValueError, IndexError):
            print("Valet finns inte, försök igen.")


def visa_spellista():
    try:
        if len(min_spellista) == 0:
            raise ZeroDivisionError
    except ZeroDivisionError:
        print("Din spellista är tom!")
        return
        
    print("\n--- Din spellista ---")
    for i in range(len(min_spellista)):
        print(f"- {min_spellista[i]} ({min_spellista_längder[i]} sek)")
    snitt = sum(min_spellista_längder) / len(min_spellista_längder)
    print(f"Totalt {len(min_spellista)} låtar. Snittlängd: {snitt:.1f} sekunder.")


def skapa_ny_låt():
    while True:
        titel = input("Ange artist och låttitel: ")
        if titel.strip() == "":
            print("Låttiteln får inte vara tom. Försök igen.")
        else:
            break
    
    while True:
        try:
            sekunder = int(input("Ange längd i sekunder: "))
        except ValueError:
            print("Du måste skriva ett heltal. Försök igen.")
            continue

        if sekunder <= 0:
            print("Längden måste vara ett positivt tal. Försök igen.")
        elif sekunder < 30:
            print("För kort låt, minst 30 sekunder. Försök igen.")
        elif sekunder > 600:
            print("Låten är för lång (max 600 sek). Försök igen.")
        else:
            break

    låtar.append(titel)
    låt_längder.append(sekunder)
    print("Låten sparades!")


def köpa_premium():
    pris = 119
    
    while True:
        kod = input("Ange rabattkod (t.ex. STUDENT eller INGEN): ").upper()
        try:
            slutpris = pris * rabattkoder[kod]
            print(f"Ditt pris för Spotify Premium blir: {slutpris:.2f} kr/mån.")
            break
        except KeyError:
            print("Ogiltig rabattkod. Försök igen.")


def hantera_royalty():
    while True:
        try:
            spelningar = int(input("Antal spelningar: "))
            break
        except ValueError:
            print("Måste vara ett nummer. Försök igen.")

    while True:
        try:
            artister = int(input("Antal artister som delar på låten: "))
            break
        except ValueError:
            print("Måste vara ett nummer. Försök igen.")

    while True:
        try:
            år = int(input("Vilket år gäller utbetalningen? "))
            break
        except ValueError:
            print("Måste vara ett nummer. Försök igen.")
    try:
        summa = beräkna_royalty(spelningar, artister, år)
        print(f"Utbetalning per artist: {summa:.2f} kr")
    except (ValueError, ZeroDivisionError) as fel:
        print(f"Fel: {fel}")


def main():
    while True:
        print("\n=== SPOTIFY ADMIN PANEL v0.1 ===")
        print("1. Visa användare")
        print("2. Registrera ny användare")
        print("3. Lägg till låt i spellista")
        print("4. Visa spellista & snittlängd")
        print("5. Lägg till ny låt i systemet")
        print("6. Köp Premium med rabattkod")
        print("7. Beräkna artist-royalty")
        print("0. Avsluta")
        
        val = input("\nVälj ett alternativ: ")
        
        if val == "1":
            visa_användare()
        elif val == "2":
            skapa_användare()
        elif val == "3":
            lägg_till_i_spellista()
        elif val == "4":
            visa_spellista()
        elif val == "5":
            skapa_ny_låt()
        elif val == "6":
            köpa_premium()
        elif val == "7":
            hantera_royalty()
        elif val == "0":
            print("Stänger ner systemet. Bra jobbat!")
            break
        else:
            print("Ogiltigt menyval, försök igen.")

main()
