# Project Title

print("============================================")
print("        Student Management System")
print("============================================")

import json
import os

FILE_NAME = "students.json"

# -----------Load Student----------------------

def load_students():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as file:
            json.dump([], file)

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

# ---------------Save Student-------------------

def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

students = load_students()  #List


# --------------Add Student-------------------
def add_student():
    id = int(input("Enter Student ID: "))
    name = input("Enter the Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter the course: ")
    phone = int(input("Enter the Number: "))

    # Create Dictionary
    student = {
        "ID": id,
        "Name": name,
        "Age": age,
        "Course": course,
        "PhoneNo.": phone
    }

    students.append(student)
    save_students(students)
    print("\nStudent Added Successfully!")

# ------------View Student----------------

def view_student():
    if len(students)==0:
        print("\nStudent Not found!")
        return

    print("---------------------------------------------------------------------------------")
    print(f"{'ID':<8}{'Name':<20}{'Age':<8}{'Course':<15}{'PhoneNo.':<15}")
    print("---------------------------------------------------------------------------------")

    for student in students:
        print(f"{student['ID']:<8}{student['Name']:<20}{student['Age']:<8}{student['Course']:<15}{student['PhoneNo.']:<15}")

    print("---------------------------------------------------------------------------------")    


# --------------------Seach Student----------------------

def search_student():
    student_id = int(input("Enter Student ID: "))
    for student in students:
        if student["ID"] == student_id:
            print("\n Student Found!")

            print("\n------------------------------\n")
            print("ID: ", student["ID"])
            print("Name: ", student["Name"])
            print("Age: ", student["Age"])
            print("Course: ", student["Course"])
            print("PhoneNo.: ", student["PhoneNo."])
            print("\n------------------------------\n")
            return

    print("Student Not found!")

# ------------Update Student---------------

def update_student():
    student_id = int(input("Enter Student ID: "))
    for student in students:
        if student["ID"] == student_id:
            student["Name"] = input("Enter name: ")
            student["Age"] = int(input("Enter the age: "))
            student["Course"] = input("Enter  Course: ")
            student["PhoneNo."] = int(input("Enter the number: "))
            save_students(students)
            print("\n Student Upadated Successfully!\n")
            return

    print("Student Not Found!")

# --------------Delete Student---------------

def delete_student():
    student_id = int(input("Enter Student ID: "))
    for student in students:
        if student["ID"] == student_id:
            students.remove(student)
            print("\nStudent Delete Successfully!\n")
            save_students(students)
            return

    print("Student not found!")

# =============MENU==================


while True:

    print("\n================MENU==================\n")

    print("\n1.Add Student")
    print("\n2.View Student")
    print("\n3.Search Student")
    print("\n4.Update Student")
    print("\n5.Delete Student")
    print("\n6.Exit")

    choice = int(input("Enter your choice(1-6): "))

    if choice == 1:
        add_student()
    elif choice == 2:
        view_student()
    elif choice == 3:
        search_student()
    elif choice == 4:
        update_student()
    elif choice == 5:
        delete_student()
    elif choice == 6:
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")


        