dictCharacters =  {
        'A': 1, 'J': 1, 'S': 1,
        'B': 2, 'K': 2, 'T': 2,
        'C': 3, 'L': 3, 'U': 3,
        'D': 4, 'M': 4, 'V': 4,
        'E': 5, 'N': 5, 'W': 5,
        'F': 6, 'O': 6, 'X': 6,
        'G': 7, 'P': 7, 'Y': 7,
        'H': 8, 'Q': 8, 'Z': 8,
        'I': 9, 'R': 9
        }

class Numerology:

    # initialize and get name and birthdate
    # a
    def __init__(self, sNameTAC, sBirthDateTAC):
        self.__Name = sNameTAC
        self.__BirthDate = sBirthDateTAC

    # ---

    # return name
    @property
    def Name(self):
        return self.__Name
    # set name

    # return lifepath number
    @property
    def LifePath(self):
        tmpNum = 0
        sBirthdate = self.__BirthDate
        sBirthdate = sBirthdate.replace("/", "").replace("-", "")

        for character in sBirthdate:
            tmpInt = character
            tmpNum += int(tmpInt)

        while tmpNum > 9:
           # print(f'debug numerology birthdate {tmpNum}')
            strTemp = str(tmpNum)
            tmpNum2 = 0
            for i in range(len(strTemp)):
                tmpNum2 += int(strTemp[i])
                tmpNum = tmpNum2
        return tmpNum
    # RETURN BIRTHDATE
    @property
    def Birthdate(self):
        sBirthdate = self.__BirthDate
        return sBirthdate
    #set birthdate
    @Birthdate.setter
    def Birthdate(self, NewBirthDate):
        self.__BirthDate = NewBirthDate

    # return attitude
    @property
    def Attitude(self):
        sBirthdate = self.__BirthDate
        sBirthdate = sBirthdate.replace("/", "").replace("-", "")
        tmpNum = 0
        for i in range(4):
            tmpNum += int(sBirthdate[i])
        while tmpNum > 9:
            #print(f'debug numerology attitude {tmpNum}')
            strTemp = str(tmpNum)
            tmpNum2 = 0
            for i in range(len(strTemp)):
                tmpNum2 += int(strTemp[i])
                tmpNum = tmpNum2
        return tmpNum


    # return birth day
    @property
    def BirthDay(self):
        Birthdate = self.__BirthDate
        tmpNum = 0
        strNum = str(Birthdate)
        tmpNum += int(strNum[3])
        tmpNum += int(strNum[4])
        while tmpNum > 9:
           # print(f'debug numerology birthday {tmpNum}')
            strTemp = str(tmpNum)
            tmpNum2 = 0
            for i in range(len(strTemp)):
                tmpNum2 += int(strTemp[i])
                tmpNum = tmpNum2
        return tmpNum

    @property
    def Personality(self):

        sName = self.__Name.upper()
        try:
            nameAdd = 0
            lstVowels = ["A", "E", "I", "O", "U"]
            for character in sName:
                if character not in lstVowels:
                    if character in dictCharacters:
                        nameAdd += dictCharacters[character]
                elif character.isdigit():
                    pass

                elif character == " ":
                    nameAdd += 0
        except TypeError:
            pass
        while nameAdd > 9:
            # print(f'debug numerology {nameAdd}')
            strTemp = str(nameAdd)
            tmpNum = 0
            for i in range(len(strTemp)):
                tmpNum += int(strTemp[i])
            nameAdd = tmpNum
        return nameAdd

    @property
    def PowerName(self):
        soulNum = self.Soul
        persNum = self.Personality
        nameAdd = soulNum + persNum

        while nameAdd > 9:
            #print(f'debug power name {nameAdd}')
            strTemp = str(nameAdd)
            tmpNum = 0
            for i in range(len(strTemp)):
                tmpNum += int(strTemp[i])
            nameAdd = tmpNum
        return nameAdd
    # Code the "is-ers":
    @property
    def WholeName(self):

        sName = self.__Name.upper()
        try:
            nameAdd = 0
            for character in sName:
                if character in dictCharacters:
                    nameAdd += dictCharacters[character]
                elif character.isdigit():
                    pass

                elif character == " ":
                    nameAdd += 0
        except TypeError:
            pass
        while nameAdd > 9:
            #print(f'debug numerology {nameAdd}')
            strTemp = str(nameAdd)
            tmpNum = 0
            for i in range(len(strTemp)):
                tmpNum += int(strTemp[i])
            nameAdd = tmpNum
        return nameAdd




    @property
    def Soul(self):
        sName = self.__Name.upper()
        try:
            nameAdd = 0
            lstVowels = ["A", "E", "I", "O", "U"]
            for character in sName:
                if character in lstVowels:
                    if character in dictCharacters:
                        nameAdd += dictCharacters[character]
                elif character.isdigit():
                    pass

                elif character == " ":
                    nameAdd += 0
        except TypeError:
            pass
        while nameAdd > 9:
            # print(f'debug numerology {nameAdd}')
            strTemp = str(nameAdd)
            tmpNum = 0
            for i in range(len(strTemp)):
                tmpNum += int(strTemp[i])
            nameAdd = tmpNum
        return nameAdd

    def __str__(self):
        return "Timothy Champney - Numerology"


