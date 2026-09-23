#Python writing files (.txt, .json, .csv)


employees = ["Eugene","Squidward","Spongebob","Patrick"]

file_path = "C:/Users/mahfu/OneDrive/Desktop/output.txt"

try:
    with open(file_path,"w") as file:
        for employee in employees:
            file.write(employee + " ")
        print(f"txt file {file_path} was created ")

except FileExistsError:
    print("That file already exist")
