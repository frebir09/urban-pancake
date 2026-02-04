def areal_rektangel(hoyde, lengde):
    return hoyde * lengde

Hoyde = input("Skriv inn høyden på rektangelen: ")
Lengde = input("Skriv inn lengden på rektangelen: ")

Areal = areal_rektangel(float(Hoyde), float(Lengde))
print(f"Arealet av rektangelen er: {Areal}")