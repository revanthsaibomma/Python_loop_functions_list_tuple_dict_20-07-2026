# 2) write a program in python to find the surface area and volume of cube, cylinder, cone and cuboid.

import math

def cube():
    side = float(input("Enter the side of the cube: "))

    surface_area = 6 * side * side
    volume = side ** 3

    print("\nCube")
    print("Surface Area =", surface_area)
    print("Volume =", volume)

def cylinder():
    radius = float(input("Enter the radius of the cylinder: "))
    height = float(input("Enter the height of the cylinder: "))

    surface_area = 2 * math.pi * radius * (radius + height)
    volume = math.pi * radius * radius * height

    print("\nCylinder")
    print("Surface Area =", round(surface_area, 2))
    print("Volume =", round(volume, 2))

def cone():
    radius = float(input("Enter the radius of the cone: "))
    height = float(input("Enter the height of the cone: "))

    slant_height = math.sqrt(radius ** 2 + height ** 2)
    surface_area = math.pi * radius * (radius + slant_height)
    volume = (1 / 3) * math.pi * radius ** 2 * height

    print("\nCone")
    print("Surface Area =", round(surface_area, 2))
    print("Volume =", round(volume, 2))

def cuboid():
    length = float(input("Enter the length of the cuboid: "))
    breadth = float(input("Enter the breadth of the cuboid: "))
    height = float(input("Enter the height of the cuboid: "))

    surface_area = 2 * (length * breadth + breadth * height + height * length)
    volume = length * breadth * height

    print("\nCuboid")
    print("Surface Area =", surface_area)
    print("Volume =", volume)

def main():
    while True:
        print("\n===== Surface Area and Volume Calculator =====")
        print("1. Cube")
        print("2. Cylinder")
        print("3. Cone")
        print("4. Cuboid")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            cube()
        elif choice == 2:
            cylinder()
        elif choice == 3:
            cone()
        elif choice == 4:
            cuboid()
        elif choice == 5:
            print("Thank you!")
            break
        else:
            print("Invalid choice! Please try again.")

main()