# **Serves:** research TOOL-aTetheredBrood-21
# **Caused-by:** TOOL-aTetheredBrood-21
"""Run one leak shape's worker in-process under synthetic load, and dump every 8a member's evidence.
Read-only to the repository; everything in one kill-on-close job this process joins."""
import ctypes, os, subprocess, sys, time, json, tempfile
from ctypes import wintypes
for k in list(os.environ):
    if k.startswith(("CLAUDE_", "PROCMON_")):
        del os.environ[k]
kit, shape, cpu, forks, scratch = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
os.environ["TMP"] = os.environ["TEMP"] = scratch
tempfile.tempdir = scratch
K = ctypes.WinDLL("kernel32", use_last_error=True)
K.CreateJobObjectW.restype = wintypes.HANDLE; K.GetCurrentProcess.restype = wintypes.HANDLE
K.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
K.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
JOB = K.CreateJobObjectW(None, None)
lim = (ctypes.c_ubyte * 144)(); ctypes.cast(ctypes.byref(lim, 16), ctypes.POINTER(wintypes.DWORD))[0] = 0x2000 | 0x800  # kill on close, breakaway ok
assert K.SetInformationJobObject(JOB, 9, lim, 144)
assert K.AssignProcessToJobObject(JOB, K.GetCurrentProcess())
sys.path.insert(0, kit); sys.argv = [os.path.join(kit, "leak_shapes.py")]
import owner, leak_shapes as L
BASH = "C:/Program Files/Git/usr/bin/bash.exe"
load = [subprocess.Popen([sys.executable, "-c", "while 1: pass"]) for _ in range(cpu)]
load += [subprocess.Popen([BASH, "-c", "while :; do /usr/bin/true; done"], stdin=subprocess.DEVNULL) for _ in range(forks)]
LOG = []
real_msys = owner.read_msys_identities
def read_msys():
    t = time.monotonic()
    try:
        got = real_msys(); LOG.append({"msys_s": round(time.monotonic() - t, 2)}); LAST["listed"] = got; return got
    except owner.OwnerRefused as e:
        LOG.append({"msys_s": round(time.monotonic() - t, 2), "refused": str(e)}); LAST["listed"] = {}; raise
owner.read_msys_identities = msys
LAST = {}
real_read = L.Fixture.read_verdicts
def read_verdicts(self):
    LAST["rows_t"] = time.monotonic(); LAST["rows"] = {r["winpid"]: r for r in owner.read_process_table()}
    v, i = real_read(self); LAST["end_t"] = time.monotonic()
    after = {r["winpid"]: r for r in owner.read_process_table()}
    for p, (verdict, _o, why) in v.items():
        if why.startswith("8a") and p in LAST.get("members", ()):
            row = LAST["rows"].get(p) or after.get(p) or {}
            kids = [(k, r["image"], i.get(k, {}).get("source"), i.get(k, {}).get("msys_pid")) for k, r in after.items() if r.get("win_ppid") == p]
            seen = LAST["listed"].get(p)
            LOG.append({"8a": p, "image": row.get("image"), "src": i[p]["source"], "msys_pid": i[p]["msys_pid"],
                        "seen": None if seen is None else seen["count"], "alive_after": p in after,
                        "parent": row.get("win_ppid"), "member_at_end": p in self.oracle.read_members(), "in_rows": p in LAST["rows"], "since_members_s": round(LAST["end_t"] - LAST["m_t"], 2), "kids": kids, "read_s": round(LAST["end_t"] - LAST["rows_t"], 2)})
    return v, i
L.Fixture.read_verdicts = read_verdicts
real_settled = L.read_settled
def read_settled(read, members, tick, *a):
    LAST["members"] = dict(members); LAST["m_t"] = time.monotonic()
    v, i = real_settled(read, members, tick, *a)
    LOG.append({"settled": {str(m): v.get(m, ("absent",))[0] for m in members},
                "alive_now": {str(m): m in L.Fixture.__dict__ and 0 or None for m in members}})
    return v, i
L.read_settled = settled
top = os.path.join(scratch, "leak"); os.makedirs(top, exist_ok=True); L.build_template(top)
time.sleep(2)
import io, contextlib
_r, _w = os.pipe(); os.dup2(_r, 0)  # the worker ends at stdin EOF; this process holds the write end
buf = io.StringIO()
t = time.monotonic()
def print_report():
    sys.__stdout__.write(json.dumps({"shape": shape, "cpu": cpu, "forks": forks, "secs": round(time.monotonic() - t, 1),
                  "out": [l for l in buf.getvalue().splitlines() if l.startswith(("@end", "verdict", "leaked", "RED"))], "log": LOG}) + "\n"); sys.__stdout__.flush()
_exit = os._exit
def run_done(code):
    print_report(); _exit(code)
os._exit = done
with contextlib.redirect_stdout(buf):
    L.run_worker("shape", shape, top, True)
