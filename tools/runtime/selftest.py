#!/usr/bin/env python3
"""selftest.py — the runtime kit's arms (TOOL-dWellOiledMachine-1 §7).

Each arm runs the kit's own code over a fixture or a scratch tree and states what would make it red:

- the spike's decoder over each recorded and planted case directory under `fixtures/spike/` (AC1-AC4);
- `launch_act` in a scratch repository whose committed policy sets each `runtime.spawn-backend` value,
  with a grant and without one, at fan 1 and fan 3 (AC5, AC6);
- `adopt-runtime.sh --check` here and in a copy with no policy kit beside it (AC8);
- `spike.py --check` over the catalogue and over a copy with a moved default (AC9);
- the policy kit's `run_live_session` under a recorder over its `subprocess.run`, in a child process so
  that "the policy kit loaded no `launch`" is read from a clean `sys.modules` (AC10);
- the descriptor's fixture list against the files under `fixtures/`, since a list include claims literal
  paths only and an unlisted fixture would ship;
- `journal.py write` in a scratch repository, a stall line and the two refusals (TOOL-dWellOiledMachine-16
  AC1, AC2); `journal.py prune` over a planted journal of a 59-day, a 61-day and a torn line under
  `runtime.journal` 60 and "all", and the writer's default held to the catalogue's (AC3);
  `check_table_parity` over the two `redaction.tsv` copies and over one with a row edited, and
  `scan_secrets` naming `auth-header` (AC5); `resume-tick.sh` over a scratch repository, dry and real (AC6);
- `profile.py show` and `set` under a scratch `GOV_NODE_HOME` per case: the spec's profile, four malformed
  ones, a credential-shaped value set and planted, the owner's proof absent and patched on, and a scratch
  repository whose fleet names another tag (TOOL-dWellOiledMachine-61 AC2-AC6);
- `points.py check` over the kit's own point registry, over a copy with a well-formed adapter appended, and
  over copies whose adapter names no point, whose point is declared twice, and whose adapter's `tenancy`,
  `retention` or `region` is outside its shape (TOOL-dWellOiledMachine-20 AC3, AC4), and over copies whose
  point's `purpose` is a number, a pending table and a 120-byte string (TOOL-dWellOiledMachine-22 AC5);
- `purposes.py review`, and with `--write`, over a scratch repository holding a fragment with a header of its
  own, two sharing one script and one whose header sentence is 121 bytes (TOOL-dWellOiledMachine-22 AC1-AC3);
- `grants.py --check` over a scratch registry of three malformed grants and the same rows corrected, and
  `grants.py register` over a stub scope probe printing a wider scope, the declared one, and exiting 3
  (TOOL-dWellOiledMachine-17 AC1, AC2). The value scan's arms are the pre-push suite's.
- `harness.py --check`, `capability` and `--check-targets` over the shipped tables, a fixture table of three
  malformed rows, the tree and two planted literals, and the two harness adapter rows with their grants
  (TOOL-dWellOiledMachine-14 AC1-AC3, AC6).
- the host rows in `points.toml`, `hosts.py --check` over them and over a scratch registry of three refused
  rows, and `hosts.py ready` under a PATH of stubs: the tick probe's command listing the tick, listing
  nothing, and absent (TOOL-dWellOiledMachine-13 AC1-AC3), and `session-start` under GOV_TICK_HOST; `session-tick.sh`
  over a stub tick that sleeps and fails, and with no payload, no JSON, no id and no python (DEPL-dShippedRelease-3 AC11);
  `kits_cut.py session` beside a stub deployer and a stub policy: which cadence cuts at a session's start, and which does not;
  `cadence.py period` at three instants (AC4),
  and `every-session` at two instants and with `GOV_SESSION_ID` unset and empty (TOOL-dWellOiledMachine-1000 AC1); and
  `cadence.py run` from two clones of one bare remote: a run then a witness, a first read answering the
  pre-release state from either clone, two clones started together, and a failed run handed over (AC5-AC7).
- `facts.py` under a scratch `GOV_NODE_HOME`: `[clock]` then a `[[binary]]` row written and a `schema = "2.0"`
  file refused; `measure-clock` with `read_remote_time` stubbed 11 seconds ahead and over a local-path remote;
  `measure-node` with `core.autocrlf` set and unset and a settings file of one hook; and the driver over a
  fixture bare remote: a claim written with the facts at -3600 and with none, and `--claims` over a planted
  holder an hour ahead and one misreporting its offset (TOOL-dWellOiledMachine-15 AC1-AC6).
- `conformance.py` over the replay records under `fixtures/conformance/` and doctored copies: the schema
  removed, a crashing hook denied and run, a codex hook edited after trust skipped and fired, a hook bash
  with no sed; `binary` and `resolve_binary` over scratch facts; `resolve_owner_harness` over a scratch
  policy; `preflight` under `runtime.journal` "all"; `--check-toolchain` over the tree and a planted tool
  root; a conformance write then a spike write over a scratch table; the source's flags
  (TOOL-dWellOiledMachine-36 AC1, AC3-AC9, AC11, AC13); a copy whose main stream gains a `system` `init`
  line, read as the `start-event` row, and `harness.py --check` over the shipped tables
  (TOOL-dWellOiledMachine-67 AC3).
- `next.py --fixture --plant` over the engine's `steps`, `terminal` and `bad-transition` plants, and with
  `--tail`; `next.py --tail` with no slug; and `next.py --check-commands` over a scratch repository of this
  kit's copy, the policy kit's `policy.py`, the factory's copy and a kit `fx` of a tail row, a terminal row
  and a bare one: the bare row the one laggard, the seeded list green, the bare row calling the tail red
  as stale, a second bare row red as unlisted, and a tree with no row `unarmed` (TOOL-dWellOiledMachine-2
  AC1, AC2, AC4, AC5).
- `act.py --fixture`: the act id twice and once more, a preset and a start-event adapter table planted under
  `GOV_HARNESS_TABLES`, stubs that print a result, print a start event late and never print one, and the act
  record written through the record door under each `trace.cost` and `trace.identity` value
  (TOOL-dWellOiledMachine-32 AC1-AC6); `unmeasured`, `no` and an eventless `returned` table refused, and
  `--case shipped-table` (TOOL-dWellOiledMachine-67 AC1, AC2).
- `launch.py --fixture`: a judge resolving codex first, a resolver handing it another role's reference, a
  `credential-read` row naming no setup-token part and each `bare-default` row; and the claude-code 2.1.332
  record's credential cases read as it claims them (TOOL-dWellOiledMachine-56 AC1, AC3-AC5).
- `admission.py fixture`: the admission queue's six cases over scratch repositories, the calls held, ordered,
  clamped, handed past the hook's hold and kept across the supervisor's beats (TOOL-dWellOiledMachine-45 AC1-AC7).
- `ledgers.py fixture`: the node ledgers' seven cases over a scratch node home and two scratch repositories, and
  five of them under the planted break each reds on (TOOL-dWellOiledMachine-53 AC1-AC7).
- `beat.py fixture`: the node beat's three cases over a scratch node home, each under the planted break it reds on
  (TOOL-dWellOiledMachine-52 AC1-AC3).
- `intake.py fixture`: the intake record's cases over scratch repositories, nine of them under the planted
  break each reds on (TOOL-dWellOiledMachine-4 AC1-AC4, TOOL-dWellOiledMachine-27 AC1-AC5,
  TOOL-dWellOiledMachine-76 AC1 AC2).
- `ratify.py fixture`: the ratification witness's five cases over scratch repositories, four of them under the planted
  break each reds on, a fallback's own command reading the owner's record through the loop kit's `budget.py
  disposition` (TOOL-dWellOiledMachine-5 AC1-AC5, TOOL-dWellOiledMachine-1003 AC3).
- `session_node.py show`, `ring` and `sessions` over a bare remote and its clone holding two session bindings of
  one build, a `Gov-Session` commit, an act record and a foreign act's I16 binding, under fixture adapter tables
  whose `live-inbox` row reads `yes` then `no`; `build_index` over that clone; the `act` and `session` native
  rows through `read_native_classes`; and their two `record_causes.py --print-*` resolvers there and in a
  clone holding no binding (TOOL-dWellOiledMachine-35 AC1-AC5, AC8).
- the commit queue's build push over a bare remote and two clones pushing through a copy of the repository's
  pre-push hook, a build of five units planted: one event sequence under each `build.push` value, its
  `build push —` lines against S1's table and `ls-remote` at the last pushed commit; units 1-3's returns made
  by a child that is then killed, and the other clone's `next.py` naming unit 4 from the fetched branch; a
  push from that clone while the first holds `push-main-active` and a landing's 60-second stub bar, its
  `pushes.log` end reading `skip-nondefault`, then `branch-gated` under a declared branch bar; and a push
  from the lander's git dir leaving its three verdict files byte-equal (TOOL-dWellOiledMachine-40 AC1-AC4).
- the transport points: the registry's three points and two adapters, a host row with no `custom-refs`
  refused; `lease_store.py conform` against a plain bare remote, one refusing `refs/gov/`, one with no atomic
  push, one pruning a tombstone and one refusing a mail ref, and `--host` over stubbed host rows; and the
  driver of a scratch repository carrying the three kits' copies under `fallback = "branch"` and `"none"`
  (TOOL-dWellOiledMachine-55 AC1-AC5).
- `breaker.py fixture`: the refusal breaker's cases over scratch clones, each red under its planted break
  (TOOL-dWellOiledMachine-49 AC1-AC5).
- `spend.py --fixture`: the spend's seven cases over one scratch repository, and each under the planted break it reds
  on (TOOL-dWellOiledMachine-51 AC1-AC3).
- `check_hooks_load` over this kit: every module requiring through `path.join` loaded under node, and every hook
  message key they name rendered from `messages.json`; and over a scratch copy with `run-lease.js` removed and one
  whose table lacks a key, each red (TOOL-dWellOiledMachine-64 AC2, AC3); every `__dirname` sibling literal, lazy
  ones included, resolved statically, the copy without `run-lease.js` naming each module requiring it
  (TOOL-dWellOiledMachine-90 AC9).

- the runtime page's list of cadence items against the rows of `point.cadence-items`.
- `spike.py --fixture --case env`, and the two routes a module's `--fixture` runs by: `--modules`, or an arm that names it.

WHAT IT DOES NOT CHECK: the live arm. `spike.py --live` needs a logged-in `claude` and the live API,
and runs about 40 minutes; its rows are graded by reading them, never by this suite.
Exit 0 every arm held, 1 one did not.
"""
import ast
import contextlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
FIX = HERE / "fixtures" / "spike"
sys.path.insert(0, str(HERE))
import facts  # noqa: E402
import hosts  # noqa: E402
import journal  # noqa: E402
import launch  # noqa: E402
import redaction  # noqa: E402
# The tool root and both kits are read from this file's own place, never spelled: an install at any
# other prefix still lays the scratch repository out as its own tree does.
POLICY = launch.resolve_kit_dir("policy", "policy.py", HERE)
ROLES = launch.resolve_kit_dir("roles", "roles_lib.py", HERE)
TREE = launch.resolve_kit_dir("memory-tree", "id_grammar.py", HERE)
KIT_REL, POLICY_REL = pathlib.Path(HERE.parent.name, HERE.name), pathlib.Path(HERE.parent.name, POLICY.name)
BAD = ("--dangerously-skip-permissions", "--allow-dangerously-skip-permissions", "--permission-mode")
# A runner's GIT_DIR or GOV_DEFAULT_BRANCH would retarget the scratch repository's git and `policy.py get`.
SCRATCH_ENV = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GOV_"))}
results = []


# >>> remove_tree_py — canonical copy: owned_scratch.py in gov's lib dir (byte-identical; gated)
# A TREE REMOVAL THAT NEVER SWALLOWS A READ-ONLY FILE (TOOL-dQuietDisk-9 S1). git writes its objects
# read-only, and on Windows an unlink of one raises, so `rmtree(..., ignore_errors=True)` left every
# fixture repository's objects in the temp folder. The hook clears the bit on the failing path and
# retries it once; a removal that still fails raises nothing and answers False, as `ignore_errors` did.
def remove_tree(path) -> bool:
    """`path` removed, read-only files included; True when it is gone. Never raises."""
    def set_writable(func, failed, _exc):
        try:
            os.chmod(failed, 0o700)
            func(failed)
        except OSError:
            pass
    try:
        shutil.rmtree(path, onexc=set_writable)
    except OSError:
        pass
    return not os.path.lexists(path)


@contextlib.contextmanager
def build_scratch_dir(prefix=None):
    """A fresh `tempfile.mkdtemp` directory for the `with` block, removed by `remove_tree` on exit."""
    made = tempfile.mkdtemp(prefix=prefix)
    try:
        yield made
    finally:
        remove_tree(made)
# <<< remove_tree_py


def check(arm, ok, seen=""):
    results.append(ok)
    print(f"{'ok  ' if ok else 'FAIL'} — {arm}{'' if ok else ' · ' + str(seen)}")


def run_spike(*args, cwd=FIX):
    p = subprocess.run([sys.executable, str(HERE / "spike.py"), *args], cwd=cwd, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=120)
    return p.returncode, p.stdout.replace("\r", "")


def set_writable(func, p, _exc):
    os.chmod(p, 0o700)
    func(p)


def test_decoder():
    rc, out = run_spike("--transcript", "green")
    want = ["spike — subagent-start · yes", "spike — subagent-stop · yes", "spike — return-byte-match · yes",
            "spike — schema-return · yes"]
    check("AC1 green reads the four rows yes, exit 0", rc == 0 and all(w in out.splitlines() for w in want), (rc, out))
    for fixture, row, case in (("red-stop-workflow", "subagent-stop", "workflow-agent"),
                               ("red-stop-owner", "subagent-stop-owner-stopped", "owner-stopped"),
                               ("red-stop-stalled", "subagent-stop-stalled", "stalled"),
                               ("red-stop-killed", "subagent-stop-killed", "killed")):
        rc, out = run_spike("--transcript", fixture)
        check(f"AC2 {fixture} reads {row} no, exit 1 naming {case}",
              rc == 1 and f"spike — {row} · no" in out and f"spike — red · {case} · {row} reads no" in out, (rc, out))
    rc, out = run_spike("--transcript", "red-bytes")
    check("AC3 red-bytes reads return-byte-match no, exit 1", rc == 1 and "spike — return-byte-match · no" in out, (rc, out))
    rc, out = run_spike("--transcript", "red-no-structured")
    check("AC3 red-no-structured reads schema-return no", rc == 1 and "spike — schema-return · no" in out, (rc, out))
    rc, out = run_spike("--transcript", "hold")
    check("AC4 hold reads 120 and deny", "spike — hook-hold-seconds · 120" in out
          and "spike — hook-hold-timeout · deny" in out, (rc, out))
    with tempfile.TemporaryDirectory() as t:
        shutil.copytree(FIX / "green", pathlib.Path(t) / "g")
        case = pathlib.Path(t) / "g" / "workflow-agent" / "case.toml"
        case.write_text(case.read_text(encoding="utf-8").replace("triggered = true", "triggered = false"),
                        encoding="utf-8")
        rc, out = run_spike("--transcript", str(pathlib.Path(t) / "g"))
        check("an untriggered case reads unmeasured and exits 3, never 0",
              rc == 3 and "spike — subagent-start · unmeasured" in out and "NOT MEASURED · workflow-agent" in out, (rc, out))


PROBE = ("import json, launch\ntry:\n    print(json.dumps(launch.launch_act('item.spike', %s, 'claude-code', {})))\n"
         "except launch.LaunchRefused as e:\n    print(json.dumps(str(e)))")


def test_launch():
    root = pathlib.Path(tempfile.mkdtemp(prefix="rt-"))
    repo = root / "r"
    try:
        (repo / ".governance").mkdir(parents=True)
        # The whole kit, so `harness.py`, its modules, `points.toml` and `harnesses/` are there for the bare pin,
        # and the roles kit `read_role_act` runs, with the one memory-tree module roles_lib imports (56 S6).
        shutil.copytree(HERE, repo / KIT_REL, ignore=shutil.ignore_patterns("__pycache__", "fixtures"))
        for kit in (POLICY, ROLES):
            shutil.copytree(kit, repo / HERE.parent.name / kit.name, ignore=shutil.ignore_patterns("__pycache__"))
        (repo / HERE.parent.name / TREE.name).mkdir()
        shutil.copy(TREE / "id_grammar.py", repo / HERE.parent.name / TREE.name / "id_grammar.py")

        def run_git(*a):
            subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=repo, env=SCRATCH_ENV,
                           capture_output=True, timeout=60)

        def run_probe(value, order):
            if value is not None:
                (repo / ".governance" / "policy.toml").write_text(f'[runtime]\n"spawn-backend" = "{value}"\n',
                                                                encoding="utf-8", newline="\n")
                run_git("add", "-A")
                run_git("commit", "-q", "--no-verify", "--allow-empty", "-m", value)
            p = subprocess.run([sys.executable, "-c", PROBE % repr(order)], cwd=repo / KIT_REL,
                               env=SCRATCH_ENV, capture_output=True, text=True, encoding="utf-8", timeout=120)
            return json.loads(p.stdout) if p.stdout.strip() else p.stderr

        def check_shape(argv):
            return (isinstance(argv, list) and argv[1] == "-p" and "--json-schema" in argv
                    and argv[argv.index("--output-format") + 1] == "json" and not any(b in argv for b in BAD))

        run_git("init", "-q")
        run_git("symbolic-ref", "HEAD", "refs/heads/main")
        grant = {"allow": ["Workflow"]}
        order = {"role": "spike-role", "fan": 1, "schema": {}, "text": "x", "permissions": grant}
        bare = {k: v for k, v in order.items() if k != "permissions"}
        h = run_probe("headless", order)
        hargv = h[0] if isinstance(h, list) else []
        # TOOL-dWellOiledMachine-10 S7: the grant merged with the permission baseline, the gated Workflow allow
        # left out for the PermissionRequest decision, and one --settings on every act launch.
        baseline = json.loads((HERE / "baseline.settings.json").read_text(encoding="utf-8"))["permissions"]["ask"]
        check("AC5 headless: -p, json, --json-schema, --agent spike-role, one --settings holding the merged grant",
              check_shape(hargv) and h[2] == "headless" and hargv[hargv.index("--agent") + 1] == "spike-role"
              and hargv.count("--settings") == 1
              and json.loads(hargv[hargv.index("--settings") + 1]) == {"permissions": {"allow": [], "ask": baseline}}, h)
        h2 = run_probe(None, bare)
        check("AC5 without permissions the one --settings holds the baseline's ask list alone",
              check_shape(h2[0]) and h2[0].count("--settings") == 1
              and json.loads(h2[0][h2[0].index("--settings") + 1]) == {"permissions": {"ask": baseline}}, h2)
        i = run_probe("in-session", order)
        check("AC6 in-session: no --agent, one --settings, an argv other than headless's",
              check_shape(i[0]) and i[2] == "in-session" and "--agent" not in i[0] and i[0].count("--settings") == 1
              and i[0] != hargv, i)
        fan = [run_probe(v, dict(order, fan=3))[2] for v in ("in-session", "headless")]
        check("AC6 fan 3 is in-session under both values", fan == ["in-session", "in-session"], fan)
        shutil.rmtree(repo / ".git", onexc=set_writable)  # a fresh history: no valid revision precedes "remote"
        run_git("init", "-q")
        run_git("symbolic-ref", "HEAD", "refs/heads/main")
        r = run_probe("remote", order)
        check('AC6 "remote" is refused', isinstance(r, str)
              and r.startswith('launch — refused · runtime.spawn-backend "remote"'), r)
        check("a harness other than claude-code is refused", "harness other has no launcher" in subprocess.run(
            [sys.executable, "-c", (PROBE % repr(order)).replace("'claude-code'", "'other'")], cwd=HERE,
            capture_output=True, text=True, encoding="utf-8", timeout=60).stdout)
    finally:
        shutil.rmtree(root, onexc=set_writable)


def test_adopter():
    sh = HERE / "adopt-runtime.sh"
    p = subprocess.run([hosts.resolve_bash(str(sh)), str(sh), "--check"], capture_output=True, text=True, encoding="utf-8",
                       timeout=120)
    check("AC8 adopt-runtime.sh --check exits 0 in this tree", p.returncode == 0, p.stdout + p.stderr)
    root = pathlib.Path(tempfile.mkdtemp(prefix="rt-"))
    try:
        shutil.copytree(HERE, root / KIT_REL, ignore=shutil.ignore_patterns("__pycache__", "fixtures"))
        subprocess.run(["git", "init", "-q"], cwd=root, env=SCRATCH_ENV, capture_output=True, timeout=60)
        sh = root / KIT_REL / "adopt-runtime.sh"
        p = subprocess.run([hosts.resolve_bash(str(sh)), str(sh), "--check"], capture_output=True, text=True,
                           encoding="utf-8", timeout=120)
        check("AC8 a copy with no policy kit beside it exits 2 naming policy",
              p.returncode == 2 and "runtime: refused · the policy kit does not resolve" in p.stdout,
              (p.returncode, p.stdout))
    finally:
        shutil.rmtree(root, onexc=set_writable)


def test_check():
    rc, out = run_spike("--check", cwd=HERE)
    check("AC9 --check exits 0 over the catalogue", rc == 0, out)
    with tempfile.TemporaryDirectory() as t:
        sys.path.insert(0, str(HERE))
        import launch
        cat = launch.resolve_kit_dir("policy", "catalogue.toml", HERE) / "catalogue.toml"
        text = cat.read_text(encoding="utf-8")
        head, _, tail = text.partition('name = "runtime.spawn-backend"')
        line = next(ln for ln in tail.splitlines() if ln.startswith("default = "))
        moved = "in-session" if "headless" in line else "headless"
        copy = pathlib.Path(t) / "catalogue.toml"
        copy.write_text(head + 'name = "runtime.spawn-backend"' + tail.replace(line, f'default = "{moved}"', 1),
                        encoding="utf-8")
        rc, out = run_spike("--check", "--catalogue", str(copy), cwd=HERE)
        check("AC9 a copy with a moved default exits 1 naming both values",
              rc == 1 and f"runtime.spawn-backend default {moved} · differ" in out, (rc, out))


RECORDER = r"""
import json, subprocess, sys
sys.path.insert(0, sys.argv[1])
import check_policy
real, seen = subprocess.run, []
class Done:
    returncode, stdout, stderr = 0, "", ""
def record(argv, *a, **k):
    if any("launch.py" in str(x) for x in argv):
        return real(argv, *a, **k)
    seen.append(list(argv))
    return Done()
check_policy.subprocess.run = record
check_policy.run_live_session("claude", ".", "p", sys.argv[2])
verb = check_policy.read_launch_verb()
want = json.loads(real([sys.executable, str(verb), "argv", "--prompt", "p", "--output-format", "stream-json",
                        "--settings", json.dumps(check_policy.LIVE_GRANT)], capture_output=True, text=True).stdout)
print(json.dumps({"seen": seen, "want": want, "launch": "launch" in sys.modules}))
"""


