#!/usr/bin/env python3
"""release_fixture.py — the release program's cases, over a stub engine and a bare remote (DEPL-dShippedRelease-15).

    python release_fixture.py --all
    python release_fixture.py --case <name> [--blind]

A case builds the loop kit's `LandingWorld`, one bare remote and two clones, and runs this tree's own `release.py` in them, the
leases, the mail and the records through the real driver. What it stubs is outside this repository: `engine.py` keeps each
environment's deployment in a file, and `verify.py` exits as the case says for each commit. The registry they are rows of is
the case's own, and so is the policy file, which is committed and pushed, since every value is read at the landed revision. A
landing and its core verdict are planted on the remote as the writers of the loop kit's own cases leave them.

`--blind` gives the case an engine that ignores `--expect`: `stale-rollback` must then miss, which shows that the case reads
the compare-and-swap and not the lease alone. `--all` runs it so once more, and is red where that run held, or missed by anything
but its line `BLIND_LINE`.

One line per check, exit 0 where every one held, else 1; a case that raises is a miss. `--all` runs `CASE_JOBS` cases at once,
each in a process and a temp directory of its own, and one that passes `CASE_BOUND_S` is a miss by name.

WHAT IT DOES NOT CHECK: a real engine, a remote other than a local bare repository, and two passes that overlap in time, which
the engine's compare-and-swap and the lease's own suite decide.
"""
import argparse
import concurrent.futures
import contextlib
import functools
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import time
import traceback
from unittest import mock

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).absolute().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import adapters  # noqa: E402  which puts the loop and the runtime kit on the import path
import deploy_fixture as df  # noqa: E402
import deploy_items as di  # noqa: E402
import points  # noqa: E402
import release as rel  # noqa: E402
from loop_witness import FIXTURE_REMOTE, read_git, run_fixture_git, write_fixture_files  # noqa: E402

SAY = "release-fixture"
CASE_JOBS, CASE_BOUND_S = 6, 1200
#: The case that `--all` runs with a blind engine too, and the one check of it that such an engine must miss.
BLIND_CASE, BLIND_LINE = "stale-rollback", "the engine was asked with the old id and refused it"
#: The session of the second holder, another than the world's own.
FX_OTHER = df.FX_SID_NEXT
FX_POLICY = ".governance/policy.toml"
#: The stub engine: a deployment an environment in `state.json`, its `file` the commit last written there, each call a line of
#: `calls`, and `mode.json` what goes wrong: the exits its next calls of a verb take, or `blind`. A planned 5 is a swap that was
#: made and does not run, the new deployment down, or with `old-runs` the one before it still up; a planned 40 or 45 is a swap whose
#: answer never came back, exit 4, the new deployment up or down.
FX_ENGINE = '''import json, pathlib, sys
here = pathlib.Path(__file__).parent
def read(name):
    path = here / name
    return json.loads(path.read_text()) if path.is_file() else {}
verb, env, *rest = sys.argv[1:] + [""]
state, mode = read("state.json"), read("mode.json")
now = state.get(env, {"id": "none", "sha": ""})
code = plan = 0
if mode.get(verb):
    code = plan = mode[verb].pop(0)
    (here / "mode.json").write_text(json.dumps(mode))
if verb == "read-back" and not plan:
    code = 0 if rest[0] == now["sha"] and not now.get("down") else 2
elif verb in ("promote", "rollback") and plan in (0, 5, 40, 45):
    if rest[2] != now["id"] and not mode.get("blind"):
        code = 3
    else:
        code = 4 if plan > 5 else plan
        made = state["made"] = state.get("made", 0) + 1
        new = {"id": "dep-%d" % made, "sha": rest[0], "down": plan % 10 == 5}
        now = state[env] = {**(now if plan == 5 and mode.get("old-runs") else new), "file": rest[0]}
        (here / "state.json").write_text(json.dumps(state))
if verb != "probe":
    with open(here / "calls", "a") as said:
        said.write(" ".join([verb, env, *rest]).strip() + " = %d\\n" % code)
if code == 0:
    print(now["id"])
sys.exit(code)
'''
#: The stub verify: the exit the case says for the commit, else 0.
FX_VERIFY = '''import json, pathlib, sys
path = pathlib.Path(__file__).parent / "verify.json"
said = json.loads(path.read_text()) if path.is_file() else {}
code = said.get(sys.argv[2], 0) if len(sys.argv) > 2 else 0
print("verify of %s exits %d" % (sys.argv[2:], code))
sys.exit(code)
'''
#: A runner that says it ran.
FX_RUNNER = 'import pathlib\n(pathlib.Path(__file__).parent / "ran").write_text("ran")\n'
FX_POINT = '[[point]]\nname = "%s"\npurpose = "the fixture"\ncontract = "the fixture\'s"\n' % di.RELEASE_POINT


def render_row(name, kind, script, *words, **more):
    """One `[[adapter]]` row at the release point whose `run` is the stub `script`."""
    run = [sys.executable, pathlib.Path(script).as_posix(), *words]
    row = {"point": di.RELEASE_POINT, "name": name, "kind": kind, "run": run, "witness-source": "the fixture's own file",
           "probe": [sys.executable, "-c", "pass"], "fallback": "none", "tenancy": "local", "retention": "none",
           "region": "local", "grant": {"service": "local", "scopes": [], "secret": "anonymous"}, **more}
    return "\n[[adapter]]\n" + "".join("%s = %s\n" % (k, adapters.render_toml_value(v)) for k, v in row.items())


def write_registry(w, cas="native", runner=False):
    """The case's registry: the stub engine and verify, and the stub runner where asked."""
    write_fixture_files(w.top, {"points.toml": FX_POINT + render_row("stub", "deploy-engine", w.top / "engine.py", cas=cas) +
                                render_row("stub-verify", "verify", w.top / "verify.py") +
                                (render_row("stub-runner", "release-runner", w.top / "runner.py") if runner else "")})


def set_policy(w, *lines, environments=("staging",)):
    """The project's policy file holding `lines` and the stubs of `environments`, landed on main."""
    text = "\n".join([*lines, "release.environments = %s" % json.dumps(list(environments)), *(
        'release.env.%s.%s = "%s"' % (name, fact, value) for name in environments for fact, value in (
            ("engine", "stub"), ("verify", "stub-verify")))]) + "\n"
    set_policy_text(w, text)


