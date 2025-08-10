"""
class Animal:
    def sound(self):
        print("Sounds Good ")
class Elephant(Animal):
    def sound(self):
        print("differnt sound")
class cat(Animal):
    def sound(self):
        print("Cat meows")
for a in[Elephant(),cat(),Animal()]:
    a.sound()
"""

class Shape:
    def area(self):
        pass
class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        print("Area of Square =", self.side * self.side)
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        print("Area of Circle =", 3.14 * self.radius * self.radius)

shapes = [Square(4), Circle(3)]
for s in shapes:
    s.area()

              
        
