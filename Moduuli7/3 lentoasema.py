lentoasemat = {}

while True:
    toiminto = input("Valitse: 1 = uusi, 2 = haku, 3 = lopeta: ")

    if toiminto == "1":
        koodi = input("Anna ICAO-koodi: ")
        nimi = input("Anna lentoaseman nimi: ")

        lentoasemat[koodi] = nimi

    elif toiminto == "2":
        koodi = input("Anna ICAO-koodi: ")

        if koodi in lentoasemat:
            print(lentoasemat[koodi])
        else:
            print("Lentoasemaa ei löytynyt")

    elif toiminto == "3":
        break

    else:
        print("Virheellinen valinta")