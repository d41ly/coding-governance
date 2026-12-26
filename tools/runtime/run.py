#!/usr/bin/env python3
"""run.py — `run <build>`: the build handed to the node's supervisor, the owner's session its client; or to the
session itself, where no supervisor starts; or, where the act harness cannot carry a headless act, the driver hosted
in the session with every act it hosts bound (TOOL-dWellOiledMachine-25).

    python run.py <slug>                      the host decision, the build lease, then the supervisor or the session;
                                              the `next —` tail last. Exit 0 · 1 the lease refused · 2 usage
    python run.py <slug> --follow             the client: each new announce line and each new tail, until the tail
                                              reads `next — none · terminal`; an interrupt ends the client alone
    python run.py --host-act <slug>           before each harness call the hosted driver makes: the act minted and
                                              bound, its harness args printed last. Exit 0 · 2 refused, no act written
    python run.py --fixture [--plant <case>]  each plant over a scratch install; exit 0 held, 1 missed

THE HOST DECISION (S4), `derive_driver_host`: `runtime.act-harness` read once per `run` by the policy kit's `get` as a
bounded process, a refusal or no policy kit answering `session` with `runtime.act-harness refused`; then the
adapter's `subagent-start` and `schema-return` rows through `harness.read_capability`, the spike's two rows. Both
`yes` answers `supervisor`; any other value, `unmeasured` included, answers `session` naming the first such row.

THE VERB (S1), in order: the host decision; the build lease, `unattended.sh --lease acquire build <slug>`, its refusal
line printed and exit 1; under `supervisor`, a hosted marker left from an earlier hosted run removed, the node tick run
with `--build <slug>`, `resume-tick.sh --repo <top> --build <slug>`, which serves that lease alone and none of the tick's
other steps: its `run_supervisors` starts the slug's supervisor or finds it live. Its `supervisor — <slug>` lines and
every `resume-tick:` line print, a refusal and a timeout among them, then one `run —` line saying who drives, as `WHO
DRIVES` below reads it; under `session`, the hosted marker `<git-common-dir>/gov/supervisors/<slug>.hosted` written
holding `epoch <n>`, then `run — <slug> · hosted in session · <row> <value>`. Last, the line `next.py --tail <slug>`
prints.

WHO DRIVES (TOOL-aProppedDoor-7), `derive_driver` over the lines the tick printed: `supervisor` where one of the slug's
reads `started`, `live` or `starting elsewhere`, printing `run — <slug> · supervisor · epoch <n>`; `unknown` where one
reads `liveness unknown` or the tick timed out, printing `run — <slug> · driver not known · <why> · next: python
<kit>/run.py <slug>`; else `session`, the last line's words the reason, printing `run — <slug> · this session drives ·
<why> · next: python <kit>/next.py <slug>`. A `session` answer while the slug's supervisor is alive, as a tick refused
over a live build gives, is printed as `supervisor`. Where the session drives, the hosted marker is written holding
`driver session` and no epoch: no later tick starts a second driver, `--host-act` mints nothing, and the next
`run.py <slug>` removes it and asks the tick again.

ONE DRIVER PER BUILD (S3): the tick skips a slug whose hosted marker exists; `--host-act` refuses, exit 2, `run —
refused · <slug> · supervisor <pid> drives it`, while the slug's pid file names a pid the unattended library's
`check_pid_alive` reads `yes` under its recorded image and stamp.

THE HOSTED ACT (S5), `--host-act`: refused, exit 2, where the supervisor drives, where the hosted marker reads
`driver session`, its line naming `next.py`, where no hosted marker names an epoch, and where
`<loop kit>/position.py <slug> --json` exits 2 or prints no answer, or no loop kit is found. An answer other than `act`
prints its terminal `next —` line, exit 0. On `act`: `supervise.write_act_binding` mints the act at the marker's
epoch, writes its named call and its binding; while the build's attendance adds `announce`, the `step —` line is
written to the announce log and printed (TOOL-dWellOiledMachine-26); then `run — <slug> · hosted act <act> · <item>
· script <target>` and, last, the harness args with `act` set as one JSON line, which the Skill passes unchanged.
Every sibling kit is a process found by `launch.resolve_kit_dir`, since a kit imports no sibling kit.

THE CLIENT (S2), `--follow`: its first line names the owner's controls, `lifecycle.py` of this kit, which the
supervisor honours at its next beat. Every RUN_FOLLOW_SECONDS it prints each line appended to the slug's announce log
since it started, then the tail where it changed; it writes nothing and survives an absent log.

WHAT IT DOES NOT CHECK: that the supervisor the tick started keeps running, which the next tick and the supervisor's
journal own; a `check_pid_alive` reading `unknown`, which does not refuse `--host-act`; that the owner's session runs
the args it printed, which act-binding.js judges at the call; the mode of a hosted harness call, which the `/build`
Skill sets: `mode: 'unattended'` for a build with a run, and the attended mode with its five losses only for a build
with none. The plant `skill-answers` reads that each Skill which calls the verb, of `/build` and `/unattended` where its
kit is installed, is there and names each answer `run_build` prints, in backticks and in one step: never whether the words beside an answer are right, and never a `run —` line printed
outside `run_build`.
"""
from __future__ import annotations

import contextlib
import inspect
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import harness as harness_table  # noqa: E402
import hosts  # noqa: E402
import launch  # noqa: E402  (its inline resolve_kit_dir; a kit imports no sibling kit)
import next as next_verb  # noqa: E402
import supervise  # noqa: E402

SAY = "run"
RUN_FOLLOW_SECONDS = 5      # the client reads two small files; a supervisor beat is 60
TICK_BOUND = 600            # seconds the node tick may take
START_BOUND = 60            # seconds the fixture allows one start of one build
SPIKE_ROWS = ("subagent-start", "schema-return")
#: The two Skills that call the verb and act on its `run —` line, each with the kit that installs it and a file of it.
RUN_SKILLS = {"build": ("roles", "roles_lib.py"), "unattended": ("unattended", "unattended.sh")}
SESSION_DRIVES = "driver session"   # the hosted marker's one line where no supervisor started: it names no epoch
EPOCH_RE = re.compile(r"· epoch (\d+)\b")
SLUG_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*")


class RunRefused(ValueError):
    """The verb refused; its text is the printed line."""


