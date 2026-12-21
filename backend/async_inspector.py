
import asyncio


async def inspect_async_tasks():
    tasks = asyncio.all_tasks()

    results = []

    for task in tasks:
        task_info = {
            "task_name": task.get_name(),
            "coroutine": task.get_coro().__qualname__,
            "state": "completed" if task.done() else "pending",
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
