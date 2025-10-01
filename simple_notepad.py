import os
import glob

# Boilerplate to list instructions
def show_instructions():
    print("\n-----Options-----\n")
    print("1 - Create a new file")
    print("2 - List the names of all files")
    print("3 - Read notes from a file")
    print("4 - Write a note to a file")
    print("5 - Delete a file")
    print("6 - Exit")

# Scans for existing text files upon running the program
# and sends them to be initialized if they exist
def scan_for_files():
    files = glob.glob("*.txt")
    for file in files:
        add_file_to_dict(file)

# Adds the given file name as a value in the file dictionary
def add_file_to_dict(file_name: str):
    with open(file_name, "a+") as new_file:
        pass
    file_dict[len(file_dict) + 1] = file_name

# Selects a given file from user input
def select_file(usage: str):
    print_file_names()
    try:
        selection = input(f"\nSelect the number of the file you would to {usage}, or leave empty to cancel: ")
        if selection == "":
            print("Cancelled")
            return False
        else:
            selection = int(selection)
    except ValueError:
        print("Invalid Input")
    for key, value in file_dict.items():
        if selection == key:
            return value
    print("Invalid Input")

# Creates a file based on the name given by the user
def create_file(raw_name: str):
    file_name = raw_name + ".txt"
    add_file_to_dict(file_name)
    print(f'File "{file_name}" created successfully!')

# Prints all file names
def print_file_names():
    print("\nList of files:")
    if len(file_dict) > 0:
        for key, value in file_dict.items():
            print(f"{key} - {value}")
    else:
        print("No txt files exist in the current directory")

# Prints all notes from a file
def read_file():
    file_name = select_file("read from")
    if file_name == False:
        return
    print("----Start of file----")
    with open(file_name) as file:
        for line in file:
            print(line.strip())
    print("-----End of file-----")

# Adds a line or lines to a file
def write_file():
    file_name = select_file("write to")
    if file_name == False:
        return
    print(f"Enter your notes for {file_name} below, or leave empty to finish")
    with open(file_name, "a") as file:
        while True:
            new_entry = input("Enter note: ")
            if new_entry == "":
                return
            file.write(f"{new_entry}\n")
            print("Note added successfully!")

# Deletes a file
def delete_file():
    file_name = select_file("delete")
    if file_name == False:
        return
    print(f'Are you certain you want to delete {file_name}? If so, type "yes" below:')
    confirmation = input("Enter here: ")
    if confirmation.lower() == "yes":
        if os.path.exists(file_name):
            os.remove(file_name)
            print(f"File {file_name} deleted successfully!")
            file_dict.clear()
            scan_for_files()
        else:
            print("Error - File does not exist")
    else:
        print("Deletion cancelled")



# Dictionary containing the names of all txt files in the directory
file_dict = {}
scan_for_files()

# While loop to run the program
while True:
    show_instructions()
    user_input = input("\nSelect an option: ")
    match user_input:
        case "1":
            create_file(input("Name of file without extension: "))
        case "2":
            print_file_names()
        case "3":
            read_file()
        case "4":
            write_file()
        case "5":
            delete_file()
        case "6":
            break
        case _:
            print("Invalid Input")
