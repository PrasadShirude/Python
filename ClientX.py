import ServerX

def main():
    # pass
    print("Inside main: ", __name__)
    ServerX.Display()

print("What is the name of the current running program: ", __name__)
if __name__ == "__main__":
    print("Here the pass is used, it is used to just empty def to the function")
    main()