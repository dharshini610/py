# Base class with working hours
class Empolyee:
    def WorkingHrs(self):
        self.hrs = 50
        
    def printHrs(self):
        print("Total Working hrs :", self.hrs)

# Parent class
class Employee:
    def WorkingHrs(self):
        print("Employee works 8 hours")

# Child class inheriting from Employee
class Trainee(Employee):
    def WorkingHrs(self):
        print("Trainee works 6 hours")
    
    # Adding methods to make your later calls valid
    def resetHrs(self):
        self.hrs = 45

    def printHrs(self):
        print("Total Working hrs (after reset):", self.hrs)


# Testing Empolyee class (note the typo in the class name)
empolyee = Empolyee()
empolyee.WorkingHrs()
empolyee.printHrs()

# Correct instance creation and method calling
trainee = Trainee()
trainee.WorkingHrs()    # Corrected from Trainee.WorkingHrs()
trainee.resetHrs()      # Method now added
trainee.printHrs()      # Method now added
