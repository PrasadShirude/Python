
def variableFuncEx(*Nos):
    print(type(Nos))
    print(len(Nos))
    return Nos[0]
    

def main():
    tu = (10,40,20,10,3)
    Ans = variableFuncEx(tu)
    print(Ans)

if __name__ == "__main__":
    main()