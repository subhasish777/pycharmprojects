#Init method gets called automatically
from xmlrpc.client import Boolean


class Automobiles:
    #object passed through self
    #instance variable tale precedence over class variable
    wheels=5
    Fuel="Petrol"


    def __init__(self, name,air_cond):
        print("Init initialized")
        self.name = name
        self.air_cond = air_cond
        print(f"The name of the car is {self.name} has {self.wheels} wheels and ac is turned {self.air_cond} and fuel type is {self.Fuel}")

    def make_model(self,year, model_num,colour): #METHOD1
        print(f"This car was made in the year {year} and model number is {model_num} an is {colour} colour ")


    def mileage(self,distance, fuel_amt): #METHOD 2 object BMW being passed in Self
        print(self)
        print(f"fuel type is {self.Fuel}")
        print(f"Mileage is equal to {distance/fuel_amt}")



bmw = Automobiles("BMW", "yes")

#mercedes= Automobiles("4","yes")

#print(f"BMW has wheels {bmw.wheels} and ac is turned {bmw.air_cond}")
print(f"The name of the car is {bmw.name} has {bmw.wheels} wheelsand fuel type is {bmw.Fuel} and ac is turned {bmw.air_cond}")
bmw.mileage(32,4)
bmw.make_model(1999, "XYZABQ", "Black")

#mercedes.mileage(28,4)
#mercedes.make_model(2002, "MXSHTY", "Golden")
