# Write a Python program to display a simple calculator using match-case statement.

while True:
    a=input("Enter Calculation Symbol:")
    b=int(input("Enter First Number:"))
    c=int(input("Enter Second Number:"))
    if a=='+':
        print("Addition:",b+c)
    elif a=='-':
        print("Subtracion:",b-c)
    elif a=='*':
        print("Multiply:",b*c)
    elif a=='%':
        print("Modulus:",b%c)
    elif a=='//':
        print("Division:",b//c)
    else:
        print("Invalid")