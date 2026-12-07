"""
Module to retrieve the current date.

This module provides a single function `get_current_date` that returns the
current date as a string in ISO format (YYYY-MM-DD). The function uses the
standard library `datetime` module and is intentionally lightweight so it
can be imported without side effects.

Example
-------
>>> from get_current_date import get_current_date
>>> get_current_date()
'2026-12-07'
"""

from datetime import date


def get_current_date() -> str:
    """
    Return the current date as a string in ISO format (YYYY-MM-DD).

    Returns
    -------
    str
        The current date formatted as 'YYYY-MM-DD'.
    """
    return date.today().isoformat()


if __name__ == "__main__":
    # When executed as a script, print the current date to stdout.
    print(get_current_date())