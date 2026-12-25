#!/usr/bin/env python3
"""tether.py — end what an ended owner left behind, through handles that cannot name another process.

gov:kit process-monitor@0.32

Contract: memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-3.md

    python <this kit>/tether.py register [--session <id>] [--pid <n>] [--watch]
    python <this kit>/tether.py register --launcher <kind> --pid <n> [--detached]   # prints the chain
    python <this kit>/tether.py sweep [--dry-run] [--session <id>]
    python <this kit>/tether.py watch (--session <id> | --launcher <kind>-<pid>-<start>)
    python <this kit>/tether.py status [--check-conf]
    python <this kit>/tether.py residue [--cause <cause>]   # a bar's own leftover, asked at a bar's start

Every verb takes `--root <dir>`, by default `PROCMON_ROOT` and then the current directory. EXIT 0 or 1.

THE REGISTRY is `<git-common-dir>/procmon/`: one record per registered session and launcher, one
heartbeat per watcher, `sweeps.log`, `scan.json` and the empty `scan.lock`. This module is its one writer,
`owner.py#read_registry` its one reader of records. `scan.json` holds, for each Git Bash process of the
machine, its ids, its hangup mask, the size of its environment, the values of the three owner names
(`owner.py#OWNER_NAMES`) and the paths its output goes to. No other environment value and no command line
is written, logged or printed.

THE WATCHERS OF ONE REPOSITORY SHARE ONE GIT BASH SCAN PER TICK (TOOL-aLeashedReaper-3), since that walk is
the cost of a tick. On Windows one watcher takes it under `scan.lock` and leaves it in `scan.json`; each
other one judges over it for itself, once and only while it is fresh, or else scans for itself. The read
right before an end is always the watcher's own, and so is its last tick.

WHOSE PROCESS IT IS, AND WHETHER IT IS LEFT OVER, IS `owner.py`'s ANSWER and never decided here. What is
decided here is whose leftovers this caller may act on (`check_authority`), that two reads a grace apart
agreed (`derive_targets`), and that the process ended is the one judged (`run_end`): each target is
pinned by one handle, its creation time is read through that handle, the whole population is judged
again while the handles are held, and the end goes through the same handle. Whether it ended is a later
read of the process table, never a call's result.

A FAILED READ IS BLIND: nothing is ended, the figures are null and not zero, and the reason is named.

Every module is imported when this one starts, so a running watcher survives the loss of its worktree.

`residue` JUDGES ANOTHER WAY (TOOL-aLeashedReaper-1), since a wedged process gives up no environment. It ends
a Git Bash process only when all four hold: no live parent; it runs a script of this repository; it is past
its leg's limit, with the `timeout` that led the leg gone too; and the start records the bars write prove that
this same run started it. It names each candidate it leaves, and it does not reach:
- a wedge of another run, which still stands and can still slow this bar;
- a process that a killed bar's leg started after that bar's last write;
- a leftover started through `bash -c`, and one that left the leg's group;
- a run whose session id is not the earlier bar's, unless both have the same `run:<slug>` cause;
- a script that was deleted, but from a scratch copy `<git-common-dir>/<name>.<digits>/`, which counts;
- a Windows `python` or `node` that Git Bash started, while the `bash.exe` it was forked from stands: msys lists
  no such process, and it is a live Windows parent.

LIMITS.
- A process one harness walk of Windows parents can reach is not this kit's to keep alive: the watcher's
  own parent has ended, and whether a harness job ends a watcher that could not leave it is UNVERIFIED.
- No POSIX end was exercised where this was written. Without `os.pidfd_open` the start time is read
  again immediately before the signal and the end is reported `unpinned`. No scan is shared there, since
  that read walks no shell.
- A hang of the machine's file locks. The lock call is a try that returns at once, and nothing bounds it if
  it does not.
- A step of the wall clock. A step back makes shared scans and earlier reads count for less, so an end can
  come later. A step forward can bring two scans closer than a grace; the watcher's own clock and its own
  read before an end still hold.
- An end inside `PROCMON_OWNER_BOUND_S`. The bound is the target. A shared scan up to two ticks old, or a wait
  for a slow scanner, can make an end later than it, and `read_owner_conf` leaves no room for either.
"""
import argparse
import ctypes
import datetime
import glob
import json
import os
import re
import select
import signal
import subprocess
import sys
import tempfile
import time
import types

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import owner  # noqa: E402
import reap  # noqa: E402
import scope  # noqa: E402

MODES = ("reap", "report", "off")
# What a watcher lives by while no conf could be read at all. It judges nothing then.
FALLBACK = {"mode": None, "bound": 120, "tick": 20, "grace": 40, "keep": ()}
# Two bursts of the size this kit was built over. PINNED as a choice.
SWEEP_LOG_CAP_LINES = 2000
RENAME_BOUND_S = 1.0
# How old a shared scan may be, and how long the watcher that scans is waited for. PINNED as choices.
SCAN_AGE_TICKS = 2
SCAN_WAIT_TICKS = 1.5
NO_FIGURES = {"found": None, "ended": None, "kept": None, "unsure": None, "unsure_names": []}
# Rule 2 of owner.py: the harness, an owner process and the caller's own chain are nobody's leftovers.
PROTECTED_REASON = re.compile(r"(?:8 its native child [0-9]+: )?(?:step 3 under leftover [0-9]+, )?2 ")


class TetherRefused(RuntimeError):
    """The call may not proceed. Nothing was written and nothing was ended."""


class OwnerUndeclared(TetherRefused):
    """The conf assigns no PROCMON_OWNER_ key, by the adopter's own test: it predates the owner cleanup."""


# ------------------------------------------------------------------ the conf

def read_owner_conf(root):
    """The five values of the conf under `root`, or TetherRefused. Nothing is defaulted."""
    path = os.path.join(root, ".process-monitor.conf")
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
    except OSError as exc:
        raise TetherRefused("no .process-monitor.conf could be read at %s (%s)" % (root, exc.strerror))
    if not re.search(r"(?m)^\s*PROCMON_OWNER_[A-Z_]*=", text):
        raise OwnerUndeclared("PROCMON_OWNER_MODE is not declared, and it has no default")
    try:
        got = {key: scope.read_conf_value(text, "PROCMON_" + key)
               for key in ("OWNER_MODE", "OWNER_BOUND_S", "OWNER_TICK_S", "OWNER_GRACE_S", "KEEP")}
    except scope.ScopeRefused as exc:
        raise TetherRefused(str(exc))
    conf = {"keep": tuple((got.pop("KEEP") or "").split())}
    for key, value in got.items():
        if value is None:
            raise TetherRefused("PROCMON_%s is not declared, and it has no default" % key)
        if key == "OWNER_MODE":
            if value not in MODES:
                raise TetherRefused("PROCMON_OWNER_MODE is %r, outside the closed set %s"
                                    % (value, "|".join(MODES)))
            conf["mode"] = value
        elif not re.fullmatch("[1-9][0-9]{0,8}", value):
            raise TetherRefused("PROCMON_%s is %r, not a positive whole number" % (key, value))
        else:
            conf[key.split("_")[1].lower()] = int(value)
    if conf["grace"] + 2 * conf["tick"] >= conf["bound"]:
        raise TetherRefused("PROCMON_OWNER_GRACE_S plus two of PROCMON_OWNER_TICK_S is %d, not under "
                            "PROCMON_OWNER_BOUND_S %d" % (conf["grace"] + 2 * conf["tick"], conf["bound"]))
    return conf


