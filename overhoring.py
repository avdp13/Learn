import ast
import random
import time
from pathlib import Path
import subprocess

folder = Path(__file__).resolve().parent / "Dicts"
foldermistakes = Path(__file__).resolve().parent / "Dicts" / 'mistakes'
files = sorted([f.name for f in folder.glob("*.txt")], key=str.lower)
speak = False

overhoringfiles = []

def removecodes(text):
    return (text
            .replace("\033[1;38;2;0;0;255m", "")
            .replace("\033[0m", "")
            .replace("\033[38;2;0;255;0m", "")
            .replace("\033[38;2;255;0;0m", "")
            .replace("\033[38;2;0;0;255m", "")
            .replace("\n", ""))

def print1(text, speak):
    try:
        if speak:
            speechtext = removecodes(text)
            subprocess.run(["espeak-ng", "-v", "nl", "-s", "140", speechtext])
    except FileNotFoundError:
        print('\033[38;2;0;255;0mEspeak-ng niet gevonden. Zorg ervoor dat het geïnstalleerd is als je de spraakoptie gebruikt.\033[0m')
    print(text)

def input1(text, speak):
    try:
        if speak:
            speechtext = removecodes(text)
            subprocess.run(["espeak-ng", "-v", "nl", "-s", "140", speechtext])
    except FileNotFoundError:
        print('\033[38;2;0;255;0mEspeak-ng niet gevonden. Zorg ervoor dat het geïnstalleerd is als je de spraakoptie gebruikt.\033[0m')
    return input(text)

def minuten(tijd):
    totaal = round(tijd)
    m, s = divmod(totaal, 60)
    return f"{m}:{s:02d}"

def askword(woord, foutenlijst, fouten, juisten, overhorenfoutenlist, overhorenfouten):
    if taleno[l2ob] in [f'de naam', f'het begrip']:
        a = input1(f'\n{overhorenfoutenlist.index(woord)+1}. Wat is {taleno[l2ob]} van "\033[1;38;2;0;0;255m{woord}\033[0m\033[38;2;0;0;255m"? \033[0m', speak).lower().strip()
    else:
        a = input1(f"\n{overhorenfoutenlist.index(woord)+1}. Wat is \033[1;38;2;0;0;255m{woord}\033[0m\033[38;2;0;0;255m in het {taleno[l2ob]}? \033[0m", speak).lower().strip()

    if a.translate(str.maketrans('', '', '.!?,"/')) == overhorenfouten[woord].lower().strip().translate(str.maketrans('', '', '.!?,"/')):
        print1("\033[38;2;0;255;0mJuist!\033[0m\033[38;2;0;0;255m", speak)
        juisten += 1
                                     
    else:
        if a in ['', '?']:
            print1(f'\033[38;2;255;0;0mFout\033[0m\033[38;2;0;0;255m. Het was \033[1;38;2;0;0;255m{overhorenfouten[woord]}\033[0m\033[38;2;0;0;255m.', speak)
            fouten += 1
            foutenlijst.append(woord)
        else:
            print1(f'\033[38;2;0;0;255mFout. Het was \033[1;38;2;0;0;255m{overhorenfouten[woord]}\033[0m\033[38;2;0;0;255m.\n', speak)
            while True:
                greken = input1('Wil je het toch goedrekenen? (Doe dit alleen bij typfout/meerdere goede antwoorden.) Y[es]/ N[o] \033[0m', speak).lower().strip()
                if greken == 'n':
                    fouten += 1
                    foutenlijst.append(woord)
                    print1('\033[38;2;0;0;255mHet is \033[38;2;255;0;0mfout\033[0m\033[38;2;0;0;255m gerekend.\n', speak)
                    break
                                                       
                elif greken == 'y':
                    print1('\033[38;2;0;0;255mHet is \033[38;2;0;255;0mjuist\033[0m\033[38;2;0;0;255m gerekend.\n', speak)
                    juisten += 1
                    break

                else:
                    print1('\033[38;2;0;0;255mVoer Y of N in.', speak)
    return foutenlijst, fouten, juisten

