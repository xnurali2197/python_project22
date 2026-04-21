class MathUtil:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def subtract(a, b):
        return a - b

    @staticmethod
    def multiply(a, b):
        return a * b

    @staticmethod
    def divide(a, b):
        if b == 0:
            raise ZeroDivisionError("Division by zero is not allowed")
        return a / b

class Circle:
    @staticmethod
    def area(radius):
        return MathUtil.multiply(MathUtil.multiply(3.14, radius), radius)

    @staticmethod
    def circumference(radius):
        return MathUtil.multiply(2, MathUtil.multiply(3.14, radius))

class Rectangle:
    @staticmethod
    def area(length, width):
        return MathUtil.multiply(length, width)

    @staticmethod
    def perimeter(length, width):
        return MathUtil.add(MathUtil.add(length, width), MathUtil.add(length, width))

class Triangle:
    @staticmethod
    def area(base, height):
        return MathUtil.divide(MathUtil.multiply(base, height), 2)

    @staticmethod
    def perimeter(a, b, c):
        return MathUtil.add(MathUtil.add(a, b), c)

print(MathUtil.add(5, 7))
print(MathUtil.subtract(15, 8))
print(MathUtil.multiply(4, 6))
print(MathUtil.divide(20, 4))

print(Circle.area(5))
print(Circle.circumference(5))

print(Rectangle.area(4, 6))
print(Rectangle.perimeter(4, 6))

print(Triangle.area(10, 5))
print(Triangle.perimeter(3, 4, 5))