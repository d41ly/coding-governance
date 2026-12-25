#!/usr/bin/env python3
"""owner.py — which session, call or launcher every process was started for, and one verdict for it.

gov:kit process-monitor@0.33

Contract: memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-2.md

    python <this kit>/owner.py --print          # one line per process that is not FOREIGN, one summary
    python <this kit>/owner.py --print --all    # the FOREIGN rows too

EXIT 0 answered · 1 refused · 2 usage · 3 answered with a blind source, each named on stderr.

IT ENDS NOTHING AND WRITES NOTHING. `scope.py` admits a process by a path in its command line or a live
ancestor that has one, so a `tail -f /dev/null` whose parents are dead is invisible to it. This module
reads what a process INHERITED instead: the session and harness pid the Claude Code environment names,
and the owner chain gov's launchers export under `OWNERS_ENV`. Those outlive every ancestor.

THREE READS AND ONE JUDGEMENT. `read_process_table` is every process; `read_identities` is what each
inherited; `read_registry` is which owners this repository registered; `derive_ownership` is pure over
the three and answers `(verdict, owner, reason)`, the reason opening with the number of the rule or
the closing step that decided. A source that fails is one line in a `blind` list, and with any line
there no verdict is LEFTOVER: a monitor that cannot see reads as blind, never as clean.

AN ENDED ROW IS LEFT OUT OF THE WINDOWS READ. A row that ended during the Windows read has no identity
and no verdict: its pid is gone from the second table, or its known start moved. It is judged as an
unread row first, so it still holds what stands under it, and only then left out. A row whose start was
refused and reads now proves nothing and stays unread. The POSIX read keeps an ended row unread:
`read_posix_identities` has no second table read.

ONLY THREE NAMES EVER LEAVE AN ENVIRONMENT BLOCK, each kept only when its value has the declared shape.
The rest of the block, which holds secrets, is dropped inside the function that read it.

ONE READING THE RULE TABLE LEAVES OPEN, settled here. A Git Bash stub waiting for a native child has no
readable environment and takes "that child's verdict", which is the child's FINAL one: rule 8 is
answered after the closing steps, and until then a stub holds no verdict, so it neither protects nor
blocks its child. A stub is known by its child: Windows names as the parent of a native process that
Git Bash lists only the stub that started it. And closing step 2 runs a second time after step 3, so
what the join found to be somebody's own program protects what stands under it.

LIMITS.
- A graphical program a call started in the background is kept and reported, `pythonw.exe` among them.
  `gui` has no Linux counterpart: there only the keep list and the repository rule stand for it.
- A process standing in a fixture repository is kept and reported: that is another repository.
- A process of another Cygwin or MSYS2 installation has no readable identity and is FOREIGN.
- A native leftover carries no task file, so while an older call lives it is UNSURE, not LEFTOVER.
- The POSIX half is exercised by captured fixtures only; a POSIX host without `/proc` is refused.
"""
import ctypes
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import scope  # noqa: E402

OWNERS_ENV = "PROCMON_OWNERS"
OWNER_NAMES = ("CLAUDE_CODE_SESSION_ID", "CLAUDE_PID", OWNERS_ENV)
SESSION_SHAPE = re.compile(r"[A-Za-z0-9_-]{8,64}")
KIND_SHAPE = re.compile(r"[a-z][a-z-]*")
CHAIN_SHAPE = re.compile(r"[a-z][a-z-]*:[0-9]+:[0-9]+(;[a-z][a-z-]*:[0-9]+:[0-9]+)*")

LIVE, LEFTOVER, KEPT, UNSURE, FOREIGN = "LIVE", "LEFTOVER", "KEPT", "UNSURE", "FOREIGN"
VERDICTS = (LIVE, LEFTOVER, KEPT, UNSURE, FOREIGN)
ALIVE, GONE, UNKNOWN = "ALIVE", "GONE", "UNKNOWN"
# The sources whose answer is a read environment; `denied` and `unread` are the other two.
READ_SOURCES = ("windows", "git-bash", "both", "linux")
CONSOLE_HOST = "conhost.exe"

ENV_BLOCK_MAX = 1 << 20
SHELL_BOUND_S = 20


class OwnerRefused(RuntimeError):
    """A read could not answer. Never swallowed into an empty table."""


# >>> resolve_bash_py -- canonical copy: resolve_bash.py in the gov lib dir (byte-identical; gated)
BASH_NAMES = ("bash.exe", "bash")


def wrong_shell_at(path, wsl):
    """True when `path` is a Windows checkout under WSL: `wsl` set and `path` under a single-letter
    `/mnt/<drive>/`, WSL's mount of a Windows drive (TOOL-dWitnessedBar-27). The twin of the shell
    block `refuse_wrong_shell`'s `wrong_shell_at` in `refuse-wrong-shell.sh` in the gov lib dir; a
    WSL path on its own disk, and any path where no WSL marker is set, is green."""
    p = str(path)
    return bool(wsl) and len(p) > 6 and p.startswith("/mnt/") and "a" <= p[5] <= "z" and p[6] == "/"


