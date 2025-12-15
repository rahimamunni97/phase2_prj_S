# phase2/dispatch_policy.py
from __future__ import annotations
from .driver import Driver
from .request import Request

class DispatchPolicy:
    def assign(self, drivers, requests, time):
        raise NotImplementedError


class NearestNeighborPolicy(DispatchPolicy):
    def assign(self, drivers, requests, time):
        idle = [d for d in drivers if d.status == "IDLE"]
        waiting = [r for r in requests if r.status == "WAITING"]

        # SAFETY CHECK: no idle drivers or no waiting requests
        if not idle or not waiting:
            return []

        pairs = []
        for req in waiting:
            if not idle:  # no more idle drivers
                break
            closest = min(idle, key=lambda d: d.position.distance_to(req.pickup))
            pairs.append((closest, req))
            idle.remove(closest)

        return pairs




class GlobalGreedyPolicy(DispatchPolicy):
    def assign(self, drivers, requests, time):
        idle = [d for d in drivers if d.status == "IDLE"]
        waiting = [r for r in requests if r.status == "WAITING"]

        all_pairs = []
        for d in idle:
            for r in waiting:
                dist = d.position.distance_to(r.pickup)
                all_pairs.append(((d, r), dist))

        all_pairs.sort(key=lambda x: x[1])

        assigned_drivers = set()
        assigned_requests = set()

        final = []
        for (driver, req), dist in all_pairs:
            if driver.id not in assigned_drivers and req.id not in assigned_requests:
                final.append((driver, req))
                assigned_drivers.add(driver.id)
                assigned_requests.add(req.id)

        return final
