def laske_voitto(kustannus, myyntihinta, maara):
    return (myyntihinta - kustannus) * maara


kustannus = float(input("Anna tuotteen valmistuskustannus (€): "))
myyntihinta = float(input("Anna tuotteen myyntihinta (€): "))
maara = int(input("Kuinka monta tuotetta myytiin? "))

voitto = laske_voitto(kustannus, myyntihinta, maara)

print("Kokonaisvoitto:", voitto, "€")

if voitto < 0:
    print("Tuotanto on tappiollista!")
else:
    print("Tuotanto on kannattavaa!")