# ------------------------------------------------------------------------------------------ the host decision
def read_act_harness(here, repo):
    """`runtime.act-harness` through the policy kit's `get` -> the harness name, or None where it refused."""
    rc, out, _err = supervise.run_kit_tool(here, "policy", "policy.py", ["get", "runtime.act-harness"], repo)
    value = out.strip()
    return value if rc == 0 and value else None


def derive_driver_host(harness):
    """S4: -> (`supervisor` or `session`, the row that decided a `session`, its value). `harness` None is a refused
    `runtime.act-harness`."""
    if harness is None:
        return "session", "runtime.act-harness", "refused"
    for name in SPIKE_ROWS:
        try:
            row = harness_table.read_capability(harness, name)
        except ValueError:   # an adapter no [[adapter]] row registers
            return "session", name, "unregistered"
        value = str(row["value"]) if row else harness_table.UNMEASURED
        if value != "yes":
            return "session", name, value
    return "supervisor", None, None


def read_tick_lines(slug, said) -> list:
    """The lines of the tick's output that the verb prints: the slug's `supervisor —` lines and each `resume-tick:`."""
    return [ln for ln in said.splitlines() if ln.startswith((f"supervisor — {slug} ·", "resume-tick:"))]


def derive_driver(slug, said):
    """TOOL-aProppedDoor-7 S1: the tick's text -> (`supervisor`, `session` or `unknown`, why; None for a supervisor).
    The state is the whole field after the slug, so `not started` is never `started`."""
    lines, head = read_tick_lines(slug, said), f"supervisor — {slug} · "
    states = [ln.removeprefix(head).split(" · ")[0].strip() for ln in lines if ln.startswith(head)]
    if any(s in ("started", "live", "starting elsewhere") for s in states):
        return "supervisor", None
    for ln in lines:
        if ln.startswith(head + "liveness unknown"):
            return "unknown", ln.removeprefix(head)
        if ln.startswith("resume-tick: timed out"):
            return "unknown", ln.split(" · ")[0]
    return "session", lines[-1].removeprefix(head) if lines else "the tick printed no line for this build"


# ------------------------------------------------------------------------------------------ the marker and the pid file
def resolve_hosted_path(repo, slug) -> pathlib.Path:
    return supervise.resolve_pid_path(repo, slug).with_suffix(".hosted")


def write_hosted_marker(repo, slug, line):
    marker = resolve_hosted_path(repo, slug)
    marker.parent.mkdir(parents=True, exist_ok=True)
    marker.write_text(line + "\n", encoding="utf-8", newline="\n")


def read_hosted_marker(repo, slug) -> str:
    """The hosted marker's text, empty where none reads."""
    try:
        return resolve_hosted_path(repo, slug).read_text(encoding="utf-8")
    except (OSError, ValueError):
        return ""


def read_hosted_epoch(repo, slug):
    """The `epoch <n>` the hosted marker holds, or None."""
    m = re.search(r"^epoch (\d+)$", read_hosted_marker(repo, slug), re.M)
    return int(m[1]) if m else None


def read_live_supervisor(repo, slug, here=HERE):
    """S3: the pid the slug's pid file names where the unattended library's `check_pid_alive` reads it `yes`
    under the file's image and stamp; None otherwise."""
    try:
        first = supervise.resolve_pid_path(repo, slug).read_text(encoding="utf-8").splitlines()[0].split()
    except (OSError, ValueError, IndexError):
        return None
    if not first or not first[0].isdigit():
        return None
    pid, utc, image = first[0], (first[1:2] or [""])[0], (first[2:3] or [""])[0]
    try:
        lib = launch.resolve_kit_dir("unattended", "lib-unattended.sh", here) / "lib-unattended.sh"
        p = subprocess.run([hosts.resolve_bash(str(lib)), "-c", '. "$1" >/dev/null 2>&1; check_pid_alive "$2" "$3" "$4"',
                            "_", str(lib), pid, image, utc], stdin=subprocess.DEVNULL, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=supervise.BOUND)
    except (LookupError, OSError, subprocess.TimeoutExpired):
        return None
    return int(pid) if p.stdout.strip().splitlines()[-1:] == ["yes"] else None


# ------------------------------------------------------------------------------------------ the verb
def read_tail(slug, here=HERE, repo="."):
    """The line `next.py --tail <slug>` prints."""
    try:
        p = subprocess.run([sys.executable, str(pathlib.Path(here) / "next.py"), "--tail", slug], cwd=str(repo),
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=next_verb.ENGINE_TIMEOUT + 30)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return next_verb.render_terminal_line("invalid-input", f"next.py --tail did not answer: {exc}")
    lines = p.stdout.strip().splitlines()
    return lines[-1] if lines else next_verb.render_terminal_line("invalid-input", "next.py --tail printed nothing")


def run_tick(here, repo, slug, bound=TICK_BOUND):
    """The node tick over the one build, `resume-tick.sh --repo <repo> --build <slug>` -> what it printed, then one
    `resume-tick:` line where it exited non-zero, outlasted `bound` seconds or could not run."""
    why = ""
    with tempfile.TemporaryFile() as said:   # never a pipe, which a child the tick leaves holds open past the bound
        try:
            tick = launch.resolve_kit_dir("unattended", "resume-tick.sh", here) / "resume-tick.sh"
            rc = subprocess.run([hosts.resolve_bash(str(tick)), str(tick), "--repo", str(repo), "--build", slug],
                                stdout=said, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, timeout=bound).returncode
        except subprocess.TimeoutExpired:
            rc, why = 0, f"resume-tick: timed out after {bound} s · it may have started the supervisor, so run the verb again"
        except (LookupError, OSError) as exc:
            return f"resume-tick: not run · {type(exc).__name__}: {exc}"
        said.seek(0)
        lines = said.read().decode("utf-8", "replace").splitlines()
    if rc:   # the reason under a prefix the caller prints, whatever prefix the refusal used
        why = f"resume-tick: exited {rc} · {next((ln for ln in reversed(lines) if ln.strip()), 'it printed nothing')}"
    return "\n".join(lines + [why] * bool(why))


