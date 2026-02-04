Karakter = int(input("Skriv inn karakteren din (0-100): "))
if Karakter < 0 and Karakter >= -100:
    print("Du må virkelig ha vært helt drit dårlig for å få en negativ karakter, eller så liker ikke læreren din deg! Prøv bedre neste gang. DU STRYKKER OG KAN KANSKJE HAVNE PÅ NAV OM DU ER HELDIG!")
elif Karakter == 0:
    print("Du er enten veldig uheldig eller så har du ikke gjort noe som helst arbeid, eller så er du et geni som viste alle svarene, men skrev feil med vilje. STRYKK!")
elif Karakter > 0 and Karakter < 30:
    print("Karakter = 0. Hva er dette? Jeg forventet mer av deg. Kanskje du burde vurdere å gi opp?... ALDRI! PRØV IGJEN! DETTE KLARER DU. Selv om du enda fikk... STRYKK!")
elif Karakter >= 30 and Karakter < 40:
    print("Karakter = 1. STRYKK!")
elif Karakter >= 40 and Karakter < 50:
    print("Karakter = 2. Gjør det bedre neste gang! Jeg vet du kan, bare følg bedre med.")
elif Karakter >= 50 and Karakter < 65:
    print("Karakter = 3. Ikke værst, men du kan bedre. Jobb litt hardere så skal du se at du klarer det!")
elif Karakter >= 65 and Karakter < 80:
    print("Karakter = 4. Bra jobbet! Du er på god vei til å mestre gjennomsnittlig inteligens.")
elif Karakter >= 80 and Karakter < 95:
    print("Karakter = 5. Du ser ut som du faktisk kan dette! Fortsett sånn!")
elif Karakter >= 95 and Karakter < 100:
    print("Karakter = 6. Fantastisk! Du er et geni og burde vurdere å søke på MIT eller lignende skoler!")
elif Karakter == 100:
    print ("Karakter = 6. Fullpott. Hmmm er du sikker på at du ikke har gjort noe fusk?... Uansett, gratulerer!")
elif Karakter < -100 and Karakter >= -1000:
    print("Appoinment scheduled. You are sentenced to execution by public hanging on Friday 13th. Goodbye.")
elif Karakter < -1000 and Karakter >= -10000:
    print("Error 404: Brain not found. Please reinstall brain and try again. If problem persists, contact support. If you are a human, please seek immediate medical attention.")
elif Karakter < -10000 and Karakter >= -100000:
    print("System overload. Initiating self-destruct sequence in 3... 2... 1... Just kidding. But seriously, get help.")
elif Karakter < -100000 and Karakter >= -1000000:
    print("Ikke snakk til meg igjen. Ikke engang se på meg. Hva er det du har gjort? Drept noen? Hvordan går det an? Bare stikk av. Kom aldri tilbake!")
elif Karakter < -1000000:
    print("눈_눈 ... ¬_¬")
else:
    print("Jeg vet hva du prøver på... Skriv inn et gyldig tall... Det er ikke så vanskelig...")