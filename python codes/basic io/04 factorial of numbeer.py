# the python method
import math

# k = int(input("Enter a number for factorial: "))
# print(f"the factorial of {k} is {math.factorial(k)}")

# lol pythonic 
print(f"the factorial: {math.factorial(int(input("Enter a number for factorial: ")))}")















# the classic recursion method

def recursion(n):
    if n==1 or n ==0:
        return 1
    else:
        return n * recursion(n-1)

print(f"make our own factorial")

z = int(input("Enter a number for factorial: "))

print(f"the factorial of {z} is {recursion(z)}")
