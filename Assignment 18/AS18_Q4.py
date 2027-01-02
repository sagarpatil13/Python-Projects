no = int(input("Enter Number of Elements: "))

List = []

for i in range(no):
    n = int(input("Enter Number: "))
    List.append(n)

fno = int(input("Element to search: "))
result = List.count(fno)

print(result)
