import math

while True:
    print("\n========== Personal Utility Tool ==========")
    print("1. Celsius to Fahrenheit Conversion")
    print("2. Fahrenheit to Celsius Conversion")
    print("3. Calculate Area of Circle")
    print("4. Calculate Area of Rectangle")
    print("5. Calculate Simple Interest")
    print("6. Calculate Body Mass Index (BMI)")
    print("7. Exit")

    choice = int(input("Enter your choice (1-7): "))

    if choice == 1:
        celsius = float(input("Enter temperature in Celsius: "))
        fahrenheit = (celsius * 9 / 5) + 32
        print(f"Temperature in Fahrenheit = {fahrenheit:.2f}°F")

    elif choice == 2:
        fahrenheit = float(input("Enter temperature in Fahrenheit: "))
        celsius = (fahrenheit - 32) * 5 / 9
        print(f"Temperature in Celsius = {celsius:.2f}°C")

    elif choice == 3:
        radius = float(input("Enter the radius of the circle: "))
        area = math.pi * radius * radius
        print(f"Area of Circle = {area:.2f}")

    elif choice == 4:
        length = float(input("Enter the length: "))
        width = float(input("Enter the width: "))
        area = length * width
        print(f"Area of Rectangle = {area:.2f}")

    elif choice == 5:
        principal = float(input("Enter Principal Amount: "))
        rate = float(input("Enter Rate of Interest (%): "))
        time = float(input("Enter Time (in years): "))
        si = (principal * rate * time) / 100
        print(f"Simple Interest = ₹{si:.2f}")

    elif choice == 6:
        weight = float(input("Enter your weight (kg): "))
        height = float(input("Enter your height (m): "))
        bmi = weight / (height * height)
        print(f"Your BMI = {bmi:.2f}")

        if bmi < 18.5:
            print("Category: Underweight")
        elif bmi < 25:
            print("Category: Normal Weight")
        elif bmi < 30:
            print("Category: Overweight")
        else:
            print("Category: Obese")

    elif choice == 7:
        print("Exited!")
        break

    else:
        print("Invalid choice!")
