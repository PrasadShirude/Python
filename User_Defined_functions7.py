def Addition(no1, no2):
    return no1 + no2

def Substraction(no1, no2):
    return no1 - no2

def main():
    no1 = int(input("Enter no1: "))
    no2 = int(input("Enter no2: "))
    print("Sum of 2 number: ", Addition(no1, no2))
    print("Difference of 2 number: ", Substraction(no1, no2))


if __name__== "__main__":
    print("This is the start of application")
    main()
