a = float(input("Enter a no 1:- "))
b = float(input("Enter a no 2:- "))
op = input("Enter a choice (+,/,*,-):- ")

match op :
    case "+":
        print("Result:- ",a+b)
    case "-":
        print("Result:- ",a-b)
    case "*":
        print("Result:- ",a*b)
    case "/":
        print("Result:- ",a/b if b != 0 else "cannot be divide by zero")
    case _:
        print("Invalid Enter")