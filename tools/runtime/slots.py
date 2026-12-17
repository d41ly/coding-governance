#!/usr/bin/env python3
"""slots.py — the slot ledger (I22, TOOL-dWellOiledMachine-9): a counting semaphore of nonce-named slots under
`runtime.agents-in-flight`, against which the supervisor reserves each act's agents before it launches the act.

    python slots.py status                       `slots — <i> in flight · <r> reserved · limit <k>`, then one line
                                                 per slot: `slot.<k> · <owner> · <run> · <agent> · heartbeat <age>s`,
                                                 then `graveyard · <n>` where reaps' entries await a sweep
    python slots.py reap                         remove_stale_slots: `slots — reaped <n>`
    python slots.py adopt <act> <size> <pid>     set_adopted_slots, run by the tick's reconcile for an adopted act
    python slots.py release <res>                remove_reservation, run by the tick's reconcile for a killed act
    python slots.py --fixture [--plant <case>]   each plant over scratch repositories

THE LEDGER is `<git-common-dir>/gov/slots/`, one per clone, so every session and supervisor of the clone counts
against one ledger. A slot is a directory `slot.<k>`, claimed by one `mkdir` in index order, as the run-gates
turnstile claims its beacons, holding one-line files: `res` (its reservation's id), `owner` (`act:<act>`), `run`,
`agent` (`-` while reserved), `pid`, `heartbeat` (epoch seconds), `ttl` (seconds) and, written last, `nonce`. A
slot directory with no `nonce` is an unfinished claim and is counted. Every slot present is in flight; the ones
whose `agent` reads `-` are reserved.

THE IN-FLIGHT LEDGER'S SLOTS (TOOL-dWellOiledMachine-43, `inflight.py`) are the same directories, owned
`session:<session id>` and keyed by run `call:<tool use id>` until a Workflow call's run is known, `run:<run id>`
after. `add_agent_slot` converts one reserved slot of a run by writing the agent's id, taking the slot's `claim`
file with an exclusive create so two starts never convert one slot; with none to convert it claims a fresh slot,
reservation `fresh-<hex>`, past the limit if it must. `remove_agent_slot` returns a converted slot of a `res-`
reservation to it, `agent` back to `-`, and clears a direct or fresh one. A direct call's slot carries `type`,
its `subagent_type`. These slots carry SESSION_SLOT_TTL, longer than any session, so `remove_stale_slots` leaves
them to the in-flight ledger's own sweep, keyed to the session's liveness.

THE LIMIT is `runtime.agents-in-flight`, read once per reserve through the policy kit's `get`, run as a bounded
process found by `launch.resolve_kit_dir`, since a kit imports no sibling kit; on `get`'s refusal, or with no
policy kit, the read takes the catalogue default and prints the refusal's line.

A REMOVAL IS A REAP BY RENAME (TOOL-dWellOiledMachine-70), the turnstile's holder reap: the `nonce` is read and
the slot judged, then the slot is renamed into `<ledger>/graveyard/slot.<k>.<pid>-<hex>`, a name unique to that
reap, so of two reapers exactly one wins and the other's rename fails and counts nothing. The winner reads the
`nonce` there: the one it judged, it deletes the entry; another, a successor's claim made between the judgement
and the rename, it renames back to `slot.<k>` or, that index claimed again, to the first free one, and counts
nothing. Each rename takes its target only where it is absent: Windows' rename refuses an existing target, and on
POSIX, whose rename replaces an empty directory, the target is first made by an exclusive `mkdir`. A slot with no
`nonce` is never taken. The winner writes a `reaper` file into its entry, its pid, a UTC stamp and its image, so
the sweep judges it by the unattended library's `check_pid_alive` (TOOL-dWellOiledMachine-90 S32).
`remove_stale_slots` first sweeps the graveyard: an entry whose reaper no longer runs and whose `nonce` is absent or
names no live slot is restored where its reservation is still held, its `pid` running and its heartbeat fresh, and
deleted otherwise (90 S46). A rename that finds its slot gone is a lost race; one refused otherwise, a handle held
open inside the slot on Windows, skips the slot with one stderr line until the next reap (90 S47).

SLOT_REAP_WINDOW (TOOL-dWellOiledMachine-70, the spec audit round 1's finding 38): between a reap's rename and its
restore a successor's slot is absent from the count, so an `add_reservation` counting in that instant may admit
one reservation over the limit, and a successor still writing its claim then fails that write. A lock over the
whole ledger would close it and serialise every reservation; the window is one reservation wide.

THE TICKETS (TOOL-dWellOiledMachine-45 S2), kept by the one ticket queue `tickets.py` (TOOL-dWellOiledMachine-79
S28), whose `read_queue` and `remove_ticket` this module re-exports over the ledger: a caller waiting for room
takes a ticket by `add_slot_ticket`, a file `<ledger>/queue/<epoch ns>-<nonce>` holding its `owner`, `run`,
`size`, `pid` and `kind` as one JSON object, written through a rename. The ticket that sorts first is the head, and
only the head asks for room (`admission.py`). A ticket whose `pid` no longer runs is cleared by
`remove_stale_tickets`, as the turnstile sweeps a dead waiter; its name is never reused, so the clear unlinks it.

WHAT IT DOES NOT CHECK: a slot whose claimer died between its `mkdir` and its `heartbeat` write, which no
heartbeat ever ages, so it is counted until removed by hand; a holder's pid, since a slot is judged by its
heartbeat alone; a successor's slot left in the graveyard whose holder died too, which the sweep deletes, since
no held reservation names it; a `reaper` record the library cannot probe, which keeps its entry, uncounted, until
it can; a dead waiter's pid reused by a live process, whose ticket stays at the head until that process exits, as the
turnstile's queue does.
"""
from __future__ import annotations

