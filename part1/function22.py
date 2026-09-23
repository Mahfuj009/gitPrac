#function

def happy_birthday(Name,age):
    print(f"Happy birthday {Name}")
    print(f'You are now {age}')

happy_birthday("Shifa",22)
happy_birthday("Shifa",22)

def display_invoice(username,amount,due_date):
    print(f"Hello {username}")
    print(f"Your bill of {amount:.2f} is due : {due_date} ")

display_invoice("Mahfuj",29,"01/02")
#return
def add(x,y):
    z = x+y
    return z
def substract(x,y):
    z=x-y
    return z
def multiply(x,y):
    z=x*y
    return z
def devide(x,y):
    z=x/y
    return z
print(add(2,3))
print(substract(5,3))
print(multiply(7,8))
print(devide(9,8))
#create a full name

def create_name(first,last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " +last
full_name= create_name("mahfuj","ahmed")
print(full_name)

