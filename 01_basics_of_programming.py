# Decision making problem
# Conditions are used to make decisions in a program
# Problem set - Take 2 input numbers from a user
# compare both numbers to find equal, greater, smaller values 

num1 = int(input())
num2 = int(input())

# code here
if(num1 == num2):
    print("equal")
elif num1 > num2:
    print("greater")
else:
    print("smaller")



# While loop problem
# A while loop in Python repeatedly executes a block of code as long as a given condition is True.
# Problem set - Take a number (n) from user as an input
# Run a while loop to print all numbers from 0 to n
# Print all numbers in a single line

n = int(input())

i = 0

while i <= n:
    print(i, end=" ")
    i += 1