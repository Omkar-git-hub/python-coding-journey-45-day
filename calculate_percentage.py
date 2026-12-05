"""
calculate_percentage.py

This module provides a simple utility function to calculate the percentage
of a part relative to a whole. The function returns a floating-point
percentage value. If the whole is zero, a ZeroDivisionError is raised
to signal an invalid operation.

Author: OpenAI ChatGPT
"""

def calculate_percentage(part: float, whole: float) -> float:
    """
    Calculate the percentage of `part` relative to `whole`.

    The percentage is computed as:
        (part / whole) * 100

    Parameters
    ----------
    part : float
        The part value for which the percentage is to be calculated.
    whole : float
        The whole value against which the part is measured.

    Returns
    -------
    float
        The percentage value. For example, if part is 25 and whole is 200,
        the function returns 12.5.

    Raises
    ------
    ZeroDivisionError
        If `whole` is zero, as the percentage cannot be computed.
    """
    if whole == 0:
        raise ZeroDivisionError("The whole value cannot be zero when calculating a percentage.")
    return (part / whole) * 100.0