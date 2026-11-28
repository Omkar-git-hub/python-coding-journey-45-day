class Parent:
    def greet(self):
        print("Hello from Parent")

class Child(Parent):
    def greet(self):
        # Override the parent method to provide a child-specific greeting
        print("Hello from Child")

if __name__ == "__main__":
    child = Child()
    child.greet()