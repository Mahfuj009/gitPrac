#dwcorator = a function that extends the behavior of another function


#           @add_sprinkles
#           @get_ice_cream("vanilla")


def add_sprinkles(func):
    def wrapper(*args,**kwargs):
        print("You add sprinkles")
        func(*args,**kwargs)
    return wrapper

def add_fundge(func):
    def wrapper(*args,**kwargs):
        print("You add fundge")
        func(*args,**kwargs)
    return wrapper

@add_sprinkles
@add_fundge
def get_ice_cream(flavour):
    print(f"Here is your ice {flavour} cream ")


get_ice_cream("vanilla")
