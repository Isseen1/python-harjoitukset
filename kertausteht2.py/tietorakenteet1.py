hinnasto = {
    "omena": 1.5,
    "banaani": 2.0,
    "appelsiini": 2.5
}

yhteishinta = 0

while True:
    hedelma = input("Anna hedelmä (tyhjä lopettaa): ")

    if hedelma == "":
        break

    if hedelma in hinnasto:
        print("Hinta:", hinnasto[hedelma], "€")
        yhteishinta = yhteishinta + hinnasto[hedelma]
    else:
        print("Hedelmää ei löydy.")
        vastaus = input("Lisätäänkö hedelmä? (kyllä/ei): ")

        if vastaus == "kyllä":
            hinta = float(input("Anna hinta: "))
            hinnasto[hedelma] = hinta
            yhteishinta = yhteishinta + hinta
            print("Hinta:", hinta, "€")

print("Yhteishinta:", yhteishinta, "€")
print("Päivitetty hinnasto:")

for hedelma in hinnasto:
    print(hedelma + ":", hinnasto[hedelma], "€")