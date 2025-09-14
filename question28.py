#  Write a Python function to find the factorial of a number.

def fact(n):
    if n==0 or n==1:
        return(1)
    return n* fact(n - 1)
num=int(input("Enter Number:"))
print("Factorial of",num,"is",fact(num))