import random

vare = input("Hvilken vare ønsker du å kjøpe? ")
varepris = random.randint(10, 250)
antall = int(input("Hvor mange ønsker du å kjøpe? "))
totalpris = varepris * antall
print(f"Du har valgt å kjøpe {antall} stk av varen '{vare}' som koster {varepris} kr per stk.")
print(f"Totalprisen blir da: {totalpris} kr.")