import itertools
import json
import os
import pathlib
import secrets
import shutil
import subprocess
import sys
import tempfile
import threading
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import launch  # noqa: E402
from tickets import add_ticket, read_queue, remove_ticket, remove_stale_tickets  # noqa: E402,F401 - the one ticket queue (79 S28, 90 S28)

SAY = "slots"
LIMIT_KEY = "runtime.agents-in-flight"
LIMIT_DEFAULT = 6        # the policy kit's catalogue default for LIMIT_KEY
BOUND = 120              # seconds the policy kit's `get` may take
RESERVED = "-"           # an `agent` no agent has claimed yet
FRESH = "fresh-"         # the reservation prefix of a slot an agent claimed with none to convert
GRAVEYARD = "graveyard"  # the ledger's subdirectory a reap renames a judged slot into (TOOL-dWellOiledMachine-70)
# The ttl of a session's slots (TOOL-dWellOiledMachine-43 §8 F7): thirty days, past any session's length, so the
# heartbeat reaper never clears a quiet session's slot and inflight.py's liveness sweep does.
SESSION_SLOT_TTL = 30 * 24 * 3600


class SlotsShort(Exception):
    """A reservation that does not fit: the slots in flight, the reserved ones among them, and the limit."""

    def __init__(self, in_flight, reserved, limit):
        self.in_flight, self.reserved, self.limit = in_flight, reserved, limit
        super().__init__(f"{SAY} — short · {in_flight} in flight · {reserved} reserved · limit {limit}")


# ------------------------------------------------------------------------------------------ reads
def resolve_ledger(repo=None) -> pathlib.Path:
    p = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=str(repo or "."),
                       capture_output=True, text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                       timeout=BOUND)
    if p.returncode or not p.stdout.strip():
        raise ValueError(f"{SAY} — refused · {repo or os.getcwd()} is not a git repository")
    return pathlib.Path(p.stdout.strip()) / "gov" / "slots"


def read_slot_limit(repo=None, here=HERE) -> int:
    """`runtime.agents-in-flight` through the policy kit's `get` in `repo`; LIMIT_DEFAULT, said, where refused."""
    try:
        kit = launch.resolve_kit_dir("policy", "policy.py", here)
        p = subprocess.run([sys.executable, str(kit / "policy.py"), "get", LIMIT_KEY], cwd=str(repo or "."),
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=BOUND)
        value = p.stdout.strip()
        if p.returncode == 0 and value.isdigit() and int(value) >= 1:
            return int(value)
        why = (p.stderr.strip().splitlines() or [f"get exited {p.returncode}, printing {value[:40]!r}"])[-1]
    except (LookupError, OSError, subprocess.TimeoutExpired) as exc:
        why = f"{type(exc).__name__}: {exc}"
    print(f"{SAY} — {LIMIT_KEY} · default {LIMIT_DEFAULT} · {why}"[:400], file=sys.stderr, flush=True)
    return LIMIT_DEFAULT


def read_slot_file(slot, name) -> str:
    try:
        return (pathlib.Path(slot) / name).read_text(encoding="utf-8").strip()
    except OSError:
        return ""


def read_slot_dirs(ledger) -> list:
    """`[(k, path)]` of every `slot.<k>` directory under `ledger`, in index order."""
    try:
        names = [p for p in pathlib.Path(ledger).iterdir() if p.is_dir()]
    except OSError:
        return []
    out = [(int(p.name[5:]), p) for p in names if p.name.startswith("slot.") and p.name[5:].isdigit()]
    return sorted(out)


def read_graveyard_dirs(ledger) -> list:
    """Every entry a reap renamed into `<ledger>/graveyard/`, by name."""
    try:
        return sorted(p for p in (pathlib.Path(ledger) / GRAVEYARD).iterdir() if p.is_dir())
    except OSError:
        return []


def measure_ledger(ledger):
    """-> (in flight, reserved): every slot present, and those whose `agent` is still RESERVED."""
    dirs = read_slot_dirs(ledger)
    return len(dirs), sum(1 for _k, d in dirs if read_slot_file(d, "agent") in (RESERVED, ""))


# ------------------------------------------------------------------------------------------ writes
def write_slot_file(slot, name, value):
    """One file, written whole through a rename, so a reader never sees half a value."""
    tmp = pathlib.Path(slot) / f".{name}.tmp"
    tmp.write_text(f"{value}\n", encoding="utf-8", newline="\n")
    os.replace(tmp, pathlib.Path(slot) / name)


def write_slot_claim(slot, res, owner, run, pid, ttl) -> str:
    """Fill a slot `mkdir` just claimed, its `nonce` last -> the nonce."""
    for name, value in (("heartbeat", int(time.time())), ("ttl", int(ttl)), ("res", res), ("owner", owner),
                        ("run", run), ("agent", RESERVED), ("pid", pid)):
        write_slot_file(slot, name, value)
    nonce = secrets.token_hex(8)
    write_slot_file(slot, "nonce", nonce)
    return nonce


