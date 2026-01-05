class Cars:

    def make_model(self,year, model_num,colour): #METHOD1
        print(f"This car was made in the year {year} and model number is {model_num} an is {colour} colour ")


    def mileage(self,distance, fuel_amt): #METHOD 2 object BMW being passed in Self
        print(self)
        print(f"Mileage is equal to {distance/fuel_amt}")



bmw = Cars()
mercedes= Cars()
print(bmw)
bmw.mileage(32,4)
bmw.make_model(1999, "XYZABQ", "Black")

mercedes.mileage(28,4)
mercedes.make_model(2002, "MXSHTY", "Golden")
