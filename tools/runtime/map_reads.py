#!/usr/bin/env python3
"""map_reads.py — the journal's count of map reads outside a slice (TOOL-dWellOiledMachine-24).

A MAP READ is a shell call running `gov map`, or its stand-in `gov_map.py`, by a role (§8 F1). The
`map-reads` pack, `map-reads.js` beside this file, sees every such call at PostToolUse and runs `record`
for a payload that carries an `agent_type`; a main loop's or an owner's call carries none and is no
role act.

    python map_reads.py record --role <role> --session <id> [--act <id>]
        judges the role against `memory.project-map` and, outside its slice, writes ONE
        `map-read-outside-slice` journal line: session, act where given, role and slice=<value>,
        never the command's text. Inside it writes nothing. Exit 0 on every path, the record
        class's rule: a refused write is one stderr line.
    python map_reads.py count [--since <utc>] [--role <role>]
        `map reads outside a slice — <n> · <role> <k> · …`, roles by count then name, or `— 0`.
    python map_reads.py --fixture [--plant <case>]
        AC1 to AC4 over scratch repositories under the host temp directory, every case or one.

THE SLICE. `memory.project-map` is read by `policy.py get` (the policy kit found by the inline
resolver); a refused read takes the catalogue default `structural-roles` with one stderr line. Each
role's `writes` is read as JSON data from the roles index `.claude/roles.json`. `every-role` puts the
map in every named role's slice, `owner-only` in none, `structural-roles` in each whose `writes` is not
`product`. A role the index does not name reads outside: deny by default.

WHAT IT DOES NOT CHECK: a map command spelled through a variable or a script, which `MAP_CALL_RE`
cannot see; a Read of the codebase map's files (§8 F1). Until TOOL-dTotalRecall-14's map command lands,
no live call matches, so the count reads 0 for want of a call, not of a read (§8 F4).
"""
from __future__ import annotations

import argparse
import collections
import datetime
import json
import os
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from journal import (PRODUCER, PRODUCER_FILES, read_journal, resolve_journal_root,  # noqa: E402
                     resolve_kit_dir, write_journal_line)

SAY = "map-reads"
KEY = "memory.project-map"
SLICE_DEFAULT = "structural-roles"   # the catalogue's default, taken when the read is refused
LINE_CLASS = "map-read-outside-slice"
ROLE_INDEX = pathlib.Path(".claude") / "roles.json"   # the roles kit's render_agents.INDEX_REL, read as data
GET_BOUND = 2   # seconds: the pack's budget-ms is 3000, and a slow read takes the default rather than overrun
COUNT_HEAD = "map reads outside a slice — "


def read_map_slice(root):
    """-> `memory.project-map` in the repository at `root`, or the default with one stderr line naming why."""
    try:
        kit = resolve_kit_dir("policy", "policy.py", HERE)
        p = subprocess.run([sys.executable, str(kit / "policy.py"), "get", KEY], cwd=root, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=GET_BOUND)
        if p.returncode == 0 and p.stdout.strip():
            return p.stdout.strip()
        why = ((p.stderr or "").strip().splitlines() or ["policy.py get exited %d" % p.returncode])[-1]
    except (LookupError, OSError, subprocess.TimeoutExpired) as exc:
        why = str(exc)
    print("%s — %s read refused · %s · %s applies" % (SAY, KEY, why[:200], SLICE_DEFAULT), file=sys.stderr)
    return SLICE_DEFAULT


def read_role_writes(root):
    """-> {role: writes} from the roles index at `root`; an absent or unparsable index names no role."""
    try:
        roles = json.loads((pathlib.Path(root) / ROLE_INDEX).read_text(encoding="utf-8")).get("roles")
    except (OSError, ValueError, AttributeError):
        return {}
    if not isinstance(roles, dict):
        return {}
    return {name: row["writes"] for name, row in roles.items()
            if isinstance(row, dict) and isinstance(row.get("writes"), str)}


def check_map_in_slice(role, value, roles):
    """True when `role` has the project map in its slice under `memory.project-map` = `value`."""
    # ponytail: the roles' `writes` stand in for the work order's `map` slot until cl-dClosedLoop-0203
    # (dFurnishedOrders) lands it and names the roles; then this reads the slot instead (§8 F2).
    if role not in roles:
        return False
    if value == "every-role":
        return True
    if value == "structural-roles":
        return roles[role] != "product"
    return False


