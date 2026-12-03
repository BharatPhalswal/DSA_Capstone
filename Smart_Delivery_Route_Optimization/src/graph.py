
class Graph:

    def __init__(self):
        self.graph = {}

    def add_location(self, location):
        if location not in self.graph:
            self.graph[location] = {}

    def add_road(self, source, destination, distance):
        if distance <= 0:
            print("Distance must be greater than zero.")
            return

        self.add_location(source)
        self.add_location(destination)

        self.graph[source][destination] = distance
        self.graph[destination][source] = distance

    def display_graph(self):
        print("\n--- DELIVERY NETWORK ---")

        for location, roads in self.graph.items():
            print(location, "->", roads)


if __name__ == "__main__":

    delivery_graph = Graph()

    delivery_graph.add_road("Warehouse", "A", 4)
    delivery_graph.add_road("Warehouse", "B", 2)
    delivery_graph.add_road("A", "C", 5)
    delivery_graph.add_road("B", "C", 1)
    delivery_graph.add_road("B", "D", 7)
    delivery_graph.add_road("C", "E", 3)
    delivery_graph.add_road("D", "E", 2)

    delivery_graph.display_graph()
