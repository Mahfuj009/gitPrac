# exception handling


try:

    number = int ( input("enter a number "))
    print (1/number)
except ZeroDivisionError:
    print("You can not divide by Zero ")
except ValueError:
    print("Enter a number")

#except Exception:
 #   print("Something went wrong")

finally:
    print("Do sum cleanup here")