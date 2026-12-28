#!/usr/bin/env python3
"""breaker.py — the refusal breaker (TOOL-dWellOiledMachine-49): every refusal journaled with its rule, and one
rule's repeats ending the act with a typed refusal return.

    python breaker.py refusal --pack <p> --rule <r> --actor <a> --remedy <m> [--session <id>]
    python breaker.py fixture [--case <name>] [--plant <break>]     AC1-AC5 over scratch clones

THE LINE (S2, S3). `refusal` writes one `class=refusal` runtime journal line, `act=<GOV_ACT>` where the environment
names an act, else `session=<id>` from `--session` or `CLAUDE_CODE_SESSION_ID`, and `rule=<pack>/<rule>` and
`actor=<a>`. The dispatcher runs it once per refusal it emits; `.githooks/pre-commit`, `commit-msg` and
`pre-rebase` run it once per rule at their refusing exit, `--pack git:<hook>`. With neither an act nor a session it
writes nothing and exits 0, so a commit typed at a terminal is refused exactly as before.

THE BREAKER (S1, S4), under an act only: the count is the act's `refusal` lines carrying this `rule`, this one
included, read through `read_journal`. At `runtime.refusal-repeats` (the policy kit's `get`, a refusal taking the
catalogue default 3 with one `breaker — NOTE` line), or at the first refusal whose actor is not `self`, it writes the
typed refusal return to `<git-common-dir>/gov/breaker/<act>.json`, one `breaker-open` line, prints
`breaker — open · <act> · rule <pack>/<rule> · <n> of <limit> · actor <a>` and exits 3. The breaker pack's own
rule, `breaker/breaker-open`, is journaled and never counted, and an act whose return is already written keeps it:
the act ended under its first rule. An owner session, with no act, is journaled and never broken.

Exit 0 written or nothing to write, 3 the breaker opened, 2 not recorded: `breaker — not recorded · <why>` on
stderr, and the refusal that called it stands.

WHAT IT DOES NOT CHECK: that the rule names a declared row, which the dispatcher already graded; another node's
journal; a refusal no dispatcher or git hook emits, such as a failed pack under `runtime.hook-failure` `closed`.
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import act as act_mod  # noqa: E402  ACT_RE, the act id's grammar
import journal  # noqa: E402  the runtime journal and the git common dir it resolves
import owner_items  # noqa: E402  run_kit_verb, a sibling kit's verb as a bounded process

SAY = "breaker"
LIMIT_KEY = "runtime.refusal-repeats"
LIMIT_DEFAULT = 3            # the policy kit's catalogue default, taken where `get` refuses
OWN_RULE = "breaker/breaker-open"   # the breaker pack's own refusal, journaled and never counted


def derive_refusal_limit(repo) -> int:
    """`runtime.refusal-repeats` through the policy kit's `get` as a bounded process; a refusal, or a value that is
    no count, reads the catalogue default 3, its NOTE line printed."""
    try:
        rc, out, err = owner_items.run_kit_verb("policy", "policy.py", ["get", LIMIT_KEY], repo)
    except owner_items.Refused as exc:
        rc, out, err = 2, "", str(exc)
    if rc == 0 and out.strip().isdigit() and int(out.strip()) >= 1:
        return int(out.strip())
    why = owner_items.read_last_line(err or out, f"exit {rc}")
    print(f"{SAY} — NOTE · {LIMIT_KEY} unreadable, read {LIMIT_DEFAULT} · {why}"[:400], flush=True)
    return LIMIT_DEFAULT


def derive_refusal_count(act, rule, repo) -> int:
    """The act's `refusal` journal lines carrying `rule`, read through `read_journal`."""
    path = journal.resolve_journal_root(repo) / journal.PRODUCER_FILES["runtime"]
    return sum(1 for ln in journal.read_journal(path).lines
               if ln.fields.get("class") == "refusal" and ln.fields.get("act") == act and ln.fields.get("rule") == rule)


def resolve_return_path(act, repo) -> pathlib.Path:
    return journal.resolve_journal_root(repo).parent / "gov" / "breaker" / f"{act}.json"


