#!/usr/bin/env python3
"""tickets.py — the one arrival-order ticket queue (TOOL-dWellOiledMachine-79 S28), extracted from the commit
queue (`commit_queue.py`, TOOL-dWellOiledMachine-11 S6) at its second instance, the slot ledger's admission queue
(`slots.py`, TOOL-dWellOiledMachine-45 S2). Both use it and keep no ticket code of their own; the run-gates
turnstile's bash queue stays separate.

A ticket is a file `<home>/queue/<epoch ns>-<nonce>` holding one JSON object, its caller's fields, written
through a rename, so a reader sees a whole ticket or none. Names sort in arrival order, the head first; a name
is never reused, so removing a ticket unlinks it. Which ticket is stale, and when the head may run, is each
caller's own rule.

WHAT IT DOES NOT CHECK: two tickets added in the same nanosecond, whose order is their nonces'; a ticket
whose file is unreadable, which `read_queue` skips and never removes.
"""
from __future__ import annotations

import json
import os
import pathlib
import secrets
import time

QUEUE = "queue"   # the subdirectory of `home` holding the tickets


def add_ticket(home, doc=None) -> str:
    """A new ticket at the tail of `home`'s queue holding `doc` -> its name, `<epoch ns>-<nonce>`."""
    queue = pathlib.Path(home) / QUEUE
    queue.mkdir(parents=True, exist_ok=True)
    name = f"{time.time_ns():020d}-{secrets.token_hex(4)}"
    tmp = queue / f".{name}.tmp"
    tmp.write_text(json.dumps(doc or {}) + "\n", encoding="utf-8", newline="\n")
    os.replace(tmp, queue / name)
    return name


def read_queue(home) -> list:
    """Every ticket of `home`'s queue in its order, head first: its fields and `ticket`, its name; one unreadable
    is skipped."""
    queue = pathlib.Path(home) / QUEUE
    try:
        names = sorted(p.name for p in queue.iterdir() if not p.name.startswith("."))
    except OSError:
        return []
    out = []
    for name in names:
        try:
            doc = json.loads((queue / name).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(doc, dict):
            out.append(dict(doc, ticket=name))
    return out


def remove_ticket(home, ticket) -> bool:
    """`ticket` unlinked from `home`'s queue -> whether it was there."""
    try:
        (pathlib.Path(home) / QUEUE / ticket).unlink()
        return True
    except OSError:
        return False


def remove_stale_tickets(home) -> int:
    """Clear every ticket of `home`'s queue whose `pid` has exited, by `act.check_alive` -> the tickets cleared
    (TOOL-dWellOiledMachine-90 S28: the sweep both queues run before they read)."""
    queue = read_queue(home)
    if not queue:
        return 0
    import act   # here, not at the top: its liveness check is needed only where a ticket waits
    return sum(remove_ticket(home, q["ticket"]) for q in queue
               if not (isinstance(q.get("pid"), int) and act.check_alive(q["pid"])))


def read_ticket_age(ticket) -> float:
    """Seconds since `ticket` was added, read off its name."""
    return (time.time_ns() - int(ticket.split("-", 1)[0])) / 1e9
