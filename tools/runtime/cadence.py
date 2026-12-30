#!/usr/bin/env python3
"""cadence.py — a cadence period's key, and one run of it under its witness (TOOL-dWellOiledMachine-13 S5, S6).

`derive_period(kind, at)` keys a period: `weekly` the ISO week of the UTC instant `at`, `2026-W44`, and
`daily` its ISO date, `2026-10-26`. `every-session` keys the session that runs it and does not read `at`: `s-`
and the first 12 hex digits of the SHA-256 of `GOV_SESSION_ID`, refused where that is unset or empty
(TOOL-dWellOiledMachine-1000). The key is the `<period>` segment of the run lease
`refs/gov/leases/run/<cadence>/<period>`, and that lease's record reading `landed` is the period's witness.

`run_cadence_period(cadence, period, argv)` runs `argv` at most once per period across every node sharing
the remote, through the unattended kit's lease verbs, in this order:

1. read the lease through `unattended.sh --claims`: `landed` prints `witnessed by <fleet-tag>`, runs nothing;
2. take it with `--lease acquire run <cadence> <period>`: a refusal or a lost compare-and-swap prints
   `held by <holder>` and runs nothing, but a refusal whose record reads `landed` is a witness that appeared
   between the read and the take, and prints `witnessed`;
3. read again: when the record the take parented on reads `landed`, release `--as landed`, keeping the
   witness, and run nothing;
4. run `argv`;
5. on exit 0 release `--as landed`, the period's witness; on any other exit release with no `--as`, a
   hand-over, so the next wake runs the period again.

    python cadence.py period weekly|daily|every-session [--at <UTC instant>]
                                                                     the key on one line; exit 2 refused
    python cadence.py run <cadence> --period <key> -- <argv>...      one `cadence —` line; exit 0 witnessed,
                                                                     held or ran clean, argv's own exit where it
                                                                     failed, 2 where the lease could not be read
                                                                     or written

Run inside the clone whose remote holds the leases, with RUN_CLAIMS on and a session id set, as every
`--lease` holder act needs.

THE CADENCE ITEMS (TOOL-dWellOiledMachine-59). A program registers as an `[[adapter]]` row of `points.toml`
at `point.cadence-items`: its `name` is its cadence segment, `host-key` the catalogue key naming the host it
runs on, `period` one of PERIOD_KINDS or `period-key` the catalogue key whose value names one, `run` its argv
and `events` the events it names: `landed`, which wakes the row, or the tag of a record kind, `record.<kind>`, which wakes
nothing yet and says what the program writes or waits for. `check_cadence_row(row, catalogue)` answers why S2 refuses a row: a
`host-key` or a `period-key` the policy catalogue holds no row for, both of `period` and `period-key` or
neither, a `period` outside PERIOD_KINDS, a `run` that is no non-empty argv list, an event of neither shape, or a
`name` the unattended driver's `check_cadence_segment` refuses, asked through bash. `run_cadence_tick(now)` runs each row in file
order: its `run` argv, the tokens filled as a command adapter's are, where a row whose `kit` is not installed
prints `not installed` and takes nothing (DEPL-dShippedRelease-15), the host key's value through the policy kit's
`policy.py get`, `hosts.ready` of it, the wake below, the period's kind from the row or its `period-key`'s value, the period key,
the lease read, which fetches the lease cache, then the period's budget through the loop kit's
`budget.py state --key run/<cadence>/<period>`; while it is `open`, `run_cadence_period`. An `exhausted` period takes the ending `budget.py ending --key` derives from
`flow.on-exhausted`: `close-incomplete` takes the lease and releases it `--as aborted`, a terminal record no
later wake runs past; `park-for-owner` writes nothing and prints the park at every wake until the next
period's key, or the owner's terminal release, ends it.

THE LANDED WAKE (DEPL-dShippedRelease-3 S13). A ready row whose `events` names `landed` first asks the remote, in one bounded
`ls-remote`, for the default branch's tip and its landing records, and takes the newest landing on that branch: the first
commit of the tip's first-parent line that has a record, LANDED_WALK commits back at the most, since a build lands its records on top
of the landing they are of. The tip is fetched only where this clone lacks it and it has no record itself. The row runs under the
period `<landed sha12>`, by the same lease read, budget and `run_cadence_period` as its own period, so one landing wakes it once
across every node, its own period witnessed or not, whatever landed on it since. A line with no landing record wakes nothing and prints
nothing; a read that did not answer prints `cadence — <name> · landed · <why>` and wakes nothing. The row's own period follows either way.

    python cadence.py --check                          every row through check_cadence_row: `cadence — <n>
                                                       item(s) registered` exit 0; one `· refused ·` line per
                                                       refused row, exit 1; an empty point `· unarmed`, exit 2
    python cadence.py tick [--now <UTC>] [--dry-run]   one `cadence —` line per row, and one more of a
                                                       row a landing wakes; `--dry-run` prints each
                                                       row's decision and takes no lease; exit 0, 2 unreadable
    python cadence.py --fixture --plant <case>         a bare remote and a clone under the host temp dir, the
                                                       `fx-loop` row planted through GOV_CADENCE_POINTS; prints
                                                       `held` or `MISSED`
    python cadence.py --fixture                        every plant, FIXTURE_JOBS at a time, each in a process of its
                                                       own; exit 1 where one missed

WHAT IT DOES NOT CHECK: the node's clock against the remote's, so two nodes skewed across a period boundary
may key one wake to two periods, each still run once (TOOL-dWellOiledMachine-15 narrows it); how long `argv`
runs, which its caller bounds; a templated catalogue row, so a `host-key` or a `period-key` names an exact
key; whether every value a `period-key` admits is a period kind, since the tick refuses the value it reads; that an
event `record.<kind>` names a kind the memory-tree kit registers; a landing under another that landed before any tick ran,
since the newest alone is asked about, or one more than LANDED_WALK commits under the tip; and a program that failed for
contention its exit code does not name, which spends one draw.
"""
from __future__ import annotations

