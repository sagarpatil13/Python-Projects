no = int(input("Enter Number of Elements: "))

List = []

for i in range(no):
    n = int(input("Enter Number: "))
    List.append(n)
result = max(List)

print(result)
