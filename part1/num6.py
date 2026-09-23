#validate user input

username=input("Enter a user name: ")
if len(username) > 12 :
    print("user name must not be more than 12 characters")
elif not username.find(" ")==-1:
    print("Your user name can not contain spaces")
elif not username.isalpha():
    print("Your username can not contain number")
else:
    print(f"Welcome!\nYour username is {username}")