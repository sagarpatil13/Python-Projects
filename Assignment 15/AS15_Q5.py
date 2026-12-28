from functools import reduce

Data = [1,2,3,4,5,6,7,8,9,10]

Maximum = reduce(lambda No1, No2 : No1 if No1>No2 else No2, Data )

print("Maximum Element is: ", Maximum)