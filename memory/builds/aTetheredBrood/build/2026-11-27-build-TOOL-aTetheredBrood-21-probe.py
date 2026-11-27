# **Serves:** research TOOL-aTetheredBrood-21
# **Caused-by:** TOOL-aTetheredBrood-21
"""TOOL-aTetheredBrood-21 probe: read-only. Every child sits in one kill-on-close job; this process joins it,
so its exit ends them all. CLAUDE_* and PROCMON_* scrubbed."""
import ctypes, os, subprocess, sys, time, json
from ctypes import wintypes
for k in list(os.environ):
    if k.startswith(("CLAUDE_", "PROCMON_")):
        del os.environ[k]
sys.path.insert(0, sys.argv[1]); import owner
K = ctypes.WinDLL("kernel32", use_last_error=True)
K.CreateJobObjectW.restype = wintypes.HANDLE; K.GetCurrentProcess.restype = wintypes.HANDLE; K.OpenProcess.restype = wintypes.HANDLE
K.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]; K.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
K.QueryInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD, ctypes.c_void_p]; K.CloseHandle.argtypes = [wintypes.HANDLE]
JOB = K.CreateJobObjectW(None, None)
lim = (ctypes.c_ubyte * 144)(); ctypes.cast(ctypes.byref(lim, 16), ctypes.POINTER(wintypes.DWORD))[0] = 0x2000
assert K.SetInformationJobObject(JOB, 9, lim, 144)
assert K.AssignProcessToJobObject(JOB, K.GetCurrentProcess())
BASH = "C:/Program Files/Git/usr/bin/bash.exe"
NT = ctypes.WinDLL("ntdll")
def read_job_pids():
    buf = (ctypes.c_ulonglong * 2050)(); K.QueryInformationJobObject(JOB, 3, buf, ctypes.sizeof(buf), None)
    return [int(buf[1 + i]) for i in range(int(buf[0] >> 32))]
def run_suspend(pid, on):
    h = K.OpenProcess(0x0800, False, pid); f = NT.NtSuspendProcess if on else NT.NtResumeProcess
    f(wintypes.HANDLE(h)); K.CloseHandle(h)
def read_images():
    return {r["winpid"]: r["image"] for r in owner.read_process_table()}
def read():
    t = time.monotonic()
    try:
        got = owner.read_msys_identities(); err = None
    except owner.OwnerRefused as e:
        got, err = {}, str(e)
    return got, err, time.monotonic() - t
mode = sys.argv[2]
out = {"mode": mode}
if mode == "suspend":
    # ten Git Bash sleepers; suspend k of them; read; is each suspended one count 0, and what is the read's cost?
    kids = [subprocess.Popen([BASH, "-c", "exec /usr/bin/sleep 120"], stdin=subprocess.DEVNULL,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) for _ in range(10)]
    time.sleep(3)
    sleepers = [p for p, im in read_images().items() if p in read_job_pids() and im.lower() == "sleep.exe"]
    rows = []
    for k in (0, 1, 3, 6):
        for p in sleepers[:k]: run_suspend(p, True)
        got, err, dt = read()
        rows.append({"suspended": k, "err": err, "secs": round(dt, 2),
                     "count0": [p for p in sleepers if p in got and got[p]["count"] == 0],
                     "missing": [p for p in sleepers if p not in got],
                     "susp": sleepers[:k]})
        for p in sleepers[:k]: run_suspend(p, False)
    out["rows"] = rows
elif mode == "nohup":
    # one bash runs `nohup sleep 300 &`, then sleeps; sample members, images and msys rows for 6 s
    burn = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    burners = [subprocess.Popen([sys.executable, "-c", "while 1: pass"]) for _ in range(burn)]
    time.sleep(1 if burn else 0)
    sh = subprocess.Popen([BASH, "-c", "nohup /usr/bin/sleep 300 >/dev/null 2>&1 & echo ok; exec /usr/bin/sleep 300"],
                          stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    sh.stdout.readline()
    t0 = time.monotonic(); samples = []
    while time.monotonic() - t0 < 8:
        im = read_images(); mem = [p for p in read_job_pids() if im.get(p, "").lower() in ("bash.exe", "nohup.exe", "sleep.exe")]
        got, err, dt = read()
        samples.append({"t": round(time.monotonic() - t0, 2), "read_s": round(dt, 2), "err": err,
                        "members": {"%d %s" % (p, im.get(p)): (None if p not in got else got[p]["count"]) for p in mem}})
    out["samples"] = samples
    for b in burners: b.kill()
elif mode == "load":
    os.environ[owner.OWNER_NAMES[0]] = "probe0000session"
    forks = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    # the shell read alone vs under N cpu burners plus M Git Bash sleepers: rows with count 0 among live sleepers
    burn, n = int(sys.argv[3]), int(sys.argv[4])
    kids = [subprocess.Popen([BASH, "-c", "exec /usr/bin/sleep 300"], stdin=subprocess.DEVNULL,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) for _ in range(20)]
    time.sleep(4)
    sleepers = [p for p, im in read_images().items() if p in read_job_pids() and im.lower() == "sleep.exe"]
    burners = [subprocess.Popen([sys.executable, "-c", "while 1: pass"]) for _ in range(burn)]
    burners += [subprocess.Popen([BASH, "-c", "while :; do /usr/bin/true; done"], stdin=subprocess.DEVNULL, stderr=subprocess.DEVNULL) for _ in range(forks)]
    time.sleep(1)
    rows = []
    for _ in range(n):
        got, err, dt = read()
        rows.append({"secs": round(dt, 2), "err": err, "count0": sum(1 for p in sleepers if p in got and got[p]["count"] == 0),
                     "missing": sum(1 for p in sleepers if p not in got), "of": len(sleepers),
                     "defunct": sum(1 for p in sleepers if p in got and got[p]["count"] == 1 and got[p]["session"] is None),
                     "all_count0": sum(1 for v in got.values() if v["count"] == 0), "rows": len(got)})
    out["rows"] = rows
    for b in burners: b.kill()
print(json.dumps(out))