def run_build(slug, here=HERE, repo=".") -> int:
    """S1: the verb -> 0, or 1 where the build lease is refused."""
    repo = pathlib.Path(repo)
    host, row, value = derive_driver_host(read_act_harness(here, repo))
    rc, out, err = supervise.run_kit_tool(here, "unattended", "unattended.sh", ["--lease", "acquire", "build", slug], repo)
    line = (out.strip().splitlines() or err.strip().splitlines() or [f"lease not written — exit {rc}"])[-1]
    m = EPOCH_RE.search(line)
    if rc or not m:
        print(line if rc else f"{SAY} — refused · {slug} · the build lease names no epoch · {line}", flush=True)
        print(read_tail(slug, here, repo), flush=True)
        return 1
    epoch = int(m[1])
    if host == "supervisor":
        resolve_hosted_path(repo, slug).unlink(missing_ok=True)   # a marker left from an earlier run
        said = run_tick(here, repo, slug)
        for ln in read_tick_lines(slug, said):
            print(ln, flush=True)
        driver, why = derive_driver(slug, said)
        kit = pathlib.Path(here).as_posix()
        # a tick refused before it looked says nothing of a supervisor already running
        if driver == "supervisor" or (driver == "session" and read_live_supervisor(repo, slug, here) is not None):
            print(f"{SAY} — {slug} · supervisor · epoch {epoch}", flush=True)
        elif driver == "session":
            write_hosted_marker(repo, slug, SESSION_DRIVES)
            print(f"{SAY} — {slug} · this session drives · {why} · next: python {kit}/next.py {slug}", flush=True)
        else:
            print(f"{SAY} — {slug} · driver not known · {why} · next: python {kit}/run.py {slug}", flush=True)
    else:
        write_hosted_marker(repo, slug, f"epoch {epoch}")
        print(f"{SAY} — {slug} · hosted in session · {row} {value}", flush=True)
    print(read_tail(slug, here, repo), flush=True)
    return 0


# ------------------------------------------------------------------------------------------ the client
def read_new_lines(path, offset):
    """-> (the whole lines appended to `path` past byte `offset`, the offset after them); an absent file none."""
    try:
        with open(path, "rb") as fh:
            fh.seek(offset)
            data = fh.read()
    except OSError:
        return [], offset
    whole = data[:data.rfind(b"\n") + 1]
    return whole.decode("utf-8", "replace").splitlines(), offset + len(whole)


def run_follow(slug, here=HERE, repo=".", seconds=RUN_FOLLOW_SECONDS) -> int:
    """S2: the client -> 0 at the terminal tail or an interrupt; it writes nothing."""
    import step   # the announce log's path, unit 26's
    log = step.resolve_announce_log(slug, repo)
    try:
        offset = log.stat().st_size
    except OSError:
        offset = 0
    controls = (pathlib.Path(here) / "lifecycle.py").as_posix()
    print(f"{SAY} — {slug} · following · controls: python {controls} pause|resume|withdraw {slug}, supersede {slug} "
          f"--by <slug> · an interrupt ends this client, never the supervisor", flush=True)
    shown = None
    try:
        while True:
            lines, offset = read_new_lines(log, offset)
            for ln in lines:
                print(ln, flush=True)
            tail = read_tail(slug, here, repo)
            if tail != shown:
                print(tail, flush=True)
                shown = tail
            if tail.startswith("next — none · terminal"):
                return 0
            time.sleep(seconds)
    except KeyboardInterrupt:
        print(f"{SAY} — {slug} · client ended · the supervisor runs on", flush=True)
        return 0


# ------------------------------------------------------------------------------------------ the hosted act
def write_hosted_announce(slug, pos, here, repo):
    """The `step —` line, written to the announce log and printed, while the build's attendance adds `announce`;
    a refusal is named on stderr and never holds the act."""
    import step
    rc, out, err = supervise.run_kit_tool(here, "loop", "breakpoints.py", ["list", "--build", slug], repo)
    if rc:
        why = (out.strip().splitlines() or err.strip().splitlines() or [f"exit {rc}"])[-1]
        print(f"{SAY} — {slug} · announce unread · {why[-200:]}", file=sys.stderr, flush=True)
        return
    value, adds = step.read_attendance_line(out)
    if "announce" not in adds:
        return
    try:
        step.write_step_announce(slug, step.derive_step_line(slug, pos, here, repo), value, repo)
    except (step.StepRefused, OSError, ValueError) as exc:
        print(f"{SAY} — {slug} · announce refused · {str(exc)[-300:]}", file=sys.stderr, flush=True)


def run_host_act(slug, here=HERE, repo=".", writer=None) -> int:
    """S5: one hosted act minted and bound -> 0, or 2 refused with nothing written."""
    repo = pathlib.Path(repo)
    try:
        pid = read_live_supervisor(repo, slug, here)
        if pid is not None:
            raise RunRefused(f"supervisor {pid} drives it")
        if SESSION_DRIVES in read_hosted_marker(repo, slug).splitlines():
            raise RunRefused("this session drives the build, so no hosted act is minted · next: python "
                             f"{pathlib.Path(here).as_posix()}/next.py {slug}")
        epoch = read_hosted_epoch(repo, slug)
        if epoch is None:
            raise RunRefused(f"not hosted in session: no marker {resolve_hosted_path(repo, slug).name} names an epoch")
        rc, out, err = supervise.run_kit_tool(here, "loop", "position.py", [slug, "--json"], repo)
        try:
            pos = json.loads(out) if out.strip() else None
        except ValueError:
            pos = None
        if rc == 2 or not isinstance(pos, dict):
            why = pos.get("reason") if isinstance(pos, dict) else (err.strip().splitlines() or [f"exit {rc}"])[-1]
            raise RunRefused(f"position {why}"[:300])
        if pos.get("answer") != "act":
            print(next_verb.render_terminal_line(pos.get("answer"), pos.get("reason")), flush=True)
            return 0
        nxt = pos.get("next")
        if not isinstance(nxt, dict) or not nxt.get("key"):
            raise RunRefused("the act answer names no instance key")
        try:
            bound = supervise.write_act_binding(slug, nxt, epoch, repo, here, writer=writer, hosted=True)
        except supervise.BindingRefused as exc:
            raise RunRefused(f"{exc.act} · {exc}") from None
        except Exception as exc:  # noqa: BLE001 — every refusal of the mint is named
            raise RunRefused(f"launch refused · {type(exc).__name__}: {exc}"[:300]) from None
    except RunRefused as exc:
        print(f"{SAY} — refused · {slug} · {exc}", flush=True)
        return 2
    write_hosted_announce(slug, pos, here, repo)
    print(f"{SAY} — {slug} · hosted act {bound['act']} · {nxt.get('item')} · script {nxt.get('script') or 'none'}",
          flush=True)
    print(json.dumps(bound["args"], sort_keys=True), flush=True)
    return 0


