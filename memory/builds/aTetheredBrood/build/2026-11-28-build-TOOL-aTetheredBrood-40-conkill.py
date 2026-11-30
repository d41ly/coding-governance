# **Serves:** research TOOL-aTetheredBrood-40
# **Caused-by:** TOOL-aTetheredBrood-40
"""Kill only the console host of a reader this script started, mid environ loop, and record the reader's exit code. One kill-on-close job."""
import ctypes, os, subprocess, sys, time, json
from ctypes import wintypes
sys.path.insert(0, os.path.join(os.getcwd(), "tools", "process-monitor")); import owner
K = ctypes.WinDLL("kernel32", use_last_error=True); K.CreateJobObjectW.restype = wintypes.HANDLE
job = K.CreateJobObjectW(None, None); lim = (ctypes.c_ubyte * 144)()
ctypes.cast(ctypes.byref(lim, 16), ctypes.POINTER(wintypes.DWORD))[0] = 0x2000
K.SetInformationJobObject(job, 9, lim, ctypes.sizeof(lim))
wrap = owner.resolve_shell()[0]; usr = os.path.join(os.path.dirname(os.path.dirname(wrap)), "usr", "bin", "bash.exe")
LOOP = "trap '' HUP; for i in $(seq 40); do for d in /proc/[0-9]*; do mapfile -d '' -t t <$d/environ; done 2>/dev/null; done; echo end"
SHORT = "trap '' HUP; sleep 8; echo end"
def conhosts_of(pids):
    out = subprocess.run(["powershell", "-NoProfile", "-Command",
        "Get-CimInstance Win32_Process -Filter \"Name='conhost.exe'\" | ForEach-Object { '{0} {1} {2}' -f $_.ProcessId,$_.ParentProcessId,$_.CreationDate.ToString('o') }"],
        capture_output=True, text=True).stdout.split("\n")
    return [l.split() for l in out if l.strip() and l.split()[1] in pids]
res = []
for name, img, body in (("loop/usr", usr, LOOP), ("loop/wrap", wrap, LOOP), ("short/usr", usr, SHORT), ("loop/usr-nokill", usr, LOOP)):
    p = subprocess.Popen([img, "-c", body], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NO_WINDOW)
    K.AssignProcessToJobObject(job, int(p._handle)); time.sleep(3)
    kids = subprocess.run(["powershell", "-NoProfile", "-Command", "Get-CimInstance Win32_Process -Filter \"ParentProcessId=%d\" | ForEach-Object { $_.ProcessId }" % p.pid], capture_output=True, text=True).stdout.split()
    hosts = conhosts_of([str(p.pid)] + kids)
    killed = None
    if hosts and not name.endswith("nokill"):
        killed = hosts[0][0]; subprocess.run(["taskkill", "/F", "/PID", killed], capture_output=True)
    try: out, _ = p.communicate(timeout=300); rc = p.returncode
    except subprocess.TimeoutExpired: p.kill(); out, _ = p.communicate(); rc = "timeout"
    res.append({"case": name, "rc": rc, "conhosts": hosts, "killed": killed, "tail": (out or b"")[-60:].decode("utf-8", "replace")})
print(json.dumps(res, indent=1)); K.CloseHandle(job)