def mistakesHeroverhoren(overhoringfiles):
    overhorenfouten = {}

    while True:
        opnieuw = input1('\n\033[38;2;0;0;255mWil je je fouten die je de vorige keer had gemaakt toen je deze lijst(en) oefende opnieuw doen? [y/n]\033[0m ', speak).lower().strip()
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

            print1(f'\n\033[38;2;0;0;255mHoeveelheid woorden die opgevraagd gaan worden: {len(overhorenfouten)}', speak)
                        
            for woord in overhorenfoutenlist:
                foutenlijst, fouten, juisten = askword(woord, foutenlijst, fouten, juisten, overhorenfoutenlist, overhorenfouten)

            print1('''Dit zijn de resultaten van de overhoring van je fouten:''', speak)
            review(foutenlijst, fouten, juisten, '0:00', overhorenfouten)
            
            break
        elif opnieuw == 'n':
            break
        else:
            print1('\033[38;2;0;0;255mVul Y of N in.', speak)

def mistakesIntoTxt(foutenlijst, bestandsnaam):
    if foutenlijst:
        foutenlijststring = str(foutenlijst)
        filemetfolder = foldermistakes / bestandsnaam
        with open(filemetfolder, "w", encoding = 'utf-8') as bestand:
            bestand.write(foutenlijststring)

def bestandsnaam(hvlf):
    while True:
        bestand1 = folder / (input1(f'\033[38;2;0;0;255m    Wat is de naam van het {hvlf+1}e bestand? (Zonder .txt, typ "namen" als je alle mogelijke bestanden wilt.) \033[0m', speak) + '.txt')
        
        if str(bestand1.name) == 'namen.txt':
            print1('\033[38;2;0;0;255m', speak)
            for file in files:
                print1(file, speak)
            print()
            continue
        
        if not bestand1.exists():
            print1('\033[38;2;0;0;255m    Het bestand bestaat niet. Probeer het opnieuw.', speak)
            continue
        lang = str(bestand1)[:-4][-2:].lower()
        
        if lang not in talen:
            while True:
                lang = input1(f"\033[38;2;0;0;255mDe taal van het bestand is niet herkend. Wat is de taal van het bestand? (du, en, fa, la, gr, es) \033[0m", speak).lower().strip()
                if lang not in talen:
                    print1('\033[38;2;0;0;255mKies uit: du, en, fa, la, gr, es', speak)
                else:
                    return bestand1, lang
        else:
            return bestand1, lang

def review(foutenlijst, fouten, juisten, tijd, opvragen):
    print()
    totaal = juisten + fouten
    cijfer = round(juisten / totaal * 10, 1) if totaal else 0
    print1(f"""Hoeveelheid fouten: {fouten}
Hoeveelheid juist: {juisten}
Hoeveelheid vragen: {len(opvragen)}
Hoeveelheid tijd: {tijd}
Cijfer: {cijfer}""", speak)
    if not foutenlijst:
        print1('\nJe had alles goed!', speak)

        for file in overhoringfiles:
            file1 = foldermistakes / file.name
            print1(f'\n\033[38;2;0;0;255mHet bestand {file.name} met je fouten wordt verwijderd.\033[0m', speak)
            if file1.exists():
                file1.unlink()

    else:
        foutenlijst.sort(key=str.lower)
        print1("Je had fout:", speak)
        for woordfout in foutenlijst:
            print1(f"    {woordfout}: {opvragen[woordfout]}", speak)

        print()

        while True:
            opnieuw = input1('Wil je je fouten opnieuw doen? [y/n]\033[0m ', speak).lower().strip()

            if opnieuw == 'y':
                opvragen1 = {}
                for fout in foutenlijst:
                    opvragen1[fout] = opvragen[fout]
                opvragenfunc(opvragen1)
                break
            elif opnieuw == 'n':
                break
            else:
                print1('\033[38;2;0;0;255mVul Y of N in.', speak)
        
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

    print1(f'\n\033[38;2;0;0;255mHoeveelheid woorden die opgevraagd gaan worden: {len(opvragen)}', speak)

    for woord in woorden:
        foutenlijst, fouten, juisten = askword(woord, foutenlijst, fouten, juisten, woorden, opvragen)
    end = time.time()
    tijd = minuten(round(end - start, 0))

    review(foutenlijst, fouten, juisten, tijd, opvragen)

