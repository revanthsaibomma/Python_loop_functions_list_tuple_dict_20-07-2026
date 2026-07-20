employees = (
    (101, "Revanth Sai", "Python"),
    (102, "Manav Rachna", "Java"),
    (103, "Rahul Sharma", "Testing"),
    (104, "Priya Singh", "HR")
)

def display_employees():
    print("\nEmployee List:")
    print("-" * 40)
    print("ID\tName\t\t\tDepartment")
    print("-" * 40)
    for emp in employees:
        print(f"{emp[0]}\t{emp[1]}\t{emp[2]}")


def search_employee():
    search_name = input("Enter employee name to search: ")

    for emp in employees:
        if emp[1].lower() == search_name.lower():
            print("\nEmployee Found")
            print(f"ID         : {emp[0]}")
            print(f"Name       : {emp[1]}")
            print(f"Department : {emp[2]}")
            return

    print("Employee not found.")


def insert_employee():
    global employees

    emp_id = int(input("Enter Employee ID: "))
    name = input("Enter Employee Name: ")
    dept = input("Enter Department: ")

    # Check duplicate ID or Name
    for emp in employees:
        if emp[0] == emp_id:
            print("Employee ID already exists.")
            return
        if emp[1].lower() == name.lower():
            print("Employee Name already exists.")
            return

    index = int(input("Enter position to insert (0 to {}): ".format(len(employees))))

    if index < 0 or index > len(employees):
        print("Invalid Index")
        return

    new_employee = (emp_id, name, dept)

    employees = employees[:index] + (new_employee,) + employees[index:]

    print("Employee inserted successfully.")


while True:
    print("\n========== Employee Management System ==========")
    print("1. View Employees")
    print("2. Search Employee")
    print("3. Insert Employee")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_employees()

    elif choice == "2":
        search_employee()

    elif choice == "3":
        insert_employee()

    elif choice == "4":
        print("Thank you for using Employee Management System.")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 4.")