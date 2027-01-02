def ChkNum(Number):
    if Number % 2==0:
        print("Even Number! ")
    else:
        print("Odd Number! ")

Number = int(input("Enter Number: "))

if __name__ == "__main__":
    ChkNum(Number)