# Write a Python program to calculate factorial of a number using while loop.

n=int(input("Enter Number:"))
fact=1
for i in range(1,n+1):
    fact=fact*i
print("The Factorial of",n,"is",fact)