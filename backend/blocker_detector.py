
import asyncio
import time

# Detection threshold: 20 milliseconds
THRESHOLD = 0.020

# Check the event loop every 10 milliseconds
CHECK_INTERVAL = 0.010


async def monitor_event_loop():
    print("Event loop lag monitor started")

    expected_time = time.perf_counter() + CHECK_INTERVAL

    while True:
        await asyncio.sleep(CHECK_INTERVAL)

        actual_time = time.perf_counter()

        # Calculate how late the event loop resumed
        delay = actual_time - expected_time

        if delay > THRESHOLD:
            print("\n========== EVENT LOOP BLOCKER ALERT ==========")
            print("Event loop delay:", round(delay * 1000, 2), "ms")
            print("Threshold: 20 ms")
            print("WARNING: Event loop may be blocked!")

        # Schedule the next expected check
        expected_time = actual_time + CHECK_INTERVAL


def start_detector():
    loop = asyncio.get_running_loop()

    loop.create_task(monitor_event_loop())

    print("TachyonPulse Event Loop Detector Started")
    print("Threshold: 20 milliseconds")

