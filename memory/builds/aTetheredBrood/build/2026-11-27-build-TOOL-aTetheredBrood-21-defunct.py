# **Serves:** research TOOL-aTetheredBrood-21
# **Caused-by:** TOOL-aTetheredBrood-21
"""A Git Bash sleeper suspended: what do its /proc environ and the reader's row say? One kill-on-close job."""
import ctypes, os, subprocess, sys, time, json
from ctypes import wintypes
for k in list(os.environ):
    if k.startswith(("CLAUDE_", "PROCMON_")):
        del os.environ[k]
K = ctypes.WinDLL("kernel32", use_last_error=True); NT = ctypes.WinDLL("ntdll")
K.CreateJobObjectW.restype = wintypes.HANDLE; K.GetCurrentProcess.restype = wintypes.HANDLE; K.OpenProcess.restype = wintypes.HANDLE
K.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
K.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
K.CloseHandle.argtypes = [wintypes.HANDLE]
JOB = K.CreateJobObjectW(None, None)
lim = (ctypes.c_ubyte * 144)(); ctypes.cast(ctypes.byref(lim, 16), ctypes.POINTER(wintypes.DWORD))[0] = 0x2000
assert K.SetInformationJobObject(JOB, 9, lim, 144) and K.AssignProcessToJobObject(JOB, K.GetCurrentProcess())
sys.path.insert(0, sys.argv[1]); import owner
os.environ[owner.OWNER_NAMES[0]] = "probe0000session"
BASH = "C:/Program Files/Git/usr/bin/bash.exe"
p = subprocess.Popen([BASH, "-c", "echo $$; exec /usr/bin/sleep 120"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE)
mpid = p.stdout.readline().strip().decode(); time.sleep(2)
win = int(open("/dev/null").name and 0) if False else None
got = owner.read_msys_identities()
win = next(w for w, v in got.items() if str(v["msys_pid"]) == mpid)
before = {k: got[win][k] for k in ("count", "session")}
h = K.OpenProcess(0x0800, False, win); NT.NtSuspendProcess(wintypes.HANDLE(h))
t = time.monotonic()
raw = subprocess.run([BASH, "-c", "cat -v /proc/%s/environ | head -c 200" % mpid], capture_output=True).stdout.decode()
got = owner.read_msys_identities(); dt = time.monotonic() - t
after = {k: got[win][k] for k in ("count", "session")}
NT.NtResumeProcess(wintypes.HANDLE(h)); K.CloseHandle(h)
print(json.dumps({"winpid": win, "running": before, "suspended": after, "raw_environ_suspended": raw.strip(), "secs": round(dt, 2)}))