# ------------------------------------------------------------------------------------------ the fixture
FX = supervise.FX_SLUG
FX_OTHER = "gx"             # a second build the same node leases, which a start of FX leaves alone
FX_TABLE_ROWS = '\n[[capability]]\nname = "{0}"\nvalue = "{1}"\nmeasured-on = "2026-12-16"\nbinary-version = "9.9.9"\n'
# the fixture's driver: the lease verbs of the supervisor's fixture, `--lease acquire` answered from files beside it and
# `--lease status` for the slug it names, as the real driver answers
FX_DRIVER = r'''#!/usr/bin/env bash
D=$(cd "$(dirname "$0")" && pwd)
case "$1" in
  --claims) cat "$D/claims.tsv" ;;
  --lease) if [ "$2" = acquire ]; then cat "$D/acquire.txt"; exit "$(cat "$D/acquire.rc")"; fi
    grep "^$4/build$(printf '\t')" "$D/lease.tsv" || echo "lease — none · $4/build" ;;
  --beat) echo "unattended: beat — $2 · renewed (fixture)" ;;
  *) echo "fixture driver: $*" >&2; exit 2 ;;
esac
'''
FX_POSITION_PY = r'''import json, pathlib, sys
sys.stdout.reconfigure(encoding="utf-8")
pos = json.loads((pathlib.Path(__file__).parent / "position.json").read_text())
if "--json" in sys.argv:
    print(json.dumps(pos))
    sys.exit(2 if pos.get("answer") == "invalid-input" else 0)
print("position — %s · answer %s · %s" % (sys.argv[1], pos.get("answer"), pos.get("reason") or "none"))
n = pos.get("next")
if pos.get("answer") == "act" and n:
    print("next — %s · unit %s · actor %s · key %s" % (n["item"], n["unit"], n["actor"], n["key"]))
'''
# the roles kit's stand-in: `stage-rows` and a `shape-digest` whose shape the call's roles and efforts hash to
FX_HANDOFF_PY = r'''import hashlib, json, pathlib, sys
if sys.argv[1:2] == ["stage-rows"]:
    print((pathlib.Path(__file__).parent / "stage-rows.json").read_text())
elif sys.argv[1:2] == ["shape-digest"]:
    parts = {"roles": {"build": "gov-builder"}, "efforts": {"build": "high"}, "fan": {}}
    digest = hashlib.sha256(json.dumps(parts, sort_keys=True, separators=(",", ":")).encode()).hexdigest()[:12]
    print(json.dumps({"shape": digest, "shape-parts": parts}))
else:
    print("handoff: refused · %s · the fixture's roles kit" % sys.argv[1:2], file=sys.stderr)
    sys.exit(2)
'''
FX_AWAITING = {"slug": FX, "answer": "awaiting", "reason": "a unit is in flight"}
FX_TERMINAL = {"slug": FX, "answer": "terminal", "reason": "every unit is terminal"}
FX_ACT = {"slug": FX, "answer": "act", "reason": "unit TOOL-fx-1 is designed and unbuilt",
          "next": dict(supervise.FX_SLOTS_POSITION["next"])}


class Fixture(supervise.Fixture):
    """The supervisor's scratch install, its driver answering `--lease acquire` too, its position engine answering
    the line form `next.py` reads, the act harness `claude-code` and its spike rows planted."""

    def __init__(self):
        super().__init__()
        (self.unattended / "unattended.sh").write_bytes(FX_DRIVER.encode("utf-8"))
        (self.loop / "position.py").write_bytes(FX_POSITION_PY.encode("utf-8"))
        (self.top / "registered").write_text("", encoding="utf-8")
        self.set_policy(**{"runtime.act-harness": "claude-code"})
        self.set_position(FX_AWAITING)
        self.set_acquire(1)

    def set_acquire(self, epoch, rc=0):
        line = f"lease — {FX}/build · create · epoch {epoch}" if rc == 0 else f"lease refused — live-holder · {FX}/build · b"
        (self.unattended / "acquire.txt").write_text(line + "\n", encoding="utf-8", newline="\n")
        (self.unattended / "acquire.rc").write_text(f"{rc}\n", encoding="utf-8", newline="\n")
        self.set_lease(epoch)

    def set_spike(self, start="yes", schema="yes"):
        rows = FX_TABLE_ROWS.format("subagent-start", start) + FX_TABLE_ROWS.format("schema-return", schema)
        (self.top / "tables" / "claude-code.toml").write_text(supervise.FX_TABLE + rows, encoding="utf-8")

    def add_other_lease(self):
        """A second live lease of this node, `FX_OTHER`; after `set_acquire`, which writes both files anew."""
        for name, row in (("claims.tsv", f"{FX_OTHER}\ta\tlive\t5\tLIVE"), ("lease.tsv", f"{FX_OTHER}/build\ta\t-\tlive\tLIVE\t1")):
            with open(self.unattended / name, "a", encoding="utf-8", newline="\n") as fh:
                fh.write(row + "\n")

    def run_build_tick(self, *args):
        """The tick with `args` after its `--repo` -> (exit code, stdout, stderr), the two streams apart. It runs in the
        clone, since `resolve_fleet_tag` reads a playbook kit under the working directory before the install's own."""
        tick = self.unattended / "resume-tick.sh"
        p = subprocess.run([hosts.resolve_bash(str(tick)), str(tick), "--repo", str(self.clone), *args], cwd=str(self.clone),
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=TICK_BOUND)
        return p.returncode, p.stdout, p.stderr

    def read_build_files(self, slug):
        """The names in the supervisors' folder that open `<slug>.`."""
        folder = supervise.resolve_pid_path(self.clone, slug).parent
        return sorted(p.name for p in folder.glob(f"{slug}.*"))

    def remove(self):
        """The base fixture ends FX's supervisor alone, so FX_OTHER's, started by a tick that serves both, ends first."""
        try:
            pid = int(supervise.resolve_pid_path(self.clone, FX_OTHER).read_text(encoding="utf-8").split()[0])
        except (OSError, ValueError, IndexError):
            pid = None
        if pid:
            supervise.run_tree_kill(pid)
        super().remove()

    def run_verb(self, *args, wait=True):
        argv = [sys.executable, str(self.runtime / "run.py"), *args]
        kw = dict(cwd=str(self.clone), stdin=subprocess.DEVNULL, text=True, encoding="utf-8", errors="replace")
        if not wait:
            return subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, **kw)
        p = subprocess.run(argv, capture_output=True, timeout=TICK_BOUND + 120, **kw)
        return p.returncode, p.stdout + p.stderr

    def read_starts(self):
        try:
            text = supervise.resolve_pid_path(self.clone, FX).with_suffix(".starts").read_text(encoding="utf-8")
        except OSError:
            return 0
        return len([ln for ln in text.splitlines() if ln.strip()])


