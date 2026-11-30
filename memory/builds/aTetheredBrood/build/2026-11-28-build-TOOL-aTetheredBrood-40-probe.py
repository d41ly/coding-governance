# **Serves:** research TOOL-aTetheredBrood-40
# **Caused-by:** TOOL-aTetheredBrood-40
"""HUP probe: canary + repeated reads, each with its exit status. Ends only what it starts (one job)."""
import ctypes, os, subprocess, sys, time, json
from ctypes import wintypes
REPO = os.getcwd()
OUT = os.environ.get("HUP_OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
LABEL = sys.argv[1] if len(sys.argv) > 1 else "run"
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 120
sys.path.insert(0, os.path.join(REPO, "tools", "process-monitor"))
import owner
os.makedirs(OUT, exist_ok=True)
log = open(os.path.join(OUT, LABEL + ".jsonl"), "a", encoding="utf-8")
def emit(**kw):
    kw["t"] = round(time.time(), 3); log.write(json.dumps(kw) + "\n"); log.flush()
K = ctypes.WinDLL("kernel32", use_last_error=True)
K.CreateJobObjectW.restype = wintypes.HANDLE
job = K.CreateJobObjectW(None, None)
lim = (ctypes.c_ubyte * 144)()
ctypes.cast(ctypes.byref(lim, 16), ctypes.POINTER(wintypes.DWORD))[0] = 0x2000
K.SetInformationJobObject(job, 9, lim, ctypes.sizeof(lim))
bash = owner.resolve_shell()[0]
ub = os.path.join(os.path.dirname(os.path.dirname(bash)), "usr", "bin", "bash.exe")
cl = os.path.join(OUT, LABEL + ".canary").replace("\\", "/")
plist = (ctypes.c_uint * 64)()
emit(kind="env", bash=bash, keys=sorted(k for k in os.environ if k.upper().startswith(("MSYS", "CYGWIN", "BASH", "GATE", "PROCMON", "TMP", "TEMP", "CLAUDE"))),
     msys=os.environ.get("MSYS"), cygwin=os.environ.get("CYGWIN"), bash_env=os.environ.get("BASH_ENV"),
     console=bool(K.GetConsoleWindow()), console_procs=K.GetConsoleProcessList(plist, 64))
def start(argv):
    p = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         creationflags=subprocess.CREATE_NO_WINDOW)
    K.AssignProcessToJobObject(job, int(p._handle)); return p
canary = start([bash, "-c", "trap 'echo HUP $(date +%%s.%%N) >>%s' HUP; echo up $$ $(cat /proc/$$/pgid /proc/$$/sid /proc/$$/ctty 2>&1) >>%s; while :; do sleep 1; done" % (cl, cl)])
BODIES = {
    "real": owner.MSYS_BODY,
    "trap-first": "trap '' HUP; echo s2; exit 0",
    "staged": "echo s1; echo ctty=$(cat /proc/$$/ctty) pgid=$(cat /proc/$$/pgid) sid=$(cat /proc/$$/sid) ppid=$PPID; grep -E 'Sig' /proc/$$/status; trap '' HUP; echo s2",
    "no-trap-sleep": "echo s1; sleep 2; echo s2",
}
counts = {}
end = time.monotonic() + DUR
while time.monotonic() < end:
    for name, body in BODIES.items():
        for img in (("wrap", bash), ("usr", ub)):
            t0 = time.monotonic(); p = start([img[1], "-c", body])
            try:
                out, _ = p.communicate(timeout=30)
            except subprocess.TimeoutExpired:
                p.kill(); out, _ = p.communicate(); rc = "timeout"
            else:
                rc = p.returncode
            key = "%s/%s" % (name, img[0]); counts.setdefault(key, {}); counts[key][str(rc)] = counts[key].get(str(rc), 0) + 1
            txt = (out or b"").decode("utf-8", "replace")
            if rc != 0 or (name == "staged" and sum(counts[key].values()) <= 2):
                emit(kind="read", body=key, rc=rc, s=round(time.monotonic() - t0, 2),
                     tail=txt[-400:] if name != "real" else txt[-120:])
emit(kind="summary", counts=counts, canary=open(cl.replace("/", os.sep)).read() if os.path.exists(cl.replace("/", os.sep)) else "")
print(LABEL, json.dumps(counts))
print(open(cl.replace("/", os.sep)).read() if os.path.exists(cl.replace("/", os.sep)) else "no canary log")
bad = sum(v for c in counts.values() for k, v in c.items() if k not in ("0",))
K.CloseHandle(job)
sys.exit(0)
