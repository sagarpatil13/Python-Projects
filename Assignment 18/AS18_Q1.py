N = int(input("Enter Number of Elements: "  ))

Data = []

for i in range(N):
    no = int(input("Enter Number: "))
    Data.append(no)

result = sum(Data)

print(result)