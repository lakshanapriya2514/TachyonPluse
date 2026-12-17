
import asyncio


async def database_task():
    await asyncio.sleep(5)


async def api_task():
    await asyncio.sleep(3)


async def background_task():
    await asyncio.sleep(4)


async def main():
    asyncio.create_task(database_task())
    asyncio.create_task(api_task())
    asyncio.create_task(background_task())

    await asyncio.sleep(1)

    tasks = asyncio.all_tasks()

    print("Async Task Stack Information:")

    for task in tasks:
        print("\nTask:", task.get_name())

        frames = task.get_stack()

        for frame in frames:
            print("Function:", frame.f_code.co_name)
            print("File:", frame.f_code.co_filename)
            print("Line:", frame.f_lineno)

    await asyncio.sleep(5)


asyncio.run(main())
