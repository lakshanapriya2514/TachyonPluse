
import argparse
import psutil
import subprocess
import sys


def attach_to_process(pid):
    try:
        process = psutil.Process(pid)

        print(f"Process found: {process.name()}")
        print(f"Process ID: {pid}")
        print("Capturing stack trace...\n")

        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "profiling.sampling",
                "dump",
                "-a",
                str(pid)
            ],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode == 0:
            print(result.stdout)
        else:
            print("Stack capture failed!")
            print(result.stderr)

    except psutil.NoSuchProcess:
        print(f"Error: Process {pid} does not exist.")

    except psutil.AccessDenied:
        print(f"Error: Access denied for process {pid}.")
    except subprocess.TimeoutExpired:
       print("Error: Stack capture timed out after 30 seconds.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="TachyonPulse PID Stack Capture Tool"
    )

    parser.add_argument(
        "pid",
        type=int,
        help="Process ID to capture"
    )

    args = parser.parse_args()

    attach_to_process(args.pid)
