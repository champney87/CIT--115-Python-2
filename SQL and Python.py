import sqlite3

#SQL with python

# Name: Timothy Champney
# Assignment: SQL and Python
#Reflection: Share what you liked about this assignment?
# I liked getting familiar with SQL code and how it functions
# Share what you struggled with?
# I struggled with the part where I need to join and display the results for a while
#In your own words describe how decoration works & how does it help coders write better code?
# it is like inserting a function inside another function
#In your own words how does the DDL and DML Statements work and how you used them?
# DDL is forcreating or deleting tables and DML is for insertying data and manipulating it within a database
#In your own words describe how the SQL Select Joins work in your code?
# they identify the similar fields in each group and connect the according to the data in that field
#Share exactly 2 things you learned on this assignment:
#
#1. I learned how to edit data within a database from python
#
#2 I also learned some of the methods for joining and outputting data from a database to the screen

def createTables(dbConnection):


    bTableAlreadyExists = False

    try:
        dbConnection.execute("CREATE TABLE IF NOT EXISTS Employee(EmpID number, Name text)")
        #dbConnection.execute("CREATE TABLE Employee(EmpId number, name text)")
    except sqlite3.OperationalError:
        bTableAlreadyExists = True
        print("Table already exits.")
    try:
        # dbConnection.execute("CREATE TABLE IF NOT EXISTS Employee()
        dbConnection.execute("CREATE TABLE Pay(EmpID number, Year text, Earnings real)")
    except sqlite3.OperationalError:
        bTableAlreadyExists = True
        print("Table already exits.")
    try:
        # dbConnection.execute("CREATE TABLE IF NOT EXISTS Employee()
        dbConnection.execute("CREATE TABLE SocialSecurityMin(Year number, Minimum real)")
    except sqlite3.OperationalError:
        bTableAlreadyExists = True
        print("Table already exits.")



    return bTableAlreadyExists

def getDataFromFiles():
    try:
        with open(r"Employee(1).txt", 'r') as EmployeeFile:
            lstEmpData = EmployeeFile.read().split("\n")

        with open(r"Pay(1).txt", 'r') as PayFile:
            lstPayData = PayFile.read().split("\n")

        with open(r"SocialSecurityMinimum(1).txt", 'r') as SSMinimumFile:
            lstSSMinimumData = SSMinimumFile.read().split("\n")

        return lstEmpData, lstPayData, lstSSMinimumData

    except Exception as e:
        print("Error reading file:", e)
        return None, None, None


def main():
    #code for main
    dbConnection = sqlite3.connect(r"SQL_Python.db")
    dbCursor = dbConnection.cursor()
    bTableAlreadyExists = createTables(dbConnection)
    #bTableAlreadyExists = False



    iRowsLoaded = 0
    iRowsLoaded2 = 0
    iRowsLoaded3 = 0

    if bTableAlreadyExists == False:

        lstEmpData, lstPayData, lstSSMinimumData = getDataFromFiles()
        print(lstSSMinimumData)
        print(lstEmpData)
        if lstEmpData[-1] =="":
            lstEmpData.pop()
        for sRecord in lstEmpData[1:]:  # Skip the first headings
            print(sRecord)
            sRecordSplit = sRecord.split(',')
            sEmpId = sRecordSplit[0]
            sName = sRecordSplit[1]


            # Insert into employee table:
            sInsertStatement = f"INSERT INTO Employee(EmpId, Name) VALUES('{sEmpId}', '{sName}');"

            print(sInsertStatement)
            dbCursor.execute(sInsertStatement)
            iRowsLoaded += 1


        for record in lstPayData[1:]:  # Skip the first headings
            recordSplit = record.split(',')
            sEmpId = recordSplit[0]
            iYear = int(recordSplit[1])
            fEarnings = float(recordSplit[2])

            # Insert into pay table:
            sInsertStatement2 = f"INSERT INTO Pay(EmpId, Year,Earnings) VALUES('{sEmpId}', '{iYear}','{fEarnings:,.2f}');"


            print(sInsertStatement2)
            dbCursor.execute(sInsertStatement2)
            iRowsLoaded2 += 1

        for record in lstSSMinimumData[1:]:  # Skip the first headings use Slice:)
            recordSplit = record.split(',')
            iYear = int(recordSplit[0])
            fMinimum = float(recordSplit[1])

            # Insert into social security table:
            sInsertStatement3 = f"INSERT INTO SocialSecurityMin( Year,Minimum) VALUES('{iYear}', '{fMinimum:,.2f}');"


            print(sInsertStatement3)
            dbCursor.execute(sInsertStatement3)
            iRowsLoaded3 += 1

    dbConnection.commit()
    # only if data added display message
    if iRowsLoaded > 0 or iRowsLoaded2 > 0 or iRowsLoaded3 > 0:
        print(f"In Employee table: {iRowsLoaded} rows parsed/sliced and imported into table.")
        print(f"in Pay table: {iRowsLoaded2} rows parsed/sliced and imported into table.")
        print(f"in SS minimum table: {iRowsLoaded3} rows parsed/sliced and imported into table.")
        print()
        # join the pay and employee name tables and then social security and pay by year
    sSQLSelect = (
        "SELECT "
        "e.Name, "
        "p.Year, "
        "p.Earnings, "
        "s.Minimum, "
        "CASE WHEN p.Earnings >= s.Minimum THEN 'Yes' ELSE 'No' END AS Included "
        "FROM Employee e "
        "JOIN Pay p ON e.EmpID = p.EmpID "
        "JOIN SocialSecurityMin s ON p.Year = s.Year;"
    )
    dbCursor.execute(sSQLSelect)

    # sort and format data to print and display with header

    print(f"{'Employee Name':<20} {'Year':<10} {'Earnings':>12} {'Minimum':>12} {'Included':>10}")
    for row in dbCursor.fetchall():

        print(f"{row[0]:<20} {row[1]:<10} {row[2]:>12} {row[3]:>12} {row[4]:>10}")

    dbConnection.close()


main()
