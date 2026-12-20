import sys

a = int(input("Enter Number:"))

print("Number is:", a)

print("Data Type", type(a))

print("Memory Address:", id(a))

print("Size in Bytes:", sys.getsizeof(a))