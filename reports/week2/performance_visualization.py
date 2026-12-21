
import matplotlib.pyplot as plt

# CPU usage samples from your 30-second test
cpu_data = [
    33.2, 7.1, 12.6, 7.5, 6.7, 7.5, 7.2, 37.9, 32.9, 12.3,
    8.2, 13.8, 13.9, 28.9, 45.0, 21.2, 16.1, 11.6, 2.9, 8.1,
    16.4, 10.9, 10.8, 10.4, 10.3, 10.4, 10.3, 10.3, 10.8, 10.8
]

memory_data = [
    65.8, 65.7, 65.8, 65.8, 65.5, 65.4, 65.3, 67.3, 67.7, 66.1,
    65.5, 65.5, 65.4, 65.7, 67.7, 66.4, 65.4, 65.4, 65.3, 65.5,
    65.5, 65.4, 65.4, 65.2, 65.2, 65.2, 65.2, 65.2, 65.2, 65.2
]

seconds = list(range(1, 31))

plt.figure(figsize=(10, 5))
plt.plot(seconds, cpu_data, marker="o")
plt.title("TachyonPulse - CPU Usage")
plt.xlabel("Time (seconds)")
plt.ylabel("CPU Usage (%)")
plt.grid(True)
plt.savefig("cpu_usage.png")
plt.show()

plt.figure(figsize=(10, 5))
plt.plot(seconds, memory_data, marker="o")
plt.title("TachyonPulse - Memory Usage")
plt.xlabel("Time (seconds)")
plt.ylabel("Memory Usage (%)")
plt.grid(True)
plt.savefig("memory_usage.png")
plt.show()

print("Performance graphs generated successfully!")
