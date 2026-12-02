def check_number_using_lambda(num):
    """
    Check if a given number is even using a lambda expression.

    Args:
        num (int or float): The number to be checked.

    Returns:
        bool: True if the number is even (i.e., divisible by 2 without a remainder),
              False otherwise.

    Example:
        >>> check_number_using_lambda(4)
        True
        >>> check_number_using_lambda(7)
        False
    """
    is_even = lambda x: x % 2 == 0
    return is_even(num)