def scan_bash(script="", host=""):
    r"""`(found, tried, refusal)`: the bash to run, found by RUNNING each candidate, never by its name.

    GOV_BASH first, and when it is set nothing after it is tried; then Git's own `bin/bash.exe`, the
    third parent of `git --exec-path`; then each PATH directory's BASH_NAMES, a System32 or
    WindowsApps launcher reported and never run. A candidate passes when one run prints `uname -s` as
    its first line and exits 0, `test -f` on `script` included when one is given; on a `windows` host
    the answer must start MINGW or MSYS, so WSL's launcher, which answers `Linux` and drops `$1`, is
    refused under any name (gotcha subprocess-resolves-a-different-shell). Past GOV_BASH every
    candidate is run, `tried` holding one `<candidate>: <why>` for each and a repeat never twice;
    `found` is the first that passed, or "" with `refusal` naming every `tried` line, and the bare name
    `bash` is never returned. `host` is `windows` or `posix`, this host's when empty. No memo: an
    adapter keeps its own, so this stays a function a truth table can call twice. On a `posix` host
    the hosting file is judged first: WSL running it from a Windows checkout under `/mnt/` returns
    no `found`, an empty `tried` and the wrong-shell refusal, before any candidate is tried."""
    host = host or ("windows" if os.name == "nt" else "posix")
    if host == "posix":
        here = os.path.abspath(__file__)
        wsl = bool(os.environ.get("WSL_DISTRO_NAME")) or os.path.exists("/proc/sys/fs/binfmt_misc/WSLInterop")
        if wrong_shell_at(here, wsl):
            return "", [], ("WSL is running " + here + " from a Windows checkout under /mnt/; "
                            "run it with Git's bash (C:/Program Files/Git/bin/bash.exe)")
    tried, seen = [], set()

    def run_probe(cand):
        try:
            r = subprocess.run([cand, "-c", 'uname -s && { [ -z "$1" ] || test -f "$1"; }', "_", str(script)],
                               stdin=subprocess.DEVNULL, capture_output=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            return "did not run"
        u = r.stdout.decode("utf-8", "replace").replace("\x00", "").split("\n")[0].strip()
        if not u:
            return "did not run"
        if host == "windows" and not u.startswith(("MINGW", "MSYS")):
            return "answered " + u
        return "runs" if r.returncode == 0 else "cannot see " + str(script)

    def check_candidate(cand):
        key = cand.lower() if host == "windows" else cand
        if key in seen:
            return False
        seen.add(key)
        low = cand.lower()
        why = "a launcher" if "/system32/" in low or "/windowsapps/" in low else run_probe(cand)
        tried.append(cand + ": " + why)
        return why == "runs"

    gov = os.environ.get("GOV_BASH", "")
    if gov:
        why = run_probe(gov)
        tried.append(gov + ": " + why)
        if why == "runs":
            return gov, tried, ""
        return "", tried, ("GOV_BASH is set to '" + gov + "' and " + why + ", so nothing after it is tried: "
                           "an override that is set and unusable is refused, never a fall-through")
    try:
        r = subprocess.run(["git", "--exec-path"], stdin=subprocess.DEVNULL, capture_output=True, timeout=20)
        ex = r.stdout.decode("utf-8", "replace").strip().replace("\\", "/") if r.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        ex = ""
    found = ""
    if not ex:
        tried.append("git --exec-path: did not run")
    else:
        cand = "/".join(ex.rstrip("/").split("/")[:-3]) + "/bin/bash.exe"
        if not os.path.isfile(cand):
            tried.append(cand + ": absent")
        elif check_candidate(cand):
            found = cand
    for d in os.environ.get("PATH", "").split(os.pathsep):
        for name in BASH_NAMES:
            cand = (d.rstrip("/\\") + "/" + name).replace("\\", "/")
            if d and os.path.isfile(cand) and check_candidate(cand):
                found = found or cand
    if found:
        return found, tried, ""
    return "", tried, ("no bash runs" + (" that can see " + str(script) if script else "") + ": "
                       + "; ".join(tried) + "; set GOV_BASH to Git's bash")
# <<< resolve_bash_py


# ------------------------------------------------------------------ the Windows calls

if os.name == "nt":
    from ctypes import wintypes

    K32 = ctypes.WinDLL("kernel32", use_last_error=True)
    NT = ctypes.WinDLL("ntdll")
    K32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
    K32.CreateToolhelp32Snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
    K32.Process32FirstW.argtypes = [wintypes.HANDLE, ctypes.c_void_p]
    K32.Process32NextW.argtypes = [wintypes.HANDLE, ctypes.c_void_p]
    K32.OpenProcess.restype = wintypes.HANDLE
    K32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    K32.CloseHandle.argtypes = [wintypes.HANDLE]
    K32.GetProcessTimes.argtypes = [wintypes.HANDLE] + [ctypes.POINTER(wintypes.FILETIME)] * 4
    K32.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR,
                                               ctypes.POINTER(wintypes.DWORD)]
    K32.ReadProcessMemory.argtypes = [wintypes.HANDLE, ctypes.c_void_p, ctypes.c_void_p,
                                      ctypes.c_size_t, ctypes.POINTER(ctypes.c_size_t)]
    K32.CreateJobObjectW.restype = wintypes.HANDLE
    K32.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
    K32.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p,
                                            wintypes.DWORD]
    K32.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
    NT.NtQueryInformationProcess.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p,
                                             wintypes.ULONG, ctypes.c_void_p]

QUERY_LIMITED, VM_READ = 0x1000, 0x0010
ERROR_NO_SUCH_PID = 87


def read_start(handle):
    """The creation time behind an open handle, one exact FILETIME integer, or None."""
    times = [wintypes.FILETIME() for _ in range(4)]
    if not K32.GetProcessTimes(handle, *(ctypes.byref(t) for t in times)):
        return None
    return (times[0].dwHighDateTime << 32) | times[0].dwLowDateTime


def scan_snapshot():
    """One ToolHelp snapshot as `(winpid, win_ppid, image)`. Starts no process."""
    class ProcessEntry(ctypes.Structure):
        _fields_ = [("dwSize", wintypes.DWORD), ("cntUsage", wintypes.DWORD),
                    ("th32ProcessID", wintypes.DWORD), ("th32DefaultHeapID", ctypes.c_size_t),
                    ("th32ModuleID", wintypes.DWORD), ("cntThreads", wintypes.DWORD),
                    ("th32ParentProcessID", wintypes.DWORD), ("pcPriClassBase", wintypes.LONG),
                    ("dwFlags", wintypes.DWORD), ("szExeFile", wintypes.WCHAR * 260)]

    snap = K32.CreateToolhelp32Snapshot(2, 0)  # TH32CS_SNAPPROCESS
    if snap in (None, 0, ctypes.c_void_p(-1).value):
        raise OwnerRefused("the process snapshot could not be taken (error %d)"
                           % ctypes.get_last_error())
    out, entry = [], ProcessEntry()
    entry.dwSize = ctypes.sizeof(entry)
    try:
        more = K32.Process32FirstW(snap, ctypes.byref(entry))
        while more:
            out.append((entry.th32ProcessID, entry.th32ParentProcessID, entry.szExeFile))
            more = K32.Process32NextW(snap, ctypes.byref(entry))
    finally:
        K32.CloseHandle(snap)
    return out


def read_process_table(proc="/proc"):
    """Every process as `winpid`, `win_ppid`, `image`, `start`, `msys_pid`. Raises, never empty.

    A process that refuses the open has `start` None. On Linux `start` is clock ticks since boot, so
    across a reboot an equal pid and tick count reads as the same owner still alive, which is the
    direction that ends nothing.
    """
    rows = []
    if os.name == "nt":
        for pid, ppid, image in scan_snapshot():
            handle = K32.OpenProcess(QUERY_LIMITED, False, pid)
            start = None
            if handle:
                try:
                    start = read_start(handle)
                finally:
                    K32.CloseHandle(handle)
            rows.append({"winpid": pid, "win_ppid": ppid, "image": image, "start": start,
                         "msys_pid": None})
    elif os.path.isdir(os.path.join(proc, str(os.getpid()))):
        for name in os.listdir(proc):
            if name.isdigit():
                stat = read_posix_stat(proc, name)
                if stat is not None:
                    rows.append({"winpid": int(name), "win_ppid": stat["ppid"],
                                 "image": stat["image"], "start": stat["start"],
                                 "msys_pid": int(name)})
    else:
        raise OwnerRefused("this host has neither the Windows process table nor a readable /proc, so "
                           "no process was read. Refusing rather than reporting an empty table.")
    if not rows:
        raise OwnerRefused("the process table answered no row. Refusing rather than reporting an "
                           "empty table.")
    if os.getpid() not in {r["winpid"] for r in rows}:
        raise OwnerRefused("the process table does not hold this process (%d), so it was not read "
                           "whole." % os.getpid())
    return rows


