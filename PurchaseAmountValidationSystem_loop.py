# Assignment B: Purchase Amount Validation System
# Problem Statement
# Develop a Purchase Monitoring System that continuously accepts purchase amounts from users.
# Requirements:
# 1.	Take input continuously using a loop.
# 2.	Ignore purchase amounts equal to 0.
# 3.	Stop the system if a negative value is entered.
# 4.	Print only purchase amounts greater than ₹1000.
# ________________________________________
# Expected Logic:
# •	Use while True
# •	Conditions:
# o	If amount < 0 → break
# o	If amount == 0 → continue
# o	If amount > 1000 → print

while True:
    amount = float(input("Enter purchase amount: ₹"))

    if amount < 0:
        print("System Stopped")
        break

    if amount == 0:
        continue

    if amount > 1000:
        print("Valid Purchase Amount:", amount)
    
