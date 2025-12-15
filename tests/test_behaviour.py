import unittest
from types import SimpleNamespace
from phase2.behaviour import GreedyDistanceBehaviour
from phase2.driver import Driver
from phase2.point import Point
from phase2.request import Request


class TestBehaviour(unittest.TestCase):

    def test_greedy_distance_accepts(self):
        beh = GreedyDistanceBehaviour(threshold=10)
        d = Driver(1, Point(0, 0), 1, behaviour=beh)
        r = Request(1, Point(3, 4), Point(0, 0), creation_time=0)

        offer = SimpleNamespace(driver=d,
                                request=r,
                                estimated_travel_time=5)

        self.assertTrue(beh.decide(d, offer, 0))

    def test_greedy_distance_rejects(self):
        beh = GreedyDistanceBehaviour(threshold=2)
        d = Driver(1, Point(0, 0), 1, behaviour=beh)
        r = Request(1, Point(3, 4), Point(0, 0), creation_time=0)

        offer = SimpleNamespace(driver=d,
                                request=r,
                                estimated_travel_time=5)

        self.assertFalse(beh.decide(d, offer, 0))


if __name__ == "__main__":
    unittest.main()
