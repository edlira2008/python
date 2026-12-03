from Animal import Animal

class Cat(Animal):
    def __init__(self,age,weight,color,name):
        super().__init__(age,weight,color)
        self.name=name

    def meow(self):
        print('cat meows')

    def scratch(self):
        print(f'{self.name} scratches ')


    def lick(self):
        print('cat licks')

    def jump(self):
        print('cat can jump')


cat1=Cat(1,10,'orange', 'bella')
print(cat1.eat())
cat1.lick()
print(cat1.weight)
