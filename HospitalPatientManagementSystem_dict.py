# Problem Statement: Hospital Patient Management System
# Dictionary Containing a List of Dictionaries
# Objective
# Develop a Hospital Patient Management System using Python, where each patient is represented by a dictionary and the patient’s medical visits are stored as a list of dictionaries inside the patient dictionary.
# This intermediate-level problem will help learners practise nested data structures, searching, updating, calculation, filtering, and menu-driven programming.
# Scenario
# A hospital wants to maintain patient details and their medical visit history.
# Each patient dictionary should contain:
# {
#     "PatientId": 101,
#     "PatientName": "Aman Verma",
#     "Age": 35,
#     "City": "Noida",
#     "Visits": [
#         {
#             "VisitId": 1,
#             "DoctorName": "Dr. Mehta",
#             "Department": "Cardiology",
#             "ConsultationFee": 1200,
#             "MedicinesCost": 800,
#             "Status": "Completed"
#         },
#         {
#             "VisitId": 2,
#             "DoctorName": "Dr. Sharma",
#             "Department": "General Medicine",
#             "ConsultationFee": 700,
#             "MedicinesCost": 500,
#             "Status": "Pending"
#         }
#     ]
# }
# Multiple patients should be stored in a list:
# patients = []
# Functional Requirements
# Create a menu-driven Python program with the following operations.
# 1. Add a New Patient
# Accept:
# •	Patient ID 
# •	Patient Name 
# •	Age 
# •	City 
# The patient should initially have an empty Visits list.
# Do not allow duplicate Patient IDs.
# 2. Add a Medical Visit
# Ask for the Patient ID.
# If the patient exists, accept:
# •	Visit ID 
# •	Doctor Name 
# •	Department 
# •	Consultation Fee 
# •	Medicines Cost 
# •	Visit Status 
# Create a visit dictionary and add it to the patient’s Visits list.
# Do not allow duplicate Visit IDs for the same patient.
# 3. View All Patients
# Display every patient along with their complete visit history.
# Example:
# Patient ID   : 101
# Patient Name : Aman Verma
# Age          : 35
# City         : Noida

# Visit ID          : 1
# Doctor Name       : Dr. Mehta
# Department        : Cardiology
# Consultation Fee  : 1200
# Medicines Cost    : 800
# Status            : Completed
# ----------------------------------------
# 4. Search Patient by ID
# Ask the user for a Patient ID.
# Display:
# •	Patient details 
# •	Total number of visits 
# •	Complete visit history 
# Display Patient not found when the ID does not exist.
# 5. Update Visit Status
# Accept:
# •	Patient ID 
# •	Visit ID 
# •	New Status 
# Allowed statuses may include:
# Scheduled
# Pending
# Completed
# Cancelled
# Update the Status field of the matching visit.
# 6. Calculate Total Medical Bill
# Ask for the Patient ID.
# For every visit, calculate:
# Visit Bill = Consultation Fee + Medicines Cost
# Then calculate the total medical bill for the patient.
# Example:
# Visit 1 Bill : ₹2000
# Visit 2 Bill : ₹1200
# -----------------------
# Total Bill   : ₹3200
# 7. Display Patients with Multiple Visits
# Display patients who have more than two medical visits.
# Show:
# •	Patient ID 
# •	Patient Name 
# •	Number of Visits 
# 8. Display Department-wise Visit Count
# Count the total number of visits for each hospital department.
# Example:
# Cardiology       : 3
# General Medicine : 5
# Orthopaedics     : 2
# Neurology        : 1
# Do not use another permanent dictionary for storage. The count may be calculated during program execution.
# 9. Find the Patient with the Highest Medical Bill
# Calculate the total bill of every patient and display the patient whose total medical expenses are the highest.
# Example:
# Patient with Highest Medical Bill

