# Problem Statement: Cricket Team Management System (Tuple + Dictionary)
# Objective
# Develop a Cricket Team Management System using Python Tuples and Dictionaries. This intermediate-level problem helps learners understand how tuples (immutable) and dictionaries (mutable) can be combined to manage real-world data efficiently.
# ________________________________________
# Scenario
# A cricket board wants to maintain information about players participating in different tournaments.
# Each player's basic information should remain fixed once created, so it must be stored in a tuple.
# Each player tuple should contain:
# (Player ID, Player Name, Team Name, Statistics Dictionary)
# The Statistics Dictionary stores the player's performance details, which can change after every match.
# Example
# (
#     101,
#     "Virat Kohli",
#     "India",
#     {
#         "Matches": 295,
#         "Runs": 14181,
#         "Centuries": 51,
#         "HalfCenturies": 74
#     }
# )
# Where:
# •	Player ID → Integer 
# •	Player Name → String 
# •	Team Name → String 
# •	Statistics → Dictionary 
# ________________________________________
# Requirements
# Create a menu-driven application that performs the following operations.
# ________________________________________
# Operation 1 – Register a New Player
# Accept the following details:
# •	Player ID 
# •	Player Name 
# •	Team Name 
# •	Matches Played 
# •	Total Runs 
# •	Centuries 
# •	Half Centuries 
# Store the player information as a tuple and add it to the player list.
# ________________________________________
# Operation 2 – View All Players
# Display complete player details.
# Example Output
# Player ID      : 101
# Player Name    : Virat Kohli
# Team           : India
# Matches        : 295
# Runs           : 14181
# Centuries      : 51
# Half Centuries : 74
# ----------------------------------------
# ________________________________________
# Operation 3 – Update Player Statistics
# Ask the user for:
# •	Player ID 
# Allow the user to update any one of the following statistics:
# •	Matches 
# •	Runs 
# •	Centuries 
# •	Half Centuries 
# Update the value in the statistics dictionary.
# ________________________________________
# Operation 4 – Search Player
# Search using Player ID.
# Display complete player details.
# If not found:
# Player not found.
# ________________________________________
# Operation 5 – Display Highest Run Scorer
# Find and display the player who has scored the maximum runs.
# Example
# Highest Run Scorer

# Player Name : Virat Kohli
# Runs        : 14181
# ________________________________________
# Operation 6 – Display Players with More Than 10 Centuries
# Display only those players whose Centuries > 10.
# Example:
# Virat Kohli
# Centuries : 51

# Rohit Sharma
# Centuries : 34
# ________________________________________
# Operation 7 – Team-wise Player Count
# Display the number of players available in each cricket team.
# Example
# India      : 4
# Australia  : 3
# England    : 2
# Pakistan   : 1
# ________________________________________
# Operation 8 – Exit
# Terminate the application.
# ________________________________________
# Constraints
# •	Store all players in a list. 
# •	Each player must be stored as a tuple. 
# •	Player statistics must be maintained using a dictionary inside the tuple. 
# •	Do not use classes. 
# •	Validate Player ID before performing update or search operations. 
# •	Display appropriate messages for invalid inputs. 
# ________________________________________
# Sample Data
# players = [
#     (
#         101,
#         "Virat Kohli",
#         "India",
#         {
#             "Matches": 295,
#             "Runs": 14181,
#             "Centuries": 51,
#             "HalfCenturies": 74
#         }
#     ),
#     (
#         102,
#         "Joe Root",
#         "England",
#         {
#             "Matches": 180,
#             "Runs": 13500,
#             "Centuries": 36,
#             "HalfCenturies": 62
#         }
#     ),
#     (
#         103,
#         "Steve Smith",
#         "Australia",
#         {
#             "Matches": 170,
#             "Runs": 11250,
#             "Centuries": 34,
#             "HalfCenturies": 45
#         }
#     )
# ]

players = []

