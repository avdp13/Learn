import ast
import random
import time
from pathlib import Path
import subprocess

folder = Path.cwd() / "Dicts"
foldermistakes = Path.cwd() / "Dicts" / 'mistakes'
files = sorted([f.name for f in folder.glob("*.txt")], key=str.lower)

overhoringfiles = []

def talk(tekst):
    subprocess.run(["espeak-ng", "-v", "nl", "-s", "140", tekst])

def minuten(tijd):
    totaal = round(tijd)
    m, s = divmod(totaal, 60)
    return f"{m}:{s:02d}"

def askword(woord, foutenlijst, fouten, juisten, overhorenfoutenlist, overhorenfouten):
    if taleno[l2ob] in ['de naam', 'het begrip']:
        talk(f'{overhorenfoutenlist.index(woord)+1}. Wat is {taleno[l2ob]} van {woord}?')
        a = input(f'\n{overhorenfoutenlist.index(woord)+1}. Wat is {taleno[l2ob]} van "\033[1;38;2;0;0;255m{woord}\033[0m\033[38;2;0;0;255m"? \033[0m').lower().strip()
    else:
        talk(f'{overhorenfoutenlist.index(woord)+1}. Wat is {taleno[l2ob]} van {woord}?')
        a = input(f"\n{overhorenfoutenlist.index(woord)+1}. Wat is \033[1;38;2;0;0;255m{woord}\033[0m\033[38;2;0;0;255m in het {taleno[l2ob]}? \033[0m").lower().strip()
                               
    if a.translate(str.maketrans('', '', '.!?,"/')) == overhorenfouten[woord].lower().strip().translate(str.maketrans('', '', '.!?,"/')):
        talk(f'Juist!')
        print("\033[38;2;0;0;255mJuist!")
        juisten += 1
                                     
    else:
        talk(f'Fout. Het was {overhorenfouten[woord]}')
        print(f'\033[38;2;0;0;255mFout. Het was \033[1;38;2;0;0;255m{overhorenfouten[woord]}\033[0m\033[38;2;0;0;255m.')
        if a in ['', '?']:
            fouten += 1
            foutenlijst.append(woord)
        else:
            print()
            while True:
                talk(f'Wil je het toch goedrekenen? Doe dit alleen bij typfout of meerdere goede antwoorden. Typ Y voor ja of N voor nee.')
                greken = input('Wil je het toch goedrekenen? (Doe dit alleen bij typfout/meerdere goede antwoorden.) Y[es]/ N[o] \033[0m').lower().strip()
                if greken == 'n':
                    fouten += 1
                    foutenlijst.append(woord)
                    talk(f'Het is fout gerekend.')
                    print('\033[38;2;0;0;255mHet is fout gerekend.\n')
                    break
                                                       
                elif greken == 'y':
                    talk(f'Het is juist gerekend.')
                    print('\033[38;2;0;0;255mHet is juist gerekend.\n')
                    juisten += 1
                    break

                else:
                    talk(f'Voer Y of N in.')
                    print('\033[38;2;0;0;255mVoer Y of N in.')
    return foutenlijst, fouten, juisten

def mistakesHeroverhoren(overhoringfiles):
    overhorenfouten = {}

    while True:
        talk(f'Wil je je fouten die je de vorige keer had gemaakt toen je deze lijst(en) oefende opnieuw doen? Typ Y voor ja of N voor nee.')
        opnieuw = input('\n\033[38;2;0;0;255mWil je je fouten die je de vorige keer had gemaakt toen je deze lijst(en) oefende opnieuw doen? [y/n]\033[0m ').lower().strip()
        if opnieuw == 'y':
            for file in overhoringfiles:
                filemistakes = foldermistakes / file.name
                if filemistakes.exists():
                    with open(str(filemistakes), 'r', encoding='utf-8') as bestand3:
                        inhoud = bestand3.read()
                        dictfouten = ast.literal_eval(inhoud)

                        if naarovanuit == 'n':
                            dictfouten = {v: k for k, v in dictfouten.items()}

                        overhorenfouten = overhorenfouten | dictfouten
            overhorenfoutenlist = list(overhorenfouten.keys())
            random.shuffle(overhorenfoutenlist)
            fouten = 0
            juisten = 0
            foutenlijst = []

            talk(f'Hoeveelheid woorden die opgevraagd gaan worden: {len(overhorenfouten)}')
            print(f'\n\033[38;2;0;0;255mHoeveelheid woorden die opgevraagd gaan worden: {len(overhorenfouten)}')
                        
            for woord in overhorenfoutenlist:
                foutenlijst, fouten, juisten = askword(woord, foutenlijst, fouten, juisten, overhorenfoutenlist, overhorenfouten)

            talk(f'Dit zijn de resultaten van de overhoring van je fouten.')
            print('Dit zijn de resultaten van de overhoring van je fouten:')
            review(foutenlijst, fouten, juisten, '0:00', overhorenfouten)
            
            break
        elif opnieuw == 'n':
            break
        else:
            talk(f'Vul Y of N in.')
            print('\033[38;2;0;0;255mVul Y of N in.')

