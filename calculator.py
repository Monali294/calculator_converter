"""Menu-driven calculator and unit converter."""
def read_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a number.")

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide a number by zero.")
    return a / b

# Function to convert kilometres into miles
def km_to_miles(km):
    return km * 0.621371

# Function to convert Celsius into Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def main():
    while True:
        print("\n===== CALCULATOR & UNIT CONVERTER =====")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Kilometres to Miles")
        print("6. Celsius to Fahrenheit")
        print("7. Quit")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            print("Result of Addition:", add(a, b))
        elif choice == "2":
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            print("Result of Subtraction:", subtract(a, b))
        elif choice == "3":
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            print("Result of Multiplication:", multiply(a, b))
        elif choice == "4":
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            try:
                print("Result of Division:", divide(a, b))
            except ValueError as e:
                print(e)
        elif choice == "5":
            km = read_number("Enter distance in kilometres: ")
            print(f"{km} kilometres is equal to {km_to_miles(km)} miles.")
        elif choice == "6":
            celsius = read_number("Enter temperature in Celsius: ")
            print(f"{celsius}°C is equal to {celsius_to_fahrenheit(celsius)}°F.")
        elif choice == "7":
            print("Exit.Thanks for using calculator.")
            break
        else:
            print("Invalid choice! Please select a number from 1-7.")

if __name__ == "__main__":
    main()