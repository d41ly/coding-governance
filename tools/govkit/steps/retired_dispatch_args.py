#!/usr/bin/env python3
"""retired_dispatch_args.py — the upgrade steps of the unit harness's two retired keys (TOOL-dFurnishedOrders-4, S7).

    python <prefix>/govkit/steps/retired_dispatch_args.py up|down|witness <target> <key>

`<key>` is `checklist` for `unattended/retire-pass-checklist` and `prebuild` for
`review-harness/retire-prebuild`, each step's row in its kit's descriptor. `unattended-unit.js` refuses a
call passing either key. `update` renders the kits' own files; the adopter's code is the adopter's, so
nothing here writes. The WITNESS exits 0 when no call site of the target still hits, and 1 listing each
that does. The UP runs the same scan and exits 1 with each hit's remedy, so the walk stops with the work
named. Both first print one line counting what they scanned, what they left out and what they could not read. The DOWN undoes
nothing, since the up wrote nothing, and exits 0.

THE POPULATION (TOOL-dFurnishedOrders-25) is the target's tracked files less everything under its memory
root, less every `*.md`, less its kits' own suites, and less its kit files, in that order: a record is frozen and prose quotes a command, so neither is a call site. The memory root is the
driver's first (TOOL-dFurnishedOrders-37 S9): the `MEMORY_ROOT` of the target's `.unattended.conf` where that file
is there, else the one of its `.memory-tree.conf`, and `memory` where the conf that decides leaves the key unset. A
trailing `/` is dropped. One that is blank or `.`, opens with `/`, holds a backslash or a `:`, or carries a `..` segment
refuses before any scan, and so do two confs naming two roots.

THE KIT FILES (TOOL-dFurnishedOrders-35) follow the first rule that holds, which the scan line names:
gov's own kit source, everything under the tool root govkit's `derive_tool_root` answers; a receipt, the
`files` rows of `.governance/install.json`; else everything under each directory holding a tracked
`kit.toml`, the target's own root excepted, since a `kit.toml` there would empty the scan.

THE KIT SUITES (TOOL-dFurnishedOrders-36) spell the retired keys on purpose, and `apply` withholds them, so
no receipt row names one. Under a kit home, every `*.test.sh` and every name gov's descriptor of that kit
lists as `project-owned` leaves the scan. A kit home is a directory holding a tracked `kit.toml` or, on a
target read by its receipt, each directory `apply` lands that kit's gov home at, read through the kit's own
destination rules (`derive_receipt_homes`, TOOL-dFurnishedOrders-43). Where a row landed is no home: a
merged block or a seed lands at the root. Nor is the target's own root or a kit's prefix, since either would
hide every suite the adopter wrote there.

A FILE HITS when it names `unattended-unit.js` and spells the key as an object key, quoted or not, or,
for `checklist`, when it spells the per-pass command, `gotchas.py --for-diff HEAD~1..HEAD`. A comment is no call
site (TOOL-dFurnishedOrders-37 S5): a line opening with `//`, `#`, `/*` or `*` is skipped, and any other is read up to
a `//` or a `#` after a space. Nor is a `case` label or a key whose value opens an object, as a schema property's
does, since a hand-out passes a scalar or a name. A submodule and a file whose first 8 KiB holds a NUL are skipped; a
tracked file that is not in the work tree, or does not read, is counted `unreadable` and ends nothing.

Exit 0 no hit or a down, 1 a hit, a refused memory root or kit prefix, or a target or a kit descriptor that
cannot be read, 2 a usage error.
WHAT IT DOES NOT CHECK: a key passed through a variable, a file the target does not track, an adopter's
markdown that tells a run to use the per-pass command, an unrelated object key spelled as a key this step names, with a
scalar value, in a file naming `unattended-unit.js`, which hits though it hands nothing out, a schema property whose
brace opens on the next line, which hits too, a key after a ` #` or a ` //` inside a string on its line, which is
missed, a call an adopter wrote inside a kit's directory,
which on a target read by its receipt is only one in a `*.test.sh` or under a withheld name, or the suites
of a receipt kit gov has no descriptor for, which are scanned.
"""

import functools
import importlib.util
import json
import os
import pathlib
import posixpath
import re
import subprocess
import sys

