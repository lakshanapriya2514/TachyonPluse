from fastapi.responses import FileResponse
from pathlib import Path
from fastapi import FastAPI
import psutil
import os
from simulator import cpu_workload
app = FastAPI(title="TachyonPulse")




@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }


@app.get("/monitor")
def monitor():

    process = psutil.Process(os.getpid())

    cpu_usage = process.cpu_percent(interval=1)

    memory = process.memory_info()

    memory_mb = memory.rss / (1024 * 1024)

    return {
        "process_id": process.pid,
        "cpu_usage_percent": cpu_usage,
        "memory_usage_mb": round(memory_mb, 2)
    }



@app.get("/system")
def system_monitor():

    # Overall CPU usage
    cpu_usage = psutil.cpu_percent(interval=1)

    # Overall RAM information
    memory = psutil.virtual_memory()

    # Convert bytes into GB
    total_ram = memory.total / (1024 ** 3)
    available_ram = memory.available / (1024 ** 3)
    used_ram = memory.used / (1024 ** 3)

    return {
        "cpu_usage_percent": cpu_usage,
        "ram_total_gb": round(total_ram, 2),
        "ram_used_gb": round(used_ram, 2),
        "ram_available_gb": round(available_ram, 2),
        "ram_usage_percent": memory.percent
    }

@app.get("/simulate")
def simulate():
    result = cpu_workload(3)

    return {
        "message": "CPU simulation completed",
        "simulation_result": result
    }
@app.get("/dashboard")
def dashboard():

    return {
        "system_monitor": system_monitor(),
        "process_monitor": monitor()
    }


@app.get("/")
def home():
    return FileResponse(
        Path(__file__).parent / "frontend" / "index.html"
    )