# Patient ID   : 101
# Patient Name : Aman Verma
# Total Bill   : ₹8500
# 10. Remove a Visit Record
# Accept:
# •	Patient ID 
# •	Visit ID 
# Remove the matching visit dictionary from the patient’s Visits list.
# Display appropriate messages when the patient or visit is not found.
# 11. Exit
# Terminate the program.
# Constraints
# •	Store all patients in a list. 
# •	Store every patient as a dictionary. 
# •	Store visit records as a list of dictionaries inside the patient dictionary. 
# •	Do not use classes. 
# •	Patient ID must be unique. 
# •	Visit ID must be unique for each patient. 
# •	Age must be greater than zero. 
# •	Consultation fee and medicine cost cannot be negative. 
# •	Display meaningful validation messages. 
# Sample Data
# patients = [
#     {
#         "PatientId": 101,
#         "PatientName": "Aman Verma",
#         "Age": 35,
#         "City": "Noida",
#         "Visits": [
#             {
#                 "VisitId": 1,
#                 "DoctorName": "Dr. Mehta",
#                 "Department": "Cardiology",
#                 "ConsultationFee": 1200,
#                 "MedicinesCost": 800,
#                 "Status": "Completed"
#             },
#             {
#                 "VisitId": 2,
#                 "DoctorName": "Dr. Sharma",
#                 "Department": "General Medicine",
#                 "ConsultationFee": 700,
#                 "MedicinesCost": 500,
#                 "Status": "Pending"
#             }
#         ]
#     },
#     {
#         "PatientId": 102,
#         "PatientName": "Riya Singh",
#         "Age": 28,
#         "City": "Delhi",
#         "Visits": [
#             {
#                 "VisitId": 1,
#                 "DoctorName": "Dr. Kapoor",
#                 "Department": "Orthopaedics",
#                 "ConsultationFee": 1000,
#                 "MedicinesCost": 650,
#                 "Status": "Completed"
#             }
#         ]
#     }
# ]

patients = []

