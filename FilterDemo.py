def checkEven(No):
    return No%2==0

def main():
    li = [1,2,3,4,5,6]
    print("Input Data: ", li)

    FData = filter(checkEven, li)
    print("Data After Filtering: ", list(FData))

if __name__ == "__main__":
    main()