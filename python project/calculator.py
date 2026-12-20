
# Project 01: Interactive Calculator & Unit Converter

# Function for calculator
def calculator():
    while True:
        print("\n--- Basic Calculator ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == '5':
            break

        if choice in ['1', '2', '3', '4']:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == '1':
                    print("Result:", num1 + num2)

                elif choice == '2':
                    print("Result:", num1 - num2)

                elif choice == '3':
                    print("Result:", num1 * num2)

                elif choice == '4':
                    if num2 != 0:
                        print("Result:", num1 / num2)
                    else:
                        print("Error! Cannot divide by zero.")

            except ValueError:
                print("Invalid input! Please enter numbers.")

        else:
            print("Invalid choice! Try again.")


# Function for unit converter
def unit_converter():
    while True:
        print("\n--- Unit Converter ---")
        print("1. Kilometers to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == '3':
            break

        try:
            if choice == '1':
                km = float(input("Enter distance in kilometers: "))
                miles = km * 0.621371
                print("Distance in miles:", miles)

            elif choice == '2':
                celsius = float(input("Enter temperature in Celsius: "))
                fahrenheit = (celsius * 9/5) + 32
                print("Temperature in Fahrenheit:", fahrenheit)

            else:
                print("Invalid choice! Try again.")

        except ValueError:
            print("Invalid input! Please enter a number.")


# Main program
while True:
    print("\n===== INTERACTIVE CALCULATOR & UNIT CONVERTER =====")
    print("1. Calculator")
    print("2. Unit Converter")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        calculator()

    elif choice == '2':
        unit_converter()

    elif choice == '3':
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please try again.")
