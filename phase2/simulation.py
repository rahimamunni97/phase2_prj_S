from __future__ import annotations


class DeliverySimulation:
    def __init__(self, drivers, requests, dispatch_policy,
                 request_generator, mutation_rule, timeout=50):

        self.time = 0
        self.drivers = drivers                # list[Driver]
        self.requests = requests              # list[Request]
        self.dispatch_policy = dispatch_policy
        self.request_generator = request_generator
        self.mutation_rule = mutation_rule
        self.timeout = timeout

        self.served = 0
        self.expired = 0

        self._time_history = []         #metric for plotting
        self._metrics_history = {
            "mean_wait_time": [],
            "driver_utilization": [],
            "expired_requests": [],
            "delivered_requests": [],
        }
        self._prev_expired = 0


    def tick(self):
        # 1: generate (only if generator exists)
        if self.request_generator is not None:
            new_requests = self.request_generator.maybe_generate(self.time)
            self.requests.extend(new_requests)

        # 2: update waiting
        for r in self.requests:
            if r.status == "WAITING":
                r.update_wait(self.time)
                if r.wait_time > self.timeout:
                    r.mark_expired(self.time)
                    self.expired += 1

        # 3: get assignments
        proposals = self.dispatch_policy.assign(self.drivers, self.requests, self.time)

        # 4: convert proposals to offers
        offers = []
        for driver, req in proposals:
            est = driver.position.distance_to(req.pickup) / driver.speed
            Offer = type("Offer", (), {})
            offer = Offer()
            offer.driver = driver
            offer.request = req
            offer.estimated_travel_time = est
            offers.append(offer)

        # 5: accept
        for offer in offers:
            if offer.driver.behaviour.decide(offer.driver, offer, self.time):
                offer.driver.assign_request(offer.request, self.time)

        # 6: move drivers
        for d in self.drivers:
            d.step(1.0)
            if d.current_request:
                if d.status == "TO_PICKUP" and d.position.distance_to(d.current_request.pickup) < 1.0:
                    d.complete_pickup(self.time)
                elif d.status == "TO_DROPOFF" and d.position.distance_to(d.current_request.dropoff) < 1.0:
                    d.complete_dropoff(self.time)
                    self.served += 1

        # 7: mutate
        for d in self.drivers:
            self.mutation_rule.maybe_mutate(d, self.time)
        # --- 8: save metrics for plots (history) ---

        # save current time
        self._time_history.append(self.time)

        # mean wait time of delivered requests
        self._metrics_history["mean_wait_time"].append(self.average_wait())

        # driver utilization = fraction of drivers currently assigned
        busy_drivers = 0
        for d in self.drivers:
            if d.current_request is not None:
                busy_drivers += 1

        if len(self.drivers) == 0:
            utilization = 0.0
        else:
            utilization = busy_drivers / len(self.drivers)

        self._metrics_history["driver_utilization"].append(utilization)

        # expired requests PER STEP (not total)
        expired_this_step = self.expired - self._prev_expired
        self._prev_expired = self.expired
        self._metrics_history["expired_requests"].append(expired_this_step)

        # delivered requests (cumulative total served)
        self._metrics_history["delivered_requests"].append(self.served)

        self.time += 1
    
    def average_wait(self):
        """
        Compute average wait time of delivered requests.
        If no delivered requests yet, return 0.0.
        """
        delivered = [r for r in self.requests if r.status == "DELIVERED"]
        if not delivered:
            return 0.0
        return sum(r.wait_time for r in delivered) / len(delivered)

    def get_time_history(self):
        return self._time_history

    def get_metrics_history(self):
        return self._metrics_history

    def to_engine_dict(self):
        """
        Convert OO model -> dict structure required by engine.
        """
        return {
            "t": self.time,
            "drivers": [
                {
                    "id": d.id,
                    "x": d.position.x,
                    "y": d.position.y,
                    "speed": d.speed,
                    "target_id": d.current_request.id if d.current_request else None,
                    "tx": d.target_point().x if d.target_point() else None,
                    "ty": d.target_point().y if d.target_point() else None,
                }
                for d in self.drivers
            ],
            "pending": [
                {
                    "id": r.id,
                    "px": r.pickup.x,
                    "py": r.pickup.y,
                    "dx": r.dropoff.x,
                    "dy": r.dropoff.y,
                    "status": r.status.lower(),
                }
                for r in self.requests
                if r.status != "DELIVERED"
            ],
            "served": self.served,
            "expired": self.expired,
        }

