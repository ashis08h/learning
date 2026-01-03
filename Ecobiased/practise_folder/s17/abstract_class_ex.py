from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def perimeter(self):
        pass

    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def perimeter(self):
        perimeter = 2 * (self.length + self.breadth)
        return perimeter

    def area(self):
        area = self.length * self.breadth
        return area


class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        area = 3.14 * self.radius * self.radius
        return area

    def perimeter(self):
        perimeter = 2 * 3.14 * self.radius
        return perimeter


c = Circle(5)
r = Rectangle(2, 3)
print(c.area())
print(c.perimeter())
print(r.area())
print(r.perimeter())
