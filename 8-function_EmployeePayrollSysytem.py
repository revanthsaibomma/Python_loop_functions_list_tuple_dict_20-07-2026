# Problem Statement: Employee Payroll Management System Using Functions in Python
# Create a menu-based Employee Payroll Management System using Python functions. The program should accept employee details, calculate salary using different payroll rules, display the salary slip, and calculate annual salary.
# Employee Details
# The program should accept:
# •	Employee ID 
# •	Employee Name 
# •	Basic Salary 
# •	Number of overtime hours 
# •	Number of leave days 
# Payroll Calculation Rules
# 1.	House Rent Allowance (HRA)
# HRA = 20% of Basic Salary 
# 2.	Dearness Allowance (DA)
# DA = 10% of Basic Salary 
# 3.	Overtime Payment
# Overtime payment = Overtime Hours × ₹500 
# 4.	Leave Deduction
# Two leave days are allowed without deduction.
# For every additional leave day, deduct ₹1,000. 
# 5.	Provident Fund Deduction (PF)
# PF = 12% of Basic Salary 
# 6.	Professional Tax 
# o	Gross Salary up to ₹30,000: ₹200 
# o	Gross Salary from ₹30,001 to ₹60,000: ₹500 
# o	Gross Salary above ₹60,000: ₹1,000 
# Salary Formulas
# Gross Salary = Basic Salary + HRA + DA + Overtime Payment

# Total Deduction = PF + Professional Tax + Leave Deduction

# Net Salary = Gross Salary - Total Deduction
# Functions to Create
# Create the following functions:
# def get_employee_details():
# Accept and return employee information.
# def calculate_hra(basic_salary):
# Calculate HRA.
# def calculate_da(basic_salary):
# Calculate DA.
# def calculate_overtime(overtime_hours):
# Calculate overtime payment.
# def calculate_leave_deduction(leave_days):
# Calculate deduction for additional leave days.
# def calculate_pf(basic_salary):
# Calculate PF deduction.
# def calculate_professional_tax(gross_salary):
# Calculate professional tax using if, elif, and else.
# def calculate_payroll(employee):
# Calculate gross salary, deductions, and net salary.
# def display_salary_slip(employee, payroll):
# Display the complete salary slip.
# Menu Operations
# 1. Enter Employee Details
# 2. Calculate Monthly Payroll
# 3. Display Salary Slip
# 4. Calculate Annual Net Salary
# 5. Exit
# Sample Salary Slip
# ----------------------------------------
#           EMPLOYEE SALARY SLIP
# ----------------------------------------
# Employee ID       : EMP101
# Employee Name     : Rahul Sharma
# Basic Salary      : ₹40,000.00
# HRA               : ₹8,000.00
# DA                : ₹4,000.00
# Overtime Payment  : ₹2,500.00
# Gross Salary      : ₹54,500.00
# PF Deduction      : ₹4,800.00
# Professional Tax  : ₹500.00
# Leave Deduction   : ₹1,000.00
# Total Deduction   : ₹6,300.00
# Net Salary        : ₹48,200.00
# ----------------------------------------
# Validation Requirements
# The program should ensure that:
# •	Employee ID and name cannot be empty. 
# •	Basic salary must be greater than zero. 
# •	Overtime hours cannot be negative. 
# •	Leave days cannot be negative. 
# •	Payroll cannot be displayed before employee details are entered. 
# •	Annual salary should be calculated as: 
# Annual Net Salary = Monthly Net Salary × 12

def get_employee_details():
    while True:
        emp_id = input("Enter Employee ID: ").strip()
        if emp_id:
            break
        print("Employee ID cannot be empty.")

    while True:
        emp_name = input("Enter Employee Name: ").strip()
        if emp_name:
            break
        print("Employee Name cannot be empty.")

    while True:
        try:
            basic_salary = float(input("Enter Basic Salary: ₹"))
            if basic_salary > 0:
                break
            else:
                print("Basic Salary must be greater than zero.")
        except ValueError:
            print("Please enter a valid salary.")

    while True:
        try:
            overtime_hours = float(input("Enter Overtime Hours: "))
            if overtime_hours >= 0:
                break
            else:
                print("Overtime hours cannot be negative.")
        except ValueError:
            print("Please enter a valid number.")

    while True:
        try:
            leave_days = int(input("Enter Number of Leave Days: "))
            if leave_days >= 0:
                break
            else:
                print("Leave days cannot be negative.")
        except ValueError:
            print("Please enter a valid integer.")

    return {
        "id": emp_id,
        "name": emp_name,
        "basic_salary": basic_salary,
        "overtime_hours": overtime_hours,
        "leave_days": leave_days
    }

