from dataclasses import dataclass
import random

@dataclass
class Location:
    name: str
    description: str
    loot_bonus: int = 0
    survivor: str | None = None

CITY = [
    Location("Cedar Street", "A silent avenue beneath cracked apartment towers.", 0),
    Location("Northside Market", "Shelves are scattered across a looted grocery store.", 2, "Mara"),
    Location("Riverside Clinic", "An abandoned clinic with a dim emergency light.", 1, "Elias"),
    Location("Old Transit Hub", "A station swallowed by weeds and dust.", 1),
    Location("Municipal Library", "The reading rooms are quiet. Someone has been here.", 1, "June"),
    Location("West Residential Block", "A row of boarded homes and empty gardens.", 2),
    Location("Industrial Yard", "Rain taps against rusted warehouse roofs.", 3),
]

def scavenge(location, rng=None):
    rng = rng or random
    pools = ["water", "food", "scrap", "wood"]
    found = rng.choice(pools)
    amount = 1 + (1 if rng.random() < 0.18 + location.loot_bonus * 0.04 else 0)
    return found, amount

def travel_index(current, rng=None):
    rng = rng or random
    choices = [i for i in range(len(CITY)) if i != current]
    return rng.choice(choices)
