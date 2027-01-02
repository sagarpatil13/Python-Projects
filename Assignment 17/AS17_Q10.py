no = int(input("Enter Number: "))
no = abs(no)
result = 0

while no > 0:
    digit = no % 10
    result = result + digit
    no = no // 10

print(result)