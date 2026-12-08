a = float(input("enter number a: "))
b = float(input("enter number b: "))

w = int(input("choose an operation from 1 to 4 (+,-,/,*)"))

match w:
    case 1:
        result = a+b
    case 2:
        result = a-b
    case 3:
        result = a/b
    case 4:
        result = a*b


print (result)
