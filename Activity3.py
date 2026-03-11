try:
    n=int(input("Enter a number: "))
    while n%2==0:
        print("bye")
    if n%2!=0:
        raise ValueError
except ValueError:
    print("Number not divisible by 2.")