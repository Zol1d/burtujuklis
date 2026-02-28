import random
import json
import re
from string import ascii_lowercase
import time
from os import system

## Pieraksti ##############################################################
# Mainīgie (globālie):
#   objects = list[str] ar visiem objektu nosaukumiem
#   object = str - pašreizējais objekta nosaukums
#   tableMap = dict[str] - tabula 'dict' veidā:
#     {
#        "rindas nummurs: int": [
#           objekta nosaukums: str,
#           objekta vārda pirmā burta indekss: int,
#           objekta vārda pēdējā burta indekss: int
#        ]
#     }
#   table = str - tabula
#   maxLength = int - rindu maksimālais garums
#   _table (jebkurā vietā) = tabula 'list' veidā
#   letterMap = dict[str: list[int] | int] - burtu vārdnīca
#   firstStart = bool - vai šī ir pirmā reize šajā sesijā
# Klases:
#   Timer = spēles taimeris
#   Colors = Krāsas konsolei
#   Colors.Background = Fona krāsas konsolei
###########################################################################

ALPHABET = list(ascii_lowercase)
HEADER = "\n   A B C D E F G H I J K L M N O P Q R S T U V W X Y Z A B C D E F G H I J K L M N O P Q R S T U\n  ----------------------------------------------------------------------------------------------\n"
letterMap = {"a": [0, 26], "b": [1, 27], "c": [2, 28], "d": [3, 29], "e": [4, 30], "f": [5, 31], "g": [6, 32], "h": [7, 33], "i": [8, 34], "j": [9, 35], "k": [10, 36], "l": [11, 37], "m": [12, 38], "n": [13, 39], "o": [14, 40], "p": [15, 41], "q": [16, 42], "r": [17, 43], "s": [18, 44], "t": [19, 45], "u": [20, 46], "v": 21, "w": 22, "x": 23, "y": 24, "z": 25}
table = HEADER
tableMap = {}
maxLength = 47
firstStart = True

class Timer:
    def __init__(self):
        self._start_time = None

    def start(self):
        self._start_time = time.perf_counter()

    def stop(self):
        elapsed_time = time.perf_counter() - self._start_time
        self._start_time = None
        return round(elapsed_time)

def addSpaces(string: str):
    newStr = ""
    for letter in string:
        newStr += letter + " "
    return newStr

class Colors:
    Red = "\033[91m"
    Green = "\u001b[32m"
    Yellow = "\u001b[33m"
    Magenta = "\u001b[35m"
    class Background:
        Green = "\u001b[42m"
    Reset = "\u001b[0m"

def isCorrect(x, y):
    global letterMap
    return x == letterMap[y][0] or x == letterMap[y][1] if type(letterMap[y]) == list else x == letterMap[y]

