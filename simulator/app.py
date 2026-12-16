
from fastapi import FastAPI
import asyncio
import time
import psutil
import os

app = FastAPI(title="TachyonPulse Workload Simulator")

# Store memory allocations for testing
memory_storage = []


@app.get("/")
def home():
    return {
        "project": "TachyonPulse",
        "status": "Running",
        "pid": os.getpid()
    }


@app.get("/cpu")
def cpu_workload():
    total = 0

    for i in range(10_000_000):
        total += i * i

    return {
        "task": "CPU workload",
        "result": total
    }


@app.get("/memory")
def memory_workload():
    memory_storage.append(bytearray(10 * 1024 * 1024))

    process = psutil.Process(os.getpid())

    return {
        "task": "Memory workload",
        "memory_mb": round(process.memory_info().rss / 1024 / 1024, 2)
    }


@app.get("/block")
async def blocking_workload():
    time.sleep(10)

    return {
        "task": "Blocking workload",
        "message": "Event loop was blocked for 10 seconds"
    }


@app.get("/async")
async def async_workload():
    await asyncio.sleep(2)

    return {
        "task": "Async workload",
        "message": "Async task completed"
    }
