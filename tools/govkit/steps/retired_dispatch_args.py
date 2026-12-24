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
refuses before any scan, and so do two confs naming two roots. So does a target that is not its repository's
top level (TOOL-dFurnishedOrders-41 S2), after the memory root is read. Every `GIT_` variable leaves the step's own
environment first, so no git read, govkit's own included, follows a caller's index or store (TOOL-dFurnishedOrders-45 S4).

THE KIT FILES (TOOL-dFurnishedOrders-35) follow the first rule that holds, which the scan line names:
gov's own kit source, where the target's index lists one copy of govkit: every directory under that tool root
holding a tracked `kit.toml`, and govkit's own, so a file at the tool root itself is scanned
(TOOL-dFurnishedOrders-41 S4 S5), and two copies refuse; a receipt, the `files` rows of
`.governance/install.json`, the line then naming each kit of it gov has no descriptor for, `(govkit)` apart, the
deployer's own mark on a row no kit owns; else everything under
each TREE HOME, a directory below the target's root whose tracked `kit.toml` spells the `id` and the `home` of a
kit gov ships (`derive_tree_homes`). A `kit.toml` that does not parse or names no gov kit takes nothing out.

THE KIT SUITES (TOOL-dFurnishedOrders-36) spell the retired keys on purpose, and `apply` withholds them, so
no receipt row names one. Under a kit home every `*.test.sh` leaves the scan. A kit home is a tree home or, on a
target read by its receipt, each directory the receipt's own rows show that kit's gov home landed at: an `engine` or
`project-owned` row whose `source` lies under that home and whose `path` keeps the rest of it, so an older layout
answers its own homes (`derive_receipt_homes`, TOOL-dFurnishedOrders-48 S22). A kit no row gives a home, as one whose
rows carry no `source`, answers through its destination rules as `apply` reads them now (`derive_rule_homes`,
TOOL-dFurnishedOrders-43). Where a row merely landed is no home: a merged block or a seed lands at the root. Nor is the
target's own root or a kit's prefix, since either would hide every suite the adopter wrote there. The `project-owned` rows of each such kit, a flat one the receipt names
included, leave it too where their file is named as a suite is (`SUITE_NAMES`), each at the same place under every
home of its kit, or at its own path where gov keeps it outside the kit's home (TOOL-dFurnishedOrders-41 S8 S9).
Any other `project-owned` file is adopter code and is scanned.

A FILE HITS when it names `unattended-unit.js` and spells the key as an object key, quoted or not, or,
for `checklist`, when it spells the per-pass command, `gotchas.py --for-diff HEAD~1..HEAD`. A comment is no call
site (TOOL-dFurnishedOrders-37 S5): a line opening with `//`, `#`, `/*` or `*` is skipped, and any other is read up to
a `//` or a `#` after a space. Nor is a `case` label or a key whose value opens an object, as a schema property's
does, since a hand-out passes a scalar or a name. A submodule, a symbolic link and a file whose first 8 KiB holds a NUL
are skipped; a tracked file that is not in the work tree, does not read, or is longer than `READ_CAP` is counted
`unreadable` and ends nothing.

