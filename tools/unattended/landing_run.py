#!/usr/bin/env python3
"""landing_run.py — one fixture run from preflight to LANDED, with no owner turn (TOOL-dSettledFork-6).

    python landing_run.py --fixture [--kits <rev>]

`--fixture` builds a throwaway repository in the system temp directory, a bare `o.git` beside it as
its one remote `fxr`, copies in the kits of `KIT_HOMES` at the tool root the calling repository has, plants one
build `tRun` of one Tier-1 unit `TOOL-tRun-1` and one broken product file, and drives one unattended
run through `STEPS`: the preflight, a delegated decision parked with `--park --pick`, the position read,
the unit dispatched, built and closed, a red fix of a held leg through the scratch-guard hook at a card
reading `item — none` and its record, VERIFYING, the close landing the held leg OWED, the landing through
the fixture's own lander, and `--landed`. Then it reads what the run left: one `pick — ` line per picked
row, and no `handoff`, `hold` or `override` row, no `hold-code` fact and no disposition record.

With no `--kits` the kits are the calling tree's own bytes, tracked and unignored files, so a pass reads
its own uncommitted edits; with `--kits <rev>` they are that commit's, through `git archive`. Nothing else
differs between the two readings, so the base's reading shows each stop where it stood.

A red step does not end the run. One line a step as it ends:

    landing-run: <step> · ok | RED · <what was read>

then one summary line:

    landing-run: LANDED | STOPPED · <green> of <all> steps · first red <step> | none · <n> driver calls · <s> s · kits <the tree | sha>

Exit 0 every step green; 1 any step red; 2 a fixture that could not be staged, with one line naming the
command that failed, and a run whose steps do not match `STEPS`, each once. A red step's line carries the
last line the verb printed, after the first line it printed as `FAILED` or `BLOCKED` where one differs. With `FOREIGN_PREFIX_PROBE=1` it stops after `preflight` and prints
`foreign-prefix-probe: stopped after 1 arm`.

THE COST. One full run an invocation. On a run that meets no red it calls the driver nine times:
preflight, park, dispatch, the phase move, the review, two attestations, the close and landed; beside
those one position read, two hook calls, one record-door call and two lander calls. The rest is git.

WHAT IT DOES NOT CHECK. The real lander, the pre-push hook and the real bar: the stub lander pushes and
the stub bar exits 0, so a landing either would refuse is not seen here. That the planted card and gate
ledger have the shape the kickoff engine and the runner write. The primary landing mode, where
`--landed` writes the phase; this run lands in place. The withheld half of the decision row and the
owner's keys: the fixture has no policy file, so each key has its default. That an agent would choose to
pick: it shows that the verbs let it.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tarfile
import time

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(os.path.abspath(__file__)).parent))

from commit_trailers import build_scratch_dir, resolve_kit_dir, run_git  # noqa: E402 - runner, scratch, sibling
from fix_keeps import scan_bash  # noqa: E402 - the resolve_bash_py block that kit file carries inline


SAY = "landing-run"
#: This kit's own directory name, read from where this file sits, so no kit path is spelled.
OWN_KIT = pathlib.Path(os.path.abspath(__file__)).parent.name
#: The kits a run needs, each a directory under the tool root: a run over these eight resolved every
#: sibling the verbs asked for (PINNED, 2026-12-20, node d, TOOL-dSettledFork-6 section 4).
KIT_HOMES = ("unattended", "loop", "memory-tree", "policy", "hooks", "run-gates", "runlog", "playbook")
#: The steps, in the order `run_landing` takes them; each reports once.
STEPS = ("preflight", "park", "position", "dispatch", "fix-write", "fix-commit", "fix-record", "verifying",
         "close", "landed", "picks", "owner-free")
FX_BUILD = "tRun"
FX_UNIT = "TOOL-tRun-1"
FX_LEG = "the held leg"
FX_SESSION = "00000000-0000-4000-8000-000000000016"   # a UUID, the one shape the runlog kit reads a session by
FX_ITEM = FX_UNIT + " which file name"
FX_PICK = "one.txt"
FX_OWED_PICK = " · pick land with the leg OWED"
FX_PRODUCT = "product/thing.txt"
FX_WORK = "work/one.txt"
FX_SPEC = "memory/builds/tRun/spec/2026-01-01-spec-TOOL-tRun-1.md"
FX_README = "memory/builds/tRun/README.md"
FX_RUN = "memory/builds/tRun/RUN.md"
#: The bound of one child process, in seconds.
TIMEOUT = 300
#: The kinds of a parked row that only an owner's turn writes.
OWNER_KINDS = ("handoff", "hold", "override")
ROW = re.compile(r"^[0-9][0-9-]*T[0-9:]*Z ([a-z-]+) · ")
PICKED_ROW = re.compile(r"^[0-9][0-9-]*T[0-9:]*Z decision · item .* · pick [^·]+$")

#: The stub lander, as the in-place arms of `unattended.test.sh` stub it: `--land` pushes HEAD to `main`,
#: and `--prepare`, `--prepared` and `--carry` answer 0.
FX_LANDER = '''#!/usr/bin/env bash
for a in "$@"; do
  case "$a" in
    --land) git push -q fxr HEAD:main || exit 3 ;;
    --prepare|--prepared|--carry) ;;
  esac
done
exit 0
'''
FX_CONF = '''MEMORY_ROOT=memory
UNITS_REGION_CUTOFF="2026-08-19"
LANDER="bash bin/lander.sh"
LANDER_MODE="in-place"
SELFTESTS_OWED_PATHS=""
BYPASS_BAN="--no-verify"
GATE_CMD="bash bin/bar.sh"
GATE_BOUND="600"
GATE_WALL="21600"
UNIT_STALL_BOUND="1800"
WIRING_CHECK="true"
KEEPALIVE_CREATE="CronCreate"
KEEPALIVE_DELETE="CronDelete"
RESUME_SCHEDULE="off"
RESUME_SCHEDULE_DELAY="1800"
RESUME_SCHEDULE_LIMIT="6"
RESUME_STALE_BOUND="2400"
PHASES_EXTRA=""
DOD_EXTRA=""
RUN_CLAIMS="off"
'''


class LandingRefused(Exception):
    """A fixture that could not be staged: exit 2, naming the command that failed."""


def render_spec(status) -> str:
    """The unit's Tier-1 spec at `status`."""
    return f"""# {FX_UNIT} — the unit

**Status:** {status} · rev-1 · 2026-01-01 · node d · Tier-1 · base 00000000 · streams tooling

## 1. Goal

The unit writes one file.

## 2. Scope (IN)

- **S1** — writes `{FX_WORK}`. Observed by AC1.

## 3. Non-goals (OUT)

none

## 4. Design

One file.

### Files touched (estimate)

`{FX_WORK}`

## 5. Acceptance criteria

- **AC1** — When `{FX_WORK}` is read, it exists.

## 6. Gates

`{FX_LEG}`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-01-01 · initial draft.
"""


