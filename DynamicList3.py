def Summation(Data):
    print("Values from Summation: ", Data)
    Result = 0
    for num in Data:
        Result += num
    return Result

def main():
    Data = []   # or Data = list()
    Size = int(input("Enter Number of Elements: "))
    for i in range(Size):
        No = int(input("Please enter the element: "))
        Data.append(No)

    Ans = Summation(Data)
    print("Summation of numbers is: ", Ans)

if __name__ == "__main__":
    main()