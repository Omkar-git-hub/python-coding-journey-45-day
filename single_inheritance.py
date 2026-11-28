class Parent:
    """
    Simple parent class that stores a name and provides a greeting.
    """

    def __init__(self, name: str):
        self.name = name

    def greet(self) -> str:
        """
        Return a greeting that includes the stored name.
        """
        return f"Hello, {self.name}!"


class Child(Parent):
    """
    Child class that inherits all behavior from Parent without modification.
    """
    # No additional implementation needed; inherits __init__ and greet from Parent.
    pass


def inheritance_demo(name: str) -> str:
    """
    Convenience function that creates a Child instance and returns its greeting.
    This function is useful for quick testing without needing to instantiate the class manually.

    Args:
        name: The name to be used for the greeting.

    Returns:
        The greeting string produced by the Child instance.
    """
    child = Child(name)
    return child.greet()