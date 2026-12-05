#!/usr/bin/env python3
"""cadence.py — a cadence period's key, and one run of it under its witness (TOOL-dWellOiledMachine-13 S5, S6).

`derive_period(kind, at)` keys a period: `weekly` the ISO week of the UTC instant `at`, `2026-W44`, and
`daily` its ISO date, `2026-10-26`. The key is the `<period>` segment of the run lease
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

    python cadence.py period weekly|daily [--at <UTC instant>]       the key on one line; exit 2 refused
    python cadence.py run <cadence> --period <key> -- <argv>...      one `cadence —` line; exit 0 witnessed,
                                                                     held or ran clean, argv's own exit where it
                                                                     failed, 2 where the lease could not be read
                                                                     or written

Run inside the clone whose remote holds the leases, with RUN_CLAIMS on and a session id set, as every
`--lease` holder act needs.

WHAT IT DOES NOT CHECK: which items run at a tick or their budget (TOOL-dWellOiledMachine-59); the node's
clock against the remote's, so two nodes skewed across a period boundary may key one wake to two periods,
each still run once (TOOL-dWellOiledMachine-15 narrows it); and how long `argv` runs, which its caller bounds.
"""
from __future__ import annotations

import datetime
import os
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hosts  # noqa: E402
import launch  # noqa: E402

PERIOD_KINDS = ("weekly", "daily")
VERB_BOUND = 300  # seconds one unattended verb may take, a remote read and push included
LEASE_CACHE_RE = re.compile(r'^LEASE_CACHE="([^"]+)"', re.M)


def derive_period(kind, at) -> str:
    """The period key of the instant `at`, read in UTC: ISO week for `weekly`, ISO date for `daily`."""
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


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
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
    print("usage: python cadence.py period weekly|daily [--at <UTC instant>]"
          " | run <cadence> --period <key> -- <argv>...", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
