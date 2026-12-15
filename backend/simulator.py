
import time
import os

def cpu_workload():

    # Get the current process ID
    process_id = os.getpid()

    print("CPU workload started")
    print("Process ID:", process_id)

    start_time = time.time()
    total = 0

    while time.time() - start_time < 60:
        for i in range(10000):
            total += i

    print("CPU workload completed")
    print("Final result:", total)


if __name__ == "__main__":
    cpu_workload()