# ------------------------------------------------------------------ identities

def build_identity(source="unread"):
    """An identity with every key present and nothing known."""
    return {"session": None, "owner_pid": None, "launchers": [], "sid": None, "sid_alive": False,
            "cwd": "", "repo": "", "sighup_ignored": None, "task_file": None, "msys_pid": None,
            "msys_ppid": None, "gui": False, "listens": False, "source": source}


def parse_owner_chain(value):
    """`kind:pid:start;...` -> `[(kind, pid, start)]`, outermost first; [] when absent, None when the
    value does not match the grammar whole."""
    if not value:
        return []
    if not CHAIN_SHAPE.fullmatch(value):
        return None
    out = []
    for part in value.split(";"):
        kind, pid, start = part.split(":")
        out.append((kind, int(pid), int(start)))
    return out


def parse_owner_names(entries):
    """`NAME=value` strings -> `(session, owner_pid, launchers)`. No other name is kept, and neither
    is a value of the wrong shape."""
    kept = {}
    for entry in entries:
        name, _eq, value = entry.partition("=")
        if name in OWNER_NAMES:
            kept[name] = value
    session, owner_pid, chain = (kept.get(n, "") for n in OWNER_NAMES)
    return (session if SESSION_SHAPE.fullmatch(session) else None,
            int(owner_pid) if re.fullmatch("[0-9]{1,10}", owner_pid) else None,
            parse_owner_chain(chain))


def derive_repo_common(path):
    """The git common directory of the nearest `.git` at or above `path`, or "". Starts no process.

    A `.git` that is there and cannot be followed answers its own path: that is some other
    repository, which keeps the process, and never "no repository".
    """
    here = os.path.abspath(path) if path else ""
    while here:
        dot = os.path.join(here, ".git")
        if os.path.lexists(dot):
            common = dot
            if not os.path.isdir(dot):
                try:
                    with open(dot, encoding="utf-8", errors="replace") as fh:
                        target = fh.read().strip()
                    if target.startswith("gitdir:"):
                        common = os.path.join(here, target[len("gitdir:"):].strip())
                        with open(os.path.join(common, "commondir"), encoding="utf-8",
                                  errors="replace") as fh:
                            common = os.path.join(common, fh.read().strip())
                except OSError:
                    pass
            return os.path.normcase(os.path.realpath(common))
        up = os.path.dirname(here)
        here = "" if up == here else up
    return ""


def check_gui_image(path):
    """True for a PE image of subsystem 2, and for one that cannot be read: what cannot be told from
    the owner's program is kept as one."""
    try:
        with open(path, "rb") as fh:
            head = fh.read(4096)
        at = int.from_bytes(head[0x3c:0x40], "little")
        if head[:2] != b"MZ" or head[at:at + 4] != b"PE\0\0" or at + 94 > len(head):
            return True
        return int.from_bytes(head[at + 92:at + 94], "little") == 2
    except OSError:
        return True


def read_window_pids():
    """The pids that own a visible top-level window."""
    user32 = ctypes.WinDLL("user32", use_last_error=True)
    user32.IsWindowVisible.argtypes = [wintypes.HWND]
    user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
    pids = set()

    @ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    def scan_window(hwnd, _lparam):
        if user32.IsWindowVisible(hwnd):
            pid = wintypes.DWORD()
            user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
            pids.add(pid.value)
        return True

    if not user32.EnumWindows(scan_window, 0):
        raise OwnerRefused("the window list could not be read (error %d)" % ctypes.get_last_error())
    return pids


def read_listener_pids():
    """The pids that own a listening TCP socket, over both address families."""
    iphlp = ctypes.WinDLL("iphlpapi")
    pids = set()
    for family, width, at in ((2, 24, 20), (23, 56, 52)):  # AF_INET, AF_INET6: row size, pid offset
        size, rc = wintypes.DWORD(0), 122
        for _ in range(5):  # the table can grow between the sizing call and the read
            buf = ctypes.create_string_buffer(size.value or 4)
            rc = iphlp.GetExtendedTcpTable(buf, ctypes.byref(size), False, family, 3, 0)
            if rc != 122:
                break
        if rc:
            raise OwnerRefused("the listening sockets could not be read (error %d)" % rc)
        raw = buf.raw
        for i in range(int.from_bytes(raw[:4], "little")):
            base = 4 + i * width + at
            pids.add(int.from_bytes(raw[base:base + 4], "little"))
    return pids


def read_windows_identity(pid, start):
    """`(source, path, cwd, names)` for one process, through one handle.

    `source` is `windows`, `denied` for a refused open, or `unread`. The creation time is read again
    through the handle, so a reused pid loses the identity. `names` is `parse_owner_names`' answer.
    """
    none = (None, None, [])
    handle = K32.OpenProcess(QUERY_LIMITED | VM_READ, False, pid)
    if not handle:
        gone = ctypes.get_last_error() == ERROR_NO_SUCH_PID and start is not None
        return ("unread" if gone else "denied"), "", "", none
    try:
        if start is None or read_start(handle) != start:
            return "unread", "", "", none
        size = wintypes.DWORD(32768)
        path = ctypes.create_unicode_buffer(size.value)
        path = path.value if K32.QueryFullProcessImageNameW(handle, 0, path,
                                                            ctypes.byref(size)) else ""

        def read_memory(address, count):
            buf, got = ctypes.create_string_buffer(count), ctypes.c_size_t()
            if not K32.ReadProcessMemory(handle, ctypes.c_void_p(address), buf, count,
                                         ctypes.byref(got)) or got.value != count:
                raise OSError("unreadable")
            return buf.raw

        def read_pointer(address):
            return int.from_bytes(read_memory(address, 8), "little")

        basic = (ctypes.c_void_p * 6)()
        try:
            if NT.NtQueryInformationProcess(handle, 0, basic, ctypes.sizeof(basic), None) \
                    or not basic[1]:
                return "unread", path, "", none
            params = read_pointer(basic[1] + 0x20)
            length = int.from_bytes(read_memory(params + 0x38, 2), "little")
            cwd = read_memory(read_pointer(params + 0x40), length).decode("utf-16-le", "replace") \
                if length else ""
            block = read_pointer(params + 0x80)
            block_size = read_pointer(params + 0x3f0)
            if block_size > ENV_BLOCK_MAX:
                return "unread", path, "", none
            names = parse_owner_names(
                read_memory(block, block_size).decode("utf-16-le", "replace").split("\0"))
        except OSError:
            return "unread", path, "", none
        return "windows", path, (os.path.normpath(cwd) if cwd else ""), names
    finally:
        K32.CloseHandle(handle)


