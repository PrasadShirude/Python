from functools import reduce


def checkEven(No):
    return No%2==0

def incNum(No):
    return No +1

def addNum(A,B):
    return A+B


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