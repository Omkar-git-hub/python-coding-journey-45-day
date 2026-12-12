#!/usr/bin/env python3
"""
simple_calculator.py

A minimal calculator implementation that supports basic arithmetic
operations. The module can be used programmatically via the
`SimpleCalculator` class or the `calculate` helper function, and also
provides a simple command‑line interface for quick calculations.

Supported operators:
    +   addition
    -   subtraction
    *   multiplication
    /   division (raises ZeroDivisionError on division by zero)
    ^   exponentiation (a raised to the power of b)

Example (CLI):
    $ python simple_calculator.py 5 + 3
    Result: 8.0
"""

from __future__ import annotations
from typing import Callable


class SimpleCalculator:
    """Encapsulates basic arithmetic operations."""

    @staticmethod
    def add(a: float, b: float) -> float:
        """Return the sum of *a* and *b*."""
        return a + b

    @staticmethod
    def subtract(a: float, b: float) -> float:
        """Return the difference of *a* and *b* (a - b)."""
        return a - b

    @staticmethod
    def multiply(a: float, b: float) -> float:
        """Return the product of *a* and *b*."""
        return a * b

    @staticmethod
    def divide(a: float, b: float) -> float:
        """
        Return the quotient of *a* divided by *b*.

        Raises:
            ZeroDivisionError: If *b* is zero.
        """
        if b == 0:
            raise ZeroDivisionError("division by zero")
        return a / b

    @staticmethod
    def power(a: float, b: float) -> float:
        """Return *a* raised to the power of *b*."""
        return a ** b


# Mapping of operator symbols to the corresponding SimpleCalculator methods.
_OPERATOR_MAP: dict[str, Callable[[float, float], float]] = {
    "+": SimpleCalculator.add,
    "-": SimpleCalculator.subtract,
    "*": SimpleCalculator.multiply,
    "/": SimpleCalculator.divide,
    "^": SimpleCalculator.power,
}


def calculate(a: float, b: float, operator: str) -> float:
    """
    Perform a calculation using the supplied *operator*.

    Args:
        a: First operand.
        b: Second operand.
        operator: One of '+', '-', '*', '/', '^'.

    Returns:
        The result of the arithmetic operation.

    Raises:
        ValueError: If an unsupported operator is supplied.
        ZeroDivisionError: Propagated from :meth:`SimpleCalculator.divide`
            when division by zero is attempted.
    """
    if operator not in _OPERATOR_MAP:
        raise ValueError(f"Unsupported operator: {operator!r}")
    operation = _OPERATOR_MAP[operator]
    return operation(a, b)


def _print_usage() -> None:
    """Print a short usage message for the CLI."""
    print("Usage: python simple_calculator.py <num1> <operator> <num2>")
    print("Supported operators: + - * / ^")
    print("Example: python simple_calculator.py 5 + 3")


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 4:
        _print_usage()
        sys.exit(1)

    try:
        operand1 = float(sys.argv[1])
        op_symbol = sys.argv[2]
        operand2 = float(sys.argv[3])
        result = calculate(operand1, operand2, op_symbol)
    except ValueError as ve:
        print(f"Error: {ve}")
        sys.exit(1)
    except ZeroDivisionError as zde:
        print(f"Error: {zde}")
        sys.exit(1)
    except Exception as exc:  # Catch unexpected errors gracefully.
        print(f"Unexpected error: {exc}")
        sys.exit(1)
    else:
        print(f"Result: {result}")