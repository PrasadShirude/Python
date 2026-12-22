# 1. Write a function to accept two numbers and return their multiplication.
def multiplyFunc(num1, num2):
    return num1 * num2;

Value1 = int(input("Enter first number: "))
Value2 = int(input("Enter second number: "))
result = multiplyFunc(Value1, Value2)
print("The multiplication of", Value1, "and", Value2, "is:", result)


##########################################################################
# Q2. What is the difference between:
# 		function with parameters
# 		function without parameters
# 	Give one example of each.
# A2. Function with parameters: Function which accept something and optionally returns some values
# Eg:
# Function which accepts parameter and return nothing
def printValue(value):
    print("\nThis is an example to demontrate the function which accepts parameter but returns nothing")
    print("Parameters provided to this function is ", value)

# Function which accepts parameter and returns value
def returnSomeValue(value):
    print("\nThis is an example to demonstrate the function which accepts parameter and returns some value")
    return value + 1
		
# Function which accepts no parameter
def funcWithNoParam():
    print("\nThis is an example to demonstrate the function which accepts no parameters")

value = 11
printValue(value)
print(returnSomeValue(value))
funcWithNoParam()

##########################################################################
# Q6. Write a program to display:
        # Data Type
        # Memory Address
        # Size in bytes
    # of a variable entered by user.
from sys import getsizeof

var = input("\nEnter a variable: ")
print("Data Type of variable is:", type(var))
print("Memory Address of variable is:", id(var))
print("Size in bytes of variable is: ", getsizeof(var))


##########################################################################
#Q7. Predict the output:
a = 5;
print(type(a))
a = 5.5
print(type(a))
a = "Python"
print(type(a))
#Explain what python feature does this demonstrate?
# This demonstrates the dynamic typing feature of Python. In Python, the type of a variable can change at runtime, allowing variables to hold values of different types without explicit type declarations.
##########################################################################
# Q3. Predict the output:
def fun():
    x = 10
    print(x)

fun()
print(x)