def read_command(pid, start):
    """The Windows command line of the process `pid` that began at `start`, or "". It is the caller's to
    judge and never to print. A wedged process gives it up, where it gives no environment."""
    handle = K32.OpenProcess(QUERY_LIMITED, False, pid)
    if not handle:
        return ""
    try:
        # ProcessCommandLineInformation: a UNICODE_STRING, whose length is two bytes, then its text.
        buf = ctypes.create_string_buffer(16 + 0x10000)
        if start is None or read_start(handle) != start \
                or NT.NtQueryInformationProcess(handle, 60, buf, len(buf), None):
            return ""
        size, at = (int.from_bytes(buf.raw[a:b], "little") for a, b in ((0, 2), (8, 16)))
        at -= ctypes.addressof(buf)
        return buf.raw[at:at + size].decode("utf-16-le", "replace")
    finally:
        K32.CloseHandle(handle)


# One shell, builtins for every file and one `find` for the descriptors, since no builtin reads a link.
# Each variable is emptied before each row: a row whose files vanish otherwise repeats the row before
# it. The three names are matched to their shapes BEFORE anything is printed. `!` is a chain that did
# not parse. The last line is `end <rows>`, and a read without it is blind. SIGHUP is ignored from the
# first line, and so by the `find` too: reads here died of it for minutes. A row prints its mark, msys
# pid, winpid, ppid and sid BEFORE its status is read, its SigIgn mask after it, and the rest after its
# environ. A start that exits 256 anyway is resumed: one that died in an environ read leaves its whole
# rows and the row it died on, six fields, which is kept with no environment and reads unread, and the
# next start walks only the entries sorting after `/proc/$1`, the last of them; a row it died on in its
# status is dropped and walked again. A start that does not answer within its bound names the msys pid
# of the row it hung on, which `MSYS_PROBE` grades wedged or slow (TOOL-aNamedWedge-2). A read ended by
# any other signal is blind still. A process that does not answer Cygwin's environment request reads one
# `<defunct>` entry: no environment.
MSYS_BODY = r"""
trap '' HUP
LC_ALL=C; n=0
for d in /proc/[0-9]*; do
  [[ $d > /proc/$1 ]] || continue
  w= p= s= g= a= b= x= e1= e2= e3=; t=()
  read -r w <"$d/winpid"; read -r p <"$d/ppid"; read -r s <"$d/sid"
  printf 'r\037%s\037%s\037%s\037%s' "${d#/proc/}" "$w" "$p" "$s"
  while read -r a b; do [[ $a == SigIgn: ]] && g=$b; done <"$d/status"
  printf '\037%s' "$g"
  mapfile -d '' -t t <"$d/environ"
  [[ ${#t[@]} == 1 && ${t[0]} == '<defunct>'* ]] && t=()
  for x in "${t[@]}"; do case $x in
    CLAUDE_CODE_SESSION_ID=*) e1=${x#*=}; [[ $e1 =~ ^[A-Za-z0-9_-]{8,64}$ ]] || e1= ;;
    CLAUDE_PID=*) e2=${x#*=}; [[ $e2 =~ ^[0-9]{1,10}$ ]] || e2= ;;
    @OWNERS@=*) e3=${x#*=}; [[ -z $e3 || $e3 =~ ^[a-z][a-z-]*:[0-9]+:[0-9]+(\;[a-z][a-z-]*:[0-9]+:[0-9]+)*$ ]] || e3='!' ;;
  esac; done
  n=$((n+1))
  printf '\037%s\037%s\037%s\037%s\036' "${#t[@]}" "$e1" "$e2" "$e3"
done 2>/dev/null
/usr/bin/find /proc/[0-9]*/fd/[12] -maxdepth 0 -printf 'f\037%p\037%l\036' 2>/dev/null
[ $? -le 1 ] || exit 3
printf 'end %s\n' "$n"
""".replace("@OWNERS@", OWNERS_ENV)

# The bounded probe of one msys pid a timed-out read hung on: its status and environ, as the read
# reads them. It prints nothing, so no environment value can reach a refusal.
MSYS_PROBE = r"""
trap '' HUP
while read -r _; do :; done <"/proc/$1/status"
mapfile -d '' -t t <"/proc/$1/environ"
"""

_SHELL = []


def resolve_shell():
    """`(bash, refusal)`. A found shell is kept; a refusal is asked again at the next call."""
    if not _SHELL:
        found, _tried, refusal = scan_bash()
        if not found:
            return "", refusal
        _SHELL.append((found, refusal))
    return _SHELL[0]


def run_shell(argv, bound):
    """argv's stdout as text, or OwnerRefused. The whole tree is in one kill-on-close job.

    A kill of the shell alone is not enough: Git's `bin/bash.exe` is a wrapper, its child holds the
    pipe past the bound, and `taskkill /T` is recorded as missing a Git Bash descendant.
    """
    job = K32.CreateJobObjectW(None, None)
    limit = (ctypes.c_ubyte * 144)()  # JOBOBJECT_EXTENDED_LIMIT_INFORMATION
    ctypes.cast(ctypes.byref(limit, 16), ctypes.POINTER(wintypes.DWORD))[0] = 0x2000  # KILL_ON_JOB_CLOSE
    try:
        if not job or not K32.SetInformationJobObject(job, 9, limit, ctypes.sizeof(limit)):
            raise OwnerRefused("no job object could be made for the shell")
        try:
            proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                    stderr=subprocess.DEVNULL,
                                    creationflags=subprocess.CREATE_NO_WINDOW)
        except OSError as exc:
            raise OwnerRefused("%s: not runnable (%s)" % (argv[0], exc))
        with proc:
            if not K32.AssignProcessToJobObject(job, int(proc._handle)):
                proc.kill()
                raise OwnerRefused("the shell could not be bounded by a job object")
            try:
                out, _err = proc.communicate(timeout=bound)
            except subprocess.TimeoutExpired:
                K32.CloseHandle(job)  # ends the shell and all it started, so the pipe closes
                job = None
                out, _err = proc.communicate()  # CPython keeps what it read before the timeout
                refused = OwnerRefused("%s: did not answer within %ss" % (argv[0], bound))
                refused.timed_out = True
                refused.text = (out or b"").decode("utf-8", "replace")
                raise refused
        if proc.returncode != 0:
            refused = OwnerRefused("%s: exit %s" % (argv[0], proc.returncode))
            refused.exit = proc.returncode
            refused.text = (out or b"").decode("utf-8", "replace")
            raise refused
        return (out or b"").decode("utf-8", "replace")
    finally:
        if job:
            K32.CloseHandle(job)