Exit 0 no hit or a down, 1 a hit, a refused memory root, kit prefix or target directory, two copies of govkit, or a
target or a kit descriptor that cannot be read, 2 a usage error.
WHAT IT DOES NOT CHECK: a key passed through a variable, a file the target does not track, an adopter's
markdown that tells a run to use the per-pass command, an unrelated object key spelled as a key this step names, with a
scalar value, in a file naming `unattended-unit.js`, which hits though it hands nothing out, a schema property whose
brace opens on the next line, which hits too, a key after a ` #` or a ` //` inside a string on its line, which is
missed, a call an adopter wrote inside a kit's directory,
which on a target read by its receipt is only one in a `*.test.sh` or under a withheld suite's name, the suites
of a receipt kit gov has no descriptor for, which are scanned, a suite an adopter renamed away from `SUITE_NAMES`,
a copy of govkit deeper than two directories, which is read as none, gov's own flat files at its tool root, which are
scanned, or a tracked file the work tree replaced with a link, since the mode is the index's.
"""

import fnmatch
import functools
import importlib.util
import json
import os
import pathlib
import posixpath
import re
import subprocess
import sys
import tomllib

SAY = "retired_dispatch_args"
GOV = pathlib.Path(__file__).resolve().parents[1]
#: The confs that name the memory root, the one that decides first.
CONFS = (".unattended.conf", ".memory-tree.conf")
HARNESS = "unattended-unit.js"
PASS_COMMAND = "gotchas.py --for-diff HEAD~1..HEAD"
#: The most bytes read of one file; a longer call site is counted unreadable.
READ_CAP = 4 * 1024 * 1024
#: The index modes never opened: a symbolic link, which may lead out of the target, and a submodule.
LINK_MODES = ("120000", "160000")
#: What a suite's file is named: a `project-owned` row leaves the scan only under one of these.
SUITE_NAMES = ("*.test.sh", "selftest.py", "test_*.py")
#: Each retired key: what the reader is told to do with a file that still passes it.
REMEDIES = {
    "checklist": "drop the key and the per-pass command; the unit's spec names its bug classes under `### Bug classes`",
    "prebuild": "drop the key; the unit's spec names its bug classes under `### Bug classes`",
}
VERBS = ("up", "down", "witness")
#: The `kit` the deployer writes on a receipt row no kit owns, its `attributes` row's.
DEPLOYER_KIT = "(govkit)"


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


def read_head(path):
    """The file's first `READ_CAP` bytes and one more, so a caller can tell a longer file."""
    with open(path, "rb") as fh:
        return fh.read(READ_CAP + 1)


def read_kit_files(receipt):
    """An adopter's installed kit files, the paths its receipt's `files` rows name; then the receipt itself."""
    doc = json.loads(receipt.read_text(encoding="utf-8"))
    return {str(r["path"]) for r in doc.get("files") or [] if isinstance(r, dict) and r.get("path")}, doc


def derive_rule_homes(gov_root, target, receipt, deploy, roles=None):
    """`{kit id: [home, ...]}` for each kit the receipt's rows name and gov ships: the directories `apply` lands that
    kit's gov home at, by the destination rules `apply` itself evaluates now (TOOL-dFurnishedOrders-43), over the files
    of `roles`, or of every role. A flat entry answers none. No guard is applied: `derive_receipt_homes` holds them.
    A prefix or `kit` the engine refuses raises its Refusal."""
    govkit = load_module("gov_govkit", GOV / "govkit.py")
    descs, homes = govkit.read_shipped_descriptors(gov_root), {}
    named = {str(r["kit"]) for r in receipt.get("files") or [] if isinstance(r, dict) and r.get("kit")}
    for eid in sorted(named & set(descs)):
        desc, found = descs[eid][0], set()
        ctx = govkit.target_context(target, deploy, eid, desc)  # before the flat test, so a flat entry's is graded too
        if desc.get("kind") != "flat":
            under = desc["home"] + "/"
            for row in govkit.resolve_entry(gov_root, desc, ctx)["survivors"]:
                src, dest = row["src"] or "", row["dest"]
                tail = "/" + src[len(under):]
                if src.startswith(under) and not row["miss"] and dest.endswith(tail) and (roles is None or row["role"] in roles):
                    found.add(posixpath.normpath(dest[:-len(tail)]))  # a root install spells a leading `./`
        homes[eid] = sorted(found)
    return homes


