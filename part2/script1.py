#if__name__==__main__:(This script can be imported or run standalone
# Functions and classes in this module can be reused without the main block of code executing
# Good practice ( code is modular,
#               helps readability
#                leaves no global variable
#                avoid unintended execution

#               Ex. library = import library for functionality
#               when running library directly, display a help page
#----------------------------------------------------------------------------------------------------

print(dir())
from script2 import *
print(__name__)

#--------------2nd--------------
#print(__name__)

#------------3rd-----------------

#def favourite_food(food):
 #   print(f"Your favourite food is {food}")
#def main():
 #   print("This is script1")
  #  favourite_food("pizza")
   # print("Goodbye")

#if __name__ == '__main__': # if deleted same result running from script2
 #   main()

 #--------------------4th----------------------

def favourite_food(food):
    print(f"Your favourite food is {food}")
def favourite_drink(drink):
    print(f"Your favourite drink is {drink}")
    print("Goodbye")

