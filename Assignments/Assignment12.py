# 1. Write a program which accepts one character and checks whether it is vowel or constant.
# Input: a
# Output: Vowel
print("1. Program to checks given character is Vowel or not")
def check_vowel(ch):
    if(ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u' or ch == 'A' or ch == 'E' or ch == 'I' or ch == 'O' or ch == 'U'):
        print("Vowel")
    else:
        print("Not Vowel")

ch = input("Enter the character: ")
check_vowel(ch)

# 2. Write a program which accepts one number and prints its factors.
# Input: 12
# Output: 1 2 3 4 6 12
print("\n2. Program to get its factors")
def getFactors(No):
    if(No > 0):
        for i in range(1, No+1):
            if(No%i==0):
                print(i)    

No = int(input("Enter the number: "))
getFactors(No)

# 3. Write a program which accepts two numbera and prints addition, multiplication, substraction, division.
print("\n3. Program to get addtion, substraction, multiplication and division of 2 numbers")
def arthimatic_ops(No1, No2):
    print("Addition of 2 Numbers: ", No1+No2)
    print("Substraction of 2 Numbers: ", No1-No2)
    print("Multiplication of 2 Numbers: ", No1*No2)
    print("Division of 2 Numbers: ", No1/No2)

No1 = int(input("Enter first number: "))
No2 = int(input("Enter second number: "))
arthimatic_ops(No1, No2)

# 4. Write a program which accept one numbera and prints numbers till that number.
print("\n4. Program to print number till the given number")
def printNo(No):
    for i in range(1, No+1):
        print(i, " ")

No = int(input("Enter number: "))
printNo(No)

# 5. Write a program which accept one numbera and prints numbers from that number in reverse order.
print("\n5. Program to print number from that number in reverse order")
def printNoInReverserOrder(No):
    for i in range(No, 0, -1):
        print(i, " ")

No = int(input("Enter number: "))
printNoInReverserOrder(No)

