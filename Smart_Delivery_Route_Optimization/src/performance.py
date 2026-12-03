
import time
import random
import csv
import statistics
from pathlib import Path

from graph import Graph
from dijkstra import Dijkstra


class PerformanceAnalyzer:

    def generate_graph(self, size):

        graph = Graph()
        generator = random.Random(size)

        for i in range(size):
            graph.add_location(f"L{i}")

        for i in range(size - 1):
            graph.add_road(
                f"L{i}",
                f"L{i+1}",
                generator.randint(1, 20)
            )

        for i in range(size):
            for j in range(i + 2, size):
                if generator.random() < 0.02:
                    graph.add_road(
                        f"L{i}",
                        f"L{j}",
                        generator.randint(1, 20)
                    )

        return graph

    def measure_execution(self, dijkstra, start, destination):

        start_time = time.perf_counter_ns()

        result = dijkstra.shortest_path(start, destination)

        end_time = time.perf_counter_ns()

        if result is None:
            raise RuntimeError("No route found during benchmarking.")

        return (end_time - start_time) / 1_000_000

    def benchmark(self):

        sizes = [10, 50, 100, 200, 500, 1000]
        warmup_runs = 3
        repeat_runs = 20

        results = []

        print("\n" + "=" * 85)
        print("SMART DELIVERY ROUTE OPTIMIZATION SYSTEM")
        print("PERFORMANCE AND SCALABILITY ANALYSIS")
        print("=" * 85)

        print(f"Warm-up Runs: {warmup_runs}")
        print(f"Measurement Runs: {repeat_runs}")

        print("\n" + "-" * 85)
        print(
            f"{'Locations':<12}"
            f"{'Average (ms)':<16}"
            f"{'Median (ms)':<16}"
            f"{'Minimum (ms)':<16}"
            f"{'Maximum (ms)':<16}"
        )
        print("-" * 85)

        for size in sizes:

            graph = self.generate_graph(size)
            dijkstra = Dijkstra(graph)

            start = "L0"
            destination = f"L{size - 1}"

            for _ in range(warmup_runs):
                self.measure_execution(
                    dijkstra,
                    start,
                    destination
                )

            measurements = []

            for _ in range(repeat_runs):
                execution_time = self.measure_execution(
                    dijkstra,
                    start,
                    destination
                )

                measurements.append(execution_time)

            average_time = statistics.mean(measurements)
            median_time = statistics.median(measurements)
            minimum_time = min(measurements)
            maximum_time = max(measurements)

            results.append({
                "Locations": size,
                "Average_ms": round(average_time, 6),
                "Median_ms": round(median_time, 6),
                "Minimum_ms": round(minimum_time, 6),
                "Maximum_ms": round(maximum_time, 6)
            })

            print(
                f"{size:<12}"
                f"{average_time:<16.6f}"
                f"{median_time:<16.6f}"
                f"{minimum_time:<16.6f}"
                f"{maximum_time:<16.6f}"
            )

        print("-" * 85)

        print("\nSCALABILITY ANALYSIS")

        baseline = results[0]["Average_ms"]

        for result in results:

            if baseline > 0:
                ratio = result["Average_ms"] / baseline
            else:
                ratio = 0

            print(
                f"{result['Locations']} locations: "
                f"{ratio:.2f}x baseline execution time"
            )

        reports_path = (
            Path(__file__).resolve().parents[1] / "reports"
        )

        reports_path.mkdir(parents=True, exist_ok=True)

        output_file = reports_path / "performance_results.csv"

        with open(output_file, "w", newline="", encoding="utf-8") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "Locations",
                    "Average_ms",
                    "Median_ms",
                    "Minimum_ms",
                    "Maximum_ms"
                ]
            )

            writer.writeheader()
            writer.writerows(results)

        print("\nBenchmark results saved successfully.")
        print("File:", output_file)


if __name__ == "__main__":

    analyzer = PerformanceAnalyzer()
    analyzer.benchmark()
