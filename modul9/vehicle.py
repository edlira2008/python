class Vehicle:
    def __init__(self,color,year_of_production,brand):
        self.color=color
        self.year_of_prouction=year_of_production
        self.brand= brand

    def accelerate(self):
        return f'{self.brand}- moves forward'


class ElectricCar(Vehicle):
    def __init__(self,color,year_of_production,brand,battery_capacity):
        super().__init__(color,year_of_production,brand)
        self.battery_capacity=battery_capacity

    def accelerate(self):
        print(f'{super().accelerate()}, powererd by battery')


class SUV(Vehicle):
     def __init__(self,color,year_of_production,brand, is_4x4):
         super().__init__(color,year_of_production,brand)
         self.is_4x4:bool=is_4x4

     def accelerate(self):
         print(f'{super().accelerate()}, poowered y diesel engine')

s1=SUV('black',2020,'BMW',True)
s2=ElectricCar('white', 2025, 'tesla', 71)
v1=Vehicle('red',2015,'VW')


print(v1.accelerate())
s1.accelerate()
s1.accelerate()