def parse_msys_identities(text, kept=0):
    """The shell's records -> `{winpid: {...}}`. Raises when the read is not whole. `kept` counts the
    rows ahead of the last start's, kept from starts that died, which its end line does not count."""
    body, _sep, last = text.rpartition("\x1e")
    end = re.fullmatch(r"end ([0-9]+)\r?\n?", last)
    if not end:
        raise OwnerRefused("the shell's answer has no end line")
    rows, files = [], {}
    for record in body.split("\x1e"):
        part = record.split("\x1f")
        if part[0] == "r" and len(part) == 10:
            rows.append(part[1:])
        elif part[0] == "f" and len(part) == 3:
            hit = re.fullmatch(r"/proc/([0-9]+)/fd/([12])", part[1])
            if hit:
                files[(int(hit.group(1)), hit.group(2))] = part[2]
    listed = int(end.group(1)) + kept
    if len(rows) != listed:
        raise OwnerRefused("the shell listed %d rows and printed %d" % (listed, len(rows)))
    pids = {int(r[0]) for r in rows if r[0].isdigit()}
    out = {}
    for pid, winpid, ppid, sid, mask, count, session, owner_pid, chain in rows:
        if not (pid.isdigit() and winpid.isdigit() and count.isdigit()):
            continue  # its files vanished under the read
        session, owner_pid, launchers = parse_owner_names(
            "%s=%s" % pair for pair in zip(OWNER_NAMES, (session, owner_pid, chain)))
        out[int(winpid)] = {
            "msys_pid": int(pid), "msys_ppid": int(ppid) if ppid.isdigit() else None,
            "sid": int(sid) if sid.isdigit() else None,
            "sid_alive": sid.isdigit() and int(sid) in pids,
            "sighup_ignored": bool(int(mask, 16) & 1) if re.fullmatch("[0-9a-fA-F]+", mask) else None,
            "session": session, "owner_pid": owner_pid, "launchers": launchers,
            "count": int(count),
            "task_file": derive_task_file(session, (files.get((int(pid), "2")),
                                                    files.get((int(pid), "1"))))}
    return out


def derive_task_file(session, targets):
    """The first descriptor target of the harness's own shape for this session, or None."""
    shape = re.compile(r".*/%s/tasks/[^/]+\.output" % re.escape(session)) if session else None
    for target in targets:
        if shape and target and shape.fullmatch(target):
            return target
    return None


# A native parent reads a Git Bash child a hangup ended as signal 1 shifted eight bits.
HUP_EXIT = 1 << 8

# The most starts one Git Bash read takes, each one after the last row the start before it printed.
MSYS_STARTS = 6


def extract_msys_rows(text):
    """A dead start's whole rows, the row it died on completed as one with no environment, and the
    msys pid of the last of them, or None when it printed no row."""
    body, _sep, tail = text.rpartition("\x1e")
    rows = [r + "\x1e" for r in body.split("\x1e") if r.startswith("r\x1f") and r.count("\x1f") == 9]
    half = tail.split("\x1f")
    if half[0] == "r" and len(half) == 6 and half[1].isdigit():
        rows.append(tail + "\x1f0\x1f\x1f\x1f\x1e")  # read, with no environment: unread by its count
    return rows, (rows[-1].split("\x1f")[1] if rows else None)


def read_msys_identities():
    """Every Git Bash process by winpid, read now. Raises OwnerRefused."""
    return parse_msys_identities(*read_msys_text())


def read_msys_text():
    """`(text, kept)`: what the bounded shells printed, and how many of its rows ended starts left. A start
    a hangup ended is resumed after the last row it printed, keeping its whole rows and the row it died on
    with no environment, which reads unread; a read that exits 256 on each of `MSYS_STARTS` starts is
    blind, and so is any other exit at once. Raises OwnerRefused."""
    bash, refusal = resolve_shell()
    if not bash:
        raise OwnerRefused(refusal)
    kept, after = [], None
    for _start in range(MSYS_STARTS):
        argv = [bash, "-c", MSYS_BODY] + (["owner", after] if after else [])
        try:
            text = run_shell(argv, SHELL_BOUND_S)
        except OwnerRefused as exc:
            # TOOL-aNamedWedge-2: a start that did not answer names the row in flight, its tail after
            # the last whole row, and probes that pid. A hang before the row's first printf leaves an
            # empty tail, so no pid is named rather than the row before it. The read stays blind.
            if getattr(exc, "timed_out", False):
                tail = getattr(exc, "text", "").rpartition("\x1e")[2].split("\x1f")
                if not (tail[0] == "r" and len(tail) in (5, 6) and tail[1].isdigit()):
                    raise
                try:
                    run_shell([bash, "-c", MSYS_PROBE, "owner", tail[1]], SHELL_BOUND_S)
                    wedged = False
                except OwnerRefused as probe:
                    wedged = getattr(probe, "timed_out", False)
                raise OwnerRefused("%s on msys pid %s, which is %s" % (exc, tail[1], (
                    "wedged: a probe of its status and environ did not answer within %ss either"
                    % SHELL_BOUND_S) if wedged else (
                    "not wedged: a probe of its status and environ answered, so the host was slow")))
            # What sends the hangup is unknown (TOOL-aTetheredBrood-19 and -40): a start dies of it
            # before `trap '' HUP` and part-way through the walk, so a death costs the row it was on.
            if getattr(exc, "exit", None) != HUP_EXIT:
                raise
            rows, last = extract_msys_rows(exc.text)
            kept += rows
            after = last or after
            continue
        return "".join(kept) + text, len(kept)
    raise OwnerRefused("%s: exit 256 on each of %d starts" % (bash, MSYS_STARTS))


def read_posix_stat(proc, pid):
    """`/proc/<pid>/stat`'s image, ppid, session and start, parsed after the last `)`, or None."""
    try:
        with open(os.path.join(proc, str(pid), "stat"), encoding="utf-8", errors="replace") as fh:
            text = fh.read()
        head, _sep, rest = text.rpartition(")")
        field = rest.split()
        return {"image": head.partition("(")[2], "ppid": int(field[1]), "sid": int(field[3]),
                "start": int(field[19])}
    except (OSError, ValueError, IndexError):
        return None


def read_posix_identities(rows, proc="/proc"):
    """`read_identities` over a Linux `/proc`. Exercised by captured fixtures only."""
    blind, out, inodes = [], {}, set()
    pids = {r["winpid"] for r in rows}
    for name in ("tcp", "tcp6"):
        path = os.path.join(proc, "net", name)
        if name == "tcp6" and not os.path.exists(path):
            continue  # a kernel built without IPv6 has no such file
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                for line in fh.read().splitlines()[1:]:
                    field = line.split()
                    if len(field) > 9 and field[3] == "0A":
                        inodes.add("socket:[%s]" % field[9])
        except OSError as exc:
            blind.append("listeners: %s" % exc)
    for row in rows:
        pid, ident = row["winpid"], build_identity("linux")
        base = os.path.join(proc, str(pid))
        try:
            with open(os.path.join(base, "environ"), "rb") as fh:
                entries = fh.read().decode("utf-8", "replace").split("\0")
            ident["session"], ident["owner_pid"], ident["launchers"] = parse_owner_names(entries)
        except PermissionError:
            ident["source"] = "denied"
        except OSError:
            ident["source"] = "unread"
        try:
            with open(os.path.join(base, "status"), encoding="utf-8", errors="replace") as fh:
                hit = re.search(r"^SigIgn:\s*([0-9a-fA-F]+)", fh.read(), re.M)
            ident["sighup_ignored"] = bool(int(hit.group(1), 16) & 1) if hit else None
        except OSError:
            pass
        links = {}
        try:
            ident["cwd"] = os.readlink(os.path.join(base, "cwd"))
        except OSError:
            pass
        try:
            for name in os.listdir(os.path.join(base, "fd")):
                try:
                    links[name] = os.readlink(os.path.join(base, "fd", name))
                except OSError:
                    continue
        except OSError:
            pass
        stat = read_posix_stat(proc, pid)
        if stat is None or stat["start"] != row["start"]:
            out[pid] = build_identity()
            continue
        ident.update(sid=stat["sid"], sid_alive=stat["sid"] in pids, msys_pid=pid,
                     msys_ppid=stat["ppid"], listens=bool(inodes & set(links.values())),
                     repo=derive_repo_common(ident["cwd"]),
                     task_file=derive_task_file(ident["session"], (links.get("2"), links.get("1"))))
        out[pid] = ident
    return out, blind