def render_readme(status) -> str:
    """The build README, its unit table at `status`."""
    return f"""---
slug: {FX_BUILD}
node: d
opened: 2026-01-01
streams: tooling
roster: TOOL
ids: {FX_UNIT}
---

# {FX_BUILD}

<!-- roster:units -->
| # | Unit |
|---|---|
| 1 | the unit |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 1 unit(s)

<!-- gen:build-units -->
| Unit | Status | Rev | Last change |
|---|---|---|---|
| [{FX_UNIT} — the unit](spec/2026-01-01-spec-{FX_UNIT}.md) | {status} | rev-1 | 2026-01-01 |
<!-- /gen:build-units -->
<!-- /gen:build-index -->
"""


def resolve_kit_source(rev):
    """`(top, prefix, sha)`: the calling repository's toplevel, its tool root as `git rev-parse
    --show-prefix` prints it, and the commit `rev` names, or None for the working tree. An unknown
    revision is a refusal, and only the commit id git answers reaches `git archive`."""
    root = pathlib.Path(os.path.abspath(__file__)).parent.parent
    if not shutil.which("git"):
        raise LandingRefused("git: no git on PATH")
    try:
        top = run_git(root, ["rev-parse", "--show-toplevel"]).decode("utf-8", "replace").strip()
        prefix = run_git(root, ["rev-parse", "--show-prefix"]).decode("utf-8", "replace").strip()
    except OSError as exc:
        raise LandingRefused(f"the tool root {root} is in no git repository: {exc}")
    if rev is None:
        return pathlib.Path(top), prefix, None
    try:
        sha = run_git(top, ["rev-parse", "--verify", "--quiet", "--end-of-options", rev + "^{commit}"])
    except OSError:
        raise LandingRefused(f"--kits {rev}: no commit of this repository answers to that revision")
    return pathlib.Path(top), prefix, sha.decode("ascii", "replace").strip()


