naamfile = "Dicts/" + input('\033[38;2;0;0;255mWat is de naam van het bestand? (Zorg ervoor dat de laatste 2 letters de afkorting van de taal zijn.) \033[0m') + ".txt"

print("""\033[38;2;0;0;255m
Typ de woorden.
Zorg ervoor dat het woord in de andere taal of het begrip eerst staat, daarna een is teken (=) en daarna het woord in het Nederlands of de betekenis van het begrip.
Als je een nieuw woord wilt intypen, zorg er dan voor dat je op enter klikt en daarna het nieuwe woord intypt.
Als je na een woord ingetypt te hebben 2 keer op enter klikt kun je geen woorden meer invullen.\033[0m\n""")

woorden = {}

while True:
    regel = input()

    if regel == '':
        break

    try:
        anderetaalwoord = regel.split('=', 1)[0].strip()
        nederlandswoord = regel.split('=', 1)[1].strip()
    except IndexError:
        print('\033[38;2;0;0;255mDeze regel bevat geen =-teken. Dit woord wordt niet toegevoegd. Probeer opnieuw.\033[0m')
        continue

    woorden[anderetaalwoord] = nederlandswoord

print(f'\033[38;2;0;0;255mDeze woorden worden toegevoegd aan het bestand: {woorden}')

with open(naamfile, "w", encoding = 'utf-8') as bestand:
    bestand.write(str(woorden))
