#super() = function used in a child class to call methods from a parent class ( superclass)
#       Allows you to extend the functionality of the inherited methods

class Shape:
    def __init__(self,color,filled):
        self.color = color
        self.filled = filled
    def describe(self):
        print(f"It is {self.color} and {'filled' if self.filled else 'not filled'}")

class Circle(Shape):
    def __init__(self,color,filled,radius):
        super().__init__(color,filled)
        self.radius = radius
    def describe(self):
        print(f"It is a circle with an area of {3.14*self.radius*self.radius} cm2")
        super().describe() #when same function in child we have to do this to use the parental func

class Square(Shape):
    def __init__(self,color,filled,width):
        super().__init__(color, filled)
        self.width = width

class Triangle(Shape):
    def __init__(self,color,filled,width,height):
        super().__init__(color, filled)
        self.width = width
        self.height = height


circle = Circle("red",True,5)

print(circle.color)

square = Square(color="blue",filled=True,width=6)
print(square.filled)

triangle = Triangle("yellow",False,5,7)
print(triangle.height)

triangle.describe()
circle.describe()