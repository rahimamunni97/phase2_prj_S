import unittest
from phase2.simulation import DeliverySimulation
from phase2.driver import Driver
from phase2.request import Request
from phase2.point import Point
from phase2.dispatch_policy import NearestNeighborPolicy
from phase2.behaviour import GreedyDistanceBehaviour
from phase2.mutation import RandomSwitchRule


class TestSimulation(unittest.TestCase):

    def test_simulation_tick_serves_request(self):
        d = Driver(1, Point(0, 0), speed=5.0,
                   behaviour=GreedyDistanceBehaviour(100))

        r = Request(1, Point(1, 1), Point(2, 2), creation_time=0)

        sim = DeliverySimulation(
            drivers=[d],
            requests=[r],
            dispatch_policy=NearestNeighborPolicy(),
            request_generator=None,
            mutation_rule=RandomSwitchRule([d.behaviour], p=0.0),
            timeout=50,
        )

        for _ in range(20):
            sim.tick()

        self.assertEqual(sim.served, 1)


if __name__ == "__main__":
    unittest.main()
