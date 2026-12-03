
from graph import Graph
from priority_queue import PriorityQueue


class Dijkstra:

    def __init__(self, graph):
        self.graph = graph

    def shortest_path(self, start, destination):

        if start not in self.graph.graph or destination not in self.graph.graph:
            return None

        distances = {location: float('inf') for location in self.graph.graph}
        parents = {}

        pq = PriorityQueue()

        distances[start] = 0
        pq.insert(0, start)

        while not pq.is_empty():

            current_distance, current_location = pq.extract_min()

            if current_distance > distances[current_location]:
                continue

            if current_location == destination:
                break

            for neighbor, weight in self.graph.graph[current_location].items():

                new_distance = current_distance + weight

                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    parents[neighbor] = current_location
                    pq.insert(new_distance, neighbor)

        if distances[destination] == float('inf'):
            return None

        path = []
        current = destination

        while current != start:
            path.append(current)
            current = parents[current]

        path.append(start)
        path.reverse()

        return path, distances[destination]


if __name__ == "__main__":

    delivery_graph = Graph()

    delivery_graph.add_road("Warehouse", "A", 4)
    delivery_graph.add_road("Warehouse", "B", 2)
    delivery_graph.add_road("A", "C", 5)
    delivery_graph.add_road("B", "C", 1)
    delivery_graph.add_road("B", "D", 7)
    delivery_graph.add_road("C", "E", 3)
    delivery_graph.add_road("D", "E", 2)

    dijkstra = Dijkstra(delivery_graph)

    result = dijkstra.shortest_path("Warehouse", "E")

    if result:
        path, distance = result
        print("Shortest Route:", " -> ".join(path))
        print("Total Distance:", distance, "km")
    else:
        print("No route available.")
