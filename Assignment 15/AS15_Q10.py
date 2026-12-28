Data = [12, 7, 4, 9, 16, 21, 8, 15, 20, 11, 20]

evenscount = len(list(filter(lambda no : no%2==0, Data)))

print("Count of Even Numbers: ", evenscount)