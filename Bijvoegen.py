print('Welkom!')

naamfile = "Dicts/" + input('\033[38;2;0;0;255mWat is de naam van het bestand? (Zorg ervoor dat de laatste 2 letters de afkorting van de taal zijn.) \033[0m') + ".txt"

def zelf():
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
    return woorden

def studygo():
    woorden = {}
    woorden1 = []
    
    print('''
Om een lijst te importeren uit Studygo, moet je de volgende stappen volgen:
1. Open de lijst in Studygo die je wilt importeren.
2. Klik rechtsboven op de drie puntjes (\'meer opties\').
3. Klik op \'printen\'.
4. Selecteer alle woorden (maakt niet uit of je \'kaartjes\' of \'tabel\' doet).
5. Voeg ze hier in en druk twee keer op \'enter\'.
Zorg er wel voor dat de woorden in de andere taal (of de begrippen) voor het woord (of de definitie) in het Nederlands staat.
''')
    while True:
        regel = input()

        if regel == '':
            break
        
        woorden1.append(regel)
        
    for _ in range(len(woorden1)//2):
        woorden[woorden1[0]] = woorden1[1]
        del woorden1[:2]
    
    return woorden

while True:
    stuozelf = input('Wil je de woorden importeren uit Studygo of zelf invoeren? (S[tudygo] of Z[elf]) ').lower().strip()
    if stuozelf == 's':
        woorden = studygo()
        break
    elif stuozelf == 'z':
        woorden = zelf()
        break
    else:
        print('Voer S of Z in.')
    

print(f'\033[38;2;0;0;255mDeze woorden worden toegevoegd aan het bestand: {woorden}')

with open(naamfile, "w", encoding = 'utf-8') as bestand:
    bestand.write(str(woorden))
