class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError("Subclasses must implement speak()")

    def describe(self):
        return f"{self.name} is an animal."


class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"


class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"


class Bird(Animal):
    def speak(self):
        return f"{self.name} says Tweet!"


def make_animal_speak(animal):
    return animal.speak()


if __name__ == "__main__":
    dog = Dog("Rex")
    cat = Cat("Whiskers")
    bird = Bird("Tweety")

    print(make_animal_speak(dog))
    print(make_animal_speak(cat))
    print(make_animal_speak(bird))

    animals = [dog, cat, bird]
    for animal in animals:
        print(animal.describe())
        print(animal.speak())