
for y in range(3):
    for x in range(1,10):
       print(x,end="")
    print()

 #making rectangle

rows=int(input("Enter the number of rows "))
columns=int(input("Enter the number of columns "))
symbol=input("Enter the symbol ")
for a in range(rows):
    for b in range(columns):
        print(symbol,end="")
    print()