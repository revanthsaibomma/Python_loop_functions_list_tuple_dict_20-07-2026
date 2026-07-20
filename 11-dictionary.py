dict = { "emp1": "DBMS", "emp2": "OOPS", "emp3": "Python", "emp4": "Java", "emp5": "C++" }

def add_skills():
    new_skills = input("Enter skills to add: ").split(",")
    for skill in new_skills:
        if skill not in dict.values():
            key = f"emp{len(dict) + 1}"
            dict[key] = skill
    print("\nSkills added successfully")

def view_skills():
    print("\nEmployee Skills:")
    for key, skill in dict.items():
        print(f"{key}: {skill}")

def search_skills():
    skill_to_search = input("Enter the skill to search: ").strip()
    found = False
    for key, skill in dict.items():
        if skill == skill_to_search:
            print(f"\nSkill '{skill_to_search}' found with key '{key}'")
            found = True
            break
    if not found:
        print(f"\nSkill '{skill_to_search}' not found")

while True:
    print("\n========== Employee Skills Management System ==========")
    print("1. Add Skills")
    print("2. View Skills")
    print("3. Search Skills")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_skills()
    elif choice == "2":
        view_skills()
    elif choice == "3":
        search_skills()
    elif choice == "4":
        print("Thank you for using Employee Skills Management System.")
        break
    else:
        print("Invalid choice! Please enter a number between 1 and 4.")