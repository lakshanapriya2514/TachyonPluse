
import time
import urllib.request

URL = "http://127.0.0.1:8000/fast"
REQUEST_COUNT = 1000


def run_benchmark():

    print("Starting benchmark...")
    print("Total requests:", REQUEST_COUNT)

    start_time = time.perf_counter()

    successful_requests = 0

    for i in range(REQUEST_COUNT):
        try:
            with urllib.request.urlopen(URL, timeout=5) as response:
                if response.status == 200:
                    successful_requests += 1

        except Exception as error:
            print("Request failed:", error)
            break

    end_time = time.perf_counter()

    total_time = end_time - start_time

    print("\n========== BENCHMARK RESULTS ==========")
    print("Successful requests:", successful_requests)
    print("Total time:", round(total_time, 3), "seconds")

    if successful_requests > 0:
        print(
            "Average time per request:",
            round((total_time / successful_requests) * 1000, 3),
            "ms"
        )

    return total_time


if __name__ == "__main__":
    run_benchmark()
