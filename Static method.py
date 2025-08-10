''''class student:
    def__init__(self,name,age):
       self.name= name
       self.age=age
    def printDetail(self):
        print("Name : ",self.name,"age :",self.age)

    @staticmethod
    def welcoe():
        print("welcome to harayna")'''
class Student:
    def __init__(self, name, age):  # Fixed spacing and function name
        self.name = name
        self.age = age

    def printDetail(self):
        print("Name:", self.name, "Age:", self.age)

    @staticmethod
    def welcome():  # Fixed spelling of 'welcome'
        print("Welcome to Haryana")  # Fixed spelling of 'Haryana'



s1=Student("Sanjay",23)
s1.printDetail()
s1.welcome()

s2=Student("Aishaa",22)
S2.printDetail()
s2.welcom()

