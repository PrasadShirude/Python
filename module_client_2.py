import Arithematic as AR

def main():
    no1 = int(input("Enter no1: "))
    no2 = int(input("Enter no2: "))
    print("Sum of 2 number: ", AR.Addition(no1, no2))
    print("Difference of 2 number: ", AR.Substraction(no1, no2))
    print("Multiplication of 2 number: ", AR.Multiplication(no1, no2))
    print("Division of 2 number: ", AR.Division(no1, no2))


if __name__== "__main__":
    print("This is the start of application")
    main()
