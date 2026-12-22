checkEven = lambda No : No%2==0

No = int(input("Enter the number: "))
Ans = checkEven(No)
if(Ans):
    print("Number is Even")
else:
    print("Number is Odd")
