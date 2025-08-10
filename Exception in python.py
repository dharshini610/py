"""
1.Name Error 
try:
    print(a)
except NameError as e:54a
    print(e)

2.ZeroDivisionError
try:
    print(10/0)
except ZeroDivisionError as e:
    print("denominator can't be zero")
 

3.ValueError
try:
    a=int("Dharsh")
except ValueError as e:
    print("enter the value only")

4.IndexError 
try:
    a=[10,29,19]
    print(a[100])
except IndexError as e:
    print(" invalid index")



5.File Not Found Error
try:
    f= open("test.txt")
except FileNotFoundError:
    print("file not Found")
else:
    print(f.read())
