def storst_tall(a, b):
    if a > b:
        return a
    elif b > a:
        return b
    else:
        return None

a = input("Skriv inn et tall: ")
b = input("Skriv inn et annet tall: ")

resultat = storst_tall(float(a), float(b))
if resultat is not None:
    print(f"{resultat} er størst")
else:
    print("Begge tallene er like store")