def set_policy_text(w, text):
    """`text` as the policy file, landed on main and read back from both clones."""
    di.write_fixture_commit(w.a, {FX_POLICY: text}, "policy")
    run_fixture_git(w.a, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    run_fixture_git(w.b, "fetch", "-q", FIXTURE_REMOTE)


def write_landing(w, verdict="GREEN", seen=True):
    """One commit landed on main with its landing record, and its core verdict unless None -> its sha. The clone `b` fetches it
    unless `seen` is false."""
    n = w.landed = getattr(w, "landed", 0) + 1
    sha = di.write_fixture_commit(w.a, {"work-%d.txt" % n: "%d\n" % n}, "TOOL-%s-1: work %d" % (di.FX_BUILD, n))
    run_fixture_git(w.a, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    if seen:
        run_fixture_git(w.b, "fetch", "-q", FIXTURE_REMOTE)
    df.write_landing_plant(w, sha)
    if verdict:
        df.write_core_plant(w, sha, verdict)
    return sha


def set_main(w, sha):
    """The default branch rewritten to end at `sha`, on the remote and in the clone `a`."""
    run_fixture_git(w.a, "reset", "-q", "--hard", sha)
    run_fixture_git(w.a, "push", "-q", "--force", FIXTURE_REMOTE, "HEAD:main")


def write_red_promotion(w):
    """One more landing promoted into `staging` whose verify is red, its route owed -> its sha."""
    sha = write_landing(w)
    write_verify_exit(w, sha, 1)
    for name in ("pick", "approve-auto", "promote", "verify"):
        run_release(w, "item", name, "staging")
    w.check("the promotion is red and its route owed", rel.read_pass("staging", w.a).get("verdict") == "red", sha[:8])
    return sha


def run_release(w, *argv, clone=None, session=None):
    """`(exit, output)` of `release.py <argv>` in `clone`, the clone `a` by default, as `session` where one is given."""
    said = io.StringIO()
    with mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": session} if session else {}), contextlib.redirect_stdout(said):
        rc = rel.main([*argv, "--root", str(clone or w.a)])
    print(said.getvalue(), end="", flush=True)
    return rc, said.getvalue()


def run_pass(w, environment):
    """`(exit, output)` of one pass of `environment` in the clone `a`, for a case whose subject is not the tick's walk."""
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        rc = rel.run_release_items(environment, w.a)
    print(said.getvalue(), end="", flush=True)
    return rc, said.getvalue()


def write_release_plant(w, sha, environment, outcome="verified"):
    """The release record of `sha` in `environment` on the hub, as an earlier pass left it."""
    w.write_hub_commit(rel.derive_release_ref(sha, environment), di.render_record_body(rel.RELEASE_HEAD, rel.RELEASE_FIELDS, {
        **dict.fromkeys(rel.RELEASE_FIELDS, "-"), "sha": sha, "environment": environment, "outcome": outcome}))


def render_stop(sha, outcome, environment="staging"):
    """The line of a pick that the release of `sha`, ended `outcome`, left with nothing."""
    return "release — %s · nothing · stopped at %s · %s" % (environment, sha[:8], outcome)


@contextlib.contextmanager
def remove_remote(w, call="", back=False):
    """The bare remote gone at the driver call whose script holds `call`, before the block where none is named -> a list that
    holds the script once it was met. It is back after that call alone with `back`, else after the block."""
    met, gone, run_real = [], w.top / "hub.gone", di.run_queue_driver

    def run_hidden(root, script, *args):
        """The driver's own call, the remote taken away ahead of the first one that `call` names."""
        here = call and call in script and not met
        if here:
            met.append(script)
            w.hub.rename(gone)
        try:
            return run_real(root, script, *args)
        finally:
            if here and back:
                gone.rename(w.hub)
    if not call:
        w.hub.rename(gone)
    try:
        with mock.patch.object(di, "run_queue_driver", run_hidden):
            yield met
    finally:
        if gone.is_dir():
            gone.rename(w.hub)


def check_pickable(w, shas):
    """Whether each of `shas` is green and has no release record in `staging`, so a walk that reached one would pick it."""
    _line, landings, releases, _exits = rel.read_release_line("staging", w.a)
    return bool(shas) and all(rel.check_line_green(sha, landings[sha], w.a) and not rel.read_line_release(
        sha, "staging", releases, w.a) for sha in shas)


def read_state(w, environment="staging"):
    """`(id, sha)` of the deployment the stub engine holds in `environment`."""
    path = w.top / "state.json"
    now = (json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}).get(environment, {"id": "none", "sha": ""})
    return now["id"], now["sha"]


def read_written(w, environment="staging"):
    """`(sha, down)`: the commit the stub engine last wrote in `environment`, and whether what it holds there is down."""
    now = json.loads((w.top / "state.json").read_text(encoding="utf-8"))[environment]
    return now["file"], now["down"]


def read_calls(w, *verbs):
    """The calls of `verbs` the stub engine took, in order."""
    path = w.top / "calls"
    return [ln for ln in (path.read_text(encoding="utf-8").splitlines() if path.is_file() else ()) if ln.split()[0] in verbs]


def write_mode(w, **mode):
    """What goes wrong with the stub engine from now on, as `FX_ENGINE` reads it."""
    write_fixture_files(w.top, {"mode.json": json.dumps(mode)})


def write_verify_exit(w, sha, code):
    """The stub verify exits `code` for `sha` from now on."""
    path = w.top / "verify.json"
    said = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    write_fixture_files(w.top, {"verify.json": json.dumps({**said, sha: code})})


def read_hub_record(w, ref):
    """The fields of the record the hub holds at `ref`, {} for none."""
    text = read_git(w.hub, "log", "-1", "--format=%B", ref, "--")[1] if w.read_ref(ref) else ""
    return dict(ln.split(": ", 1) for ln in text.splitlines()[2:] if ": " in ln)


def read_outcome(w, sha, environment="staging"):
    """The outcome of the release record of `sha` in `environment` on the hub, None for none."""
    return read_hub_record(w, rel.derive_release_ref(sha, environment)).get("outcome")


def read_lease_state(w, environment="staging"):
    """`(status, epoch)` of the promotion lease on the hub."""
    got = read_hub_record(w, "refs/gov/leases/run/release/%s" % environment)
    return got.get("status"), got.get("epoch")


def read_items(w, kind):
    """The owner items of `kind` the fixture build raised, each `(id, option)`."""
    return di.read_build_items(kind, di.FX_BUILD, w.a)


def write_answer(w, kind, option):
    """The one open item of `kind` answered `option`, by the owner's own verb past a planted terminal proof."""
    for item, answer in read_items(w, kind):
        if answer is None:
            di.run_fixture_answer(w.a, item, option)


def write_lease_age(clone, hours=48):
    """Every sighting `clone` has kept moved `hours` back, so a lease it saw live is past its expiry."""
    path = clone / ".git/gov-feed.log"

    def render_older(m):
        """One stamp, `hours` earlier."""
        at = time.mktime(time.strptime(m[0], "%Y-%m-%dT%H:%M:%SZ")) - hours * 3600
        return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.localtime(at))
    path.write_bytes(re.sub(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", render_older, path.read_text(encoding="utf-8")).encode("utf-8"))


# ------------------------------------------------------------------------------------------------- the cases
def check_slot(w):
    """AC3: the core's green road runs each runner of its own point, and none where there is no row."""
    write_registry(w, runner=True)
    write_fixture_files(w.top, {"runner.py": FX_RUNNER})
    sha = write_landing(w)
    rc, said = w.run_verb(w.a, "core", di.FX_BUILD, sha)
    w.check("a green verdict starts the one runner and still ends on the core's own line", rc == 0 and
            said.splitlines()[-2:] == ["release slot — 1 runner(s)", "core — %s · green" % sha[:8]], said.strip()[-90:])
    for _try in range(100):
        if (w.top / "ran").is_file():
            break
        time.sleep(0.2)
    w.check("the runner ran, by itself", (w.top / "ran").is_file(), "ran")
    write_registry(w)
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        di.run_release_slot(sha, w.a)
    w.check("with no runner's row it starts none", said.getvalue() == "release slot — 0 runner(s)\n", said.getvalue().strip())
    text = (w.top / "points.toml").read_text(encoding="utf-8") + render_row(
        "gone", "release-runner", "x", kit="no-such-kit", anchor="gone.py").replace("/x", "/{tool}").replace('"x"', '"{tool}"')
    write_fixture_files(w.top, {"points.toml": text})
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        di.run_release_slot(sha, w.a)
    w.check("a runner whose kit is not installed is said, and decides nothing", "gone · unarmed" in said.getvalue() and
            said.getvalue().endswith("0 runner(s)\n"), said.getvalue().splitlines()[-1])
    write_registry(w, runner=True)
    for what, planted, why in (("fails", {"RENDER_ARGV_PY": "raise SystemExit(3)"}, "its argv was not rendered, exit 3"),
                               ("does not end", {"RENDER_ARGV_PY": "input()\nimport time\ntime.sleep(60)", "WAIT_BOUND_S": 1},
                                "its argv was not rendered within 1 s")):
        said = io.StringIO()
        with contextlib.redirect_stdout(said), mock.patch.multiple(di, **planted):
            di.run_release_slot(sha, w.a)
        w.check("a supervisor that %s starts no runner, and the slot says why" % what, said.getvalue().endswith(
            " · unarmed · %s\nrelease slot — 0 runner(s)\n" % why), said.getvalue().strip())


def check_environments(w):
    """AC4: a name no ref can hold, a listed environment with no engine, and no environment."""
    rc, said = run_release(w, "tick")
    w.check("an empty list runs nothing", (rc, said) == (0, "release — no environments\n"), (rc, said.strip()))
    set_policy_text(w, 'release.environments = ["a..b"]\n')
    rc, said = run_release(w, "tick")
    w.check("a name git refuses is refused by name before any lease", rc == 2 and "a..b" in said and
            not read_lease_state(w, "a..b")[0], said.strip())
    set_policy_text(w, 'release.environments = ["2026-12-27"]\n')
    rc, said = run_release(w, "tick")
    w.check("a name spelled as a day is refused, the daily run's own lease", rc == 2 and "2026-12-27" in said, said.strip())
    set_policy_text(w, 'release.environments = ["staging"]\n')
    write_landing(w)
    rc, said = run_release(w, "tick")
    w.check("a listed environment with no engine is refused by its key", rc == 2 and "release.env.staging.engine" in said and
            read_lease_state(w) == (None, None), said.strip())
    set_policy_text(w, 'release.environments = ["staging"]\nrelease.env.staging.engine = "stub"\n')
    rc, said = run_release(w, "tick")
    w.check("and one with no verify by that key", rc == 2 and "release.env.staging.verify" in said, said.strip())
    set_policy_text(w, 'release.environments = ["staging"]\nrelease.env.staging.engine = "absent"\n'
                       'release.env.staging.verify = "stub-verify"\n')
    rc, said = run_release(w, "tick")
    w.check("a name no row registers is refused by it", rc == 2 and "absent" in said and not read_calls(w, "read-current"),
            said.strip())
    set_policy_text(w, 'release.environments = ["prod.eu"]\nrelease.env."prod.eu".engine = "gone"\nrelease.env."prod.eu".verify = "stub-verify"\n')
    rc, said = run_release(w, "tick")
    w.check("DEPL-dShippedRelease-78 AC16: a name that holds a dot has its own keys, quoted, and is refused by what they say", rc == 2 and
            "release.env.prod.eu.engine names gone" in said and "no catalogue key" not in said, said.strip())


def check_stale_rollback(w):
    """AC5: a holder taken over after its own promotion rolls nothing back, by the engine's compare-and-swap alone."""
    set_policy(w, 'deploy.on-verify-fail = "rollback-and-ask"')
    first = write_landing(w)
    w.check("the first commit is verified", run_release(w, "tick")[0] == 0 and read_outcome(w, first) == "verified",
            read_state(w))
    second = write_landing(w)
    write_verify_exit(w, second, 1)
    for name in ("pick", "approve-auto", "promote", "verify"):
        run_release(w, "item", name, "staging")
    ours = read_state(w)
    w.check("the holder promoted the second and its verify is red", ours[1] == second and
            rel.read_pass("staging", w.a).get("verdict") == "red", ours)
    third = write_landing(w)
    rc, said = run_release(w, "item", "pick", "staging", clone=w.b, session=FX_OTHER)
    w.check("while the lease is fresh another session is held off", rc == 0 and "skip · held elsewhere" in said, said.strip())
    write_lease_age(w.b)
    for name in ("pick", "approve-auto", "promote"):
        rc, said = run_release(w, "item", name, "staging", clone=w.b, session=FX_OTHER)
    theirs = read_state(w)
    w.check("past its expiry it is taken over, and an id read at the new pick is expected and holds", rc == 0 and
            theirs[1] == third and read_lease_state(w) == ("live", "3"), (theirs, read_lease_state(w)))
    rc, said = run_release(w, "item", "route", "staging")
    w.check("the stale holder's rollback says so in the words a promotion does, and hands back no lease that is another's", rc == 0 and
            said.splitlines()[-1:] == ["release — staging · stale · compare-and-swap refused"], said.strip().splitlines()[-2:])
    w.check(BLIND_LINE, read_calls(w, "rollback") == [
        "rollback staging %s --expect %s = 3" % (first, ours[0])], read_calls(w, "rollback"))
    w.check("and the environment runs what the new holder put there", read_state(w) == theirs, read_state(w))
    w.check("no record names it, the lease stands, and nothing is under way here", read_outcome(w, second) is None and
            read_lease_state(w) == ("live", "3") and rel.read_pass("staging", w.a) == {}, read_lease_state(w))
    for name in ("verify", "record"):
        run_release(w, "item", name, "staging", clone=w.b, session=FX_OTHER)
    w.check("the new holder ends its own pass", read_outcome(w, third) == "verified" and read_lease_state(w)[0] == "released",
            read_lease_state(w))


def write_takeover(w, *items):
    """The clone `a` runs `items` of a pass of `staging`, over one landing. Then the clone `b` sees its lease, takes it over once that is
    aged, and promotes the same commit -> `(the commit, what b's environment runs)`."""
    set_policy(w)
    sha = write_landing(w)
    for name in items:
        run_release(w, "item", name, "staging")
    run_release(w, "item", "pick", "staging", clone=w.b, session=FX_OTHER)
    write_lease_age(w.b)
    for name in ("pick", "approve-auto", "promote"):
        run_release(w, "item", name, "staging", clone=w.b, session=FX_OTHER)
    w.check("another session holds the lease now, and its pass is of the same commit", read_state(w)[1] == sha and read_lease_state(w) ==
            ("live", "2") and rel.read_pass("staging", w.b).get("epoch") == "2", (read_state(w), read_lease_state(w)))
    return sha, read_state(w)


def check_taken(w, sha, theirs):
    """What a holder that was taken over leaves: its own pass gone, no record of the commit, and the new holder's lease and deployment as
    they were."""
    w.check("its pass is gone, nothing is recorded, and the lease and the deployment are the new holder's", rel.read_pass(
        "staging", w.a) == {} and read_outcome(w, sha) is None and not w.read_ref("refs/gov/release-exit/%s" % sha) and
        read_lease_state(w) == ("live", "2") and read_state(w) == theirs, (read_outcome(w, sha), read_lease_state(w), read_state(w)))


def check_taken_record(w):
    """A holder taken over after its verify was green records nothing: a record it wrote would end the release of a commit whose pass
    another session holds."""
    sha, theirs = write_takeover(w, "pick", "approve-auto", "promote", "verify")
    w.check("the first holder's verify is green and its record owed", rel.read_pass("staging", w.a).get("verdict") == "green", sha[:8])
    rc, said = run_release(w, "item", "record", "staging")
    w.check("its record is dropped by the lease's epoch", (rc, said) == (
        0, "release — staging · dropped · the lease moved past epoch 1, and nothing is recorded\n"), said.strip())
    check_taken(w, sha, theirs)


def check_taken_promote(w):
    """A holder taken over before its promotion, over an environment where the next holder promoted the same commit: it finds the commit
    there and does not take it for its own work."""
    sha, theirs = write_takeover(w, "pick", "approve-auto")
    rc, said = run_release(w, "item", "promote", "staging")
    w.check("its promotion is refused by the engine and is not done by another's", (rc, said) == (
        0, "release — staging · stale · compare-and-swap refused\n"), said.strip())
    check_taken(w, sha, theirs)


def check_taken_retry(w):
    """The same of a holder whose first try failed and whose next one waits for its draw: that try finds the commit there too."""
    w.write_lease(di.FX_BUILD)   # the build that landed holds its budget's lease, so the draw waits and the try stays owed
    write_mode(w, promote=[4])
    sha, theirs = write_takeover(w, "pick", "approve-auto", "promote")
    w.check("the first holder's retry is owed and not drawn", rel.read_pass("staging", w.a).get("retry") == rel.RETRY_OWED,
            rel.read_pass("staging", w.a).get("retry"))
    w.write_lease(di.FX_BUILD, "landed")
    rc, said = run_release(w, "item", "promote", "staging")
    w.check("its retry is refused by the engine and is not done by another's", rc == 0 and said.splitlines()[-1:] == [
        "release — staging · stale · compare-and-swap refused"] and "promoted" not in said, said.strip())
    check_taken(w, sha, theirs)


def check_probe_secret(w):
    """A probe that fails and prints the credential it sent is dead by its exit, and its credential is in no line of the tick, for a verify
    and for an engine alike."""
    set_policy(w)
    write_landing(w)
    token, held = "ghp_" + "x7" * 18, (w.top / "points.toml").read_text(encoding="utf-8")   # joined here, so no file holds one
    says = "import sys\nprint('sent Authorization: Bearer %s', 'and token %s', file=sys.stderr)\nsys.exit(1)" % (token[4:], token)
    for name, kind, script, more in (("stub", "deploy-engine", "engine.py", {"cas": "native"}), ("stub-verify", "verify", "verify.py", {})):
        row = render_row(name, kind, w.top / script, **more)
        w.check("the registry holds the row of %s" % name, row in held, name)
        write_fixture_files(w.top, {"points.toml": held.replace(row, render_row(name, kind, w.top / script, **{
            **more, "probe": [sys.executable, "-c", says]}))})
        rc, said = run_release(w, "tick")
        w.check("a dead %s refuses the pick, and what it printed is redacted" % kind, rc == 2 and token[4:] not in said and
                "the %s adapter %s cannot answer: its probe is dead, exit 1 · sent Authorization: Bearer <redacted:" % (kind, name) in said and
                read_lease_state(w) == (None, None), said.replace(token[4:], "THE TOKEN").strip())


#: One tick of the cadence program over a registry of the one row, on the host its second word names and on no other.
FX_CADENCE = """import sys
sys.path.insert(0, sys.argv[1])
import cadence
cadence.hosts.check_host_ready = lambda name, path=None: int(name != sys.argv[2])
sys.exit(cadence.main(["tick", "--now", sys.argv[3]]))
"""


def run_cadence_tick(w, host, now, session):
    """What `cadence.py tick` prints in the clone `a` over the shipped row `release` alone, on `host`, with the id `session` or none."""
    row = next(row for row in points.read_points(adapters.RUNTIME / "points.toml")[1] if (
        row["point"], row["name"]) == ("point.cadence-items", "release"))
    write_fixture_files(w.top, {"cadence.toml": "[[adapter]]\n" + "".join("%s = %s\n" % (
        k, adapters.render_toml_value(v)) for k, v in row.items())})
    env = {**{k: v for k, v in os.environ.items() if k != "CLAUDE_CODE_SESSION_ID"}, "GOV_CADENCE_POINTS": str(w.top / "cadence.toml"),
           **({"CLAUDE_CODE_SESSION_ID": session} if session else {})}
    status, said, _err = adapters.run_bounded([sys.executable, "-c", FX_CADENCE, str(adapters.RUNTIME), host, now], str(w.a), 600, env=env,
                                              merge=True)
    print(said, end="", flush=True)
    return status, said


def check_cadence_row(w):
    """The daily tick of the shipped cadence row: it runs on the host a session's start is, the default of `kits.host`, and under
    `os-scheduler`, whose tick holds no session, it takes no lease and runs nothing."""
    _rc, said = run_cadence_tick(w, "session-start", "2026-10-27T12:00:00Z", di.FX_SID)
    w.check("a session's start runs it, and its day is witnessed", "release — no environments\n" in said and
            "cadence — release 2026-10-27 · ran · exit 0 · landed\n" in said and read_lease_state(w, "2026-10-27")[0] == "landed",
            said.strip())
    set_policy_text(w, '[kits]\nhost = "os-scheduler"\n')
    _rc, said = run_cadence_tick(w, "os-scheduler", "2026-10-28T12:00:00Z", None)
    w.check("the scheduled task's tick, with no session, takes no lease and runs nothing", "cadence — release 2026-10-28 · not taken · " in
            said and "release — no environments" not in said and read_lease_state(w, "2026-10-28") == (None, None), said.strip())


def check_out_of_band(w):
    """DEPL-dShippedRelease-78 AC49 and AC60: an operator moves the environment between a pick and its promotion, then between a promotion
    and its rollback, with no pass of anybody's. Each time the pass ends in the one line, the lease is handed back, and the next
    tick, another session's too, goes on over what the operator put there. An engine that ends in no exit of its table is unreachable."""
    set_policy(w, 'deploy.on-verify-fail = "rollback-and-ask"')
    first = write_landing(w)
    w.check("the first commit is verified", run_release(w, "tick")[0] == 0 and read_outcome(w, first) == "verified", read_state(w))
    second, said_so = write_landing(w), ["release — staging · stale · compare-and-swap refused",
                                         "release — staging · lease handed back · staging was moved with no pass of ours, and the next tick picks anew"]

    def run_operator(sha):
        """The engine's own promotion, by a person."""
        return adapters.run_adapter_argv(rel.resolve_engine("staging", w.a), "run", (
            "promote", "staging", sha, "--expect", read_state(w)[0]), w.a)[0]
    for name in ("pick", "approve-auto"):
        run_release(w, "item", name, "staging")
    moved = run_operator(first)
    rc, said = run_release(w, "item", "promote", "staging")
    w.check("a promotion over the operator's move is stale, and its lease is handed back", (moved, rc) == (0, 0) and said.splitlines()[-2:] == said_so and
            read_lease_state(w)[0] == "released" and rel.read_pass("staging", w.a) == {}, (moved, rc, said, read_lease_state(w)))
    rc, said = run_release(w, "item", "pick", "staging", clone=w.b, session=FX_OTHER)
    w.check("and another session picks at once, over what stands there", rc == 0 and "held elsewhere" not in said and "picked · %s · over %s" % (
        second[:8], read_state(w)[0]) in said, said)
    write_verify_exit(w, second, 1)
    for name in ("approve-auto", "promote", "verify"):
        run_release(w, "item", name, "staging", clone=w.b, session=FX_OTHER)
    moved = run_operator("f" * 40)   # no commit of ours, since a rollback finds its own there already
    rc, said = run_release(w, "item", "route", "staging", clone=w.b, session=FX_OTHER)
    w.check("a rollback over one prints the same and hands it back too", (moved, rc) == (0, 0) and said.splitlines()[-2:] == said_so and
            read_lease_state(w)[0] == "released" and read_outcome(w, second) is None, (moved, rc, said))
    write_mode(w, promote=[255, 255])
    for name in ("pick", "approve-auto", "promote"):
        rc, said = run_release(w, "item", name, "staging")
    w.check("an exit of no row reads unreachable, and an owner is asked", "engine stub · promote · unreachable" in said and rc == 3, (rc, said))


def check_pick(w):
    """AC6: the newest green commit an environment lacks, the second environment behind the first, and a lease held
    elsewhere."""
    set_policy(w, environments=("staging", "production"))
    write_landing(w)
    middle, newest = write_landing(w), write_landing(w, None)
    run_release(w, "item", "pick", "staging")
    got = rel.read_pass("staging", w.a)
    w.check("the newest with no verdict is passed over for the one below it", (
        got.get("sha"), got.get("id"), got.get("epoch")) == (middle, "none", "1"), got)
    rc, said = run_release(w, "item", "pick", "production")
    w.check("the second environment has nothing while the first has not verified it, and no release of its own to name",
            (rc, said) == (0, "release — production · nothing\n") and read_lease_state(w, "production")[0] == "released",
            said.strip())
    rc, said = run_release(w, "tick")
    w.check("a tick goes on with the pass under way, then promotes the same commit in the second", rc == 0 and
            "staging · resumed" in said and [read_outcome(w, middle, name) for name in ("staging", "production")] ==
            ["verified"] * 2, rc)
    rc, said = run_release(w, "tick")
    w.check("then there is nothing, and no older commit is gone back to", rc == 0 and
            said.splitlines() == [render_stop(middle, "verified", name) for name in ("staging", "production")],
            said.splitlines())
    df.write_core_plant(w, newest, "RED")
    rc, said = run_release(w, "item", "pick", "staging")
    w.check("a red commit is never picked", rc == 0 and "staging · nothing" in said, said.strip())
    df.write_core_plant(w, newest, "GREEN")
    run_release(w, "item", "pick", "staging", clone=w.b, session=FX_OTHER)
    rc, said = run_release(w, "tick")
    w.check("a lease held live elsewhere is a skip", rc == 0 and "staging · skip · held elsewhere" in said and
            rel.read_pass("staging", w.a) == {}, said.splitlines()[:1])
    run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, (w.top / "gone.git").as_posix())
    rc, said = run_release(w, "item", "pick", "staging")
    w.check("a remote that does not answer is refused, never nothing", rc == 2 and "nothing" not in said.replace(
        "nothing was", ""), said.strip()[-160:])


def check_pick_floor(w):
    """DEPL-dShippedRelease-55 AC1 to AC3: a pick never goes back, in a new environment, after a verified release and after one
    that ended any other way; and a record that does not read is never read as none."""
    line = [write_landing(w) for _n in range(3)]
    set_policy(w)
    rc, said = run_release(w, "tick")
    w.check("an environment listed over three green landings takes the newest", rc == 0 and read_state(w)[1] == line[2] and
            read_outcome(w, line[2]) == "verified", read_state(w))
    rc, said = run_release(w, "tick")
    w.check("and the next tick promotes no older one", (rc, said) == (0, render_stop(line[2], "verified") + "\n") and
            len(read_calls(w, "promote")) == 1, (said.strip(), read_calls(w, "promote")))
    line.append(write_landing(w))
    write_release_plant(w, line[3], "staging", "rolled-back")
    rc, said = run_release(w, "tick")
    w.check("a commit rolled back is not picked again, nor any under it", rc == 0 and said.endswith(
        render_stop(line[3], "rolled-back") + "\n") and len(read_calls(w, "promote")) == 1, said.strip())
    line.append(write_landing(w))
    rc, said = run_release(w, "tick")
    w.check("and holds back no later landing", rc == 0 and "staging · picked · %s" % line[4][:8] in said and
            read_outcome(w, line[4]) == "verified", said.strip().splitlines()[0])
    for outcome in rel.RELEASE_OUTCOMES:   # two green landings with no record lie between the verified one and this end
        name = "ended-" + outcome
        write_release_plant(w, line[1], name)
        write_release_plant(w, line[4], name, outcome)
        landing, newest = rel.read_pick_candidate(name, None, w.a)
        floor = rel.derive_pick_floor(name, w.a)
        w.check("%s ends the walk, and only verified moves the floor" % outcome, (landing, newest[0], floor) == (
            None, line[4], line[4 if outcome == "verified" else 1]), (landing, newest[0][:8], floor[:8]))
    landing, newest = rel.read_pick_candidate("unlisted", None, w.a)
    w.check("with no record there is no floor, and the newest is what it lacks", landing["sha"] == line[4] and newest is None and
            rel.derive_pick_floor("unlisted", w.a) is None, landing["sha"][:8])
    ref, calls = rel.derive_release_ref(line[4], "staging"), read_calls(w, "promote")
    for text, why in (("gov-release forged\n\noutcome: verified\n", "refused"), (di.render_record_body(
            rel.RELEASE_HEAD, rel.RELEASE_FIELDS, {**dict.fromkeys(rel.RELEASE_FIELDS, "-"), "sha": line[4],
                                                   "environment": "elsewhere", "outcome": "verified"}), "in elsewhere")):
        w.write_hub_commit(ref, text)
        rc, said = run_release(w, "tick")
        w.check("a record that is %s stops the pick with its reason" % why, rc == 2 and why in said and
                read_calls(w, "promote") == calls and read_lease_state(w)[0] == "released", said.strip()[-160:])
    run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, (w.top / "gone.git").as_posix())
    for read in (functools.partial(rel.read_pick_candidate, "staging", None), functools.partial(
            rel.derive_pick_floor, "staging")):
        try:
            got = read(w.a)
        except ValueError as e:
            got = str(e)
        w.check("nor is a remote that does not answer an environment with none", "did not answer" in str(got), got)


