# Write a Python program to print a full pyramid of numbers.

n=int(input("Enter Amount:"))
a=1
b=2
for i in range(1,n+1):
    for j in range(i):
        print(a,end=" ")
    a,b=b,b+1
    print()