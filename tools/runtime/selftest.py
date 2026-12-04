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
  paths only and an unlisted fixture would ship.

WHAT IT DOES NOT CHECK: the live arm. `spike.py --live` needs a logged-in `claude` and the live API,
and runs about 40 minutes; its rows are graded by reading them, never by this suite.
Exit 0 every arm held, 1 one did not.
"""
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
FIX = HERE / "fixtures" / "spike"
sys.path.insert(0, str(HERE))
import launch  # noqa: E402
# The tool root and both kits are read from this file's own place, never spelled: an install at any
# other prefix still lays the scratch repository out as its own tree does.
POLICY = launch.resolve_kit_dir("policy", "policy.py", HERE)
KIT_REL, POLICY_REL = pathlib.Path(HERE.parent.name, HERE.name), pathlib.Path(HERE.parent.name, POLICY.name)
BAD = ("--dangerously-skip-permissions", "--allow-dangerously-skip-permissions", "--permission-mode")
# A runner's GIT_DIR or GOV_DEFAULT_BRANCH would retarget the scratch repository's git and `policy.py get`.
SCRATCH_ENV = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GOV_"))}
results = []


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
        (repo / KIT_REL).mkdir(parents=True)
        (repo / ".governance").mkdir()
        shutil.copy(HERE / "launch.py", repo / KIT_REL / "launch.py")
        shutil.copytree(POLICY, repo / POLICY_REL, ignore=shutil.ignore_patterns("__pycache__"))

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
        check("AC5 headless: -p, json, --json-schema, --agent spike-role, one --settings holding the grant",
              check_shape(hargv) and h[2] == "headless" and hargv[hargv.index("--agent") + 1] == "spike-role"
              and hargv.count("--settings") == 1
              and json.loads(hargv[hargv.index("--settings") + 1]) == {"permissions": grant}, h)
        h2 = run_probe(None, bare)
        check("AC5 without permissions the argv carries no --settings", check_shape(h2[0]) and "--settings" not in h2[0], h2)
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
    p = subprocess.run(["bash", str(HERE / "adopt-runtime.sh"), "--check"], capture_output=True, text=True, encoding="utf-8",
                       timeout=120)
    check("AC8 adopt-runtime.sh --check exits 0 in this tree", p.returncode == 0, p.stdout + p.stderr)
    root = pathlib.Path(tempfile.mkdtemp(prefix="rt-"))
    try:
        shutil.copytree(HERE, root / KIT_REL, ignore=shutil.ignore_patterns("__pycache__", "fixtures"))
        subprocess.run(["git", "init", "-q"], cwd=root, env=SCRATCH_ENV, capture_output=True, timeout=60)
        p = subprocess.run(["bash", str(root / KIT_REL / "adopt-runtime.sh"), "--check"], capture_output=True,
                           text=True, encoding="utf-8", timeout=120)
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


def test_fixture_list():
    desc = tomllib.loads((HERE / "kit.toml").read_text(encoding="utf-8"))
    listed = {f for rule in desc["files"] if rule.get("role") == "project-owned" and isinstance(rule["include"], list)
              for f in rule["include"] if f.startswith("fixtures/")}
    present = {p.relative_to(HERE).as_posix() for p in (HERE / "fixtures").rglob("*") if p.is_file()}
    check("kit.toml names every file under fixtures/, and nothing else", listed == present,
          sorted(listed ^ present))


def main():
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    for arm in (test_fixture_list, test_decoder, test_launch, test_adopter, test_check, test_live_launcher):
        arm()
    print(f"runtime selftest: {len(results)} arm(s) · {results.count(False)} failed")
    return 1 if False in results else 0


if __name__ == "__main__":
    sys.exit(main())