def write_breaker_return(act, rule, remedy, actor, count, repo) -> pathlib.Path:
    """The typed refusal return, TOOL-dBoundRoles-26 S1's arm and `breaker`, `count`, written whole by one rename."""
    path = resolve_return_path(act, repo)
    path.parent.mkdir(parents=True, exist_ok=True)
    body = json.dumps({"outcome": "refused", "rule": rule, "remedy": remedy, "actor": actor, "breaker": "open",
                       "count": count}, ensure_ascii=False)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=path.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(body + "\n")
        os.replace(tmp, path)
    except BaseException:
        pathlib.Path(tmp).unlink(missing_ok=True)
        raise
    return path


def write_refusal_line(act, session, pack, rule, actor, remedy="", repo=".") -> int:
    """S2-S4: one `refusal` line, then the breaker under an act. -> the exit status the module docstring states."""
    scope = {"act": act} if act else {"session": session} if session else None
    if scope is None:
        return 0
    key = f"{pack}/{rule}"
    try:
        journal.write_journal_line("refusal", {**scope, "rule": key, "actor": actor}, repo)
        if not act or key == OWN_RULE or resolve_return_path(act, repo).exists():
            return 0
        count = derive_refusal_count(act, key, repo)
        limit = derive_refusal_limit(repo)
        if actor == "self" and count < limit:
            return 0
        write_breaker_return(act, key, remedy, actor, count, repo)
        journal.write_journal_line("breaker-open", {"act": act, "rule": key, "actor": actor, "count": count}, repo)
    except (OSError, ValueError) as exc:
        print(f"{SAY} — not recorded · {exc}"[:400], file=sys.stderr, flush=True)
        return 2
    print(f"{SAY} — open · {act} · rule {key} · {count} of {limit} · actor {actor}", flush=True)
    return 3


# ------------------------------------------------------------------------------------------ the fixture
# A scratch clone under the temp dir holding copies of this kit and the policy kit, a planted pack `fx-guard` on
# `Write|Edit` refusing `locked.txt` under `locked-file` (actor self) and `owner.txt` under `owner-file` (actor
# owner), and the pack table with the `breaker` pack registered first. Every call runs the copied dispatcher.
ACT = "act-0123456789ab"
REMEDY = "write the change to src/open.txt"
CALL_BOUND_S = 120           # one dispatcher, git or hook run
FX_GUARD = r"""let s = ""; process.stdin.on("data", (d) => (s += d)).on("end", () => {
  const f = String(((JSON.parse(s).tool_input) || {}).file_path || "").split(/[\\/]/).pop();
  const rule = f === "locked.txt" ? "locked-file" : f === "owner.txt" ? "owner-file" : "";
  if (!rule) process.exit(0);
  process.stderr.write("BLOCKED by fx-guard: " + f + " is locked\nrule — " + rule + "\n");
  process.exit(2);
});
"""
# Each case's planted break, the arm's red: the count keyed on the call itself, so a rephrased call never trips it,
# a gate pack that reads no return, and a fragment whose `needs-env` names a variable nothing sets, so the dispatcher
# never starts the breaker pack: under either of the last two a call passes after the trip.
PLANTS = {"input-key": ("breaker.py", 'and ln.fields.get("rule") == rule)', 'and ln.fields.get("rule") == rule and False) + 1'),
          "no-marker": ("breaker-gate.js", "const text = readBreakerReturn(", "const text = null && readBreakerReturn("),
          "wrong-env": ("breaker-gate.fragment.json", '"needs-env": "GOV_ACT"', '"needs-env": "GOV_ATC"')}


