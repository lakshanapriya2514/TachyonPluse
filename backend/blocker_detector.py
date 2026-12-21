
import sys
import time
import threading

THRESHOLD_NS = 20_000_000  # 20 milliseconds

TOOL_ID = None
TOOL_NAME = "TachyonPulse Blocker Detector"

start_times = {}


def on_call(code, instruction_offset, callable_obj, arg0):
    # Monitor time.sleep calls
    if callable_obj is time.sleep:
        key = (
            code,
            instruction_offset,
            threading.get_ident()
        )

        start_times[key] = time.perf_counter_ns()


def on_c_return(code, instruction_offset, callable_obj, arg0):
    if callable_obj is time.sleep:

        key = (
            code,
            instruction_offset,
            threading.get_ident()
        )

        start = start_times.pop(key, None)

        if start is not None:
            duration = time.perf_counter_ns() - start

            if duration > THRESHOLD_NS:
                print("\n========== EVENT LOOP BLOCKER ALERT ==========")
                print("Function: time.sleep")
                print("File:", code.co_filename)
                print("Duration:", round(duration / 1_000_000, 2), "ms")
                print("Threshold: 20 ms")
                print("WARNING: Blocking call detected!")


def start_detector():
    global TOOL_ID

    monitoring = sys.monitoring

    # Find an available monitoring tool ID
    for tool_id in range(6):
        if monitoring.get_tool(tool_id) is None:
            TOOL_ID = tool_id
            break

    if TOOL_ID is None:
        raise RuntimeError("No available monitoring tool ID")

    monitoring.use_tool_id(TOOL_ID, TOOL_NAME)

    monitoring.register_callback(
        TOOL_ID,
        monitoring.events.CALL,
        on_call
    )

    monitoring.register_callback(
        TOOL_ID,
        monitoring.events.C_RETURN,
        on_c_return
    )

    monitoring.set_events(
        TOOL_ID,
        monitoring.events.CALL
    )

    print("TachyonPulse Blocker Detector Started")
    print("Monitoring Tool ID:", TOOL_ID)
    print("Threshold: 20 milliseconds")


if __name__ == "__main__":

    start_detector()

    print("\nTesting with a 50ms blocking call...")

    time.sleep(0.05)

    print("\nTesting with a 10ms sleep...")

    time.sleep(0.01)

    print("\nTest completed.")
