# CRUD operation project

students = {}

def add_student():
    name = input("Enter your name:")
    marks = int(input("Enter your marks:"))
    students[name] = marks
    print("Student added successfully!")

def view_student():
    for name , marks in students.item():
        print(name,  ":", marks)

def update_student():
    name = input("Enter student name: ")
    if name in students:
        marks = int (input("Enter new marks: "))
        students [name] = marks
        print ("Student updated!")
    else:
        print("Student not found!")

def delete_student():
    name = input("Enter your name:")
    if name in students:
        del students[name]
        print("Student deleted!")
    else:
        print("Student not found!")



while True:
    print("\n1. Add Student")
    print("2. View student")
    print("3. Update student")
    print("4. Delete student")
    print("5. Exit")

    choice = input ("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2" :
        view_student()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Good Bye")
        break
    else:
        ("Invalid choice!")