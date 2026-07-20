employee_name = ["Revanth", "Sai", "Bomma", "Manav", "Rachna"]

def add_employee():
    new_employee = input("Enter the name of the new employee: ")
    if new_employee not in employee_name:
        employee_name.append(new_employee)
        print(f"Employee '{new_employee}' added successfully")
    else:
        print("Employee already exists")

def view_employees():
    print("\nEmployee List:")
    for index, name in enumerate(employee_name, start=1):
        print(f"{index}: {name}")

def search_employee():
    search_name = input("Enter the name of the employee to search: ")
    if search_name in employee_name:
        print(f"Employee '{search_name}' found")
        print(f"Index: {employee_name.index(search_name)}")
    else:
        print(f"Employee '{search_name}' not found")

while True:
    print("\n========== Employee Management System ==========")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        view_employees()
    elif choice == "3":
        search_employee()
    elif choice == "4":
        print("Thank you for using Employee Management System.")
        break
    else:
        print("Invalid choice! Please enter a number between 1 and 4.")