def run_plant_start(fx):
    """AC1: both spike rows `yes`, `run.py fx` twice: the supervisor line each time, a `next —` tail last, one start."""
    fx.set_spike()
    (rc1, one), (rc2, two) = fx.run_verb(FX), fx.run_verb(FX)
    want = f"{SAY} — {FX} · supervisor · epoch 1"
    last = [o.strip().splitlines()[-1:] for o in (one, two)]
    return [("AC1 each run prints the supervisor line", rc1 == rc2 == 0 and want in one and want in two,
             (rc1, rc2, one[-500:], two[-500:])),
            ("AC1 each run ends with a next line", all(x and x[0].startswith("next — ") for x in last), last),
            ("AC1 one supervisor start", fx.read_starts() == 1 and "started" in one and "started" not in two,
             (fx.read_starts(), two[-400:]))]


def run_plant_session_drives(fx):
    """TOOL-aProppedDoor-7 AC1, AC3, AC4: both spike rows `yes` on a host with no tick registered: one `run —` line
    names the session, its reason and `next.py`; `--host-act` mints nothing; a later tick, the host registered, starts
    none; the verb again hands the build over, and a tick refused over the live supervisor leaves it named."""
    import act as act_mod
    fx.set_spike()
    (fx.top / "registered").unlink()
    rc, one = fx.run_verb(FX)
    lines = one.strip().splitlines()
    ours = [ln for ln in lines if ln.startswith(f"{SAY} —")]
    why = "not started: run.host requesting-node not registered"
    tail = f" · next: python {fx.runtime.resolve().as_posix()}/next.py {FX}"
    read = lambda: sorted(p.name for p in act_mod.resolve_acts_dir(fx.clone).glob("*"))  # noqa: E731
    acts = read()
    fx.set_position(FX_ACT)
    fx.set_stage_cap(1, fan=1)
    hrc, host = fx.run_verb("--host-act", FX)
    minted = [n for n in read() if n not in acts]
    fx.set_position(FX_AWAITING)
    (fx.top / "registered").write_text("", encoding="utf-8")
    tick, starts = fx.run_tick(), fx.read_starts()
    _rc, two = fx.run_verb(FX)
    (fx.clone / ".unattended.conf").unlink()
    _rc, over = fx.run_verb(FX)
    want = f"{SAY} — {FX} · supervisor · epoch 1"
    got = [derive_driver(FX, said) for said in (f"supervisor — {FX} · liveness unknown · not started",
           "resume-tick: timed out after 15 s · it may have started the supervisor", "",
           f"supervisor — {FX} · not started: run.host x not registered",
           f"supervisor — {FX} · started · adopted 0 · killed 0\nresume-tick: timed out after 15 s",
           f"supervisor — {FX} · live", f"supervisor — {FX} · starting elsewhere")]
    return [("AC1 one run line names the session, the tick's reason and next.py", rc == 0 and ours ==
             [f"{SAY} — {FX} · this session drives · {why}{tail}"], (rc, one[-700:])),
            ("AC1 the last line is the next line", lines[-1:] and lines[-1].startswith("next — "), lines[-1:]),
            ("AC3 the driver of each tick text", [d for d, _why in got] == ["unknown", "unknown", "session", "session",
             "supervisor", "supervisor", "supervisor"], got),
            ("AC3 the reason is the tick's own words", [w for _d, w in got] == ["liveness unknown · not started",
             "resume-tick: timed out after 15 s", "the tick printed no line for this build",
             "not started: run.host x not registered", None, None, None], got),
            ("AC4 --host-act exits 2 naming next.py and writes no act", hrc == 2 and host.strip().endswith(tail.strip(" ·"))
             and not minted, (hrc, host[-500:], minted)),
            ("AC4 a later tick with the host registered starts none", f"supervisor — {FX} · hosted in session" in tick
             and "started" not in tick and starts == 0, (starts, tick[-600:])),
            ("AC4 the verb again hands the build to the supervisor", want in two.splitlines()
             and "this session drives" not in two, two[-500:]),
            ("a tick refused over a live supervisor still names it", "resume-tick:" in over and want in over.splitlines()
             and not resolve_hosted_path(fx.clone, FX).exists(), over[-500:])]


def read_run_answers() -> list:
    """The answer of each `run —` line `run_build` prints, read from its source; ValueError where one is unread."""
    source = inspect.getsource(run_build)
    answers = re.findall(r"\{SAY\} — (?:\{slug\} · )?([a-z][a-z ]*[a-z]) · ", source)
    if not answers or len(answers) != source.count("{SAY} —"):
        raise ValueError(f"{source.count('{SAY} —')} run line(s) in run_build, the answers read {answers}")
    return list(dict.fromkeys(answers))


def read_owed_skills(here) -> list:
    """The Skills of RUN_SKILLS whose own kit is installed beside `here`, so each has to be there to be read."""
    owed = []
    for name, (kit, anchor) in RUN_SKILLS.items():
        with contextlib.suppress(LookupError):
            launch.resolve_kit_dir(kit, anchor, here)
            owed.append(name)
    return owed


def check_skill_answers(home, answers, owed) -> dict:
    """{each Skill of `owed`: the answers its best block under `home` leaves out, or that the Skill is not there}. A
    block is one numbered step or one paragraph, since an answer named elsewhere tells no session what the line asks."""
    missing = {}
    for name in owed:
        path = pathlib.Path(home, name, "SKILL.md")
        missing[name] = [f"no {path.as_posix()}"]
        if path.is_file():
            blocks = [" ".join(b.split()) for b in re.split(r"\n(?=\s*\n|\d+\. )", path.read_text(encoding="utf-8"))]
            missing[name] = min(([a for a in answers if f"`{a}`" not in b] for b in blocks), key=len)
    return missing


