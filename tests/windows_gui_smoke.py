# Copyright © 2026 AmirHosseinHajiMoradkhani
"""CI smoke test: ensure the packaged Windows GUI starts and stays alive."""
import os
import subprocess
import sys
import time
from pathlib import Path

exe = Path(sys.argv[1]).resolve()
if not exe.is_file():
    raise SystemExit(f"GUI executable not found: {exe}")

env = os.environ.copy()
env["QT_QPA_PLATFORM"] = "offscreen"
env["PYTHONFAULTHANDLER"] = "1"

proc = subprocess.Popen(
    [str(exe)],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    encoding="utf-8",
    errors="replace",
    env=env,
)
try:
    deadline = time.monotonic() + 15
    while time.monotonic() < deadline:
        code = proc.poll()
        if code is not None:
            output, _ = proc.communicate(timeout=3)
            raise SystemExit(
                "Packaged GUI exited during startup "
                f"(exit code {code}).\n{output[-12000:]}"
            )
        time.sleep(0.25)
    print("PASS: packaged GUI remained running for 15 seconds.")
finally:
    if proc.poll() is None:
        proc.terminate()
        try:
            output, _ = proc.communicate(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            output, _ = proc.communicate(timeout=5)
        if output:
            print(output[-4000:])