# ------------------------------------------------------------------ the registry

def resolve_home(root):
    """`(common_dir, health_log)` for the repository `root` stands in, or TetherRefused. The common dir is
    `owner.derive_repo_common`'s, the one `owner.py --print` reads the registry through, never the health
    log's folder, which sits under `runlog/` (TOOL-dWellOiledMachine-34 S8)."""
    common = owner.derive_repo_common(root)
    log = reap.resolve_health_log(root) if common else ""
    if not common or not log:
        raise TetherRefused("%s is in no git repository, so there is no registry" % root)
    return common, log


def run_retried(act, *args):
    """`act(*args)`, tried again for a second while a reader holds the file. None, or the last refusal."""
    limit = time.monotonic() + RENAME_BOUND_S
    while True:
        try:
            act(*args)
            return None
        except FileNotFoundError as exc:
            return exc
        except OSError as exc:
            if time.monotonic() >= limit:
                return exc
            time.sleep(0.05)


def write_record(path, record):
    """One JSON file, whole or not at all: a temporary name no reader opens, renamed over. False when
    it could not be written, said on stderr."""
    staged = ""
    try:
        fd, staged = tempfile.mkstemp(dir=os.path.dirname(path), suffix=".tmp")
        with open(fd, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(record, fh)
        fault = run_retried(os.replace, staged, path)
    except OSError as exc:
        fault = exc
    if fault is None:
        return True
    if staged and os.path.exists(staged):
        run_retried(os.unlink, staged)
    sys.stderr.write("tether: %s was not written (%s)\n" % (path, fault))
    return False


def read_record(path):
    """The JSON object at `path`, None when there is no file, {} when it is not an object."""
    try:
        with open(path, encoding="utf-8") as fh:
            got = json.load(fh)
        return got if isinstance(got, dict) else {}
    except FileNotFoundError:
        return None
    except (OSError, ValueError):
        return {}


def derive_owner(record):
    """The owner tuple a registry record stands for, as `owner.py` spells it."""
    if "session" in record:
        return ("session", record["session"], record["owner_pid"], record["owner_start"])
    return ("launcher", record["kind"], record["pid"], record["start"])


def derive_owner_key(who):
    """The owner whose record `who` names: a `call` is of its session's record."""
    return ("session", *who[1:]) if who[0] == "call" else who


def render_owner(who):
    return ":".join(map(str, who)) if who else ""


def derive_beat_path(home, who):
    stem = who[1] if who[0] != "launcher" else "launcher.%s-%d-%d" % who[1:]
    return os.path.join(home, "watch", stem + ".json")


def check_current(path, who):
    """False when the record at `path` is gone or names another owner process."""
    record = read_record(path)
    if record is None:
        return False
    names = ("owner_pid", "owner_start") if who[0] == "session" else ("pid", "start")
    return not record or tuple(record.get(n) for n in names) == who[2:]


def scan_owner_sessions(home, who):
    """Every session id whose current record names `who`'s own process, `who`'s first."""
    out, folder = [who[1]], os.path.join(home, "sessions")
    try:
        names = sorted(os.listdir(folder))
    except OSError:
        names = []
    for name in names:
        record = read_record(os.path.join(folder, name)) if name.endswith(".json") else None
        if record and name == "%s.json" % record.get("session") and record["session"] not in out \
                and (record.get("owner_pid"), record.get("owner_start")) == who[2:]:
            out.append(record["session"])
    return out


def remove_spent(home, who):
    """The record of `who`, archived or current, and its heartbeat."""
    part = "sessions" if who[0] == "session" else "launchers"
    folder = os.path.join(home, part)
    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)
        try:
            mine = name.endswith(".json") and derive_owner(read_record(path) or {}) == who
        except KeyError:
            continue
        if mine:
            run_retried(os.unlink, path)
    beat = derive_beat_path(home, who)
    if (read_record(beat) or {}).get("owner") == render_owner(who):
        run_retried(os.unlink, beat)


