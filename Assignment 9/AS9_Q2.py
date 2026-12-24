def ChkGreater(No1, No2):
    
    if No1 > No2:
        print("Greater number is :", No1)
    
    else:
        print("Greater number is:", No2)

def main():
    Value1 = int(input("Enter first Number:"))
    value2 = int(input("Enter second Number:"))

    ChkGreater (Value1, value2)


if __name__ == "__main__":
    main()
    
