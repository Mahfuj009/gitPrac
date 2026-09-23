#object = A bundle of related attributes ( variables) and methods ( functions)
#           Ex= phone, cup
#       I need a class to create many objects
# class = blueprint , used to design the structure and layout of an object

from cass_car_no3 import Car

car1 = Car("mustang",2025,"red",False)
car2 = Car("Lambo",1998,"black",True)
#print(car1)
print(car1.model)
print(car1.year)
print(car1.for_sale)
print(car2.model)
car1.drive()
car1.stop()
car2.describe()