import contextlib
import datetime
import hashlib
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bindings import FX_REMOTE, remove_tree  # noqa: E402  the fixtures' remote, and the tree removal
import facts  # noqa: E402  the remote ladder, under the remote_ladder_py parity row
import hosts  # noqa: E402
import launch  # noqa: E402
import points  # noqa: E402

PERIOD_KINDS = ("weekly", "daily", "every-session")
#: The events that wake a row, and the shape of the one other event a row may name, a record kind's tag.
CADENCE_EVENTS = ("landed",)
RECORD_EVENT_RE = re.compile(r"record(?:\.[a-z][a-z0-9-]*)+")
#: The landing records' namespace, one ref per landed sha (DEPL-dShippedRelease-1 S1).
LANDING_REFS = "refs/gov/landing/"
READ_BOUND = 60  # seconds the one read of the remote's tip and landing records may take, and the one fetch of that tip
LANDED_WALK = 200  # commits of the default branch's first-parent line the newest landing is looked for on, from the tip
VERB_BOUND = 300  # seconds one unattended verb may take, a remote read and push included
LEASE_CACHE_RE = re.compile(r'^LEASE_CACHE="([^"]+)"', re.M)
POINT = "point.cadence-items"
#: The registry the tick reads in place of the kit's own points.toml: the fixture's plant, which this kit's
#: real registry never carries, since this unit registers no item.
POINTS_ENV = "GOV_CADENCE_POINTS"
PARK = "park-for-owner"


def derive_period(kind, at) -> str:
    """The period key of the instant `at`, read in UTC: ISO week for `weekly`, ISO date for `daily`. For
    `every-session`, which does not read `at`, a hash of GOV_SESSION_ID, so any id is one legal ref segment.
    ValueError on another kind, and where `every-session` finds no session id."""
    if kind == "every-session":
        sid = os.environ.get("GOV_SESSION_ID", "")
        if not sid:
            raise ValueError("every-session is keyed by GOV_SESSION_ID, which is unset or empty")
        return "s-" + hashlib.sha256(sid.encode("utf-8")).hexdigest()[:12]
    day = at.astimezone(datetime.timezone.utc).date() if at.tzinfo else at.date()
    if kind == "weekly":
        year, week, _ = day.isocalendar()
        return f"{year}-W{week:02d}"
    if kind == "daily":
        return day.isoformat()
    raise ValueError(f"the period kind is {' or '.join(PERIOD_KINDS)}, not {kind!r}")


def resolve_unattended_sh() -> pathlib.Path:
    return launch.resolve_kit_dir("unattended", "unattended.sh", HERE) / "unattended.sh"


def read_lease_cache() -> str:
    """Where `--lease` keeps the remote's lease tips in a clone: the unattended kit's own LEASE_CACHE line, read
    from the driver rather than spelled twice. ValueError where the driver declares none."""
    m = LEASE_CACHE_RE.search(resolve_unattended_sh().read_text(encoding="utf-8"))
    if not m:
        raise ValueError("unattended.sh declares no LEASE_CACHE, so the record a take parented on cannot be read")
    return m[1]


def run_unattended_verb(*args) -> tuple[int, str]:
    """(exit, stdout, CR dropped) of one unattended.sh verb run in this clone; its NOTEs on stderr are dropped."""
    sh = resolve_unattended_sh()
    p = subprocess.run([hosts.resolve_bash(sh), str(sh), *args], stdin=subprocess.DEVNULL, capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=VERB_BOUND)
    return p.returncode, p.stdout.replace("\r", "")


def read_cadence_witness(cadence, period) -> tuple[str | None, str]:
    """(status, fleet tag) of the period's run lease on the remote, (None, "") where it holds none.
    ValueError naming why where the claims could not be read."""
    tail = f"run/{cadence}/{period}"
    rc, out = run_unattended_verb("--claims")
    lines = [ln for ln in out.split("\n") if ln.strip()]
    if rc != 0 or not lines:
        raise ValueError(f"--claims exited {rc}: {lines[-1] if lines else 'nothing printed'}")
    if lines == ["claims: off"]:
        raise ValueError("RUN_CLAIMS is off, so no lease and no witness is read")
    for ln in lines:
        f = ln.split("\t")
        if len(f) >= 3 and f[0] == tail:
            return f[2], f[1]
    return None, ""


def read_parent_status(tail) -> tuple[str | None, str]:
    """(status, fleet tag) of the record the clone's cached lease tip `tail` was written over, or (None, "")."""
    p = subprocess.run(["git", "log", "-1", "--format=%B", f"{read_lease_cache()}/{tail}^", "--"],
                       stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       timeout=60)
    if p.returncode != 0:  # a create has no parent
        return None, ""
    kv = dict(ln.split(": ", 1) for ln in p.stdout.replace("\r", "").split("\n") if ": " in ln)
    return kv.get("status"), kv.get("fleet-tag", "-")


def run_lease(act, cadence, period, *extra) -> str:
    rc, out = run_unattended_verb("--lease", act, "run", cadence, period, *extra)
    lines = [ln for ln in out.split("\n") if ln.startswith("lease")]
    return lines[-1] if lines else f"lease not written — --lease {act} exited {rc} printing no lease line"