def set_slot_dir(src, target) -> bool:
    """Rename the directory `src` to `target` only where `target` is absent -> whether it moved. Windows' rename
    refuses an existing target; POSIX's replaces an empty one, so there `target` is first made by an exclusive
    `mkdir`, which the rename then replaces. A taken `target` is False; any other OSError, `src` gone among them,
    is raised."""
    src, target = pathlib.Path(src), pathlib.Path(target)
    if os.name == "nt":
        try:
            os.rename(src, target)
        except FileExistsError:
            return False
        return True
    try:
        target.mkdir()
    except FileExistsError:
        return False
    try:
        os.rename(src, target)
    except OSError:
        target.rmdir()
        raise
    return True


def add_slot_back(entry, ledger, k) -> None:
    """S2: a successor's slot a reap renamed into the graveyard goes back to `slot.<k>` or, that index claimed again,
    to the first free index, up to the limit and then above it; a rename failing on anything but a taken index
    leaves the entry for the sweep."""
    for i in itertools.chain([k], (i for i in itertools.count(1) if i != k)):
        try:
            if set_slot_dir(entry, pathlib.Path(ledger) / f"slot.{i}"):
                return
        except OSError:
            return


REAPER = None   # this process's `reaper` record, read once: `<pid> <utc> <image>`


def read_reaper_record() -> str:
    """This process's `reaper` record (TOOL-dWellOiledMachine-90 S32): its pid, the UTC stamp of its first reap,
    after its own start, and its image through the library's `read_pid_image`, `absent` where none reads; the
    shape `check_pid_alive` takes, so a later holder of the pid, started after the stamp, reads `no`."""
    global REAPER
    if REAPER is None:
        import act   # here, not at the top: act imports kits a ledger read never needs
        pid = os.getpid()
        utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        REAPER = f"{pid} {utc} {act.run_pid_probe('read_pid_image', pid) or 'absent'}"
    return REAPER


def remove_guarded(slot, judge) -> bool:
    """Reap `slot` where `judge(slot)` holds after a first read of its `nonce`, by a rename into the graveyard that
    exactly one reaper wins; the winner writes its `reaper` record into the entry, then deletes the entry when its
    `nonce` is the one judged and renames it back when it is not -> whether a slot was removed. An unfinished claim,
    no nonce, is never taken. The rename's outcomes (TOOL-dWellOiledMachine-90 S47): `FileNotFoundError`, the slot
    gone, is a lost race and says nothing; `PermissionError` or any other OSError, a handle held open inside the
    slot on Windows among them, skips the slot with one stderr line and the next beat's reap retries it."""
    slot = pathlib.Path(slot)
    first = read_slot_file(slot, "nonce")
    if not first or not judge(slot):
        return False
    rec = read_reaper_record()   # before the rename, so the window it opens is one file write
    grave = slot.parent / GRAVEYARD
    entry = grave / f"{slot.name}.{os.getpid()}-{secrets.token_hex(4)}"
    try:
        grave.mkdir(exist_ok=True)
        if not set_slot_dir(slot, entry):
            return False
    except FileNotFoundError:   # the slot is gone: another reaper's win
        return False
    except OSError as exc:
        print(f"{SAY} — {slot.name} · reap skipped, retried at the next beat · {type(exc).__name__}: {exc}"[:400],
              file=sys.stderr, flush=True)
        return False
    try:
        write_slot_file(entry, "reaper", rec)
    except OSError:   # the entry's name still carries the reaper's pid
        pass
    if read_slot_file(entry, "nonce") == first:
        shutil.rmtree(entry, ignore_errors=True)
        return True
    (entry / "reaper").unlink(missing_ok=True)
    add_slot_back(entry, slot.parent, int(slot.name[5:]))
    return False


def check_reaper_alive(entry) -> bool:
    """Whether the reaper of the graveyard entry `entry` may still run: its `reaper` record's pid read by the
    library's `check_pid_alive` under the record's image and stamp, anything but `no` keeping it (90 S32); where an
    older reap wrote no record, the pid the entry's name carries, by `act.check_alive`."""
    import act   # here, not at the top: its liveness checks are needed only where an entry waits
    rec = read_slot_file(entry, "reaper").split(maxsplit=2)
    if rec and rec[0].isdigit():
        return act.run_pid_probe("check_pid_alive", rec[0], (rec[2:3] or [""])[0], (rec[1:2] or [""])[0]) != "no"
    pid = pathlib.Path(entry).name.rsplit(".", 1)[-1].split("-")[0]
    return pid.isdigit() and act.check_alive(int(pid))


def check_reservation_held(slot) -> bool:
    """TOOL-dWellOiledMachine-70 S2's rule: a slot's reservation is held while its `pid` runs and its heartbeat is
    fresh by `check_slot_stale`, its heartbeat and ttl both read."""
    import act   # here, not at the top: its liveness check is needed only where an entry waits
    pid = read_slot_file(slot, "pid")
    return (pid.isdigit() and read_slot_file(slot, "heartbeat").isdigit() and not check_slot_stale(slot)
            and act.check_alive(int(pid)))


def remove_graveyard_entries(ledger) -> int:
    """S3: sweep the graveyard -> the entries deleted. An entry whose reaper may still run (`check_reaper_alive`) or
    whose `nonce` names a live slot is kept. Of the rest, one whose reservation is still held
    (`check_reservation_held`), a successor's slot its reaper died before restoring, is restored by `add_slot_back`,
    never deleted (TOOL-dWellOiledMachine-90 S46); every other entry is deleted."""
    entries = read_graveyard_dirs(ledger)
    if not entries:
        return 0
    live = {read_slot_file(d, "nonce") for _k, d in read_slot_dirs(ledger)} - {""}
    n = 0
    for entry in entries:
        if check_reaper_alive(entry) or read_slot_file(entry, "nonce") in live:
            continue
        if check_reservation_held(entry):
            (entry / "reaper").unlink(missing_ok=True)
            k = entry.name.split(".")[1]
            add_slot_back(entry, ledger, int(k) if k.isdigit() else 1)
            continue
        shutil.rmtree(entry, ignore_errors=True)
        n += 1
    return n


