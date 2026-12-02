def sort_numbers_using_lambda(numbers):
    """
    Sort a list of numbers in ascending order using a lambda function.

    Args:
        numbers (list): A list of numeric values.

    Returns:
        list: A new list containing the numbers sorted in ascending order.
    """
    # Using the built‑in sorted function with a lambda that simply returns each element.
    # This demonstrates the use of a lambda as the key function.
    return sorted(numbers, key=lambda x: x)