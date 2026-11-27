varasto = {
    "Pöytä": 20,
    "Tuoli": 50,
    "Hylly": 15
}

print("Varastotilanne:")

for tuote in varasto:
    print(tuote + ":", varasto[tuote], "kpl")

tuote = input("Mitä tuotetta lisätään varastoon? ")
maara = int(input("Kuinka monta lisätään? "))

if tuote in varasto:
    varasto[tuote] = varasto[tuote] + maara
else:
    varasto[tuote] = maara

print("Päivitetty varastotilanne:")

for tuote in varasto:
    print(tuote + ":", varasto[tuote], "kpl")
    