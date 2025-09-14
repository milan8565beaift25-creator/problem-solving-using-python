# Write a Python program to check whether a number is positive, negative, or zero.

a=int(input("Enter Number:"))
if a>0:
    print("Positive")
elif a==0:
    print("Zero")
elif a<0:
    print("Negative")
else:
    print("Invalid")