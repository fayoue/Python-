from abc import ABC, abstractmethod
import math


# i. Create an abstract class named Shape
class Shape(ABC):

  # ii. Define an abstract method named area()
  @abstractmethod
  def area(self):
    pass


# iii. Create a class named Circle that inherits from Shape
class Circle(Shape):

  def __init__(self, radius):
    self.radius = radius

  # iv. Implement area() in Circle using: Area = π × radius²
  def area(self):
    return math.pi * (self.radius**2)


# v. Create a class named Rectangle that inherits from Shape
class Rectangle(Shape):

  def __init__(self, length, width):
    self.length = length
    self.width = width

  # vi. Implement area() in Rectangle using: Area = Length × Width
  def area(self):
    return self.length * self.width


# vii. Create one circle object and one rectangle object
circle = Circle(radius=7)
rectangle = Rectangle(length=10, width=5)

# viii. Calculate and display the area of both shapes
print(f"Area of Circle: {circle.area():.2f}")
print(f"Area of Rectangle: {rectangle.area():.2f}")
