from functools import reduce

Data = [2, 3, 4, 5]

multiplication = reduce(lambda no1, no2 : no1*no2, Data)

print(multiplication)