
# Author: Tim Champney
# Assignment: Lists and Real Estate Analyzer or Real Estate and files
# Python 2 2026

# Reflection
# 1) Share what  like about this project.
# answer- I liked that it challenged me to configure loops and functions to mass process data
# 2) Share what you struggled with
# Answer- I had a bit of trouble with sorting the dictionary and at
# first I struggled with entering the data into dictionaries to use sorted by each required method.
#3) how many dictionaries did I use for this assignment.
# answer- I used 2 dictionaries.
#4) Share 2 things I learned from this assignment.
# Answer- 1- I learned how to import csv and use csv reader
#         2- I Learned how to take in bulk data and mass process csv files with python.


import csv

#fubction for getting datas
def getDataInput():
    lstData = []

    with open('RealEstateData.csv', mode='r') as file:
        csv_reader = csv.reader(file)
        next(csv_reader)  # skip the first line
        for row in csv_reader:
            lstData.append(row)
    return lstData

def sortData(data, sortBy):
    # create empty lists and dictionaries to
    tmpList = []
    lstCondo = []
    lstResidential = []
    lstMultiFamily = []
    lstUnkown = []
    dictZipTAC = {}
    dictCityTAC = {}

    # assign the meta data index for the files by data type
    if sortBy == 'Type':
        metaIndex = 7
    elif sortBy == 'Price':
        metaIndex = 8
    elif sortBy == 'Zip':
        metaIndex = 2
    elif sortBy == 'City':
        metaIndex = 1

        # list property types to sort in loop
    sTypeTAC = ['Condo', 'Residential','Multi-Family','Unkown',] #<---mispelling in data file I adapted to it and noted it


    # Sort by City, populate and return dictionary
    try:

        if sortBy == 'City':
            for row in data:
                if row[metaIndex] not in dictCityTAC:
                    dictCityTAC[row[metaIndex]] = [row]
                else:
                    dictCityTAC[row[metaIndex]].append(row)

            return dictCityTAC


        #sort by zip and return dictionary

        if sortBy == 'Zip':
            for row in data:
                if row[metaIndex] not in dictZipTAC:
                    dictZipTAC[row[metaIndex]] = [row]
                else:
                    dictZipTAC[row[metaIndex]].append(row)
            return dictZipTAC

        #sort by type and create populate each with data
        if sortBy == 'Type':
            for row in data:
                if row[metaIndex] == sTypeTAC[0]:
                    lstCondo.append(row)
                    lstCondo.sort(key = lambda row: row[8])
                elif row[metaIndex] == sTypeTAC[1]:
                    lstResidential.append(row)
                    lstResidential.sort(key = lambda row: row[8])
                elif row[metaIndex] == sTypeTAC[2]:
                    lstMultiFamily.append(row)
                    lstMultiFamily.sort(key = lambda row: row[8])
                elif row[metaIndex] == sTypeTAC[3]:
                    lstUnkown.append(row)
                    lstUnkown.sort(key=lambda row: row[8])

            return  lstCondo, lstResidential, lstMultiFamily, lstUnkown



        # sort all by price from largest to smallest and return list

        elif sortBy == 'Price':
            for row in data:
                tmpList.append(row)
                tmpList.sort(key=lambda x: x[metaIndex])

            return tmpList


    except:
        print('Error')
'''
def getListData():
    sCityTAC = []
    iZipTAC = []
    sTypeTAC = []
    fPriceTAC = []

    #fMedianTAC = getMedian(lstData)
    # sort data into
    for row in lstData:
        
        fPriceTAC.append(row[8])
        sCityTAC.append(row[1])
        sTypeTAC.append(row[7])
        iZipTAC.append(row[2])


        # fMedianTAC = getMedian(lstData)
        # sort data into

'''

def getSummary(lstData):

    fPriceTAC = []

    #fMedianTAC = getMedian(lstData)
    # sort data into
    for row in lstData:
        fPriceTAC.append(row[8])

        # convert data to float





    # get total number
    iTotal = len(fPriceTAC)

   # for debugging print(f'temp list {templist}')
    fMaxTAC = max(fPriceTAC)
    # print(f'fMaxTAC {fMaxTAC:,.2f}')
    fMinTAC = min(fPriceTAC)
    #print(f'fMinTAC {fMinTAC}')
    fSumTAC = sum(fPriceTAC)
    # debug print(f'fSumTAC {fSumTAC:,.2f}')
    fAvgTAC = fSumTAC / iTotal
   # fMedianTAC = getMedian(lstData)
    return fMinTAC, fMaxTAC, fSumTAC, fAvgTAC

