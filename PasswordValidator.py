#Password Validator - Spring 2026
#Author: Timothy Champney
'''
This program checks whether a password is valid or not.

===Questions for assignment===
--
1. What did I like about this assignment
Answer- I liked using string methods to identify details within the string.
2. Share what you struggled with.
Answer- I had i little difficulty with making the check for pass in the beginning to redundant.
3. How did you write your code to be efficient and reduce redundancy?
Answer - I learned to use string methods to reduce redundancy and also checked letters one time for the
--requirements instead of redundantly.
4. Share 2 top things you learned from this assignment.
Answer- Using string methods in a loop, and a dictionary for characters used twice.
+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
'''
# set valid as false for loop
import string



#  -- Get user first and last name
def getUserName():
    #prompt user to enter full name
    nameOK = False
    while nameOK == False:
        sInputNameTAC = input("Please enter your first and last name(separated by a space): ")
        #split name
        sSplitNameTAC = sInputNameTAC.split(" ")
        if len(sSplitNameTAC) == 2:
            nameOK = True
        else:
            print("Entry nvalid: Must be a first and a last name.(separated by a space)")
            nameOK = False

    # Create variable for first and last name

    sFirst_nameTAC = sSplitNameTAC[0].capitalize()
    #prompt user to enter last name - store as variable
    sLast_nameTAC = sSplitNameTAC[1].capitalize()
    #create variable for full name (concatenate)
    sFull_nameTAC = sFirst_nameTAC + ' ' + sLast_nameTAC

    #get initials and create list of possible combinations (case sensitive)
    sInitialsTAC = str.lower(sFirst_nameTAC[0]+ sLast_nameTAC[0])


    #return full name and initials
    return sFull_nameTAC, sInitialsTAC

#--Print duplicates in dictionary
def display_duplicates(dictionary):
    print("These characters used more than once:")
    for key in dictionary:
        value = dictionary[key]
        if value > 1:

            print(f'{key}: {value} times')


 #-- code loop to keep requesting password until valid
def checkPassword(sPassTAC,sInitials):
    # set local temporary accumulator variable for loop

    iValidCountTAC = 0
    sInitialsTAC = sInitials
    iCaseUpperTAC = 0
    iCaseLowerTAC = 0
    iNumbersTAC = 0
    iSpecialCharTAC = 0
    sSPECIALCHARTAC = "!@#$%^"
    iPassLengthTAC = len(sPassTAC)



    dictChars = {}

    #check password and return number of capital, lowercase, numbers, and special character
    for letter in sPassTAC:
        if letter in sSPECIALCHARTAC:
            iSpecialCharTAC += 1
        elif letter.isupper():
            iCaseUpperTAC += 1
        elif letter.islower():
            iCaseLowerTAC += 1
        elif letter.isdigit():
            iNumbersTAC += 1

        # BC Put duplicate dictionary code here
        #chck if any duplicates and return if valid or not
        if letter in dictChars:
            dictChars[letter] += 1
        else:
            dictChars[letter] = 1

    if any(value > 1 for value in dictChars.values()):
        print("Password must not contain any duplicates of any character.")
           #Check characters and display duplicates
        display_duplicates(dictChars)
       # iValidCountTAC = 0
    else:
        iValidCountTAC += 1




    #----check for uppercase (if not present display message)
    #  count valid requirements
    if iCaseUpperTAC >= 1:
        iValidCountTAC += 1
    else:
        print("Password must contain at least 1 uppercase letter.")
     #   iValidCountTAC = 0
    #check for lowercase (if not present display message)
    if iCaseLowerTAC >= 1:
        iValidCountTAC += 1
    else:
        print("Password must contain at least 1 lowercase letter.")
      #  iValidCountTAC = 0
    #--check for numbers (if not present display message)
    if iNumbersTAC >= 1:
        iValidCountTAC += 1
    else:
        print("Password must contain at least 1 number.")
      #  iValidCountTAC = 0
    #--check for special characters (if not present display message)
    if iSpecialCharTAC >= 1:
        iValidCountTAC += 1
    else:
        print("Password must contain at least 1 special character.")
     #   iValidCountTAC = 0
    #--check password length between 8 and 12 characters (if not present display message)
    if iPassLengthTAC >= 8 and iPassLengthTAC <= 12:
        iValidCountTAC += 1
    else:
        print("Password must contain between 8 and 12 characters.")
       # iValidCountTAC = 0

    # --check if initials are in password (if not present display message)


    is_present = sPassTAC.lower().find(sInitialsTAC.lower())

    if is_present > -1:
        print(f"Password must not contain any combination of your initials: ({sInitialsTAC})")
       # iValidCountTAC = 0
    else:
        iValidCountTAC += 1
        #--check if passwrd starts with pass or Pass

    pass_present = sPassTAC.lower().startswith("pass")
    if pass_present == True:
        print('Password must not start with "pass" or "Pass".')
    else:
        iValidCountTAC += 1

    if iValidCountTAC == 8:
        validpass = True
        print('Password is valid and OK to use!')
    else:
        validpass = False
    return validpass


def main():
    valid = False
    #get name and initials
    sNameTAC, lInitialsTAC = getUserName()
    #display name and welcome
    print(f"Welcome to the password validator {sNameTAC}!")

    while not valid:
        sPasswordTAC = input("Please enter your password: ")
        #get password function here
        valid = checkPassword(sPasswordTAC, lInitialsTAC)

#call main function
main()


