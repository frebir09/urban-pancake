def vis_meny():
    print("1: leg til et tall")
    print("2: Vis sum")
    print("3: Trykk på q for å avslutte")

tall_liste = []

while True:
    vis_meny()
    valg = input("Velg: ").strip().lower()

    if valg == "1":
        try:
            t = float(input("Tall "))
            tall_liste.append(t)
        except ValueError:
            print("Du må ha skrevet noe feil, prøv igjen.")
    elif valg == "2":
        print(f"Sum {sum(tall_liste)}")
    elif valg == "q":
        break
    else:
        print("Har du skrevet noe feil?")