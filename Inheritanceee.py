class Animal:
    def __init__(self,name):
        self.name=name
    def sound(self):
        return f"{self.name} makes sound"
class dog(Animal):
    def __init__(self,name):
       super().__init__(name)
    def sound(self):
        return f"{self.name}barks"

d = dog("tommy")
print(d.sound())
    
