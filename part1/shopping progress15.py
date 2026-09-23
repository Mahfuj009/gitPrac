#shopping cart progress

foods=[]
prices=[]
total=0

while True :
    food=input("Enter the name of food you want to buy or q to exit ")
    if food.lower()=='q':
        break
    else:
        price = float(input(f"Enter the price of a {food} : $"))
        foods.append(food)
        prices.append(price)
print("-----Your Cart-----")
for price in prices:
    total +=price                 #total=total+price
for food in foods:
    print(food,end=" ")
print()
print(f"Your total is {total} $")

