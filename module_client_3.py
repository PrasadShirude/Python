from Arithematic import Addition, Substraction, Multiplication, Division

def main():
    no1 = int(input("Enter no1: "))
    no2 = int(input("Enter no2: "))
    print("Sum of 2 number: ", Addition(no1, no2))
    print("Difference of 2 number: ", Substraction(no1, no2))
    print("Multiplication of 2 number: ", Multiplication(no1, no2))
    print("Division of 2 number: ", Division(no1, no2))


if __name__== "__main__":
    print("This is the start of application")
    print("This is example of importing the module function using -> from <Module Name> import <Function Names>")
    main()
