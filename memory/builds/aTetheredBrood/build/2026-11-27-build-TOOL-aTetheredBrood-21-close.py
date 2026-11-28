# **Serves:** research TOOL-aTetheredBrood-21
# **Caused-by:** TOOL-aTetheredBrood-21
"""Does a closed console send the reader's shell SIGHUP? Start Git's bin/bash.exe as run_shell does
(CREATE_NO_WINDOW), end ONLY the conhost.exe that its own console made, and read how the shell ends.
Arms: no trap / trap '' HUP first / DETACHED_PROCESS (no console). Everything in one kill-on-close job."""
import ctypes, os, subprocess, sys, time, json
from ctypes import wintypes
for k in list(os.environ):
    if k.startswith(("CLAUDE_", "PROCMON_")):
        del os.environ[k]
K = ctypes.WinDLL("kernel32", use_last_error=True)
K.CreateJobObjectW.restype = wintypes.HANDLE; K.GetCurrentProcess.restype = wintypes.HANDLE; K.OpenProcess.restype = wintypes.HANDLE
K.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
K.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
K.TerminateProcess.argtypes = [wintypes.HANDLE, wintypes.UINT]; K.CloseHandle.argtypes = [wintypes.HANDLE]
JOB = K.CreateJobObjectW(None, None)
lim = (ctypes.c_ubyte * 144)(); ctypes.cast(ctypes.byref(lim, 16), ctypes.POINTER(wintypes.DWORD))[0] = 0x2000
assert K.SetInformationJobObject(JOB, 9, lim, 144) and K.AssignProcessToJobObject(JOB, K.GetCurrentProcess())
sys.path.insert(0, sys.argv[1]); import owner
BASH = "C:/Program Files/Git/bin/bash.exe"
BODY = "echo ctty=$(cat /proc/$$/ctty 2>&1); /usr/bin/sleep 6; echo done"
out = []
for arm, pre, flags in (("no-trap", "", subprocess.CREATE_NO_WINDOW),
                        ("trap-first", "trap '' HUP; ", subprocess.CREATE_NO_WINDOW),
                        ("detached", "", 0x00000008)):
    for close in (True, False):
        p = subprocess.Popen([BASH, "-c", pre + BODY], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, creationflags=flags)
        time.sleep(2.5)
        hosts = [r["winpid"] for r in owner.read_process_table()
                 if r["win_ppid"] == p.pid and r["image"].lower() == "conhost.exe"]
        ended = []
        if close:
            for h in hosts:
                hh = K.OpenProcess(0x0001, False, h)
                if hh and K.TerminateProcess(hh, 1):
                    ended.append(h)
                K.CloseHandle(hh)
        o, _ = p.communicate(timeout=60)
        out.append({"arm": arm, "close_console": close, "conhosts": len(hosts), "ended": len(ended),
                    "rc": p.returncode, "out": o.decode(errors="replace").strip().replace("\n", " | ")})
print(json.dumps(out, indent=0))
