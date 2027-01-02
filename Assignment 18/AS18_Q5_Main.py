from AS18_Q5_Fun import ChkPrime

def ListPrime(Data):
    result = 0

    for no in Data:
        if ChkPrime(no):
            result = result + no

    return result

if __name__ == "__main__":
    N = int(input("Enter Number of Elements: "))

    Data = []

    for i in range(N):
        no = int(input("Enter Number: "))
        Data.append(no)

    ret = ListPrime(Data)
    print("Addition of Prime Numbers:", ret)