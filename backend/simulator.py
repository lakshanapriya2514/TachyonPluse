
import time


def cpu_workload(duration=3):
    """
    Simulate CPU-intensive work.
    """

    start_time = time.perf_counter()

    total = 0
    iterations = 0

    while time.perf_counter() - start_time < duration:
        total += iterations
        iterations += 1

    elapsed_time = time.perf_counter() - start_time

    return {
        "total": total,
        "iterations": iterations,
        "execution_time": round(elapsed_time, 2)
    }
