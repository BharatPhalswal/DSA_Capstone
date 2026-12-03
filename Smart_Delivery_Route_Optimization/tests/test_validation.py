
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graph import Graph
from utils import get_valid_location, get_valid_distance


class TestValidation(unittest.TestCase):

    def setUp(self):
        self.graph = Graph()
        self.graph.add_location("Warehouse")
        self.graph.add_location("A")

    def test_valid_location(self):
        with patch("builtins.input", return_value="Warehouse"):
            result = get_valid_location(self.graph, "Location: ")

        self.assertEqual(result, "Warehouse")

    def test_invalid_then_valid_location(self):
        with patch("builtins.input", side_effect=["X", "A"]):
            result = get_valid_location(self.graph, "Location: ")

        self.assertEqual(result, "A")

    def test_valid_distance(self):
        with patch("builtins.input", return_value="5"):
            result = get_valid_distance()

        self.assertEqual(result, 5)

    def test_invalid_then_valid_distance(self):
        with patch("builtins.input", side_effect=["abc", "-2", "0", "4"]):
            result = get_valid_distance()

        self.assertEqual(result, 4)


if __name__ == "__main__":
    unittest.main()
