import asyncio
import json

async def database_task():
    await asyncio.sleep(5)


async def api_task():
    await asyncio.sleep(3)


async def inspect_async_tasks():
    tasks = asyncio.all_tasks()

    results = []

    for task in tasks:
        task_info = {
            "task_name": task.get_name(),
            "coroutine": task.get_coro()._qualname_,
            "state": "pending" if not task.done() else "completed",
            "stack": []
        }

        for frame in task.get_stack():
            frame_info = {
                "function": frame.f_code.co_name,
                "file": frame.f_code.co_filename,
                "line": frame.f_lineno
            }

            task_info["stack"].append(frame_info)

        results.append(task_info)

    return results


async def main():
    asyncio.create_task(database_task())
    asyncio.create_task(api_task())

    await asyncio.sleep(1)

    results = await inspect_async_tasks()
    print(json.dumps(results, indent=4))
    for task in results:
        print("\nTask:", task["task_name"])
        print("Coroutine:", task["coroutine"])
        print("State:", task["state"])

        for frame in task["stack"]:
            print("Function:", frame["function"])
            print("File:", frame["file"])
            print("Line:", frame["line"])

    await asyncio.sleep(5)


asyncio.run(main())