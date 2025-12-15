# phase2/request_generator.py
import random
from .point import Point
from .request import Request

class RequestGenerator:
    def __init__(self, rate, width, height):
        self.rate = rate
        self.width = width
        self.height = height
        self.next_id = 0

    def maybe_generate(self, time):
        num = random.poisson(self.rate) if hasattr(random, "poisson") else int(random.random() < self.rate)
        new = []
        for _ in range(num):
            p1 = Point(random.uniform(0, self.width), random.uniform(0, self.height))
            p2 = Point(random.uniform(0, self.width), random.uniform(0, self.height))
            req = Request(self.next_id, p1, p2, time)
            self.next_id += 1
            new.append(req)
        return new