def add_reservation(ledger, owner, run, size, pid, ttl, repo=None, here=HERE) -> str:
    """S3: `size` slots under one new reservation id, all or nothing -> the id. SlotsShort, writing nothing, where
    the slots present plus `size` pass the limit, or where a claim is lost to a concurrent `mkdir`, which releases
    what this call took."""
    limit = read_slot_limit(repo, here)
    ledger = pathlib.Path(ledger)
    ledger.mkdir(parents=True, exist_ok=True)
    held = {k for k, _d in read_slot_dirs(ledger)}
    in_flight, reserved = measure_ledger(ledger)
    if in_flight + int(size) > limit:   # the count, not the index: slots a lowered limit left above it count
        raise SlotsShort(in_flight, reserved, limit)
    res, taken = "res-" + secrets.token_hex(6), []
    for k in (k for k in range(1, limit + 1) if k not in held):
        if len(taken) == int(size):
            break
        slot = ledger / f"slot.{k}"
        try:
            slot.mkdir()
        except OSError:   # a concurrent claim took it: release ours, all or nothing
            break
        taken.append(slot)
        write_slot_claim(slot, res, owner, run, pid, ttl)
    if len(taken) < int(size):
        for slot in taken:
            shutil.rmtree(slot, ignore_errors=True)
        raise SlotsShort(*measure_ledger(ledger), limit)
    return res


def remove_reservation(ledger, res) -> int:
    """S4: clear every slot of `res`, nonce-guarded -> the slots removed; and release `res` from the node ledgers
    (TOOL-dWellOiledMachine-53 S4), the project derived from the clone `ledger` sits in."""
    n = sum(remove_guarded(d, lambda s: read_slot_file(s, "res") == res) for _k, d in read_slot_dirs(ledger))
    import ledgers   # here, not at the top: ledgers imports this module
    try:
        ledgers.release_reservation(res, pathlib.Path(ledger).parent.parent)
    except (ledgers.Refused, TimeoutError, OSError, ValueError) as exc:   # its expires-utc releases it instead
        print(f"{SAY} — {res} · not released from the node ledgers · {exc}"[:400], file=sys.stderr, flush=True)
    return n


def write_heartbeat(ledger, res) -> int:
    """S4: rewrite the `heartbeat` of every slot of `res` -> the slots beaten."""
    n = 0
    for _k, d in read_slot_dirs(ledger):
        if read_slot_file(d, "res") == res:
            try:
                write_slot_file(d, "heartbeat", int(time.time()))
                n += 1
            except OSError:   # removed under us: a reap's, and the next reserve counts it gone
                pass
    return n


def check_slot_stale(slot, now=None) -> bool:
    """A slot whose `heartbeat` is older than its own `ttl`; one with either unreadable is not judged stale."""
    hb, ttl = read_slot_file(slot, "heartbeat"), read_slot_file(slot, "ttl")
    return hb.isdigit() and ttl.isdigit() and (now or time.time()) - int(hb) > int(ttl)


def remove_stale_slots(ledger) -> int:
    """S4: clear, by a reap, every slot whose heartbeat is older than its own ttl -> the slots removed; the graveyard
    is swept first."""
    remove_graveyard_entries(ledger)
    return sum(remove_guarded(d, check_slot_stale) for _k, d in read_slot_dirs(ledger))


def set_reservation_act(ledger, res, act, pid) -> int:
    """S5: the launched act's id as `owner` and `run`, and its session's pid, in every slot of `res`."""
    n = 0
    for _k, d in read_slot_dirs(ledger):
        if read_slot_file(d, "res") == res:
            for name, value in (("owner", f"act:{act}"), ("run", f"act:{act}"), ("pid", pid)):
                write_slot_file(d, name, value)
            n += 1
    return n


def set_reservation_run(ledger, res, run) -> int:
    """TOOL-dWellOiledMachine-43 S2, S4: `run` as the run of every slot of `res` -> the slots written."""
    n = 0
    for _k, d in read_slot_dirs(ledger):
        if read_slot_file(d, "res") == res:
            write_slot_file(d, "run", run)
            n += 1
    return n