def tableLoop():
    global tableMap, table
    while tableMap != {}:
        address0 = input(f"{Colors.Magenta}Ievadi pirmā burta adresi: {Colors.Yellow}").lower()
        try:
            regExMatch = re.match("([A-Z]{1})([0-9]{1,2})", address0, re.IGNORECASE | re.UNICODE)
            if regExMatch == None:
                print(Colors.Reset + table)
                print(f"{Colors.Red}Kļūda: Adreses formāts nav pareizs, piemēram: A4{Colors.Reset}")
                return tableLoop()
            elif not isCorrect(tableMap[int(regExMatch.group(2))][1], regExMatch.group(1)):
                print(Colors.Reset + table)
                print(f"{Colors.Red}Kļūda: Adrese nav pareiza!{Colors.Reset}")
                return tableLoop()
        except KeyError:
            print(Colors.Reset + table)
            print(f"{Colors.Red}Kļūda: Adrese nav pareiza!{Colors.Reset}")
            return tableLoop()
        
        num = int(regExMatch.group(2))

        objIndex = (table.find(addSpaces(tableMap[num][0])))+1
        _table = list(table)
        _table.insert(0, Colors.Reset)
        _table.insert(objIndex, Colors.Background.Green)
        _table.insert(objIndex+2, Colors.Reset)
        _table = ''.join(_table)
        print(_table)

        address1 = input(f"{Colors.Magenta}Ievadi pēdējā burta adresi: {Colors.Yellow}").lower()
        try:
            regExMatch = re.match("([A-Z]{1})([0-9]{1,2})", address1, re.IGNORECASE | re.UNICODE)
            if regExMatch == None:
                print(Colors.Reset + table)
                print(f"{Colors.Red}Kļūda: Adreses formāts nav pareizs, piemēram: A4{Colors.Reset}")
                return tableLoop()
            elif num != int(regExMatch.group(2)):
                print(Colors.Reset + table)
                print(f"{Colors.Red}Kļūda: Adreses rinda nesakrīt!{Colors.Reset}")
                return tableLoop()
            elif not isCorrect(tableMap[num][2], regExMatch.group(1)):
                print(Colors.Reset + table)
                print(f"{Colors.Red}Kļūda: Adrese nav pareiza!")
                return tableLoop()
        except KeyError:
            print(Colors.Reset + table)
            print(f"{Colors.Red}Kļūda: Adrese nav pareiza!{Colors.Reset}")
            return tableLoop()

        _table = list(table)
        _table.insert(0, Colors.Reset)
        _table.insert(objIndex, Colors.Green)
        _table.insert((objIndex+(tableMap[int(regExMatch.group(2))][2] - tableMap[int(regExMatch.group(2))][1])*2)+2, Colors.Reset)
        table = ''.join(_table)
        print(table)

        del tableMap[num]


with open("objects.txt", encoding="utf-8") as f:
    objects = f.readlines()
random.shuffle(objects)

with open("myword.txt", encoding="utf-8") as f:
    myword = list(f.read().lower())

def endChallengeLoop():
    global table, myword
    objName = input(f"{Colors.Yellow}Atrodi Liepājas objekta nosaukumu, ko veido sarkanie burti: {Colors.Magenta}").lower()
    print(Colors.Reset + table)
    if (" " in objName and objName == ''.join(myword).replace("-", " ")) or objName == ''.join(myword):
        return

    print(f"{Colors.Red}Kļūda: Objekta nosaukums nav pareizs!{Colors.Reset}")
    return endChallengeLoop()