def getTotals(dictionary):
    dictZipTAC = {}
    try:
        zipTotals = 0
        for item in dictionary:
            zipTotals = 0
            tmpList = dictionary[item]
            for row in tmpList:
                row[8] = float(row[8])
                zipTotals += row[8]
            #for debug print(f'{item} totals are ${zipTotals:,.2f}')

            dictZipTAC[item] = zipTotals


        return dictZipTAC
    except:
        print('error')


def getMedian(lstData):
    lstPriceTAC = []

    #fMedianTAC = getMedian(lstData)
    # sort data into
    for row in lstData:
        lstPriceTAC.append(row[8])
    for num in lstPriceTAC:
        num = float(num)
    lstPriceTAC.sort()


        # convert data to float
    iTotal = len(lstPriceTAC)
    # check if even or odd then calculate and return median
    iTmpVar = int(iTotal / 2)

    isEven = iTotal % 2
   # check for remainder
    if isEven == 0:
    # if even
        fMedianTAC = (lstPriceTAC[iTmpVar] + lstPriceTAC[iTmpVar - 1]) / 2

    else:
        # if odd
        fMedianTAC = lstPriceTAC[iTmpVar]
    return fMedianTAC

def Main():
    #call get data and stor as variable
    lstDataTAC = getDataInput()
    print(len(lstDataTAC))
    #call functions to return data to variables
    sortedPrice = sortData(lstDataTAC, 'Price')
    lstCondoTAC, lstResidentialTAC, lstMulti, lstUnknown = sortData(lstDataTAC, 'Type')
    dictZipTAC = sortData(lstDataTAC, 'Zip')
    dictCityTAC = sortData(lstDataTAC, 'City')

    for row in sortedPrice:
        row[8] = float(row[8])

    print('---------------------------')
    # print all properties sorted by price from smallest to largest
  #  for row in lstCondoTAC:
#
   #     row[8] = float(row[8])
   #     print(f'City: {row[1]:<16} Type: {row[7]:<11} Price: {row[8]:>20,.2f}')

    print(' Total Summary:')
    print('---------------------------')
    print(' Summary by Price:')
    fMinimumTAC, fMaximumTAC, fSumTAC, fAvgTAC = getSummary(lstDataTAC)
    fMedianTAC = getMedian(lstDataTAC)

    print(f'Minimum: {fMinimumTAC:>20,.2f}')
    print(f'Maximum: {fMaximumTAC:>20,.2f}')
    print(f'Sum:     {fSumTAC:>20,.2f}')
    print(f'Average: {fAvgTAC:>20,.2f}')
    print(f'Median:  {fMedianTAC:>20,.2f}')
    print('---------------------------')
# summary by property type call and return variables to display and print with formatting
    print('  Summary by property type:')
    fMinConTAC, fMaxConTAC, fConSumTAC, fConAvgTAC = getSummary(lstCondoTAC)
    print(f'Condo        {fConSumTAC:>16,.2f}')
    fMinResTAC, fMaxResTAC, fResSumTAC, fResAvgTAC = getSummary(lstResidentialTAC)
    print(f'Residential  {fResSumTAC:>16,.2f}')
    fMinMultiTAC, fMaxMulTAC, fMulSumTAC, fMulAvgTAC = getSummary(lstMulti)
    print(f'Multi-Family {fMulSumTAC:>16,.2f}')
    fMinUnktiTAC, fMaxUnkTAC, fUnkSumTAC, fUnkAvgTAC = getSummary(lstUnknown)
    print(f'Unknown      {fUnkSumTAC:>16,.2f}')
    print('---------------------------')
    # summary by zip
    print(' Summary by Zip:')

    # call function to create and return dictionary with zip totals and save as variable
    dictZipPrice = getTotals(dictZipTAC)
    # sort dictionary by value inside key ascending and store as variable
    sortedZip = sorted(dictZipPrice.items(), key = lambda item: item[1])
    for key, value in sortedZip:
        print(f'{key:<16}  {value:>16,.2f}')
    print('---------------------------')
    print(' Summary by City:')

    # call function to create and return dictionary with zip totals and save as variable
    dictCityPrice = getTotals(dictCityTAC)
    # sort dictionary by value inside key ascending and store as variable
    sortedCity = sorted(dictCityPrice.items(), key=lambda item: item[1])
    for key, value in sortedCity:
        print(f'{key:<16}  {value:>16,.2f}')
    # (meta data for code reference)street(0),city(1),zip(2),state(3),beds(4),baths(5),sqft(6),type(7),price(8),latitude(9),longitude(10)



# call main function
Main()
