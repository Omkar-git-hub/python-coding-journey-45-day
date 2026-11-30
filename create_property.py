class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        """Get the name."""
        return self._name

    @name.setter
    def name(self, value):
        """Set the name."""
        self._name = value


person = Person("John")
print(person.name)
person.name = "Doe"
print(person.name)