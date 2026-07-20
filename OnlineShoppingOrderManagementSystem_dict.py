# Problem Statement: Online Shopping Order Management System (Dictionary with List of Dictionaries)
# Objective
# Develop an Online Shopping Order Management System using Python Dictionaries where a list of dictionaries is stored inside another dictionary. This intermediate-level problem helps learners understand nested dictionaries, lists, searching, updating, and data manipulation.
# ________________________________________
# Scenario
# An e-commerce company wants to maintain customer order details.
# Each customer is represented by a dictionary, and all purchased products are stored as a list of dictionaries inside that customer dictionary.
# Data Structure
# customer = {
#     "CustomerId": 101,
#     "CustomerName": "Rahul Sharma",
#     "City": "Noida",
#     "Orders": [
#         {
#             "ProductId": 1,
#             "ProductName": "Laptop",
#             "Quantity": 1,
#             "Price": 65000
#         },
#         {
#             "ProductId": 2,
#             "ProductName": "Mouse",
#             "Quantity": 2,
#             "Price": 800
#         }
#     ]
# }
# The application should maintain multiple customers using a list.
# customers = [
#     customer1,
#     customer2,
#     customer3
# ]
# ________________________________________
# Requirements
# Create a menu-driven application that performs the following operations.
# ________________________________________
# Operation 1 – Add New Customer
# Accept the following details:
# •	Customer ID 
# •	Customer Name 
# •	City 
# Initially, the customer will have no orders.
# ________________________________________
# Operation 2 – Add Product Order
# Ask the user for:
# •	Customer ID 
# •	Product ID 
# •	Product Name 
# •	Quantity 
# •	Price 
# Create a product dictionary and add it to the customer's Orders list.
# ________________________________________
# Operation 3 – View All Customers and Their Orders
# Display all customer details along with every ordered product.
# Example Output
# Customer ID : 101
# Customer Name : Rahul Sharma
# City : Noida

# Orders

# Product ID : 1
# Product Name : Laptop
# Quantity : 1
# Price : 65000

# Product ID : 2
# Product Name : Mouse
# Quantity : 2
# Price : 800

# ----------------------------------------
# ________________________________________
# Operation 4 – Search Customer
# Search using Customer ID.
# Display complete customer information including all orders.
# If not found:
# Customer not found.
# ________________________________________
# Operation 5 – Update Product Quantity
# Input:
# •	Customer ID 
# •	Product ID 
# •	New Quantity 
# Update only the product quantity.
# ________________________________________
# Operation 6 – Remove a Product
# Input:
# •	Customer ID 
# •	Product ID 
# Delete the selected product from the customer's order list.
# ________________________________________
# Operation 7 – Calculate Total Order Value
# Ask the user for a Customer ID.
# Calculate:
# Total Amount = Quantity × Price
# for every product and display the final bill.
# Example
# Laptop  : 65000
# Mouse   : 1600

# ------------------------
# Total Bill : 66600
# ________________________________________
# Operation 8 – Display Customer with Maximum Order Value
# Find the customer whose total purchase amount is highest.
# Display:
# •	Customer Name 
# •	Total Amount 
# ________________________________________
# Operation 9 – Exit
# Terminate the application.
# ________________________________________
# Constraints
# •	Store customers using a list. 
# •	Each customer must be stored as a dictionary. 
# •	Product details must be stored as a list of dictionaries inside the customer dictionary. 
# •	Do not use classes. 
# •	Validate Customer ID before performing operations. 
# •	Display meaningful messages for invalid operations. 
# ________________________________________
# Sample Data
# customers = [
#     {
#         "CustomerId": 101,
#         "CustomerName": "Rahul Sharma",
#         "City": "Noida",
#         "Orders": [
#             {
#                 "ProductId": 1,
#                 "ProductName": "Laptop",
#                 "Quantity": 1,
#                 "Price": 65000
#             },
#             {
#                 "ProductId": 2,
#                 "ProductName": "Mouse",
#                 "Quantity": 2,
#                 "Price": 800
#             }
#         ]
#     },
#     {
#         "CustomerId": 102,
#         "CustomerName": "Priya Singh",
#         "City": "Delhi",
#         "Orders": [
#             {
#                 "ProductId": 3,
#                 "ProductName": "Keyboard",
#                 "Quantity": 1,
#                 "Price": 2500
#             }
#         ]
#     }
# ]

customers = []

