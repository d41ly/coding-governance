# **Serves:** journal TOOL-aTetheredBrood-10
# **Caused-by:** TOOL-aTetheredBrood-10
"""AC13 of TOOL-aTetheredBrood-10: the probe TOOL-aReapedSpinner-13 owes.

A fixture bar holds a PRIVATE turnstile, a second fixture bar waits on it, and the holder's runner
is ended by signal 9. The waiter's output is read for the dead-holder line, and the wait from the
kill to that line is measured. Fixtures only: one scratch repository under a short temp path and a
turnstile directory of its own, never the node's. This process puts itself in a kill-on-close job
first, so every process it starts ends when it exits; the job's member count is read at the end.
Run from the repository root: python <this file>. Windows only, as the job is.
"""
import ctypes as C
import ctypes.wintypes as W
import os
import shutil
import subprocess
import sys
import tempfile

k = C.WinDLL("kernel32", use_last_error=True)
k.CreateJobObjectW.restype = W.HANDLE
k.GetCurrentProcess.restype = W.HANDLE
k.AssignProcessToJobObject.argtypes = [W.HANDLE, W.HANDLE]
k.SetInformationJobObject.argtypes = [W.HANDLE, C.c_int, C.c_void_p, W.DWORD]
k.QueryInformationJobObject.argtypes = [W.HANDLE, C.c_int, C.c_void_p, W.DWORD, C.c_void_p]

job = k.CreateJobObjectW(None, None)
info = (C.c_ubyte * 144)()
C.cast(C.byref(info, 16), C.POINTER(W.DWORD))[0] = 0x2000  # KILL_ON_JOB_CLOSE
assert k.SetInformationJobObject(job, 9, info, 144), C.get_last_error()
assert k.AssignProcessToJobObject(job, k.GetCurrentProcess()), C.get_last_error()

BASH = r"C:\Program Files\Git\bin\bash.exe"
repo = os.getcwd().replace("\\", "/")
work = tempfile.mkdtemp(prefix="ts9-").replace("\\", "/")
env = {x: v for x, v in os.environ.items() if not x.startswith(("CLAUDE", "PROCMON_", "GATE_", "GOV_OWNERS"))}

DRIVER = r'''
set -u
R=$1/fx-repo; H=$1/host; S=$2
mkdir -p "$R/tools/run-gates" "$R/tools/lib" "$R/fx" "$H"
cp "$S/tools/run-gates/run-gates.sh" "$S/tools/run-gates/gate-profiles.txt" "$R/tools/run-gates/"
cp "$S/tools/run-gates/gate-fingerprint.sh" "$R/tools/run-gates/" 2>/dev/null || true
cp "$S/tools/lib/resolve-python.sh" "$R/tools/lib/"
printf '#!/usr/bin/env bash\nsleep "${TS_LONG:-90}"\nexit 0\n' > "$R/fx/long.sh"
printf '%s\n' '[ {"name": "long", "argv": ["bash", "fx/long.sh"]} ]' > "$R/tools/gate-legs.json"
( cd "$R" && git init -q --template= -b main . && git add -A && git -c user.name=fx -c user.email=fx@fx commit -qm seed ) || { echo "probe: fixture repo failed"; exit 2; }
export GATE_TURNSTILE_DIR=$H GATE_FULL=1 GATE_TURNSTILE_TICK=2
( cd "$R" && bash tools/run-gates/run-gates.sh ) > "$1/holder.out" 2>&1 &
B=$H/gate-bar-beacon
for _ in $(seq 1 600); do [ -s "$B/pid" ] && break; sleep 0.1; done
[ -s "$B/pid" ] || { echo "probe: the holder never took the turnstile"; tail -5 "$1/holder.out"; exit 2; }
hp=$(cat "$B/pid")
( cd "$R" && TS_LONG=0 bash tools/run-gates/run-gates.sh ) > "$1/waiter.out" 2>&1 &
wp=$!
sleep 4
grep -q 'GATE ok' "$1/holder.out" && { echo "probe: the holder finished before the kill"; exit 2; }
t0=$(date +%s%N)
kill -9 "$hp" || { echo "probe: holder pid $hp could not be signalled"; tail -8 "$1/holder.out"; exit 2; }
echo "probe: holder runner $hp ended by signal 9"
seen=""
for _ in $(seq 1 1200); do
  if grep -q 'dead holder' "$1/waiter.out"; then seen=$(date +%s%N); break; fi
  kill -0 "$wp" 2>/dev/null || break
  sleep 0.1
done
wait "$wp"; wx=$?
if [ -n "$seen" ]; then
  echo "probe: dead-holder line after $(( (seen - t0) / 1000000 )) ms (tick ${GATE_TURNSTILE_TICK}s)"
else
  echo "probe: NO dead-holder line; waiter exit $wx"
fi
echo "probe: waiter exit $wx"
grep -E 'dead holder|gates (GREEN|RED)' "$1/waiter.out" | head -3 | sed 's/^/waiter: /'
'''

out = subprocess.run([BASH, "-c", DRIVER, "probe", work, repo], env=env, capture_output=True, text=True, timeout=240)
print(out.stdout.rstrip())
if out.stderr.strip():
    print("stderr:", out.stderr.strip()[-600:])


class Acct(C.Structure):
    _fields_ = [("a", C.c_ubyte * 32), ("faults", W.DWORD), ("total", W.DWORD), ("active", W.DWORD), ("term", W.DWORD)]


acct = Acct()
k.QueryInformationJobObject(job, 1, C.byref(acct), C.sizeof(acct), None)
print("probe: job members still alive besides this process:", acct.active - 1)
shutil.rmtree(work, ignore_errors=True)