def run_cadence_period(cadence, period, argv) -> int:
    """S6's five steps; one `cadence — <cadence> <period> · ...` line. See the module docstring."""
    tail, say = f"run/{cadence}/{period}", f"cadence — {cadence} {period}"
    try:
        status, tag = read_cadence_witness(cadence, period)
    except (ValueError, LookupError, OSError, subprocess.TimeoutExpired) as exc:
        print(f"{say} · not read · {exc}")
        return 2
    if status == "landed":
        print(f"{say} · witnessed by {tag}")
        return 0
    try:
        took = run_lease("acquire", cadence, period)
    except (LookupError, OSError, subprocess.TimeoutExpired) as exc:
        print(f"{say} · not taken · {exc}")
        return 2
    if not (took.startswith(f"lease — {tail} · ") and " · epoch " in took):
        # Not taken. A refusal naming the record's holder is read off its own line; a lost compare-and-swap
        # names none (an `epoch-fence` refusal, or a create's push refused), so the record is read again,
        # and what it holds now is the winner's. A record reading `landed` either way is a witness that
        # appeared between the first read and the take.
        held = took.split(f"{tail} · ", 1)[-1]
        if took.startswith("lease refused — ") and held.startswith("node "):
            tag = held[len("node "):].split(" · ", 1)[0]
            status = "landed" if " · status landed · " in f" · {held} · " else "held"
        else:
            try:
                status, tag = read_cadence_witness(cadence, period)
            except (ValueError, LookupError, OSError, subprocess.TimeoutExpired):
                status = None
            if status is None:
                print(f"{say} · not taken · {took}")
                return 2
        print(f"{say} · {'witnessed' if status == 'landed' else 'held'} by {tag}")
        return 0
    try:
        parent, ptag = read_parent_status(tail)
    except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
        # The lease is held and nothing ran: hand it over, so the next wake reads the period afresh.
        done = run_lease("release", cadence, period)
        print(f"{say} · not read · the record the take parented on: {exc} · {done}")
        return 2
    if parent == "landed":
        done = run_lease("release", cadence, period, "--as", "landed")
        print(f"{say} · witnessed by {ptag}" + ("" if done.startswith("lease — ") else f" · {done}"))
        return 0 if done.startswith("lease — ") else 2
    try:
        rc = subprocess.run(argv).returncode
    except OSError as exc:
        print(f"{say} · {argv[0]} did not start: {exc}", file=sys.stderr)
        rc = 127
    done = run_lease("release", cadence, period, *(("--as", "landed") if rc == 0 else ()))
    if not done.startswith("lease — "):
        print(f"{say} · ran · exit {rc} · {done}")
        return 2
    print(f"{say} · ran · exit {rc} · {'landed' if rc == 0 else 'released'}")
    return rc


# ------------------------------------------------------------------ the cadence items (TOOL-dWellOiledMachine-59)
def read_cadence_rows() -> list:
    """The `[[adapter]]` rows at point.cadence-items, in file order; OSError or ValueError where unreadable."""
    return [a for a in points.read_points(os.environ.get(POINTS_ENV) or None)[1] if a.get("point") == POINT]


def read_catalogue_keys() -> set:
    """The key names the policy catalogue holds a row for; LookupError where the policy kit does not resolve."""
    cat = launch.resolve_kit_dir("policy", "catalogue.toml", HERE) / "catalogue.toml"
    # ponytail: exact names only; a templated row (`roles.harness.<role>`) names no host key today.
    return {k.get("name") for k in tomllib.loads(cat.read_text(encoding="utf-8")).get("key") or []
            if isinstance(k, dict)}


def check_cadence_row(row, catalogue) -> list[str]:
    """Why S2 refuses a cadence row, one reason each, or [] where it registers. The name is asked of the
    unattended driver's `check_cadence_segment` through bash, the lease grammar spelled once."""
    why, name = [], row.get("name")
    if not isinstance(name, str):
        why.append("no name: a row's name is its cadence segment")
    else:
        try:
            sh = resolve_unattended_sh()
            p = subprocess.run([hosts.resolve_bash(sh), "-c", '. "$1" && check_cadence_segment "$2"', "_", str(sh),
                                name], stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=VERB_BOUND)
            if p.returncode != 0:
                said = p.stdout.strip() or f"refused by the lease grammar, exit {p.returncode}"
                why.append(f"name {name!r} is {said}")
        except (LookupError, OSError, subprocess.TimeoutExpired) as exc:
            why.append(f"name {name!r} could not be asked of the lease grammar: {exc}")
    key = row.get("host-key")
    if not (isinstance(key, str) and key in catalogue):
        why.append(f"host-key {key!r} names no row of the policy catalogue")
    pkey = row.get("period-key")
    if ("period" in row) == ("period-key" in row):
        why.append(f"{'both' if 'period' in row else 'neither'} of period and period-key: a row carries exactly one")
    elif "period-key" in row:
        if not (isinstance(pkey, str) and pkey in catalogue):
            why.append(f"period-key {pkey!r} names no row of the policy catalogue")
    elif row["period"] not in PERIOD_KINDS:
        why.append(f"period {row.get('period')!r} is not {' or '.join(PERIOD_KINDS)}")
    run = row.get("run")
    if not (isinstance(run, list) and run and all(isinstance(a, str) and a for a in run)):
        why.append(f"run {run!r} is not a non-empty argv list")
    events = row.get("events", [])
    if not isinstance(events, list):
        why.append(f"events {events!r} is not a list")
    else:
        why += [f"event {e!r} is neither {' nor '.join(CADENCE_EVENTS)} nor a record kind's tag, record.<kind>" for e in events
                if e not in CADENCE_EVENTS and not (isinstance(e, str) and RECORD_EVENT_RE.fullmatch(e))]
    return why


def cmd_check() -> int:
    try:
        rows = read_cadence_rows()
        catalogue = read_catalogue_keys()
    except (OSError, ValueError, LookupError) as exc:
        print(f"cadence — not read · {exc}")
        return 2
    if not rows:  # an empty point is no coverage
        print("cadence — 0 item(s) registered · unarmed")
        return 2
    refused = 0
    for row in rows:
        why = check_cadence_row(row, catalogue)
        if why:
            refused += 1
            print(f"cadence — {row.get('name')} · refused · {'; '.join(why)}")
    if refused:
        return 1
    print(f"cadence — {len(rows)} item(s) registered")
    return 0


