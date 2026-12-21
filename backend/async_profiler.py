
import subprocess
import sys


def capture_async_stacks(pid):

    command = [
        sys.executable,
        "-m",
        "profiling.sampling",
        "dump",
        str(pid),
        "--async-aware",
        "--async-mode",
        "all"
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode == 0:
            return {
                "success": True,
                "output": result.stdout,
                "error": None
            }

        return {
            "success": False,
            "output": None,
            "error": result.stderr
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "output": None,
            "error": "Profiler timed out"
        }


if __name__ == "__main__":

    pid = int(input("Enter running Python process PID: "))

    report = capture_async_stacks(pid)

    print("\nASYNC PROFILER REPORT")
    print(report)