def check_pick_stop(w):
    """DEPL-dShippedRelease-86 AC1 and AC2: a record of any outcome on the newest of four green landings stops the tick, with a
    verified release under it and with none; and an outcome nobody knows and a cut history are refused, never a stop of none."""
    set_policy(w)
    line = [write_landing(w) for _n in range(4)]

    def check_ends(floor, outcomes):
        """Each of `outcomes` on the newest commit in turn, one tick over each: a halt is a skip, and any other is `nothing`
        with that commit and its outcome."""
        for outcome in outcomes:
            write_release_plant(w, line[3], "staging", outcome)
            rc, said = run_release(w, "tick")
            want = "release — staging · skip · halted at %s, and no owner answered resume" % line[3][:8] if (
                outcome == "halted") else render_stop(line[3], outcome)
            w.check("%s over %s stops the tick, by name" % (outcome, floor), rc == 0 and not read_calls(w, "promote") and
                    said.splitlines()[-1] == want, said.strip())
    check_ends("no verified release", [word for word in rel.RELEASE_OUTCOMES if word != "verified"])
    write_release_plant(w, line[0], "staging")
    check_ends("a verified one", rel.RELEASE_OUTCOMES)
    w.check("and the two landings between them are green and unrecorded, so a walk that went on would pick one",
            check_pickable(w, line[1:3]), [sha[:8] for sha in line[1:3]])
    write_release_plant(w, line[3], "staging", "halted")
    held = {"sha": line[3], "build": di.FX_BUILD}
    rel.read_owner_answer("release-halted", rel.OPTIONS["release-halted"], rel.derive_item_key(held, "staging"), held, w.a)
    write_answer(w, "release-halted", "resume")
    rc, said = run_release(w, "tick")
    w.check("a halt the owner resumed goes on to a later landing alone", (rc, said) == (
        0, render_stop(line[3], "halted") + "\n") and not read_calls(w, "promote"), said.strip())
    write_release_plant(w, line[3], "staging", "paused")
    rc, said = run_release(w, "tick")
    w.check("an outcome nobody knows is refused by its name, and nothing under it is picked", rc == 2 and
            "its outcome paused is none of" in said and not read_calls(w, "promote") and
            read_lease_state(w)[0] == "released", said.strip())
    write_release_plant(w, line[3], "staging", "rolled-forward")
    w.check("before the history is cut the floor is the first landing", rel.derive_pick_floor("staging", w.a) == line[0],
            line[0][:8])
    check_other_branch(w, line)
    run_fixture_git(w.a, "fetch", "-q", "--depth", "1", FIXTURE_REMOTE, "trunk")
    dead = "shallow clone · the default branch's line is cut short here: run git fetch --unshallow"
    rc, said = run_release(w, "tick")
    try:
        got = rel.derive_pick_floor("staging", w.a)
    except rel.ReleaseReadDead as e:
        got = str(e)
    w.check("DEPL-dShippedRelease-144 AC21: a shallow clone is a dead probe with its remedy, for the pick and for the floor, and the lease is "
            "handed over", (rc, got) == (2, dead) and said.splitlines()[-1] == "release — staging · nothing · dead probe · " + dead and
            not read_calls(w, "promote") and read_lease_state(w)[0] == "released", (rc, said.strip(), got))


