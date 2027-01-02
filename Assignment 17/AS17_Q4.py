no = int(input("Enter Number; "))

result = 0

for i in range(1,no):
    if no % i == 0:
        result = result + i

print(result)