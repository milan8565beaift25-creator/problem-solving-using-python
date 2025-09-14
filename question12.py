# Write a Python program to check whether a number is divisible by 3 and 5.

a=int(input("Enter Number:"))
if a%5==0 and a%3==0:
    print("Yes,It is divisible by 3 and 5")
else:
    print("No,It is not divisible by 3 and 5")