def test_live_launcher():
    with tempfile.TemporaryDirectory() as t:
        p = subprocess.run([sys.executable, "-c", RECORDER, str(POLICY), str(pathlib.Path(t) / "log")],
                           capture_output=True, text=True, encoding="utf-8", timeout=120)
    try:
        got = json.loads(p.stdout)
    except ValueError:
        check("AC10 the recorder ran", False, p.stderr[-400:])
        return
    argv = got["seen"][0] if got["seen"] else []
    grant = json.loads(argv[argv.index("--settings") + 1]) if "--settings" in argv else None
    check("AC10 run_live_session's argv is the verb's plus --verbose, granting LIVE_GRANT alone",
          argv == got["want"] + ["--verbose"] and argv.count("--settings") == 1
          and grant == {"permissions": {"allow": ["Bash(python stamp.py *)", "Workflow", "Agent"]}}
          and not any("bypassPermissions" in a for a in argv), argv)
    check("AC10 the policy kit loaded no launch module", got["launch"] is False, got["launch"])


def build_scratch_repo(root, policy=None, body=None):
    """A scratch repository on `main` at `root`, `.governance/policy.toml` committed when `policy`, the
    `runtime.journal` value, or `body`, the whole file, is given, so `policy.py get` reads that value rather
    than refusing a repository with no commit."""
    root.mkdir(parents=True, exist_ok=True)
    for argv in (["init", "-q"], ["symbolic-ref", "HEAD", "refs/heads/main"]):
        subprocess.run(["git", *argv], cwd=root, env=SCRATCH_ENV, capture_output=True, timeout=60)
    if policy is not None or body is not None:
        (root / ".governance").mkdir(exist_ok=True)
        (root / ".governance" / "policy.toml").write_text(body or f"[runtime]\njournal = {policy}\n",
                                                          encoding="utf-8", newline="\n")
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "add", "-A"], cwd=root, env=SCRATCH_ENV,
                       capture_output=True, timeout=60)
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--no-verify", "-m",
                        str(policy)], cwd=root, env=SCRATCH_ENV, capture_output=True, timeout=60)
    return root / ".git" / "runlog" / journal.PRODUCER_FILES["runtime"]


