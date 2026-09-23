class Animal:
    def __init__(self,name):
        self.life = True
        self.name = name

    def name(self):
        print(f"My name is {self.name}")
    def health(self):
        print("I have good health")

class Dog(Animal):
    def sound(self):
        print("Woof ")

bob = Dog("bob")

print(bob.name)

