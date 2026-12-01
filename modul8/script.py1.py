class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def calculate_area(self):
         return self.length*self.width

    def calculate_perimeter(self):
        return self.length * self.width


r1=Rectangle(13,8)
print(r1.calculate_perimeter())
r1.width=10
print(r1.calculate_area())


class Car:
    def __init__(self,year,model,color):
        self.year=year
        self.model=model
        self.color=color


    def