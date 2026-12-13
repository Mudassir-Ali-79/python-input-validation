marks = int(input())
if marks > 100 or marks < 0:
    print("Invalid")
elif marks >= 90:
    print("A")
elif marks >= 80 and marks <= 89:
    print("B")
elif marks >= 70 and marks <= 79:
    print("C")
else:
    print("F")