def read_identities(rows, scan=None):
    """`(identities, blind)`: winpid to the identity keys, and one line per source that failed. `scan()`
    answers a Git Bash read taken earlier, `(starts, listed)`, or raises its refusal. A row whose start
    is not the one `starts` holds is unread, and one whose start was refused takes nothing from the scan."""
    if os.name != "nt":
        return read_posix_identities(rows)
    blind, windows, listeners, starts, listed = [], set(), set(), None, {}
    try:
        windows = read_window_pids()
    except OwnerRefused as exc:
        blind.append("window-list: %s" % exc)
    try:
        listeners = read_listener_pids()
    except OwnerRefused as exc:
        blind.append("listeners: %s" % exc)
    if ctypes.sizeof(ctypes.c_void_p) != 8:
        blind.append("windows: a 32-bit interpreter cannot read the process parameters")
    out, paths, gui, repos = {}, {}, {}, {}
    for row in rows:
        pid = row["winpid"]
        source, path, cwd, names = read_windows_identity(pid, row["start"])
        ident = out[pid] = build_identity(source)
        ident["session"], ident["owner_pid"], ident["launchers"] = names
        paths[pid] = path = os.path.normcase(os.path.normpath(path)) if path else ""
        if path not in gui:
            gui[path] = bool(path) and check_gui_image(path)
        if cwd not in repos:
            repos[cwd] = derive_repo_common(cwd)
        ident.update(cwd=cwd, repo=repos[cwd], gui=gui[path] or pid in windows,
                     listens=pid in listeners)
    if out.get(os.getpid(), {}).get("source") != "windows":
        blind.append("windows: this process could not read its own parameters, so no block is trusted")
    try:
        starts, listed = scan() if scan else (None, read_msys_identities())
    except OwnerRefused as exc:
        blind.append("git-bash: %s" % exc)
    bash = os.path.normcase(os.path.normpath(resolve_shell()[0] or ""))
    root = os.path.dirname(os.path.dirname(bash))
    root = os.path.dirname(root) if os.path.basename(root) == "usr" else root
    usr = os.path.join(root, "usr") + os.sep if root else ""
    later = {r["winpid"]: r["start"] for r in read_process_table()}
    for row in rows:
        pid, ident, seen = row["winpid"], out[row["winpid"]], listed.get(row["winpid"])
        if pid not in later or (row["start"] is not None and later[pid] != row["start"]):
            del out[pid]  # it ended mid-read; derive_ownership gives it no verdict
            continue
        if later[pid] != row["start"] or (starts is not None and starts.get(pid) != row["start"]):
            # Its start was refused, or `scan` did not see it: nothing says this is the same process.
            out[pid] = build_identity()
            continue
        if starts is not None and row["start"] is None:
            seen = None  # `starts` holds no refused start, so what the scan has for this pid may be another's
        # A Git Bash image is one under this Git's `usr`. Its own Windows block is nearly empty, so
        # the shell names its owner; a native image is named by its Windows block alone.
        is_msys = bool(usr) and paths[pid].startswith(usr)
        if seen is not None:
            ident.update((k, seen[k]) for k in ("msys_pid", "msys_ppid", "sid", "sid_alive"))
            # Cygwin fabricates the `/proc` of a native image, whose SigIgn echoes the reading
            # shell's own `trap '' HUP`, so only a Git Bash image's mask is its own.
            if is_msys:
                ident["sighup_ignored"] = seen["sighup_ignored"]
        if is_msys or (seen is not None and seen["count"] and ident["source"] == "denied"):
            if seen is None or not seen["count"]:
                ident.update(session=None, owner_pid=None, launchers=[], source="unread")
                continue
            mine = (ident["session"], ident["owner_pid"], ident["launchers"] or [])
            theirs = (seen["session"], seen["owner_pid"], seen["launchers"] or [])
            # Two sources that disagree: whichever is believed, the other says it is somebody else's.
            # The block may be the older one, so its chain may be the shell's less the inner elements.
            if (mine[0] not in (None, theirs[0]) or mine[1] not in (None, theirs[1])
                    or theirs[2][:len(mine[2])] != mine[2]):
                ident.update(session=None, owner_pid=None, launchers=[], source="unread")
                continue
            ident.update(session=seen["session"], owner_pid=seen["owner_pid"],
                         launchers=seen["launchers"], task_file=seen["task_file"],
                         source="both" if ident["source"] == "windows" else "git-bash")
    return out, blind


# ------------------------------------------------------------------ the registry

def read_registry(common_dir):
    """`{"sessions", "launchers", "blind"}` from `<common_dir>/procmon/`. A record that does not parse
    or lacks a field, and an absent directory, is one `blind` line and never a silent skip."""
    out = {"sessions": [], "launchers": [], "blind": []}
    home = os.path.join(common_dir, "procmon")
    if not os.path.isdir(home):
        out["blind"].append("registry: %s is absent" % home)
        return out
    shapes = {
        "sessions": {"session": (str, SESSION_SHAPE), "owner_pid": (int, None),
                     "owner_start": (int, None), "owner_image": (str, None), "root": (str, None),
                     "registered": (None, None)},
        "launchers": {"kind": (str, KIND_SHAPE), "pid": (int, None), "start": (int, None),
                      "detached": (bool, None), "registered": (None, None)}}
    for part, fields in shapes.items():
        folder = os.path.join(home, part)
        try:
            names = sorted(n for n in os.listdir(folder) if n.endswith(".json"))
        except OSError as exc:
            out["blind"].append("registry: %s could not be listed (%s)" % (folder, exc.strerror))
            continue
        for name in names:
            path = os.path.join(folder, name)
            try:
                with open(path, encoding="utf-8") as fh:
                    record = json.load(fh)
                for key, (kind, shape) in fields.items():
                    value = record[key]
                    if (kind and type(value) is not kind) or (shape and not shape.fullmatch(value)):
                        raise ValueError("field %s" % key)
            except (OSError, ValueError, KeyError, TypeError) as exc:
                out["blind"].append("registry: %s is not a record (%s)" % (path, exc))
                continue
            out[part].append({key: record[key] for key in fields})
    return out


