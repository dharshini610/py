"""1.CLASS ATTRIBUTES: attributes id=s nothing but data
to access the variables in a class we use two methods;

    *in built method - get attribute   getattr
        we can pass 3 argumn

    *dot notation
    we can the attribute in the class
    *setattr  to hold the value  varibles or we can change the value of the varioables 

"""
class Student():
    name="Dharshini"
    age=22
print(getattr(Student,'name'))
print(getattr(Student,'age'))
print(getattr(Student,'gender','No such attribute found'))



print(Student.name)
print(Student.age)

setattr(Student,'name','Dharsheyyyy')
print(Student.name)

setattr(Student,'gender','male')
print(getattr(Student,'gender'))
Student.city="Hosur"
print(Student.city)


print(Student.__dict__)--- to check the mapping proxy object? about the full class?