def run_journal(cwd, *args):
    p = subprocess.run([sys.executable, str(HERE / "journal.py"), *args], cwd=cwd, env=SCRATCH_ENV,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    return p.returncode, (p.stdout + p.stderr).replace("\r", "")


def test_journal_write():
    with tempfile.TemporaryDirectory() as t:
        repo = pathlib.Path(t) / "r"
        log = build_scratch_repo(repo)
        rc, out = run_journal(repo, "write", "stall", "act=act-0123456789ab", "why=x")
        last = log.read_bytes().decode("utf-8").split("\n")[-2] if log.is_file() else ""
        f = journal.parse_line(last).fields if journal.check_line(last) is None else {}
        check("AC1 write stall lands in runtime.log, passing check_line, p=runtime ev=once class=stall act=…",
              rc == 0 and (f.get("p"), f.get("ev"), f.get("class"), f.get("act"))
              == ("runtime", "once", "stall", "act-0123456789ab"), (rc, out, last))
        before = log.read_bytes()
        r1 = run_journal(repo, "write", "bogus", "act=x")
        r2 = run_journal(repo, "write", "stall", "why=x")
        check("AC2 an unknown class and a keyless line each exit 2 naming the rule, and write nothing",
              r1[0] == 2 and "JOURNAL_CLASSES" in r1[1] and r2[0] == 2 and "act or session" in r2[1]
              and log.read_bytes() == before, (r1, r2))


def test_journal_prune():
    cat = launch.resolve_kit_dir("policy", "catalogue.toml", HERE) / "catalogue.toml"
    row = next(k for k in tomllib.loads(cat.read_text(encoding="utf-8"))["key"] if k["name"] == journal.RETENTION_KEY)
    check("RETENTION_DEFAULT_DAYS is the catalogue's runtime.journal default",
          journal.RETENTION_DEFAULT_DAYS == row["default"], (journal.RETENTION_DEFAULT_DAYS, row["default"]))
    # The offsets are pinned against --now, never against the clock.
    now = 1_800_000_000.0
    lines = [journal.render_line({"v": "1", "t": str(now - days * journal.DAY_SECONDS), "p": "runtime",
                                  "ev": "once", "class": "stall", "act": f"act-{days}d"}) for days in (59, 61)]
    planted = "\n".join(lines + ["v=1\tt=torn-line"]) + "\n"
    for value, gone in (("60", ["act-61d"]), ('"all"', [])):
        with tempfile.TemporaryDirectory() as t:
            repo = pathlib.Path(t) / "r"
            log = build_scratch_repo(repo, value)
            log.parent.mkdir(parents=True, exist_ok=True)
            log.write_bytes(planted.encode("utf-8"))
            rc, out = run_journal(repo, "prune", "--now", str(now))
            kept = log.read_text(encoding="utf-8")
            stays = [k for k in ("act-59d", "act-61d", "t=torn-line") if k not in gone]
            check(f"AC3 under runtime.journal = {value} the prune drops {gone or 'nothing'} and keeps {stays}",
                  rc == 0 and all(k in kept for k in stays) and not any(k in kept for k in gone)
                  and "refused" not in out, (rc, out, kept))


def check_table_parity(canon, copy):
    """-> one entry per line where the two redaction tables differ once CR is stripped, naming the line
    and its row id; [] when they are byte-identical."""
    a, b = (p.read_bytes().replace(b"\r", b"").decode("utf-8").split("\n") for p in (canon, copy))
    return [f"line {i + 1} ({(y if y is not None else x or '').split(chr(9))[0]})"
            for i, (x, y) in enumerate(zip(a + [None] * (len(b) - len(a)), b + [None] * (len(a) - len(b))))
            if x != y]


def test_table_parity():
    canon = HERE / redaction.TABLE_NAME
    copy = launch.resolve_kit_dir("runlog", redaction.TABLE_NAME, HERE) / redaction.TABLE_NAME
    check("AC5 the runlog kit's redaction.tsv is the runtime kit's, CR stripped",
          check_table_parity(canon, copy) == [], check_table_parity(canon, copy))
    spans = redaction.scan_secrets("Authorization: Bearer abcdefghijklmnop")
    check("AC5 scan_secrets names auth-header", [s[2] for s in spans] == ["auth-header"], spans)
    with tempfile.TemporaryDirectory() as t:
        edited = pathlib.Path(t) / redaction.TABLE_NAME
        text = copy.read_bytes().decode("utf-8")
        row = next(ln for ln in text.split("\n") if ln.startswith("auth-header\t"))
        edited.write_bytes(text.replace(row, row.rstrip("\r") + "x" + ("\r" if row.endswith("\r") else ""), 1)
                           .encode("utf-8"))
        got = check_table_parity(canon, edited)
        check("AC5 a copy with one row edited fails naming the row",
              len(got) == 1 and "(auth-header)" in got[0], got)


def test_tick_prune():
    tick = launch.resolve_kit_dir("unattended", "resume-tick.sh", HERE) / "resume-tick.sh"
    bash = hosts.resolve_bash(str(tick))
    old = journal.render_line({"v": "1", "t": "1000000000", "p": "runtime", "ev": "once", "class": "stall",
                               "act": "act-old"})
    with tempfile.TemporaryDirectory() as t:
        repo = pathlib.Path(t) / "r"
        log = build_scratch_repo(repo, "60")
        (repo / ".unattended.conf").write_text("RESUME_ATTEMPTS=6\nRESUME_TURNS=40\n", encoding="utf-8", newline="\n")
        log.parent.mkdir(parents=True, exist_ok=True)
        for mode, survives in (("--dry-run", True), (None, False)):
            log.write_bytes((old + "\n").encode("utf-8"))
            p = subprocess.run([bash, str(tick), "--repo", str(repo), *([mode] if mode else [])], env=SCRATCH_ENV,
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
            out = (p.stdout + p.stderr).replace("\r", "")
            held = "act-old" in log.read_text(encoding="utf-8")
            check(f"AC6 resume-tick {mode or '(real tick)'} {'keeps' if survives else 'prunes'} the old line, exit 0"
                  + (", printing journal — would prune" if survives else ""),
                  p.returncode == 0 and held == survives and (not survives or "journal — would prune" in out),
                  (p.returncode, out))


NODE_PROFILE = """schema = "1.0"
fleet-tag = "d"
capacity = 6

[hardware]
cpus = 16
memory-gb = 32

[[harness]]
name = "claude-code"
plan-tier = "max"
pool = "personal"

[[project]]
name = "coding-governance"
share = 2

[[project]]
name = "another-repo"
"""
PROOF_ON = "profile.check_terminal_proof = lambda: 'tty-cli'"


def run_profile(home, *args, proof=False):
    """`profile.py <args>` under GOV_NODE_HOME=`home`, its standard error a pipe and never a terminal;
    with `proof`, in a child that patches check_terminal_proof to the owner's `tty-cli` first."""
    argv = [sys.executable, str(HERE / "profile.py"), *args] if not proof else [sys.executable, "-c", (
        f"import sys; sys.path.insert(0, {str(HERE)!r}); import profile; {PROOF_ON}; "
        f"sys.exit(profile.main({list(args)!r}))")]
    p = subprocess.run(argv, cwd=HERE, env=dict(SCRATCH_ENV, GOV_NODE_HOME=str(home)), capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=120)
    return p.returncode, (p.stdout + p.stderr).replace("\r", "")


def test_profile():
    with tempfile.TemporaryDirectory() as t:
        homes = iter(pathlib.Path(t, f"h{n}") for n in range(100))

        def build_home(text=None):
            home = next(homes)
            home.mkdir()
            if text is not None:
                (home / "profile.toml").write_text(text, encoding="utf-8", newline="\n")
            return home

        rc, out = run_profile(build_home(NODE_PROFILE), "show")
        check("AC2 show over the §4 profile exits 0 and reads another-repo's omitted share as 1",
              rc == 0 and 'name = "another-repo"\nshare = 1\n' in out, (rc, out))
        rc, out = run_profile(build_home(), "show")
        check("AC2 show over no file prints profile — absent and exits 1",
              rc == 1 and out.startswith("profile — absent · "), (rc, out))
        for text, rule in (('schema = "1.0\n', "not valid TOML"), ('schema = "2.0"\n', "newer than"),
                           ('schema = "1.0"\ncapacity = "six"\n', "`capacity` must be an integer"),
                           ('schema = "1.0"\ntoken = "x"\n', "key `token` is not in")):
            rc, out = run_profile(build_home(text), "show")
            check(f"AC3 {text.splitlines()[-1]} reads invalid naming {rule!r}, exit 2",
                  rc == 2 and out.startswith("profile — invalid · ") and rule in out and "share" not in out, (rc, out))
        home = build_home(NODE_PROFILE)
        before = (home / "profile.toml").read_bytes()
        rc, out = run_profile(home, "set", "capacity", "8")
        check("AC4 set without the owner's terminal is refused, exit 1, the file's bytes unchanged",
              rc == 1 and out.startswith("profile — refused · the owner's terminal proof is absent")
              and (home / "profile.toml").read_bytes() == before, (rc, out))
        rc, out = run_profile(home, "set", "capacity", "8", proof=True)
        check("AC4 under the patched proof set writes capacity = 8 and show exits 0",
              rc == 0 and "capacity = 8\n" in (home / "profile.toml").read_text(encoding="utf-8")
              and run_profile(home, "show")[0] == 0, (rc, out))
        secret = "sk" + "-" + "abcdefghij" * 3  # built here: no committed file of this kit carries one
        home = build_home(NODE_PROFILE)
        before = (home / "profile.toml").read_bytes()
        rc, out = run_profile(home, "set", "harness.claude-code.pool", secret, proof=True)
        check("AC5 a credential-shaped pool is refused naming sk-key, never the value, exit 2, the file unchanged",
              rc == 2 and "sk-key" in out and secret not in out and (home / "profile.toml").read_bytes() == before,
              (rc, out))
        rc, out = run_profile(build_home(NODE_PROFILE.replace('"personal"', f'"{secret}"')), "show")
        check("AC5 the same value planted by hand reads invalid naming sk-key", rc == 2
              and out.startswith("profile — invalid · ") and "sk-key" in out and secret not in out, (rc, out))
        repo = pathlib.Path(t, "repo")
        kit = launch.resolve_kit_dir("playbook", "render_playbook.py", HERE)
        play = repo / HERE.parent.name / kit.name
        play.mkdir(parents=True)
        (repo / ".git").mkdir()
        shutil.copy(kit / "render_playbook.py", play)
        user = os.environ.get("USERNAME") or os.environ.get("USER") or "nobody"
        (play / "fleet.toml").write_text(f'[[node]]\ntag = "a"\nuser = "{user}"\nhost = "h"\nprojects_root = "/p"\n',
                                         encoding="utf-8", newline="\n")
        rc, out = run_profile(build_home(NODE_PROFILE), "show", "--repo", str(repo))
        check("AC6 a fleet-tag d where the repository's fleet answers a reads invalid naming both",
              rc == 2 and out.startswith("profile — invalid · ") and "`d`" in out and "`a`" in out, (rc, out))
        rc, out = run_profile(build_home(NODE_PROFILE.replace('"d"', '"a"')), "show", "--repo", str(repo))
        check("AC6 the agreeing tag reads read, exit 0", rc == 0, (rc, out))


POINT_ADAPTER = ('\n[[adapter]]\npoint = "point.spawn-backends"\nname = "fixture"\ntenancy = "local"\n'
                 'retention = "none"\nregion = "local"\n')


def test_points():
    def run_check(extra=None):  # -> (exit, output) of `points.py check` over the registry, `extra` appended to a copy
        argv = [sys.executable, str(HERE / "points.py"), "check"]
        with tempfile.TemporaryDirectory() as tmp:
            if extra is not None:
                copy = pathlib.Path(tmp, "points.toml")
                copy.write_bytes((HERE / "points.toml").read_bytes() + extra.encode("utf-8"))
                argv.append(str(copy))
            p = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        return p.returncode, p.stdout
    rc, out = run_check()
    check("AC3 the kit's own point registry checks clean, exit 0", rc == 0, (rc, out))
    rc, out = run_check(POINT_ADAPTER)
    check("AC3 a well-formed adapter appended checks clean, exit 0", rc == 0, (rc, out))
    rc, out = run_check(POINT_ADAPTER.replace('"point.spawn-backends"', '"point.nowhere"'))
    check("AC3 an adapter naming point.nowhere exits 1 naming its row",
          rc == 1 and "[[adapter]] 1 (point.nowhere/fixture) · point 'point.nowhere' names no" in out, (rc, out))
    rc, out = run_check('\n[[point]]\nname = "point.spawn-backends"\npurpose = "again"\ncontract = "again"\n')
    check("AC3 point.spawn-backends declared twice exits 1 naming the second row",
          rc == 1 and "name point.spawn-backends is declared twice" in out, (rc, out))
    for field, old, new in (("tenancy", '"local"\nretention', '"global"\nretention'), ("retention", '"none"', '"30"'),
                            ("region", 'region = "local"', 'region = "EU West"')):
        rc, out = run_check(POINT_ADAPTER.replace(old, new, 1))
        check(f"AC4 an adapter's malformed {field} exits 1 naming the field",
              rc == 1 and f"· {field} " in out and "outside its shape" in out, (rc, out))
    # TOOL-dWellOiledMachine-22 AC5: a point's purpose is a string of one line and at most 120 bytes.
    row = '\n[[point]]\nname = "point.fixture"\npurpose = {}\ncontract = "c"\n'
    for spelled in ("7", '{ pending = "x" }'):
        rc, out = run_check(row.format(spelled))
        check(f"22 AC5 a point whose purpose is {spelled} exits 1 naming the row",
              rc == 1 and "('point.fixture') · purpose is not a string" in out, (rc, out))
    rc, out = run_check(row.format(json.dumps("p" * 120)))
    check("22 AC5 a point whose purpose is a 120-byte string checks clean, exit 0", rc == 0, (rc, out))


def read_page_items(text) -> list:
    """The names the runtime page's list of shipped cadence items gives, in its order: one per bullet between `These ship:` and the
    next fenced block, [] where the page holds no such list."""
    listed = text.partition("These ship:\n")[2].partition("\n```")[0]
    return re.findall(r"^- `([a-z0-9-]+)`:", listed, re.M)


def test_cadence_page():
    """The closing review of dShippedRelease, L4: `help/runtime.md` lists the cadence items the kit registers, each one and no other.
    Red against a page that lacks `tracker-mirror`, as it stood. The page ships with no kit, so a tree without it is said, not graded."""
    held = [row["name"] for row in tomllib.loads((HERE / "points.toml").read_text(encoding="utf-8"))["adapter"]
            if row["point"] == "point.cadence-items"]
    page = next((d / "help" / "runtime.md" for d in HERE.parents if (d / ".git").exists()), HERE / "absent")
    if not page.is_file():
        print("  NOT DRIVEN · L4 the page's cadence items · this tree holds no help/runtime.md")
        return
    text = page.read_text(encoding="utf-8")
    check("L4 help/runtime.md lists each registered cadence item, and no other", held != [] and read_page_items(text) == held,
          (read_page_items(text), held))
    lost = re.sub(r"(?m)^- `" + held[-1] + r"`:.*\n(?:  .*\n)*", "", text)
    check("L4 and a page that lost one is told from it", read_page_items(lost) == held[:-1], read_page_items(lost))


def test_purposes():
    """TOOL-dWellOiledMachine-22 AC1-AC3: `purposes.py review` over a scratch repository holding a `solo`
    fragment with a header of its own, `pair-a` and `pair-b` sharing one script, and `long`, whose header
    sentence is 121 bytes."""
    def run_purposes(cwd, *args):
        p = subprocess.run([sys.executable, str(HERE / "purposes.py"), "review", *args], cwd=cwd, env=SCRATCH_ENV,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        return p.returncode, p.stdout.replace("\r", "")
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp, "repo")
        build_scratch_repo(root)
        hooks = root / "fx" / "scripts"
        hooks.mkdir(parents=True)
        for name, script, header in (("solo", "solo.js", "solo — a Stop hook that refuses a turn end"),
                                     ("pair-a", "pair.js", "pair — one script for two entries"),
                                     ("pair-b", "pair.js", None),
                                     ("long", "long.js", "long — " + "w" * 121)):
            (hooks / f"{name}.fragment.json").write_text(json.dumps(
                {"name": name, "event": "Stop", "matcher": "*", "marker": script, "hook_path": "{here}/" + script},
                indent=2) + "\n", encoding="utf-8", newline="\n")
            if header:
                (hooks / script).write_text(f"#!/usr/bin/env node\n/**\n * {header}\n */\n", encoding="utf-8",
                                            newline="\n")
        subprocess.run(["git", "add", "-A"], cwd=root, env=SCRATCH_ENV, capture_output=True, timeout=60)
        rc, out = run_purposes(root)
        check("22 AC1 solo derives its header sentence at the script's line",
              rc == 0 and "derived hook.solo · a Stop hook that refuses a turn end · fx/scripts/solo.js:3" in out,
              (rc, out))
        check("22 AC1 pair-a and pair-b, one script, are none and never derived",
              "none hook.pair-a · " in out and "none hook.pair-b · " in out and "derived hook.pair" not in out,
              (rc, out))
        check("22 AC2 a 121-byte header sentence is none, never cut and derived",
              "none hook.long · " in out and "derived hook.long" not in out, (rc, out))
        before = {p.name: p.read_bytes() for p in hooks.glob("*.fragment.json")}
        rc, out = run_purposes(root, "--write")
        check("22 AC3 --write with a none member and no --ask exits 2 writing nothing",
              rc == 2 and before == {p.name: p.read_bytes() for p in hooks.glob("*.fragment.json")}, (rc, out))
        rc, out = run_purposes(root, "--write", "--ask", "fixture-ask")
        got = {n: json.loads((hooks / f"{n}.fragment.json").read_text(encoding="utf-8")).get("purpose")
               for n in ("solo", "pair-a", "pair-b", "long")}
        check("22 AC3 --write writes solo's sentence and the pending form on each none member",
              rc == 0 and got == {"solo": "a Stop hook that refuses a turn end", "pair-a": {"pending": "fixture-ask"},
                                  "pair-b": {"pending": "fixture-ask"}, "long": {"pending": "fixture-ask"}},
              (rc, out, got))
        rc, out = run_purposes(root)
        check("22 AC3 a second review has nothing to review",
              rc == 0 and out.strip() == "review — nothing to review · 4 member(s) carry a purpose", (rc, out))


def test_grants():
    """TOOL-dWellOiledMachine-17 AC1, AC2: `grants.py --check` over a scratch registry holding a row with no
    grant, one with an empty service and one whose secret is a `ghp_`-shaped value generated here, then the
    same rows corrected; `grants.py register` on a row declaring `repo:read` whose stub probe prints a wider
    scope, the declared one alone, and exits 3. Red against a `check_adapter_grant` returning None."""
    def run_grants(*args):
        p = subprocess.run([sys.executable, str(HERE / "grants.py"), *args], env=SCRATCH_ENV, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=120)
        return p.returncode, p.stdout.replace("\r", "")
    head = '[[point]]\nname = "point.fixture"\npurpose = "a fixture point"\ncontract = "none"\n'
    row = '\n[[adapter]]\npoint = "point.fixture"\nname = "{}"\n{}\n'
    token = "gh" + "p_" + os.urandom(18).hex()   # generated, so no credential shape is committed here
    with tempfile.TemporaryDirectory() as tmp:
        reg = pathlib.Path(tmp, "points.toml")
        reg.write_text(head + row.format("nogrant", "")
                       + row.format("noservice", 'grant = { service = "", scopes = [], secret = "anonymous" }')
                       + row.format("valued", f'grant = {{ service = "s", scopes = [], secret = "{token}" }}'),
                       encoding="utf-8", newline="\n")
        rc, out = run_grants("--check", str(reg))
        check("17 AC1 three malformed grants exit 1 naming each row, the value never printed",
              rc == 1 and all(f"(point.fixture/{n}) · " in out for n in ("nogrant", "noservice", "valued"))
              and "· no grant" in out and "grant.service is empty" in out and "github-token" in out
              and token not in out, (rc, out))
        fixed = 'grant = { service = "s", scopes = [], secret = "anonymous" }'
        reg.write_text(head + row.format("nogrant", fixed) + row.format("noservice", fixed)
                       + row.format("valued", 'grant = { service = "s", scopes = [], secret = "fixture-token" }'),
                       encoding="utf-8", newline="\n")
        rc, out = run_grants("--check", str(reg))
        check("17 AC1 the three rows corrected exit 0", rc == 0, (rc, out))
        pathlib.Path(tmp, "probe.py").write_text(
            'import os, sys\nprint("repo:read")\nif os.environ.get("PROBE_WIDE"):\n    print("repo:write")\n'
            'sys.exit(int(os.environ.get("PROBE_EXIT", "0")))\n', encoding="utf-8", newline="\n")
        argv = json.dumps([sys.executable, "{kit}/probe.py"])
        reg.write_text(head + row.format("scoped", 'grant = { service = "s", scopes = ["repo:read"], '
                                         f'secret = "fixture", probe = {argv} }}'), encoding="utf-8", newline="\n")
        for env, want_rc, want, arm in (({"PROBE_WIDE": "1"}, 1, "wider than declared: repo:write",
                                         "a probe printing repo:write refuses naming it"),
                                        ({}, 0, "grant — point.fixture scoped · scopes repo:read",
                                         "a probe printing repo:read alone registers"),
                                        ({"PROBE_EXIT": "3"}, 1, "dead probe: it exited 3",
                                         "a probe exiting 3 refuses as a dead probe")):
            p = subprocess.run([sys.executable, str(HERE / "grants.py"), "register", "point.fixture", "scoped",
                                "--points", str(reg)], env={**SCRATCH_ENV, **env}, capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=120)
            check(f"17 AC2 {arm}", p.returncode == want_rc and want in p.stdout, (p.returncode, p.stdout))


def test_harness():
    """TOOL-dWellOiledMachine-14 AC1-AC3, AC6 and 68 AC1: `harness.py --check` over the shipped tables and over a fixture
    table holding `teleport`, a measured row with no version and two `permission-request` rows for one
    version; `capability` over a measured and an unmeasured row; the two adapter rows and their grants; and
    `--check-targets` over the tree, over a planted Skill literal and over the policy kit's generated path
    moved outside every target. Red against `check_capability_rows` and `check_install_targets` stubbed to
    return no refusal."""
    def run_harness(*args):
        p = subprocess.run([sys.executable, str(HERE / "harness.py"), *args], env=SCRATCH_ENV, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=120)
        return p.returncode, p.stdout.replace("\r", "")
    rc, out = run_harness("--check")
    check("14 AC1 the two shipped tables check clean, exit 0", rc == 0 and "2 table(s), 0 refusal(s)" in out, (rc, out))
    row = '\n[[capability]]\nname = "{}"\nvalue = "yes"\nmeasured-on = "2026-12-04"\n{}'
    ver = 'binary-version = "2.1.332"\n'
    with tempfile.TemporaryDirectory() as tmp:
        bad = pathlib.Path(tmp, "bad.toml")
        bad.write_text(row.format("teleport", ver) + row.format("browser", "") + row.format("permission-request", ver)
                       + row.format("permission-request", ver), encoding="utf-8", newline="\n")
        rc, out = run_harness("--check", str(bad))
    check("14 AC1 a fixture table's three malformed rows print three refusals, exit 1",
          rc == 1 and "1 table(s), 3 refusal(s)" in out and "(teleport) · name is not one" in out
          and "(browser) · a measured row carries no binary-version" in out
          and "a second row for permission-request at version 2.1.332" in out, (rc, out))
    rc, out = run_harness("capability", "claude-code", "permission-request")
    check("14 AC2 a measured row prints value, version and date",
          rc == 0 and out.strip().startswith("yes · ") and out.count(" · ") == 2, (rc, out))
    rc, out = run_harness("capability", "codex", "preset-session-id")
    check("14 AC2 an unmeasured row prints unmeasured, exit 1", rc == 1 and out.strip() == "unmeasured", (rc, out))
    text = (HERE / "points.toml").read_text(encoding="utf-8")
    p = subprocess.run([sys.executable, str(HERE / "grants.py"), "--check"], env=SCRATCH_ENV, capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=120)
    check("14 AC3 two adapters at point.harness-adapters, the point row, every grant passing",
          text.count('point = "point.harness-adapters"') == 2 and 'name = "point.harness-adapters"' in text
          and p.returncode == 0, (p.returncode, p.stdout))
    # The tree half: TOOL-dWellOiledMachine-68 re-pointed the runlog and unattended Skill rows, the last
    # literals, so the tree reads clean. Red with one runlog row restored to `.claude/skills`.
    rc, out = run_harness("--check-targets")
    check("68 AC1 over the tree, no value is refused, exit 0",
          rc == 0 and ", 0 refused" in out and " 0 value(s) read" not in out and "value(s) read" in out, (rc, out))
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp, "tools")
        (root / "fx").mkdir(parents=True)
        (root / "fx" / "kit.toml").write_text('[[files]]\ninclude = ["S.md"]\nto = ".claude/skills/fx/SKILL.md"\n',
                                              encoding="utf-8", newline="\n")
        rc, out = run_harness("--check-targets", str(root))
        check("14 AC6 a descriptor's `to` planted under .claude/skills is refused naming its line",
              rc == 1 and "tools/fx/kit.toml" in out and ":3 · to .claude/skills/fx/SKILL.md spells a Skill destination" in out,
              (rc, out))
        (root / "fx" / "kit.toml").unlink()
        policy = (launch.resolve_kit_dir("policy", "kit.toml", HERE) / "kit.toml").read_text(encoding="utf-8")
        (root / "fx" / "kit.toml").write_text(policy.replace('path = ".claude/settings.json"',
                                                                 'path = ".claude/elsewhere.json"'),
                                                  encoding="utf-8", newline="\n")
        rc, out = run_harness("--check-targets", str(root))
        check("14 AC6 the policy kit's generated path planted outside every target is refused",
              rc == 1 and "path .claude/elsewhere.json sits outside every install target" in out, (rc, out))


def test_hosts():
    """TOOL-dWellOiledMachine-13 AC1-AC3: the point row and two host rows; `hosts.py --check` over them and over
    a scratch registry holding a row with no `tick`, one whose `remote-time` is `ntp` and one whose `tick` carries
    a `https://user:<token>@host` shape generated here; `hosts.py ready os-scheduler` under a PATH holding only
    stubs, the probe's command (`schtasks` under MSYS, `crontab` elsewhere, the branch the probe itself takes)
    answering registered, answering nothing, and absent. Red against a `check_host_row` returning None, and
    against a probe whose missing command reads `not registered`."""
    def run_hosts(*args, env=None):
        p = subprocess.run([sys.executable, str(HERE / "hosts.py"), *args], env=env or SCRATCH_ENV, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=120)
        return p.returncode, p.stdout.replace("\r", "")
    text = (HERE / "points.toml").read_text(encoding="utf-8")
    check("13 AC1 three adapters at point.host-adapters and the point row",
          text.count('point = "point.host-adapters"') == 3 and 'name = "point.host-adapters"' in text)
    rc, out = run_hosts("--check")
    check("13 AC2 the shipped host rows check clean, exit 0", rc == 0 and "3 host row(s), 0 refused" in out, (rc, out))
    for host, want_rc, want in (("session-start", 0, "ready"), ("os-scheduler", 1, "not registered"), (None, 1, "not registered")):
        env = {**{k: v for k, v in SCRATCH_ENV.items() if k != "GOV_TICK_HOST"}, **({"GOV_TICK_HOST": host} if host else {})}
        rc, out = run_hosts("ready", "session-start", env=env)
        check(f"DEPL-dShippedRelease-3 AC11 session-start under GOV_TICK_HOST {host} reads {want}",
              (rc, out) == (want_rc, f"host — session-start · {want}\n"), (rc, out))
    token = os.urandom(12).hex()   # generated, and its URL joined below, so no credential shape is committed here
    url = "https://" + "user" + ":" + token + "@host.example/tick"
    head = '[[point]]\nname = "point.host-adapters"\npurpose = "a fixture point"\ncontract = "none"\n'
    row = ('\n[[adapter]]\npoint = "point.host-adapters"\nname = "{}"\n{}\ntenancy = "local"\nretention = "none"\n'
           'region = "local"\ngrant = {{ service = "local", scopes = [], secret = "anonymous" }}\n')
    with tempfile.TemporaryDirectory() as tmp:
        reg = pathlib.Path(tmp, "points.toml")
        reg.write_text(head + row.format("notick", 'remote-time = "http-date"')
                       + row.format("ntp", 'tick = "gov-resume-tick"\nremote-time = "ntp"')
                       + row.format("userinfo", f'tick = "{url}"\nremote-time = "none"'),
                       encoding="utf-8", newline="\n")
        rc, out = run_hosts("--check", str(reg))
    check("13 AC2 three refused rows print three refusals naming each, exit 1, the token never printed",
          rc == 1 and "3 host row(s), 3 refused" in out and "host-adapters/notick · no tick" in out
          and "host-adapters/ntp · remote-time 'ntp'" in out and "host-adapters/userinfo · tick carries" in out
          and token not in out, (rc, out))
    probe = "schtasks" if os.name == "nt" else "crontab"
    with tempfile.TemporaryDirectory() as tmp:
        stubs = pathlib.Path(tmp)
        for tool in ("uname", "grep"):
            real = shutil.which(tool)
            (stubs / tool).write_text(f'#!/bin/sh\nexec "{pathlib.Path(real).as_posix()}" "$@"\n', encoding="utf-8",
                                      newline="\n")
            os.chmod(stubs / tool, 0o755)
        env = {**SCRATCH_ENV, "PATH": str(stubs), "GOV_BASH": hosts.resolve_bash()}
        for body, want_rc, want, arm in (
                ("echo '*/30 * * * * bash resume-tick.sh'\nexit 0", 0, "· ready", "listing the tick prints ready"),
                ("exit 1", 1, "· not registered", "listing nothing prints not registered, exit 1"),
                (None, 2, "· could not ask · ", "absent prints could not ask, exit 2")):
            (stubs / probe).unlink(missing_ok=True)
            if body is not None:
                (stubs / probe).write_text(f"#!/bin/sh\n{body}\n", encoding="utf-8", newline="\n")
                os.chmod(stubs / probe, 0o755)
            rc, out = run_hosts("ready", "os-scheduler", env=env)
            check(f"13 AC3 a stub {probe} {arm}", rc == want_rc and want in out, (rc, out))


#: The stand-in for `cadence.py` beside the hook under test: it says what it was handed, waits, and fails. Its guard keeps it
#: quiet where `kits_cut.py` imports it.
FX_TICK_STUB = """import json, os, sys, time
if __name__ == "__main__":
    print("stub · " + json.dumps([sys.argv[1:]] + [os.environ.get(k) for k in (
        "GOV_TICK_HOST", "GOV_SESSION_ID", "CLAUDE_CODE_SESSION_ID")]), flush=True)
    time.sleep(%d)
    sys.exit(3)
"""


def test_session_tick():
    """DEPL-dShippedRelease-3 AC11: `session-tick.sh` in a copy of this kit whose `cadence.py` is FX_TICK_STUB. The hook's
    pipes are read to their end, so a child that held one would hold this call for as long as the stub sleeps. Red against a
    tick run in the foreground, one that keeps the hook's stdout, and one that runs with no session id."""
    said_by = "DEPL-dShippedRelease-3 AC11 "
    nap = 12
    with build_scratch_dir() as tmp:
        root = pathlib.Path(tmp)
        kit = root / "gov" / HERE.name
        shutil.copytree(HERE, kit, ignore=shutil.ignore_patterns("__pycache__", "fixtures", "selftest.py", "*.test.sh"))
        p = subprocess.run([hosts.resolve_bash(), str(kit / "session-tick.sh")], cwd=tmp, input=b"{}", capture_output=True,
                           env={**SCRATCH_ENV, "GIT_CEILING_DIRECTORIES": str(root)}, timeout=120)
        check(said_by + "outside a git repository the hook exits 0 and says no tick ran", (p.returncode, p.stdout + p.stderr) == (
            0, b"session-tick: no git repository holds this hook, so no tick ran\n"), (p.returncode, p.stdout + p.stderr))
        subprocess.run(["git", "init", "-q", str(root)], env=SCRATCH_ENV, check=True, timeout=60)
        (kit / "cadence.py").write_text(FX_TICK_STUB % nap, encoding="utf-8", newline="\n")
        log = root / ".git" / "gov" / "session-tick.log"

        def run_hook(payload, **env):
            log.unlink(missing_ok=True)
            began = time.monotonic()
            p = subprocess.run([hosts.resolve_bash(), str(kit / "session-tick.sh")], cwd=tmp, input=payload, capture_output=True,
                               env={**SCRATCH_ENV, **env}, timeout=120)
            return p.returncode, p.stdout + p.stderr, time.monotonic() - began

        def read_log(last):
            for _turn in range(240):
                text = log.read_text(encoding="utf-8", errors="replace") if log.is_file() else ""
                if last in text:
                    break
                time.sleep(0.5)
            return text
        rc, out, took = run_hook(json.dumps({"session_id": "s-hook", "source": "startup"}).encode())
        check(said_by + "the hook exits 0, prints nothing and returns while its tick still sleeps", (rc, out) == (0, b"") and took < nap,
              (rc, out, took))
        text = read_log("not installed")
        check(said_by + "the stub reads the host and the payload's session id under both names",
              'stub · [["tick"], "session-start", "s-hook", "s-hook"]' in text, text)
        check(said_by + "a tick that fails is said in the log, and the cut's session half runs after it",
              "session-tick — cadence.py tick exited 3" in text and "kits.cut — not installed: no deployer here" in text, text)
        for label, payload, env, line in (("no payload", b"", {}, "the payload names no session"),
                                          ("a payload that is no JSON", b"{", {}, "the payload names no session"),
                                          ("an id no session can have", b'{"session_id": "../x"}', {}, "the payload names no session"),
                                          ("no python", b'{"session_id": "s"}', {"GOV_PYTHON": "/no/python"}, "")):
            if label == "no python":   # an override that is set and does not run still falls to the launchers, so PATH loses them
                env["PATH"] = os.pathsep.join(d for d in SCRATCH_ENV.get("PATH", "").split(os.pathsep) if not any(
                    pathlib.Path(d, n).exists() for n in ("python", "python3", "py", "python.exe", "python3.exe", "py.exe")))
                line = "no tick"
            rc, out, _took = run_hook(payload, **env)
            text = read_log(line)
            check(said_by + f"{label} exits 0 and runs no tick", rc == 0 and out == b"" and line in text and "stub · " not in text,
                  (rc, out, text[-400:]))
        settings = root / ".claude" / "settings.json"
        settings.parent.mkdir()
        settings.write_text("{}\n", encoding="utf-8")
        merge = kit.parent / "settings-merge.py"
        shutil.copyfile(HERE.parent / merge.name, merge)
        frags = [str(kit / f"{name}.fragment.json") for name in ("session-binding", "session-tick")]
        p = subprocess.run([sys.executable, str(merge), str(settings), *(w for f in frags for w in ("--fragment", f))], cwd=tmp,
                           env=SCRATCH_ENV, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        table = settings.parent / "hook-packs.json"
        rows = json.loads(table.read_text(encoding="utf-8"))["events"]["SessionStart"] if table.is_file() else []
        check(said_by + "settings-merge wires the fragment on a scratch target, after the binding's",
              p.returncode == 0 and [r["name"] for r in rows] == ["session-binding", "session-tick"]
              and rows[1]["matcher"] == "startup|resume" and "session-tick.sh" in rows[1]["command"], (p.stdout + p.stderr, rows))


#: The deployer and the policy kit beside `kits_cut.py`: one logs what it was asked and exits as told, one answers the values planted.
FX_CUT_STUB = """import json, os, sys
open(os.environ["FX_LOG"], "a", encoding="utf-8").write(json.dumps(sys.argv[1:]) + "\\n")
sys.exit(int(os.environ["FX_CUT"]))
"""
FX_POLICY_STUB = """import json, os, sys
value = json.loads(os.environ["FX_KEYS"]).get(sys.argv[2]) if sys.argv[1] == "get" else None
print(value or "policy: refused")
sys.exit(0 if value else 2)
"""


def test_cut_session():
    """The closing review of dShippedRelease, M11: `kits_cut.py session` where a deployer is installed, over each value it decides by.
    It cuts where a day's row would cap the cadence, says that there is nothing to do under any other, refuses a key that is unread, and
    hands the deployer's exit on; `tick` asks no key. Red against the condition inverted, and against it gone."""
    with build_scratch_dir() as tmp:
        root = pathlib.Path(tmp)
        kit, log = root / "gov" / HERE.name, root / "log"
        shutil.copytree(HERE, kit, ignore=shutil.ignore_patterns("__pycache__", "fixtures", "selftest.py", "*.test.sh"))
        for home, name, text in (("govkit", "govkit.py", FX_CUT_STUB), ("policy", "policy.py", FX_POLICY_STUB)):
            (kit.parent / home).mkdir()
            (kit.parent / home / name).write_text(text, encoding="utf-8", newline="\n")

        def run_cut(verb, value, watch, code=0):
            log.unlink(missing_ok=True)
            p = subprocess.run([sys.executable, str(kit / "kits_cut.py"), verb], cwd=tmp, capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=120, env={
                                   **SCRATCH_ENV, "FX_LOG": str(log), "FX_CUT": str(code),
                                   "FX_KEYS": json.dumps({"kits.cadence": value, "kits.watch-cadence": watch})})
            calls = log.read_text(encoding="utf-8").splitlines() if log.is_file() else []
            return p.returncode, calls, (p.stdout + p.stderr).replace("\r", "").strip()
        cut = ['["cut", "--tick"]']
        for value, watch in (("every-landing", "weekly"), ("every-landing", "every-session"), ("owner-cut", "every-session")):
            got = run_cut("session", value, watch)
            check(f"M11 kits.cadence {value} with kits.watch-cadence {watch} cuts once at a session's start", got == (0, cut, ""), got)
        for value, watch in (("daily", "every-session"), ("weekly", "every-session"), ("owner-cut", "weekly"), ("owner-cut", "daily")):
            got = run_cut("session", value, watch)
            check(f"M11 kits.cadence {value} with kits.watch-cadence {watch} calls nothing, and says so", got == (
                0, [], f"kits.cut — nothing for a session's start · kits.cadence {value} · kits.watch-cadence {watch}"), got)
        for value, watch, key in (("", "every-session", "kits.cadence"), ("every-landing", "", "kits.watch-cadence")):
            got = run_cut("session", value, watch)
            check(f"M11 {key} unread exits 2 and calls nothing", got == (2, [], f"kits.cut — refused · {key} is unread"), got)
        got = [run_cut("session", "every-landing", "weekly", 7), run_cut("tick", "", "", 7), run_cut("tick", "daily", "weekly")]
        check("M11 the deployer's exit is handed on, and a tick asks no key", got == [(7, cut, ""), (7, cut, ""), (0, cut, "")], got)


def set_session_node(clone, sid, tag, env):
    """Bind session `sid` in `clone` to the fleet tag `tag`, the writer the record door asks of a governed write."""
    subprocess.run([sys.executable, str(HERE / "session_binding.py"), "set", sid, "node", tag], cwd=clone, env=env,
                   capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)


def test_cadence():
    """TOOL-dWellOiledMachine-1000 AC1: `cadence.py period every-session` keys the session at any instant and is
    refused with none. TOOL-dWellOiledMachine-13 AC4-AC7: `cadence.py period` at three instants; then `cadence.py
    run` from two clones of one bare remote under the system temp dir, RUN_CLAIMS on, each its own session, over a
    stub argv appending a line to a marker: A runs the period and B finds it witnessed (AC5); a first read patched to answer
    the pre-release state, from B and then from A, after A landed it, and two clones started together (AC6); a
    period no record names runs, a run exiting 1 hands it over and the next wake runs it (AC7). Red against a
    `run_cadence_period` skipping its first read and its parent check: A's second wake runs the stub again."""
    def run_period(*args, sid=None):
        p = subprocess.run([sys.executable, str(HERE / "cadence.py"), "period", *args],
                           env={**SCRATCH_ENV, **({} if sid is None else {"GOV_SESSION_ID": sid})},
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        return p.stdout.strip() if p.returncode == 0 else f"exit {p.returncode} {p.stdout.strip()}"
    got = (run_period("weekly", "--at", "2026-10-26T00:00:00Z"), run_period("weekly", "--at", "2026-12-31T12:00:00Z"),
           run_period("daily", "--at", "2026-10-26T00:00:00Z"))
    check("13 AC4 the ISO week 2026-W44 and 2026-W53, and the ISO date 2026-10-26", got == ("2026-W44", "2026-W53",
                                                                                          "2026-10-26"), got)
    got = [run_period("every-session", "--at", at, sid="6c1e0a2b-77d4")
           for at in ("2026-10-26T00:00:00Z", "2026-12-31T12:00:00Z")]
    check("1000 AC1 every-session keys the session, the same at two instants", got == ["s-a9b13c9a211b"] * 2, got)
    got = [run_period("every-session", sid=sid) for sid in (None, "")]
    check("1000 AC1 every-session with GOV_SESSION_ID unset or empty is refused by name",
          all(g.startswith("exit 2 ") and "GOV_SESSION_ID" in g for g in got), got)
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        origin, marker = root / "origin.git", root / "marker"
        def run_git(*args, cwd=root):
            return subprocess.run(["git", *args], cwd=cwd, env=SCRATCH_ENV, capture_output=True, text=True,
                                  encoding="utf-8", errors="replace", timeout=60)
        run_git("init", "-q", "--bare", "-b", "main", str(origin))
        for c in ("a", "b"):
            if c == "a":
                run_git("init", "-q", "-b", "main", "a")
            else:
                run_git("clone", "-q", str(origin), "b")
            for kv in (("user.email", "t@t"), ("user.name", "t"), ("core.autocrlf", "false")):
                run_git("config", *kv, cwd=root / c)
            if c == "a":
                (root / "a" / ".unattended.conf").write_text('MEMORY_ROOT=memory\nRUN_CLAIMS="on"\n', encoding="utf-8",
                                                             newline="\n")
                run_git("add", "-A", cwd=root / "a")
                run_git("commit", "-q", "--no-verify", "-m", "base", cwd=root / "a")
                run_git("remote", "add", "origin", str(origin), cwd=root / "a")
                run_git("push", "-q", "origin", "main", cwd=root / "a")
            run_git("remote", "set-head", "origin", "-a", cwd=root / c)
        (root / "stub.py").write_text('import sys\nopen(sys.argv[1], "a").write("x\\n")\nsys.exit(int(sys.argv[2]))\n',
                                      encoding="utf-8", newline="\n")
        def derive_env(c):
            return {**SCRATCH_ENV, "USERNAME": "daily-agent", "USER": "daily-agent", "GOV_RUNLOG": "0",
                    "CLAUDE_CODE_SESSION_ID": f"s{c}"}
        for c in ("a", "b"):   # both run as the user of fleet tag `a`
            set_session_node(root / c, f"s{c}", "a", derive_env(c))
        def derive_argv(period, code="0", patched=False):
            stub = [sys.executable, str(root / "stub.py"), str(marker), code]
            if not patched:
                return [sys.executable, str(HERE / "cadence.py"), "run", "nightly-audit", "--period", period, "--", *stub]
            return [sys.executable, "-c", f"import sys; sys.path.insert(0, {str(HERE)!r}); import cadence; "
                    "cadence.read_cadence_witness = lambda c, p: (None, ''); "
                    f"sys.exit(cadence.run_cadence_period('nightly-audit', {period!r}, {stub!r}))"]
        def run_wake(c, period, code="0", patched=False):
            p = subprocess.run(derive_argv(period, code, patched), cwd=root / c, env=derive_env(c), capture_output=True,
                               text=True, encoding="utf-8", errors="replace", timeout=600)
            return p.returncode, (p.stdout + p.stderr).replace("\r", "")
        def measure_runs():
            return len(marker.read_text(encoding="utf-8").splitlines()) if marker.is_file() else 0
        def read_status(period):
            body = run_git("--git-dir", str(origin), "log", "-1", "--format=%B",
                           f"refs/gov/leases/run/nightly-audit/{period}", "--").stdout
            return next((ln[len("status: "):].strip() for ln in body.splitlines() if ln.startswith("status: ")), None)
        ra, rb = run_wake("a", "2026-W44"), run_wake("b", "2026-W44")
        check("13 AC5 A runs the period, landed on the remote, and B prints witnessed, the stub run once",
              "· ran · exit 0 · landed" in ra[1] and read_status("2026-W44") == "landed" and "· witnessed by" in rb[1]
              and measure_runs() == 1, (ra, rb, measure_runs()))
        rb, ra = run_wake("b", "2026-W44", patched=True), run_wake("a", "2026-W44", patched=True)
        check("13 AC6 a read before A's release and a take after it, from B and from A, print witnessed, run once",
              "· witnessed by" in rb[1] and "· witnessed by" in ra[1] and measure_runs() == 1
              and read_status("2026-W44") == "landed", (rb, ra, measure_runs()))
        marker.unlink(missing_ok=True)
        both = [subprocess.Popen(derive_argv("2026-W46"), cwd=root / c, env=derive_env(c), stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
                for c in ("a", "b")]
        outs = [p.communicate(timeout=600)[0] for p in both]
        landed = run_git("--git-dir", str(origin), "log", "--format=%B", "refs/gov/leases/run/nightly-audit/2026-W46",
                         "--").stdout.count("status: landed")
        check("13 AC6 two clones started together: one run, one landed record", measure_runs() == 1 and landed == 1
              and sum("· ran ·" in o for o in outs) == 1, (outs, measure_runs(), landed))
        marker.unlink(missing_ok=True)
        r1 = run_wake("a", "2026-W45", code="1")
        st = read_status("2026-W45")
        r2 = run_wake("b", "2026-W45")
        check("13 AC7 an absent record runs, a run exiting 1 reads released, and the next wake runs it again",
              "· ran · exit 1 · released" in r1[1] and st == "released" and "· ran · exit 0 · landed" in r2[1]
              and measure_runs() == 2, (r1, st, r2, measure_runs()))


FACTS_STUB = ("import facts, sys, time\nfacts.read_remote_time = lambda host, port=443: time.time() + 11\n"
              "sys.exit(facts.main(sys.argv[1:]))\n")
EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"


def test_facts():
    """TOOL-dWellOiledMachine-15 AC1-AC6, each case under its own scratch `GOV_NODE_HOME`. Red against a writer
    that drops the first section, a reader taking a newer major, an unmeasured offset written as 0, an unset
    autocrlf written as false, a claim record without `clock-offset`, an age pass with the corrected rule removed
    (the skewed holder reads live under a one-hour bound), and one reading the two rules' OR as AND (the
    misreporting holder reads live)."""
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        home = root / "home"
        env = {**SCRATCH_ENV, "GOV_NODE_HOME": str(home)}

        def run_facts(*args, extra=None, prog=None):
            argv = [sys.executable, *(["-c", prog] if prog else [str(HERE / "facts.py")]), *args]
            p = subprocess.run(argv, cwd=HERE, env={**env, **(extra or {})}, capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=300)
            return p.returncode, (p.stdout + p.stderr).replace("\r", "")

        def read_facts():
            path = home / "facts.toml"
            return tomllib.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}

        def run_git(*args, cwd=root):
            return subprocess.run(["git", *args], cwd=cwd, env=SCRATCH_ENV, capture_output=True, text=True,
                                  encoding="utf-8", errors="replace", timeout=60)

        rc, out = run_facts(prog="import facts\nfacts.write_node_fact('clock', {'offset-seconds': 11, 'read-utc': "
                            "'2026-12-05T00:00:00Z', 'source': 'http-date'})\nfacts.write_node_fact('binary', "
                            "{'binary': 'git', 'version': '2.47', 'path': 'C:/git.exe', 'interpreters': ['bash']})\n"
                            "d = facts.read_node_facts()\nprint(d['clock']['offset-seconds'], len(d['binary']))\n")
        check("15 AC1 [clock] then a [[binary]] row: both read back, the file parsing whole",
              rc == 0 and out.strip() == "11 1" and read_facts().get("binary", [{}])[0].get("path") == "C:/git.exe",
              (rc, out))
        (home / "facts.toml").write_text('schema = "2.0"\n', encoding="utf-8", newline="\n")
        rc, out = run_facts(prog="import facts\ntry:\n    facts.read_node_facts()\nexcept ValueError as e:\n"
                            "    print('refused', e)\n")
        check("15 AC1 a planted schema 2.0 is refused naming the file",
              rc == 0 and out.startswith("refused") and "facts.toml" in out and "2.0" in out, (rc, out))
        (home / "facts.toml").unlink()

        origin, repo = root / "o.git", root / "a"
        run_git("init", "-q", "--bare", "-b", "main", str(origin))
        run_git("init", "-q", "-b", "main", "a")
        for kv in (("user.email", "t@t"), ("user.name", "t"), ("core.autocrlf", "false")):
            run_git("config", *kv, cwd=repo)
        (repo / ".unattended.conf").write_text('MEMORY_ROOT=memory\nRUN_CLAIMS="on"\n', encoding="utf-8", newline="\n")
        (repo / ".governance").mkdir()

        def write_expiry(hours):
            (repo / ".governance" / "policy.toml").write_text(f"[leases]\nexpiry-hours = {hours}\n", encoding="utf-8",
                                                              newline="\n")
            run_git("add", "-A", cwd=repo)
            run_git("commit", "-q", "--no-verify", "-m", f"expiry {hours}", cwd=repo)
            run_git("push", "-q", "origin", "main", cwd=repo)
            run_git("fetch", "-q", "origin", cwd=repo)
        run_git("remote", "add", "origin", str(origin), cwd=repo)
        write_expiry(1)
        run_git("remote", "set-head", "origin", "-a", cwd=repo)

        rc, out = run_facts("measure-clock", "--repo", str(repo))
        clock = read_facts().get("clock", {})
        check("15 AC2 a local-path remote writes offset `-`, never 0, with source naming the local remote",
              rc == 0 and clock.get("offset-seconds") == "-" and "local path" in clock.get("source", ""), (rc, out, clock))
        run_git("remote", "set-url", "origin", "https://example.invalid/r.git", cwd=repo)
        rc, out = run_facts("measure-clock", "--repo", str(repo), prog=FACTS_STUB)
        clock = read_facts().get("clock", {})
        check("15 AC2 read_remote_time stubbed 11 s ahead writes offset-seconds 11, source http-date",
              rc == 0 and clock.get("offset-seconds") == 11 and clock.get("source") == "http-date", (rc, out, clock))
        run_git("remote", "set-url", "origin", str(origin), cwd=repo)

        cc = root / "cc"
        cc.mkdir()
        (cc / "settings.json").write_text(json.dumps({"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [
            {"type": "command", "command": "node guard.js"}]}]}}), encoding="utf-8")
        gcfg = root / "global.gitconfig"
        gcfg.write_text("", encoding="utf-8")
        isolated = {"CLAUDE_CONFIG_DIR": str(cc), "GIT_CONFIG_GLOBAL": str(gcfg), "GIT_CONFIG_NOSYSTEM": "1"}
        run_git("config", "core.autocrlf", "true", cwd=repo)
        rc, out = run_facts("measure-node", "--repo", str(repo), extra=isolated)
        doc = read_facts()
        guards = doc.get("user-guard", [])
        check("15 AC6 autocrlf true, a numeric start-ms and one [[user-guard]] row with on-failure absent",
              rc == 0 and doc.get("git", {}).get("autocrlf") == "true"
              and isinstance(doc.get("process", {}).get("start-ms"), int) and len(guards) == 1
              and guards[0].get("on-failure") == "absent" and guards[0].get("event") == "PreToolUse", (rc, out, doc))
        run_git("config", "--unset", "core.autocrlf", cwd=repo)
        rc, out = run_facts("measure-node", "--repo", str(repo), extra=isolated)
        check("15 AC6 an unset autocrlf is written `-`, never false",
              rc == 0 and read_facts().get("git", {}).get("autocrlf") == "-", (rc, out, read_facts()))
        rc, out = run_facts("measure-node", "--due", "--repo", str(repo), extra=isolated)
        check("15 S6 measure-node --due under a day old measures nothing", rc == 0 and "not due" in out, (rc, out))
        run_git("config", "core.autocrlf", "false", cwd=repo)

        tick = launch.resolve_kit_dir("unattended", "unattended.sh", HERE) / "unattended.sh"
        bash = hosts.resolve_bash(str(tick))
        drv_env = {**env, "USERNAME": "daily-agent", "USER": "daily-agent", "GOV_RUNLOG": "0",
                   "CLAUDE_CODE_SESSION_ID": "sfacts"}
        set_session_node(repo, "sfacts", "a", drv_env)

        def run_driver(*args):
            p = subprocess.run([bash, str(tick), *args], cwd=repo, env=drv_env, capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=600)
            return p.returncode, (p.stdout + p.stderr).replace("\r", "")

        def read_record(slug):
            return run_git("--git-dir", str(origin), "log", "-1", "--format=%B", f"refs/gov/leases/{slug}/build",
                           "--").stdout.replace("\r", "").splitlines()

        def write_own(offset):
            (home / "facts.toml").unlink(missing_ok=True)
            if offset is not None:
                (home / "facts.toml").write_text(f'schema = "1.0"\n\n[clock]\noffset-seconds = {offset}\n'
                                                 'read-utc = "2026-12-05T00:00:00Z"\nsource = "http-date"\n',
                                                 encoding="utf-8", newline="\n")
        write_own(-3600)
        r1 = run_driver("--lease", "acquire", "build", "skewed")
        write_own(None)
        r2 = run_driver("--lease", "acquire", "build", "plain")
        check("15 AC3 the record carries clock-offset -3600 from the facts, and `-` with no facts file",
              "clock-offset: -3600" in read_record("skewed") and "clock-offset: -" in read_record("plain"), (r1, r2))
        run_git("--git-dir", str(origin), "update-ref", "-d", "refs/gov/leases/skewed/build")
        run_git("--git-dir", str(origin), "update-ref", "-d", "refs/gov/leases/plain/build")

        def render_utc(t):
            return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))

        def write_holder_claim(slug, beat, offset):
            msg = (f"gov-claim {slug}/build\n\nslug: {slug}\nnode: other\nhost: h\nsession: s9\nkeepalive: k\n"
                   f"status: live\nlease-utc: {render_utc(beat)}\nbeat-utc: {render_utc(beat)}\nepoch: 1\n"
                   f"kind: build\nfleet-tag: z\nrenews: yes\nwitness: -\noffer: -\noffer-deadline: -\nlast-fetch: -\nclock-offset: {offset}\n")
            c = subprocess.run(["git", "--git-dir", str(origin), "-c", "user.name=t", "-c", "user.email=t@t",
                                "commit-tree", EMPTY_TREE], input=msg, env=SCRATCH_ENV, capture_output=True, text=True,
                               encoding="utf-8", timeout=60).stdout.strip()
            run_git("--git-dir", str(origin), "update-ref", f"refs/gov/leases/{slug}/build", c)
            return c
        now = time.time()
        write_holder_claim("ahead", now - 5400 + 3600, -3600)   # its clock an hour ahead, its beat 90 true minutes ago
        liar = write_holder_claim("liar", now, 360000)          # misreports its offset, its beat first sighted 25 hours ago
        with open(repo / ".git" / "gov-feed.log", "a", encoding="utf-8", newline="\n") as fh:
            fh.write(f"900\trefs/gov/leases/liar/build\tleases\t{EMPTY_TREE}\t{liar}\t{render_utc(now - 25 * 3600)}\n")

        def read_verdicts():
            rc, out = run_driver("--claims")
            return {f[0]: f[4] for f in (ln.split("\t") for ln in out.splitlines()) if len(f) == 5}, (rc, out)
        write_own(0)
        got, seen = read_verdicts()
        check("15 AC4 a holder an hour ahead, its beat 90 true minutes old and sighted now, reads stale under 1 hour",
              got.get("ahead") == "stale", (got, seen))
        write_own(None)
        got, seen = read_verdicts()
        check("15 AC4 with this node's offset unmeasured the observer rule judges alone, and it reads live",
              got.get("ahead") == "live", (got, seen))
        write_own(0)
        write_expiry(24)
        got, seen = read_verdicts()
        check("15 AC5 a holder misreporting clock-offset 360000, unrenewed for 25 hours under 24, reads stale",
              got.get("liar") == "stale" and got.get("ahead") == "live", (got, seen))


