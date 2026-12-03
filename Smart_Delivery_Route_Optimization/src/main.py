import csv
from pathlib import Path

from graph import Graph
from dijkstra import Dijkstra
from delivery import Delivery, DeliveryManager
from scheduler import DeliveryScheduler
from route_visualizer import RouteVisualizer
from performance import PerformanceAnalyzer
from utils import get_valid_location, display_heading


class DeliverySystem:

    def __init__(self):
        self.graph = Graph()
        self.manager = DeliveryManager()
        self.dijkstra = None
        self.last_route = []
        self.load_data()
        self.dijkstra = Dijkstra(self.graph)

    def load_data(self):

        base_path = Path(__file__).resolve().parents[1]
        data_path = base_path / "data"

        locations_file = data_path / "locations.csv"
        deliveries_file = data_path / "deliveries.csv"

        with open(locations_file, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                self.graph.add_road(
                    row["Location"].strip(),
                    row["Connected_Location"].strip(),
                    float(row["Distance"])
                )

        with open(deliveries_file, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                self.manager.add_delivery(
                    Delivery(
                        int(row["Delivery_ID"]),
                        row["Customer"].strip(),
                        row["Location"].strip(),
                        int(row["Priority"])
                    )
                )

    def add_delivery(self):

        display_heading("ADD NEW DELIVERY")

        customer = input("Enter customer name: ").strip()

        if not customer:
            print("Customer name cannot be empty.")
            return

        location = get_valid_location(
            self.graph,
            "Enter delivery location: "
        )

        while True:
            try:
                priority = int(input("Enter priority (1-3): "))

                if priority in [1, 2, 3]:
                    break

                print("Priority must be 1, 2 or 3.")

            except ValueError:
                print("Please enter a valid number.")

        delivery_id = max(
            [d.delivery_id for d in self.manager.deliveries],
            default=0
        ) + 1

        delivery = Delivery(
            delivery_id,
            customer,
            location,
            priority
        )

        self.manager.add_delivery(delivery)
        self.last_route = []

        print("Delivery added successfully.")

    def find_shortest_route(self):

        display_heading("FIND SHORTEST ROUTE")

        start = get_valid_location(
            self.graph,
            "Enter starting location: "
        )

        destination = get_valid_location(
            self.graph,
            "Enter destination: "
        )

        result = self.dijkstra.shortest_path(start, destination)

        if result:
            path, distance = result
            print("\nShortest Route:", " -> ".join(path))
            print("Total Distance:", distance, "km")
        else:
            print("No route available.")

    def schedule_deliveries(self):

        display_heading("DELIVERY SCHEDULING")

        if not self.manager.deliveries:
            print("No deliveries available.")
            return

        scheduler = DeliveryScheduler(
            self.graph,
            self.manager.deliveries
        )

        schedule, total_distance, pending = (
            scheduler.schedule_deliveries("Warehouse")
        )

        combined_route = []

        for index, (delivery, path, distance) in enumerate(schedule, 1):

            print(f"\nDelivery {index}: {delivery.customer}")
            print("Route:", " -> ".join(path))
            print("Distance:", distance, "km")
            print("Priority:", delivery.priority)

            if combined_route:
                combined_route.extend(path[1:])
            else:
                combined_route.extend(path)

        print("\nTotal Distance:", total_distance, "km")
        print("Completed Deliveries:", len(schedule))
        print("Unscheduled Deliveries:", len(pending))

        self.last_route = combined_route

    def visualize_route(self):

        display_heading("ROUTE VISUALIZATION")

        if not self.last_route:
            print("Please schedule deliveries first.")
            return

        visualizer = RouteVisualizer(self.graph)
        visualizer.visualize(self.last_route)

    def run_benchmark(self):

        display_heading("PERFORMANCE ANALYSIS")

        analyzer = PerformanceAnalyzer()
        analyzer.benchmark()

    def menu(self):

        while True:

            print("\n")
            print("=" * 50)
            print("SMART DELIVERY ROUTE OPTIMIZATION SYSTEM")
            print("=" * 50)

            print("1. Display Delivery Network")
            print("2. Add New Delivery")
            print("3. View All Deliveries")
            print("4. Find Shortest Route")
            print("5. Optimize Delivery Schedule")
            print("6. Visualize Optimized Route")
            print("7. Performance Benchmark")
            print("8. Exit")

            choice = input("\nEnter your choice: ").strip()

            if choice == "1":
                self.graph.display_graph()

            elif choice == "2":
                self.add_delivery()

            elif choice == "3":
                self.manager.display_deliveries()

            elif choice == "4":
                self.find_shortest_route()

            elif choice == "5":
                self.schedule_deliveries()

            elif choice == "6":
                self.visualize_route()

            elif choice == "7":
                self.run_benchmark()

            elif choice == "8":
                print("Thank you for using Smart Delivery System.")
                break

            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    try:
        system = DeliverySystem()
        system.menu()

    except FileNotFoundError as error:
        print("Required CSV file not found:", error)

    except (ValueError, KeyError) as error:
        print("Invalid CSV data:", error)