while True:

    print("\n========== Cricket Team Management System ==========")
    print("1. Register a New Player")
    print("2. View All Players")
    print("3. Update Player Statistics")
    print("4. Search Player")
    print("5. Display Highest Run Scorer")
    print("6. Display Players with More Than 10 Centuries")
    print("7. Team-wise Player Count")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        pid = int(input("Enter Player ID: "))

        duplicate = False

        for player in players:
            if player[0] == pid:
                duplicate = True
                break

        if duplicate:
            print("Player ID already exists.")

        else:

            name = input("Enter Player Name: ")
            team = input("Enter Team Name: ")

            matches = int(input("Enter Matches Played: "))
            runs = int(input("Enter Total Runs: "))
            centuries = int(input("Enter Centuries: "))
            half_centuries = int(input("Enter Half Centuries: "))

            stats = {
                "Matches": matches,
                "Runs": runs,
                "Centuries": centuries,
                "HalfCenturies": half_centuries
            }

            player = (pid, name, team, stats)

            players.append(player)

            print("Player registered successfully.")

    elif choice == 2:

        if len(players) == 0:
            print("No player records found.")

        else:

            for player in players:

                print("\nPlayer ID      :", player[0])
                print("Player Name    :", player[1])
                print("Team           :", player[2])
                print("Matches        :", player[3]["Matches"])
                print("Runs           :", player[3]["Runs"])
                print("Centuries      :", player[3]["Centuries"])
                print("Half Centuries :", player[3]["HalfCenturies"])
                print("----------------------------------------")

    elif choice == 3:

        pid = int(input("Enter Player ID: "))

        found = False

        for player in players:

            if player[0] == pid:

                found = True

                print("\n1. Matches")
                print("2. Runs")
                print("3. Centuries")
                print("4. Half Centuries")

                option = int(input("Select Statistic to Update: "))
                value = int(input("Enter New Value: "))

                if option == 1:
                    player[3]["Matches"] = value
                elif option == 2:
                    player[3]["Runs"] = value
                elif option == 3:
                    player[3]["Centuries"] = value
                elif option == 4:
                    player[3]["HalfCenturies"] = value
                else:
                    print("Invalid option.")
                    break

                print("Player statistics updated successfully.")
                break

        if not found:
            print("Player not found.")

    elif choice == 4:

        pid = int(input("Enter Player ID: "))

        found = False

        for player in players:

            if player[0] == pid:

                found = True

                print("\nPlayer ID      :", player[0])
                print("Player Name    :", player[1])
                print("Team           :", player[2])
                print("Matches        :", player[3]["Matches"])
                print("Runs           :", player[3]["Runs"])
                print("Centuries      :", player[3]["Centuries"])
                print("Half Centuries :", player[3]["HalfCenturies"])

                break

        if not found:
            print("Player not found.")

    elif choice == 5:

        if len(players) == 0:
            print("No player records found.")

        else:

            highest = players[0]

            for player in players:

                if player[3]["Runs"] > highest[3]["Runs"]:
                    highest = player

            print("\nHighest Run Scorer")
            print("Player Name :", highest[1])
            print("Runs        :", highest[3]["Runs"])

    elif choice == 6:

        found = False

        for player in players:

            if player[3]["Centuries"] > 10:

                found = True

                print("\nPlayer Name :", player[1])
                print("Centuries  :", player[3]["Centuries"])

        if not found:
            print("No players have more than 10 centuries.")

    elif choice == 7:

        if len(players) == 0:
            print("No player records found.")

        else:

            teams = []

            for player in players:

                if player[2] not in teams:
                    teams.append(player[2])

            print()

            for team in teams:

                count = 0

                for player in players:

                    if player[2] == team:
                        count += 1

                print(team, ":", count)

    elif choice == 8:

        print("Thank you for using Cricket Team Management System.")
        break
    else:

        print("Invalid choice. Please enter a number between 1 and 8.")