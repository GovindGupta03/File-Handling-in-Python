from pathlib import Path
import os

def readfileandfolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i,items in enumerate(items):
        print(f"{i+1} : {items}")

def createfile():
    try:
        readfileandfolder()
        name = input("Please tell your file name :- ")
        p = Path(name)
        if not p.exists():
            with open(p,"w") as fs:
                data = input("What you want to write in this file :-\n") 
                fs.write(data)
            print("FILE CREATED SUCCESSFULLY")
        else:
            print("This file alredy exists")

    except Exception as err:
        print(f"An error occured as {err}")

def readfile():
    try:
        readfileandfolder()
        name = input("Which file you want to read :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(p,'r') as fs:
                data = fs.read()
                print(data)
            print("File readed successfully")
        else:
            print("The file does not exist")

    except Exception as err:
        print(f"An error occured as {err}")

def updatefile():
    try:
        readfileandfolder()
        name = input("Which file you want to update :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("Press 1 for changing the name of your file :- ")
            print("Press 2 for overwriting the data of your file :- ")
            print("Press 3 for appending the content in your file :- ")

            res = int(input("please tell your response :- "))

            if(res == 1):
                name2 = input("Tell your new file name :-")
                p2 = Path(name2)
                p.rename(p2)
                print("File renamed successfully")

            elif(res == 2):
                with open(p,'w') as fs:
                    data = input("Enter new data you want to overwrite :-")
                    fs.write(data)
                print("File updated successfully")

            elif(res == 3):
                with open(p,'a') as fs:
                    data = input("Enter new data you want to append :-")
                    fs.write(" " + data)
                print("File updated successfully") 

            else:
                print("Invalid choice") 
                    
        else:
            print("The file does not exist")

    except Exception as err:
        print(f"An error occured as {err}")

def deletefile():
    try:
        readfileandfolder()
        name = input("Which file you want to delete :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            os.remove(p)
            print("File deleting successfully")
        else:
            print("The file does not exist")

    except Exception as err:
        print(f"An error occured as {err}")

print("Press 1 for creating a file")
print("Press 2 for reading a file")
print("Press 3 for updating a file")
print("Press 4 for deletion a file")

choice = int(input("please tell your response :- "))

if(choice == 1):
    createfile()
elif(choice == 2):
    readfile()   
elif(choice == 3):
    updatefile()
elif(choice == 4):
    deletefile()
else:
    print("Invalid choice")         