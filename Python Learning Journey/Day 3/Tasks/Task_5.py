# Simple Calculator
num_1 = float(input("Enter a num_1 = "))
num_2 = float(input("Enter a num_2 = "))
ope = input("Choose from (/,*,+,-,) = ")

if ope == "/":
    if num_2 == 0:
        print("cannot be divide by zero")
    else:
        print("Result",num_1/num_2)
elif ope == "*":
    print("Result",num_1*num_2)
elif ope == "+":
    print("Result",num_1+num_2)
elif ope == "-":
    print("Result",num_1-num_2)
else:
    print(" Invalid Input")
