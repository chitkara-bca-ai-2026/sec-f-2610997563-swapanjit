print("==============================================================")
print("             STUDENT NOTES MANAGEMENT SYSTEM                  ")
print("==============================================================")
import os
def save(n):
    f=open("student.txt",'w')
    f.write(n)
    f.close()
    print("Notes saved successfully!!")
def load():
    if os.path.exists("student.txt"):
        f=open("student.txt",'r')
        note=f.read()
        f.close()
        return note
    else:
        return "No saved Notes Found"
while True:
    print("Select an option:")
    print("1. Write/Save Notes")
    print("2. View Saved Notes")
    print("3. Exit")
    choice=int(input("Enter your choice: "))
    if choice==1:
        note=input("Enter your note: ")
        print("Saved Notes")
        save(note) 
    elif choice==2:
        print(load()) 
    elif choice==3:
        print("THANK YOU FOR USING STUDENT NOTES MANAGMENT SYSTEM!!")
        break
    else:
        print("INVALID CHOICE.")       
    