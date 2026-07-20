# Problem Statement: Office Visitor Management System (Using Python List)
# Scenario
# You are working as a Python Developer in an IT organization. The Security Department wants a simple application to maintain the list of visitors entering the office every day.
# Since this is a prototype application, do not use a database or file handling. Store all visitor names in a Python List.
# Develop a menu-driven application to manage daily visitor records.
# ________________________________________
# Functional Requirements
# Display the following menu:
# ========== Office Visitor Management System ==========
# 1. Add Visitor
# 2. View Visitors
# 3. Search Visitor
# 4. Update Visitor
# 5. Remove Visitor
# 6. Total Visitors
# 7. Exit
# ________________________________________
# Data Storage
# Store only the visitor name in a Python list.
# Example:
# visitors = []
# ________________________________________
# Operation 1 – Add Visitor
# Accept the visitor's name and add it to the visitor list.
# Example
# Enter Visitor Name:
# Enter Visitor Address:
# Enter Visitor PhoneNo:
# Enter Visitor Email:
# Enter Visitor City:

# Visitor added successfully.
# ________________________________________
# Operation 2 – View Visitors
# Display all visitors with serial numbers.
# Example
# Today's Visitors

# 1 - Rohit Sharma
# 2 - Anjali Verma
# 3 - Mohit Gupta
# If no visitors are available:
# No visitor records found.
# ________________________________________
# Operation 3 – Search Visitor
# Ask the user to enter the visitor's name.
# If found:
# Visitor Found.
# Otherwise:
# Visitor Not Found.
# ________________________________________
# Operation 4 – Update Visitor
# Display all visitors.
# Ask the user to enter the visitor number.
# Replace the existing visitor name with a new name.
# Example
# 1 - Rohit Sharma
# 2 - Anjali Verma

# Enter Visitor Number: 2

# Enter New Visitor Name:
# Neha Singh

# Visitor details updated successfully.
# ________________________________________
# Operation 5 – Remove Visitor
# Display all visitors.
# Ask the user to select the visitor number to remove.
# Delete the selected visitor from the list.
# Example
# 1 - Rohit Sharma
# 2 - Neha Singh
# 3 - Mohit Gupta

# Enter Visitor Number: 1

# Visitor removed successfully.
# ________________________________________
# Operation 6 – Total Visitors
# Display the total number of visitors currently recorded.
# Example
# Total Visitors Today : 3
# ________________________________________
# Operation 7 – Exit
# Close the application.
# Thank you for using Office Visitor Management System.

visitors = []

def add_visitor():
    name = input("Enter Visitor Name: ")
    address = input("Enter Visitor Address: ")
    phone_no = input("Enter Visitor PhoneNo: ")
    email = input("Enter Visitor Email: ")
    city = input("Enter Visitor City: ")
    visitors.append(name)
    print("Visitor added successfully.")

def view_visitors():
    if not visitors:
        print("No visitor records found.")
        return

    print("\nToday's Visitors:")
    for index, name in enumerate(visitors, start=1):
        print(f"{index} - {name}")

def search_visitor():
    name = input("Enter Visitor Name to search: ")
    if name in visitors:
        print("Visitor Found.")
    else:
        print("Visitor Not Found.")

def update_visitor():
    view_visitors()
    if not visitors:
        return

    try:
        index = int(input("Enter Visitor Number to update: ")) - 1
        if 0 <= index < len(visitors):
            new_name = input("Enter New Visitor Name: ")
            visitors[index] = new_name
            print("Visitor details updated successfully.")
        else:
            print("Invalid Visitor Number.")
    except ValueError:
        print("Please enter a valid number.")

def remove_visitor():
    view_visitors()
    if not visitors:
        return

    try:
        index = int(input("Enter Visitor Number to remove: ")) - 1
        if 0 <= index < len(visitors):
            removed_visitor = visitors.pop(index)
            print(f"Visitor '{removed_visitor}' removed successfully.")
        else:
            print("Invalid Visitor Number.")
    except ValueError:
        print("Please enter a valid number.")

def total_visitors():
    print(f"\nTotal Visitors Today : {len(visitors)}")

while True:
    print("\n========== Office Visitor Management System ==========")
    print("1. Add Visitor")
    print("2. View Visitors")
    print("3. Search Visitor")
    print("4. Update Visitor")
    print("5. Remove Visitor")
    print("6. Total Visitors")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_visitor()
    elif choice == "2":
        view_visitors()
    elif choice == "3":
        search_visitor()
    elif choice == "4":
        update_visitor()
    elif choice == "5":
        remove_visitor()
    elif choice == "6":
        total_visitors()
    elif choice == "7":
        print("Thank you for using Office Visitor Management System.")
        break
    else:
        print("Invalid choice! Please enter a number between 1 and 7.")