def calculate_hra(basic_salary):
    return basic_salary * 0.20

def calculate_da(basic_salary):
    return basic_salary * 0.10

def calculate_overtime(overtime_hours):
    return overtime_hours * 500

def calculate_leave_deduction(leave_days):
    if leave_days <= 2:
        return 0
    return (leave_days - 2) * 1000

def calculate_pf(basic_salary):
    return basic_salary * 0.12

def calculate_professional_tax(gross_salary):
    if gross_salary <= 30000:
        return 200
    elif gross_salary <= 60000:
        return 500
    else:
        return 1000

def calculate_payroll(employee):
    basic = employee["basic_salary"]

    hra = calculate_hra(basic)
    da = calculate_da(basic)
    overtime = calculate_overtime(employee["overtime_hours"])

    gross_salary = basic + hra + da + overtime

    pf = calculate_pf(basic)
    professional_tax = calculate_professional_tax(gross_salary)
    leave_deduction = calculate_leave_deduction(employee["leave_days"])

    total_deduction = pf + professional_tax + leave_deduction
    net_salary = gross_salary - total_deduction

    payroll = {
        "hra": hra,
        "da": da,
        "overtime": overtime,
        "gross_salary": gross_salary,
        "pf": pf,
        "professional_tax": professional_tax,
        "leave_deduction": leave_deduction,
        "total_deduction": total_deduction,
        "net_salary": net_salary
    }

    return payroll

def display_salary_slip(employee, payroll):
    print("\n----------------------------------------")
    print("          EMPLOYEE SALARY SLIP")
    print("----------------------------------------")
    print(f"Employee ID       : {employee['id']}")
    print(f"Employee Name     : {employee['name']}")
    print(f"Basic Salary      : ₹{employee['basic_salary']:.2f}")
    print(f"HRA               : ₹{payroll['hra']:.2f}")
    print(f"DA                : ₹{payroll['da']:.2f}")
    print(f"Overtime Payment  : ₹{payroll['overtime']:.2f}")
    print(f"Gross Salary      : ₹{payroll['gross_salary']:.2f}")
    print(f"PF Deduction      : ₹{payroll['pf']:.2f}")
    print(f"Professional Tax  : ₹{payroll['professional_tax']:.2f}")
    print(f"Leave Deduction   : ₹{payroll['leave_deduction']:.2f}")
    print(f"Total Deduction   : ₹{payroll['total_deduction']:.2f}")
    print(f"Net Salary        : ₹{payroll['net_salary']:.2f}")
    print("----------------------------------------")

employee = None
payroll = None

while True:
    print("\n========== Employee Payroll Management ==========")
    print("1. Enter Employee Details")
    print("2. Calculate Monthly Payroll")
    print("3. Display Salary Slip")
    print("4. Calculate Annual Net Salary")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        employee = get_employee_details()
        payroll = None
        print("\nEmployee details saved successfully!")

    elif choice == "2":
        if employee is None:
            print("\nPlease enter employee details first.")
        else:
            payroll = calculate_payroll(employee)
            print("\nMonthly payroll calculated successfully!")

    elif choice == "3":
        if employee is None:
            print("\nPlease enter employee details first.")
        elif payroll is None:
            print("\nPlease calculate payroll first.")
        else:
            display_salary_slip(employee, payroll)

    elif choice == "4":
        if payroll is None:
            print("\nPlease calculate payroll first.")
        else:
            annual_salary = payroll["net_salary"] * 12
            print(f"\nAnnual Net Salary: ₹{annual_salary:.2f}")

    elif choice == "5":
        print("\nThank you for using Employee Payroll Management System.")
        break

    else:
        print("\nInvalid choice! Please enter a number between 1 and 5.")

