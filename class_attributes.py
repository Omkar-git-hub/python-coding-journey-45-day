class Person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def get_name(self):
        """Return the name of the person."""
        return self.name