#dictionary=a collection of pairs,ordered changeable,no duplicates

capitals={'usa':"Washington D.C","Bangladesh":"Dhaka","India":"New Delhi"}

#print(dir(capitals))
#print(help(capitals))
print(capitals.get("Bangladesh"))

if capitals.get("Japan"):
    print("Japan exist")
else:
    print("Japan does not exist")
capitals.update({"Germany":"Berlin"})
print(capitals)
capitals.update({"usa":"Newyork"})
print(capitals)
capitals.pop("India")
print(capitals)
#capitals.clear()
#print(capitals)

keys=capitals.keys()
print(keys)
for key in keys:
    print(key)

values = capitals.values()
print(values)
for value in values:
    print(value)

items=capitals.items()
print(items)
for key,value in capitals.items():
    print(f"{key} : {value}")
