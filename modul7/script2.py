#type casting
from modul4.FUNCTIONS import rezultati

nr=int('42')
print(type(nr))

print(str(False))

print(bool(21))

#z-int('8abesd87637') nuk funksionon

print(type(float('52.5')))

name=input("enter ur name:\n")
age=int(input(f'enter ur age mr.ms. {name}:\n'))
print(age)

#error handling, mi trajtu errorat po nuk a ndal punen as se ndalon ekzekutimin.

try:
    print(50/0)
except ZeroDivisionError as e:
    print('ka ndodhur nje gabim gjate ekzekutimit')

try:
    with open('./script.py') as o:
      result=o.readlines()
      print(result)
except FileNotFoundError as e:
    print('file nuk u gjet')
finally:
    o.close()





def shumzim (x,y):
    return x*y
rezultati = shumzim(50,4)
print(rezultati)


try:
    print(50)