
class Employee:
    def __init__(self):
        self.name = name
        self.posotion = posotion

    def get_info(self):
        return f"{self.name} = {self.posotion}"

    @staticmethod
    def is_valid_position(position):
        valid_posotion = ["Manager","Cashier","Cook","Janitor"]
        return position in valid_posotion

 print(Employee.is_valid_position("Cook"))