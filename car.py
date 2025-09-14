'''Task 3: Vehicles

Create base class Vehicle with:

brand, model

method start()

Create subclass Car:

Add fuel_type

Override start() with "Car engine started"

Create subclass Bike:

Override start() with "Bike is ready to go"

💡 These tasks will show you:

How subclasses inherit attributes & methods from parent classes.

How they can override methods.

How to add new attributes in subclasses.

How to use super() to call parent class methods.

Would you like me to give you one small exercise at a time (you try it, then I check), or shoul
'''
class Vehicles:
    def __init__(self, model,brand):
        
        self.brand =brand
        self.model =model
    def start(self):
        return "vehicle started!"
class Car(Vehicles):
    def __init__(self,brand,model,fuel_type):
        super().__init__(brand,model)
        self.fuel_type =fuel_type
    def start(self):
        return "car ingine started"
class Bike(Vehicles):
    def __init__(self, brand, model):
        super().__init__(brand,model)
    def start(self):
        return "bike ready to go"
car =Car("toyota","Hilux","diesel")
bike =Bike("boxer","R10")
print( car.brand,car.model,car.fuel_type)
print(bike.brand,bike.model)
