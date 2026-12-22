def Display(name, marks, age):
    print("Student name: ", name)
    print("Student makrs: ", marks)
    print("Student age: ", age)


    
def main():
    Display(age=34, name="Rahul", mark=78.90)
    # Display(name="Pooja", age=36, 90.89) -> Not Allowed

if __name__ == "__main__":
    main()
