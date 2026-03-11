try:
    a=int(input("Enter number 1: "))
    b=int(input("Enter number 2: "))
    print("Product is:", a*b)
except ValueError:
    print("Enter integers.")
except SyntaxError:
    print("Syntax error.")
finally:
    print("OK.")