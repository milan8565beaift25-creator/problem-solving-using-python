# Write a Python program to print multiplication table of a given number.

a=int(input("Enter Amount:"))
for i in range(1,a+1):
    for j in range(i):
        print("*",end=" ")
    print()