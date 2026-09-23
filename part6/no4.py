#Python writing files (.txt, .json, .csv)

import json
employee = {
    "name": "Spongebob",
    "age" : 30,
    "job": "cook"
}

file_path = "C:/Users/mahfu/OneDrive/Desktop/output.json"

try:
    with open(file_path,"w") as file:
        json.dump(employee ,file, indent=4)
        print(f"jsonfile file {file_path} was created ")

except FileExistsError:
    print("That file already exist")