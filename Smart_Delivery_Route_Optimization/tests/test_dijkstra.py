
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graph import Graph
from dijkstra import Dijkstra


class TestDijkstra(unittest.TestCase):

    def setUp(self):
        self.graph = Graph()

        self.graph.add_road("Warehouse", "A", 4)
        self.graph.add_road("Warehouse", "B", 2)
        self.graph.add_road("A", "C", 5)
        self.graph.add_road("B", "C", 1)
        self.graph.add_road("B", "D", 7)
        self.graph.add_road("C", "E", 3)
        self.graph.add_road("D", "E", 2)

        self.dijkstra = Dijkstra(self.graph)

    def test_shortest_distance(self):
        result = self.dijkstra.shortest_path("Warehouse", "E")
        self.assertEqual(result[1], 6)

    def test_shortest_path(self):
        result = self.dijkstra.shortest_path("Warehouse", "E")
        self.assertEqual(
            result[0],
            ["Warehouse", "B", "C", "E"]
        )

    def test_invalid_start(self):
        result = self.dijkstra.shortest_path("X", "E")
        self.assertIsNone(result)

    def test_invalid_destination(self):
        result = self.dijkstra.shortest_path("Warehouse", "X")
        self.assertIsNone(result)

    def test_disconnected_graph(self):
        self.graph.add_location("Isolated")
        result = self.dijkstra.shortest_path("Warehouse", "Isolated")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
