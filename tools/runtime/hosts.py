#!/usr/bin/env python3
"""hosts.py — the scheduler's host adapters and their row check (TOOL-dWellOiledMachine-13 S2-S4).

A host is an `[[adapter]]` row of `points.toml` at `point.host-adapters`: `os-scheduler` and
`requesting-node`, both the node tick, and `session-start`, the tick a session's start runs
(DEPL-dShippedRelease-3 S7). A row carries `tick`, the task name the tick is registered under,
and `remote-time`, how a node reads the remote host's clock through it, one of REMOTE_TIME_READERS.
`check_host_row(row)` returns why it refuses the row, or None: no `tick`, a `remote-time` outside the
list, or a string field anywhere in the row in which the redaction table finds a secret value; then
(TOOL-dWellOiledMachine-55 S3) no `custom-refs` boolean, no `auth-class` of AUTH_CLASSES, or, where
`custom-refs` is false, no `fallback` of FALLBACKS, each reason naming its field.

    python hosts.py --check [<points file>]   every host row through check_host_row and the grant check;
                                              exit 0 every row holds · 1 a refused row, each printed · 2 unreadable
    python hosts.py ready <name>              asks the one tick probe, read_tick_registration in the
                                              unattended kit's lib-unattended.sh, through bash:
                                              `host — <name> · ready` exit 0, `· not registered` exit 1,
                                              `· could not ask · <why>` exit 2; a name with no row exits 2.
                                              A row whose tick is `session-start` has no OS task, so no probe
                                              runs: it is ready where GOV_TICK_HOST names it, which its hook
                                              sets, and not registered in any other process

WHAT IT DOES NOT CHECK: that `tick` names the task the probe asks for, which is `gov-resume-tick` for each
row whose tick is not `session-start`; that a host declaring `custom-refs` can push one, which `lease_store.py conform --host` probes
(TOOL-dWellOiledMachine-55 S5); and the `http-date` reader itself (TOOL-dWellOiledMachine-15). A refusal
never echoes the value it found.
"""
from __future__ import annotations

import os
import pathlib
import subprocess
import sys
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grants  # noqa: E402
import launch  # noqa: E402
import points  # noqa: E402
import redaction  # noqa: E402

POINT = "point.host-adapters"
# The closed list of remote-time readers (S2): `http-date` reads the remote's `Date` header, `none` reads
# no remote clock. TOOL-dWellOiledMachine-15 implements the reader; a new one is added here by its unit.
REMOTE_TIME_READERS = ("http-date", "none")
# The transport fields' sets (TOOL-dWellOiledMachine-55 S3): the remote's credential class, and what a host
# that cannot push a `refs/gov/` ref does with a lease, `branch` mapping it under `refs/heads/gov/leases/`.
AUTH_CLASSES = ("ambient", "token", "oauth")
FALLBACKS = ("branch", "none")
# The tick of a host that is a session's start, and the variable `session-tick.sh` names that host in.
SESSION_TICK, HOST_ENV = "session-start", "GOV_TICK_HOST"
PROBE_BOUND = 60  # seconds the tick probe may take before it could not ask

# The one bash rule, the `resolve_bash_py` block inlined from its canonical, and `resolve_bash`, this
# kit's adapter over it; cadence.py runs the unattended kit's verbs through it too.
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


def resolve_bash(script=""):
    """The bash that can see `script`; LookupError naming every candidate tried where none runs."""
    found, _tried, refusal = scan_bash(script)
    if not found:
        raise LookupError(refusal)
    return found


def scan_row_strings(node, at=""):
    """(field path, string) for every string in a row, nested tables and arrays included."""
    if isinstance(node, str):
        yield at, node
    elif isinstance(node, dict):
        for k, v in node.items():
            yield from scan_row_strings(v, f"{at}.{k}" if at else str(k))
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from scan_row_strings(v, f"{at}[{i}]")


