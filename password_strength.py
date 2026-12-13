name = input()
if len(name) >= 8 and name.find("@") != -1:
    print("Strong")
else:
    print("Weak")
