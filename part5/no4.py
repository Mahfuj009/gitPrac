#class variables = Shared among all instances of a class
#                 defined outside the constructor
#   allow you to share data among all objects created from the class

class student:

    class_year = 2024
    num_students = 0

    def __init__(self,name,age):
        self.name = name        #when we make objects we replace the self by student1 and student2
        self.age = age
        student.num_students+=1

student1 = student("spongebob",30)
student2 = student("patrick",35)
student3 = student("squidward",53)
student4 = student("sandy",27)
print(student.num_students)
print(f"My graduating class of {student.class_year} has {student.num_students}")
print(student1.name)
print(student2.name)
print(student3.name)
print(student4.name)
print(student.class_year) #good= access a class variable through class itselt
print(student1.class_year)

