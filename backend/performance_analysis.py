
import time
import psutil
import statistics

DURATION = 30
cpu_samples = []
memory_samples = []

print("TachyonPulse - Performance Analysis")
print("Monitoring CPU and Memory for 30 seconds...\n")

for i in range(DURATION):
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent

    cpu_samples.append(cpu)
    memory_samples.append(memory)

    print(
        f"Second {i + 1}: "
        f"CPU: {cpu}% | Memory: {memory}%"
    )

print("\n===== PERFORMANCE SUMMARY =====")

print(f"Average CPU: {statistics.mean(cpu_samples):.2f}%")
print(f"Maximum CPU: {max(cpu_samples):.2f}%")
print(f"Average Memory: {statistics.mean(memory_samples):.2f}%")
print(f"Maximum Memory: {max(memory_samples):.2f}%")
