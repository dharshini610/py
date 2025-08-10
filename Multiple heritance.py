"""Multiple Inheritance?: it can inherit the property of more than one class"""




class Father:
    def fishing(self):
        print("I love fishinh")
    def chess(self):
        print("he'll play chess")
        


class Mother:
   def cookung(self):
       print("she loves cooking")
   def chess(self):
       print("she also plays chess")



class Son(Mother,Father):
    def riding(self):
        print("my son rides riding bicycle")

o=Son()
o.riding()
o.cookung()

