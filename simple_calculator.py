class SimpleCalculator:
    """A simple calculator class that performs basic arithmetic operations."""

    def add(self, a, b):
        """Add two numbers."""
        return a + b

    def subtract(self, a, b):
        """Subtract b from a."""
        return a - b

    def multiply(self, a, b):
        """Multiply two numbers."""
        return a * b

    def divide(self, a, b):
        """Divide a by b. Raises ZeroDivisionError if b is zero."""
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b

    def power(self, base, exponent):
        """Raise base to the power of exponent."""
        return base ** exponent

    def modulo(self, a, b):
        """Return the remainder of a divided by b."""
        if b == 0:
            raise ZeroDivisionError("Cannot perform modulo by zero")
        return a % b


if __name__ == "__main__":
    calc = SimpleCalculator()
    print(f"Add: {calc.add(5, 3)}")
    print(f"Subtract: {calc.subtract(10, 4)}")
    print(f"Multiply: {calc.multiply(6, 7)}")
    print(f"Divide: {calc.divide(20, 5)}")
    print(f"Power: {calc.power(2, 3)}")
    print(f"Modulo: {calc.modulo(17, 5)}")