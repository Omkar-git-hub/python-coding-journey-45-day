from abc import ABC, abstractmethod


class Shape(ABC):
    """Abstract base class for geometric shapes."""

    @abstractmethod
    def area(self):
        """Calculate and return the area of the shape."""
        pass

    @abstractmethod
    def perimeter(self):
        """Calculate and return the perimeter of the shape."""
        pass

    def describe(self):
        """Return a description of the shape with its area and perimeter."""
        return f"{self.__class__.__name__} with area {self.area():.2f} and perimeter {self.perimeter():.2f}"


class Circle(Shape):
    """Concrete implementation of a circle."""

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.141592653589793 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.141592653589793 * self.radius


class Rectangle(Shape):
    """Concrete implementation of a rectangle."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


if __name__ == "__main__":
    circle = Circle(5)
    rectangle = Rectangle(4, 6)

    print(circle.describe())
    print(rectangle.describe())

    # Demonstrate that abstract class cannot be instantiated
    try:
        Shape()
    except TypeError as e:
        print(f"Cannot instantiate abstract class: {e}")