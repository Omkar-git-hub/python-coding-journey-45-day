class BasicClass:
    """
    A simple class to demonstrate basic class structure.
    """

    def __init__(self, name: str, value: int):
        """
        Initialize the BasicClass with a name and a numeric value.

        :param name: The name associated with the instance.
        :param value: An integer value associated with the instance.
        """
        self.name = name
        self.value = value

    def increment(self, amount: int = 1) -> None:
        """
        Increment the stored value by a specified amount.

        :param amount: The amount to increment the value by (default is 1).
        """
        self.value += amount

    def __repr__(self) -> str:
        """
        Official string representation of the object, useful for debugging.
        Returns a string that could be used to recreate the object.

        :return: A string representation of the BasicClass instance.
        """
        return f"{self.__class__.__name__}(name={self.name!r}, value={self.value!r})"

    def __str__(self) -> str:
        """
        Informal string representation of the object, suitable for end users.

        :return: A user-friendly string describing the instance.
        """
        return f"{self.name} has a value of {self.value}"