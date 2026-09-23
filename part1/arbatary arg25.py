#   *args = allow to pass multiple non key arguments
#   **kwargs = allows you to pass multiple keyword-arguments
#    * unpacking operator
#       1. positional 2. default 3.key word 4,arbitrary


#---------- *args -------------#
def add(*args):
    print(type(args))
    total=0
    for arg in args:
        total+=arg
    return total

print(add(1,2,3))

def display_name(*args):
    for arg in args:
        print(arg,end=" ")

display_name("Dr","Spongebob","harold","Squarepants")


#**kargs
print()
def print_address(**kargs):
    print(type(kargs))
    for value in kargs.values():
        print(value)
    for key in kargs.keys():
        print(key)
    for key, value in kargs.items():
        print(f"{key}: {value}")

print_address(street="ban",city="dhaka",state='lol',zip='5585')


#exercise

def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()
    for value in kwargs.values():
        print(value)
    for key in kwargs.keys():
        print(key)
    for key , value in kwargs.items():
        print(f"{key} : {value}")
    print(f"{kwargs.get('street')}")
    print(f"{kwargs.get('city')} : {kwargs.get('apt')}")
    if "apt" in kwargs:
        print("he has apt")
    else:
        print("He does not")
shipping_label("Dr",'spongebob','squarepants',
               street = "123 Fake St",
               apt = "100",
               city='dhaka'
               )













