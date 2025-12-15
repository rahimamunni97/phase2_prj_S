import unittest
from phase2.driver import Driver
from phase2.point import Point
from phase2.request import Request
from phase2.behaviour import GreedyDistanceBehaviour


class TestDriver(unittest.TestCase):

    def test_assignment_and_pickup(self):
        d = Driver(1, Point(0, 0), speed=5.0, behaviour=GreedyDistanceBehaviour(100))
        r = Request(1, Point(3, 4), Point(10, 10), creation_time=0)

        d.assign_request(r, 0)
        self.assertEqual(d.status, "TO_PICKUP")

        for _ in range(2):
            d.step(1.0)

        self.assertTrue(d.position.distance_to(r.pickup) < 3.0)

    def test_complete_dropoff(self):
        d = Driver(1, Point(0, 0), 5.0, behaviour=None)
        r = Request(1, Point(1, 1), Point(2, 2), creation_time=0)

        d.current_request = r
        d.status = "TO_DROPOFF"
        d.complete_dropoff(10)

        self.assertEqual(r.status, "DELIVERED")
        self.assertEqual(d.status, "IDLE")
        self.assertIsNone(d.current_request)


if __name__ == "__main__":
    unittest.main()