def write_map_read(root, role, session, act=None):
    """S3: one line when `role` reads outside its slice. -> the line written, or None. Never raises."""
    try:
        value = read_map_slice(root)
        if check_map_in_slice(role, value, read_role_writes(root)):
            return None
        fields = {"session": session, **({"act": act} if act else {}), "role": role, "slice": value}
        return write_journal_line(LINE_CLASS, fields, root)
    except (OSError, ValueError) as exc:
        print("%s — not recorded · %s" % (SAY, exc), file=sys.stderr)
        return None


def measure_map_reads(journal, since=None, role=None):
    """S4: -> (n, [(role, k)]) over the `map-read-outside-slice` lines of the producer file `journal`, read
    through `read_journal` alone, at or after the epoch `since`, of `role` where given; roles by count then
    name. A line `read_journal` refuses is counted on stderr, never in the figure."""
    j = read_journal(journal)
    if j.bad:
        print("journal — unreadable · %s · %d line(s)" % (pathlib.Path(journal).name, j.bad), file=sys.stderr)
    seen = collections.Counter()
    for ln in j.lines:
        f = ln.fields
        if f.get("class") != LINE_CLASS or (role is not None and f.get("role") != role):
            continue
        if since is not None and float(f["t"]) < since:
            continue
        seen[f.get("role", "")] += 1
    return sum(seen.values()), sorted(seen.items(), key=lambda kv: (-kv[1], kv[0]))


def render_map_reads(n, rows):
    return COUNT_HEAD + " · ".join([str(n)] + ["%s %d" % kv for kv in rows])


def parse_utc(text):
    """`2026-12-01` or `2026-12-01T09:30:00Z` -> its epoch, a naive time read as UTC; ValueError otherwise."""
    t = datetime.datetime.fromisoformat(text)
    return (t if t.tzinfo else t.replace(tzinfo=datetime.timezone.utc)).timestamp()


# ------------------------------------------------------------------------------------------ the fixture
CALL = "python gov_map.py"   # the stub call: no map command is in the tree (§8 F4)
#: each case `(policy value, [(agent_type or None, command or bytes)...], lines expected per role)`
CASES = {
    "builder-reads": ("structural-roles", [("gov-builder", CALL)], {"gov-builder": 1}),
    "spec-writer-reads": ("structural-roles", [("gov-spec-writer", CALL)], {}),
    "every-role": ("every-role", [("gov-builder", CALL)], {}),
    "owner-only": ("owner-only", [("gov-spec-writer", CALL)], {"gov-spec-writer": 1}),
    "unknown-role": ("structural-roles", [("stub-role", CALL)], {"stub-role": 1}),
    "three-reads": ("owner-only", [("gov-builder", CALL), ("gov-builder", CALL), ("gov-skeptic", CALL)],
                    {"gov-builder": 2, "gov-skeptic": 1}),
    "main-loop": ("structural-roles", [(None, CALL)], {}),
    "not-map": ("structural-roles", [("gov-builder", "git status")], {}),
    "bad-payload": ("structural-roles", [("gov-builder", b"{not json")], {}),
}


