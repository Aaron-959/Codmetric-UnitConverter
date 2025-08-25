def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles / 0.621371

def kg_to_pounds(kg):
    return kg * 2.20462

def pounds_to_kg(pounds):
    return pounds / 2.20462

def unit_converter():
    while True:
        print("\n--- Unit Converter ---")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Kilometers to Miles")
        print("4. Miles to Kilometers")
        print("5. Kilograms to Pounds")
        print("6. Pounds to Kilograms")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "7":
            print("Exiting Unit Converter...")
            break

        try:
            value = float(input("Enter value: "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        if choice == "1":
            print(f"{value} °C = {celsius_to_fahrenheit(value):.2f} °F")
        elif choice == "2":
            print(f"{value} °F = {fahrenheit_to_celsius(value):.2f} °C")
        elif choice == "3":
            print(f"{value} km = {km_to_miles(value):.2f} miles")
        elif choice == "4":
            print(f"{value} miles = {miles_to_km(value):.2f} km")
        elif choice == "5":
            print(f"{value} kg = {kg_to_pounds(value):.2f} lbs")
        elif choice == "6":
            print(f"{value} lbs = {pounds_to_kg(value):.2f} kg")
        else:
            print("Invalid choice!")

unit_converter()