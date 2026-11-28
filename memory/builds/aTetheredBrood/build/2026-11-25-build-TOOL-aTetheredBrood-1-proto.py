# **Serves:** research TOOL-aTetheredBrood-1
# **Caused-by:** TOOL-aTetheredBrood-1
"""Two designs end the leftovers of each leaking fixture; the lab's job is the oracle.

A  job-tether: the call runs under a wrapper holding a kill-on-close job; ends with the wrapper.
B  identity sweep: every process whose inherited CLAUDE_PID is the fake owner and whose call is gone
   is ended through one handle that re-checks creation time. Only processes whose GOV_LAB is the
   fixture's own uuid are ever touched.
"""
import ctypes as C
import ctypes.wintypes as W
import os
import subprocess
import sys
import time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
which = sys.argv[1]
sys.argv = [sys.argv[0], "--keep"]
import leaklab as L
import peb

MSYS = r'''for d in /proc/[0-9]*; do mapfile -d '' -t e < $d/environ || continue; o=; s=; for x in "${e[@]}"; do case $x in CLAUDE_PID=*) o=${x#*=};; GOV_LAB=*) s=${x#*=};; esac; done; [ -n "$o" ] && { i=; while read -r a b; do [ "$a" = SigIgn: ] && i=$b; done < $d/status; echo "$(<$d/winpid) $o ${s:--} $(<$d/sid) $i"; }; done 2>/dev/null'''

if which == "wrap":
    pass
WRAP = r'''
import ctypes as C, ctypes.wintypes as W, subprocess, sys, os
k=C.WinDLL("kernel32",use_last_error=True); k.CreateJobObjectW.restype=W.HANDLE
k.SetInformationJobObject.argtypes=[W.HANDLE,C.c_int,C.c_void_p,W.DWORD]
k.AssignProcessToJobObject.argtypes=[W.HANDLE,W.HANDLE]; k.GetCurrentProcess.restype=W.HANDLE
j=k.CreateJobObjectW(None,None)
buf=(C.c_ubyte*144)(); C.cast(C.byref(buf,16),C.POINTER(W.DWORD))[0]=0x2000
assert k.SetInformationJobObject(j,9,buf,144), C.get_last_error()
assert k.AssignProcessToJobObject(j,k.GetCurrentProcess()), C.get_last_error()
p=subprocess.Popen(sys.argv[1:]); sys.exit(p.wait())
'''
if which == "A":
    open(HERE + "/wrap.py", "w").write(WRAP)
    orig_run = L.run

holder = {}
oi = L.Job.__init__


def init(s):
    oi(s)
    holder["j"] = s


L.Job.__init__ = init
real_end = L.Job.remove_job
L.Job.remove_job = lambda s: None
k = L.k
k.GetProcessTimes.argtypes = [W.HANDLE] + [C.POINTER(W.FILETIME)] * 4


def run_sweep(sid):
    n = 0
    out = subprocess.run([L.BASH, "-c", MSYS], capture_output=True, text=True, timeout=60).stdout
    for l in out.splitlines():
        f = l.split()
        if len(f) == 5 and f[2] == sid:
            h = k.OpenProcess(0x1001, False, int(f[0]))
            if h:
                k.TerminateProcess(h, 9)
                k.CloseHandle(h)
                n += 1
            if int(f[4], 16) & 1:
                print("   (SIGHUP ignored: winpid %s)" % f[0])
    return n


for n in L.SHAPES:
    if n == "setsid":
        continue
    saved = L.BASH
    if which == "A":
        # the owner's Popen([BASH,'-c',cmd]) becomes wrapper -> bash
        cmd, how = L.SHAPES[n]
    sink = open(os.devnull, "w")
    old = sys.stdout
    sys.stdout = sink
    try:
        if which == "A":
            owner_popen = subprocess.Popen
            src_py, L.BASH = L.BASH, L.BASH

            class P(subprocess.Popen):
                def __init__(self, a, *x, **y):
                    if a[0] == L.PY and a[1] == "-c":
                        a = list(a)
                        a[2] = a[2].replace("subprocess.Popen([%r,'-c'" % L.BASH,
                                            "subprocess.Popen([%r,%r,%r,'-c'" % (L.PY, HERE + "/wrap.py", L.BASH))
                    super().__init__(a, *x, **y)
            L.subprocess.Popen = P
        left, sid = L.run(n, settle=2.0)
    finally:
        sys.stdout = old
        if which == "A":
            L.subprocess.Popen = owner_popen
    j = holder["j"]
    real = lambda: [x for x in L.read_names(j.read_members()) if x[2].lower() not in ("conhost.exe",) and x[0] in j.read_members()]
    before = len([x for x in L.read_names(left) if x[2].lower() != "conhost.exe"])
    if which == "B":
        t0 = time.perf_counter()
        killed = run_sweep(sid)
        dt = time.perf_counter() - t0
        time.sleep(1)
        alive = [x for x in L.read_names([p for p in left if p in j.read_members()]) if x[2].lower() != "conhost.exe"]
        print("%-30s left %d -> swept %d in %.2fs -> alive %d" % (n, before, killed, dt, len(alive)), flush=True)
    else:
        print("%-30s left under the job tether %d" % (n, before), flush=True)
    real_end(j)