def mistakesIntoTxt(foutenlijst, bestandsnaam):
    if foutenlijst:
        foutenlijststring = str(foutenlijst)
        filemetfolder = foldermistakes / bestandsnaam
        with open(filemetfolder, "w", encoding = 'utf-8') as bestand:
            bestand.write(foutenlijststring)

def bestandsnaam(hvlf):
    while True:
        talk(f'Wat is de naam van het {hvlf+1}e bestand? (Zonder .txt, typ "namen" als je alle mogelijke bestanden wilt.)')
        bestand1 = folder / (input(f'\033[38;2;0;0;255m    Wat is de naam van het {hvlf+1}e bestand? (Zonder .txt, typ "namen" als je alle mogelijke bestanden wilt.) \033[0m') + '.txt')
        
        if str(bestand1.name) == 'namen.txt':
            print('\033[38;2;0;0;255m')
            for file in files:
                print(file)
            print()
            continue
        
        if not bestand1.exists():
            talk(f'Het bestand bestaat niet. Probeer het opnieuw.')
            print('\033[38;2;0;0;255m    Het bestand bestaat niet. Probeer het opnieuw.')
            continue
        lang = str(bestand1)[:-4][-2:].lower()
        
        if lang not in talen:
            while True:
                talk(f'De taal van het bestand is niet herkend. Wat is de taal van het bestand? (du, en, fa, la, gr)')
                lang = input(f"\033[38;2;0;0;255mDe taal van het bestand is niet herkend. Wat is de taal van het bestand? (du, en, fa, la, gr) \033[0m").lower().strip()
                if lang not in talen:
                    talk(f'Kies uit: du, en, fa, la, gr')
                    print('\033[38;2;0;0;255mKies uit: du, en, fa, la, gr')
                else:
                    return bestand1, lang
        else:
            return bestand1, lang

def review(foutenlijst, fouten, juisten, tijd, opvragen):
    print()
    totaal = juisten + fouten
    cijfer = round(juisten / totaal * 10, 1) if totaal else 0
    talk(f'Hoeveelheid fouten: {fouten}. Hoeveelheid juist: {juisten}. Hoeveelheid vragen: {len(opvragen)}. Hoeveelheid tijd: {tijd}. Cijfer: {cijfer}')
    print(f"""Hoeveelheid fouten: {fouten}
Hoeveelheid juist: {juisten}
Hoeveelheid vragen: {len(opvragen)}
Hoeveelheid tijd: {tijd}
Cijfer: {cijfer}""")
    if not foutenlijst:
        talk(f'Je had alles goed!')
        print('\nJe had alles goed!')

        for file in overhoringfiles:
            file1 = foldermistakes / file.name
            talk(f'Het bestand {file.name} met je fouten wordt verwijderd.')
            print(f'\n\033[38;2;0;0;255mHet bestand {file.name} met je fouten wordt verwijderd.\033[0m')
            if file1.exists():
                file1.unlink()

    else:
        foutenlijst.sort(key=str.lower)
        talk(f'Je had fout:')
        print("Je had fout:")
        for woordfout in foutenlijst:
            talk(f'{woordfout}: {opvragen[woordfout]}')
            print(f"    {woordfout}: {opvragen[woordfout]}")

        print()

        while True:
            talk(f'Wil je je fouten opnieuw doen? Typ Y voor ja of N voor nee.')
            opnieuw = input('Wil je je fouten opnieuw doen? [y/n]\033[0m ').lower().strip()

            if opnieuw == 'y':
                opvragen1 = {}
                for fout in foutenlijst:
                    opvragen1[fout] = opvragen[fout]
                opvragenfunc(opvragen1)
                break
            elif opnieuw == 'n':
                break
            else:
                talk(f'Vul Y of N in.')
                print('\033[38;2;0;0;255mVul Y of N in.')
        
        for file in overhoringfiles:
            if naarovanuit in ['v']:
                foutenlijst1 = foutenlijst
            else:
                foutenlijst1 = [opvragen[key] for key in foutenlijst if key in opvragen]
            with open(file, 'r', encoding='utf-8') as bestand3:
                inhoud = bestand3.read()
                inhoudsdict = ast.literal_eval(inhoud)
                new_dict = {key: inhoudsdict[key]
                            for key in foutenlijst1
                            if key in inhoudsdict}
            mistakesIntoTxt(new_dict, file.name)
            

def opvragenfunc(opvragen):
    start = time.time()
    woorden = list(opvragen.keys())
    random.shuffle(woorden)
    fouten = 0
    juisten = 0
    foutenlijst = []

    talk(f'\n\033[38;2;0;0;255mHoeveelheid woorden die opgevraagd gaan worden: {len(opvragen)}')
    print(f'\n\033[38;2;0;0;255mHoeveelheid woorden die opgevraagd gaan worden: {len(opvragen)}')

    for woord in woorden:
        foutenlijst, fouten, juisten = askword(woord, foutenlijst, fouten, juisten, woorden, opvragen)
    end = time.time()
    tijd = minuten(round(end - start, 0))

    review(foutenlijst, fouten, juisten, tijd, opvragen)

