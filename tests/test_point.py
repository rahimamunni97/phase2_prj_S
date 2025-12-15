import unittest
from phase2.point import Point


class TestPoint(unittest.TestCase):

    def test_distance(self):
        p1 = Point(0, 0)
        p2 = Point(3, 4)
        self.assertEqual(p1.distance_to(p2), 5)

    def test_add(self):
        p1 = Point(1, 2)
        p2 = Point(3, 4)
        p3 = p1 + p2
        self.assertEqual((p3.x, p3.y), (4, 6))

    def test_sub(self):
        p1 = Point(5, 7)
        p2 = Point(2, 3)
        p3 = p1 - p2
        self.assertEqual((p3.x, p3.y), (3, 4))

    def test_mul(self):
        p1 = Point(2, 3)
        p2 = p1 * 2
        self.assertEqual((p2.x, p2.y), (4, 6))


if __name__ == "__main__":
    unittest.main()
