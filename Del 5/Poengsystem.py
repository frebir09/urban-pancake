def vis_meny():
    print("1: leg til poeng")
    print("2: Vis sum")
    print("3: Trykk på q for å avslutte")

total_poeng = []

while True:
    vis_meny()
    valg = input("Velg: ").strip().lower()

    if valg == "1":
        try:
            t = float(input("poeng "))
            total_poeng.append(t)
        except ValueError:
            print("Du må ha skrevet noe feil, prøv igjen.")
    elif valg == "2":
        print(f"Sum {sum(total_poeng)}")
    elif valg == "q":
        break
    else:
        print("Har du skrevet noe feil?")