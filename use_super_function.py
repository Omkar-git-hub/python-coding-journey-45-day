class Parent:
    """A simple parent class that stores a value."""

    def __init__(self, value):
        self.value = value

    def get_value(self):
        """Return the stored value."""
        return self.value


class Child(Parent):
    """Child class that extends Parent and adds an extra attribute."""

    def __init__(self, value, extra):
        # Use super() to initialise the base class part
        super().__init__(value)
        self.extra = extra

    def get_combined(self):
        """
        Return a string that combines the parent value with the child's extra value.
        Demonstrates calling a parent method via super().
        """
        parent_value = super().get_value()
        return f"{parent_value}-{self.extra}"


def demonstrate_super(value, extra):
    """
    Helper function that creates a Child instance and returns the combined result.
    This function is useful for quick verification in tests or interactive sessions.
    """
    child = Child(value, extra)
    return child.get_combined()