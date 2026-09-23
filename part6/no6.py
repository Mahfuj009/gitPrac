#Python reading files (.txt, .json, .csv)

#read txt
file_path = "C:/Users/mahfu/OneDrive/Desktop/output.txt"

try:
    with open(file_path, "r") as file :
        content = file.read()
        print(content)
except FileNotFoundError:
    print("That file was not found")
except PermissionError:
    print("you dont have permission to read this file")
