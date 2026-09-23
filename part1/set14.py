#unordered, only adding and removing,no duplicate
fruits = {"apple","orange","banana","coconut"}
fruits.remove("apple")
print(fruits)
fruits.add('pineapple')
print(fruits)
fruits.pop()
#fruits.clear
print(fruits)
#tuple = ordered, unchangeable,duplicate okay, faster
fruits=("apple","orange","banana","coconut","coconut")
print(fruits.index("coconut"))
print(fruits.count("coconut"))
for fruit in fruits:
    print(fruit)