system("color")
system('mode con: cols=100 lines=49')
while True:
    _myword = list(myword)
    for object in objects:
        index = objects.index(object)+1
        object = object.replace("\n", "").lower()
        word = ""
        try:
            choice = random.choice(_myword)
            randWordsStart = choice
            _myword.remove(choice)
        except IndexError:
            randWordsStart = ""
        randWordsEnd = ""

        for _ in range(random.randrange(0, maxLength-len(object)) if len(object) < maxLength else 0):
            randWordsStart += random.choice(ALPHABET)
        for _ in range(maxLength-len(object+randWordsStart) if len(object+randWordsStart) < maxLength else 0):
            randWordsEnd += random.choice(ALPHABET)
        
        tableMap[index] = [object, len(randWordsStart), len(randWordsStart + object)-1]

        for letter in randWordsStart + object + randWordsEnd:
            word += letter + " "

        table += f"{str(index) + '|' if index > 9 else str(index) + ' |'}{word}\n"

    ### HOME SCREEN ###
    try:
        with open("playerTimes.json", "x", encoding="utf-8") as f:
            f.write("{}")
        playerTimes = {}
    except FileExistsError:
        with open("playerTimes.json", encoding="utf-8") as f:
            playerTimes = json.load(f)

    timeTable = "VĀRDS - LAIKS\n    -------------\n"
    for player, playersTime in dict(sorted(playerTimes.items(), key=lambda item: item[1])).items():
        timeTable += f"    {player} - {divmod(playersTime, 60)[0]}:{divmod(playersTime, 60)[1]}\n"
    
    spaces = ""
    for _ in range(31-timeTable.count("\n")):
        spaces += "\n"

    print(f'''{Colors.Yellow}     ____             _                _       _    _ _     
    |  _ \           | |              | |  _  | |  | (_)    
    | |_) |_   _ _ __| |_ _   _       | |_   _| | _| |_ ___ 
    |  _ <| | | | '__| __| | | |  _   | | | | | |/ / | / __|
    | |_) | |_| | |  | |_| |_| | | |__| | |_| |   <| | \__ \ 
    |____/ \__,_|_|   \__|\__,_|  \____/ \__,_|_|\_\_|_|___/

    {Colors.Magenta}Nosacījumi:{Colors.Reset}
        - Spēlē jāatrod Liepājas objekti
        - "-" skaitās kā atstarpe
        - Objektu nosaukumi var sākties un beigties arī ar pēdiņām

    {Colors.Magenta}Labākie laiki:{Colors.Reset}
    -------------
    {timeTable if playerTimes != {} else "Nav"}
    ''')

    print(spaces + Colors.Magenta)

    if firstStart:
        playerName = input("Ievadi savu vārdu, lai sāktu spēli: " + Colors.Reset)
    else:
        if input("Vai tu vēlies spēlēt vēlreiz? " + Colors.Reset).lower() != "jā":
            exit()
    ### HOME SCREEN ###

    timer = Timer()
    timer.start()
    print(table)
    tableLoop()

    for count in range(len(myword)):
        ns = [i for i, x in enumerate(table) if x == "\n"]
        index = ns[count+2]+4
        table = table[:index] + Colors.Red + table[index] + Colors.Reset + table[index+1:]

    print(Colors.Reset + table)
    endChallengeLoop()
    finishTime = timer.stop()
    mins, secs = divmod(finishTime, 60)

    try:
        if min(playerTimes.values()) > finishTime:
            print(f"{Colors.Green}Apsveicu! Tu esi pārspējis rekordu, atrisinot šo burtu jūkli {mins} {'minūtē' if str(mins).endswith('1') else 'minūtēs'} un {secs} {'sekundē' if str(secs).endswith('1') else 'sekundēs'}!{Colors.Reset}")
            playerTimes[playerName] = finishTime
        elif playerTimes[playerName] > finishTime:
            print(f"{Colors.Green}Apsveicu! Tu esi pārspējis savu personīgo rekordu, atrisinot šo burtu jūkli {mins} {'minūtē' if str(mins).endswith('1') else 'minūtēs'} un {secs} {'sekundē' if str(secs).endswith('1') else 'sekundēs'}!{Colors.Reset}")
            playerTimes[playerName] = finishTime
        else:
            print(f"{Colors.Green}Malacis, tu esi atrisinājis šo burtu jūkli {mins} {'minūtē' if str(mins).endswith('1') else 'minūtēs'} un {secs} {'sekundē' if str(secs).endswith('1') else 'sekundēs'}!{Colors.Reset}")
    except ValueError:
        print(f"{Colors.Green}Malacis, tu esi atrisinājis šo burtu jūkli {mins} {'minūtē' if str(mins).endswith('1') else 'minūtēs'} un {secs} {'sekundē' if str(secs).endswith('1') else 'sekundēs'}!{Colors.Reset}")
        playerTimes[playerName] = finishTime
    except KeyError:
        print(f"{Colors.Green}Apsveicu! Tu esi atrisinājis savu pirmo burtu jūkli {mins} {'minūtē' if str(mins).endswith('1') else 'minūtēs'} un {secs} {'sekundē' if str(secs).endswith('1') else 'sekundēs'}!{Colors.Reset}")
        playerTimes[playerName] = finishTime

    with open("playerTimes.json", "w+", encoding="utf-8") as f:
        json.dump(playerTimes, f, ensure_ascii=False, indent=4)
    
    firstStart = False
    if input('Vai tu vēlies redzēt rezultātus? ').lower() != "jā":
        exit()
    table = HEADER
    tableMap = {}
