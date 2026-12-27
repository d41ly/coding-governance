#!/usr/bin/env python3
"""deploy_fixture.py — the core Deploy cases: the landing record written, taken over, forged, raced and dark
(DEPL-dShippedRelease-1), a spec run landed past an unbuilt parent (DEPL-dShippedRelease-82), a landed build out of the
landing queue (DEPL-dShippedRelease-93), the distill check that measured nothing (DEPL-dShippedRelease-2), and the full
bar's verdict on a landed commit, written, read, routed and settled (DEPL-dShippedRelease-13) and read before its landing has
a record (DEPL-dShippedRelease-53), each over a scratch world of its own.

    python deploy_fixture.py --all
    python deploy_fixture.py --case <name>

A case builds a bare remote and two clones of it, `deploy_items.py`'s `LandingWorld`, and drives this tree's own driver,
lander and reader in them, one line per check. The exit is 0 where every check of every case held, else 1; a case that
raises is a miss and the next case runs. `--all` runs `CASE_JOBS` cases at once (DEPL-dShippedRelease-153), each in a
process, an environment and a temp directory of its own, prints each case's lines whole and in the order of `CASES`, and
ends on `deploy-fixture: <n> case(s) · <m> missed`. A case that passes `CASE_BOUND_S`, or ends without its closing line,
is a miss by name.

WHAT IT DOES NOT CHECK: a remote other than a local bare repository, so no slow or refusing host; the record door's scan,
which the memory-tree kit's own fixture drives; the default branch's bar, the clones' hook being a stub and the bar on a
landed commit one script of the case's; and a real remote CI, whose backend the `core-ci` case stubs.
"""
import argparse
import concurrent.futures
import contextlib
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time
import traceback
from unittest import mock

sys.dont_write_bytecode = True
KIT = pathlib.Path(__file__).absolute().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
import deploy_items as di  # noqa: E402
from loop_witness import (FIXTURE_REMOTE, read_clean_env, read_git, resolve_bash, run_fixture_git, run_tree_kill,  # noqa: E402
                          write_fixture_files)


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


# >>> run_bounded_py -- canonical copy: run_bounded.py in the gov lib dir (byte-identical; gated)
def run_bounded(argv, cwd, bound, env=None, merge=False, stdin=None, text=True):
    """`(status, out, err)` of `argv` run in `cwd` for at most `bound` seconds: status the exit code, or
    'TIMEOUT' for a run cut off, its tree killed. Output goes to files, so a descendant holding it never
    holds the call. `merge` puts stderr in `out`, `stdin` is a text to hand over, `text=False` gives bytes.
    A start that fails raises OSError."""
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err, tempfile.TemporaryFile() as sent:
        if stdin is not None:
            sent.write(stdin.encode("utf-8", "replace"))
            sent.seek(0)
        proc = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL if stdin is None else sent,
                                stdout=out, stderr=subprocess.STDOUT if merge else err,
                                **({} if os.name == "nt" else {"start_new_session": True}))
        try:
            status = proc.wait(timeout=bound)
        except subprocess.TimeoutExpired:
            run_tree_kill(proc)
            status = "TIMEOUT"
        except BaseException:   # an interrupt or any other exit: no child outlives the caller
            run_tree_kill(proc)
            raise
        said = []
        for sink in (out, err):
            sink.seek(0)
            data = sink.read()
            said.append(data.decode("utf-8", "replace").replace("\r\n", "\n").replace("\r", "\n") if text else data)
    return status, said[0], said[1]
# <<< run_bounded_py


DRIVER = di.resolve_kit_dir("unattended", "unattended.sh", KIT) / "unattended.sh"
#: How many cases `--all` runs at once, and the seconds one may take before it is cut off and read as a miss.
CASE_JOBS, CASE_BOUND_S = 3, 600
FX_UNITS = "TOOL-fixture-1 TOOL-fixture-2"
FX_RUN = "memory/builds/%s/RUN.md" % di.FX_BUILD
#: The session of the build run that takes a spec run's lease over, another than the world's own.
FX_SID_NEXT = "00000000-0000-4000-8000-000000000093"
#: One `--deploy field` call whose first push waits for another clone's whole call, so the two overlap by construction
#: and the first must lose its compare-and-swap once: `$2` the marker, `$3` the other clone, `$4` the driver, `$5` the
#: sha, `$6` and `$7` the other's key and value, `$8` and `$9` this one's.
FX_BEATEN = r'''load_driver_conf || exit 2
eval "$(declare -f write_gov_ref | sed '1s/^write_gov_ref/write_gov_ref_held/')"
MARK=$2 OTHER=$3 DRIVE=$4 SHA=$5 KEY=$6 VALUE=$7
write_gov_ref() {
  if [ ! -f "$MARK" ]; then : > "$MARK"; ( cd "$OTHER" && bash "$DRIVE" --deploy field "$SHA" "$KEY" "$VALUE" ); else echo again >> "$MARK"; fi
  write_gov_ref_held "$@"
}
( main --deploy field "$SHA" "$8" "$9" )
'''
#: The loop kit's program as the driver runs it, with one thing about it changed.
FX_PROGRAM = '''import sys
sys.dont_write_bytecode = True
sys.path.insert(0, %r)
import deploy_items as di
%s
sys.exit(di.main(sys.argv[1:]))
'''
#: Two such changes. The definition less the stand-in of the decision rows: the day `build.distill` lands with no reader
#: of what it writes. And an item that claims rows it never joined.
FX_RETIRED = '''held = di.read_definition
def read_retired(kit):
    data, where = held(kit)
    return {**data, "stand-in": [r for r in data["stand-in"] if r["item"] != di.DISTILL_SOURCE]}, where
di.read_definition = read_retired'''
FX_CLAIMS_ROWS = 'di.derive_distill_line = lambda sha, stand_ins: "distill: confirmed"'
#: One `--deploy distill` whose loop kit program is `$2`: `$3` the build, `$4` the sha.
FX_DISTILL = r'''load_driver_conf || exit 2
PROGRAM=$2
resolve_position_engine() { PE_PY=$(resolve_python) || return 1; PE_PATH=$PROGRAM; }
( main --deploy distill "$3" "$4" )
'''


def write_run_commit(w):
    """The run branch of the fixture build in the clone `a`, holding a run record that froze its units -> the commit."""
    run_fixture_git(w.a, "checkout", "-q", "-B", "branch/%s-run" % di.FX_BUILD, FIXTURE_REMOTE + "/main")
    return di.write_fixture_commit(w.a, {FX_RUN: di.render_fixture_run(di.FX_BUILD, "LANDING") + "units-at-landing: %s\n" %
                                         FX_UNITS}, "TOOL-%s-1: work" % di.FX_BUILD)


