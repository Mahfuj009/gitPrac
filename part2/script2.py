
#print(__name__)

#--------------2nd----------------
#from script1 import *
#print(__name__)
#------------------3rd---------------

# from script1 import *

#--------------4th--------------------

from script1 import *
print ("This is script--- 2")

favourite_food("sushi")
favourite_drink("Milk")


def main():
    print("This is script 2")

    favourite_food("sushi")
    favourite_drink("Milk")

if __name__ == '__main__':
    main()