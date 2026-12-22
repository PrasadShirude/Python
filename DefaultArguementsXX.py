
def Area(PI=3.14, Radius):  # Syntax Error: parameter without a default follows parameter with a default
    Result = None
    Result = PI * PI * Radius
    return Result

def main():
    Ans = Area(10.5)
    print(Ans)

    Ans = Area(10.5, 7.5)
    print(Ans)
    Ans = Area(PI=3.14, Radius=3.14)
    print(Ans)
    
    

   

if __name__ == "__main__":
    main()