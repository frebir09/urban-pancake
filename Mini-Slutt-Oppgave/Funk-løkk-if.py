def volum (hoyde, lengde, bredde):
    return hoyde * lengde * bredde

Hoyde = input("Skriv inn høyden på boksen: ")
Lengde = input("Skriv inn lengden på boksen: ")
Bredde = input("Skriv inn bredden på boksen: ")

Volum = volum(float(Hoyde), float(Lengde), float(Bredde))
print(f"Volumet av boksen er: {Volum}")

while True:
    svar = input("Vil du regne ut volumet av en ny boks? (j/n): ")
    if svar.lower() == 'j':
        Hoyde = input("Skriv inn høyden på boksen: ")
        Lengde = input("Skriv inn lengden på boksen: ")
        Bredde = input("Skriv inn bredden på boksen: ")

        Volum = volum(float(Hoyde), float(Lengde), float(Bredde))
        print(f"Volumet av boksen er: {Volum}")
    elif svar.lower() == 'n':
        print("Avslutter programmet.")
        break
    else:
        print("Ugyldig svar, vennligst skriv 'j' for ja eller 'n' for nei.")