from abstract.abstract_class import AbstractClass

class BasicClass(AbstractClass):
    """
    A concrete implementation of AbstractClass that stores a value and
    returns it when `do_something` is called.
    """

    def __init__(self, value):
        self.value = value

    def do_something(self):
        """
        Return the stored value. This satisfies the abstract method
        requirement from AbstractClass.
        """
        return self.value