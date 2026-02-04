Karakter_liste = []
while True:
    karakter = int(input("Skriv inn karakteren din (0-6): "))
    continue_input = input("Vil du legge til en karakter til? (j/n): ")
    Karakter_liste.append(karakter)
    if continue_input.lower() != 'j':
        break
    else:
        continue

gjennomsnitt = sum(Karakter_liste) / len(Karakter_liste)
print(f"Gjennomsnittskarakteren din er: {gjennomsnitt}")