# phase2/behaviour.py
from __future__ import annotations

class DriverBehaviour:
    def decide(self, driver, offer, time):
        raise NotImplementedError


class GreedyDistanceBehaviour(DriverBehaviour):
    def __init__(self, threshold: float):
        self.threshold = threshold

    def decide(self, driver, offer, time):
        return offer.estimated_travel_time <= self.threshold


class LazyBehaviour(DriverBehaviour):
    def __init__(self, idle_threshold):
        self.idle_threshold = idle_threshold
        self.last_busy = 0

    def decide(self, driver, offer, time):
        idle_time = time - self.last_busy
        return idle_time > self.idle_threshold
