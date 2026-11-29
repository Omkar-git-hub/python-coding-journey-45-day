class Person:
    """
    A simple Person class demonstrating encapsulation.
    Attributes are kept private and accessed via getter and setter methods.
    """

    def __init__(self, name: str, age: int):
        """
        Initialize a new Person instance.

        :param name: The person's name.
        :param age: The person's age. Must be a non‑negative integer.
        """
        self.__name = name
        self.__age = age if age >= 0 else 0

    # Getter for name
    def get_name(self) -> str:
        """
        Return the person's name.
        """
        return self.__name

    # Setter for name
    def set_name(self, name: str) -> None:
        """
        Set the person's name.

        :param name: New name for the person.
        """
        self.__name = name

    # Getter for age
    def get_age(self) -> int:
        """
        Return the person's age.
        """
        return self.__age

    # Setter for age with validation
    def set_age(self, age: int) -> None:
        """
        Set the person's age.

        :param age: New age for the person. Must be non‑negative.
        :raises ValueError: If age is negative.
        """
        if age < 0:
            raise ValueError("Age cannot be negative")
        self.__age = age

    def __repr__(self) -> str:
        """
        Official string representation of the Person object.
        """
        return f"Person(name={self.__name!r}, age={self.__age!r})"

    def __str__(self) -> str:
        """
        Human‑readable string representation.
        """
        return f"{self.__name}, {self.__age} years old"