def run_kit_verb(home, anchor, *args) -> tuple[int, str]:
    """(exit, last non-empty stdout line) of `<sys.executable> <kit>/<anchor> <args>` run in this clone, the kit
    found through `resolve_kit_dir`, since a kit imports no sibling kit; LookupError where it does not resolve."""
    script = launch.resolve_kit_dir(home, anchor, HERE) / anchor
    p = subprocess.run([sys.executable, str(script), *args], stdin=subprocess.DEVNULL, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=VERB_BOUND)
    lines = [ln for ln in p.stdout.replace("\r", "").split("\n") if ln.strip()]
    return p.returncode, lines[-1] if lines else ""


def read_key_value(key) -> str:
    """The policy key's value through `policy.py get`, or "" where it is refused or not read. Never the catalogue
    default, which `conformance.read_key_value` falls back to: a row does not run on a value nobody read."""
    try:
        rc, value = run_kit_verb("policy", "policy.py", "get", key)
    except (LookupError, OSError, subprocess.TimeoutExpired):
        return ""
    return value if rc == 0 else ""


def read_newest_landing() -> str | None:
    """The newest landing the default branch holds, as the remote advertises that branch now: the first commit of its first-parent
    line, LANDED_WALK at the most, that a landing record is kept for, else None. ValueError naming why where the remote does not say,
    or git does not walk what it said: that is no answer, and never a wake."""
    remote, branch, _observed, refusal = facts.resolve_remote(".")
    if refusal or not remote:
        raise ValueError(refusal or "this clone has no remote")
    env = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "GIT_TERMINAL_PROMPT": "0"}
    head = f"refs/heads/{branch}" if branch else "HEAD"

    def run_read(*argv):
        try:
            p = subprocess.run(["git", *argv], stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=READ_BOUND, env=env)
        except subprocess.TimeoutExpired:
            raise ValueError(f"the remote did not answer git {argv[0]} within {READ_BOUND} s") from None
        return p.returncode, p.stdout.replace("\r", "")
    rc, out = run_read("ls-remote", "--", remote, head, LANDING_REFS + "*")
    held = {ref: sha for sha, _tab, ref in (ln.partition("\t") for ln in out.splitlines())}
    tip = held.pop(head, None)
    if rc != 0 or not tip:
        raise ValueError(f"the default branch's tip is unread, git ls-remote exited {rc}")
    landed = {ref.removeprefix(LANDING_REFS) for ref in held}
    if not landed or tip in landed:
        return tip if landed else None
    if run_read("cat-file", "-e", tip + "^{commit}")[0] != 0:
        rc = run_read("fetch", "-q", "--no-tags", "--no-write-fetch-head", "--no-auto-maintenance", remote, head)[0]
        if rc != 0:
            raise ValueError(f"the default branch's tip {tip[:8]} is not here, git fetch exited {rc}")
    rc, out = run_read("rev-list", "--first-parent", f"--max-count={LANDED_WALK}", tip, "--")
    if rc != 0:
        raise ValueError(f"the default branch's line under {tip[:8]} is unread, git rev-list exited {rc}")
    return next((sha for sha in out.split() if sha in landed), None)


def run_cadence_row(row, catalogue, now, dry_run) -> None:
    """One row's decision at one tick, printed as one `cadence —` line (S3, S5), or the line
    `run_cadence_period` prints where the period runs; a landing that wakes the row is a line of its own before it."""
    name, dry = row.get("name"), " (dry-run)" if dry_run else ""
    why = check_cadence_row(row, catalogue)
    if why:
        print(f"cadence — {name} · refused · {'; '.join(why)}{dry}")
        return
    import supervise   # here, not at the top: this is its one use, and its imports are most of a tick with no row due
    try:
        argv = supervise.render_adapter_argv(row["run"], row, HERE, ".")
    except (KeyError, LookupError) as exc:
        print(f"cadence — {name} · not installed · {exc}{dry}")
        return
    key = row["host-key"]
    host = read_key_value(key)
    if not host:
        print(f"cadence — {name} · {key} refused{dry}")
        return
    with contextlib.redirect_stdout(io.StringIO()):
        ready = hosts.check_host_ready(host)
    if ready != 0:
        print(f"cadence — {name} · host {host} not ready{dry}")
        return
    if "landed" in row.get("events", ()):
        try:
            landed = read_newest_landing()
        except (ValueError, OSError) as exc:
            print(f"cadence — {name} · landed · {exc}{dry}")
        else:
            if landed:
                run_row_period(name, landed[:12], argv, dry_run)
    kind = row["period"] if "period" in row else read_key_value(row["period-key"])
    if not kind:
        print(f"cadence — {name} · {row['period-key']} refused{dry}")
        return
    if kind not in PERIOD_KINDS:
        print(f"cadence — {name} · period {kind} refused{dry}")
        return
    try:
        period = derive_period(kind, now)
    except ValueError as exc:  # no session id: this row alone stops, never the tick
        print(f"cadence — {name} · period {kind} refused · {exc}{dry}")
        return
    run_row_period(name, period, argv, dry_run)