def check_host_row(row) -> str | None:
    """-> why a host row is refused, or None (S3). Never echoes the value a secret shape was found in."""
    # The scan runs first, so the refusals below, which echo a value, never echo a credential-shaped one.
    for field, text in scan_row_strings(row):
        shapes = sorted({rid for _, _, rid in redaction.scan_secrets(text)})
        if shapes:
            return f"{field} carries a value shaped {', '.join(shapes)}, so a credential would be registered"
    tick = row.get("tick")
    if not (isinstance(tick, str) and tick.strip()):
        return "no tick: a host names the task its node tick is registered under"
    if row.get("remote-time") not in REMOTE_TIME_READERS:
        return f"remote-time {row.get('remote-time')!r} is not one of {', '.join(REMOTE_TIME_READERS)}"
    # The transport fields (TOOL-dWellOiledMachine-55 S3), after the refusals above so each keeps its reason.
    if "custom-refs" not in row:
        return "no custom-refs: a host declares whether it can push a refs/gov/ ref, true or false"
    if not isinstance(row["custom-refs"], bool):
        return f"custom-refs {row['custom-refs']!r} is not true or false"
    if "auth-class" not in row:
        return f"no auth-class: a host declares the remote's credential class, one of {', '.join(AUTH_CLASSES)}"
    if row["auth-class"] not in AUTH_CLASSES:
        return f"auth-class {row['auth-class']!r} is not one of {', '.join(AUTH_CLASSES)}"
    if "fallback" not in row and row["custom-refs"] is False:
        return f"no fallback: a host without custom refs declares one of {', '.join(FALLBACKS)}"
    if "fallback" in row and row["fallback"] not in FALLBACKS:
        return f"fallback {row['fallback']!r} is not one of {', '.join(FALLBACKS)}"
    return None


def read_host_rows(path=None) -> list:
    """The `[[adapter]]` rows at point.host-adapters; OSError or TOMLDecodeError where unreadable."""
    return [a for a in points.read_points(path)[1] if a.get("point") == POINT]


def cmd_check(path) -> int:
    try:
        rows = read_host_rows(path)
    except (OSError, tomllib.TOMLDecodeError) as exc:
        print(f"hosts: {path.as_posix()} is unreadable: {exc}", file=sys.stderr)
        return 2
    if not rows:  # an empty population is no pass
        print(f"hosts: {path.as_posix()} holds no [[adapter]] at {POINT}", file=sys.stderr)
        return 2
    refused = 0
    for row in rows:
        why = check_host_row(row) or grants.check_adapter_grant(row)
        if why:
            refused += 1
            print(f"hosts: {path.as_posix()} · {POINT}/{row.get('name')} · {why}")
    print(f"hosts: {len(rows)} host row(s), {refused} refused")
    return 1 if refused else 0


def check_host_ready(name, path=None) -> int:
    """`hosts.py ready <name>` (S4): 0 ready, 1 not registered, 2 could not ask or no such row."""
    where = (path or HERE / "points.toml").as_posix()
    try:
        row = next((r for r in read_host_rows(path) if r.get("name") == name), None)
    except (OSError, tomllib.TOMLDecodeError) as exc:
        print(f"host — {name} · could not ask · {where} is unreadable: {exc}")
        return 2
    if row is None:
        print(f"host — {name} · no such host · no [[adapter]] at {POINT} in {where} names it")
        return 2
    if row.get("tick") == SESSION_TICK:
        ready = os.environ.get(HOST_ENV) == name
        print(f"host — {name} · {'ready' if ready else 'not registered'}")
        return 0 if ready else 1
    try:
        lib = launch.resolve_kit_dir("unattended", "lib-unattended.sh", HERE) / "lib-unattended.sh"
        bash = resolve_bash(lib)
        p = subprocess.run([bash, "-c", '. "$1" && read_tick_registration; rc=$?; printf %s "$TR_WHY"; exit "$rc"',
                            "_", str(lib)], stdin=subprocess.DEVNULL, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=PROBE_BOUND)
    except (LookupError, OSError, subprocess.TimeoutExpired) as exc:
        print(f"host — {name} · could not ask · {type(exc).__name__}: {exc}")
        return 2
    # Only the probe's own 0 and 1 are answers; any other exit, its own 2 included, could not ask.
    if p.returncode == 0:
        print(f"host — {name} · ready")
        return 0
    if p.returncode == 1:
        print(f"host — {name} · not registered")
        return 1
    print(f"host — {name} · could not ask · {p.stdout.strip() or f'the probe exited {p.returncode}'}")
    return 2


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if argv[:1] == ["--check"] and len(argv) <= 2:
        return cmd_check(pathlib.Path(argv[1]) if len(argv) == 2 else HERE / "points.toml")
    if argv[:1] == ["ready"] and len(argv) == 2:
        return check_host_ready(argv[1])
    print("usage: python hosts.py --check [<points file>] | ready <name>", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
