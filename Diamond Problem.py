class A:
    def display(self):
        print("I am the display of class A")

        
class B(A):
    def display(self):
        print("I am the display of class B")

class C(A):
   pass

class D(B,C):
    pass
o = D()
o.display()
