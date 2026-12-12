import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    if num2 == 0:
        return "Error: Division by zero"
    return num1 / num2

def display_history(history):
    if not history:
        print("\nNo calculations in history.")
    else:
        print("\n--- Calculation History ---")
        for i, entry in enumerate(history, 1):
            print(f"{i}. {entry}")
        print("---------------------------")

def main():
    history = []
    
    while True:
        clear_screen()
        print("=== Simple Calculator ===")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. View History")
        print("6. Exit")
        
        choice = input("\nEnter your choice (1-6): ")
        
        if choice == '1':
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                result = add(num1, num2)
                print(f"Result: {result}")
                history.append(f"{num1} + {num2} = {result}")
            except ValueError:
                print("Invalid input. Please enter numeric values.")
            input("\nPress Enter to continue...")
            
        elif choice == '2':
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                result = subtract(num1, num2)
                print(f"Result: {result}")
                history.append(f"{num1} - {num2} = {result}")
            except ValueError:
                print("Invalid input. Please enter numeric values.")
            input("\nPress Enter to continue...")
            
        elif choice == '3':
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                result = multiply(num1, num2)
                print(f"Result: {result}")
                history.append(f"{num1} * {num2} = {result}")
            except ValueError:
                print("Invalid input. Please enter numeric values.")
            input("\nPress Enter to continue...")
            
        elif choice == '4':
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                result = divide(num1, num2)
                print(f"Result: {result}")
                if isinstance(result, str):
                    history.append(f"{num1} / {num2} = {result}")
                else:
                    history.append(f"{num1} / {num2} = {result}")
            except ValueError:
                print("Invalid input. Please enter numeric values.")
            input("\nPress Enter to continue...")
            
        elif choice == '5':
            display_history(history)
            input("\nPress Enter to continue...")
            
        elif choice == '6':
            print("Exiting calculator. Goodbye!")
            break
            
        else:
            print("Invalid choice. Please select a valid option.")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()