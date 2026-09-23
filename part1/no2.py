#Python weight converter
weight=float(input("Enter your weight "))
unit=input("unit ? (K,L)")
if unit=="L":
    weight=weight*1.5
    unit="Kg"
elif unit=="K":
    weight= weight*3
    unit="Ibs"
else:
    print(f"{unit} is not valid")
print(f'Your weight is {round(weight,3)} {unit}')


