# Smart Delivery Route Optimization System

A Python-based academic project that models a delivery network as a weighted, undirected graph, finds shortest routes with Dijkstra's algorithm, creates a delivery sequence using a nearest-next greedy strategy, visualizes the resulting route, and benchmarks shortest-path execution time on generated graphs.

## Project information

- **Student:** Bharat Phalswal
- **Roll number:** 2601560013
- **Project type:** MCA Data Structures and Algorithms project
- **Primary language:** Python

> The roll number is included here for the academic project package. If this repository will be public, consider removing it from this README and keeping it only in your private submission document.

## Features

1. Loads delivery roads and orders from CSV files.
2. Represents locations and roads using an adjacency-list graph.
3. Uses a custom min-heap priority queue.
4. Finds a shortest path with Dijkstra's algorithm.
5. Builds a delivery sequence by repeatedly selecting the reachable pending delivery with the smallest current route distance.
6. Displays the delivery network and visualizes the scheduled route.
7. Benchmarks shortest-path execution on generated networks and saves measurements to `reports/performance_results.csv`.
8. Includes unit tests for graph operations, shortest paths, scheduling, and input validation.

## Technology

- Python 3.10 or later recommended
- NetworkX
- Matplotlib
- Python standard library: `csv`, `pathlib`, `time`, `random`, `statistics`, `unittest`

## Folder structure

```text
Smart_Delivery_Route_Optimization/
├── data/
│   ├── deliveries.csv
│   └── locations.csv
├── docs/
│   ├── PROJECT_DOCUMENTATION.md
│   └── ALGORITHMS_AND_COMPLEXITY.md
├── reports/
│   └── performance_results.csv
├── src/
│   ├── delivery.py
│   ├── dijkstra.py
│   ├── graph.py
│   ├── main.py
│   ├── performance.py
│   ├── priority_queue.py
│   ├── route_visualizer.py
│   ├── scheduler.py
│   └── utils.py
├── tests/
│   ├── test_dijkstra.py
│   ├── test_graph.py
│   ├── test_scheduler.py
│   └── test_validation.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

### 1. Download or clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Smart_Delivery_Route_Optimization
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the URL of your GitHub repository.

### 2. Create and activate a virtual environment (recommended)

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Run the application

From the project root directory:

```bash
python src/main.py
```

The menu provides these options:

| Option | Operation |
|---|---|
| 1 | Display delivery network |
| 2 | Add a new delivery |
| 3 | View all deliveries |
| 4 | Find shortest route |
| 5 | Optimize delivery schedule |
| 6 | Visualize optimized route |
| 7 | Run performance benchmark |
| 8 | Exit |

The initial warehouse is named `Warehouse`. The scheduler starts each schedule from this location.

## Run the tests

From the project root:

```bash
python -m unittest discover -s tests -v
```

The project was checked with all **17 included unit tests passing** in the development environment. Run the command above on your own machine to verify your local setup.

## Input data

- `data/locations.csv` contains the road connections and distances. Its headers must be `Location`, `Connected_Location`, and `Distance`.
- `data/deliveries.csv` contains the initial delivery orders. Its headers must be `Delivery_ID`, `Customer`, `Location`, and `Priority`.

Distances must be positive numbers. Delivery locations must exist in the loaded network.

## Important implementation notes

- Roads are undirected: a road entered from A to B is also available from B to A with the same distance.
- The route scheduler is a **greedy nearest-next heuristic**. It repeatedly chooses the closest reachable pending delivery from the current location. It is not a proof of the globally shortest possible tour.
- Priority is stored and displayed with each delivery, but the current greedy scheduling algorithm does **not** use priority to choose the next delivery.
- Deliveries added through menu option 2 are held in memory for the current application run. They are not written back to `deliveries.csv`; the original CSV remains unchanged.
- The benchmark generates synthetic graphs. Execution times depend on the computer and current system load, so recorded values should be treated as measurements from one run rather than universal performance guarantees.

## Screenshots and academic submission

The uploaded source archive did not contain a screenshots folder. Add your own genuine application screenshots if your course submission or GitHub repository requires visual evidence. Do not add screenshots that do not correspond to the final version of the code.

See `docs/PROJECT_DOCUMENTATION.md` for the project overview and `docs/ALGORITHMS_AND_COMPLEXITY.md` for algorithm explanations and complexity analysis.
