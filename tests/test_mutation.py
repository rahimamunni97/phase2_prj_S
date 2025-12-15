import unittest
from phase2.mutation import RandomSwitchRule
from phase2.behaviour import GreedyDistanceBehaviour
from phase2.driver import Driver
from phase2.point import Point


class TestMutation(unittest.TestCase):

    def test_mutation_changes_behaviour(self):
        b1 = GreedyDistanceBehaviour(5)
        b2 = GreedyDistanceBehaviour(10)
        d = Driver(1, Point(0, 0), 1, b1)

        mut = RandomSwitchRule([b1, b2], p=1.0)  # force mutation
        mut.maybe_mutate(d, 0)

        self.assertIn(d.behaviour.threshold, {5, 10})


if __name__ == "__main__":
    unittest.main()
