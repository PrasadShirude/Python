
def variableFuncEx(*Nos):
    print(type(Nos))
    print(len(Nos))
    return Nos[0]
    

def main():
    tu = (10,14.51, "Pune", True, [10,20,40])
    Ans = variableFuncEx(tu)
    print(Ans)

if __name__ == "__main__":
    main()