class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating."

    def sleep(self):
        return f"{self.name} is sleeping."


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def bark(self):
        return f"{self.name} is barking."


class Puppy(Dog):
    def __init__(self, name, breed, age):
        super().__init__(name, breed)
        self.age = age

    def play(self):
        return f"{self.name} is playing."


if __name__ == "__main__":
    puppy = Puppy("Buddy", "Golden Retriever", 2)
    print(puppy.eat())
    print(puppy.sleep())
    print(puppy.bark())
    print(puppy.play())