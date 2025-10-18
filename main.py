#Write a Python program to implement Inheritance by creating a Parent Class Vehicle with a constructor that has details like name, maximum speed, and mileage. Then, create a Child Class Bus that inherits Class Vehicle. Finally, showcase Inheritance to display the details of the Vehicle Bus named - School Volvo.

class Vehicle:
    def __init__(self,name, maximum_speed,mileage):
        self.name = name
        self.maximum_speed = maximum_speed
        self.mileage = mileage

class Bus(Vehicle):
            pass
volvo = Bus("volvo",180,20)
print("Vehicle name:",volvo.name,"Maximum speed:",volvo.maximum_speed,"mileage:",volvo.mileage)