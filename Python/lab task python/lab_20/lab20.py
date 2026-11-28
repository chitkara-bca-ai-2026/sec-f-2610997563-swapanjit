print("============================================================")
print("           OFFICE DAILY LOG BOOK                            ")
print("============================================================")
import os
def display():
    if os.path.exists("daily_log.txt"):
        f=open("daily_log.txt",'r')
        display=f.read()
        f.close()
        return display
    else:
        print("daily_log.txt not found")
def append_entry(n):
    f=open("daily_log.txt",'a')
    f.write(n)
    f.close()
    print("New Log Added Successfully")
while True:
    print("Select an operation:")
    print("1. Add log Entry")
    print("2. Display Complete Log")
    print("3. Exit")
    choice=int(input("Enter your choice:"))
    if choice==1:
        log=input().strip()
        if log:
            print(append_entry(log))
            print("New Log Added Successfully")
    elif choice==2:
        print(display())        
    elif choice==3:
        print("THANK YOU FOR USING OFFICE DAILY LOG BOOK! ('_') ")
        break 
    else:
        print("INVALID CHOICE.")


        