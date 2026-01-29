# Biggest of Three Numbers
a = float(input("Enter Number A = "))
b = float(input("Enter Number B = "))
c = float(input("Enter Number C = "))

if a>b>c:
    print("A is greater")
elif b>a>c:
    print("B is greater")
else:
    print("C is greater")