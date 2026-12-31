from pathlib import Path
import ast

folder = Path(__file__).resolve().parent / "Dicts"
files = sorted([f.name for f in folder.glob("*.txt")], key=str.lower)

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
    
    print('''\033[38;2;0;0;255m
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

def writeintofile(naamfile, diction):
    with open(naamfile, "w", encoding = 'utf-8') as bestand:
        bestand.write(str(diction))

print('\033[38;2;0;0;255mWelkom!')

naamfile = folder / (input('\033[38;2;0;0;255mWelk bestand wil je maken/bekijken/aanpassen? (Als je een bestand wilt maken, zorg er dan voor dat de laatste 2 letters de afkorting van de taal zijn.) \033[0m') + ".txt")

if not naamfile.exists():
    print('Dit bestand bestaat niet. Je kunt nu beginnen dit bestand te maken.')
    while True:
        stuozelf = input('\033[38;2;0;0;255mWil je de woorden importeren uit Studygo of zelf invoeren? (S[tudygo] or Z[elf]) \033[0m').lower().strip()
        if stuozelf == 's':
            woorden = studygo()
            break
        elif stuozelf == 'z':
            woorden = zelf()
            break
        else:
            print('Voer S of Z in.')

    writeintofile(naamfile, woorden)
else:
    print('\n\033[38;2;0;0;255mDit bestand bestaat al. Dit zijn alle woorden die in dit bestand staan:')
    with open(naamfile, 'r', encoding='utf-8') as bestand:
        inhoud = bestand.read()
        opvragen = ast.literal_eval(inhoud)
    opvragenlist = list(opvragen)
    for woord in opvragen:
        print(f'    {opvragenlist.index(woord)+1}|    {woord}: {opvragen[woord]}')

    while True:
        aanpassen = input(f'''\nWat wil je met deze woorden doen? Kies uit:
 - B(ekijken): Het programma wordt zodadelijk afgesloten.
 - +: Een woord of woorden bijvoegen.
 - V(erwijderen): Een woord uit bovenstaande regels verwijderen.
 - W(eghalen): Dit hele bestand verwijderen.
 - Kies een nummer van 1 tot {len(opvragen)} om die regel aan te passen.

Typ een letter of teken of (meerdere) cijfer(s) om uit bovenstaande dingen te kiezen. \033[0m''').lower().strip()

        try:
            regel = int(aanpassen)-1
            opvragen.pop(opvragenlist[regel])
            print('''\033[38;2;0;0;255mJe gaat nu het nieuwe woord intypen.
Zorg ervoor dat het woord in de andere taal of het begrip eerst staat, daarna een is teken (=) en daarna het woord in het Nederlands of de betekenis van het begrip.\033[0m''')

            while True:
                regel1 = input()
                    
                try:
                    anderetaalwoord = regel1.split('=', 1)[0].strip()
                    nederlandswoord = regel1.split('=', 1)[1].strip()
                    break
                except IndexError:
                    print('\033[38;2;0;0;255mDeze regel bevat geen =-teken. Dit woord wordt niet toegevoegd. Probeer opnieuw.\033[0m')
                    continue
            opvragen[anderetaalwoord] = nederlandswoord
            writeintofile(naamfile, opvragen)
            print('Je verandering is opgeslagen.')
            break
        except IndexError:
            print('\n\033[38;2;0;0;255mVoer een cijfer in binnen de gegeven waarden.')

        except ValueError:
            if aanpassen == 'w':
                Path.unlink(naamfile)
                print('\n\033[38;2;0;0;255mHet bestand is verwijderd.\033[0m')
                break
            elif aanpassen == 'v':
                while True:
                    try:
                        regel = int(input(f'\033[38;2;0;0;255mTyp een nummer van 1 tot {len(opvragen)} om die regel te verwijderen. '))-1
                        opvragen.pop(opvragenlist[regel])
                        writeintofile(naamfile, opvragen)
                        print('\033[38;2;0;0;255mWoord is verwijderd. Programma wordt nu afgesloten.')
                        break
                    except IndexError:
                        print('\033[38;2;0;0;255mVoer een van de mogelijke woorden in.')
                break
            elif aanpassen == '+':
                print('''\n\033[38;2;0;0;255mJe gaat nu het nieuwe woord intypen.
Zorg ervoor dat het woord in de andere taal of het begrip eerst staat, daarna een is teken (=) en daarna het woord in het Nederlands of de betekenis van het begrip.\n\n\033[0m''')
                while True:
                    regel1 = input()      
                    try:
                        anderetaalwoord = regel1.split('=', 1)[0].strip()
                        nederlandswoord = regel1.split('=', 1)[1].strip()
                        break
                    except IndexError:
                        print('\033[38;2;0;0;255mDeze regel bevat geen =-teken. Dit woord wordt niet toegevoegd. Probeer opnieuw.\033[0m')
                opvragen[anderetaalwoord] = nederlandswoord
                writeintofile(naamfile, opvragen)
                print('\n\033[38;2;0;0;255mToegevoegd! Het programma wordt nu afgesloten.')
                break
            elif aanpassen == 'b':
                print('\n\033[38;2;0;0;255mProgramma wordt nu afgesloten.')
                break
            else:
                print('\033[38;2;0;0;255mVoer een van de mogelijke dingen in.')