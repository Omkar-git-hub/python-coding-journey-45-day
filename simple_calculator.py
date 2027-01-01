"""
Simple calculator script that demonstrates basic arithmetic operations.
It prompts the user for two numbers and displays the results of addition,
subtraction, multiplication, and division.

The script imports the individual operation functions from their
respective modules and handles invalid input and division by zero
gracefully.
"""

from add_two_numbers import add_two_numbers
from subtract_two_numbers import subtract_two_numbers
from multiply_two_numbers import multiply_two_numbers
from divide_two_numbers import divide_two_numbers


def _get_number(prompt: str) -> float:
    """
    Prompt the user for a numeric input and return it as a float.
    Re-prompts until a valid number is entered.
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def main() -> None:
    """
    Main entry point for the calculator.
    """
    print("=== Simple Calculator ===")
    num1 = _get_number("Enter the first number: ")
    num2 = _get_number("Enter the second number: ")

    print(f"\nResults:")
    print(f"{num1} + {num2} = {add_two_numbers(num1, num2)}")
    print(f"{num1} - {num2} = {subtract_two_numbers(num1, num2)}")
    print(f"{num1} * {num2} = {multiply_two_numbers(num1, num2)}")
    try:
        division_result = divide_two_numbers(num1, num2)
    except ZeroDivisionError:
        division_result = "Error: Division by zero"
    print(f"{num1} / {num2} = {division_result}")


if __name__ == "__main__":
    main()