
def Area(Radius, PI):
    Result = None
    Result = PI * PI * Radius
    return Result

def main():
    Ans = Area(PI=3.14, Radius=3.14)
    print(Ans)

    Ans = Area(31.2, 3.14)
    print(Ans)

    Ans = Area(4, 3.14)
    print(Ans)

if __name__ == "__main__":
    main()