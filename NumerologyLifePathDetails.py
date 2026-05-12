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

        # look for consonants using vowels as reference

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


    @property
    def Soul(self):
        # look for vowels using list vowels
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

    # class for details with inherited parent class

class Details(Numerology):

    def __init__(self, Name,DateOB):
       #self.__init__(self,Name,DateOB)
       # use super function to call methods from parent class
        super().__init__(Name,DateOB)

    @property
    def getLifePathDescription(self):


        # create dictionary for life path results and arrange key values asccordingly to call them
        self.__dictLifePathDescription = {1: " The Independent: Wants to work/think for themselves.",
                                          2: " The Mediator: Avoids conflict and wants love and harmony.",
                                          3: " The Performer: Likes music, art and to perform or get attention.",
                                          4: " The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful.",
                                          5: " The Adventurer: Likes to travel and meet others, often an extrovert.",
                                          6: " The Inner Child: Is meant to be a parent and/or one that is young at heart.",
                                          7: " The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality.",
                                          8: " The Executive: Gravitates to money and power.",
                                          9: " The Humanitarian: Helps others and/or experiences pain and learns the hard way."}
        # call the result based on life path num as key
        result = self.__dictLifePathDescription[int(self.LifePath)]
        # return the Life Path number description
        return result

    def show_Parent_Results(self):
        # call methods from parent class to return those properties

        PowerNum = self.PowerName
        BirthdayNum = self.BirthDay
        LifePathNum = self.LifePath
        AttitudeNum = self.Attitude
        SoulNum = self.Soul
        DOB = self.Birthdate
        PersonalityNum = self.Personality

        return PowerNum, BirthdayNum, LifePathNum, AttitudeNum, SoulNum, DOB, PersonalityNum

    def __str__(self):
        return self.getLifePathDescription
