class Car:

    def __init__(self,type,color,year):
        self.type=type
        self.color=color
        self.year=year

    def drive(self):
        print('i can drive that car')

    def cant_drive(self):
        print('i cant drive that car')


c1=Car('Audi','red',2023)
c1.drive()
c1.cant_drive()

#shembull ke ky

#modul9

#object orienting\

#principet ba zi ka 4 =
# 1.encapsulation
#2. polymorphism
#3. inheritance
#4. abstraction



#1. encapsulation/ gjtihpperfshirje / permbajtje  , i permbledh atributet e veta
#polymorphism /shum forma , objekin e njejt e perdor ne forma te ndryshme , psh e paraqet funksionin ni her me parametra , ni her me dy , niher asnjo
# inheritance /trashegimia - parent/child i merr atributete  parentit childi
#abstraction /



class Animal:
    def __init__(self,age,weight,color):
        self.age=age
        self.weight=weight
        self.color=color

    def eat(self):
        self.weight+=0.5
        return'an animal can eat'