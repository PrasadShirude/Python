#1. Write a lambda function which accepts number and returns square of that number.and
print("1. Program to get the square of given number using lambda function")
square = lambda No : No*No

No =  int(input("Enter number: "))
Result = square(No)
print("Square of given number: ", Result)

#2. Write a function which a accepts one number and returns cube of that number
print("\n2. Program to get cube of given number using lambda function")
cube = lambda No : No**3

No =  int(input("Enter number: "))
Result = cube(No)
print("Cube of given number: ", Result)

#3. Write a function which a accepts two numbers and returns maximum number
print("\n2. Program to get maximum of given 2 numbers")
maxNum = lambda No1,No2: No1 > No2

No1 =  int(input("Enter first number: "))
No2 =  int(input("Enter second number: "))
if maxNum(No1,No2):
    print("Maximum number is: ", No1)
else:
    print("Maximum number is: ", No2)

# 4. Write a function which accepts twow numbers and returns minimum number
print("\n4. Program to get minimum of given 2 numbers")
minNum = lambda No1,No2: No1 < No2
No1 =  int(input("Enter first number: "))
No2 =  int(input("Enter second number: "))
if minNum(No1,No2):
    print("Minimum number is: ", No1)  
else:
    print("Minimum number is: ", No2)

# 5. Write a function which accepts one number and returns True if number is even otherwise returns False
print("\n5. Program to check whether given number is even or odd")
checkEven = lambda No : No % 2 == 0
No =  int(input("Enter number: "))
if checkEven(No):
    print("Given number is even")
else:
    print("Given number is odd")

# 6. Write a function which accepts one number and returns True if number is odd otherwise returns False
checkOdd = lambda No : No % 2 != 0
print("\n6. Program to check whether given number is even or odd")
No =  int(input("Enter number: "))
if checkOdd(No):
    print("Given number is odd")
else:
    print("Given number is even")

# 7. Write a function which accetps one number and returns True if number is divisible by 5.
print("\n7. Program to check whether given number is divisible by 5")
checkDivisibleBy5 = lambda No : No % 5 == 0
No =  int(input("Enter number: "))
if checkDivisibleBy5(No):
    print("Given number is divisible by 5")
else:
    print("Given number is not divisible by 5")

# 8. Write a function which accepts two numbers and returns addition of those two numbers
print("\n8. Program to get addition of given 2 numbers")
sum = lambda No1,No2: No1 + No2
No1 =  int(input("Enter first number: "))
No2 =  int(input("Enter second number: "))
Result = sum(No1,No2)
print("Addition of given 2 numbers is: ", Result)

# 9. Write a function which accepts two numbers and returns multiplication of those two numbers
print("\n9. Program to get multiplication of given 2 numbers")
multiplication = lambda No1,No2: No1 * No2
No1 =  int(input("Enter first number: "))
No2 =  int(input("Enter second number: "))
Result = multiplication(No1,No2)
print("Multiplication of given 2 numbers is: ", Result)

# 10. Write a function which accepts three numbers and returns largest number.
print("\n10. Program to get largest of given 3 numbers")
largest = lambda No1,No2,No3: No1 if (No1 > No2 and No1 > No3) else (No2 if No2 > No3 else No3)
No1 =  int(input("Enter first number: "))
No2 =  int(input("Enter second number: "))
No3 =  int(input("Enter third number: "))
Result = largest(No1,No2,No3)
print("Largest of given 3 numbers is: ", Result)