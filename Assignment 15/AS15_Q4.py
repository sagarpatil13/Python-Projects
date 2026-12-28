from functools import reduce

Data = [1,2,3,4,5,6,7,8,9,10]

Addition = reduce(lambda No1, No2 : No1 + No2, Data )

print("Total number's Addition is: ", Addition)