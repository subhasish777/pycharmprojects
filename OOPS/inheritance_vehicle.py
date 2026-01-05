class Vehicle:


    def __init__(self, name, n_wheels,fuel_type,n_seats):
        print("Init of Vehicle")
        self.n_wheels= n_wheels
        self.fuel_type=fuel_type
        self.n_seats= n_seats
        self.name=name

class car(Vehicle): #inheritance, this is child class vehicle is parent class

    car_model="Four Wheel drive"

    def __init__(self, gear_type,mileage, year):
        print("Init of Car")
        self.gear_type = gear_type
        self.mileage= mileage
        self.year=year
        Vehicle.__init__(self, "BMW", 4, "Petrol",8)

    def disp_details(self):
            print(f"The vehicle is {self.name} it has {self.n_wheels} wheels , the fuel type is {self.fuel_type}")
            print(f" {self.name} has gear type of {self.gear_type} mileage is {self.mileage} it has {self.n_seats} seats , made in year {self.year}")




BMW= car("Manual" ,12, 2012) #Init of car class will be called.

#print(BMW.gear_type)
#print(BMW.mileage)
#print(BMW.year)
#print(BMW.car_model)
#print(BMW.n_wheels) #in order to call methods from Vehicle class , __init__ method of Vehicle class needs to be called.
BMW.disp_details()
#help(BMW)
print(BMW.__dict__)
help(Vehicle)
