#while loop

name=input("Enter your name")

while name=="":
    print("You did not enter your name")
    name=input("Enter your name : ")
print(f"Welcome {name}")

age=int(input("Enter your age"))

while age<0:
    age=int(input("Enter a valid age : "))
print(f"Your age is {age}")

game=input("Enter your favourite game : (q to quit) ")
while not game=="q":
    print(f"You like {game}")
    game=input("Enter another game you like (q to quit) ")
print("tata")

num=int(input("Enter a number between 1-10: "))
while num<1 or num>10:
    num=int(input("Your number is not valid\nEnter a valid number: "))

print(f"your number is {num}")