def checkEven(No):
    if(No%2 == 0):
        return True
    else:
        return False

No = int(input("Enter the number: "))
Ans = checkEven(No)
if(Ans):
    print("Number is even")
else:
    print("Number is odd")