def check_other_branch(w, line):
    """DEPL-dShippedRelease-144 AC16 over the landings `line`, the last rolled forward and the first verified: the default branch renamed to
    `trunk` on the remote, a `main` left there at the first landing, so a read that names `main` would find the last release off its line.
    The tick and the floor answer from the default branch, whatever its name. Where the ladder that names it refuses, or git does not
    list the line, by an exit, past its bound or with no commit on it, the tick is a dead probe that promotes nothing and hands the lease
    over (AC21, S29)."""
    for argv in (("branch", "trunk", line[-1]), ("symbolic-ref", "HEAD", "refs/heads/trunk"), ("branch", "-f", "main", line[0])):
        run_fixture_git(w.hub, *argv)
    run_fixture_git(w.a, "fetch", "-q", FIXTURE_REMOTE)
    run_fixture_git(w.a, "remote", "set-head", FIXTURE_REMOTE, "trunk")
    rc, said = run_release(w, "tick")
    w.check("AC16: with a default branch of another name the tick stops at the newest release on it, and the floor is the verified one", (
        rc, said.splitlines()[-1]) == (0, render_stop(line[-1], "rolled-forward")) and rel.derive_pick_floor("staging", w.a) == line[0] and
        not read_calls(w, "promote"), (rc, said.strip()))
    real, unread = di.run_remote_git, "the line of %s does not read: git rev-list " % line[-1][:8]

    def set_line_read(answer):
        """The bounded git, but for the walk of the line, which is `answer(root, bound, *args)`."""
        return mock.patch.object(di, "run_remote_git", lambda root, bound, *args: (answer if args[0] == "rev-list" else real)(root, bound, *args))
    for what, patch, want in (
            ("the ladder refuses", mock.patch.object(di, "resolve_remote", lambda _root: (None, None, None, "planted: two remotes")),
             "the default branch does not read: planted: two remotes"),
            ("git does not list the line", set_line_read(lambda *_args: (1, "")), unread + "exited 1"),
            ("git lists the line for longer than its bound", set_line_read(lambda root, _bound, *args: real(root, 1e-6, *args)), unread + "exited 124"),
            ("git lists no commit on the line", set_line_read(lambda *_args: (0, "\n")), unread + "named no commit")):
        with patch:
            rc, said = run_release(w, "tick")
        w.check("AC16 and AC21: where %s the tick is a dead probe that promotes nothing" % what, rc == 2 and said.splitlines()[-1] ==
                "release — staging · nothing · dead probe · " + want and not read_calls(w, "promote") and
                read_lease_state(w)[0] == "released", (rc, said.strip()))


def check_stopped(w, sha, outcome, under):
    """The two ticks after a release of `sha` ended `outcome`: the first names it, promotes nothing and leaves the landings
    `under` it, and the second picks the one later landing."""
    before = read_calls(w, "promote")
    w.check("the landings under it are green and unrecorded", check_pickable(w, under), [name[:8] for name in under])
    rc, said = run_release(w, "tick")
    w.check("the next tick names the commit and its outcome, and promotes nothing", rc == 0 and said.splitlines()[-1] ==
            render_stop(sha, outcome) and read_calls(w, "promote") == before and read_lease_state(w)[0] == "released",
            said.strip())
    later = write_landing(w)
    _rc, said = run_release(w, "tick")
    w.check("and one later green landing is picked", "staging · picked · %s · over " % later[:8] in said,
            said.strip().splitlines()[0])


def check_new_environment_held(w):
    """DEPL-dShippedRelease-91 AC1: a new environment is offered the newest of three green landings, and a refused approval
    holds it there until a later one."""
    line = [write_landing(w) for _n in range(3)]
    set_policy(w, 'deploy.promotion = "owner-approves-each"')
    rc, said = run_release(w, "tick")
    w.check("the new environment asks for the newest", rc == 3 and "staging · picked · %s · over none" % line[2][:8] in said,
            said.strip())
    write_answer(w, "release-approval", "refuse")
    rc, _said = run_release(w, "tick")
    w.check("the refusal is recorded held", rc == 0 and read_outcome(w, line[2]) == "held", read_outcome(w, line[2]))
    check_stopped(w, line[2], "held", line[:2])
    w.check("which asks the owner anew, and the engine was never asked to promote", len(read_items(
        w, "release-approval")) == 2 and not read_calls(w, "promote"), read_items(w, "release-approval"))


def check_unverified_floor(w):
    """DEPL-dShippedRelease-91 AC2: `unverified` on the newest of three green landings, over a verified one, holds the
    environment, since the commit may be what it runs."""
    set_policy(w)
    line = [write_landing(w) for _n in range(3)]
    write_release_plant(w, line[0], "staging")
    write_release_plant(w, line[2], "staging", "unverified")
    w.check("the verified release is the floor", rel.derive_pick_floor("staging", w.a) == line[0], line[0][:8])
    check_stopped(w, line[2], "unverified", line[1:2])


