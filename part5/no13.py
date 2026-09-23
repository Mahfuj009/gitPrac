#Staic method  = a method that belong to class rather than any object from that class
#                   ( general utility functions)
#Instance method = best for operations on instance of the class (objects)
#Static method = Best for utility functions that do not need access to that class data



class Employee :

    def __init__(self,name,position):
        self.name = name
        self.position= position

    def get_info(self):
        return f"{self.name} = {self.position}"

    @staticmethod                           #static
    def is_valid_position(position):
        valid_positions = {"Manager","Cashier","Cook","Janitor"}
        return position in valid_positions

print(Employee.is_valid_position("Cook")) #static method

employee1 = Employee("Eugune","Manager")
employee2 = Employee("Squidward","Cashier")
employee3 = Employee("Sponebob","Cook")

print(employee1.get_info()) #instance method
print(employee2.get_info())
print(employee3.get_info())
