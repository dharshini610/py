 class student:
    def __init__(self, total):
        self.total = total 

    def average(self):
        return self._total / 0.5

    @property
    def total(self):
        return self._total

    @total.setter
    def total(self, t):
        self._total = t  


o = student(450)


print("Total:", o.total)
print("Average:", o.average())    
o.total = 600
print("Total:", o.total)
print("Average:", o.average())