def build_world(plant=None) -> pathlib.Path:
    """A scratch clone at <temp>/brk*/r: the two kits under its tool root `k`, the packs and the table, committed."""
    top = pathlib.Path(tempfile.mkdtemp(prefix="brk"))
    root = top / "r"
    policy = owner_items.launch.resolve_kit_dir("policy", "policy.py", HERE)
    kits = root / "k"
    shutil.copytree(HERE, kits / HERE.name, ignore=shutil.ignore_patterns("__pycache__", "fixtures"))
    shutil.copytree(policy, kits / policy.name, ignore=shutil.ignore_patterns("__pycache__"))
    if plant:
        name, old, new = PLANTS[plant]
        f = kits / HERE.name / name
        text = f.read_text(encoding="utf-8")
        if old not in text:
            raise RuntimeError(f"the plant {plant} found nothing to break in {name}")
        f.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")
    (root / "packs").mkdir()
    (root / "packs" / "fx-guard.js").write_text(FX_GUARD, encoding="utf-8", newline="\n")
    frag = json.loads((kits / HERE.name / "breaker-gate.fragment.json").read_text(encoding="utf-8"))  # the copy, planted
    rel = f"k/{HERE.name}"

    def build_row(name, matcher, script, refusal):
        return {"name": name, "matcher": matcher, "command": f'node "${{CLAUDE_PROJECT_DIR}}/{script}"',
                "owner": "fixture", "class": "refuse", "failure": "closed", "budget-ms": 30000, "key": "none",
                "refusal": refusal}
    breaker_row = build_row(frag["name"], frag["matcher"], f"{rel}/{frag['marker']}", frag["refusal"])
    if "needs-env" in frag:
        breaker_row["needs-env"] = frag["needs-env"]
    table = {"schema": 1, "events": {"PreToolUse": [
        breaker_row,
        build_row("fx-guard", "Write|Edit", "packs/fx-guard.js",
                  [{"rule": "locked-file", "remedy": REMEDY, "actor": "self",
                    "remedy-call": {"tool": "Write", "input": {"file_path": "src/open.txt"}}},
                   {"rule": "owner-file", "remedy": "ask the owner to unlock owner.txt", "actor": "owner"}])]}}
    (root / ".claude").mkdir()
    (root / ".claude" / "hook-packs.json").write_text(json.dumps(table, indent=2) + "\n", encoding="utf-8", newline="\n")
    run_git(root.parent, "init", "-q", "-b", "main", str(root))
    run_git(root, "add", "-A")
    run_git(root, "commit", "-q", "--no-verify", "-m", "world")
    return root


def run_git(cwd, *args, env=None):
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "core.autocrlf=false", *args],
                          cwd=cwd, env=env or build_env(), capture_output=True, text=True, encoding="utf-8",
                          errors="replace", timeout=CALL_BOUND_S)


def build_env(act=None, session=None):
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("GIT_", "GOV_")) and k != "CLAUDE_CODE_SESSION_ID"}
    if act:
        env["GOV_ACT"] = act
    if session:
        env["CLAUDE_CODE_SESSION_ID"] = session
    return env


def run_dispatch(root, tool, tool_input, act=ACT, session="s-fx"):
    payload = {"session_id": session, "cwd": str(root), "hook_event_name": "PreToolUse", "tool_name": tool,
               "tool_input": tool_input}
    env = dict(build_env(act), CLAUDE_PROJECT_DIR=str(root))
    return subprocess.run(["node", str(root / "k" / HERE.name / "dispatch.js"), "PreToolUse"],
                          input=json.dumps(payload), cwd=root, env=env, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=CALL_BOUND_S)


def read_lines(root, cls, **keys):
    path = journal.resolve_journal_root(root) / journal.PRODUCER_FILES["runtime"]
    return [ln.fields for ln in journal.read_journal(path).lines
            if ln.fields.get("class") == cls and all(ln.fields.get(k) == v for k, v in keys.items())]


def run_case_journal(root, _plant):
    """AC1: a refused write under an act journals act, rule and actor; with no act, the session."""
    p = run_dispatch(root, "Write", {"file_path": str(root / "locked.txt"), "content": "a"})
    got = read_lines(root, "refusal", act=ACT, rule="fx-guard/locked-file", actor="self")
    out = [("AC1 under GOV_ACT the refusal journals one line carrying act, rule and actor",
            p.returncode == 2 and len(got) == 1, (p.returncode, p.stderr[-300:], got))]
    p = run_dispatch(root, "Write", {"file_path": str(root / "locked.txt"), "content": "a"}, act=None, session="s-own")
    got = read_lines(root, "refusal", session="s-own", rule="fx-guard/locked-file")
    out.append(("AC1 with GOV_ACT unset the line carries session= instead, and no act",
                p.returncode == 2 and len(got) == 1 and "act" not in got[0], (p.returncode, got)))
    return out


