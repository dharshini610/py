"""
Handling Multiple Exception in Python
"""
try:
    a=10/20
    print(a)
    b=[10,20,//10]
    print(b[10])
except ZeroDivisionError:
    print("denominator cant be zero")
except IndexError:
    print("Invalid Index")
