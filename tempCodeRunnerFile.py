# PROJECT : CRUD OPERATION (FILE HANDLING SYSTEM)

from pathlib import Path
import os


# SHOW ALL FILES & FOLDERS
def readfileandfolder():
    try:
        p = Path('.')
        items = list(p.rglob('*'))

        print("\nAVAILABLE FILES & FOLDERS:\n")

        for index, file in enumerate(items):
            print(f'{index + 1} - {file}')

    except Exception as e:
        print(e)


# CREATE FILE
def create_file():
    try:
        readfileandfolder()

        file_name = input('\nEnter name of your file: ')
        p = Path(file_name)

        if p.exists():
            print('FILE ALREADY EXISTS!')

        else:
            with open(file_name, 'w') as file:
                content = input('Enter your file content: ')
                file.write(content)

            print('FILE CREATED SUCCESSFULLY!')

    except Exception as e:
        print(e)


# READ FILE
def read_file():
    try:
        readfileandfolder()

        file_name = input('\nEnter your file name: ')
        p = Path(file_name)

        if p.exists():

            with open(file_name, 'r') as file:
                print("\n===== FILE CONTENT =====\n")
                print(file.read())

        else:
            print('FILE NOT FOUND!')

    except Exception as e:
        print(e)


# UPDATE FILE
def update_file():
    try:
        readfileandfolder()

        file_name = input('\nEnter name of your file: ')
        p = Path(file_name)

        if p.exists():

            print('\nPress 1 to overwrite the content')
            print('Press 2 to append new content')

            option = int(input('Enter your choice: '))

            # OVERWRITE
            if option == 1:

                with open(file_name, 'w') as file:
                    content = input('Enter your content: ')
                    file.write(content)

                print('CONTENT OVERWRITTEN SUCCESSFULLY!')

            # APPEND
            elif option == 2:

                with open(file_name, 'a') as file:
                    content = input('Enter your content: ')
                    file.write(content)

                print('CONTENT APPENDED SUCCESSFULLY!')

            else:
                print("INVALID INPUT!")

        else:
            print('FILE DOES NOT EXIST!')

    except Exception as e:
        print(e)


# DELETE FILE
def deleting_file():
    try:
        readfileandfolder()

        file_name = input('\nEnter name of your file: ')
        p = Path(file_name)

        if p.exists():

            os.remove(p)

            print("FILE DELETED SUCCESSFULLY!")

        else:
            print('FILE DOES NOT EXIST!')

    except Exception as e:
        print(e)


# RENAME FILE
def rename_file():
    try:
        readfileandfolder()

        file_name = input("\nEnter name of your file: ")
        p = Path(file_name)

        if p.exists():

            new_file = input("Enter new name of your file: ")

            p.rename(new_file)

            print('FILE RENAMED SUCCESSFULLY!')

        else:
            print('FILE NOT FOUND!')

    except Exception as e:
        print(e)

## creating folder

def creating_folder():
    readfileandfolder()
    folder_name = input('Enter name of your folder: ')
    p = Path(folder_name)
    if p.exists():
        
        print('FOLDER ALREADY EXISTS!')
    else:
        p.mkdir()
        print('FOLDER CREATED!')


def delete_folder():
    readfileandfolder()
    folder_name = input('Enter name of your folder: ')
    p = Path(folder_name)
    if p.exists():
        
        p.rmdir()
        print('FOLDER DELETED!')

    else:
        print('FOLDER NOT FOUND!')



def create_file_in_folder():
    folder_name = input('Enter name of your folder: ')
    file_name = ('Enter name of your file: ')
    p = Path(folder_name/file_name)
    if p.exists():
        print('FILE ALREADY EXISTS! ')
    
    else:
        print('Folder not found')



# MAIN PROGRAM
while True:

    print("\n========== FILE HANDLING SYSTEM ==========")
    print("Press 1 for creating a file")
    print("Press 2 for reading the file")
    print("Press 3 for updating the file")
    print("Press 4 for deleting the file")
    print("Press 5 for renaming the file")
    print("press 6 for creating a folder")
    print("press 7 for deleting a folder")
    print("Press 0 for exiting...")

    try:
        option = int(input("\nEnter your choice: "))

        # CREATE
        if option == 1:
            create_file()

        # READ
        if option == 2:
            read_file()

        # UPDATE
        if option == 3:
            update_file()

        # DELETE
        if option == 4:
            deleting_file()

        # RENAME
        if option == 5:
            rename_file()


        if option == 6:
            creating_folder()
        
        if option == 7:
            deleting_folder()
        # EXIT
        if option == 0:
            print("PROGRAM CLOSED!")
            break

        else:
            print("INVALID CHOICE!")

    except ValueError:
        print("PLEASE ENTER ONLY NUMBERS!")