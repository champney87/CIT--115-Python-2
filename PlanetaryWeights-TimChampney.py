#Author: Timothy Champney - Python 2
#Assignment: PlanetaryWeightsDictionaries
#
# What did I like about this assignment?:
# Answer- I liked this assignment because it was a great example of using dictionaries with
#        Loops and making things efficient.
# What did I struggle with?
# Answer-  I struggled with using pickling for a bit and I am stillhoning in onmy skills with certain
#         conditional processes and the best way to handle them efficiently.
# 2 Things I earned from this assignment:
# 1. I learned how to use pickling.
# 2. I learned how to process values in a dictionary with a loop.

import pickle
import string
print_Hist = False
#set planet constants in dictionary
tcPLANET_WEIGHTS= {"Mercury": 0.38,"Venus": 0.91,"Moon": 0.165,"Mars": 0.38,"Jupiter": 2.34,"Saturn": 0.93, "Uranus": 0.92, "Neptune": 1.12, "Pluto": 0.066}

# function to display history
def printHistory(dictionary):
    # accumulator to count names in history
    accumNum = 1
    # print header
    print('Recorded Names and weights in history file:')
    print('------------------------')
    # loop to get each name and weight
    for name in dictionary:
        accumNum += 1
    for prsn in dictionary:
        print(f'{accumNum}.:Name:{prsn} Weight on Earth: {dictionary[prsn]}')
        accumNum += 1
    print('*****************************')

# loop to call function that loads and calculates weights

    for name in dictionary:
        LoadWeights(name, dictionary[name])
        print('--------------------------------')

def loadHistory():
    #error handling
    eof = False
    # create empty dictionary
    tcPlanetHist = {}
    try:
        # try to open and read pickled history file
        tcHistFile = open('tcPlanetaryWeights.db', "rb")

        while not eof:
            try:
                #load history file and return file exists and dict to where function was called
                tcPlanetHist = pickle.load(tcHistFile)

                return tcPlanetHist

            except EOFError:
                # if error close
                eof = True
                tcHistFile.close()

    except FileNotFoundError:

        #no history file return file not found and the empty dict
        return tcPlanetHist

def addToHistory(name, weight, history):
    # if loaded history file exists with entries append to the end of that history

    if len(history) > 0:
        tcHistory = history

    else:
        # if history empty creat empty dictionary to create new
        tcHistory = {}

    try:
        # enter unigue entries into dictionary
        if name not in tcHistory:
            tcHistory[name] = weight

            output_file = open('tcPlanetaryWeights.db', 'wb')
            pickle.dump(tcHistory, output_file)
            output_file.close()

    except EOFError:
        print('error writing history file')

def LoadWeights(Name, Weight):
    tcWeight = float(Weight)
    try:
        print(f'Loading weights for {Name}...')
        print('---------')
        print(f'{Name}\'s weight on Earth: {tcWeight:.2f}')
        print(f'----------------Planet----------------(lbs)-')
        for planet in tcPLANET_WEIGHTS:
            tmpweight = float(tcPLANET_WEIGHTS[planet])
            tcCalcWeight = tcWeight * tmpweight
            format = f'The weight for {Name} on {planet} is:'
            print(f'{format:<35}' + f'{tcCalcWeight:>10.2f}')
    except ValueError:
        print('Error reading weights.')

def getPersonInfo(history):
    nameUnique = False
    isValid = False
    isNum = False
    weight = 0
    while not nameUnique:
        name = input("What is your name?(Enter key to quit): ")
        repeat= checkIfRepeat(name, history)
        if repeat:
            print('Name already exists in history file! Choose another name.')
            nameUnique = False
        else:
            nameUnique = True

    if name == '':
        isValid = True
        return name, weight

    while not isValid:
        try:
            weight = float(input("Enter your weight(must be number greater than 0): "))
            isNum = True
        except ValueError:
            isValid = False
        if isNum:
            if weight < 1:
                isValid = False
            elif weight > 0:
                isValid = True
                return  name, weight

def checkIfRepeat(name, history):
    epeat = False
    lowname = name.lower()
    for names in history:
        lownames = names.lower()
        if lownames == lowname:
            repeat = True
            return repeat
        else:
            repeat = False

def Main():
    #--request to load history

    valid_Response = False
    while not valid_Response:
        print('Imortant: Selecting no will overwrite the previous history file!')
        response = input('Would you like to load the history file?(Y or N): ').lower()
        if response == 'y':
            print_Hist = True
            valid_Response = True
            tcdictPlanetHist = loadHistory()
            if tcdictPlanetHist == {}:
                print('No history file present. Creating NEW file.')
            elif print_Hist:
                print('Loading history file...')
                printHistory(tcdictPlanetHist)
                # sort and display history
        elif response == 'n':
            print_Hist = False
            valid_Response = True
            tcdictPlanetHist = {}

            print('History file not loaded!')
        else:
            print('Invalid Entry: Please enter Y or N')
            valid_Response = False

    #response = response.lower()

    #--get name and weight from function
    sPersonTC, fWeightTC = getPersonInfo(tcdictPlanetHist)
    #--once name and weight returned
    while not sPersonTC == '':

        #check if repea in dictionary
        LoadWeights(sPersonTC, fWeightTC)
        addToHistory(sPersonTC, fWeightTC, tcdictPlanetHist)

        sPersonTC, fWeightTC = getPersonInfo(tcdictPlanetHist)
        if sPersonTC == '':
            print('....Goodbye!......')
            exit
    else:
        exit

Main()