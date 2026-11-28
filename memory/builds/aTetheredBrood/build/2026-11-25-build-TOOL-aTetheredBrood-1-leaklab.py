# **Serves:** research TOOL-aTetheredBrood-1
# **Caused-by:** TOOL-aTetheredBrood-1
"""Reproduction instrument: each leak shape run under a fake owner inside a job object.

The job object is the ORACLE: membership is kernel-held, inherited, and independent of every
mechanism under test (environment, process group, parent edges). It carries no kill-on-close limit
while a shape runs, so the oracle itself reaps nothing. At the end the lab ends only its own job.
"""
import ctypes as C
import ctypes.wintypes as W
import os
import subprocess
import sys
import tempfile
import time
import uuid

k = C.WinDLL("kernel32", use_last_error=True)
k.CreateJobObjectW.restype = W.HANDLE
k.OpenProcess.restype = W.HANDLE
k.OpenProcess.argtypes = [W.DWORD, W.BOOL, W.DWORD]
k.AssignProcessToJobObject.argtypes = [W.HANDLE, W.HANDLE]
k.QueryInformationJobObject.argtypes = [W.HANDLE, C.c_int, C.c_void_p, W.DWORD, C.c_void_p]
k.TerminateJobObject.argtypes = [W.HANDLE, W.UINT]
k.CloseHandle.argtypes = [W.HANDLE]
k.TerminateProcess.argtypes = [W.HANDLE, W.UINT]

CREATE_SUSPENDED = 4


class Job:
    def __init__(self):
        self.h = k.CreateJobObjectW(None, None)

    def add(self, pid):
        h = k.OpenProcess(0x0101, False, pid)  # SET_QUOTA|TERMINATE
        if not h or not k.AssignProcessToJobObject(self.h, h):
            raise C.WinError(C.get_last_error())
        k.CloseHandle(h)

    def read_members(self):
        class L(C.Structure):
            _fields_ = [("n", W.DWORD), ("c", W.DWORD), ("p", C.c_size_t * 4096)]
        buf = L()
        if not k.QueryInformationJobObject(self.h, 3, C.byref(buf), C.sizeof(buf), None):
            raise C.WinError(C.get_last_error())
        return [int(buf.p[i]) for i in range(buf.c)]

    def remove_job(self):
        k.TerminateJobObject(self.h, 9)
        k.CloseHandle(self.h)


BASH = r"C:\Program Files\Git\bin\bash.exe"
PY = sys.executable
PYSL = "import time;time.sleep(300)"

# name -> (command, how the call ends)
SHAPES = {
    "procsub-wait-loop": ("for i in 1 2 3; do read -t 1 < <(tail -f /dev/null); done", "exit"),
    "amp-msys": ("sleep 300 & echo ok", "exit"),
    "amp-msys-redir": ("sleep 300 >/dev/null 2>&1 </dev/null & echo ok", "exit"),
    "amp-native": ('python -c "%s" >/dev/null 2>&1 & echo ok' % PYSL, "exit"),
    "pipe-reader-exits": ("tail -f /dev/null | head -c 0", "bounded"),
    "pipe-grep-m1": ("f=$(mktemp); echo hit > $f; tail -f $f | grep -m1 hit; rm -f $f", "bounded"),
    "timeout-msys-tree": ("timeout 2 bash -c 'sleep 300 & sleep 300'", "exit"),
    "timeout-native-grandchild": ("timeout 2 bash -c 'python -c \"%s\"; true'" % PYSL, "exit"),
    "timeout-native-spawns-native": (
        "timeout 2 python -c \"import subprocess,sys;subprocess.run([sys.executable,'-c','%s'])\"" % PYSL, "exit"),
    "stop-native-child": ('python -c "%s"' % PYSL, "taskkill-T"),
    "stop-bash-native-grandchild": ("bash -c 'python -c \"%s\"; true'; true" % PYSL, "taskkill-T"),
    "stop-bash-msys-grandchild": ("bash -c 'bash -c \"sleep 300; true\"; true'; true", "taskkill-T"),
    "stop-script-bg": ("for i in 1 2 3; do sleep 300 & done; wait", "taskkill-T"),
    "kill-shell-only": ("bash -c 'bash -c \"sleep 300; true\"; true'; true", "terminate"),
    "monitor-pipeline": ("f=$(mktemp); tail -f $f | grep --line-buffered x", "taskkill-T"),
    "monitor-until-loop": ("until [ -e /nonexistent ]; do sleep 1; done", "taskkill-T"),
    "nohup": ("nohup sleep 300 >/dev/null 2>&1 & echo ok", "exit"),
    "nohup-native": ('nohup python -c "%s" >/dev/null 2>&1 & echo ok' % PYSL, "exit"),
    "disown": ("sleep 300 >/dev/null 2>&1 & disown; echo ok", "exit"),
    "setsid": ("setsid sleep 300 >/dev/null 2>&1 & echo ok", "exit"),
    "coproc": ("coproc tail -f /dev/null; echo ok", "exit"),
    "session-killed-mid-call": ("bash -c 'sleep 300; true' ; true", "kill-owner"),
    "session-killed-bg-native": ('python -c "%s"' % PYSL, "kill-owner"),
}


