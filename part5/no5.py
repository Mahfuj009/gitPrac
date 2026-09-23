# Inheritance = Allows a class to inherit attributes and methods from another class
#               helps with code reusability and extensiility
#               class Child(Parent)

class Animal:
    def __init__(self,name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is asleep")


class Dog(Animal):
    def speak(self):
        print("WOOF")
class Cat(Animal):
    def speak(self):
        print("Meow")
class Mouse(Animal):
    def speak(self):
        print("SQEEK")
dog = Dog("Scooby")
cat = Cat("tom")
mouse =Mouse("Jerry")

print(dog.name)
print(dog.is_alive)
dog.eat()
cat.sleep()
dog.speak()
