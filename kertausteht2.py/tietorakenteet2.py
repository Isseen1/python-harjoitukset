def laske_osallistujat(oppilaat):
    kurssi = input("Minkä kurssin osallistujamäärä tarkistetaan? ")
    maara = 0

    for oppilas in oppilaat:
        if kurssi in oppilaat[oppilas]:
            maara = maara + 1

    print("Osallistujia:", maara)


oppilaat = {
    "Aino": ["Python", "Matematiikka"],
    "Matti": ["Python"],
    "Sara": ["Englanti", "Matematiikka"]
}

print("Oppilaat ja kurssit:")

for oppilas in oppilaat:
    print(oppilas + ":", oppilaat[oppilas])

uusi_oppilas = input("Anna uusi oppilas: ")
kurssit = []

while True:
    kurssi = input("Anna kurssi (tyhjä lopettaa): ")

    if kurssi == "":
        break

    kurssit.append(kurssi)

oppilaat[uusi_oppilas] = kurssit

print("Päivitetty sanakirja:")

for oppilas in oppilaat:
    print(oppilas + ":", oppilaat[oppilas])

laske_osallistujat(oppilaat)