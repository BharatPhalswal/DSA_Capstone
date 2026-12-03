
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graph import Graph


class TestGraph(unittest.TestCase):

    def setUp(self):
        self.graph = Graph()

    def test_add_location(self):
        self.graph.add_location("Warehouse")
        self.assertIn("Warehouse", self.graph.graph)

    def test_add_road(self):
        self.graph.add_road("Warehouse", "A", 4)
        self.assertEqual(self.graph.graph["Warehouse"]["A"], 4)
        self.assertEqual(self.graph.graph["A"]["Warehouse"], 4)

    def test_multiple_roads(self):
        self.graph.add_road("Warehouse", "A", 4)
        self.graph.add_road("Warehouse", "B", 2)
        self.assertEqual(len(self.graph.graph["Warehouse"]), 2)

    def test_invalid_distance(self):
        self.graph.add_road("Warehouse", "A", 0)
        self.assertNotIn("Warehouse", self.graph.graph)


if __name__ == "__main__":
    unittest.main()
