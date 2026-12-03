import networkx as nx
import matplotlib.pyplot as plt


class RouteVisualizer:

    def __init__(self, graph):
        self.graph = graph

    def visualize(self, route=None):

        network = nx.Graph()

        for location, roads in self.graph.graph.items():
            for neighbor, distance in roads.items():
                network.add_edge(location, neighbor, weight=distance)

        positions = nx.spring_layout(network, seed=42)

        plt.figure(figsize=(10, 7))

        nx.draw_networkx_nodes(
            network,
            positions,
            node_color="skyblue",
            node_size=1800
        )

        nx.draw_networkx_labels(
            network,
            positions,
            font_size=10,
            font_weight="bold"
        )

        nx.draw_networkx_edges(
            network,
            positions,
            edge_color="gray",
            width=2
        )

        edge_labels = nx.get_edge_attributes(network, "weight")

        nx.draw_networkx_edge_labels(
            network,
            positions,
            edge_labels=edge_labels
        )

        if route and len(route) > 1:
            route_edges = list(zip(route, route[1:]))

            nx.draw_networkx_edges(
                network,
                positions,
                edgelist=route_edges,
                edge_color="red",
                width=4
            )

        plt.title("Smart Delivery Route Optimization System")
        plt.axis("off")
        plt.tight_layout()
        plt.show()


if __name__ == "__main__":

    from graph import Graph

    delivery_graph = Graph()

    delivery_graph.add_road("Warehouse", "A", 4)
    delivery_graph.add_road("Warehouse", "B", 2)
    delivery_graph.add_road("A", "C", 5)
    delivery_graph.add_road("B", "C", 1)
    delivery_graph.add_road("B", "D", 7)
    delivery_graph.add_road("C", "E", 3)
    delivery_graph.add_road("D", "E", 2)

    visualizer = RouteVisualizer(delivery_graph)

    route = ["Warehouse", "B", "C", "E", "D", "E", "C", "A"]

    visualizer.visualize(route)
