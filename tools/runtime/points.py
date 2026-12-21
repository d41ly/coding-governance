#!/usr/bin/env python3
"""points.py — the point registry's reader and check (I4, TOOL-dWellOiledMachine-20 S4).

`read_points(path=None)` returns `(points, adapters)`, the `[[point]]` and `[[adapter]]` rows of the
registry, `points.toml` beside this file by default. `check_points(points, adapters)` returns one
finding per malformed or duplicate point name, empty `contract`, `purpose` that is not a string of one
line and at most 120 bytes (TOOL-dWellOiledMachine-22 S2), adapter naming no point row, adapter name
repeated within its point, and `tenancy`, `retention` or `region` outside its shape.

    python points.py check [<path>]     exit 0 no finding · 1 a finding, each printed · 2 unreadable

WHAT IT DOES NOT CHECK: whether a point's `purpose` is true of it, which the owner's review reads; an adapter's
`grant`, TOOL-dWellOiledMachine-17's; any field a point's own unit adds; and whether a `declares` word
of the layer register has its row here, which the tag resolver's `resolves` check joins.
"""
from __future__ import annotations

import pathlib
import re
import sys
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
SEG = r"[a-z0-9][a-z0-9-]*"
POINT_NAME_RE = re.compile(rf"point(?:\.{SEG})+")
SEG_RE = re.compile(SEG)
TENANCIES = ("local", "project", "shared")
RETENTION_RE = re.compile(r"none|forever|[1-9][0-9]*d")
REGION_RE = re.compile(r"[a-z][a-z0-9-]*")  # `local` is one such token
PURPOSE_MAX_BYTES = 120


def check_purpose_text(text) -> bool:
    """A member's purpose sentence: a non-empty string of one line and at most 120 bytes. A pending inline
    table is not one, since the point namespace's purpose arm reads a non-empty string."""
    return (isinstance(text, str) and bool(text.strip()) and "\n" not in text and "\r" not in text
            and len(text.encode("utf-8")) <= PURPOSE_MAX_BYTES)


def read_points(path=None) -> tuple[list, list]:
    """(points, adapters): the registry's `[[point]]` and `[[adapter]]` rows; OSError or TOMLDecodeError
    where it cannot be read."""
    data = tomllib.loads(pathlib.Path(path or HERE / "points.toml").read_text(encoding="utf-8"))
    return [r for r in data.get("point") or [] if isinstance(r, dict)], \
        [r for r in data.get("adapter") or [] if isinstance(r, dict)]


def check_points(points, adapters) -> list[str]:
    """One finding per broken rule, each naming its row: `[[point]] <n>` or `[[adapter]] <n>`, 1-based."""
    found, names = [], set()
    for i, p in enumerate(points, 1):
        name = p.get("name")
        at = f"[[point]] {i} ({name!r})"
        if not (isinstance(name, str) and POINT_NAME_RE.fullmatch(name)):
            found.append(f"{at} · name is not point.<seg>(.<seg>)*")
        elif name in names:
            found.append(f"{at} · name {name} is declared twice")
        names.add(name)
        if not (isinstance(p.get("contract"), str) and p["contract"].strip()):
            found.append(f"{at} · contract is empty")
        if not check_purpose_text(p.get("purpose")):
            found.append(f"{at} · purpose is not a string of one line and at most {PURPOSE_MAX_BYTES} bytes")
    seen = set()
    for i, a in enumerate(adapters, 1):
        point, name = a.get("point"), a.get("name")
        at = f"[[adapter]] {i} ({point}/{name})"
        if point not in names:
            found.append(f"{at} · point {point!r} names no [[point]] row")
        if not (isinstance(name, str) and SEG_RE.fullmatch(name)):
            found.append(f"{at} · name is not a tag segment")
        elif (point, name) in seen:
            found.append(f"{at} · adapter {name} is registered twice at {point}")
        seen.add((point, name))
        for field, ok in (("tenancy", lambda v: v in TENANCIES), ("retention", RETENTION_RE.fullmatch),
                          ("region", REGION_RE.fullmatch)):
            v = a.get(field)
            if not (isinstance(v, str) and ok(v)):
                found.append(f"{at} · {field} {v!r} is outside its shape")
    return found


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if not argv or argv[0] != "check" or len(argv) > 2:
        print("usage: python points.py check [<path>]", file=sys.stderr)
        return 2
    path = pathlib.Path(argv[1]) if len(argv) == 2 else HERE / "points.toml"
    try:
        points, adapters = read_points(path)
    except (OSError, tomllib.TOMLDecodeError) as exc:
        print(f"points: {path.as_posix()} is unreadable: {exc}", file=sys.stderr)
        return 2
    found = check_points(points, adapters)
    for f in found:
        print(f"points: {path.as_posix()} · {f}")
    print(f"points: {len(points)} point(s), {len(adapters)} adapter(s), {len(found)} finding(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
