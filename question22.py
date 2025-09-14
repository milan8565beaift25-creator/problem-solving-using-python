# Write a Python program to print an inverted half pyramid of *.

a=int(input("Enter Amount:"))
for i in range(a,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()