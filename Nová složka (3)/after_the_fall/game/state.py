from dataclasses import dataclass, field
from typing import Dict, List
import random

@dataclass
class Player:
    name: str = "Survivor"
    health: int = 100
    hunger: int = 100
    thirst: int = 100
    day: int = 1
    location_index: int = 0
    inventory: Dict[str, int] = field(default_factory=lambda: {
        "water": 2, "food": 2, "scrap": 3, "wood": 2
    })
    shelter_level: int = 0
    encountered_survivors: List[str] = field(default_factory=list)

    def clamp(self):
        self.health = max(0, min(100, self.health))
        self.hunger = max(0, min(100, self.hunger))
        self.thirst = max(0, min(100, self.thirst))

    @property
    def alive(self):
        return self.health > 0

    def advance_time(self):
        self.day += 1
        self.hunger -= 8
        self.thirst -= 11
        if self.hunger <= 0:
            self.health -= 8
        if self.thirst <= 0:
            self.health -= 12
        self.clamp()

    def consume(self, item: str):
        if self.inventory.get(item, 0) <= 0:
            return False
        self.inventory[item] -= 1
        if item == "food":
            self.hunger = min(100, self.hunger + 30)
        elif item == "water":
            self.thirst = min(100, self.thirst + 35)
        else:
            return False
        return True

    def add_item(self, item: str, amount: int = 1):
        self.inventory[item] = self.inventory.get(item, 0) + amount

    def build_shelter(self):
        cost = {"wood": 4, "scrap": 3}
        if any(self.inventory.get(k, 0) < v for k, v in cost.items()):
            return False
        for key, amount in cost.items():
            self.inventory[key] -= amount
        self.shelter_level += 1
        return True
