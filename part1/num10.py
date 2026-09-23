#for loop


for x in reversed(range(1,11)):
    print(x, end="")
print()

crdit_number= "43514888888"

for y in crdit_number:
    if y =='8':
        continue
    else:
        print(y,end=" ")