SAY = "retired_dispatch_args"
GOV = pathlib.Path(__file__).resolve().parents[1]
#: The confs that name the memory root, the one that decides first.
CONFS = (".unattended.conf", ".memory-tree.conf")
HARNESS = "unattended-unit.js"
PASS_COMMAND = "gotchas.py --for-diff HEAD~1..HEAD"
#: Each retired key: what the reader is told to do with a file that still passes it.
REMEDIES = {
    "checklist": "drop the key and the per-pass command; the unit's spec names its bug classes under `### Bug classes`",
    "prebuild": "drop the key; the unit's spec names its bug classes under `### Bug classes`",
}
VERBS = ("up", "down", "witness")


@functools.lru_cache(maxsize=None)
def load_module(name, path):
    """A module imported by its path under `name`: the runner's `-I` drops this file's directory from `sys.path`.
    Loaded once, so every caller catches the one `Refusal` class govkit raises."""
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def read_memory_root(target):
    """The directory the target's records sit under, by the rule of the loop kit's `resolve_memory_root_source`, each conf
    line read by gov's own `parse_conf_assignment` and the last assignment winning. ValueError naming the conf, the key
    and the value where one names no directory inside the target, and naming both confs where the two differ."""
    parse, held = load_module("gov_govkit", GOV / "govkit.py").parse_conf_assignment, {}
    for name in CONFS:
        if not (target / name).is_file():
            continue
        held[name] = None
        for line in (target / name).read_bytes().decode("utf-8-sig", "replace").splitlines():
            pair = parse(line)
            if pair and pair[0] == "MEMORY_ROOT":
                held[name] = pair[1]
        if held[name] is not None:
            root = pathlib.PurePosixPath(held[name].strip())
            if root.is_absolute() or not root.parts or ".." in root.parts or set("\\:") & set(held[name]):
                raise ValueError("%s: MEMORY_ROOT=%s names no directory inside the target; name one" % (name, held[name]))
            held[name] = root.as_posix()
    driver, tree = (held.get(name) for name in CONFS)
    if CONFS[0] not in held:
        return tree or "memory"
    driver = driver or "memory"
    if tree and tree != driver:
        raise ValueError("%s reads MEMORY_ROOT as %s and %s sets it to %s; name one root in both" % (CONFS[0], driver, CONFS[1], tree))
    return driver


def read_kit_files(receipt):
    """An adopter's installed kit files, the paths its receipt's `files` rows name; then the receipt itself."""
    doc = json.loads(receipt.read_text(encoding="utf-8"))
    return {str(r["path"]) for r in doc.get("files") or [] if isinstance(r, dict) and r.get("path")}, doc


def derive_receipt_homes(gov_root, target, receipt, deploy):
    """`{kit id: [home, ...]}` for each kit the receipt's rows name: the directories of the target `apply` lands
    that kit's gov home at, by the destination rules `apply` itself evaluates (TOOL-dFurnishedOrders-43). A flat
    entry and a kit gov has no descriptor for answer none; the target's root, the kit's own prefix and a
    directory the target does not hold are never homes. A prefix or `kit` the engine refuses raises its Refusal."""
    govkit = load_module("gov_govkit", GOV / "govkit.py")
    descs = govkit.read_shipped_descriptors(gov_root)
    homes = {str(r["kit"]): [] for r in receipt.get("files") or [] if isinstance(r, dict) and r.get("kit")}
    for eid in sorted(set(homes) & set(descs)):
        desc, _src = descs[eid]
        ctx = govkit.target_context(target, deploy, eid, desc)  # before the flat test, so a flat entry's is graded too
        if desc.get("kind") == "flat":
            continue
        under, found = desc["home"] + "/", set()
        for row in govkit.resolve_entry(gov_root, desc, ctx)["survivors"]:
            src, dest = row["src"] or "", row["dest"]
            tail = "/" + src[len(under):]
            if src.startswith(under) and not row["miss"] and dest.endswith(tail):
                found.add(posixpath.normpath(dest[:-len(tail)]))  # a root install spells a leading `./`
        found -= {".", posixpath.normpath(ctx["prefix"])}
        homes[eid] = sorted(h for h in found if (target / h).is_dir())
    return homes