def run_row_period(name, period, argv, dry_run) -> None:
    """The row `name` under the one key `period`, its own period's or a landing's: the lease read, then the budget, then the
    run or the budget's ending, one line printed. A landing that wakes a program which keeps failing is so ended by the same
    budget as a day is."""
    say, dry = f"cadence — {name} {period}", " (dry-run)" if dry_run else ""
    try:  # the lease read: it fetches the cache the budget is read from
        status, tag = read_cadence_witness(name, period)
    except (ValueError, LookupError, OSError, subprocess.TimeoutExpired) as exc:
        print(f"{say} · not read · {exc}{dry}")
        return
    if status == "landed":
        print(f"{say} · witnessed by {tag}{dry}")
        return
    if status == "aborted":
        print(f"{say} · ended aborted{dry}")
        return
    bkey = f"run/{name}/{period}"
    try:
        rc, state = run_kit_verb("loop", "budget.py", "state", "--key", bkey)
    except (LookupError, OSError, subprocess.TimeoutExpired) as exc:
        rc, state = 2, str(exc)
    if rc != 0 or not state.startswith(("open ", "exhausted ")):
        print(f"{say} · budget not read · {state or f'budget.py exited {rc}'}{dry}")
        return
    if state.startswith("open "):
        if dry_run:
            print(f"{say} · would run · budget {state}{dry}")
        else:
            run_cadence_period(name, period, argv)
        return
    spent = state.split(" ", 1)[1]
    try:
        rc, line = run_kit_verb("loop", "budget.py", "ending", "--key", bkey)
    except (LookupError, OSError, subprocess.TimeoutExpired) as exc:
        rc, line = 2, str(exc)
    head = "loop: budget · ending · "
    ending = line[len(head):].split(" · ", 1)[0] if rc == 0 and line.startswith(head) else ""
    if ending in ("", "none"):
        print(f"{say} · budget spent {spent} · ending not read · {line or f'budget.py exited {rc}'}{dry}")
    elif ending == PARK:
        print(f"{say} · parked · budget spent {spent}{dry}")
    elif dry_run:
        print(f"{say} · budget spent {spent} · would end {ending}{dry}")
    else:
        took = run_lease("acquire", name, period)
        if not (took.startswith(f"lease — {bkey} · ") and " · epoch " in took):
            print(f"{say} · budget spent {spent} · ending {ending} · not written · {took}")
            return
        done = run_lease("release", name, period, "--as", "aborted")
        print(f"{say} · budget spent {spent} · ending {ending}" + ("" if done.startswith("lease — ")
                                                                   else f" · not written · {done}"))


def run_cadence_tick(now, dry_run=False) -> int:
    """S3: every row at point.cadence-items once, in file order. 0, or 2 where the registry or the catalogue
    could not be read."""
    try:
        rows = read_cadence_rows()
        catalogue = read_catalogue_keys() if rows else set()
    except (OSError, ValueError, LookupError) as exc:
        print(f"cadence — not read · {exc}")
        return 2
    if not rows:
        print("cadence — 0 item(s) registered · unarmed")
    for row in rows:
        run_cadence_row(row, catalogue, now, dry_run)
    return 0


# --------------------------------------------------------------------------------------------- the fixture
FX_NAME, FX_NOW, FX_NEXT = "fx-loop", "2026-10-26T12:00:00Z", "2026-10-27T12:00:00Z"
FX_POINT = (f'[[point]]\nname = "{POINT}"\npurpose = "a program with its host key, its period, its lease and its '
            'events"\ncontract = "the fixture\'s plant"\n')
FX_PROGRAM = 'import sys\nopen(sys.argv[1], "a").write("x\\n")\nsys.exit(int(sys.argv[2]))\n'
#: The tick with `hosts.ready` stubbed to `$FX_READY`, the fixture's stand-in for a registered node tick.
FX_TICK = ("import os, sys; sys.path.insert(0, sys.argv[1]); import cadence; "
           "cadence.hosts.check_host_ready = lambda name, path=None: int(os.environ['FX_READY']); "
           "sys.stdout.reconfigure(encoding='utf-8', newline='\\n'); "
           "sys.exit(cadence.run_cadence_tick(cadence.datetime.datetime.fromisoformat(sys.argv[2])))")
#: The `period-key` plant's rows in file order, `(name, key, runs over the four ticks)`, and its committed policy.
#: `fx-session` is first, so a raise at the tick with no session id would lose every row after it.
FX_KEYED = (("fx-session", "kits.watch-cadence", 2), ("fx-week", "maintain.cadence", 1),
            ("fx-day", "kits.cadence", 2), ("fx-other", "build.worktree", 0))
FX_KEYED_POLICY = ('[maintain]\ncadence = "weekly"\n\n[kits]\ncadence = "daily"\nwatch-cadence = "every-session"\n')
PLANTS = {"check": "malformed rows, the fx-loop row alone, two period rows, and no row, each through --check",
          "never-converges": "a program exiting 1, six ticks under best-effort-ending",
          "park": "a program exiting 1, six ticks under flow.on-exhausted = park-for-owner",
          "converges": "a program exiting 0 behind a row whose kit is not installed, three ticks",
          "next-period": "an exhausted period, then a tick a day later",
          "host-not-ready": "hosts.ready answering 1",
          "unreachable": "three ticks with the remote at a missing path, then one with it restored",
          "dry-run": "resume-tick.sh --dry-run over the plant",
          "period-key": "four rows on a period-key, four ticks over two dates and two sessions, the last with none",
          "landed-wake": "a row on `landed`, three ticks before a landing record, two after it, two after a landing with a commit of "
                         "records on top, one with the remote gone"}
#: How many plants a bare `--fixture` runs at once, and the seconds one may take, a tick of it bounded by its own 900.
FIXTURE_JOBS, PLANT_BOUND = 10, 1000


def render_cadence_row(name, run, host_key="run.host", period="daily", period_key=None, events=()) -> str:
    """One `[[adapter]]` row at point.cadence-items; TOML's basic strings take JSON's escapes. A `period` or a
    `period_key` of None writes no such line."""
    keyed = "".join(f"{k} = {json.dumps(v)}\n" for k, v in (("period", period), ("period-key", period_key))
                    if v is not None)
    return (f'\n[[adapter]]\npoint = "{POINT}"\nname = {json.dumps(name)}\nhost-key = {json.dumps(host_key)}\n'
            f'{keyed}run = {json.dumps(run)}\nevents = {json.dumps(list(events))}\ntenancy = "local"\n'
            'retention = "none"\nregion = "local"\ngrant = { service = "local", scopes = [], secret = "anonymous" }\n')


