def divby3_5():
    print("Enter 1 No :")
    no1 = int(input())
    if(no1 % 3 == 0 and no1 % 5 == 0):
        print(no1,"is divisible by 3 & 5")

def main():
    divby3_5()

if __name__ == "__main__":
    main()        