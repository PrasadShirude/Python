#1. Write a program which accepts one number and checks wether it is prime or not.
# Input: 11
# Output: 11 is a prime number
print("\n1. Program to check wether given number is prime or not")
def prime(No):
    if No > 1:
        for i in range (2, int(No/2)+1):
            if(No % i == 0):
                print(No, "is not a prime number")
                break
            else:
                print(No, "is a prime number")
                break
No = int(input("Enter the number: "))
prime(No)

#2. WRtite a program which accepts one number and prints number of digits in that number.
# Input: 1234
#Output: 4
print("\n2. Program to get the no.of digits in the given number")
def count_digits(No):
    count = 0
    if(No<0):
        No = -No
    while(No>0):
        No = No//10
        count += 1
    return count
No = int(input("Enter the number: "))
Result = count_digits(No)
print("Number of digits in given number is: ", Result)

# 3. Write a program which accetps number and prints the sum of digits.
# Input:  123
# Output: 6
print("\n3. Program to get the sum of digits in given number")
def sum_digits(No):
    Sum = 0
    if(No<0):
        No = -No
    while(No>0): # 12 
        Sum = Sum + No%10
        No = No//10     
    return Sum
No = int(input("Enter the number: "))
Result = sum_digits(No)
print("Sum of digits in given number is: ", Result)

# 4. Write a program which accepts one number and prints reverse of that number.
# Input: 123
# Output: 321
print("\n4. Program to generate reverse of the given number")
def reversed_number(No):
    reversedNo = 0
    if(No<0):
        No = -No
    while(No>0):
        digit = No%10
        reversedNo = reversedNo*10 + digit
        No = No//10

    return reversedNo
No = int(input("Enter the number: "))
Result = reversed_number(No)
print("Revered number of the given number is", Result)

# 5. Write a program which accepts one number and checks whether it is palindrome or not.
# Input: 121   
# Output: Palindrome
print("\n5. Program to check whether given number is palindrome or not")
def reversed_number(No):
    reversedNo = 0
    if(No<0):
        No = -No
    while(No>0):
        digit = No%10
        reversedNo = reversedNo*10 + digit
        No = No//10

    return reversedNo
No = int(input("Enter the number: "))
Result = reversed_number(No)
if(No == Result):
    print("Palindrome")
else:
    print("Not Palindrome")
        