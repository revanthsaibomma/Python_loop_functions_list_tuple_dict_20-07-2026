# Assignment A: Employee ID Processing System
# Problem Statement
# You are building an Employee Processing Engine for a corporate HR system.
# The system generates employee IDs from 1 to 50.
# Requirements:
# 1.	Process employee IDs using a loop.
# 2.	Skip all employee IDs that are divisible by 5 (maintenance records).
# 3.	Stop processing immediately if employee ID 37 is encountered (critical termination case).
# 4.	Print only employee IDs that are greater than 20.
# ________________________________________
# Expected Logic:
# •	Use range(1, 51)
# •	Apply conditions in proper sequence:
# o	break → highest priority (ID == 37)
# o	continue → skip divisible by 5
# o	Print condition → ID > 20

for employee_id in range(1, 51):
    if employee_id == 37:
        break  
    if employee_id % 5 == 0:
        continue  
    if employee_id > 20:
        print(employee_id, end=" ") 
