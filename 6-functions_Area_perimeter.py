# 1) write a program in python to calculate area and parameter of square, circle, triangle.

import math

def square():
    side = float(input("Enter the side of the square: "))
    area = side * side
    perimeter = 4 * side

    print("\nSquare")
    print("Area =", area)
    print("Perimeter =", perimeter)

def circle():
    radius = float(input("Enter the radius of the circle: "))
    area = math.pi * radius * radius
    perimeter = 2 * math.pi * radius

    print("\nCircle")
    print("Area =", round(area, 2))
    print("Perimeter (Circumference) =", round(perimeter, 2))

def triangle():
    base = float(input("Enter the base of the triangle: "))
    height = float(input("Enter the height of the triangle: "))
    side1 = float(input("Enter the first side: "))
    side2 = float(input("Enter the second side: "))
    side3 = float(input("Enter the third side: "))

    area = 0.5 * base * height
    perimeter = side1 + side2 + side3

    print("\nTriangle")
    print("Area =", area)
    print("Perimeter =", perimeter)

def main():
    while True:
        print("\n===== Area and Perimeter Calculator =====")
        print("1. Square")
        print("2. Circle")
        print("3. Triangle")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            square()
        elif choice == 2:
            circle()
        elif choice == 3:
            triangle()
        elif choice == 4:
            print("Thank you!")
            break
        else:
            print("Invalid choice! Please try again.")

main()