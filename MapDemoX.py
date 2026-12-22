checkEven = lambda No: No%2==0
incNum = lambda No : No + 1

def main():
    li = [1,2,3,4,5,6]
    print("Input Data: ", li)

    FData = list(filter(checkEven, li))
    MData = list(map(incNum, FData))
    print("Data After Filtering: ", FData)
    print("Data After Mapping: ", MData)

if __name__ == "__main__":
    main()