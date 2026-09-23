#Iterable = an object/collection that can return its elements one at a time
#           allowing it to be iterated in a loop
#lists are iterable
numbers=[1,2,3,4,5,6]
for number in reversed(numbers):
    print(number,end=" _ ")
print()

#Tumples are iterable
numbers=(1,2,3,4,5,6)
for number in reversed(numbers):
    print(number,end=" _ ")
print()

#Sets are iterable but not reversable
numbers={"apple","banana","coconut","mango"}
for number in (numbers):
   print(number,end=" _ ")
print()

#string are iterable
name="Mahfuj Ahmed"
for character in name:
    print(character,end=" ")

#dictionary
my_dictionary = {"a":1,"b":2}
for key in my_dictionary:
    print(key)
for value in my_dictionary.values():
    print(value)
for key , value in my_dictionary.items():
    print(f"{key}: {value}")
for key in my_dictionary.keys():
    print(key)