"""
basic_calculator.py

A collection of basic arithmetic functions that can be used throughout the project.
Each function includes simple input validation where appropriate.
"""

def add(a, b):
    """
    Return the sum of a and b.

    Parameters:
        a (int|float): First addend.
        b (int|float): Second addend.

    Returns:
        int|float: The result of a + b.
    """
    return a + b


def subtract(a, b):
    """
    Return the difference of a and b.

    Parameters:
        a (int|float): Minuend.
        b (int|float): Subtrahend.

    Returns:
        int|float: The result of a - b.
    """
    return a - b


def multiply(a, b):
    """
    Return the product of a and b.

    Parameters:
        a (int|float): First factor.
        b (int|float): Second factor.

    Returns:
        int|float: The result of a * b.
    """
    return a * b


def divide(a, b):
    """
    Return the quotient of a divided by b.

    Parameters:
        a (int|float): Dividend.
        b (int|float): Divisor.

    Returns:
        float: The result of a / b.

    Raises:
        ValueError: If b is zero.
    """
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b


def power(a, b):
    """
    Return a raised to the power of b.

    Parameters:
        a (int|float): Base.
        b (int|float): Exponent.

    Returns:
        int|float: The result of a ** b.
    """
    return a ** b


def modulo(a, b):
    """
    Return the remainder of a divided by b.

    Parameters:
        a (int|float): Dividend.
        b (int|float): Divisor.

    Returns:
        int|float: The remainder of a % b.

    Raises:
        ValueError: If b is zero.
    """
    if b == 0:
        raise ValueError("Modulo by zero is not allowed.")
    return a % b