def add_sweep_line(home, *fields):
    """One TAB line in `sweeps.log`; at the cap the newest half is kept through a rename first."""
    log = os.path.join(home, "sweeps.log")
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    line = "\t".join([stamp] + [re.sub(r"[\t\r\n]", " ", "" if f is None else str(f)) for f in fields])
    try:
        held = []
        if os.path.exists(log):
            with open(log, "rb") as fh:
                held = fh.readlines()
        if len(held) >= SWEEP_LOG_CAP_LINES:
            trim = "%s.trim.%d" % (log, os.getpid())
            with open(trim, "wb") as fh:
                fh.writelines(held[-(SWEEP_LOG_CAP_LINES // 2):])
            os.replace(trim, log)
        with open(log, "ab") as fh:
            fh.write((line + "\n").encode("utf-8"))
    except OSError as exc:
        sys.stderr.write("tether: sweeps.log was not written (%s)\n" % exc)


# ------------------------------------------------------------------ whose, and since when

def check_gone(table, who):
    """Is the owner gone? An unreadable start is UNKNOWN, which is not gone."""
    return owner.derive_owner_state(table, who[2], who[3]) == owner.GONE


def check_authority(who, authority, rows, registry):
    """May this caller act on the leftovers of `who`? `authority` holds `own`, the pid and start of the
    caller's own owner process, and `session`, an id asked for by name; either may be None."""
    key = derive_owner_key(who)
    if key not in {derive_owner(r) for r in registry["sessions"] + registry["launchers"]}:
        return False
    if key[0] == "session" and (key[2:] == authority["own"] or key[1] == authority["session"]):
        return True
    return check_gone(rows, who)


def check_aged(first, now, grace):
    """Are two reads a grace apart, by the watcher's own clock and by the times of their scans?"""
    return all(b - a >= grace for a, b in zip(first, now))


def derive_targets(verdicts, rows, registry, authority, seen, now, grace):
    """`(targets, seen)`: winpid to `(start, owner)` for each leftover two reads a grace apart agree on.

    `rows` is the table keyed on winpid. `registry["blind"]` holds every blind line of the read. `seen`
    maps `(winpid, start)` to the owner and the time of the first read; an `UNSURE` row nobody owns is
    in it for the counts, under the owner None, and is never a target. The time of a read, `now`, is the
    pair `check_aged` compares.
    """
    targets, kept = {}, {}
    if registry["blind"]:
        return targets, kept
    for pid, (verdict, who, _why) in verdicts.items():
        if not (verdict == owner.UNSURE and who is None
                or verdict == owner.LEFTOVER and who and check_authority(who, authority, rows, registry)):
            continue
        key = (pid, rows[pid]["start"])
        first = seen[key][1] if key in seen and seen[key][0] == who else now
        kept[key] = (who, first)
        if who is not None and check_aged(first, now, grace):
            targets[pid] = (rows[pid]["start"], who)
    return targets, kept


def derive_counts(verdicts, rows, registry, authority, seen, now, grace, outcomes, idle):
    """The four figures and the named unsure. `outcomes` is `run_end`'s, and `idle` is why a leftover a
    grace old was not ended in this pass: `report mode` or `dry run`. Null under any blind source."""
    if registry["blind"]:
        return dict(NO_FIGURES)
    found = ended = kept = 0
    names = []
    for pid, (verdict, who, why) in sorted(verdicts.items()):
        key = (pid, rows[pid]["start"])
        aged = key in seen and seen[key][0] == who and check_aged(seen[key][1], now, grace)
        if who is None:
            if verdict != owner.UNSURE or not aged:
                continue
        elif verdict not in (owner.LEFTOVER, owner.KEPT, owner.UNSURE) or PROTECTED_REASON.match(why) \
                or not check_authority(who, authority, rows, registry):
            continue
        if verdict == owner.LEFTOVER:
            why = outcomes.get(pid) or (idle if aged or idle == "dry run" else "in its grace")
            if why in ("reused", "already gone"):
                continue
        found += 1
        if verdict == owner.KEPT:
            kept += 1
        elif why == "ended" and verdict == owner.LEFTOVER:
            ended += 1
        else:
            names.append({"winpid": pid, "start": key[1], "image": rows[pid]["image"],
                          "owner": render_owner(who), "why": why})
    return {"found": found, "ended": ended, "kept": kept, "unsure": len(names), "unsure_names": names}


# ------------------------------------------------------------------ the end

if os.name == "nt":
    import msvcrt
    from ctypes import wintypes

    owner.K32.TerminateProcess.argtypes = [wintypes.HANDLE, wintypes.UINT]
    owner.K32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
    owner.K32.WaitForSingleObject.restype = wintypes.DWORD


class WindowsPin:
    """One open handle. While it is held, its pid names no other process."""
    unpinned = False

    def __init__(self, pid):
        # PROCESS_TERMINATE, PROCESS_QUERY_LIMITED_INFORMATION, SYNCHRONIZE
        self.handle = owner.K32.OpenProcess(0x1 | owner.QUERY_LIMITED | 0x100000, False, pid)
        self.failure = ""
        if not self.handle:
            gone = ctypes.get_last_error() == owner.ERROR_NO_SUCH_PID
            self.failure = "already gone" if gone else "denied"

    def read_start(self):
        return owner.read_start(self.handle)

    def check_exited(self, wait_s=0):
        return owner.K32.WaitForSingleObject(self.handle, int(wait_s * 1000)) == 0

    def run_terminate(self):
        return bool(owner.K32.TerminateProcess(self.handle, 1))

    def remove(self):
        if self.handle:
            owner.K32.CloseHandle(self.handle)
        self.handle = None


class PosixPin:
    """A pidfd where the kernel has one. Where it has none nothing is pinned, and that is reported."""

    def __init__(self, pid):
        self.pid, self.fd, self.failure = pid, None, ""
        self.unpinned = not hasattr(os, "pidfd_open")
        try:
            if not self.unpinned:
                self.fd = os.pidfd_open(pid)
        except ProcessLookupError:
            self.failure = "already gone"
        except OSError:
            self.failure = "denied"

    def read_start(self):
        return (owner.read_posix_stat("/proc", self.pid) or {}).get("start")

    def check_exited(self, wait_s=0):
        if self.fd is not None:
            poll = select.poll()
            poll.register(self.fd, select.POLLIN)
            return bool(poll.poll(int(wait_s * 1000)))
        limit = time.monotonic() + wait_s
        while self.read_start() is not None:
            if time.monotonic() >= limit:
                return False
            time.sleep(0.05)
        return True

    def run_terminate(self):
        kill = getattr(signal, "SIGKILL", 9)
        try:
            if self.fd is not None:
                signal.pidfd_send_signal(self.fd, kill)
            else:
                os.kill(self.pid, kill)
        except OSError:
            return False
        return True

    def remove(self):
        if self.fd is not None:
            os.close(self.fd)
        self.fd = None


PIN = WindowsPin if os.name == "nt" else PosixPin


def check_git_image(image):
    image = image.lower()
    return image in ("git", "git.exe") or image.startswith("git-")


def derive_order(targets, table, edges):
    """`(order, held)`: gits oldest first, then the rest youngest first, and the targets that stand under
    a live git that is no target. A child is never older than its parent, so the youngest first puts
    every descendant before its ancestor with no walk, and a cycle in the edges cannot stall it.

    Git goes first because on Git for Windows a hook ended by TerminateProcess reads as success to the
    git that waits on it (gotcha signal-killed-hook-reads-as-success), which lands an ungated push.
    """
    gits = {pid for pid, row in table.items() if check_git_image(row["image"])}
    held = {pid for pid in targets
            if any(up in gits and up not in targets for up in owner.scan_kin(pid, edges))}
    free = sorted((targets[pid][0], pid) for pid in targets if pid not in held)
    return ([pid for _start, pid in free if pid in gits]
            + [pid for _start, pid in reversed(free) if pid not in gits], held)


def run_end(targets, judge):
    """End each of `targets`, winpid to `(start, owner)`, that is still what it was judged to be.

    `judge()` reads the table, the identities and the registry again and answers the verdicts, the
    edges and one list of blind lines. Returns `outcomes`, winpid to one word each, the `order` ended
    in, the `blind` lines of the second judgement, and how many ends were `unpinned`.
    """
    if not hasattr(targets, "get"):
        raise TetherRefused("run_end was handed a %s, not the mapping of winpid to (start, owner): "
                            "without the start a reused pid would be ended" % type(targets).__name__)
    outcomes, order, pins, sent, refused = {}, [], {}, [], []
    report = {"outcomes": outcomes, "order": order, "blind": [], "unpinned": 0}
    try:
        for pid, (start, _who) in targets.items():
            pin = pins[pid] = PIN(pid)
            if pin.failure:
                outcomes[pid] = pin.failure
            elif start is None or pin.read_start() != start:
                outcomes[pid] = "reused"
                pin.remove()
        live = {pid: t for pid, t in targets.items() if pid not in outcomes}
        if not live:
            return report
        try:
            verdicts, edges, blind = judge()
            table = {r["winpid"]: r for r in owner.read_process_table()}
        except owner.OwnerRefused as exc:
            verdicts, edges, blind, table = {}, {}, ["the second read: %s" % exc], {}
        report["blind"] = list(blind)
        for pid, (_start, who) in list(live.items()):
            got = verdicts.get(pid, (None, None))
            if blind or got[0] != owner.LEFTOVER or got[1] != who:
                gone = not blind and got[0] is None and pins[pid].check_exited()
                outcomes[pid] = "already gone" if gone else "changed"
                del live[pid]
        report["unpinned"] = sum(1 for pid in live if pins[pid].unpinned)
        protected = {os.getpid(), *owner.scan_kin(os.getpid(), edges)}

        def run_one(pid):
            """True when the target's end was sent, or it had ended already."""
            pin = pins[pid]
            if pid in protected:
                outcomes[pid] = "changed"
            elif pin.check_exited():
                outcomes[pid] = "already gone"
            elif pin.read_start() != targets[pid][0]:
                outcomes[pid] = "reused"
            elif pin.run_terminate():
                order.append(pid)
                sent.append(pid)
            elif pin.check_exited():
                outcomes[pid] = "already gone"
            else:  # Windows refuses the end of a process that is ending, so the verifying read judges it
                outcomes[pid] = "denied"
                refused.append(pid)
            return pid in sent or outcomes[pid] == "already gone"

        gits = [pid for pid in derive_order(live, table, edges)[0]
                if pid in table and check_git_image(table[pid]["image"])]  # one may have just ended
        for pid in gits:
            if pid in derive_order(live, table, edges)[1]:
                continue
            # A git that did not end is no target any more, so whatever stands under it is held.
            if not (run_one(pid) and pins[pid].check_exited(reap.SETTLE_S)):
                del live[pid]
        # ponytail: the batch is ended microseconds apart, so a loop shell seldom starts another child
        # between its child's end and its own. One that does leaves a process that waits its own grace,
        # which can pass the bound. A job or a suspend per tree is the upgrade, if the catalogue's loop
        # shapes ever show it.
        free, held = derive_order(live, table, edges)
        for pid in free:
            if pid not in gits:
                run_one(pid)
        outcomes.update((pid, "held by git") for pid in held)
        limit = time.monotonic() + reap.SETTLE_S
        while sent or refused:
            try:
                rows = {r["winpid"]: r["start"] for r in owner.read_process_table()}
            except owner.OwnerRefused:
                outcomes.update((pid, "unverified") for pid in sent)
                break
            # A listed row whose start cannot be read may be the target still, so it is not gone.
            still = {pid for pid in sent + refused if rows.get(pid, 0) in (None, targets[pid][0])}
            if not still or time.monotonic() >= limit:
                outcomes.update((pid, "survivor" if pid in still else "ended") for pid in sent)
                outcomes.update((pid, "already gone") for pid in refused if pid not in still)
                break
            time.sleep(0.25)
        return report
    finally:
        for pin in pins.values():
            pin.remove()


def write_outcomes(home, log, targets, table, report):
    """One `sweeps.log` line per target, and one `tree-killed` health line per owner something was sent
    to: a pass that was refused every target killed no tree."""
    tally = {}
    for pid, word in report["outcomes"].items():
        start, who = targets[pid]
        add_sweep_line(home, render_owner(who), pid, start, table[pid]["image"], word)
        figures = tally.setdefault(render_owner(who), {})
        figures[word] = figures.get(word, 0) + 1
    for who, figures in tally.items():
        if any(figures.get(word) for word in ("ended", "survivor", "unverified")):
            reap.add_health_event(log, "tether", "tree-killed", "owner %s %s unpinned %d" % (
                who, " ".join("%s %d" % (w.replace(" ", "-"), n) for w, n in sorted(figures.items())),
                report["unpinned"]))


# ------------------------------------------------------------------ the watcher

def read_scan(path, me, used, limit):
    """The scan left at `path`, as `(taken, starts, listed)`, or None where this watcher may not use it: it
    does not parse whole, it is no newer than `used`, the last one this watcher took in, it is from the
    future or over `limit` seconds old, or it did not see this watcher, `me`, running."""
    try:
        record = read_record(path) or {}
        taken, starts = record["taken"], {int(pid): start for pid, start in record["starts"].items()}
        if used < taken <= time.time() <= taken + limit and starts.get(me[0]) == me[1]:
            return taken, starts, owner.parse_msys_identities(record["text"], record["kept"])
    except Exception:  # a damaged file means an own scan, whatever reading it raises
        pass
    return None


def add_scan(path, clock):
    """`(at, rows, starts, listed)`: a scan taken now and, once it parsed whole, left at `path` for the other
    watchers. `at` and the process table `rows` are read right before it, and `starts` holds each process
    that ran before it and still ran after it. Raises OwnerRefused, and then nothing is left."""
    at, rows = (clock(), time.time()), owner.read_process_table()
    text, kept = owner.read_msys_text()
    listed = owner.parse_msys_identities(text, kept)
    after = {r["winpid"]: r["start"] for r in owner.read_process_table()}
    starts = {r["winpid"]: r["start"] for r in rows
              if r["start"] is not None and after.get(r["winpid"]) == r["start"]}
    write_record(path, {"taken": at[1], "starts": starts, "text": text, "kept": kept})
    return at, rows, starts, listed


def read_shared(watch, conf, clock):
    """`(at, rows, scan, own)`: when this tick read, by its own clock and by the time of its scan; the table
    its own scan began with, else None; what `owner.read_identities` takes as `scan`; and whether this
    watcher took the scan. One watcher scans at a time. The lock ends with its process, and a scanner that
    holds it for `SCAN_WAIT_TICKS` is waited for no longer. Raises OSError when no lock file opens."""
    path, limit = os.path.join(watch["home"], "scan.json"), time.monotonic() + SCAN_WAIT_TICKS * conf["tick"]
    with open(os.path.join(watch["home"], "scan.lock"), "ab") as lock:
        while True:
            try:
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
                held = True
            except OSError:
                held = False
            got = read_scan(path, watch["me"], watch["used"], SCAN_AGE_TICKS * conf["tick"])
            if got or held or time.monotonic() >= limit:
                break
            time.sleep(0.5)
        if got:
            watch["used"] = got[0]
            return (clock(), got[0]), None, lambda: got[1:], False
        try:
            at, rows, starts, listed = add_scan(path, clock)
        except owner.OwnerRefused as exc:
            fault = exc

            def scan():
                """The refusal, handed on, so that this tick is blind."""
                raise fault
            return (clock(), time.time()), None, scan, True
    watch["used"] = at[1]
    return at, rows, lambda: (starts, listed), True


def build_readers(root, common):
    """The reads of one pass, injected so a probe can drive a tick over tables of its own."""
    def read_verdicts(rows, conf, scan=None):
        identities, blind = owner.read_identities(rows, scan)
        registry = owner.read_registry(common)
        registry["blind"] = blind + registry["blind"]
        verdicts = owner.derive_ownership(rows, identities, registry, {
            "common_dir": common, "keep": conf["keep"], "self": os.getpid()})
        return verdicts, registry, owner.build_owner_edges(rows, identities)

    return types.SimpleNamespace(conf=lambda: read_owner_conf(root), clock=time.monotonic,
                                 table=lambda: owner.read_process_table(), judge=read_verdicts,
                                 share=read_shared if os.name == "nt" else None)


def run_judged_end(read, conf, targets):
    """`run_end` with a judgement that reads everything again."""
    def read_again():
        verdicts, registry, edges = read.judge(read.table(), conf)
        return verdicts, edges, registry["blind"]
    return run_end(targets, read_again)


def check_fresh(beat, table, now):
    """Was this heartbeat written at most three of its own ticks ago, by a watcher that is alive?"""
    try:
        return now - beat["at"] <= 3 * beat["tick"] \
            and owner.derive_owner_state(table, beat["pid"], beat["start"]) == owner.ALIVE
    except (KeyError, TypeError):
        return False


def check_watch_held(beat, table, me, who):
    """Does this heartbeat name an older fresh watcher of the same owner process? `me` is `(pid, start)`.
    A hung older watcher whose beat went stale yields the slot."""
    try:
        theirs = (beat["start"], beat["pid"])
        return not beat["exiting"] and beat["owner"].rsplit(":", 2)[1:] == [str(n) for n in who[2:]] \
            and theirs < (me[1], me[0]) and check_fresh(beat, table, time.time())
    except (KeyError, TypeError, AttributeError):
        return False


def write_heartbeat(watch, beat, table):
    """One heartbeat per session of the owner process. False, and nothing written, when an older watcher
    of the same owner holds it."""
    who = watch["owner"]
    owners = [who] if who[0] == "launcher" else [
        ("session", sid, *who[2:]) for sid in scan_owner_sessions(watch["home"], who)]
    paths = {derive_beat_path(watch["home"], one): one for one in owners}
    if any(check_watch_held(read_record(path) or {}, table, watch["me"], who) for path in paths):
        return False
    for path, one in paths.items():
        write_record(path, dict(beat, owner=render_owner(one)))
    return True


def render_fault(source, exc):
    """One blind line. A refusal says why; any other exception names its class, since its text may
    hold what it was reading."""
    told = isinstance(exc, (TetherRefused, owner.OwnerRefused))
    return "%s: %s" % (source, exc if told else type(exc).__name__)


def run_tick(watch, read):
    """One tick over the injected readers. None to go on, else the exit status."""
    now, who, blind, status, table, conf = read.clock(), watch["owner"], [], None, {}, None
    if not check_current(watch["record"], who):
        return 0  # archived or pruned: the new record's watcher covers what is left
    try:
        conf = watch["conf"] = read.conf()
    except Exception as exc:
        blind.append(render_fault("conf", exc))
    last = watch["conf"] or FALLBACK
    figures = dict(NO_FIGURES)
    if conf and conf["mode"] == "off":
        status = 0
    else:
        # A wait for a scanner can pass between `now` and the table. What is first seen in the table is stamped
        # with its clock, `at[0]`; the bound is compared on `now`, so a tick that borrowed is never the last.
        at, rows, scan, own = (now, now), None, None, True
        if conf and read.share:
            lent = None
            if now - watch["gone"].get(who, now) < conf["bound"]:
                try:
                    lent = read.share(watch, conf, read.clock)
                except Exception:  # no lock file, or anything else: this tick scans for itself
                    pass
            at, rows, scan, own = lent or ((read.clock(), time.time()), None, None, True)
        try:
            table = {r["winpid"]: r for r in rows or read.table()}
            watch["unread"] = None
        except Exception as exc:
            blind.append(render_fault("process-table", exc))
            watch["unread"] = at[0] if watch["unread"] is None else watch["unread"]
            status = 1 if now - watch["unread"] >= last["bound"] else None
        else:
            if not check_gone(table, who):
                watch["gone"].pop(who, None)
            elif now - watch["gone"].setdefault(who, at[0]) >= last["bound"]:
                status = 0
            if conf:
                try:
                    figures = run_pass(watch, read, conf, table, now, blind, at, scan, own)
                except Exception as exc:
                    blind.append(render_fault("tick", exc))
    if blind:
        figures, watch["seen"] = dict(NO_FIGURES), {}
    watch["ended_total"] += figures["ended"] or 0
    if not check_current(watch["record"], who):
        return 0  # this tick pruned it
    beat = dict(figures, owner="", pid=watch["me"][0], start=watch["me"][1], at=time.time(),
                tick=last["tick"], mode=conf and conf["mode"], ended_total=watch["ended_total"],
                blind=blind, exiting=status is not None)
    return status if write_heartbeat(watch, beat, table) else 0


def run_pass(watch, read, conf, table, now, blind, at, scan, own):
    """Judge, end under `reap`, prune. Returns the figures and adds each blind line to `blind`. `at`, `scan`
    and `own` are `read_shared`'s, and a watcher prunes only on a scan of its own."""
    verdicts, registry, _edges = read.judge(list(table.values()), conf, scan)
    blind.extend(registry["blind"])
    seen = watch["seen"]
    targets, watch["seen"] = derive_targets(verdicts, table, registry, watch["authority"], seen, at,
                                            conf["grace"])
    outcomes = {}
    if targets and conf["mode"] == "reap":
        report = run_judged_end(read, conf, targets)
        outcomes = report["outcomes"]
        blind.extend(report["blind"])
        write_outcomes(watch["home"], watch["log"], targets, table, report)
    if blind:
        return dict(NO_FIGURES)
    named = {derive_owner_key(one) for _verdict, one, _why in verdicts.values() if one}
    for one in {derive_owner(r) for r in registry["sessions"] + registry["launchers"]}:
        if not check_gone(table, one):
            watch["gone"].pop(one, None)
        elif now - watch["gone"].setdefault(one, at[0]) >= conf["bound"] and one not in named and own:
            remove_spent(watch["home"], one)
    return derive_counts(verdicts, table, registry, watch["authority"], watch["seen"], at,
                         conf["grace"], outcomes, "report mode")


def run_watch(watch, read):
    """Ticks until one answers an exit status. The time a tick took is part of its interval."""
    while True:
        started = time.monotonic()
        try:
            status = run_tick(watch, read)
        except Exception as exc:  # a heartbeat that could not be written goes stale, which says so
            sys.stderr.write("tether: %s\n" % render_fault("tick", exc))
            status = None
        if status is not None:
            return status
        tick = (watch["conf"] or FALLBACK)["tick"]
        time.sleep(max(0.2, tick - (time.monotonic() - started)))


def run_detached(root, home, *flags):
    """Start `watch` with no owner key in its environment and nothing of the caller's held open. The
    caller then exits, so the watcher has no live parent. False, said on stderr, when it did not start."""
    env = {k: v for k, v in os.environ.items() if k not in owner.OWNER_NAMES}
    argv = [sys.executable, os.path.abspath(__file__), "watch", "--root", root, *flags]
    # Its directory is the registry: a watcher standing in a worktree blocks its removal on Windows.
    keys = {"env": env, "cwd": home, "stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL,
            "stderr": subprocess.DEVNULL, "close_fds": True}
    try:
        if os.name != "nt":
            subprocess.Popen(argv, start_new_session=True, **keys)
            return True
        flags_nt = subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP
        try:
            subprocess.Popen(argv, creationflags=flags_nt | subprocess.CREATE_BREAKAWAY_FROM_JOB, **keys)
        except PermissionError:
            sys.stderr.write("tether: the watcher could not leave this job, so it ends with it\n")
            subprocess.Popen(argv, creationflags=flags_nt, **keys)
        return True
    except OSError as exc:
        sys.stderr.write("tether: the watcher did not start (%s)\n" % exc)
        return False


# ------------------------------------------------------------------ the verbs

def read_live_row(pid):
    """The table and the row of `pid`, whose start can be read, or TetherRefused."""
    if not re.fullmatch("[0-9]{1,10}", pid or ""):
        raise TetherRefused("--pid takes a process number, got %r" % (pid,))
    table = {r["winpid"]: r for r in owner.read_process_table()}
    row = table.get(int(pid))
    if row is None or row["start"] is None:
        raise TetherRefused("process %s is %s, so it cannot be an owner" % (
            pid, "not running" if row is None else "one whose start cannot be read"))
    return table, row


def cmd_register(args):
    root, env = args.root, os.environ
    if args.launcher:
        if not owner.KIND_SHAPE.fullmatch(args.launcher):
            raise TetherRefused("--launcher takes a kind of the shape [a-z][a-z-]*")
        session = env.get("CLAUDE_CODE_SESSION_ID", "")
        table, row = read_live_row(args.pid)
    else:
        session = args.session or env.get("CLAUDE_CODE_SESSION_ID", "")
        if not owner.SESSION_SHAPE.fullmatch(session):
            raise TetherRefused("the session id is absent or not of the shape %s"
                                % owner.SESSION_SHAPE.pattern)
        table, row = read_live_row(args.pid or env.get("CLAUDE_PID"))
    common, _log = resolve_home(root)
    home = os.path.join(common, "procmon")
    for part in ("sessions", "launchers", "watch"):
        os.makedirs(os.path.join(home, part), exist_ok=True)
    path = os.path.join(home, "sessions", session + ".json")
    if not args.launcher:
        prior = read_record(path) or {}
        pair = (prior.get("owner_pid"), prior.get("owner_start"))
        if None not in pair and pair != (row["winpid"], row["start"]):
            # Overwriting the pair would make whatever the ended process left FOREIGN for good.
            fault = run_retried(os.replace, path, os.path.join(
                home, "sessions", "%s.%d-%d.json" % (session, *pair)))
            if fault is not None:
                raise TetherRefused("the earlier record could not be archived (%s)" % fault)
        if not write_record(path, {"session": session, "owner_pid": row["winpid"],
                                   "owner_start": row["start"], "owner_image": row["image"],
                                   "root": root, "registered": time.time()}):
            return 1
        if args.watch:
            run_detached(root, home, "--session", session)
        return 0
    chain = env.get(owner.OWNERS_ENV, "")
    if owner.parse_owner_chain(chain) is None:
        sys.stderr.write("tether: the inherited owner chain did not parse and was dropped\n")
        chain = ""
    who = ("launcher", args.launcher, row["winpid"], row["start"])
    stem = "%s-%d-%d" % who[1:]
    if not write_record(os.path.join(home, "launchers", stem + ".json"), {
            "kind": args.launcher, "pid": row["winpid"], "start": row["start"],
            "detached": args.detached, "registered": time.time()}):
        return 1
    held = read_record(path) if owner.SESSION_SHAPE.fullmatch(session) else None
    covered = bool(held) and owner.derive_owner_state(
        table, held.get("owner_pid"), held.get("owner_start")) == owner.ALIVE and check_fresh(
        read_record(derive_beat_path(home, ("session", session))) or {}, table, time.time())
    if args.detached or not covered:
        run_detached(root, home, "--launcher", stem)
    sys.stdout.write("%s%s\n" % (chain + ";" if chain else "", render_owner(who[1:])))
    return 0


def render_counts(figures, mode):
    out = ["tether: found %(found)d = ended %(ended)d + kept %(kept)d + unsure %(unsure)d" % figures
           + " (mode %s)" % mode]
    for one in figures["unsure_names"]:
        out.append("  " + "\t".join(re.sub(r"\s", " ", "" if one[k] is None else str(one[k]))
                                    for k in ("winpid", "start", "image", "owner", "why")))
    return out


def cmd_sweep(args):
    conf = read_owner_conf(args.root)
    common, log = resolve_home(args.root)
    if args.session and not owner.SESSION_SHAPE.fullmatch(args.session):
        raise TetherRefused("--session is not of the shape %s" % owner.SESSION_SHAPE.pattern)
    if conf["mode"] == "off":
        print("tether: PROCMON_OWNER_MODE is off, so nothing was read or ended")
        return 0
    home, read = os.path.join(common, "procmon"), build_readers(args.root, common)
    authority = {"own": None, "session": args.session}
    seen, report, targets = {}, {"outcomes": {}, "blind": [], "unpinned": 0}, {}
    for turn in range(1 if args.dry_run else 2):
        if turn:
            time.sleep(conf["grace"])
        now = (read.clock(),) * 2
        table = {r["winpid"]: r for r in read.table()}
        verdicts, registry, _edges = read.judge(list(table.values()), conf)
        if registry["blind"]:
            break
        targets, seen = derive_targets(verdicts, table, registry, authority, seen, now, conf["grace"])
    if targets and conf["mode"] == "reap":
        report = run_judged_end(read, conf, targets)
        write_outcomes(home, log, targets, table, report)
    blind = registry["blind"] + report["blind"]
    for line in blind:
        print("tether: BLIND, so there are no figures: %s" % line)
    if not blind:
        figures = derive_counts(verdicts, table, registry, authority, seen, now, conf["grace"],
                                report["outcomes"], "dry run" if args.dry_run else "report mode")
        print("\n".join(render_counts(figures, conf["mode"])))
    if args.dry_run:
        print("tether: a dry run waited for no grace and ended nothing; %d unsure process(es) with no "
              "owner were read and not counted" % sum(1 for who, _at in seen.values() if who is None))
    if report["unpinned"]:
        print("tether: %d target(s) unpinned: this kernel has no pidfd" % report["unpinned"])
    bad = {"survivor", "denied", "unverified"} & set(report["outcomes"].values())
    return 1 if blind or bad else 0


def cmd_watch(args):
    common, log = resolve_home(args.root)
    home = os.path.join(common, "procmon")
    name = args.session or args.launcher
    shape = owner.SESSION_SHAPE.pattern if args.session else owner.KIND_SHAPE.pattern + "-[0-9]+-[0-9]+"
    if not re.fullmatch(shape, name or ""):
        raise TetherRefused("watch takes --session <id> or --launcher <kind>-<pid>-<start>")
    path = os.path.join(home, "sessions" if args.session else "launchers", name + ".json")
    try:
        who = derive_owner(read_record(path) or {})
    except KeyError:
        raise TetherRefused("%s is not registered" % name)
    _table, mine = read_live_row(str(os.getpid()))
    watch = {"owner": who, "record": path, "home": home, "log": log, "conf": None, "seen": {},
             "gone": {}, "unread": None, "ended_total": 0, "used": 0, "me": (os.getpid(), mine["start"]),
             "authority": {"own": who[2:] if args.session else None, "session": None}}
    return run_watch(watch, build_readers(args.root, common))


def render_status(registry, beats, table, now, tick):
    """`(lines, exit)`: one line per registered owner, its heartbeat's state and figures. A heartbeat
    speaks for the owner PROCESS it names, so a session that shares one is read through it."""
    out, code, live = [], 0, {}
    for beat in beats:
        try:
            pair = tuple(int(n) for n in beat["owner"].rsplit(":", 2)[1:])
            if pair not in live or live[pair]["at"] < beat["at"]:
                live[pair] = beat
        except (KeyError, ValueError, TypeError, AttributeError):
            out.append("tether: a heartbeat that does not parse was read")
    covers = any(not check_gone(table, derive_owner(r)) and check_fresh(
        live.get(derive_owner(r)[2:], {}), table, now) for r in registry["sessions"])
    for record in registry["sessions"] + registry["launchers"]:
        who = derive_owner(record)
        beat, age, gone = live.get(who[2:]), None, check_gone(table, who)
        if beat is None:
            state = "missing"
            if isinstance(record["registered"], (int, float)) and now - record["registered"] <= 3 * tick:
                state = "young"
            elif who[0] == "launcher" and not record["detached"] and covers:
                state = "covered by a session's watcher"
        else:
            age = now - beat["at"]
            state = "stale" if not check_fresh(beat, table, now) else "blind" if beat.get("blind") else "fresh"
        line = "tether: %s · owner %s · heartbeat %s" % (render_owner(who), "gone" if gone else "alive", state)
        if beat is not None:
            line += " · %d s old · mode %s" % (age, beat.get("mode"))
            if beat.get("found") is None:
                line += " · no figures"
            else:
                line += " · found %s = ended %s + kept %s + unsure %s · ended in all %s" % tuple(
                    beat.get(k) for k in ("found", "ended", "kept", "unsure", "ended_total"))
            for why in beat.get("blind") or ():
                line += "\n  blind: %s" % why
            for one in beat.get("unsure_names") or ():
                line += "\n  " + "\t".join(re.sub(r"\s", " ", str(one.get(k)))
                                           for k in ("winpid", "start", "image", "owner", "why"))
        out.append(line)
        if not gone and state in ("missing", "stale", "blind"):
            code = 1
    for why in registry["blind"]:
        out.append("tether: BLIND: %s" % why)
        code = 1
    if not registry["sessions"] + registry["launchers"]:
        out.append("tether: no owner is registered, so nothing is watched")
    return out, code


def cmd_status(args):
    try:
        conf, refusal = read_owner_conf(args.root), ""
    except TetherRefused as exc:
        conf, refusal = FALLBACK, "tether: REFUSED: %s" % exc
    if args.check_conf:
        print(refusal or "tether: mode %(mode)s · bound %(bound)d s · tick %(tick)d s · grace %(grace)d s"
              % conf + " · %d name(s) kept" % len(conf["keep"]))
        return 1 if refusal else 0
    common, _log = resolve_home(args.root)
    folder = os.path.join(common, "procmon", "watch")
    names = sorted(os.listdir(folder)) if os.path.isdir(folder) else []
    beats = [read_record(os.path.join(folder, n)) or {} for n in names if n.endswith(".json")]
    table = {r["winpid"]: r for r in owner.read_process_table()}
    lines, code = render_status(owner.read_registry(common), beats, table, time.time(), conf["tick"])
    print("\n".join(([refusal] if refusal else []) + lines))
    return code


# ------------------------------------------------------------------ a bar's own leftover

MSYS_ROWS = r"""
trap '' HUP
for d in /proc/[0-9]*; do
  p= g= w=
  read -r p <"$d/ppid"; read -r g <"$d/pgid"; read -r w <"$d/winpid"
  printf '%s %s %s %s\n' "${d#/proc/}" "$p" "$g" "$w"
done 2>/dev/null
echo end
"""


def read_msys_rows():
    """`(rows, listed)`, by builtins that open no environment: winpid -> `{"msys_pid", "msys_ppid", "group"}`
    for each Git Bash process whose row is whole, and the msys pid of every one listed, a partial row's too.
    Raises when the listing did not reach its end."""
    bash, refusal = owner.resolve_shell()
    if not bash:
        raise owner.OwnerRefused(refusal)
    lines = [line.split() for line in owner.run_shell([bash, "-c", MSYS_ROWS], owner.SHELL_BOUND_S).splitlines()]
    if not lines or lines[-1] != ["end"]:
        raise owner.OwnerRefused("the shell's process rows have no end line")
    return ({int(w): {"msys_pid": int(p), "msys_ppid": int(pp), "group": int(g)}
             for p, pp, g, w in (line for line in lines if len(line) == 4)},
            {int(line[0]) for line in lines[:-1]})


def read_script(row, common):
    """`(common dir, path in its worktree)` of the script the process `row` runs, or None. The first word
    after the image that is no option must name a file; `-c`, `-m` or `-e` ahead of it means no script. A
    file that is gone still counts in a scratch copy under `common`, `<common>/<name>.<digits>/`: a pass-leg
    run at a commit runs its legs from one and then removes it."""
    words = re.findall(r'(?:[^\s"]|"[^"]*")+', owner.read_command(row["winpid"], row["start"]))
    word = next((w for w in words[1:] if not w.startswith("-") or re.match("-[^-]*[cme]", w)), "-")
    word = word.replace('"', "")
    if word.startswith("-"):
        return None
    path = re.sub("^/([A-Za-z])/", r"\1:/", word)
    if not os.path.isabs(path):
        cwd = owner.read_windows_identity(row["winpid"], row["start"])[2]
        if not cwd:
            return None
        path = os.path.join(cwd, path)
    if not os.path.isfile(path):
        path = os.path.realpath(path)
        copy = re.match(r"[^\\/]+\.[0-9]+[\\/](.+)", path[len(common) + 1:])
        return (common, copy[1].replace("\\", "/")) \
            if copy and os.path.normcase(path).startswith(common + os.sep) else None
    top = path = os.path.abspath(path)
    while not os.path.lexists(os.path.join(top, ".git")):
        if top == os.path.dirname(top):
            return None
        top = os.path.dirname(top)
    return owner.derive_repo_common(path), os.path.relpath(path, top).replace("\\", "/")  # gov:one-root — a walk up from the script


def read_start_records(common):
    """Every start record under `common`, of the main worktree and each linked one: its group, start, limit,
    session, cause and `window`. A line that is not five fields with three numbers is no record."""
    out = []
    for path in glob.glob(os.path.join(glob.escape(common), "gate-run", "*", "*.start")) \
            + glob.glob(os.path.join(glob.escape(common), "worktrees", "*", "gate-run", "*", "*.start")):
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                field = fh.read().rstrip("\r\n").split("\t")
            if len(field) != 5 or not all(re.fullmatch("[0-9]{1,12}", f) for f in field[:3]):
                continue
            group, start, limit = map(int, field[:3])
            out.append({"group": group, "start": start, "limit": limit, "session": field[3],
                        "cause": field[4], "window": derive_leg_window(path, start, limit)})
        except OSError:
            continue  # pruned under the read, and what is not proved is left alone
    return out


def derive_leg_window(path, start, limit):
    """`(from, to)` in epoch seconds: when a process of the leg whose start record is `path` can have begun.
    With no `.leg` row the bar was killed or still runs, and its last write is the last sign that it held
    the group id."""
    try:
        with open(path[:-len("start")] + "leg", encoding="utf-8", errors="replace") as fh:
            return start, int(fh.read().split("\t")[5]) / 1e9
    except (OSError, ValueError, IndexError):
        last = max(entry.stat().st_mtime for entry in os.scandir(os.path.dirname(path)))
        return start, min(last, start + limit)


def check_own_record(record, session, cause):
    """Did the run that asks write this record?"""
    return record["session"] == session != "-" or record["cause"] == cause and cause.startswith("run:")


def derive_residue_fault(group, born, records, session, cause, now):
    """The condition a candidate does not meet, or "". `born` is its start in epoch seconds. EVERY record
    that fits must be this run's, which asks nothing of the order of two runs."""
    fit = [r for r in records if r["group"] == group and r["window"][0] <= born <= r["window"][1]]
    if not fit:
        return "no start record holds its group and its start"
    if not all(check_own_record(r, session, cause) for r in fit):
        return "a start record of another run fits it"
    if not all(r["limit"] for r in fit):
        return "its leg has no limit"
    return "" if all(now > r["start"] + r["limit"] for r in fit) else "its limit has not passed"


def run_residue_end(winpid, start):
    """End one process through a handle that pins it: the outcome's word, and whether an end was sent."""
    pin = WindowsPin(winpid)
    try:
        if pin.failure:
            return pin.failure, False
        if start is None or pin.read_start() != start:
            return "reused", False
        if not pin.run_terminate():
            return ("already gone" if pin.check_exited() else "denied"), False
        return ("ended" if pin.check_exited(reap.SETTLE_S) else "survivor"), True
    finally:
        pin.remove()


def cmd_residue(args):
    if os.name != "nt":
        print("tether: residue: nothing to do on this host, only on Windows")
        return 0
    try:
        conf, common = read_owner_conf(args.root), owner.derive_repo_common(args.root)
    except OwnerUndeclared:
        print("tether: residue: the conf declares no PROCMON_OWNER_ key, so nothing was read or ended")
        return 0
    if not common:
        raise TetherRefused("%s is in no git repository" % args.root)
    if conf["mode"] == "off":
        print("tether: residue: PROCMON_OWNER_MODE is off, so nothing was read or ended")
        return 0
    session = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    session = session if re.fullmatch("[A-Za-z0-9._-]+", session) else "-"
    if session == "-" and not args.cause.startswith("run:"):
        print("tether: residue: no session and no run cause, so no process can be proved this run's")
        return 0
    (msys, listed), rows = read_msys_rows(), owner.read_process_table()
    edges = owner.build_owner_edges(rows, msys)
    chain, found = {os.getpid(), *owner.scan_kin(os.getpid(), edges)}, []
    # A LISTED msys parent is a live one, whatever its start: a parent that called `exec` is younger than its
    # child, so the edges drop it. Parent 1 is msys's own word for none.
    live = listed - {1}
    for row in rows:
        if row["winpid"] in msys and row["winpid"] not in chain and not edges[row["winpid"]] \
                and msys[row["winpid"]]["msys_ppid"] not in live \
                and re.fullmatch(r"(bash|sh|python3?|node)(\.exe)?", row["image"].lower()):
            script = read_script(row, common)
            if script and script[0] == common:
                found.append((row, script[1]))
    records, ended = read_start_records(common) if found else [], 0
    for row, script in found:
        winpid, group = row["winpid"], msys[row["winpid"]]["group"]
        born = row["start"] / 1e7 - 11644473600  # a FILETIME counts from 1601
        why = derive_residue_fault(group, born, records, session, args.cause, time.time())
        # `timeout` leads the leg's group, starts after the recorded start and grants a grace: while it is listed,
        # a passed limit does not show that the leg has ended.
        if not why and group in listed:
            why = "its leg still runs"
        if not why and row["image"].lower() in {name.lower() for name in conf["keep"]}:
            why = "PROCMON_KEEP names its image"
        if not why and conf["mode"] == "report":
            why = "report mode, else it would be ended"
        if not why:
            why, sent = run_residue_end(winpid, row["start"])
            if sent:
                reap.add_health_event(reap.derive_health_log(common), "tether", "tree-killed",
                                      "residue winpid %d group %d %s" % (winpid, group, why))
        ended += why == "ended"
        print("tether: residue ended %d %s group %d" % (winpid, script, group) if why == "ended"
              else "tether: residue left %d %s: %s" % (winpid, script, why))
    print("tether: residue: %d candidate(s), %d ended, %d left" % (len(found), ended, len(found) - ended))
    return 0


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    parser = argparse.ArgumentParser(prog="tether.py", description="end what an ended owner left behind")
    verbs = parser.add_subparsers(dest="verb", required=True)
    parts = {name: verbs.add_parser(name) for name in ("register", "sweep", "watch", "status", "residue")}
    for part in parts.values():
        part.add_argument("--root", default=os.environ.get("PROCMON_ROOT") or os.getcwd())
    for name in ("register", "sweep", "watch"):
        parts[name].add_argument("--session")
    parts["register"].add_argument("--pid")
    parts["register"].add_argument("--watch", action="store_true")
    parts["register"].add_argument("--detached", action="store_true")
    for name in ("register", "watch"):
        parts[name].add_argument("--launcher")
    parts["sweep"].add_argument("--dry-run", action="store_true")
    parts["status"].add_argument("--check-conf", action="store_true")
    parts["residue"].add_argument("--cause", default="")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 1 if exc.code else 0
    args.root = os.path.abspath(args.root)
    try:
        return {"register": cmd_register, "sweep": cmd_sweep, "watch": cmd_watch,
                "status": cmd_status, "residue": cmd_residue}[args.verb](args)
    except (TetherRefused, owner.OwnerRefused, OSError) as exc:
        sys.stderr.write("tether: REFUSED: %s\n" % exc)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
