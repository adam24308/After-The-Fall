import unittest
from game.state import Player
from game.world import CITY, scavenge
from game.systems import resolve_encounter

class GameTests(unittest.TestCase):
    def test_consuming_food_restores_hunger(self):
        p = Player(hunger=30)
        self.assertTrue(p.consume("food"))
        self.assertEqual(p.hunger, 60)

    def test_consuming_missing_water_fails(self):
        p = Player(inventory={"water": 0})
        self.assertFalse(p.consume("water"))

    def test_shelter_requires_materials(self):
        p = Player(inventory={"wood": 3, "scrap": 3})
        self.assertFalse(p.build_shelter())
        self.assertEqual(p.shelter_level, 0)

    def test_shelter_consumes_materials(self):
        p = Player(inventory={"wood": 4, "scrap": 3})
        self.assertTrue(p.build_shelter())
        self.assertEqual(p.shelter_level, 1)
        self.assertEqual(p.inventory["wood"], 0)

    def test_encounter_keeps_health_in_range(self):
        p = Player(health=5)
        resolve_encounter(p, "Brute")
        self.assertGreaterEqual(p.health, 0)
        self.assertLessEqual(p.health, 100)

    def test_city_has_multiple_locations(self):
        self.assertGreaterEqual(len(CITY), 5)

if __name__ == "__main__":
    unittest.main()
