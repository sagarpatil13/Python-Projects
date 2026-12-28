Data = [3, 5, 10, 15, 20, 25, 30, 35, 45, 50, 60, 75, 100]

Divisibles = list(filter(lambda no : no%3==0 and no%5==0, Data))

print(Divisibles)