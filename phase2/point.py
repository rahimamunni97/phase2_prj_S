# phase2/point.py
from __future__ import annotations
import math

class Point:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def distance_to(self, other: "Point") -> float:
        return math.sqrt((self.x - other.x)**2 + (self.y - other.y)**2)

    # vector operations
    def __add__(self, other: "Point"):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Point"):
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, factor: float | int):
        return Point(self.x * factor, self.y * factor)

    __rmul__ = __mul__

    def __iadd__(self, other: "Point"):
        self.x += other.x
        self.y += other.y
        return self

    def __isub__(self, other: "Point"):
        self.x -= other.x
        self.y -= other.y
        return self
