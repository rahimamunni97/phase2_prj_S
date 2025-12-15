import unittest
from phase2.dispatch_policy import NearestNeighborPolicy, GlobalGreedyPolicy
from phase2.driver import Driver
from phase2.point import Point
from phase2.request import Request
from phase2.behaviour import GreedyDistanceBehaviour


class TestDispatchPolicy(unittest.TestCase):

    def test_nearest_neighbor(self):
        d1 = Driver(1, Point(0, 0), 1, GreedyDistanceBehaviour(100))
        d2 = Driver(2, Point(10, 10), 1, GreedyDistanceBehaviour(100))
        r = Request(1, Point(1, 1), Point(0, 0), 0)

        out = NearestNeighborPolicy().assign([d1, d2], [r], 0)
        self.assertEqual(out[0][0].id, 1)

    def test_global_greedy_multiple(self):
        d1 = Driver(1, Point(0, 0), 1, None)
        d2 = Driver(2, Point(10, 10), 1, None)

        r1 = Request(1, Point(1, 1), Point(0, 0), 0)
        r2 = Request(2, Point(9, 9), Point(0, 0), 0)

        out = GlobalGreedyPolicy().assign([d1, d2], [r1, r2], 0)
        ids = {pair[0].id for pair in out}
        self.assertEqual(ids, {1, 2})


if __name__ == "__main__":
    unittest.main()
