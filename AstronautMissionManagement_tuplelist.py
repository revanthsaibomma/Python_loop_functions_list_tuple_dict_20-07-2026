# Problem Statement: Astronaut Mission Management System (Tuple + List)
# Objective
# Develop an Astronaut Mission Management System using Python Tuples and Lists. This problem is designed for intermediate-level learners to understand how immutable (tuple) and mutable (list) data structures work together in a real-world application.
# ________________________________________
# Scenario
# A space research organization wants to maintain information about astronauts participating in various space missions.
# Each astronaut's basic information should remain fixed once created, so it must be stored in a tuple.
# Each astronaut tuple should contain:
# (Astronaut ID, Astronaut Name, Space Agency, Mission List)
# The Mission List should be stored as a list because astronauts can be assigned to multiple missions during their careers.
# Example
# (201, "Neil", "NASA", ["Artemis I", "Lunar Research"])
# Where:
# •	Astronaut ID → Integer 
# •	Astronaut Name → String 
# •	Space Agency → String 
# •	Mission List → List 
# ________________________________________
# Requirements
# Create a menu-driven application that performs the following operations.
# ________________________________________
# Operation 1 – Register a New Astronaut
# Accept the following details from the user:
# •	Astronaut ID 
# •	Astronaut Name 
# •	Space Agency 
# •	Number of Missions 
# •	Mission Names 
# Store the astronaut information as a tuple and add it to the astronaut list.
# ________________________________________
# Operation 2 – View All Astronauts
# Display all astronaut details in a well-formatted manner.
# Example Output
# Astronaut ID : 201
# Name         : Neil
# Agency       : NASA
# Missions     : Artemis I, Lunar Research
# --------------------------------------------
# ________________________________________
# Operation 3 – Assign a New Mission
# Ask the user for:
# •	Astronaut ID 
# •	New Mission Name 
# If the astronaut exists:
# •	Add the new mission to the astronaut's mission list. 
# Otherwise display:
# Astronaut not found.
# ________________________________________
# Operation 4 – Complete (Remove) a Mission
# Input:
# •	Astronaut ID 
# •	Mission Name 
# If the mission exists:
# •	Remove it from the mission list. 
# Otherwise display an appropriate message.
# ________________________________________
# Operation 5 – Search an Astronaut
# Search using the Astronaut ID.
# Display complete astronaut information.
# If the astronaut is not available:
# Astronaut not found.
# ________________________________________
# Operation 6 – Display Experienced Astronauts
# Display only those astronauts who are currently assigned to three or more missions.
# Example Output
# Neil
# Agency : NASA
# Total Missions : 4
# ________________________________________
# Operation 7 – Display Space Agency-wise Astronaut Count
# Display how many astronauts belong to each space agency.
# Example
# NASA      : 3
# ISRO      : 2
# ESA       : 2
# SpaceX    : 1
# JAXA      : 1
# ________________________________________
# Operation 8 – Exit
# Terminate the application.
# ________________________________________
# Constraints
# •	Store all astronauts in a list. 
# •	Each astronaut record must be stored as a tuple. 
# •	Missions must be maintained using a list inside the tuple. 
# •	Do not use dictionaries. 
# •	Validate the Astronaut ID before performing any operation. 
# •	Display meaningful messages for invalid operations. 
# ________________________________________
# Sample Data
# astronauts = [
#     (201, "Neil", "NASA", ["Artemis I", "Lunar Research"]),
#     (202, "Rakesh", "ISRO", ["Gaganyaan", "Orbital Training"]),
#     (203, "Emma", "ESA", ["Mars Explorer", "Moon Base", "Deep Space Research"])
# ]

astronauts = []

while True:

    print("\n========== Astronaut Mission Management System ==========")
    print("1. Register a New Astronaut")
    print("2. View All Astronauts")
    print("3. Assign a New Mission")
    print("4. Complete (Remove) a Mission")
    print("5. Search an Astronaut")
    print("6. Display Experienced Astronauts")
    print("7. Display Space Agency-wise Astronaut Count")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        aid = int(input("Enter Astronaut ID: "))

        duplicate = False

        for astro in astronauts:
            if astro[0] == aid:
                duplicate = True
                break

        if duplicate:
            print("Astronaut ID already exists.")

        else:

            name = input("Enter Astronaut Name: ")
            agency = input("Enter Space Agency: ")

            n = int(input("Enter Number of Missions: "))

            missions = []

            for i in range(n):
                mission = input("Enter Mission Name: ")
                missions.append(mission)

            astronaut = (aid, name, agency, missions)

            astronauts.append(astronaut)

            print("Astronaut registered successfully.")

    elif choice == 2:

        if len(astronauts) == 0:
            print("No astronaut records found.")

        else:

            for astro in astronauts:

                print("\nAstronaut ID :", astro[0])
                print("Name         :", astro[1])
                print("Agency       :", astro[2])

                if len(astro[3]) == 0:
                    print("Missions     : No Missions Assigned")
                else:
                    print("Missions     :", ", ".join(astro[3]))

                print("--------------------------------------------")

    elif choice == 3:

        aid = int(input("Enter Astronaut ID: "))

        found = False

        for astro in astronauts:

            if astro[0] == aid:

                found = True

                mission = input("Enter New Mission Name: ")

                if mission in astro[3]:
                    print("Mission already assigned.")
                else:
                    astro[3].append(mission)
                    print("Mission assigned successfully.")

                break

        if not found:
            print("Astronaut not found.")

    elif choice == 4:

        aid = int(input("Enter Astronaut ID: "))

        found = False

        for astro in astronauts:

            if astro[0] == aid:

                found = True

                mission = input("Enter Mission Name: ")

                if mission in astro[3]:
                    astro[3].remove(mission)
                    print("Mission removed successfully.")
                else:
                    print("Mission not found.")

                break

        if not found:
            print("Astronaut not found.")

    elif choice == 5:

        aid = int(input("Enter Astronaut ID: "))

        found = False

        for astro in astronauts:

            if astro[0] == aid:

                found = True

                print("\nAstronaut ID :", astro[0])
                print("Name         :", astro[1])
                print("Agency       :", astro[2])

                if len(astro[3]) == 0:
                    print("Missions     : No Missions Assigned")
                else:
                    print("Missions     :", ", ".join(astro[3]))

                break

        if not found:
            print("Astronaut not found.")

    elif choice == 6:

        found = False

        for astro in astronauts:

            if len(astro[3]) >= 3:

                found = True

                print("\nName :", astro[1])
                print("Agency :", astro[2])
                print("Total Missions :", len(astro[3]))

        if not found:
            print("No experienced astronauts found.")

    elif choice == 7:

        if len(astronauts) == 0:
            print("No astronaut records found.")

        else:

            agencies = []

            for astro in astronauts:

                if astro[2] not in agencies:
                    agencies.append(astro[2])

            print()

            for agency in agencies:

                count = 0

                for astro in astronauts:

                    if astro[2] == agency:
                        count += 1

                print(agency, ":", count)

    elif choice == 8:

        print("Thank you for using Astronaut Mission Management System.")
        break
    else:

        print("Invalid choice. Please enter a number between 1 and 8.")