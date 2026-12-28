#!/usr/bin/env python3
"""kits_cut.py — the dispatcher of `kits.cut` on its host (DEPL-dShippedRelease-3 S8): it hands the tick to the deployer's
`govkit.py cut --tick` where one is installed, and says that none is where one is not.

    python kits_cut.py tick         what the cadence row `kits-cut` runs, once a day and at the first tick after a landing record
    python kits_cut.py session      what `session-tick.sh` runs after that tick: the same, under a cadence a day would cap, which is
                                    `kits.cadence = every-landing`, and `owner-cut` with `kits.watch-cadence` at `every-session`;
                                    under any other value it does nothing and says so
    python kits_cut.py session-id   the `session_id` of the SessionStart payload on stdin, by session_binding.py's own check

The row ships to every adopter, and the deployer is installed at none, so `kits.cut — not installed: no deployer here` is exit 0.
Exit 0 cut or nothing to do; 2 a key or a payload that does not read; else the deployer's own exit, which hands the period's lease
back, so the next tick runs it again under its budget.

WHAT IT DOES NOT CHECK: anything of the release, whose program is the deployer's; and that the deployer found is the landed one:
it is the one beside this kit.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cadence  # noqa: E402  its policy reader, which never answers a default nobody read
import launch  # noqa: E402  the kit's inline resolve_kit_dir
import session_binding  # noqa: E402  the session id's one check

SAY = "kits.cut"


def run_deployer_tick(session) -> int:
    """The deployer's `cut --tick` run in this directory -> its exit; under `session`, only where a daily row would cap the cadence."""
    try:
        script = launch.resolve_kit_dir("govkit", "govkit.py", HERE) / "govkit.py"
    except LookupError:
        print(f"{SAY} — not installed: no deployer here")
        return 0
    if session:
        value, watch = cadence.read_key_value("kits.cadence"), cadence.read_key_value("kits.watch-cadence")
        if not value or not watch:
            print(f"{SAY} — refused · {'kits.watch-cadence' if value else 'kits.cadence'} is unread")
            return 2
        if value != "every-landing" and (value, watch) != ("owner-cut", "every-session"):
            print(f"{SAY} — nothing for a session's start · kits.cadence {value} · kits.watch-cadence {watch}")
            return 0
    return subprocess.run([sys.executable, str(script), "cut", "--tick"], stdin=subprocess.DEVNULL).returncode


def print_session_id() -> int:
    """The payload's `session_id` on one line -> 0, or 2 where it names none that may be a session's."""
    try:
        payload = json.loads(sys.stdin.buffer.read().decode("utf-8"))
        print(session_binding.check_session_id(payload.get("session_id") if isinstance(payload, dict) else None))
    except (ValueError, session_binding.Refused) as exc:
        print(f"{SAY} — no session id · {exc}", file=sys.stderr)
        return 2
    return 0


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n", line_buffering=True)
    if argv in (["tick"], ["session"]):
        return run_deployer_tick(argv == ["session"])
    if argv == ["session-id"]:
        return print_session_id()
    print("usage: python kits_cut.py tick | session | session-id", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
