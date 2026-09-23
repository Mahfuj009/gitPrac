#Python reading files (.txt, .json, .csv)

#Read jsonfile

import json

file_path = "C:/Users/mahfu/OneDrive/Desktop/output.json"

try:
    with open(file_path, "r") as file :
        content = json.load(file)
        print(content["name"])
except FileNotFoundError:
    print("That file was not found")
except PermissionError:
    print("you dont have permission to read this file")