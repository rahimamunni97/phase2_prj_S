# phase2/request.py
from __future__ import annotations
from .point import Point

class Request:
    def __init__(self, id: int, pickup: Point, dropoff: Point, creation_time: int):
        self.id = id
        self.pickup = pickup
        self.dropoff = dropoff
        self.creation_time = creation_time

        self.status = "WAITING"
        self.assigned_driver_id = None
        self.wait_time = 0

    def is_active(self):
        return self.status in ("WAITING", "ASSIGNED", "PICKED")

    def update_wait(self, current_time: int):
        self.wait_time = current_time - self.creation_time

    def mark_assigned(self, driver_id: int):
        self.status = "ASSIGNED"
        self.assigned_driver_id = driver_id

    def mark_picked(self, t: int):
        self.status = "PICKED"

    def mark_delivered(self, t: int):
        self.status = "DELIVERED"

    def mark_expired(self, t: int):
        self.status = "EXPIRED"
