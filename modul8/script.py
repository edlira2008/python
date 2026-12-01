#object orienting programming, ni menyre dizajni te objekteve, dhe qysh ju qasim atyre
#sjellje funskione / functions
#atributte  / variablat
from numpy.ma.core import masked_less


#atribute - karakteristika pershkruese
#sjellje - veprimet

#instances

#klasat zakonisht ishkrjns met madhe

class Person:
    #init slef / atributi\

    def __init__(self,name,age,gender,height,weight):
        self.name=name
        self.age=age
        self.gender=gender
        self.height=height
        self.weight=weight

    def walk(self):
     print('a person can walk with a velocity of 5km/h')

    def eat(self):
     print('a person should eat 3 times a day')
     self.weight+=0.5;

    def sleep(self):
      print('a person should sleep about 8 hours a day with lights off')
      self.height+=0.05


p1=Person('drin', 14 ,'male', 1.75, 55.0)
p1.walk()
print(p1.weight)
p1.eat()
print(p1.weight)


p2=Person('rini', 18, 'male', 1.80 , 65)
p2.sleep()
