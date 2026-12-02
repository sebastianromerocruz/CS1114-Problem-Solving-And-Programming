from random import random


class Weapon:
    def __init__(self, name, power):
        self.name = name
        self.power = power
        self.brittleness = round(random(), 2)

    def get_power_boost(self):
        return round(self.power * self.brittleness, 2)
