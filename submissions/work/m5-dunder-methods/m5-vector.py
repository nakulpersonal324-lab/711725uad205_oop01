import math


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other):
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        return NotImplemented

    def __mul__(self, number):
        if isinstance(number, (int, float)):
            return Vector(self.x * number, self.y * number)
        return NotImplemented

    def __rmul__(self, number):
        return self * number

    def __eq__(self, other):
        if isinstance(other, Vector):
            return self.x == other.x and self.y == other.y
        return NotImplemented

    def __abs__(self):
        return math.hypot(self.x, self.y)


v = Vector(1, 2)
w = Vector(3, 4)
print(v + w)
print(v * 3)
print(2 * v)
print(abs(w))
print(v + v == v * 2)