def run_fixture(only=None):
    """Each case in a fresh scratch repository: `map-reads: PASS`, exit 0, or one `FAIL` line per failure,
    exit 1; 2 where no tree above this kit holds a roles index to copy."""
    import tempfile
    from bindings import remove_tree
    from spend import run_fixture_git, write_fixture_files
    bad, seen = [], []

    def check(case, ok, got=""):
        seen.append(case)
        print("%s: %s · %s%s" % (SAY, "ok" if ok else "FAIL", case, "" if ok else " · %s" % (got,)), flush=True)
        if not ok:
            bad.append(case)

    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GOV_", "CLAUDE_"))}
    src = next((d for d in (HERE, *HERE.parents) if (d / ROLE_INDEX).is_file()), None)
    if src is None:
        print("%s: fixture · unarmed · no tree above %s holds %s to copy" % (SAY, HERE.as_posix(), ROLE_INDEX.as_posix()))
        return 2
    top = pathlib.Path(tempfile.mkdtemp(prefix="mr-"))   # a short name: git paths under it stay short on Windows
    try:
        for case in [only] if only else list(CASES):
            value, calls, want = CASES[case]
            repo = top / case
            repo.mkdir()
            run_fixture_git(repo, "init", "-q", "--template=", "-b", "main")
            write_fixture_files(repo, {ROLE_INDEX.as_posix(): (src / ROLE_INDEX).read_text(encoding="utf-8"),
                                       ".governance/policy.toml": '[memory]\nproject-map = "%s"\n' % value})
            if (src / ".claude" / "agents").is_dir():
                shutil.copytree(src / ".claude" / "agents", repo / ".claude" / "agents")
            run_fixture_git(repo, "add", "-A")   # the policy kit reads the policy the default branch commits
            run_fixture_git(repo, "commit", "-q", "-m", "fixture")
            run_env = dict(env, CLAUDE_PROJECT_DIR=str(repo))
            log = resolve_journal_root(repo) / PRODUCER_FILES[PRODUCER]
            if case == "three-reads":
                out = subprocess.run([sys.executable, str(HERE / "map_reads.py"), "count"], cwd=repo, env=run_env,
                                     capture_output=True, text=True, encoding="utf-8", timeout=60).stdout.strip()
                check("AC3 count over an empty journal", out == COUNT_HEAD + "0", out)
            fed = []
            for agent, command in calls:
                payload = command if isinstance(command, bytes) else json.dumps(dict(
                    {"session_id": "fx-%s" % case, "hook_event_name": "PostToolUse", "tool_name": "Bash",
                     "tool_input": {"command": command}}, **({"agent_type": agent} if agent else {}))).encode()
                fed.append(subprocess.run(["node", str(HERE / "map-reads.js")], input=payload, cwd=repo, env=run_env,
                                          capture_output=True, timeout=60))
            n, rows = measure_map_reads(log)
            lines = [ln.fields for ln in read_journal(log).lines if ln.fields.get("class") == LINE_CLASS]
            check("%s the pack exits 0 on every call" % case, all(p.returncode == 0 for p in fed),
                  [(p.returncode, p.stderr[-300:]) for p in fed])
            check("%s writes %s" % (case, " · ".join("%s %d" % kv for kv in sorted(want.items())) or "no line"),
                  dict(rows) == want and n == sum(want.values()), rows)
            check("%s every line carries session, role and slice=%s and no field holding the command" % (case, value),
                  all(f.get("session") == "fx-%s" % case and f.get("role") and f.get("slice") == value
                      and not any("gov_map" in str(v) for v in f.values()) for f in lines), lines)
            if case == "bad-payload":
                err = fed[0].stderr.decode("utf-8", "replace").strip().splitlines()
                check("AC4 a payload that is not JSON exits 0 with one stderr line", len(err) == 1, err)
            if case == "three-reads":
                out = subprocess.run([sys.executable, str(HERE / "map_reads.py"), "count"], cwd=repo, env=run_env,
                                     capture_output=True, text=True, encoding="utf-8", timeout=60).stdout.strip()
                check("AC3 count prints the total, then each role by count", out ==
                      COUNT_HEAD + "3 · gov-builder 2 · gov-skeptic 1", out)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        check("the fixture ran", False, exc)
    finally:
        remove_tree(top)   # git writes its objects read-only, which a bare rmtree cannot remove on Windows
    print("%s: %s — %d case(s) · %d failed" % (SAY, "FAIL" if bad else "PASS", len(seen), len(bad)))
    return 1 if bad else 0


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")
    if argv[:1] == ["--fixture"]:
        only = argv[2] if argv[1:2] == ["--plant"] and len(argv) == 3 and argv[2] in CASES else None
        if argv != ["--fixture"] and only is None:
            print("usage: python map_reads.py --fixture [--plant %s]" % "|".join(CASES), file=sys.stderr)
            return 2
        return run_fixture(only)
    ap = argparse.ArgumentParser(prog="map_reads.py")
    sub = ap.add_subparsers(dest="verb", required=True)
    rec = sub.add_parser("record", help="journal one map read outside the role's slice")
    rec.add_argument("--role", required=True)
    rec.add_argument("--session", default="")
    rec.add_argument("--act", default=None)
    cnt = sub.add_parser("count", help="count the map reads outside a slice, per role")
    cnt.add_argument("--since", type=parse_utc, default=None, metavar="<utc>")
    cnt.add_argument("--role", default=None)
    args = ap.parse_args(argv)
    root = os.getcwd()   # the pack runs this at the project root; `count` reads the clone holding the cwd
    if args.verb == "record":
        write_map_read(root, args.role, args.session, args.act)
        return 0
    try:
        log = resolve_journal_root(root) / PRODUCER_FILES[PRODUCER]
    except ValueError as exc:
        print("%s — refused · %s" % (SAY, exc), file=sys.stderr)
        return 2
    print(render_map_reads(*measure_map_reads(log, args.since, args.role)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