def check_pick_dead_read(w):
    """DEPL-dShippedRelease-124 AC1 to AC3: over four green landings, the first verified and the last rolled forward, a clone that
    never fetched a release stops where every other does; a remote that goes away before the tick, at the read of the records or
    after it promotes nothing; and `read` tells a record that is not there from one nobody could read."""
    set_policy(w)
    line = [write_landing(w) for _n in range(4)]
    write_release_plant(w, line[0], "staging")
    write_release_plant(w, line[3], "staging", "rolled-forward")
    here = read_git(w.b, "for-each-ref", "refs/gov/remote/release/", "refs/gov/release/")
    rc, said = run_release(w, "tick", clone=w.b)
    w.check("AC2: a clone that holds no release of its own stops at the remote's", here == (0, "") and (
        rc, said.splitlines()[-1]) == (0, render_stop(line[3], "rolled-forward")) and not read_calls(w, "promote"), said.strip())
    w.check("the two landings under it are green and unrecorded, so a read of none would pick one", check_pickable(
        w, line[1:3]), [sha[:8] for sha in line[1:3]])

    def check_dead(what, call, back, want, lease):
        """One tick with the remote gone at `call`: `want` in its last line, nothing promoted, no pass kept, and the hub's lease
        `lease`."""
        with remove_remote(w, call, back) as met:
            rc, said = run_release(w, "tick")
        w.check("AC1: %s promotes nothing, by name" % what, rc == 2 and len(met) == bool(call) and
                want in said.splitlines()[-1] and not read_calls(w, "promote") and rel.read_pass("staging", w.a) == {} and
                read_lease_state(w)[0] == lease, (rc, read_lease_state(w), said.strip()))
        return said
    dead = "release — staging · nothing · dead probe · the "
    check_dead("a remote gone before the tick", "", False, "staging · refused · the lease of staging is not taken", "released")
    unread = dead + "landings and the releases"
    check_dead("a remote gone for the read of the records", rel.READ_REFS_SH, True, unread, "released")
    said = check_dead("a remote gone from that read on", rel.READ_REFS_SH, False, unread, "live")
    w.check("AC1: and says that the lease is not handed over yet", " · queued · " in said.splitlines()[-2],
            said.splitlines()[-2:])
    later = write_landing(w)
    check_dead("a remote gone between the records and the verdict of the commit to pick", di.READ_LANDING_SH, True,
               dead + "core verdict of %s" % later[:8], "released")
    with mock.patch.object(di, "run_queue_driver", side_effect=ValueError("the driver did not answer in time")):
        for read in (lambda: rel.read_release_line("staging", w.a), lambda: rel.read_release(line[0], "staging", w.a)):
            try:
                got = read()
            except rel.ReleaseReadDead as e:
                got = di.DEAD, str(e)
            w.check("AC3: a read past its bound is dead, and no refusal", got[0] == di.DEAD and "in time" in got[1], got)
    ends = [run_release(w, "read", sha, "staging") for sha in (line[0], line[1])]
    with remove_remote(w):
        ends += [run_release(w, "read", sha, "staging") for sha in (line[0], line[1])]
    w.check("AC3: read exits 0 with the record, 1 with absent, and 2 with dead probe whatever was fetched before", [
        rc for rc, _said in ends] == [0, 1, 2, 2] and "outcome\tverified" in ends[0][1] and ends[1][1].endswith(
        " · absent\n") and all(" · dead probe · " in said and "absent" not in said for _rc, said in ends[2:]), ends[1:])
    rc, _said = run_release(w, "tick")
    w.check("with the remote back the next tick picks the later landing", rc == 0 and read_outcome(w, later) == "verified" and
            [ln.split()[2] for ln in read_calls(w, "promote")] == [later], read_calls(w, "promote"))
    write_landing(w)
    calls = read_calls(w, "promote")
    run_fixture_git(w.a, "remote", "remove", FIXTURE_REMOTE)
    rc, said = run_release(w, "tick")
    w.check("DEPL-dShippedRelease-138 AC13: a clone that has no remote says so and promotes nothing", rc == 2 and
            "the clone does not declare exactly one remote" in said and read_calls(w, "promote") == calls, (rc, said.strip()))


def check_route_dead_read(w):
    """DEPL-dShippedRelease-124 AC4: a rollback that cannot read the verified commit halts, once, with one owner item, whether
    the remote is back for that item or at a later tick; and an answer to it that does not read moves nothing."""
    set_policy(w, 'deploy.on-verify-fail = "rollback-and-ask"')
    write_release_plant(w, write_landing(w), "staging")

    def check_halted(what, sha, said, items):
        """The release of `sha` halted with `items` owner items in all, and the engine never asked to roll back."""
        w.check("AC4: %s ends halted with one owner item, and rolls nothing back" % what,
                "staging · route · rollback-and-ask · halted" in said and len(read_items(w, "release-halted")) == items and
                not read_calls(w, "rollback") and read_state(w)[1] == sha, said.strip())
    dead = "staging · rollback · dead probe · the landings and the releases"
    first = write_red_promotion(w)
    with remove_remote(w, rel.READ_REFS_SH, back=True) as met:
        rc, said = run_release(w, "item", "route", "staging")
    w.check("AC4: the read that did not answer is named", rc == 0 and met and dead in said, said.strip())
    check_halted("a remote gone for the one read", first, said, 1)
    run_release(w, "item", "record", "staging")
    w.check("AC4: and is recorded so", read_outcome(w, first) == "halted", read_outcome(w, first))
    write_answer(w, "release-halted", "resume")
    for unread, what in ((remove_remote(w, di.READ_LANDING_SH, back=True), "the landing of %s, where" % first[:8]), (
            mock.patch.object(di, "read_build_items", side_effect=ValueError("cut off")), "whether an owner resumed staging")):
        with unread:
            rc, said = run_release(w, "tick")
        w.check("a resume that cannot be read is no halt and no way on: %s" % what, rc == 2 and "skip" not in said and
                "staging · nothing · dead probe · " + what in said and read_lease_state(w)[0] == "released", said.strip())
    second = write_red_promotion(w)
    with remove_remote(w):
        rc, said = run_release(w, "tick")
        w.check("with the remote gone a tick does not get as far", rc == 2 and "the lease of staging is not taken" in said,
                said.strip())
        rc, said = run_release(w, "item", "route", "staging")
    w.check("and the route alone cannot raise its item, so nothing is recorded", rc == 2 and dead in said and
            read_outcome(w, second) is None and not read_calls(w, "rollback"), said.strip())
    rc, said = run_release(w, "tick")
    check_halted("a remote back at the next tick", second, said, 2)
    w.check("AC4: which records it, and hands the lease over", rc == 0 and read_outcome(w, second) == "halted" and
            read_lease_state(w)[0] == "released", (rc, read_lease_state(w)))
    write_answer(w, "release-halted", "resume")
    set_policy(w)
    down = write_landing(w)
    write_mode(w, promote=[5])
    for name in ("pick", "approve-auto", "promote"):
        run_release(w, "item", name, "staging")
    items = len(read_items(w, "release-halted"))
    with remove_remote(w):
        rc, said = run_release(w, "item", "route", "staging")
    w.check("DEPL-dShippedRelease-138 AC8: under roll-forward a promotion that is down with the remote gone ends rolled-forward, since no "
            "verified commit is read for it, and asks no owner", rc == 0 and "staging · route · roll-forward · rolled-forward" in said and
            "dead probe" not in said and len(read_items(w, "release-halted")) == items, (rc, said.strip()))
    rc, _said = run_release(w, "tick")
    w.check("DEPL-dShippedRelease-138 AC8: which the next tick records", rc == 0 and read_outcome(w, down) == "rolled-forward", (
        rc, read_outcome(w, down)))


#: What the line of a release off the default branch's line says, `(why, its ref)`.
OFF_LINE = re.compile(r"dead probe · ([0-9a-f]{8}) off this clone's line, .*: put the commit back on that branch, or delete "
                      r"(refs/gov/release/\1[0-9a-f]{32}/\S+) from the remote$", re.M)


def check_pick_stale_clone(w):
    """DEPL-dShippedRelease-134 AC1 and AC2. A clone that is only behind reads the line of the remote and stops where every other
    does. Then the default branch is rewritten under three environments: `edge`, whose releases are all on it, goes on;
    `staging`, with an older release on it and two that are not, and `production`, whose only release is not, promote nothing and
    name the commit. Each act the line names moves the environment on."""
    names = ("edge", "staging", "production")
    set_policy(w, environments=names)
    line = [write_landing(w), write_landing(w), write_landing(w, seen=False)]
    for sha, name, outcome in ((line[1], "edge", "verified"), (line[0], "staging", "verified"),
                               (line[2], "staging", "rolled-forward")):
        write_release_plant(w, sha, name, outcome)
    unseen = read_git(w.b, "cat-file", "-e", line[2])[0]
    rc, said = run_release(w, "item", "pick", "staging", clone=w.b)
    w.check("AC1: a clone that lacks the newest released commit reads the remote's line and stops there", unseen != 0 and (
        rc, said.splitlines()[-1]) == (0, render_stop(line[2], "rolled-forward")), (unseen, said.strip()))
    line.append(write_landing(w, seen=False))
    write_release_plant(w, line[3], "staging")
    write_release_plant(w, line[3], "production")
    set_main(w, line[1])
    line.append(write_landing(w))
    unseen = read_git(w.b, "cat-file", "-e", line[3])[0]
    rc, said = run_release(w, "tick", clone=w.b)
    last = {name: [ln for ln in said.splitlines() if ln.startswith("release — %s · " % name)][-1] for name in names}
    w.check("the environment with no release off the line is released into as before", read_outcome(w, line[4], "edge") ==
            "verified" and "edge · recorded" in said, last["edge"])
    off = {name: OFF_LINE.search(last[name]) for name in names[1:]}
    w.check("AC1: with an older release on the line the tick names one that is not and says how many more, and promotes nothing",
            rc == 2 and unseen != 0 and off["staging"] and last["staging"].startswith("release — staging · nothing · dead probe · ")
            and off["staging"][1] == min(line[2:4])[:8] and ", and 1 more like it: " in last["staging"], (rc, last["staging"]))
    w.check("AC2: an environment whose only release is off the line is no new one", off["production"] and last[
        "production"].startswith("release — production · nothing · dead probe · ") and off["production"][1] == line[3][:8] and
        " more like it" not in last["production"], last["production"])
    w.check("AC1 AC2: neither is promoted into, no pass is kept, and each lease is handed over", [
        ln.split()[1] for ln in read_calls(w, "promote")] == ["edge"] and all(rel.read_pass(name, w.b) == {} and read_lease_state(
            w, name)[0] == "released" for name in names[1:]), (read_calls(w, "promote"), read_lease_state(w)))
    kept = read_git(w.a, "rev-parse", "HEAD")[1].strip()
    set_main(w, line[3])
    ends = [run_release(w, "item", "pick", name, clone=w.b) for name in names[1:]]
    w.check("the commit put back on the branch is the stop again", [(rc, said.splitlines()[-1]) for rc, said in ends] == [
        (0, render_stop(line[3], "verified", name)) for name in names[1:]], ends)
    set_main(w, kept)
    for name, left in (("production", 2), ("staging", 1), ("staging", 0)):   # each ref as the line names it, one at a time
        found = OFF_LINE.search(run_release(w, "item", "pick", name, clone=w.b)[1])
        run_fixture_git(w.b, "push", "-q", FIXTURE_REMOTE, "--delete", found[2])
        held = read_git(w.hub, "for-each-ref", "--format=%(refname)", *("refs/gov/release/%s/" % sha for sha in line[2:4]))
        w.check("the ref the line of %s names is a record of its own, and git deletes it" % name, found[2].endswith("/" + name) and
                held[0] == 0 and len(held[1].splitlines()) == left, found[2])
    rc, said = run_release(w, "tick", clone=w.b)
    w.check("with the records deleted the next tick releases the newest landing into both", rc == 0 and [read_outcome(
        w, line[4], name) for name in names] == ["verified"] * 3, (rc, said.splitlines()[-1]))


def check_route_stale_clone(w):
    """DEPL-dShippedRelease-134 AC3: the default branch is rewritten between a promotion and its rollback, so that the newest
    verified commit is off the line and an older one is on it: the release halts, once, and rolls nothing back."""
    set_policy(w, 'deploy.on-verify-fail = "rollback-and-ask"')
    older, newer = write_landing(w), write_landing(w)
    write_release_plant(w, older, "staging")
    write_release_plant(w, newer, "staging")
    red = write_red_promotion(w)
    w.check("before the branch is rewritten the floor is the newer one", rel.derive_pick_floor("staging", w.a) == newer, newer[:8])
    set_main(w, older)
    rc, said = run_release(w, "item", "route", "staging")
    found = OFF_LINE.search(said)
    w.check("AC3: the verified commit off the line is named, and the release ends halted with one owner item", rc == 0 and found and
            found[1] == newer[:8] and "staging · rollback · dead probe · " in said and
            "staging · route · rollback-and-ask · halted" in said and len(read_items(w, "release-halted")) == 1, said.strip())
    w.check("AC3: and nothing is rolled back", not read_calls(w, "rollback") and read_state(w)[1] == red, read_calls(w, "rollback"))
    rc, said = run_release(w, "tick")
    w.check("which is recorded, and raises no second item", rc == 0 and read_outcome(w, red) == "halted" and
            len(read_items(w, "release-halted")) == 1 and read_lease_state(w)[0] == "released", (rc, said.strip()))


