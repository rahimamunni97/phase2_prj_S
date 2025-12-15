# phase2/mutation.py
import random

class MutationRule:
    def maybe_mutate(self, driver, time):
        raise NotImplementedError


class RandomSwitchRule(MutationRule):
    def __init__(self, behaviours, p=0.02):
        self.behaviours = behaviours
        self.p = p

    def maybe_mutate(self, driver, time):
        if random.random() < self.p:
            driver.behaviour = random.choice(self.behaviours)
