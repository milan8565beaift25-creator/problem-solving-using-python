# Write a Python program to calculate grade of a student based on marks (if-elif ladder).

a=int(input("Enter Marks:"))
if 90<a<=100:
    print("Grade:A")
elif 90<a<=80:
    print("Grade:B")
elif 80<a<=70:
    print("Grade:C")
elif 70<a<=55:
    print("Grade:D")
elif 55>a>=0:
    print("Grade:F")
else:
    print("Invalid")