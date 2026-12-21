
import time
import urllib.request
import statistics
from concurrent.futures import ThreadPoolExecutor

URL = "http://127.0.0.1:8000"
TOTAL_REQUESTS = 1000
CONCURRENCY = 10

def make_request(_):
    start = time.perf_counter()

    try:
        with urllib.request.urlopen(URL, timeout=10) as response:
            response.read()
            latency = (time.perf_counter() - start) * 1000
            return latency, response.status == 200

    except Exception as e:
        print("Request failed:", e)
        return None, False


print("Starting TachyonPulse benchmark...")
print("Requests:", TOTAL_REQUESTS)
print("Concurrency:", CONCURRENCY)

start_time = time.perf_counter()

with ThreadPoolExecutor(max_workers=CONCURRENCY) as executor:
    results = list(executor.map(make_request, range(TOTAL_REQUESTS)))

total_time = time.perf_counter() - start_time

latencies = sorted(
    latency for latency, success in results
    if latency is not None and success
)

success_count = len(latencies)
failed_count = TOTAL_REQUESTS - success_count

if latencies:
    print("\n===== BENCHMARK RESULTS =====")
    print("Successful requests:", success_count)
    print("Failed requests:", failed_count)
    print("Average latency:", round(statistics.mean(latencies), 3), "ms")
    print("Median latency:", round(statistics.median(latencies), 3), "ms")
    print("P95 latency:", round(latencies[int(len(latencies)*0.95)-1], 3), "ms")
    print("P99 latency:", round(latencies[int(len(latencies)*0.99)-1], 3), "ms")
    print("Minimum latency:", round(min(latencies), 3), "ms")
    print("Maximum latency:", round(max(latencies), 3), "ms")
    print("Throughput:", round(success_count / total_time, 2), "requests/sec")

print("Total execution time:", round(total_time, 3), "seconds")
