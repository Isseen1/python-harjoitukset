vuodenajat = (
    "talvi", "talvi", "kevät",
    "kevät", "kevät", "kesä",
    "kesä", "kesä", "syksy",
    "syksy", "syksy", "talvi"
)

kuukausi = int(input("Anna kuukauden numero: "))

if kuukausi >= 1 and kuukausi <= 12:
    print("Vuodenaika on", vuodenajat[kuukausi - 1])
else:
    print("Virheellinen kuukauden numero")