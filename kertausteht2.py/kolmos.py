def analysoi_tuotanto(maarat):
    yhteensa = 0

    for maara in maarat:
        yhteensa = yhteensa + maara

    return yhteensa


tuotanto = [120, 150, 90, 180, 160]

yhteensa = analysoi_tuotanto(tuotanto)
keskiarvo = yhteensa / len(tuotanto)

print("Tuotantomäärät:", tuotanto)
print("Tuotanto yhteensä:", yhteensa, "kpl")
print("Keskimääräinen päivätuotanto:", keskiarvo, "kpl")