# ------------------------------------------------------------------ the judgement

def derive_owner_state(table, pid, start):
    """`ALIVE`, `GONE` or `UNKNOWN`, over `{winpid: row}`. A start that cannot be read is not gone."""
    row = table.get(pid)
    if row is None:
        return GONE
    if row["start"] is None:
        return UNKNOWN
    return ALIVE if row["start"] == start else GONE


def build_owner_edges(rows, identities):
    """winpid -> set of live PARENT winpids, by `scope.py#build_edges` over rows adapted to it: its age
    is minus the start, so the comparison is exact, and infinite where the start is None."""
    adapted = []
    for row in rows:
        ident = identities.get(row["winpid"]) or {}
        adapted.append({"winpid": row["winpid"], "win_ppid": row["win_ppid"],
                        "msys_pid": ident.get("msys_pid"), "msys_ppid": ident.get("msys_ppid"),
                        "age_s": float("inf") if row["start"] is None else -row["start"]})
    return scope.build_edges(adapted)[0]


def scan_kin(pid, links):
    """Every row reachable from `pid` over `links`, nearest first, `pid` itself left out."""
    seen, level = {pid}, [pid]
    while level:
        level = sorted({n for p in level for n in links.get(p, ()) if n not in seen})
        seen.update(level)
        yield from level


def derive_ownership(rows, identities, registry, repo, blind=()):
    """winpid -> `(verdict, owner, reason)`. Pure: it reads nothing but its arguments.

    `repo` is `{"common_dir", "keep", "self"}`. The rules are the spec's, first match wins, one line
    each and tagged with its number, so an arm can take one out and see the table turn red.
    """
    table = {r["winpid"]: r for r in rows}
    idents = {pid: identities.get(pid) or build_identity() for pid in table}
    edges = build_owner_edges(rows, idents)
    kids = {}
    for child, parents in edges.items():
        for parent in parents:
            kids.setdefault(parent, set()).add(child)
    sessions, launchers = registry["sessions"], {}
    for rec in registry["launchers"]:
        launchers[(rec["kind"], rec["pid"], rec["start"])] = rec["detached"]
    session_ids = {rec["session"] for rec in sessions}
    session_pids = {rec["owner_pid"] for rec in sessions}
    owners_alive = {rec["owner_pid"] for rec in sessions
                    if derive_owner_state(table, rec["owner_pid"], rec["owner_start"]) == ALIVE}
    named = {i["owner_pid"] for i in idents.values() if i["owner_pid"] is not None}
    own_chain = {repo["self"], *scan_kin(repo["self"], edges)}
    common = os.path.normcase(os.path.normpath(repo["common_dir"]))
    keep = {name.lower() for name in repo["keep"]}
    blind = list(blind) + list(registry["blind"])
    stubs = {}

    def check_protected_row(pid):  # rule 2, for a row with evidence and one the join reaches
        return pid in owners_alive or pid in named or pid in own_chain

    def check_elsewhere(pid):  # rule 5, for the same two
        there = idents[pid]["repo"]
        return (bool(there) and os.path.normcase(os.path.normpath(there)) != common) \
            or idents[pid]["gui"] or table[pid]["image"].lower() in keep

    def check_detached(pid):
        parent = table[pid]["win_ppid"]
        return bool(idents[pid]["sighup_ignored"]) \
            or (parent in edges[pid] and table[parent]["image"].lower() in ("nohup.exe", "nohup")) \
            or any(idents[p]["listens"] for p in (pid, *scan_kin(pid, kids)))

    def derive_record(pid):
        """The row's own session record, and whether only a half of a pair matched."""
        ident, start = idents[pid], table[pid]["start"]
        if ident["session"] is None and ident["owner_pid"] is None:
            return None, False
        pair = [r for r in sessions if r["session"] == ident["session"]
                and r["owner_pid"] == ident["owner_pid"]]
        # A record of an owner younger than the row is not the one that started it.
        mine = [r for r in pair if start is None or r["owner_start"] <= start]
        if mine:
            return max(mine, key=lambda r: r["owner_start"]), False
        return None, ident["session"] in session_ids or ident["owner_pid"] in session_pids

    def derive_rival(pid, record):
        """An older live direct child of the owner that could own this row's call, or None."""
        ident, start = idents[pid], table[pid]["start"]
        for child in sorted(kids.get(record["owner_pid"], ())):
            theirs, born = idents[child], table[child]["start"]
            if child == pid or table[child]["image"].lower() == CONSOLE_HOST:
                continue
            # A child whose environment was not read cannot be ruled out.
            if theirs["source"] != "unread" and (theirs["session"], theirs["owner_pid"]) \
                    != (ident["session"], ident["owner_pid"]):
                continue
            if None not in (start, born) and born > start:
                continue
            files = [idents[p]["task_file"] for p in (child, *scan_kin(child, kids))]
            theirs_file = next((f for f in files if f), None)
            if ident["task_file"] and theirs_file and ident["task_file"] != theirs_file:
                continue
            return child
        return None

    def derive_row(pid):
        row, ident = table[pid], idents[pid]
        record, half = derive_record(pid)
        chain = ident["launchers"] or []
        mine = [e for e in chain if e in launchers]
        inner = mine[-1] if mine else None
        up = [e for e in chain if derive_owner_state(table, e[1], e[2]) == ALIVE]
        top = up[-1] if up else None
        at = derive_owner_state(table, record["owner_pid"], record["owner_start"]) if record else None
        inner_at = derive_owner_state(table, inner[1], inner[2]) if inner else None
        session = ("session", record["session"], record["owner_pid"], record["owner_start"]) if record else None
        launcher = ("launcher", *inner) if inner else None
        owner = session or launcher
        unread = ident["source"] == "unread"
        if row["image"].lower() == CONSOLE_HOST or not (record or mine or half or unread): return FOREIGN, None, "1 no evidence of an owner of this repository"  # rule 1
        if not unread:
            ancestors = set(scan_kin(pid, edges))
            rival = derive_rival(pid, record) if record and at == ALIVE else None
            if check_protected_row(pid): return KEPT, owner, "2 an owner process, or this reader's own chain"  # rule 2
            if (at == ALIVE and record["owner_pid"] in ancestors) or (not record and any(e in launchers and e[1] in ancestors for e in up)): return LIVE, owner, "3 a live ancestry to its owner"  # rule 3
            if any(d and (p, s) == (pid, row["start"]) for (_k, p, s), d in launchers.items()): return LIVE, owner, "4a a live detached launcher"  # rule 4a
            if top and launchers.get(top): return LIVE, ("launcher", *top), "4b its detached launcher is alive"  # rule 4b
            if top and launchers.get(top) is False and at != GONE: return LIVE, owner, "4c its launcher is alive"  # rule 4c
            if top and top not in launchers: return UNSURE, owner, "4d launcher %s:%d is alive and in no record" % top[:2]  # rule 4d
            if check_elsewhere(pid): return KEPT, owner, "5 another repository, a graphical program or the keep list"  # rule 5
            if at == UNKNOWN: return UNSURE, owner, "6 the start of its session's owner cannot be read"  # rule 6
            if at == GONE: return LEFTOVER, session, "6a the owner of its session is gone"  # rule 6a
            if inner_at == GONE and at == ALIVE and not launchers[inner] and check_detached(pid): return KEPT, owner, "6b declared detachment, and its session lives"  # rule 6b
            if inner_at == GONE: return LEFTOVER, launcher, "6c its launcher is gone"  # rule 6c
            if at == ALIVE and check_detached(pid): return KEPT, owner, "7a declared detachment, and its session lives"  # rule 7a
            if at == ALIVE and ident["sid_alive"]: return LIVE, owner, "7b its session leader is alive"  # rule 7b
            if rival is not None: return UNSURE, owner, "7c process %d, an older call, could own it" % rival  # rule 7c
            if at == ALIVE: return LEFTOVER, ("call", *session[1:]), "7d cut off from every live process of its session"  # rule 7d
        waits = {k for k in kids.get(pid, ()) if idents[k]["source"] == "windows" and idents[k]["msys_pid"] is not None}
        if unread and ident["msys_pid"] is None and waits: return stubs.setdefault(pid, waits) and (None, None, "")  # rule 8
        return UNSURE, owner, "8a " + ("no reader's answer for its environment could be taken" if unread else "only a half of a session pair matched" if half else "the start of its launcher cannot be read")  # rule 8a

    def derive_missing(pid):
        ident, out = idents[pid], []
        if not ident["cwd"]:
            out.append("its directory")
        if table[pid]["start"] is None:
            out.append("its start")
        if ident["source"] not in READ_SOURCES:
            out.append("its environment")
        if any(derive_owner_state(table, p, s) == UNKNOWN for _k, p, s in ident["launchers"] or []):
            out.append("the start of a launcher of its chain")
        return ", ".join(out)

    out = {pid: derive_row(pid) for pid in table}

    def set_protected():
        for pid, (verdict, owner, _why) in list(out.items()):
            over = next((p for p in scan_kin(pid, edges) if out[p][0] in (KEPT, LIVE, UNSURE)), None) \
                if verdict == LEFTOVER else None
            if over is not None:
                held[pid] = (out[over][0], owner, "step 2 process %d above it is %s" % (over, out[over][0]))
        out.update(held)

    def set_joined():
        queue = [pid for pid, v in out.items() if v[0] == LEFTOVER]
        walked = set(queue)
        while queue:
            top = queue.pop()
            owner = out[top][1]
            for kid in kids.get(top, ()):
                if kid in walked:
                    continue
                walked.add(kid)
                if kid in stubs:  # it holds no verdict yet, so the walk goes through it
                    out[kid] = (None, owner, "")
                    queue.append(kid)
                    continue
                if out[kid][0] != FOREIGN or table[kid]["image"].lower() == CONSOLE_HOST:
                    continue
                missing = derive_missing(kid)
                if idents[kid]["source"] == "denied":
                    out[kid] = (UNSURE, owner, "step 3 under leftover %d, its environment is denied" % top)
                elif check_protected_row(kid) or check_elsewhere(kid):
                    rule = "2 an owner process, or this reader's own chain" if check_protected_row(kid) \
                        else "5 another repository, a graphical program or the keep list"
                    out[kid] = (KEPT, owner, "step 3 under leftover %d, %s" % (top, rule))
                elif missing:
                    out[kid] = (UNSURE, owner, "step 3 under leftover %d, missing %s" % (top, missing))
                else:
                    out[kid] = (LEFTOVER, owner, "step 3 joins leftover %d" % top)
                    queue.append(kid)

    held = {}
    for pid, (verdict, owner, _why) in list(out.items()):
        missing = derive_missing(pid) if verdict == LEFTOVER else ""
        if missing: out[pid] = (UNSURE, owner, "step 1 missing %s" % missing)  # step 1
    set_protected()  # step 2
    set_joined()  # step 3
    set_protected()  # step 2
    rank = (UNSURE, LIVE, KEPT, FOREIGN, LEFTOVER)
    for pid, waits in stubs.items():
        child = min(waits, key=lambda k: (rank.index(out[k][0]), k))
        out[pid] = (out[child][0], out[child][1], "8 its native child %d: %s" % (child, out[child][2]))
    if blind:
        for pid, (verdict, owner, _why) in list(out.items()):
            if verdict == LEFTOVER: out[pid] = (UNSURE, owner, "step 4 blind: %s" % blind[0])  # step 4
    for pid, (verdict, owner, why) in list(out.items()):
        if idents[pid]["launchers"] is None:
            out[pid] = (verdict, owner, why + "; its owner chain did not parse")
    for pid in table.keys() - identities.keys():
        del out[pid]  # no identity: judged as unread above, so it still held what stands under it
    return out


