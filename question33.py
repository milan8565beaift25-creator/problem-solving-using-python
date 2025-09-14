# Write a Python function with default arguments to calculate simple interest

def interest():
    return (P*R*T)/100
P=int(input("Capital Amount(in rupees):"))
R=float(input("Annual Interest Rate(as a ercentage):"))
T=int(input("Time Period in Years:"))
print("Calculating Simple Interest:",interest())