def run_plant_skill_answers(fx):
    """TOOL-aProppedDoor-7, the closing review's item 4: each answer `run_build` prints is named by both installed
    Skills that call the verb; a planted Skill whose step leaves one out is caught. Round 2's item 8: a Skill whose kit is
    installed and which is not there fails by name, and only a Skill of a kit that is not installed is not asked for."""
    answers = read_run_answers()
    root = next((d for d in HERE.parents if (d / ".git").exists()), HERE.parent)
    env = {k: v for k, v in os.environ.items() if k != "GOV_HARNESS_TABLES"}   # this install's tables, not the fixture's
    _rc, named, _err = supervise.run_kit_tool(HERE, "policy", "policy.py", ["get", "runtime.harnesses"], root, env)
    rc, home, err = supervise.run_kit_tool(HERE, "runtime", "harness.py", ["install-target", "skill", *named.split()], root, env)
    home = os.environ.get("GOV_SKILL_HOME") or home.strip()
    owed = read_owed_skills(HERE)
    missing = check_skill_answers(root / home, answers, owed)
    one, other = RUN_SKILLS
    planted = fx.top / "skills" / one / "SKILL.md"
    kit, anchor = RUN_SKILLS[one]
    alone = fx.top / "alone" / kit / anchor
    alone.parent.mkdir(parents=True)
    alone.write_text("", encoding="utf-8")
    planted.parent.mkdir(parents=True)
    planted.write_text("5. Start.\n" + "".join(f"   - `{a}`: act.\n" for a in answers[:-1])
                       + f"6. Later, `{answers[-1]}`.\n", encoding="utf-8")
    said = (f"the installed {' and '.join('/' + n for n in owed)} name every answer: {', '.join(answers)}" if owed
            else f"neither kit of {', '.join(RUN_SKILLS)} is installed here, so nothing was compared")
    return [(said, bool(home) and not any(missing.values()), missing or (rc, err[-300:])),
            ("a step that leaves one answer out is caught, though the file names it elsewhere",
             check_skill_answers(fx.top / "skills", answers, [one]) == {one: answers[-1:]}, answers),
            ("a Skill that is not there is named, and is no pass", check_skill_answers(fx.top / "skills", answers, [other])
             == {other: [f"no {(fx.top / 'skills' / other / 'SKILL.md').as_posix()}"]}, other),
            ("only the Skill of an installed kit is asked for", (read_owed_skills(alone.parent.parent / HERE.name),
             read_owed_skills(fx.top / "nowhere" / HERE.name)) == ([one], []), one)]


def run_plant_spike_failed(fx):
    """AC2: `schema-return` `no` hosts in session, the marker written, the tick skipping the slug; an unmeasured
    `subagent-start` names that row."""
    fx.set_spike(schema="no")
    rc, one = fx.run_verb(FX)
    marker = read_hosted_epoch(fx.clone, FX)
    tick = fx.run_tick()
    fx.set_spike(start="unmeasured", schema="no")
    _rc, two = fx.run_verb(FX)
    return [("AC2 a failed spike row hosts in session", rc == 0 and f"{SAY} — {FX} · hosted in session · schema-return no"
             in one and marker == 1, (rc, marker, one[-500:])),
            ("AC2 the tick skips the hosted slug and starts none", f"supervisor — {FX} · hosted in session" in tick
             and "started" not in tick and fx.read_starts() == 0, tick[-600:]),
            ("AC2 an unmeasured row is named", f"hosted in session · subagent-start unmeasured" in two, two[-400:])]


def run_plant_follow(fx):
    """AC3: the client prints two announce lines appended while it runs, then the terminal tail, and exits 0."""
    import step
    proc = fx.run_verb(FX, "--follow", wait=False)
    first = proc.stdout.readline()
    log = step.resolve_announce_log(FX, fx.clone)
    log.parent.mkdir(parents=True, exist_ok=True)
    said = [f"2026-12-16T00:00:0{n}Z step — {FX} · step.build · item.build.unit · gov-builder · fx {n} · writes product"
            f" · attendance announce" for n in (1, 2)]
    with open(log, "a", encoding="utf-8", newline="\n") as fh:
        fh.write("".join(s + "\n" for s in said))
    time.sleep(RUN_FOLLOW_SECONDS + 1)
    fx.set_position(FX_TERMINAL)
    try:
        rest, _ = proc.communicate(timeout=120)
        rc = proc.returncode
    except subprocess.TimeoutExpired:
        proc.kill()
        rest, rc = proc.communicate()[0], "timeout"
    lines = rest.splitlines()
    at = [lines.index(s) if s in lines else -1 for s in said]
    end = next((i for i, ln in enumerate(lines) if ln.startswith("next — none · terminal")), -1)
    return [("AC3 the first line names the owner's controls", "controls:" in first and "lifecycle.py" in first, first),
            ("AC3 both lines, then the terminal tail, exit 0", rc == 0 and -1 not in at and at[0] < at[1] < end,
             (rc, at, end, rest[-600:]))]


def run_plant_two_drivers(fx):
    """AC4: the slug's supervisor live, a stale marker planted beside it: `--host-act` exits 2 naming it, no act."""
    import act as act_mod
    fx.set_spike()
    fx.run_verb(FX)
    resolve_hosted_path(fx.clone, FX).write_text("epoch 1\n", encoding="utf-8")
    fx.set_position(FX_ACT)
    fx.set_stage_cap(1, fan=1)
    rc, out = fx.run_verb("--host-act", FX)
    named = re.search(r"supervisor (\d+) drives it", out)
    acts = act_mod.resolve_acts_dir(fx.clone)
    # a hosted act's named call names its Workflow; the live supervisor's own launches name none
    hosted = [p.name for p in (acts.glob("*.named.json") if acts.is_dir() else [])
              if json.loads(p.read_text(encoding="utf-8")).get("tool") == "Workflow"]
    return [("AC4 the hosted path refuses while the supervisor drives", rc == 2 and named is not None
             and supervise.act.check_alive(int(named[1])), (rc, out[-500:])),
            ("AC4 no act is written", not hosted, hosted)]