def run_case_git_hook(root, _plant):
    """AC2: a planted pre-commit gate refusing under an act journals `git:pre-commit/<gate>`; a terminal commit is
    refused and journals nothing."""
    top = run_git(HERE, "rev-parse", "--show-toplevel").stdout.strip()
    hook = pathlib.Path(top) / ".githooks" / "pre-commit" if top else None
    lib = owner_items.launch.resolve_kit_dir("lib", "resolve-python.sh", HERE)
    if not hook or not hook.is_file():
        return [("AC2 skipped: this repository tracks no .githooks/pre-commit to plant", False, top)]
    (root / ".githooks").mkdir()
    shutil.copy(hook, root / ".githooks" / "pre-commit")
    (root / ".githooks" / "gate-env.sh").write_text("GOV_KITROOT=k\n", encoding="utf-8", newline="\n")
    shutil.copytree(lib, root / "k" / lib.name, ignore=shutil.ignore_patterns("__pycache__", "*.test.sh"))
    (root / "fx").mkdir()
    (root / "fx" / "fx-gate.sh").write_text("echo fx-gate refuses\nexit 1\n", encoding="utf-8", newline="\n")
    (root / ".governance").mkdir(exist_ok=True)
    hyg_kit = "memory-tree"  # the kit as a VALUE, so the receipt row names the hygiene gate unspelled (install-prefix)
    (root / ".governance" / "install.json").write_text(json.dumps(
        {"files": [{"path": "fx/fx-gate.sh", "source": f"{hyg_kit}/check-memory-hygiene.sh"}]}, indent=2) + "\n",
        encoding="utf-8", newline="\n")
    run_git(root, "add", "-A")
    run_git(root, "commit", "-q", "--no-verify", "-m", "hooks")
    run_git(root, "config", "core.hooksPath", ".githooks")
    (root / "memory").mkdir()
    (root / "memory" / "x.md").write_text("x\n", encoding="utf-8", newline="\n")
    run_git(root, "add", "memory/x.md")
    env = dict(build_env(ACT), GOV_DEFAULT_BRANCH="main")
    p = run_git(root, "commit", "-q", "-m", "planted", env=env)
    got = read_lines(root, "refusal", act=ACT, rule="git:pre-commit/fx-gate", actor="self")
    out = [("AC2 under GOV_ACT the planted gate's refusal journals one rule=git:pre-commit/fx-gate line",
            p.returncode != 0 and len(got) == 1, (p.returncode, (p.stdout + p.stderr)[-400:], got))]
    before = len(read_lines(root, "refusal"))
    p = run_git(root, "commit", "-q", "-m", "planted", env=dict(build_env(), GOV_DEFAULT_BRANCH="main"))
    out.append(("AC2 with neither GOV_ACT nor CLAUDE_CODE_SESSION_ID the commit is refused and no line is written",
                p.returncode != 0 and len(read_lines(root, "refusal")) == before, (p.returncode, before)))
    return out


def run_case_trip(root, _plant):
    """AC3, AC4: three calls refused by one rule, each of another shape, trip the breaker at the third; the act's next
    call is refused by the breaker pack, and its refusal is journaled and never counted."""
    locked = str(root / "locked.txt")
    calls = [("Write", {"file_path": locked, "content": "one"}), ("Write", {"file_path": locked, "content": "two"}),
             ("Edit", {"file_path": locked, "old_string": "a", "new_string": "b"})]
    got = [run_dispatch(root, tool, args) for tool, args in calls]
    said = [[ln for ln in p.stderr.splitlines() if ln.startswith(f"{SAY} — ")] for p in got]
    marker = resolve_return_path(ACT, root)
    want = f"{SAY} — open · {ACT} · rule fx-guard/locked-file · 3 of 3 · actor self"
    out = [("AC3 the third call's breaker prints the open line and the act's return exists; the first two print none",
            said[0] == [] and said[1] == [] and want in said[2] and marker.is_file(), (said, marker.is_file()))]
    p = run_dispatch(root, "Bash", {"command": "git status"})
    try:
        ret = json.loads(p.stderr[p.stderr.index("{"):p.stderr.index("}") + 1])
    except ValueError:
        ret = {}
    counted = read_lines(root, "refusal", act=ACT, rule="fx-guard/locked-file")
    own = read_lines(root, "refusal", act=ACT, rule=OWN_RULE)
    out.append(("AC4 the act's Bash call is refused BLOCKED by breaker, the reason carrying the typed return",
                p.returncode == 2 and p.stderr.startswith("BLOCKED by breaker:")
                and (ret.get("outcome"), ret.get("actor"), ret.get("breaker")) == ("refused", "self", "open"),
                (p.returncode, p.stderr[-500:])))
    out.append(("AC4 runtime.log gains a breaker/breaker-open line and the fx-guard/locked-file count stays 3",
                len(own) == 1 and len(counted) == 3, (len(own), len(counted))))
    return out