def check_approvals(w):
    """AC7: the three values of `deploy.promotion` over one environment marked production and one not."""
    names, prod = ("staging", "production"), 'release.env.production.production = "true"'
    set_policy(w, prod, environments=names)
    first = write_landing(w)
    write_release_plant(w, first, "staging")
    ends = [run_pass(w, name)[0] for name in names]
    w.check("auto-on-green asks nobody, for production either", ends == [0, 0] and not read_items(w, "release-approval") and
            read_outcome(w, first, "production") == "verified", ends)
    set_policy(w, prod, 'deploy.promotion = "owner-approves-prod"', environments=names)
    second = write_landing(w)
    before = read_state(w, "production")
    ends = [run_pass(w, name)[0] for name in names]
    items = read_items(w, "release-approval")
    w.check("owner-approves-prod asks for production alone, which waits untouched", ends == [0, 3] and len(items) == 1 and
            read_outcome(w, second) == "verified" and read_state(w, "production") == before, (ends, items))
    rc, said = run_release(w, "item", "approve-auto", "production")
    w.check("and no hand passes it by the other item", rc == 2 and "leaves production to the owner" in said, said.strip())
    rc, said = run_release(w, "item", "promote", "production")
    w.check("nor promotes it unapproved", rc == 2 and "not approved" in said and read_state(w, "production") == before,
            said.strip())
    write_answer(w, "release-approval", "refuse")
    rc, _said = run_pass(w, "production")
    w.check("a refusal is recorded held and promotes nothing", rc == 0 and read_outcome(w, second, "production") == "held" and
            read_state(w, "production") == before and read_lease_state(w, "production")[0] == "released", rc)
    set_policy(w, prod, 'deploy.promotion = "owner-approves-each"', environments=names)
    third = write_landing(w)
    ends = [run_pass(w, "staging")[0]]
    write_answer(w, "release-approval", "approve")
    ends += [run_pass(w, name)[0] for name in names]
    items = read_items(w, "release-approval")
    got = read_hub_record(w, rel.derive_release_ref(third, "staging"))
    w.check("owner-approves-each asks for each, and an approval promotes, its policy on the record", ends == [3, 0, 3] and
            len(items) == 3 and (got.get("outcome"), got.get("promotion")) == ("verified", "owner-approves-each") and
            read_outcome(w, third, "production") is None, (ends, items, got))


def check_no_cas(w):
    """AC8: an engine that cannot compare and swap, under a node's tick and under the operator; and an engine that refuses."""
    write_registry(w, cas="none")
    set_policy(w)
    sha = write_landing(w)
    rc, said = run_release(w, "tick")
    w.check("a node's tick refuses it by its gap, the engine untouched", rc == 2 and "cas = none" in said and
            not read_calls(w, "read-current", "promote") and read_lease_state(w) == (None, None), said.strip())
    set_policy(w, 'deploy.runs = "operator"')
    rc, said = run_release(w, "tick")
    items = read_items(w, "release-operator")
    w.check("under the operator it asks him and runs no promotion", (rc, len(items)) == (3, 1) and
            not read_calls(w, "promote"), (rc, items))
    now = json.dumps({"staging": {"id": "by-hand", "sha": sha}})
    write_answer(w, "release-operator", "promoted")
    write_mode(w, **{"read-back": [4]})
    rc, said = run_release(w, "tick")
    w.check("an engine that does not answer confirms nothing", rc == 2 and read_outcome(w, sha) is None, said.strip()[-120:])
    write_fixture_files(w.top, {"state.json": now})
    rc, said = run_release(w, "tick")
    got = read_hub_record(w, rel.derive_release_ref(sha, "staging"))
    w.check("his word is read back from the engine, then the pass goes on", rc == 0 and (
        got.get("outcome"), got.get("deployment-id")) == ("verified", "by-hand") and not read_calls(w, "promote"), got)
    later = write_landing(w)
    run_release(w, "tick")
    write_answer(w, "release-operator", "promoted")
    rc, said = run_release(w, "tick")
    w.check("a commit the engine does not run is unverified, whatever he answered", rc == 0 and
            read_outcome(w, later) == "unverified", said.strip()[-160:])
    write_registry(w)
    set_policy(w)
    last = write_landing(w)
    w.write_lease(di.FX_BUILD, "landed")   # a retry draws on the budget of the build that landed, which is over
    write_mode(w, promote=[4, 2])
    rc, _said = run_release(w, "tick")
    w.check("an engine that failed twice raises one item and holds", rc == 3 and len(read_items(w, "release-retry")) == 1 and
            len(read_calls(w, "promote")) == 2 and read_outcome(w, last) is None, read_calls(w, "promote"))
    write_answer(w, "release-retry", "retry")
    rc, _said = run_release(w, "tick")
    w.check("told to retry, it does", rc == 0 and read_outcome(w, last) == "verified", rc)


def check_verify(w):
    """AC9: a verify's four ends, and the judgment of one that needs it."""
    set_policy(w)
    green, red = write_landing(w), None
    w.check("0 is green", run_release(w, "tick")[0] == 0 and read_outcome(w, green) == "verified", "green")
    red = write_landing(w)
    write_verify_exit(w, red, 1)
    w.check("1 is red, and rolls forward by default", run_release(w, "tick")[0] == 0 and
            read_outcome(w, red) == "rolled-forward", read_outcome(w, red))
    held = write_landing(w)
    write_verify_exit(w, held, 3)
    rc, said = run_release(w, "tick")
    kept = rel.resolve_pass_path("staging", w.a, "verify")
    w.check("3 needs judgment, its output kept and nothing recorded", rc == 3 and "needs judgment" in said and
            held in kept.read_text(encoding="utf-8") and read_outcome(w, held) is None, said.strip().splitlines()[-1])
    rc, said = run_release(w, "judge", "staging", red, "real-failure")
    w.check("a judgment of another commit is refused", rc == 2 and "is owed" in said, said.strip())
    rc, said = run_release(w, "judge", "staging", held, "real-failure")
    w.check("judged a real failure it routes as red", rc == 0 and read_outcome(w, held) == "rolled-forward", rc)
    dead = write_landing(w)
    write_verify_exit(w, dead, 127)
    rc, said = run_release(w, "tick")
    w.check("any other exit is a dead probe and never green", rc == 3 and "dead probe, exit 127" in said and
            read_outcome(w, dead) is None and len(read_items(w, "release-retry")) == 1, said.strip().splitlines()[-1])
    write_answer(w, "release-retry", "record-unverified")
    w.check("which the owner may record unverified", run_release(w, "tick")[0] == 0 and
            read_outcome(w, dead) == "unverified", read_outcome(w, dead))
    unsure = write_landing(w)
    write_verify_exit(w, unsure, 3)
    run_release(w, "tick")
    rc, said = run_release(w, "judge", "staging", unsure, "undecided")
    w.check("an undecided judgment asks the owner", rc == 3 and len(read_items(w, "release-retry")) == 2 and
            read_outcome(w, unsure) is None, rc)
    write_answer(w, "release-retry", "verify-again")
    write_verify_exit(w, unsure, 0)
    w.check("who may have it verified again", run_release(w, "tick")[0] == 0 and read_outcome(w, unsure) == "verified",
            read_outcome(w, unsure))
    got = read_hub_record(w, rel.derive_release_ref(green, "staging"))
    w.check("the record keeps the hash of what the verify said, not the text", re.fullmatch(r"[0-9a-f]{64}", got["witness"]),
            got["witness"])


def read_asks(w):
    """The intakes the route filed on this node."""
    return sorted(p.name for p in (w.a / ".git/requests").glob("*.intake")
                  if "filer=item.release.route" in p.read_text(encoding="utf-8"))


def check_on_fail(w):
    """AC10: the three values of `deploy.on-verify-fail`, each on a commit whose verify is red."""
    set_policy(w, 'deploy.on-verify-fail = "rollback-and-ask"')
    never = write_landing(w)
    write_verify_exit(w, never, 1)
    w.check("a rollback with no verified commit under it halts", run_release(w, "tick")[0] == 0 and
            read_outcome(w, never) == "halted" and not read_calls(w, "rollback"), read_outcome(w, never))
    write_answer(w, "release-halted", "resume")
    good = write_landing(w)
    w.check("resumed by the owner, the environment is picked for again", run_release(w, "tick")[0] == 0 and
            read_outcome(w, good) == "verified", read_outcome(w, good))
    set_policy(w)
    onward = write_landing(w)
    write_verify_exit(w, onward, 1)
    run_release(w, "tick")
    w.check("roll-forward leaves the commit there and says so", read_outcome(w, onward) == "rolled-forward" and
            read_state(w)[1] == onward, read_state(w))
    set_policy(w, 'deploy.on-verify-fail = "rollback-and-ask"')
    back = write_landing(w)
    write_verify_exit(w, back, 1)
    _rc, said = run_release(w, "tick")
    got, now = read_hub_record(w, rel.derive_release_ref(back, "staging")), read_state(w)
    w.check("the rollback passes the commit rolled forward and names the last one verified",
            "staging · rollback to %s · " % good[:8] in said, [ln for ln in said.splitlines() if "rollback to" in ln])
    w.check("rollback-and-ask puts back the last commit verified, over its own deployment", (
        got.get("outcome"), got.get("route"), now[1]) == ("rolled-back", "rollback-and-ask", good) and
        read_calls(w, "rollback") == ["rollback staging %s --expect %s = 0" % (good, got["deployment-id"])],
        read_calls(w, "rollback"))
    set_policy(w, 'deploy.on-verify-fail = "halt-and-alert"')
    stop = write_landing(w)
    write_verify_exit(w, stop, 1)
    run_release(w, "tick")
    items = read_items(w, "release-halted")
    w.check("halt-and-alert halts with one item", read_outcome(w, stop) == "halted" and len(items) == 2, items)
    asks = read_asks(w)
    w.check("each filed one ask", len(asks) == 4, asks)
    rel.write_failure_ask("staging", stop, w.a)
    w.check("and filing it again files none", read_asks(w) == asks, len(read_asks(w)))
    after = write_landing(w)
    rc, said = run_release(w, "tick")
    w.check("a halted environment is refused at the next tick", rc == 0 and "skip · halted at %s" % stop[:8] in said and
            read_outcome(w, after) is None and read_lease_state(w)[0] == "released", said.strip())
    write_answer(w, "release-halted", "keep-halted")
    rc, said = run_release(w, "tick")
    w.check("and stays so where the answer, or silence, keeps it", "skip · halted at %s" % stop[:8] in said, said.strip())