def add_agent_slot(ledger, owner, run, agent, pid, ttl, match=None) -> str:
    """TOOL-dWellOiledMachine-43 S5: count `agent` once -> the name of the slot it holds. The first reserved slot
    whose run is `run`, or for a direct agent, `run` None, whose run is a `call:`, and with `match` whose files
    hold its values, its `claim` taken by an exclusive create, gets `agent` written; with none, a fresh slot at
    the first free index, past the limit if it must, since a start cannot be refused, owned `owner` under
    reservation `fresh-<hex>`, its run `run` or `direct`."""
    ledger = pathlib.Path(ledger)
    for _k, d in read_slot_dirs(ledger):
        held = read_slot_file(d, "run")
        if (held != run if run else not held.startswith("call:")) or read_slot_file(d, "agent") != RESERVED \
                or not read_slot_file(d, "nonce"):
            continue
        if match and any(read_slot_file(d, name) != value for name, value in match.items()):
            continue
        try:
            os.close(os.open(d / "claim", os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except OSError:   # another start converted it first, or it was removed under us
            continue
        write_slot_file(d, "agent", agent)
        return d.name
    ledger.mkdir(parents=True, exist_ok=True)
    k, res = 0, FRESH + secrets.token_hex(6)
    while True:
        k += 1
        slot = ledger / f"slot.{k}"
        try:
            slot.mkdir()
        except FileExistsError:
            continue
        write_slot_claim(slot, res, owner, run or "direct", pid, ttl)
        os.close(os.open(slot / "claim", os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        write_slot_file(slot, "agent", agent)
        return slot.name


def remove_agent_slot(ledger, agent) -> int:
    """TOOL-dWellOiledMachine-43 S6: the slot `agent` holds -> 1 where found. A converted slot of a `res-`
    reservation keyed to a run goes back to it, `agent` `-` and its `claim` dropped, since the run may start more
    agents; a direct call's or a fresh slot is cleared, nonce-guarded."""
    n = 0
    for _k, d in read_slot_dirs(ledger):
        if read_slot_file(d, "agent") != agent:
            continue
        if read_slot_file(d, "res").startswith("res-") and read_slot_file(d, "run").startswith("run:"):
            write_slot_file(d, "agent", RESERVED)
            (d / "claim").unlink(missing_ok=True)
            n += 1
        else:
            n += remove_guarded(d, lambda s: read_slot_file(s, "agent") == agent)
    return n


def set_adopted_slots(ledger, act, size, pid, repo=None, here=HERE) -> str:
    """S7: beat the slots `act` still owns -> their reservation id; with none left, reserve `size` for it with no
    limit check, since the act already runs, saying `slots — <act> · rebuilt · over limit <k>` past the limit."""
    owner = f"act:{act}"
    mine = [d for _k, d in read_slot_dirs(ledger) if read_slot_file(d, "owner") == owner and read_slot_file(d, "res")]
    if mine:
        res = read_slot_file(mine[0], "res")
        for r in {read_slot_file(d, "res") for d in mine}:
            write_heartbeat(ledger, r)
        return res
    limit = read_slot_limit(repo, here)
    ledger = pathlib.Path(ledger)
    ledger.mkdir(parents=True, exist_ok=True)
    res, taken, k = "res-" + secrets.token_hex(6), 0, 0
    while taken < int(size):
        k += 1
        slot = ledger / f"slot.{k}"
        try:
            slot.mkdir()
        except FileExistsError:
            continue
        write_slot_claim(slot, res, owner, owner, pid, read_adopted_ttl())
        taken += 1
    if measure_ledger(ledger)[0] > limit:
        print(f"{SAY} — {act} · rebuilt · over limit {limit}", flush=True)
    return res


def read_adopted_ttl() -> int:
    """Three supervisor beats, read off supervise.py's SUPERVISOR_BEAT_SECONDS, the ttl its own reservations carry."""
    import supervise   # here, not at the top: supervise imports this module
    return 3 * supervise.SUPERVISOR_BEAT_SECONDS


# ------------------------------------------------------------------------------------------ the tickets
def add_slot_ticket(ledger, owner, run, size, pid, kind="agent") -> str:
    """TOOL-dWellOiledMachine-45 S2: a new ticket at the queue's tail holding the waiter's fields -> its name, through
    the one ticket queue (TOOL-dWellOiledMachine-79 S28)."""
    return add_ticket(ledger, {"owner": owner, "run": run, "size": int(size), "pid": int(pid), "kind": kind})


# ------------------------------------------------------------------------------------------ the CLI
def print_status(ledger, repo=None) -> int:
    in_flight, reserved = measure_ledger(ledger)
    print(f"{SAY} — {in_flight} in flight · {reserved} reserved · limit {read_slot_limit(repo)}")
    now = int(time.time())
    for k, d in read_slot_dirs(ledger):
        hb = read_slot_file(d, "heartbeat")
        age = f"{now - int(hb)}s" if hb.isdigit() else "-"
        print(f"slot.{k} · {read_slot_file(d, 'owner') or '-'} · {read_slot_file(d, 'run') or '-'} · "
              f"{read_slot_file(d, 'agent') or '-'} · heartbeat {age}")
    graves = len(read_graveyard_dirs(ledger))
    if graves:
        print(f"graveyard · {graves}")
    return 0


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if argv[:1] == ["--fixture"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--plant" and argv[2] in PLANTS)):
        return run_fixture(argv[2] if len(argv) == 3 else None)
    try:
        ledger = resolve_ledger()
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    if argv == ["status"]:
        return print_status(ledger)
    if argv == ["reap"]:
        print(f"{SAY} — reaped {remove_stale_slots(ledger)}")
        return 0
    if argv[:1] == ["adopt"] and len(argv) == 4 and argv[2].isdigit() and int(argv[2]) >= 1 and argv[3].isdigit():
        import act as act_mod
        if act_mod.ACT_RE.fullmatch(argv[1]):
            set_adopted_slots(ledger, argv[1], int(argv[2]), argv[3])
            return 0
    if argv[:1] == ["release"] and len(argv) == 2 and argv[1].startswith("res-") and argv[1][4:].isalnum():
        print(f"{SAY} — released {remove_reservation(ledger, argv[1])} · {argv[1]}")
        return 0
    print("usage: python slots.py status | reap | adopt <act> <size> <pid> | release <res>"
          " | --fixture [--plant <case>]", file=sys.stderr)
    return 2


# ------------------------------------------------------------------------------------------ the fixture
class Fixture:
    """A scratch repository under the host temp directory, short-named, whose committed policy file sets
    `runtime.agents-in-flight` to `limit`; the real policy kit answers its `get`."""

    def __init__(self, limit):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="sl-"))
        run = lambda *a: subprocess.run(["git", "-c", "user.name=fx", "-c", "user.email=fx@example.invalid", *a],  # noqa: E731
                                        cwd=str(self.top), capture_output=True, timeout=BOUND)
        run("init", "-q", "--template=")
        run("symbolic-ref", "HEAD", "refs/heads/main")
        policy = self.top / ".governance" / "policy.toml"
        policy.parent.mkdir(parents=True)
        policy.write_text(f"[runtime]\nagents-in-flight = {limit}\n", encoding="utf-8", newline="\n")
        run("add", "-A")
        run("commit", "-q", "--no-verify", "-m", "fixture")
        self.ledger = resolve_ledger(self.top)

    def add(self, size, ttl=180):
        return add_reservation(self.ledger, "act:fx", "act:fx", size, os.getpid(), ttl, repo=self.top)

    def read_names(self):
        return [d.name for _k, d in read_slot_dirs(self.ledger)]

    def run_cli(self, *args):
        p = subprocess.run([sys.executable, str(HERE / "slots.py"), *args], cwd=str(self.top), capture_output=True,
                           text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=BOUND)
        return p.stdout + p.stderr

    def remove(self):
        def remove_readonly(func, path, _exc):   # git writes its objects read-only on Windows
            os.chmod(path, 0o700)
            func(path)
        shutil.rmtree(self.top, onexc=remove_readonly)


def run_plant_reserve(fx):
    """AC1: at a limit of 6, reserve 3, 3, then 1."""
    one, two = fx.add(3), fx.add(3)
    status = fx.run_cli("status")
    try:
        fx.add(1)
        short = None
    except SlotsShort as exc:
        short = str(exc)
    names = fx.read_names()
    # A lowered limit: slot.7 to slot.9 left by a limit of 9, and the second reservation released, so slot.4 to
    # slot.6 are free by index while six slots are in flight; the count alone refuses one more.
    remove_reservation(fx.ledger, two)
    for k in (7, 8, 9):
        (fx.ledger / f"slot.{k}").mkdir()
        write_slot_claim(fx.ledger / f"slot.{k}", "res-above", "act:above", "act:above", os.getpid(), 180)
    try:
        fx.add(1)
        lowered = None
    except SlotsShort as exc:
        lowered = str(exc)
    return [("AC1 two reservations of 3 return ids and status counts 6 in flight",
             bool(one and two and one != two) and f"{SAY} — 6 in flight · 6 reserved · limit 6" in status, status),
            ("AC1 the third raises SlotsShort naming limit 6, with no seventh directory",
             bool(short) and "limit 6" in short and len(names) == 6, (short, names)),
            ("AC1 under a lowered limit, six in flight with slot.4 free, one more raises SlotsShort",
             bool(lowered) and "6 in flight" in lowered and "slot.4" not in fx.read_names(), (lowered, fx.read_names()))]


def run_plant_race(fx):
    """AC2: two slots held, then slot.5 and slot.6 claimed by another between the count and the claims."""
    fx.add(2)
    real = measure_ledger

    def measure_then_plant(ledger):
        got = real(ledger)
        globals()["measure_ledger"] = real   # once: the short's own count reads the ledger as it is
        for k in (5, 6):
            slot = pathlib.Path(ledger) / f"slot.{k}"
            slot.mkdir()
            write_slot_claim(slot, "res-other", "act:other", "act:other", os.getpid(), 180)
        return got
    globals()["measure_ledger"] = measure_then_plant
    try:
        fx.add(3)
        raised = False
    except SlotsShort:
        raised = True
    finally:
        globals()["measure_ledger"] = real
    names = fx.read_names()
    return [("AC2 a claim lost mid-reserve raises SlotsShort and leaves the ledger as it found it",
             raised and names == ["slot.1", "slot.2", "slot.5", "slot.6"], (raised, names))]


def run_plant_nonce_swap(fx):
    """AC3: a slot's nonce rewritten between remove_reservation's two reads is restored; unchanged, it is removed."""
    res = fx.add(1)
    real, reads = read_slot_file, []

    def read_then_swap(slot, name):
        got = real(slot, name)
        if name == "nonce" and not reads:
            reads.append(got)
            write_slot_file(slot, "nonce", secrets.token_hex(8))   # a re-claim between the two reads
        return got
    globals()["read_slot_file"] = read_then_swap
    try:
        swapped = remove_reservation(fx.ledger, res)
    finally:
        globals()["read_slot_file"] = real
    kept = fx.read_names()
    plain = remove_reservation(fx.ledger, res)
    return [("AC3 a slot whose nonce moved between the two reads is restored", swapped == 0 and kept == ["slot.1"],
             (swapped, kept)),
            ("AC3 with the nonce unchanged it is removed", plain == 1 and not fx.read_names(), (plain, fx.read_names()))]


def run_plant_stale(fx):
    """AC4: one slot whose heartbeat is older than its ttl and one fresh; `slots.py reap` removes the first only."""
    fx.add(1, ttl=60)
    write_slot_file(fx.ledger / "slot.1", "heartbeat", int(time.time()) - 600)
    fx.add(1, ttl=60)
    out = fx.run_cli("reap")
    return [("AC4 reap removes the stale slot and keeps the fresh one",
             f"{SAY} — reaped 1" in out and fx.read_names() == ["slot.2"], (out, fx.read_names()))]


def run_plant_reaper_race(fx):
    """TOOL-dWellOiledMachine-70 AC1: two remove_stale_slots against one stale slot, each past its judgement before
    either removes, twenty times: one reap and no error each time, and nothing left in the ledger."""
    real, rounds = check_slot_stale, []
    for _round in range(20):
        fx.add(1, ttl=60)
        write_slot_file(fx.ledger / "slot.1", "heartbeat", int(time.time()) - 600)
        gate, got = threading.Barrier(2, timeout=10), []

        def check_stale_then_wait(slot, now=None):
            judged = real(slot, now)
            gate.wait()   # both reapers judged before either removes
            return judged

        def run_reaper():
            try:
                got.append(remove_stale_slots(fx.ledger))
            except Exception as exc:  # noqa: BLE001 — a reaper that raised is the error AC1 names
                got.append(f"{type(exc).__name__}: {exc}")
        globals()["check_slot_stale"] = check_stale_then_wait
        try:
            reapers = [threading.Thread(target=run_reaper) for _ in range(2)]
            for t in reapers:
                t.start()
            for t in reapers:
                t.join(60)
        finally:
            globals()["check_slot_stale"] = real
        rounds.append((sorted(got, key=str), fx.read_names(), [p.name for p in read_graveyard_dirs(fx.ledger)]))
    bad = [r for r in rounds if r != ([0, 1], [], [])]
    return [("AC1 two reapers of one stale slot, twenty times: one reap each, no error, nothing left",
             not bad, bad[:3])]


def run_plant_successor_restore(fx):
    """TOOL-dWellOiledMachine-70 AC2: a successor claims the judged slot's index between the judgement and the
    rename; the winner finds its nonce in the graveyard and renames it back, to slot.1, or, with slot.1 claimed
    again meanwhile, to slot.2, and status counts it."""
    real_stale, real_read, out = check_slot_stale, read_slot_file, []
    for again in (False, True):
        shutil.rmtree(fx.ledger, ignore_errors=True)
        fx.add(1, ttl=60)
        write_slot_file(fx.ledger / "slot.1", "heartbeat", int(time.time()) - 600)
        successor = {}

        def check_stale_then_swap(slot, now=None):
            judged = real_stale(slot, now)
            shutil.rmtree(slot)   # the judged slot reaped by another, and its index claimed by a successor
            pathlib.Path(slot).mkdir()
            successor["nonce"] = write_slot_claim(slot, "res-successor", "act:successor", "act:successor",
                                                  os.getpid(), 180)
            return judged

        def read_then_claim(slot, name):
            got = real_read(slot, name)
            if again and name == "nonce" and pathlib.Path(slot).parent.name == GRAVEYARD and "third" not in successor:
                successor["third"] = fx.ledger / "slot.1"   # slot.1 claimed again before the restore
                successor["third"].mkdir()
                write_slot_claim(successor["third"], "res-third", "act:third", "act:third", os.getpid(), 180)
            return got
        globals().update(check_slot_stale=check_stale_then_swap, read_slot_file=read_then_claim)
        try:
            reaped = remove_stale_slots(fx.ledger)
        finally:
            globals().update(check_slot_stale=real_stale, read_slot_file=real_read)
        held = {d.name: (read_slot_file(d, "nonce"), read_slot_file(d, "res")) for _k, d in read_slot_dirs(fx.ledger)}
        at = "slot.2" if again else "slot.1"
        status = fx.run_cli("status")
        want = f"{SAY} — {2 if again else 1} in flight"
        out.append((f"AC2 the successor's slot is restored at {at} with its nonce and res, and status counts it",
                    reaped == 0 and held.get(at) == (successor.get("nonce"), "res-successor") and want in status
                    and not read_graveyard_dirs(fx.ledger), (reaped, held, status)))
    return out


def run_plant_graveyard_sweep(fx):
    """TOOL-dWellOiledMachine-70 AC3: a graveyard entry from a killed reaper, its nonce naming no live slot, is
    deleted by the next remove_stale_slots; a live reaper's entry and a live slot are kept."""
    fx.add(1)
    dead = subprocess.run([sys.executable, "-c", "import os; print(os.getpid())"], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=BOUND)
    orphan = fx.ledger / GRAVEYARD / f"slot.2.{int(dead.stdout)}-{secrets.token_hex(4)}"
    kept = fx.ledger / GRAVEYARD / f"slot.3.{os.getpid()}-{secrets.token_hex(4)}"
    for entry in (orphan, kept):
        entry.mkdir(parents=True)
        write_slot_file(entry, "nonce", secrets.token_hex(8))
    status = fx.run_cli("status")
    reaped = remove_stale_slots(fx.ledger)
    left = [p.name for p in read_graveyard_dirs(fx.ledger)]
    return [("AC3 status names both entries awaiting a sweep", "graveyard · 2" in status, status),
            ("AC3 the killed reaper's entry is swept; the live reaper's entry and the live slot are kept",
             reaped == 0 and left == [kept.name] and fx.read_names() == ["slot.1"], (reaped, left, fx.read_names()))]


def read_dead_pid() -> int:
    """The pid of a python process that has exited."""
    p = subprocess.run([sys.executable, "-c", "import os; print(os.getpid())"], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=BOUND)
    return int(p.stdout)


def write_grave_entry(fx, k, reaper, stale=False) -> tuple:
    """A slot of one reservation, held by this process, moved into the graveyard as a killed reap leaves it, its
    `reaper` record `reaper`; `stale`, its heartbeat ten minutes old -> (the entry, its nonce)."""
    slot = fx.ledger / f"slot.{k}"
    slot.mkdir(parents=True)
    nonce = write_slot_claim(slot, f"res-g{k}", "act:fx", "act:fx", os.getpid(), 60)
    if stale:
        write_slot_file(slot, "heartbeat", int(time.time()) - 600)
    entry = fx.ledger / GRAVEYARD / f"slot.{k}.{reaper.split()[0]}-{secrets.token_hex(4)}"
    entry.parent.mkdir(exist_ok=True)
    os.rename(slot, entry)
    write_slot_file(entry, "reaper", reaper)
    return entry, nonce


def run_plant_killed_reaper_holding_successor(fx):
    """TOOL-dWellOiledMachine-90 AC32 (S32, S46): a killed reaper's entry holding a successor's slot, still held, is
    restored by the sweep, never deleted; its stale sibling is deleted; an entry whose `reaper` record names this
    live process under another image, a recycled pid, is swept as dead; and status over the graveyard counts only
    `slot.<k>`. RED against a sweep deleting by nonce alone, and against one judging the reaper by its pid alone."""
    utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    dead = f"{read_dead_pid()} {utc} python.exe"
    held, held_nonce = write_grave_entry(fx, 1, dead)
    write_grave_entry(fx, 2, dead, stale=True)
    write_grave_entry(fx, 3, f"{os.getpid()} {utc} recycled.exe", stale=True)
    status = fx.run_cli("status")
    reaped = remove_stale_slots(fx.ledger)
    names = {d.name: read_slot_file(d, "nonce") for _k, d in read_slot_dirs(fx.ledger)}
    return [("90 AC32 status over three graveyard entries counts only slot.<k>: none in flight",
             f"{SAY} — 0 in flight" in status and "graveyard · 3" in status, status),
            ("90 AC32 the sweep restores the held successor at slot.1, deletes the stale and the recycled entries",
             names == {"slot.1": held_nonce} and not read_graveyard_dirs(fx.ledger)
             and not (fx.ledger / "slot.1" / "reaper").exists(), (reaped, names, read_graveyard_dirs(fx.ledger)))]


def run_plant_open_handle(fx):
    """TOOL-dWellOiledMachine-90 AC47 (S47): a stale slot with a handle held open inside it: on Windows the reap's
    rename is refused, the slot skipped with one stderr line and no exception, and once the handle closes the next
    reap removes it (elsewhere the rename succeeds at once); and a held successor restored by the sweep onto an
    occupied index takes the next free one, the occupant untouched."""
    import contextlib
    import io
    fx.add(1, ttl=60)
    write_slot_file(fx.ledger / "slot.1", "heartbeat", int(time.time()) - 600)
    err = io.StringIO()
    handle = open(fx.ledger / "slot.1" / "heartbeat", encoding="utf-8")
    try:
        with contextlib.redirect_stderr(err):
            first = remove_stale_slots(fx.ledger)
    finally:
        handle.close()
    after = fx.read_names()
    second = remove_stale_slots(fx.ledger)
    skipped = (first, after) == (0, ["slot.1"]) and "slot.1 · reap skipped, retried at the next beat" in err.getvalue()
    out = [("90 AC47 a slot held open is skipped, not raised, and the next reap removes it",
            (skipped if os.name == "nt" else first == 1) and second == (1 if os.name == "nt" else 0)
            and not fx.read_names(), (first, after, second, err.getvalue()[-300:]))]
    utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    _entry, nonce = write_grave_entry(fx, 1, f"{read_dead_pid()} {utc} python.exe")
    occupant = fx.add(1)   # slot.1 claimed again while its old holder waits in the graveyard
    occ_nonce = read_slot_file(fx.ledger / "slot.1", "nonce")
    remove_stale_slots(fx.ledger)
    names = {d.name: (read_slot_file(d, "nonce"), read_slot_file(d, "res")) for _k, d in read_slot_dirs(fx.ledger)}
    out.append(("90 AC47 a restore onto an occupied index takes the next free one, the occupant untouched",
                names == {"slot.1": (occ_nonce, occupant), "slot.2": (nonce, "res-g1")}, names))
    return out


PLANTS = {"reserve": run_plant_reserve, "race": run_plant_race, "nonce-swap": run_plant_nonce_swap,
          "stale": run_plant_stale, "reaper-race": run_plant_reaper_race,
          "successor-restore": run_plant_successor_restore, "graveyard-sweep": run_plant_graveyard_sweep,
          "killed-reaper-holding-successor": run_plant_killed_reaper_holding_successor,
          "open-handle": run_plant_open_handle}


def run_fixture(plant=None) -> int:
    """Each plant over a fresh scratch repository at a limit of 6: one `slots: ok|FAIL · <case>` line per check."""
    bad = 0
    for name in [plant] if plant else list(PLANTS):
        fx = None
        try:
            fx = Fixture(6)
            results = PLANTS[name](fx)
        except Exception as exc:  # noqa: BLE001 — a fixture that raised is a failed case, named
            results = [(f"{name} ran", False, f"{type(exc).__name__}: {exc}")]
        finally:
            if fx is not None:
                fx.remove()
        for case, ok, got in results:
            bad += not ok
            print(f"{SAY}: {'ok' if ok else 'FAIL'} · {name} · {case}{'' if ok else ' · %s' % (got,)}", flush=True)
    print(f"{SAY}: {'FAIL' if bad else 'PASS'} — {bad} failed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