def derive_receipt_homes(gov_root, target, receipt, deploy):
    """`{kit id: [home, ...]}` for each kit the receipt's rows name but `DEPLOYER_KIT`: the directories of the target that
    kit's gov home landed at (TOOL-dFurnishedOrders-48 S22). They come from its `engine` and `project-owned` rows, read
    by `source` and `path`, so an older layout answers where it landed. To those `derive_rule_homes` adds its
    `project-owned` image where the kit has no such row, and its whole image is the answer where no row gives a home.
    A flat entry and a kit gov has no descriptor for answer none; the target's root, the kit's own prefix and a
    directory the target does not hold are never homes. A prefix or `kit` the engine refuses raises its Refusal."""
    govkit = load_module("gov_govkit", GOV / "govkit.py")
    descs, tool_root = govkit.read_shipped_descriptors(gov_root), govkit.derive_tool_root(gov_root)
    homes, owned = {}, set()
    for row in receipt.get("files") or []:
        if not isinstance(row, dict) or not row.get("kit") or row["kit"] == DEPLOYER_KIT:
            continue
        eid, role = str(row["kit"]), row.get("role")
        found, desc = homes.setdefault(eid, set()), descs[eid][0] if eid in descs else {"kind": "flat"}
        if desc.get("kind") == "flat" or role not in ("engine", "project-owned"):
            continue
        if role == "project-owned":
            owned.add(eid)
        under = desc["home"] + "/"
        src, path = govkit.resolve_prefix_token(row.get("source") or "", tool_root), str(row.get("path") or "")
        tail = "/" + src[len(under):]
        if src.startswith(under) and path.endswith(tail):
            found.add(posixpath.normpath(path[:-len(tail)]))
    for kits, roles in (({eid for eid in homes if homes[eid]} - owned, ("project-owned",)),
                        ({eid for eid in homes if not homes[eid]}, None)):
        image = derive_rule_homes(gov_root, target, {"files": [{"kit": eid} for eid in kits]}, deploy, roles)
        for eid, found in image.items():
            homes[eid].update(found)
    for eid in sorted(set(homes) & set(descs)):
        ctx = govkit.target_context(target, deploy, eid, descs[eid][0])
        homes[eid] -= {".", posixpath.normpath(ctx["prefix"])}
    return {eid: sorted(h for h in found if (target / h).is_dir()) for eid, found in homes.items()}


def derive_tree_homes(govkit, gov_root, target, manifests, descs):
    """`{kit id: {home, ...}}`: the directories of the target whose `kit.toml`, one of `manifests`, spells the `id` and
    the `home` of a kit of `descs` that is not flat, both homes joined to gov's tool root. The directory's own name
    decides nothing; a `kit.toml` that does not parse or names no such kit answers none (TOOL-dFurnishedOrders-41 S6)."""
    tool_root, homes = govkit.derive_tool_root(gov_root), {}
    for rel in manifests:
        try:
            doc = tomllib.loads(read_head(target / rel).decode("utf-8"))
        except (OSError, ValueError, RecursionError):
            continue
        eid = doc.get("id")
        desc = descs[eid][0] if isinstance(eid, str) and eid in descs else {"kind": "flat"}
        # the two keys alone: the rest of a foreign table may hold any shape
        spelled = govkit.resolve_descriptor_paths({k: doc.get(k) for k in ("home", "home_root_relative")}, tool_root)
        if desc.get("kind") != "flat" and spelled["home"] == desc["home"]:
            homes.setdefault(eid, set()).add(posixpath.dirname(rel))
    return homes


def derive_withheld_suites(govkit, gov_root, homes, descs):
    """The target's paths of the suites `apply` withholds: each `project-owned` row of each kit of `homes`, as `govkit.py
    shipped` derives them, whose file is named by `SUITE_NAMES`. One under gov's home of the kit maps to the same place
    under each of the kit's homes here, any other to its own path (TOOL-dFurnishedOrders-41 S8 S9)."""
    withheld = set()
    for eid in sorted(set(homes) & set(descs)):
        desc = descs[eid][0]
        under = (desc.get("home") or "") + "/"
        for row in govkit.resolve_entry(gov_root, desc, govkit.canonical_ctx(eid))["survivors"]:
            src = row["src"] or ""
            if row["role"] != "project-owned" or not any(
                    fnmatch.fnmatchcase(posixpath.basename(src), name) for name in SUITE_NAMES):
                continue
            withheld |= {f"{home}/{src[len(under):]}" for home in homes[eid]} if src.startswith(under) else {src}
    return withheld