def write_landed_commit(w, cls="landed-gated"):
    """That commit pushed to main past the lander, with the outcome record of the class `cls` the lander would have
    left in the clone `a`, None for no record -> its sha."""
    prior, sha = w.read_ref(di.FX_MAIN), write_run_commit(w)
    run_fixture_git(w.a, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    if cls:
        path = di.resolve_outcome_path(sha, w.a)
        write_fixture_files(path.parent, {sha: "class: %s\nlanding_prior_tip: %s\nallow: %s\nrun: plant\nbar: default\n" % (
            cls, prior, sha)})
    return sha


def run_deploy(w, clone, *argv):
    """`(exit, output)` of the driver's `--deploy` in `clone`."""
    return w.run_script(clone, DRIVER, "--deploy", *argv)


def read_record(w, clone, sha):
    """`(exit, output, fields)` of `read-landing` in `clone`, the fields in the order printed."""
    rc, said = w.run_verb(clone, "read-landing", sha)
    return rc, said, [tuple(ln.split("\t", 1)) for ln in said.splitlines() if "\t" in ln]


def check_landing_written(w):
    """AC1: a landing made by this tree's lander, recorded in one clone and read in the other."""
    w.write_lander_clone(w.a, di.FX_BUILD)
    prior = w.read_ref(di.FX_MAIN)
    write_run_commit(w)
    w.run_push_main(w.a, "--prepare", "--slug", di.FX_BUILD)
    landed = w.run_push_main(w.a, "--land", "--slug", di.FX_BUILD)[0]
    sha = read_git(w.a, "rev-parse", "HEAD")[1]
    rc, said = run_deploy(w, w.a, "record", di.FX_BUILD, sha)
    w.check("the record is written, the tip before it named", (landed, rc) == (0, 0) and
            "landing — %s · recorded · from %s" % (sha[:8], prior[:8]) in said, said.strip()[-200:])
    rc, _said, rows = read_record(w, w.b, sha)
    want = dict(zip(di.LANDING_FIELDS, (sha, di.FX_BUILD, FX_UNITS, "landed-gated", "plant", "pending", "-", "at-landing",
                                        "pending", "pending", "-")))
    w.check("the other clone prints every field in order", rc == 0 and rows == list(want.items()), (rc, rows))


def check_landing_idempotent(w):
    """AC2: a second write is none, after a field moved too; a refused landing and one off the branch leave no record."""
    sha = write_landed_commit(w)
    ref = "%s/%s" % (di.LANDING_NS, sha)
    first = run_deploy(w, w.a, "record", di.FX_BUILD, sha)[0]
    stood = w.read_ref(ref)
    rc, said = run_deploy(w, w.a, "record", di.FX_BUILD, sha)
    w.check("a second record is already recorded", (first, rc) == (0, 0) and "· already recorded" in said and
            w.read_ref(ref) == stood != "", (first, rc, said.strip()))
    run_deploy(w, w.a, "field", sha, "core", "green")
    stood = w.read_ref(ref)
    rc, said = run_deploy(w, w.b, "record", di.FX_BUILD, sha)
    w.check("and so from another clone once a field moved", rc == 0 and "· already recorded" in said and
            w.read_ref(ref) == stood, (rc, said.strip()))
    for cls in ("refused", "held", "unreachable"):
        write_fixture_files(w.a / ".git" / di.OUTCOME_DIR, {sha: "class: %s\nlanding_prior_tip: -\n" % cls})
        run_fixture_git(w.hub, "update-ref", "-d", ref)
        rc, said = run_deploy(w, w.a, "record", di.FX_BUILD, sha)
        w.check("the class %s is no landing" % cls, rc == 1 and cls in said and not w.read_ref(ref), (rc, said.strip()))
    loose = di.write_fixture_commit(w.a, {"own.txt": "unpushed\n"}, "TOOL-%s-2: unpushed" % di.FX_BUILD)
    rc, said = run_deploy(w, w.a, "record", di.FX_BUILD, loose)
    w.check("a commit the default branch lacks is no landing", rc == 1 and "its outcome is %s" % di.UNLANDED in said and
            not w.read_ref("%s/%s" % (di.LANDING_NS, loose)), (rc, said.strip()))
    write_fixture_files(w.a / ".git" / di.OUTCOME_DIR, {loose: "class: landed-gated\nlanding_prior_tip: %s\n" % sha})
    rc, said = run_deploy(w, w.a, "record", di.FX_BUILD, loose)
    w.check("nor is it where this node's own record says it landed", rc == 1 and "does not contain it" in said and
            not w.read_ref("%s/%s" % (di.LANDING_NS, loose)), (rc, said.strip()))


def check_landing_takeover(w):
    """AC3: the node that takes over holds no outcome record, so it records what the remote says and no gate, with the
    landing on the tip and again with a later one on top."""
    sha = write_landed_commit(w)
    run_fixture_git(w.b, "fetch", "-q", FIXTURE_REMOTE)
    for where in ("on the tip", "under a later landing"):
        if where != "on the tip":
            run_fixture_git(w.hub, "update-ref", "-d", "%s/%s" % (di.LANDING_NS, sha))
            w.write_landed(di.FX_TWO)
        rc, said = run_deploy(w, w.b, "record", di.FX_BUILD, sha)
        _rc, _said, rows = read_record(w, w.b, sha)
        got = dict(rows)
        w.check("%s, the outcome is landed-ungated and the gate is not inferred" % where,
                rc == 0 and "· recorded · " in said and got.get("outcome") == "landed-ungated" and
                got.get("pre-push", "").startswith("ungated · no outcome record"), (rc, said.strip(), rows))


def check_landing_forged(w):
    """AC4: a record at a true sha reads; the same text with one thing planted is refused, naming it."""
    sha = write_landed_commit(w)
    ref = "%s/%s" % (di.LANDING_NS, sha)
    run_deploy(w, w.a, "record", di.FX_BUILD, sha)
    true = read_git(w.hub, "log", "-1", "--format=%B", ref)[1] + "\n"
    w.check("the record unplanted reads", read_record(w, w.b, sha)[0] == 0, sha[:8])
    other = "0" * 40
    plants = [("a sha field of another commit", true.replace(sha, other), "names %s" % other),
              ("a header of another commit", true.replace(sha, other, 1), "of another sha"),
              ("an unknown field", true + "cleared-by: me\n", "unknown field(s) cleared-by"),
              ("a missing field", true.replace("carries: -\n", ""), "missing field(s) carries"),
              ("a repeated field", true.replace("core: pending\n", "core: green\ncore: pending\n"), "repeated"),
              ("an outcome that is no landing", true.replace("outcome: landed-gated", "outcome: held"), "outcome held")]
    for what, text, needle in plants:
        w.write_hub_commit(ref, text)
        rc, said, _rows = read_record(w, w.b, sha)
        w.check("%s is refused by name" % what, text != true and rc == 1 and "· refused · " in said and needle in said,
                (rc, said.strip()))
    loose = di.write_fixture_commit(w.a, {"own.txt": "unpushed\n"}, "unpushed")
    w.write_hub_commit("%s/%s" % (di.LANDING_NS, loose), true.replace(sha, loose))
    for name, clone in (("it holds", w.a), ("it does not hold", w.b)):
        rc, said, _rows = read_record(w, clone, loose)
        w.check("a sha the default branch lacks is refused in a clone %s" % name, rc == 1 and "does not contain it" in said,
                (rc, said.strip()))


def check_landing_field_race(w):
    """AC5: one field write beaten to its push by another, then two started at once: every value stands on one line of
    commits. An absent record and a dead remote read apart."""
    sha = write_landed_commit(w)
    ref = "%s/%s" % (di.LANDING_NS, sha)
    rc, said = run_deploy(w, w.b, "field", sha, "core", "green")
    w.check("a field of no record is absent", rc == 1 and "· absent" in said, (rc, said.strip()))
    rc, said, _rows = read_record(w, w.b, sha)
    w.check("no record reads absent", rc == 1 and said.strip() == "landing — %s · absent" % sha[:8], (rc, said.strip()))
    run_deploy(w, w.a, "record", di.FX_BUILD, sha)
    mark = w.top / "beaten"
    rc, said = di.run_queue_driver(w.a, FX_BEATEN, mark.as_posix(), w.b.as_posix(), DRIVER.as_posix(), sha, "core",
                                   "green", "distill", "confirmed · 2 row(s)")
    lost = mark.read_text(encoding="utf-8").split() if mark.is_file() else None
    w.check("the beaten write lost once and was applied again", rc == 0 and lost == ["again"], (rc, lost, said))
    argv = [resolve_bash(DRIVER), DRIVER.as_posix(), "--deploy", "field", sha]
    pair = [subprocess.Popen([*argv, key, value], cwd=str(clone), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, env=read_clean_env())
            for clone, key, value in ((w.a, "review", "not-placed"), (w.b, "patch-key", "0123456789ab"))]
    out = [p.communicate(timeout=di.WAIT_BOUND_S)[0].decode("utf-8", "replace").strip() for p in pair]
    w.check("two started at once both land", [p.returncode for p in pair] == [0, 0], out)
    got = dict(read_record(w, w.a, sha)[2])
    want = {"core": "green", "distill": "confirmed · 2 row(s)", "review": "not-placed", "patch-key": "0123456789ab"}
    w.check("every value stands on the tip", {k: got.get(k) for k in want} == want, got)
    line = [ln.split() for ln in read_git(w.hub, "rev-list", "--parents", ref)[1].splitlines()]
    w.check("the history is one line of parented commits", [len(c) for c in line] == [2, 2, 2, 2, 1], [len(c) for c in line])
    run_fixture_git(w.b, "remote", "set-url", FIXTURE_REMOTE, (w.top / "gone.git").as_posix())
    rc, said, _rows = read_record(w, w.b, sha)
    w.check("a remote that does not answer is a dead probe", rc == 2 and "· dead probe · " in said, (rc, said.strip()))


def check_landing_field_guard(w):
    """AC6: no identity field moves, no value forges a line, and an equal value writes nothing."""
    sha = write_landed_commit(w)
    ref = "%s/%s" % (di.LANDING_NS, sha)
    run_deploy(w, w.a, "record", di.FX_BUILD, sha)
    stood = w.read_ref(ref)
    for key in [k for k in di.LANDING_FIELDS if k not in di.LANDING_UNSET]:
        rc, said = run_deploy(w, w.a, "field", sha, key, "x")
        w.check("%s is not settable" % key, rc == 2 and "%s is not settable" % key in said, (rc, said.strip()))
    for what, value in (("two lines", "green\noutcome: refused"), ("nothing", "")):
        rc, said = run_deploy(w, w.a, "field", sha, "core", value)
        w.check("a value of %s is refused" % what, rc == 2 and "the field core is" in said, (rc, said.strip()))
    rc, said = run_deploy(w, w.a, "field", sha, "core", "pending")
    w.check("an equal value writes no commit", rc == 0 and "· core unchanged" in said, (rc, said.strip()))
    w.check("the ref never moved", w.read_ref(ref) == stood != "", stood[:8])


def check_landing_dark(w):
    """AC7: a project with RUN_CLAIMS off writes nothing to its remote."""
    sha = write_landed_commit(w)
    for argv in (("record", di.FX_BUILD, sha), ("field", sha, "core", "green"), ("distill", di.FX_BUILD, sha)):
        rc, said = run_deploy(w, w.a, *argv)
        w.check("--deploy %s says it is off" % argv[0], rc == 0 and "not written: RUN_CLAIMS is off" in said, (rc, said.strip()))
    refs = read_git(w.hub, "for-each-ref", "--format=%(refname)", "refs/gov/")[1]
    w.check("the remote holds no governance ref", refs == "", refs)


def write_unit_rows(w, *words):
    """The fixture build's README in the clone `a` rendered with one unit row per status of `words`, the parent it names
    kept, written and not committed."""
    write_fixture_files(w.a, {"memory/builds/%s/README.md" % di.FX_BUILD: di.render_fixture_readme(
        di.FX_BUILD, "parents: " + di.FX_PARENT, "DEFERRED" if set(words) == {"DEFERRED"} else "OPEN", words)})


def write_unit_flip(w):
    """A spec run's flip in the clone `a`, every unit row `DEFERRED` -> what `test_spec_run_landing` answers with it in
    the working tree alone, then with it committed."""
    write_unit_rows(w, "DEFERRED", "DEFERRED")
    before = di.test_spec_run_landing(di.FX_BUILD, w.a)
    di.write_fixture_commit(w.a, {}, "TOOL-%s-2: every unit deferred" % di.FX_BUILD)
    return before, di.test_spec_run_landing(di.FX_BUILD, w.a)


def read_own_answers(w):
    """The `parents-admit` of each entry the fixture build holds in the landing queue, oldest first, read from `b`."""
    return [e[di.ADMIT_KEY] for e in di.derive_landing_queue(w.b)[1] if e["slug"] == di.FX_BUILD]


def check_spec_run_land(w):
    """DEPL-dShippedRelease-82 AC1 and AC2: a spec run whose parent is held, walked and landed ahead of its flip, which
    holds both, then after it, which lands. Its lease is live throughout, so the queue does ask about its parent."""
    w.write_lander_clone(w.a, di.FX_BUILD)
    w.write_lease(di.FX_BUILD)
    write_unit_rows(w, "DEFERRED", "OPEN")
    di.write_fixture_commit(w.a, {}, "TOOL-%s-1: one unit deferred" % di.FX_BUILD)
    w.run_push_main(w.a, "--prepare", "--slug", di.FX_BUILD)
    prior = w.read_ref(di.FX_MAIN)
    rc, said = w.run_verb(w.a, "parents", "--build", di.FX_BUILD)
    w.check("one row still OPEN holds the walk and names the flip", rc == 3 and "%s — awaiting · 1 parent(s)" % di.SAY in said
            and "%s — 1 of 2 unit row(s) at HEAD not DEFERRED · " % di.SAY in said, (rc, said.splitlines()[-1]))
    rc, said = w.run_verb(w.a, "land", "--build", di.FX_BUILD)
    w.check("a landing ahead of the flip is held and pushes nothing", rc == 3 and " · held · lander exit 5 · " in said and
            w.read_ref(di.FX_MAIN) == prior and read_own_answers(w) == ["no"], (rc, read_own_answers(w)))
    flips = write_unit_flip(w)
    w.check("the flip counts from its commit", flips == (False, True), flips)
    rc, said = w.run_verb(w.a, "parents", "--build", di.FX_BUILD)
    w.check("after it the same walk passes", (rc, said.strip()) == (0, "%s — land · spec run · 0 unit(s) built" % di.SAY),
            (rc, said.strip()))
    sha = read_git(w.a, "rev-parse", "HEAD")[1]
    rc, said = w.run_verb(w.a, "land", "--build", di.FX_BUILD)
    tip = read_git(w.b, "ls-remote", FIXTURE_REMOTE, di.FX_MAIN)[1]
    w.check("the remote's default branch holds the landed commit", rc == 0 and tip.split() == [sha, di.FX_MAIN], (rc, tip))
    got = di.read_landing_outcome(sha, w.a)
    w.check("its outcome record reads a landed class", got["from"] == "record" and got["class"] in di.LANDING_CLASSES[:2], got)
    state = di.read_parent_state(di.FX_PARENT, w.b)[0]
    w.check("and its parent is unbuilt to the end", state == "held", state)


def check_spec_run_reentry(w):
    """DEPL-dShippedRelease-82 AC3: a spec run queued ahead of its flip and again after it, a second build behind both:
    the later entry answers for the build, and the first one's `no` strands nothing."""
    write_unit_rows(w, "DEFERRED", "OPEN")
    di.write_fixture_commit(w.a, {}, "TOOL-%s-1: one unit deferred" % di.FX_BUILD)
    w.write_queue(di.FX_BUILD, di.FX_TWO)
    early = [w.run_verb(w.b, "admit", "--slug", slug)[0] for slug in (di.FX_BUILD, di.FX_TWO)]
    w.check("ahead of the flip the entry reads no and holds nobody else", (read_own_answers(w), early) == (["no"], [3, 0]),
            (read_own_answers(w), early))
    write_unit_flip(w)
    w.write_queue(di.FX_BUILD)
    rows = [e for e in di.derive_landing_queue(w.b)[1] if e["slug"] == di.FX_BUILD]
    w.check("the later entry reads yes, and no entry of the build is passed over",
            [(e[di.ADMIT_KEY], e["skip"]) for e in rows] == [("no", None), ("yes", None)], rows)
    late = [w.run_verb(w.b, "admit", "--slug", slug)[0] for slug in (di.FX_BUILD, di.FX_TWO)]
    w.check("the build is admitted at the place it first took", late == [0, 3], late)


def read_queue_chain(w):
    """The landing queue's commits on the remote, oldest first, a dict of its keys each: an exit row holds `exit`."""
    said = read_git(w.hub, "log", "--first-parent", "--reverse", "--format=%b%x00", di.FX_QUEUE)[1]
    return [dict(ln.split(": ", 1) for ln in body.splitlines() if ": " in ln) for body in said.split("\0") if body.strip()]


def write_prepared_landing(w):
    """The fixture build in the clone `a` queued ahead of `fixtureTwo`, prepared, then given one record on top of the
    prepared merge as a close gives it -> the commit that lands, its tree one that no entry holds."""
    w.write_lander_clone(w.a, di.FX_BUILD)
    w.write_queue(di.FX_BUILD, di.FX_TWO)
    w.run_push_main(w.a, "--prepare", "--slug", di.FX_BUILD)
    sha = di.write_fixture_commit(w.a, {"memory/builds/%s/close.txt" % di.FX_BUILD: "a record of the close\n"},
                                  "TOOL-%s-1: the close" % di.FX_BUILD)
    held = w.run_verb(w.b, "admit", "--slug", di.FX_TWO)[0]
    trees = [e["tree"] for e in di.read_queue_entries(w.b)[2]]
    w.check("before the landing its entry holds the build behind, and the tree that lands is no entry's",
            held == 3 and read_git(w.a, "rev-parse", "HEAD^{tree}")[1] not in trees, (held, trees))
    return sha


def check_landed_exit(w, sha, rc):
    """The landing of `sha`, whose lander exited `rc`, stands on the remote, the queue ends on its one exit row, and the
    build behind is admitted."""
    w.check("the landing stands", rc == 0 and w.read_ref(di.FX_MAIN) == sha, (rc, w.read_ref(di.FX_MAIN)[:8]))
    last = read_queue_chain(w)[-1]
    w.check("the queue holds an exit row, landed, naming the tree that landed", [last.get(k) for k in di.EXIT_KEYS] ==
            ["yes", di.FX_BUILD, read_git(w.a, "rev-parse", sha + "^{tree}")[1], di.LEFT_LANDED], last)
    got = w.run_verb(w.b, "admit", "--slug", di.FX_TWO)[0]
    lease = di.read_build_leases(w.b).get(di.FX_BUILD)
    w.check("the build behind is admitted, the landed one's lease still live", (got, lease) == (0, di.LEASE_LIVE), (got, lease))


def check_land_direct(w):
    """DEPL-dShippedRelease-93 AC1: a landing typed by hand, `--land --slug` and no `land` verb, leaves the queue."""
    sha = write_prepared_landing(w)
    check_landed_exit(w, sha, w.run_push_main(w.a, "--land", "--slug", di.FX_BUILD)[0])


def check_exit_fails(w):
    """DEPL-dShippedRelease-93 AC3: the verb stubbed to exit 1 moves neither the landing nor the lander's exit, and says so;
    run again with the verb back, the lander finds its commit held and writes the row it owes."""
    sha = write_prepared_landing(w)
    program = next(w.a.rglob(pathlib.Path(di.__file__).name))
    real = program.read_text(encoding="utf-8")
    program.write_text("import sys\nif sys.argv[1] == 'queue-exit':\n    print('stubbed to fail')\n    sys.exit(1)\n" + real,
                       encoding="utf-8", newline="\n")
    rc, said = w.run_push_main(w.a, "--land", "--slug", di.FX_BUILD)
    w.check("the lander exits 0 and says the row was not written", rc == 0 and "landed main" in said and
            "push-main: queue exit not written · stubbed to fail" in said, rc)
    got = (w.read_ref(di.FX_MAIN), di.read_landing_outcome(sha, w.a)["class"], len(read_queue_chain(w)))
    w.check("the landing stands, its record gated, and the queue holds no exit", got == (sha, di.LANDING_CLASSES[0], 2), got)
    program.write_text(real, encoding="utf-8", newline="\n")
    check_landed_exit(w, sha, w.run_push_main(w.a, "--land", "--slug", di.FX_BUILD)[0])


def check_two_runs(w):
    """DEPL-dShippedRelease-93 AC2: a spec run lands and hands its build lease over, and the build run takes it on another
    clone and session: the build behind is admitted at each step, and the tree the build run queues waits behind it. The
    lease moves by the driver's own `--lease`, the write DEPL-dShippedRelease-69 S2 makes at the landing."""
    w.write_lander_clone(w.a, di.FX_BUILD)
    w.write_queue(di.FX_BUILD, di.FX_TWO)
    w.run_push_main(w.a, "--prepare", "--slug", di.FX_BUILD)
    rc = w.run_verb(w.a, "land", "--build", di.FX_BUILD)[0]
    state = di.read_parent_state(di.FX_BUILD, w.b)[0]
    w.check("the spec run landed, and reads held since it shipped no unit", (rc, state) == (0, "held"), (rc, state))

    def check_step(when, lease):
        got = (di.read_build_leases(w.b).get(di.FX_BUILD), w.run_verb(w.b, "admit", "--slug", di.FX_TWO)[0])
        w.check("%s the build behind is admitted" % when, got == (lease, 0), got)
    check_step("after the landing", di.LEASE_LIVE)
    rc = w.run_script(w.a, DRIVER, "--lease", "release", "build", di.FX_BUILD)[0]
    check_step("after the hand-over, exit %d," % rc, "released")
    di.run_runtime_verb(w.b, "session_binding.py", "set", FX_SID_NEXT, "node", "a")
    rc = w.run_script(w.b, DRIVER, "--lease", "acquire", "build", di.FX_BUILD, CLAUDE_CODE_SESSION_ID=FX_SID_NEXT)[0]
    check_step("once the build run holds the lease, exit %d," % rc, di.LEASE_LIVE)
    head = di.write_fixture_commit(w.b, {"memory/builds/%s/own.txt" % di.FX_BUILD: "built\n"}, "TOOL-%s-1: built" % di.FX_BUILD)
    said = di.write_queue_entry(di.FX_BUILD, read_git(w.b, "rev-parse", "HEAD^{tree}")[1], head, w.b)
    order = [w.run_verb(w.b, "admit", "--slug", slug)[0] for slug in (di.FX_TWO, di.FX_BUILD)]
    left = [e["left"] for e in di.read_queue_entries(w.b)[2]]
    w.check("the build run's own tree joins behind it and keeps its place", said == "queued, entry 3" and order == [0, 3] and
            left == [di.LEFT_LANDED, "", ""], (said, order, left))


def write_distill_landing(w):
    """A landing of the fixture build with its record -> `(its sha, the record's ref)`."""
    sha = write_landed_commit(w)
    run_deploy(w, w.a, "record", di.FX_BUILD, sha)
    return sha, "%s/%s" % (di.LANDING_NS, sha)


def run_changed_distill(w, sha, change):
    """`--deploy distill` in the clone `a` over the loop kit's program with `change` made -> `(the program, its exit, its
    lines)`."""
    program = w.top / "changed.py"
    program.write_text(FX_PROGRAM % (str(KIT), change), encoding="utf-8", newline="\n")
    return (program, *di.run_queue_driver(w.a, FX_DISTILL, program.as_posix(), di.FX_BUILD, sha))


def check_distill_unarmed(w):
    """DEPL-dShippedRelease-2 AC1: the item records that it measured nothing, whose turn that is and at which commit. A
    landing nobody recorded and one of another build are refused, and neither is written to."""
    sha = write_landed_commit(w)
    ref = "%s/%s" % (di.LANDING_NS, sha)
    rc, said = run_deploy(w, w.a, "distill", di.FX_BUILD, sha)
    w.check("with no record it exits 1, absent, and writes none", rc == 1 and "· absent" in said and not w.read_ref(ref),
            (rc, said.strip()))
    run_deploy(w, w.a, "record", di.FX_BUILD, sha)
    stood = w.read_ref(ref)
    rc, said = run_deploy(w, w.a, "distill", di.FX_TWO, sha)
    w.check("another build's landing is refused and the record stands", rc == 2 and "is the build %s's" % di.FX_BUILD in said
            and w.read_ref(ref) == stood != "", (rc, said.strip()))
    rc, said = run_deploy(w, w.a, "distill", di.FX_BUILD, sha)
    value = "unarmed · stand-in %s · %s" % (di.DISTILL_OWNER, sha)
    w.check("the item ends on its unarmed line, exit 0", rc == 0 and said.splitlines()[-1] == "distill: " + value,
            (rc, said.strip()))
    got = dict(read_record(w, w.b, sha)[2])
    w.check("the other clone reads that value", got.get("distill") == value, got.get("distill"))


def check_distill_empty_join(w):
    """DEPL-dShippedRelease-2 AC2: with no rows and no reader of them, a record that says they were confirmed is refused,
    and so is one the item never reached; the item's own line stands."""
    sha, _ref = write_distill_landing(w)
    for value in ("pending", "confirmed", "confirmed · 2 row(s) · %s" % sha, "unarmed · stand-in %s · %s" % (di.FX_TWO, "0" * 40)):
        run_deploy(w, w.a, "field", sha, "distill", value)
        rc, said = w.run_verb(w.b, "check-distill", sha)
        w.check("the field reading %s is a green with nothing joined" % value.replace(sha, "<sha>"),
                (rc, said.strip()) == (1, "distill — %s · empty join read green" % sha[:8]), (rc, said.strip()))
    _program, rc, said = run_changed_distill(w, sha, FX_CLAIMS_ROWS)
    w.check("an item that writes one is refused by its own read-back", rc == 1 and said[-1].endswith("empty join read green"),
            (rc, said))
    run_deploy(w, w.a, "distill", di.FX_BUILD, sha)
    rc, said = w.run_verb(w.b, "check-distill", sha)
    w.check("the item's own line stands", rc == 0 and said.startswith("distill — %s · unarmed · " % sha[:8]), (rc, said.strip()))


def check_distill_idempotent(w):
    """DEPL-dShippedRelease-2 AC4: the item run again, from either clone, writes no commit."""
    sha, ref = write_distill_landing(w)
    recorded = w.read_ref(ref)
    first = run_deploy(w, w.a, "distill", di.FX_BUILD, sha)
    stood = w.read_ref(ref)
    w.check("the first run adds one commit", first[0] == 0 and
            read_git(w.hub, "rev-list", "%s..%s" % (recorded, stood))[1].split() == [stood], first)
    for name, clone in (("the same clone", w.a), ("the other", w.b)):
        rc, said = run_deploy(w, clone, "distill", di.FX_BUILD, sha)
        w.check("run again in %s the tip is the same commit" % name, rc == 0 and "· distill unchanged" in said and
                w.read_ref(ref) == stood and said.splitlines()[-1] == first[1].splitlines()[-1], (rc, said.strip()))


def check_distill_no_reader(w):
    """DEPL-dShippedRelease-2 AC5: the stand-in gone and no reader landed with the rows, the item still measures nothing,
    says so, and names the build that owes the reader."""
    sha, _ref = write_distill_landing(w)
    program, rc, said = run_changed_distill(w, sha, FX_RETIRED)
    want = "unarmed · no join reader · %s" % sha
    w.check("the line names the missing reader", rc == 0 and "distill: " + want in said, (rc, said))
    w.check("a NOTE names the build that owes it", any(ln.startswith("NOTE ") and di.DISTILL_OWNER in ln for ln in said), said)
    got = dict(read_record(w, w.b, sha)[2])
    w.check("the record holds it", got.get("distill") == want, got.get("distill"))
    run_deploy(w, w.a, "field", sha, "distill", "confirmed")
    p = subprocess.run([sys.executable, str(program), "check-distill", sha, "--root", str(w.b)], capture_output=True,
                       encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=di.WAIT_BOUND_S)
    w.check("and confirmed is still a green with nothing joined", p.returncode == 1 and "empty join read green" in p.stdout,
            (p.returncode, p.stdout.strip()))


POST_MERGE = di.resolve_kit_dir("run-gates", "post-merge.sh", KIT) / "post-merge.sh"
#: The bar of a landed commit: one line per run in the file it is told of, a wait for `go` where the tree asks for one, and
#: the answer the tree holds, `moved` taking HEAD away under the bar, which makes the post-merge script refuse.
FX_BAR = """#!/usr/bin/env bash
echo ran >> "$FX_BARS"
word=$(<verdict.txt)
if [ "$word" = wait ]; then for ((i = 0; i < 600; i++)); do [ -f "$FX_BARS.go" ] && break; sleep 0.2; done; exit 0; fi
[ "$word" != moved ] || git checkout -q --detach HEAD~1
[ "$word" != red ]
"""
#: The hub's hook that refuses `refs/gov/bar-red` and takes every other ref, while the file it names stands.
FX_NO_BAR_RED = """#!/usr/bin/env bash
[ "$1" != refs/gov/bar-red ] || [ ! -f "%s" ] || { echo "planted refusal" >&2; exit 1; }
"""
#: The run-gates kit's backend reader as the core item meets it: `rows` of the file beside it, and the line it holds.
FX_BACKEND = """import pathlib, sys
TOOL_ROOT, PLANT = "", pathlib.Path(__file__).parent / "plant"
class Refusal(Exception): pass
def read_backends(_root): return [] if PLANT.read_text(encoding="utf-8") == "no row" else [{"name": "remote-ci"}]
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print("verdict: remote-ci · %s" % PLANT.read_text(encoding="utf-8"))
    sys.exit(0 if " GREEN " in PLANT.read_text(encoding="utf-8") else 1)
"""


def write_core_landing(w, word="green", slug=di.FX_BUILD, env="", record=True):
    """A commit of `slug` landed past the lander, its tree's bar answering `word` and its gate-env file holding `env`, and
    its landing record -> its sha."""
    run_fixture_git(w.a, "fetch", "-q", FIXTURE_REMOTE)
    run_fixture_git(w.a, "checkout", "-q", "-f", "-B", "branch/%s-run" % slug, FIXTURE_REMOTE + "/main")
    prior = w.read_ref(di.FX_MAIN)
    sha = di.write_fixture_commit(w.a, {
        "memory/builds/%s/RUN.md" % slug: di.render_fixture_run(slug, "LANDING") + "units-at-landing: TOOL-%s-1\n" % slug,
        "bar.sh": FX_BAR, "verdict.txt": word + "\n",
        ".githooks/gate-env.sh": (env if "GOV_GATE_CMD" in env else 'GOV_GATE_CMD="bash bar.sh"\n' + env)},
        "TOOL-%s-1: %s" % (slug, word))
    run_fixture_git(w.a, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    run_fixture_git(w.b, "fetch", "-q", FIXTURE_REMOTE)
    home = w.a / ".git" / di.OUTCOME_DIR
    write_fixture_files(home, {sha: "class: landed-gated\nlanding_prior_tip: %s\nallow: %s\nrun: plant\nbar: default\n" % (
        prior, sha)})
    if record:
        run_deploy(w, w.a, "record", slug, sha)
    return sha


def write_core_plant(w, sha, verdict, published="none", stamped="2026-01-01T00:00:00Z"):
    """A core verdict of `sha` on the hub, as the post-merge script renders one."""
    values = (sha, verdict, published, "planted", "plant-1", "post-merge", "a", stamped)
    w.write_hub_commit("refs/gov/%s/%s" % (di.CORE_NS, sha), "gov-core-verdict %s\n\n%s\n" % (
        sha, "\n".join("%s: %s" % pair for pair in zip(di.CORE_FIELDS, values))))


def write_bar_launcher(w):
    """The post-merge script at this tree's prefix in the clone `a`, where the lander looks for it, a launcher of the real
    one that git does not see."""
    prefix = di.derive_rel_path(KIT.parent, next(d for d in KIT.parents if (d / ".git").exists()))
    write_fixture_files(w.a, {"%s/%s/%s" % (prefix, POST_MERGE.parent.name, POST_MERGE.name):
                              '#!/usr/bin/env bash\nexec bash "%s" "$@"\n' % POST_MERGE.as_posix(),
                              ".git/info/exclude": "/%s/\n" % prefix})


def set_bar_env(w):
    """The environment of a case that runs a bar: the file each run is counted in, and a queue of its own."""
    os.environ.update(FX_BARS=(w.top / "bars").as_posix(), GATE_TURNSTILE_DIR=(w.top / "turnstile").as_posix())


def read_bar_count(w):
    """How many bars ran."""
    bars = w.top / "bars"
    return len(bars.read_text(encoding="utf-8").split()) if bars.is_file() else 0


def check_waited(test, seconds=120):
    """Whether `test()` came true inside `seconds`: a detached bar tells nobody when it is done."""
    until = time.monotonic() + seconds
    while not test():
        if time.monotonic() > until:
            return False
        time.sleep(0.5)
    return True


def read_verdict_rows(w, clone, sha):
    """`(exit, {key: value})` of `read-core-verdict` in `clone`."""
    rc, said = w.run_verb(clone, "read-core-verdict", sha)
    return rc, dict(ln.split("\t", 1) for ln in said.splitlines() if "\t" in ln)


def read_core_fields(w, sha):
    """`(core, patch-key)` of the landing record of `sha`, read from the clone `b`."""
    got = dict(read_record(w, w.b, sha)[2])
    return got.get("core"), got.get("patch-key")


def write_item_holder(w):
    """The case's session holding the fixture build's lease from the clone `a`, bound to its node: who may raise an item."""
    w.write_lease(di.FX_BUILD)
    di.run_runtime_verb(w.a, "session_binding.py", "set", di.FX_SID, "node", "a")


def read_open_items(w):
    """The owner items `core-verdict` the fixture build raised."""
    return di.read_build_items(di.CORE_ITEM, di.FX_BUILD, w.a)


def check_core_record(w):
    """DEPL-dShippedRelease-13 AC1 and AC2, over three bars: the verdict of each landed commit read from the other clone,
    still there after later landings; a publication that failed beside a red, tried again with no bar; a refusal."""
    set_bar_env(w)
    blocked = w.top / "blocked"
    write_fixture_files(w.hub, {"hooks/update": FX_NO_BAR_RED % blocked.as_posix()})
    (w.hub / "hooks/update").chmod(0o755)
    red = write_core_landing(w, "red", record=False)
    blocked.touch()
    w.run_script(w.a, POST_MERGE, red)
    rc, first = read_verdict_rows(w, w.b, red)
    w.check("AC1 and AC2: the other clone reads the verdict and the failed publication apart", rc == 0 and list(first) ==
            list(di.CORE_PRINTED) and (first["verdict"], first["published"]) == ("RED", "failed") and
            first["run_id"].startswith("post-merge-"), first)
    moved = write_core_landing(w, "moved", record=False)
    w.run_script(w.a, POST_MERGE, moved)
    got = read_verdict_rows(w, w.b, moved)
    w.check("AC2: a refused run leaves a record too", got[0] == 0 and got[1].get("verdict") == "REFUSED", got)
    w.check("AC1: a later run leaves the first record as it was", read_verdict_rows(w, w.b, red) == (0, first), first)
    blocked.unlink()
    bars = read_bar_count(w)
    w.run_script(w.a, POST_MERGE, "--publish", red)
    got = read_verdict_rows(w, w.b, red)[1]
    w.check("AC2: --publish reads pushed with no bar run, its run id kept", (got["published"], got["run_id"], bars,
            read_bar_count(w)) == ("pushed", first["run_id"], 2, 2) and w.read_ref("refs/gov/bar-red") == red, (got, bars))
    rc, said = w.run_script(w.a, POST_MERGE, "--publish", run_fixture_git(w.a, "rev-parse", FIXTURE_REMOTE + "/main~2"))
    w.check("S2: a commit with no verdict publishes nothing, exit 2", rc == 2 and "no verdict of" in said, (rc, said))
    line = read_git(w.hub, "rev-list", "--count", "refs/gov/%s/%s" % (di.CORE_NS, red))[1]
    w.check("S1: the second write is one more commit on the ref", line == "2", line)


def check_core_undeclared(w):
    """DEPL-dShippedRelease-13 AC3: `--deploy core` on a tree that declares no post-merge bar starts one, finds it while it
    runs, and reads its green once it ends. A dead remote reads no verdict and never `none`."""
    set_bar_env(w)
    write_bar_launcher(w)
    sha = write_core_landing(w, "wait")
    common = w.a / ".git"
    w.check("no record reads none", read_verdict_rows(w, w.a, sha) == (0, {"verdict": "none"}), "")
    rc, said = run_deploy(w, w.a, "core", di.FX_BUILD, sha)
    start = (common / di.CORE_START).read_text(encoding="utf-8")
    w.check("a run starts and the start record names the commit", rc == 3 and "core — %s · running" % sha[:8] in said and
            "sha\t%s\n" % sha in start, (rc, said, start))
    ran = check_waited(lambda: read_bar_count(w) == 1)
    rc, said = run_deploy(w, w.a, "core", di.FX_BUILD, sha)
    w.check("a second run prints already shows and starts none", ran and rc == 3 and "already shows for %s" % sha[:8] in said
            and (common / di.CORE_START).read_text(encoding="utf-8") == start and read_bar_count(w) == 1, (rc, said))
    (w.top / "bars.go").touch()
    done = check_waited(lambda: (common / di.CORE_DIR / sha).is_file() and not list(common.glob("gate-pm.*")))
    rc, said = run_deploy(w, w.a, "core", di.FX_BUILD, sha)
    w.check("once it ends its green is read onto the landing", done and rc == 0 and read_core_fields(w, sha) == ("green", "-"),
            (done, rc, said))
    run_fixture_git(w.b, "remote", "set-url", FIXTURE_REMOTE, (w.top / "gone.git").as_posix())
    rc, said = w.run_verb(w.b, "read-core-verdict", sha)
    w.check("a dead read is no none", rc == 2 and "dead probe" in said and "none" not in said, (rc, said))


def check_core_routes(w):
    """DEPL-dShippedRelease-13 AC4, AC7, AC8 and AC11: a green, a red and a running bar planted and routed, the red's one
    patch request filed and ratified, and what settles neither."""
    write_item_holder(w)
    green, red = write_core_landing(w), write_core_landing(w, "red")
    write_core_plant(w, green, "GREEN")
    rc, said = run_deploy(w, w.a, "core", di.FX_BUILD, green)
    w.check("AC4: a green sets core green", rc == 0 and read_core_fields(w, green) == ("green", "-"), (rc, said))
    got = w.run_verb(w.b, "core-settled", green)
    w.check("AC8: a green settles", got == (0, "settled · green\n"), got)
    write_core_plant(w, red, "RED", "pushed")
    got = w.run_verb(w.b, "core-settled", red)
    w.check("AC8: a red with no filing is open", got == (1, "open · unfiled\n"), got)
    key = w.run_verb(w.a, "derive-red-key", red)[1].strip()
    runs = [run_deploy(w, w.a, "core", di.FX_BUILD, red) for _n in range(2)]
    w.check("AC4: a red sets core red and the patch's key", [rc for rc, _said in runs] == [0, 0] and
            read_core_fields(w, red) == ("red", key), runs)
    filed = sorted(path.name for path in (w.a / ".git/requests").glob("*.intake"))
    got = di.run_runtime_verb(w.a, "intake.py", "ratifies", key)
    w.check("AC7: two runs filed one request, and it ratifies", filed == [key + ".intake"] and
            got == (0, ["intake — %s · ratifies · landing" % key]), (filed, got))
    got = w.run_verb(w.a, "core", di.FX_TWO, red)
    w.check("S7: another build's landing is refused", got[0] == 2 and "is the build %s's" % di.FX_BUILD in got[1], got)

    def run_file(slug, sha, text):
        return di.run_runtime_verb(w.a, "intake.py", "file", "--origin", "landing", "--build", slug, "--sha", sha, text=text)
    got = run_file(di.FX_BUILD, red, di.RED_TEXT % red)
    w.check("AC11: a second filing for one build and sha is refused", got[0] == 2 and "already filed as %s" % key in got[1][-1],
            got)
    loose = write_core_landing(w, record=False)
    for what, slug, sha, why in (("a landing nobody recorded", di.FX_BUILD, loose, "no landing record names"),
                                 ("a build that did not land it", di.FX_TWO, red, "is the build %s's" % di.FX_BUILD)):
        got = run_file(slug, sha, "a patch for %s" % what)
        other, script = got[1][-1].split()[2], di.resolve_kit_dir("runtime", "intake.py", KIT) / "intake.py"
        p = subprocess.run([sys.executable, str(script), "ratifies", other], cwd=str(w.a), stdin=subprocess.DEVNULL,
                           capture_output=True, encoding="utf-8", errors="replace", timeout=di.WAIT_BOUND_S)
        w.check("AC11: %s does not ratify, and why" % what, p.returncode == 1 and why in p.stderr and
                p.stdout.strip() == "intake — %s · does not ratify · landing" % other, (p.stdout, p.stderr))
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    for started, want, items in ((now, 3, 0), ("2026-01-01T00:00:00Z", 4, 1)):
        write_fixture_files(w.a / ".git", {di.CORE_START: "sha\t%s\nstarted\t%s\n" % (loose, started)})
        rc, said = run_deploy(w, w.a, "core", di.FX_BUILD, loose)
        w.check("AC4: a run begun %s exits %d with %d owner item(s)" % (started, want, items), rc == want and
                (" · running" in said) == (want == 3) and len(read_open_items(w)) == items, (rc, said))
    write_core_plant(w, loose, "GREEN")
    other = w.write_hub_commit("refs/gov/%s/%s" % (di.CORE_NS, loose), read_git(
        w.hub, "log", "-1", "--format=%B", "refs/gov/%s/%s" % (di.CORE_NS, loose))[1].replace(loose, green))
    rc, said = w.run_verb(w.b, "read-core-verdict", loose)
    w.check("S3: a record of another commit is refused", other and rc == 1 and "refused · its sha field names" in said, (rc, said))


def check_core_ci(w):
    """DEPL-dShippedRelease-13 AC5: `GATE_POST_MERGE=ci` over a stub backend, each answer on one landed commit in turn, the
    red last, since it is the answer the record keeps."""
    marker, stub = w.top / "started", w.top / "stub"
    write_bar_launcher(w)
    launcher = next(w.a.rglob(POST_MERGE.name))
    launcher.write_text('#!/usr/bin/env bash\necho "$1" > "%s"\n' % marker.as_posix(), encoding="utf-8", newline="\n")
    write_fixture_files(stub, {"verdict_backends.py": FX_BACKEND, "plant": "no row"})
    sha = write_core_landing(w, "red", env="GATE_POST_MERGE=ci\n")
    real = di.resolve_kit_dir

    def run_core(answer, commit=sha):
        (stub / "plant").write_text(answer, encoding="utf-8")
        rc, said = w.run_verb(w.a, "core", di.FX_BUILD, commit)
        started = check_waited(marker.is_file, 20) if rc == 3 and " · running · " not in said else marker.is_file()
        for path in (marker, *(w.a / ".git").glob("gate-post-merge*.log"), w.a / ".git" / di.CORE_START):
            path.unlink(missing_ok=True)
        return rc, started, said
    with mock.patch.object(di, "resolve_kit_dir", lambda home, anchor, here: stub if anchor == "verdict_backends.py" else
                           real(home, anchor, here)):
        rc, started, said = run_core("no row")
        w.check("with no backend the default refuses, naming the key and the backend", (rc, started) == (2, False) and
                "no remote-ci backend is registered · policy-file.on-missing-expansion: refuse" in said, (rc, said))
        for answer, want in (("HELD · x · no pin", 2), ("DEAD PROBE · x · HTTP 500", 2), ("NONE · x · not completed", 3)):
            rc, started, said = run_core(answer.replace("x", sha[:8]))
            w.check("%s is no green and starts nothing" % answer.partition(" · ")[0], (rc, started) == (want, False) and
                    read_core_fields(w, sha)[0] == "pending", (rc, said))
        rc, started, said = run_core("GREEN · %s · witness claimed: run 7" % sha[:8])
        w.check("a claimed green starts the local run", (rc, started) == (3, True) and read_core_fields(w, sha)[0] == "pending",
                (rc, said))
        run_fixture_git(w.b, "checkout", "-q", "-B", "main", FIXTURE_REMOTE + "/main")
        di.write_fixture_commit(w.b, {".governance/policy.toml": '[policy-file]\non-missing-expansion = "fallback-reported"\n'},
                                "policy")
        run_fixture_git(w.b, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
        rc, started, said = run_core("no row")
        w.check("under fallback-reported the local run starts and says why", (rc, started) == (3, True) and
                "a local run decides · GATE_POST_MERGE is ci" in said, (rc, said))
        rc, started, said = run_core("RED · %s · run 7's bar step concluded failure" % sha[:8])
        got = di.read_core_verdict(sha, w.b)
        w.check("a remote red is published for the hook and recorded", (rc, started) == (0, False) and got[0] == di.RECORDED and
                (got[1]["verdict"], got[1]["source"], got[1]["run_id"]) == ("RED", "remote-ci", "7") and w.read_ref("refs/gov/bar-red") == sha and
                read_core_fields(w, sha)[0] == "red", (rc, said, got))
        later = write_core_landing(w, env="GATE_POST_MERGE=ci\n")
        rc, started, said = run_core("GREEN · %s · witness witnessed: run 8" % later[:8], later)
        w.check("a witnessed green sets core green and clears the red", (rc, started) == (0, False) and
                read_core_fields(w, later)[0] == "green" and not w.read_ref("refs/gov/bar-red"), (rc, said))


def check_core_republish(w):
    """DEPL-dShippedRelease-13 AC6: a publication that failed beside a red, tried once more and no further, its verdict
    routed first; and a refusal run once more after a fetch, by a bar that refuses again."""
    write_item_holder(w)
    write_bar_launcher(w)
    blocked = w.top / "blocked"
    write_fixture_files(w.hub, {"hooks/update": FX_NO_BAR_RED % blocked.as_posix()})
    (w.hub / "hooks/update").chmod(0o755)
    blocked.touch()
    red = write_core_landing(w, "red")
    write_core_plant(w, red, "RED", "failed")
    runs = [run_deploy(w, w.a, "core", di.FX_BUILD, red) for _n in range(2)]
    w.check("the red takes its route whatever its publication", [rc for rc, _said in runs] == [0, 0] and
            read_core_fields(w, red)[0] == "red", runs)
    w.check("the publication is tried once, then one owner item", [said.count("publish FAILED") for _rc, said in runs] == [1, 0]
            and len(read_open_items(w)) == 1, runs)
    blocked.unlink()
    green = write_core_landing(w)
    write_core_plant(w, green, "GREEN", "failed")
    rc, said = run_deploy(w, w.a, "core", di.FX_BUILD, green)
    got = read_verdict_rows(w, w.b, green)[1]
    w.check("a second try that holds raises nothing", rc == 0 and got["published"] != "failed" and got["run_id"] == "plant-1" and
            len(read_open_items(w)) == 1, (rc, said, got))
    refused = write_core_landing(w, env="export GOV_GATE_CMD=x\n")
    write_core_plant(w, refused, "REFUSED")
    rc, said = run_deploy(w, w.a, "core", di.FX_BUILD, refused)
    copy = w.a / ".git" / di.CORE_DIR / refused
    done = check_waited(copy.is_file)
    w.check("a refusal runs once more after a fetch", rc == 3 and "run once more after a fetch" in said and done, (rc, said))
    runs = [run_deploy(w, w.a, "core", di.FX_BUILD, refused) for _n in range(2)]
    w.check("the second refusal sets core refused and raises one item", [rc for rc, _said in runs] == [4, 4] and
            read_core_fields(w, refused)[0] == "refused" and len(read_open_items(w)) == 2 and
            not any("started on" in said for _rc, said in runs), runs)


def check_core_settled_filed(w):
    """DEPL-dShippedRelease-13 AC9: a filed red stays open under an unrelated green on top of it, settles by its own patch's,
    and by an exception that names the landing while `core.exceptions` admits one."""
    red = write_core_landing(w, "red")
    write_core_plant(w, red, "RED", "pushed")
    run_deploy(w, w.a, "core", di.FX_BUILD, red)
    key = di.derive_red_key(red)
    still_open = (1, "open · filed %s\n" % key)
    got = w.run_verb(w.b, "core-settled", red)
    w.check("a filed red not yet patched is open, on a node that filed nothing too", got == still_open, got)
    later = write_core_landing(w, slug=di.FX_TWO)
    write_core_plant(w, later, "GREEN")
    got = w.run_verb(w.b, "core-settled", red)
    w.check("a green on top of it by an unrelated build leaves it open", got == still_open, got)
    claim = "refs/gov/claims/%s" % di.FX_TWO
    w.write_hub_commit(claim, "gov-claim claims/%s\n\nclaimant-key: a:s\nsession: s\ncontent-key: %s\ndisposition: patch\n" % (
        di.FX_TWO, key))
    got = w.run_verb(w.b, "core-settled", red)
    w.check("the same green settles it once that build is its patch", got == (0, "settled · patch-green %s\n" % later), got)
    write_core_plant(w, later, "RED", "kept")
    got = w.run_verb(w.b, "core-settled", red)
    w.check("a patch that landed red does not", got == still_open, got)
    di.read_memory_tree("build_records.py")
    import build_records
    path = build_records.write_exception(w.a, di.FX_BUILD, "TOOL-%s-1" % di.FX_BUILD, "principle.p16", di.EXCUSED % red,
                                         "the fixture's own")
    run_fixture_git(w.a, "add", "-A")
    got = w.run_verb(w.a, "core-settled", red)
    w.check("an exception on this landing settles it", got == (0, "settled · excepted %s\n" % pathlib.Path(path).stem), (got, path))
    run_fixture_git(w.b, "checkout", "-q", "-B", "main", FIXTURE_REMOTE + "/main")
    di.write_fixture_commit(w.b, {".governance/policy.toml": '[core]\nexceptions = "none"\n'}, "policy")
    run_fixture_git(w.b, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    run_fixture_git(w.a, "fetch", "-q", FIXTURE_REMOTE)
    got = w.run_verb(w.a, "core-settled", red)
    w.check("and does not under core.exceptions none", got == still_open, got)


def check_core_unplanted(w):
    """DEPL-dShippedRelease-53: `deploy.core`, then `deploy.record`, then `read-landing`, over landings nobody recorded, so
    the record's own write is what copies the verdict: a green, a red, and what neither files nor judges."""
    write_item_holder(w)
    green, red = (write_core_landing(w, word, record=False) for word in ("green", "red"))
    ref = "%s/%s" % (di.LANDING_NS, green)
    got = di.derive_core_fields(green, w.a)
    w.check("S1: no verdict leaves both fields unset", got == {"core": "pending", "patch-key": "-"}, got)
    rc, said = run_deploy(w, w.a, "field", green, "core", "green")
    w.check("AC3: a field of no record is absent, exit 1, and the ref stays absent", (rc, w.read_ref(ref)) == (1, "") and
            said.splitlines()[-1] == "landing — %s · absent" % green[:8], (rc, said))

    def run_walk(sha):
        ran = [run_deploy(w, w.a, *argv) for argv in (("core", di.FX_BUILD, sha), ("record", di.FX_BUILD, sha))]
        return [rc for rc, _said in ran], ran[0][1].splitlines()[-1], read_core_fields(w, sha)
    write_core_plant(w, green, "GREEN")
    got = run_walk(green)
    w.check("AC1: a green read before the record is on it once written", got == (
        [0, 0], "core — %s · green · record pending" % green[:8], ("green", "-")), got)
    write_core_plant(w, red, "RED", "pushed")
    run_deploy(w, w.a, "record", di.FX_BUILD, red)
    got = read_core_fields(w, red), w.run_verb(w.a, "core-settled", red)
    w.check("a red nobody filed is recorded red with no key, and stays unfiled", got == (("red", "-"), (1, "open · unfiled\n")),
            got)
    run_fixture_git(w.hub, "update-ref", "-d", "%s/%s" % (di.LANDING_NS, red))
    key, got = di.derive_red_key(red), run_walk(red)
    w.check("AC2: a red read before the record is on it with the key of its patch", got == (
        [0, 0], "core — %s · red · patch %s · record pending" % (red[:8], key), ("red", key)), got)
    got = di.run_runtime_verb(w.a, "intake.py", "ratifies", key)
    w.check("AC2: and that patch ratifies", got == (0, ["intake — %s · ratifies · landing" % key]), got)
    run_fixture_git(w.hub, "update-ref", "-d", ref)
    write_core_plant(w, green, "REFUSED")
    di.resolve_core_mark(green, "rerun", w.a).write_text("an earlier refusal", encoding="utf-8")
    rc, said = run_deploy(w, w.a, "core", di.FX_BUILD, green)
    w.check("S3: a second refusal before the record takes its own route", rc == 4 and len(read_open_items(w)) == 1 and
            "core — %s · refused · twice · planted · record pending" % green[:8] in said, (rc, said))
    got = di.derive_core_fields(green, w.a)
    w.check("S1: a refusal is copied as refused", got == {"core": "refused", "patch-key": "-"}, got)
    with mock.patch.object(di, "run_queue_driver", lambda *_args: (1, ["Traceback: planted"])):
        got = di.write_core_fields(green, {"core": "green"}, {}, w.a)
    w.check("S3: a setter that crashed is no absent record", got == di.NOT_RECORDED, got)


#: Each case: its text, its check and the world it takes.
CASES = {
    "landing-written": ("a landing recorded in one clone, read in the other", check_landing_written, {}),
    "landing-idempotent": ("one landing recorded twice, and commits that are no landing", check_landing_idempotent, {}),
    "landing-takeover": ("a landing recorded from the clone that never landed it", check_landing_takeover, {}),
    "landing-forged": ("records any push grant could write", check_landing_forged, {}),
    "landing-field-race": ("fields of one record written at once", check_landing_field_race, {}),
    "landing-field-guard": ("fields no item may set and values no field may hold", check_landing_field_guard, {}),
    "landing-dark": ("RUN_CLAIMS off", check_landing_dark, {"claims": "off"}),
    "engine-spec-run-land": ("a spec run landed past a held parent, ahead of its flip and after it", check_spec_run_land,
                             {"parent": di.FX_PARENT}),
    "engine-spec-run-reentry": ("a spec run queued ahead of its flip and again after it", check_spec_run_reentry,
                                {"parent": di.FX_PARENT}),
    "engine-land-direct": ("a queued build landed by the lander typed by hand", check_land_direct, {}),
    "engine-queue-exit-fails": ("a landing whose exit row cannot be written", check_exit_fails, {}),
    "engine-two-runs-queue": ("a spec run landed, then its build run, one build queued behind them", check_two_runs,
                              {"rows": ("DEFERRED", "DEFERRED")}),
    "distill-unarmed": ("the distill check with no decision rows to join", check_distill_unarmed, {}),
    "distill-empty-join": ("a distill field that claims rows nobody joined", check_distill_empty_join, {}),
    "distill-idempotent": ("the distill check run three times", check_distill_idempotent, {}),
    "distill-no-reader": ("the decision rows' stand-in gone, and no reader of them", check_distill_no_reader, {}),
    "core-record": ("three landed commits run through a stub bar, one publication refused", check_core_record, {}),
    "core-undeclared": ("the core item on a tree that declares no post-merge bar", check_core_undeclared, {}),
    "core-routes": ("a green, a red and a running bar planted", check_core_routes, {}),
    "core-ci": ("GATE_POST_MERGE=ci over a stub backend", check_core_ci, {}),
    "core-republish": ("a failed publication and a refused bar planted", check_core_republish, {}),
    "core-walk-unplanted": ("the core item run before its landing has a record, then the record", check_core_unplanted, {}),
    "core-settled-filed": ("a filed red under later landings and an exception", check_core_settled_filed, {}),
}


def run_case(case):
    """The case over a scratch world -> 0 held, 1 missed; an exception is a miss, its trace printed."""
    text, check, world = CASES[case]
    try:
        with build_scratch_dir("dl-") as top:
            return di.run_landing_plant(pathlib.Path(top), case, text, check, world)
    except Exception:   # one broken case must not hide the ones after it
        traceback.print_exc(file=sys.stdout)
        print("deploy: fixture · %s · MISSED · it raised" % case)
        return 1


def run_case_child(case):
    """`(missed, its lines)` of the case run by `--case` in a process of its own, its temp directory one that no other
    case sees and that goes with it. A run past `CASE_BOUND_S` is cut off with every process it started, and it and a run
    that ends without its closing line, whatever its exit, gain a line that names the miss."""
    with build_scratch_dir("df-") as top:
        env = {**os.environ, **dict.fromkeys(("TMPDIR", "TEMP", "TMP"), pathlib.Path(top).as_posix())}
        try:
            status, said, _err = run_bounded([sys.executable, str(pathlib.Path(__file__).absolute()), "--case", case], None,
                                             CASE_BOUND_S, env=env, merge=True)
        except OSError as e:
            status, said = "did not start: %s" % e, ""
    if status == 0 and "deploy: fixture · %s · held\n" % case in said:
        return False, said
    if status == 1 and "deploy: fixture · %s · MISSED · " % case in said:
        return True, said
    why = "cut off past its %d s bound" % CASE_BOUND_S if status == "TIMEOUT" else "exit %s with no closing line" % status
    return True, "%s\ndeploy: fixture · %s · MISSED · %s\n" % (said.rstrip("\n"), case, why)


def run_every_case():
    """Every case of `CASES` through `run_case_child`, `CASE_JOBS` at once, each case's lines printed whole and in the
    order declared, then the count -> 1 where one missed, else 0."""
    missed = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=CASE_JOBS) as pool:
        for case, (miss, said) in zip(CASES, pool.map(run_case_child, CASES)):
            print(said, end="", flush=True)
            missed += [case] if miss else []
    print("deploy-fixture: %d case(s) · %d missed%s" % (len(CASES), len(missed), (": " + " ".join(missed)) if missed else ""))
    return 1 if missed else 0


def main(argv):
    """The command line: one case or every one -> the exit."""
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    ap = argparse.ArgumentParser(prog="deploy_fixture.py", description=__doc__.split("\n\n")[0])
    how = ap.add_mutually_exclusive_group(required=True)
    how.add_argument("--all", action="store_true", help="run every case")
    how.add_argument("--case", choices=list(CASES))
    args = ap.parse_args(argv)
    return run_case(args.case) if args.case else run_every_case()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
