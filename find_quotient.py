"""
Utility function to compute the quotient of two numbers with basic input validation.

The function accepts two numeric arguments, `dividend` and `divisor`, and returns the
quotient.  Integer division is performed when both arguments are integers; otherwise
floating point division is used.  The function raises a `ZeroDivisionError` when the
divisor is zero and a `TypeError` when either argument is not a numeric type.

Examples
--------
>>> find_quotient(10, 2)
5
>>> find_quotient(10, 3)
3.3333333333333335
>>> find_quotient(10, 0)
Traceback (most recent call last):
    ...
ZeroDivisionError: Cannot divide by zero
>>> find_quotient('10', 2)
Traceback (most recent call last):
    ...
TypeError: Dividend and divisor must be numeric types
"""

from __future__ import annotations

__all__ = ["find_quotient"]


def find_quotient(dividend, divisor):
    """
    Return the quotient of `dividend` divided by `divisor`.

    Parameters
    ----------
    dividend : int | float
        The number to be divided.
    divisor : int | float
        The number by which to divide.

    Returns
    -------
    int | float
        The quotient.  Integer division is used when both inputs are integers.

    Raises
    ------
    ZeroDivisionError
        If `divisor` is zero.
    TypeError
        If either `dividend` or `divisor` is not an int or float.
    """
    # Validate types
    if not isinstance(dividend, (int, float)):
        raise TypeError("Dividend and divisor must be numeric types")
    if not isinstance(divisor, (int, float)):
        raise TypeError("Dividend and divisor must be numeric types")

    # Check for division by zero
    if divisor == 0:
        raise ZeroDivisionError("Cannot divide by zero")

    # Perform integer division if both operands are integers
    if isinstance(dividend, int) and isinstance(divisor, int):
        return dividend // divisor

    # Otherwise perform floating point division
    return dividend / divisor