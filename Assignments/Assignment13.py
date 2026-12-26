# 1. Write a Program which accepts length and width of rectangle and prints area.
print("1. Program to get the area of rectangle")
def getAreaOfRect(len, wid):
    return len*width

length = float(input("Enter the length of rectangle: "))
width = float(input("Enter the width of rectangle: "))
AreaOfRect = getAreaOfRect(length, width)
print("Area of rectangle is: ", AreaOfRect)

# 2. Write a program which accetps radius of circle and prints area.
print("\n2. Program to get the area of circle")
def getAreaOfCircle(radius):
    return 3.14 * radius**2
radius = float(input("Enter radius of circle: "))
AreaOfCircle = getAreaOfCircle(radius)
print("Area of Circle is: ", AreaOfCircle)

# 3. Write a program which accetps one number and checks whether it is perfect number or not.
# Input: 6
# Output: Perfect Number
print("\n3. Program to check if given number is perfect number or not.")
def checkPerfectNo(No):
    tempList = []
    Sum = 0
    for i in range(1, int(No/2)+1):
        if(No%i==0):
            Sum += i

    if(Sum == No):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

No = int(input("Enter number: "))
checkPerfectNo(No)

# 4. Write a program which accepts one number and prints binary equivalent
# Input: 7
# Output: 0111
print("\n4. Program to get the binary equivalent of given number")
def getBinaryEquivalentOfNum(No):
    binaryData = []
    while(No>0):
        digit = No%2
        binaryData.append(digit)
        No = No//2
    for i in binaryData[::-1]:
        print(i, end="")
No = int(input("Enter number: "))
getBinaryEquivalentOfNum(No)

# 5. Write a program which accepts marks and displays grade.
# Condition Exmaple:
#       >= 75 -> Distinction
#       >= 60 -> First Class
#       >= 50 -> Second Class
#       >= 40 -> Fail
print("\n5. Program to display grades of student based upon their marks")
def getGrades(marks):
    if(marks>=75):
        print("Distinction")
    elif(marks>=60 and marks < 75):
        print("First Class")
    elif(marks>=50 and marks < 60):
        print("Second Class")
    elif(marks>=40 and marks < 50):
        print("Fail")
    else:
        print("No Grade")

marks = int(input("Enter marks: "))
getGrades(marks)