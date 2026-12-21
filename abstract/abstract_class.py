from abc import ABC, abstractmethod

class AbstractClass(ABC):
    """
    A simple abstract base class that defines an abstract method `do_something`.
    Subclasses must implement this method to provide concrete behavior.
    """

    @abstractmethod
    def do_something(self):
        """Perform an action defined by the subclass."""
        pass