while True:
    print("\n========== Online Shopping Order Management System ==========")
    print("1. Add New Customer")
    print("2. Add Product Order")
    print("3. View All Customers and Their Orders")
    print("4. Search Customer")
    print("5. Update Product Quantity")
    print("6. Remove a Product")
    print("7. Calculate Total Order Value")
    print("8. Display Customer with Maximum Order Value")
    print("9. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        cid = int(input("Enter Customer ID: "))

        found = False
        for customer in customers:
            if customer["CustomerId"] == cid:
                found = True
                break

        if found:
            print("Customer ID already exists.")
        else:
            name = input("Enter Customer Name: ")
            city = input("Enter City: ")

            customer = {
                "CustomerId": cid,
                "CustomerName": name,
                "City": city,
                "Orders": []
            }

            customers.append(customer)
            print("Customer added successfully.")

    elif choice == 2:
        cid = int(input("Enter Customer ID: "))

        found = False

        for customer in customers:
            if customer["CustomerId"] == cid:
                found = True

                pid = int(input("Enter Product ID: "))

                duplicate = False
                for product in customer["Orders"]:
                    if product["ProductId"] == pid:
                        duplicate = True
                        break

                if duplicate:
                    print("Product ID already exists.")
                else:
                    pname = input("Enter Product Name: ")
                    qty = int(input("Enter Quantity: "))
                    price = float(input("Enter Price: "))

                    product = {
                        "ProductId": pid,
                        "ProductName": pname,
                        "Quantity": qty,
                        "Price": price
                    }

                    customer["Orders"].append(product)
                    print("Product added successfully.")

                break

        if not found:
            print("Customer not found.")

    elif choice == 3:

        if len(customers) == 0:
            print("No customers available.")

        else:
            for customer in customers:

                print("\nCustomer ID :", customer["CustomerId"])
                print("Customer Name :", customer["CustomerName"])
                print("City :", customer["City"])

                print("\nOrders")

                if len(customer["Orders"]) == 0:
                    print("No Orders.")

                else:
                    for product in customer["Orders"]:
                        print("Product ID :", product["ProductId"])
                        print("Product Name :", product["ProductName"])
                        print("Quantity :", product["Quantity"])
                        print("Price :", product["Price"])
                        print()

                print("----------------------------------------")

    elif choice == 4:
        cid = int(input("Enter Customer ID: "))

        found = False

        for customer in customers:
            if customer["CustomerId"] == cid:

                found = True

                print("\nCustomer ID :", customer["CustomerId"])
                print("Customer Name :", customer["CustomerName"])
                print("City :", customer["City"])

                print("\nOrders")

                if len(customer["Orders"]) == 0:
                    print("No Orders.")

                else:
                    for product in customer["Orders"]:
                        print("Product ID :", product["ProductId"])
                        print("Product Name :", product["ProductName"])
                        print("Quantity :", product["Quantity"])
                        print("Price :", product["Price"])
                        print()

                break

        if not found:
            print("Customer not found.")

    elif choice == 5:
        cid = int(input("Enter Customer ID: "))

        found = False

        for customer in customers:

            if customer["CustomerId"] == cid:

                found = True

                pid = int(input("Enter Product ID: "))

                updated = False

                for product in customer["Orders"]:
                    if product["ProductId"] == pid:
                        qty = int(input("Enter New Quantity: "))
                        product["Quantity"] = qty
                        updated = True
                        print("Quantity updated successfully.")
                        break

                if not updated:
                    print("Product not found.")

                break

        if not found:
            print("Customer not found.")

    elif choice == 6:

        cid = int(input("Enter Customer ID: "))

        found = False

        for customer in customers:

            if customer["CustomerId"] == cid:

                found = True

                pid = int(input("Enter Product ID: "))

                removed = False

                for product in customer["Orders"]:

                    if product["ProductId"] == pid:
                        customer["Orders"].remove(product)
                        removed = True
                        print("Product removed successfully.")
                        break

                if not removed:
                    print("Product not found.")

                break

        if not found:
            print("Customer not found.")

    elif choice == 7:

        cid = int(input("Enter Customer ID: "))

        found = False

        for customer in customers:

            if customer["CustomerId"] == cid:

                found = True

                total = 0

                print("\nCustomer :", customer["CustomerName"])
                print()

                for product in customer["Orders"]:

                    amount = product["Quantity"] * product["Price"]

                    print(product["ProductName"], ":", amount)

                    total += amount

                print("--------------------------")
                print("Total Bill :", total)

                break

        if not found:
            print("Customer not found.")

    elif choice == 8:

        if len(customers) == 0:
            print("No customers available.")

        else:

            max_customer = None
            max_total = 0

            for customer in customers:

                total = 0

                for product in customer["Orders"]:
                    total += product["Quantity"] * product["Price"]

                if total > max_total:
                    max_total = total
                    max_customer = customer

            if max_customer is not None:
                print("\nCustomer with Maximum Order Value")
                print("Customer Name :", max_customer["CustomerName"])
                print("Total Amount :", max_total)

    elif choice == 9:
        print("Thank you for using Online Shopping Order Management System.")
        break

    else:
        print("Invalid Choice.")