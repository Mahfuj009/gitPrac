# membership operator = is used to test whether a value is in a
# sequence ( string , list, tuple,set, or dictionary)
#           1. in
#           2. not in

#string
word = "apple"
letter = input("Guess a letter in the secret word : ")
if letter in word:
    print(f"There is a {letter}")
else:
    print(f"{letter} was not found")
if letter not in word:
    print("Not found ")
else:
    print("Found")


#sets
students={"Spongebob","Patrick","Sandy"}

student = input("Enter the name of a student ")

if student in students : #similarly not im
    print(f"{student} is in this class")
else:
    print(f"{student} was not found")

grades={"sandy":"a",
        "patrick":"b",
        "spongebob":"c"}
student = input("Enter the name of the student ")
if student in grades:
    print(f"{student} has a grade : {grades[student]}")
else:
    print(f"{student} was not found ")

#example email
email="mahfuj@gmail.com"

if "@" in email and "." in email :
    print("Valid email")
else:
    print("Invalid email")















