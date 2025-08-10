
class cricket:
    def __init__(self,overs,players):
        self.overs = overs
        self.players = players
c1=cricket(11,"Maxwell")
c2=cricket(17,"Virat")
print(c1.overs)
print(c1.players)
print(c2.overs)
print(c2.players)


class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
s1=Student("Dharsh",433)
s2=Student("Dhanuja",420)
print(s1.name)
print(s1.marks)
print(s2.name)
print(s2.marks)


class Product:
    def __init__(self,product_name,price):
        self.product_name=product_name
        self.price=price
p1=Product("Redbull",340)
p2=Product("kingfisher",100000)
print(p1.product_name)
print(p1.price)
print(p2.product_name)
print(p2.price)
        

class Laptop:
    def __init__(self,brand,ram,storage):
        self.brand= brand
        self.ram= ram
        self.storage=storage
L1=Laptop("MAC",16,"SSD")
L2=Laptop("HP",8,"HD")
L3=Laptop("DELL",16,"SSD")
print(L1.brand,L1.ram,L1.storage)
print(L2.brand,L2.ram,L2.storage)
print(L3.brand,L3.ram,L3.storage)

class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        return self.length*self.breadth
R1= Rectangle(10,27)
print("Area:",R1.area())

class Movie:
    def __init__(self,title,rating):
        self.title=title
        self.rating=rating
    def display(self):
        return self.title,self.rating
M1=Movie("COOLIE",10)
print("MOVIE NAME ",M1.display())




































