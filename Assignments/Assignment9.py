# 1. Write a program which contains one function named as Display() that prints "Jay Ganesh"
print("\n1. Program to demonstrate function defination and calling the function")
def Display():
    print("Jay Ganesh")

Display()

# 2. Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.
print("\n2. Program to check the greater number between two numbers accepted from user")
def ChkGreater(no1, no2):
    return no1 if no1 > no2 else no2

No1 = int(input("Enter First Number: "))
No2 = int(input("Enter Second Number: "))
greaterNo = ChkGreater(No1, No2)
print("Greater Number between ", No1, "and ", No2, " is ", greaterNo)

# 3. Write a program which accepts one number and prints square of that number
print("\n3. Program to get square of number")
def square(No):
    return No*No

No = int(input("Enter Number: "))
SquaredOfNum = square(No)
print("Square of ", No, " is: ", SquaredOfNum)

# 4. Write a program which accepts one number and prints cube of that number
print("\n4. Program to get cube of number")
def cube(No):
    return No**3

No = int(input("Enter Number: "))
CubeOfNum = cube(No)
print("Cube of ", No, " is: ", CubeOfNum)

#5. Write a program which accepts one number and checks whether it is divisible by 3 and 5
print("\n5. Program to check if the given number is divisible by 3 and 5")
def chkDivisibility(No):
    return ((No%3==0) and (No%5==0))
        
No = int(input("Enter Number: "))
isDivisible = chkDivisibility(No)
if(isDivisible):
    print("Given number: ", No, " is Divisible by 3 and 5")
else:
    print("Given number: ", No, " is not divisible by 3 and 5")