from functools import reduce


checkEven = lambda No: No%2==0
incNum = lambda No: No +1
addNum = lambda A,B:A+B


def main():
    li = [1,2,3,4,5,6]
    print("Input Data: ", li)

    FData = list(filter(checkEven, li))
    MData = list(map(incNum, FData))
    RData = reduce(addNum, MData)
    print("Data After Filtering: ", FData)
    print("Data After Mapping: ", MData)
    print("Data After Reducing: ", RData)

if __name__ == "__main__":
    main()