# Write a Python program to pass a list to a function and return the sum of its elements.

def sumlis(List):
    total=0
    for number in List:
        total += number
    return total
List=[1,2,3,4,5]
print("sum of all the elements of the list:",sumlis(List))
