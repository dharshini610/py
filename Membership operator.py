"""
Membership operator checks whether a value in list or tuple or dict is what membership operator 


a=[10,25,45,88]
print(000 in a)
print(000 not in a)


Functions :
    a set of code enclosed in block and that is exceutred multiple times in a program or poject
    how to  create function?
    use key word def
     def welcome()
     9 types of functions
     1.No return without Argument
     


def Bangalore():
    print("Dharsh Loves Bangalore to the Coree")
Bangalore()
Bangalore()
Bangalore()



1. NO RETURN  TYPE WITHOUT ARGUMENT
def add():
    a=int(input("enter the value"))
    b=int(input("enter the value"))
    c=a+b
    print("total",c)
add()




2.NO RETURN WITH ARGUMENT
def sub(a,b):
    c=a-b
    print("difference : ",c)
sub(10,1)



3.RETRURN TYPE WITHOUT ARGUMENT 
def multi():
    a=int(input("enter the value"))
    b=int(input("enter the value"))
    c=a*b
    return c

x=multi()
print(x)





4.RETURN TYPE WITH ARGUEMENT 
def div(a,b):
    c=a/b
    return c
x=div(25,2)
print("division",x)


5.ARBITARY ARGUEMENTS FUNCTIONS: WE CAN USE MORE VALUES, * USE

def class_10(*students):
     print(students)
     for user in students:
         print(user)
class_10("Adheena","bafiyaa","Cyril")



6.KEYWORD ARGUEMENTS FUNCTION: using keyword as variable value .
    
def message(name,age):
    print(name,"age is ",age)
message("Dharsh",21)


7.ARBITARY KEYWORD ARGUEMENTS- use two** use

def bioData(**data):
    print(data)
    bioData(name="hashhh",age=29,gender="Male")

8.DEFAULT PARAMETER FUNCTION : if value given it takes or else it takes default value

def user(name,city="Chennai"):
    print(name," is from",city)
user("yugu","Hosur")
user("Dharsh","Bangalore")
user("sekhz")




9.PASSING LIST AS AGRUMENTS-  we can pass the list value directlty in the functions 

def total(marks):
    return sum(marks)

print(total([55,75,97,34,]))



10.RECURSIVE FUNCTIONS- CALLING ITSELF, pass for without error

def factorial(x):
   if x==1:
       return 1
   else:
        return(x*factorial(x-1))
print(factorial(5))



11.LAMBDA FUNCTION-ANANMOUS FUNCTION

"""
c = lambda  a ,b : a * 50
print(c(10,25))




















    


















