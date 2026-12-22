
def additon(no1,  no2):
    result = None
    result = no1 + no2
    return result

def main():
    Ans = additon(10, 11)
    print(Ans)
          
    Ans = additon(10.2, 11.4)
    print(Ans)

    Ans = additon("Jay", "deep")
    print(Ans) 

if __name__ == "__main__":
    main()