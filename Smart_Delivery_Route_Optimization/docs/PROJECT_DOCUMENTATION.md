# Project Documentation

## Smart Delivery Route Optimization System

**Student:** Bharat Phalswal  
**Roll Number:** 2601560013  
**Project Area:** Data Structures and Algorithms  
**Implementation Language:** Python

## 1. Introduction

The Smart Delivery Route Optimization System is a console-based Python application for representing a small delivery network and planning delivery visits. Locations are modeled as vertices in a weighted graph, while roads are represented as edges carrying distance values.

The application reads its network and initial delivery records from CSV files. It can display the network, accept a new delivery for the current session, list orders, calculate a shortest route between two locations, create a greedy delivery schedule, visualize the scheduled path, and measure Dijkstra execution time on generated networks.

## 2. Problem Statement

When several delivery locations are connected by roads of different distances, selecting routes manually can be inefficient. The project demonstrates how graph data structures and shortest-path algorithms can support route planning and how a simple greedy strategy can produce a practical delivery sequence.

## 3. Objectives

- Represent a delivery network using an adjacency-list graph.
- Store road distances as edge weights.
- Implement a custom min-heap priority queue.
- Calculate shortest paths using Dijkstra's algorithm.
- Build a delivery sequence using a nearest-next greedy approach.
- Display the route network and highlight the scheduled route.
- Measure algorithm execution time for graphs of different sizes.
- Verify core behavior with automated unit tests.

## 4. System Requirements

### Software

- Python 3.10 or later recommended
- PyCharm or another Python IDE
- NetworkX
- Matplotlib

### Input files

`locations.csv` contains the network edges. `deliveries.csv` contains the initial delivery orders. Both files must remain inside the `data` folder so the application can locate them.

## 5. System Modules

| Module | Responsibility |
|---|---|
| `graph.py` | Creates and displays the weighted adjacency-list graph |
| `priority_queue.py` | Implements a min-heap priority queue |
| `dijkstra.py` | Finds a shortest path and its distance |
| `delivery.py` | Defines delivery records and manages the delivery list |
| `scheduler.py` | Builds a nearest-next greedy delivery sequence |
| `route_visualizer.py` | Draws the network and highlights the selected route |
| `performance.py` | Generates test graphs and measures Dijkstra execution time |
| `utils.py` | Provides input validation and heading display helpers |
| `main.py` | Loads CSV data and runs the interactive menu |

## 6. Application Workflow

1. The application starts and loads the road data from `locations.csv`.
2. It loads the initial orders from `deliveries.csv`.
3. The menu allows the user to select an operation.
4. For shortest-route queries, Dijkstra's algorithm calculates the minimum-distance path between the selected locations.
5. For scheduling, the greedy scheduler starts at `Warehouse`, repeatedly selects the nearest reachable pending delivery, and moves the current location to that delivery.
6. The application reports completed and unscheduled deliveries and the total traveled distance for the selected sequence.
7. The visualization option displays the network and highlights the combined scheduled route.
8. The benchmark option measures shortest-path execution over generated graphs and writes the results to the reports folder.

## 7. Sample Network

The supplied network contains the following roads:

| From | To | Distance (km) |
|---|---|---:|
| Warehouse | A | 4 |
| Warehouse | B | 2 |
| A | C | 5 |
| B | C | 1 |
| B | D | 7 |
| C | E | 3 |
| D | E | 2 |

For the supplied network, the shortest route from `Warehouse` to `E` is:

`Warehouse -> B -> C -> E`

Total distance: **6 km**.

## 8. Delivery Scheduling

The scheduler starts at `Warehouse`. At each step it calculates the shortest route from the current location to every pending delivery location and selects the reachable delivery with the smallest distance. It then repeats from the selected delivery location.

This is a greedy nearest-next heuristic. It is straightforward and demonstrates how shortest-path results can be reused for a scheduling task. It does not guarantee a globally optimal route through all delivery locations. The current implementation displays priority values but does not include them in the selection rule.

## 9. Testing

The project includes 17 unit tests across four test files:

- Graph creation, road insertion, and invalid distance handling.
- Dijkstra shortest distance, path reconstruction, invalid locations, and disconnected locations.
- Delivery scheduling, total distance, first selected delivery, and disconnected delivery handling.
- Location and distance input validation.

Run the tests from the project root:

```bash
python -m unittest discover -s tests -v
```

All 17 included tests passed when the supplied ZIP was checked in the preparation environment.

## 10. Limitations

- The scheduler uses a greedy nearest-next rule and may not find the globally shortest delivery tour.
- Priority values are stored and displayed but do not currently influence scheduling order.
- Deliveries added through the menu are kept in memory only and are not saved to the CSV file.
- The supplied network is a small demonstration dataset; real road networks may require map data, traffic conditions, and additional constraints.
- Benchmark timings vary with hardware, Python version, and system load.

## 11. Future Enhancements

- Add an option to save newly created deliveries to CSV.
- Add priority-aware scheduling with a clearly defined priority policy.
- Compare the greedy route with alternative scheduling heuristics.
- Support larger datasets and road-network imports.
- Add delivery capacity, time-window, and traffic constraints.
- Generate benchmark charts from the saved CSV measurements.

## 12. Conclusion

The project demonstrates the use of graphs, a custom min-heap priority queue, Dijkstra's shortest-path algorithm, greedy scheduling, visualization, and performance measurement in a practical delivery-planning example. The modular structure and unit tests make the application easier to understand, run, and extend.
