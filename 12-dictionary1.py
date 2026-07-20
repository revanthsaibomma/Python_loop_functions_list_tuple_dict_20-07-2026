universities = {}
student_records = {}

def add_university():
    university_name = input("Enter University Name: ")

    if university_name in universities:
        print("University already exists.")
    else:
        universities[university_name] = {}
        print("University added successfully.")

def view_universities():
    if not universities:
        print("No universities available.")
    else:
        print("\nUniversities:")
        for university in universities:
            print("-", university)


def add_student():
    university_name = input("Enter University Name: ")

    if university_name not in universities:
        print("University not found.")
        return

    student_id = input("Enter Student ID: ")

    if student_id in universities[university_name]:
        print("Student ID already exists in University.")
        return

    if student_id in student_records:
        print("Student ID already exists.")
        return

    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    department = input("Enter Department: ")

    student = {
        "Name": name,
        "Age": age,
        "Department": department
    }

    universities[university_name][student_id] = student

    student_records[student_id] = {
        "University": university_name,
        "Name": name,
        "Age": age,
        "Department": department
    }

    print("Student added successfully.")

def view_students():
    if not student_records:
        print("No student records.")
        return

    print("\nStudent Records:")
    for sid, details in student_records.items():
        print(f"\nStudent ID : {sid}")
        for key, value in details.items():
            print(f"{key}: {value}")

while True:
    print("\n===== UNIVERSITY MANAGEMENT SYSTEM =====")
    print("1. Add University")
    print("2. View Universities")
    print("3. Add Student")
    print("4. View Students")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_university()

    elif choice == "2":
        view_universities()

    elif choice == "3":
        add_student()

    elif choice == "4":
        view_students()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid choice.")