"""churn.py <s> — a measure-legs fixture leg: silent, starting a short-lived child about four times a second for s seconds.

TOOL-dRedressedBar-18, AC7. Each child lives far shorter than one census scan, so the census of this
leg's tree sees little CPU, while the job's exact accounting sees every child's. The job veto is what
keeps this leg from reading STALLED.

Each child burns 0.1 s of its own CPU time and this process sleeps 0.15 s after it, so the count of
children follows the clock and not the host's speed, and this process's own CPU, which the tree's
delta does see, stays small on a fast host (TOOL-dSteadyBar-4 S4).
"""
import subprocess
import sys
import time

CHILD = "import time\nwhile time.process_time() < 0.1: pass"
exe = getattr(sys, "_base_executable", None) or sys.executable
end = time.monotonic() + float(sys.argv[1])
while time.monotonic() < end:
    subprocess.run([exe, "-I", "-c", CHILD], check=False)
    time.sleep(0.15)
sys.exit(0)
