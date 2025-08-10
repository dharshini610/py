"""
n = int(input("enter the number"))
if n % 2 == 0:
        print(str(n) + "is even.")
else:
    print(str(n) + " is odd.")
"""


def is_even(n):
    if n == 0:
        return True
    elif n == 1:
        return False
    else:
        return is_even(n - 2)

n = int(input("enter a number : "))
if is_even(n):
    print(str(n) +" is even ")
else:
    print(str(n) +" is odd ")
