# **Serves:** research TOOL-aTetheredBrood-40
# **Caused-by:** TOOL-aTetheredBrood-40
"""Under the runner: read each Cygwin process's environ in its own shell, and name the targets whose read ends the reader. One kill-on-close job."""
import ctypes, os, subprocess, sys, json
from ctypes import wintypes
REPO = os.getcwd(); OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"); LABEL = sys.argv[1]; ROUNDS = int(sys.argv[2])
sys.path.insert(0, os.path.join(REPO, "tools", "process-monitor")); import owner
K = ctypes.WinDLL("kernel32", use_last_error=True); K.CreateJobObjectW.restype = wintypes.HANDLE
job = K.CreateJobObjectW(None, None); lim = (ctypes.c_ubyte * 144)()
ctypes.cast(ctypes.byref(lim, 16), ctypes.POINTER(wintypes.DWORD))[0] = 0x2000
K.SetInformationJobObject(job, 9, lim, ctypes.sizeof(lim)); bash = owner.resolve_shell()[0]
LIST = r'''for d in /proc/[0-9]*; do w= p= c=(); read -r w <$d/winpid; read -r p <$d/ppid; mapfile -d '' -t c <$d/cmdline; printf '%s\037%s\037%s\037%s\036' "${d#/proc/}" "$w" "$p" "${c[*]:0:6}"; done 2>/dev/null'''
def run(body):
    p = subprocess.Popen([bash, "-c", body], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NO_WINDOW)
    K.AssignProcessToJobObject(job, int(p._handle)); out, _ = p.communicate(timeout=240); return p.returncode, out.decode("utf-8", "replace")
hits = {}; seen = 0
for r in range(ROUNDS):
    rc, lst = run(LIST)
    for rec in lst.split("\x1e"):
        f = rec.split("\x1f")
        if len(f) < 4: continue
        seen += 1
        rc2, _ = run("trap '' HUP; mapfile -d '' -t t </proc/%s/environ; echo ok ${#t[@]}" % f[0])
        if rc2 != 0:
            hits.setdefault(f[3][:160], []).append({"pid": f[0], "winpid": f[1], "ppid": f[2], "rc": rc2, "round": r})
os.makedirs(OUT, exist_ok=True); open(os.path.join(OUT, LABEL + ".json"), "w").write(json.dumps({"seen": seen, "hits": hits}, indent=1))
print(LABEL, seen, json.dumps(hits)[:2000]); K.CloseHandle(job); sys.exit(0)