def write_kit_files(repo, top, prefix, sha):
    """Each kit of `KIT_HOMES` written into `repo` at `prefix`: the working tree's tracked and unignored
    files where `sha` is None, else that commit's tree by `git archive`."""
    homes = [prefix + h for h in KIT_HOMES]
    if sha is None:
        listed = run_git(top, ["ls-files", "-z", "-c", "-o", "--exclude-standard", "--", *homes])
        for rel in sorted(set(p for p in listed.decode("utf-8", "replace").split("\0") if p)):
            if (top / rel).is_file():
                (repo / rel).parent.mkdir(parents=True, exist_ok=True)
                (repo / rel).write_bytes((top / rel).read_bytes())
        return
    try:
        blob = run_git(top, ["archive", "--format=tar", sha, "--", *homes])
    except OSError as exc:
        raise LandingRefused(f"git archive {sha[:12]} of the kits: {exc}")
    with tarfile.open(fileobj=io.BytesIO(blob)) as tar:
        for member in tar.getmembers():
            if member.isfile():
                (repo / member.name).parent.mkdir(parents=True, exist_ok=True)
                (repo / member.name).write_bytes(tar.extractfile(member).read())


def build_landing_repo(scratch, kits) -> dict:
    """The fixture under `scratch`: a bare `o.git`, a work tree `r` holding the kits, the two confs, a
    two-row leg manifest, the stub bar and lander, and build `tRun`, its `main` pushed and a branch `unit`
    cut. `kits` is `resolve_kit_source`'s answer. The fixture's handles as a dict."""
    top, prefix, sha = kits
    scratch = pathlib.Path(scratch)
    repo, origin, home, hooks = scratch / "r", scratch / "o.git", scratch / "h", scratch / "nh"
    for d in (repo, home, hooks):
        d.mkdir()
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("GIT_", "GATE_", "GOV_")) and "CLAUDE" not in k}
    # a transcript whose newest turn is a keepalive fire, so the `owner-question` door reads the owner away and the
    # run's own `--pick` stands (TOOL-dFurnishedOrders-16)
    turns = home / ".claude" / "projects" / "away" / f"{FX_SESSION}.jsonl"
    turns.parent.mkdir(parents=True)
    turns.write_text("".join(json.dumps(r) + "\n" for r in (
        {"type": "assistant", "uuid": "a1", "timestamp": "2026-01-01T00:00:00.000Z", "message": {
            "id": "m1", "role": "assistant", "content": [{"type": "tool_use", "id": "t1", "name": "CronCreate",
                                                          "input": {"cron": "*/5 * * * *", "prompt": "wake"}}]}},
        {"type": "user", "uuid": "u1", "timestamp": "2026-01-01T00:05:00.000Z",
         "message": {"role": "user", "content": "wake"}})), encoding="utf-8", newline="\n")
    env.update(HOME=str(home), USERPROFILE=str(home), CLAUDE_CODE_SESSION_ID=FX_SESSION,
               CLAUDE_PID="999999999", PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    bash, _tried, refusal = scan_bash()
    if not bash:
        raise LandingRefused(f"bash: {refusal}")
    node = shutil.which("node")
    if not node:
        raise LandingRefused("node: no node on PATH, so the scratch-guard hook cannot run")
    fx = {"scratch": scratch, "repo": repo, "origin": origin, "env": env, "bash": bash, "node": node,
          "kits": repo / prefix, "driver_calls": 0}
    run_fixture_git(fx, "init", "-q", "--bare", "--template=", str(origin), cwd=scratch)
    run_fixture_git(fx, "symbolic-ref", "HEAD", "refs/heads/main", cwd=origin)
    run_fixture_git(fx, "init", "-q", "--template=", "-b", "main", ".")
    for key, value in (("user.email", "fx@example.invalid"), ("user.name", "fx"), ("core.autocrlf", "false"),
                       ("commit.gpgsign", "false"), ("tag.gpgsign", "false"), ("core.hooksPath", str(hooks))):
        run_fixture_git(fx, "config", key, value)
    run_fixture_git(fx, "remote", "add", "fxr", str(origin))
    write_kit_files(repo, top, prefix, sha)
    files = {
        ".memory-tree.conf": 'MEMORY_ROOT=memory\nFAMILIES="tool:TOOL"\nLEG_MANIFEST="legs.json"\nROUTED_PATHS="product/"\n',
        "legs.json": json.dumps([{"name": FX_LEG, "chunk": "selftests"}, {"name": "the bar leg", "chunk": "records"}]) + "\n",
        ".unattended.conf": FX_CONF,
        "memory/guides/BUILD-METHOD.md": "# build method\n",
        FX_README: render_readme("INPROGRESS"),
        FX_SPEC: render_spec("INPROGRESS"),
        FX_PRODUCT: "broken\n",
        "bin/bar.sh": "#!/usr/bin/env bash\necho bar-stub ran\nexit 0\n",
        "bin/lander.sh": FX_LANDER,
    }
    for rel, text in files.items():
        write_fixture_file(fx, rel, text)
    exclude = repo / ".git" / "info" / "exclude"
    exclude.parent.mkdir(parents=True, exist_ok=True)
    exclude.write_text("__pycache__/\n.claude/\n", encoding="utf-8")
    fx["base"] = write_fixture_commit(fx, "fixture")
    run_fixture_git(fx, "push", "-q", "fxr", "main")
    run_fixture_git(fx, "fetch", "-q", "fxr")
    run_fixture_git(fx, "checkout", "-q", "-b", "unit")
    return fx


def run_child(fx, argv, cwd=None, stdin=None):
    """`(rc, output)` of one child in the fixture's cleaned environment, bounded by `TIMEOUT`; a child that
    does not return answers rc 124. Its stdout and stderr go to one file in the scratch directory, never
    to a pipe, so a descendant still holding the output open cannot keep the bound from returning."""
    sink = fx["scratch"] / "child.out"
    with open(sink, "wb") as fh:
        try:
            rc = subprocess.run([str(a) for a in argv], cwd=str(cwd or fx["repo"]), env=fx["env"], input=stdin,
                                stdout=fh, stderr=subprocess.STDOUT, timeout=TIMEOUT).returncode
        except subprocess.TimeoutExpired:
            rc = 124
        except OSError as exc:
            return 127, str(exc)
    out = sink.read_bytes().decode("utf-8", "replace").replace("\r", "")
    return rc, out + (f"\ndid not return within {TIMEOUT} s" if rc == 124 else "")


def run_fixture_git(fx, *argv, cwd=None) -> str:
    """One git call of the staging; a failure is a refusal naming it."""
    rc, out = run_child(fx, ["git", *argv], cwd=cwd)
    if rc:
        raise LandingRefused(f"git {' '.join(argv)} exited {rc}: {read_last_line(out)}")
    return out.strip()


def run_staging(fx, argv, what):
    """One staging command that is no step: a failure is a refusal naming `what`."""
    rc, out = run_child(fx, argv)
    if rc:
        raise LandingRefused(f"{what} exited {rc}: {read_last_line(out)}")
    return out


def write_fixture_file(fx, rel, text):
    """`text` written LF at `rel` under the fixture's work tree."""
    dst = fx["repo"] / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(text.encode("utf-8"))


def write_fixture_commit(fx, message) -> str:
    """Every change of the work tree committed with `message`; the new HEAD."""
    run_fixture_git(fx, "add", "-A")
    run_fixture_git(fx, "commit", "-q", "--allow-empty", "-m", message)
    return run_fixture_git(fx, "rev-parse", "HEAD")


def resolve_sibling_file(fx, home, anchor):
    """The fixture's `<anchor>` in the kit `<home>`, found from this kit's copy as `resolve_kit_dir` finds a sibling."""
    return resolve_kit_dir(home, anchor, fx["kits"] / OWN_KIT) / anchor


def run_driver_verb(fx, *argv):
    """`(rc, output)` of one call of the fixture's unattended driver, counted."""
    fx["driver_calls"] += 1
    return run_child(fx, [fx["bash"], fx["kits"] / OWN_KIT / "unattended.sh", *argv])


def run_hook_call(fx, tool, tool_input):
    """`(rc, output)` of the fixture's scratch-guard hook fed one PreToolUse payload."""
    payload = json.dumps({"session_id": FX_SESSION, "tool_name": tool, "cwd": str(fx["repo"]),
                          "hook_event_name": "PreToolUse", "tool_input": tool_input})
    return run_child(fx, [fx["node"], resolve_sibling_file(fx, "hooks", "scratch-guard.js")], stdin=payload.encode("utf-8"))


def read_last_line(out) -> str:
    """The last non-blank line of `out`, or `(nothing printed)`."""
    lines = [ln.strip() for ln in out.splitlines() if ln.strip()]
    return lines[-1] if lines else "(nothing printed)"


def read_red_line(rc, out) -> str:
    """What a red step's line carries: its exit, the first line the verb printed as `FAILED` or `BLOCKED`
    where one differs from its last, and the last line it printed."""
    last = read_last_line(out)
    why = next((ln.strip() for ln in out.splitlines() if " FAILED " in ln or "BLOCKED" in ln), last)
    return f"exit {rc} · " + (last if why == last else f"{why} · {last}")


def read_run_rows(fx) -> list:
    """The run-state file's lines, or none where it is absent."""
    try:
        return (fx["repo"] / FX_RUN).read_text(encoding="utf-8").replace("\r", "").splitlines()
    except OSError:
        return []


def print_step(step, ok, read):
    """The one line a step reports."""
    print(f"{SAY}: {step} · {'ok' if ok else 'RED'} · {read}", flush=True)


def check_owner_free(fx) -> list:
    """What the run left that only an owner's turn writes: each row of the run-state file whose kind is
    `handoff`, `hold` or `override`, a `hold-code` fact, and each file of the build folder whose name
    holds `-disposition-`. Empty where the run took no owner's turn."""
    found = []
    for line in read_run_rows(fx):
        m = ROW.match(line)
        if m and m.group(1) in OWNER_KINDS:
            found.append(f"a {m.group(1)} row")
        if line.startswith("hold-code:"):
            found.append("a hold-code fact")
    build = fx["repo"] / "memory" / "builds" / FX_BUILD
    for p in sorted(build.rglob("*")) if build.is_dir() else []:
        if "-disposition-" in p.name:
            found.append(f"the disposition record {p.name}")
    return found


def run_landing(fx) -> list:
    """The steps of `STEPS`, in order, each reported once as it ends; `[(step, ok, read)]`. A red step
    does not end the run; a staging command that fails raises `LandingRefused`."""
    done = []

    def add_step(step, ok, read):
        done.append((step, ok, read))
        print_step(step, ok, read)

    def read_verb(rc, out, ok, said):
        return said if ok else read_red_line(rc, out)

    rc, out = run_driver_verb(fx, "--preflight", FX_BUILD, "--keepalive-id", "k1")
    add_step("preflight", rc == 0, read_verb(rc, out, rc == 0, "exit 0"))
    if os.environ.get("FOREIGN_PREFIX_PROBE") == "1":
        return done
    write_fixture_commit(fx, "records(tRun): preflight\n\nPass: none")

    rc, out = run_driver_verb(fx, "--park", FX_BUILD, "--item", FX_ITEM, "--reason", "two names fit",
                              "--pick", FX_PICK)
    row = next((ln for ln in read_run_rows(fx) if " decision · item " + FX_ITEM in ln
                and ln.endswith(" · pick " + FX_PICK)), "")
    ok = rc == 0 and bool(row)
    add_step("park", ok, row.split(" ", 1)[-1] if ok else read_verb(rc, out, False, "") if rc
           else "exit 0, and no decision row ends in the pick")
    if rc and "unknown argument" in out:
        # The base's stop: the same decision parked with no pick, so the run meets the next stop.
        rc, out = run_driver_verb(fx, "--park", FX_BUILD, "--item", FX_ITEM, "--reason", "two names fit")
        if rc:
            raise LandingRefused(f"--park with no --pick exited {rc}: {read_last_line(out)}")
    write_fixture_commit(fx, "records(tRun): park\n\nPass: none")

    rc, out = run_child(fx, [sys.executable, resolve_sibling_file(fx, "loop", "position.py"), FX_BUILD])
    line = next((ln for ln in out.splitlines() if ln.startswith("position — ")), read_last_line(out))
    ok = rc == 0 and re.search(r"· answer act(?: |$)", line) is not None
    add_step("position", ok, line if not ok else "answer act")

    rc, out = run_driver_verb(fx, "--dispatch", FX_BUILD, "--pass", FX_UNIT, "--writes", FX_WORK)
    add_step("dispatch", rc == 0, read_verb(rc, out, rc == 0, "exit 0"))
    write_fixture_commit(fx, "records(tRun): dispatch\n\nPass: none")
    write_fixture_file(fx, FX_WORK, "one\n")
    write_fixture_commit(fx, f"build({FX_UNIT}): the file\n\nPass: {FX_UNIT}")
    write_fixture_file(fx, FX_SPEC, render_spec("CLOSED"))
    write_fixture_file(fx, FX_README, render_readme("CLOSED"))
    head = write_fixture_commit(fx, f"records(tRun): {FX_UNIT} CLOSED\n\nPass: none")

    gitdir = pathlib.Path(run_fixture_git(fx, "rev-parse", "--absolute-git-dir"))
    (gitdir / "gate-ledger.tsv").write_text(f"{FX_LEG}\t1.0\tfail\tk\t1\trun-1\t\tb\t{head}\n", encoding="utf-8")
    write_fixture_file(fx, ".claude/orientation-card.md",
                       f"card-owner — {FX_SESSION}\n\n## route\n- build: {FX_BUILD}\n- unit: {FX_UNIT}\n\n"
                       f"## pointers\nitem — none · at {head[:8]}\n")
    rc, out = run_hook_call(fx, "Edit", {"file_path": str(fx["repo"] / FX_PRODUCT), "old_string": "broken",
                                         "new_string": "fixed"})
    add_step("fix-write", rc == 0, read_verb(rc, out, rc == 0, "exit 0"))

    write_fixture_file(fx, FX_PRODUCT, "fixed\n")
    run_fixture_git(fx, "add", "--", FX_PRODUCT)
    message = f"fix(tRun): the held leg's product\n\nPass: none\nRed-fix: {FX_LEG}"
    rc, out = run_hook_call(fx, "Bash", {"command": f'git commit -q -m "{message}"'})
    add_step("fix-commit", rc == 0, read_verb(rc, out, rc == 0, "exit 0"))

    run_fixture_git(fx, "commit", "-q", "-m", message)
    rc, out = run_child(fx, [sys.executable, resolve_sibling_file(fx, "memory-tree", "build_records.py"), "new", "red-fix",
                             "--build", FX_BUILD, "--unit", FX_UNIT, "--leg", FX_LEG,
                             "--red-line", f"FAIL {FX_LEG}", "--commit", "HEAD"])
    add_step("fix-record", rc == 0, read_verb(rc, out, rc == 0, "exit 0"))
    tip = write_fixture_commit(fx, "records(tRun): the red fix\n\nPass: none")

    rc, out = run_driver_verb(fx, "--phase", FX_BUILD, "VERIFYING", "--witness", tip)
    ok = rc == 0 and "--handoff" not in out
    said = next((ln.strip() for ln in out.splitlines() if "--handoff" in ln), "") or read_last_line(out)
    add_step("verifying", ok, "exit 0, no --handoff" if ok else f"exit {rc} · {said}")

    # The closing review's record names the range it read, which `closing-review-recorded` joins by ancestry.
    write_fixture_file(fx, f"memory/builds/{FX_BUILD}/reviews/2026-01-01-review-{FX_UNIT}-closing.md",
                       f"# {FX_BUILD} — closing review\n\n**Serves:** diff-review {FX_UNIT}\n**Caused-by:** {FX_UNIT}\n\n## Verdict: CLEAN\n\n"
                       f"Read {fx['base'][:12]}..{tip[:12]}; no finding.\n")

    calls = (("--review", FX_BUILD, "--subject", FX_BUILD, "--verdict", "CLEAN", "--blockers", "0", "--highs", "0",
              "--minors", "0"),
             ("--attest", FX_BUILD, "--item", "keepalive-reaped"),
             ("--attest", FX_BUILD, "--item", "parked-decisions-surfaced"))
    unmet = ""
    for argv in calls:
        rc, out = run_driver_verb(fx, *argv)
        unmet = unmet or ("" if rc == 0 else f"{argv[0]} " + read_red_line(rc, out))
    write_fixture_commit(fx, "records(tRun): verifying\n\nPass: none")
    run_staging(fx, [fx["bash"], "bin/lander.sh", "--prepare"], "the fixture's lander --prepare")
    rc, out = run_driver_verb(fx, "--close", FX_BUILD)
    owed = next((ln for ln in read_run_rows(fx) if ln.endswith(FX_OWED_PICK)), "")
    ok = not unmet and rc == 0 and bool(owed)
    add_step("close", ok, unmet or (f"exit 0 · {owed.split(' ', 1)[-1]}" if ok else
                                  read_red_line(rc, out) if rc else
                                  "exit 0, and no row ends" + FX_OWED_PICK))

    run_staging(fx, [fx["bash"], "bin/lander.sh", "--land"], "the fixture's lander --land")
    rc, out = run_driver_verb(fx, "--landed", FX_BUILD)
    pushed = run_child(fx, ["git", "--git-dir", fx["origin"], "show", "main:" + FX_RUN])[1]
    phase = next((ln[len("phase: "):] for ln in pushed.splitlines() if ln.startswith("phase: ")), "none")
    landed = next((ln.strip() for ln in out.splitlines() if "phase LANDED" in ln), "")
    ok = rc == 0 and bool(landed) and phase == "LANDING"
    add_step("landed", ok, f"{landed} · origin's record reads {phase}" if ok else
           read_red_line(rc, out) + f" · origin's record reads {phase}")

    lines = [ln for ln in out.splitlines() if ln.startswith("pick — ")]
    rows = [ln for ln in read_run_rows(fx) if PICKED_ROW.match(ln)]
    ok = len(lines) == len(rows) and len(rows) >= 2
    add_step("picks", ok, f"{len(lines)} pick line(s) for {len(rows)} picked row(s)")

    found = check_owner_free(fx)
    add_step("owner-free", not found, "; ".join(found) if found else "no handoff, hold, override, hold-code or disposition")
    return done


def parse_args(argv):
    ap = argparse.ArgumentParser(prog="landing_run.py", description=__doc__.split("\n", 1)[0])
    ap.add_argument("--fixture", action="store_true", required=True,
                    help="build the throwaway repository and drive one run through STEPS")
    ap.add_argument("--kits", metavar="REV", default=None,
                    help="copy the kits from this commit, not from the working tree")
    return ap.parse_args(argv)


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    args = parse_args(sys.argv[1:] if argv is None else argv)
    began = time.monotonic()
    try:
        kits = resolve_kit_source(args.kits)
        with build_scratch_dir(prefix="lr") as scratch:
            fx = build_landing_repo(scratch, kits)
            done = run_landing(fx)
    except LandingRefused as exc:
        print(f"{SAY}: REFUSED — {exc}", flush=True)
        return 2
    if os.environ.get("FOREIGN_PREFIX_PROBE") == "1":
        print("foreign-prefix-probe: stopped after 1 arm")
        return 0 if done and done[0][1] else 1
    if tuple(step for step, _ok, _read in done) != STEPS:
        print(f"{SAY}: REFUSED — the steps reported do not match STEPS, each once: "
              + " ".join(step for step, _ok, _read in done))
        return 2
    red = [step for step, ok, _read in done if not ok]
    # The pooled runner's trailer, printed red or green, so a completed run is a reading.
    print(f"{SAY}: ({len(done)} assertions executed)", flush=True)
    print(f"{SAY}: {'STOPPED' if red else 'LANDED'} · {len(done) - len(red)} of {len(STEPS)} steps · first red "
          f"{red[0] if red else 'none'} · {fx['driver_calls']} driver calls · {time.monotonic() - began:.0f} s · "
          f"kits {kits[2] or 'the tree'}")
    return 1 if red else 0


if __name__ == "__main__":
    sys.exit(main())