def run_case_actor(root, _plant):
    """AC5: a refusal whose actor is not self opens at once; under the strict preset the breaker opens at two."""
    p = run_dispatch(root, "Write", {"file_path": str(root / "owner.txt"), "content": "a"})
    out = [("AC5 a rule with actor owner refusing once prints 1 of 3 · actor owner and opens",
            f"rule fx-guard/owner-file · 1 of 3 · actor owner" in p.stderr and resolve_return_path(ACT, root).is_file(),
            p.stderr[-400:])]
    (root / ".governance").mkdir(exist_ok=True)
    (root / ".governance" / "policy.toml").write_text('preset = "strict"\n', encoding="utf-8", newline="\n")
    run_git(root, "add", "-A")
    run_git(root, "commit", "-q", "--no-verify", "-m", "strict")
    act = "act-0123456789ac"
    got = [run_dispatch(root, "Write", {"file_path": str(root / "locked.txt"), "content": c}, act=act) for c in "ab"]
    out.append(("AC5 under preset strict the fx-guard breaker opens at the second refusal, 2 of 2",
                f"{SAY} — open" not in got[0].stderr
                and f"{SAY} — open · {act} · rule fx-guard/locked-file · 2 of 2 · actor self" in got[1].stderr,
                [g.stderr[-300:] for g in got]))
    return out


CASE_RUNS = {"journal": run_case_journal, "git-hook": run_case_git_hook, "trip": run_case_trip,  # census: kept alias-compare homonym: a fixture case name
             "actor": run_case_actor}


def run_fixture(name=None, plant=None) -> int:
    """Each case over a fresh scratch clone: one `breaker: ok|FAIL · <case> · <check>` line per check."""
    bad = 0
    for case_name in [name] if name else list(CASE_RUNS):
        root = None
        try:
            root = build_world(plant)
            results = CASE_RUNS[case_name](root, plant)
        except Exception as exc:  # noqa: BLE001 — a case that raised is a failed case, named
            results = [(f"{case_name} ran", False, f"{type(exc).__name__}: {exc}")]
        finally:
            if root is not None:
                shutil.rmtree(root.parent, onexc=lambda f, p, _e: (os.chmod(p, 0o700), f(p)))
        for check, ok, got in results:
            bad += not ok
            print(f"{SAY}: {'ok' if ok else 'FAIL'} · {case_name} · {check}{'' if ok else ' · %s' % (got,)}", flush=True)
    print(f"{SAY}: {'FAIL' if bad else 'PASS'} — {bad} failed")
    return 1 if bad else 0


def main(argv) -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")
    ap = argparse.ArgumentParser(prog="breaker.py")
    sub = ap.add_subparsers(dest="verb", required=True)
    r = sub.add_parser("refusal", help="journal one refusal and, under an act, run the breaker")
    for flag in ("--pack", "--rule", "--actor", "--remedy"):
        r.add_argument(flag, required=True)
    r.add_argument("--session", default=None)
    f = sub.add_parser("fixture", help="AC1-AC5 over scratch clones")
    f.add_argument("--case", choices=sorted(CASE_RUNS), default=None)
    f.add_argument("--plant", choices=sorted(PLANTS), default=None)
    args = ap.parse_args(argv)
    if args.verb == "fixture":
        return run_fixture(args.case, args.plant)
    act = os.environ.get("GOV_ACT", "")
    act = act if act_mod.ACT_RE.fullmatch(act) else ""
    session = args.session or os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    return write_refusal_line(act, session, args.pack, args.rule, args.actor, args.remedy, ".")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
