#Magic methods = Dunder methods (double underscore) __int__, __str__, __ed__
#               They are automatically called by many of Python"s built in operations
#               they allow developers to define or customize the behavior of objects

class Student :
    def __init__(self,name , gpa):
        self.name = name
        self.gpa = gpa
    def __str__(self):
        return f"name: {self.name} gpa: {self.gpa}"
    def __eq__(self, other):
        return self.name == other.name
    def __gt__(self, other):
        return self.gpa > other.gpa

student1 = Student("Spongebob",3.2)
student2 = Student("Patrick",2.0)

print(student1)
print(student1 == student2)
print(student1 > student2)

class Book:
    def __init__(self,title,author,num_pages ):
        self.title = title
        self.author = author
        self.num_pages = num_pages

    def __str__(self):
        return f"{self.title} by {self.author}"

   # def __eq__(self, other):
    #     return selitle == other.title and self.author == other.author

   # def __eq__(self, other):
    #    return self.num_pages < other.num_pages

    def __eq__(self, other):
        return f"{self.num_pages + other.num_pages}"

book1 = Book("The hobbit","JRR Tolkien",310)
book2 = Book("Harry Potter and The Philosopher's Stone","JK Rowling",223)
book3 = Book("The Lion","CS Lewis",223)

print(book1)
print(book1==book2) #everything is same
#print(book1==book2) # after adding __eq__ : fulfil inside then it is True
#print(book1 < book3)
print(book2 + book3)