#!/usr/bin/env python3
"""
Calculator menu program.

Provides a simple text‑based menu to perform basic arithmetic operations.
An explicit **Exit** option (choice 0) has been added to allow the user to
terminate the program gracefully.
"""

from add_two_numbers import add_two_numbers
from subtract_two_numbers import subtract_two_numbers
from multiply_two_numbers import multiply_two_numbers
from divide_two_numbers import divide_two_numbers
from calculate_power import calculate_power
from calculate_square import calculate_square
from calculate_rectangle_area import calculate_rectangle_area
from calculate_circle_area import calculate_circle_area
from calculate_simple_interest import calculate_simple_interest
from calculate_compound_interest import calculate_compound_interest
from calculate_factorial import calculate_factorial
from calculate_sum_from_1_to_n import calculate_sum_from_1_to_n
from calculate_product_from_1_to_n import calculate_product_from_1_to_n
from fibonacci_series import fibonacci_series
from calculate_percentage import calculate_percentage
from calculate_triangle_area import calculate_triangle_area
from calculate_average import calculate_average  # type: ignore
from calculate_list_average import calculate_list_average
from calculate_power import calculate_power
from calculate_square import calculate_square
from calculate_rectangle_area import calculate_rectangle_area
from calculate_circle_area import calculate_circle_area
from calculate_simple_interest import calculate_simple_interest
from calculate_compound_interest import calculate_compound_interest
from calculate_factorial import calculate_factorial
from calculate_sum_from_1_to_n import calculate_sum_from_1_to_n
from calculate_product_from_1_to_n import calculate_product_from_1_to_n
from fibonacci_series import fibonacci_series
from calculate_percentage import calculate_percentage
from calculate_triangle_area import calculate_triangle_area


def display_menu() -> None:
    """Print the calculator menu options."""
    print("\n=== Calculator Menu ===")
    print("0. Exit")
    print("1. Add two numbers")
    print("2. Subtract two numbers")
    print("3. Multiply two numbers")
    print("4. Divide two numbers")
    print("5. Power of a number")
    print("6. Square of a number")
    print("7. Rectangle area")
    print("8. Circle area")
    print("9. Simple interest")
    print("10. Compound interest")
    print("11. Factorial")
    print("12. Sum from 1 to N")
    print("13. Product from 1 to N")
    print("14. Fibonacci series")
    print("15. Percentage")
    print("16. Triangle area")
    # Additional options can be added here following the same pattern.


def calculator_menu() -> None:
    """Run the interactive calculator menu."""
    while True:
        display_menu()
        choice = input("Enter your choice (0 to exit): ").strip()

        if choice == "0":
            print("Exiting the calculator. Goodbye!")
            break
        elif choice == "1":
            add_two_numbers()
        elif choice == "2":
            subtract_two_numbers()
        elif choice == "3":
            multiply_two_numbers()
        elif choice == "4":
            divide_two_numbers()
        elif choice == "5":
            calculate_power()
        elif choice == "6":
            calculate_square()
        elif choice == "7":
            calculate_rectangle_area()
        elif choice == "8":
            calculate_circle_area()
        elif choice == "9":
            calculate_simple_interest()
        elif choice == "10":
            calculate_compound_interest()
        elif choice == "11":
            calculate_factorial()
        elif choice == "12":
            calculate_sum_from_1_to_n()
        elif choice == "13":
            calculate_product_from_1_to_n()
        elif choice == "14":
            fibonacci_series()
        elif choice == "15":
            calculate_percentage()
        elif choice == "16":
            calculate_triangle_area()
        else:
            print("Invalid choice. Please select a valid option.")


if __name__ == "__main__":
    calculator_menu()