#!/usr/bin/env python3
"""locks.py — the one waiting file lock of the runtime kit (TOOL-dWellOiledMachine-12 S2).

`hold_lock(path, wait_s=2, stale_s=10)` is a context manager over an exclusive create of `path`, the
acquisition itself, as govkit's `take_write_lock` takes its lock: the file records the holder's pid and
start time. Where another process holds it, this WAITS up to `wait_s` seconds and then raises
TimeoutError naming the lock, the pid and the start time it holds, instead of refusing at once; a lock
whose file is older than `stale_s` seconds is broken and taken. The exit removes the file.

THE STALE BREAK IS BY RENAME (TOOL-dWellOiledMachine-70 S5): the judgement reads the holder record, then the
file's age; a lock older than `stale_s` is renamed to `<path>.stale.<token>`, its holder re-read there, and
deleted when it is the record judged stale. A lock taken after the judgement is put back by a hard link, which
refuses an existing `path` on every platform, as POSIX's rename does not.

Every writer of one record holds the lock beside it, so two writers of that record, each its own
process, take turns and neither loses the other's write.

WHAT IT DOES NOT CHECK: that the holder of a lock older than `stale_s` is gone; a holder alive past it
loses the lock while it writes, which a writer's rename keeps whole but not serialised. A reader that
takes no lock is not serialised either. The break's window, SLOT_REAP_WINDOW's in `slots.py`: between the
rename and the link back a live holder's lock is absent, so a third writer may take it then, and the
link back, finding `path` held, drops the live holder's record and both write at once; a holder that
exits in that instant finds no file to remove, and the link back leaves a lock that ages out at `stale_s`.
"""
from __future__ import annotations

import contextlib
import os
import pathlib
import secrets
import time


def read_lock_holder(path) -> str:
    """The holder a lock file records, `pid <n> · started <utc>`, or why it reads nothing."""
    try:
        text = pathlib.Path(path).read_bytes().decode("utf-8", "replace").strip()
    except OSError:
        return "a holder that left no readable record"
    return " · ".join(text.splitlines()) or "a holder that left no record"


def remove_stale_lock(path, judged) -> None:
    """Break the lock `path`, judged stale while it recorded `judged`: renamed aside, re-read there, deleted when it
    still records `judged`, and linked back when it does not."""
    path = pathlib.Path(path)
    aside = path.with_name(f"{path.name}.stale.{secrets.token_hex(8)}")
    try:
        os.rename(path, aside)
    except OSError:   # gone, another breaker's win, or held open for a moment on Windows
        return
    if read_lock_holder(aside) != judged:
        with contextlib.suppress(OSError):   # a newer lock at `path`: the window the docstring names
            os.link(aside, path)
    with contextlib.suppress(OSError):
        aside.unlink()


@contextlib.contextmanager
def hold_lock(path, wait_s=2, stale_s=10):
    """Hold the exclusive lock file `path` for the `with` body; TimeoutError past `wait_s` seconds held."""
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    deadline = time.monotonic() + wait_s
    while True:
        try:
            fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, "O_BINARY", 0), 0o644)
            break
        except FileExistsError:
            held = read_lock_holder(path)   # before the age: a lock taken between the two reads is judged fresh
            try:
                age = time.time() - path.stat().st_mtime
            except FileNotFoundError:
                continue
            except OSError:
                age = 0.0
            if age > stale_s:
                remove_stale_lock(path, held)
            elif time.monotonic() >= deadline:
                raise TimeoutError(f"the lock {path.as_posix()} stayed held past {wait_s}s, by "
                                   f"{read_lock_holder(path)}") from None
            else:
                time.sleep(0.01)
        except PermissionError:
            # Windows refuses the create for a moment while the holder's file is being removed.
            if time.monotonic() >= deadline:
                raise TimeoutError(f"the lock {path.as_posix()} could not be created within {wait_s}s") from None
            time.sleep(0.01)
    try:
        os.write(fd, f"pid {os.getpid()}\nstarted {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}\n".encode())
    finally:
        os.close(fd)
    try:
        yield path
    finally:
        for _attempt in range(50):
            try:
                path.unlink()
                break
            except FileNotFoundError:
                break
            except PermissionError:
                time.sleep(0.01)