def read_names(pids):
    out = subprocess.run(["powershell", "-NoProfile", "-Command",
                          "Get-CimInstance Win32_Process | % { \"$($_.ProcessId) $($_.ParentProcessId) $($_.Name)\" }"],
                         capture_output=True, text=True, timeout=60).stdout
    t = {}
    for l in out.splitlines():
        p = l.split(None, 2)
        if len(p) == 3:
            t[int(p[0])] = (int(p[1]), p[2])
    return [(p,) + t.get(p, (0, "?")) + ("dead-parent" if t.get(t.get(p, (0,))[0]) is None else "live-parent",)
            for p in pids]


def run(name, settle=4.0):
    cmd, how = SHAPES[name]
    job = Job()
    sid = str(uuid.uuid4())
    # the fake owner: waits for a line on stdin, so it can be put in the job BEFORE it spawns the call
    owner_src = (
        "import subprocess,sys,os\n"
        "sys.stdin.readline()\n"
        "env=dict(os.environ,CLAUDE_PID=str(os.getpid()),CLAUDE_CODE_SESSION_ID=%r,GOV_LAB=%r)\n"
        "p=subprocess.Popen([%r,'-c',sys.argv[1]],env=env,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)\n"
        "print(p.pid,flush=True)\n"
        "print('rc',p.wait(),flush=True)\n"
        "sys.stdin.readline()\n" % (sid, sid, BASH))
    o = subprocess.Popen([PY, "-c", owner_src, cmd], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    try:
        job.add(o.pid)
        o.stdin.write("go\n")
        o.stdin.flush()
        shell = int(o.stdout.readline())
        ended = ""
        if how == "exit":
            ended = o.stdout.readline().strip()
        elif how == "bounded":
            time.sleep(5)
            ended = "still-running" if shell in job.read_members() else "returned"
            if ended == "still-running":
                subprocess.run(["taskkill", "/PID", str(shell), "/T", "/F"], capture_output=True, timeout=20)
        else:
            time.sleep(3)
            if how == "taskkill-T":
                subprocess.run(["taskkill", "/PID", str(shell), "/T", "/F"], capture_output=True, timeout=20)
                ended = "taskkill /T /F"
            elif how == "terminate":
                subprocess.run(["taskkill", "/PID", str(shell), "/F"], capture_output=True, timeout=20)
                ended = "taskkill /F"
            elif how == "kill-owner":
                o.kill()
                ended = "owner killed"
        time.sleep(settle)
        left = [p for p in job.read_members() if p != o.pid]
        info = [x for x in read_names(left) if x[2].lower() != "conhost.exe"]
        con = len(left) - len(info)
        print("%-30s %-16s left=%d (+%d conhost) %s" % (name, ended, len(info), con,
              ",".join("%s:%s" % (x[2], x[3]) for x in info)), flush=True)
        return left, sid
    finally:
        if "--keep" not in sys.argv:
            job.remove_job()
        try:
            o.kill()
            o.wait(5)
        except Exception:
            pass


if __name__ == "__main__":
    want = [a for a in sys.argv[1:] if not a.startswith("-")] or list(SHAPES)
    for n in want:
        try:
            run(n)
        except Exception as e:
            print(n, "LAB ERROR", e, flush=True)
