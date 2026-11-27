while True:
    def till_rovarsprak(text):
        konsonanter = "bcdfghjklmnpqrstvwxz"
        resultat = ""

        for bokstav in text.lower():
            if bokstav == "c":
                resultat += "kok"
            elif bokstav in konsonanter:
                resultat += bokstav + "o" + bokstav
            else:
                resultat += bokstav

        return resultat


    text = input("Skriv ett ord: ")
    print(till_rovarsprak(text))
    nytt_ord = input("Nytt ord? (ja/nej): ").lower()
    if nytt_ord == "nej":
        print("Programmet avslutas.")
        break
    elif nytt_ord == "ja":
        continue
    else:
        print("Jag förstår inte, hejdå")
        break
