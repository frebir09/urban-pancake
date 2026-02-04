TotalSek = int(input("Skriv inn sekunder og jeg skal gjøre om til minutter og sekunder: "))
minutter = TotalSek // 60
sekunder = TotalSek % 60
print(f"{TotalSek} sekunder er {minutter} minutter og {sekunder} sekunder.")
