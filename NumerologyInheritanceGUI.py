# This program displays a label with text.

import tkinter  # for GUI
import tkinter.messagebox # messages for GUI
import NumerologyLifePathDetails as Analyzer # numerology module with second class
import re
from datetime import datetime # for checking date validity
import pickle # for saving compressed files for user gistory
from tkinter import ttk # for tkinter widget combobox to add history selection

# Name: Timothy Champney
# Assignment: Numerology Inheritance
# Reflection: Share what you liked about this assignment?
# I really enjoyed this one. It was a challenge, but I wanted to try to get a functioning GUI version. As
# far as inheritance, I think it is going to make me a much more efficient programmer.
# -----Share what you struggled with?-----
# I had some trouble getting used to how the inherited class works, but once I got it, I liked it a lot.
# -----In your own words describe how decoration works & how does it help coders write better code?
# I think decorators is an ideal way of enhancing code efficiently.
# A decorator basically takes a function and then adds code like wrapping it inside of more code.
# -----Share exactly 2 things you learned on this assignment:
#
#1. I learned how to put together a GUI app with python actually, which was worth the time.
#
#2.I also learned how to assemble classes and to use inheritance. I think it will sufficiently improve my coding ability.




class NumerologyGUI:

    def __init__(self):
        #
        # create window
        self.main_window = tkinter.Tk()

        # title
        self.main_window.title("'Numerology with Inheritance")

        # set size and min zize
        self.main_window.geometry("600x400")
        self.main_window.minsize(600, 400)
        self.main_window.maxsize(600, 400)
        #setup frames
        self.top_frame = tkinter.Frame()
        self.mid_frame = tkinter.Frame()
        self.midbtn_frame = tkinter.Frame()
        self.bottom_frame = tkinter.Frame()
        self.bottom1_frame = tkinter.Frame()
        self.bottom2_frame = tkinter.Frame()
        self.bottom3_frame = tkinter.Frame()
        self.bottom4_frame = tkinter.Frame()
        self.bottom5_frame = tkinter.Frame()
        self.bottom6_frame = tkinter.Frame()
        self.bottom7_frame = tkinter.Frame()
        self.bottom8_frame = tkinter.Frame()
        self.bottom9_frame = tkinter.Frame()
        self.bottom10_frame = tkinter.Frame()

    # top frame
        self.label = tkinter.Label(self.main_window,
                                   text='Numerology Analyzer- Enter the data in the fields below and press calculate or press enter!',
                                   wraplength=400,
                                   width=60,)
        self.lblName = tkinter.Label(self.top_frame,
                                       text="Enter client first and last name:",
                                       relief='flat',
                                       width=25,
                                       anchor='w')
        self.entClientName = tkinter.Entry(self.top_frame,
                                       width=25,
                                       justify='left')
        self.lblDateEntry = tkinter.Label(self.mid_frame,
                                     text="Enter Enter client birth date(MM/DD/YYYY):",
                                     relief='flat',
                                     width=34,
                                     anchor='w')
        self.entDOB = tkinter.Entry(self.mid_frame,
                                           width=15,
                                           justify='left')
        #mid button frame
        self.btnCalculate = tkinter.Button(self.midbtn_frame,
                                       text='Calculate',
                                       command=self.Analyze,
                                       width=20)
        #result labels frame
        self.label2 = tkinter.Label(self.bottom_frame,
                                   text='Numerology Analyzer')
        #first result
        self.lblClientName = tkinter.Label(self.bottom1_frame,
                                          text="Client name:",
                                          relief='groove',
                                          width=20,
                                          anchor='w')
        self.lblClientNameb = tkinter.Label(self.bottom1_frame,
                                           text="..........",
                                           relief='groove',
                                           width=25,
                                           anchor='w')
        #second result
        self.lblClientDOB = tkinter.Label(self.bottom2_frame,
                                           text="Client DOB:",
                                           relief='groove',
                                           width=20,
                                           anchor='w')
        self.lblClientDOBb = tkinter.Label(self.bottom2_frame,
                                          text="..........",
                                          relief='groove',
                                          width=25,
                                          anchor='w')
        #third result
        self.lblLifePath = tkinter.Label(self.bottom3_frame,
                                          text="Life Path number:",
                                          relief='groove',
                                          width=20,
                                          anchor='w')
        self.lblLifePathb = tkinter.Label(self.bottom3_frame,
                                         text="..........",
                                         relief='groove',
                                         width=25,
                                         anchor='w')
        #fourth result
        self.lblBirthday = tkinter.Label(self.bottom4_frame,
                                         text="Birthday number:",
                                         relief='groove',
                                         width=20,
                                         anchor='w')
        self.lblBirthdayb = tkinter.Label(self.bottom4_frame,
                                         text="..........",
                                         relief='groove',
                                         width=25,
                                         anchor='w')
        #fifth result
        self.lblPersonality = tkinter.Label(self.bottom5_frame,
                                         text="Personality number:",
                                         relief='groove',
                                         width=20,
                                         anchor='w')
        self.lblPersonalityb = tkinter.Label(self.bottom5_frame,
                                            text="..........",
                                            relief='groove',
                                            width=25,
                                            anchor='w')
        #sixth rsult
        self.lblAttitude = tkinter.Label(self.bottom6_frame,
                                         text="Attitude number:",
                                         relief='groove',
                                         width=20,
                                         anchor='w')
        self.lblAttitudeb = tkinter.Label(self.bottom6_frame,
                                         text="..........",
                                         relief='groove',
                                         width=25,
                                         anchor='w')
        #seventh result
        self.lblPowerName = tkinter.Label(self.bottom7_frame,
                                         text="Power Name number:",
                                         relief='groove',
                                         width=20,
                                         anchor='w')
        self.lblPowerNameb = tkinter.Label(self.bottom7_frame,
                                          text="..........",
                                          relief='groove',
                                          width=25,
                                          anchor='w')
        #eighth result
        self.lblSoul = tkinter.Label(self.bottom8_frame,
                                         text="Soul number:",
                                         relief='groove',
                                         width=20,
                                         anchor='w')
        self.lblSoulb = tkinter.Label(self.bottom8_frame,
                                     text="..........",
                                     relief='groove',
                                     width=25,
                                     anchor='w')
        #life path description label
        self.lblLifePathDesc = tkinter.Label(self.bottom9_frame,
                                      text="Enter data into fields and calculate to get numerology results and description",
                                      relief='flat',
                                      wraplength=450,
                                      width=65,
                                      anchor='w')
        #combobox label for loading history
        self.lbloadhist = tkinter.Label(self.bottom10_frame,
                                             text="Load From History:",
                                             relief='flat',
                                             wraplength=400,
                                             width=20,
                                             anchor='w')


        # load data into dictionary from saved file if exists

        self.data_dict = loadHistory()

        # Create the Combobox and populate it with dictionary keys
        self.comboHist = ttk.Combobox(self.bottom10_frame, values=list(self.data_dict.keys()))
        self.comboHist.config(state='readonly')


        # Bind the selection event to the callback function
        self.comboHist.bind("<<ComboboxSelected>>", self.on_select)

        # code to bind the enter key to invoke the calculate button
        self.main_window.bind('<Return>', lambda event: self.btnCalculate.invoke())
        # Call the label and textbox pack method.
        self.lblName.pack(side='left')
        self.entClientName.pack(side='left')
        self.lblDateEntry.pack(side='left')
        self.entDOB.pack(side='left')
        self.label.pack()
        # button pack
        self.btnCalculate.pack(side='right')
        #result pack
        self.lblClientName.pack(side='left')
        self.lblClientNameb.pack(side='left')
        self.lblClientDOB.pack(side='left')
        self.lblClientDOBb.pack(side='left')
        self.lblLifePath.pack(side='left')
        self.lblLifePathb.pack(side='left')
        self.lblBirthday.pack(side='left')
        self.lblBirthdayb.pack(side='left')
        self.lblPersonality.pack(side='left')
        self.lblPersonalityb.pack(side='left')
        self.lblAttitude.pack(side='left')
        self.lblAttitudeb.pack(side='left')
        self.lblPowerName.pack(side='left')
        self.lblPowerNameb.pack(side='left')
        self.lblSoul.pack(side='left')
        self.lblSoulb.pack(side='left')
        self.lblLifePathDesc.pack(side='left')

        #combo pack
        self.lbloadhist.pack(side='left')
        self.comboHist.pack(side='left')

        #frame packout
        self.top_frame.pack(pady=10, padx=10)
        self.mid_frame.pack(pady=10, padx=10)
        self.midbtn_frame.pack(pady=10, padx=10)
        self.bottom_frame.pack(pady=0, padx=5)
        self.bottom1_frame.pack(pady=0, padx=5)
        self.bottom2_frame.pack(pady=0, padx=5)
        self.bottom3_frame.pack(pady=0, padx=5)
        self.bottom4_frame.pack(pady=0, padx=5)
        self.bottom5_frame.pack(pady=0, padx=5)
        self.bottom6_frame.pack(pady=0, padx=5)
        self.bottom7_frame.pack(pady=0, padx=5)
        self.bottom8_frame.pack(pady=0, padx=5)
        self.bottom9_frame.pack(pady=0, padx=5)
        self.bottom10_frame.pack(pady=0, padx=5)
        # Enter the tkinter main loop.
        tkinter.mainloop()

    #combobox function
    def on_select(self, event=None):

        try:

            #
            # Get the selected key from the combobox
            selected_key = self.comboHist.get()
            # Retrieve the value from the dictionary
            value = self.data_dict[selected_key]
            self.entClientName.delete(0, tkinter.END)
            self.entDOB.delete(0, tkinter.END)
            self.entClientName.insert(0, selected_key)
            self.entDOB.insert(0,value)
            self.Analyze()
            # debug print(self.data_dict)
        except ValueError:
            #message:
            tkinter.messagebox.showinfo("Numerology Error:",'There has been an error loading history:')

    def Analyze(self):
        validEntry = False
        validBirth = False
        invalidChar = 0
        # set sName as empty so variable is defined
        AddAnother = True
        sNameCap = ''

        # get input
        try:
            sNameTAC = str(self.entClientName.get())
        except ValueError:
            tkinter.messagebox.showinfo("Numerology Error:",
                                        "Please enter your client first and last name.")
            return
        try:
            sDate = str(self.entDOB.get())
        except ValueError:
            tkinter.messagebox.showinfo("Numerology Error:",
                                        "Please enter a valid Date.")
            return

        # 2. check name validity
        sNameTACsplit = sNameTAC.split(" ")
        # print(f'debug {len(sNameTACsplit)}')

        for i in range(len(sNameTACsplit)):
            # capitalize name for display
            sNameCap += sNameTACsplit[i].capitalize() + " "
            for letter in sNameTACsplit[i]:
                if letter.isalpha():
                    pass
                else:
                    invalidChar += 1

            if invalidChar > 0:

               #error  print('Invalid character(s) .(must be letters a-z only separated by a space)')
               tkinter.messagebox.showinfo("Numerology Name Error:",
                                           "Invalid character(s) .(must be letters a-z only separated by a space)")
               validEntry = False
            elif invalidChar == 0:

                validEntry = True
        if validEntry == True:
            #check date validity and process
            if sNameTAC.upper() == "":
                tkinter.messagebox.showinfo("Numerology Name Error:",
                                            "You must enter your client's first and last name.\n(no special characters allowed)")
                pass
            else:
                nBirthdate = sDate
                print(nBirthdate)
                validformat = isValidDateFormat(nBirthdate)
                if validformat:
                    validDate = isValidDate(nBirthdate)

                    if validDate:

                        validBirth = True
                        # call function to return data and store in variables
                        powerNameNum, birthdayNum, LifePathNum, AttitudeNum, SoulNum, newDOBTAC, PersonalityNumTAC, strLifePathDescr = getNewNumbers(sNameTAC, nBirthdate)
                        # display the results on the user form with labels
                        self.lblClientNameb.config(text=sNameCap)
                        self.lblClientDOBb.config(text=nBirthdate)
                        self.lblLifePathb.config(text=LifePathNum)
                        self.lblBirthdayb.config(text=birthdayNum)
                        self.lblPersonalityb.config(text=PersonalityNumTAC)
                        self.lblAttitudeb.config(text=AttitudeNum)
                        self.lblPowerNameb.config(text=powerNameNum)
                        self.lblSoulb.config(text=SoulNum)
                        # display life path number and description
                        self.lblLifePathDesc.config(text="Life Path Description: " + str(LifePathNum) +': ' + str(strLifePathDescr))
                        # add an entry into the history file dictionary
                        addToHistory(self,sNameCap.strip(),nBirthdate,self.data_dict)
                        # re populate the dropdown with new entry
                        self.comboHist.config(values=list(self.data_dict.keys()))


                    else:
                        tkinter.messagebox.showinfo("Numerology Date Error:","Must Enter a valid date")

                else:
                    tkinter.messagebox.showinfo("Numerology Date Error:", "Must Enter a valid date format (MM/DD/YYYY)")

                    # 3. next  step fill out data



