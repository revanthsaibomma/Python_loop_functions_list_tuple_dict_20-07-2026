# Problem Statement: Employee Project Management System (Tuple + List) 
# Objective
# Develop a Python menu-driven application to manage employee project information using Tuples and Lists.
# •	Use a tuple to store employee details (immutable data). 
# •	Inside the tuple, use a list to store the projects assigned to that employee (mutable data). 
# This problem helps learners understand that while tuples cannot be modified, they can contain mutable objects like lists, whose contents can be updated.
# ________________________________________
# Data Structure
# Store each employee in the following format:
# (
#     Employee_ID,
#     Employee_Name,
#     Department,
#     [Project_List]
# )
# Example
# employee = (
#     101,
#     "Gaurav Joshi",
#     "AI Developer",
#     ["Payroll System", "HR Portal"]
# )
# ________________________________________
# Menu Operations
# 1. View Employee Details
# Display:
# •	Employee ID 
# •	Employee Name 
# •	Department 
# •	Assigned Projects 
# ________________________________________
# 2. Add New Project
# Ask the user for a project name and add it to the employee's project list.
# Example:
# Enter Project Name:
# AI Recruitment System
# Output:
# Project added successfully.
# ________________________________________
# 3. Remove a Project
# Allow the user to remove a project from the list.
# Example:
# Enter Project Name:
# HR Portal
# Output:
# Project removed successfully.
# If the project does not exist:
# Project not found.
# ________________________________________
# 4. Search a Project
# Ask the user for a project name.
# Display whether the employee is working on that project.
# Example:
# Enter Project Name:
# Payroll System
# Output:
# Project Assigned.
# Otherwise
# Project Not Assigned.
# ________________________________________
# 5. Display Total Number of Projects
# Count the projects assigned to the employee.
# Example Output
# Total Projects : 4
# ________________________________________
# 6. Display Projects Alphabetically
# Sort and display the project list without changing the employee tuple.
# Example Output
# AI Recruitment
# Attendance System
# Payroll System
# Website Portal
# ________________________________________
# 7. Exit
# Terminate the application.

employees = []

while True:

    print("\n========== Employee Project Management System ==========")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Assign a New Project")
    print("4. Remove a Project")
    print("5. Search Employee")
    print("6. Display Employees Working on Multiple Projects")
    print("7. Display Department-wise Employee Count")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        emp_id = int(input("Enter Employee ID: "))

        duplicate = False

        for emp in employees:
            if emp[0] == emp_id:
                duplicate = True
                break

        if duplicate:
            print("Employee ID already exists.")

        else:

            name = input("Enter Employee Name: ")
            department = input("Enter Department: ")

            n = int(input("Enter Number of Projects: "))

            projects = []

            for i in range(n):
                project = input("Enter Project Name: ")
                projects.append(project)

            employee = (emp_id, name, department, projects)

            employees.append(employee)

            print("Employee added successfully.")

    elif choice == 2:

        if len(employees) == 0:
            print("No employee records found.")

        else:

            for emp in employees:

                print("\nEmployee ID :", emp[0])
                print("Name        :", emp[1])
                print("Department  :", emp[2])

                if len(emp[3]) == 0:
                    print("Projects    : No Projects Assigned")
                else:
                    print("Projects    :", ", ".join(emp[3]))

                print("---------------------------------------")

    elif choice == 3:

        emp_id = int(input("Enter Employee ID: "))

        found = False

        for emp in employees:

            if emp[0] == emp_id:

                found = True

                project = input("Enter New Project Name: ")

                if project in emp[3]:
                    print("Project already assigned.")
                else:
                    emp[3].append(project)
                    print("Project assigned successfully.")

                break

        if not found:
            print("Employee not found.")

    elif choice == 4:

        emp_id = int(input("Enter Employee ID: "))

        found = False

        for emp in employees:

            if emp[0] == emp_id:

                found = True

                project = input("Enter Project Name: ")

                if project in emp[3]:
                    emp[3].remove(project)
                    print("Project removed successfully.")
                else:
                    print("Project not found.")

                break

        if not found:
            print("Employee not found.")

    elif choice == 5:

        emp_id = int(input("Enter Employee ID: "))

        found = False

        for emp in employees:

            if emp[0] == emp_id:

                found = True

                print("\nEmployee ID :", emp[0])
                print("Name        :", emp[1])
                print("Department  :", emp[2])

                if len(emp[3]) == 0:
                    print("Projects    : No Projects Assigned")
                else:
                    print("Projects    :", ", ".join(emp[3]))

                break

        if not found:
            print("Employee not found.")

    elif choice == 6:

        found = False

        for emp in employees:

            if len(emp[3]) > 2:

                found = True

                print("\nEmployee Name :", emp[1])
                print("Projects :", len(emp[3]))

        if not found:
            print("No employee is working on more than two projects.")

    elif choice == 7:

        if len(employees) == 0:
            print("No employee records found.")

        else:

            departments = []

            for emp in employees:

                if emp[2] not in departments:
                    departments.append(emp[2])

            print()

            for dept in departments:

                count = 0

                for emp in employees:

                    if emp[2] == dept:
                        count += 1

                print(dept, ":", count)

    elif choice == 8:

        print("Thank you for using Employee Project Management System.")
        break
    else:

        print("Invalid choice. Please enter a number between 1 and 8.")