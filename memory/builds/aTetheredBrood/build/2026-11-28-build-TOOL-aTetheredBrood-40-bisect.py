# **Serves:** research TOOL-aTetheredBrood-40
# **Caused-by:** TOOL-aTetheredBrood-40
"""Bisect owner.MSYS_BODY under the runner: each variant through Git's wrapper, its exit status counted. One kill-on-close job."""
import ctypes, os, subprocess, sys, time, json
from ctypes import wintypes
REPO = os.getcwd(); OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"); LABEL = sys.argv[1]; DUR = float(sys.argv[2])
sys.path.insert(0, os.path.join(REPO, "tools", "process-monitor")); import owner
K = ctypes.WinDLL("kernel32", use_last_error=True); K.CreateJobObjectW.restype = wintypes.HANDLE
job = K.CreateJobObjectW(None, None); lim = (ctypes.c_ubyte * 144)()
ctypes.cast(ctypes.byref(lim, 16), ctypes.POINTER(wintypes.DWORD))[0] = 0x2000
K.SetInformationJobObject(job, 9, lim, ctypes.sizeof(lim)); bash = owner.resolve_shell()[0]
LOOP = "trap '' HUP; LC_ALL=C; n=0; for d in /proc/[0-9]*; do w= p= s= g= a= b=; t=(); %s n=$((n+1)); done 2>/dev/null; %s printf 'end %%s\n' \"$n\""
PARTS = {
  "files": "read -r w <\"$d/winpid\"; read -r p <\"$d/ppid\"; read -r s <\"$d/sid\"; while read -r a b; do [[ $a == SigIgn: ]] && g=$b; done <\"$d/status\";",
  "environ": "mapfile -d '' -t t <\"$d/environ\";",
  "cmdline": "mapfile -d '' -t t <\"$d/cmdline\";",
}
FIND = "/usr/bin/find /proc/[0-9]*/fd/[12] -maxdepth 0 -printf 'f\037%p\037%l\036' >/dev/null 2>&1;"
E = "mapfile -d '' -t t <\"$d/environ\";"
CMD = "for d in /proc/[0-9]*; do c=(); mapfile -d '' -t c <$d/cmdline; done 2>/dev/null; "
FORK = "for d in /proc/[0-9]*; do x=$(<$d/winpid); done 2>/dev/null; "
SUB = "( mapfile -d '' -t t <\"$d/environ\"; printf 'D %s\n' ${#t[@]} );"
BODIES = {"e1-plain": LOOP % (E, ""), "e8-subshell-read": LOOP % (SUB, ""), "e4-real": owner.MSYS_BODY}
counts = {}; last = {}
end = time.monotonic() + DUR
while time.monotonic() < end:
    for name, body in BODIES.items():
        p = subprocess.Popen([bash, "-c", body], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NO_WINDOW)
        K.AssignProcessToJobObject(job, int(p._handle))
        try: out, _ = p.communicate(timeout=60); rc = p.returncode
        except subprocess.TimeoutExpired: p.kill(); out, _ = p.communicate(); rc = "timeout"
        counts.setdefault(name, {}); counts[name][str(rc)] = counts[name].get(str(rc), 0) + 1
        if rc != 0: last[name] = (out or b"")[-160:].decode("utf-8", "replace")
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, LABEL + ".json"), "w").write(json.dumps({"counts": counts, "last": last}, indent=1))
print(LABEL, json.dumps(counts)); K.CloseHandle(job); sys.exit(0)
