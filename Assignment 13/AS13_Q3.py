No = int(input("Enter Number:"))

total = 0

for i in range(1, No):
    if No % i == 0:
        total = total + i

if No > 0 and total == No:
    print(No, "is a Perfect Number")
else:
    print(No, "is Not a Perfect Number")