def derive_call_sites(target, memory_root):
    """`(call sites, tracked, under the memory root, markdown, kit suites, kit files, rule)`: the target's tracked
    files that may hold a call, sorted, a link and a submodule left out by their mode, then how many files it tracks, how
    many each subtraction took, and the rule that named the kit files. A file is counted once, by the first subtraction
    in that order that takes it. ValueError where the target is not its repository's top level."""

    def run_git(*args):
        """One git read of the target, its stdout as text; OSError carrying git's own words where it fails."""
        out = subprocess.run(["git", *args], cwd=str(target), capture_output=True, timeout=60)
        if out.returncode != 0:
            raise OSError("git %s exited %d: %s" % (args[0], out.returncode, out.stderr.decode("utf-8", "replace").strip()))
        return out.stdout.decode("utf-8", "surrogateescape")

    top = run_git("rev-parse", "--show-toplevel").removesuffix("\n")
    if not os.path.samefile(top, target):
        raise ValueError("%s is not the top level of its repository, %s is; name that one" % (target.as_posix(), top))
    rows = [row.split("\t", 1) for row in run_git("ls-files", "-s", "-z").split("\0") if row]
    modes = {path: entry.split(" ", 1)[0] for entry, path in rows}   # a conflicted path has a row per stage
    tracked = sorted(modes)
    # gov's own module, never the target's; one that does not load raises, so no scan runs on a guess
    govkit = load_module("gov_govkit", GOV / "govkit.py")
    receipt, kit_files, homes, descs, withheld = target / ".governance" / "install.json", set(), {}, {}, set()
    manifests = [p for p in tracked if p.endswith("/kit.toml")]  # a root `kit.toml` homes nothing
    try:
        tool_root = govkit.derive_tool_root(target, tracked=True)
        by_receipt = tool_root is None and receipt.is_file()
        if by_receipt:
            kit_files, doc = read_kit_files(receipt)
        if kit_files or manifests:  # a target holding neither never needs gov's registry to resolve
            gov_root = govkit.repo_root()
            descs = govkit.read_shipped_descriptors(gov_root)
            homes = derive_tree_homes(govkit, gov_root, target, [p for p in manifests if modes[p] not in LINK_MODES], descs)
            if kit_files:
                answers = (target / ".governance" / "deploy.toml").is_file()
                deploy = govkit.load_deploy(target) if answers else {"prefix": doc.get("prefix")}
                for eid, found in derive_receipt_homes(gov_root, target, doc, deploy).items():
                    homes.setdefault(eid, set()).update(found)
            withheld = derive_withheld_suites(govkit, gov_root, homes, descs)
    except govkit.Refusal as e:
        raise ValueError(e) from e
    suite_homes = tuple(sorted(home + "/" for found in homes.values() for home in found))
    if tool_root is not None:
        base = tool_root + "/" if tool_root else ""
        kit_dirs = (base + GOV.name + "/", *(p[:-len("kit.toml")] for p in manifests
                                             if p.startswith(base) and p != base + "kit.toml"))
        rule = "kit source %s/" % (tool_root or ".")
    elif by_receipt:
        kit_dirs, rule = (), "receipt" + "".join("; no gov descriptor: " + eid for eid in sorted(set(homes) - set(descs)))
    else:
        kit_dirs, rule = suite_homes, "kit.toml homes"
    sites, records, markdown, suites, kits = [], 0, 0, 0, 0
    for rel in tracked:
        if rel.startswith(memory_root + "/"):
            records += 1
        elif rel.endswith(".md"):
            markdown += 1
        elif rel in withheld or rel.endswith(".test.sh") and rel.startswith(suite_homes):
            suites += 1
        elif rel in kit_files or rel.startswith(kit_dirs):
            kits += 1
        elif modes[rel] not in LINK_MODES:
            sites.append(rel)
    return sites, len(tracked), records, markdown, suites, kits, rule


def scan_retired_args(target, key, sites):
    """`(hits, unreadable)`: `(path, line number, why)` of the first hit of each of the target's call sites, and how many of
    them are not in the work tree, do not read or run past `READ_CAP`. The module docstring says what is no hit."""
    spelled = r"[\"']?%s[\"']?\s*:" % re.escape(key)
    label, passes = re.compile(r"\bcase\s+" + spelled), re.compile(r"(?:^|[^A-Za-z0-9_$])" + spelled + r"(?!\s*\{)")
    hits, unreadable = [], 0
    for rel in sites:
        try:
            data = read_head(target / rel)
        except OSError:
            unreadable += 1
            continue
        if b"\0" in data[:8192]:
            continue
        if len(data) > READ_CAP:
            unreadable += 1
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
    for name in [n for n in os.environ if n.startswith("GIT_")]:
        del os.environ[name]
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
