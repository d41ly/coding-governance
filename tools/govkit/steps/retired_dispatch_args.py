#!/usr/bin/env python3
"""retired_dispatch_args.py — the upgrade steps of the unit harness's two retired keys (TOOL-dFurnishedOrders-4, S7).

    python <prefix>/govkit/steps/retired_dispatch_args.py up|down|witness <target> <key>

`<key>` is `checklist` for `unattended/retire-pass-checklist` and `prebuild` for
`review-harness/retire-prebuild`, each step's row in its kit's descriptor. `unattended-unit.js` refuses a
call passing either key. `update` renders the kits' own files; the adopter's code is the adopter's, so
nothing here writes. The WITNESS exits 0 when no tracked file of the target outside its installed kit
files, the `files` rows of `.governance/install.json`, still hits, and 1 listing each that does. The UP
runs the same scan and exits 1 with each hit's remedy, so the walk stops with the work named. The DOWN
undoes nothing, since the up wrote nothing, and exits 0.

A FILE HITS when it names `unattended-unit.js` and spells the key as an object key, quoted or not, or,
for `checklist`, when it spells the per-pass command, `gotchas.py --for-diff HEAD~1..HEAD`.

Exit 0 no hit or a down, 1 a hit or a target that cannot be read, 2 a usage error.
WHAT IT DOES NOT CHECK: a key passed through a variable, or a file the target does not track. A record
quoting the command is a hit like any other file (TOOL-dFurnishedOrders-25 bounds the population).
"""

import json
import os
import pathlib
import re
import subprocess
import sys

SAY = "retired-dispatch-args"
HARNESS = "unattended-unit.js"
PASS_COMMAND = "gotchas.py --for-diff HEAD~1..HEAD"
#: Each retired key: what the reader is told to do with a file that still passes it.
REMEDIES = {
    "checklist": "drop the key and the per-pass command; the unit's spec names its bug classes under `### Bug classes`",
    "prebuild": "drop the key; the unit's spec names its bug classes under `### Bug classes`",
}
VERBS = ("up", "down", "witness")


def read_kit_files(target):
    """The paths of the target's installed kit files, its receipt's `files` rows; none with no receipt."""
    receipt = target / ".governance" / "install.json"
    if not receipt.is_file():
        return set()
    rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    return {str(r["path"]) for r in rows if isinstance(r, dict) and r.get("path")}


def scan_retired_args(target, key):
    """`(path, line number, why)` of the first hit of each tracked file outside the target's kit files."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    out = subprocess.run(["git", "ls-files", "-z"], cwd=str(target), env=env, capture_output=True, timeout=60)
    if out.returncode != 0:
        raise OSError("git ls-files exited %d: %s" % (out.returncode, out.stderr.decode("utf-8", "replace").strip()))
    passes = re.compile(r"(?:^|[^A-Za-z0-9_$])[\"']?%s[\"']?\s*:" % re.escape(key))
    kit_files, hits = read_kit_files(target), []
    for rel in sorted(p for p in out.stdout.decode("utf-8", "surrogateescape").split("\0") if p):
        path = target / rel
        if rel in kit_files or not path.is_file():
            continue
        text = path.read_bytes().decode("utf-8", "replace")
        named = HARNESS in text
        for n, line in enumerate(text.split("\n"), 1):
            if key == "checklist" and PASS_COMMAND in line:
                hits.append((rel, n, "spells the per-pass command"))
                break
            if named and passes.search(line):
                hits.append((rel, n, "names %s and passes `%s`" % (HARNESS, key)))
                break
    return hits


def main(argv):
    """Run the named phase over the target for one key: 2 on a bad argv, 1 on a hit or an unreadable target."""
    if len(argv) != 3 or argv[0] not in VERBS or argv[2] not in REMEDIES:
        sys.stderr.write("usage: python retired_dispatch_args.py %s <target> %s\n" % ("|".join(VERBS), "|".join(REMEDIES)))
        return 2
    verb, target, key = argv[0], pathlib.Path(argv[1]).resolve(), argv[2]
    if verb == "down":
        print("%s: down · %s · the up writes nothing, so nothing is restored" % (SAY, key))
        return 0
    try:
        hits = scan_retired_args(target, key)
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        sys.stderr.write("%s: %s refused · %s\n" % (SAY, verb, e))
        return 1
    for rel, n, why in hits:
        print("%s: %s · %s:%d %s%s" % (SAY, verb, rel, n, why, " — " + REMEDIES[key] if verb == "up" else ""))
    print("%s: %s · %s · %d file(s) still pass it%s" % (SAY, verb, key, len(hits), "" if hits else ": applied"))
    return 1 if hits else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    raise SystemExit(main(sys.argv[1:]))