# ------------------------------------------------------------------ the one surface

def render_ownership(rows, identities, verdicts, blind, show_all=False):
    """One TAB line per judged process that is not FOREIGN, then one summary whose figures are derived."""
    out = []
    for row in sorted(rows, key=lambda r: r["winpid"]):
        if row["winpid"] not in verdicts:
            continue
        verdict, owner, why = verdicts[row["winpid"]]
        if verdict != FOREIGN or show_all:
            out.append("\t".join((str(row["winpid"]), "" if row["start"] is None else str(row["start"]),
                                  re.sub(r"\s", " ", row["image"]), verdict,
                                  ":".join(map(str, owner)) if owner else "", why)))
    tally = {v: sum(1 for got in verdicts.values() if got[0] == v) for v in VERDICTS}
    sources = [i["source"] for i in identities.values()]
    out.append("# owner: %d row(s) · %s · %d denied · %d unread · %d blind source(s)" % (
        len(verdicts), " · ".join("%d %s" % (tally[v], v) for v in VERDICTS),
        sources.count("denied"), sources.count("unread"), len(blind)))
    return "\n".join(out)


def main(argv):
    if "--print" not in argv or set(argv) - {"--print", "--all"}:
        sys.stderr.write("usage: owner.py --print [--all]\n")
        return 2
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    try:
        common = derive_repo_common(os.environ.get("PROCMON_ROOT") or os.getcwd())
        if not common:
            raise OwnerRefused("this directory is in no git repository, so there is no registry to read")
        rows = read_process_table()
        identities, blind = read_identities(rows)
        registry = read_registry(common)
        verdicts = derive_ownership(rows, identities, registry,
                                    {"common_dir": common, "keep": (), "self": os.getpid()}, blind)
    except OwnerRefused as exc:
        sys.stderr.write("owner: REFUSED — %s\n" % exc)
        return 1
    blind = blind + registry["blind"]
    sys.stdout.write(render_ownership(rows, identities, verdicts, blind, "--all" in argv) + "\n")
    for line in blind:
        sys.stderr.write("owner: BLIND — %s\n" % line)
    return 3 if blind else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
