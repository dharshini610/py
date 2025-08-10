class GrandFather:
    def ownHouse(self):
        print("Grandpa House")


class Father(GrandFather):
    def ownBike(self):
        print("Father's Bike")
        
class SOn(Father):
    def ownBook(self):
        print("Son having own Business")


o = SOn()
o.ownHouse()
o.ownBike()