talen = {'du': 'Duits', 'en': 'Engels', 'fa': 'Frans', 'la': 'Nederlands', 'gr': 'Nederlands', 'gs': '', 'ak': '', 'bi': '', 'es': 'Esperanto'}

print1('\033[38;2;0;0;255mWelkom bij de overhoring!\n', speak)

while True:
    speak = input('\033[38;2;0;0;255mWil je dat de computer de vragen voorleest? (Y/N) \033[0m').lower().strip()
    if speak not in ['y', 'n']:
        print('\033[38;2;0;0;255mKies uit Y of N')
    elif speak == 'y':
        speak = True
        break
    elif speak == 'n':
        speak = False
        break

while True:
    try:
        hoeveelhtxts = max(1, int(input1('\n\033[38;2;0;0;255mHoeveel lijsten wil je invoegen? (Het moet allemaal dezelfde taal zijn.) \033[0m', speak)))
        break
    except ValueError:
        print1('\033[38;2;0;0;255mVoer een getal in.', speak)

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
        print1('\033[38;2;0;0;255mDe talen van de bestanden zijn niet hetzelfde. Probeer het opnieuw. \033[0m \n', speak)

l2ob = difflangs[0]

if l2ob in ['gs', 'ak', 'bi']:
    while True:
        naarovanuit = input1(f"\n\033[38;2;0;0;255mWil je de definitie van de begrippen geven of de naam van het begrip geven? (Typ D(eninitie) of N(aam)) \033[0m", speak).lower().strip()
        if naarovanuit not in ["n", "d"]:
            print1('\033[38;2;0;0;255mKies uit d of n', speak)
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
        naarovanuit = input1(f"\n\033[38;2;0;0;255mWil je het naar het {talen[l2ob]} or vanuit het {talen[l2ob]}? (Typ N(aar) or V(anuit)) \033[0m", speak).lower().strip()
        if naarovanuit not in ["n", "v"]:
            print1('\033[38;2;0;0;255mKies uit n or v', speak)
        else:
            break
    
    if naarovanuit == "n":
        taleno = {'du': 'Duits', 'en': 'Engels', 'fa': 'Frans', 'es': 'Esperanto'}
        opvragen1 = opvragen
        opvragen = {v: k for k, v in opvragen1.items()}

    elif naarovanuit == "v":
        taleno = {'du': 'Nederlands', 'en': 'Nederlands', 'fa': 'Nederlands', 'es': 'Nederlands'}

if len(opvragen) == 0:
    print1('\033[38;2;0;0;255mEr zijn geen woorden om op te vragen. Het programma wordt afgesloten.\033[0m', speak)
else:
    mistakesherover = False
    for file in overhoringfiles:
        filemistakes = foldermistakes / file.name
        if filemistakes.exists():
            mistakesherover = True
    if mistakesherover:
        mistakesHeroverhoren(overhoringfiles)
    
        while True:
            overh = input1('\n\033[38;2;0;0;255mWil je ook nog een keer alle woorden uit deze lijst(en) opvragen? (Y/N) \033[0m', speak).lower().strip()
            if overh == 'y':
                print1('\n\033[38;2;0;0;255mDe overhoring gaat beginnen!\033[0m', speak)
                opvragenfunc(opvragen)
                break
            elif overh == 'n':
                break
            else:
                print1('\033[38;0;0;255mVoer Y of N in.', speak)
    else:
        opvragenfunc(opvragen)

print1('\n\033[38;2;0;0;255mOverhoring voltooid!\033[0m', speak)
