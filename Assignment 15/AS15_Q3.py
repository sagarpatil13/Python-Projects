Data = [1,2,3,4,5,6,7,8,9,10]

Odds = list(filter(lambda No : No % 2 != 0, Data))

print("Odd Numbers from the list: ", Odds)