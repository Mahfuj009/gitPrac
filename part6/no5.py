#Python writing files (.txt, .json, .csv)

import json
import csv

employees = [["Name","Age","Job"],
            ["Spongebob",30,"cook"],
            ["Sandy",27,"Scientist"]]

file_path = "C:/Users/mahfu/OneDrive/Desktop/output.csv"

try:
    with open(file_path,"w", newline="") as file:
        writer = csv.writer(file)
        for row in employees:
            writer.writerow(row)
        print(f"csvfile {file_path} was created")

except FileExistsError:
    print("That file already exist")