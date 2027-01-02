no = int(input("Enter Number: "))
no = abs(no)
count = 0

if no == 0:
    count = 1

while no > 0:
    no = no // 10
    count = count + 1

print(count)