def test_conformance():
    """TOOL-dWellOiledMachine-36 AC1, AC3-AC9, AC11, AC13 over the recorded and synthetic replay records under
    `fixtures/conformance/`, each doctored copy, fixture facts and policy files. Red against a
    `derive_conformance_rows` stubbed to copy the record's claims (the doctored schema reads yes), a
    `resolve_binary` ignoring `conforms` (the non-conforming pin is answered) and a `write_capability_rows`
    keeping only `unmeasured` rows (the spike write drops `hook-bash`)."""
    import conformance
    rec = HERE / "fixtures" / "conformance"
    claude, codex = rec / "claude-code-2.1.332", rec / "codex-0.0.0"

    def read_rows(d):
        return {name: (value, extras) for name, value, extras in conformance.derive_conformance_rows(d)[1]}

    def run_conf(*args, cwd=HERE, extra=None):
        p = subprocess.run([sys.executable, str(HERE / "conformance.py"), *args], cwd=cwd,
                           env={**SCRATCH_ENV, **(extra or {})}, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=300)
        return p.returncode, (p.stdout + p.stderr).replace("\r", "")

    def write_lines(path, rows):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8", newline="\n")

    rc, out = run_conf("run", "--replay", str(rec))
    got = read_rows(claude)
    check("36 AC1 the synthetic claude-code 2.1.332 record derives its five launch rows as it states, exit 0",
          rc == 0 and "differs" not in out and [got[n][0] for n in ("program-launch", "preset-session-id", "resume",
                                                                     "headless-fork", "schema-return")]
          == ["yes", "unmeasured", "unmeasured", "unmeasured", "yes"], (rc, out))
    claimed = tomllib.loads((claude / "record.toml").read_text(encoding="utf-8"))["claims"]
    check("56 AC4 the claude-code 2.1.332 record's four credential cases derive credential-read and bare-default "
          "as it claims them, and the codex record reads both unmeasured",
          [got[n][0] for n in ("credential-read", "bare-default")]
          == [claimed.get("credential-read"), claimed.get("bare-default")]
          == ["setup-token=env:CLAUDE_CODE_OAUTH_TOKEN; oauth-shared=harness-store; api-key=env:ANTHROPIC_API_KEY", "no"]
          and [read_rows(codex)[n][0] for n in ("credential-read", "bare-default")] == ["unmeasured"] * 2,
          [got.get(n) for n in ("credential-read", "bare-default")])
    with tempfile.TemporaryDirectory() as tmp:
        cc, cx = pathlib.Path(tmp, "cc"), pathlib.Path(tmp, "cx")
        shutil.copytree(claude, cc)
        shutil.copytree(codex, cx)
        shutil.copy(FIX / "red-no-structured" / "workflow-agent" / "result.json", cc / "main" / "result.json")
        rc, out = run_conf("run", "--replay", str(cc))
        check("36 AC1 with structured_output removed, as red-no-structured plants, schema-return reads no, exit 1",
              rc == 1 and "schema-return · no" in out and "differs · claude-code 2.1.332 · schema-return" in out, (rc, out))
        ce = pathlib.Path(tmp, "ce", claude.name)
        shutil.copytree(claude, ce)
        stream = ce / "main" / "stream.jsonl"
        stream.write_bytes(b'{"type": "system", "subtype": "init", "session_id": "s-1"}\n' + stream.read_bytes())
        rc, planted = run_conf("run", "--replay", str(ce))
        shipped = run_conf("run", "--replay", str(claude))
        chk = subprocess.run([sys.executable, str(HERE / "harness.py"), "--check"], env=SCRATCH_ENV,
                             capture_output=True, timeout=120)
        check("67 AC3 a planted system init line derives start-event system:session_id, the shipped record reads "
              "it unmeasured, exit 0, and both shipped tables check clean",
              "conformance — claude-code 2.1.332 · start-event · system:session_id" in planted
              and shipped[0] == 0 and "start-event · unmeasured" in shipped[1] and chk.returncode == 0,
              (planted, shipped, chk.returncode))
        gated = {"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "t1", "name": "Bash",
                                                               "input": {"command": "echo conformance-gated"}}]}}
        (cc / "on-failure").mkdir()
        (cc / "on-failure" / "case.toml").write_text('name = "on-failure"\nbinary-version = "2.1.332"\n',
                                                      encoding="utf-8", newline="\n")
        write_lines(cc / "on-failure" / "hooks.jsonl", [{"hook_event_name": "PreToolUse", "probe": "crash", "keys": []}])
        seen = {}
        for denied in (True, False):
            write_lines(cc / "on-failure" / "stream.jsonl", [gated, {"type": "user", "message": {"content": [
                {"type": "tool_result", "tool_use_id": "t1", "is_error": denied, "content": "x"}]}}])
            seen[denied] = read_rows(cc)["on-failure"][0]
        check("36 AC3 a crashing hook under onFailure reads yes where the gated call was denied, no where it ran",
              seen == {True: "yes", False: "no"}, seen)
        got = read_rows(cx)["hook-trust"][0]
        with open(cx / "hook-trust" / "hooks.jsonl", "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps({"hook_event_name": "SessionStart", "probe": "edited", "keys": []}) + "\n")
        check("36 AC4 the synthetic codex hook edited after trust reads skipped-after-edit, and planted as fired "
              "reads ran-after-edit", (got, read_rows(cx)["hook-trust"][0]) == ("skipped-after-edit", "ran-after-edit"),
              (got, read_rows(cx)["hook-trust"]))
        write_lines(cc / "main" / "hooks.jsonl", [{"hook_event_name": "PreToolUse", "probe": "hook-bash", "keys": [],
                                                   "bash": "C:/Program Files/Git/usr/bin/bash.exe",
                                                   "path": ["/usr/local/bin"], "resolved": {"sed": "", "awk": "/usr/bin/awk",
                                                   "grep": "/usr/bin/grep", "mktemp": "/usr/bin/mktemp"}, "timeout": ""}])
        got = read_rows(cc)["hook-bash"]
        check("36 AC5 a hook bash with no sed on its PATH records that bash and lists sed missing",
              got[0] == "C:/Program Files/Git/usr/bin/bash.exe" and got[1]["missing"] == ["sed"]
              and got[1]["timeout"] == "absent", got)
        # AC6: two conforming claude rows and a pinned one that does not conform, under a scratch node home.
        home, bindir = pathlib.Path(tmp, "home"), pathlib.Path(tmp, "bin")
        bindir.mkdir()
        stub = bindir / ("claude.exe" if os.name == "nt" else "claude")  # shutil.which's own rule per platform
        stub.write_bytes(b"")
        stub.chmod(0o755)
        on_path = stub.as_posix()
        for ver, path, ok in (("2.1.292", on_path, True), ("2.1.299", "C:/apps/claude-299/claude.exe", True),
                              ("2.1.301", "C:/pinned/claude.exe", False)):
            facts.write_node_fact("binary", {"binary": "claude", "version": ver, "path": path, "conforms": ok}, home)
        repo = pathlib.Path(tmp, "r0")
        build_scratch_repo(repo)
        env = {"GOV_NODE_HOME": str(home), "PATH": str(bindir) + os.pathsep + SCRATCH_ENV.get("PATH", "")}
        r1 = run_conf("binary", "claude-code", cwd=repo, extra=env)
        r2 = run_conf("binary", "claude-code", "--value", "path", cwd=repo, extra=env)
        try:
            conformance.resolve_binary("claude-code", "C:/pinned/claude.exe", home=home)
            pinned = "answered"
        except conformance.ConformanceRefused as exc:
            pinned = str(exc)
        check("36 AC6 the default answers the 2.1.299 path, `path` the PATH binary, and a non-conforming pin refuses",
              r1[0] == 0 and "C:/apps/claude-299/claude.exe · 2.1.299" in r1[1] and "binary — NOTE · " in r1[1]
              and r2[0] == 0 and f"{on_path} · 2.1.292" in r2[1]
              and pinned == "binary — none conforming · claude-code · C:/pinned/claude.exe", (r1, r2, pinned))
        repo = pathlib.Path(tmp, "r1")
        build_scratch_repo(repo, body='[runtime]\nharnesses = ["claude-code"]\n')
        agent = {"AI_AGENT": "claude-code_2-1-308_agent"}
        auto = conformance.resolve_owner_harness(env=agent, cwd=repo)
        try:
            named = conformance.resolve_owner_harness("codex", env=agent, cwd=repo)
        except conformance.ConformanceRefused as exc:
            named = str(exc)
        check("36 AC7 auto answers claude-code under its AI_AGENT, and codex handed as the value is refused, unlisted",
              auto == "claude-code" and named.startswith("owner-harness — refused · codex · not in runtime.harnesses"),
              (auto, named))
        # AC8's `all` half: any finite retention warns under `runtime.journal = "all"`, an unmeasured one too.
        tables = pathlib.Path(tmp, "tables")
        tables.mkdir()
        for t in ("claude-code.toml", "codex.toml"):
            shutil.copy(HERE / "harnesses" / t, tables / t)
        repo = pathlib.Path(tmp, "r2")
        build_scratch_repo(repo, body='[runtime]\njournal = "all"\nharnesses = ["claude-code", "codex"]\n')
        r_un = run_conf("preflight", cwd=repo, extra={"GOV_HARNESS_TABLES": str(tables), "GOV_NODE_HOME": str(home)})
        with open(tables / "claude-code.toml", "a", encoding="utf-8", newline="\n") as f:
            f.write('\n[[capability]]\nname = "transcript-retention"\nvalue = 90\nmeasured-on = "2026-12-05"\n'
                    'binary-version = "2.1.332"\n')
        r_all = run_conf("preflight", cwd=repo, extra={"GOV_HARNESS_TABLES": str(tables), "GOV_NODE_HOME": str(home)})
        check("36 AC8 under runtime.journal all a 90-day retention warns, and an unmeasured one warns unmeasured",
              r_all[0] == 0 and "preflight — warn · claude-code transcripts kept 90 days, shorter than runtime.journal all"
              in r_all[1] and "claude-code transcripts kept for an unmeasured period, against runtime.journal all"
              in r_un[1], (r_un, r_all))
        # AC9: the tree, then a fixture kit shipping a node fragment with no toolchain key and a deploy answer
        # naming no node, each refused, then both repaired; then the runtime kit, its floor a table, ships one too.
        rc, out = run_conf("--check-toolchain")
        check("36 AC9 --check-toolchain over the tree exits 0", rc == 0 and ", 0 refused" in out, (rc, out))
        troot = pathlib.Path(tmp, "t", "tools")
        for kit, desc in (("runtime", '[toolchain]\nnode = "22"\n'), ("ok", 'toolchain = ["node"]\n'), ("fx", 'id = "fx"\n')):
            (troot / kit).mkdir(parents=True)
            (troot / kit / "kit.toml").write_text(desc, encoding="utf-8", newline="\n")
        for kit in ("ok", "fx"):
            (troot / kit / "a.fragment.json").write_text("{}\n", encoding="utf-8", newline="\n")
        (troot.parent / ".governance").mkdir()
        deploy = troot.parent / ".governance" / "deploy.toml"
        deploy.write_text('[answers]\ntoolchain_notes = "bash + python3"\n', encoding="utf-8", newline="\n")
        bad = run_conf("--check-toolchain", str(troot))
        (troot / "fx" / "kit.toml").write_text('id = "fx"\ntoolchain = ["node"]\n', encoding="utf-8", newline="\n")
        deploy.write_text('[answers]\ntoolchain_notes = "bash + python3 · node 22 or newer"\n', encoding="utf-8",
                          newline="\n")
        fixed = run_conf("--check-toolchain", str(troot))
        check("36 AC9 a node fragment with no toolchain key and notes naming no node are each refused, named",
              bad[0] == 1 and "tools/fx/kit.toml · ships a.fragment.json run by node" in bad[1]
              and ".governance/deploy.toml · toolchain_notes names no node" in bad[1] and "2 refused" in bad[1]
              and fixed[0] == 0 and ", 0 refused" in fixed[1], (bad, fixed))
        (troot / HERE.name / "a.fragment.json").write_text("{}\n", encoding="utf-8", newline="\n")
        held = run_conf("--check-toolchain", str(troot))
        check("36 AC9 the runtime kit's floor table declares node for the node fragment it ships",
              held[0] == 0 and ", 0 refused" in held[1], held)
        # AC13: a conformance write, then a spike write, at one version, over a scratch copy of the table.
        prog = ("import harness, spike\n"
                "harness.write_capability_rows('claude-code', [('hook-bash', 'C:/bash.exe', {'missing': []})], "
                "'2.1.292', '2026-12-05')\n"
                "spike.write_rows([('subagent-start', 'yes')], '2.1.292', '2026-12-05')\n")
        shutil.copy(HERE / "harnesses" / "claude-code.toml", tables / "claude-code.toml")
        tenv = {**SCRATCH_ENV, "GOV_HARNESS_TABLES": str(tables)}
        first = subprocess.run([sys.executable, "-c", prog], cwd=HERE, env=tenv, capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=120)
        cap = subprocess.run([sys.executable, str(HERE / "harness.py"), "capability", "claude-code", "hook-bash",
                              "--version", "2.1.292"], env=tenv, capture_output=True, text=True, encoding="utf-8",
                             errors="replace", timeout=120)
        chk = subprocess.run([sys.executable, str(HERE / "harness.py"), "--check", str(tables / "claude-code.toml")],
                             env=tenv, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        subprocess.run([sys.executable, "-c", prog.split("\n")[0] + "\n" + prog.split("\n")[1]], cwd=HERE, env=tenv,
                       capture_output=True, timeout=120)
        text = (tables / "claude-code.toml").read_text(encoding="utf-8")
        check("36 AC13 a spike write after a conformance write keeps the hook-bash row, [install] and a clean check, "
              "and a second conformance write leaves one row",
              first.returncode == 0 and cap.returncode == 0 and cap.stdout.startswith("C:/bash.exe · 2.1.292")
              and "[install]" in text and chk.returncode == 0 and text.count('name = "hook-bash"') == 1,
              (first.stderr[-300:], cap.stdout, chk.stdout, text.count('name = "hook-bash"')))
    src = (HERE / "conformance.py").read_text(encoding="utf-8")
    hits = [ln for ln in src.splitlines() if re.search(r"bypassPermissions|dangerously-skip-permissions|--bare|--safe-mode", ln)]
    check("36 AC11 the fixture's source names no permission- or hook-skipping flag", hits == [], hits)


def run_next(cwd, *args):
    """-> (exit, stdout) of the `next.py` in `cwd`, this kit or a scratch copy of it, run there with `args`
    under the scratch environment: no GOV_BUILD."""
    p = subprocess.run([sys.executable, str(pathlib.Path(cwd, "next.py")), *args], cwd=cwd, env=SCRATCH_ENV,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
    return p.returncode, p.stdout.replace("\r", "")


NEXT_FX = """id = "fx"
home = "fx"

[[command]]
verb = "tail"
run = "tail.sh"

[[command]]
verb = "done"
run = "done.py"
terminal = true

[[command]]
verb = "bare"
run = "bare.py"
"""


def build_next_repo(root, commands=True):
    """A scratch repository at `root` laid out as this tree is, the tool root read from this file's place:
    copies of this kit's `next.py`, `launch.py` and descriptor, `[[command]]` row stripped unless `commands`;
    the policy kit's `policy.py` and the memory-tree kit's baseline ledger factory, which `lists` loads; and a
    kit `fx` of three `[[command]]` rows, one calling the tail, one terminal, one bare (none where not
    `commands`). Committed on main. -> the runtime kit copy's directory."""
    troot = root / HERE.parent.name
    tree = launch.resolve_kit_dir("memory-tree", "legacy_ledger.py", HERE)
    desc = (HERE / "kit.toml").read_text(encoding="utf-8")
    if not commands:
        desc = re.sub(r"(?m)^\[\[command\]\]\n(?:[a-z].*\n)*", "", desc.replace("\r\n", "\n"))
    files = {troot / HERE.name / "kit.toml": desc,
             troot / "fx" / "kit.toml": NEXT_FX if commands else 'id = "fx"\nhome = "fx"\n',
             troot / "fx" / "tail.sh": "#!/usr/bin/env bash\necho tail\npython next.py --tail\n",
             troot / "fx" / "done.py": "print('done')\n", troot / "fx" / "bare.py": "print('bare')\n"}
    for src, dest in ((HERE / "next.py", HERE.name), (HERE / "launch.py", HERE.name), (POLICY / "policy.py", POLICY.name),
                      *((tree / f, tree.name) for f in ("legacy_ledger.py", "coverage_join.py", "backlog.py"))):
        files[troot / dest / src.name] = src.read_text(encoding="utf-8")
    for path, text in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    (root / "memory" / "project").mkdir(parents=True)
    for argv in (["init", "-q"], ["symbolic-ref", "HEAD", "refs/heads/main"], ["add", "-A"],
                 ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--no-verify", "-m", "fx"]):
        subprocess.run(["git", *argv], cwd=root, env=SCRATCH_ENV, capture_output=True, timeout=60)
    return troot / HERE.name


def test_next():
    """TOOL-dWellOiledMachine-2 AC1, AC2, AC4, AC5: the verb over the engine's plants, its tail, and the
    check over a fixture kit's three command rows and the laggard list the factory seeds."""
    def read_next_lines(out):
        return [ln for ln in out.splitlines() if ln.startswith("next — ")]
    act = "next — item.build.base · unit TOOL-tPos-3 · actor command:build.base · key item.build.base@TOOL-tPos-3#"
    for plant, head, want_rc in (("steps", act, 0), ("terminal", "next — none · terminal · ", 0),
                                 ("bad-transition", "next — none · invalid-input · ", 2)):
        rc, out = run_next(HERE, "--fixture", "--plant", plant)
        last = (out.splitlines() or [""])[-1]
        check(f"2 AC1 --plant {plant} ends with its one next — line, exit {want_rc}",
              rc == want_rc and last.startswith(head) and read_next_lines(out) == [last], (rc, out[-600:]))
    rc, out = run_next(HERE, "--tail")
    check("2 AC2 --tail with no slug and no GOV_BUILD prints the unbound line alone, exit 0",
          rc == 0 and out == "next — none · unbound · no build named\n", (rc, out))
    rc, out = run_next(HERE, "--fixture", "--plant", "steps", "--tail")
    check("2 AC2 --fixture --plant steps --tail prints the act line alone",
          rc == 0 and len(out.splitlines()) == 1 and out.startswith(act), (rc, out))
    with tempfile.TemporaryDirectory() as t:
        kit = build_next_repo(pathlib.Path(t, "e"), commands=False)
        rc, out = run_next(kit, "--check-commands")
        check("2 AC4 a tree with no [[command]] row prints unarmed, exit 0", rc == 0 and "· unarmed ·" in out, (rc, out))
        repo = pathlib.Path(t, "r")
        kit = build_next_repo(repo)
        rc, out = run_next(kit, "--check-commands", "--derive")
        check("2 AC4 the bare row is the one laggard, by its command tag", rc == 0 and out == "command.fx.bare\t1\n",
              (rc, out))
        factory = kit.parent / launch.resolve_kit_dir("memory-tree", "legacy_ledger.py", HERE).name / "legacy_ledger.py"
        seed = subprocess.run([sys.executable, str(factory), "seed", "--population", "next-laggards"], cwd=repo,
                              env=SCRATCH_ENV, capture_output=True, text=True, encoding="utf-8", errors="replace",
                              timeout=120)
        rc, out = run_next(kit, "--check-commands")
        check("2 AC5 the list the factory seeds names the bare row, and the check is green",
              seed.returncode == 0 and rc == 0 and "1 laggard(s)" in out and "green" in out,
              (seed.stdout, seed.stderr, rc, out))
        bare = kit.parent / "fx" / "bare.py"
        bare.write_text("import subprocess\nsubprocess.run(['python', 'next.py', '--tail'])\n", encoding="utf-8")
        rc, out = run_next(kit, "--check-commands")
        check("2 AC5 the bare row calling the tail reds the stale name, exit 1",
              rc == 1 and "command.fx.bare: stale" in out, (rc, out))
        bare.write_text("print('bare')\n", encoding="utf-8")
        desc = kit.parent / "fx" / "kit.toml"
        desc.write_text(NEXT_FX + '\n[[command]]\nverb = "bare2"\nrun = "bare.py"\n', encoding="utf-8", newline="\n")
        rc, out = run_next(kit, "--check-commands")
        check("2 AC5 a new bare row the list lacks reds, exit 1",
              rc == 1 and "command.fx.bare2: " in out and "command.fx.bare:" not in out, (rc, out))


def test_act():
    """TOOL-dWellOiledMachine-32 AC1-AC6 and -67 AC1-AC2: `act.py --fixture`, its planted adapter tables
    (`yes`, `returned`, `unmeasured`, `no`, `returned` with no start-event row), its `--case shipped-table` run
    and three stub binaries over a scratch repository, every case held."""
    p = subprocess.run([sys.executable, str(HERE / "act.py"), "--fixture"], cwd=HERE, env=SCRATCH_ENV,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
    out = p.stdout.replace("\r", "")
    check("32 AC1-AC6 67 AC1-AC2 act.py --fixture holds every case, exit 0",
          p.returncode == 0 and "act: PASS — 18 case(s) · 0 failed" in out and "act: FAIL" not in out,
          (p.returncode, out[-1200:], p.stderr[-400:]))


def test_admission():
    """TOOL-dWellOiledMachine-45 AC1-AC7: `admission.py fixture`, every case over a scratch repository: a seventh
    direct and Workflow call held, never refused, with `status` read while they wait; two cap-four calls in order; a
    cap-four call clamped to a limit of 3; a call held past the hook's hold handed to the executor stub and its
    return printed by `wait`; the `split` clamp and direct share; the supervisor's ticket kept across beats. Red
    against each case's `--plant` (no-queue, no-limit, unclamped, as-ledger, drop-ticket)."""
    p = subprocess.run([sys.executable, str(HERE / "admission.py"), "fixture"], cwd=HERE, env=SCRATCH_ENV,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
    out = p.stdout.replace("\r", "")
    check("45 AC1-AC7 admission.py fixture holds every case, exit 0",
          p.returncode == 0 and "admission: PASS — 0 failed" in out and "admission: FAIL" not in out,
          (p.returncode, out[-1200:], p.stderr[-400:]))


def test_ledgers():
    """TOOL-dWellOiledMachine-53 AC1-AC7: `ledgers.py fixture`, every case over a scratch node home and two scratch
    repositories: a charge to both ledgers under one id and its release, one plan drawn by a `session` and a `pool`
    project with a limit hold, shares 3 and 1 over capacity 8, a forged charge and release, a newer schema refused
    and journaled, the p90 estimate at ten act records and the ceiling at nine, and an unaccounted project. Red
    against each case's `--plant`: a charge skipped under `session`, equal caps, a forged project admitted, a newer
    major read, the estimate ignoring the rows."""
    def run_ledgers(*args):
        p = subprocess.run([sys.executable, str(HERE / "ledgers.py"), "fixture", *args], cwd=HERE, env=SCRATCH_ENV,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
        return p.returncode, p.stdout.replace("\r", "")
    rc, out = run_ledgers()
    check("53 AC1-AC7 ledgers.py fixture holds every case, exit 0",
          rc == 0 and "ledgers: PASS — 0 failed" in out and "ledgers: FAIL" not in out, (rc, out[-1200:]))
    for plant, case in (("skip-charge-session", "one-plan"), ("equal-caps", "shares"), ("forged-admitted", "forged"),
                        ("newer-read", "schema"), ("ignore-rows", "estimate")):
        rc, out = run_ledgers("--case", case, "--plant", plant)
        check(f"53 ledgers.py fixture --case {case} reds under --plant {plant}, exit 1",
              rc == 1 and f"ledgers: FAIL · {case} · " in out, (rc, out[-800:]))


def test_beat():
    """TOOL-dWellOiledMachine-52 AC1-AC3: `beat.py fixture`, every case over a scratch node home: capacity 6 less two
    projects' reservations of 3 and 1, the plan line with no reading, no project named; two renders a second apart,
    the first `-` with no `[load]` sample and neither spawning; a foreign build's pool hold refused. Red against each
    case's `--plant`: a project name read into the payload, a subprocess load read, a foreign build passed by the
    check. TOOL-dWellOiledMachine-1007 AC1-AC3: the driver's `--lease fields` over two planted leases; red against a
    driver copy whose reader is handed no node key. TOOL-dWellOiledMachine-1012 AC1-AC3: `members` over four planted
    leases, 52 AC5's stale beat among them, then its three answers that are not a list; red against a stale lease
    handed on as live."""
    def run_beat(*args):
        p = subprocess.run([sys.executable, str(HERE / "beat.py"), "fixture", *args], cwd=HERE, env=SCRATCH_ENV,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
        return p.returncode, p.stdout.replace("\r", "")
    rc, out = run_beat()
    check("52 AC1-AC3 beat.py fixture holds every case, exit 0",
          rc == 0 and "beat: PASS — 0 failed" in out and "beat: FAIL" not in out, (rc, out[-1200:]))
    for plant, case in (("project-name", "render"), ("subprocess-load", "load"), ("pass-check", "foreign-build"),
                        ("blind-reader", "lease-fields"),    # TOOL-dWellOiledMachine-1007 AC3
                        ("count-stale", "members")):         # TOOL-dWellOiledMachine-1012 AC3
        rc, out = run_beat("--case", case, "--plant", plant)
        check(f"52 beat.py fixture --case {case} reds under --plant {plant}, exit 1",
              rc == 1 and f"beat: FAIL · {case} · " in out, (rc, out[-800:]))


def test_intake():
    """TOOL-dWellOiledMachine-4 AC1-AC4: `intake.py fixture`, every case over a scratch repository: an owner's prompt
    stored as typed under its `request.py key`, then again and re-typed, one `.md` and three receipts; a GitHub token
    redacted, `redacted=1`; 70000 bytes capped inside a character; an act's and an unbound session's prompt writing
    nothing; a file in place of `requests/` exiting 2. Red against each case's `--plant`: the text rewritten on a
    repeat, the redaction skipped, the cap skipped, the binding check skipped. TOOL-dWellOiledMachine-27 AC1-AC5: the
    mailbox and cadence origins filed, a forged proof refused, an act's proposal placed nowhere but a breakpoint or an
    ask, the interim root drained, the intake-key class; red against a receipt with no origin, a forged proof
    accepted and the native row missing. TOOL-dWellOiledMachine-76 AC1 AC2: other words under an owner's proven
    ref refused, the verbatim request ratifying; red against a ratification that checks only the named ref. The closing review of
    dShippedRelease, H2: words of anybody's own filed under a landing and under every other origin, none ratifying; red against
    an intake that files any text under a landing."""
    def run_intake(*args):
        p = subprocess.run([sys.executable, str(HERE / "intake.py"), "fixture", *args], cwd=HERE, env=SCRATCH_ENV,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
        return p.returncode, p.stdout.replace("\r", "")
    rc, out = run_intake()
    check("4 AC1-AC4 intake.py fixture holds every case, exit 0",
          rc == 0 and "intake: PASS — 0 failed" in out and "intake: FAIL" not in out, (rc, out[-1200:]))
    for plant, case in (("rewrite-repeat", "owner"), ("skip-redaction", "secret"), ("skip-cap", "oversize"),
                        ("skip-binding", "act"), ("no-origin", "origins"), ("accept-forged", "proof"),
                        ("drop-native-row", "intake-keys"),    # those three TOOL-dWellOiledMachine-27 AC1 AC2 AC5
                        ("check-named-ref-only", "borrowed-proof"),   # TOOL-dWellOiledMachine-76 AC1 AC2
                        ("any-landing-text", "landing-text")):   # the closing review of dShippedRelease, H2
        rc, out = run_intake("--case", case, "--plant", plant)
        check(f"4 intake.py fixture --case {case} reds under --plant {plant}, exit 1",
              rc == 1 and f"intake: FAIL · {case} · " in out, (rc, out[-800:]))


def test_ratify():
    """TOOL-dWellOiledMachine-5 AC1-AC5: `ratify.py fixture`, every case over a scratch repository: claude-code's drain
    derived and a codex build's fallback read `undrained`; a disposition before the drain accepted and one after it
    refused; an owner hook receipt releasing the plan gate with no disposition record; an act's mailbox receipt
    holding it; and a disposition read from the intake record and from a claim commit. Red against each case's
    `--plant`: the drain read globally, the ancestry test inverted, the intake branch skipped, a non-ratifying
    receipt admitted. TOOL-dWellOiledMachine-1003 AC3: each fallback's own `check` command runs, and no line reads
    `owed`."""
    def run_ratify(*args):
        p = subprocess.run([sys.executable, str(HERE / "ratify.py"), "fixture", *args], cwd=HERE, env=SCRATCH_ENV,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
        return p.returncode, p.stdout.replace("\r", "")
    rc, out = run_ratify()
    check("5 AC1-AC5 ratify.py fixture holds every case, exit 0",
          rc == 0 and "ratify: PASS — 0 failed" in out and "ratify: FAIL" not in out
          and not any(ln.startswith("ratify: owed") for ln in out.splitlines()), (rc, out[-1200:]))
    for plant, case in (("drain-global", "codex"), ("ancestry-inverted", "crossing"), ("skip-intake", "intake"),
                        ("admit-receipt", "act-proposes")):
        rc, out = run_ratify("--case", case, "--plant", plant)
        check(f"5 ratify.py fixture --case {case} reds under --plant {plant}, exit 1",
              rc == 1 and f"ratify: FAIL · {case} · " in out, (rc, out[-800:]))


def test_launch_role():
    """TOOL-dWellOiledMachine-56 AC1, AC3-AC5: `launch.py --fixture`, a judge resolving codex first, a resolver
    handing the judge the builder's reference, a credential-read naming no setup-token part and each bare-default
    row, every case held. Red against a `derive_bare_pin` returning nothing: `yes` launches."""
    p = subprocess.run([sys.executable, str(HERE / "launch.py"), "--fixture"], cwd=HERE, env=SCRATCH_ENV,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
    out = p.stdout.replace("\r", "")
    check("56 AC1 AC3-AC5 launch.py --fixture holds every case, exit 0",
          p.returncode == 0 and "launch: PASS — 10 case(s) · 0 failed" in out and "launch: FAIL" not in out,
          (p.returncode, out[-1200:], p.stderr[-400:]))


SN_S1, SN_S2 ="11111111-1111-4111-8111-111111111111", "22222222-2222-4222-8222-222222222222"
SN_ACT, SN_FOREIGN, SN_RECORDED = "act-0a1b2c3d4e5f", "act-ffffffffffff", "act-5e6f7a8b9c0d"
SN_MSG, SN_STRAY = "0123456789ab", "ba9876543210"


def write_session_tables(tables, inbox, listing, live):
    """The fixture tables under `tables`: the shipped two, claude-code's `live-inbox` row reading `live`,
    its `[inbox]` argv appending `{session} {line}` to `inbox` and its `[sessions]` argv printing `listing`."""
    for name in ("claude-code.toml", "codex.toml"):
        shutil.copyfile(HERE / "harnesses" / name, tables / name)
    text = (HERE / "harnesses" / "claude-code.toml").read_text(encoding="utf-8").replace("\r\n", "\n")
    row = 'name = "live-inbox"\nvalue = "unmeasured"'
    text = text.replace(row, f'name = "live-inbox"\nvalue = "{live}"\nmeasured-on = "2026-12-07"\nbinary-version = "9.9.9"')
    text = re.sub(r"\n\[sessions\]\nargv = [^\n]*\n", "\n", text)   # the shipped listing, replaced below
    append = "import sys; open(sys.argv[1], 'a', encoding='utf-8').write(sys.argv[2] + ' ' + sys.argv[3] + '\\n')"
    show = "import sys; sys.stdout.write(open(sys.argv[1], encoding='utf-8').read())"
    text += (f"\n[inbox]\nargv = {facts.render_fact_value([sys.executable, '-c', append, str(inbox), '{session}', '{line}'])}\n"
             f"\n[sessions]\nargv = {facts.render_fact_value([sys.executable, '-c', show, str(listing)])}\n")
    (tables / "claude-code.toml").write_text(text, encoding="utf-8", newline="\n")
    return row in (HERE / "harnesses" / "claude-code.toml").read_text(encoding="utf-8").replace("\r\n", "\n")


def write_session_mail(clone, ref, msg_id, to):
    """One `gov-mail fx/<id>` commit at this node's cache of `ref`, `refs/gov/remote/<tail>`, as a post leaves it."""
    msg = f"gov-mail fx/{msg_id}\n\nid: {msg_id}\nbuild: fx\nto: {to}\nkind: landed\n\na body\n"
    import bindings
    sha = bindings.run_fixture_git(clone, "commit-tree", bindings.EMPTY_TREE, "-m", msg)
    bindings.run_fixture_git(clone, "update-ref", "refs/gov/remote/" + ref[len("refs/gov/"):], sha)


def test_session_node():
    """TOOL-dWellOiledMachine-35 AC1-AC5, AC8: a bare remote and its clone holding two session bindings of build
    `fx`, `<s1>` an act's naming act-0a1b2c3d4e5f and `<s2>` after it; one commit carrying `Gov-Session: <s2>`; an
    act record naming `<s2>`; act-ffffffffffff's I16 binding written by `write_binding` with node `b`; and the
    fixture tables under GOV_HARNESS_TABLES with AI_AGENT naming claude-code. `show`, `ring` and `sessions` run
    as the CLI; `build_index` over the clone; the native rows read by `read_native_classes`; the two
    `--print-*` resolvers here and in a second clone holding no binding."""
    import bindings
    import session_binding
    top = pathlib.Path(tempfile.mkdtemp(prefix="sn"))
    try:
        a = bindings.build_bindings_fixture(top)
        fx = {"bash": hosts.resolve_bash()}
        rc_w, out_w = bindings.run_fixture_shell(fx, a, "write_binding", SN_FOREIGN, "1", "b", bindings.FIXTURE_TASK)
        for sid, fields in ((SN_S1, (("owner", SN_ACT), ("act", SN_ACT), ("build", "fx"), ("node", "a"))),
                            (SN_S2, (("build", "fx"), ("node", "a"), ("after", SN_S1)))):
            for key, value in fields:
                session_binding.run_set(sid, key, value, a)
        rec = a / "memory" / "builds" / "fx" / "build" / "2026-12-07-build-TOOL-fx-1-act-1.md"
        rec.parent.mkdir(parents=True)
        rec.write_text(f"# act {SN_RECORDED}\n\n- **Act:** {SN_RECORDED}\n- **Session:** {SN_S2}\n", encoding="utf-8",
                       newline="\n")
        bindings.run_fixture_git(a, "add", "-A")
        bindings.run_fixture_git(a, "commit", "-q", "--no-verify", "-m", f"fx: the session's commit\n\nGov-Session: {SN_S2}")
        sha = bindings.run_fixture_git(a, "rev-parse", "HEAD")
        tables, inbox, listing = top / "t", top / "inbox.txt", top / "listing.json"
        tables.mkdir()
        inbox.write_text("", encoding="utf-8")
        listing.write_text(json.dumps({SN_S1: "running", SN_S2: "idle", "33333333-3333-4333-8333-333333333333": "gone"}),
                           encoding="utf-8")
        seeded = write_session_tables(tables, inbox, listing, "yes")
        env = SCRATCH_ENV | {"GOV_HARNESS_TABLES": str(tables), "AI_AGENT": "claude-code_fx"}

        def run_node(*args, cwd=a):
            p = subprocess.run([sys.executable, str(HERE / "session_node.py"), *args], cwd=cwd, env=env,
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
            return p.returncode, p.stdout.replace("\r", "").strip()

        rc1, out1 = run_node("show", "act-000000000000")
        check("35 AC1 show act-000000000000, an id no binding names, prints unresolved, exit 1",
              (rc1, out1) == (1, "unresolved"), (rc1, out1))
        rc2, out2 = run_node("show", SN_S2)
        want2 = [f"session — {SN_S2} · node a · build fx · owner yes", f"runs-in — {SN_RECORDED}", f"after — {SN_S1}",
                 f"commit — {sha[:8]}"]
        check("35 AC2 show <s2> prints its after edge to <s1>, its commit and the act record's runs-in edge",
              rc2 == 0 and out2.splitlines() == want2, (rc2, out2))
        rc3, out3 = run_node("show", SN_S1)
        check("35 AC2 show <s1> prints runs-in — act-0a1b2c3d4e5f, owner act and after — none",
              rc3 == 0 and out3.splitlines() == [f"session — {SN_S1} · node a · build fx · owner act",
                                                 f"runs-in — {SN_ACT}", "after — none"], (rc3, out3))
        rc4, out4 = run_node("show", SN_ACT)
        check("35 AC3 show act-0a1b2c3d4e5f resolves to <s1>'s node", rc4 == 0 and out4 == out3, (rc4, out4))
        rc5, out5 = run_node("show", SN_FOREIGN)
        check("35 AC4 show act-ffffffffffff, bound on node b with no session binding here, prints not-local: node b",
              (rc5, out5) == (0, "not-local: node b") and rc_w == 0, (rc5, out5, rc_w, out_w))
        # AC3: the index the playbook kit builds over the clone holds no act row, and is not empty.
        pb = launch.resolve_kit_dir("playbook", "tag_index.py", HERE)
        sys.path.insert(0, str(pb))
        import tag_index
        ctx = tag_index.derive_context(a, pb / "namespaces.toml")
        con = tag_index.load_index(a)
        try:   # load_view's build_index over the clone's HEAD tree, the bindings written before it
            tree = tag_index.load_view(con, a, ctx, overlay=False)["tree"]
            rows = tag_index.read_index_rows(con, ctx, tree)
        finally:
            con.close()
        held = tag_index.derive_index_path(a).read_bytes().count(SN_ACT.encode())
        check("35 AC3 build_index over the clone: the index file holds act-0a1b2c3d4e5f 0 times, and some row",
              held == 0 and len(rows) > 0 and not any(SN_S1 in r for r in rows), (held, len(rows)))
        # AC5: the ring over a post to build:fx, the row yes, then no; and a post to build:fy.
        ref = f"refs/gov/mail/fx/a/{SN_S2}"
        write_session_mail(a, ref, SN_MSG, "build:fx")
        rc6, out6 = run_node("ring", ref, SN_MSG)
        posted = inbox.read_text(encoding="utf-8").splitlines()
        check("35 AC5 a yes row posts mail — <id> · <ref> once per live session of fx",
              seeded and rc6 == 0 and out6 == "ring — posted 2 · claude-code live-inbox reads yes"
              and sorted(posted) == [f"{s} mail — {SN_MSG} · {ref}" for s in (SN_S1, SN_S2)], (rc6, out6, posted))
        write_session_tables(tables, inbox, listing, "no")
        inbox.write_text("", encoding="utf-8")
        rc7, out7 = run_node("ring", ref, SN_MSG)
        check("35 AC5 a no row posts nothing and prints ring — none · claude-code live-inbox reads no, exit 0",
              (rc7, out7) == (0, "ring — none · claude-code live-inbox reads no") and not inbox.read_text(encoding="utf-8"),
              (rc7, out7))
        write_session_mail(a, ref, SN_STRAY, "build:fy")
        rc8, out8 = run_node("ring", ref, SN_STRAY)
        check("35 AC5 a post to build:fy prints ring — none · no live session bound to build:fy",
              (rc8, out8) == (0, "ring — none · no live session bound to build:fy"), (rc8, out8))
        rc9, out9 = run_node("sessions", "fx")
        rc10, out10 = run_node("sessions", "fy")
        check("35 S6 sessions fx lists both sessions with their listed status; fy reads none",
              (rc9, out9, rc10, out10) == (0, "sessions — 11111111 running · 22222222 idle", 0, "sessions — none"),
              (out9, out10))
        # AC8: the native rows the edge checks read, and their two resolvers here and in a clone holding none.
        import edge_grammar
        classes = edge_grammar.read_native_classes(pb / "namespaces.toml", HERE.parent.parent)
        got = [(k, classes[k]["pattern"], classes[k]["resolver"]) for k in ("act", "session") if k in classes]
        check("35 AC8 read_native_classes reads the act and session rows from the memory-tree kit",
              got == [("act", "record_causes:ACT_RE", "record_causes:--print-act-ids"),
                      ("session", "record_causes:SESSION_ID_RE", "record_causes:--print-session-ids")]
              and classes["act"]["re"].fullmatch(SN_ACT) and classes["session"]["re"].fullmatch(SN_S1), got)
        rc_mod = launch.resolve_kit_dir("memory-tree", "record_causes.py", HERE) / "record_causes.py"
        b = bindings.add_fixture_clone(top, "b")
        said = {}
        for where in (a, b):
            for flag in ("--print-session-ids", "--print-act-ids"):
                p = subprocess.run([sys.executable, str(rc_mod), flag], cwd=where, env=env, capture_output=True,
                                   text=True, encoding="utf-8", errors="replace", timeout=120)
                said[(where.name, flag)] = (p.returncode, p.stdout.split())
        check("35 AC8 --print-session-ids prints <s1> <s2> and --print-act-ids act-ffffffffffff; each exits 3 in a "
              "clone holding no binding",
              said == {("a", "--print-session-ids"): (0, [SN_S1, SN_S2]), ("a", "--print-act-ids"): (0, [SN_FOREIGN]),
                       ("b", "--print-session-ids"): (3, []), ("b", "--print-act-ids"): (3, [])}, said)
    finally:
        shutil.rmtree(top, onexc=set_writable)


BP_IDS = [f"TOOL-tFx-{n}" for n in range(1, 6)]
# S1's table, spelled here and not read from commit_queue.PUSH_DUE, so a moved row in the module reds.
BP_TABLE = {"every-item": ["item-witness", "pass-commit", "landing"], "every-pass": ["pass-commit", "landing"],
            "every-transition": ["transition", "landing"], "at-landing": ["landing"]}
BP_STATES = "bound\t5400\n" + "".join(f"unit\t{u}\tREADY\n" for u in BP_IDS)


def test_declaration_refused():
    """TOOL-aNamedLanding-1: `bindings.read_binding` and `unit_holder.read_decision_registers` over a clone whose
    remote declares its landing branch in two lines, which nobody can follow. Each gives the ladder's reason, where
    each read this clone alone and said nothing before. With two remotes, none chosen and no declaration, each
    answers from this clone as it always did. So do the two callers of `read_binding` that name an act to a person,
    for an act no record names and for one a tracked record names: `session_node.resolve_act`, and
    `act_binding.read_act_facts` with the denial act-binding.js writes from it."""
    import contextlib
    import io
    import act_binding
    import bindings
    import run
    import session_node
    import unit_holder
    kept = {k: os.environ.pop(k, None) for k in ("GOV_REMOTE", "GOV_DEFAULT_BRANCH")}
    top, act = pathlib.Path(tempfile.mkdtemp(prefix="rtd")), "act-0a1b2c3d4e5f"
    why = ".governance/landing-branch at refs/remotes/%s/main does not hold one line" % bindings.FX_REMOTE
    try:
        a = bindings.build_bindings_fixture(top)
        register = bindings.run_fixture_git(a, "commit-tree", bindings.EMPTY_TREE, "-m", "gov-decision x\n\nsession: s-1")
        bindings.run_fixture_git(a, "update-ref", "refs/gov/decisions/tFx/k1", register)

        def read_both():
            said = io.StringIO()
            with contextlib.redirect_stderr(said):
                regs = unit_holder.read_decision_registers(a, "tFx")
            return bindings.read_binding(a, act), regs, said.getvalue()

        def read_callers():
            """`resolve_act`'s answer for each act, or its refusal's text; the facts' `binding`; and the denial."""
            nodes = []
            for token in (act, SN_RECORDED):
                try:
                    nodes.append(session_node.resolve_act(a, token))
                except session_node.Refused as exc:
                    nodes.append(str(exc))
            facts = act_binding.read_act_facts("none", act, a)
            call = {"tool_name": "Workflow", "tool_input": {"args": {"act": act}}}
            return nodes, facts["binding"], run.read_call_decision(call, facts).get("why", "")
        rec = a / "memory" / "builds" / "fx" / "build" / "2026-12-07-build-TOOL-fx-1-act-1.md"
        rec.parent.mkdir(parents=True)
        rec.write_text(f"- **Act:** {SN_RECORDED}\n- **Session:** {SN_S2}\n", encoding="utf-8", newline="\n")
        bindings.run_fixture_git(a, "add", "-A")
        bindings.run_fixture_git(a, "checkout", "-q", "--detach")   # the branch of a clone names its remote
        bindings.run_fixture_git(a, "remote", "add", "zq-second", "zq-second.git")
        got = read_both()
        check("ladder: two remotes and none chosen are answered from this clone",
              got == ({"source": "not-local", "fields": None}, [("k1", "s-1")], ""), got)
        nodes, held, denial = read_callers()
        check("ladder: two remotes and none chosen leave an act's node and the act guard's denial as they were",
              nodes == [("unresolved", None), ("not-local", "unknown")] and held == {"source": "not-local", "epoch": None}
              and denial == "stale epoch: the act's binding reads not-local", (nodes, held, denial))
        bindings.run_fixture_git(a, "remote", "remove", "zq-second")
        bindings.run_fixture_git(a, "checkout", "-q", "main")
        (a / ".governance" / "landing-branch").write_text("land\nmain\n", encoding="utf-8", newline="\n")
        bindings.run_fixture_git(a, "add", "-A")
        bindings.run_fixture_git(a, "commit", "-q", "--no-verify", "-m", "a declaration of two lines")
        bindings.run_fixture_git(a, "push", "-q", "--no-verify", bindings.FX_REMOTE, "main")
        bind, regs, said = read_both()
        check("declaration refused: a binding not here says why nothing was fetched",
              bind["source"] == "not-local" and bind.get("why", "").startswith(why), bind)
        nodes, held, denial = read_callers()
        check("declaration refused: the node of an act no record names is refused with the reason",
              str(nodes[0]).startswith(why), nodes)
        check("declaration refused: so is the node of an act a tracked record names",
              str(nodes[1]).startswith(why), nodes)
        check("declaration refused: the act's facts carry the reason, and the guard's denial says it",
              held.get("why", "").startswith(why) and denial.startswith(f"stale epoch: the act's binding reads not-local: {why}"),
              (held, denial))
        verdict = bindings.derive_act_verdict(a, [act], act, {})
        check("declaration refused: the verdict line of an act carries the reason",
              verdict[0] == "not-local" and verdict[1].startswith(f"{act} · {why}"), verdict)
        p = subprocess.run([sys.executable, str(HERE / "bindings.py"), "--read", act, "--repo", str(a)], env=SCRATCH_ENV,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        check("declaration refused: --read prints it", p.returncode == 1 and p.stdout.startswith(f"read — {act} · not-local · {why}"),
              p.stdout + p.stderr)
        check("declaration refused: the decision registers are not this clone's own, and the reason is said",
              regs == [] and why in said, (regs, said))
    finally:
        os.environ.update({k: v for k, v in kept.items() if v is not None})
        bindings.remove_tree(top)


def write_bp_act(clone, n):
    """An act pending record bound to unit `TOOL-tFx-<n>`'s pass item, as `build_act_launch` writes one; -> its id."""
    import act
    act_id = f"act-{n:012x}"
    key = f"item.build.unit-pass@TOOL-tFx-{n}#0a1b2c3d"
    act.write_act_pending({"act": act_id, "item": "item.build.unit-pass", "work-order": f"{key}·task-sha 9b1c44e0a2f7",
                           "harness": "claude-code", "session": f"6c1f0b8e-2a7d-4f43-9e0b-{n:012x}", "node": "a",
                           "cause": key, "epoch": "1", "transcript": "claude-code:-", "state": "running"}, clone)
    return act_id


def run_bp_queue(cwd, call, env):
    """-> (exit, stdout lines, stderr) of `commit_queue.<call>` run as a child in `cwd` under `env`."""
    code = f"import sys; sys.path.insert(0, {str(HERE)!r}); import commit_queue as q; q.{call}"
    p = subprocess.run([sys.executable, "-c", code], cwd=cwd, env=env, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=600)
    return p.returncode, p.stdout.replace("\r", "").splitlines(), p.stderr.strip()


def write_bp_returns(clone, acts):
    """AC2's child: each act's unit return committed at `pass-commit`, its work file and then the acceptance record
    naming that commit, which the position engine reads a unit `built` by; then `returns made`, and a sleep for its
    killer. A record names a sha, so it cannot ride in the commit it names."""
    import commit_queue
    sys.path.append(str(launch.resolve_kit_dir("memory-tree", "build_records.py", HERE)))
    from build_records import write_acceptance
    for n, act_id in acts.items():
        (clone / f"ret-{n}.txt").write_text(f"unit {n}'s return\n", encoding="utf-8")
        sha = commit_queue.write_return_commit(clone, "tFx", clone, act_id, [f"ret-{n}.txt"], "pass-commit")
        rec = write_acceptance(clone, "tFx", f"TOOL-tFx-{n}", sha, "stand-in", [("true", 0, "0" * 12)], today="2026-01-01")
        commit_queue.write_return_commit(clone, "tFx", clone, act_id, [rec], "pass-commit")
    print("returns made", flush=True)
    time.sleep(600)


def write_bp_policy(clone, value):
    """`build.push = <value>` beside `trace.identity`, committed on main and pushed, the revision the policy kit reads."""
    import bindings
    bindings.run_fixture_git(clone, "checkout", "-q", "main")
    (clone / ".governance" / "policy.toml").write_text(f'[trace]\nidentity = "session"\n\n[build]\npush = "{value}"\n',
                                                        encoding="utf-8", newline="\n")
    bindings.run_fixture_git(clone, "commit", "-q", "--no-verify", "--allow-empty", "-am", f"policy {value}")
    bindings.run_fixture_git(clone, "push", "-q", "--no-verify", "origin", "main")


def read_push_end(clone):
    """The `decision=` of the last `ev=end` line of the clone's `runlog/pushes.log`, or None."""
    import bindings
    log = pathlib.Path(bindings.run_fixture_git(clone, "rev-parse", "--path-format=absolute", "--git-common-dir"),
                       "runlog", "pushes.log")
    ends = [ln for ln in (log.read_text(encoding="utf-8").splitlines() if log.is_file() else []) if "\tev=end" in ln]
    fields = dict(f.partition("=")[::2] for f in ends[-1].split("\t")) if ends else {}
    return fields.get("decision")


def test_build_push():
    """TOOL-dWellOiledMachine-40 AC1-AC4: a bare remote and two clones `na` and `nb` under the temp dir, each pushing
    through a copy of the repository's pre-push hook, the build `tFx` of five units planted on main. AC1 replays one
    event sequence under each `build.push` value; AC2 commits units 1-3's returns in a child that is then killed,
    and `nb` reads the pushed branch; AC3 pushes from `nb` while `na` holds `push-main-active` and a landing whose
    stub bar sleeps 60 s; AC4 pushes from `na`'s git dir over its planted verdict files."""
    import bindings
    import spike
    pos = launch.resolve_kit_dir("loop", "position.py", HERE)
    sys.path.append(str(pos))
    import position
    root = pathlib.Path(subprocess.run(["git", "-C", str(HERE), "rev-parse", "--show-toplevel"], capture_output=True,
                                       text=True, encoding="utf-8", timeout=60).stdout.strip())
    top = pathlib.Path(tempfile.mkdtemp(prefix="bp"))
    landing = None
    try:
        hooks = top / "fixture-hooks"
        hooks.mkdir()
        shutil.copyfile(root / ".githooks" / "pre-push", hooks / "pre-push")
        na = bindings.build_bindings_fixture(top)
        nb = bindings.add_fixture_clone(top, "nb")
        for clone in (na, nb):
            bindings.run_fixture_git(clone, "config", "core.hooksPath", hooks.as_posix())
        files = {".memory-tree.conf": 'MEMORY_ROOT=memory\nFAMILIES="tool:TOOL"\n',
                 "memory/builds/tFx/README.md":
                     "---\nslug: tFx\nnode: a\nopened: 2026-01-01\nstreams: tooling\nroster: TOOL\nids: %s\n---\n\n# tFx\n\n"
                     "<!-- gen:build-index -->\n**Build status:** OPEN · 5 unit(s)\n\n<!-- gen:build-units -->\n"
                     "| Unit | Status | Rev | Last change |\n|---|---|---|---|\n%s<!-- /gen:build-units -->\n"
                     "<!-- /gen:build-index -->\n" % (" ".join(BP_IDS), "".join(
                         f"| [{u} — u](spec/2026-01-01-spec-{u}.md) | INPROGRESS | rev-1 | 2026-01-01 |\n" for u in BP_IDS)),
                 "memory/builds/tFx/RUN.md": "# tFx run\n\n## Run facts\nphase: BUILDING\nbase: %s\nwitness: %s\nmode: slug\n"
                                            % ("0" * 40, "0" * 40)}
        files.update({f"memory/builds/tFx/spec/2026-01-01-spec-{u}.md": position.render_spec(u, "INPROGRESS") for u in BP_IDS})
        for rel, text in files.items():
            (na / rel).parent.mkdir(parents=True, exist_ok=True)
            (na / rel).write_text(text, encoding="utf-8", newline="\n")
        bindings.run_fixture_git(na, "add", "-A")
        bindings.run_fixture_git(na, "commit", "-q", "--no-verify", "-m", "the build tFx")
        env = bindings.build_fixture_env() | {"GOV_POSITION_STATES": BP_STATES, "PYTHONIOENCODING": "utf-8"}
        env = {k: v for k, v in env.items() if not k.startswith("GOV_") or k == "GOV_POSITION_STATES"}
        acts = {n: write_bp_act(na, n) for n in range(1, 4)}

        # AC1: one sequence of the four events under each value, a return committed at each. Its queue is `tAc1`,
        # a build with no README, so each return's `next —` line is the engine's quick invalid-input, not a full read.
        for value, want in BP_TABLE.items():
            write_bp_policy(na, value)
            branch = f"build/fx-{value}"
            bindings.run_fixture_git(na, "checkout", "-q", "-b", branch)
            pushed, last = [], None
            for i, event in enumerate(("item-witness", "pass-commit", "transition", "landing")):
                (na / f"r-{value}-{i}.txt").write_text(f"{value} {event}\n", encoding="utf-8")
                rc, out, err = run_bp_queue(na, f"write_return_commit({str(na)!r}, 'tAc1', {str(na)!r}, {acts[1]!r}, "
                                                f"[{f'r-{value}-{i}.txt'!r}], {event!r})", env)
                said = [ln for ln in out if ln.startswith("build push — ")]
                if rc or (said and said[0].startswith("build push — not pushed")) or not (out or [""])[-1].startswith("next — "):
                    pushed.append(f"{event}: exit {rc} {out[-3:]} {err[-300:]}")
                elif said:
                    pushed.append(event)
                    last = bindings.run_fixture_git(na, "rev-parse", "HEAD")
            remote_tip = bindings.run_fixture_git(na, "ls-remote", "origin", f"refs/heads/{branch}").split("\t")[0]
            check(f"40 AC1 build.push {value} pushes at {' '.join(want)} alone, ls-remote at the last pushed commit",
                  pushed == want and remote_tip == last, (pushed, remote_tip[:8], (last or "")[:8]))

        # AC2: units 1-3's returns under every-pass in a child killed once it has made them.
        write_bp_policy(na, "every-pass")
        bindings.run_fixture_git(na, "checkout", "-q", "-b", "build/fx")
        base = bindings.run_fixture_git(na, "rev-parse", "HEAD")
        code = (f"import pathlib, sys; sys.path.insert(0, {str(HERE)!r}); import selftest; "
                f"selftest.write_bp_returns(pathlib.Path({str(na)!r}), {acts!r})")
        child = subprocess.Popen([sys.executable, "-c", code], cwd=na, env=env, stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
        seen = []
        try:
            deadline = time.monotonic() + 600
            while time.monotonic() < deadline:
                ln = child.stdout.readline()
                if not ln or ln.startswith("returns made"):
                    break
                seen.append(ln.rstrip())
        finally:
            spike.run_tree_kill(child)
        bindings.run_fixture_git(nb, "fetch", "-q", "origin")
        bindings.run_fixture_git(nb, "checkout", "-q", "-b", "build/fx", "origin/build/fx")
        p = subprocess.run([sys.executable, str(HERE / "next.py"), "tFx"], cwd=nb, env=env, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=600)
        nxt = (p.stdout.replace("\r", "").splitlines() or [""])[-1]
        names = bindings.run_fixture_git(nb, "diff", "--name-only", f"{base}..origin/build/fx").split()
        records = [n for n in names if n.startswith("memory/builds/tFx/build/") and "-TOOL-tFx-" in n]
        check("40 AC2 after the killed child, nb's next — line names unit 4 and base..origin/build/fx holds the returns",
              " · unit TOOL-tFx-4 · " in nxt and sorted(set(names) - set(records)) == ["ret-1.txt", "ret-2.txt", "ret-3.txt"]
              and len(records) == 3,
              (nxt, names, seen[-6:], p.stderr[-300:]))

        # AC3: a landing holds na; nb's pass push neither waits on it nor runs the full bar.
        bar = top / "slow-bar.sh"
        ready = top / "bar-ready"
        # 60 s unless the arm releases it, so no bar outlives the arm where a tree kill misses an MSYS child.
        bar.write_text(f"#!/usr/bin/env bash\n: > '{ready.as_posix()}'\nfor _ in $(seq 600); do\n"
                       f"  [ -e '{(top / 'bar-release').as_posix()}' ] && exit 0\n  sleep 0.1\ndone\n",
                       encoding="utf-8", newline="\n")
        na_git = pathlib.Path(bindings.run_fixture_git(na, "rev-parse", "--path-format=absolute", "--git-dir"))
        (na_git / "push-main-active").write_text("lander\n", encoding="utf-8")
        bindings.run_fixture_git(na, "checkout", "-q", "main")
        bindings.run_fixture_git(na, "commit", "-q", "--no-verify", "--allow-empty", "-m", "the landing")
        landing = subprocess.Popen(["git", "push", "-q", "origin", "main"], cwd=na, stdout=subprocess.DEVNULL,
                                   stderr=subprocess.DEVNULL, env=env | {"GOV_GATE_CMD_TEST": "1",
                                                                         "GOV_GATE_CMD": f"bash {bar.as_posix()}"})
        deadline = time.monotonic() + 60
        while not ready.exists() and time.monotonic() < deadline and landing.poll() is None:
            time.sleep(0.1)
        (nb / "pass-1.txt").write_text("a pass\n", encoding="utf-8")
        bindings.run_fixture_git(nb, "add", "pass-1.txt")
        bindings.run_fixture_git(nb, "commit", "-q", "--no-verify", "-m", "a pass")
        t0 = time.monotonic()
        rc, out, err = run_bp_queue(nb, f"run_build_push({str(nb)!r}, 'build/fx', 'pass-commit')", env)
        took = time.monotonic() - t0
        undeclared = read_push_end(nb)
        check("40 AC3 nb's pass push during na's landing finishes under 10 s, its pushes.log end reading skip-nondefault",
              ready.exists() and landing.poll() is None and rc == 0 and took < 10
              and out[-1:] == [f"build push — build/fx {bindings.run_fixture_git(nb, 'rev-parse', 'HEAD')[:8]} · pass-commit"]
              and undeclared == "skip-nondefault", (ready.exists(), landing.poll(), rc, round(took, 1), out, undeclared,
                                                    err[-300:]))
        (nb / ".githooks").mkdir()
        (nb / ".githooks" / "gate-env.sh").write_text('GOV_BRANCH_GATE_CMD="bash tracked-bar.sh"\n', encoding="utf-8",
                                                      newline="\n")
        (nb / "tracked-bar.sh").write_text("#!/usr/bin/env bash\nexit 0\n", encoding="utf-8", newline="\n")
        bindings.run_fixture_git(nb, "add", ".githooks/gate-env.sh", "tracked-bar.sh")
        bindings.run_fixture_git(nb, "commit", "-q", "--no-verify", "-m", "a branch bar")
        rc, out, err = run_bp_queue(nb, f"run_build_push({str(nb)!r}, 'build/fx', 'pass-commit')", env)
        declared = read_push_end(nb)
        check("40 AC3 with GOV_BRANCH_GATE_CMD declared, the push's end line reads branch-gated",
              rc == 0 and declared == "branch-gated", (rc, out, declared, err[-300:]))

        # AC4: a build-branch push from the lander's own git dir leaves its three verdict files byte-equal.
        planted = {name: f"{name} planted\n".encode() for name in ("pre-push-refusal", "pre-push-bar", "pre-push-allow")}
        for name, body in planted.items():
            (na_git / name).write_bytes(body)
        bindings.run_fixture_git(na, "checkout", "-q", "build/fx")
        t0 = time.monotonic()
        rc, out, err = run_bp_queue(na, f"run_build_push({str(na)!r}, 'build/fx-lander', 'pass-commit')", env)
        took = time.monotonic() - t0
        after = {name: (na_git / name).read_bytes() if (na_git / name).is_file() else None for name in planted}
        check("40 AC4 a build-branch push from the lander's git dir leaves the three verdict files byte-equal",
              rc == 0 and (out or [""])[-1].startswith("build push — build/fx-lander ") and after == planted,
              (rc, out, after, err[-300:]))
        # TOOL-dWellOiledMachine-79 S16: that push is na's own while na holds push-main-active and the 60 s stub bar
        # runs, so it is the same-clone case: it finishes within 10 s and its end line reads skip-nondefault.
        check("79 AC16 na's push while na holds push-main-active and the stub bar runs finishes under 10 s, "
              "its pushes.log end reading skip-nondefault",
              (na_git / "push-main-active").is_file() and landing.poll() is None and took < 10
              and read_push_end(na) == "skip-nondefault", (landing.poll(), round(took, 1), read_push_end(na)))
    finally:
        if landing is not None:
            (top / "bar-release").write_bytes(b"")
            try:
                landing.wait(timeout=30)
            except subprocess.TimeoutExpired:
                spike.run_tree_kill(landing)
        shutil.rmtree(top, onexc=set_writable)


LS_REFUSE_GOV = '#!/bin/sh\nwhile read o n r; do case "$r" in refs/gov/*) echo "no refs/gov/ ref"; exit 1 ;; esac; done\nexit 0\n'
LS_REFUSE_MAIL = '#!/bin/sh\nwhile read o n r; do case "$r" in */mail) echo "no mail ref"; exit 1 ;; esac; done\nexit 0\n'
LS_PRUNE = ('#!/bin/sh\nwhile read o n r; do\n  if [ "$n" != 0000000000000000000000000000000000000000 ] && '
            'git cat-file commit "$n" | grep -q "^status: landed"; then git update-ref -d "$r"; fi\ndone\n')
LS_HOST_STUB = ("import sys\nsys.path.insert(0, sys.argv[1])\nimport hosts, lease_store\n"
                "hosts.read_host_rows = lambda path=None: [{'name': 'fx-host', 'tick': 't', 'remote-time': 'none', "
                "'custom-refs': True, 'auth-class': 'token'}]\nsys.exit(lease_store.main(sys.argv[2:]))\n")


def test_lease_store():
    """TOOL-dWellOiledMachine-55 AC1-AC5. AC1: the three transport points and the `git-refs` and `node-pick` rows in
    `points.toml`, `check_points` over it finding nothing, and `hosts.py --check` over a scratch registry whose host
    row lacks `custom-refs`. AC2-AC4: `lease_store.py conform` against five bare remotes under the temp dir: a plain
    one, one whose `pre-receive` refuses every `refs/gov/` ref, one with `receive.advertiseAtomic false`, one whose
    `post-receive` prunes a `landed` tombstone, and one whose `pre-receive` refuses a mail ref. AC5: `--host fx-host`
    against the refusing remote, the host rows stubbed; then the driver of a scratch repository holding copies of
    the unattended, policy, runtime, playbook and memory-tree kits, `run.host`'s default host planted `custom-refs = false` with
    `fallback = "branch"`, then `"none"`. Red against a `check_host_row` that reads no transport field, where the
    planted row registers; and against a `derive_store_ref` mapping nothing, where the branch host's lease lands
    under `refs/gov/`."""
    import points
    text = (HERE / "points.toml").read_text(encoding="utf-8")
    pts, ads = points.read_points()
    named = {(a.get("point"), a.get("name")) for a in ads}
    check("55 AC1 the three transport points and the git-refs and node-pick rows, the registry finding nothing",
          all(f'name = "point.{p}"' in text for p in ("lease-stores", "doorbells", "offer-sources"))
          and {("point.lease-stores", "git-refs"), ("point.offer-sources", "node-pick")} <= named
          and points.check_points(pts, ads) == [], points.check_points(pts, ads))
    head = '[[point]]\nname = "point.host-adapters"\npurpose = "a fixture point"\ncontract = "none"\n'
    row = ('\n[[adapter]]\npoint = "point.host-adapters"\nname = "norefs"\ntick = "t"\nremote-time = "none"\n'
           'auth-class = "ambient"\ntenancy = "local"\nretention = "none"\nregion = "local"\n'
           'grant = { service = "local", scopes = [], secret = "anonymous" }\n')
    with tempfile.TemporaryDirectory() as tmp:
        reg = pathlib.Path(tmp, "points.toml")
        reg.write_text(head + row, encoding="utf-8", newline="\n")
        p = subprocess.run([sys.executable, str(HERE / "hosts.py"), "--check", str(reg)], env=SCRATCH_ENV,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    check("55 AC1 a host row with no custom-refs is refused, naming the row and the field",
          p.returncode == 1 and "point.host-adapters/norefs · no custom-refs" in p.stdout, (p.returncode, p.stdout))
    top = pathlib.Path(tempfile.mkdtemp(prefix="ls"))
    try:
        def run_git(*args, cwd=top):
            return subprocess.run(["git", *args], cwd=cwd, env=SCRATCH_ENV, capture_output=True, text=True,
                                  encoding="utf-8", errors="replace", timeout=120)
        remotes = {}
        for name, hook, body in (("plain", None, None), ("nogov", "pre-receive", LS_REFUSE_GOV),
                                 ("noatomic", None, None), ("prune", "post-receive", LS_PRUNE),
                                 ("nomail", "pre-receive", LS_REFUSE_MAIL)):
            r = top / f"{name}.git"
            run_git("init", "-q", "--bare", str(r))
            if hook:
                served = r / "fixture-hooks"
                served.mkdir()
                (served / hook).write_text(body, encoding="utf-8", newline="\n")
                os.chmod(served / hook, 0o755)
                run_git("--git-dir", str(r), "config", "core.hooksPath", served.as_posix())
            remotes[name] = r.as_posix()
        run_git("--git-dir", remotes["noatomic"], "config", "receive.advertiseAtomic", "false")

        def run_conform(remote, *extra, prog=None):
            argv = [sys.executable, *(["-c", prog, str(HERE)] if prog else [str(HERE / "lease_store.py")]),
                    "conform", "--remote", remote, *extra]
            p = subprocess.run(argv, env=SCRATCH_ENV, capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=600)
            return p.returncode, (p.stdout + p.stderr).replace("\r", "")
        rc, out = run_conform(remotes["plain"])
        left = run_git("--git-dir", remotes["plain"], "for-each-ref").stdout
        check("55 AC2-AC4 the plain remote: fence, tombstone and atomic-landing pass, exit 0, no scratch ref left",
              rc == 0 and all(f"{p} — pass" in out for p in ("fence", "tombstone", "atomic-landing")) and not left,
              (rc, out, left))
        rc, out = run_conform(remotes["noatomic"])
        check("55 AC2 a remote with no atomic push: fence — fail naming the refused atomic push, exit 1",
              rc == 1 and "fence — fail · the remote refused the atomic push" in out, (rc, out))
        rc, out = run_conform(remotes["prune"])
        check("55 AC3 a store pruning the released lease: tombstone — fail naming the queued claim that won",
              rc == 1 and "tombstone — fail · the queued claim " in out and "fence — pass" in out, (rc, out))
        rc, out = run_conform(remotes["nomail"])
        check("55 AC4 a pre-receive refusing the mail ref: atomic-landing — fail, the branch and the lease unmoved",
              rc == 1 and "atomic-landing — fail · the remote refused the landing push" in out
              and "the branch and the lease unmoved" in out, (rc, out))
        rc, out = run_conform(remotes["nogov"], "--host", "fx-host", prog=LS_HOST_STUB)
        check("55 AC5 fx-host declaring custom-refs against a remote refusing refs/gov/: host — fail, exit 1",
              rc == 1 and "host — fail · fx-host declares custom-refs and the remote refused refs/gov/conform/" in out,
              (rc, out))

        # AC5's fallback: the driver of a scratch repository carrying copies of those kits, the default host's
        # row planted without custom refs. Each kit's place is read from this file's, never spelled.
        repo, origin = top / "a", remotes["plain"]
        run_git("init", "-q", "-b", "main", "a")
        for kv in (("user.email", "t@t"), ("user.name", "t"), ("core.autocrlf", "false")):
            run_git("config", *kv, cwd=repo)
        unatt = launch.resolve_kit_dir("unattended", "unattended.sh", HERE)
        play = launch.resolve_kit_dir("playbook", "render_playbook.py", HERE)   # its fleet.toml names this node
        tree = launch.resolve_kit_dir("memory-tree", "gen_build_index.py", HERE)   # the record door
        for kit in (HERE, POLICY, unatt, play, tree):
            shutil.copytree(kit, repo / HERE.parent.name / kit.name,
                            ignore=shutil.ignore_patterns("__pycache__", "fixtures", "*.test.sh"))
        (repo / ".unattended.conf").write_text('MEMORY_ROOT=memory\nRUN_CLAIMS="on"\n', encoding="utf-8", newline="\n")
        run_git("add", "-A", cwd=repo)
        run_git("commit", "-q", "--no-verify", "-m", "base", cwd=repo)
        run_git("remote", "add", "origin", origin, cwd=repo)
        run_git("push", "-q", "origin", "main", cwd=repo)
        run_git("remote", "set-head", "origin", "-a", cwd=repo)
        registry = repo / KIT_REL / "points.toml"
        shipped = registry.read_text(encoding="utf-8")
        host = 'name = "requesting-node"\ntick = "gov-resume-tick"\nremote-time = "http-date"\ncustom-refs = true\n'
        drv_env = {**SCRATCH_ENV, "GOV_NODE_HOME": str(top / "home"), "USERNAME": "daily-agent", "USER": "daily-agent",
                   "GOV_RUNLOG": "0", "CLAUDE_CODE_SESSION_ID": "slease"}
        set_session_node(repo, "slease", "a", drv_env)
        drv = repo / HERE.parent.name / unatt.name / "unattended.sh"
        bash = hosts.resolve_bash(str(drv))

        def run_driver(*args):
            p = subprocess.run([bash, str(drv), *args], cwd=repo, env=drv_env, capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=600)
            return p.returncode, (p.stdout + p.stderr).replace("\r", "")
        registry.write_text(shipped.replace(host, host.replace("true", 'false\nfallback = "branch"')), encoding="utf-8",
                            newline="\n")
        r1 = run_driver("--lease", "acquire", "build", "fx")
        r2 = run_driver("--lease", "release", "build", "fx")
        refs = run_git("--git-dir", origin, "for-each-ref", "--format=%(refname)").stdout.split()
        check("55 AC5 fallback = branch: the acquisition writes refs/heads/gov/leases/fx/build and nothing under "
              "refs/gov/, and the release reads it back", "refs/heads/gov/leases/fx/build" in refs
              and not any(r.startswith("refs/gov/") for r in refs) and r1[0] == 0
              and "lease — fx/build · released · epoch 1" in r2[1], (r1, r2, refs))
        registry.write_text(shipped.replace(host, host.replace("true", 'false\nfallback = "none"')), encoding="utf-8",
                            newline="\n")
        before = run_git("--git-dir", origin, "for-each-ref").stdout
        rc, out = run_driver("--lease", "acquire", "build", "fy")
        check("55 AC5 fallback = none: `lease — not acquired`, exit 2, the remote unchanged",
              rc == 2 and "lease — not acquired · host requesting-node writes no refs" in out
              and run_git("--git-dir", origin, "for-each-ref").stdout == before, (rc, out))
    finally:
        shutil.rmtree(top, onexc=set_writable)


def test_queue_fence():
    """TOOL-dWellOiledMachine-60 AC6, the commit queue's half (S7): a bare remote and two clones `na` and `nb` under
    the temp dir, each carrying copies of this kit and the unattended, policy, loop, memory-tree and playbook kits, the
    playbook's `fleet.toml` planted with tags `a` and `b` and no host, leases on. `na`'s session `sq` acquires the
    build lease `fxQueue`; its queue push of a commit to `build/fxQueue` lands the branch and a beat parented on the
    lease tip, which shows the fence passes its holder. `nb`, tag `b` and the same session, takes the lease over;
    `na`'s next queue push prints `build push — not pushed: lease refused` and the branch stays where it was. Red
    against `run_build_push`'s unfenced push, which lands the branch after the take-over and moves no lease.
    THE UNIT FENCE (TOOL-dWellOiledMachine-992 AC1), over the same clones: `na` acquires the unit lease `fxQueue u1`,
    `--lease fence unit fxQueue u1` prints its one fence line, exit 0, and `na`'s push of `gov/fxQueue/u1` lands;
    after `nb` takes that unit lease over, `na`'s next push of the unit branch prints `lease refused` and the remote
    branch is unchanged. Red against a driver refusing the unit form, or a push unfenced on the unit lease."""
    top = pathlib.Path(tempfile.mkdtemp(prefix="qf"))
    try:
        def run_git(*args, cwd=top):
            return subprocess.run(["git", *args], cwd=cwd, env=SCRATCH_ENV, capture_output=True, text=True,
                                  encoding="utf-8", errors="replace", timeout=120)
        origin, na, nb = top / "o.git", top / "na", top / "nb"
        run_git("init", "-q", "--bare", "-b", "main", str(origin))
        run_git("init", "-q", "-b", "main", "na")
        for kv in (("user.email", "t@t"), ("user.name", "t"), ("core.autocrlf", "false")):
            run_git("config", *kv, cwd=na)
        unatt = launch.resolve_kit_dir("unattended", "unattended.sh", HERE)
        play = launch.resolve_kit_dir("playbook", "render_playbook.py", HERE)
        kits = [HERE, POLICY, unatt, play]
        for home, anchor in (("loop", "loop_lib.py"), ("memory-tree", "gen_build_index.py")):
            try:
                kits.append(launch.resolve_kit_dir(home, anchor, HERE))
            except LookupError:
                pass
        for kit in kits:
            shutil.copytree(kit, na / HERE.parent.name / kit.name,
                            ignore=shutil.ignore_patterns("__pycache__", "fixtures", "*.test.sh"))
        (na / HERE.parent.name / play.name / "fleet.toml").write_text("".join(
            f'[[node]]\ntag = "{t}"\nuser = "{u}"\nhost = ""\nprojects_root = "{top.as_posix()}"\nvariances = ""\n\n'
            for t, u in (("a", "daily-agent"), ("b", "agent5"))), encoding="utf-8", newline="\n")
        (na / ".unattended.conf").write_text('MEMORY_ROOT=memory\nRUN_CLAIMS="on"\n', encoding="utf-8", newline="\n")
        run_git("add", "-A", cwd=na)
        run_git("commit", "-q", "--no-verify", "-m", "base", cwd=na)
        run_git("remote", "add", "origin", origin.as_posix(), cwd=na)
        run_git("push", "-q", "origin", "main", cwd=na)
        run_git("remote", "set-head", "origin", "-a", cwd=na)
        run_git("clone", "-q", origin.as_posix(), "nb")
        env = {**SCRATCH_ENV, "GOV_NODE_HOME": str(top / "home"), "USERNAME": "daily-agent", "USER": "daily-agent",
               "GOV_RUNLOG": "0", "CLAUDE_CODE_SESSION_ID": "sq", "PYTHONIOENCODING": "utf-8"}
        for clone, tag in ((na, "a"), (nb, "b")):   # the record door's writer, bound in each clone (WOM58 §8 F7)
            set_session_node(clone, "sq", tag, env)
        bash = hosts.resolve_bash(str(na / HERE.parent.name / unatt.name / "unattended.sh"))

        def run_driver(clone, *args, user="daily-agent"):
            p = subprocess.run([bash, str(clone / HERE.parent.name / unatt.name / "unattended.sh"), *args], cwd=clone,
                               env={**env, "USERNAME": user, "USER": user}, capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=600)
            return p.returncode, (p.stdout + p.stderr).replace("\r", "")

        def run_queue_push(n, branch="build/fxQueue", unit=None):
            run_git("commit", "-q", "--no-verify", "--allow-empty", "-m", f"a pass {n}", cwd=na)
            code = (f"import sys; sys.path.insert(0, {str(na / KIT_REL)!r}); import commit_queue as q; "
                    f"q.run_build_push({str(na)!r}, {branch!r}, 'pass-commit', 'fxQueue', {unit!r})")
            p = subprocess.run([sys.executable, "-c", code], cwd=na, env=env, capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=600)
            return p.returncode, p.stdout.replace("\r", "").splitlines(), p.stderr.strip()[-300:]

        def read_tips():
            out = run_git("--git-dir", origin.as_posix(), "for-each-ref", "--format=%(refname) %(objectname)").stdout
            return dict(ln.split(" ", 1) for ln in out.splitlines() if " " in ln)
        run_git("checkout", "-q", "-b", "build/fxQueue", cwd=na)
        acq = run_driver(na, "--lease", "acquire", "build", "fxQueue")
        lease = "refs/gov/leases/fxQueue/build"
        tip = read_tips().get(lease, "")
        rc, out, err = run_queue_push(1)
        after = read_tips()
        beat = after.get(lease, "")
        parent = run_git("--git-dir", origin.as_posix(), "rev-parse", "-q", "--verify", f"{beat}^").stdout.strip()
        check("60 AC6 the holder's queue push lands the branch and a beat parented on the lease tip in one fenced push",
              bool(tip and after.get("refs/heads/build/fxQueue") == run_git("rev-parse", "HEAD", cwd=na).stdout.strip()
              and beat != tip and parent == tip and out[-1:] and out[-1].startswith("build push — build/fxQueue ")),
              (acq, rc, out, err, tip[:8], beat[:8], parent[:8]))
        took = run_driver(nb, "--lease", "take-over", "build", "fxQueue", user="agent5")
        before = read_tips()
        rc, out, err = run_queue_push(2)
        check("60 AC6 after nb's take-over, na's queue push prints `lease refused` and lands nothing",
              bool(took[0] == 0 and before.get(lease) != beat and out[-1:] and
                   out[-1].startswith("build push — not pushed: lease refused") and read_tips() == before),
              (took, rc, out, err))
        ulease, ubranch = "refs/gov/leases/fxQueue/unit/u1", "refs/heads/gov/fxQueue/u1"
        uacq = run_driver(na, "--lease", "acquire", "unit", "fxQueue", "u1")
        utip = read_tips().get(ulease, "")
        frc, fout = run_driver(na, "--lease", "fence", "unit", "fxQueue", "u1")
        flines = [ln for ln in fout.splitlines() if ln and not ln.startswith("unattended: NOTE")]   # stderr's notes
        check("992 AC1 `--lease fence unit fxQueue u1` held by this session prints one fence line naming the unit lease, "
              "exit 0", bool(utip and frc == 0 and len(flines) == 1
                             and flines[0].startswith(f"fence — {ulease} {utip} ")), (uacq, frc, fout))
        rc, out, err = run_queue_push(3, "gov/fxQueue/u1", "u1")
        landed = read_tips()
        check("992 AC1 the unit lease's holder pushes its unit branch through the unit fence",
              bool(landed.get(ubranch) == run_git("rev-parse", "HEAD", cwd=na).stdout.strip()
                   and landed.get(ulease, utip) != utip), (rc, out, err))
        utook = run_driver(nb, "--lease", "take-over", "unit", "fxQueue", "u1", user="agent5")
        before = read_tips()
        rc, out, err = run_queue_push(4, "gov/fxQueue/u1", "u1")
        check("992 AC1 after nb's unit take-over, na's unit branch push prints `lease refused` and the remote branch "
              "is unchanged", bool(utook[0] == 0 and out[-1:] and
                                   out[-1].startswith("build push — not pushed: lease refused")
                                   and read_tips().get(ubranch) == before.get(ubranch) == landed.get(ubranch)),
              (utook, rc, out, err))
    finally:
        shutil.rmtree(top, onexc=set_writable)


def test_breaker():
    """TOOL-dWellOiledMachine-49 AC1-AC5: `breaker.py fixture`, every case over a scratch clone: a refusal journaled
    with its act, rule and actor, or its session; a planted pre-commit gate's refusal journaled under an act and none
    at a terminal; three calls of one rule tripping the breaker and the act's next call refused by the breaker pack;
    an `owner` rule opening at once and the strict preset at two. Red against each `--plant`: the count keyed on the
    call itself, a gate pack that reads no return, and a fragment whose `needs-env` names the wrong variable."""
    def run_breaker(*args):
        p = subprocess.run([sys.executable, str(HERE / "breaker.py"), "fixture", *args], cwd=HERE, env=SCRATCH_ENV,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
        return p.returncode, p.stdout.replace("\r", "")
    rc, out = run_breaker()
    check("49 AC1-AC5 breaker.py fixture holds every case, exit 0",
          rc == 0 and "breaker: PASS — 0 failed" in out and "breaker: FAIL" not in out, (rc, out[-1200:]))
    for plant, case in (("input-key", "trip"), ("no-marker", "trip"), ("wrong-env", "trip")):
        rc, out = run_breaker("--case", case, "--plant", plant)
        check(f"49 breaker.py fixture --case {case} reds under --plant {plant}, exit 1",
              rc == 1 and f"breaker: FAIL · {case} · AC" in out, (rc, out[-800:]))


def test_spend():
    """TOOL-dWellOiledMachine-51 AC1-AC3: `spend.py --fixture`, every case over one scratch repository: the trend's
    rows, p50, p90 and suggestion under `measured`; a withheld record and an ended act with no record refusing
    `check` and the driver's `--close`, and a cap under `trace.cost = "none"`; the further act ending nothing under
    `measured` and ending the build at 5500 of 5000. Red against each `--plant`: a spend counting withheld fields
    as zero, and a cap check that never runs `--exhausted`."""
    def run_spend(*args):
        p = subprocess.run([sys.executable, str(HERE / "spend.py"), "--fixture", *args], cwd=HERE, env=SCRATCH_ENV,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=900)
        return p.returncode, p.stdout.replace("\r", "")
    rc, out = run_spend()
    check("51 AC1-AC3 spend.py --fixture holds every case, exit 0",
          rc == 0 and "spend: PASS — 7 case(s) · 0 failed" in out and "spend: FAIL" not in out, (rc, out[-1200:]))
    for plant, case in (("withheld-zero", "AC2 check hz"), ("cap-silent", "AC3 under a cap")):
        rc, out = run_spend("--plant", plant)
        check(f"51 spend.py --fixture reds {case} under --plant {plant}, exit 1",
              rc == 1 and f"spend: FAIL · {case}" in out, (rc, out[-800:]))


def test_map_reads():
    """TOOL-dWellOiledMachine-24 AC1-AC4: `map_reads.py --fixture`, every plant in its own scratch repository, fed
    to `map-reads.js` as the dispatcher feeds it. Red against a `check_map_in_slice` stubbed to answer inside and a
    pack whose MAP_CALL_RE matches nothing."""
    p = subprocess.run([sys.executable, str(HERE / "map_reads.py"), "--fixture"], cwd=HERE, env=SCRATCH_ENV,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
    out = p.stdout.replace("\r", "")
    check("24 AC1-AC4 map_reads.py --fixture holds every plant, exit 0",
          p.returncode == 0 and "map-reads: PASS — " in out and "map-reads: FAIL" not in out, (p.returncode, out[-1200:]))


HOOK_KEY_RE = re.compile(r"'(hooks\.[a-z-]+\.[a-z.-]+)'")
SIBLING_REQUIRE_RE = re.compile(r"require\(path\.join\(__dirname, *'([^']+)'\)\)")
# Each argv path after the script resolved with require.resolve; one line per path that does not.
SIBLING_RESOLVE_JS = ("for (const f of process.argv.slice(1)) { try { require.resolve(f) }"
                      " catch { console.log(f) } }")
# Every key the sources name, each looked up in `<dir>/messages.json` and rendered through `<lease>`'s
# loadMessages with `<slot>` per declared slot: one line per key that is absent or renders `unavailable`.
HOOK_RENDER_JS = (
    "const [, lease, dir, keys] = process.argv, fs = require('fs'), path = require('path'); let t = {};"
    "try { t = JSON.parse(fs.readFileSync(path.join(dir, 'messages.json'), 'utf8')).messages || {} } catch {}"
    "const { renderMessage } = require(lease).loadMessages();"
    "for (const k of JSON.parse(keys)) { const m = t[k];"
    " if (!m) { console.log(k + ' is no key of messages.json'); continue }"
    " const text = renderMessage(k, Object.fromEntries((m.slots || []).map((s) => [s, '<' + s + '>'])), dir);"
    " if (text.includes('unavailable')) console.log(k + ' renders ' + text.split('\\n')[0]) }")


def check_hooks_load(kit):
    """The misses of the kit directory `kit`: each `*.js` whose source requires through `path.join` that does
    not load under node with empty stdin, naming its `Cannot find module` line; and each `'hooks.<pack>.<rule>…'`
    key literal in those sources that is no key of `kit`'s `messages.json` or renders `unavailable` through this
    kit's `run-lease.js#loadMessages`, naming the module. Each `require(path.join(__dirname, '<f>'))` literal, a lazy
    one inside a function body included, is also resolved statically with `require.resolve` from `kit`, and a miss
    names the module and the sibling (TOOL-dWellOiledMachine-90 S9). An empty module or key population is a miss."""
    mods = sorted(p for p in kit.glob("*.js") if "require(path.join(" in p.read_text(encoding="utf-8"))
    if not mods:
        return ["no module requires through path.join: an empty population is a refusal, never a pass"]
    misses, keys = [], {}
    sibs = {(m.name, f) for m in mods for f in SIBLING_REQUIRE_RE.findall(m.read_text(encoding="utf-8"))}
    if not sibs:
        misses.append("no require(path.join(__dirname, '<f>')) literal: an empty population is a refusal, never a pass")
    p = subprocess.run(["node", "-e", SIBLING_RESOLVE_JS, *sorted({str(kit / f) for _, f in sibs})], cwd=kit,
                       stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       timeout=60)
    unresolved = {pathlib.Path(ln.strip()).name for ln in p.stdout.splitlines() if ln.strip()}
    misses += [f"{name} requires {f}, which does not resolve" for name, f in sorted(sibs) if f in unresolved]
    for m in mods:
        p = subprocess.run(["node", "-e", "require(process.argv[1])", str(m)], cwd=kit, stdin=subprocess.DEVNULL,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        if p.returncode:
            why = next((ln for ln in p.stderr.splitlines() if "Cannot find module" in ln), p.stderr.strip()[-300:])
            misses.append(f"{m.name} does not load: {why}")
        for k in HOOK_KEY_RE.findall(m.read_text(encoding="utf-8")):
            keys.setdefault(k, m.name)
    if not keys:
        return misses + ["no 'hooks.<pack>.<rule>' key literal: an empty population is a refusal, never a pass"]
    p = subprocess.run(["node", "-e", HOOK_RENDER_JS, str(HERE / "run-lease.js"), str(kit), json.dumps(sorted(keys))],
                       cwd=kit, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=60)
    misses += [f"{ln} · named by {keys[ln.split()[0]]}" for ln in p.stdout.splitlines() if ln.strip()]
    if p.returncode:
        misses.append(f"the render probe exited {p.returncode}: {p.stderr.strip()[-300:]}")
    return misses


def test_hooks_load():
    """TOOL-dWellOiledMachine-64 S4 (AC2, AC3): every module of this kit requiring through `path.join` loads, and
    every hook message key those modules name is in this kit's `messages.json` and renders. Red against a scratch
    copy of the modules with `run-lease.js` removed, and against a copy of the table with one hook key deleted.
    A lazy `require` of a `__dirname` sibling is resolved statically (TOOL-dWellOiledMachine-90 S9, AC9).
    WHAT IT DOES NOT CHECK: a require whose path is built at runtime rather than written as a `__dirname` literal,
    `render-message.js` among them, and a key built at runtime rather than written as a literal."""
    got = check_hooks_load(HERE)
    check("64 AC2 AC3 every path.join-requiring module loads and every hook key it names renders from messages.json",
          got == [], got)
    mods = [p for p in HERE.glob("*.js") if "require(path.join(" in p.read_text(encoding="utf-8")]
    with tempfile.TemporaryDirectory() as t:
        scratch = pathlib.Path(t)
        for p in mods:
            shutil.copy(p, scratch / p.name)
        shutil.copy(HERE / "messages.json", scratch / "messages.json")
        (scratch / "run-lease.js").unlink()
        got = check_hooks_load(scratch)
        check("64 AC3 a copy with run-lease.js removed reds, naming stop-guard.js and run-lease.js",
              any(m.startswith("stop-guard.js does not load: ") and "run-lease.js" in m for m in got), got)
        check("90 AC9 the static probe names every module requiring run-lease.js, gate-guard.js's lazy ones included",
              {m.split()[0] for m in got if m.endswith("requires run-lease.js, which does not resolve")}
              == {"gate-guard.js", "mail-notice.js", "stall-recorder.js", "stop-guard.js"}, got)
        shutil.copy(HERE / "run-lease.js", scratch / "run-lease.js")
        table = json.loads((HERE / "messages.json").read_text(encoding="utf-8"))
        del table["messages"]["hooks.mail-notice.unread"]
        (scratch / "messages.json").write_text(json.dumps(table), encoding="utf-8")
        got = check_hooks_load(scratch)
        check("64 AC2 a table with one hook key deleted reds, naming the key and its module",
              got == ["hooks.mail-notice.unread is no key of messages.json · named by mail-notice.js"], got)


def test_fixture_list():
    desc = tomllib.loads((HERE / "kit.toml").read_text(encoding="utf-8"))
    listed = {f for rule in desc["files"] if rule.get("role") == "project-owned" and isinstance(rule["include"], list)
              for f in rule["include"] if f.startswith("fixtures/")}
    present = {p.relative_to(HERE).as_posix() for p in (HERE / "fixtures").rglob("*") if p.is_file()}
    check("kit.toml names every file under fixtures/, and nothing else", listed == present,
          sorted(listed ^ present))


# TOOL-dWellOiledMachine-79 S13: a module defines the flag where it compares its argv to a bare `--fixture`; a call
# naming another module's `--fixture` beside more words is no definition, and a fixture that needs one more word
# (next.py's plant, spike.py's case) runs under an arm above, not bare here: `test_fixture_routes` asks that of each.
FIXTURE_FLAG_RE = re.compile(r'\["--fixture"\]|== "--fixture"')
MODULE_BOUND = 1200   # seconds one module's fixture may take


def read_module_texts(here=HERE) -> dict:
    """`{name: text}` of every tracked `*.py` directly in `here`, this file excepted, in the order of their names."""
    p = subprocess.run(["git", "ls-files", "-z", "--", "*.py"], cwd=str(here), capture_output=True, timeout=60)
    names = sorted(n for n in p.stdout.decode("utf-8", "replace").split("\0") if n and "/" not in n)
    return {n: (pathlib.Path(here) / n).read_text(encoding="utf-8", errors="replace") for n in names if n != pathlib.Path(__file__).name}


def read_fixture_modules(here=HERE) -> list:
    """S13: every tracked `*.py` directly in `here` whose source defines a `--fixture` flag, this file excepted."""
    return [n for n, text in read_module_texts(here).items() if FIXTURE_FLAG_RE.search(text)]


def read_arm_words(source) -> dict:
    """`{arm: the strings it holds}` of each arm of this suite's `source`, its docstring left out and those of each function of the file it
    calls by name put in, since an arm may run a module through one."""
    defs = {node.name: node for node in ast.parse(source).body if isinstance(node, ast.FunctionDef)}
    words = {name: {part.value for part in ast.walk(node) if isinstance(part, ast.Constant) and isinstance(part.value, str)
                    } - {ast.get_docstring(node, clean=False)} for name, node in defs.items()}
    return {name: words[name].union(*(words[part.func.id] for part in ast.walk(node) if isinstance(part, ast.Call) and isinstance(
        part.func, ast.Name) and part.func.id in words)) for name, node in defs.items() if name.startswith("test_")}


def scan_unrun_fixtures(texts, arms) -> list:
    """The modules of `texts` that hold a `--fixture` flag nobody runs: `--modules` does not, since they define no bare one, and no arm of
    `arms` holds both that flag and the module's name."""
    return [name for name, text in texts.items() if '"--fixture"' in text and not FIXTURE_FLAG_RE.search(text)
            and not any({name, "--fixture"} <= words for words in arms.values())]


def test_fixture_routes():
    """The closing review of dShippedRelease, M10: a module's fixture runs on some leg, or it guards nothing. Red against `cadence.py` as
    it stood, whose plants needed a word `--modules` does not give and that no arm gave. It does not check that an arm runs each plant."""
    arms = read_arm_words(pathlib.Path(__file__).read_text(encoding="utf-8"))
    del arms[test_fixture_routes.__name__]   # it names the modules it plants, and runs none
    texts = read_module_texts()
    check("M10 every module's --fixture is run by --modules or by an arm that names it", scan_unrun_fixtures(texts, arms) == [],
          scan_unrun_fixtures(texts, arms))
    named = [name for name, text in texts.items() if '"--fixture"' in text and not FIXTURE_FLAG_RE.search(text)]
    check("M10 and some module is held by its arm alone", named != [], named)
    planted = {"cadence.py": 'if argv[:2] == ["--fixture", "--plant"]:', "next.py": texts["next.py"], "launch.py": texts["launch.py"]}
    check("M10 one whose plants no leg runs is named", scan_unrun_fixtures(planted, arms) == ["cadence.py"], scan_unrun_fixtures(planted, arms))
    check("M10 and one is where its arm is gone", scan_unrun_fixtures(planted, {}) == ["cadence.py", "next.py"], scan_unrun_fixtures(planted, {}))


def test_spike_env():
    """TOOL-dWellOiledMachine-79 S24: the live arm's child is handed none of the session's own keys, asked offline by `spike.py`'s stub."""
    p = subprocess.run([sys.executable, str(HERE / "spike.py"), "--fixture", "--case", "env"], cwd=HERE, env=SCRATCH_ENV,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    check("79 S24 spike.py --fixture --case env leaks no session key, exit 0", p.returncode == 0 and "spike — env case · ok" in p.stdout,
          (p.returncode, (p.stdout + p.stderr)[-600:]))


def run_fixture_modules(listing=False, here=HERE) -> int:
    """S13: `python <m> --fixture` per module of `read_fixture_modules`, one line each; an empty population is
    exit 1, never a pass. With `listing`, the population alone, nothing run."""
    mods = read_fixture_modules(here)
    if not mods:
        print("runtime modules: 0 module(s) define --fixture · an empty population is not a pass")
        return 1
    if listing:
        print("\n".join(mods))
        return 0
    failed = 0
    for m in mods:
        try:
            p = subprocess.run([sys.executable, m, "--fixture"], cwd=str(here), env=SCRATCH_ENV, capture_output=True,
                               text=True, encoding="utf-8", errors="replace", timeout=MODULE_BOUND)
            rc, last = p.returncode, ((p.stdout + p.stderr).strip().splitlines() or ["(no output)"])[-1]
        except subprocess.TimeoutExpired:
            rc, last = None, f"no exit within {MODULE_BOUND}s"
        failed += rc != 0
        print(f"runtime module — {m} · {'ok' if rc == 0 else 'FAIL'} · exit {rc} · {last[:200]}", flush=True)
    print(f"runtime modules: {len(mods)} module(s) · {failed} failed")
    return 1 if failed else 0


# >>> suite_grant_py — canonical copy: suite_grant.py in gov's lib dir (byte-identical; gated)
def check_suite_grant(name, covers):
    """Return when this launch may run the suite <name>; else print the refusal and exit 77."""
    import os
    import re
    import sys
    import time
    if not os.environ.get("CLAUDECODE"):
        return
    life = 43200
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", sid):
        sid = ""
    now = int(time.time())
    common = ""
    if sid:
        # walk up from the suite's own directory to the nearest .git; a FILE means a linked
        # worktree: its gitdir line, then the commondir file beside it, relative to the file's dir
        d = os.path.abspath(os.path.dirname(sys.argv[0]) or ".")
        while True:
            dot = os.path.join(d, ".git")
            if os.path.isdir(dot):
                common = dot
                break
            if os.path.isfile(dot):
                try:
                    with open(dot, encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                if not line.startswith("gitdir: ") or len(line) == len("gitdir: "):
                    break
                g = line[len("gitdir: "):]
                if not re.match(r"/|[A-Za-z]:", g):
                    g = os.path.join(d, g)
                try:
                    with open(os.path.join(g, "commondir"), encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                common = g if not line else line if re.match(r"/|[A-Za-z]:", line) else os.path.join(g, line)
                break
            up = os.path.dirname(d)
            if up == d:
                break
            d = up
    if common:
        try:
            with open(os.path.join(common, "suite-grants", sid + ".tsv"), encoding="utf-8",
                      errors="replace", newline="") as fh:
                for raw in fh:
                    at, s, names = (re.split(r"\t+", raw.rstrip("\n").strip("\t"), maxsplit=2) + ["", ""])[:3]
                    names = names.rstrip("\r")
                    if not at.isdigit() or not at.isascii():
                        continue
                    if s == sid and 0 <= now - int(at) <= life:
                        if (" %s " % name) in (" %s " % names) or " all " in (" %s " % names):
                            return
        except OSError:
            pass
    sys.stdout.flush()
    sys.stdout.buffer.write(("skipped — %s · owner opt-in absent\n  %s covers %s. To let an agent run it "
                             "in this session, the owner types this line in chat: slow suites: %s\n"
                             % (name, name, covers, name)).encode("utf-8"))
    sys.stdout.buffer.flush()
    sys.exit(77)
# <<< suite_grant_py


def main():
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if sys.argv[1:] == ["--modules", "--list"]:
        return run_fixture_modules(listing=True)
    if sys.argv[1:] not in ([], ["--modules"]):
        print("usage: python selftest.py [--modules [--list]]", file=sys.stderr)
        return 2
    if sys.argv[1:] == ["--modules"]:
        check_suite_grant(os.path.basename(sys.argv[0]), "the runtime selftest leg")
        os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
        SCRATCH_ENV.pop("CLAUDECODE", None)   # copied at import, and each module's fixture runs under it
    for arm in (test_fixture_list, test_decoder, test_launch, test_adopter, test_check, test_live_launcher,
                test_journal_write, test_journal_prune, test_table_parity, test_tick_prune, test_profile,
                test_points, test_cadence_page, test_purposes, test_grants, test_harness, test_hosts, test_session_tick, test_cut_session, test_cadence, test_facts,
                test_conformance, test_next, test_act, test_launch_role, test_admission, test_ledgers, test_beat, test_intake,
                test_ratify, test_session_node, test_declaration_refused,
                test_build_push, test_lease_store,
                test_queue_fence, test_breaker, test_spend, test_map_reads, test_hooks_load, test_fixture_routes, test_spike_env):
        arm()
    print(f"runtime selftest: {len(results)} arm(s) · {results.count(False)} failed")
    # S13: under `--modules` (the leg's argv) every module's own fixture runs after the arms.
    modules = run_fixture_modules() if sys.argv[1:] == ["--modules"] else 0
    return 1 if False in results or modules else 0


if __name__ == "__main__":
    sys.exit(main())
