<code>
"""
Find Maximum Using Lambda

This module provides a single function `find_maximum_using_lambda` that
returns the maximum value from an iterable of numbers using a lambda
expression. The implementation uses `functools.reduce` to iteratively
compare elements, keeping the larger one at each step.

The function is intentionally simple and does not perform any type
checking beyond the assumption that the input is an iterable of
comparable numeric values. If the iterable is empty, a `ValueError`
is raised, mirroring the behaviour of the built‑in `max` function.
"""

from functools import reduce


def find_maximum_using_lambda(numbers):
    """
    Return the maximum value in *numbers* using a lambda expression.

    Parameters
    ----------
    numbers : iterable
        An iterable of numeric values.

    Returns
    -------
    numeric
        The largest value in *numbers*.

    Raises
    ------
    ValueError
        If *numbers* is empty.

    Examples
    --------
    >>> find_maximum_using_lambda([1, 5, 3, 9, 2])
    9
    """
    try:
        return reduce(lambda a, b: a if a > b else b, numbers)
    except TypeError:
        # Raised when the iterable is empty
        raise ValueError("find_maximum_using_lambda() arg is an empty sequence")
</code>