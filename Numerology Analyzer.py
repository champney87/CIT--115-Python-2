# Name: Timothy Champney
# Assignment: Numerology Classes
# Reflection: Share something you liked in this assignment: I really liked getting to create my own classes and practice using objects and methods.
# Share something you struggled with:
# I originally was going to use a formula for the letters, an i came up with one that worked but i settled on a dictionary because i liked it better.
# Think back to a previous assignment how could you rewrite it to use Python classes?:
# I could create classes and objects for the variables like planets and their weight factors in Planetary weights.
# Share exactly 2 things you learned on this assignment:
# 1. I learned how to make my own objects and classes.
# 2. I learned how to use a decorator to use my objects methods as properties

import Numerology as Analyzer

import re
from datetime import datetime

def isValidDateFormat(DateToTest: str) -> bool:

    # check if correct format

    return bool(re.match(r'^\d{2}[-/]\d{2}[-/]\d{4}$', DateToTest))

def isValidDate(sDateToTest: str) -> 'class datetime.datetime':

    # Checks to make sure it IS a VALID date:

    sDateToTest = sDateToTest.replace("/","").replace("-","")

    try:
        # Make sure it is a valid date:
        datTest =  datetime.strptime(sDateToTest, '%m%d%Y')
        # debugging ----print(datTest, type(datTest))
        return True
    except:
        return False


def Main():
    validEntry = False
    validBirth = False
    # set sName as empty so variable is defined
    AddAnother = True
    sNameTAC = ''
    while AddAnother:

        while validEntry == False:

            validBirth = False
            invalidChar = 0
            sNameTAC = input("Enter client first and last name(Enter new Client or 'Q' to Quit): ")
            if sNameTAC.upper() == '':
                print(f"Not valid entry! Enter a name or 'Q' to quit")
                validEntry = False
                AddAnother = True

            elif sNameTAC.upper() == 'Q':
                AddAnother = False
                print("""
                Numbers and some potential meanings...
                1 (The Leader): Individualistic, ambitious, pioneering, and independent.
                2 (The Diplomat): Sensitive, cooperative, peacemaker, and harmonious.
                3 (The Communicator): Creative, expressive, enthusiastic, and social.
                4 (The Builder): Practical, disciplined, organized, and stable.
                5 (The Freedom Seeker): Adventurous, dynamic, change-oriented, and versatile.
                6 (The Nurturer): Responsible, caring, empathetic, and community-focused.
                7 (The Seeker): Analytical, spiritual, intellectual, and introverted.
                8 (The Achiever): Authoritative, business-minded, balanced, and powerful.
                9 (The Humanitarian): Altruistic, compassionate, visionary, and selfless.
                """)
                #validEntry = True
                exit()


            else:
                sNameTACsplit = sNameTAC.split(" ")
                # print(f'debug {len(sNameTACsplit)}')

                for i in range(len(sNameTACsplit)):

                    for letter in sNameTACsplit[i]:
                        if letter.isalpha():
                            pass
                        else:
                            invalidChar += 1

                    if invalidChar > 0:
                        print('Invalid character(s) .(must be letters a-z only separated by a space)')
                        validEntry = False
                    elif invalidChar == 0:

                       validEntry = True

        while validBirth == False:


            if sNameTAC.upper() == "Q" or sNameTAC.upper() == "":
                pass
            else:
                nBirthdate = input('Enter client birth date (must be 8 digit only separated by / or -, and must be valid date(MM/DD/YYYY)): ')
                validformat = isValidDateFormat(nBirthdate)
                if validformat:
                    validDate = isValidDate(nBirthdate)


                    if validDate:
                        validBirth = True
                        powerNameNum, birthdayNum, LifePathNum, AttitudeNum, SoulNum, newDOBTAC, PersonalityNumTAC = getNewNumbers(sNameTAC,nBirthdate)

                        # display results
                        # formula to determine spacing for name
                        if len(sNameTAC) <= 20:
                            spacing = 20 - len(sNameTAC)
                            x = ' ' * spacing
                        else:
                            x = ' ' * 0
                        # list of meta data for display for formatting
                        display_text = ['Client DOB: ','Life Path number: ','Birthday number: ','Personality number: ','Attitude number: ','Power Name number: ','Soul number: ']
                        print('')
                        print(f'Client Name: {x}',end=" ")
                        for i in range(len(sNameTACsplit)):
                           print(f'{sNameTACsplit[i].capitalize():>}',end=" ")
                        print('')
                        print(f'{display_text[0]:.<20}{newDOBTAC:.>12}')
                        print(f'{display_text[1]:.<20}{LifePathNum:.>12}')
                        print(f'{display_text[2]:.<20}{birthdayNum:.>12}')
                        print(f'{display_text[3]:.<20}{PersonalityNumTAC:.>12}')
                        print(f'{display_text[4]:.<20}{AttitudeNum:.>12}')
                        print(f'{display_text[5]:.<20}{powerNameNum:.>12}')
                        print(f'{display_text[6]:.<20}{SoulNum:.>12}')
                        print('')

                        # reset loop for next entry
                        sNameTAC = ''
                        validEntry = False
                        AddAnother = True

                    else:
                        # refuse invalid date and request again for valid data
                        print('Date is not valid!')
                        validBirth = False
                else:
                    #if format not valid display and request again
                    print('Invalid date format')
                    validBirth = False


#function to call class with each entry and return data
def getNewNumbers(name, birthdate):
    # create new instance of numerology class
    newResults = Analyzer.Numerology(name, birthdate)

    # call for data from class and assign returned data to variables
    newPowerNum = newResults.PowerName
    newBirthdayNum = newResults.BirthDay
    newLifePathNum = newResults.LifePath
    newAttitudeNum = newResults.Attitude
    newSoulNum = newResults.Soul
    newDOB = newResults.Birthdate
    newPersonalityNum = newResults.Personality

    # supply the data to where function was called
    return newPowerNum, newBirthdayNum, newLifePathNum, newAttitudeNum, newSoulNum, newDOB, newPersonalityNum

# call the main function
Main()