def derive_call_sites(target, memory_root):
    """`(call sites, tracked, under the memory root, markdown, kit suites, kit files, rule)`: the target's tracked
    files that may hold a call, sorted, a submodule left out by its mode, then how many files it tracks, how many each
    subtraction took, and the rule that named the kit files. A file is counted once, by the first subtraction in that
    order that takes it."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    out = subprocess.run(["git", "ls-files", "-s", "-z"], cwd=str(target), env=env, capture_output=True, timeout=60)
    if out.returncode != 0:
        raise OSError("git ls-files exited %d: %s" % (out.returncode, out.stderr.decode("utf-8", "replace").strip()))
    rows = [row.split("\t", 1) for row in out.stdout.decode("utf-8", "surrogateescape").split("\0") if row]
    modes = {path: entry.split(" ", 1)[0] for entry, path in rows}   # a conflicted path has a row per stage
    tracked = sorted(modes)
    # gov's own module, never the target's; one that does not load raises, so no scan runs on a guess
    govkit = load_module("gov_govkit", GOV / "govkit.py")
    receipt, kit_files, doc = target / ".governance" / "install.json", set(), {}
    # each kit home with that kit's directory in gov; a root `kit.toml` homes nothing
    kit_homes = {(p[:-len("kit.toml")], GOV.parent / p.split("/")[-2]) for p in tracked if p.endswith("/kit.toml")}
    try:
        tool_root = govkit.derive_tool_root(target)
        homes, rule = (tool_root + "/" if tool_root else "",), "kit source %s/" % (tool_root or ".")
    except govkit.Refusal:
        if receipt.is_file():
            homes, (kit_files, doc), rule = (), read_kit_files(receipt), "receipt"
        else:
            homes, rule = tuple(home for home, _ in kit_homes), "kit.toml homes"
    try:
        if kit_files:
            gov_root = govkit.repo_root()
            answers = (target / ".governance" / "deploy.toml").is_file()
            deploy = govkit.load_deploy(target) if answers else {"prefix": doc.get("prefix")}
            descs = govkit.read_shipped_descriptors(gov_root)
            kit_homes |= {(home + "/", gov_root / descs[eid][0]["home"])
                          for eid, found in derive_receipt_homes(gov_root, target, doc, deploy).items() for home in found}
        withheld = {home + n for home, gov_kit in kit_homes if (gov_kit / "kit.toml").is_file()
                    for n in govkit.derive_withheld_names(gov_kit) if n}
    except govkit.Refusal as e:
        raise ValueError(e) from e
    suite_homes = tuple(home for home, _ in kit_homes)
    sites, records, markdown, suites, kits = [], 0, 0, 0, 0
    for rel in tracked:
        if rel.startswith(memory_root + "/"):
            records += 1
        elif rel.endswith(".md"):
            markdown += 1
        elif rel in withheld or rel.endswith(".test.sh") and rel.startswith(suite_homes):
            suites += 1
        elif rel in kit_files or rel.startswith(homes):
            kits += 1
        elif modes[rel] != "160000":
            sites.append(rel)
    return sites, len(tracked), records, markdown, suites, kits, rule


def scan_retired_args(target, key, sites):
    """`(hits, unreadable)`: `(path, line number, why)` of the first hit of each of the target's call sites, and how many of
    them are not in the work tree or do not read. The module docstring says what is no hit."""
    spelled = r"[\"']?%s[\"']?\s*:" % re.escape(key)
    label, passes = re.compile(r"\bcase\s+" + spelled), re.compile(r"(?:^|[^A-Za-z0-9_$])" + spelled + r"(?!\s*\{)")
    hits, unreadable = [], 0
    for rel in sites:
        try:
            data = (target / rel).read_bytes()
        except OSError:
            unreadable += 1
            continue
        if b"\0" in data[:8192]:
            continue
        text = data.decode("utf-8", "replace")
        named = HARNESS in text
        for n, line in enumerate(text.split("\n"), 1):
            if line.lstrip().startswith(("//", "#", "/*", "*")):
                continue
            line = label.sub(" ", re.split(r"\s(?://|#)", line, maxsplit=1)[0])
            if key == "checklist" and PASS_COMMAND in line:
                hits.append((rel, n, "spells the per-pass command"))
                break
            if named and passes.search(line):
                hits.append((rel, n, "names %s and passes `%s`" % (HARNESS, key)))
                break
    return hits, unreadable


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
        root = read_memory_root(target)
        sites, tracked, records, markdown, suites, kits, rule = derive_call_sites(target, root)
        hits, unreadable = scan_retired_args(target, key, sites)
        print("%s: scanned %d call site(s) of %d tracked file(s), %d unreadable; excluded %d under %s/ and %d markdown, "
              "%d kit suite(s), %d kit file(s) by %s"
              % (SAY, len(sites) - unreadable, tracked, unreadable, records, root, markdown, suites, kits, rule))
    except (OSError, ValueError, LookupError, subprocess.TimeoutExpired) as e:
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
