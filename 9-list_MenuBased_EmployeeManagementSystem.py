employee_skills = ["DBMS", "Python", "Java", "C++", "JavaScript"]

def display_skills():
    print("\nEmployee Skills:")
    for skill in employee_skills:
        print(skill)


def add_skills():
    new_skills = input("Enter skills to add: ").split(",")
    for skill in new_skills:
        skill = skill.strip()
        if skill and skill not in employee_skills:
            employee_skills.append(skill)
    print("\nSkills added successfully!")


def insert_skills():
    index = int(input("Enter the index to insert skills at: "))
    new_skills = input("Enter skills to insert: ").split(",")

    for skill in new_skills:
        skill = skill.strip()
        if skill and skill not in employee_skills:
            employee_skills.insert(index, skill)
            index = index + 1

    print("\nSkills inserted successfully!")


def update_skills():
    old_skill = input("Enter the skill to update: ").strip()

    if old_skill in employee_skills:
        new_skill = input("Enter the new skill: ").strip()
        index = employee_skills.index(old_skill)
        employee_skills[index] = new_skill
        print("\nSkill updated successfully!")
    else:
        print("\nSkill not found!")


def remove_skills():
    skill_to_remove = input("Enter the skill to remove: ").strip()

    if skill_to_remove in employee_skills:
        employee_skills.remove(skill_to_remove)
        print("\nSkill removed successfully!")
    else:
        print("\nSkill not found!")


def search_skills():
    skill_to_search = input("Enter the skill to search: ").strip()

    if skill_to_search in employee_skills:
        print(f"\nSkill '{skill_to_search}' found!")
    else:
        print(f"\nSkill '{skill_to_search}' not found!")

while True:
    print("\n===== Employee Management System =====")
    print("1. Display Skills")
    print("2. Add Skills")
    print("3. Insert Skills")
    print("4. Update Skills")
    print("5. Remove Skills")
    print("6. Search Skills")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_skills()

    elif choice == "2":
        add_skills()

    elif choice == "3":
        insert_skills()

    elif choice == "4":
        update_skills()

    elif choice == "5":
        remove_skills()

    elif choice == "6":
        search_skills()

    elif choice == "7":
        print("Exiting Employee Management System.")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 7.")
