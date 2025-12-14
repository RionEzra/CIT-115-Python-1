#ask user for name of person we are calculating grades for
strName = input("Name of person that we are calculating the grades for: ")

#ask user for 4 whole number test scores
try:
    intTest1 = int(input("Test 1: "))
    intTest2 = int(input("Test 2: "))
    intTest3 = int(input("Test 3: "))
    intTest4 = int(input("Test 4: "))
except ValueError:
    print("Error: Test scores must be whole numbers.")
    raise SystemExit

#check that each test score is not less than zero
if intTest1 < 0 or intTest2 < 0 or intTest3 < 0 or intTest4 < 0:
    print("Test scores must be greater than 0.")
    raise SystemExit

#ask if user wants to Drop Lowest Grade 
strDropLowest = input("Do you wish to Drop the Lowest Grade Y or N? ").upper()

#validate Drop Lowest input
if strDropLowest != "Y" and strDropLowest != "N":
    print("Enter Y or N to Drop the Lowest Grade.")
    raise SystemExit

#compute average based on Drop Lowest
if strDropLowest == "Y":
    
    if intTest1 <= intTest2 and intTest1 <= intTest3 and intTest1 <= intTest4:
        fltAverage = float((intTest2 + intTest3 + intTest4) / 3)
    elif intTest2 <= intTest1 and intTest2 <= intTest3 and intTest2 <= intTest4:
        fltAverage = float((intTest1 + intTest3 + intTest4) / 3)
    elif intTest3 <= intTest1 and intTest3 <= intTest2 and intTest3 <= intTest4:
        fltAverage = float((intTest1 + intTest2 + intTest4) / 3)
    else:
        fltAverage = float((intTest1 + intTest2 + intTest3) / 3)
else:
    
    fltAverage = float((intTest1 + intTest2 + intTest3 + intTest4) / 4)

#determine letter grade
if fltAverage >= 97.0:
    strGrade = "A+"
elif fltAverage >= 94.0:
    strGrade = "A"
elif fltAverage >= 90.0:
    strGrade = "A-"
elif fltAverage >= 87.0:
    strGrade = "B+"
elif fltAverage >= 84.0:
    strGrade = "B"
elif fltAverage >= 80.0:
    strGrade = "B-"
elif fltAverage >= 77.0:
    strGrade = "C+"
elif fltAverage >= 74.0:
    strGrade = "C"
elif fltAverage >= 70.0:
    strGrade = "C-"
elif fltAverage >= 67.0:
    strGrade = "D+"
elif fltAverage >= 64.0:
    strGrade = "D"
elif fltAverage >= 60.0:
    strGrade = "D-"
else:
    strGrade = "F"

#output results formatted to one decimal

print(f"{strName} Test average is: {fltAverage:.1f}")
print(f"Letter Grade for test is: {strGrade}")
