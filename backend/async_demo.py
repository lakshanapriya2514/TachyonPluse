
import asyncio
import json

from async_inspector import inspect_async_tasks


async def database_task():
    print("Database task started")
    await asyncio.sleep(5)
    print("Database task completed")


async def api_task():
    print("API task started")
    await asyncio.sleep(3)
    print("API task completed")


async def background_task():
    print("Background task started")
    await asyncio.sleep(4)
    print("Background task completed")


async def main():

    # Create asynchronous tasks
    asyncio.create_task(database_task(), name="Database")
    asyncio.create_task(api_task(), name="API")
    asyncio.create_task(background_task(), name="Background")

    # Allow tasks to start
    await asyncio.sleep(1)

    # Inspect all active tasks
    results = await inspect_async_tasks()

    # Display JSON output
    print("\n========== ASYNC TASK INSPECTION ==========\n")

    print(json.dumps(results, indent=4))

    # Wait for remaining tasks to complete
    await asyncio.sleep(5)


if __name__ == "__main__":
    asyncio.run(main())
