# Student Record Management System

# list to store all student records
students = []


#function to add student
def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    branch = input("Enter branch: ")
    marks = input("Enter marks: ")

    student = {
        "name": name,
        "roll": roll,
        "branch": branch,
        "marks": marks
    }
    students.append(student)
    print("Student added successfully!")


# function to show all students
def display_students():
    if len(students) == 0:
        print("No records found.")
        return

    print("\n----- All Student Records -----")
    for s in students:
        print("Name   :", s["name"])
        print("Roll   :", s["roll"])
        print("Branch :", s["branch"])
        print("Marks  :", s["marks"])
        print("-------------------------------")


# function to search a student by name
def search_student():
    name = input("Enter name to search: ")
    found = False

    for s in students:
        if s["name"].lower() == name.lower():
            print("\nStudent found!")
            print("Name   :", s["name"])
            print("Roll   :", s["roll"])
            print("Branch :", s["branch"])
            print("Marks  :", s["marks"])
            found = True

    if not found:
        print("Student not found.")


# function to delete a student
def delete_student():
    name = input("Enter name to delete: ")

    for s in students:
        if s["name"].lower() == name.lower():
            students.remove(s)
            print("Record deleted successfully!")
            return

    print("Student not found.")


# main menu
while True:
    print("\n===== Student Record Management System =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice, please try again.")