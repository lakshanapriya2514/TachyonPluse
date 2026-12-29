
from fastapi import FastAPI
import asyncio
from fastapi import WebSocket, WebSocketDisconnect
import time
import psutil
import os
from fastapi.middleware.cors import CORSMiddleware
from backend.blocker_detector import start_detector
from backend.async_profiler import capture_async_stacks
from pathlib import Path
from backend.differential_profiler import compare_profiles
PROJECT_ROOT = Path(__file__).resolve().parent.parent
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.on_event("startup")
def enable_blocker_detector():
    start_detector()


# Used to simulate memory growth
memory_storage = []


@app.get("/")
def home():
    return {
        "message": "TachyonPulse Workload Simulator",
        "status": "Running"
    }


# 1. CPU Spike Simulation
@app.get("/cpu")
async def cpu_spike():
    start = time.time()
    total = 0

    while time.time() - start < 12:
        total += 1

    return {
        "task": "CPU Spike",
        "iterations": total
    }


# 2. Memory Growth Simulation
@app.get("/memory")
def memory_growth():
    memory_storage.append("TachyonPulse " * 100000)

    return {
        "task": "Memory Growth",
        "memory_blocks": len(memory_storage)
    }


# 3. Event Loop Blocker Simulation


@app.get("/block")
async def event_loop_blocker():
    time.sleep(0.05)

    return {
        "task": "Event Loop Blocker",
        "blocking_time": "50 ms",
        "status": "completed"
    }


# 4. Normal Async Task
@app.get("/async")
async def normal_async():
    await asyncio.sleep(2)

    return {
        "task": "Normal Async",
        "message": "Completed without blocking the event loop"
    }


@app.get("/fast")
async def fast_route():
    await asyncio.sleep(0.01)

    return {
        "message": "Fast route completed"
    }

# 5. Async Stack Profiling API
@app.get("/profile/async/{pid}")
def profile_async(pid: int):

    report = capture_async_stacks(pid)

    return {
        "task": "Async Stack Profiling",
        "process_id": pid,
        "report": report
    }
@app.get("/metrics")
def get_metrics():

    process = psutil.Process(os.getpid())

    cpu_usage = process.cpu_percent(interval=0.1)

    memory_usage = process.memory_info().rss / (1024 * 1024)

    return {
        "process_id": process.pid,
        "cpu_usage": round(cpu_usage, 2),
        "memory_usage": round(memory_usage, 2),
        "status": "running"
    }


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()

    # Get the current Python server process
    process = psutil.Process(os.getpid())

    # Initialize CPU measurement
    process.cpu_percent(interval=None)

    try:
        while True:
            # Measure CPU usage
            start_time = time.perf_counter()
            cpu_usage = process.cpu_percent(interval=None)

            # Measure memory usage in MB
            memory_usage = (
                process.memory_info().rss / (1024 * 1024)
            )

            # Count system-wide active processes
            active_processes = len(psutil.pids())
            response_time = (time.perf_counter() - start_time) * 1000
            # Send live metrics to React
            await websocket.send_json({
                "message": "TachyonPulse WebSocket Connected",
                "status": "running",
                "cpu_usage": round(cpu_usage, 2),
                "memory_usage": round(memory_usage, 2),
                "active_processes": active_processes,
                "response_time": round(response_time, 2)
            })

            # Update every 2 seconds
            await asyncio.sleep(2)

    except WebSocketDisconnect:
        print("WebSocket client disconnected")
@app.get("/profile/diff")
async def differential_profile():

    before_file = PROJECT_ROOT / "tachyonpulse.folded"
    after_file = PROJECT_ROOT / "tachyonpulse_active.folded"

    comparison = compare_profiles(before_file, after_file)

    # Sort by the largest percentage-point changes
    comparison.sort(
        key=lambda result: abs(result["change_percent"]),
        reverse=True
    )

    return {
        "total_stacks_compared": len(comparison),
        "top_results": comparison[:10]
    }