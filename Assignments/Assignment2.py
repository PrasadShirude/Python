# 1. Write a program to display:
#  * Value
#  * Type
#  * Memory Address
# for a variable using appropriate built-in function
print("1. Program to display value, type and memory address of a variable")
x = 11
print("Value of x is: ", x)
print("Variable is of type: ", type(x))
print("Memory Address at which variable is stored is: ", id(x))

# 2. What is the difference between:
# a = 10
# b = 10

# and

# a = [10]
# b = [10]
# Explain using id()
print("\n2. Explain difference between assigning variable and assigning array")
a = 10  
b = 10
# Here both a and b are int object which is immutable, So Same memory address will be assigned to both a and b.
print("Memory address for a=10 is: ", id(a))
print("Memory address for a=10 is: ", id(b))

a = [10]
b = [10]
# Here both a and b are list objecy which is mutable object. So different memory address will be assigned to both a and b.
print("Memory address for a=[10] is: ", id(a))
print("Memory address for b=[10] is: ", id(b))

# 4. What is the purpose of getsizeof() function?
print("\n4. Purpose of getsizeof() function")
from sys import getsizeof
x = 10
print("Size of variable x is: ", getsizeof(x))

# 5. Predict the output:
print("\n5. Predict the output of id(a) == id(b) when a=10 and b=10")
a =10
b=10
print("Output: ", id(a) == id(b))


# 6. Write a program that accepts two numbers from user and prints their:
# * Addition
# * Subtraction
# * Multiplication
# * Division
print("\n6. Program to accept two numbers from user and perform arithmetic operations")
No1 = int(input("Enter first number: "))
No2 = int(input("Enter second number: "))
Ans = 0
Ans = No1 + No2
print("Addition of two numbers is: ", Ans)
Ans = No1 - No2
print("Subtraction of two numbers is: ", Ans)
Ans = No1 * No2
print("Multiplication of two numbers is: ", Ans)
Ans = No1 / No2
print("Division of two numbers is: ", Ans)

# 8. Predict the output:
print("\n8. Predict the output:")
x = input("Enter number: ")
print("Type of variable x is: ", type(x))

# 9. Write a program to take user's name and age and display:
# Hello <name>, you will turn <age+1> next year.
print("\n9. Program to take user's name and age and display greeting message")
name = input("Enter your name: ")
age = int(input("Enter your age: "))
print("Hello ", name, ", you will turn ", age + 1, " next year.")

# 10. What will be the output:
print("\n10. What will be the output:")
print("10" + "20")
print(10+20)
