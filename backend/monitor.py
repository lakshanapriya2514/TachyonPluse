
import psutil
import os
import time

# Get current Python process
process = psutil.Process(os.getpid())

# Get Process ID
pid = process.pid

# Measure CPU usage
process.cpu_percent(interval=1)

cpu_usage = process.cpu_percent(interval=1)

# Measure RAM usage
memory_info = process.memory_info()

memory_mb = memory_info.rss / (1024 * 1024)

# Display results
print("TachyonPulse Process Monitor")
print("----------------------------")

print("Process ID:", pid)
print("CPU Usage:", cpu_usage, "%")
print("RAM Usage:", round(memory_mb, 2), "MB")
