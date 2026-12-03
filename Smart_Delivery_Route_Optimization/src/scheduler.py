
from dijkstra import Dijkstra


class DeliveryScheduler:

    def __init__(self, graph, deliveries):
        self.graph = graph
        self.deliveries = deliveries
        self.dijkstra = Dijkstra(graph)

    def schedule_deliveries(self, start_location):

        pending = self.deliveries.copy()
        current_location = start_location
        schedule = []
        total_distance = 0

        while pending:

            nearest_delivery = None
            shortest_distance = float('inf')
            shortest_path = None

            for delivery in pending:

                result = self.dijkstra.shortest_path(
                    current_location,
                    delivery.location
                )

                if result is None:
                    continue

                path, distance = result

                if distance < shortest_distance:
                    shortest_distance = distance
                    nearest_delivery = delivery
                    shortest_path = path

            if nearest_delivery is None:
                break

            schedule.append((nearest_delivery, shortest_path, shortest_distance))

            total_distance += shortest_distance
            current_location = nearest_delivery.location

            pending.remove(nearest_delivery)

        return schedule, total_distance, pending


if __name__ == "__main__":

    from graph import Graph
    from delivery import Delivery, DeliveryManager

    delivery_graph = Graph()

    delivery_graph.add_road("Warehouse", "A", 4)
    delivery_graph.add_road("Warehouse", "B", 2)
    delivery_graph.add_road("A", "C", 5)
    delivery_graph.add_road("B", "C", 1)
    delivery_graph.add_road("B", "D", 7)
    delivery_graph.add_road("C", "E", 3)
    delivery_graph.add_road("D", "E", 2)

    manager = DeliveryManager()

    manager.add_delivery(Delivery(1, "Rahul", "A", 2))
    manager.add_delivery(Delivery(2, "Aman", "C", 1))
    manager.add_delivery(Delivery(3, "Priya", "E", 3))
    manager.add_delivery(Delivery(4, "Rohit", "D", 2))

    scheduler = DeliveryScheduler(delivery_graph, manager.deliveries)

    schedule, total_distance, pending = scheduler.schedule_deliveries("Warehouse")

    print("\n--- OPTIMIZED DELIVERY SCHEDULE ---")

    for index, (delivery, path, distance) in enumerate(schedule, 1):
        print(f"\nDelivery {index}: {delivery.customer}")
        print("Route:", " -> ".join(path))
        print("Distance:", distance, "km")

    print("\nTotal Distance:", total_distance, "km")
    print("Unscheduled Deliveries:", len(pending))