def run_plant_hosted_act(fx):
    """AC5: a hosted act minted at the marker's epoch, its args carrying `act`; a Workflow payload with those args
    allowed, denied once the lease's epoch moves, and one carrying no `act` undecided. 1001 AC8: the named call
    holds the position's `allow` beside its Workflow."""
    import act_binding
    import bindings
    fx.set_spike(schema="no")
    fx.run_verb(FX)
    fx.set_position(dict(FX_ACT, next=dict(FX_ACT["next"], allow=supervise.FX_ALLOW)))
    fx.set_stage_cap(1, fan=1)
    roles = fx.runtime.parent / launch.resolve_kit_dir("roles", "handoff.py", HERE).name
    (roles / "handoff.py").write_text(FX_HANDOFF_PY, encoding="utf-8")
    # in process, as the supervisor's fixture launches: the launch's role read is this install's roles kit, every
    # other sibling the scratch install's. The binding goes through this install's writer, whose record door the
    # scratch install, holding no memory-tree kit, cannot resolve (TOOL-dWellOiledMachine-992 S3)
    said = io.StringIO()
    with contextlib.redirect_stdout(said), contextlib.redirect_stderr(io.StringIO()):
        rc = run_host_act(FX, fx.runtime, fx.clone, lambda *a: supervise.write_binding_sh(HERE, fx.clone, *a))
    out = said.getvalue()
    try:
        args = json.loads(out.strip().splitlines()[-1])
    except (ValueError, IndexError):
        args = {}
    act_id = args.get("act")
    named = act_binding.read_named_call(act_id, fx.clone) if act_id else None
    got = bindings.read_binding(fx.clone, act_id) if act_id else {"source": "none", "fields": None}
    epoch = (got.get("fields") or {}).get("epoch")
    payload = {"tool_name": "Workflow", "cwd": str(fx.clone),
               "tool_input": {"scriptPath": FX_ACT["next"]["script"], "args": args}}
    first = read_call_decision(payload, act_binding.read_act_facts("none", act_id, fx.clone) if act_id else {})
    fx.set_acquire(2)
    fx.run_verb(FX)
    moved = read_call_decision(payload, act_binding.read_act_facts("none", act_id, fx.clone) if act_id else {})
    bare = dict(payload, tool_input={"scriptPath": payload["tool_input"]["scriptPath"],
                                     "args": {k: v for k, v in args.items() if k != "act"}})
    none = read_call_decision(bare, {})
    return [("AC5 the printed args carry act", rc == 0 and bool(act_id), (rc, out[-600:])),
            ("AC5 the binding and named call exist with the marker's epoch", bool(named) and got.get("source") in ("local", "ref")
             and str(epoch) == "1", (named, got)),
            ("1001 AC8 the hosted act's named call holds the position's allow beside tool Workflow", bool(named)
             and named.get("allow") == supervise.FX_ALLOW and named.get("tool") == act_binding.WORKFLOW, named),
            ("AC5 the hosted Workflow call is allowed", first.get("decision") == "allow", first),
            ("AC5 the same call after the lease's epoch moves is denied", moved.get("decision") == "deny"
             and moved.get("rule") == "stale-epoch", moved),
            ("AC5 a call carrying no act gets no decision", none.get("decision") is None, none)]


def read_call_decision(payload, facts):
    """`resolveActCall` of act-binding.js over `payload` and `facts`, in a session with no GOV_SESSION_KIND, by
    `node -e`; shape-enforce held at `refuse`."""
    js = (HERE / "act-binding.js").as_posix()
    code = ("const m = require(process.argv[1]); const [p, f] = JSON.parse(require('fs').readFileSync(0, 'utf8'));"
            "process.stdout.write(JSON.stringify(m.resolveActCall(p, f, {}, () => 'refuse')))")
    env = {k: v for k, v in os.environ.items() if k not in ("GOV_SESSION_KIND", "GOV_ACT")}
    p = subprocess.run(["node", "-e", code, js], input=json.dumps([payload, facts]), capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=60, env=env)
    try:
        return json.loads(p.stdout)
    except ValueError:
        return {"decision": "unread", "why": p.stderr[-300:]}


def run_plant_actors(fx):
    """AC7: `--check-actors` over this kit's registry exits 0 with a handler per kind; a sixth kind exits 1."""
    import tomllib
    sup = [sys.executable, str(fx.runtime / "supervise.py"), "--check-actors"]
    run = lambda *a: subprocess.run([*sup, *a], capture_output=True, text=True, encoding="utf-8", errors="replace",  # noqa: E731
                                    stdin=subprocess.DEVNULL, timeout=60)
    real = run()
    kinds = next(p for p in tomllib.loads((fx.runtime / "points.toml").read_text(encoding="utf-8"))["point"]
                 if p["name"] == supervise.ACTOR_POINT)["kinds"]
    planted = fx.top / "points.toml"
    planted.write_text(f'[[point]]\nname = "{supervise.ACTOR_POINT}"\npurpose = "fx"\ncontract = "fx"\n'
                       f'kinds = {json.dumps([*kinds, "broker"])}\n', encoding="utf-8")
    sixth = run(str(planted))
    lines = real.stdout.splitlines()
    return [("AC7 a handler for each kind, exit 0", real.returncode == 0 and all(
                any(ln.startswith(f"supervisor: actor {k} · ") and "no handler" not in ln for ln in lines)
                for k in ("role", "command", "executor", "hook", "owner")), real.stdout[-600:]),
            ("AC7 a sixth kind exits 1 naming it", sixth.returncode == 1 and "supervisor: actor broker · no handler"
             in sixth.stdout, sixth.stdout[-400:])]


