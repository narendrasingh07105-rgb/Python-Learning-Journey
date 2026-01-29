marks = float(input("Enter a marks :- "))

match marks // 10:
    case 10 | 9:
        print("Grade A")
    case 8:
        print("Grade B")
    case 7:
        print("Grade C")
    case 6:
        print("Grade D")
    case _:
        print("fail")