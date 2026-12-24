"""
Basic Calculator Class

This module provides a simple `BasicCalculator` class that supports the four
fundamental arithmetic operations: addition, subtraction, multiplication,
and division.  The class keeps track of the most recent result in the
`last_result` attribute, which can be useful for chaining operations or
debugging.

The implementation is intentionally lightweight and does not depend on
any external libraries, keeping it suitable for educational purposes
and for use in the existing repository's test suite.

Example
-------
>>> calc = BasicCalculator()
>>> calc.add(5, 3)
8
>>> calc.subtract(10, 4)
6
>>> calc.multiply(7, 6)
42
>>> calc.divide(20, 5)
4.0
>>> calc.last_result
4.0
"""

from __future__ import annotations

__all__ = ["BasicCalculator"]


class BasicCalculator:
    """
    A minimal calculator that performs basic arithmetic operations.

    Attributes
    ----------
    last_result : float | int | None
        The result of the most recent operation.  It is updated after each
        method call.  It is `None` until an operation has been performed.
    """

    def __init__(self) -> None:
        self.last_result: float | int | None = None

    def add(self, a: float | int, b: float | int) -> float | int:
        """
        Return the sum of `a` and `b`.

        Parameters
        ----------
        a : float | int
            The first operand.
        b : float | int
            The second operand.

        Returns
        -------
        float | int
            The result of `a + b`.
        """
        self.last_result = a + b
        return self.last_result

    def subtract(self, a: float | int, b: float | int) -> float | int:
        """
        Return the difference of `a` and `b` (a - b).

        Parameters
        ----------
        a : float | int
            The minuend.
        b : float | int
            The subtrahend.

        Returns
        -------
        float | int
            The result of `a - b`.
        """
        self.last_result = a - b
        return self.last_result

    def multiply(self, a: float | int, b: float | int) -> float | int:
        """
        Return the product of `a` and `b`.

        Parameters
        ----------
        a : float | int
            The first factor.
        b : float | int
            The second factor.

        Returns
        -------
        float | int
            The result of `a * b`.
        """
        self.last_result = a * b
        return self.last_result

    def divide(self, a: float | int, b: float | int) -> float:
        """
        Return the quotient of `a` divided by `b`.

        Parameters
        ----------
        a : float | int
            The dividend.
        b : float | int
            The divisor.

        Returns
        -------
        float
            The result of `a / b`.

        Raises
        ------
        ZeroDivisionError
            If `b` is zero.
        """
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        self.last_result = a / b
        return self.last_result

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(last_result={self.last_result!r})"