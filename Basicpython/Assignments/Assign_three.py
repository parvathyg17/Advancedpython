# Write a program to find the simple interest.
# Program should accept 3 inputs from the user and calculate simple interest for the given inputs.
#  Formula: SI=(P*R*n)/100)

P=int(input("enter principal amount:"))
R=float(input("enter annual interest rate:"))
n=float(input("enter the timespan(in year):"))

SI=float(P*R*n)/100
print("simple intrest:", SI)

