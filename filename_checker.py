n = input()
n = n.lower()
if n.endswith(".py"):
    print("Python File")
elif n.endswith(".txt"):
    print("Text File")
else:
    print("Other File")
