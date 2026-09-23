
def get_student2():
    name = input("Name: ")
    house = input("House: ")
    return {"name":name,"house":house }

def main():
    student = get_student2()
    if student["name"] == "padma":
        student["house"] = "Newyork"
    print(f"{student['name']} from {student['house']}")
main()



def get_student():
    student={}
    student["name"] = input("Name: ")
    student["house"] = input("House: ")
    return student  #dictionary

student= get_student()
print(f"{student['name']} from {student['house']}") #single coat inside double coat



def student1():
    return input("Name: ")
name = student1()
print(name)

def teacher1():
    name = input("Name : ")
    house = input("House : ")
    return  name, house          #returning tuple

name,house = teacher1()
print(f"Name : {name} House : {house}")

def teacher1():
    name = input("Name : ")
    house = input("House : ")
    return  (name, house)          #returning tuple

teacher =teacher1()
print(f"Name: {teacher[0]} House: {house}")

def teacher2():
    mame = input("Name: ")
    house = input("house: ")
    return [name,house]            #returning changeable list

teacher= teacher2()
teacher[0]='nothing'
print(f"House:{teacher[0]} House:{teacher[1]}")

