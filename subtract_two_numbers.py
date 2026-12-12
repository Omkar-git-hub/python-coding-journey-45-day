def subtract_two_numbers(num1, num2):
    """
    Subtract the second number from the first number.

    Parameters:
    num1 (int or float): The number from which to subtract.
    num2 (int or float): The number to subtract.

    Returns:
    int or float: The result of num1 - num2.
    """
    return num1 - num2

if __name__ == "__main__":
    # Example usage
    a = 10
    b = 4
    result = subtract_two_numbers(a, b)
    print(f"The result of subtracting {b} from {a} is {result}")