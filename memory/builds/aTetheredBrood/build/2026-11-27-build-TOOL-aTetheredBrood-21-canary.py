# **Serves:** research TOOL-aTetheredBrood-21
# **Caused-by:** TOOL-aTetheredBrood-21
"""HUP canary: one long Git Bash that records every HUP it is sent, beside a loop of the real shell read
counting how each read ends. Read-only; all in one kill-on-close job this process joins."""
import ctypes, os, subprocess, sys, time, json, collections
from ctypes import wintypes
for k in list(os.environ):
    if k.startswith(("CLAUDE_", "PROCMON_")):
        del os.environ[k]
kit, secs, scratch = sys.argv[1], float(sys.argv[2]), sys.argv[3]
K = ctypes.WinDLL("kernel32", use_last_error=True)
K.CreateJobObjectW.restype = wintypes.HANDLE; K.GetCurrentProcess.restype = wintypes.HANDLE
K.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
K.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
JOB = K.CreateJobObjectW(None, None)
lim = (ctypes.c_ubyte * 144)(); ctypes.cast(ctypes.byref(lim, 16), ctypes.POINTER(wintypes.DWORD))[0] = 0x2000
assert K.SetInformationJobObject(JOB, 9, lim, 144) and K.AssignProcessToJobObject(JOB, K.GetCurrentProcess())
sys.path.insert(0, kit); import owner
log = os.path.join(scratch, "hup.log").replace("\\", "/")
canary = subprocess.Popen(["C:/Program Files/Git/usr/bin/bash.exe", "-c",
    "trap 'echo HUP $(date +%%s) >> \"%s\"' HUP; echo $$; while :; do /usr/bin/sleep 1; done" % log],
    stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
cpid = canary.stdout.readline().strip().decode()
ends, t0, durs = collections.Counter(), time.monotonic(), []
while time.monotonic() - t0 < secs:
    t = time.monotonic()
    try:
        owner.read_msys_identities(); ends["ok"] += 1
    except owner.OwnerRefused as e:
        ends[str(e).split(": ", 1)[-1]] += 1
    durs.append(time.monotonic() - t)
huped = open(log).read().split("\n") if os.path.exists(log) else []
durs.sort()
print(json.dumps({"secs": secs, "canary_msys_pid": cpid, "hups_to_canary": [h for h in huped if h],
                  "reads": dict(ends), "read_s_median": round(durs[len(durs)//2], 2), "read_s_max": round(durs[-1], 2)}))