while True:
    print("\n========== Hospital Patient Management System ==========")
    print("1. Add New Patient")
    print("2. Add Medical Visit")
    print("3. View All Patients")
    print("4. Search Patient by ID")
    print("5. Update Visit Status")
    print("6. Calculate Total Medical Bill")
    print("7. Display Patients with Multiple Visits")
    print("8. Display Department-wise Visit Count")
    print("9. Find Patient with Highest Medical Bill")
    print("10. Remove Visit Record")
    print("11. Exit")

    choice = int(input("Enter your choice: "))

    # -------------------------------------------------
    # 1. Add New Patient
    # -------------------------------------------------
    if choice == 1:

        pid = int(input("Enter Patient ID: "))

        duplicate = False

        for patient in patients:
            if patient["PatientId"] == pid:
                duplicate = True
                break

        if duplicate:
            print("Patient ID already exists.")

        else:

            name = input("Enter Patient Name: ")

            age = int(input("Enter Age: "))

            if age <= 0:
                print("Age must be greater than zero.")

            else:

                city = input("Enter City: ")

                patient = {
                    "PatientId": pid,
                    "PatientName": name,
                    "Age": age,
                    "City": city,
                    "Visits": []
                }

                patients.append(patient)

                print("Patient added successfully.")

    # -------------------------------------------------
    # 2. Add Medical Visit
    # -------------------------------------------------
    elif choice == 2:

        pid = int(input("Enter Patient ID: "))

        found = False

        for patient in patients:

            if patient["PatientId"] == pid:

                found = True

                vid = int(input("Enter Visit ID: "))

                duplicate = False

                for visit in patient["Visits"]:
                    if visit["VisitId"] == vid:
                        duplicate = True
                        break

                if duplicate:
                    print("Visit ID already exists.")

                else:

                    doctor = input("Enter Doctor Name: ")
                    department = input("Enter Department: ")

                    consultation = float(input("Enter Consultation Fee: "))

                    if consultation < 0:
                        print("Consultation fee cannot be negative.")
                        break

                    medicine = float(input("Enter Medicines Cost: "))

                    if medicine < 0:
                        print("Medicines cost cannot be negative.")
                        break

                    status = input("Enter Visit Status: ")

                    visit = {
                        "VisitId": vid,
                        "DoctorName": doctor,
                        "Department": department,
                        "ConsultationFee": consultation,
                        "MedicinesCost": medicine,
                        "Status": status
                    }

                    patient["Visits"].append(visit)

                    print("Medical visit added successfully.")

                break

        if not found:
            print("Patient not found.")

    # -------------------------------------------------
    # 3. View All Patients
    # -------------------------------------------------
    elif choice == 3:

        if len(patients) == 0:
            print("No patients available.")

        else:

            for patient in patients:

                print("\nPatient ID   :", patient["PatientId"])
                print("Patient Name :", patient["PatientName"])
                print("Age          :", patient["Age"])
                print("City         :", patient["City"])

                if len(patient["Visits"]) == 0:

                    print("\nNo Visits Found.")

                else:

                    print("\nVisit History")

                    for visit in patient["Visits"]:

                        print("Visit ID          :", visit["VisitId"])
                        print("Doctor Name       :", visit["DoctorName"])
                        print("Department        :", visit["Department"])
                        print("Consultation Fee  :", visit["ConsultationFee"])
                        print("Medicines Cost    :", visit["MedicinesCost"])
                        print("Status            :", visit["Status"])
                        print("----------------------------------------")
    # -------------------------------------------------
    # 4. Search Patient by ID
    # -------------------------------------------------
    elif choice == 4:

        pid = int(input("Enter Patient ID: "))

        found = False

        for patient in patients:

            if patient["PatientId"] == pid:

                found = True

                print("\nPatient ID   :", patient["PatientId"])
                print("Patient Name :", patient["PatientName"])
                print("Age          :", patient["Age"])
                print("City         :", patient["City"])

                print("Total Visits :", len(patient["Visits"]))

                if len(patient["Visits"]) == 0:
                    print("No Visit History.")

                else:

                    print("\nVisit History")

                    for visit in patient["Visits"]:

                        print("Visit ID          :", visit["VisitId"])
                        print("Doctor Name       :", visit["DoctorName"])
                        print("Department        :", visit["Department"])
                        print("Consultation Fee  :", visit["ConsultationFee"])
                        print("Medicines Cost    :", visit["MedicinesCost"])
                        print("Status            :", visit["Status"])
                        print("----------------------------------------")

                break

        if not found:
            print("Patient not found.")

    # -------------------------------------------------
    # 5. Update Visit Status
    # -------------------------------------------------
    elif choice == 5:

        pid = int(input("Enter Patient ID: "))

        found = False

        for patient in patients:

            if patient["PatientId"] == pid:

                found = True

                vid = int(input("Enter Visit ID: "))

                updated = False

                for visit in patient["Visits"]:

                    if visit["VisitId"] == vid:

                        status = input("Enter New Status: ")

                        visit["Status"] = status

                        print("Visit status updated successfully.")

                        updated = True
                        break

                if not updated:
                    print("Visit not found.")

                break

        if not found:
            print("Patient not found.")

    # -------------------------------------------------
    # 6. Calculate Total Medical Bill
    # -------------------------------------------------
    elif choice == 6:

        pid = int(input("Enter Patient ID: "))

        found = False

        for patient in patients:

            if patient["PatientId"] == pid:

                found = True

                total = 0

                print("\nPatient :", patient["PatientName"])

                for visit in patient["Visits"]:

                    bill = visit["ConsultationFee"] + visit["MedicinesCost"]

                    print("Visit", visit["VisitId"], "Bill :", bill)

                    total += bill

                print("---------------------------")
                print("Total Bill :", total)

                break

        if not found:
            print("Patient not found.")

    # -------------------------------------------------
    # 7. Display Patients with Multiple Visits
    # -------------------------------------------------
    elif choice == 7:

        found = False

        for patient in patients:

            if len(patient["Visits"]) > 2:

                found = True

                print("\nPatient ID :", patient["PatientId"])
                print("Patient Name :", patient["PatientName"])
                print("Number of Visits :", len(patient["Visits"]))

        if not found:
            print("No patients with more than two visits.")

    # -------------------------------------------------
    # 8. Display Department-wise Visit Count
    # -------------------------------------------------
    elif choice == 8:

        departments = []

        for patient in patients:

            for visit in patient["Visits"]:

                dept = visit["Department"]

                if dept not in departments:
                    departments.append(dept)

        if len(departments) == 0:

            print("No visit records available.")

        else:

            print("\nDepartment-wise Visit Count")

            for dept in departments:

                count = 0

                for patient in patients:

                    for visit in patient["Visits"]:

                        if visit["Department"] == dept:
                            count += 1

                print(dept, ":", count)
        # -------------------------------------------------
    # 9. Find Patient with Highest Medical Bill
    # -------------------------------------------------
    elif choice == 9:

        if len(patients) == 0:
            print("No patients available.")

        else:

            max_patient = None
            max_bill = 0

            for patient in patients:

                total = 0

                for visit in patient["Visits"]:
                    total += visit["ConsultationFee"] + visit["MedicinesCost"]

                if total > max_bill:
                    max_bill = total
                    max_patient = patient

            if max_patient is not None:
                print("\nPatient with Highest Medical Bill")
                print("Patient ID   :", max_patient["PatientId"])
                print("Patient Name :", max_patient["PatientName"])
                print("Total Bill   :", max_bill)

    # -------------------------------------------------
    # 10. Remove Visit Record
    # -------------------------------------------------
    elif choice == 10:

        pid = int(input("Enter Patient ID: "))

        found = False

        for patient in patients:

            if patient["PatientId"] == pid:

                found = True

                vid = int(input("Enter Visit ID: "))

                removed = False

                for visit in patient["Visits"]:

                    if visit["VisitId"] == vid:

                        patient["Visits"].remove(visit)

                        removed = True

                        print("Visit record removed successfully.")

                        break

                if not removed:
                    print("Visit not found.")

                break

        if not found:
            print("Patient not found.")

    # -------------------------------------------------
    # 11. Exit
    # -------------------------------------------------
    elif choice == 11:

        print("Thank you for using Hospital Patient Management System.")
        break

    # -------------------------------------------------
    # Invalid Choice
    # -------------------------------------------------
    else:

        print("Invalid choice. Please enter a number between 1 and 11.")