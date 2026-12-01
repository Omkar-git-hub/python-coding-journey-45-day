class AbstractClass:
    """
    A simple class demonstrating an abstract method implementation.
    The original design used the abc module to declare an abstract method,
    but for the purposes of this repository we provide a concrete implementation
    so that the class can be instantiated directly.
    """

    def get_name(self):
        """
        Return the name of the class.

        Returns:
            str: The name of the class.
        """
        return self.__class__.__name__