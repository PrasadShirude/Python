def Add(A, B):
    Result = 0
    Result = A + B
    return Result

def main():
    No1 = int(input("Enter first Number: "))
    No2 = int(input("Enter second Number: "))
    Ans = Add(No1,No2)
    print("Addition is: ", Ans)

if __name__ == "__main__":
    main()