def check_restart_fails(w):
    """DEPL-dShippedRelease-105 AC2: a promotion the engine wrote and did not start goes to the route as a red, under each value
    of `deploy.on-verify-fail`, asked once and with no owner asked to retry."""
    set_policy(w, 'deploy.on-verify-fail = "rollback-and-ask"')
    good = write_landing(w)
    w.check("the first commit is verified", run_release(w, "tick")[0] == 0 and read_outcome(w, good) == "verified",
            read_state(w))
    for old_runs, what in ((False, "the new deployment, down"), (True, "the one before it, still running")):
        before = read_state(w)[0]
        back = write_landing(w)
        write_mode(w, promote=[5], **{"old-runs": old_runs})
        rc, said = run_release(w, "tick")
        got = read_hub_record(w, rel.derive_release_ref(back, "staging"))
        asked, over = read_calls(w, "promote")[1:], read_calls(w, "rollback")[-1:]
        w.check("%s · one promote, then the route of the setting, and no verify" % what, rc == 0 and [
            ln for ln in asked if back in ln] == ["promote staging %s --expect %s = 5" % (back, before)] and (
            got.get("outcome"), got.get("route"), got.get("deployment-id"), got.get("witness")) == (
            "rolled-back", "rollback-and-ask", "-", "-") and "red · %s · written and not running" % back[:8] in said, got)
        there = re.search(r"staging · rollback · over (\S+)", said)
        w.check("%s · its id is read again and rolled back over" % what, bool(there) and (there[1] == before) == old_runs and
                over == ["rollback staging %s --expect %s = 0" % (good, there[1])], over)
        w.check("%s · the verified commit runs, and is what is written there" % what, read_state(w)[1] == good and
                read_written(w) == (good, False), (read_state(w), read_written(w)))
    set_policy(w)
    onward = write_landing(w)
    write_mode(w, promote=[5])
    calls, asks = read_calls(w, "rollback"), read_asks(w)
    rc, _said = run_release(w, "tick")
    got = read_hub_record(w, rel.derive_release_ref(onward, "staging"))
    w.check("roll-forward files the ask and leaves it there, down", rc == 0 and (
        got.get("outcome"), got.get("route")) == ("rolled-forward", "roll-forward") and read_written(w) == (onward, True) and
        read_calls(w, "rollback") == calls and len(read_asks(w)) == len(asks) + 1 and not read_items(w, "release-halted"), got)
    fix = write_landing(w)
    w.write_lease(di.FX_BUILD, "landed")   # as in `check_no_cas`
    write_mode(w, promote=[6])
    rc, said = run_release(w, "tick")
    w.check("the next landing goes over it, and an exit of no known meaning is unreachable and tried again", rc == 0 and
            "promote · unreachable · exit 6" in said and read_outcome(w, fix) == "verified" and
            read_written(w) == (fix, False), said.strip().splitlines()[-1:])
    check_answer_lost(w)
    stop = write_landing(w)
    write_mode(w, **{"read-current": [5]})
    rc, said = run_release(w, "tick")
    w.check("a read that exits 5 is no answer and no red", rc == 2 and "read-current · unreachable · exit 5" in said and
            read_outcome(w, stop) is None, said.strip())
    set_policy(w, 'deploy.on-verify-fail = "halt-and-alert"')
    write_mode(w, promote=[5])
    rc, _said = run_release(w, "tick")
    got = read_hub_record(w, rel.derive_release_ref(read_written(w)[0], "staging"))
    w.check("halt-and-alert halts it with one owner item", rc == 0 and (got.get("outcome"), got.get("route")) == (
        "halted", "halt-and-alert") and read_written(w)[1] and len(read_items(w, "release-halted")) == 1, got)
    w.check("and nobody was asked to retry", not read_items(w, "release-retry"), read_items(w, "release-retry"))


def check_answer_lost(w):
    """DEPL-dShippedRelease-125 AC28, with a budget free to draw on: a promotion whose swap was made and whose answer never came back. Where
    it runs, the retry reads it back and it is verified, asked for once. Where it is down, the retry's id is stale, so nothing is
    recorded, and the next pass promotes over what stands there and its red goes to the route."""
    runs = write_landing(w)
    write_mode(w, promote=[40])
    rc, _said = run_release(w, "tick")
    w.check("a swap whose answer was lost and that runs is verified by one promote", rc == 0 and read_outcome(w, runs) == "verified" and
            sum(runs in ln for ln in read_calls(w, "promote")) == 1, read_calls(w, "promote")[-1:])
    down = write_landing(w)
    write_mode(w, promote=[45])
    rc, said = run_release(w, "tick")
    held = read_state(w)[0]
    w.check("one that is down makes the retry stale, which records nothing", rc == 0 and "stale · compare-and-swap refused" in said and
            read_outcome(w, down) is None and read_written(w) == (down, True), said.strip().splitlines()[-1:])
    write_mode(w, promote=[5])
    rc, said = run_release(w, "tick")
    w.check("and the next pass promotes over it, and its red goes to the route", rc == 0 and "promote staging %s --expect %s = 5" % (
        down, held) in read_calls(w, "promote") and "red · %s · written and not running" % down[:8] in said and
            read_outcome(w, down) == "rolled-forward", (read_calls(w, "promote")[-1:], read_outcome(w, down)))


def check_restart_fails_taken(w):
    """DEPL-dShippedRelease-105 AC2: the holder of a promotion that does not run, taken over before its route, whose read answers
    the next holder's deployment."""
    set_policy(w, 'deploy.on-verify-fail = "rollback-and-ask"')
    write_release_plant(w, write_landing(w), "staging")
    taken = write_landing(w)
    write_mode(w, promote=[5])
    for name in ("pick", "approve-auto", "promote", "promote"):
        run_release(w, "item", name, "staging")
    w.check("a pass that is red stays so, and is not promoted again", rel.read_pass("staging", w.a).get("verdict") == "red" and
            len(read_calls(w, "promote")) == 1, read_calls(w, "promote"))
    run_release(w, "item", "pick", "staging", clone=w.b, session=FX_OTHER)   # it sees the lease live, and that ages from here
    write_lease_age(w.b)
    for name in ("pick", "approve-auto", "promote"):
        run_release(w, "item", name, "staging", clone=w.b, session=FX_OTHER)
    theirs, calls = read_state(w), read_calls(w, "rollback")
    rc, said = run_release(w, "item", "route", "staging")
    w.check("a holder taken over reads the new holder's id and rolls nothing back over it", rc == 0 and theirs[1] == taken and
            "dropped · the lease moved past epoch" in said and read_calls(w, "rollback") == calls and read_state(w) == theirs and
            read_outcome(w, taken) is None, said.strip().splitlines()[-1:])


def check_restart_fails_first(w):
    """DEPL-dShippedRelease-105 AC3: a first deployment that does not run, and each rollback that cannot put one back, halts with
    one owner item under `rollback-and-ask`."""
    set_policy(w, 'deploy.on-verify-fail = "rollback-and-ask"')

    def check_halted(what, sha, said, rolls):
        """The release of `sha` ended halted with one more owner item, the engine asked for `rolls` rollbacks since the last one,
        and the owner lets the environment go on."""
        items, calls = read_items(w, "release-halted"), read_calls(w, "rollback")
        got = read_hub_record(w, rel.derive_release_ref(sha, "staging"))
        w.check("%s halts, with one owner item" % what, (got.get("outcome"), got.get("route")) == (
            "halted", "rollback-and-ask") and len([1 for _id, option in items if option is None]) == 1 and
            not read_items(w, "release-retry"), (got.get("outcome"), items))
        w.check("%s asked the engine for %d rollback(s)" % (what, rolls), len(calls) - check_halted.seen == rolls and
                "staging · route · rollback-and-ask · halted" in said, calls[check_halted.seen:])
        check_halted.seen = len(calls)
        write_answer(w, "release-halted", "resume")
    check_halted.seen = 0
    first = write_landing(w)
    write_mode(w, promote=[5])
    _rc, said = run_release(w, "tick")
    w.check("the next tick finds the environment held", "skip · halted at %s" % first[:8] in run_release(w, "tick")[1],
            first[:8])
    check_halted("a first deployment that does not run", first, said, 0)
    good = write_landing(w)
    w.check("the next landing goes over what is down", run_release(w, "tick")[0] == 0 and read_outcome(w, good) == "verified" and
            read_written(w) == (good, False), read_state(w))
    both = write_landing(w)
    write_mode(w, promote=[5], rollback=[5])
    _rc, said = run_release(w, "tick")
    w.check("the rollback's exit is said", "rollback to %s · written and not running" % good[:8] in said and
            read_written(w) == (good, True), read_written(w))
    check_halted("a rollback that does not run either", both, said, 1)
    again = write_landing(w)
    write_verify_exit(w, again, 1)
    write_mode(w, rollback=[5])
    _rc, said = run_release(w, "tick")
    check_halted("a rollback of a failed verify that does not run", again, said, 1)
    mute = write_landing(w)
    write_verify_exit(w, mute, 1)
    write_mode(w, rollback=[4, 4])
    _rc, said = run_release(w, "tick")
    check_halted("a rollback whose engine never answers", mute, said, 2)
    blind = write_landing(w)
    write_mode(w, promote=[5])
    for name in ("pick", "approve-auto", "promote"):
        run_release(w, "item", name, "staging")
    write_mode(w, **{"read-current": [4, 4]})
    _rc, said = run_release(w, "tick")
    check_halted("an engine that cannot say what is there now", blind, said, 0)


def check_record_read(w, sha):
    """The release of `sha` in `staging` read off the commit its own fetch named, by a `git log` that fails once and then answers,
    and by one that fails twice: the first is the record, the second a dead probe that says what git said."""
    run, asked = subprocess.run, []

    def run_planted(argv, *args, **options):
        """`subprocess.run`, but for the read of a record's text, which fails `failures` times ahead of its first answer."""
        if list(argv[3:6]) != ["log", "-1", "--format=%B"]:
            return run(argv, *args, **options)
        asked.append(argv[6])
        if len(asked) > failures:
            return run(argv, *args, **options)
        return subprocess.CompletedProcess(argv, 128, "", "warning: planted\nfatal: planted %d\n" % len(asked))
    at = w.read_ref(rel.derive_release_ref(sha, "staging"))
    for failures, want in ((1, (0, "outcome\tverified\n")), (2, (
            2, "dead probe · the record's commit %s does not read: git log exited 128, fatal: planted 2\n" % at[:8]))):
        asked.clear()
        with mock.patch.object(subprocess, "run", run_planted):
            rc, said = run_release(w, "read", sha, "staging")
        w.check("a record whose read failed %d time(s) is %s" % (failures, "read by the next try" if failures == 1 else
                                                                 "a dead probe that says what git said"),
                rc == want[0] and want[1] in said and asked == [at] * 2, (rc, said.strip()[-100:], asked))


