# Python writing files (.txt, .json, .csv)


txt_data ="I like pizza"

file_path = "C:/Users/mahfu/OneDrive/Desktop/output.txt"

try:
    with open(file_path,"x") as file: #w .. write
        file.write(txt_data)
        print(f"txt file {file_path} was created")
except FileExistsError:
    print("That file already exists")
