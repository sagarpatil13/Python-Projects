marks = int(input("Enter your Marks:"))

if marks < 0 and marks > 100:
    print("Put Valid Marks from 0-100")

elif marks >= 75:
    print("Distinction")

elif marks >= 60:
    print("First Class")

elif marks >= 50:
    print("Second Class")

else:
    print("Fail")   