def run_plant_one_build(fx):
    """TOOL-aNarrowedTick-1 AC1, AC2, AC4, AC5: over two live leases, `--build` refuses a value that is no slug, names a
    build with no lease, prints one reason where the fleet tag is unread, and serves FX alone, dry and live; `run.py fx`
    starts FX alone inside START_BOUND; a tick that refuses says so through `run.py`, whatever its refusal opens with;
    and `run_tick` returns at its bound, with what the tick printed, while a child of the tick holds its output."""
    fx.set_spike()
    fx.add_other_lease()
    refused = [fx.run_build_tick(*args) for args in (("--build", ""), ("--build",), ("--build", "--dry-run"),
               ("--build", "../x"), ("--build", "a/b"), ("--build", ".x"), ("--build", "a b"))]
    none = fx.run_build_tick("--build", "hx")
    early = fx.read_build_files(FX) + fx.read_build_files(FX_OTHER)
    fleet = fx.runtime.parent / launch.resolve_kit_dir("playbook", "render_playbook.py", HERE).name / "render_playbook.py"
    answers = fleet.read_bytes()
    fleet.write_text("import sys\nsys.exit('REFUSED - fx')\n", encoding="utf-8")
    untagged = fx.run_build_tick("--build", FX)
    fleet.write_bytes(answers)
    dry = fx.run_build_tick("--dry-run", "--build", FX)
    dry_files = fx.read_build_files(FX)
    began = time.monotonic()
    rc, out = fx.run_verb(FX)
    took = time.monotonic() - began
    live = fx.run_build_tick("--build", FX)
    other = fx.read_build_files(FX_OTHER)
    conf = fx.clone / ".unattended.conf"
    conf.write_text(conf.read_text(encoding="utf-8") + 'RESUME_ATTEMPTS="six"\n', encoding="utf-8", newline="\n")
    _rc, six = fx.run_verb(FX)
    conf.unlink()
    _rc, bare = fx.run_verb(FX)
    # last, since the stub replaces this install's tick; its child ends by itself, well after the bound
    (fx.unattended / "resume-tick.sh").write_text(f"echo 'supervisor — {FX} · started'\nsleep 90 &\nsleep 90\n",
                                                  encoding="utf-8", newline="\n")
    began = time.monotonic()
    late = run_tick(fx.runtime, fx.clone, FX, bound=15)
    waited = time.monotonic() - began
    alone = [bool(said.splitlines()) and all(ln.startswith(f"supervisor — {FX} ·") for ln in said.splitlines())
             for _rc, said, _err in (dry, live)]
    return [("AC4 an empty, absent or non-slug --build is refused", all(r == 2 and not said and "--build" in err
             for r, said, err in refused), refused),
            ("AC4 a slug no lease names is one line, exit 0, and starts nothing", none[0] == 0 and none[1].splitlines() ==
             ["supervisor — hx · not started: this node holds no live or held build lease of it"] and not early,
             (none, early)),
            ("AC4 an unread fleet tag is one line, exit 0", untagged[0] == 0 and len(untagged[1].splitlines()) == 1
             and untagged[1].startswith(f"supervisor — {FX} · not started: this node's fleet tag is unread"), untagged),
            ("AC2 the dry run names this build alone and leaves no file", dry[0] == 0 and alone[0]
             and "would start" in dry[1] and not dry_files, (dry, dry_files)),
            ("AC2 the live run names this build alone", live[0] == 0 and alone[1], live),
            ("AC1 the named build's supervisor starts", rc == 0 and f"supervisor — {FX} · started" in out, (rc, out[-500:])),
            ("AC1 nothing of the other build is started or named", not other
             and not re.search(rf"\b{FX_OTHER}\b", out), (other, out[-500:])),
            (f"AC1 the start answers inside {START_BOUND} s", took < START_BOUND, round(took, 1)),
            ("AC5 a refusing tick is printed", "resume-tick: REFUSED" in bare, bare[-500:]),
            ("AC5 a refusal that opens with another prefix is printed", re.search(
                r"^resume-tick: exited 2 · .*RESUME_ATTEMPTS is declared as 'six'", six, re.M) is not None, six[-700:]),
            ("AC5 a tick past its bound returns at it, with what it printed", waited < 60 and late.splitlines()[:1] ==
             [f"supervisor — {FX} · started"] and "resume-tick: timed out after 15 s" in late and "not run" not in late,
             (round(waited, 1), late))]


def run_plant_whole_tick(fx):
    """TOOL-aNarrowedTick-1 AC3: the tick with no `--build` starts both leases' supervisors and runs its other steps."""
    fx.add_other_lease()
    said = fx.run_tick()
    return [("AC3 the ordinary tick starts every lease's supervisor", all(f"supervisor — {s} · started" in said
             for s in (FX, FX_OTHER)), said[-800:]),
            ("AC3 the ordinary tick runs its other steps", any(ln.startswith("cadence —") for ln in said.splitlines()),
             said[-800:])]


PLANTS = {"start": run_plant_start, "session-drives": run_plant_session_drives,
          "skill-answers": run_plant_skill_answers,
          "spike-failed": run_plant_spike_failed, "follow": run_plant_follow, "two-drivers": run_plant_two_drivers,
          "hosted-act": run_plant_hosted_act, "actors": run_plant_actors, "one-build": run_plant_one_build,
          "whole-tick": run_plant_whole_tick}


def run_fixture(plant=None) -> int:
    """Each plant over a fresh scratch install: one `run: ok|FAIL · <case>` line per check, exit 0 or 1."""
    bad = 0
    for name in [plant] if plant else list(PLANTS):
        fx = None
        try:
            fx = Fixture()
            results = PLANTS[name](fx)
        except Exception as exc:  # noqa: BLE001 — a fixture that raised is a failed case, named
            results = [(f"{name} ran", False, f"{type(exc).__name__}: {exc}")]
        finally:
            if fx is not None:
                with contextlib.suppress(OSError):
                    fx.remove()
        for case, ok, got in results:
            bad += not ok
            print(f"{SAY}: {'ok' if ok else 'FAIL'} · {name} · {case}{'' if ok else ' · %s' % (got,)}", flush=True)
    print(f"{SAY}: {'FAIL' if bad else 'PASS'} — {bad} failed")
    return 1 if bad else 0


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if argv[:1] == ["--fixture"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--plant" and argv[2] in PLANTS)):
        return run_fixture(argv[2] if len(argv) == 3 else None)
    if argv[:1] == ["--host-act"] and len(argv) == 2 and SLUG_RE.fullmatch(argv[1]):
        return run_host_act(argv[1], repo=os.getcwd())
    if len(argv) in (1, 2) and SLUG_RE.fullmatch(argv[0]) and argv[1:] in ([], ["--follow"]):
        return run_follow(argv[0], repo=os.getcwd()) if argv[1:] else run_build(argv[0], repo=os.getcwd())
    print("usage: python run.py <slug> [--follow] | --host-act <slug> | --fixture [--plant <case>]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
