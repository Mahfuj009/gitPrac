from abc import ABC , abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius
    
    def area(self):
        return self.radius * self.radius * 3.1416
class Pizza(Circle):
    def __init__(self,radius,toppling):
        super().__init__(radius)
        self.toppling = toppling
    def decoration(self):
        print(f"Toppling used {self.toppling}")


pizza1 = Pizza(7,49)

print(pizza1.area())
pizza1.decoration()