def check_record(w):
    """AC11: one record an environment, one exit, the lease handed over, and a second writer that writes nothing."""
    set_policy(w, environments=("staging", "production"))
    sha = write_landing(w)
    rc = run_release(w, "tick")[0]
    refs = read_git(w.hub, "for-each-ref", "--format=%(refname)", "refs/gov/release/", "refs/gov/release-exit/")[1].split()
    exit_ref = "refs/gov/release-exit/%s" % sha
    w.check("one release an environment and one exit", rc == 0 and refs == [exit_ref] + [
        "refs/gov/release/%s/%s" % (sha, name) for name in ("production", "staging")], refs)
    got = read_hub_record(w, exit_ref)
    w.check("the exit is verified, names the last environment and that record's commit", got == {
        "sha": sha, "outcome": "verified", "environment": "production",
        "release-id": w.read_ref(rel.derive_release_ref(sha, "production"))}, got)
    w.check("each lease is handed over and none is terminal", [read_lease_state(w, name)[0] for name in (
        "staging", "production")] == ["released"] * 2, read_lease_state(w))
    before = read_git(w.hub, "for-each-ref", "refs/gov/release/", "refs/gov/release-exit/")[1]
    run_release(w, "tick")
    ends = [run_release(w, "record", sha, "staging", "--outcome", word)[0] for word in ("verified", "halted")]
    w.check("a second run writes nothing, and no other outcome replaces one", ends == [0, 2] and before == read_git(
        w.hub, "for-each-ref", "refs/gov/release/", "refs/gov/release-exit/")[1], ends)
    artifact = "artifact:https://example.invalid/a"
    rc, _said = run_release(w, "record", sha, artifact, "--outcome", "verified")
    ref = rel.derive_release_ref(sha, artifact)
    w.check("an artifact's record has a segment of its own and keeps its name", rc == 0 and re.search(r"/env-[0-9a-f]{12}$", ref)
            and read_hub_record(w, ref).get("environment") == artifact, ref)
    rc, said = run_release(w, "read", sha, "staging", clone=w.b, session=FX_OTHER)
    w.check("another node reads the record back by its commit", rc == 0 and "outcome\tverified" in said, rc)
    check_record_read(w, sha)
    run_fixture_git(w.hub, "update-ref", "-d", exit_ref)
    run_release(w, "tick")
    w.check("an exit a killed pass left unwritten is written by the next", read_hub_record(w, exit_ref) == got,
            read_hub_record(w, exit_ref))
    w.write_hub_commit(rel.derive_release_ref(sha, "production"), "gov-release forged\n\noutcome: verified\n")
    rc, said = run_release(w, "item", "pick", "production")
    w.check("a record that does not read stops the pick, and is never read as none", rc == 2 and "refused" in said and
            read_lease_state(w, "production")[0] == "released", said.strip()[-160:])


def check_runs(w):
    """AC12: one place runs a pass, by `deploy.runs`."""
    set_policy(w, 'deploy.runs = "adopter-ci"')
    sha = write_landing(w)
    rc, said = run_release(w, "tick")
    w.check("a node's tick promotes nothing where the project's job runs it", rc == 0 and "adopter-ci" in said and
            not read_calls(w, "promote") and read_lease_state(w) == (None, None), said.strip())
    lock = rel.resolve_pass_path("staging", w.a, "lock")
    write_fixture_files(lock.parent, {lock.name: "pid 1\n"})
    rc, said = run_release(w, "tick", "--ci")
    w.check("while another run of this node works on it a second one stands aside", rc == 0 and
            "skip · another run of this node" in said and read_lease_state(w) == (None, None), said.strip())
    lock.unlink()
    rc, said = run_release(w, "tick", "--ci")
    w.check("the job runs the pass", rc == 0 and read_outcome(w, sha) == "verified" and not lock.exists(), rc)
    set_policy(w)
    rc, said = run_release(w, "tick", "--ci")
    w.check("and is refused where a node runs it", rc == 2 and "landing-node" in said, said.strip())


def check_wake(w):
    """AC13: a landed commit whose build is over, its lease a tombstone, is promoted and may still ask its owner."""
    w.write_lease(di.FX_BUILD, "landed")
    set_policy(w)
    sha = write_landing(w)
    rc, _said = run_release(w, "tick")
    w.check("the pass completes with no build lease", rc == 0 and read_outcome(w, sha) == "verified", rc)
    set_policy(w, 'deploy.promotion = "owner-approves-each"')
    later = write_landing(w)
    rc, said = run_release(w, "tick")
    w.check("an approval is asked for in the name of that build", rc == 3 and len(read_items(w, "release-approval")) == 1,
            said.strip().splitlines()[-1])
    write_answer(w, "release-approval", "approve")
    w.check("and its answer is taken", run_release(w, "tick")[0] == 0 and read_outcome(w, later) == "verified",
            read_outcome(w, later))
    w.check("the build's own lease is as it was", read_hub_record(w, "refs/gov/leases/%s/build" % di.FX_BUILD).get("status") ==
            "landed", "landed")


CASES = {
    "slot": ("the core's green road over one runner and none", check_slot),
    "environments": ("names and keys that are refused, and no environment", check_environments),
    "stale-rollback": ("a holder taken over between its promotion and its rollback", check_stale_rollback),
    "taken-record": ("a holder taken over between its verify and its record", check_taken_record),
    "taken-promote": ("a holder taken over before its promotion of a commit the next one promoted", check_taken_promote),
    "taken-retry": ("the same, its first try failed and its next one owed", check_taken_retry),
    "probe-secret": ("a probe that prints its credential and fails", check_probe_secret),
    "cadence-row": ("the daily row with a session and with none", check_cadence_row),
    "out-of-band-move": ("an operator's own move under a promotion and under a rollback", check_out_of_band),
    "pick": ("three landings, two environments and a second holder", check_pick),
    "pick-floor": ("five landings, each way a release ends and a record that does not read", check_pick_floor),
    "pick-stop": ("each outcome over two unrecorded landings, with a verified one below and with none", check_pick_stop),
    "pick-new-environment-held": ("a new environment whose owner refuses the newest landing", check_new_environment_held),
    "pick-unverified-floor": ("an unverified release over an unrecorded landing and a verified one", check_unverified_floor),
    "pick-dead-read": ("a clone that fetched no release, and a remote gone at each read of a pick", check_pick_dead_read),
    "route-dead-read": ("a remote gone at the read of a rollback and of the owner's answer to it", check_route_dead_read),
    "pick-stale-clone": ("a clone that is behind, then releases that a rewritten default branch no longer holds",
                         check_pick_stale_clone),
    "route-stale-clone": ("a default branch rewritten between a promotion and its rollback", check_route_stale_clone),
    "approvals": ("the three values of deploy.promotion", check_approvals),
    "no-cas": ("an engine with no compare-and-swap, the operator, and an engine that fails", check_no_cas),
    "verify": ("a verify that exits 0, 1, 3 and 127, and its judgment", check_verify),
    "on-fail": ("the three values of deploy.on-verify-fail", check_on_fail),
    "promote-restart-fails": ("a promotion written and not running, under each value of deploy.on-verify-fail",
                              check_restart_fails),
    "promote-restart-fails-taken": ("the same, its holder taken over before the route", check_restart_fails_taken),
    "promote-restart-fails-first": ("the same with no verified commit, and a rollback that does not run",
                                    check_restart_fails_first),
    "record": ("two environments passed, then every second writer", check_record),
    "runs": ("the project's own job and a node's tick", check_runs),
    "wake": ("a build whose lease is a tombstone", check_wake),
}
#: The criteria that name a case of their own and share the world of another: `--case` takes either name.
CASE_NAMES = {"pick-other-branch": "pick-stop", "pick-shallow": "pick-stop", "pick-rolled-back": "pick-floor", "pick-new-environment": "pick-floor",
              "pick-never-fetched": "pick-dead-read", "rollback-floor": "on-fail", "promote-drop-after-write": "promote-restart-fails",
              "rollback-exits": "promote-restart-fails-first", "promote-down-dead-read": "route-dead-read"}


def run_case(case, blind):
    """The case over a scratch world whose registry is its own -> 0 held, 1 missed; an exception is a miss, its trace
    printed."""
    text, check = CASES[case]

    def run_check(w):
        """The case's check with its stubs, its registry and the two sessions the record door asks for."""
        write_fixture_files(w.top, {"engine.py": FX_ENGINE, "verify.py": FX_VERIFY})
        write_registry(w)
        if blind:
            write_mode(w, blind=True)
        for clone, session in ((clone, session) for clone in (w.a, w.b) for session in (di.FX_SID, FX_OTHER)):
            di.run_runtime_verb(clone, "session_binding.py", "set", session, "node", "a")   # the record door asks for one
        with mock.patch.object(adapters, "POINTS_FILE", w.top / "points.toml"), mock.patch.object(points, "HERE", w.top), \
                mock.patch.object(di, "read_point_adapters", functools.partial(di.read_point_adapters, path=w.top / "points.toml")):
            check(w)
    top = pathlib.Path(tempfile.mkdtemp(prefix="rl-"))
    try:
        return di.run_landing_plant(top, case, text, run_check, {})
    except Exception:   # one broken case must not hide the ones after it
        traceback.print_exc(file=sys.stdout)
        print("deploy: fixture · %s · MISSED · it raised" % case)
        return 1
    finally:
        df.remove_tree(top)


def run_case_child(case, *flags):
    """`(missed, its lines)` of the case in a process of its own, `flags` after its name; one cut off, or one with no closing line, is a
    miss."""
    try:
        status, said, _err = adapters.run_bounded([sys.executable, str(pathlib.Path(__file__).absolute()), "--case", case, *flags], None,
                                                  CASE_BOUND_S, merge=True)
    except OSError as e:
        status, said = "did not start: %s" % e, ""
    if status == 0 and "deploy: fixture · %s · held\n" % case in said:
        return False, said
    return True, "%s\ndeploy: fixture · %s · MISSED · exit %s\n" % (said.rstrip("\n"), case, status)


def run_blind_control():
    """`(missed, its lines)` of `BLIND_CASE` run with a blind engine in a process of its own. It is held where that run came to its end,
    exited 1 and missed `BLIND_LINE`. One that held shows that the case reads no compare-and-swap, and one that ended any other way
    shows nothing."""
    _miss, said = run_case_child(BLIND_CASE, "--blind")
    head = "deploy: fixture · %s · MISSED · " % BLIND_CASE
    lost = [ln.removeprefix(head) for ln in said.splitlines() if ln.startswith(head)]
    held = lost[-1:] == ["exit 1"] and any(re.fullmatch(r"\d+ check\(s\)", ln) for ln in lost) and any(
        ln.startswith(BLIND_LINE + " · ") for ln in lost)
    return not held, "%s: %s with a blind engine · %s\n" % (SAY, BLIND_CASE, "held, it missed the line it is for" if held else
                                                             "MISSED · it did not miss the line it is for: " + (" | ".join(lost) or "it held"))


def run_every_case():
    """Every case, `CASE_JOBS` at once, each one's lines whole and in the order declared, then the blind control -> 1 where one missed,
    else 0."""
    missed = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=CASE_JOBS) as pool:
        runs = [*((case, pool.submit(run_case_child, case)) for case in CASES), (BLIND_CASE + "-blind", pool.submit(run_blind_control))]
        for name, run in runs:
            miss, said = run.result()
            print(said, end="", flush=True)
            missed += [name] if miss else []
    print("%s: %d case(s) · %d missed%s" % (SAY, len(runs), len(missed), (": " + " ".join(missed)) if missed else ""))
    return 1 if missed else 0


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


def main(argv):
    """The command line: one case or every one -> the exit."""
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    ap = argparse.ArgumentParser(prog="release_fixture.py", description="Run the release program's cases.")
    how = ap.add_mutually_exclusive_group(required=True)
    how.add_argument("--all", action="store_true", help="run every case")
    how.add_argument("--case", choices=[*CASES, *CASE_NAMES])
    ap.add_argument("--blind", action="store_true", help="give the case an engine that ignores --expect")
    args = ap.parse_args(argv)
    if args.all and args.blind:
        ap.error("--blind takes --case")
    if not args.all:
        return run_case(CASE_NAMES.get(args.case, args.case), args.blind)
    check_suite_grant(os.path.basename(sys.argv[0]), "the integrations release leg")
    os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
    return run_every_case()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
