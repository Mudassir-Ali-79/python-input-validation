email = input()
if email.find("@") != -1 and email.endswith(".com"):
    print("Valid Email")
else:
    print("Invalid Email")
