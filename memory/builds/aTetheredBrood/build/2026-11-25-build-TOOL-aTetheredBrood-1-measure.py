# **Serves:** research TOOL-aTetheredBrood-1
# **Caused-by:** TOOL-aTetheredBrood-1
"""Cost measurements for the candidate designs (read-only)."""
import ctypes as C
import ctypes.wintypes as W
import os
import statistics as st
import subprocess
import sys
import time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import peb

BASH = r"C:\Program Files\Git\bin\bash.exe"


def measure_run(argv, n=9):
    xs = []
    for _ in range(n):
        a = time.perf_counter()
        subprocess.run(argv, capture_output=True, timeout=60, stdin=subprocess.DEVNULL)
        xs.append((time.perf_counter() - a) * 1e3)
    return "median %.0f ms (min %.0f)" % (st.median(xs), min(xs))


class PE(C.Structure):
    _fields_ = [("sz", W.DWORD), ("u", W.DWORD), ("pid", W.DWORD), ("heap", C.c_size_t), ("mod", W.DWORD),
                ("thr", W.DWORD), ("ppid", W.DWORD), ("pri", C.c_long), ("fl", W.DWORD), ("exe", W.WCHAR * 260)]


k = peb.k
k.CreateToolhelp32Snapshot.restype = W.HANDLE
k.Process32FirstW.argtypes = k.Process32NextW.argtypes = [W.HANDLE, C.POINTER(PE)]


def read_snapshot():
    h = k.CreateToolhelp32Snapshot(2, 0)
    e = PE()
    e.sz = C.sizeof(PE)
    out = []
    ok = k.Process32FirstW(h, C.byref(e))
    while ok:
        out.append((e.pid, e.ppid, e.exe))
        ok = k.Process32NextW(h, C.byref(e))
    k.CloseHandle(h)
    return out


print("python -c pass          ", measure_run([sys.executable, "-c", "pass"]))
print("python -I -S -c ctypes  ", measure_run([sys.executable, "-I", "-S", "-c", "import ctypes"]))
print("node -e 0               ", measure_run(["node", "-e", "0"]))
print("git bash -c true        ", measure_run([BASH, "-c", "true"]))
xs = []
for _ in range(9):
    a = time.perf_counter()
    s = read_snapshot()
    xs.append((time.perf_counter() - a) * 1e3)
print("toolhelp snapshot       ", "%d rows, median %.1f ms" % (len(s), st.median(xs)))
a = time.perf_counter()
n = e2 = tok = 0
for pid, pp, exe in s:
    try:
        d = peb.read_env(pid)
        n += 1
        tok += "CLAUDE_PID" in d
    except OSError:
        e2 += 1
print("PEB env of every process ", "%d read, %d refused, %d with CLAUDE_PID, %.0f ms" % (n, e2, tok, (time.perf_counter() - a) * 1e3))
script = r'''n=0; c=0; for d in /proc/[0-9]*; do n=$((n+1)); mapfile -d '' -t e < $d/environ; for x in "${e[@]}"; do case $x in CLAUDE_PID=*) c=$((c+1)); break;; esac; done; done 2>/dev/null; echo $n read $c owned'''
a = time.perf_counter()
p = subprocess.run([BASH, "-c", script], capture_output=True, text=True, timeout=300)
print("MSYS environ, every proc ", p.stdout.strip(), "%.0f ms" % ((time.perf_counter() - a) * 1e3))
script = r'''for d in /proc/[0-9]*; do read -r _ _ _ _ _ s _ < $d/stat && echo ${d#/proc/} $(<$d/winpid) $s; done 2>/dev/null | wc -l'''
a = time.perf_counter()
p = subprocess.run([BASH, "-c", script], capture_output=True, text=True, timeout=300)
print("MSYS stat+winpid         ", p.stdout.strip(), "%.0f ms" % ((time.perf_counter() - a) * 1e3))
