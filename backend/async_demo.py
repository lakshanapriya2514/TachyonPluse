
import asyncio
import json
import os

from async_inspector import inspect_async_tasks


async def database_task():
    print("Database task started")
    await asyncio.sleep(120)
    print("Database task completed")


async def api_task():
    print("API task started")
    await asyncio.sleep(120)
    print("API task completed")


async def background_task():
    print("Background task started")
    await asyncio.sleep(120)
    print("Background task completed")


async def long_running_task():
    print("Long-running task started")
    await asyncio.sleep(120)
    print("Long-running task completed")


async def main():

    print("TachyonPulse Demo PID:", os.getpid())

    # Create asynchronous tasks
    tasks = [
        asyncio.create_task(database_task(), name="Database"),
        asyncio.create_task(api_task(), name="API"),
        asyncio.create_task(background_task(), name="Background"),
        asyncio.create_task(long_running_task(), name="LongRunning")
    ]

    # Allow tasks to start
    await asyncio.sleep(1)

    # Inspect all active tasks
    results = await inspect_async_tasks()

    print("\n========== ASYNC TASK INSPECTION ==========\n")
    print(json.dumps(results, indent=4))

    # Display currently active tasks
    print("\n========== ACTIVE TASKS ==========\n")

    for task in asyncio.all_tasks():
        print(
            "Task:", task.get_name(),
            "| Done:", task.done(),
            "| Coroutine:", task.get_coro().__qualname__
        )

    # Wait for all tasks to complete
    await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())

