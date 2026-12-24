#1. Write a program which accepts one number and prints multiplication table of that number.
# Input: 4
# Output: 4 8 12 16 20 24 28 32 36 40
print("\n1. Program to get multiplication table of given number")
def getMultiplicationOfNumber(No):
    for i in range(1,11):
        print(No*i, " ")

No = int(input("Enter the number: "))
getMultiplicationOfNumber(No)

#2. Write a program which accepts one number and prints sum of first N natual numbers.
# Input: 5
# Output: 15
print("\n2. Program to get sum of N natural numbers of the given number")
def sumOfNos(No):
    Sum = 0
    for i in range(1, No+1):
        Sum += i

    return Sum

No = int(input("Enter the number: "))
Result = sumOfNos(No)
print("Sum of natural numbers for given number is: ", Result)

#3. Write a program which accepts one number and prints factorial of that number.
# Input: 5
# Output: 120
print("\n3. Program to print factorial of given number")
def fact(No):
    Result = 1
    for i in range(1, No+1):
        Result *= i
    return Result

No = int(input("Enter the number: "))
Result = fact(No)
print("Factorial of given number is: ", Result)

# 4. Write a program which accepts one number and prints all even number till that number
# Input: 10
# Output: 2 4 6 8 10
print("\n4. Program to print all even numbers till that number")
def printEvenNo(No):
    for i in range(1, No+1):
        if(i%2==0):
            print(i)
No = int(input("Enter the number: "))
printEvenNo(No)

# 5. Write a program which accepts one number and prints all odd number till that number
# Input: 10
# Output: 1 3 5 7 9
print("\n4. Program to print all odd numbers till that number")
def printOddNo(No):
    for i in range(1, No+1):
        if(i%2!=0):
            print(i)
No = int(input("Enter the number: "))
printOddNo(No)