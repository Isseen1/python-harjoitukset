def laske_kustannus(kappalehinta, maara):
    return kappalehinta * maara
kappalehinta = float(input("Anna tuotteen valmistuskustannus (e): "))
maara = int(input("kuinka monta tuotetta valmistetaan "))
kustannus = laske_kustannus(kappalehinta, maara)
print("Valmistuksen kokonaiskustannus ", kustannus, "e")

