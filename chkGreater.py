def ChkGreater():
    print("Enter 1 No :")
    no1 = int(input())
    print("Enter 2 No :")
    no2 = int(input())
    if(no1 > no2):
        print(no1,"is Greater")
    else:
        print(no2,"is Smaller")    

def main():
    ChkGreater()

if __name__ == "__main__":
    main()        