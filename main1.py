from pathlib import Path


def fileandfolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i,items in enumerate(items):
        print(f"{i+1} : {items}")

def createfile():
    try:
        fileandfolder()
        name = input("Please tell your file name :-")
        p = Path(name)
        if not p.exists():
            with open(p,"w") as fs:
                data = input("what you want to write in this file:-")
                fs.write(data)
            print(F"FILE CREATED SUCCESSFULLY")
        else:
            print("this file is already created")    
    except Exception as err:
        print(f"An error occured as {err}")  


def readfile():
    try:
        fileandfolder()
        name = input("which file you want to read:-")
        p = Path(name) #if exists that will be returned ,if not exist then it will be created
        if p.exists() and p.is_file():
            with open(p,'r') as fs:
                data = fs.read()
                print(data)
            print("Readed Successfully")
        else:
            print("the file doesn't exist's") 
    except Exception as err:
        print(f"An error occured as {err}")           

def updatefile():
    fileandfolder()
    name = input("tell me which file you want to update :- ")
    p = Path(name) 
    if p.exists() and p.is_file():
        print("press 1 for changing the name of your file")
        print("press 2 for overriding the data of your file")
        print("press 3 for appending the content in your file")


print("press 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deletion a file")


check  = int(input("please tell your response:- ")) 


if check == 1:
    createfile()
if check == 2:
    readfile()  
if check == 3:
    updatefile()