def isValidDateFormat(DateToTest: str) -> bool:

    # check if correct format

    return bool(re.match(r'^\d{2}[-/]\d{2}[-/]\d{4}$', DateToTest))

def isValidDate(sDateToTest: str) -> 'class datetime.datetime':


    # Checks to make sure it IS a VALID date:

    sDateToTest = sDateToTest.replace("/", "").replace("-", "")
    try:
        # Make sure it is a valid date:
        datTest = datetime.strptime(sDateToTest, '%m%d%Y')
        # debugging ----print(datTest, type(datTest))
        return True
    except:
        return False

def getNewNumbers(name, birthdate):
    # create new instance of inheritance class
    newResults = Analyzer.Details(name, birthdate)


    # call for data from  second class and assign returned data to variables

    PowerNum, BirthdayNum, LifePathNum, AttitudeNum, SoulNum, DOB, PersonalityNum = newResults.show_Parent_Results()
    LifePathDescr = newResults.getLifePathDescription

    # supply the data to where function was called
    return PowerNum, BirthdayNum, LifePathNum, AttitudeNum, SoulNum, DOB, PersonalityNum, LifePathDescr

def loadHistory():
    #error handling
    #preparing to create history file for loading past entries
    eof = False
    # create empty dictionary
    dictNumerologyLog = {}
    try:
        # try to open and read pickled history file
        with open('tcNumerology.db', "rb") as tcNumLogFile:
            #

            while not eof:
                try:
                    #load history file and return file exists and dict to where function was called
                    dictNumerologyLog = pickle.load(tcNumLogFile)

                    return dictNumerologyLog

                except EOFError:
                    # if error close
                    eof = True


    except FileNotFoundError:

        #no history file return file not found and the empty dict
        return dictNumerologyLog

def addToHistory(gui_instance, name, DateOB, history):

        # if loaded history file exists with entries append to the end of that history

    if len(history) > 0:
        tcHistory = history
    else:
        # if history empty creat empty dictionary to create new
        tcHistory = {}

    try:

            # enter unigue entries into dictionary
        if name not in tcHistory:
            tcHistory[name] = DateOB

            #output_file = open('tcNumerology.db', 'wb')
            with open('tcNumerology.db', 'wb') as output_file:
                pickle.dump(tcHistory, output_file)

        else:
            if name == gui_instance.comboHist.get():
                pass
            else:
                tkinter.messagebox.showinfo("Numerology Date Error:","Name already in history. \n Please choose a unique name.")



    except EOFError:
        tkinter.messagebox("Numerology Error:",'Error writing history file')



    # Create an instance of the MyGUI class.
my_gui = NumerologyGUI()

