# phase2/driver.py
from __future__ import annotations
from .point import Point
from .request import Request

class Driver:
    def __init__(self, id: int, position: Point, speed: float, behaviour):
        self.id = id
        self.position = position
        self.speed = speed

        self.status = "IDLE"
        self.current_request: Request | None = None
        self.behaviour = behaviour
        self.history: list[dict] = []

    def assign_request(self, request: Request, time: int):
        self.current_request = request
        request.mark_assigned(self.id)
        self.status = "TO_PICKUP"

    def target_point(self):
        if self.status == "TO_PICKUP":
            return self.current_request.pickup
        if self.status == "TO_DROPOFF":
            return self.current_request.dropoff
        return None

    def step(self, dt: float):
        target = self.target_point()
        if not target:
            return

        dist = self.position.distance_to(target)
        if dist <= self.speed * dt:
            # reached
            self.position = target
            return

        direction = (target - self.position) * (1 / dist)
        self.position += direction * (self.speed * dt)

    def complete_pickup(self, time: int):
        # mark request picked
        self.current_request.mark_picked(time)

        # change driver status
        self.status = "TO_DROPOFF"


    def complete_dropoff(self, time: int):
        # mark request delivered
        self.current_request.mark_delivered(time)

        # record history
        self.history.append({"completed_at": time})

        # driver becomes idle
        self.current_request = None
        self.status = "IDLE"
