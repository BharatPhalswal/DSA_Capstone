# Algorithms and Complexity Analysis

Let:

- `V` be the number of locations (vertices).
- `E` be the number of roads (edges).
- `D` be the number of delivery orders.

The graph is stored as an adjacency list. The roads are undirected and have positive weights.

## 1. Graph Representation

Each location is a dictionary key. Its value is another dictionary containing neighboring locations and the corresponding road distances.

- Adding a location: **O(1)** average.
- Adding an undirected road: **O(1)** average dictionary operations.
- Displaying the complete adjacency list: **O(V + E)**.

## 2. Min-Heap Priority Queue

The custom priority queue stores `(priority, item)` pairs in a binary min-heap.

- Insert: **O(log V)**.
- Extract minimum: **O(log V)**.
- Check whether it is empty: **O(1)**.
- Heap storage: **O(V)** for a queue containing up to V entries in the usual Dijkstra analysis; this implementation may insert updated entries, so the number of queued entries can grow with successful relaxations.

## 3. Dijkstra's Shortest-Path Algorithm

The algorithm initializes all distances to infinity, sets the source distance to zero, and repeatedly extracts the smallest tentative distance. It relaxes the outgoing edges and records parent locations to reconstruct the path.

With an adjacency list and binary min-heap, the standard upper-bound time complexity is **O((V + E) log V)**, commonly written as **O(E log V)** for connected sparse graphs. Space complexity is **O(V + E)** including the graph, distance and parent structures, and priority queue.

The implementation uses lazy duplicate heap entries rather than decrease-key. Stale entries are skipped when extracted.

## 4. Greedy Delivery Scheduler

For each delivery-selection step, the scheduler runs Dijkstra from the current location to each pending delivery. In the worst case, it runs Dijkstra approximately:

`D + (D - 1) + ... + 1 = D(D + 1) / 2`

times.

Using `O((V + E) log V)` per shortest-path run, the overall worst-case upper bound is:

**O(D² (V + E) log V)**

The scheduler also stores the selected paths and schedule. It is a nearest-next heuristic and does not solve the general globally optimal traveling-salesperson problem.

## 5. Route Visualization

NetworkX constructs a graph from the adjacency list, and Matplotlib draws the graph and selected route. Rendering cost depends on the layout algorithm and graph size. The spring layout used here is a force-directed layout; its practical runtime can grow substantially as the graph becomes larger.

## 6. Performance Benchmark

The benchmark creates connected weighted graphs with different numbers of locations, performs warm-up runs, and records repeated Dijkstra execution times. It reports average, median, minimum, and maximum time in milliseconds.

The benchmark measures only the shortest-path call; graph generation and plotting are outside the timed interval. Results are machine-dependent and should be interpreted as observations, not as a formal proof of asymptotic complexity.

## 7. Complexity Summary

| Component | Time Complexity | Space Complexity |
|---|---|---|
| Add location | O(1) average | O(1) additional |
| Add road | O(1) average | O(1) additional |
| Display graph | O(V + E) | O(1) auxiliary |
| Heap insert | O(log V) | O(1) additional |
| Heap extract-min | O(log V) | O(1) additional |
| Dijkstra | O((V + E) log V) standard bound | O(V + E) including graph |
| Greedy scheduler | O(D² (V + E) log V) upper bound | O(V + E + D) excluding stored path output |

