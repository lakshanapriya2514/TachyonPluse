
import time
import psutil
from datetime import datetime

def monitor_resources(interval=2, duration=60):
    print("TachyonPulse Resource Monitor")
    print("-" * 45)

    start = time.time()

    while time.time() - start < duration:
        cpu = psutil.cpu_percent(interval=None)
        memory = psutil.virtual_memory()

        print(
            f"{datetime.now().strftime('%H:%M:%S')} | "
            f"CPU: {cpu:.1f}% | "
            f"Memory: {memory.percent:.1f}% | "
            f"RAM Used: {memory.used / (1024**2):.2f} MB"
        )

        time.sleep(interval)


if __name__ == "__main__":
    monitor_resources()
    