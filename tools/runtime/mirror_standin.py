#!/usr/bin/env python3
"""mirror_standin.py — the memory mirror's stand-in adapter (TOOL-dWellOiledMachine-44 S3).

The adapter `point.memory-mirrors` registers as `stand-in`: it reads one JSON request per line on stdin and
writes one JSON answer per line, `{"ok": true, ...}` or `{"ok": false, "why": ...}`, for five verbs (S1):

    {"verb": "put", "event": {seq, ref, kind, blob, commit, seen}, "message": ...}   a refs/gov/* event
    {"verb": "put", "event": {...}, "path": ..., "bytes": <base64>}                   a kind=record event
    {"verb": "get", "prefix": <ref prefix>}     -> "events": every held refs/gov/* event under it, in seq order
    {"verb": "scan", "prefix": <path prefix>}   -> "events": the newest held record event per path under it
    {"verb": "dump"}                            -> "events": every held event, in seq order
    {"verb": "reset"}                           -> the store emptied

The store is `events.jsonl` in the directory GOV_MIRROR_DIR names, else `<git-common-dir>/gov/mirror-standin/`,
rewritten whole under `events.lock`. A refs/gov/* event is held once per (ref, commit); a record event in place
of the one held for its path; so a repeated put changes nothing, and two clones pointed at one directory share
one store, as two nodes share a hosted database. `--lose-every <n>` loses every n-th put, counted across
processes in `put.count`: the lossy adapter the fixture plants.

    python mirror_standin.py [--lose-every <n>]   exit 0 every request answered · 1 the store is unreachable · 2 usage
"""
from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys
import time

LOCK_WAIT = 5   # seconds a put waits on another process's write before it answers not ok
LOCK_STALE = 60   # seconds after which a lock is a crashed writer's and is broken


def resolve_store_dir() -> pathlib.Path:
    """GOV_MIRROR_DIR, else `<git-common-dir>/gov/mirror-standin/` of the repository at the cwd."""
    env = os.environ.get("GOV_MIRROR_DIR")
    if env:
        return pathlib.Path(env)
    p = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=30, stdin=subprocess.DEVNULL)
    if p.returncode != 0 or not p.stdout.strip():
        raise OSError("no GOV_MIRROR_DIR and no git common dir resolves here")
    return pathlib.Path(p.stdout.strip()) / "gov" / "mirror-standin"


def read_store(store) -> list:
    try:
        text = (store / "events.jsonl").read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def write_store(store, events) -> None:
    tmp = store / f"events.{os.getpid()}.tmp"
    tmp.write_text("".join(json.dumps(e, sort_keys=True) + "\n" for e in events), encoding="utf-8", newline="\n")
    os.replace(tmp, store / "events.jsonl")


def write_lock(store) -> bool:
    """Take `events.lock`, a directory, waiting at most LOCK_WAIT; a lock older than LOCK_STALE is broken."""
    lock = store / "events.lock"
    end = time.monotonic() + LOCK_WAIT
    while True:
        try:
            lock.mkdir()
            return True
        except FileExistsError:
            try:
                if time.time() - lock.stat().st_mtime > LOCK_STALE:
                    lock.rmdir()
                    continue
            except OSError:
                continue
            if time.monotonic() > end:
                return False
            time.sleep(0.05)


def add_event(events, req) -> list:
    """`events` with the put's event held: once per (ref, commit), or a record in place of its path's."""
    ev = dict(req.get("event") or {})
    if ev.get("kind") == "record":
        ev["path"], ev["bytes"] = req.get("path", "-"), req.get("bytes", "")
        return [e for e in events if not (e.get("kind") == "record" and e.get("path") == ev["path"])] + [ev]
    ev["message"] = req.get("message", "")
    if any(e.get("kind") != "record" and (e.get("ref"), e.get("commit")) == (ev.get("ref"), ev.get("commit"))
           for e in events):
        return events
    return events + [ev]


def derive_ordered(events) -> list:
    return sorted(events, key=lambda e: int(e.get("seq") or 0))


def run_request(store, req, lose_every) -> dict:
    verb = req.get("verb")
    if verb in ("get", "scan", "dump"):
        events = derive_ordered(read_store(store))
        pre = req.get("prefix") or ""
        if verb == "get":
            events = [e for e in events if e.get("kind") != "record" and str(e.get("ref", "")).startswith(pre)]
        elif verb == "scan":
            events = [e for e in events if e.get("kind") == "record" and str(e.get("path", "")).startswith(pre)]
        return {"ok": True, "events": events}
    if verb not in ("put", "reset"):
        return {"ok": False, "why": f"no verb {verb!r}: the verbs are put, get, scan, dump and reset"}
    if not write_lock(store):
        return {"ok": False, "why": f"the store's lock stayed held for {LOCK_WAIT}s"}
    try:
        if verb == "reset":
            write_store(store, [])
            (store / "put.count").unlink(missing_ok=True)
            return {"ok": True}
        if lose_every:
            try:
                n = int((store / "put.count").read_text(encoding="utf-8").strip() or 0) + 1
            except (OSError, ValueError):
                n = 1
            (store / "put.count").write_text(f"{n}\n", encoding="utf-8")
            if n % lose_every == 0:
                return {"ok": True}   # lost: the lossy adapter answers as though it held it
        write_store(store, add_event(read_store(store), req))
        return {"ok": True}
    finally:
        (store / "events.lock").rmdir()


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    lose_every = 0
    if argv[:1] == ["--lose-every"] and len(argv) == 2 and argv[1].isdigit() and int(argv[1]) > 0:
        lose_every = int(argv[1])
    elif argv:
        print("usage: python mirror_standin.py [--lose-every <n>]", file=sys.stderr)
        return 2
    try:
        store = resolve_store_dir()
        store.mkdir(parents=True, exist_ok=True)
    except (OSError, subprocess.SubprocessError) as exc:
        print(f"mirror-standin: the store is unreachable: {exc}", file=sys.stderr)
        return 1
    for line in sys.stdin.buffer.read().decode("utf-8", "replace").splitlines():
        if not line.strip():
            continue
        try:
            req = json.loads(line)
            answer = run_request(store, req if isinstance(req, dict) else {}, lose_every)
        except (ValueError, OSError) as exc:
            answer = {"ok": False, "why": f"{type(exc).__name__}: {exc}"}
        print(json.dumps(answer, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
