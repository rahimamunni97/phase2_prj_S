import unittest
from phase2.point import Point
from phase2.request import Request


class TestRequest(unittest.TestCase):

    def test_lifecycle(self):
        r = Request(1, Point(0, 0), Point(1, 1), creation_time=0)
        self.assertEqual(r.status, "WAITING")

        r.mark_assigned(10)
        self.assertEqual(r.status, "ASSIGNED")

        r.mark_picked(20)
        self.assertEqual(r.status, "PICKED")

        r.mark_delivered(30)
        self.assertEqual(r.status, "DELIVERED")

    def test_wait_time(self):
        r = Request(1, Point(0, 0), Point(1, 1), creation_time=0)
        r.update_wait(5)
        self.assertEqual(r.wait_time, 5)


if __name__ == "__main__":
    unittest.main()