talen = {'du': 'Duits', 'en': 'Engels', 'fa': 'Frans', 'la': 'Nederlands', 'gr': 'Nederlands', 'gs': '', 'ak': '', 'bi': ''}

print('\033[38;2;0;0;255mWelkom bij de overhoring!\n')

while True:
    try:
        talk(f'Hoeveel lijsten wil je invoegen? (Het moet allemaal dezelfde taal zijn.)')
        hoeveelhtxts = max(1, int(input('Hoeveel lijsten wil je invoegen? (Het moet allemaal dezelfde taal zijn.) \033[0m')))
        break
    except ValueError:
        talk(f'Voer een getal in.')
        print('\033[38;2;0;0;255mVoer een getal in.')

while True:
    overhoringfiles = []
    opvragen = {}
    difflangs = []
    for w in range(hoeveelhtxts):
        bestand2, lang = bestandsnaam(w)

        overhoringfiles.append(bestand2)

        difflangs.append(lang)
        with open(bestand2, 'r', encoding='utf-8') as bestand3:
            inhoud = bestand3.read()
            opvragen1 = ast.literal_eval(inhoud)
            opvragen = opvragen | opvragen1

    if len(set(difflangs)) <= 1:
        break
    else:
        talk(f'De talen van de bestanden zijn niet hetzelfde. Probeer het opnieuw.')
        print('\033[38;2;0;0;255mDe talen van de bestanden zijn niet hetzelfde. Probeer het opnieuw. \033[0m \n')

l2ob = difflangs[0]

if l2ob in ['gs', 'ak', 'bi']:
    while True:
        talk(f'Wil je de definitie van de begrippen geven of de naam van het begrip geven? (Typ D(eninitie) of N(aam))')
        naarovanuit = input(f"\n\033[38;2;0;0;255mWil je de definitie van de begrippen geven of de naam van het begrip geven? (Typ D(eninitie) of N(aam)) \033[0m").lower().strip()
        if naarovanuit not in ["n", "d"]:
            talk(f'Kies uit d of n')
            print('\033[38;2;0;0;255mKies uit d of n')
        else:
            break
        
    if naarovanuit == "d":
        taleno = {'gs': 'het begrip', 'ak': 'het begrip', 'bi': 'het begrip'}
        naarovanuit = 'v'

    elif naarovanuit == "n":
        taleno = {'gs': 'de naam', 'ak': 'de naam', 'bi': 'de naam'}
        opvragen1 = opvragen
        opvragen = {v: k for k, v in opvragen1.items()}

elif l2ob in ["la", 'gr']:
    taleno = {'la': 'Nederlands', 'gr': 'Nederlands'}
    naarovanuit = 'v'
    
else:
    while True:
        naarovanuit = input(f"\n\033[38;2;0;0;255mWil je het naar het {talen[l2ob]} of vanuit het {talen[l2ob]}? (Typ N(aar) of V(anuit)) \033[0m").lower().strip()
        if naarovanuit not in ["n", "v"]:
            talk(f'Kies uit n of v')
            print('\033[38;2;0;0;255mKies uit n of v')
        else:
            break
    
    if naarovanuit == "n":
        taleno = {'du': 'Duits', 'en': 'Engels', 'fa': 'Frans'}
        opvragen1 = opvragen
        opvragen = {v: k for k, v in opvragen1.items()}

    elif naarovanuit == "v":
        taleno = {'du': 'Nederlands', 'en': 'Nederlands', 'fa': 'Nederlands'}

if len(opvragen) == 0:
    talk(f'Er zijn geen woorden om op te vragen. Het programma wordt afgesloten.')
    print('\033[38;2;0;0;255mEr zijn geen woorden om op te vragen. Het programma wordt afgesloten.\033[0m')
else:
    mistakesherover = False
    for file in overhoringfiles:
        filemistakes = foldermistakes / file.name
        if filemistakes.exists():
            mistakesherover = True
    if mistakesherover:
        mistakesHeroverhoren(overhoringfiles)
    
        while True:
            talk(f'Wil je ook nog een keer alle woorden uit deze lijst(en) opvragen? Typ Y voor ja of N voor nee.')
            overh = input('Wil je ook nog een keer alle woorden uit deze lijst(en) opvragen? (Y/N) ').lower().strip()
            if overh == 'y':
                talk(f'De overhoring gaat beginnen!')
                print('\n\033[38;2;0;0;255mDe overhoring gaat beginnen!\033[0m')
                opvragenfunc(opvragen)
                break
            elif overh == 'n':
                break
            else:
                talk(f'Voer Y of N in.')
                print('Voer Y of N in.')
    else:
        opvragenfunc(opvragen)

talk(f'Overhoring voltooid!')
print('\n\033[38;2;0;0;255mOverhoring voltooid!\033[0m')
