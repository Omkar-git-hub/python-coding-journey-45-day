class Person:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value


if __name__ == "__main__":
    person = Person("Alice", 30)
    print(f"Name: {person.name}")
    print(f"Age: {person.age}")

    person.age = 31
    print(f"Updated Age: {person.age}")

    try:
        person.age = -5
    except ValueError as e:
        print(f"Error: {e}")