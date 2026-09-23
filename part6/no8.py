#Python reading files (.txt, .json, .csv)

#Read csv

import csv

file_path = "C:/Users/mahfu/OneDrive/Desktop/output.csv"

try:
    with open(file_path, "r") as file :
        content = csv.reader(file)
        for line in content:

            print(line[0])
except FileNotFoundError:
    print("That file was not found")
except PermissionError:
    print("you dont have permission to read this file")