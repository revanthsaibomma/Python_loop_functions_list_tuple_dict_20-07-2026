# Problem Statement: Project Task Management System (Using Python List)
# Scenario
# You have joined an IT company as a Python Developer. Your Team Lead wants a simple application to manage project tasks during development.
# Since this is the first version (Prototype), you are not allowed to use a database or files. Store all project tasks in a Python List.
# Develop a menu-driven application to manage daily project tasks.
# ________________________________________
# Functional Requirements
# Display the following menu:
# ========== Project Task Management System ==========
# 1. Add Task
# 2. View Tasks
# 3. Search Task
# 4. Update Task
# 5. Delete Task
# 6. Count Tasks
# 7. Exit
# ________________________________________
# Data Storage
# Store only the task name in a Python list.
# Example:
# tasks = []
# ________________________________________
# Operation 1 – Add Task
# Accept a task name from the user and add it to the project task list.
# Example
# Enter Task Name:
# Develop Login API

# Task added successfully.
# ________________________________________
# Operation 2 – View Tasks
# Display all available project tasks with serial numbers.
# Example
# Project Tasks

# 1 - Develop Login API
# 2 - Create Employee Dashboard
# 3 - Fix Payment Bug
# If no tasks exist:
# No tasks available.
# ________________________________________
# Operation 3 – Search Task
# Ask the user to enter a task name.
# If the task exists:
# Task Found.
# Otherwise:
# Task Not Found.
# ________________________________________
# Operation 4 – Update Task
# Display all tasks.
# Ask the user for the task number to update.
# Replace the old task with the new task.
# Example
# 1 - Develop Login API
# 2 - Create Employee Dashboard

# Enter Task Number: 2

# Enter New Task:
# Create Admin Dashboard

# Task updated successfully.
# ________________________________________
# Operation 5 – Delete Task
# Display all tasks.
# Ask the user to select the task number to delete.
# Remove the selected task.
# Example
# 1 - Develop Login API
# 2 - Create Admin Dashboard
# 3 - Fix Payment Bug

# Enter Task Number: 3

# Task deleted successfully.
# ________________________________________
# Operation 6 – Count Tasks
# Display the total number of tasks available.
# Example
# Total Project Tasks : 8
# ________________________________________
# Operation 7 – Exit
# Terminate the application.
# Thank you for using Project Task Management System.

tasks = []

def add_task():
    task_name = input("Enter Task Name: ").strip()
    if task_name:
        tasks.append(task_name)
        print("\nTask added successfully.")
    else:
        print("\nTask name cannot be empty.")

def view_tasks():
    if tasks:
        print("\nProject Tasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index} - {task}")
    else:
        print("\nNo tasks available.")

def search_task():
    task_name = input("Enter Task Name to Search: ").strip()
    if task_name in tasks:
        print("\nTask Found.")
        print(f"index: {tasks.index(task_name)}")
    else:
        print("\nTask Not Found.")

def update_task():
    if tasks:
        view_tasks()
        try:
            task_number = int(input("\nEnter Task Number to Update: "))
            if 1 <= task_number <= len(tasks):
                new_task_name = input("Enter New Task Name: ").strip()
                if new_task_name:
                    tasks[task_number - 1] = new_task_name
                    print("\nTask updated successfully.")
                else:
                    print("\nNew task name cannot be empty.")
            else:
                print("\nInvalid Task Number.")
        except ValueError:
            print("\nPlease enter a valid number.")
    else:
        print("\nNo tasks available to update.")

def delete_task():
    if tasks:
        view_tasks()
        try:
            task_number = int(input("\nEnter Task Number to Delete: "))
            if 1 <= task_number <= len(tasks):
                deleted_task = tasks.pop(task_number - 1)
                print(f"\nTask '{deleted_task}' deleted successfully.")
            else:
                print("\nInvalid Task Number.")
        except ValueError:
            print("\nPlease enter a valid number.")
    else:
        print("\nNo tasks available to delete.")

def count_tasks():
    print(f"\nTotal Project Tasks: {len(tasks)}")

while True:
    print("\n========== Project Task Management System ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Search Task")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. Count Tasks")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        search_task()
    elif choice == "4":
        update_task()
    elif choice == "5":
        delete_task()
    elif choice == "6":
        print(f"\nTotal Project Tasks: {len(tasks)}")
    elif choice == "7":
        print("\nThank you for using Project Task Management System.")
        break
    else:
        print("\nInvalid choice! Please enter a number between 1 and 7.")