# Write a Python program to reverse a number using while loop

n=int(input("Enter Number:"))
r=0

while n > 0:
    digit = n%10
    r = r*10 + digit
    n//=10
print(r)