def run_cadence_plant(case) -> int:
    """One plant: its lines, then `cadence: fixture · <case> · held` or `MISSED <why>`; 0 held, 1 missed."""
    top = pathlib.Path(tempfile.mkdtemp(prefix="cd-")).absolute()
    origin, clone, marker, reg = top / "o.git", top / "c", top / "marker", top / "points.toml"
    env = {**{k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GOV_"))},
           "USERNAME": "daily-agent", "USER": "daily-agent", "GOV_RUNLOG": "0", "CLAUDE_CODE_SESSION_ID": "s-fx",
           POINTS_ENV: str(reg), "FX_READY": "0"}
    misses = []
    print(f"cadence: fixture · plant {case} · {PLANTS[case]}")

    def run_git(*args, cwd=top):
        return subprocess.run(["git", *args], cwd=cwd, env=env, stdin=subprocess.DEVNULL, capture_output=True,
                              text=True, encoding="utf-8", errors="replace", timeout=120)

    def run_tick(now=FX_NOW):
        p = subprocess.run([sys.executable, "-c", FX_TICK, str(HERE), now], cwd=clone, env=env,
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=900)
        out = (p.stdout + p.stderr).replace("\r", "")
        print(out.rstrip())
        return out

    def run_check():
        p = subprocess.run([sys.executable, str(HERE / "cadence.py"), "--check"], cwd=clone, env=env,
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=900)
        out = p.stdout.replace("\r", "")
        print(out.rstrip())
        return p.returncode, out

    def read_chain(period):
        """Each record's status on the remote's period lease, oldest first."""
        body = run_git("--git-dir", str(origin), "log", "--first-parent", "--reverse", "--format=%x01%B",
                       f"refs/gov/leases/run/{FX_NAME}/{period}", "--").stdout
        return [ln[len("status: "):].strip() for m in body.split("\x01") for ln in m.splitlines()
                if ln.startswith("status: ")]

    def measure_runs(path=marker):
        return len(path.read_text(encoding="utf-8").splitlines()) if path.is_file() else 0

    def check_case(ok, why):
        if not ok:
            misses.append(why)

    try:
        run_git("init", "-q", "--bare", "-b", "main", str(origin))
        run_git("init", "-q", "-b", "main", "c")
        for kv in (("user.email", "t@t"), ("user.name", "t"), ("core.autocrlf", "false")):
            run_git("config", *kv, cwd=clone)
        (clone / ".unattended.conf").write_text('MEMORY_ROOT=memory\nRUN_CLAIMS="on"\n', encoding="utf-8",
                                                newline="\n")
        policy = {"park": '[flow]\non-exhausted = "park-for-owner"\n', "period-key": FX_KEYED_POLICY}.get(case)
        if policy:
            (clone / ".governance").mkdir()
            (clone / ".governance" / "policy.toml").write_text(policy, encoding="utf-8", newline="\n")
        run_git("add", "-A", cwd=clone)
        run_git("commit", "-q", "--no-verify", "-m", "base", cwd=clone)
        run_git("remote", "add", FX_REMOTE, str(origin), cwd=clone)
        run_git("push", "-q", FX_REMOTE, "main", cwd=clone)
        run_git("remote", "set-head", FX_REMOTE, "-a", cwd=clone)
        # The session's I17 binding on the fleet tag `daily-agent` maps to, which the record door asks of a lease write.
        p = subprocess.run([sys.executable, str(HERE / "session_binding.py"), "set", "s-fx", "node", "a"], cwd=clone,
                           env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=120)
        check_case(p.returncode == 0, f"the session binding did not take: {p.stdout.strip()} {p.stderr.strip()}")
        (top / "fx_loop.py").write_text(FX_PROGRAM, encoding="utf-8", newline="\n")
        code = "0" if case in ("converges", "landed-wake") else "1"
        row = render_cadence_row(FX_NAME, [sys.executable, str(top / "fx_loop.py"), str(marker), code])
        reg.write_text(FX_POINT + row, encoding="utf-8", newline="\n")
        day = FX_NOW[:10]
        if case == "check":
            reg.write_text(FX_POINT + render_cadence_row("bad-period", ["x"], period="hourly")
                           + render_cadence_row("bad-key", ["x"], host_key="no.such-key")
                           + render_cadence_row("bad-run", [])
                           + render_cadence_row("two-periods", ["x"], period_key="maintain.cadence")
                           + render_cadence_row("no-period", ["x"], period=None)
                           + render_cadence_row("bad-period-key", ["x"], period=None, period_key="no.such-key"),
                           encoding="utf-8", newline="\n")
            rc, out = run_check()
            bad = ("bad-period", "bad-key", "bad-run", "two-periods", "no-period", "bad-period-key")
            check_case(rc == 1 and all(f"cadence — {n} · refused" in out for n in bad),
                       "AC1, 1000 AC2 six malformed rows not each refused with exit 1")
            reg.write_text(FX_POINT + render_cadence_row("fx-session", ["x"], period="every-session")
                           + render_cadence_row("fx-keyed", ["x"], period=None, period_key="maintain.cadence"),
                           encoding="utf-8", newline="\n")
            rc, out = run_check()
            check_case(rc == 0 and "cadence — 2 item(s) registered" in out,
                       "1000 AC2 the every-session row and the period-key row did not both register")
            reg.write_text(FX_POINT + row, encoding="utf-8", newline="\n")
            rc, out = run_check()
            check_case(rc == 0 and "cadence — 1 item(s) registered" in out, "AC1 the fx-loop row did not register")
            reg.write_text(FX_POINT, encoding="utf-8", newline="\n")
            rc, out = run_check()
            check_case(rc != 0 and "0 item(s) registered · unarmed" in out, "AC1 an empty point read green")
        elif case in ("never-converges", "park"):
            outs = [run_tick() for _ in range(6)]
            chain = read_chain(day)
            check_case(measure_runs() == 4, f"the program ran {measure_runs()} time(s), not 4")
            if case == "never-converges":
                check_case(chain.count("released") == 4 and chain[-1:] == ["aborted"],
                           f"AC2 the chain reads {chain}, not four released then aborted")
                check_case("budget spent 4/4 · ending close-incomplete" in outs[4],
                           "AC2 the fifth tick named no ending")
            else:
                check_case(all("parked · budget spent 4/4" in o for o in outs[4:]),
                           "AC3 the fifth or sixth tick parked nothing")
                check_case(chain[-1:] == ["released"], f"AC3 the chain's tip is {chain[-1:]}, not released")
        elif case == "converges":
            absent = render_cadence_row("fx-absent", ["{python}", "{tool}"]) + 'kit = "fx-absent"\nanchor = "fx_absent.py"\n'
            reg.write_text(FX_POINT + absent + row, encoding="utf-8", newline="\n")
            outs = [run_tick() for _ in range(3)]
            taken = run_git("--git-dir", str(origin), "for-each-ref", "refs/gov/leases/run/fx-absent/").stdout
            check_case(not taken and all(sum(ln.startswith("cadence — fx-absent · not installed · ") for ln in o.splitlines()) == 1 for o in outs),
                       f"a row whose kit is not here did not say so once a tick, or took a lease: {taken!r}")
            check_case(measure_runs() == 1 and all("witnessed by" in o for o in outs[1:]),
                       f"AC4 a witnessed period ran again: {measure_runs()} run(s)")
        elif case == "next-period":
            for _ in range(5):
                run_tick()
            before = measure_runs()
            nxt = FX_NEXT[:10]
            rc, state = run_kit_verb("loop", "budget.py", "state", "--key", f"run/{FX_NAME}/{nxt}")
            out = run_tick(FX_NEXT)
            check_case(before == 4 and read_chain(day)[-1:] == ["aborted"], "AC4 the first period did not exhaust")
            check_case(state == "open 0/4" and measure_runs() == 5 and read_chain(nxt) == ["live", "released"],
                       f"AC4 the next period's first tick: budget {state!r}, chain {read_chain(nxt)}, out {out!r}")
        elif case == "host-not-ready":
            env["FX_READY"] = "1"
            out = run_tick()
            check_case("host requesting-node not ready" in out and measure_runs() == 0 and not read_chain(day),
                       "AC5 a row ran on a host that refused")
        elif case == "unreachable":
            run_git("remote", "set-url", FX_REMOTE, str(top / "missing.git"), cwd=clone)
            for _ in range(3):
                run_tick()
            run_git("remote", "set-url", FX_REMOTE, str(origin), cwd=clone)
            check_case(measure_runs() == 0 and not read_chain(day), "AC7 a wake with no answering remote ran or wrote")
            rc, state = run_kit_verb("loop", "budget.py", "state", "--key", f"run/{FX_NAME}/{day}")
            run_tick()
            check_case(state == "open 0/4" and measure_runs() == 1 and read_chain(day) == ["live", "released"],
                       f"AC7 the restored tick: budget {state!r}, chain {read_chain(day)}")
        elif case == "dry-run":
            tick = launch.resolve_kit_dir("unattended", "resume-tick.sh", HERE) / "resume-tick.sh"
            p = subprocess.run([hosts.resolve_bash(tick), str(tick), "--repo", str(clone), "--dry-run"], cwd=clone,
                               env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=900)
            out = (p.stdout + p.stderr).replace("\r", "")
            print(out.rstrip())
            said = [ln for ln in out.splitlines() if ln.startswith(f"cadence — {FX_NAME}")]
            check_case(said and all(ln.endswith("(dry-run)") for ln in said) and measure_runs() == 0
                       and not read_chain(day), "AC5 the dry run named no fx-loop decision, or wrote")
        elif case == "landed-wake":
            fx_run = [sys.executable, str(top / "fx_loop.py"), str(marker), code]
            reg.write_text(FX_POINT + render_cadence_row(FX_NAME, fx_run, events=["pushed"]), encoding="utf-8", newline="\n")
            rc, out = run_check()
            check_case(rc == 1 and f"cadence — {FX_NAME} · refused · event 'pushed'" in out, "AC14 the event pushed registered")
            reg.write_text(FX_POINT + render_cadence_row(FX_NAME, fx_run, events=["landed", "record.release"]),
                           encoding="utf-8", newline="\n")
            rc, out = run_check()
            check_case(rc == 0, "AC14 a row on landed and on a record kind's tag did not register")
            early = [run_tick() for _ in range(3)]
            check_case(measure_runs() == 1 and "witnessed by" in early[1] and not any("landed · " in o for o in early[1:]),
                       f"AC14 a tip with no landing record woke the row, or was not quiet: {measure_runs()} run(s)")
            run_git("commit", "-q", "--allow-empty", "--no-verify", "-m", "landed", cwd=clone)
            tip = run_git("rev-parse", "HEAD", cwd=clone).stdout.strip()
            run_git("push", "-q", FX_REMOTE, "main", f"HEAD:{LANDING_REFS}{tip}", cwd=clone)
            late = [run_tick() for _ in range(2)]
            check_case(measure_runs() == 2 and f"cadence — {FX_NAME} {tip[:12]} · ran · exit 0 · landed" in late[0]
                       and f"cadence — {FX_NAME} {tip[:12]} · witnessed by" in late[1],
                       f"AC14 one landed tip did not wake the row once: {measure_runs()} run(s)")
            for message in ("landed too", "records of it"):   # the second alone has no record, and both reach the remote before a tick
                run_git("commit", "-q", "--allow-empty", "--no-verify", "-m", message, cwd=clone)
            under = run_git("rev-parse", "HEAD^", cwd=clone).stdout.strip()
            # pushed from a clone of its own, so the tip is no object the ticking clone holds until it asks
            run_git("clone", "-q", str(clone), "d")
            run_git("push", "-q", str(origin), "HEAD:refs/heads/main", f"HEAD^:{LANDING_REFS}{under}", cwd=top / "d")
            run_git("reset", "-q", "--hard", tip, cwd=clone)
            run_git("reflog", "expire", "--expire=now", "--all", cwd=clone)
            run_git("gc", "-q", "--prune=now", cwd=clone)
            lacks = run_git("cat-file", "-e", under, cwd=clone).returncode != 0
            late = [run_tick() for _ in range(2)]
            check_case(lacks and measure_runs() == 3 and f"cadence — {FX_NAME} {under[:12]} · ran · exit 0 · landed" in late[0]
                       and f"cadence — {FX_NAME} {under[:12]} · witnessed by" in late[1],
                       f"M9 a landing with a commit of records on top did not wake the row once: {measure_runs()} run(s), its tip "
                       f"{'absent' if lacks else 'here'} before the tick")
            run_git("remote", "set-url", FX_REMOTE, str(top / "missing.git"), cwd=clone)
            out = run_tick()
            check_case(measure_runs() == 3 and f"cadence — {FX_NAME} · landed · the default branch's tip is unread" in out,
                       "AC14 a remote that did not answer woke the row, or gave no cause")
        elif case == "period-key":
            reg.write_text(FX_POINT + "".join(
                render_cadence_row(n, [sys.executable, str(top / "fx_loop.py"), str(top / n), "0"], period=None,
                                   period_key=k) for n, k, _ in FX_KEYED), encoding="utf-8", newline="\n")
            outs = []
            for now, sid in ((FX_NOW, "fx-a"), (FX_NEXT, "fx-a"), (FX_NEXT, "fx-b"), (FX_NEXT, None)):
                env.pop("GOV_SESSION_ID", None)
                if sid:
                    env["GOV_SESSION_ID"] = sid
                outs.append(run_tick(now))
            got = {n: measure_runs(top / n) for n, _, _ in FX_KEYED}
            check_case(got == {n: runs for n, _, runs in FX_KEYED}, f"1000 AC3 the rows ran {got}")
            check_case(all("cadence — fx-other · period shared refused" in o for o in outs),
                       "1000 AC3 a tick did not refuse the value that is no period kind")
            last = outs[3].splitlines()
            check_case(any(ln.startswith("cadence — fx-session · period every-session refused · ")
                           and "GOV_SESSION_ID" in ln for ln in last)
                       and all(any(ln.startswith(f"cadence — {n} ") for ln in last) for n, _, _ in FX_KEYED[1:]),
                       "1000 AC3 the tick with no session id did not refuse fx-session and go on to each later row")
    finally:
        remove_tree(top)
    for why in misses:
        print(f"cadence: fixture · {case} · MISSED {why}")
    if not misses:
        print(f"cadence: fixture · {case} · held")
    return 1 if misses else 0


def run_every_plant() -> int:
    """A bare `--fixture`, the form the runtime self-test runs of each module: every plant of PLANTS through its own `--plant`, its lines
    printed whole and in that order, then the count -> 1 where one did not end on its `held` line, else 0."""
    import concurrent.futures   # here, not at the top: a tick has no use for it
    def run_plant(case):
        try:
            p = subprocess.run([sys.executable, str(HERE / "cadence.py"), "--fixture", "--plant", case], stdin=subprocess.DEVNULL,
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=PLANT_BOUND)
        except subprocess.TimeoutExpired:
            return False, f"cadence: fixture · {case} · MISSED no exit within {PLANT_BOUND} s"
        out = (p.stdout + p.stderr).replace("\r", "").rstrip()
        return p.returncode == 0 and out.endswith(f"cadence: fixture · {case} · held"), out
    with concurrent.futures.ThreadPoolExecutor(FIXTURE_JOBS) as pool:
        got = list(pool.map(run_plant, PLANTS))
    print("\n".join(out for _held, out in got))
    missed = [case for case, (held, _out) in zip(PLANTS, got) if not held]
    print(f"cadence: fixture · {len(PLANTS)} plant(s) · {len(missed)} missed" + (f": {' '.join(missed)}" if missed else ""))
    return 1 if missed or not PLANTS else 0


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if argv == ["--check"]:
        return cmd_check()
    if argv == ["--fixture"]:
        return run_every_plant()
    if len(argv) == 3 and argv[:2] == ["--fixture", "--plant"] and argv[2] in PLANTS:
        return run_cadence_plant(argv[2])
    if argv[:1] == ["tick"]:
        import argparse
        ap = argparse.ArgumentParser(prog="cadence.py tick", description="every cadence item once, under its budget")
        ap.add_argument("--now", help="the UTC instant the periods are keyed at; now where absent")
        ap.add_argument("--dry-run", action="store_true", help="print each row's decision and take no lease")
        args = ap.parse_args(argv[1:])
        try:
            at = (datetime.datetime.fromisoformat(args.now) if args.now
                  else datetime.datetime.now(datetime.timezone.utc))
        except ValueError as exc:
            print(f"cadence — refused · --now: {exc}")
            return 2
        return run_cadence_tick(at, args.dry_run)
    if argv[:1] == ["period"] and len(argv) in (2, 4) and (len(argv) == 2 or argv[2] == "--at"):
        try:
            at = (datetime.datetime.fromisoformat(argv[3]) if len(argv) == 4
                  else datetime.datetime.now(datetime.timezone.utc))
            print(derive_period(argv[1], at))
        except ValueError as exc:
            print(f"cadence — refused · {exc}")
            return 2
        return 0
    if argv[:1] == ["run"] and len(argv) >= 6 and argv[2] == "--period" and argv[4] == "--":
        return run_cadence_period(argv[1], argv[3], argv[5:])
    print("usage: python cadence.py period weekly|daily|every-session [--at <UTC instant>]"
          " | run <cadence> --period <key> -- <argv>... | --check | tick [--now <UTC instant>] [--dry-run]"
          f" | --fixture [--plant <{'|'.join(PLANTS)}>]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
