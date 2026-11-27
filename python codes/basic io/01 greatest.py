# python is a dynamically typed language so we dont need to declare the data type
# while doing input the type is string
# the type must be converted into the type we want to.

a = int(input ("enter first  numbers:"))
b = int(input ("enter second number:"))
c = int(input ("enter third number:"))

if a>b and a>c:
    print(f"the greatest number is:{a}")
elif b>a and b>c:
    print(f"the greatest number is:{b}")
else:
    print(f"the greatest number is:{c}")