
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graph import Graph
from delivery import Delivery
from scheduler import DeliveryScheduler


class TestScheduler(unittest.TestCase):

    def setUp(self):
        self.graph = Graph()

        self.graph.add_road("Warehouse", "A", 4)
        self.graph.add_road("Warehouse", "B", 2)
        self.graph.add_road("A", "C", 5)
        self.graph.add_road("B", "C", 1)
        self.graph.add_road("B", "D", 7)
        self.graph.add_road("C", "E", 3)
        self.graph.add_road("D", "E", 2)

        self.deliveries = [
            Delivery(1, "Rahul", "A", 2),
            Delivery(2, "Aman", "C", 1),
            Delivery(3, "Priya", "E", 3),
            Delivery(4, "Rohit", "D", 2)
        ]

        self.scheduler = DeliveryScheduler(
            self.graph,
            self.deliveries
        )

    def test_all_deliveries_scheduled(self):
        schedule, distance, pending = (
            self.scheduler.schedule_deliveries("Warehouse")
        )

        self.assertEqual(len(schedule), 4)
        self.assertEqual(len(pending), 0)

    def test_total_distance(self):
        schedule, distance, pending = (
            self.scheduler.schedule_deliveries("Warehouse")
        )

        self.assertEqual(distance, 18)

    def test_first_delivery(self):
        schedule, distance, pending = (
            self.scheduler.schedule_deliveries("Warehouse")
        )

        self.assertEqual(schedule[0][0].customer, "Aman")

    def test_disconnected_delivery(self):
        self.graph.add_location("Isolated")

        deliveries = [
            Delivery(5, "Karan", "Isolated", 1)
        ]

        scheduler = DeliveryScheduler(self.graph, deliveries)

        schedule, distance, pending = (
            scheduler.schedule_deliveries("Warehouse")
        )

        self.assertEqual(len(schedule), 0)
        self.assertEqual(len(pending), 1)


if __name__ == "__main__":
    unittest.main()
