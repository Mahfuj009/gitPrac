#Concession Stand program

menu = { "Pizza":12.00,
         "Chicken Fry":24.50,
         "Rice":4.57,
         "Burger":8.8
}
total=0
cart=[]
print("--------------MENU---------------")
for key, value in menu.items():
    print(f"{key}: ${value:.2f}")
print("----------------------------------")
while True:
    food=input("Select an item (q to quit) ").title()
    if food=="Q":
        break
    elif menu.get(food) is not None: #is not none ( not necessary as True False is indicated)
        cart.append(food)
print("--------------------------------------")
for food in cart :
    total+=menu.get(food)
    print(food,end=" ")
print()
print(f"Your total is ${total}")