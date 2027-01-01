"""
calculate_annual_salary.py

This module provides a simple utility function to calculate an annual salary
from a given monthly salary. The function is intentionally straightforward
to keep the repository consistent with other calculation utilities.

Author: Senior Software Engineer
"""

def calculate_annual_salary(monthly_salary: float | int) -> float:
    """
    Calculate the annual salary based on a monthly salary.

    Parameters
    ----------
    monthly_salary : float | int
        The monthly salary amount. Can be an integer or a float.

    Returns
    -------
    float
        The annual salary, calculated as monthly_salary multiplied by 12.

    Examples
    --------
    >>> calculate_annual_salary(5000)
    60000
    >>> calculate_annual_salary(4500.75)
    54009.0
    """
    return float(monthly_salary) * 12