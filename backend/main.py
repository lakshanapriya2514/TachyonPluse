
from fastapi import FastAPI
import os
import psutil
# Create our application
app = FastAPI(title="TachyonPulse")


# First API endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to TachyonPulse",
        "status": "Running"
    }


# Second API endpoint
@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }

@app.get("/monitor")
def monitor():

    # Get the current Python process ID
    process_id = os.getpid()

    # Identify the running process
    process = psutil.Process(process_id)

    # Get CPU usage
    cpu_usage = process.cpu_percent(interval=0.1)

    # Get memory usage in MB
    memory_usage = process.memory_info().rss / (1024 * 1024)

    return {
        "process_id": process_id,
        "cpu_usage": cpu_usage,
        "memory_usage_mb": round(memory_usage, 2)
    }
