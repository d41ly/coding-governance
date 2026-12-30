#!/usr/bin/env python3
"""deploy_fixture.py — the core Deploy cases: the landing record written, taken over, forged, raced and dark
(DEPL-dShippedRelease-1), a spec run landed past an unbuilt parent (DEPL-dShippedRelease-82), a landed build out of the
landing queue (DEPL-dShippedRelease-93), the distill check that measured nothing (DEPL-dShippedRelease-2), and the full
bar's verdict on a landed commit, written, read, routed and settled (DEPL-dShippedRelease-13) and read before its landing has
a record (DEPL-dShippedRelease-53), and the walk over the items around a landing, to the build's close
(DEPL-dShippedRelease-4) and past a bar that still runs (DEPL-dShippedRelease-56), and the documented order, which lands
through the queue, with the recommendation a walk records once (DEPL-dShippedRelease-58), and a landing of records alone,
which takes the turn and skips the queue's order (DEPL-dShippedRelease-59) with the card's snapshot in it
(DEPL-dShippedRelease-92), or comes after its build's lease is over (DEPL-dShippedRelease-68), and a landing that carries
units forward, which hands its lease to the next run, with a draw on a closed build's (DEPL-dShippedRelease-69), its late close
landed past the lease it handed over (DEPL-dShippedRelease-94) and past the next run that holds it (DEPL-dShippedRelease-95), and the review of a landing, placed, fired, disposed and holding the close (DEPL-dShippedRelease-14), its range from the tip the lander
recorded (DEPL-dShippedRelease-51) or from the one the graph answers where no record is (DEPL-dShippedRelease-52), its walk
run again after the disposal (DEPL-dShippedRelease-60), its field forged
(DEPL-dShippedRelease-73), by a report out of its build's folder too (DEPL-dShippedRelease-83), by one with no verdict of the closed set
(DEPL-dShippedRelease-84), by a count that is not its report's (DEPL-dShippedRelease-85) and by another landing's report
(DEPL-dShippedRelease-90) or one that is bound to nothing or states a range nobody can compare (DEPL-dShippedRelease-112), its
report read through the review harness kit's own parser or where no such kit is
(DEPL-dShippedRelease-116), its table held to the count the harness's own line states (DEPL-dShippedRelease-117), to a verdict on
each finding it lists (DEPL-dShippedRelease-118) and to a row at all, a confirmed one where the review found something
(DEPL-dShippedRelease-136), and that field
before any review was fired (DEPL-dShippedRelease-79), walked from there for the first
time (DEPL-dShippedRelease-80) by the walk itself, to its close or held ahead of the notice (DEPL-dShippedRelease-108), and the
record of a review that found nothing, whose harness returns no report (DEPL-dShippedRelease-113), walked from that return to
its close, and from the return of a review that deferred nowhere (DEPL-dShippedRelease-114), nor from one that counts a finding or
reviewed no diff (DEPL-dShippedRelease-135), and the return of a review that ran in another tree and names its report by its absolute
path there (DEPL-dShippedRelease-133), and the record of a review nobody could finish, written from a person's reason (DEPL-dShippedRelease-130), and a landing whose
build closes once its release ended, its wait, its ceiling, its owner's answers and its close (DEPL-dShippedRelease-5), and the
one budget a build shares with every patch after it, drawn on at once from two clones, by a chain of patches and by a release's
retry, the one patch of a red however many file it, and the third answer to keep waiting (DEPL-dShippedRelease-30), each
over a scratch world of its own. Every review report that a case plants is `render_review_report`'s, whose opening is the one the
review harness orders (DEPL-dShippedRelease-111), and one that is wrong on purpose is that text with one thing altered.

    python deploy_fixture.py --all
    python deploy_fixture.py --case <name>

A case builds a bare remote and two clones of it, `deploy_items.py`'s `LandingWorld`, and drives this tree's own driver,
lander and reader in them, one line per check. The exit is 0 where every check of every case held, else 1; a case that
raises is a miss and the next case runs. `--all` runs `CASE_JOBS` cases at once (DEPL-dShippedRelease-153), each in a
process, an environment and a temp directory of its own, prints each case's lines whole and in the order of `CASES`, and
ends on `deploy-fixture: <n> case(s) · <m> missed`. A case that passes `CASE_BOUND_S`, or ends without its closing line,
is a miss by name. `--case` takes the names of `CASE_NAMES` too, each a criterion held in another case's world.

A case's time goes to the calls it makes of the driver, the lander and the kits they reach, each a tree of processes, and
hardly any to its world. So a case that only reads or moves a landing record has it planted on the hub by
`write_landing_plant`, and `landing-written` holds that text equal to the one the driver writes. And an item that the driver
passes whole to `deploy_items.py` is asked through the driver once in a case, its other answers read by `w.run_verb` in the
case's own process.

WHAT IT DOES NOT CHECK: a remote other than a local bare repository, so no slow or refusing host; the record door's scan,
which the memory-tree kit's own fixture drives; the default branch's bar, the clones' hook being a stub and the bar on a
landed commit one script of the case's; a real remote CI, whose backend the `core-ci` case stubs; that the review harness still
returns the keys `render_clean_return` plants, which only a run of it shows, but for the words `engine-walk` reads out of its
script; and that the opening `render_review_report` writes is still the one the harness's prompt orders, which is prose an agent
reads: a prompt that moves it turns no case red, and no other leg compares the two; a release that ran, whose end the cases of
DEPL-dShippedRelease-5 plant; and an owner's terminal, which `keep-waiting-third` stands in for past the refusal of none.
"""
import argparse
import concurrent.futures
import contextlib
import io
import json
import os
import pathlib
import re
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
#: How many cases `--all` runs at once, and the seconds one may take before it is cut off and read as a miss. That many end
#: about when the longest case does, so more would only take memory: the processes of one case hold 479 MB at their peak
#: (PINNED, node d, 2026-12-27), and the cases together stay under a quarter of a host's memory.
CASE_JOBS, CASE_BOUND_S = 6, 950
#: The guide that states the order of a landing, as the unattended kit ships it.
GUIDE = DRIVER.with_name("VERBS.template.md")
FX_UNITS = "TOOL-fixture-1 TOOL-fixture-2"
FX_RUN = "memory/builds/%s/RUN.md" % di.FX_BUILD
#: The session of the build run that takes a spec run's lease over, another than the world's own.
FX_SID_NEXT = "00000000-0000-4000-8000-000000000093"
#: One `--deploy field` call each push of which waits for another clone's whole call, while that one has a value left to write, so the
#: two overlap by construction and this one loses its compare-and-swap once for each value: `$2` the log of its pushes, `$3` the
#: other clone, `$4` the driver, `$5` the sha, `$6` and `$7` this one's key and value, `$8` the other's key and `$9` on its values.
FX_BEATEN = r'''load_driver_conf || exit 2
eval "$(declare -f write_gov_ref | sed '1s/^write_gov_ref/write_gov_ref_held/')"
MARK=$2 OTHER=$3 DRIVE=$4 SHA=$5 MINE=$6 WANT=$7 KEY=$8; shift 8; VALUES=("$@")
write_gov_ref() {
  local n
  echo push >> "$MARK"; n=$(grep -c . "$MARK")
  [ "$n" -gt "${#VALUES[@]}" ] || ( cd "$OTHER" && bash "$DRIVE" --deploy field "$SHA" "$KEY" "${VALUES[n-1]}" )
  write_gov_ref_held "$@"
}
( main --deploy field "$SHA" "$MINE" "$WANT" )
'''
#: The setter of the core item, `$2` to `$4` its sha, key and value, beaten to each of its three pushes: the log, the other clone and
#: the driver go in it.
FX_OUTRUN = 'set -- "$1" "%s" "%s" "%s" "$2" "$3" "$4" distill first second third\n' + FX_BEATEN
#: The loop kit's program as the driver runs it, with one thing about it changed.
FX_PROGRAM = '''import sys
sys.dont_write_bytecode = True
sys.path.insert(0, %r)
import deploy_items as di
%s
sys.exit(di.main(sys.argv[1:]))
'''
#: A kit's script as a clone runs it, this tree's own by its path: its folder, then the script twice.
FX_LAUNCH = "import runpy, sys\nsys.path.insert(0, %r)\nsys.argv[0] = %r\nrunpy.run_path(%r, run_name='__main__')\n"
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

#: A lander that writes each call into the file beside it and exits as another says, and what `--deploy unlease` runs, under it:
#: `$2` the lander, `$3` the build, `$4` the landed sha.
FX_LANDER = """#!/usr/bin/env bash
echo "$*" >> "$0.log"
[ "$1" = --release ] || exit "$(<"$0.rc")"
"""
FX_UNLEASE = r'''load_driver_conf || exit 2
export GOV_DOOR_VERB=deploy.unlease
LANDER="bash $2"
run_unlease "$3" --as landed "$4"
'''
#: The same closer killed once the lease is handed over and before the epoch of that is written: `$2` the build, `$3` the sha.
FX_UNLEASE_KILLED = r'''load_driver_conf || exit 2
export GOV_DOOR_VERB=deploy.unlease
write_handover_epoch() { echo killed; exit 9; }
run_unlease "$2" --as landed "$3"
'''
#: A late close whose lander is a plant: `$2` the act that exits `$3`, any other exiting 0, each call and the directory it was
#: made in a line of the file `$4`; `$5` the build and `$6` the landed sha.
FX_LATE_HELD = r'''load_driver_conf || exit 2
export GOV_DOOR_VERB=deploy.close
ACT=$2 CODE=$3 LOG=$4
run_planted() { echo "$* · $PWD" >> "$LOG"; [ "$1" != "$ACT" ] || return "$CODE"; }
LANDER=run_planted
run_deploy_verb close "$5" "$6"
'''
#: What a late close meets at the path it would make, `$2` the build, `$3` the landed sha and `$4` the tip of main: a
#: directory that is nobody's leftover, one whose git dir `$5` is another clone's and gone, then a branch of its name with no
#: worktree, then another close of the build in progress. Between them the function alone, over a relative git dir that is a
#: live worktree's and one of this clone's that is gone.
FX_LATE_REFUSED = r'''load_driver_conf || exit 2
LANDER=run_planted; run_planted() { echo "the lander ran"; }
d=$(git rev-parse --path-format=absolute --git-common-dir)/gov/close-wake
mkdir -p "$d/$2"; echo kept > "$d/$2/file"
run_late_records_landing "$2" "$3"; echo "exit $? · $(<"$d/$2/file")"
mkdir -p "$d/$2"; echo kept > "$d/$2/file"; printf 'gitdir: %s\n' "$5" > "$d/$2/.git"
run_late_records_landing "$2" "$3"; echo "exit $? · $(cat "$d/$2/file" "$d/$2/.git" 2>&1 | tr '\n' ' ')"
mkdir -p "$d/$2"; said=""
for g in ../../../worktrees/other "${d%/gov/close-wake}/worktrees/gone"; do
  printf 'gitdir: %s\n' "$g" > "$d/$2/.git"; check_wake_leftover "$d/$2" "records/$2"; said="$said $?"
done
echo "exit of the function alone$said"; rm -rf "$d/$2"
git branch -q "records/$2" "$4"
run_late_records_landing "$2" "$3"; echo "exit $? · $(git rev-parse "records/$2")"; git branch -q -D "records/$2"
write_dir_lock "$d/$2.lock" fx 600 fx; write_dir_lock_pid "$d/$2.lock" close "$BASHPID"
run_late_records_landing "$2" "$3"; echo "exit $? · $(<"$d/$2.lock/owner")"; remove_dir_lock "$d/$2.lock" fx
'''
#: The acts of `check_lease_draw` in one driver process, since the load of the driver costs more than an act: `$2` the hub,
#: `$3` and `$4` two closed builds, `$5` a live one, `$6` another session, `$7` a draw's row, `$8` a planted tombstone and `$9`
#: a planted live lease. Each act prints its label, its lines, then its exit and the commit its lease then names. BEAT is the
#: commit another writer puts on that lease once the act has read it and before its push.
FX_LEASE_ACTS = r'''load_driver_conf || exit 2
eval "$(declare -f write_gov_ref | sed '1s/^write_gov_ref/write_gov_ref_held/')"
HUB=$2 ONE=$3 TWO=$4 LIVE=$5 ROW=$7 TOMB=$8 HELD=$9 BEAT=""
write_gov_ref() { [ -z "$BEAT" ] || git --git-dir="$HUB" update-ref "$1" "$BEAT"; write_gov_ref_held "$@"; }
set_lease() { git --git-dir="$HUB" update-ref ${2:+"refs/gov/leases/$1/build"} ${2:--d "refs/gov/leases/$1/build"}; }
run_act() { # label · --lease's own words
  local rc label=$1; shift
  echo "== $label"; ( main --lease "$@" ) 2>/dev/null; rc=$?
  echo "exit $rc $(git --git-dir="$HUB" rev-parse -q --verify "refs/gov/leases/$3/build" || echo -)"
}
run_act live acquire build "$LIVE" --for draw
run_act no-root acquire build tNone --for draw
run_act minted acquire build "$ONE" --for draw
run_act minted-status status build "$ONE"
( export CLAUDE_CODE_SESSION_ID=$6; run_act minted-other acquire build "$ONE" )
run_act minted-draw draw build "$ONE" --row "$ROW"
run_act legacy acquire build "$TWO" --for draw
set_lease "$ONE" "$TOMB"
run_act hold acquire build "$ONE" --for draw
( export CLAUDE_CODE_SESSION_ID=$6; run_act other draw build "$ONE" --row "$ROW" )
run_act short-row draw build "$ONE" --row "draw · patch:tPatch · 1/4"
run_act two-lines draw build "$ONE" --row "$ROW"$'\n'"status: live"
run_act drawn draw build "$ONE" --row "$ROW"
run_act drawn-status status build "$ONE"
set_lease "$ONE"
BEAT=$TOMB; run_act lost-hold acquire build "$ONE" --for draw; BEAT=""
set_lease "$ONE"
run_act feed acquire build "$ONE" --for draw
BEAT=$TOMB; run_act lost-draw draw build "$ONE" --row "$ROW"; BEAT=""
set_lease "$TWO" "$HELD"
run_act no-hold draw build "$TWO" --row "$ROW"
'''
#: A draw by the loop kit's `budget.py` in a process of its own, `argv` the file it writes each lease act and its answer to, the
#: file it waits for between taking the root's lease and drawing on it, `-` for none, then the module's own words.
FX_WATCHED_DRAW = """import pathlib, sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, %r)
import budget
import deploy_items as di
log, go, run_held = pathlib.Path(sys.argv[1]), sys.argv[2], di.run_root_lease
def run_watched(root, act, *rest):
    until = time.monotonic() + 300
    while act == "draw" and go != "-" and not pathlib.Path(go).exists() and time.monotonic() < until:
        time.sleep(0.1)
    rc, said = run_held(root, act, *rest)
    with log.open("a", encoding="utf-8", newline="\\n") as fh:
        fh.write("%%s %%d %%s\\n" %% (act, rc, said))
    return rc, said
di.run_root_lease = run_watched
sys.exit(budget.main(sys.argv[3:]))
"""
#: The driver's own draw, as its `--review` and its `--dispatch` make it: `$2` the build, `$3` the cause and `$4` the item.
FX_DRIVER_DRAW = r"""load_driver_conf || exit 2
run_budget_draw "$2" "$3" "$4"; echo "exit $_bd_rc · $_bd_why"
"""
#: What `--trigger` answers for each subject from `$3` on, on the run of the build `$2`, in one driver process: its lines, then
#: its exit and the subject.
FX_TRIGGERS = r'''load_driver_conf || exit 2
slug=$2; shift 2
for subject in "$@"; do ( main --trigger "$slug" --subject "$subject" --cause owed ) 2>&1; echo "exit $? · $subject"; done
'''
#: What the driver's `--trigger` prints of a review it fired, by the cause this fixture gives one.
FX_FIRED = '"trigger": "owed"'
#: What stands before the driver's own call in `TRIGGER_REVIEW_SH`, so that its `--trigger` fires nothing and exits 1, by the
#: driver's own `fail`, since `main` exits on what that left and not on the verb's return.
FX_NO_TRIGGER = 'run_trigger() { fail 37 "planted: no review of $2 for $3"; return 1; } && main --trigger'
#: A landing record's `review` that lets a build close, for a case whose subject is another term, and the policy file under
#: which every landing's review is owed.
FX_HANDED = {"handover-epoch": "1"}   # and the hand-over a landing of the first holder of a lease leaves on it
FX_REVIEWED, FX_OWED = "not-placed · review.deploy=opt-in", {".governance/policy.toml": '[review]\ndeploy = "owed"\n'}
#: `--lease released` asked in one driver process at each epoch from `$3` on, of the build `$2`: its line, then its exit.
FX_RELEASED = r'''load_driver_conf || exit 2
slug=$2; shift 2
for epoch in "$@"; do ( main --lease released build "$slug" "$epoch" ) 2>/dev/null; echo "exit $?"; done
'''
#: The table of findings a review report ends on, its title and its columns as the harness's `renderAppendix` spells them, and the
#: line above that title as its `renderShapeLine` does, for a report of three findings, two of them confirmed.
FX_APPENDIX = "## Appendix — every finding"
FX_COLUMNS = ("id", "lens", "ref", "severity", "skepticSeverity", "verdict", "reason", "fixVerdict", "classes", "disposition")
FX_SHAPE = ("review-shape kind=diff-review round=1 intensity=full at=synth raw=3 confirmed=2 refuted=1 merged=0 unverified=0 "
            "blocker=0 high=0 medium=0 low=2 agents=3 out-tokens=9 trigger=owed shape=- efforts=- role-sha=-")
#: What a close says to land by, over the staged run record `$3` of the build `$2` and in one driver process: with the claims on,
#: which commits it, then with them off, and with them on where no loop kit resolves.
FX_CLOSE_LINES = r'''load_driver_conf || exit 2
write_close_commit "$2" "$3"
RUN_CLAIMS=off; write_close_commit "$2" "$3"
RUN_CLAIMS=on; resolve_position_engine() { return 1; }; write_close_commit "$2" "$3"
'''
#: The records landing alone, `$2` the build and `$3` the landed sha.
FX_RECORDS = '( load_driver_conf && run_records_landing "$2" "$3" )'


def write_run_commit(w, base=None):
    """The run branch of the fixture build in the clone `a`, holding a run record that froze its units, and that names the branch
    and its `base` where one is given, as an authorization needs -> the commit."""
    branch = "branch/%s-run" % di.FX_BUILD
    run_fixture_git(w.a, "checkout", "-q", "-B", branch, FIXTURE_REMOTE + "/main")
    return di.write_fixture_commit(w.a, {FX_RUN: di.render_fixture_run(di.FX_BUILD, "LANDING", base) + (
        "branch-ref: refs/heads/%s\n" % branch if base else "") + "units-at-landing: %s\n" % FX_UNITS}, "TOOL-%s-1: work" % di.FX_BUILD)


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


def write_landing_plant(w, sha, slug=di.FX_BUILD, units=FX_UNITS, **fields):
    """The landing record of `sha` put on the hub as `--deploy record` leaves it on the node that landed it, `fields` set in
    it, for a case whose subject is what reads or moves the record and not its writer -> the ref. Its `record-epoch` is that of
    a build's first lease. `check_landing_written` holds its text equal to the one that verb writes."""
    ref = "%s/%s" % (di.LANDING_NS, sha)
    w.write_hub_commit(ref, di.render_landing_body({
        "sha": sha, "builds": slug, "units": units, "outcome": "landed-gated", "pre-push": "plant", "closes": "at-landing",
        **di.LANDING_UNSET, "record-epoch": "1", **fields}))
    return ref


def read_record(w, clone, sha):
    """`(exit, output, fields)` of `read-landing` in `clone`, the fields in the order printed."""
    rc, said = w.run_verb(clone, "read-landing", sha)
    return rc, said, [tuple(ln.split("\t", 1)) for ln in said.splitlines() if "\t" in ln]


def read_documented_order():
    """The commands of a landing in the order `GUIDE` states them, as it spells each."""
    stated = GUIDE.read_text(encoding="utf-8").partition("**The order, where ")[2].partition(":**")[2].partition("`.")[0]
    return re.findall(r"`([^`]+)`", stated + "`")


def check_landing_written(w):
    """AC1: a landing made by this tree's lander, recorded in one clone and read in the other. DEPL-dShippedRelease-58 AC2: it
    is landed by the command the documented order names between the close and `--landed`, and the queue holds its entry. The
    walk before it runs no landing review, and the one after it is the first to (DEPL-dShippedRelease-80 and
    DEPL-dShippedRelease-108)."""
    import breakpoints
    steps = read_documented_order()
    w.check("DEPL-dShippedRelease-58 AC2: the documented order lands through the deploy item", steps == [
        "--prepare", "--deploy run <slug> --to-land", "--close <slug>", "--deploy land <slug>", "--landed <slug>",
        "--deploy run <slug>"], steps)
    prior = write_engine_world(w, "in-place")
    write_run_commit(w, prior)
    w.run_push_main(w.a, "--prepare", "--slug", di.FX_BUILD)
    write_green_tree(w.a)
    rc, said = run_deploy(w, w.a, *(steps[1:2] or [""])[0].replace("<slug>", di.FX_BUILD).split()[1:])
    ran = [ln.removeprefix("deploy — ") for ln in said.splitlines() if ln.startswith("deploy — ")]
    w.check("DEPL-dShippedRelease-108 AC3: the walk up to the landing ends there and calls no review verb, with no landing to read", (rc,
            ran) == (0, ["item.deploy.current", "item.deploy.mandate", "item.deploy.parents", "%s · walked to the landing" % di.FX_BUILD])
            and "review" not in said, (rc, ran, said[-600:]))
    ahead = {"deploy": ("the review, staged ahead of the landing", None, "item.deploy.parents")}
    with mock.patch.dict(breakpoints.STAGE_REVIEWS, ahead):
        rc = di.run_deploy_items(di.FX_BUILD, read_git(w.a, "rev-parse", "HEAD")[1], w.a, before=di.LAND_ITEM, after=di.MANDATE_ITEM)
    w.check("DEPL-dShippedRelease-138 AC9: with that step staged ahead of the landing the same walk stops on it, the record absent, exit 1", rc ==
            di.LANDING_EXITS[di.ABSENT] == 1, rc)
    sha, tree = (read_git(w.a, "rev-parse", name)[1] for name in ("HEAD", "HEAD^{tree}"))
    step = (steps[3:4] or [""])[0].replace("<slug>", di.FX_BUILD).split()
    lander = step[:1] == ["LANDER"]
    landed = w.run_script(w.a, KIT.parent / di.LANDER if lander else DRIVER, *step[lander:])[0]
    chain = [[row.get(key) for key in ("slug", "tree", "exit")] for row in read_queue_chain(w)]
    w.check("DEPL-dShippedRelease-58 AC2: the queue ref holds the build's entry, then its exit", w.read_ref(di.FX_MAIN) == sha and
            chain == [[di.FX_BUILD, tree, None], [di.FX_BUILD, tree, "yes"]], (landed, chain))
    rc, said = run_deploy(w, w.a, "record", di.FX_BUILD, sha)
    w.check("the record is written, the tip before it named", (landed, rc) == (0, 0) and
            "landing — %s · recorded · from %s" % (sha[:8], prior[:8]) in said, said.strip()[-200:])
    rc, printed, rows = read_record(w, w.b, sha)
    want = dict(zip(di.LANDING_FIELDS, (sha, di.FX_BUILD, FX_UNITS, "landed-gated", "plant", "pending", "-", "at-landing",
                                        "pending", "unfired", "-", "-", "1")))
    w.check("the other clone prints every field in order", rc == 0 and rows == list(want.items()), (rc, rows))
    w.check("DEPL-dShippedRelease-79 AC1: a record no item has touched says that no review was fired, and its other verdicts are "
            "pending", rc == 0 and {"review\tunfired", "distill\tpending", "core\tpending"} <= set(printed.splitlines()), printed)
    stood = w.read_ref("%s/%s" % (di.LANDING_NS, sha))
    wrote = read_git(w.hub, "log", "-1", "--format=%B", stood)[1]
    planted = read_git(w.hub, "log", "-1", "--format=%B", write_landing_plant(w, sha))[1]
    w.check("the record the other cases plant is the one it writes", planted == wrote != "", (wrote, planted))
    run_fixture_git(w.hub, "update-ref", "%s/%s" % (di.LANDING_NS, sha), stood)
    check_review_first_walk(w, sha)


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
        w.check("DEPL-dShippedRelease-123 S2: %s, a build with no lease leaves no epoch" % where, got.get("record-epoch") == "-", got)
    check_no_lease(w, sha)
    check_carry_unread(w)


def check_no_lease(w, sha):
    """DEPL-dShippedRelease-138 AC2 over that record of the landing of `sha`, whose build has no lease on the remote: the close asks the
    leases, and a hand-over that a push grant wrote over its `-` is forged. Then a lease nobody can read: the first record of the
    landing is not written over it, and one that stands is found ahead of that read. With the whole remote gone the record itself is
    unread, so that walk ends as any other dead read does."""
    ref, lease = "%s/%s" % (di.LANDING_NS, sha), "refs/gov/leases/%s/build" % di.FX_BUILD
    got = w.run_verb(w.b, "close", di.FX_BUILD, sha)
    w.check("DEPL-dShippedRelease-138 AC2: with no lease the close is held by the leases, and calls nothing forged", got == (
        3, "close — %s · held · check_unleased · no build lease\n" % di.FX_BUILD), got)
    stood = w.read_ref(ref)
    write_landing_plant(w, sha, **{"handover-epoch": "3", "record-epoch": "-"})
    with mock.patch.object(di, "test_carry_forward_landing", lambda *_args: True):
        got = w.run_verb(w.b, "close", di.FX_BUILD, sha)
    w.check("DEPL-dShippedRelease-138 AC2: a hand-over planted over that bound is forged", got == (3, "close — %s · held · check_unleased · "
            "forged · handover-epoch · 3 is above the lease's epoch -\n" % di.FX_BUILD), got)
    w.write_hub_commit(lease, "no lease at all\n")
    run_fixture_git(w.hub, "update-ref", "-d", ref)
    rc, said = run_deploy(w, w.b, "record", di.FX_BUILD, sha)
    w.check("DEPL-dShippedRelease-138 AC2: over a lease that does not read a first record is exit 2 and not written", rc == 2 and
            "the build lease of %s does not read" % di.FX_BUILD in said and not w.read_ref(ref), (rc, said))
    run_fixture_git(w.hub, "update-ref", ref, stood)
    rc, said = run_deploy(w, w.b, "record", di.FX_BUILD, sha)
    w.check("DEPL-dShippedRelease-138 AC2: and one that stands is found, exit 0, with that lease as it is", rc == 0 and
            "landing — %s · already recorded\n" % sha[:8] in said and w.read_ref(ref) == stood, (rc, said))
    whole = run_fixture_git(w.b, "remote", "get-url", FIXTURE_REMOTE)
    run_fixture_git(w.b, "remote", "set-url", FIXTURE_REMOTE, (w.top / "gone.git").as_posix())
    rc, said = run_deploy(w, w.b, "record", di.FX_BUILD, sha)
    run_fixture_git(w.b, "remote", "set-url", FIXTURE_REMOTE, whole)
    w.check("DEPL-dShippedRelease-138 AC2: with the remote gone nobody can say that it stands, exit 2", rc == 2 and
            "landing — %s · not written · the remote did not answer" % sha[:8] in said, (rc, said))
    run_fixture_git(w.hub, "update-ref", "-d", lease)


def check_carry_unread(w):
    """DEPL-dShippedRelease-138 AC24: a landing nobody can read the units of is a dead read of `carry-forward`, exit 2, and the closer then
    leaves its build's lease as it was: a commit this clone lacks, one with no README of the build and one whose README lost the rows of
    its units table."""
    lease, readme = "refs/gov/leases/%s/build" % di.FX_BUILD, "memory/builds/%s/README.md" % di.FX_BUILD
    w.write_lease(di.FX_BUILD)
    stood, kept = w.read_ref(lease), read_git(w.a, "rev-parse", "HEAD")[1]
    text = di.render_fixture_readme(di.FX_BUILD)
    rowless = di.write_fixture_commit(w.a, {readme: re.sub(r"(?m)^\| \[.*\n", "", text)}, "a README whose rows are gone")
    (w.a / readme).unlink()
    bare = di.write_fixture_commit(w.a, {}, "no README")
    got = {}
    for sha, why in (("0" * 40, "the tree of 00000000 does not read here, git ls-tree exited 128"), (
            bare, "%s holds no README of %s" % (bare[:8], di.FX_BUILD)), (
            rowless, "%s holds no row that reads in the units table of %s" % (rowless[:8], di.FX_BUILD))):
        got[why] = w.run_verb(w.a, "carry-forward", "--slug", di.FX_BUILD, "--sha", sha)
    w.check("DEPL-dShippedRelease-138 AC24: a landing whose units nobody can read is a dead probe, and never one that deferred none", got == {
        why: (2, "deploy.carry-forward — refused · dead probe · %s\n" % why) for why in got}, got)
    rc, said = run_deploy(w, w.a, "unlease", di.FX_BUILD, rowless)
    w.check("DEPL-dShippedRelease-138 AC24: and the closer writes no tombstone over one", rc == 2 and
            "carries a unit forward did not read: deploy.carry-forward — refused · dead probe · " in said and w.read_ref(lease) == stood, (rc, said))
    run_fixture_git(w.a, "checkout", "-q", "-f", "--detach", kept)


def check_landing_forged(w):
    """AC4: a record at a true sha reads; the same text with one thing planted is refused, naming it."""
    sha = write_landed_commit(w)
    ref = write_landing_plant(w, sha)
    true = read_git(w.hub, "log", "-1", "--format=%B", ref)[1] + "\n"
    whole = read_record(w, w.b, sha)
    w.check("the record unplanted reads", whole[0] == 0, sha[:8])
    from loop_transition import check_parent_interfaces
    w.write_lease(di.FX_TWO)
    parent = check_parent_interfaces(w.b, di.FX_BUILD, di.FX_TWO)
    conf = (w.b / ".unattended.conf").read_text(encoding="utf-8")
    write_fixture_files(w.b, {".unattended.conf": re.sub(r"(?m)^GATE_WALL=.*\n", "", conf)})
    noticed = [ln for ln in di.run_queue_driver(w.b, di.READ_LANDING_SH, sha)[1] if "declares no GATE_WALL" in ln]
    got = read_record(w, w.b, sha)
    w.check("DEPL-dShippedRelease-167: it reads the same where the driver first gives notice of a key its conf leaves out",
            len(noticed) == 1 and got == whole, (len(noticed), got[0], got[1].strip()[:200]))
    got = check_parent_interfaces(w.b, di.FX_BUILD, di.FX_TWO)
    w.check("DEPL-dShippedRelease-167: and so does the witness of a parent's lease", got == parent == (
        2, "--lease show build %s printed none" % di.FX_TWO), (got, parent))
    write_fixture_files(w.b, {".unattended.conf": conf})
    other = "0" * 40
    plants = [("a sha field of another commit", true.replace(sha, other), "names %s" % other),
              ("a header of another commit", true.replace(sha, other, 1), "of another sha"),
              ("an unknown field", true + "cleared-by: me\n", "unknown field(s) cleared-by"),
              ("a missing field", true.replace("carries: -\n", ""), "missing field(s) carries"),
              ("a record written before handover-epoch was a field", true.replace("handover-epoch: -\n", ""),
               "missing field(s) handover-epoch"),
              ("a record written before record-epoch was a field", true.replace("record-epoch: 1\n", ""),
               "missing field(s) record-epoch"),
              ("an empty hand-over", true.replace("handover-epoch: -", "handover-epoch: "), "the field handover-epoch is empty"),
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
    write_landing_plant(w, sha)
    mark = w.top / "beaten"
    rc, said = di.run_queue_driver(w.a, FX_BEATEN, mark.as_posix(), w.b.as_posix(), DRIVER.as_posix(), sha, "distill",
                                   "confirmed · 2 row(s)", "core", "green")
    lost = mark.read_text(encoding="utf-8").split() if mark.is_file() else None
    w.check("the beaten write lost once and was applied again", rc == 0 and lost == ["push"] * 2, (rc, lost, said))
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
    """AC6: no identity field moves, no value forges a line, and an equal value writes nothing. Nor does either epoch the close
    compares move by this verb (DEPL-dShippedRelease-123 AC1)."""
    sha = write_landed_commit(w)
    ref = write_landing_plant(w, sha)
    stood = w.read_ref(ref)
    for key in [k for k in di.LANDING_FIELDS if k not in di.LANDING_UNSET or k == di.CLOSER_FIELD]:
        rc, said = run_deploy(w, w.a, "field", sha, key, "0")
        w.check("%s is not settable" % key, rc == 2 and "%s is not settable" % key in said, (rc, said.strip()))
    for what, value in (("two lines", "green\noutcome: refused"), ("nothing", "")):
        rc, said = run_deploy(w, w.a, "field", sha, "core", value)
        w.check("a value of %s is refused" % what, rc == 2 and "the field core is" in said, (rc, said.strip()))
    rc, said = run_deploy(w, w.a, "field", sha, "core", "pending")
    w.check("an equal value writes no commit", rc == 0 and "· core unchanged" in said, (rc, said.strip()))
    w.check("the ref never moved", w.read_ref(ref) == stood != "", stood[:8])
    w.check("DEPL-dShippedRelease-123 AC1: a typed 0 left the hand-over unsaid", dict(read_record(w, w.b, sha)[2]).get(di.CLOSER_FIELD) ==
            "-", stood[:8])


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
    rc, said = run_deploy(w, w.a, "parents", di.FX_BUILD)
    w.check("one row still OPEN holds the walk and names the flip", rc == 3 and "%s — awaiting · 1 parent(s)" % di.SAY in said
            and "%s — 1 of 2 unit row(s) at HEAD not DEFERRED · " % di.SAY in said, (rc, said.splitlines()[-1]))
    rc = di.run_deploy_items(di.FX_BUILD, None, w.a, before=di.LAND_ITEM, after=di.MANDATE_ITEM)
    w.check("DEPL-dShippedRelease-58 AC1: and the walk to the landing runs that verb and stops on its exit 3", rc == 3, rc)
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
    check_queue_held(w)
    return sha


def check_queue_held(w):
    """The fixture build, prepared and closed in the clone `a`, holds back the build queued behind it, and the tree at its
    HEAD, the one about to land, is no entry's."""
    held = w.run_verb(w.b, "admit", "--slug", di.FX_TWO)[0]
    trees = [e["tree"] for e in di.read_queue_entries(w.b)[2]]
    w.check("before the landing its entry holds the build behind, and the tree that lands is no entry's",
            held == 3 and read_git(w.a, "rev-parse", "HEAD^{tree}")[1] not in trees, (held, trees))


def check_landed_exit(w, sha, rc, again=False):
    """The landing of `sha`, whose lander exited `rc`, stands on the remote, the queue ends on its one exit row, and the
    build behind is admitted. The row names the tree that landed; `again` says that this lander found the commit there, and its row is
    then of the entry that the commit holds."""
    w.check("the landing stands", rc == 0 and w.read_ref(di.FX_MAIN) == sha, (rc, w.read_ref(di.FX_MAIN)[:8]))
    last = read_queue_chain(w)[-1]
    tree = di.read_queue_entries(w.b)[2][0]["tree"] if again else read_git(w.a, "rev-parse", sha + "^{tree}")[1]
    w.check("the queue holds an exit row, naming the tree that %s" % ("queued" if again else "landed"), [last.get(k) for k in di.EXIT_KEYS] ==
            ["yes", di.FX_BUILD, tree, di.LEFT_CONTAINED if again else di.LEFT_LANDED], last)
    got = w.run_verb(w.b, "admit", "--slug", di.FX_TWO)[0]
    lease = di.read_build_leases(w.b).get(di.FX_BUILD)
    w.check("the build behind is admitted, the landed one's lease still live", (got, lease) == (0, di.LEASE_LIVE), (got, lease))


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
    check_landed_exit(w, sha, w.run_push_main(w.a, "--land", "--slug", di.FX_BUILD)[0], again=True)


def write_unit_lease(w, uid, status="live", sid=di.FX_SID):
    """The lease of the unit `uid` of the fixture build on the hub, of the session `sid` -> its ref."""
    ref = "refs/gov/leases/%s/unit/%s" % (di.FX_BUILD, uid)
    w.write_hub_commit(ref, (di.FX_LEASE % (di.FX_BUILD, di.FX_BUILD, status)).replace("%s/build" % di.FX_BUILD, "%s/unit/%s" % (
        di.FX_BUILD, uid)).replace("kind: build", "kind: unit").replace(di.FX_SID, sid))
    return ref


def check_two_runs(w):
    """DEPL-dShippedRelease-93 AC2 and DEPL-dShippedRelease-69 AC1 and AC2: a spec run lands, `deploy.unlease` hands its
    build lease over and `deploy.close` closes the run on it, and the build run takes the lease on another clone and
    session: the build behind is admitted at each step, and the tree the build run queues waits behind it. Between the two a
    close comes late over the lease handed over (DEPL-dShippedRelease-94), and after them its lease is read in every state."""
    write_engine_world(w, "in-place", ("DEFERRED", "DEFERRED"), FX_OWED)
    w.write_queue(di.FX_BUILD, di.FX_TWO)
    for uid in ("TOOL-fixture-1", "TOOL-fixture-9"):
        write_unit_lease(w, uid)
    w.run_push_main(w.a, "--prepare", "--slug", di.FX_BUILD)
    sha = write_closed_run(w)
    rc = w.run_verb(w.a, "land", "--build", di.FX_BUILD)[0]
    state = di.read_parent_state(di.FX_BUILD, w.b)[0]
    w.check("the spec run landed, and reads held since it shipped no unit", (rc, state) == (0, "held"), (rc, state))

    def check_step(when, lease):
        got = (di.read_build_leases(w.b).get(di.FX_BUILD), w.run_verb(w.b, "admit", "--slug", di.FX_TWO)[0])
        w.check("%s the build behind is admitted" % when, got == (lease, 0), got)
    check_step("after the landing", di.LEASE_LIVE)
    report = check_carried_close(w, sha)
    check_step("after the hand-over", di.LEASE_HANDED)
    late = check_late_carried(w, report)
    di.run_runtime_verb(w.b, "session_binding.py", "set", FX_SID_NEXT, "node", "a")
    rc, said = w.run_script(w.b, DRIVER, "--lease", "acquire", "build", di.FX_BUILD, CLAUDE_CODE_SESSION_ID=FX_SID_NEXT)
    w.check("DEPL-dShippedRelease-69 AC1: the build run acquires the lease the spec run left", rc == 0 and
            "lease — %s/build · take · epoch 2" % di.FX_BUILD in said, (rc, said.strip()))
    check_step("once the build run holds the lease", di.LEASE_LIVE)
    check_late_lease(w, late)
    head = di.write_fixture_commit(w.b, {"memory/builds/%s/own.txt" % di.FX_BUILD: "built\n"}, "TOOL-%s-1: built" % di.FX_BUILD)
    said = di.write_queue_entry(di.FX_BUILD, read_git(w.b, "rev-parse", "HEAD^{tree}")[1], head, w.b)
    order = [w.run_verb(w.b, "admit", "--slug", slug)[0] for slug in (di.FX_TWO, di.FX_BUILD)]
    left = [e["left"] for e in di.read_queue_entries(w.b)[2]]
    w.check("the build run's own tree joins behind it and keeps its place", said == "queued, entry 4" and order == [0, 3] and
            left == [di.LEFT_LANDED, "", di.LEFT_LANDED, ""], (said, order, left))


def check_carried_close(w, sha):
    """DEPL-dShippedRelease-69 S1 to S3 over the landing of `sha`, every unit of it deferred, from the clone `a`:
    `deploy.unlease` closes the mailbox and hands the build lease and a deferred unit's over, a unit it did not defer
    ending `landed`, and `deploy.close` passes on the released lease. Both are asked twice, as a walk run again asks. The
    landing's review is owed, so it is fired and disposed first, and both are reached by the walk run again after it
    (DEPL-dShippedRelease-60 AC1) -> the path of its report, which the default branch then holds."""
    write_core_plant(w, sha, "GREEN")
    write_landing_plant(w, sha, core="green")
    report, fired = check_review_owed(w, sha)
    leases = "refs/gov/leases/%s/" % di.FX_BUILD

    def read_leases():
        return [dict(ln.split(": ", 1) for ln in read_git(w.hub, "log", "-1", "--format=%b", leases + tail)[1].splitlines())[
            "status"] for tail in ("build", "unit/TOOL-fixture-1", "unit/TOOL-fixture-9")]
    early = di.check_unleased(di.FX_BUILD, sha, w.a)[0]
    rc, said = run_deploy(w, w.a, "run", di.FX_BUILD, sha)
    held = dict(read_record(w, w.a, sha)[2])["review"]
    w.check("DEPL-dShippedRelease-60 AC1: disposed, the walk run again passes the review, reaches deploy.close and ends, the field as "
            "it was and one review fired in all", rc == 0 and "review — %s · %s\n" % (sha[:8], held) in said and held ==
            "disposed · 0 finding(s) · " + report and "deploy — %s\n" % di.CLOSE_ITEM in said and
            "deploy — %s · walked\n" % di.FX_BUILD in said and fired + said.count('"trigger": ') == 1, (rc, held, fired, said[-1500:]))
    w.check("DEPL-dShippedRelease-69 AC1: deploy.unlease hands the build and its deferred unit over, and ends the other unit",
            (early, rc, read_leases()) == (False, 0, ["released", "released", "landed"]) and
            "unlease — %s · 2 unit lease(s) · 1 mail ref(s) · build lease released" % di.FX_BUILD in said, (rc, read_leases(), said[-600:]))
    unleased = said
    term, main = di.check_unleased(di.FX_BUILD, sha, w.a), w.read_ref(di.FX_MAIN)
    record = read_git(w.hub, "log", "-1", "--format=%B", leases + "build")[1].splitlines()
    rows = read_record(w, w.b, sha)[2]
    w.check("DEPL-dShippedRelease-95 AC2: the landing record holds the epoch of the hand-over, whose own record names the landing",
            rows[-2:] == [("handover-epoch", "1"), ("record-epoch", "1")] and "landing — %s · handover-epoch set\n" % sha[:8] in said and
            record[-1] == "handover: " + sha and "epoch: 1" in record, (rows, record))
    rc, said = run_deploy(w, w.a, "close", di.FX_BUILD, sha)
    made = di.read_close_commit(di.FX_BUILD, sha, main, w.a)
    line = read_git(w.a, "log", "-1", "--format=%(trailers:key=Gov-Transition,valueonly)", made or "HEAD")[1]
    w.check("DEPL-dShippedRelease-14 AC6: the report is on the default branch, in the one landing that carries the transition",
            made and read_git(w.a, "log", "--format=%s", "--diff-filter=A", main, "--", report)[1] ==
            "records(%s): landing records for %s" % (di.FX_BUILD, sha[:8]) and "records — landed" in unleased, unleased[-600:])
    w.check("DEPL-dShippedRelease-73 S2: the landing that brings the report is not held for want of it", "deploy — item.deploy.unlease"
            in unleased and "its close waits" not in unleased, unleased[-1500:])
    w.check("DEPL-dShippedRelease-69 AC2: check_unleased passes on the released lease, and the default branch holds row T3",
            (term, rc) == ((True, "carried · epoch 1 ≥ 1"), 0) and "close — %s · closed · %s" % (di.FX_BUILD, sha[:8]) in said and
            line.startswith("deploying -> landed · build=%s · item=%s" % (di.FX_BUILD, di.CLOSE_ITEM)), (term, rc, said[-400:], line))
    w.check("DEPL-dShippedRelease-111 AC1: over a report the harness's opening heads the walk and the close call nothing forged",
            made and "close — %s · closed · %s" % (di.FX_BUILD, sha[:8]) in said and "forged" not in unleased + said, said[-900:])
    tip = w.read_ref(leases + "build")
    rc, said = run_deploy(w, w.a, "unlease", di.FX_BUILD, sha)
    told = w.run_verb(w.a, "notify", di.FX_BUILD, sha)
    w.check("asked again it is handed over already, and no notice opens the mailbox again", (rc, said.strip().splitlines()[-1:], told) == (
        0, ["unlease — %s · already handed over" % di.FX_BUILD], (0, "notify — %s · the mailbox is closed\n" % sha[:8])) and
        w.read_ref(leases + "build") == tip and w.read_ref(di.FX_MAIN) == main, (rc, said[-400:], told))
    return report


def check_late_carried(w, report):
    """DEPL-dShippedRelease-94 AC1 in the clone `a`, over the lease `deploy.unlease` handed over: a further landing of the
    fixture build that defers both its units, its close not due while its verdict is out, then due and landed past the fence
    -> the commit of that landing. Its review is owed, and between the two its field is planted
    (DEPL-dShippedRelease-73 AC1 and AC2): each forgery holds the close, `report`, the landing's before it on the default branch,
    is another landing's (DEPL-dShippedRelease-90 AC1), and one of its own range lets it by."""
    name, lease = di.FX_BUILD, "refs/gov/leases/%s/build" % di.FX_BUILD
    run = read_git(w.hub, "cat-file", "blob", "main:" + FX_RUN)[1]   # a landing that writes no run record pins no review
    sha = write_main_commit(w, {"memory/builds/%s/more.txt" % name: "a later landing\n", FX_RUN: run + "\n\n"}, "TOOL-%s-1: more" % name)
    text = read_git(w.hub, "log", "-1", "--format=%B", lease)[1]   # what the closer of this landing would leave on the lease
    w.write_hub_commit(lease, re.sub("^handover: .*$", "handover: " + sha, text, flags=re.M) + "\n")
    write_landing_plant(w, sha, review=FX_REVIEWED, **FX_HANDED)
    early = w.run_verb(w.a, "close", name, sha)
    write_core_plant(w, sha, "GREEN")
    disposed = "disposed · 0 finding(s) · "
    for ac, value, why in (("AC1", "not-placed · x", "forged"), ("AC1", FX_REVIEWED, "forged"),
                           ("AC2", disposed + report.replace("landing", "none"), "forged · path"),
                           ("AC2", disposed + "memory/builds/%s/README.md" % name, "forged · path")):
        write_landing_plant(w, sha, review=value, **FX_HANDED)
        rc, said = w.run_verb(w.a, "close", name, sha)
        w.check("DEPL-dShippedRelease-73 %s: %s under owed holds the close as %s" % (ac, value, why), rc == 3 and
                "close — %s · held · check_landing_review · %s\n" % (name, why) in said and "not placed" not in said, (rc, said))
    mine = report.replace("landing", "later")
    head = write_main_commit(w, {mine: render_review_report(*read_landing_range(w, sha), "CLEAN")}, "records(%s): a review" % name)
    got = di.check_review_field(name, sha, disposed + report, w.a, head)
    w.check("DEPL-dShippedRelease-90 AC1: a real report of an earlier landing of this build is no review of this one", got ==
            "forged · landing", got)
    write_landing_plant(w, sha, review=disposed + mine, **FX_HANDED)
    tip, stood = w.read_ref(di.FX_MAIN), w.read_ref(lease)
    rc, said = run_deploy(w, w.a, "close", name, sha)
    made = di.read_close_commit(name, sha, FIXTURE_REMOTE + "/main", w.a)
    line = read_git(w.a, "log", "-1", "--format=%(trailers:key=Gov-Transition,valueonly)", made or "HEAD")[1]
    paths = read_git(w.hub, "diff", "--name-only", tip, "main")[1].splitlines()
    w.check("DEPL-dShippedRelease-94 AC1: a close due after the hand-over is held till its verdict, then its transition reaches the "
            "default branch past the released lease, records alone, and row T3 is recorded", early[0] == 3 and
            "held · check_core_settled" in early[1] and rc == 0 and "late-records — %s · carry-forward · live-holder\n" % name in said and
            "push-main: fence — none · terminal build · carry-forward\n" in said and "close — %s · closed · %s" % (name, sha[:8]) in said and
            made and line.startswith("deploying -> landed · build=%s · item=%s · sha=%s" % (name, di.CLOSE_ITEM, sha[:8])) and
            paths and all(p.startswith("memory/builds/%s/" % name) for p in paths), (early, rc, said[-1500:], line, paths))
    w.check("DEPL-dShippedRelease-94 AC1: the lease reads released where it was and the turn is given back", (w.read_ref(lease),
            w.read_ref(di.FX_TICKET), read_lease_word(w.a)) == (stood, "", di.LEASE_HANDED), (stood, w.read_holder()))
    return sha


def check_late_beside(w):
    """DEPL-dShippedRelease-95 AC1 and AC3 and S1 over one spec run, landed with its core red. Its closer is killed between the
    hand-over of its lease and the write of that epoch, and the build run then takes the lease on the clone `b`, one epoch on, with a
    unit lease and mail of its own. Asked again, `unlease` writes the epoch of that hand-over and the notice posts nothing. The close
    holds on the red core and on no lease, holds as a dead probe over a malformed lease and a remote that is gone, and once the core
    is green lands. Last, what a close says to land by (DEPL-dShippedRelease-159).
    The spec run holds its lease at epoch 2, so that an epoch stands below its hand-over's. Two raw writes are each refused by one
    compare of the term alone, and a plain push grant on the remote is all either takes (DEPL-dShippedRelease-129): the epoch of the
    lease on the landing record while that run still holds it, which only the lease's history refuses, and a record of an earlier
    epoch pushed atop that history after the hand-over, which only the epoch at its tip refuses."""
    write_engine_world(w, "in-place", ("DEFERRED", "DEFERRED"))
    name, sha = di.FX_BUILD, write_closed_run(w)
    lease, held = "refs/gov/leases/%s/build" % name, {"review": FX_REVIEWED, "record-epoch": "2"}
    w.write_hub_commit(lease, (di.FX_LEASE % (name, name, di.LEASE_LIVE)).replace("epoch: 1\n", "epoch: 2\n"))
    run_fixture_git(w.a, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    write_landing_plant(w, sha, **held, **{"handover-epoch": "2"})
    rc, said = w.run_verb(w.a, "close", name, sha)
    w.check("DEPL-dShippedRelease-129 AC1: the epoch of a lease the spec run still holds, written raw as its hand-over, is forged", rc == 3
            and "close — %s · held · check_unleased · forged · handover-epoch · the lease's history hands %s over at no epoch, not at 2\n" % (
                name, sha[:8]) in said, (rc, said))
    rc, lines = di.run_queue_driver(w.a, FX_RELEASED, name, "2")
    w.check("DEPL-dShippedRelease-129 AC2: ahead of the hand-over --lease released exits 1 at the epoch the lease is held at", (rc, lines) == (
        0, ["lease — %s/build · no hand-over · epoch 2" % name, "exit 1"]), (rc, lines))
    write_landing_plant(w, sha, **held)
    write_core_plant(w, sha, "RED")
    rc, lines = di.run_queue_driver(w.a, FX_UNLEASE_KILLED, name, sha)
    di.run_runtime_verb(w.b, "session_binding.py", "set", FX_SID_NEXT, "node", "a")
    took = w.run_script(w.b, DRIVER, "--lease", "acquire", "build", name, CLAUDE_CODE_SESSION_ID=FX_SID_NEXT)
    theirs = [lease, write_unit_lease(w, "TOOL-fixture-1", sid=FX_SID_NEXT), "refs/gov/mail/%s/a/%s" % (name, FX_SID_NEXT)]
    w.write_hub_commit(theirs[2], "mail of the build run\n")
    stood = [w.read_ref(ref) for ref in theirs]
    before = w.run_verb(w.a, "close", name, sha)
    w.check("DEPL-dShippedRelease-95 S1: a closer killed ahead of its last write leaves the epoch unwritten, and the next run's leases "
            "then hold the close, the command that repairs it named", (rc, lines[-2:]) == (
                9, ["lease — %s/build · released · epoch 2" % name, "killed"]) and "take · epoch 3" in took[1] and before[0] == 3 and
            "check_unleased · %s live, %s/unit/TOOL-fixture-1 live · its landing says no hand-over: run --deploy unlease %s %s\n" % (
                name, name, name, sha[:8]) in before[1], (rc, lines, took, before))
    told = w.run_verb(w.a, "notify", name, sha)
    rc, said = run_deploy(w, w.a, "unlease", name, sha)
    got = dict(read_record(w, w.a, sha)[2])["handover-epoch"]
    late = di.derive_record_epoch(name, sha, w.a)
    w.check("DEPL-dShippedRelease-123 AC4: a record of that landing written only now, the next run one epoch on, would say its epoch too",
            (late, got) == ("2", "2"), (late, got))
    w.check("DEPL-dShippedRelease-95 S1: asked again it writes the epoch of that hand-over, and the next run's lease and mail stay as "
            "they were", (told, rc, got) == ((0, "notify — %s · the mailbox is closed\n" % sha[:8]), 0, "2") and
            said.endswith("unlease — %s · already handed over\n" % name) and [w.read_ref(ref) for ref in theirs] == stood,
            (told, rc, got, said[-400:]))
    rc, said = w.run_verb(w.a, "close", name, sha)
    w.check("DEPL-dShippedRelease-95 AC1 and DEPL-dShippedRelease-123 AC4: beside the live build run the close of a red landing is held on its core and on no lease", rc == 3
            and "check_unleased — carried · epoch 3 ≥ 2\nclose — %s · held · check_core_settled · unfiled" % name in said, (rc, said))
    write_core_plant(w, sha, "GREEN")
    text = read_git(w.hub, "log", "-1", "--format=%B", lease)[1] + "\n"
    w.write_hub_commit(lease, text.replace("epoch: 3\n", "epoch: 3x\n"))
    rc, said = w.run_verb(w.a, "close", name, sha)
    w.check("DEPL-dShippedRelease-95 AC3: a lease whose epoch is no number is a dead probe", rc == 3 and
            "close — %s · held · check_unleased · dead probe · the build lease of %s does not read" % (name, name) in said, (rc, said))
    run_fixture_git(w.hub, "update-ref", lease, run_fixture_git(w.hub, "commit-tree", "-p", stood[0], "-m", text.replace(
        "epoch: 3\n", "epoch: 1\n"), stood[0] + "^{tree}"))
    rc, said = w.run_verb(w.a, "close", name, sha)
    w.check("DEPL-dShippedRelease-129 AC3: a record of an earlier epoch atop the lease's history makes the true hand-over forged", rc == 3
            and "close — %s · held · check_unleased · forged · handover-epoch · 2 is above the lease's epoch 1\n" % name in said, (rc, said))
    run_fixture_git(w.hub, "update-ref", lease, stood[0])
    whole = run_fixture_git(w.a, "remote", "get-url", FIXTURE_REMOTE).strip()
    run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, (w.top / "gone.git").as_posix())
    rc, said = run_deploy(w, w.a, "close", name, sha)
    run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, whole)
    w.check("DEPL-dShippedRelease-95 AC3 and DEPL-dShippedRelease-123 AC3: with the remote gone the close is held, a dead probe", rc == 3 and "close — %s · held · "
            "check_unleased · " % name in said and "dead probe" in said, (rc, said))
    tip = w.read_ref(di.FX_MAIN)
    rc, said = run_deploy(w, w.a, "close", name, sha)
    made = di.read_close_commit(name, sha, FIXTURE_REMOTE + "/main", w.a)
    line = read_git(w.a, "log", "-1", "--format=%(trailers:key=Gov-Transition,valueonly)", made or "HEAD")[1]
    paths = read_git(w.hub, "diff", "--name-only", tip, "main")[1].splitlines()
    w.check("DEPL-dShippedRelease-95 AC1: green, its record reaches the default branch, row T3 is recorded, and nothing of the build "
            "run's moved", rc == 0 and "close — %s · closed · %s" % (name, sha[:8]) in said and made and line.startswith(
                "deploying -> landed · build=%s · item=%s · sha=%s" % (name, di.CLOSE_ITEM, sha[:8])) and
            paths and all(p.startswith("memory/builds/%s/" % name) for p in paths) and [w.read_ref(ref) for ref in theirs] == stood,
            (rc, said[-1200:], line, paths))
    check_handover_forged(w, sha)
    check_handover_term(w, sha)
    check_handover_reads(w)
    with open(w.a / FX_RUN, "a", encoding="utf-8", newline="\n") as run:
        run.write("closed: again\n")
    run_fixture_git(w.a, "add", "--", FX_RUN)
    rc, lines = di.run_queue_driver(w.a, FX_CLOSE_LINES, di.FX_BUILD, FX_RUN)
    ends = [ln.rpartition(" with: ")[2] for ln in lines if "unattended: close OK" in ln]
    lander = "%s --land --slug %s" % (re.search('^LANDER="(.*)"$', (w.a / ".unattended.conf").read_text(encoding="utf-8"), re.M)[1],
                                      di.FX_BUILD)
    w.check("DEPL-dShippedRelease-159: a close names the landing that queues, and the lander alone with the claims off or no loop kit",
            rc == 0 and len(ends) == 3 and re.fullmatch(r"bash \S*unattended\.sh --deploy land %s" % di.FX_BUILD, ends[0]) and
            ends[1:] == [lander, lander], (rc, lines))


def check_handover_forged(w, sha):
    """DEPL-dShippedRelease-123 AC2 and AC3 beside the live build run, over a second landing of the spec run that handed nothing over:
    its record written raw, as any push grant can, with each hand-over nothing bears out. One is the epoch at which the landing of
    `sha` did hand the lease over, first below the record's own epoch and then with that moved down to it, where the lease's history
    alone refuses it. Then the driver's read of that history, `--lease released`, at the epoch of the one hand-over and at the next."""
    name = di.FX_BUILD
    second = write_main_commit(w, {"memory/builds/%s/second.txt" % name: "a second landing\n"}, "TOOL-%s-1: second" % name)
    for ac, handed, bound, why in (
            ("AC2", "0", "3", "0 is no epoch"), ("AC2", "x", "3", "x is no epoch"), ("AC3", "2", "3", "2 is below record-epoch 3"),
            ("AC3", "2", "2", "the lease's history hands %s over at no epoch, not at 2" % second[:8])):
        write_landing_plant(w, second, core="green", review=FX_REVIEWED, **{"handover-epoch": handed, "record-epoch": bound})
        if handed == "0":
            read = read_record(w, w.a, second)[2][-2:]
            w.check("DEPL-dShippedRelease-123 AC2: the raw record reads, its own epoch last", read == [
                ("handover-epoch", "0"), ("record-epoch", "3")], read)
            rc, said = run_deploy(w, w.a, "close", name, second)
        else:
            rc, said = w.run_verb(w.a, "close", name, second)
        w.check("DEPL-dShippedRelease-123 %s: a hand-over at %s above a record at %s is forged" % (ac, handed, bound), rc == 3 and
                "close — %s · held · check_unleased · forged · handover-epoch · %s\n" % (name, why) in said, (rc, said))
    rc, lines = di.run_queue_driver(w.a, FX_RELEASED, name, "2", "3")
    w.check("DEPL-dShippedRelease-123 S4 and DEPL-dShippedRelease-129 AC2: --lease released names the landing handed over at an epoch, "
            "and exits 1 at one that is live", (rc, lines) == (0, [
                "lease — %s/build · handed over · epoch 2 · %s" % (name, sha), "exit 0",
                "lease — %s/build · no hand-over · epoch 3" % name, "exit 1"]), (rc, lines))


def check_handover_term(w, sha):
    """DEPL-dShippedRelease-95 S2 and S3 and DEPL-dShippedRelease-123 S5 in this process: what the term makes of each pair of epochs
    the landing record of `sha` can hold, of each line the driver's `--lease status` can print and of what the lease's history says of
    that landing, all planted: None where the leases are left to answer."""
    row, dead = "%s/build\ta\tsid\tlive\tlive\t" % di.FX_BUILD, "dead probe · the build lease of %s does not read" % di.FX_BUILD
    forged, lost = "forged · handover-epoch · ", "dead probe · the history does not read"
    above = forged + "%s is above the lease's epoch %s"
    for handed, bound, rc, line, named, want in (
            ("1", "1", 0, row + "1", 1, (True, "carried · epoch 1 ≥ 1")), ("2", "1", 0, row + "10", 2, (True, "carried · epoch 10 ≥ 2")),
            ("1", "-", 0, row + "2", 1, (True, "carried · epoch 2 ≥ 1")), ("-", "1", 0, row + "2", 1, None),
            ("3", "1", 0, row + "2", 3, above % (3, 2)), ("1", "1", 0, "lease — none · %s/build" % di.FX_BUILD, 1, above % (1, "-")),
            ("3", "-", 0, row + "3", None, forged + "the lease's history hands %s over at no epoch, not at 3" % sha[:8]),
            ("3", "1", 0, row + "3", 2, forged + "the lease's history hands %s over at epoch 2, not at 3" % sha[:8]),
            ("x", "1", 0, row + "2", 1, forged + "x is no epoch"), ("0", "1", 0, row + "2", 1, forged + "0 is no epoch"),
            ("-1", "1", 0, row + "2", 1, forged + "-1 is no epoch"), ("01", "1", 0, row + "2", 1, forged + "01 is no epoch"),
            ("", "1", 0, row + "2", 1, forged + " is no epoch"), ("9" * 40, "1", 0, row + "2", 1, forged + "9" * 40 + " is no epoch"),
            ("1", "2", 0, row + "2", 1, forged + "1 is below record-epoch 2"), ("1", "0", 0, row + "2", 1, forged + "1 is below record-epoch 0"),
            ("1", "x", 0, row + "2", 1, forged + "1 is below record-epoch x"), ("1", "1", 0, row + "2", ValueError("the history does not read"), lost),
            ("1", "1", 0, row + "0", 1, dead), ("1", "1", 0, row + "-", 1, dead), ("1", "1", 0, row + "02", 1, dead),
            ("1", "1", 2, row + "2", 1, dead), ("1", "1", 0, row[:-1], 1, dead),
            ("1", "1", 0, "lease — off · %s/build" % di.FX_BUILD, 1, dead), ("1", "1", 2, "lease not written — no answer", 1, dead)):
        record = {"handover-epoch": handed, "record-epoch": bound}
        with mock.patch.multiple(di, read_landing=lambda *_args, record=record: (di.RECORDED, record),
                                 run_queue_driver=lambda *_args, rc=rc, line=line: (rc, [line]),
                                 read_handover_epoch=mock.Mock(side_effect=[named])):
            got = di.check_handed_over(di.FX_BUILD, sha, w.a)
        w.check("DEPL-dShippedRelease-123 S5: a hand-over at %r above %r over exit %d and %r, its history at %s" % (
            handed, bound, rc, line, named), got == want or isinstance(want, str) and got is not None and not got[0] and (
                got[1].startswith(want) if want == dead else got[1] == want), got)
    for state in (di.ABSENT, di.REFUSED, di.DEAD):
        with mock.patch.object(di, "read_landing", lambda *_args, state=state: (state, None)):
            got = di.check_handed_over(di.FX_BUILD, sha, w.a)
        w.check("DEPL-dShippedRelease-95 S3: a landing record that reads %s holds" % state, got == (False, "the landing record is " + state), got)
    for lease, named, want in (("2", None, "2"), ("2", 1, "1"), (None, None, "-")):
        with mock.patch.multiple(di, read_lease_epoch=lambda *_args, lease=lease: lease and int(lease),
                                 read_handover_epoch=lambda *_args, named=named: named):
            got = di.derive_record_epoch(di.FX_BUILD, sha, w.a)
        w.check("DEPL-dShippedRelease-123 S2: over a lease at %s, handed over at %s, a record says %s" % (lease, named, want), got == want, got)


def check_handover_reads(w):
    """DEPL-dShippedRelease-95 S1: `read_handover_epoch` over leases planted in the clone `a` alone: a slug that landed twice, each
    landing answered by its own hand-over under a later run's record, another landing by none, a slug with no lease by none, and a
    record that names a landing and is no release refused. Then the same history asked by epoch, through the verb the driver's `--lease
    released` runs: that record leaves a `none` unsaid and hides no landing found (DEPL-dShippedRelease-123 S4)."""
    first, second, other, tip = "1" * 40, "2" * 40, "3" * 40, ""
    for epoch, status, line in ((1, "released", "handover: " + first), (2, "live", "node-hold: none"), (2, "released", "handover: " + second),
                                (3, "live", "handover: " + other), (4, "released", "node-hold: none")):
        tip = run_fixture_git(w.a, "commit-tree", *(["-p", tip] if tip else []), "-m", "gov-claim tPlant/build\n\nstatus: %s\nepoch: %d\n%s" % (
            status, epoch, line), "HEAD^{tree}").strip()
    run_fixture_git(w.a, "update-ref", di.LEASE_CACHE % "tPlant", tip)
    got = [di.read_handover_epoch(slug, sha, w.a) for slug, sha in (("tPlant", first), ("tPlant", second), ("tPlant", "4" * 40), (
        "tNone", first))]
    try:
        why = di.read_handover_epoch("tPlant", other, w.a)
    except ValueError as e:
        why = str(e)
    asked = [w.run_verb(w.a, "handover-landing", "--slug", slug, "--epoch", epoch) for slug, epoch in (
        ("tPlant", "2"), ("tPlant", "4"), ("tNone", "1"))]
    run_fixture_git(w.a, "update-ref", "-d", di.LEASE_CACHE % "tPlant")
    w.check("DEPL-dShippedRelease-123 S4: the landing handed over at an epoch is named, and no other answer is guessed", asked == [
        (0, "handover — tPlant · epoch 2 · %s\n" % second), (2, "landing — refused · a record of the build lease of tPlant that names a "
         "landing is no hand-over\n"), (1, "handover — tNone · epoch 1 · none\n")], asked)
    w.check("DEPL-dShippedRelease-95 S1: each landing of a slug reads its own hand-over, whatever its lease reads now", (got, why) == (
        [1, 2, None, None], "the record of the build lease of tPlant that names %s is no hand-over" % other[:8]), (got, why))


def check_late_lease(w, sha):
    """DEPL-dShippedRelease-94 AC2 over the landing of `sha`, which carries units forward, and over one that deferred nothing,
    the build lease held by the session of the clone `b`: `late-records` under each row of the lease's table, the reads that
    failed among them, then the close under a lease that lets nothing by. The lease is left as it was. The landing that deferred
    nothing is the first commit, handed to the verb as its record's, and the two fence reads that failed are handed to it too."""
    name, lease = di.FX_BUILD, "refs/gov/leases/%s/build" % di.FX_BUILD
    first, live = run_fixture_git(w.hub, "rev-list", "--max-parents=0", "main").strip(), w.read_ref(lease)
    whole, got, want = run_fixture_git(w.a, "remote", "get-url", FIXTURE_REMOTE).strip(), [], []
    other, mine = "refused · its build lease reads '%s', not terminal, and its newest landing hands no unit to another run", (
        "refused · this session holds its build lease, so the landing without the flag is its route")

    def run_ask(label, code, line, clone=w.a, sid=di.FX_SID):
        """One ask of the verb in `clone` by the session `sid`, and the exit and the end of the line it owes."""
        with mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": sid}):
            rc, said = w.run_verb(clone, "late-records", "--slug", name)
        got.append((label, rc, said.strip()))
        want.append((label, code, ("deploy.late-records — refused · dead probe · " if code == 2 else "late-records — %s · " % name) + line))
    run_ask("carried, held by another run", 0, "carry-forward · live-holder")
    run_ask("carried, held by this session", 1, mine, w.b, FX_SID_NEXT)
    with mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": FX_SID_NEXT}), mock.patch.multiple(
            di, check_unleased=lambda *_args: (True, "planted"), check_close_due=lambda *_args: None,
            print_standing_close=lambda *_args: False):
        rc, said = w.run_verb(w.b, "close", name, sha)
    w.check("DEPL-dShippedRelease-94 S4: a close whose terms hold owes no landing where its lease lets none by", rc == 3 and
            "late-records — %s · %s\nclose — %s · held · test_late_records_lease · " % (name, mine, name) in said, (rc, said))
    w.write_lease(name, di.LEASE_HANDED)
    run_ask("carried, released", 0, "carry-forward · live-holder")
    for label, rc, line in (("offline", 1, "lease refused — offline · %s/build · the remote did not answer" % name),
                            ("exit 2", 2, "lease not written — the slug has no shape")):
        with mock.patch.multiple(di, read_build_leases=lambda _root: {name: di.LEASE_HANDED}, test_newest_carried=lambda *_args: True,
                                 run_queue_driver=lambda _root, _script, *_args, rc=rc, line=line: (rc, [line])):
            run_ask("carried, the fence read " + label, 2, "the fence read names no other holder, exit %d: %s" % (rc, line))
    w.write_hub_commit(lease, "no lease at all\n")
    unread = "the build lease of %s reads 'unknown', and nobody can say whose it is" % name
    run_ask("carried, a lease nobody can read", 2, unread)
    with mock.patch.multiple(di, check_unleased=lambda *_args: (True, "planted"), check_close_due=lambda *_args: None,
                             print_standing_close=lambda *_args: False):
        rc, said = w.run_verb(w.a, "close", name, sha)
    w.check("DEPL-dShippedRelease-125 AC9: over it a close whose terms hold is held as a dead probe, and owes no landing", (rc, said) == (
        3, "close — %s · held · test_late_records_lease · dead probe · %s\n" % (name, unread)), (rc, said))
    run_fixture_git(w.hub, "update-ref", "-d", lease)
    run_ask("carried, no lease on the remote", 0, "carry-forward · none")
    run_fixture_git(w.hub, "update-ref", lease, live)
    with mock.patch.object(di, "read_recorded_landings", lambda *_args: iter([first])):
        run_ask("finished, held by another run", 1, other % di.LEASE_LIVE)
        run_ask("finished, held by this session", 1, other % di.LEASE_LIVE, w.b, FX_SID_NEXT)
        w.write_lease(name, di.LEASE_HANDED)
        run_ask("finished, released", 1, other % di.LEASE_HANDED)
        w.write_lease(name, "landed")
        run_ask("finished, terminal", 0, di.LEASE_OVER)
    run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, (w.top / "gone.git").as_posix())
    run_ask("the remote gone", 2, "the build leases do not read: ")
    run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, whole)
    for (label, code, line), (_label, rc, said) in zip(want, got):
        w.check("DEPL-dShippedRelease-94 AC2: %s, late-records exits %d" % (label, code), rc == code and (
            said.startswith(line) if line.endswith(": ") else said == line), (rc, said))
    run_fixture_git(w.hub, "update-ref", lease, live)
    check_fence_causes(w)
    kept = read_git(w.a, "rev-parse", "HEAD")[1]
    run_fixture_git(w.a, "checkout", "-q", "-f", "--detach", sha)
    done = di.write_fixture_commit(w.a, {"memory/builds/%s/README.md" % name: di.render_fixture_readme(name, "", "CLOSED")}, "done")
    run_fixture_git(w.a, "checkout", "-q", "-f", kept)
    newest = []
    for shas in ((), (first, sha), (sha, first), (sha, done), (done, sha)):
        with mock.patch.object(di, "read_recorded_landings", lambda *_args, shas=shas: iter(shas)):
            newest.append(di.test_newest_carried(name, w.a))
    w.check("DEPL-dShippedRelease-94 S1: the newest landing speaks for the lease, whatever order the records come in, and no "
            "landing for none", newest == [False, True, True, False, False], newest)


def check_fence_causes(w):
    """DEPL-dShippedRelease-94 S1: the answers of a fence read, each read by its exit and its whole line together: the three
    causes that name another holder or none, no lease, and every other, a cause nobody here knows among them."""
    tail = " · %s/build · %s · node a" % (di.FX_BUILD, di.FX_BUILD)
    rows = [(1, ["lease refused — " + cause + tail], cause) for cause in di.FENCE_CAUSES]
    rows += [(0, ["fence — none · no lease on the remote"], di.LEASE_NONE),
             (0, ["fence — refs/gov/leases/%s/build %s %s" % (di.FX_BUILD, "1" * 40, "2" * 40)], "")] + [(rc, said, di.DEAD) for rc, said in (
        (1, ["lease refused — offline" + tail]), (1, ["lease refused — epoch-fence" + tail]), (1, ["lease refused — nobody" + tail]),
        (1, ["lease refused — "]), (0, ["lease refused — live-holder" + tail]), (2, ["lease refused — live-holder" + tail]),
        (1, ["a warning", "lease refused — live-holder" + tail]), (1, ["lease refused — live-holder" + tail, "a warning"]),
        (1, ["fence — none · no lease on the remote"]), (0, ["fence — none · leases are off"]),
        (2, ["lease not written — no shape"]), (0, ["no output, exit 0"]))]
    got = [di.derive_fence_cause(rc, said) for rc, said, _cause in rows]
    w.check("DEPL-dShippedRelease-94 S1: a fence read lets records by on a cause that names another holder or none, and on "
            "nothing else, each other one said, and a dead probe but for the lease this session holds (DEPL-dShippedRelease-125 S18)",
            [g[0] for g in got] == [r[2] for r in rows] and all((g[0] in ("", di.DEAD)) == bool(g[1]) for g in got), got)


def read_landing_range(w, sha):
    """`(base, head)` of the landing of `sha`, whole, as a review pinned in the clone `a` reads it."""
    return di.read_landing_outcome(sha, w.a)["landing_prior_tip"], sha


def render_findings_table(rows):
    """The appendix of a review as the harness's `renderAppendix` renders it, one row per `(id, verdict)` of `rows`."""
    return "\n".join([FX_APPENDIX, "", "| %s |" % " | ".join(FX_COLUMNS), "|%s|" % "|".join(["---"] * len(FX_COLUMNS))] + [
        "| %s | fx | own.txt:1 | LOW | - | %s | a \\| b | - | - | %s |" % (ref, word, "none — planted" if word == "confirmed" else "-")
        for ref, word in rows])


def render_review_key(span, ran=1, kind="diff-review"):
    """The `key` of the review harness's return of a review that ran its round `ran` over `span`, two full shas, as the harness's
    `deriveReviewKey` puts it together: the kind, the round, twelve digits of each end, and a print of what the run was given."""
    return "%s-r%d-%s-%s-0badf00d" % (kind, ran, span[0][:12], span[1][:12])


def render_clean_return(span, rows=(), **changed):
    """What the review harness returns with no report written of a review of `span`, the `(base, head)` it ran over: on its path of no
    finding raised, or, where `rows` lists some, on the one of every finding refuted, with each key that path returns; `changed` set
    in it."""
    counts = (0, len(rows), 0, 0, 0, 0, 0, 0) if rows else ("-",) * 8
    got = {"identity": "fx", "shape": "review-shape kind=diff-review round=1 intensity=full coverage=skip at=%s raw=%d confirmed=%s "
           "refuted=%s merged=%s unverified=%s blocker=%s high=%s medium=%s low=%s agents=3 out-tokens=9 trigger=owed shape=- efforts=- "
           "role-sha=-" % ("verify" if rows else "find", len(rows), *counts),
           "exit": "complete", "key": render_review_key(span),
           "pending": [], "durable": True, "confirmed": [], "report": None, "root": "fx", "blockers": None, "highs": None,
           "lensesRun": 3, "lensesDead": 0, "lensesReused": 0, "note": "clean: 0 findings", "round": 1, "roundCount": 0,
           "roundState": None, "priorFindings": 0, "intensity": "full", "optIn": {}, "skippedLenses": [], "twin": None, "ledger": [],
           "confirmedFindings": [], "appendix": "", "lensYield": []}
    if rows:
        got.update(precision=0, skepticsDead=0, unverified=0, uncertain=0, merged=0, conflicts=0, duplicates=0, spurious=0,
                   batchesReused=0, note="all findings adjudicated and refuted", appendix=render_findings_table(rows))
    return {**got, **changed}


def render_review_report(base, head, verdict, rows=(), shape=None):
    """The report of a review of `base` to `head`, as the harness orders it of its synthesis (DEPL-dShippedRelease-111): the five things
    of its opening in their order, the binding line, the cause line, the title and provenance, the range line with each end cut
    to eight digits, and the heading that states `verdict`, a member of the closed set. Then a body that quotes a range of its own,
    which no reader may take for the report's, the line `shape` where one is given, and the table of findings with one row per
    `(id, verdict)` of `rows`, none without them. The one place of this file that plants a report's opening."""
    unit = "TOOL-%s-1" % di.FX_BUILD
    return "\n".join([
        "**Serves:** diff-review " + unit, "**Caused-by:** " + unit, "",
        "# The landing review of %s, round 1" % di.FX_BUILD, "", "Tier-2 · 2026-01-01 · planted by the fixture.", "",
        "**Reviewed range:** `%s...%s`. **ROUND 1.**" % (base[:8], head[:8]), "", "## Verdict: " + verdict, "",
        "The body, which quotes `beadfeed...deadbeef`.", "", *([shape, ""] if shape else []),
        *([render_findings_table(rows), ""] if rows else [])])


def render_report_fault(text, old, new):
    """The report `text` with its one `old` replaced by `new`, so that a report which is wrong on purpose differs from the honest one
    by that alone. ValueError where `text` does not hold `old` once: a fault that is not there would leave an honest report."""
    if text.count(old) != 1:
        raise ValueError("planted: the report holds %r %d times, and a fault replaces one" % (old, text.count(old)))
    return text.replace(old, new)


def write_review_report(w, text):
    """The review report `text` put in the clone `a` as the fixture build's own, uncommitted -> its path from the root."""
    path = "memory/builds/%s/reviews/2026-01-01-review-TOOL-%s-1-landing.md" % (di.FX_BUILD, di.FX_BUILD)
    write_fixture_files(w.a, {path: text})
    return path


def render_rows_lost(base, head, verdict, shape=None):
    """The report of `render_review_report` whose table of findings lost every row it had, its heading, its head and the line under
    that left."""
    row = render_findings_table([(1, "refuted")]).splitlines()[-1] + "\n"
    return render_report_fault(render_review_report(base, head, verdict, [(1, "refuted")], shape), row, "")


def render_range_respelled(text):
    """The report `text` with the one range its opening states spelled as another review wrote it: another label, no code span and
    two dots. A report that states two is returned as it stands."""
    return re.sub(r"(?m)^\*\*[^`\n]*`(\w+)\.\.\.(\w+)`\.", r"Range reviewed: \1..\2 ·", text)


def run_reviewed_close(w, sha):
    """`(exit, output)` of the close of the landing of `sha` asked with its leases taken as over, in this process."""
    with mock.patch.multiple(di, check_unleased=lambda *_args: (True, "planted"), test_late_records_lease=lambda *_args: True):
        return w.run_verb(w.a, "close", di.FX_BUILD, sha)


def check_review_range(w, sha, pin):
    """DEPL-dShippedRelease-51 AC1 and AC2 over the arguments `pin` printed for the landing of `sha` from the clone `a`, a close
    commit on the merge the lander prepared, landed by the lander: the base is the tip its outcome record names, and the
    range from there holds the merge's content beside the close's record, where the range from the close's own parent holds
    the record alone. That is the rule for every range derived from a landed commit."""
    held = dict(ln.split(": ", 1) for ln in di.resolve_outcome_path(sha, w.a).read_text(encoding="utf-8").splitlines())
    parent, merges = read_git(w.a, "rev-parse", sha + "^1")[1], read_git(w.a, "rev-list", "--merges", sha + "^@", "--not", held[
        "landing_prior_tip"])[1].split()
    w.check("DEPL-dShippedRelease-51 AC1: over a close on a prepared merge the base is the recorded tip before the push",
            merges == [parent] and pin.get("base-source") == "recorded" and pin["base"] == held["landing_prior_tip"] != parent,
            (pin, held, merges))
    whole, close = (read_git(w.a, "diff", "--name-only", base, sha)[1].splitlines() for base in (pin["base"], parent))
    w.check("DEPL-dShippedRelease-51 AC2: that range holds the merge's work and the close's record, the close's own parent the "
            "record alone", {"memory/builds/%s/own.txt" % di.FX_BUILD, FX_RUN} <= set(whole) and close == [FX_RUN], (whole, close))
    check_review_derived(w, sha, pin, parent)


def run_landing_pin(w, sha, home=None, clone=None):
    """The process `review_pin.py --landing <sha>` run in `clone`, the clone `a` where none is given, the module at `home` or the shipped
    one."""
    home = home or di.resolve_kit_dir("workflows", "review_pin.py", KIT)
    return subprocess.run([sys.executable, str(home / "review_pin.py"), "--landing", sha], cwd=str(clone or w.a), stdin=subprocess.DEVNULL,
                          capture_output=True, encoding="utf-8", errors="replace", timeout=di.WAIT_BOUND_S)


def check_review_derived(w, sha, pin, merge):
    """DEPL-dShippedRelease-52 AC1 and AC2 over that landing, a close on `merge`, once its outcome record is deleted, and from
    the clone `b`, which never held one: the verb derives the tip the record named and says so, and the pin is `pin`, its
    source apart. Then a commit the default branch contains and no landing ended on, the merge's second parent."""
    record = di.resolve_outcome_path(sha, w.a)
    kept = record.read_bytes()
    record.unlink()
    for name, clone in (("where the record was deleted", w.a), ("on a second node", w.b)):
        rc, said = w.run_verb(clone, "outcome", sha)
        got = dict(ln.split(": ", 1) for ln in said.splitlines() if ": " in ln)
        w.check("DEPL-dShippedRelease-52 AC1: %s the outcome holds the merge's first parent, derived, and not the commit under the "
                "close" % name, (rc, got.get("from"), got.get("landing_prior_tip"), got.get("prior-source")) ==
                (0, "remote", pin["base"], "prior-derived") and pin["base"] != merge, (rc, got, merge))
    p = run_landing_pin(w, sha)
    got = json.loads(p.stdout) if p.returncode == 0 else p.stderr
    w.check("DEPL-dShippedRelease-52 AC2: and the review is pinned from that base, which reads prior-derived",
            got == {**pin, "base-source": "prior-derived"}, (got, pin))
    record.write_bytes(kept)
    inner = read_git(w.a, "rev-parse", merge + "^2")[1]
    rc, said = w.run_verb(w.a, "outcome", inner)
    w.check("DEPL-dShippedRelease-52 S1: a commit of the build that no landing ended on has its class and no tip, and says why", rc == 0
            and "class: landed-ungated\nlanding_prior_tip: -\nprior-source: prior-underived · %s is not on the first-parent line" % inner
            in said, (rc, said))


def check_derived_tips(w):
    """DEPL-dShippedRelease-52 S1 over histories planted in the clone `a` alone, each a landing the graph is asked about: what
    `derive_landing_prior_tip` answers for it, or what it is refused with, and never the first parent of a merge that the
    lander did not prepare. The last two are read in one shallow clone, cut at the prepared merge and then below it."""
    base, tree = read_git(w.a, "rev-parse", "HEAD", "HEAD^{tree}")[1].split()

    def write_planted(subject, *parents):
        argv = [word for parent in parents for word in ("-p", parent)]
        return run_fixture_git(w.a, "commit-tree", tree, *argv, "-m", subject)

    def read_tip(sha, clone=w.a):
        try:
            return di.derive_landing_prior_tip(sha, clone)
        except ValueError as e:
            return str(e)
    lander = "merge: fx — land onto %s/main at %s"
    work, more = write_planted("work", base), write_planted("more", base)
    merge = write_planted(lander % (FIXTURE_REMOTE, base[:8]), base, work)
    close = write_planted("the close", merge)
    onto = write_planted("a build's work over it", close)
    next_close = write_planted("the next close", write_planted(lander % (FIXTURE_REMOTE, close[:8]), close, more))
    wrong = write_planted(lander % (FIXTURE_REMOTE, more[:8]), base, more)
    for what, sha, want in (
            ("a close on a prepared merge", close, base), ("the next landing, over it", next_close, close),
            ("an octopus merge the lander's subject names", write_planted(
                "its close", write_planted(lander % (FIXTURE_REMOTE, base[:8]), base, work, more)), base),
            ("a close that is itself a merge", write_planted("Merge branch 'records'", close, more), base),
            ("an attended landing with no merge of its own", onto, base),
            ("an attended landing's reconcile, a build's commit its first parent", write_planted(
                "Merge %s/main into main (push-main reconcile)" % FIXTURE_REMOTE, onto, next_close), base),
            ("a merge that names another tip than its first parent", wrong, "under %s the merge %s does not name its own first parent "
             "as the tip it was made on" % (wrong, wrong[:8]))):
        got = read_tip(sha)
        w.check("DEPL-dShippedRelease-52 S1: %s" % what, got == want != read_git(w.a, "rev-parse", sha + "^1")[1], (got, want))
    alone = write_planted("a merge the lander did not prepare", write_planted("a root"), more)
    none = "no merge the lander prepared is on the first-parent line of %s"
    w.check("DEPL-dShippedRelease-52 S1: a merge of any other subject alone is refused", read_tip(alone) == none % alone, read_tip(alone))
    check_range_reads(w, base, merge, close, onto, more)
    run_fixture_git(w.a, "update-ref", "refs/heads/fx-cut", close)
    cut = w.top / "cut"
    run_fixture_git(w.top, "clone", "-q", "--no-checkout", "--depth", "2", "--branch", "fx-cut", w.a.as_uri(), cut.as_posix())
    got = [read_tip(close, cut)]
    run_fixture_git(cut, "fetch", "-q", "--depth", "3", "origin", "fx-cut")
    got += [read_tip(close, cut)]
    run_fixture_git(w.a, "update-ref", "-d", "refs/heads/fx-cut")
    w.check("DEPL-dShippedRelease-52 S1: a shallow clone cut at the prepared merge is refused, and one that holds its parents answers",
            got == [none % close + ", as far as this shallow clone holds it", base], got)


def check_range_reads(w, base, merge, close, onto, off):
    """DEPL-dShippedRelease-90 S2 with no landing made: which openings `test_report_names_landing` takes for the landing of `onto`,
    commits on `close` with no merge of their own, on the node whose lander recorded `close` as the tip before it, and on one
    that derives `base` from the merge `merge` under it. No honest report is another landing's on either: the wider range passes
    on both, and one that may start at the tip this node cannot tell is no answer there, which the term calls unpinned. `off` is
    a commit of no such history. An end that is a name is a range no node can compare, and a report whose first line binds it as no
    review of a diff names no landing, whatever its range (DEPL-dShippedRelease-112). Each opening is read once, by the review
    harness kit's own process, and each node's pin is planted."""
    record, graph = (close, di.PIN_RECORDED), (base, di.PRIOR_DERIVED)

    def read_facts(stated, binding="**Serves:** diff-review "):
        text = render_report_fault(render_review_report(close, onto, "CLEAN"), "**Serves:** diff-review ", binding)
        return di.read_report_facts(render_report_fault(text, "%s...%s" % (close[:8], onto[:8]), stated), w.a)

    def read_named(facts, pin, sha=onto):
        with mock.patch.object(di, "read_pin_range", lambda *_args: pin):
            try:
                return di.test_report_names_landing(facts, "CLEAN", sha, w.a)
            except (di.RangeUnpinned, di.RangeUnreadable) as e:
                return str(e)
    past = "this node holds no outcome record of %s, and its review starts at %%s, past the tip %s that is derived here" % (
        onto[:8], base[:8])
    whole, unread = "%s...%s" % (close, onto), "range unreadable"
    got, want = {}, {
        "the recorded tip": (whole, True, past % close[:8]), "the derived tip": ("%s...%s" % (base, onto), True, True),
        "two dots and short ends": ("%s..%s" % (base[:7], onto[:9]), True, True), "capitals": (whole.upper(), True, past % close[:8]),
        "one range in two lengths": ("%s` and `%s...%s" % (whole, close[:9], onto[:9]), True, past % close[:8]),
        "a start inside another landing": ("%s...%s" % (merge, onto), False, past % merge[:8]),
        "a start off its history": ("%s...%s" % (off, onto), False, False), "another end": ("%s...%s" % (base, close), False, False),
        "two ranges": ("%s` and `%s...%s" % (whole, base, close), False, False), "two starts": (
            "%s` and `%s...%s" % (whole, base, onto), False, False),
        "HEAD": (close + "...HEAD", unread, unread), "a branch and two dots": ("main..%s" % onto, unread, unread),
        "HEAD beside the range": ("%s...HEAD`, which is `%s" % (close, whole), True, past % close[:8]),
        "six digits": ("%s...%s" % (close[:6], onto), False, False), "a last end of six": ("%s...%s" % (close, onto[:6]), False, False),
        "none": ("", False, False)}
    for what, (stated, _recorded, _derived) in want.items():
        facts = read_facts(stated)
        got[what] = (stated, read_named(facts, record), read_named(facts, graph))
    w.check("DEPL-dShippedRelease-90 S2: a report names a landing by the one range its opening states, and an honest one is another "
            "landing's on no node", got == want, {what: said for what, said in got.items() if said != want[what]})
    got = {binding: [read_named(read_facts(stated, binding), record) for stated in (whole, close + "...HEAD")] for binding in (
        "**Serves:** spec-audit ", "**Serves:** ", "A review of ")}
    w.check("DEPL-dShippedRelease-112 S1: a report that its first line binds as no review of a diff names no landing, by the range of "
            "it or by none that reads", list(got.values()) == [[False, False]] * 3, got)
    got = read_named(read_facts("%s...%s" % (merge, close)), (base, di.PIN_RECORDED), close)
    w.check("DEPL-dShippedRelease-90 S2: the records of a close alone are no review of its landing", got is False, got)


def check_review_owed(w, sha):
    """DEPL-dShippedRelease-14 AC2 and AC6 over the landing of `sha` from the clone `a`, `review.deploy` being `owed`: the review
    is fired after the push and holds the close, asked again it is held on and not fired (DEPL-dShippedRelease-60 AC2), no word
    outside the field's two passes lets it by, and a clean report of that pinned range disposes it, not a byte of the report written
    (DEPL-dShippedRelease-111 AC1) -> the report's path, which the records landing after this has to carry, and how many reviews were
    fired."""
    rc, said = run_deploy(w, w.a, "review", di.FX_BUILD, sha)
    pin = {key: "" for key in ("base", "head")}
    for ln in said.splitlines():
        pin = json.loads(ln) if ln.startswith('{"kind"') else pin
    w.check("DEPL-dShippedRelease-14 AC2: with the landing on the remote its review is fired by the driver's trigger, pinned, and "
            "held", rc == 3 and w.read_ref(di.FX_MAIN) == sha and '"trigger": "owed"' in said and pin["head"] == sha and
            dict(read_record(w, w.a, sha)[2])["review"] == "pending", (rc, said))
    check_review_range(w, sha, pin)
    first = said
    rc, said = w.run_verb(w.a, "review", di.FX_BUILD, sha)
    fired = (first + said).count('"trigger": ')
    w.check("DEPL-dShippedRelease-60 AC2: asked again with no disposal it exits 3 on the same arguments, and one review was fired",
            (rc, fired, said.splitlines()[1:]) == (3, 1, ["review — %s · pending · fired already" % sha[:8], first.splitlines()[-1]]) and
            said.startswith("wait — %s · %s · " % (di.REVIEW_WAIT, sha)), (rc, fired, said))
    rc, said = run_reviewed_close(w, sha)
    w.check("DEPL-dShippedRelease-14 AC2: and it holds the close, named", rc == 3 and "close — %s · held · check_landing_review · pending\n" %
            di.FX_BUILD in said, (rc, said))
    fields = {key: "x" for key in di.LANDING_FIELDS}
    for value, want in (("lgtm", "forged"), ("disposed", "forged · path"), ("disposed · x finding(s) · r.md", "forged · path"),
                        ("disposed · 0 finding(s) · ", "forged · path"), ("not-placed", "forged"), ("", "forged"), (None, "forged"),
                        ("pending", "pending"), ("unfired", "unfired")):
        kept = {k: v for k, v in fields.items() if k != "review"} if value is None else {**fields, "review": value}
        with mock.patch.object(di, "read_landing", lambda *_args, kept=kept: (di.RECORDED, kept)):
            got = di.check_landing_review(di.FX_BUILD, sha, w.a)
        w.check("DEPL-dShippedRelease-14 S2: the field %r holds the close" % value, got == (False, want), got)
    for state, why in ((di.REFUSED, "it has the missing field(s) review"), (di.DEAD, "the remote did not answer"), (di.ABSENT, None)):
        with mock.patch.object(di, "read_landing", lambda *_args, state=state, why=why: (state, why)):
            got = di.check_landing_review(di.FX_BUILD, sha, w.a)
        w.check("DEPL-dShippedRelease-14 S2: so does a record that reads %s" % state, not got[0] and "the landing record is " + state in got[1], got)
    write_landing_plant(w, sha, core="green", review="lgtm")
    rc, said = run_reviewed_close(w, sha)
    w.check("DEPL-dShippedRelease-14 AC2: a planted lgtm holds it", rc == 3 and "held · check_landing_review · forged\n" in said, (rc, said))
    write_landing_plant(w, sha, core="green", review="pending")
    report = write_review_report(w, render_review_report(pin["base"], pin["head"], "CLEAN"))
    blob = read_git(w.a, "hash-object", "--no-filters", "--", report)
    rc, said = w.run_verb(w.a, "dispose-landing", sha, report)
    stood = read_git(w.a, "hash-object", "--no-filters", "--", report)
    w.check("DEPL-dShippedRelease-111 AC1: the disposal leaves the bytes of a report the harness's opening heads", blob[0] == 0 and
            stood == blob, (blob, stood))
    held = dict(read_record(w, w.a, sha)[2])["review"]
    w.check("DEPL-dShippedRelease-14 AC6: a clean report disposes it with no finding", (rc, held) == (
        0, "disposed · 0 finding(s) · " + report), (rc, held, said))
    rc, said = run_reviewed_close(w, sha)
    w.check("DEPL-dShippedRelease-73 S2: a report no landing has brought to the default branch yet holds the close", rc == 3 and
            "held · check_landing_review · forged · path\n" in said, (rc, said))
    return report, fired


#: How `derive_report_path` answers each `(base_dir, report)` over the toplevel `C:/x`: the path left of it, or True where it is refused
#: and named. The first table holds on each platform, the others on the one that names them.
FX_SPELLINGS = {
    ("C:/x", "C:\\x\\memory\\a.md"): "memory/a.md", ("C:/x", "c:/x/memory/a.md"): "memory/a.md", ("C:/X", "C:/x/memory/a.md"): "memory/a.md",
    ("c:\\x\\", "C:/x/memory/A.md"): "memory/A.md", ("C:\\", "c:/memory/a.md"): "memory/a.md", (".", "C:/x/memory/a.md"): "memory/a.md",
    ("w", "C:/x/w/a.md"): "a.md", ("", "C:/x/a.md"): "a.md", ("/srv/x", "/srv/x/memory/a.md"): "memory/a.md",
    ("//host/x", "\\\\host\\x\\a.md"): "a.md", ("C:/x", "memory/a.md"): "memory/a.md", ("C:/x", "memory\\a.md"): "memory/a.md",
    ("C:/x", "./memory/a.md"): "memory/a.md", ("C:/x", "C:a.md"): "C:a.md", ("C:/x", "C:/x//memory/a.md"): "memory/a.md",
    ("C:/x", "C:/x/memory/../a.md"): "a.md", ("C:/x", "C:/x/a.md/"): "a.md", ("C:/x", "C:/y/../x/a.md"): "a.md",
    ("C:/x", "../x/a.md"): True, ("C:/x", "C:/x2/memory/a.md"): True, ("C:/x", "C:/x"): True, ("C:/x", "D:/x/a.md"): True,
    ("C:/x", "C:/x/../y/a.md"): True, ("C:/x", "C:/x//..\\y/a.md"): True, ("C:/x/LONGNA~1", "C:/x/long name here/a.md"): True,
    ("C:/x", "/x/a.md"): True}
FX_SPELLINGS_OF = {
    "nt": {("C:/x", "/c/x/memory/a.md"): "memory/a.md", ("/c/x/", "C:/x/memory/A.md"): "memory/A.md", ("/srv/x", "/srv/X/a.md"): "a.md"},
    "posix": {("C:/x", "/c/x/memory/a.md"): True, ("/c/x", "/c/x/a.md"): "a.md", ("/c/x", "/c/X/a.md"): True, ("/srv/x", "/srv/X/a.md"): True}}


def check_review_values(w):
    """DEPL-dShippedRelease-14 AC3: which value of `review.deploy` fires a landing's review, over a build with a Tier-2 unit and
    one with none, and with what cause; and a breakpoint placed before the notice under `off`. Then what the verb does with each
    value the field can hold, and where the trigger or the write of the field fails (DEPL-dShippedRelease-60 S1). The policy, the
    tiers and the record are planted, the breakpoints derived by the loop kit's own rule. Then the placement read at each of
    two landed commits, and the spellings of a report's path (DEPL-dShippedRelease-73 S1 and S2) and of its verdict."""
    import breakpoints
    sha, values = "1" * 40, breakpoints.read_policy_values(w.a)
    record = {**dict.fromkeys(di.LANDING_FIELDS, "x"), "builds": di.FX_BUILD, "review": "unfired"}

    def run_review(value, tier, members=(), held="unfired", pin=(0, ["the pin"]), trigger=(0, ["fired"]), wrote="", flags=()):
        fired, set_to = [], []
        with mock.patch.multiple(breakpoints, read_policy_values=lambda *_args: {**values, "review.deploy": value},
                                 read_build_headers=lambda *_args: [("TOOL-fixture-1", "CLOSED", tier)],
                                 build_commit_tree=lambda root, *_args: contextlib.nullcontext(root),
                                 read_attendance_override=lambda _build, _root, value, _known: (value, []),
                                 read_tag_policy=lambda *_args: list(members)), \
                mock.patch.multiple(di, read_landing=lambda *_args: (di.RECORDED, {**record, "review": held}),
                                    run_kit_verb=lambda *_args: pin, set_waits_closed=lambda *_args: None,
                                    run_queue_driver=lambda _root, script, *args: fired.append(args) or trigger,
                                    write_review_wait=lambda *_args, again=False: "a new wait" if again else "a wait",
                                    write_core_fields=lambda _sha, fields, *_args: set_to.append(fields["review"]) or wrote):
            rc, said = w.run_verb(w.a, "review", di.FX_BUILD, sha, *flags)
        return rc, fired, set_to, said
    for value in breakpoints.REVIEW_VALUES:
        for tier in ("2", "1"):
            owed = value == "owed" or (value, tier) == ("owed-above-tier", "2")
            rc, fired, set_to, said = run_review(value, tier)
            w.check("DEPL-dShippedRelease-14 AC3: %s over a Tier-%s unit %s" % (value, tier, "fires one" if owed else "places none"),
                    (rc, fired, set_to) == ((3, [(di.FX_BUILD, sha, "owed")], ["pending"]) if owed else
                                            (0, [], ["not-placed · review.deploy=%s" % value])) and ("the pin" in said) == owed,
                    (rc, fired, set_to, said))
    rc, fired, set_to, said = run_review("off", "1", ["item.deploy.notify"])
    w.check("DEPL-dShippedRelease-14 AC3: a breakpoint placed before the notice fires it under off, its cause the placement",
            (rc, fired, set_to) == (3, [(di.FX_BUILD, sha, "placement")], ["pending"]), (rc, fired, set_to, said))
    rc, fired, set_to, said = run_review("off", "1", ["item.deploy.record"])
    w.check("DEPL-dShippedRelease-14 S1: one placed before another item is no review of the landing", (rc, fired) == (0, []), (rc, fired, said))
    head, call = "review — %s · " % sha[:8], (di.FX_BUILD, sha, "owed")
    for held, want, line in (("disposed · 2 finding(s) · r.md", 0, head + "disposed · 2 finding(s) · r.md\n"),
                             (FX_REVIEWED, 0, head + FX_REVIEWED + "\n"), ("pending", 3, "a wait\n" + head + "pending · fired already\nthe pin\n")):
        got = run_review("owed", "2", held=held)
        w.check("DEPL-dShippedRelease-60 S1: under owed a field that holds %s fires nothing and is not written" % held.split(" ")[0],
                got == (want, [], [], line), got)
    got = run_review("owed", "2", held="pending", flags=["--refire"])
    w.check("DEPL-dShippedRelease-106 S49: --refire fires a pending one once more, on a clock of its own", got == (3, [call], [
        "pending"], "fired\na new wait\n" + head + "pending · owed\nthe pin\n"), got)
    got = [run_review("owed", "2", held=held, flags=["--refire"]) for held in ("unfired", FX_REVIEWED, "disposed · 2 finding(s) · r.md")]
    w.check("DEPL-dShippedRelease-106 S49: and refuses any other, firing nothing", all(one[:3] == (2, [], []) and
            "only one that reads pending is fired again" in one[3] for one in got), got)
    got = run_review("owed", "2", held="pending", pin=(2, ["REFUSED, planted"]))
    w.check("DEPL-dShippedRelease-60 S1: one fired already is held on where this node cannot pin it, and says why",
            got == (3, [], [], "a wait\n" + head + "pending · fired already\nREFUSED, planted\n"), got)
    for held in ("lgtm", "disposed", "not-placed", ""):
        got = run_review("owed", "2", held=held)
        w.check("DEPL-dShippedRelease-60 S1: a value no item writes, %r, is refused and fires nothing" % held, got[:3] == (2, [], []) and
                "holds the review %r, which no item writes" % held in got[3], got)
    got = run_review("owed", "2", trigger=(1, ["refused"]))
    w.check("DEPL-dShippedRelease-60 S1: a trigger that refuses is its own exit, the field not written", got[:3] == (1, [call], []), got)
    got = run_review("owed", "2", wrote=di.NOT_RECORDED)
    w.check("DEPL-dShippedRelease-60 S1: a field not written after the trigger is exit 2, and no review is said to be open", got[:3] ==
            (2, [call], ["pending"]) and head not in got[3], got)
    got = run_review("owed", "2", pin=(2, ["REFUSED, planted"]))
    w.check("DEPL-dShippedRelease-60 S1: a landing nobody can pin fires no review", got[:3] == (2, [], []) and "planted" in got[3], got)
    folder, stood = "memory/builds/%s/reviews/" % di.FX_BUILD, read_git(w.a, "rev-parse", "HEAD")[1]
    spelled = [name for name in ("r.md", "../../%s/reviews/r.md" % di.FX_TWO, "../reviews/r.md", "../README.md", "deep/r.md", "./r.md",
                                 "/r.md", "", "..", "a:r.md", "a\\r.md", "r.md\nx", "r", "r.txt", "r.md.bak", "r.MD")
               if di.test_report_path(folder + name, di.FX_BUILD, w.a)]
    spelled += [path for path in ("r.md", "./%sr.md" % folder, folder.replace("reviews/", "r.md"), folder.replace("reviews/", "reviews.md"),
                                  folder.replace("/%s/" % di.FX_BUILD, "/%s/" % di.FX_TWO) + "r.md")
                if di.test_report_path(path, di.FX_BUILD, w.a)]
    w.check("DEPL-dShippedRelease-73 S2 and DEPL-dShippedRelease-83 S1: a report is named by a plain path directly under its build's "
            "reviews folder", spelled == ["r.md"], spelled)
    got, want = {}, {}
    for platform, more in FX_SPELLINGS_OF.items():
        want[platform], got[platform] = {**FX_SPELLINGS, **more}, {}
        with mock.patch.object(os, "name", platform):
            for base_dir, report in want[platform]:
                try:
                    got[platform][base_dir, report] = di.derive_report_path(report, base_dir, "C:/x")
                except ValueError as e:
                    got[platform][base_dir, report] = str(e) == "report outside %s · %s" % (
                        di.derive_review_tree(base_dir, "C:/x"), report) or str(e)
    w.check("DEPL-dShippedRelease-133 AC3 and DEPL-dShippedRelease-144 AC9: a report path in each spelling is reduced, or refused by its name, "
            "and a folder of one letter is a drive on Windows alone", got == want, {
                (platform, key): (said, want[platform][key]) for platform, row in got.items() for key, said in row.items() if said != want[platform][key]})
    tails = {"r.md": "r.md", "/r.md": "r.md", "./r.md": "r.md", "../reviews/r.md": "r.md", "r.md/": "r.md", "deep/r.md": "", "deep\\r.md": "",
             "a:r.md": "", "r.txt": "", "": "", "../r.md": "", "../../%s/reviews/r.md" % di.FX_TWO: ""}
    taken = {name: [path.removeprefix(folder) if di.test_report_path(path, di.FX_BUILD, w.a) else "" for path in (
        di.derive_report_path("%s/%s%s" % (base_dir, folder, name), base_dir, "C:/y") for base_dir in ("C:/x", "/srv/x"))] for name in tails}
    w.check("DEPL-dShippedRelease-133 S1 and DEPL-dShippedRelease-144 S28: the path rule lets by a reduction that ends directly in the folder of "
            "the build's reports, and no other", taken == {name: [left] * 2 for name, left in tails.items()}, taken)
    check_verdict_reads(w)
    run_fixture_git(w.a, "checkout", "-q", "--detach")
    specs = di.render_fixture_specs(di.FX_BUILD, ["CLOSED"])
    shas = [di.write_fixture_commit(w.a, files, "a landing") for files in (
        {**specs, ".governance/policy.toml": '[review]\ndeploy = "owed-above-tier"\n'},
        {path: text.replace("Tier-1", "Tier-2") for path, text in specs.items()},
        {".governance/policy.toml": '[review]\ndeploy = "off"\nbreakpoints = ["item.deploy.notify"]\n'})]
    *causes, placed = [di.read_review_cause(di.FX_BUILD, landed, w.a) for landed in (stood, *shas)]
    named = [b["name"] for b in breakpoints.read_breakpoints(di.FX_BUILD, w.a, at=shas[-1]) if b["position"] == "item.deploy.notify"]
    w.check("DEPL-dShippedRelease-80 S1: a member of review.breakpoints places the landing's review under off, known by its place and its "
            "disposer, its row being named otherwise", (placed, named) == ("placement", ["breakpoint"]), (placed, named))
    w.check("DEPL-dShippedRelease-73 S1: the placement is read of the landed commit, its policy and its build's tiers, and not of the "
            "tree as it is", causes == [None, None, "owed"], causes)
    run_fixture_git(w.a, "checkout", "-q", "-f", stood)


def check_verdict_reads(w):
    """DEPL-dShippedRelease-84 S1 and S3 with no landing: what `read_report_verdict` makes of each spelling of the line, then AC3,
    the closed set held equal to the one the hygiene script grades, over this tree, over a scratch copy of that script changed in
    each way the two could drift, and with no such kit. DEPL-dShippedRelease-118 S4 asks the same of the row verdicts, over the
    review harness's own script, which a fifth word can enter in three places, and DEPL-dShippedRelease-135 S1 of the words of a
    clean return, over that script too, and DEPL-dShippedRelease-142 S1 of how its key is put together."""
    whole = render_review_report("1" * 40, "2" * 40, "CLEAN")
    clean, spelled = "## Verdict: CLEAN", {
        "## Verdict: CLEAN": "CLEAN", "## Verdict: CLEAN WITH FIXES \t": "CLEAN WITH FIXES", "## Verdict:BLOCKED\r": "BLOCKED",
        "": None, "## Verdict": None, "## Verdict:": None, "## Verdict: ": None, "## Verdict: fine": None, "## Verdict: clean": None,
        "## Verdict: BLOCKED - 2 blockers": None, "## Verdict: CLEAN CLEAN": None, "### Verdict: CLEAN": None, " ## Verdict: CLEAN": None}
    spelled.update({"%s\n%s" % pair: None for pair in ((clean, clean), (clean, "## Verdict: BLOCKED"), (clean, "## Verdict:"))})
    got = {line: di.read_report_verdict(render_report_fault(whole, clean, line)) for line in spelled}
    w.check("DEPL-dShippedRelease-84 S1: a report states a verdict by one line alone, and only a member of the closed set", got == spelled, {
        line: said for line, said in got.items() if said != spelled[line]})
    asks, writes = "enum: ['confirmed', 'refuted', 'uncertain'] }", "verdict: v && ['confirmed', 'refuted', 'uncertain'].indexOf("
    for case, label, faults in (
            ("verdicts-one-set", "DEPL-dShippedRelease-84 AC3: the closed set is the one this tree's hygiene script grades", (
                ("CLEAN respelled", 'v != "CLEAN" ', 'v != "CLEANED" '), ("no compare", 'v != "', 'v == "'),
                ("a fourth verdict", 'v != "CLEAN" ', 'v != "CLEAN" && v != "HELD" '))),
            ("row-verdicts-one-set", "DEPL-dShippedRelease-118 S4: the row verdicts are the ones this tree's review harness writes", (
                ("a fifth word asked for", asks, asks.replace("]", ", 'stale']")),
                ("a fifth word written", writes, writes.replace("]", ", 'stale']")),
                ("the word for none respelled", "v.verdict : 'unverified',", "v.verdict : 'unjudged',"),
                ("no list asked for", "const VERDICT_SCHEMA = {", "const ANSWER_SCHEMA = {"),
                ("no list written", writes, "verdict: renderVerdict("))),
            ("clean-words-one-set", "DEPL-dShippedRelease-135 S1: the words of a clean return are the ones this tree's review harness "
             "returns", (
                 ("the note of no finding respelled", ": 'clean: 0 findings'", ": 'clean: no findings'"),
                 ("the note of every finding refuted respelled", ": 'all findings adjudicated and refuted',", ": 'all refuted',"),
                 ("the exit respelled", ": { exit: 'complete', key: reviewKey, pending: pendingLabels", ": { exit: 'done', pending: []"),
                 ("the kind respelled", "a.kind === undefined ? 'diff-review'", "a.kind === undefined ? 'diff'"),
                 ("the line respelled", "return `review-shape kind=", "return `shape kind="),
                 ("no line", "function renderShapeLine(fields) {", "function renderShape(fields) {"),
                 ("the key respelled", "return `${kind}-r${round}-", "return `${kind}-round${round}-"),
                 ("the ends of the key cut shorter", "String(b).slice(0, 12) + '-'", "String(b).slice(0, 8) + '-'")))):
        name, _held, kit, script, _read = di.VERDICT_SETS[case]
        shipped, got = di.resolve_kit_dir(kit, script, KIT), {}
        text = (shipped / script).read_text(encoding="utf-8")
        for what, old, new in (("as it is", "", ""), *faults):
            home = w.top / case / what.replace(" ", "-")
            write_fixture_files(home / shipped.name, {script: text.replace(old, new)})
            got[what] = di.check_verdict_set(case, home / KIT.name)
        got["no kit"] = di.check_verdict_set(case, w.top / case / "none" / KIT.name)
        w.check(label, di.check_verdict_set(case) == got["as it is"] == (True, "held"), (di.check_verdict_set(case), got))
        w.check("%s, and a scratch copy of that script which states another set is a miss that names %s" % (label.partition(":")[0], name),
                all(old in text and not got[what][0] and name in got[what][1] for what, old, _new in faults), got)
        w.check("%s, and with no such kit it says that it graded nothing" % label.partition(":")[0], got["no kit"] == (
            True, "not graded · no %s kit" % kit), got["no kit"])


def check_row_reads(w):
    """DEPL-dShippedRelease-118 S1 and S3 with no landing: which words in the verdict cell say that nobody judged that finding, and that
    the close and `dispose-landing` both refuse a report which has one, whatever its verdict and whatever else its table lists. The
    table is read once, by the review harness kit's `--facts`, and its rows are taken from there."""
    words = ("confirmed", "refuted", "uncertain", "unverified", "lgtm", "-", "", "Confirmed", "**refuted**", "confirmed refuted")
    text = render_review_report("2" * 40, "1" * 40, "CLEAN WITH FIXES", list(enumerate(words)))
    facts = di.read_report_facts(text, w.a)
    rows = dict(zip(words, facts["rows"]))
    flagged = [words[int(row["id"])] for row in di.check_row_verdicts(facts["rows"])]
    w.check("DEPL-dShippedRelease-118 S1: every row is flagged but one that reads confirmed or refuted", flagged == list(words[2:]) and
            di.check_row_verdicts([]) == [], flagged)
    got, want = {}, {}
    for listed in (("confirmed", "refuted"), *((word, "confirmed", "refuted") for word in words[2:]), ("uncertain",), words):
        held = {**facts, "rows": [rows[word] for word in listed]}
        count, odd = listed.count("confirmed"), len([word for word in listed if word not in words[:2]])
        for verdict in ("CLEAN", "CLEAN WITH FIXES", *(["BLOCKED"] if count else [])):
            stated = render_report_fault(text, "## Verdict: CLEAN WITH FIXES", "## Verdict: " + verdict)
            try:
                said = "%d filed" % len(di.parse_confirmed_findings(stated, held))
            except ValueError as e:
                said = str(e)
            with mock.patch.multiple(di, read_landing_report=lambda *_args, count=count, stated=stated: (count, "r.md", stated),
                                     read_report_facts=lambda *_args, held=held: held, test_report_names_landing=lambda *_args: True):
                closed = di.check_review_field(di.FX_BUILD, "1" * 40, "disposed · %d finding(s) · r.md" % count, w.a)
            got[listed, verdict] = said, closed
            want[listed, verdict] = ("%d finding(s) not adjudicated" % odd, "forged · count") if odd else ("%d filed" % count, "")
    w.check("DEPL-dShippedRelease-118 S2 and S3: a report with a row nobody judged is refused with how many there are, and its count of "
            "the rest is forged", got == want, {key: (said, want[key]) for key, said in got.items() if said != want[key]})


@mock.patch.object(di, "test_report_names_landing", lambda *_args: True)
def check_review_unjudged(w):
    """DEPL-dShippedRelease-118 AC1 to AC3 over a landing planted at the head of the clone `a`, its review `pending` and its bar green.
    `dispose-landing` over a report with one confirmed finding beside one that nobody judged, in each word for that, and beside two of
    a word that is no verdict: each files nothing and leaves the field. So does one whose table lost every row, under a verdict that says
    something was found and under a clean one, and one that says so over a refuted row alone (DEPL-dShippedRelease-136 AC1 and AC2).
    So does one of two confirmed findings whose second row stands under a blank line, or lost a cell (DEPL-dShippedRelease-137 AC2),
    and one whose line under the head is gone (DEPL-dShippedRelease-143 AC2): read by place, its first finding would be that line.
    None of the three has a line of the harness's, so what is left of its table would be its count.
    The field set by hand to the first of them, and to the first that lost its rows, which the default
    branch holds, holds the close by the term `count`. Then a clean report over that one refuted row is disposed at no finding
    (DEPL-dShippedRelease-136 AC3). Last, the first report with its finding refuted files the one beside it and is
    disposed, so the word alone was what refused it. No review was pinned here, so each report's range is taken as this landing's.
    WHAT IT DOES NOT CHECK: the owner's answer to a review that is held on, which `check_reason_record` drives."""
    sha = read_git(w.a, "rev-parse", "HEAD")[1]
    head, folder = "dispose — %s · " % sha[:8], "memory/builds/%s/reviews/" % di.FX_BUILD

    def read_state():
        """What a refusal has to leave as it was: the requests filed, and the review the landing record holds."""
        filed = {p.name: p.read_bytes() for p in (w.a / ".git/requests").glob("*")}
        return filed, [ln for ln in read_record(w, w.a, sha)[1].splitlines() if ln.startswith("review\t")]

    def render_words(*rest):
        return render_review_report("2" * 40, sha, "CLEAN WITH FIXES", list(enumerate(("confirmed", *rest), 1)))
    write_landing_plant(w, sha, core="green", review="pending")
    for ac, *rest in (("AC1", "unverified"), ("AC1", "uncertain"), ("AC2", "lgtm", "lgtm")):
        rc, said = w.run_verb(w.a, "dispose-landing", sha, write_review_report(w, render_words(*rest)))
        state = read_state()
        w.check("DEPL-dShippedRelease-118 %s: a report with %d %s row(s) beside a confirmed one files nothing, and the review stays "
                "pending" % (ac, len(rest), rest[0]), (rc, said) == (2, "%s%d finding(s) not adjudicated\n" % (head, len(rest))) and
                state == ({}, ["review\tpending"]), (rc, said, state))
    lost, refuted = render_rows_lost("2" * 40, sha, "CLEAN WITH FIXES"), [(1, "refuted")]
    for ac, what, text, line in (
            ("AC1", "that found something and whose table lost every row", lost, "table holds no row"),
            ("AC1", "that is clean and whose table lost every row", render_rows_lost("2" * 40, sha, "CLEAN"), "table holds no row"),
            ("AC2", "that found something and lists a refuted finding alone", render_review_report(
                "2" * 40, sha, "CLEAN WITH FIXES", refuted), "no confirmed row under CLEAN WITH FIXES")):
        rc, said = w.run_verb(w.a, "dispose-landing", sha, write_review_report(w, text))
        state = read_state()
        w.check("DEPL-dShippedRelease-136 %s: a report %s files nothing, and the review stays pending" % (ac, what), (rc, said) == (
            2, head + line + "\n") and state == ({}, ["review\tpending"]), (rc, said, state))
    two = render_words("confirmed")
    cut = render_report_fault(two, "\n| 2 |", "\n\n| 2 |")
    for ac, what, text, why in (
            ("137 AC2", "with a blank line between them", cut, "line %d is a row below the end of the table" % (
                cut[:cut.index("\n| 2 |")].count("\n") + 2)),
            ("137 AC2", "and a cell of the second one gone", render_report_fault(two, "| 2 | fx |", "| 2 |"),
             "row 2 holds %d cells against %d columns" % (len(FX_COLUMNS) - 1, len(FX_COLUMNS))),
            ("143 AC2", "and no line between them and the head", render_report_fault(two, "|---" * len(FX_COLUMNS) + "|\n", ""),
             "the appendix has no separator line")):
        report = write_review_report(w, text)
        rc, said = w.run_verb(w.a, "dispose-landing", sha, report)
        state = read_state()
        w.check("DEPL-dShippedRelease-%s: a report of two confirmed findings %s files nothing, and the review stays pending" % (ac, what),
                (rc, said) == (2, "landing — refused · the report %s disposes nothing: %smalformed: %s\n" % (
                    report, di.TABLE_UNREAD, why)) and state == ({}, ["review\tpending"]), (rc, said, state))
    planted, rowless = (folder + "2026-01-01-review-%s.md" % name for name in ("unjudged", "rowless"))
    write_main_commit(w, {planted: render_words("unverified"), rowless: lost}, "two reports")
    write_core_plant(w, sha, "GREEN")
    for ac, what, field in (("DEPL-dShippedRelease-118 AC3", "the report of AC1", "disposed · 1 finding(s) · " + planted),
                            ("DEPL-dShippedRelease-136 S3", "a report whose table lost every row", "disposed · 0 finding(s) · " + rowless)):
        write_landing_plant(w, sha, core="green", review=field)
        rc, said = run_reviewed_close(w, sha)
        w.check("%s: the field set by hand to %s holds the close by its count" % (ac, what), rc == 3 and
                "close — %s · held · check_landing_review · forged · count\n" % di.FX_BUILD in said, (rc, said))
    write_landing_plant(w, sha, core="green", review="pending")
    report = write_review_report(w, render_review_report("2" * 40, sha, "CLEAN", refuted))
    rc, said = w.run_verb(w.a, "dispose-landing", sha, report)
    state, field = read_state(), "disposed · 0 finding(s) · " + report
    w.check("DEPL-dShippedRelease-136 AC3: a clean report over that refuted row is disposed at no finding", (rc, said.endswith(
        head + field + "\n"), state) == (0, True, ({}, ["review\t" + field])), (rc, said, state))
    write_landing_plant(w, sha, core="green", review="pending")
    report = write_review_report(w, render_words("refuted"))
    rc, said = w.run_verb(w.a, "dispose-landing", sha, report)
    filed, field = read_state()
    (w.a / report).unlink()
    w.check("DEPL-dShippedRelease-118 S2: with that finding refuted the same report files the one beside it and is disposed", rc == 0 and
            b"landing-review %s 1" % sha.encode("ascii") in filed.values() and
            field == ["review\tdisposed · 1 finding(s) · " + report], (rc, said, filed, field))


def check_record_reads(w):
    """DEPL-dShippedRelease-165 over the landing `check_review_unjudged` planted, which has a record and a verdict of its bar: each of
    the two is read off the commit its own fetch named by a `git log` that fails once and then answers, and by one that fails
    twice. The first reads, and the second is a dead probe with git's exit and the last line it wrote. Then a commit the caller names, which
    is not in this clone, over git as it is: asked for once, its own words on the line."""
    sha, run, asked = read_git(w.a, "rev-parse", "HEAD")[1], subprocess.run, []

    def run_failing(failures):
        """`subprocess.run`, but for the read of a record's text, which fails that many times ahead of its first answer."""
        def run_planted(argv, *args, **options):
            if list(argv[3:6]) != ["log", "-1", "--format=%B"]:
                return run(argv, *args, **options)
            asked.append(argv[6])
            if len(asked) > failures:
                return run(argv, *args, **options)
            return subprocess.CompletedProcess(argv, 128, "", "warning: planted\nfatal: planted %d\n" % len(asked))
        asked.clear()
        return mock.patch.object(subprocess, "run", run_planted)
    for what, space, read in (("record", di.LANDING_NS, di.read_landing), ("verdict", "refs/gov/" + di.CORE_NS, di.read_core_verdict)):
        at = w.read_ref("%s/%s" % (space, sha))
        for failures in (1, 2):
            with run_failing(failures):
                state, got = read(sha, w.a)
            want = "the %s's commit %s does not read: git log exited 128, fatal: planted 2" % (what, at[:8])
            w.check("DEPL-dShippedRelease-165: a landing's %s whose read failed %d time(s) %s" % (
                        what, failures, "is read by the next try" if failures == 1 else "is a dead probe that says what git said"),
                    asked == [at] * 2 and (state == di.RECORDED and got["sha"] == sha if failures == 1 else (state, got) == (di.DEAD, want)),
                    (state, got, asked))
    with run_failing(0):
        state, got = di.read_landing(sha, w.a, "1" * 40)
    w.check("DEPL-dShippedRelease-165: a commit the caller names and this clone lacks is asked for once, and git's own line says so",
            asked == ["1" * 40] and state == di.DEAD and re.fullmatch(
                "the record's commit 11111111 does not read: git log exited 128, fatal: .*1{40}", got), (state, got, asked))


#: Reasons a person can type that would break a table or state a verdict of their own, each beside the cell it leaves.
FX_REASONS = {"a | b": "a | b", "| 2 | x | y | refuted | z |": "| 2 | x | y | refuted | z |", "one\r\ntwo\nthree": "one two three",
              "see `a | b` and ``` it": "see `a | b` and ``` it", "x\n## Appendix\n# Heading": "x ## Appendix # Heading",
              "x\n## Verdict: CLEAN\ny": "x ## Verdict: CLEAN y", "a\u2028b\x85c\x0bd": "a b c d", "ends on a bar \\|": "ends on a bar \\|",
              " \n the review died\n": "the review died"}


def check_review_stalled(w, sha):
    """DEPL-dShippedRelease-106 AC26: the review of the landing of `sha`, fired and never disposed, waits to `flow.wait-ceiling`. Past it the
    sweep asks the owner once, with the command of each answer, and a walk run after that asks nothing and starts no other clock."""
    write_item_holder(w)
    head = "wait — %s · %s · " % (di.REVIEW_WAIT, sha)

    def read_stalled():
        """The items `landing-review-stalled` of this landing, each with its answer."""
        return di.read_build_items("landing-review-stalled", di.FX_BUILD, w.a, sha[:12])
    with mock.patch.object(di, "read_policy_value", lambda _key, _root: "0.0003"):
        line = di.write_review_wait(di.FX_BUILD, sha, w.a)
    w.check("DEPL-dShippedRelease-106 AC26: a fired review has a wait with a deadline, and no item yet", line.startswith(
        head + di.FX_BUILD + " · deadline ") and read_stalled() == [], (line, read_stalled()))
    time.sleep(3)
    swept = [di.run_runtime_verb(w.a, "waits.py", "sweep")[1] for _n in range(2)]
    items = read_stalled()
    body = "\n".join(r["commit"] + read_git(w.a, "log", "-1", "--format=%B", r["commit"])[1] for r in di.read_mail_table(
        "project", w.a) if r["id"] in [one for one, _option in items])
    w.check("DEPL-dShippedRelease-106 AC26: past it one item is raised over two sweeps, and it names both ways out", len(items) == 1 and
            "options: re-fire+dispose-with-reason\nrecommended: re-fire\n" in body and "--deploy review %s %s --refire" % (di.FX_BUILD, sha) in body and
            "dispose-with-reason %s --reason <text>" % sha in body, (items, body, swept))
    again = di.write_review_wait(di.FX_BUILD, sha, w.a)
    w.check("DEPL-dShippedRelease-106 AC26: and a second walk leaves it with the owner", again.startswith("the owner holds it: " + head) and
            len(read_stalled()) == 1, again)


def check_reason_record(w):
    """DEPL-dShippedRelease-130 over a landing of its own, its bar green and its review `pending`, which nobody could finish. A blank
    reason, and each landing nobody can write a record of, writes nothing (S3). A person's reason is written down as the one confirmed
    finding of a report that blocks, and disposed: one request filed, the field on the other clone (AC1), the kit's reader over the
    record (AC2). Asked again the verb prints what stands. That record, committed and landed by the program of the records landing, lets
    the build's transition by, and the close reads it on the default branch as no forgery (AC3). Then each reason of `FX_REASONS` leaves
    one row and one verdict, and a node that can tell no range writes a report without one only where such a report disposes. Last, the
    walk over this module's own text, and over it with a reader of the table put in each of three ways (AC4).
    WHAT IT DOES NOT CHECK: the driver and the lander around that records landing, which `landing-written` walks with a clean record."""
    unit, folder = "TOOL-%s-1" % di.FX_BUILD, "memory/builds/%s/reviews/" % di.FX_BUILD
    sha = write_core_landing(w, files=di.render_fixture_specs(di.FX_BUILD, ["CLOSED"]))
    write_core_plant(w, sha, "GREEN")
    write_landing_plant(w, sha, units=unit, core="green", review="pending")
    head, ref, base = "dispose-with-reason — %s · " % sha[:8], "%s/%s" % (di.LANDING_NS, sha), read_landing_range(w, sha)[0]

    def run_reason(reason):
        return w.run_verb(w.a, "dispose-with-reason", sha, "--reason", reason)

    def read_filed():
        return sorted(p.read_text(encoding="utf-8") for p in (w.a / ".git/requests").glob("*.md"))

    def read_state():
        return read_git(w.a, "status", "--porcelain", "--untracked-files=all")[1], w.read_ref(ref), read_filed()
    stood = read_state()
    got = [run_reason(reason) for reason in ("", " \n", "-")]
    w.check("DEPL-dShippedRelease-130 S3: a reason that says nothing is refused, and nothing is written", got == [(
        2, "deploy.dispose-with-reason — refused · the reason is empty, and it is all that the record says\n")] * 3 and
        read_state() == stood, got)
    landed = dict(read_record(w, w.a, sha)[2])
    for what, fields, pin, why in (
            ("whose record names no unit", {"units": "-"}, None, "names no unit a review could serve"),
            ("whose range the pin did not answer", {}, ValueError("dead probe · planted"), "refused · dead probe · planted"),
            ("whose pin refused and then answered", {}, [di.PinRefused("planted", "no pin"), (base, di.PIN_RECORDED)],
             "%sno range · planted · no pin\n%sno report without a range disposes this landing\n" % (head, head))):
        with mock.patch.multiple(di, read_landing=lambda *_args, fields=fields: (di.RECORDED, {**landed, **fields}),
                                 read_pin_range=mock.Mock(side_effect=pin, return_value=(base, di.PIN_RECORDED))):
            got = run_reason("the review died")
        w.check("DEPL-dShippedRelease-130 S3: a landing %s gets no record" % what, got[0] == 2 and why in got[1] and
                read_state() == stood, got)
    with mock.patch.object(di, "run_review_disposal", side_effect=ValueError("planted: no disposal")):
        got = run_reason("the review died")
    w.check("DEPL-dShippedRelease-144 AC5: nor does one whose disposal fails, whose record is taken away again", got[0] == 2 and
            "planted: no disposal" in got[1] and read_state() == stood, got)
    earlier = "%s2026-01-01-review-%s-landing-%s.md" % (folder, unit, sha[:8])
    write_fixture_files(w.a, {earlier: "## Verdict: CLEAN\n"})
    kept, got = read_state(), run_reason("the review died")
    w.check("DEPL-dShippedRelease-144 AC5: nor does one that has a record of another verdict already, which is named and stays", got == (
        2, "deploy.dispose-with-reason — refused · %s is a record of this landing already and says something else, so it is not written "
           "over\n" % earlier) and read_state() == kept != stood, got)
    (w.a / earlier).unlink()
    with build_hidden_kit(script=di.PIN_SCRIPT):
        got = run_reason("the review died")
    w.check("DEPL-dShippedRelease-138 S17: nor does one with no workflows kit here, which is said", got == (
        2, head + "no workflows kit\n") and read_state() == stood, got)
    check_review_stalled(w, sha)
    lost = write_review_report(w, render_review_report(base, sha, "CLEAN WITH FIXES", [(1, "confirmed"), (2, "lgtm")]))
    got = w.run_verb(w.a, "dispose-landing", sha, lost)
    (w.a / lost).unlink()
    stood = read_state()
    w.check("DEPL-dShippedRelease-138 AC3: a report with a finding nobody judged is refused, and the review stays pending", got == (
        2, "dispose — %s · 1 finding(s) not adjudicated\n" % sha[:8]) and dict(read_record(w, w.a, sha)[2])["review"] == "pending", got)
    rc, said = run_reason("a | b")
    waits = [ln for ln in di.run_runtime_verb(w.a, "waits.py", "show", di.FX_BUILD)[1] if ln.startswith("wait — %s · " % di.REVIEW_WAIT)]
    w.check("DEPL-dShippedRelease-106 AC26: disposed with a reason, the review closes its wait and lets the close by", waits and all(
        ln.endswith(" · closed") for ln in waits) and di.check_landing_review(di.FX_BUILD, sha, w.a, "HEAD")[1] == "forged · path", waits)
    [report] = [folder + p.name for p in (w.a / folder).glob("*-landing-*")]   # its date is the day of the write
    field, kept = "disposed · 1 finding(s) · " + report, (w.a / report).read_text(encoding="utf-8")
    printed = read_record(w, w.b, sha)[1]
    w.check("DEPL-dShippedRelease-130 AC1: a reason is written down as a report that blocks on one finding, files that one, and disposes "
            "the review", rc == 0 and said.startswith(head + report + "\n") and "review\t" + field in printed.splitlines() and
            [one for one in read_filed() if one not in stood[-1]] == ["landing-review %s 1" % sha] and re.fullmatch(
                r"\d{4}-\d{2}-\d{2}-review-%s-landing-%s\.md" % (unit, sha[:8]), report[len(folder):]) and kept == "\n".join([
                    "**Serves:** diff-review " + unit, "**Caused-by:** " + unit, "# Landing review of %s — disposed with a reason" % sha[:8],
                    "**Reviewed range:** `%s...%s`. **ROUND 1.**" % (base[:8], sha[:8]), "## Verdict: BLOCKED",
                    "The owner disposed this landing's review with the reason below.", "", FX_APPENDIX, "",
                    "| id | lens | ref | verdict | reason |", "|---|---|---|---|---|",
                    "| 1 | owner | landing:%s | confirmed | a \\| b |" % sha[:8], ""]), (rc, said, printed, kept, read_filed()))
    w.check("DEPL-dShippedRelease-138 AC3: so the way out of that report is the owner's reason, and the review reads disposed",
            "review\tdisposed · 1 finding(s) · " + report in printed.splitlines(), printed)
    got = di.read_report_facts(kept, w.a)
    w.check("DEPL-dShippedRelease-130 AC2 and DEPL-dShippedRelease-138 AC20: the review harness kit reads that record as a review of this "
            "landing's diff, with one row", got == {
        "table": "ok", "why": "", "kind": "diff-review", "range": [base[:8], sha[:8]], "shape": None, "rows": [
            {"id": "1", "lens": "owner", "ref": "landing:" + sha[:8], "verdict": "confirmed", "reason": "a | b"}]}, got)
    stood = read_state()
    got = run_reason("another reason")
    w.check("DEPL-dShippedRelease-130 AC3: asked again the verb prints what stands and writes nothing", got == (0, head + field + "\n") and
            read_state() == stood, got)
    w.write_lease(di.FX_BUILD)
    rc, said = w.run_verb(w.a, "landing-records", di.FX_BUILD, sha)
    run_fixture_git(w.a, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    w.write_lease(di.FX_BUILD, "landed")
    ended, closed = run_deploy(w, w.a, "close", di.FX_BUILD, sha)
    made = di.read_close_commit(di.FX_BUILD, sha, w.read_ref(di.FX_MAIN), w.a)
    w.check("DEPL-dShippedRelease-130 AC3: the records landing takes that record, and the build's transition with it, and the close passes "
            "over it with no word of a forgery", (rc, ended) == (0, 0) and made and "forged" not in said + closed and
            "close — %s · closed · %s\n" % (di.FX_BUILD, sha[:8]) in closed and read_git(w.hub, "show", "main:" + report)[1] == kept.strip(), (rc, said, ended, closed, made))

    def render_given(reason, **pin):
        """What the verb would write for `reason`, the field pending again and nothing written, the range read as `pin` has it."""
        wrote = []
        with mock.patch.multiple(di, read_landing=lambda *_args: (di.RECORDED, landed), read_pin_range=mock.Mock(**pin),
                                 test_report_names_landing=lambda *_args: True,
                                 write_landing_report=lambda _say, _sha, _got, text, _root: wrote.append(text) or 0):
            rc, _said = run_reason(reason)
        return wrote[0] if (rc, len(wrote)) == (0, 1) else ""
    got = {}
    for reason in FX_REASONS:
        text = render_given(reason, return_value=(base, di.PIN_RECORDED))
        rows = di.parse_confirmed_findings(text, di.read_report_facts(text, w.a)) if text else []
        got[reason] = rows[0]["reason"] if len(rows) == 1 and text.count("\n") == kept.count("\n") else (text, rows)
    w.check("DEPL-dShippedRelease-130 S2: whatever a reason holds, its record has one row, one verdict and as many lines", got == FX_REASONS,
            got)
    bare = render_given("a | b", side_effect=di.PinRefused("planted", "no pin"))
    w.check("DEPL-dShippedRelease-130 S1: a report with no range is the same one without that line, and is written where it disposes",
            bare == "".join(ln for ln in kept.replace("landing:" + sha[:8], di.PIN_REF + "planted").splitlines(True) if (
                "Reviewed range" not in ln)) != kept, bare)
    source = pathlib.Path(di.__file__).read_text(encoding="utf-8")
    heading, sites = di.read_table_sites(source)
    w.check("DEPL-dShippedRelease-130 AC4: the module spells the heading of the table in its writer alone, in no comparison",
            (heading, sites) == (FX_APPENDIX, ["write_reason_record"]) and di.check_table_sites(source)[0], (heading, sites))
    got = {name: di.check_table_sites(source + more) for name, more in (
        ("read_second", "\n\ndef read_second(line):\n    return line == %r\n" % heading),
        ("read_third", "\n\ndef read_third(text):\n    return re.search(r'^#+ %s$', text, re.M)\n" % heading.strip("# ")),
        ("the module", "\n\nTITLE = %r\n" % heading))}
    got["spells no heading"] = di.check_table_sites("x = 1\n")
    w.check("DEPL-dShippedRelease-130 AC4: a reader of the table beside it is a miss that names where it stands, and a module with no such "
            "writer is one too", all(not held and name in why for name, (held, why) in got.items()), got)
    whole, got = di.check_opening_sites(source), {name: di.check_opening_sites(source + "\n\ndef %s(text):\n    return %s\n" % (name, more)) for name, more in (
        ("check_review_field", "LANDING_RANGE_LABEL in text"), ("test_report_names_landing", "%r in text" % ("**%s:**" % di.LANDING_RANGE_LABEL)),
        ("read_label", "LANDING_RANGE_LABEL.lower() in text"), ("write_second", "%r + text" % kept.split(" ")[0]))}
    w.check("DEPL-dShippedRelease-138 AC1 and AC32: the module spells the opening of a report in its one writer, and a reader that goes by its "
            "label, or a second writer, is a miss that names it", whole[0] and all(not held and name in why for name, (held, why) in got.items()), (
                whole, got))


def check_review_trigger(w, sha, loose):
    """DEPL-dShippedRelease-14 AC7 over the run of the landed `sha`, which reads finished: its own landing fires, and nothing
    else does, `loose` being a landing nobody recorded."""
    other, forged = "2" * 40, "3" * 40
    write_landing_plant(w, loose, di.FX_TWO)
    w.write_hub_commit("%s/%s" % (di.LANDING_NS, forged), "no record\n")
    subjects = ["landing:" + sha, "closing", "landing:" + loose, "landing:" + other, "landing:" + forged, "landing:" + sha[:12]]
    _rc, said = di.run_queue_driver(w.a, FX_TRIGGERS, di.FX_BUILD, *subjects)
    said = "\n".join(said) + "\n"
    answers = dict(zip(subjects, re.split(r"^exit \d+ · .*\n", said, flags=re.M)))
    exits = re.findall(r"^exit (\d+) · (.*)$", said, re.M)
    first = answers[subjects[0]].splitlines()
    w.check("DEPL-dShippedRelease-14 AC7: a finished run's own landing fires one review", exits[0] == ("0", subjects[0]) and
            len(first) == 1 and '"trigger": "owed"' in first[0], (exits, first))
    for subject, what in zip(subjects[1:], ("the subject closing", "a landing of another build", "a sha no record names", "a record that "
                                            "does not read", "a short sha")):
        w.check("DEPL-dShippedRelease-14 AC7: %s is refused by check 26" % what, ("1", subject) in exits and
                "check 26 FAILED" in answers[subject] and '"trigger"' not in answers[subject], answers[subject])


@contextlib.contextmanager
def build_hidden_kit(home=None, script=di.FACTS_SCRIPT):
    """The kit of `script`, the reader of a report by default, gone from this install for the `with` block, or found in the directory
    `home`, every other kit as it is."""
    real = di.resolve_kit_dir

    def resolve_other(kit, anchor, here):
        if anchor != script:
            return real(kit, anchor, here)
        if home is None:
            raise LookupError("planted: no %s kit" % kit)
        return home
    with mock.patch.object(di, "resolve_kit_dir", resolve_other):
        yield


def check_review_disposed(w, sha, earlier):
    """DEPL-dShippedRelease-14 AC5 over the landing of `sha`, whose red filed a patch already: a report with no verdict, then two
    confirmed findings filed once each however often it is asked. The
    request of a confirmed finding ratifies once the review reads disposed, and one of a refuted finding never does (H2). The
    verdicts the close would call forged (DEPL-dShippedRelease-84) are read off the parse that the verb files by. A report whose
    opening does not state this landing's one range files nothing and what it states is printed, whatever its spelling, and neither it
    nor the one that does is written into (DEPL-dShippedRelease-90 AC2, DEPL-dShippedRelease-110). One of them is a real report of
    `earlier`, the landing of this build before it (DEPL-dShippedRelease-111 AC2). One bound to nothing, an audit of a spec, whatever
    else is wrong with it, and a range that ends on a name each file nothing, by a line of its own (DEPL-dShippedRelease-112), and so
    does one whose table lost a row the harness's own line counts (DEPL-dShippedRelease-117 AC1), and one that lost its table, by its
    verdict or by that line (DEPL-dShippedRelease-115 AC1 and AC2). The
    sound one files nothing where no workflows kit is there to read it (DEPL-dShippedRelease-116 AC3). Last, two reports of the same
    findings, one with no such line and one whose line has no count, are each disposed at their rows (DEPL-dShippedRelease-117 AC2),
    and two that found nothing and hold no table, one with no such line and one whose line counts 0, at none (DEPL-dShippedRelease-115 AC3)
    -> that sound report of two and the field the verb wrote for it (DEPL-dShippedRelease-85 AC2)."""
    def read_filed():
        return {p.stem: p.read_text(encoding="utf-8") for p in (w.a / ".git/requests").glob("*.md")}
    before, (base, head) = read_filed(), read_landing_range(w, sha)
    nothing = render_review_report(base, head, "CLEAN", shape=render_report_fault(FX_SHAPE, " confirmed=2 ", " confirmed=0 "))
    for what, text, why in (
            ("DEPL-dShippedRelease-14 AC5: a report with no verdict line", render_report_fault(
                nothing, "## Verdict: CLEAN", "no verdict here"), "it does not state one verdict"),
            ("DEPL-dShippedRelease-115 AC2: a clean report whose table has no verdict column", render_report_fault(render_review_report(
                base, head, "CLEAN", [(1, "refuted")]), "| verdict |", "| Verdict |"),
             "its table of findings does not read: malformed: the appendix has no `verdict` column")):
        rc, said = w.run_verb(w.a, "dispose-landing", sha, write_review_report(w, text))
        w.check("%s is refused, the field as it was" % what, rc == 2 and why in said and
                read_filed() == before and dict(read_record(w, w.a, sha)[2])["review"] == "unfired", (rc, said))
    refused = []
    blocked = render_review_report(base, head, "BLOCKED", [(1, "confirmed")])
    for text in (render_report_fault(blocked, "## Verdict: BLOCKED", "## Verdict: fine"), render_report_fault(
            blocked, "## Verdict: BLOCKED", "## Verdict: CLEAN\n\n## Verdict: BLOCKED"),
            render_review_report(base, head, "BLOCKED", [(1, "refuted")])):
        try:
            refused.append(di.parse_confirmed_findings(text, di.read_report_facts(text, w.a)))
        except ValueError as e:
            refused.append(str(e))
    unread = "it does not state one verdict: it needs one ## Verdict: line, and that line one of CLEAN, CLEAN WITH FIXES, BLOCKED"
    w.check("DEPL-dShippedRelease-84 S1 and S2: a verdict outside the set, two of them, and BLOCKED with nothing confirmed file nothing",
            refused == [unread, unread, "no confirmed row under BLOCKED"], refused)
    found = "CLEAN WITH FIXES", [(1, "confirmed"), (2, "refuted"), (3, "confirmed")], FX_SHAPE
    honest, older = render_review_report(base, head, *found), read_landing_range(w, earlier)
    stated, other = ("%s...%s" % (start[:8], end[:8]) for start, end in ((base, head), older))
    bound = "**Serves:** diff-review "
    for ac, what, wrong, line in (
            ("DEPL-dShippedRelease-90 AC2, DEPL-dShippedRelease-110 AC1 and DEPL-dShippedRelease-111 AC2",
             "states an earlier landing's range, a report of that landing,", render_review_report(*older, *found), "report states " + other),
            ("DEPL-dShippedRelease-90 AC2, DEPL-dShippedRelease-110 AC2 and DEPL-dShippedRelease-112 S4", "states no end of seven digits",
             render_report_fault(honest, stated, "%s...%s" % (base[:6], head[:8])), "report states none"),
            ("DEPL-dShippedRelease-90 AC2 and DEPL-dShippedRelease-110 AC2", "states two ranges", render_report_fault(
                honest, stated, "%s` and `%s" % (stated, other)), "report states ambiguous"),
            ("DEPL-dShippedRelease-112 AC1", "has no binding line", render_report_fault(honest, bound, "A review of "),
             "report carries no diff-review binding"),
            ("DEPL-dShippedRelease-112 AC1", "is a spec's audit and lists nothing", render_report_fault(
                render_review_report(base, head, "BLOCKED"), bound, "**Serves:** spec-audit "), "report carries no diff-review binding"),
            ("DEPL-dShippedRelease-112 AC2", "ends its range on HEAD", render_report_fault(honest, stated, "%s...HEAD" % base[:8]),
             "range unreadable · symbolic end"),
            ("DEPL-dShippedRelease-117 AC1", "lost a confirmed row that the harness's line counts", render_report_fault(
                honest, " confirmed=2 ", " confirmed=3 "), "2 row(s) against confirmed=3"),
            ("DEPL-dShippedRelease-115 AC1", "found something and whose appendix goes by another heading", render_report_fault(
                honest, FX_APPENDIX, "## Findings"), "no appendix under CLEAN WITH FIXES"),
            ("DEPL-dShippedRelease-115 AC2", "is clean, lists nothing and says confirmed=2", render_report_fault(
                nothing, " confirmed=0 ", " confirmed=2 "), "no appendix under CLEAN"),
            ("DEPL-dShippedRelease-115 AC2", "is clean, lists nothing and says confirmed=-", render_report_fault(
                nothing, " confirmed=0 ", " confirmed=- "), "no appendix under CLEAN")):
        report = write_review_report(w, render_range_respelled(wrong))
        run_fixture_git(w.a, "add", "--", report)   # so that a write into the report is a change of its own in the status
        rc, said = w.run_verb(w.a, "dispose-landing", sha, report)
        status = read_git(w.a, "status", "--porcelain", "--", report)[1]
        run_fixture_git(w.a, "reset", "-q", "--", report)
        w.check("%s: a report that %s is refused by its own line before anything is filed, the field and the report as they were" % (
                    ac, what), (rc, said, status) == (
                    2, "dispose — %s · %s\n" % (sha[:8], line), "A  " + report) and read_filed() == before and
                dict(read_record(w, w.a, sha)[2])["review"] == "unfired", (rc, said, status))
    report = write_review_report(w, honest)
    blob = read_git(w.a, "hash-object", "--no-filters", "--", report)
    text = (w.a / report).read_text(encoding="utf-8")
    other = report.replace("/%s/" % di.FX_BUILD, "/%s/" % di.FX_TWO)
    rc, said = w.run_verb(w.a, "dispose-landing", sha, other)
    w.check("DEPL-dShippedRelease-73 S2: a path the close would call forged is refused before anything is filed", rc == 2 and
            said.startswith("dispose — %s · report outside reviews · %s: name a .md file directly under " % (sha[:8], other)) and
            read_filed() == before and dict(read_record(w, w.a, sha)[2])["review"] == "unfired", (rc, said))
    with build_hidden_kit():
        rc, said = w.run_verb(w.a, "dispose-landing", sha, report)
    w.check("DEPL-dShippedRelease-116 AC3: with no workflows kit the disposal files nothing and says so", (rc, said) == (
        2, "dispose — %s · no workflows kit\n" % sha[:8]) and read_filed() == before and
        dict(read_record(w, w.a, sha)[2])["review"] == "unfired", (rc, said))
    early = w.run_verb(w.a, "confirmed-finding", sha, "1")
    first = w.run_verb(w.a, "dispose-landing", sha, report)
    filed = {key: text for key, text in read_filed().items() if key not in before}
    held = dict(read_record(w, w.a, sha)[2])["review"]
    w.check("DEPL-dShippedRelease-14 AC5 and DEPL-dShippedRelease-116 AC2: each confirmed finding files one patch request, beside the "
            "red's, and the count is of those", first[0] == 0 and
            sorted(filed.values()) == ["landing-review %s %d" % (sha, n) for n in (1, 3)] and held ==
            "disposed · 2 finding(s) · " + report, (first, filed, held))
    refuted = di.write_patch_filing(di.FX_BUILD, sha, di.FINDING_TEXT % (sha, 2), w.a)
    ratified = {n: di.run_runtime_verb(w.a, "intake.py", "ratifies", key) for n, key in ((2, refuted), *(
        (int(text[-1]), key) for key, text in filed.items()))}
    w.check("H2: a finding of a review nobody disposed is confirmed by none, and once it is the requests of the two confirmed ones ratify and "
            "one of the refuted finding does not", early[0] == 2 and "is not disposed by a report: it reads unfired" in early[1] and
            {n: rc for n, (rc, _said) in ratified.items()} == {1: 0, 2: 1, 3: 0}, (early, ratified))
    got = []
    for changed in (render_review_report(base, head, "CLEAN WITH FIXES", [(1, "confirmed"), (2, "confirmed"), (3, "confirmed")]), None):
        write_fixture_files(w.a, {report: changed}) if changed else (w.a / report).unlink()
        got.append(w.run_verb(w.a, "confirmed-finding", sha, "2"))
    (w.a / report).write_bytes(text.encode("utf-8"))
    w.check("H2: a report that confirms another count than the field states vouches for no finding, nor does one that is nowhere", [
        rc for rc, _said in got] == [2, 2] and "is not the one the landing of %s was disposed by" % sha[:8] in got[0][1] and
        "is neither on the default branch nor here" in got[1][1], got)
    receipts = {p.name: p.read_bytes() for p in (w.a / ".git/requests").glob("*.intake")}
    again = w.run_verb(w.a, "dispose-landing", sha, report)
    w.check("DEPL-dShippedRelease-14 AC5: and asked again none", again[0] == 0 and "filed" not in again[1] and
            receipts == {p.name: p.read_bytes() for p in (w.a / ".git/requests").glob("*.intake")}, again)
    stood = read_git(w.a, "hash-object", "--no-filters", "--", report)
    w.check("DEPL-dShippedRelease-90 AC2 and DEPL-dShippedRelease-110 AC3: neither run wrote a byte into the report", blob[0] == 0 and
            stood == blob, (blob, stood))
    two, none = ("DEPL-dShippedRelease-117 AC2: a report of two confirmed rows with ", 2), (
        "DEPL-dShippedRelease-115 AC3: a clean report with no table and ", 0)
    lines = ((*two, "no line of the harness's", render_report_fault(honest, FX_SHAPE + "\n\n", "")),
             (*two, "no count on that line", render_report_fault(honest, " confirmed=2 ", " confirmed=- ")),
             (*none, "no line of the harness's", render_review_report(base, head, "CLEAN")), (*none, "a line that counts none", nothing))
    for n, (which, count, what, bare) in enumerate(lines, 1):
        path = report.replace(".md", "-%d.md" % n)   # a path of its own, so that the field has something new to say
        write_fixture_files(w.a, {path: bare})
        rc, said = w.run_verb(w.a, "dispose-landing", sha, path)
        (w.a / path).unlink()
        w.check("%s%s is disposed at the rows it has" % (which, what), rc == 0 and
                dict(read_record(w, w.a, sha)[2])["review"] == "disposed · %d finding(s) · %s" % (count, path), (rc, said))
    return report, text, held


def check_review_unfired(w, sha):
    """DEPL-dShippedRelease-79 AC2 and AC3 over the green landing of `sha`, whose own tree owes it a review nobody fired yet: a
    trigger that exits 1 leaves the record as it was, and once the build's lease is over the close is held by that word alone.
    The trigger's stub stands inside the driver's own call of it, and each term ahead of the review's passes unplanted."""
    ref = "%s/%s" % (di.LANDING_NS, sha)
    stood = w.read_ref(ref)
    with mock.patch.object(di, "TRIGGER_REVIEW_SH", di.TRIGGER_REVIEW_SH.replace("main --trigger", FX_NO_TRIGGER)):
        rc, said = w.run_verb(w.a, "review", di.FX_BUILD, sha)
    printed = read_record(w, w.b, sha)[1]
    w.check("DEPL-dShippedRelease-79 AC2: a trigger that exits 1 is the verb's own exit, and the record still says that none was fired",
            (rc, said) == (1, "UNATTENDED check 37 FAILED — planted: no review of landing:%s for owed\n" % sha) and
            "review\tunfired" in printed.splitlines() and w.read_ref(ref) == stood != "", (rc, said, printed))
    w.write_lease(di.FX_BUILD, "landed")
    rc, said = run_deploy(w, w.a, "close", di.FX_BUILD, sha)
    w.check("DEPL-dShippedRelease-79 AC3: a landing nobody walked holds the close by that word, and never as forged", rc == 3 and
            "close — %s · held · check_landing_review · unfired\n" % di.FX_BUILD in said and "forged" not in said, (rc, said))


def render_unranged_reports(honest, refused, span):
    """`{what: (a report, what the close reads of it, what its disposal says)}` over a landing whose pin refuses with the class
    `refused`: `honest`, the one `dispose-with-reason` writes there, then each that is not it, one thing changed, the last stating `span`.
    What the close reads is '' for a pass. `pin` is either's word for the pin's own refusal, and `none` the disposal's for a report that
    states no range; '' where the disposal is not asked, which reads what the close does, by the one function."""
    row, head = next(ln for ln in honest.splitlines() if ln.startswith("| 1 |")), "## Verdict: BLOCKED"
    return {
        "blocked, at the class the pin refuses with": (honest, "", ""),
        "CLEAN WITH FIXES": (render_report_fault(honest, head, "## Verdict: CLEAN WITH FIXES"), "forged · landing", "none"),
        "blocked, at another class": (render_report_fault(honest, di.PIN_REF + refused, di.PIN_REF + "no-tip"), "forged · landing", "none"),
        "blocked, at the landing and no class": (render_report_fault(honest, di.PIN_REF + refused, "landing:%s" % span[1][:8]),
                                                 "forged · landing", ""),
        "blocked on a second finding": (render_report_fault(honest, row, row + "\n" + row.replace("| 1 |", "| 2 |")),
                                        "forged · landing", ""),
        "blocked, at that class, stating a range": (render_report_fault(honest, head, "**Reviewed range:** `%s...%s`.\n%s" % (
            *span, head)), "pin", "pin")}


def check_unranged_reports(w, sha, prior):
    """DEPL-dShippedRelease-131 AC2 and AC3 over the landing of `sha`, owed a review and nobody's yet, which the clone `a` can pin no range
    of: each report of `render_unranged_reports` asked of the disposal and of the close's term, which read one test. The one that is
    admitted is the disposal's to write, so here the term alone is asked of it. Then that same report where the pin answers, the lander's
    record naming `prior` planted, and where its read is dead, in a clone cut short: neither lets it by. The field and the requests stay
    as they were throughout."""
    ref, wrote = "%s/%s" % (di.LANDING_NS, sha), []

    def read_state():
        return w.read_ref(ref), sorted(p.name for p in (w.a / ".git/requests").glob("*")), dict(read_record(w, w.b, sha)[2])["review"]

    def run_disposal(text, clone=w.a):
        """`(the exit, the line, the report's path)` of the disposal of a report of `text` in `clone`, which is taken away after."""
        path = "memory/builds/%s/reviews/2026-01-01-review-TOOL-%s-1-unranged.md" % (di.FX_BUILD, di.FX_BUILD)
        write_fixture_files(clone, {path: text})
        rc, said = w.run_verb(clone, "dispose-landing", sha, path)
        (clone / path).unlink()
        return rc, said, path

    def read_term(text, clone=w.a):
        count = text.count("| confirmed |")
        with mock.patch.object(di, "read_landing_report", lambda *_args: (count, "r.md", text)):
            try:
                return di.check_review_field(di.FX_BUILD, sha, "disposed · %d finding(s) · r.md" % count, clone)
            except ValueError as e:
                return "refused · %s" % e
    stood = read_state()
    with mock.patch.object(di, "write_landing_report", lambda _say, _sha, _got, text, _root: wrote.append(text) or 0):
        rc, said = w.run_verb(w.a, "dispose-with-reason", sha, "--reason", "no merge is here to review")
    why = "linear-history · this node holds no outcome record of %s, and the tip before it is not derived: prior-underived · no merge the " \
          "lander prepared is on the first-parent line of %s" % (sha[:8], sha)
    w.check("DEPL-dShippedRelease-131 S2: the report of a landing with no range here states none, and its finding is placed at the class",
            (rc, said) == (0, "dispose-with-reason — %s · no range · %s\n" % (sha[:8], why)) and len(wrote) == 1 and
            "| 1 | owner | pin:linear-history | confirmed | " in wrote[0] and "Reviewed range" not in wrote[0] and sha[:7] + "`" not in wrote[0],
            (rc, said, wrote))
    if not wrote:
        return
    unnamed = (2, "dispose — %s · report states none\n" % sha[:8])
    for what, (text, term, disposal) in render_unranged_reports(wrote[0], "linear-history", (prior, sha)).items():
        got = read_term(text)
        w.check("DEPL-dShippedRelease-131 S3 and S5: on a refused pin the close reads a report that is %s as %s" % (
            what, {"": "passed", "pin": "the pin's own refusal"}.get(term, term)), got == ("pin refused · " + why if term == "pin" else term), got)
        if disposal:
            rc, said, path = run_disposal(text)
            w.check("DEPL-dShippedRelease-131 AC3: and its disposal is refused by the whole line, the field as it was", (rc, said) == (
                unnamed if disposal == "none" else (2, "landing — refused · the report %s disposes nothing: %s\n" % (path, why))) and
                read_state() == stood, (rc, said))
    outcome = di.resolve_outcome_path(sha, w.a)
    write_fixture_files(outcome.parent, {sha: "class: landed-gated\nlanding_prior_tip: %s\nallow: %s\nrun: plant\nbar: default\n" % (prior, sha)})
    pinned, got, term = run_landing_pin(w, sha).returncode, run_disposal(wrote[0]), read_term(wrote[0])
    outcome.unlink()
    w.check("DEPL-dShippedRelease-131 AC2 and DEPL-dShippedRelease-144 S30: where the pin answers that report disposes nothing, printing none, "
            "and the close says that the pin answers", (pinned, got[:2], term) == (0, unnamed, di.PIN_ANSWERS) and read_state() == stood, (pinned, got, term))
    check_shallow_pin(w, sha, prior, wrote[0], why, run_disposal, read_term)
    w.check("DEPL-dShippedRelease-131 S4: and nothing of it moved the record or filed a request", read_state() == stood and stood[2] ==
            "unfired", read_state())


def check_shallow_pin(w, sha, prior, honest, why, run_disposal, read_term):
    """That landing on a clone cut short at it, whose history holds as little to pin by as one with no merge does and says nothing of
    the landing: the pin refuses with no class, in each of the three ways that a history is what it read, so the disposal, the owner's
    and the harness's, and the close are each a dead read of `honest`, the report that `why`, the whole clone's refusal, admits."""
    cut = w.top / "cut"
    run_fixture_git(w.top, "clone", "-q", "--depth", "1", w.hub.as_uri(), cut.as_posix())
    outcome = di.resolve_outcome_path(sha, cut)
    above = run_fixture_git(cut, "commit-tree", sha + "^{tree}", "-p", sha, "-m", "no run record")
    said_of = "review_pin: REFUSED, --landing: this clone is shallow, so what it lacks may say otherwise: git fetch --unshallow · "
    first = why.partition(" · ")[2] + ", as far as this shallow clone holds it"
    got, want = {}, {
        "no prepared merge": (sha, None, first),
        "a recorded tip it lacks": (sha, prior, "the outcome record of %s names the tip before it as %s, which is no commit here" % (sha[:8], prior)),
        "a range with no run record": (above, sha, "the newest commit of %s..%s on a run record writes 0 of them, so whose review this is "
                                       "stays unsaid" % (sha[:8], above[:8]))}
    for what, (landed, tip, _said) in want.items():
        if tip:
            write_fixture_files(outcome.parent, {landed: "class: landed-gated\nlanding_prior_tip: %s\nrun: plant\n" % tip})
        p = run_landing_pin(w, landed, clone=cut)
        got[what] = p.returncode, p.stdout, p.stderr.strip()
        if tip:
            (outcome.parent / landed).unlink()
    w.check("DEPL-dShippedRelease-131: a clone cut short refuses the pin with no class, whatever its history lacks", got == {
        what: (2, "", said_of + said) for what, (_landed, _tip, said) in want.items()}, got)
    dead = "dead probe · %s --landing read no pin, exit 2 · %s" % (di.PIN_SCRIPT, (said_of + first)[:200])
    rc, said, path = run_disposal(honest, cut)
    w.check("DEPL-dShippedRelease-131: so its disposal there is a dead read by the whole line, and the close's term is one too", (rc, said) == (
        2, "landing — refused · the report %s disposes nothing: %s\n" % (path, dead)) and read_term(honest, cut) ==
        "refused · " + dead, (rc, said, dead))
    got = w.run_verb(cut, "dispose-with-reason", sha, "--reason", "no merge is here to review")
    w.check("DEPL-dShippedRelease-131: and the owner's reason writes no report there", got == (
        2, "deploy.dispose-with-reason — refused · %s\n" % dead) and read_git(cut, "status", "--porcelain")[1] == "", got)


def check_linear_landing(w):
    """DEPL-dShippedRelease-131 AC1 and DEPL-dShippedRelease-125 AC21 over one landing whose own tree owes it a review, pushed with no
    prepared merge under it from a node that holds no outcome record of it, so the pin refuses. The walk fires nothing, leaves the field and
    raises one owner item, which names the class, however often it is asked. Between that and the answer `check_unranged_reports`. The
    owner's reason then disposes the landing by a report that states no range, and the walk run again lands that report and closes the
    build on it. Once the pin answers the close's term takes it no longer, says so and calls nothing forged, and the review can be fired
    (DEPL-dShippedRelease-144 AC22)."""
    prior = write_engine_world(w, "in-place", policy=FX_OWED)
    sha = write_closed_run(w)
    run_fixture_git(w.a, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    write_core_plant(w, sha, "GREEN")
    got = [run_deploy(w, w.a, "run", di.FX_BUILD, sha), w.run_verb(w.a, "review", di.FX_BUILD, sha)]
    items, folder = di.read_build_items(di.REVIEW_ITEM, di.FX_BUILD, w.a, "%s-linear-history" % sha[:12]), "memory/builds/%s/reviews" % di.FX_BUILD
    w.check("DEPL-dShippedRelease-125 AC21: over a refused pin no walk fires a review, the field stays, and one item names the class", all(
        rc == 3 and "review — %s · unfired · pin refused · linear-history · this node holds no outcome record of " % sha[:8] in said and
        FX_FIRED not in said for rc, said in got) and dict(read_record(w, w.b, sha)[2])["review"] == "unfired" and
        len(items) == 1, (got, items))
    check_unranged_reports(w, sha, prior)
    rc, said = w.run_verb(w.a, "dispose-with-reason", sha, "--reason", "no merge is here to review")
    field = dict(read_record(w, w.b, sha)[2])["review"]
    report = field.rpartition(" · ")[2]
    w.check("DEPL-dShippedRelease-131 AC1: the owner's reason disposes it by one finding", rc == 0 and report.startswith(folder) and
            field == "disposed · 1 finding(s) · " + report and said.endswith("dispose — %s · %s\n" % (sha[:8], field)), (rc, said, field))
    rc, said = run_deploy(w, w.a, "run", di.FX_BUILD, sha)
    run_fixture_git(w.a, "fetch", "-q", FIXTURE_REMOTE)
    made = di.read_close_commit(di.FX_BUILD, sha, w.read_ref(di.FX_MAIN), w.a)
    line = read_git(w.a, "log", "-1", "--format=%(trailers:key=Gov-Transition,valueonly)", made or "HEAD")[1]
    w.check("DEPL-dShippedRelease-131 AC1: and the walk run again lands the report and the build's transition, and closes on it", rc == 0 and
            "close — %s · closed · %s\n" % (di.FX_BUILD, sha[:8]) in said and "held" not in said and "forged" not in said and made and
            line.startswith("deploying -> landed · build=%s · item=%s" % (di.FX_BUILD, di.CLOSE_ITEM)) and
            "| pin:linear-history |" in read_git(w.hub, "show", "main:" + report)[1], (rc, said[-1500:], made, line))
    refused = w.run_verb(w.a, "review", di.FX_BUILD, sha, "--refire")
    w.check("DEPL-dShippedRelease-144 S30: while the pin still refuses a disposed review is not fired again", refused[0] == 2 and
            "only one that reads pending is fired again" in refused[1] and dict(read_record(w, w.b, sha)[2])["review"] == field, refused)
    held = [di.check_review_field(di.FX_BUILD, sha, field, w.a)]
    write_fixture_files(di.resolve_outcome_path(sha, w.a).parent, {sha: "class: landed-gated\nlanding_prior_tip: %s\nrun: plant\n" % prior})
    held.append(di.check_review_field(di.FX_BUILD, sha, field, w.a))
    w.check("DEPL-dShippedRelease-125 AC21: the close's term takes that report only while the pin refuses so", held == ["", di.PIN_ANSWERS], held)
    rc, said = run_reviewed_close(w, sha)
    w.check("DEPL-dShippedRelease-144 AC22: the close is held by that word and never as forged", rc == 3 and "forged" not in said and
            "close — %s · held · check_landing_review · pin now answers\n" % di.FX_BUILD in said, (rc, said))
    rc, said = w.run_verb(w.a, "review", di.FX_BUILD, sha, "--refire")
    w.check("DEPL-dShippedRelease-144 AC22: and the review is fired then, over the range the pin gives", rc == 3 and FX_FIRED in said and
            '"base": "%s"' % prior in said and dict(read_record(w, w.b, sha)[2])["review"] == di.REVIEW_FIRED, (rc, said))


def check_clean_record(w, sha, other):
    """DEPL-dShippedRelease-113 over the green landing of `sha`, whose review nobody disposed yet. The return of a review that found
    nothing is written down as a clean record of this landing and disposed (AC1). Asked again the verb prints what stands, and a
    record that a run cut short left on an earlier day is the one disposed, the only one there. A return that says something else
    writes nothing over it. Then a review whose one finding was refuted, its table kept and no finding counted (AC2). Before any of
    them each return that is no clean one, and each landing nobody can write a record of, leaves the tree and the field as they
    were (AC3, S4). So does each return that counts a finding or is no review of a diff, with the first key that says so on the line
    (DEPL-dShippedRelease-135), and so does the clean return of the landing of `other`, by `check_return_bound`. The key of each return
    is of the range this landing's own pin answers (DEPL-dShippedRelease-142 AC4)."""
    unit = "TOOL-%s-1" % di.FX_BUILD
    folder, tail = "memory/builds/%s/reviews/" % di.FX_BUILD, "-review-%s-landing-%s.md" % (unit, sha[:8])
    base, given = di.read_pin_range(sha, w.a)[0], w.top / "return.json"
    span = (base, sha)
    head, ref = "record-clean — %s · " % sha[:8], "%s/%s" % (di.LANDING_NS, sha)

    def run_record(text):
        given.write_text(text if isinstance(text, str) else json.dumps(text), encoding="utf-8")
        return w.run_verb(w.a, "record-clean", sha, str(given))

    def read_records():
        return {p.name: p.read_text(encoding="utf-8") for p in sorted((w.a / folder).glob("*-landing-*"))}

    def read_state():
        return read_git(w.a, "status", "--porcelain", "--untracked-files=all")[1], w.read_ref(ref)
    stood = read_state()
    got = {what: run_record(text) for what, text in (
        ("report", render_clean_return(span, report="r.md")), ("pending", render_clean_return(span, pending=["lens-a"])),
        ("exit", render_clean_return(span, exit="halted")), ("round", render_clean_return(span, round="1")))}
    w.check("DEPL-dShippedRelease-113 AC3: a return with a report, one with an agent that did not come back and one that did not run to "
            "its end are refused by the key that says so, and write nothing", got == {
                what: (2, "%snot a clean return · %s\n" % (head, what)) for what in got} and read_state() == stood, got)
    whole = render_clean_return(span, [(1, "refuted")])
    audit = whole["shape"].replace("kind=diff-review", "kind=spec-audit")
    found = {**whole, "note": "complete", "roundState": "CONVERGING"}   # as the harness returns a review whose report names no path
    got = {what: run_record(text) for what, text in (
        ("confirmed", {**found, "confirmed": 2, "blockers": 0, "highs": 1}), ("unverified", {**found, "unverified": 1}),
        ("blockers", {**whole, "blockers": 1}), ("shape", {**whole, "shape": audit}), ("note", {**whole, "note": "partial"}))}
    w.check("DEPL-dShippedRelease-135 AC1 and AC2 and DEPL-dShippedRelease-138 AC10: a return that counts a finding or a blocker and names no "
            "report, one of the audit of a spec and one whose note is no clean one are refused by the key that says so, and write nothing", got == {
                what: (2, "%snot a clean return · %s\n" % (head, what)) for what in got} and read_state() == stood, got)
    got = [run_record(text) for text in ("{not json", "[]", "")]
    w.check("DEPL-dShippedRelease-113 AC3: and so is a file that does not parse or holds no return", [rc for rc, _said in got] == [2] * 3
            and all("deploy.record-clean — refused · the return " in said for _rc, said in got) and read_state() == stood, got)
    may, none = ("unverified", "uncertain"), render_clean_return(span)
    clean = [di.derive_unclean_key(got) for got in (whole, none, {**whole, "confirmed": 0}, {**none, "unverified": 0})]
    lacks = {key: di.derive_unclean_key({k: v for k, v in whole.items() if k != key}) for key, _test in di.CLEAN_RETURN}
    w.check("DEPL-dShippedRelease-113 S4 and DEPL-dShippedRelease-135 S1: a clean return of either kind is one, and a key it lacks is "
            "named, but for the two counts the harness leaves out", clean == [None] * 4 and lacks == {
                key: None if key in may else key for key in lacks} and set(may) < set(lacks), (clean, lacks))
    odd = {"report": ("",), "exit": (None, "completed"), "pending": (None, 0, ["lens-a"]), "round": (True, 0, "1"), "appendix": (None,),
           "note": (None, "", "complete", "Clean: 0 findings", whole["note"] + "\n## Verdict: BLOCKED"), "blockers": (0, 1, False, [], ""),
           "shape": (None, "", "kind=diff-review", audit, audit.replace(" shape=-", " shape=kind=diff-review"),
                     whole["shape"].replace("kind=diff-review", "kind=diff-reviews")),
           "key": (None, "", 1, "diff-review-r1-fx", render_review_key(span, kind="spec-audit"), render_review_key(span, 0),
                   " " + whole["key"], whole["key"].replace(base[:12], base[:8]), whole["key"].replace(sha[:12], "HEAD"),
                   "diff-review-r1-unresolved-0badf00d-0badf00d"),
           "confirmed": (None, False, "", "0", {}, [{}], 0.0, 1, -1), **{key: (None, False, [], "0", 0.0, 1) for key in may}}
    moved = {key: [di.derive_unclean_key({**whole, key: said}) for said in values] for key, values in odd.items()}
    w.check("DEPL-dShippedRelease-113 S4 and DEPL-dShippedRelease-135 S1: each key is named where it says anything but what a clean "
            "return says there: a word nobody declared, a false for a zero, a kind that only the line's later field `shape` names, and a "
            "key of another kind, of no round or of no two ends (DEPL-dShippedRelease-142 S1)", (
                moved == {key: [key] * len(values) for key, values in odd.items()} and set(moved) == set(lacks)), moved)
    landed = dict(read_record(w, w.a, sha)[2])
    for what, units in (("no unit", "-"), ("a path for a unit", "../x-1")):
        with mock.patch.multiple(di, read_landing=lambda *_args, units=units: (di.RECORDED, {**landed, "units": units}),
                                 read_pin_range=mock.Mock(side_effect=AssertionError("read"))):
            got = run_record(render_clean_return(span))
        w.check("DEPL-dShippedRelease-113 S4: a landing whose record names %s gets no clean record" % what, got[0] == 2 and
                "names no unit a review could serve" in got[1] and read_state() == stood, got)
    with build_hidden_kit(script=di.PIN_SCRIPT):
        got = run_record(render_clean_return(span))
    w.check("DEPL-dShippedRelease-138 AC7: with no workflows kit to pin the landing the verb says so and writes nothing", got == (
        2, head + "no workflows kit\n") and read_state() == stood, got)
    check_return_bound(w, span, read_landing_range(w, other), run_record, read_state)
    with mock.patch.multiple(di, read_landing=lambda *_args: (di.RECORDED, landed), read_pin_range=lambda *_args: (base, di.PIN_RECORDED),
                             run_review_disposal=mock.Mock(side_effect=ValueError("planted: no disposal"))):
        got = run_record(render_clean_return(span))
    w.check("DEPL-dShippedRelease-113 S4: a disposal that raises takes the record away again", got[0] == 2 and "planted: no disposal" in
            got[1] and read_state() == stood, got)
    rc, said = run_record(render_clean_return(span))
    wrote, printed = read_records(), read_record(w, w.b, sha)[1]
    name = next(iter(wrote), "")   # its date is the day of the write, which may turn while this case runs
    field = "disposed · 0 finding(s) · " + folder + name
    record = "\n".join([
        "**Serves:** diff-review " + unit, "**Caused-by:** " + unit, "# Landing review of %s — no report returned" % sha[:8],
        "**Reviewed range:** `%s...%s`. **ROUND 1.**" % (base[:8], sha[:8]), "## Verdict: CLEAN",
        "The harness returned no report: clean: 0 findings.", ""])
    w.check("DEPL-dShippedRelease-113 AC1, DEPL-dShippedRelease-135 AC3 and DEPL-dShippedRelease-142 AC4: a review that found nothing is "
            "written down as a clean record of this landing, and disposed", (rc, wrote) == (0, {name: record}) and
        re.fullmatch(r"\d{4}-\d{2}-\d{2}" + re.escape(tail), name) and head + folder + name + "\n" in said and "review\t" + field in printed.splitlines(), (rc, said, printed, wrote))
    stood = read_state()
    got = run_record(whole)
    w.check("DEPL-dShippedRelease-113 S1: a landing disposed already is printed as it stands, whatever the return, and nothing is written",
            got == (0, head + field + "\n") and read_state() == stood, got)
    early = "2026-01-01" + tail
    (w.a / folder / name).rename(w.a / folder / early)
    write_landing_plant(w, sha, units=unit, core="green", review="pending")
    stood = read_state()
    got = run_record(whole)
    w.check("DEPL-dShippedRelease-113 S1: a record of this landing that says something else is not written over, nor is a second one", got[
        0] == 2 and folder + early in got[1] and read_state() == stood and read_records() == {early: record}, got)
    later = "2026-01-02" + tail
    write_fixture_files(w.a, {folder + later: record})
    two, got = read_state(), run_record(render_clean_return(span))
    w.check("DEPL-dShippedRelease-144 AC19: two records of one landing dispose nothing, though each says what the return does, and both are "
            "named", got == (2, "deploy.record-clean — refused · %s and %s are 2 records of this landing, and one is all it has: keep the one "
                             "that stands\n" % (folder + early, folder + later)) and read_state() == two, got)
    (w.a / folder / later).unlink()
    with mock.patch.object(di, "run_review_disposal", side_effect=ValueError("planted: no disposal")):
        got = run_record(render_clean_return(span))
    w.check("DEPL-dShippedRelease-144 AC19: and a disposal that fails over a record which stood before the run leaves it as it was", got[0] == 2
            and "planted: no disposal" in got[1] and read_state() == stood and read_records() == {early: record}, got)
    rc, said = run_record(render_clean_return(span))
    w.check("DEPL-dShippedRelease-113 S1 and S3: the record a run left the day before is the one disposed, and the only one", (
        rc, read_records()) == (0, {early: record}) and dict(read_record(w, w.a, sha)[2])["review"] ==
        "disposed · 0 finding(s) · " + folder + early, (rc, said, read_records()))
    (w.a / folder / early).unlink()
    write_landing_plant(w, sha, units=unit, core="green", review="pending")
    rc, said = run_record(whole)
    [(name, kept)] = read_records().items()
    w.check("DEPL-dShippedRelease-113 AC2, DEPL-dShippedRelease-135 AC3 and DEPL-dShippedRelease-142 AC4: a review whose one finding was "
            "refuted keeps its table and counts none", rc == 0 and kept.endswith("## Verdict: CLEAN\nThe harness returned no report: all findings adjudicated and "
                                                     "refuted.\n\n" + whole["appendix"] + "\n") and
            di.read_report_verdict(kept) == "CLEAN" and di.read_report_facts(kept, w.a)["rows"][0]["verdict"] == "refuted" and
            dict(read_record(w, w.a, sha)[2])["review"] == "disposed · 0 finding(s) · " + folder + name, (rc, said, kept))
    (w.a / folder / name).unlink()
    write_landing_plant(w, sha, units=unit, core="green", review="pending")
    with mock.patch.object(di, "write_core_fields", lambda *_args: di.NOT_RECORDED):
        rc, said = run_record(render_clean_return(span))
    left = read_records()
    w.check("where the disposal answers 2 since the field's write failed, the record is taken away again and the field is pending", (
        rc, left) == (2, {}) and dict(read_record(w, w.a, sha)[2])["review"] == "pending", (rc, said, left))
    rc, said = run_record(render_clean_return(span))
    left = read_records()
    w.check("DEPL-dShippedRelease-114: and a second run writes it once more and disposes it", (rc, list(left.values())) == (0, [record]) and dict(
        read_record(w, w.a, sha)[2])["review"] == "disposed · 0 finding(s) · " + folder + next(iter(left), ""), (rc, said, read_records()))
    for name in left:
        (w.a / folder / name).unlink()


def check_return_bound(w, span, other, run_record, read_state):
    """DEPL-dShippedRelease-142 over the landing whose pin answers `span`: whose review a clean return is of, by its `key`. That of the
    landing whose range is `other`, one over this landing's commit from another tip, and one whose key and `round` name two rounds are
    refused by `key` (AC1), and so are one with no key and one that ran over a ref (AC2). Where the lander's record is gone from this
    node the pin refuses, and so does the verb, in the pin's words (AC3). Each is run by `run_record` and leaves `read_state` as it was.
    Then the honest return of a node that pinned another tip than this one, the pin's answer planted. It is written down with the
    range it ran over where this node holds the lander's record, and where this one only derives a tip it is `unpinned`."""
    base, sha = span
    head, whole, stood = "record-clean — %s · " % sha[:8], render_clean_return(span), read_state()

    def run_changed(**changed):
        return run_record({**whole, **changed})
    stale = {"another landing's": render_clean_return(other), "over this landing from another tip": render_clean_return(("4" * 40, sha)),
             "of another round than it says": {**whole, "key": render_review_key(span, 2)}}
    got = {what: run_record(said) for what, said in stale.items()}
    w.check("DEPL-dShippedRelease-142 AC1: a clean return which is of no review of this landing is refused by its key, and writes nothing",
            other != span and got == dict.fromkeys(stale, (2, head + "not a clean return · key\n")) and read_state() == stood, got)
    got = [run_record({key: said for key, said in whole.items() if key != "key"}),
           run_changed(key="diff-review-r1-unresolved-0badf00d-0badf00d")]
    w.check("DEPL-dShippedRelease-142 AC2: so is one with no key, and one whose review ran over an end that was no full sha", got == [
        (2, head + "not a clean return · key\n")] * 2 and read_state() == stood, got)
    outcome = di.resolve_outcome_path(sha, w.a)
    kept = outcome.read_bytes()
    outcome.unlink()
    got = run_record(whole)
    outcome.write_bytes(kept)
    w.check("DEPL-dShippedRelease-142 AC3: a landing this node can pin no range of is refused in the pin's words, and writes nothing", got == (
        2, "%spin refused · linear-history · this node holds no outcome record of %s, and the tip before it is not derived: prior-underived · no merge the "
           "lander prepared is on the first-parent line of %s\n" % (head, sha[:8], sha)) and read_state() == stood, got)
    older, wrote = run_fixture_git(w.a, "commit-tree", sha + "^{tree}", "-m", "an older tip"), []
    with mock.patch.multiple(di, read_pin_range=lambda *_args: (older, di.PIN_RECORDED), derive_landing_prior_tip=lambda *_args: base,
                             write_landing_report=lambda _say, _sha, _got, text, _root: wrote.append(text) or 0):
        got = run_record(whole)
    w.check("DEPL-dShippedRelease-142 S1: the return of a review that a node with no lander's record pinned passes on the node which has "
            "it, and the record states the range that review ran over", got == (0, "") and len(wrote) == 1 and
            "`%s...%s`" % (base[:8], sha[:8]) in wrote[0], (got, wrote))
    with mock.patch.object(di, "read_pin_range", lambda *_args: (older, di.PRIOR_DERIVED)):
        got = run_record(whole)
    w.check("DEPL-dShippedRelease-142 S1: and the one of a review that the landing's node pinned is unpinned on a node which derives an "
            "older tip, and is not called another landing's", got == (
                2, "%sunpinned · this node holds no outcome record of %s, and its review starts at %s, past the tip %s that is derived "
                   "here\n" % (head, sha[:8], base[:8], older[:8])) and read_state() == stood, got)


def check_count_reads(w):
    """DEPL-dShippedRelease-85 S1 and S2 with no landing: what `derive_report_count` makes of each spelling of a report's table,
    None where it refuses it, and that the close and `dispose-landing` both go by that answer: the field with it passes, each other
    count is forged by the term `count`, and the verb files nothing for a table that has none. Each table is read once, by the
    review harness kit's `--facts` (DEPL-dShippedRelease-116), and that answer is handed to each side. Each is the one of a rendered
    report that says it found something, whole or altered in what its name says."""
    whole = render_review_report("2" * 40, "1" * 40, "CLEAN WITH FIXES", [(1, "confirmed"), (2, "refuted"), (3, "confirmed")])
    title, _blank, head, line, *rows = whole[whole.index(FX_APPENDIX):].rstrip("\n").split("\n")
    bar, more = "a \\| b", render_report_fault(rows[2], "| 3 |", "| 4 |")

    def render_verdict_first(row):
        """The line `row` of the table with the cell of its verdict column moved ahead of every other."""
        cells = re.split(r"(?<!\\)\|", row)
        return "|".join([cells[0], cells.pop(1 + FX_COLUMNS.index("verdict")), *cells[1:]])
    tables = {
        "as the harness writes it": (2, [title, "", head, line, *rows]),
        "no table": (None, []), "a title and no table": (None, [title, "", "none"]), "a head and no row": (None, [title, "", head, line]),
        "a head and no row under its line": (None, [FX_SHAPE, "", title, "", head, line]),
        "a table under another title": (None, ["## Findings", "", head, line, *rows]),
        "its verdict column moved": (2, [title, "", *(render_verdict_first(row) for row in (head, line, *rows))]),
        "a bar in a cell ahead of the verdict": (1, [title, "", head, line, render_report_fault(rows[0], "own.txt:1", bar)]),
        "the word in another column": (None, [title, "", head, line, render_report_fault(rows[1], bar, "confirmed")]),
        "a row under a blank line": (None, [title, "", head, line, *rows, "", more]),
        "a capital": (None, [title, "", head, line, *rows, render_report_fault(more, "confirmed", "Confirmed")]),
        "a bold word": (None, [title, "", head, line, *rows, render_report_fault(more, "confirmed", "**confirmed**")]),
        "no verdict column": (None, [title, "", render_report_fault(head, "| verdict |", "| Verdict |"), line, *rows]),
        "a bar nobody escaped": (None, [title, "", head, line, *rows, render_report_fault(more, bar, "a | b")]),
        "a finding with no id": (None, [title, "", head, line, *rows, render_report_fault(more, "| 4 |", "| - |")]),
        "one id twice": (None, [title, "", head, line, *rows, rows[0]])}

    def render_shape_said(old, new):
        """The harness's line, which says two are confirmed, with its one `old` replaced by `new`, and the blank line under it."""
        return [render_report_fault(FX_SHAPE, old, new), ""]
    counted = {
        "its line says as many": (2, [FX_SHAPE, "", title, "", head, line, *rows]),
        "its line says one more": (None, [*render_shape_said("confirmed=2", "confirmed=3"), title, "", head, line, *rows]),
        "its line says one fewer": (None, [*render_shape_said("confirmed=2", "confirmed=1"), title, "", head, line, *rows]),
        "its line has no count": (2, [*render_shape_said("confirmed=2", "confirmed=-"), title, "", head, line, *rows]),
        "a line of an earlier stage": (2, [*render_shape_said("at=synth raw=3 confirmed=2", "at=verify raw=3 confirmed=1"), title, "",
                                           head, line, *rows])}
    tables.update(counted)
    refusals = {**dict.fromkeys(counted, " row(s) against confirmed="), **dict.fromkeys(
        ("no table", "a title and no table", "a table under another title"), "no appendix under CLEAN WITH FIXES"), **dict.fromkeys(
        ("a capital", "a bold word"), "1 finding(s) not adjudicated"), **dict.fromkeys(
        ("a head and no row", "a head and no row under its line"), "table holds no row"),
        "a row under a blank line": "is a row below the end of the table",
        "the word in another column": "no confirmed row under CLEAN WITH FIXES"}
    got, terms, filed = {}, {}, {}
    for what, (want, lines) in tables.items():
        text = whole[:whole.index(FX_APPENDIX)] + "\n".join([*lines, ""])
        facts = di.read_report_facts(text, w.a)
        try:
            got[what] = di.derive_report_count(facts, di.read_report_verdict(text))
        except ValueError:
            got[what] = None
        for count in range(4):
            with mock.patch.multiple(di, read_landing_report=lambda *_args, count=count, text=text: (count, "r.md", text),
                                     read_report_facts=lambda *_args, facts=facts: facts, test_report_names_landing=lambda *_args: True):
                terms[what, count] = di.check_review_field(di.FX_BUILD, "1" * 40, "disposed · %d finding(s) · r.md" % count, w.a) == (
                    "" if count == want else "forged · count")
        try:
            filed[what] = len(di.parse_confirmed_findings(text, facts)) == want
        except ValueError as e:
            filed[what] = want is None and refusals.get(what, "does not read: ") in str(e)
    w.check("DEPL-dShippedRelease-85 S1: a report's count is the rows its verdict column confirms, and a table that cannot be "
            "counted by is refused", got == {what: want for what, (want, _lines) in tables.items()}, got)
    w.check("DEPL-dShippedRelease-117 S2 to S4: the harness's line refuses a table with another number of confirmed rows, on both sides, "
            "and is no count itself", all(got[what] == want and filed[what] and all(terms[what, count] for count in range(4))
                                          for what, (want, _lines) in counted.items()), (got, filed))
    w.check("DEPL-dShippedRelease-85 S2: a field passes by that count alone, and by none over a table that has none", all(
        terms.values()), [key for key, held in terms.items() if not held])
    w.check("DEPL-dShippedRelease-85 S1: and as many are filed, or the report is refused and what is wrong with it is named", all(
        filed.values()), filed)
    check_table_rule(w)
    check_facts_door(w)


def check_table_rule(w):
    """Which of the three rules answers each table of findings, under each verdict and each count the harness's own line can state, with
    no landing: no table and one that is malformed (DEPL-dShippedRelease-115 S1 to S4), one with a row nobody judged
    (DEPL-dShippedRelease-118), and one with no row or none confirmed (DEPL-dShippedRelease-136 S1 to S3). The close and `dispose-landing`
    answer each alike, over a field of the rows it confirms and over one of another count.
    The facts say nothing of a verdict, so each report is read once, by the review harness kit's `--facts`, and graded under all three."""
    listed = {"none": (), "read": ("confirmed", "confirmed"), "malformed": ("confirmed", "confirmed"), "rowless": (),
              "refuted": ("refuted",), "unjudged": ("uncertain", "refuted")}

    def render_ruled(verdict, count, table):
        """A report of `verdict` whose harness's line says `count`, which has no such line where that is None, over that table."""
        shape = None if count is None else render_report_fault(FX_SHAPE, " confirmed=2 ", " confirmed=%s " % count)
        if table == "rowless":
            return render_rows_lost("2" * 40, "1" * 40, verdict, shape)
        text = render_review_report("2" * 40, "1" * 40, verdict, list(enumerate(listed[table], 1)), shape)
        return render_report_fault(text, "| verdict |", "| Verdict |") if table == "malformed" else text

    def derive_answer(verdict, count, table):
        """The line `dispose-landing` owes that report, '' where it files its rows."""
        if table == "malformed":
            return "its table of findings does not read: malformed: the appendix has no `verdict` column"
        if table == "none":
            return "" if verdict == "CLEAN" and count in (None, 0) else "no appendix under " + verdict
        if table == "rowless":
            return "table holds no row"
        if table == "unjudged":
            return "1 finding(s) not adjudicated"
        if table == "refuted" and verdict != "CLEAN":
            return "no confirmed row under " + verdict
        rows = listed[table].count("confirmed")
        return "" if count in (None, "-", rows) else "%d row(s) against confirmed=%s" % (rows, count)
    want, got = {}, {}
    for table, count in (("none", None), ("none", 0), ("none", 1), ("none", "-"), ("read", None), ("read", 2), ("malformed", None),
                         ("rowless", None), ("rowless", 0), ("rowless", 2), ("rowless", "-"), ("refuted", None), ("refuted", 0),
                         ("refuted", 2), ("refuted", "-"), ("unjudged", None), ("unjudged", 0)):
        facts = di.read_report_facts(render_ruled("CLEAN", count, table), w.a)
        for verdict in di.REPORT_VERDICTS:
            text, rows = render_ruled(verdict, count, table), 2 if table == "read" else 0
            try:
                said = "%d filed" % len(di.parse_confirmed_findings(text, facts))
            except ValueError as e:
                said = str(e)
            answer = derive_answer(verdict, count, table)
            got[table, count, verdict], want[table, count, verdict] = [said], [answer or "%d filed" % rows]
            for stated in (rows, 1):
                with mock.patch.multiple(di, read_landing_report=lambda *_args, stated=stated, text=text: (stated, "r.md", text),
                                         read_report_facts=lambda *_args, facts=facts: facts, test_report_names_landing=lambda *_args: True):
                    got[table, count, verdict].append(di.check_review_field(
                        di.FX_BUILD, "1" * 40, "disposed · %d finding(s) · r.md" % stated, w.a))
                want[table, count, verdict].append("forged · verdict" if verdict == "BLOCKED" and stated == 0 else
                                                   "" if not answer and stated == rows else "forged · count")
    missed = {key: (said, want[key]) for key, said in got.items() if said != want[key]}
    for what, tables in (
            ("DEPL-dShippedRelease-115 S1 to S4: a report with no table passes on a clean verdict whose harness line, if any, counts none, "
             "and one with a malformed table never", ("none", "read", "malformed")),
            ("DEPL-dShippedRelease-136 S1: a table with no row passes under no verdict, whatever the harness's line counts", ("rowless",)),
            ("DEPL-dShippedRelease-136 S2: one with no confirmed row passes under a clean verdict alone", ("refuted",)),
            ("DEPL-dShippedRelease-136 S2: one with a row nobody judged is refused by that, under every verdict", ("unjudged",))):
        said = {key: pair for key, pair in missed.items() if key[0] in tables}
        w.check(what + ", the close and the disposal alike", not said, said)


def check_facts_door(w):
    """DEPL-dShippedRelease-116 S3 and S5 with no landing: the kit's own process answers each row of a table as its text has it, with
    a letter beyond ASCII, a line that ends on CR LF and an escaped bar in them, and a refuted row beside a confirmed one. Then each
    way that process can fail, a stand-in for the kit's script in its place: every one is refused as a dead probe by the read the
    close and the disposal share, so neither reads it as a forgery, as a count of 0 or as an absent kit."""
    honest = render_review_report("2" * 40, "1" * 40, "CLEAN")
    text = render_report_fault(render_review_report("2" * 40, "1" * 40, "CLEAN WITH FIXES", [(1, "confirmed"), (2, "refuted")]),
                               "| 1 | fx | own.txt:1 |", "| 1 | é — ü | a \\| b |")
    text = render_report_fault(text, "| none — planted |", "| - |\r")
    got = di.read_report_facts(text, w.a)
    w.check("DEPL-dShippedRelease-116 S3: the bytes of a report reach the kit's parser as they are, and every row comes back", got == {
        "table": "ok", "why": "", "rows": [dict(zip(FX_COLUMNS, row)) for row in (
            ("1", "é — ü", "a | b", "LOW", None, "confirmed", "a | b", None, None, None),
            ("2", "fx", "own.txt:1", "LOW", None, "refuted", "a | b", None, None, None))], "range": ["2" * 8, "1" * 8],
        "kind": "diff-review", "shape": None}, got)
    home, failed = w.top / "facts", {}

    def render_said(**facts):
        return "print(%r)" % json.dumps(facts)
    for what, body, said in (("another exit", "sys.exit(3)", "exit 3"), ("a trace", "raise OSError('x')", "exit 1 · "),
                             ("prose", "print('no facts')", "exit 0 · no facts"), ("no word", "", "exit 0 · exit 0"),
                             ("no rows", render_said(table="no-appendix", range="none"), "read no findings, exit 0 · {"),
                             ("no such state", render_said(table="x", rows=[], range="none"), "read no findings, exit 0 · {"),
                             ("a row with no verdict", render_said(table="ok", rows=[{"id": "1"}], range="none"),
                              "read no findings, exit 0 · {"),
                             ("no range", render_said(table="ok", rows=[]), "read no range, exit 0 · {"),
                             ("a word that is no answer", render_said(table="ok", rows=[], range="HEAD"), "read no range, exit 0 · {"),
                             ("an empty end", render_said(table="ok", rows=[], range=["", "1" * 40]), "read no range, exit 0 · {"),
                             ("one end", render_said(table="ok", rows=[], range=["1" * 40]), "read no range, exit 0 · {"),
                             ("no binding", render_said(table="ok", rows=[], range="none"), "read no binding, exit 0 · {"),
                             ("a binding that is no answer", render_said(table="ok", rows=[], range="none", kind="review"),
                              "read no binding, exit 0 · {"),
                             ("no shape", render_said(table="ok", rows=[], range="none", kind=None), "read no shape, exit 0 · {"),
                             *(("a shape that reads %r" % shape, render_said(table="ok", rows=[], range="none", kind=None, shape=shape),
                                "read no shape, exit 0 · {") for shape in ("0", -1, True)),
                             ("no answer in time", "import time; time.sleep(60)", "did not answer within 2 s"),
                             ("no start", "", None)):
        write_fixture_files(home, {di.FACTS_SCRIPT: "import sys\n%s\n" % body})
        with build_hidden_kit(home), mock.patch.multiple(di, read_landing_report=lambda *_args: (0, "r.md", honest),
                                                         test_report_names_landing=lambda *_args: True), \
                mock.patch.object(di, "WAIT_BOUND_S", 2 if "time" in body else di.WAIT_BOUND_S), \
                mock.patch.object(sys, "executable", sys.executable if said else str(home / "none")):
            try:
                failed[what] = di.check_review_field(di.FX_BUILD, "1" * 40, "disposed · 0 finding(s) · r.md", w.a)
            except ValueError as e:
                failed[what] = str(e).startswith("dead probe · ") and (said or "exit 2 · ") in str(e) or str(e)
    w.check("DEPL-dShippedRelease-116 S5: a reader that is there and fails is a dead probe, in each way it can fail, and an answer "
            "with no range it can hold a landing to, or that leaves out what the report is bound as or counts by, is one", all(
                held is True for held in failed.values()), failed)
    check_pin_door(w)


def check_pin_door(w):
    """DEPL-dShippedRelease-109 S3 with no landing: what the close makes of each answer of the review harness kit's pin, a stand-in for
    that script in its place. The base it prints decides, a refusal with a class holds by that class and never as a forgery, and every
    other answer is a dead probe, a refusal with no class among them (DEPL-dShippedRelease-125 S30)."""
    home, sha, got, want = w.top / "pin", "1" * 40, {}, {}
    honest = render_review_report("2" * 40, sha, "CLEAN")
    dead = "dead probe · %s --landing read no pin, " % di.PIN_SCRIPT
    pinned = "print('{\"base\": \"%s\", \"base-source\": \"%s\"}')"
    for what, body, said in (
            ("the base stated", pinned % ("2" * 40, di.PIN_RECORDED), ""),
            ("a refusal", "sys.exit('%sno tip')" % di.PIN_REFUSED, "exit 1 · "),
            ("a refusal at its own exit", "sys.stderr.write('%sno-tip · none here\\n'); sys.exit(2)" % di.PIN_REFUSED,
             "pin refused · no-tip · none here"),
            ("a refusal with no class", "sys.stderr.write('%sgit log did not answer: x\\n'); sys.exit(2)" % di.PIN_REFUSED, "exit 2 · "),
            ("another exit", "sys.exit(3)", "exit 3 · "), ("a usage error", "sys.exit(2)", "exit 2 · "),
            ("prose", "print('no pin')", "exit 0 · no pin"),
            ("an empty base", pinned % ("", di.PIN_RECORDED), "exit 0 · {"), ("no such source", pinned % ("2" * 40, "x"), "exit 0 · {")):
        write_fixture_files(home, {di.PIN_SCRIPT: "import sys\n%s\n" % body})
        facts = {"table": "no-appendix", "rows": [], "why": "", "range": ["2" * 8, sha[:8]], "kind": "diff-review",
                 "shape": None}
        with build_hidden_kit(home, di.PIN_SCRIPT), mock.patch.multiple(di, read_report_facts=lambda *_args, facts=facts: facts,
                                                                        read_landing_report=lambda *_args: (0, "r.md", honest)):
            try:
                got[what] = di.check_review_field(di.FX_BUILD, sha, "disposed · 0 finding(s) · r.md", w.a)
            except ValueError as e:
                got[what] = said if said and str(e).startswith(dead + said) else str(e)
        want[what] = said
    with build_hidden_kit(script=di.PIN_SCRIPT), mock.patch.multiple(di, read_report_facts=lambda *_args: facts,
                                                                     read_landing_report=lambda *_args: (0, "r.md", honest)):
        got["no kit"], want["no kit"] = di.check_review_field(di.FX_BUILD, sha, "disposed · 0 finding(s) · r.md", w.a), di.NO_REVIEW_KIT
    w.check("DEPL-dShippedRelease-109 S3: the close holds a report to the base the pin prints, a refusal is said by its class, and a pin that "
            "fails is a dead probe", got == want, (got, want))


def check_review_report(w, sha, landed, report, text, held):
    """DEPL-dShippedRelease-83 AC1 and AC2 over the green landing of `sha`, whose review is owed and whose leases are over: a real
    report of another build on the default branch, named by its own path and by one that climbs to it out of this build's
    reviews folder, each holds the close by the term `path`. That the same report passes where its folder is its build's own
    keeps either from passing by a report nobody could read. Then the reads no path test decides, at that commit. The reports of
    DEPL-dShippedRelease-84 AC1 and AC2 stand in the build's own folder, and each holds the close by the term `verdict`: one that
    says `fine`, one of two verdicts, and one that blocks beside a count of 0. The last passes beside a count of 1, the one it lists.
    DEPL-dShippedRelease-85: `report`, of the bytes `text`, is the one `dispose-landing` read for `landed`, another landing of the
    build, and wrote the field `held` by. On the default branch it holds the close by the term `count` beside a count of 0 (AC1),
    and lets `held` by for `landed` (AC2). That very field on the landing of `sha` holds the close by the term `landing`, every
    other term passing (DEPL-dShippedRelease-90 AC1), and so does the honest report of `sha`, set by hand on the later landing
    `landed` once its bar is green (DEPL-dShippedRelease-111 AC2). A report bound to nothing, and an audit of a spec, that state this
    very landing's range hold it by that term too, and one that ends its range on `HEAD` holds it as unreadable and not as forged
    (DEPL-dShippedRelease-112). A report of two confirmed rows whose harness line counts three holds a field of two by the term
    `count` (DEPL-dShippedRelease-117 AC1), and so does one that found something and lost its appendix a field of none
    (DEPL-dShippedRelease-115 AC4). With the workflows kit hidden, an honest report holds the close by that kit's
    absence (DEPL-dShippedRelease-116 AC3). A node with no outcome record and no prepared merge to read can tell no
    range, and calls the honest report `pin refused` and not forged. A tip that does not read is a dead probe, and no forgery either
    (DEPL-dShippedRelease-125 AC20). Last, that landing disposed by a report whose range line is spelled
    as another review wrote it, two dots between short ends, is held by no term of the close (DEPL-dShippedRelease-109 AC3)."""
    folder, name = "memory/builds/%s/reviews/", "2026-01-01-review-%s.md"
    other = folder % di.FX_TWO + name % "real"
    stands, clean = read_landing_range(w, sha), "## Verdict: CLEAN"
    whole = render_review_report(*stands, "CLEAN")
    own = folder % di.FX_BUILD
    spelled = render_range_respelled(whole)
    stated = {"fine": render_report_fault(whole, clean, "## Verdict: fine"), "twice": render_report_fault(
        whole, clean, clean + "\n\n" + clean), "blocked": render_review_report(*stands, "BLOCKED", [(1, "confirmed")]), **{
            what: render_report_fault(whole, "**Serves:** diff-review ", binding) for what, binding in (
                ("unbound", "A review of "), ("audit", "**Serves:** spec-audit "))},
              "symbolic": render_report_fault(whole, "...%s`" % sha[:8], "...HEAD`"),
              "short": render_review_report(*stands, "CLEAN WITH FIXES", [(1, "confirmed"), (3, "confirmed")], render_report_fault(
                  FX_SHAPE, "confirmed=2", "confirmed=3")),
              "bare": render_report_fault(render_review_report(*stands, "CLEAN WITH FIXES", [(1, "confirmed"), (3, "confirmed")],
                                                               FX_SHAPE), FX_APPENDIX, "## Findings"),
              "rowless": render_rows_lost(*stands, "CLEAN WITH FIXES"),
              "cut": render_report_fault(render_review_report(*stands, "CLEAN WITH FIXES", [(1, "confirmed"), (3, "confirmed")]),
                                         "\n| 3 |", "\n\n| 3 |")}
    tip = write_main_commit(w, {
        other: whole, own + name % "real": whole, own + name % "mute": render_report_fault(whole, clean, "no verdict here"),
        own + "deep/r.md": whole, own + name % "spelled": spelled, **{own + name % what: said for what, said in stated.items()},
        report: text})
    value = "disposed · 0 finding(s) · "
    for ac, path in (("AC1", other), ("AC2", own + "../../%s/reviews/%s" % (di.FX_TWO, name % "real"))):
        write_landing_plant(w, sha, core="green", review=value + path)
        rc, said = w.run_verb(w.a, "close", di.FX_BUILD, sha)
        w.check("DEPL-dShippedRelease-83 %s: %s holds the close as no report of this build" % (ac, path), rc == 3 and
                "close — %s · held · check_landing_review · forged · path\n" % di.FX_BUILD in said, (rc, said))
    for ac, what in (("AC1", "fine"), ("AC1", "twice"), ("AC2", "blocked")):
        write_landing_plant(w, sha, core="green", review=value + own + name % what)
        rc, said = w.run_verb(w.a, "close", di.FX_BUILD, sha)
        w.check("DEPL-dShippedRelease-84 %s: a report that reads %s beside no finding holds the close as no verdict" % (ac, what), rc == 3 and
                "close — %s · held · check_landing_review · forged · verdict\n" % di.FX_BUILD in said, (rc, said))
    write_landing_plant(w, sha, core="green", review=value + own + name % "real")
    with build_hidden_kit():
        rc, said = w.run_verb(w.a, "close", di.FX_BUILD, sha)
    w.check("DEPL-dShippedRelease-116 AC3: with no workflows kit an honest report holds the close by that, and never as forged", rc == 3 and
            "close — %s · held · check_landing_review · no workflows kit\n" % di.FX_BUILD in said and "forged" not in said, (rc, said))
    for what, field in (("DEPL-dShippedRelease-85 AC1: a report of two confirmed findings beside a count of 0", value + report), (
            "DEPL-dShippedRelease-117 AC1: a report whose table lost a row that the harness's line counts, beside a count of the rest,",
            "disposed · 2 finding(s) · " + own + name % "short"), (
            "DEPL-dShippedRelease-115 AC4: a report of two findings whose appendix goes by another heading, beside a count of 0,",
            value + own + name % "bare"), (
            "DEPL-dShippedRelease-144 AC24: a report that found something over a table with no row, beside a count of 0,", value + own + name % "rowless"), (
            "DEPL-dShippedRelease-144 AC24: a report whose table a blank line cuts, beside a count of the rows above it,",
            "disposed · 1 finding(s) · " + own + name % "cut")):
        write_landing_plant(w, sha, core="green", review=field)
        rc, said = w.run_verb(w.a, "close", di.FX_BUILD, sha)
        w.check("%s holds the close by its count" % what, rc == 3 and
                "close — %s · held · check_landing_review · forged · count\n" % di.FX_BUILD in said, (rc, said))
    write_landing_plant(w, sha, core="green", review=held)
    rc, said = w.run_verb(w.a, "close", di.FX_BUILD, sha)
    w.check("DEPL-dShippedRelease-90 AC1 and DEPL-dShippedRelease-109 AC3: the report and the field of another landing of this build "
            "hold the close of this one", rc == 3 and "close — %s · held · check_landing_review · forged · landing\n" % di.FX_BUILD in said, (rc, said))
    for ac, what, why in (("AC1", "unbound", "forged · landing"), ("AC2", "symbolic", "range unreadable")):
        write_landing_plant(w, sha, core="green", review=value + own + name % what)
        rc, said = w.run_verb(w.a, "close", di.FX_BUILD, sha)
        w.check("DEPL-dShippedRelease-112 %s: a field that names a report which is %s holds the close as %s" % (ac, what, why), rc == 3 and
                "close — %s · held · check_landing_review · %s\n" % (di.FX_BUILD, why) in said and ("forged" in said) == (ac == "AC1"),
                (rc, said))
    got = di.check_review_field(di.FX_BUILD, sha, value + own + name % "audit", w.a, tip)
    w.check("DEPL-dShippedRelease-112 AC1: and so does one that names an audit of a spec", got == "forged · landing", got)
    got = [di.check_review_field(di.FX_BUILD, sha, value + own + name % "real", clone, tip) for clone in (w.a, w.b)]
    w.check("DEPL-dShippedRelease-90 S2 and DEPL-dShippedRelease-125 AC20: an honest report passes on the node that landed, and on one that "
            "can tell no range the pin is refused by its class, never forged", got == ["", "pin refused · linear-history · this node holds no outcome record of %s, and the tip before it is not "
            "derived: prior-underived · no merge the lander prepared is on the first-parent line of %s" % (sha[:8], sha)], got)
    write_landing_plant(w, sha, core="green", review=value + own + name % "real")
    with mock.patch.object(di, "read_advertised_tip", lambda _root: (None, "planted: the remote did not answer")):
        rc, said = w.run_verb(w.a, "close", di.FX_BUILD, sha)
        try:
            got = di.check_review_field(di.FX_BUILD, sha, value + own + name % "real", w.a)
        except ValueError as e:
            got = str(e)
    w.check("DEPL-dShippedRelease-125 AC20: with the remote gone the close is held on a dead probe, and so is the read of that report alone, "
            "and neither says forged", rc == 3 and "dead probe" in said and "forged" not in said and
            got == "dead probe · the advertised tip is unread: planted: the remote did not answer", (rc, said, got))
    got = di.check_review_field(di.FX_BUILD, landed, held, w.a, tip)
    w.check("DEPL-dShippedRelease-85 AC2: and the field the verb wrote by that report stands", got == "" and held ==
            "disposed · 2 finding(s) · " + report, (got, held))
    check_count_reads(w)
    got = di.check_review_field(di.FX_BUILD, sha, "disposed · 1 finding(s) · " + own + name % "blocked", w.a, tip)
    w.check("DEPL-dShippedRelease-84 S2: a review that blocks and filed what it found is disposed", got == "", got)
    got = [di.check_review_field(slug, sha, value + path, w.a, tip) for slug, path in (
        (di.FX_TWO, other), (di.FX_BUILD, other), (di.FX_BUILD, own + name % "real"), (di.FX_BUILD, own + name % "none"),
        (di.FX_BUILD, own + "deep/r.md"), (di.FX_BUILD, own + "deep"), (di.FX_BUILD, own + name % "mute"))]
    w.check("DEPL-dShippedRelease-83 S1: a report passes in its own build's reviews folder alone, and one that states no verdict is "
            "forged by that term", got == ["", "forged · path", "", *["forged · path"] * 3, "forged · verdict"], got)
    read = di.read_landing_report(di.FX_BUILD, "disposed · 2 finding(s) · " + own + name % "real", w.a, tip)
    w.check("DEPL-dShippedRelease-83 S1: the read gives the count stated, the path and the file's text", read == (
        2, own + name % "real", whole.strip()), read)
    write_landing_plant(w, sha, core="green", review=value + own + name % "spelled")
    rc, said = w.run_verb(w.a, "close", di.FX_BUILD, sha)
    w.check("DEPL-dShippedRelease-109 AC3: a report that states this landing's range in short ends, under another label, holds the "
            "close by no term", spelled != whole and (rc, said) == (0, "late-records — %s · terminal\n" % di.FX_BUILD), (rc, said))
    write_core_plant(w, landed, "GREEN")
    write_landing_plant(w, landed, core="green", review=value + own + name % "real")
    rc, said = w.run_verb(w.a, "close", di.FX_BUILD, landed)
    w.check("DEPL-dShippedRelease-111 AC2: the honest report of an earlier landing of this build, set by hand on a later one's field, "
            "holds its close", rc == 3 and "close — %s · held · check_landing_review · forged · landing\n" % di.FX_BUILD in said, (rc, said))


def check_review_first_walk(w, sha):
    """DEPL-dShippedRelease-108 AC1 and AC2, and DEPL-dShippedRelease-80 AC1 to AC4, whose two walks these are. The landing of `sha`,
    its record the one `--deploy record` wrote, is walked at the default policy to its close, and nobody calls the review verb. Then
    one whose own tree owes it a review is asked with no record, over a dead remote, and with a record that is refused or holds a
    word no item writes, none of which fires, and is walked until its review holds the walk ahead of the notice, then asked again. The
    driver's own `--trigger` runs, and a walk's review is counted by the line it prints. The log is of the calls made of it by the
    verb asked alone, in this process."""
    write_core_plant(w, sha, "GREEN")
    rc, said = run_deploy(w, w.a, "run", di.FX_BUILD, sha)
    printed, tip = read_record(w, w.b, sha)[1], w.read_ref(di.FX_MAIN)
    run_fixture_git(w.a, "fetch", "-q", FIXTURE_REMOTE)
    w.check("DEPL-dShippedRelease-108 AC1 and DEPL-dShippedRelease-80 AC1: a first walk at the default places no review, says so on the "
            "record and fires none", "deploy — landing review\nlanding — %s · review set\nreview — %s · %s\ndeploy — item.deploy.notify\n" % (
                sha[:8], sha[:8], FX_REVIEWED) in said and FX_FIRED not in said and "review\t" + FX_REVIEWED in printed.splitlines(),
            (rc, said[-3000:], printed))
    w.check("DEPL-dShippedRelease-108 AC1: and its close says that none was placed, passes, and lands its transition", rc == 0 and
            "landing review — %s · not placed · review.deploy=opt-in\n" % sha[:8] in said and "close — %s · closed · %s\n" % (
                di.FX_BUILD, sha[:8]) in said and di.read_close_commit(di.FX_BUILD, sha, tip, w.a) is not None, (rc, said[-900:]))
    owed, log, real = write_core_landing(w, files=FX_OWED, record=False), [], di.run_queue_driver
    ref = "%s/%s" % (di.LANDING_NS, owed)
    w.write_lease(di.FX_BUILD)   # the first walk ended it, and a mailbox that is closed would post no notice

    def run_logged(root, script, *args):
        log.extend([args] if script == di.TRIGGER_REVIEW_SH else [])
        return real(root, script, *args)

    def run_review():
        with mock.patch.object(di, "run_queue_driver", run_logged):
            return w.run_verb(w.a, "review", di.FX_BUILD, owed)
    got = run_review()
    w.check("DEPL-dShippedRelease-80 AC4: a landing with no record is absent, exit 1, and fires none", (got, log) == (
        (1, "landing — %s · absent\n" % owed[:8]), []), (got, log))
    hub = run_fixture_git(w.a, "remote", "get-url", FIXTURE_REMOTE)
    run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, (w.top / "gone.git").as_posix())
    rc, said = run_review()
    run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, hub)
    w.check("DEPL-dShippedRelease-80 AC4: a remote that does not answer is a dead probe, exit 2, and fires none", (rc, log) == (2, []) and
            said.startswith("landing — %s · dead probe · " % owed[:8]), (rc, said, log))
    for what, field, want, why in (
            ("S3: a record that is refused is exit 1", {"outcome": "held"}, 1, "landing — %s · refused · " % owed[:8]),
            ("AC3: a planted lgtm is exit 2, named", {"review": "lgtm"}, 2, "holds the review 'lgtm', which no item writes")):
        write_landing_plant(w, owed, **field)
        stood = w.read_ref(ref)
        rc, said = run_review()
        w.check("DEPL-dShippedRelease-80 %s, and fires and writes nothing" % what, (rc, log) == (want, []) and why in said and
                w.read_ref(ref) == stood != "", (rc, said, log))
    run_fixture_git(w.hub, "update-ref", "-d", ref)
    write_core_plant(w, owed, "GREEN")
    rc, first = run_deploy(w, w.a, "run", di.FX_BUILD)
    mail = run_fixture_git(w.hub, "for-each-ref", "--format=%(refname)", "refs/gov/mail/%s/" % di.FX_BUILD)
    w.check("DEPL-dShippedRelease-108 AC2: under owed the walk fires one review and is held there, and the notice after it is not run",
            rc == 3 and first.count(FX_FIRED) == 1 and "landing — %s · recorded · " % owed[:8] in first and first.endswith(
                "\n%s — landing review · held · exit 3\n" % di.SAY_WALK) and "item.deploy.notify" not in first and not mail,
            (rc, first[-1500:], mail))
    again = run_review()
    held = dict(read_record(w, w.b, owed)[2]).get("review")
    w.check("DEPL-dShippedRelease-80 AC2: that first walk leaves the review pending, and the second holds and fires none",
            (again[0], held, log) == (3, "pending", []) and "review — %s · pending · owed\n" % owed[:8] in first and
            again[1].splitlines()[1:] == ["review — %s · pending · fired already" % owed[:8], first.splitlines()[-2]],
            (first[-1500:], again, held, log))
    check_review_returned(w, owed)
    check_review_elsewhere(w, owed)


def check_review_returned(w, sha):
    """DEPL-dShippedRelease-114 AC1 and AC2 over the landing of `sha`, whose own tree owes it a review, one the walk fired and is held
    on: what the harness returned, driven from there. A review whose agents died is no result: its return writes no record and moves
    no field, and the close is held on. The one that is run again and finds nothing is written down, and the walk run again passes
    it, lands its record and closes the build, with no owner item. A deferred return that comes after that changes nothing.
    WHAT IT DOES NOT CHECK: that a harness whose agents died returns these keys, by `render_clean_return`."""
    given, folder = w.top / "return.json", "memory/builds/%s/reviews/" % di.FX_BUILD
    span = (di.read_pin_range(sha, w.a)[0], sha)

    def run_record(harness_return):
        """The verb's `(exit, output)` over that return, saved outside the clone."""
        given.write_text(json.dumps(harness_return), encoding="utf-8")
        return w.run_verb(w.a, "record-clean", sha, str(given))

    def read_state():
        """What a refusal has to leave as it was: the clone's commit and status, and the landing record's ref."""
        return read_session_tree(w), w.read_ref("%s/%s" % (di.LANDING_NS, sha))
    held, stood = "landing review — %s · deferred-platform · " % sha[:8], read_state()
    dead = render_clean_return(span, exit="deferred-platform", pending=["find:deploy", "verify:batch-1"], lensesDead=1, roundCount=None,
                               note="DEFERRED: 1/3 lenses died and the survivors found nothing")
    got = [run_record(said) for said in (dead, {**dead, "pending": ["synth"], "confirmed": 2, "round": None}, {**dead, "pending": []})]
    printed = read_record(w, w.b, sha)[1]
    w.check("DEPL-dShippedRelease-114 AC2: a deferred return is held, exit 3, whatever else it says, the agents that did not come back "
            "named, and it writes no record and leaves the field pending", got == [
                (3, held + named + "\n") for named in ("find:deploy, verify:batch-1", "synth", "-")] and read_state() == stood and
            "review\tpending" in printed.splitlines(), (got, printed, read_state(), stood))
    got = [run_record(said) for said in ({**dead, "report": "r.md"}, {k: v for k, v in dead.items() if k != "report"})]
    w.check("DEPL-dShippedRelease-114 S1: and one that holds a report, or does not say that there is none, is refused by that key", got ==
            [(2, "record-clean — %s · not a clean return · report\n" % sha[:8])] * 2 and read_state() == stood, got)
    rc, said = run_reviewed_close(w, sha)
    w.check("DEPL-dShippedRelease-114 AC2: and the close is held on the review", rc == 3 and "close — %s · held · check_landing_review · "
            "pending\n" % di.FX_BUILD in said, (rc, said))
    rc, said = run_record(render_clean_return(span))
    field = dict(read_record(w, w.b, sha)[2])["review"]
    report = field.rpartition(" · ")[2]
    w.check("DEPL-dShippedRelease-114 AC1 and DEPL-dShippedRelease-142 AC4: the review run again, which found nothing, is on record and "
            "disposed", rc == 0 and field ==
            "disposed · 0 finding(s) · " + report and report.startswith(folder) and (w.a / report).is_file(), (rc, said, field))
    stood = read_state()
    got = run_record(dead)
    w.check("DEPL-dShippedRelease-114 S1: a deferred return that comes after it changes nothing, and what stands is printed", got == (
        0, "record-clean — %s · %s\n" % (sha[:8], field)) and read_state() == stood, got)
    rc, said = run_deploy(w, w.a, "run", di.FX_BUILD, sha)
    run_fixture_git(w.a, "fetch", "-q", FIXTURE_REMOTE)
    made = di.read_close_commit(di.FX_BUILD, sha, w.read_ref(di.FX_MAIN), w.a)
    w.check("DEPL-dShippedRelease-114 AC1: the walk run again lands that record with the build's transition and closes on it, nothing "
            "called forged", rc == 0 and "review — %s · %s\n" % (sha[:8], field) in said and "close — %s · closed · %s\n" % (
                di.FX_BUILD, sha[:8]) in said and "forged" not in said and made and di.read_report_verdict(read_git(
                    w.hub, "show", "main:" + report)[1]) == "CLEAN", (rc, said[-1500:], made))
    raised = [row for row in di.read_mail_table("project", w.a) if row["kind"] == "question" and row["from-build"] == di.FX_BUILD]
    w.check("DEPL-dShippedRelease-114 AC1 and S3: and no owner item was raised on the way", not raised, raised)


def check_review_elsewhere(w, sha):
    """DEPL-dShippedRelease-133 AC1 and AC2 over the landing of `sha`, walked to its close, its review planted `pending` again: what
    the harness returned of a review that found something, `report` an absolute path in the tree `root` that the review ran in. A
    report outside that tree, one with no `root` to say which tree it is from, one that neither tree holds and one that is not directly in
    the reviews folder of this build, by each road that seems to lead there, each file nothing (DEPL-dShippedRelease-144 AC20). Then the one that
    stands only over there is copied here, byte for byte, and disposed, and the close, which reads it on the default branch, calls nothing
    forged; a filing that raises takes the copy away again, and another file at that path here is never written over (AC8). Last, that
    report by a path that starts on `./`, by a root that ends on a slash, and by its absolute path in this very tree with no `root` named,
    writes that same field."""
    top, (base, head) = read_git(w.a, "rev-parse", "--show-toplevel")[1], read_landing_range(w, sha)
    path = "memory/builds/%s/reviews/2026-01-01-review-TOOL-%s-1-elsewhere.md" % (di.FX_BUILD, di.FX_BUILD)
    said_of, ref, there = "dispose — %s · " % sha[:8], "%s/%s" % (di.LANDING_NS, sha), w.b.as_posix()
    returned = render_clean_return((base, head), report="%s/%s" % (there, path), root=there, confirmed=2)
    write_core_plant(w, sha, "GREEN")
    write_landing_plant(w, sha, core="green", review="pending")
    found = render_review_report(base, head, "CLEAN WITH FIXES", [(1, "confirmed"), (2, "confirmed")])
    other = path.replace("/%s/" % di.FX_BUILD, "/%s/" % di.FX_TWO)
    nested = ".claude/worktrees/w/" + path
    write_fixture_files(w.b, {path: found, other: found, nested: found})
    write_fixture_files(pathlib.Path(there + "2"), {path: found})

    def read_state():
        """What a refusal has to leave as it was: the clone, the landing record's ref and the requests filed."""
        return read_session_tree(w), w.read_ref(ref), {p.name: p.read_bytes() for p in (w.a / ".git/requests").glob("*")}
    stood = read_state()
    outside = (w.top / "gone" / path).as_posix()
    foreign = "report outside reviews · %%s: name a .md file directly under memory/builds/%s/reviews/ by its path from the root" % di.FX_BUILD
    for what, root, report, line in (
            ("outside the tree it is said to be from", there, outside, "report outside %s · %s" % (there, outside)),
            ("of another tree, with no root named,", None, returned["report"], "report outside %s · %s" % (top, returned["report"])),
            ("that climbs out of that tree", there, "%s/../gone/%s" % (there, path), "report outside %s · %s/../gone/%s" % (there, there, path)),
            ("in a folder that only starts as that tree does", there, "%s2/%s" % (there, path), "report outside %s · %s2/%s" % (there, there, path)),
            ("of a worktree nested in that tree", there, "%s/%s" % (there, nested), foreign % nested),
            ("of another build", there, "%s/%s" % (there, other), foreign % other),
            ("that stands in neither tree", there, path.replace("elsewhere", "nowhere"), "report not in this tree · " + path.replace("elsewhere", "nowhere")),
            ("that stands in no tree, by its path from the root,", None, path, "report not in this tree · " + path)):
        with mock.patch.object(di, "read_report_facts", side_effect=AssertionError("read")):
            got = w.run_verb(w.a, "dispose-landing", sha, report, *(["--root", root] if root else []))
        w.check("DEPL-dShippedRelease-133 AC2 and DEPL-dShippedRelease-144 AC20: a report %s is refused by its own line, and is neither read, filed "
                "nor copied" % what, got == (2, said_of + line + "\n") and read_state() == stood and not (w.a / path).exists(), got)
    for planted in (other, nested):
        (w.b / planted).unlink()
    with mock.patch.object(di, "write_patch_filing", side_effect=ValueError("planted: no filing")):
        got = w.run_verb(w.a, "dispose-landing", sha, returned["report"], "--root", there)
    w.check("DEPL-dShippedRelease-144 S14: a filing that raises takes the copy away again", got[0] == 2 and "planted: no filing" in got[1] and
            read_state() == stood and not (w.a / path).exists(), got)
    rc, said = w.run_verb(w.a, "dispose-landing", sha, returned["report"], "--root", there)
    printed, field = read_record(w, w.b, sha)[1], "disposed · 2 finding(s) · " + path
    w.check("DEPL-dShippedRelease-133 AC1 and DEPL-dShippedRelease-144 AC8: the absolute report of a review run in another tree is copied here, and "
            "the field holds its path from the root", rc == 0 and said.startswith(said_of + "copied from the tree the review ran in · " + path) and
            said.endswith(said_of + field + "\n") and "review\t" + field in printed.splitlines() and
            (w.a / path).read_bytes() == (w.b / path).read_bytes(), (rc, said, printed))
    (w.b / path).unlink()
    write_main_commit(w, {path: found}, "a report")
    rc, said = run_reviewed_close(w, sha)
    w.check("DEPL-dShippedRelease-133 AC1: and the close finds that report on the default branch, its term path and each other passed", rc in
            (0, di.NOTHING_OWED) and "held" not in said and "forged" not in said, (rc, said))
    write_landing_plant(w, sha, core="green", review="pending")
    held = (w.a / path).read_bytes()
    write_fixture_files(w.b, {path: render_review_report(base, head, "CLEAN WITH FIXES", [(1, "confirmed")])})
    stood = read_state()
    got = w.run_verb(w.a, "dispose-landing", sha, returned["report"], "--root", there)
    w.check("DEPL-dShippedRelease-144 AC8: where the two trees hold two reports at that path none is taken for the other", got == (
        2, said_of + "report differs in this tree · %s\n" % path) and read_state() == stood and (w.a / path).read_bytes() == held, got)
    (w.b / path).unlink()
    for what, report, root in (("by a path that starts on `./`", "./" + path, None), ("of a root that ends on a slash", returned["report"], there + "/"),
                               ("by its absolute path in the tree the verb is called in, with no root named,", "%s/%s" % (top, path), None)):
        write_landing_plant(w, sha, core="green", review="pending")
        rc, said = w.run_verb(w.a, "dispose-landing", sha, report, *(["--root", root] if root else []))
        w.check("DEPL-dShippedRelease-133 S2 and DEPL-dShippedRelease-144 AC20: a report %s writes that same field" % what, rc == 0 and "copied" not in
                said and dict(read_record(w, w.a, sha)[2])["review"] == field, (rc, said))
    (w.a / path).unlink()


def check_review_pin(w, sha, bare):
    """DEPL-dShippedRelease-14 AC4 over the landing of `sha` in the clone `a`: the pin of a tree whose catalogue holds no Deploy
    lens, of one whose catalogue does, and of `bare`, a commit that wrote no run record, and of no commit. Then the landings
    DEPL-dShippedRelease-51 pins nothing for: one whose record names no tip or a commit this clone lacks, and one read where
    no loop kit resolves. And with no record here the one the graph answers nothing for, a history the lander prepared no
    merge in (DEPL-dShippedRelease-52 AC3), and a commit the default branch lacks."""
    shipped = di.resolve_kit_dir("workflows", "review_pin.py", KIT)
    armed, alone = w.top / "armed/workflows", w.top / "alone"
    files = {name: (shipped / name).read_text(encoding="utf-8") for name in ("review_pin.py", "replay_scorer.py")}
    files["lenses.toml"] = '[[lens]]\nkey = "deploy"\npresets = ["landing"]\n'
    program = pathlib.Path(di.__file__).name
    for home in (armed, alone):
        write_fixture_files(home, files)
    write_fixture_files(armed.parent, {"loop/" + program: next(
        text for path, text in w.render_launchers().items() if path.endswith("/" + program))})
    record = di.resolve_outcome_path(sha, w.a)
    kept = record.read_text(encoding="utf-8")
    prior = di.read_landing_outcome(sha, w.a)["landing_prior_tip"]
    for home, lenses in ((shipped, "diff defaults · no Deploy lens"), (armed, "Deploy")):
        p = run_landing_pin(w, sha, home)
        got = json.loads(p.stdout) if p.returncode == 0 else p.stderr
        w.check("DEPL-dShippedRelease-14 AC4: the landing pins as a diff review by %s, no preset" % lenses, got == {
            "kind": "diff-review", "base": prior, "base-source": "recorded", "head": sha,
            "reviewDir": "memory/builds/%s/reviews" % di.FX_BUILD, "lenses": lenses}, got)

    def check_unpinned(label, home, named, why):
        p = run_landing_pin(w, named, home)
        w.check("%s pins nothing" % label, p.returncode == 2 and not p.stdout and "REFUSED, --landing: " in p.stderr and
                why in p.stderr, p.stderr)
    check_unpinned("DEPL-dShippedRelease-14 S3: a sha that names no commit", shipped, "nosuch", "git rev-parse")
    check_unpinned("DEPL-dShippedRelease-14 S3: a commit that wrote no run record", shipped, bare, "on a run record writes 0 of them")
    for what, text, why in (("a record that names no tip", kept.replace(prior, "-"), "names the tip before it as -, which is no commit here"),
                            ("a record whose tip this clone lacks", kept.replace(prior, "4" * 40), "as %s, which is no commit here" % ("4" * 40)),
                            ("a record whose tip is that commit itself", kept.replace(prior, sha), "itself as the tip before it, so there is no range to review"),
                            ("a record with no such key", "class: landed-gated\n", "outcome exited 2: ")):
        record.write_text(text, encoding="utf-8", newline="\n")
        check_unpinned("DEPL-dShippedRelease-51: %s" % what, shipped, sha, why)
    record.unlink()
    none = "holds no outcome record of %s, and the tip before it is not derived: %s"
    check_unpinned("DEPL-dShippedRelease-52 AC3: a landing with no record here and no prepared merge under it", shipped, sha, none % (
        sha[:8], "prior-underived · no merge the lander prepared is on the first-parent line of " + sha))
    loose = run_fixture_git(w.a, "commit-tree", sha + "^{tree}", "-p", sha, "-m", "never pushed")
    check_unpinned("DEPL-dShippedRelease-52: a commit the default branch lacks", shipped, loose, none % (loose[:8], "it is unlanded"))
    check_derived_tips(w)
    record.write_text(kept, encoding="utf-8", newline="\n")
    check_unpinned("DEPL-dShippedRelease-51: a tree with no loop kit", alone, sha, "no loop kit holding %s in this install" % program)


def check_lease_draw(w):
    """DEPL-dShippedRelease-69 AC6 and AC7: a draw's hold minted on a closed build with no lease, and on no other, taken over
    a planted tombstone and over one only this node's feed holds, and the draw that writes its row and releases that hold in
    one commit, refused to every other session, for any other row, on any other lease, and lost where the ref moved."""
    row, one, two = "draw · patch:tPatch · item.entry.claim · 1/4", di.FX_BUILD, di.FX_TWO
    for sid in (di.FX_SID, FX_SID_NEXT):
        di.run_runtime_verb(w.a, "session_binding.py", "set", sid, "node", "a")
    for slug in (one, two):
        w.write_landed(slug)
    run_fixture_git(w.a, "fetch", "-q", FIXTURE_REMOTE)
    legacy = w.write_hub_commit("refs/gov/runs/%s" % two, "gov-claim %s\n\nslug: %s\nnode: z\nhost: h\nsession: s\nkeepalive: k\n"
                                "status: landed\nlease-utc: 2026-01-01T00:00:00Z\nbeat-utc: 2026-01-01T00:00:00Z\n" % (two, two))
    tomb, live = (w.write_hub_commit("refs/fx/" + word, di.FX_LEASE % (slug, slug, word)) for slug, word in (
        (one, "landed"), (two, "live")))
    rc, said = di.run_queue_driver(w.a, FX_LEASE_ACTS, w.hub.as_posix(), one, two, di.FX_PARENT, FX_SID_NEXT, row, tomb, live)
    acts = {}
    for block in "\n".join(said).split("== ")[1:]:
        lines = [ln for ln in block.splitlines() if not ln.startswith("unattended: ")]
        end = next(n for n, ln in enumerate(lines) if ln.startswith("exit "))
        acts[lines[0]] = (int(lines[end].split()[1]), "\n".join(lines[1:end]), lines[end].split()[2])

    def read_record(act):
        """`(parent, status, epoch, draw key, minted by a draw)` of the lease record the act `act` left on the hub."""
        parent, _nul, body = read_git(w.hub, "log", "-1", "--format=%P%x00%B", acts[act][2], "--")[1].partition("\0")
        keys = dict(ln.split(": ", 1) for ln in body.splitlines() if ": " in ln)
        return parent, keys.get("status"), keys.get("epoch"), keys.get("draw"), keys.get("hold") == "draw"

    def check_act(label, act, code, text, record=None, tip=None):
        """One check of the act `act`: its exit, a text it printed, and the record or the commit its lease then names."""
        got = acts.get(act)
        held = got is not None and got[0] == code and text in got[1] and (record is None or read_record(act) == record) and (
            tip is None or got[2] == tip)
        w.check(label, held, (got, read_record(act) if got and got[2] != "-" else None))
    w.check("every act ran", rc == 0 and list(acts) == re.findall(r"run_act (\S+) (?:acquire|draw|status) ", FX_LEASE_ACTS), (rc, list(acts)))
    check_act("AC7: on a build whose README reads live no hold is minted, its status named", "live", 1, "lease refused — live-root · "
              "%s/build · its README on main at %s reads OPEN, " % (di.FX_PARENT, w.read_ref(di.FX_MAIN)[:8]), tip="-")
    check_act("AC7: nor for a slug with no README", "no-root", 2, "lease not written — no-root · tNone/build · ", tip="-")
    check_act("AC7: on a closed one with no lease the hold is minted, held at epoch 1, parentless", "minted", 0, "epoch 1",
              ("", "held", "1", None, True))
    check_act("AC7: and --lease status reads it so", "minted-status", 0, "\theld\theld\t1")
    check_act("every other session reads it as the tombstone it stands for", "minted-other", 1, "lease refused — tombstone · ",
              tip=acts["minted"][2])
    check_act("a draw on it leaves the tombstone that build never had", "minted-draw", 0, "· drawn · epoch 1", (
        acts["minted"][2], "landed", "1", row, False))
    check_act("a closed build holding only an older driver's claim is drawn on too", "legacy", 0, "epoch 1", (
        legacy, "held", "1", None, True))
    check_act("AC6: over a planted tombstone the hold is parented on it, one epoch on", "hold", 0, "epoch 2", (
        tomb, "held", "2", None, False))
    hold = acts["hold"][2]
    check_act("AC6: another session's draw is refused, the tip unmoved", "other", 1, "lease refused — tombstone · ", tip=hold)
    for act in ("short-row", "two-lines"):
        check_act("AC6: so is a malformed row, %s" % act, act, 2, "takes --row 'draw · <cause> · <item> · <spent>/<total>', not ", tip=hold)
    check_act("AC6: its holder's draw is the release: landed at the hold's epoch, one commit on it, the row its draw key", "drawn", 0,
              "lease — %s/build · drawn · epoch 2" % one, (hold, "landed", "2", row, False))
    check_act("AC6: and --lease status reads it so", "drawn-status", 0, "\tlanded\tterminal\t2")
    lost = "lease refused — epoch-fence · %s/build · lost the race" % one
    check_act("S8: a hold whose ref another writer made meanwhile is lost, and that writer's stands", "lost-hold", 1, lost, tip=tomb)
    check_act("S8: a tombstone only this node's feed holds is taken as a present one is", "feed", 0, "epoch 3", (
        acts["drawn"][2], "held", "3", None, True))
    check_act("S7: a draw whose hold moved before its push is lost, and nothing of it is there", "lost-draw", 1, lost, tip=tomb)
    check_act("S7: a lease this session holds, and not for a draw, is no hold", "no-hold", 1, "lease refused — no-hold · ", tip=live)


def write_shared_roots(w, roots, closed=True):
    """The builds of `roots`, `{slug: total}`, on main: each README closed, unless `closed` is false, beside a run record whose
    budget is frozen at that total, as a build that was over before anything patched it. Both clones have it checked out."""
    files = {}
    for slug, total in roots.items():
        files["memory/builds/%s/README.md" % slug] = di.render_fixture_readme(slug, "", "CLOSED" if closed else "OPEN")
        files["memory/builds/%s/RUN.md" % slug] = di.render_fixture_run(slug, "LANDED") + (
            "2026-01-01T00:00:00Z budget · frozen · 1 unit(s) · %d\n" % total)
        files.update(di.render_fixture_specs(slug, ["CLOSED" if closed else "OPEN"]))
    write_main_commit(w, files, "builds that are over")
    run_fixture_git(w.a, "checkout", "-q", "-f", "-B", "main", FIXTURE_REMOTE + "/main")


def write_patch_claims(w, **origins):
    """The claim of each patch build of `origins` on the hub, its `origin-slug` the build it patches, and in both clones."""
    for slug, origin in origins.items():
        w.write_hub_commit("refs/gov/claims/%s" % slug, "gov-claim claims/%s\n\nclaimant-key: a:fx\nsession: fx\ndisposition: patch\n"
                           "origin-slug: %s\n" % (slug, origin))
    for clone in (w.a, w.b):
        run_fixture_git(clone, "fetch", "-q", FIXTURE_REMOTE, "+refs/gov/claims/*:refs/gov/remote/claims/*")


def write_lease_chain(w, slug, *records):
    """The build lease of `slug` on the hub as a chain, oldest first, of `records`: each a status, an epoch and a last line, ''
    for none -> its tip."""
    ref, tip, tree = "refs/gov/leases/%s/build" % slug, "", w.run_hub_input("", "mktree")
    for status, epoch, line in records:
        text = (di.FX_LEASE % (slug, slug, status)).replace("epoch: 1\n", "epoch: %d\n" % epoch) + (line and line + "\n")
        tip = w.run_hub_input(text, "-c", "user.name=fx", "-c", "user.email=fx@invalid", "commit-tree", tree, *(["-p", tip] if tip else []))
    run_fixture_git(w.hub, "update-ref", ref, tip)
    return tip


def read_lease_chain(w, slug):
    """`[(commit, its parent, its keys)]` of the build lease of `slug` on the hub, newest first, [] where it holds none."""
    if not w.read_ref("refs/gov/leases/%s/build" % slug):
        return []
    rows = run_fixture_git(w.hub, "log", "--first-parent", "--format=%H%x00%P%x00%B%x1e", "refs/gov/leases/%s/build" % slug)
    return [(at, parent, dict(ln.split(": ", 1) for ln in body.splitlines() if ": " in ln)) for at, parent, body in (
        row.strip().split("\0") for row in rows.split("\x1e") if row.strip())]


def read_draw_state(w, slug):
    """`(status, epoch, its draw rows oldest first)` of the build lease of `slug` on the hub."""
    chain = read_lease_chain(w, slug)
    return (chain[0][2]["status"], chain[0][2]["epoch"], [keys["draw"] for _at, _parent, keys in reversed(chain) if "draw" in keys]) if chain else None


def run_budget(clone, *argv, **put):
    """`run_loop_kit` of `budget.py`."""
    return run_loop_kit(clone, "budget.py", *argv, **put)


def run_draw(clone, build, *more, **put):
    """`run_budget` of one draw of the patch `build`."""
    return run_budget(clone, "draw", "--build", build, "--cause", "fix-pass", "--item", "item.deploy.close", *more, **put)


class WatchedDraw:
    """One draw of the patch `build` in `clone`, started now and in a process of its own, `FX_WATCHED_DRAW`: `held`, it stops
    between taking the root's lease and drawing on it until `let_go`."""

    def __init__(self, w, clone, build, held=False, **put):
        self.name = "draw-%d" % len(list(w.top.glob("draw-*.log")))
        self.log, self.go = w.top / (self.name + ".log"), w.top / (self.name + ".go")
        self.log.touch()
        program = w.top / "watched.py"
        program.write_text(FX_WATCHED_DRAW % str(KIT), encoding="utf-8", newline="\n")
        self.process = subprocess.Popen(
            [sys.executable, str(program), str(self.log), str(self.go) if held else "-", "draw", "--build", build, "--cause", "fix-pass",
             "--item", "item.deploy.close"], cwd=str(clone), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            encoding="utf-8", errors="replace", env=read_clean_env(**put))

    def measure_acts(self, start):
        """How many lease acts it noted that start with `start`, an act and its exit."""
        return sum(ln.startswith(start + " ") for ln in self.log.read_text(encoding="utf-8").splitlines())

    def set_free(self):
        self.go.touch()

    def read_end(self):
        """`(exit, its first line)` once it ended, everything it said and noted printed."""
        said = self.process.communicate(timeout=300)[0].replace("\r", "")
        print(self.log.read_text(encoding="utf-8") + said, end="", flush=True)
        return self.process.returncode, said.partition("\n")[0]


def write_draw_sessions(w):
    """The two sessions of a race, each bound in the clone it draws from, the first the world's own -> the environment that names
    the second."""
    for clone, sid in ((w.a, di.FX_SID), (w.a, FX_SID_NEXT), (w.b, FX_SID_NEXT)):
        di.run_runtime_verb(clone, "session_binding.py", "set", sid, "node", "a")
    return {"CLAUDE_CODE_SESSION_ID": FX_SID_NEXT}


def check_draw_race(w):
    """DEPL-dShippedRelease-30 AC2 and AC3: patches of one root drawing at once from two clones, each a process of its own. The one
    that takes the root's lease second loses it twice, then counts what the first one drew, in both orders of arrival; a third
    race is left to run as it falls. Then a drawer killed while it held the lease, whose hold the next draw ends."""
    one, two, other = di.FX_BUILD, di.FX_TWO, write_draw_sessions(w)
    write_shared_roots(w, {one: 1, two: 6})
    write_main_commit(w, {".governance/policy.toml": "[leases]\nqueued-claim-days = 0\n"})
    write_patch_claims(w, tPatchOne=one, tPatchTwo=one, tPatchThree=two, tPatchFour=two)
    drawn = "loop: budget · drawn · draw · patch:%s · item.deploy.close · %s"

    def run_race(root, first, second):
        """The exits and first lines of `first`, which holds the lease until `second` lost it twice, and of `second`."""
        w.write_lease(root, "landed")
        holder = WatchedDraw(w, first[0], first[1], held=True, **first[2])
        took = check_waited(lambda: holder.measure_acts("acquire 0") == 1)
        loser = WatchedDraw(w, second[0], second[1], **second[2])
        lost = check_waited(lambda: loser.measure_acts("acquire 1") >= 2)
        holder.set_free()
        return took and lost, holder.read_end(), loser.read_end()
    got = run_race(one, (w.a, "tPatchOne", {}), (w.b, "tPatchTwo", other))
    state = read_draw_state(w, one)
    w.check("AC2: with room for one draw, the first draws, and the second, which lost the lease twice, reads that and is refused", got == (
        True, (0, drawn % ("tPatchOne", "1/1")), (3, "loop: budget · exhausted · %s · 1/1 · flow.on-exhausted" % one)), got)
    w.check("AC2: the root's lease holds one draw and is a tombstone again", state == (
        "landed", "3", ["draw · patch:tPatchOne · item.deploy.close · 1/1"]), state)
    got = run_race(two, (w.b, "tPatchThree", other), (w.a, "tPatchFour", {}))
    w.check("AC3: with room for both, on a root closed longer ago than leases.queued-claim-days, both draw, the other clone first", got == (
        True, (0, drawn % ("tPatchThree", "1/6")), (0, drawn % ("tPatchFour", "2/6"))), got)
    both = [WatchedDraw(w, w.a, "tPatchThree"), WatchedDraw(w, w.b, "tPatchFour", **other)]
    got = sorted(d.read_end() for d in both)
    counts = [row.rpartition(" · ")[2] for row in read_draw_state(w, two)[2]]
    w.check("AC3: and both draw where they start together, each counted once", [rc for rc, _said in got] == [0, 0] and counts == [
        "1/6", "2/6", "3/6", "4/6"] and read_draw_state(w, two)[0] == "landed", (got, counts))
    tip = w.read_ref("refs/gov/leases/%s/build" % two)
    rc, said = w.run_script(w.a, DRIVER, "--lease", "prune", "build", two)
    swept = w.run_script(w.a, DRIVER, "--lease", "prune")
    w.check("AC3: and the aged tombstone is never pruned, named or swept", rc == 1 and "prune refused — tombstone · %s/build" % two in said
            and swept[0] == 0 and w.read_ref("refs/gov/leases/%s/build" % two) == tip, (rc, said, swept))

    killed = WatchedDraw(w, w.a, "tPatchThree", held=True)
    check_waited(lambda: killed.measure_acts("acquire 0") == 1)
    killed.process.kill()
    killed.process.communicate(timeout=60)
    held = w.read_ref("refs/gov/leases/%s/build" % two)
    rc, said = run_draw(w.b, "tPatchFour", **other)
    w.check("a drawer killed with the lease leaves a hold that keeps every other session's draw out, and nothing is written over it",
            rc == 4 and said.startswith("loop: budget · contention · %s · lease refused — live-holder · " % two) and w.read_ref(
                "refs/gov/leases/%s/build" % two) == held and read_draw_state(w, two)[0] == "held", (rc, said))
    set_lease_aged(w.b, two)
    ends = run_draw(w.b, "tPatchFour", **other)
    state = read_draw_state(w, two)
    w.check("until it reads stale: then the next draw takes it, writes its own row once and ends it", (ends[0], state[0], state[1], len(
        state[2]), state[2][-1]) == (0, "landed", "7", 5, "draw · patch:tPatchFour · item.deploy.close · 5/6"), (ends, state))
    killed = WatchedDraw(w, w.a, "tPatchThree", held=True)
    check_waited(lambda: killed.measure_acts("acquire 0") == 1)
    killed.process.kill()
    killed.process.communicate(timeout=60)
    ends = run_draw(w.a, "tPatchThree")
    state = read_draw_state(w, two)
    w.check("and the killed drawer's own session needs no wait: its next draw goes on under that hold and is counted once", (
        ends[0], state[0], state[1], len(state[2])) == (0, "landed", "8", 6), (ends, state))


def check_patch_chain(w):
    """DEPL-dShippedRelease-30 AC1, AC6, AC7 and AC9: a patch and a patch of that patch on the lease of the build both came from,
    one draw by the module and one through the driver, over a root that a landing had handed over once; a root whose lease is live,
    held by another session, by the drawer's own and by nobody between two runs, each refused as contention with nothing written,
    then ended and drawn on; and a root that never had a lease, one still open, and one nobody ever opened."""
    import budget
    one, two, other = di.FX_BUILD, di.FX_TWO, write_draw_sessions(w)
    write_shared_roots(w, {one: 7, two: 5, "tOldRoot": 3})
    write_shared_roots(w, {"tOpenRoot": 3}, closed=False)
    write_patch_claims(w, tMid=one, tLast="tMid", tOther=two, tLate="tOldRoot", tEarly="tOpenRoot")
    landed = w.read_ref(di.FX_MAIN)
    tomb = write_lease_chain(w, one, (di.LEASE_HANDED, 1, di.HANDOVER_LINE % landed), ("live", 2, ""), ("landed", 2, ""))
    roots = [budget.resolve_budget_root(slug, w.a) for slug in (one, "tMid", "tLast")]
    w.check("AC1: a root, its patch and the patch of that patch all draw on the root", roots == [one] * 3, roots)
    rc, said = run_draw(w.a, "tMid")
    chain = read_lease_chain(w, one)
    w.check("AC9: a draw by the module raises the epoch by one, and the record that holds its row is the one that ends the hold", rc == 0
            and (chain[0][2]["draw"], chain[0][2]["status"], chain[0][2]["epoch"], chain[1][2]["status"], chain[1][2]["epoch"], chain[1][1]) == (
                "draw · patch:tMid · item.deploy.close · 1/7", "landed", "3", "held", "3", tomb) and chain[0][1] == chain[1][0], (rc, said, chain[:2]))
    tip = chain[0][0]
    ends = di.run_queue_driver(w.a, FX_DRIVER_DRAW, "tLast", "re-dispatch", "TOOL-tLast-1")
    chain = read_lease_chain(w, one)
    w.check("AC9: so does one through the driver, which takes no hold of its own around it", ends[1][-1] ==
            "exit 0 · loop: budget · drawn · draw · patch:tLast · TOOL-tLast-1 · 2/7" and (chain[0][2]["status"], chain[0][2]["epoch"], len(chain),
            chain[1][1]) == ("landed", "4", 7, tip) and chain[0][2]["draw"].startswith("draw · patch:tLast · "), (ends, chain[:2]))
    states = [run_budget(w.a, "state", "--build", slug)[1] for slug in (one, "tMid")]
    w.check("AC1: both are counted on the root and none on the patch between", states == ["open 2/7\n", "unfrozen 0/4\n"], states)
    epoch, handed = di.read_lease_epoch(one, w.b), di.read_handovers(one, w.b)
    w.check("a root that was handed over once still reads so, and at the epoch the draws left", (epoch, handed) == (4, [(landed, 1)]) and
            di.read_handover_epoch(one, landed, w.b) == 1, (epoch, handed))

    lease = "refs/gov/leases/%s/build" % two
    for word, clone, who, label in (("live", w.b, other, "held by another session"), ("live", w.a, {}, "held by the drawing session itself"),
                                    ("held", w.a, {}, "paused by the drawing session"), (di.LEASE_HANDED, w.b, other, "free between two runs")):
        w.write_lease(two, word)
        tip = w.read_ref(lease)
        rc, said = run_draw(clone, "tOther", **who)
        w.check("AC6: a root whose lease is %s is contention, and nothing is written" % label, rc == 4 and said.startswith(
            "loop: budget · contention · %s · lease refused — live-holder · " % two) and w.read_ref(lease) == tip, (rc, said))
    w.write_lease(two, "live")
    write_fixture_files(w.top, {"lander": FX_LANDER, "lander.rc": "0\n", "lander.log": ""})
    run_fixture_git(w.a, "checkout", "-q", "-B", "branch/%s-run" % two)
    ends = di.run_queue_driver(w.a, FX_UNLEASE, (w.top / "lander").as_posix(), two, landed)
    rc, said = run_draw(w.b, "tOther", **other)
    w.check("AC6: once its holder's --deploy unlease ended it, the same draw is made", ends[0] == 0 and (rc, read_draw_state(w, two)) == (
        0, ("landed", "2", ["draw · patch:tOther · item.deploy.close · 1/5"])), (ends, rc, said))

    run_fixture_git(w.a, "checkout", "-q", "-f", "-B", "main", FIXTURE_REMOTE + "/main")
    di.write_fixture_commit(w.a, {"later.txt": "a commit the other clone has not fetched\n"}, "later")
    run_fixture_git(w.a, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    rc, said = run_draw(w.b, "tLate", **other)
    w.check("AC7: a closed root that never had a lease is drawn on, from a clone behind main too, and has its tombstone then", (
        rc, read_draw_state(w, "tOldRoot")) == (0, ("landed", "1", ["draw · patch:tLate · item.deploy.close · 1/3"])), (rc, said))
    rc, said = run_draw(w.b, "tEarly", **other)
    w.check("AC7: one that is still open is contention, and no lease is made for it", rc == 4 and "contention · tOpenRoot · lease refused — live-root · "
            in said and read_lease_chain(w, "tOpenRoot") == [], (rc, said))
    rc, said = run_budget(w.b, "draw", "--build", "tNone", "--cause", budget.RELEASE_RETRY, "--item", "item.release.promote", **other)
    w.check("AC7: and a slug nobody opened is refused by name", rc == 2 and "budget · refused · " in said and "no-root · tNone/build" in said
            and read_lease_chain(w, "tNone") == [], (rc, said))


def check_release_retry(w):
    """DEPL-dShippedRelease-30 AC8: a promotion of a landed commit that always fails, under a root whose budget has one draw left.
    While that root's lease is live its retry waits and is not made; then it draws once and is made; and each time the owner
    orders another, the spent budget lets none be made and asks again."""
    sys.path.insert(0, str(di.resolve_kit_dir("integrations", di.RELEASE_SCRIPT, KIT)))
    import release
    one, calls, said = di.FX_BUILD, [], io.StringIO()
    write_shared_roots(w, {one: 1})
    write_item_holder(w)
    sha = w.read_ref(di.FX_MAIN)
    release.write_pass("staging", {}, w.a, sha=sha, id="none", epoch="1", build=one, approval="auto")

    def run_dead_engine(_row, verb, _args, _root):
        """An engine that never runs the commit and never answers a promotion, each call noted."""
        calls.append(verb)
        return (release.REFUSED if verb == "read-back" else release.UNREACHABLE), None

    def run_promote():
        """`(what the item answered, how many promotions it asked the engine for in all, the draws on the root, the owner items)`."""
        with contextlib.redirect_stdout(said):
            word = release.run_release_promote("staging", w.a)
        return word, calls.count("promote"), len(read_draw_state(w, one)[2]), [option for _id, option in di.read_build_items(
            release.RETRY_ITEM, one, w.a)]

    def write_answer(option):
        for item, answer in di.read_build_items(release.RETRY_ITEM, one, w.a):
            if answer is None:
                write_owner_answer(w, item, option)
    with mock.patch.multiple(release, resolve_engine=lambda *_args: {"name": "planted"}, run_engine_verb=run_dead_engine):
        got = [run_promote(), run_promote()]
        w.check("S6: a retry that cannot be drawn, the root's own run still holding its lease, waits undone, tick after tick", got == [
            (None, 1, 0, [])] * 2, got)
        w.write_lease(one, "landed")
        got = run_promote()
        w.check("AC8: once it can, it draws one release-retry and is made, and its failure asks the owner", got == (None, 2, 1, [None]) and
                read_draw_state(w, one)[2] == ["draw · release-retry · item.release.promote · 1/1"], (got, read_draw_state(w, one)))
        for n in (1, 2):
            write_answer("retry")
            got = run_promote()
            w.check("AC8: the owner's order %d to try again reads exhausted, tries nothing and asks once more" % n, got == (
                None, 2, 1, ["retry"] * n + [None]), got)
        write_answer(release.UNVERIFY)
        got = run_promote()
        w.check("and the owner's other answer ends the pass unverified", got[:3] == ("unverified", 2, 1) and release.read_pass(
            "staging", w.a)["outcome"] == "unverified", got)
    print(said.getvalue(), end="", flush=True)
    rc, refused = run_budget(w.a, "draw", "--build", one, "--cause", "no-such", "--item", "item.release.promote")
    w.check("AC8: a cause outside the closed set is refused as before", rc == 2 and "the cause no-such is outside the closed set" in refused
            and "release-retry" in refused, (rc, refused))


def run_loop_kit(clone, script, *argv, **put):
    """`(exit, output)` of the loop kit's `script` run as a process in `clone`, `put` set in its environment."""
    rc, said, _err = run_bounded([sys.executable, str(KIT / script), *argv], str(clone), 300, env=read_clean_env(**put), merge=True)
    print(said, end="", flush=True)
    return rc, said


def write_red_placement(clone, key, build, check="pending"):
    """The placement block of the request `key` as a `patch` of `build`, as a filer places one, its `check:` the word given."""
    from placement import write_placement_blocks
    write_placement_blocks(clone / ".git/requests" / (key + ".placement"), [{
        "placed-utc": "2026-01-01T00:00:00Z", "disposition": "patch", "build": build, "playbook": "none", "reason": "its bar is red",
        "evidence": "none", "observations": "0", "placer": "declared", "scenarios": "scenario.patch", "facts": "entry=patch", "check": check}])


def check_double_filing(w):
    """DEPL-dShippedRelease-30 AC5: one red filed by the landing's own node, by a second session there, by a second clone, and by a
    cadence in a third, each with a placement of its own. One claim is made, under the slug the key and the origin give, and each
    later filer is told so at the check of its placement or at its lost claim, draws nothing on its request and owes no fresh slug."""
    from claim import check_claim_slug
    one, other = di.FX_BUILD, write_draw_sessions(w)
    write_shared_roots(w, {one: 4})
    write_main_commit(w, {"memory/project/readme-contract.txt": ""}, "the registry an entry writes its row in")
    run_fixture_git(w.a, "checkout", "-q", "-f", "-B", "main", FIXTURE_REMOTE + "/main")
    sha, text = w.read_ref(di.FX_MAIN), di.RED_TEXT % w.read_ref(di.FX_MAIN)
    write_landing_plant(w, sha, core="red")
    w.write_lease(one, "landed")
    key = di.derive_red_key(sha)
    slug = di.derive_patch_slug(key, one)
    third = w.top / "c"
    run_fixture_git(w.top, "clone", "-q", "--template=", "-o", FIXTURE_REMOTE, "hub.git", "c")
    di.run_runtime_verb(third, "session_binding.py", "set", FX_SID_NEXT, "node", "a")
    for clone in (w.a, w.b):
        w.check("the landing's filing keys as the red does", di.write_patch_filing(one, sha, text, clone) == key, key)
    di.run_runtime_verb(third, "intake.py", "file", "--origin", "cadence", "--filer", "item.maintain.sweep", text=text)
    for clone in (w.a, w.b, third):
        write_red_placement(clone, key, one)
    ends = [run_loop_kit(clone, "placement.py", "check", "--request", key, **who) for clone, who in ((w.a, {}), (w.b, other), (third, other))]
    w.check("before anything is claimed a landing's filing passes and a cadence's is refused, as ever", [rc for rc, _said in ends] == [0, 0, 1] and
            "intake cadence does not ratify" in ends[2][1], ends)
    write_red_placement(third, key, one, "pass")   # as one that was let by, so that it reaches the claim too
    rc, said = run_loop_kit(w.a, "placement.py", "record", "--request", key)
    check_claim_slug(slug)
    w.check("S7: a passed one prints the one slug its build may have, a legal one", rc == 0 and said.splitlines()[-1] == "slug: %s" % slug and
            re.fullmatch(r"fPatch[a-p]{12}", slug), said)
    rc, said = w.run_script(w.a, DRIVER, "--entry-claim", "fPatchElse", "--request", key)
    w.check("S7: and no other is claimed for it", rc == 2 and "the patch of this red has one slug, %s" % slug in said and not run_fixture_git(
        w.hub, "for-each-ref", "refs/gov/claims/"), (rc, said))
    first = w.run_script(w.a, DRIVER, "--entry-claim", slug, "--request", key)
    w.check("the first filer claims it", first[0] == 0 and "entry-claim — %s · claimed · patch" % slug in first[1], first)
    filed, claim = "patch — already filed · %s\n" % slug, w.read_ref("refs/gov/claims/%s" % slug)
    lost = [w.run_script(clone, DRIVER, "--entry-claim", slug, "--request", key, **other) for clone in (w.a, w.b, third)]
    w.check("AC5: a second session, a second clone and a cadence that lose the claim are told it is filed", lost == [(0, filed)] * 3, lost)
    kept = [(clone / ".git/requests" / (key + ".placement")).read_text(encoding="utf-8") for clone in (w.a, third)]
    late = [run_loop_kit(clone, "placement.py", "check", "--request", key, **who) for clone, who in ((w.a, {}), (w.b, other), (third, other))]
    w.check("AC5: so is each at the check of its placement, ahead of the intake that refuses a cadence, and the placement stands", late == [
        (0, filed)] * 3 and kept == [(clone / ".git/requests" / (key + ".placement")).read_text(encoding="utf-8") for clone in (w.a, third)], late)
    refs = run_fixture_git(w.hub, "for-each-ref", "--format=%(refname)", "refs/gov/claims/", "refs/gov/requests/").split()
    w.check("AC5: one claim stands, where it was, and no request drew a route back", refs == ["refs/gov/claims/%s" % slug] and w.read_ref(
        refs[0]) == claim, refs)
    rc, said = run_draw(w.a, slug)
    w.check("AC5: the one build draws once on the root", rc == 0 and read_draw_state(w, one)[2] == [
        "draw · patch:%s · item.deploy.close · 1/4" % slug], (rc, said))
    rc, said = w.run_script(w.a, DRIVER, "--entry-claim", slug, "--request", key)
    w.check("and its own claimant goes on with it as before", rc == 0 and "resumed by this claimant" in said, (rc, said))


def write_distill_landing(w):
    """A landing of the fixture build with its record -> `(its sha, the record's ref)`."""
    sha = write_landed_commit(w)
    return sha, write_landing_plant(w, sha)


def run_changed_distill(w, sha, change):
    """`--deploy distill` in the clone `a` over the loop kit's program with `change` made -> `(the program, its exit, its
    lines)`."""
    program = w.top / "changed.py"
    program.write_text(FX_PROGRAM % (str(KIT), change), encoding="utf-8", newline="\n")
    return (program, *di.run_queue_driver(w.a, FX_DISTILL, program.as_posix(), di.FX_BUILD, sha))


def check_distill_unarmed(w):
    """DEPL-dShippedRelease-2 AC1 and AC4: the item records that it measured nothing, whose turn that is and at which commit,
    and run again from either clone writes no commit. A landing nobody recorded and one of another build are refused, and
    neither is written to."""
    sha = write_landed_commit(w)
    ref = "%s/%s" % (di.LANDING_NS, sha)
    rc, said = run_deploy(w, w.a, "distill", di.FX_BUILD, sha)
    w.check("with no record it exits 1, absent, and writes none", rc == 1 and "· absent" in said and not w.read_ref(ref),
            (rc, said.strip()))
    write_landing_plant(w, sha)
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
    recorded, stood, first = stood, w.read_ref(ref), said
    w.check("the first run adds one commit", read_git(w.hub, "rev-list", "%s..%s" % (recorded, stood))[1].split() == [stood],
            first)
    for name, clone in (("the same clone", w.a), ("the other", w.b)):
        rc, said = run_deploy(w, clone, "distill", di.FX_BUILD, sha)
        w.check("run again in %s the tip is the same commit" % name, rc == 0 and "· distill unchanged" in said and
                w.read_ref(ref) == stood and said.splitlines()[-1] == first.splitlines()[-1], (rc, said.strip()))


def check_distill_empty_join(w):
    """DEPL-dShippedRelease-2 AC2: with no rows and no reader of them, a record that says they were confirmed is refused,
    and so is one the item never reached; the item's own line stands."""
    sha, _ref = write_distill_landing(w)
    for value in ("pending", "confirmed", "confirmed · 2 row(s) · %s" % sha, "unarmed · stand-in %s · %s" % (di.FX_TWO, "0" * 40)):
        write_landing_plant(w, sha, distill=value)
        rc, said = w.run_verb(w.b, "check-distill", sha)
        w.check("the field reading %s is a green with nothing joined" % value.replace(sha, "<sha>"),
                (rc, said.strip()) == (1, "distill — %s · empty join read green" % sha[:8]), (rc, said.strip()))
    _program, rc, said = run_changed_distill(w, sha, FX_CLAIMS_ROWS)
    w.check("an item that writes one is refused by its own read-back", rc == 1 and said[-1].endswith("empty join read green"),
            (rc, said))
    run_deploy(w, w.a, "distill", di.FX_BUILD, sha)
    rc, said = w.run_verb(w.b, "check-distill", sha)
    w.check("the item's own line stands", rc == 0 and said.startswith("distill — %s · unarmed · " % sha[:8]), (rc, said.strip()))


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
    write_landing_plant(w, sha, distill="confirmed")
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
#: The run-gates kit's backend reader as the core item meets it: the line of the file beside it, a refusal's exit 2 with it.
FX_BACKEND = """import pathlib, sys
line = (pathlib.Path(__file__).parent / "plant").read_text(encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")
print(line if ": refused " in line else "verdict: remote-ci · %s" % line)
sys.exit(2 if ": refused " in line else 0 if line.startswith("GREEN ") else 1)
"""


def write_core_landing(w, word="green", slug=di.FX_BUILD, env="", record=True, files=()):
    """A commit of `slug` landed past the lander, its tree's bar answering `word`, its gate-env file holding `env` and the
    `files` in it, and its landing record -> its sha."""
    run_fixture_git(w.a, "fetch", "-q", FIXTURE_REMOTE)
    run_fixture_git(w.a, "checkout", "-q", "-f", "-B", "branch/%s-run" % slug, FIXTURE_REMOTE + "/main")
    prior = w.read_ref(di.FX_MAIN)
    sha = di.write_fixture_commit(w.a, {
        "memory/builds/%s/RUN.md" % slug: di.render_fixture_run(slug, "LANDING") + "units-at-landing: TOOL-%s-1\n" % slug,
        "bar.sh": FX_BAR, "verdict.txt": word + "\n",
        ".githooks/gate-env.sh": (env if "GOV_GATE_CMD" in env else 'GOV_GATE_CMD="bash bar.sh"\n' + env), **dict(files)},
        "TOOL-%s-1: %s" % (slug, word))
    run_fixture_git(w.a, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    run_fixture_git(w.b, "fetch", "-q", FIXTURE_REMOTE)
    home = w.a / ".git" / di.OUTCOME_DIR
    write_fixture_files(home, {sha: "class: landed-gated\nlanding_prior_tip: %s\nallow: %s\nrun: plant\nbar: default\n" % (
        prior, sha)})
    if record:
        write_landing_plant(w, sha, slug, "TOOL-%s-1" % slug)
    return sha


def write_core_plant(w, sha, verdict, published="none", stamped="2026-01-01T00:00:00Z"):
    """A core verdict of `sha` on the hub, as the post-merge script renders one."""
    values = (sha, verdict, published, "planted", "plant-1", "post-merge", "a", stamped)
    w.write_hub_commit("refs/gov/%s/%s" % (di.CORE_NS, sha), "gov-core-verdict %s\n\n%s\n" % (
        sha, "\n".join("%s: %s" % pair for pair in zip(di.CORE_FIELDS, values))))


def write_bar_start(clone, sha, started=None):
    """The start record of a bar on `sha` begun at `started`, now by default, in `clone`, as the lander leaves it: the core
    item reads that bar as running until its ceiling, and none runs."""
    write_fixture_files(clone / ".git", {di.CORE_START: "sha\t%s\nstarted\t%s\n" % (
        sha, started or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))})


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
    stamp = (common / (di.CORE_STAMP % sha[:8])).read_text(encoding="utf-8")
    w.check("a run starts and the start record names the commit", rc == 3 and "core — %s · running" % sha[:8] in said and
            "sha\t%s\n" % sha in start, (rc, said, start))
    w.check("DEPL-dShippedRelease-106 S59: the lander leaves the bar's own stamp beside its log, the time the start record says", stamp.startswith(
        "sha\t%s\nstarted\t" % sha) and stamp.splitlines()[1] in start.splitlines(), (stamp, start))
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
    # Its red writes a run record, so its review pins; the one nobody records leaves that as it was, and so is none's.
    written = {FX_RUN: di.render_fixture_run(di.FX_BUILD, "LANDING") + "units-at-landing: %s\n" % FX_UNITS}
    green, red = write_core_landing(w, files=FX_OWED), write_core_landing(w, "red", files=written)
    write_core_plant(w, green, "GREEN")
    rc, said = run_deploy(w, w.a, "core", di.FX_BUILD, green)
    w.check("AC4: a green sets core green", rc == 0 and read_core_fields(w, green) == ("green", "-"), (rc, said))
    got = w.run_verb(w.b, "core-settled", green)
    w.check("AC8: a green settles", got == (0, "settled · green\n"), got)
    write_core_plant(w, red, "RED", "pushed")
    got = w.run_verb(w.b, "core-settled", red)
    w.check("AC8: a red with no filing is open", got == (1, "open · unfiled\n"), got)
    key = w.run_verb(w.a, "derive-red-key", red)[1].strip()
    runs = [w.run_verb(w.a, "core", di.FX_BUILD, red) for _n in range(2)]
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
    loose = write_core_landing(w, record=False, files=written)
    got = run_file(di.FX_BUILD, red, "open a new build and let it land")
    w.check("H2: words of anybody's own are filed under no landing", got[0] == 2 and "the text a landing files is" in got[1][-1] and filed == sorted(
        path.name for path in (w.a / ".git/requests").glob("*.intake")), got)
    for what, slug, sha, text, why in (
            ("a landing nobody recorded", di.FX_BUILD, loose, di.RED_TEXT % loose, "no landing record names"),
            ("a build that did not land it", di.FX_TWO, red, di.FINDING_TEXT % (red, 9), "is the build %s's" % di.FX_BUILD)):
        got = run_file(slug, sha, text)
        other, script = got[1][-1].split()[2], di.resolve_kit_dir("runtime", "intake.py", KIT) / "intake.py"
        p = subprocess.run([sys.executable, str(script), "ratifies", other], cwd=str(w.a), stdin=subprocess.DEVNULL,
                           capture_output=True, encoding="utf-8", errors="replace", timeout=di.WAIT_BOUND_S)
        w.check("AC11: %s does not ratify, and why" % what, p.returncode == 1 and why in p.stderr and
                p.stdout.strip() == "intake — %s · does not ratify · landing" % other, (p.stdout, p.stderr))
    check_review_pin(w, green, loose)
    disposed = check_review_disposed(w, red, green)
    check_review_trigger(w, red, loose)
    run_fixture_git(w.hub, "update-ref", "-d", "%s/%s" % (di.LANDING_NS, loose))
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    for started, want, items in ((now, 3, 0), ("2026-01-01T00:00:00Z", 4, 1)):
        write_bar_start(w.a, loose, started)
        rc, said = w.run_verb(w.a, "core", di.FX_BUILD, loose)
        w.check("AC4: a run begun %s exits %d with %d owner item(s)" % (started, want, items), rc == want and
                (" · running" in said) == (want == 3) and len(read_open_items(w)) == items, (rc, said))
    write_bar_start(w.a, red)
    log, stamp = (w.a / ".git" / (name % loose[:8]) for name in (di.CORE_LOG, di.CORE_STAMP))
    log.write_text("a bar that still writes\n", encoding="utf-8")
    for started, want, words in ((None, 4, "nothing on this node says when its run began"), (now, 3, " · running"),
                                 ("2026-01-01T00:00:00Z", 4, "its run began over runtime.act-ceiling")):
        if started:
            stamp.write_text("sha\t%s\nstarted\t%s\n" % (loose, started), encoding="utf-8")
        rc, said = w.run_verb(w.a, "core", di.FX_BUILD, loose)
        w.check("DEPL-dShippedRelease-106 AC31: a later landing's start record and a log written on just now end no clock, a stamp of %s "
                "exits %d" % (started, want), rc == want and words in said and len(read_open_items(w)) == 1, (rc, said))
    write_core_plant(w, loose, "GREEN")
    other = w.write_hub_commit("refs/gov/%s/%s" % (di.CORE_NS, loose), read_git(
        w.hub, "log", "-1", "--format=%B", "refs/gov/%s/%s" % (di.CORE_NS, loose))[1].replace(loose, green))
    rc, said = w.run_verb(w.b, "read-core-verdict", loose)
    w.check("S3: a record of another commit is refused", other and rc == 1 and "refused · its sha field names" in said, (rc, said))
    check_review_unfired(w, green)
    check_clean_record(w, green, red)
    check_review_report(w, green, red, *disposed)


def check_core_ci(w):
    """DEPL-dShippedRelease-13 AC5: `GATE_POST_MERGE=ci` over a stub backend, each answer on one landed commit in turn, the
    red last, since it is the answer the record keeps."""
    marker, stub = w.top / "started", w.top / "stub"
    write_bar_launcher(w)
    launcher = next(w.a.rglob(POST_MERGE.name))
    launcher.write_text('#!/usr/bin/env bash\necho "$1" > "%s"\n' % marker.as_posix(), encoding="utf-8", newline="\n")
    write_fixture_files(stub, {"verdict_backends.py": FX_BACKEND})
    absent = di.run_kit_verb(w.a, "run-gates", "verdict_backends.py", "read", "--backend", "no-such", "--sha", "0" * 40)[1][-1]
    no_row = absent.replace("no-such", di.REMOTE_BACKEND, 1)
    w.check("the kit's own refusal of a backend no descriptor declares is the line the core item reads",
            absent.startswith("verdict-backends: refused · " + di.NO_BACKEND % "no-such"), absent)
    sha = write_core_landing(w, "red", env="GATE_POST_MERGE=ci\n")
    real = di.resolve_kit_dir

    def run_core(answer, commit=sha):
        (stub / "plant").write_text(answer, encoding="utf-8")
        rc, said = w.run_verb(w.a, "core", di.FX_BUILD, commit)
        started = check_waited(marker.is_file, 20) if rc == 3 and " · running · " not in said else marker.is_file()
        for path in (marker, *(w.a / ".git").glob("gate-post-merge*.log"), *(w.a / ".git").glob("gate-post-merge*.started"),
                     w.a / ".git" / di.CORE_START):
            path.unlink(missing_ok=True)
        return rc, started, said
    with mock.patch.object(di, "resolve_kit_dir", lambda home, anchor, here: stub if anchor == "verdict_backends.py" else
                           real(home, anchor, here)):
        rc, started, said = run_core(no_row)
        w.check("with no backend the default refuses, naming the key and the backend", (rc, started) == (2, False) and
                "no remote-ci backend is registered · policy-file.on-missing-expansion: refuse" in said, (rc, said))
        rc, started, said = run_core("verdict-backends: refused · x/kit.toml does not read")
        w.check("descriptors that do not read are a refusal that says so", (rc, started) == (2, False) and
                "the verdict backends do not read: x/kit.toml does not read\n" in said, (rc, said))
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
        rc, started, said = run_core(no_row)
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
    check_field_outrun(w, green)


def check_field_outrun(w, sha):
    """DEPL-dShippedRelease-106 AC27 over the landing of `sha`, green and on record: another clone writes a field of that record ahead of
    each push of the core item's own write. The setter gives up at the third, exit 3, and the item ends on a write not made, exit 2 and
    neither a wait nor a pending record, so the walk stops there. What the other wrote last stands."""
    write_core_plant(w, sha, "GREEN")
    write_landing_plant(w, sha)
    mark, ended, real = w.top / "outrun", [], di.run_queue_driver
    setter = FX_OUTRUN % (mark.as_posix(), w.b.as_posix(), DRIVER.as_posix())

    def run_logged(root, script, *args):
        got = real(root, script, *args)
        ended.extend([got[0]] if script == setter else [])
        return got
    with mock.patch.multiple(di, SET_FIELD_SH=setter, run_queue_driver=run_logged):
        rc, said = w.run_verb(w.a, "core", di.FX_BUILD, sha)
    lost, held = said.splitlines()[-2:], dict(read_record(w, w.b, sha)[2])
    w.check("DEPL-dShippedRelease-106 AC27: a write that lost its compare-and-swap three times exits 3, and the core item 2 with nothing recorded",
            (ended, rc, mark.read_text(encoding="utf-8").split(), lost[1:]) == ([3], 2, ["push"] * 3, [
                "core — %s · green · not recorded" % sha[:8]]) and lost[0].startswith("landing — %s · not written · lost 3 times: " % sha[:8]) and
            (held["core"], held["distill"]) == ("pending", "third"), (ended, rc, said, held))


# ------------------------------------------------------------------------------- the walk and its items
def write_green_tree(clone, commit="HEAD"):
    """The full bar's green verdict on the tree of `commit`, as the runner leaves it in the git dir of `clone`."""
    sha, tree = (read_git(clone, "rev-parse", name)[1] for name in (commit, "%s^{tree}" % commit))
    write_fixture_files(clone / ".git/gate-verdict", {tree: "tree\t%s\nsha\t%s\nverdict\tGREEN\nkind\tfull\nrun_id\tplant\nreused"
                                                      "\t0\nreused_cache\t0\nselection\tnone\n" % (tree, sha)})


def write_main_commit(w, files, subject="policy"):
    """`files` committed on the hub's main from the clone `b` and fetched into the clone `a` -> the commit."""
    run_fixture_git(w.b, "fetch", "-q", FIXTURE_REMOTE)
    run_fixture_git(w.b, "checkout", "-q", "-f", "-B", "main", FIXTURE_REMOTE + "/main")
    sha = di.write_fixture_commit(w.b, files, subject)
    run_fixture_git(w.b, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    run_fixture_git(w.a, "fetch", "-q", FIXTURE_REMOTE)
    return sha


def check_items_wired(w, rows, verbs, planted):
    """DEPL-dShippedRelease-58 AC3 and AC4: `check-wired` over the shipped tables, then over each with one thing about it
    changed, `planted` a definition whose stand-in holds `item.deploy.distill`. No process is started."""
    adapters = di.read_command_adapters()

    def run_wired(want, label, adapters=adapters, verbs=verbs, items=rows, definition=None):
        said = io.StringIO()
        with mock.patch.multiple(di, read_command_adapters=lambda: adapters, read_deploy_verbs=lambda _root: verbs,
                                 read_items=lambda _kit: items, **({"read_definition": lambda _kit: definition} if definition else {})), \
                contextlib.redirect_stdout(said):
            rc = di.main(["check-wired"])
        w.check("DEPL-dShippedRelease-58 AC4: " + label, rc == want[0] and all(line in said.getvalue() for line in want[1:]),
                (rc, said.getvalue()))

    def build_rows(command, **fields):
        return [{**a, **fields} if command in a["commands"] else a for a in adapters]
    less = [a for a in adapters if "deploy.distill" not in a["commands"]]
    owed = ["%s — item.%s · unarmed · owed %s\n" % (di.SAY_WIRED, c, a["owed"]) for a in adapters if a.get("owed") for c in a["commands"]]
    refused = "%s — item.deploy.%%s · refused · %%s\n" % di.SAY_WIRED
    counted = "%s — %d item(s) · %%d adapter row(s)\n" % (di.SAY_WIRED, len([r for r in rows if r["step"] == di.DEPLOY_STEP]))
    serving = len([a for a in adapters if any(c.startswith("deploy.") for c in a["commands"])])
    run_wired((0, *owed, counted % serving), "every item is wired, and one whose verb is owed is said")
    run_wired((1, refused % ("distill", "no adapter row for command:deploy.distill"), " · 1 refused\n"),
              "an adapter row taken out is named", less)
    run_wired((0, counted % (serving - 1)), "and is not missed where a stand-in holds the item", less, definition=planted)
    run_wired((1, refused % ("distill", "2 adapter rows for command:deploy.distill")), "so is an item two rows serve",
              adapters + [a for a in adapters if a not in less])
    run_wired((1, refused % ("land", "the adapter lander does not run --deploy land {slug}")), "so is a row that runs the lander alone",
              build_rows("deploy.land", run=("bash", "{prefix}/push-main.sh")))
    run_wired((1, refused % ("land", "its adapter is owed dPlanted, and the driver holds --deploy land")),
              "so is a row still owed a verb that is here", build_rows("deploy.land", owed="dPlanted"))
    run_wired((1, refused % ("land", "no --deploy land in the driver")), "so is an item whose verb is gone",
              verbs={name: takes for name, takes in verbs.items() if name != "land"})
    run_wired((2, "deploy.check-wired — refused · the loop definition holds no item of %s" % di.DEPLOY_STEP),
              "and a definition with no such item is refused, not passed", items=[r for r in rows if r["step"] != di.DEPLOY_STEP])


def check_engine_walk(w):
    """DEPL-dShippedRelease-4 AC1, AC2 and AC3 over one build before its landing: the walk's order and its stops, whether a
    green verdict still stands for the tree about to land, and what the owner's word for it is under each `autonomy`. Between them
    the reads of a landing's review that need no landing made, and a review ended by a person's reason, over a landing of its own that
    stays on the default branch."""
    rows, ran, carried = di.read_items(di.KIT), [], []
    swap = {"item.deploy.notify": ["item.deploy.core"], "item.deploy.recommend": ["item.deploy.notify"]}
    planted = [{**row, "needs": swap.get(row["tag"], row["needs"])} for row in rows]
    definition, where = di.read_definition(di.KIT)
    held = {**definition, "stand-in": [*definition["stand-in"], {"item": "item.deploy.distill", "owner": "dPlanted"}]}
    verbs = di.read_deploy_verbs(w.a)
    want = {"current", "mandate", "parents", "land", "snapshot", "record", "distill", "core", "recommend", "review", "notify",
            "unlease", "close"}
    w.check("AC1: the driver names the items it runs, and which take the landed commit", want | {"released"} <= set(verbs) and verbs["close"]
            and not verbs["mandate"], verbs)

    def run_walk(rc_of, before=None, after=di.LAND_ITEM, items=planted, want=want):
        said = io.StringIO()
        with mock.patch.multiple(di, read_items=lambda _kit: items, read_definition=lambda _kit: (held, where),
                                 write_walk_carries=lambda sha, _root: carried.append((sha, ran[-1][0])),
                                 read_deploy_verbs=lambda _root: {name: verbs[name] for name in want},
                                 run_deploy_item=lambda name, _slug, sha, _root: ran.append((name, sha)) or rc_of.get(name, 0)), \
                contextlib.redirect_stdout(said):
            rc = di.run_deploy_items(di.FX_BUILD, "1" * 40, w.a, before, after)
        lines = [ln.removeprefix("deploy — ") for ln in said.getvalue().splitlines()]
        return rc, lines
    rc, said = run_walk({"record": 3})
    order = [ln.split(" · ")[0].rpartition(".")[2] for ln in said if ln.startswith("item.")]
    w.check("AC1: the walk follows the planted needs, not the shipped order", rc == 3 and order[:3] == ["core", "notify",
            "record"], said)
    w.check("AC1: an exit 3 stops it there, named as held", said[-1] == "item.deploy.record · held · exit 3" and
            [name for name, _sha in ran] == ["core", "review", "notify", "record"], (said, ran))
    w.check("DEPL-dShippedRelease-78 S13: a record that is not written states nothing it carried", carried == [], carried)
    ran.clear()
    rc, said = run_walk({})
    w.check("DEPL-dShippedRelease-78 S13: and one that is has it set right behind it", carried == [("1" * 40, "record")], carried)
    w.check("AC1: run again from the top it reaches the end, each item given the commit it takes", rc == 0 and
            [name for name, _sha in ran] == ["core", "review", "notify", "record", "recommend", "snapshot", "unlease", "close"] and
            {name for name, sha in ran if sha} == {"core", "review", "notify", "record", "recommend", "unlease", "close"}, (said, ran))
    w.check("AC1: a stand-in and an item whose verb is planted away are said and passed", "item.deploy.distill · stand-in dPlanted" in said and
            [ln for ln in said if "unarmed" in ln] == [
                "item.deploy.released · unarmed · no --deploy released · dShippedRelease"], said)
    for code, last, reached, ended in (({"core": 3}, "core · held · exit 3", ["core", "record"], 3),
                                       ({"core": 3, "record": 1}, "core · held · exit 3", ["core", "record"], 1),
                                       ({"core": 2}, "core · stopped · exit 2", ["core", "record"], 2),
                                       ({"core": 4}, "core · stopped · exit 4", ["core", "record"], 4),
                                       ({"core": 4, "record": 1}, "core · stopped · exit 4", ["core", "record"], 1),
                                       ({"notify": 3}, "notify · held · exit 3", ["core", "review", "notify"], 3)):
        ran.clear()
        rc, said = run_walk(code)
        w.check("DEPL-dShippedRelease-56 S1 and DEPL-dShippedRelease-106 AC30: with %s the walk reaches %s, stops on %s and exits %d" % (
                code, " ".join(reached), last, ended), rc == ended and [name for name, _sha in ran] == reached and
                said[-1] == "item.deploy." + last and ("item.deploy.record · stopped · exit 1" in said) == ("record" in code),
                (rc, said, ran))
    ran.clear()
    rc, said = run_walk({}, before=di.LAND_ITEM, after=None)
    w.check("AC1: --to-land stops short of the landing", rc == 0 and [name for name, _sha in ran] == ["current", "mandate",
            "parents"] and said[-1] == "fixture · walked to the landing", (said, ran))
    ran.clear()
    rc, said = run_walk({"review": 3}, items=rows)
    w.check("DEPL-dShippedRelease-14 AC3: in the shipped order the walk reaches the landing review after deploy.recommend, and held "
            "there it runs no deploy.notify", rc == 3 and [name for name, _sha in ran][-2:] == ["recommend", "review"] and
            said[-1] == "landing review · held · exit 3", (rc, said, ran))
    ran.clear()
    rc, said = run_walk({"review": 1}, items=rows)
    w.check("DEPL-dShippedRelease-79 S2: a trigger that refuses stops the walk there with its own exit", rc == 1 and
            ran[-1][0] == "review" and said[-1] == "landing review · stopped · exit 1", (rc, said, ran))
    ran.clear()
    rc, said = run_walk({}, items=rows, want=want - {"review"})
    w.check("DEPL-dShippedRelease-14 S6: a driver with no verb for it is said, and the walk goes on", rc == 0 and
            "landing review · unarmed · no --deploy review · DEPL-dShippedRelease-14" in said and "review" not in [n for n, _sha in ran], said)
    check_items_wired(w, rows, verbs, (held, where))
    check_review_values(w)
    check_row_reads(w)
    check_review_unjudged(w)
    check_record_reads(w)
    check_reason_record(w)

    base = write_main_commit(w, {**di.render_fixture_specs(di.FX_BUILD, ["CLOSED"]), "memory/builds/tPatch/README.md":
                                 di.render_fixture_readme("tPatch")}, "specs")
    run = "memory/builds/%s/RUN.md"
    run_fixture_git(w.a, "checkout", "-q", "-B", "branch/fixture-run", FIXTURE_REMOTE + "/main")
    di.write_fixture_commit(w.a, {run % di.FX_BUILD: di.render_fixture_run(di.FX_BUILD, "LANDING", base) + "branch-ref: refs/"
                                  "heads/branch/fixture-run\n", run % "tNone": di.render_fixture_run("tNone", "BUILDING", base),
                                  "memory/builds/tNone/README.md": di.render_fixture_readme("tNone")}, "TOOL-fixture-1: work")
    run_fixture_git(w.a, "checkout", "-q", "--detach", FIXTURE_REMOTE + "/main")
    run_fixture_git(w.a, "merge", "-q", "--no-ff", "-m", "prepared", "branch/fixture-run")
    run_fixture_git(w.a, "checkout", "-q", "-B", "branch/fixture-run")
    head = read_git(w.a, "rev-parse", "HEAD")[1]
    ref = "refs/gov/comparison/%s" % head

    def read_comparison(ref):
        return dict(ln.split(": ", 1) for ln in read_git(w.hub, "log", "-1", "--format=%b", ref, "--")[1].splitlines() if ": " in ln)
    rc, said = run_deploy(w, w.a, "current", di.FX_BUILD)
    w.check("DEPL-dShippedRelease-78 S65: a tree with no verdict has no answer and leaves no record", rc == 2 and "no answer · verdict: " in said and
            "· NONE ·" in said and said.rstrip().endswith("run the merge bar on it, then ask again") and not w.read_ref(ref), said)
    for word in ("HELD", "DEAD PROBE"):
        with mock.patch.object(di, "run_kit_verb", lambda *_a, word=word, **_k: (1, ["verdict: fx · %s · %s · planted" % (word, head[:8])])):
            rc, said = w.run_verb(w.a, "current", di.FX_BUILD)
        w.check("DEPL-dShippedRelease-78 S65: nor has one whose verdict reads %s" % word, (rc, w.read_ref(ref)) == (2, "") and
                "no answer · verdict: fx · %s ·" % word in said, (rc, said))
    write_green_tree(w.a)
    rc, said = w.run_verb(w.a, "current", di.FX_BUILD)
    got = read_comparison(ref)
    w.check("AC2: a green prepared merge on the tip is current, on the record", rc == 0 and tuple(got) == di.COMPARISON_FIELDS
            and (got["result"], got["mode"], got["tip"]) == ("current", "prepared-merge", base), (rc, got))
    di.write_fixture_commit(w.a, {"memory/builds/%s/build/note.md" % di.FX_BUILD: "a departure\n"}, "records(%s): a report" % di.FX_BUILD)
    rc, said = w.run_verb(w.a, "current", di.FX_BUILD)
    w.check("DEPL-dShippedRelease-78 S30: with a records commit above it the merge is found and still current", rc == 0 and
            "current — %s · current · " % head[:8] in said, (rc, said))
    di.write_fixture_commit(w.a, {"code.txt": "late\n"}, "TOOL-fixture-1: code")
    rc, said = w.run_verb(w.a, "current", di.FX_BUILD)
    w.check("DEPL-dShippedRelease-78 S30: a commit above it that moves code is stale, since no verdict covers it", rc == 1 and
            "moves code.txt" in said, (rc, said))
    run_fixture_git(w.a, "reset", "-q", "--hard", head)
    w.run_verb(w.a, "current", di.FX_BUILD)
    stood = w.read_ref(ref)
    w.run_verb(w.a, "current", di.FX_BUILD)
    w.check("AC2: asked again it writes nothing", w.read_ref(ref) == stood, stood)

    rc, said = run_deploy(w, w.a, "mandate", di.FX_BUILD)
    w.check("AC3: under plan-only an authorization the run can reach passes", rc == 0 and "the plan's authorization stands" in
            said, (rc, said))
    rc, said = w.run_verb(w.a, "mandate", "tNone")
    w.check("AC3: a build no owner committed does not", rc == 1 and "does not read met" in said, (rc, said))
    w.write_hub_commit("refs/gov/claims/tPatch", "gov-claim claims/tPatch\n\nclaimant-key: a:s\nsession: s\ndisposition: patch\n")
    rc, said = w.run_verb(w.a, "mandate", "tPatch")
    w.check("AC3: a placed patch answers by its own ratification", rc == 0 and "a placed patch reads auto" in said, (rc, said))
    di.read_memory_tree("build_records.py")
    import build_records
    for word in ("three-gates", "every-stage"):
        write_main_commit(w, {".governance/policy.toml": 'autonomy = "%s"\n' % word})
        rc, said = w.run_verb(w.a, "mandate", di.FX_BUILD)
        w.check("AC3: under %s the plan alone does not" % word, rc == 1 and "%s is held" % di.MANDATE_ITEM in said, (rc, said))
        if word == "three-gates":
            rc, said = w.run_verb(w.a, "current", di.FX_BUILD)
            w.check("AC2: once the tip moves it is stale", rc == 1 and read_comparison(ref)["result"] == "stale", (rc, said))
        rel = build_records.write_disposition(w.a, di.FX_BUILD, "TOOL-fixture-1", di.MANDATE_ITEM, "authorized", "terminal")
        run_fixture_git(w.a, "add", "-A")
        rc, said = w.run_verb(w.a, "mandate", di.FX_BUILD)
        w.check("AC3: and the owner's disposition of its gate passes it", rc == 0 and "is released" in said, (rc, said))
        run_fixture_git(w.a, "rm", "-q", "-f", "--", rel)
    write_main_commit(w, {".governance/policy.toml": '[verdict]\ntree = "build-tip"\n'})
    side = read_git(w.a, "rev-parse", "HEAD^2")[1]
    write_green_tree(w.a, side)
    rc, said = w.run_verb(w.a, "current", di.FX_BUILD)
    got = read_comparison("refs/gov/comparison/%s" % side)
    w.check("AC2: under build-tip the build's own side is compared, and a moved tip is not", rc == 0 and
            (got.get("result"), got.get("mode")) == ("current", "build-tip"), (rc, said, got))


#: What the hub writes down of each ref it takes, in the order it takes them: the sha before, the sha after and the ref.
FX_REF_LOG = '#!/bin/sh\ncat >> "%s"\n'
#: That hook where it also holds the push of a landing record open once the hub took it: the first file it makes says so, and
#: it lets the push go once the second stands, or after a minute.
FX_REF_HELD = '''#!/bin/sh
rows=$(cat)
printf '%%s\\n' "$rows" >> "%(log)s"
case "$rows" in *" refs/gov/landing/"*) : > "%(held)s"; n=0; while [ ! -f "%(go)s" ] && [ "$n" -lt 300 ]; do sleep 0.2; n=$((n + 1)); done ;; esac
'''


#: A module the kickoff engine imports to commit a card, where it finds the one tracked file of that name: this tree's own.
FX_MODULE = "import sys\n__file__ = %r\nsys.path.insert(0, %r)\nexec(compile(open(__file__, encoding='utf-8').read(), __file__, 'exec'))\n"


def write_engine_world(w, mode, rows=(), policy=None):
    """The hub's main holding what a landing of the fixture build needs to be closed from its records: a spec, so a record
    has an anchor, one per status word of `rows` where they are given, its README's rows then too, `fixtureTwo` as its dependent, the lander under `mode`, and the kickoff engine with the two modules it
    commits a card by, each a launcher of this tree's own, the kits the lander calls, which a worktree of main needs, and the
    policy file of `policy`, `{path: text}`, where it is given.
    The clone `a` then stands on its run branch, its session holding the build's lease -> the tip of main."""
    from loop_transition import KICKOFF_ENGINE, KICKOFF_HOME, render_child_edges
    engine = next(p for d in KIT.parents for p in d.glob("*/%s/%s" % (KICKOFF_HOME, KICKOFF_ENGINE)))
    conf = (di.FX_CONF % "on").replace('LANDER="echo land"', 'LANDER="bash %s"' % (KIT.parent / di.LANDER).as_posix())
    readme = di.render_fixture_readme(di.FX_BUILD, "", "DEFERRED" if rows else "OPEN", rows) + "\n" + render_child_edges(
        [di.FX_TWO]) + "\n"
    modules = [di.resolve_kit_dir(home, anchor, KIT) / anchor for home, anchor in (
        ("loop", "loop_transition.py"), ("memory-tree", "build_records.py"))]
    tip = write_main_commit(w, {
        ".unattended.conf": conf.replace('LANDER_MODE="primary"', 'LANDER_MODE="%s"' % mode),
        "memory/builds/%s/README.md" % di.FX_BUILD: readme, **w.render_launchers(), **di.render_fixture_specs(di.FX_BUILD, rows or ["CLOSED"]),
        "kick/%s/%s" % (KICKOFF_HOME, KICKOFF_ENGINE): '#!/usr/bin/env bash\nexec bash "%s" "$@"\n' % engine.as_posix(),
        **{"kick/%s/%s" % (p.parent.name, p.name): FX_MODULE % (str(p), str(p.parent)) for p in modules}, **(policy or {})}, "world")
    write_fixture_files(w.hub, {"hooks/post-receive": FX_REF_LOG % (w.top / "refs").as_posix()})
    (w.hub / "hooks/post-receive").chmod(0o755)
    w.write_lander_clone(w.a, di.FX_BUILD)
    w.write_lease(di.FX_BUILD)
    return tip


def write_closed_run(w):
    """The run record of the fixture build committed at LANDING on the run branch of the clone `a`, as its close leaves it."""
    return di.write_fixture_commit(w.a, {FX_RUN: di.render_fixture_run(di.FX_BUILD, "LANDING").replace(
        "run-branch: %s" % di.FX_KEPT, "run-branch: refs/heads/branch/%s-run\nbranch-ref: refs/heads/branch/%s-run" % (
            di.FX_BUILD, di.FX_BUILD)) + "units-at-landing: TOOL-%s-1\n" % di.FX_BUILD}, "records(%s): close" % di.FX_BUILD)


def read_ref_log(w):
    """`[(the sha after, the ref)]` of each ref the hub took, oldest first."""
    path = w.top / "refs"
    rows = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return [tuple(ln.split()[1:]) for ln in rows]


def read_lease_word(clone, slug=di.FX_BUILD):
    """The verdict of the build lease of `slug`, by the driver's `--claims` in `clone`."""
    return di.read_build_leases(clone).get(slug)


def set_lease_aged(clone, slug):
    """Every sighting the clone's change feed holds of the build lease of `slug` moved to the start of the year: the age the
    clock of this node reads."""
    feed = clone / ".git/gov-feed.log"
    ref = "\trefs/gov/leases/%s/build\t" % slug
    feed.write_text("".join(re.sub(r"\d{4}-\d\d-\d\dT[\d:]+Z", "2026-01-01T00:00:00Z", ln) if ref in ln else ln
                            for ln in feed.read_text(encoding="utf-8").splitlines(keepends=True)), encoding="utf-8", newline="\n")


def run_killed_walk(w, sha):
    """The walk after the landing of `sha` run in the clone `a` and killed, every process of it, once the hub holds the
    landing's record and before the push that wrote it returned -> what the walk had said."""
    held, go = w.top / "held", w.top / "go"
    hook = w.hub / "hooks/post-receive"
    stood = hook.read_text(encoding="utf-8")
    write_fixture_files(w.hub, {"hooks/post-receive": FX_REF_HELD % {
        "log": (w.top / "refs").as_posix(), "held": held.as_posix(), "go": go.as_posix()}})
    with open(w.top / "killed", "wb") as out:
        walk = subprocess.Popen([resolve_bash(DRIVER), DRIVER.as_posix(), "--deploy", "run", di.FX_BUILD, sha], cwd=str(w.a),
                                stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, env=read_clean_env(),
                                **({} if os.name == "nt" else {"start_new_session": True}))
        try:
            check_waited(lambda: held.is_file() or walk.poll() is not None, 300)
        finally:
            run_tree_kill(walk)
            go.touch()
    write_fixture_files(w.hub, {"hooks/post-receive": stood})
    return (w.top / "killed").read_text(encoding="utf-8", errors="replace")


def check_closed_walk(w, clone, sha, before, **who):
    """The walk after the landing of `sha`, whose record stands, run in `clone` to its end: one landing of records alone since
    `before`, holding each copy, and the lease's tombstone after the last mail ref went -> what the hub's main and the lease
    then read."""
    rc, said = w.run_script(clone, DRIVER, "--deploy", "run", di.FX_BUILD, sha, **who)
    w.check("AC9: the walk reaches deploy.close and ends", rc == 0 and "close — %s · closed · %s" % (di.FX_BUILD, sha[:8]) in said
            and "notify — %s · already posted" % sha[:8] in said and "deploy — %s · walked\n" % di.FX_BUILD in said,
            (rc, said[-900:]))
    w.check("DEPL-dShippedRelease-56 AC3: it finds the record the killed walk left", "landing — %s · already recorded\n" % sha[:8]
            in said and "landing — %s · recorded" % sha[:8] not in said, said[:900])
    steps = [ln for ln in said.splitlines() if ln.startswith(("review — ", "landing review — "))]
    w.check("DEPL-dShippedRelease-14 AC1: at the default the record says no review was placed, and the close says so and passes",
            dict(read_record(w, clone, sha)[2]).get("review") == FX_REVIEWED and steps[:1] == [
                "review — %s · %s" % (sha[:8], FX_REVIEWED)] and steps[-1] == "landing review — %s · not placed · review.deploy=opt-in" % sha[:8]
            and not any("clean" in ln.lower() for ln in steps), steps)
    line = read_git(w.hub, "rev-list", "--first-parent", "%s..main" % before)[1].split()
    paths = read_git(w.hub, "diff", "--name-only", before, "main")[1].splitlines()
    kinds = [sum(kind in p for p in paths) for kind in ("-recommendation-", "-card-", "-mailbox-message-", "-transition-")]
    w.check("AC5: one landing, records alone, holds the recommendation, the snapshot, the copies and the transition",
            len(line) == 1 and kinds[0] == 1 and all(kinds) and all(p.startswith("memory/builds/%s/" % di.FX_BUILD) for p in paths), (line, paths))
    copies = [read_git(w.hub, "show", "main:" + p)[1] for p in paths if "-mailbox-message-" in p]
    w.check("AC6: each message has its one copy on the default branch, marked undisposed", len(copies) == 2 and all(
        "**State:** undisposed" in text for text in copies) and any("a note nobody answered" in text for text in copies), copies)
    log, lease = read_ref_log(w), "refs/gov/leases/%s/build" % di.FX_BUILD
    gone = [n for n, (new, ref) in enumerate(log) if ref.startswith("refs/gov/mail/%s/" % di.FX_BUILD) and not new.strip("0")]
    w.check("AC6 and AC7: the default branch took the copies before a mail ref went, and the tombstone is the last write",
            bool(gone) and max(n for n, (new, _ref) in enumerate(log) if new == w.read_ref(di.FX_MAIN)) < gone[0] and
            gone[-1] < max(n for n, (_new, ref) in enumerate(log) if ref == lease), log[-14:])
    w.check("AC9: the build lease reads terminal", read_lease_word(clone) == di.LEASE_OVER, lease)
    return w.read_ref(di.FX_MAIN), w.read_ref(lease)


def write_note(w):
    """One message of the fixture build to its dependent that nobody answers, posted from the clone `a`."""
    body = w.top / "note.txt"
    body.write_text("a note nobody answered\n", encoding="utf-8", newline="\n")
    w.run_script(w.a, DRIVER, "--mail", "post", di.FX_BUILD, "--to", "build:%s" % di.FX_TWO, "--kind", "intake", "--subject",
                 "a note", body.as_posix())


def check_recommend_once(w):
    """DEPL-dShippedRelease-58 AC5 after a landing of the clone `a`: a recommendation whose commit is refused stays staged, the
    next run commits that one, a third writes nothing, and the card's snapshot finds an index it can commit from -> the
    branch's tip, which holds those two commits past the landing."""
    tip, hook = read_git(w.a, "rev-parse", "HEAD")[1], w.a / ".git/gov/hooks/pre-commit"
    write_fixture_files(w.a, {".git/gov/hooks/pre-commit": "#!/bin/sh\nexit 1\n"})
    hook.chmod(0o755)
    rc, said = run_deploy(w, w.a, "recommend", di.FX_BUILD)
    staged = read_git(w.a, "diff", "--cached", "--name-only")[1].split()
    w.check("DEPL-dShippedRelease-58 S1: a refused commit exits 2 with the record left staged", (rc, len(staged)) == (2, 1) and
            "not committed · %s is left as it is, and the same command commits it" % staged[0] in said, (rc, staged, said))
    hook.unlink()
    first, again = (run_deploy(w, w.a, "recommend", di.FX_BUILD) for _ in (1, 2))
    made = read_git(w.a, "rev-list", "%s..HEAD" % tip)[1].split()
    paths = read_git(w.a, "diff", "--name-only", tip, "HEAD")[1].split()
    w.check("DEPL-dShippedRelease-58 AC5: run twice the branch gains one commit of that one record, and the index is empty",
            (first[0], again[0], len(made), paths) == (0, 0, 1, staged) and "-recommendation-" in paths[0] and
            "· recorded · %s\n" % paths[0] in first[1] and "· already recorded · %s\n" % paths[0] in again[1] and
            read_git(w.a, "status", "--porcelain")[1] == "", (first, again, made, paths))
    w.check("DEPL-dShippedRelease-58 AC5: its trailer reads Pass: none", read_git(
        w.a, "log", "-1", "--format=%(trailers:key=Pass,valueonly)")[1].strip() == "none", made)
    rc, said = run_deploy(w, w.a, "snapshot", di.FX_BUILD)
    carded = read_git(w.a, "diff", "--name-only", made[0], "HEAD")[1].split() if made else []
    w.check("DEPL-dShippedRelease-58 AC5: the snapshot then commits its card", rc == 0 and len(carded) == 1 and "-card-" in carded[0],
            (rc, said, carded))
    return read_git(w.a, "rev-parse", "HEAD")[1]


def check_records_held(w, sha, mail):
    """DEPL-dShippedRelease-59 AC4 over the landing of `sha`: a planted lander that exits 5, then one that exits 1, under what
    `--deploy unlease` runs: each holds with the mail ref `mail` where it was, and only the second gives the ticket back, once."""
    stub, stood = w.top / "lander", w.read_ref(mail)
    write_fixture_files(w.top, {"lander": FX_LANDER})
    for code, line, owed in ((5, "records — held · landing queue · ", 0), (1, "records — held · the lander's --prepare exited 1,", 1)):
        write_fixture_files(w.top, {"lander.rc": "%d\n" % code, "lander.log": ""})
        rc, said = di.run_queue_driver(w.a, FX_UNLEASE, stub.as_posix(), di.FX_BUILD, sha)
        calls = (w.top / "lander.log").read_text(encoding="utf-8").splitlines()
        w.check("DEPL-dShippedRelease-59 AC4: a lander exit %d holds, the mail ref kept, %d ticket(s) given back" % (code, owed),
                rc == 3 and any(ln.startswith(line) for ln in said) and w.read_ref(mail) == stood and calls ==
                ["--prepare --slug " + di.FX_BUILD, "--release --slug " + di.FX_BUILD][:1 + owed], (rc, calls, said[-1]))


def check_unqueued_ask(w):
    """DEPL-dShippedRelease-59 AC3, `fixtureTwo` the head after the fixture build landed from the clone `a`: a build with no
    entry is queued by its own ask and waits, no later ask queues it again, and a landed one is not put back by a later ask,
    until its branch holds a commit that no landing does."""
    rc, said = w.run_verb(w.b, "admit", "--slug", di.FX_NEXT)
    chain = [row["slug"] for row in read_queue_chain(w)]
    w.check("DEPL-dShippedRelease-59 AC3: with no entry and a head queued the ask exits 3 and the queue gains it", rc == 3 and
            "admit — %s · queued, entry 3" % di.FX_NEXT in said and chain[-1] == di.FX_NEXT, (rc, said, chain))
    entries = di.read_queue_entries(w.a)[2]
    owed = [di.test_queue_entry_owed(slug, entries, w.a) for slug in (di.FX_BUILD, di.FX_TWO, di.FX_NEXT, di.FX_LONE)]
    w.check("DEPL-dShippedRelease-59 S2: of a landed build, two queued ones and one with no entry the last alone is "
            "owed one", owed == [False, False, False, True], owed)
    run_fixture_git(w.a, "commit", "-q", "--allow-empty", "-m", "TOOL-%s-1: more" % di.FX_BUILD)
    again = di.test_queue_entry_owed(di.FX_BUILD, entries, w.a), [e["left"] for e in entries if e["slug"] == di.FX_BUILD]
    run_fixture_git(w.a, "reset", "-q", "--soft", "HEAD^")
    w.check("DEPL-dShippedRelease-59 S2: a build that left the queue is owed an entry again once its branch holds a commit the "
            "default branch lacks", again == (True, [di.LEFT_LANDED]), again)


def check_records_range(w, held, tip):
    """DEPL-dShippedRelease-92 over the clone `a`, whose records past the landing `tip` end at `held`: AC1's range, which holds
    what each item of the walk committed at the policy's defaults, and AC2's commits planted on it one at a time, each read by
    a call of the test and each gone again."""
    folder, name = "memory/builds/%s/" % di.FX_BUILD, di.FX_BUILD
    policy = di.read_policy_kit()[0]
    origins = [policy.resolve(key, str(w.a)).source for key in ("card.store", "card.snapshot")]
    subjects = read_git(w.a, "log", "--format=%s", "%s..%s" % (tip, held))[1].splitlines()
    with mock.patch.object(di, "read_records_commits", wraps=di.read_records_commits) as read:
        alone = di.test_records_landing(name, w.a)
    w.check("DEPL-dShippedRelease-92 AC1: at the default card.store and card.snapshot the range holds the records commit, the "
            "snapshot and the recommendation, the test is true, and it read the range once", (origins, alone, read.call_count) ==
            (["default"] * 2, True, 1) and len(subjects) == 3 and all(s.startswith(b) for s, b in zip(subjects, (
                "records(%s): a note" % name, di.CARD_SUBJECT % name + "landed",
                "records(%s): the deploy recommendation" % name))), (origins, alone, read.call_count, subjects))
    # no product path under the kits' folder, which the git of this clone does not see
    own, card, product = {folder + "own.md": "x\n"}, di.CARD_SUBJECT, {"own/x": "x\n"}
    got = []
    for label, files, message in (
            ("a snapshot of the build", own, card % name + "landed"),
            ("a product path under Pass: none", product, "records(%s): x\n\nPass: none" % name),
            ("another build's snapshot", own, card % di.FX_TWO + "landed"),
            ("a snapshot with a path outside the folder", {**own, **product}, card % name + "landed"),
            ("a slug that only begins like the build's", own, card % (name + "x") + "landed"),
            ("a snapshot that names a unit", own, card % name + "landed\n\nPass: TOOL-%s-1" % name)):
        sha = di.write_fixture_commit(w.a, files, message)
        got.append((label, di.test_records_commit(sha, name, w.a), di.test_records_landing(name, w.a)))
        run_fixture_git(w.a, "reset", "-q", "--hard", held)
    w.check("DEPL-dShippedRelease-92 AC2: one more snapshot of the build is records, and a commit of any other shape makes the "
            "test false, alone and in its range", [row[1:] for row in got] == [(True, True)] + [(False, False)] * 5, got)
    index, got = "memory/%s" % di.RECORDS_RENDERS[0], []
    sha = di.write_fixture_commit(w.a, {**own, index: "the build's row, moved\n"}, "records(%s): x\n\nPass: none" % name)
    got.append((di.test_records_commit(sha, name, w.a), di.test_records_landing(name, w.a)))
    run_fixture_git(w.a, "reset", "-q", "--hard", held)
    run_fixture_git(w.a, "mv", ".memory-tree.conf", folder + "moved.md")
    sha = di.write_fixture_commit(w.a, {}, "records(%s): x\n\nPass: none" % name)
    got.append((di.test_records_commit(sha, name, w.a), di.test_records_landing(name, w.a)))
    run_fixture_git(w.a, "reset", "-q", "--hard", held)
    for more in ({}, product):   # a merge by hand of one more records commit, clean, then with a file put into it
        run_fixture_git(w.a, "merge", "-q", "--no-ff", "--no-commit", run_fixture_git(
            w.a, "commit-tree", tip + "^{tree}", "-p", tip, "-m", "records(%s): beside it\n\nPass: none" % name))
        merge = di.write_fixture_commit(w.a, more, "merged by hand")
        got.append((len(read_git(w.a, "rev-parse", merge + "^@")[1].split()), di.test_records_landing(name, w.a)))
        run_fixture_git(w.a, "reset", "-q", "--hard", held)
    w.check("DEPL-dShippedRelease-106 AC14: the index the commit hook renders again is records, a file moved in from outside is none, and a "
            "merge that adds one is seen in the tree, its commits being records alone", got == [(True, True), (False, False), (2, True), (2, False)], got)
    run_fixture_git(w.a, "reset", "-q", "--hard", tip)
    moved, got = di.write_fixture_commit(w.a, {"own/y": "y\n"}, "TOOL-%s-1: another build's landing" % di.FX_TWO), []
    with mock.patch.object(di, "read_advertised_tip", lambda _root: (moved, "")):
        for at in (held, merge):
            run_fixture_git(w.a, "reset", "-q", "--hard", at)
            got.append(di.test_records_landing(name, w.a))
    run_fixture_git(w.a, "reset", "-q", "--hard", held)
    w.check("DEPL-dShippedRelease-125 AC33: with the default branch moved on, what another build landed there is no change of this landing, "
            "and the merge by hand that adds a file is still seen", got == [True, False], got)


def check_records_order(w, sha, carded):
    """DEPL-dShippedRelease-59 AC1 and AC2 after the landing of `sha` from the clone `a`, `fixtureTwo` the queue's head: what
    is a landing of records alone and what is not, then one admitted by position and landed by the driver under `owner-orders`
    with no order given. It lands what the items before it committed, `carded` the tip they left (DEPL-dShippedRelease-92 S3).
    The core verdict goes first, so no close is due."""
    def write_records(files, subject="records(%s): a note" % di.FX_BUILD, trailer="\n\nPass: none"):
        return di.write_fixture_commit(w.a, files, subject + trailer)
    run_fixture_git(w.a, "reset", "-q", "--hard", carded)
    run_fixture_git(w.hub, "update-ref", "-d", "refs/gov/%s/%s" % (di.CORE_NS, sha))
    folder = "memory/builds/%s/" % di.FX_BUILD
    held = write_records({folder + "note.md": "one\n"})
    before = di.test_records_landing(di.FX_BUILD, w.a)
    write_landing_plant(w, sha, review=FX_REVIEWED)
    move = di.MOVE_SUBJECT % di.FX_BUILD + "deploying -> landed"
    got = [before, di.test_records_landing(di.FX_BUILD, w.a), di.test_records_landing(di.FX_TWO, w.a)]
    for files, subject, trailer in (({}, move, ""), ({folder + "own.md": "x\n"}, "TOOL-fixture-1: work", ""),
                                    ({"own/x": "x\n"}, "records(%s): x" % di.FX_BUILD, "\n\nPass: none")):
        write_records(files, subject, trailer)
        got.append(di.test_records_landing(di.FX_BUILD, w.a))
        run_fixture_git(w.a, "reset", "-q", "--hard", held)
    w.check("DEPL-dShippedRelease-59 S1: records alone, of a build with a landing record, and the build's move beside them; "
            "neither another build's, a commit with no trailer nor one outside the folder",
            got == [False, True, False, True, False, False], got)
    check_records_range(w, held, sha)
    rc, said = w.run_verb(w.a, "admit", "--slug", di.FX_BUILD)
    w.check("DEPL-dShippedRelease-59 AC1: by position it is admitted past the build ahead of it", rc == 0 and said.splitlines() ==
            ["admit — %s · records-only · no queue order" % di.FX_BUILD], (rc, said))
    write_main_commit(w, {".governance/policy.toml": '[landing]\norder = "%s"\n' % di.OWNER_ORDER})
    di.write_queue_entry(di.FX_BUILD, "7" * 40, "8" * 40, w.a)   # as the build's next run queues it, on another node
    rc, said = di.run_queue_driver(w.a, FX_RECORDS, di.FX_BUILD, sha)
    entries = [(e["slug"], e["left"]) for e in di.read_queue_entries(w.b)[2]]
    w.check("DEPL-dShippedRelease-59 AC1 and AC2: with a build queued ahead, under owner-orders and no order given, it reaches main "
            "and every other entry stands", rc == 0 and "records — landed · %s" % di.FX_BUILD in said and
            "admit — %s · records-only · no queue order" % di.FX_BUILD in said and
            read_git(w.hub, "merge-base", "--is-ancestor", held, "main")[0] == 0 and
            entries == [(di.FX_BUILD, di.LEFT_LANDED), (di.FX_TWO, ""), (di.FX_NEXT, ""), (di.FX_BUILD, "")], (rc, said[-6:], entries))
    rc, said, cls = w.run_recorded_lander(w.a, "--land", "--slug", di.FX_BUILD)
    again = [(e["slug"], e["left"]) for e in di.read_queue_entries(w.b)[2]]
    w.check("M7: landed once more by hand, still the tip, it takes the entry of the build's next run out of no queue", (rc, cls, again) == (
            0, "nothing-pushed", entries) and read_git(w.a, "rev-parse", "HEAD")[1] == w.read_ref(di.FX_MAIN), (rc, cls, again, said[-300:]))
    paths = read_git(w.hub, "diff", "--name-only", sha, "main", "--", "memory")[1].splitlines()
    w.check("DEPL-dShippedRelease-92 AC1: the snapshot and the recommendation reach main in that landing, a build queued ahead",
            [sum(kind in p for p in paths) for kind in ("-card-", "-recommendation-")] == [1, 1], paths)


def read_wake_state(w):
    """`(the worktrees of the clone `a` beside itself, its branches a late close names, what stands under its close-wake
    directory)`."""
    trees = [ln for ln in run_fixture_git(w.a, "worktree", "list", "--porcelain").splitlines() if ln.startswith("worktree ")][1:]
    wake = w.a / ".git/gov/close-wake"
    return ([t.rpartition("/")[2] for t in trees], read_git(w.a, "for-each-ref", "refs/heads/records/")[1],
            sorted(p.name for p in wake.iterdir()) if wake.is_dir() else [])


def write_wake_state(w):
    """The clone `a` as a session's tree no records landing may use, ahead of main by another build's commit and dirty, and a
    worktree of someone else's under its close-wake directory -> `read_wake_state` as every late close has to leave it, and
    the tree's `(HEAD, status)`."""
    di.write_fixture_commit(w.a, {"product.txt": "another build's work\n"}, "TOOL-%s-9: ahead" % di.FX_TWO)
    write_fixture_files(w.a, {"product.txt": "and uncommitted\n"})
    run_fixture_git(w.a, "worktree", "add", "-q", "-b", "elsewhere", (w.a / ".git/gov/close-wake/other").as_posix(),
                    FIXTURE_REMOTE + "/main")
    return (["other"], "", ["other"]), read_session_tree(w)


def read_session_tree(w):
    """`(HEAD, status)` of the clone `a`."""
    return read_git(w.a, "rev-parse", "HEAD")[1], read_git(w.a, "status", "--porcelain")[1]


def check_late_held(w, sha):
    """DEPL-dShippedRelease-68 S2 and AC3 over the red landing of `sha`, green since, its lease over: what a late close
    refuses at the path it would make, then two closes held by a planted lander, the second beside a killed one's worktree."""
    write_core_plant(w, sha, "GREEN")
    write_landing_plant(w, sha, units="TOOL-%s-1" % di.FX_BUILD, core="red", review=FX_REVIEWED)
    alone, tree = write_wake_state(w)
    at, name, tip = (w.a / ".git/gov/close-wake" / di.FX_BUILD).as_posix(), di.FX_BUILD, w.read_ref(di.FX_MAIN)
    alien = (w.b / ".git/worktrees/gone").as_posix()
    _rc, said = di.run_queue_driver(w.a, FX_LATE_REFUSED, name, sha, tip, alien)
    lines = [ln for ln in said if ln.startswith(("records — ", "exit ", "the lander"))]
    left = ("records — not landed · ", "/close-wake/%s stands and is no late landing's of %s, so it is left as it is: move it, "
            "then ask again" % (name, name))
    want = [left, ("exit 2 · kept", ""), left, ("exit 2 · kept gitdir: " + alien, ""), ("exit of the function alone 1 0", ""),
            ("records — not landed · the branch records/%s stands with no worktree at " % name,
             "/close-wake/%s, so it is left as it is: rename or delete it, then ask again" % name), ("exit 2 · " + tip, ""),
            ("records — held · another close of %s on this node holds " % name, "/close-wake/%s.lock" % name), ("exit 3 · fx", "")]
    w.check("DEPL-dShippedRelease-68 S2: a path, another clone's worktree, a branch and a close of its name that are not its "
            "own are each left, no lander run", len(lines) == len(want) and all(ln.startswith(a) and ln.endswith(b) for ln, (a, b) in zip(lines, want)) and
            read_wake_state(w) == alone, (lines, read_wake_state(w)))
    log = w.top / "late.log"
    for act, code, line, calls in (
            ("--prepare", 5, "landing queue", ["--prepare --slug " + name]),
            ("--land", 6, "landing turn", ["--prepare --slug " + name, "--land --slug %s --records-after-close" % name])):
        if code == 6:
            run_fixture_git(w.a, "worktree", "add", "-q", "-b", "records/" + name, at, FIXTURE_REMOTE + "/main")
        log.write_text("", encoding="utf-8")
        rc, said = di.run_queue_driver(w.a, FX_LATE_HELD, act, code, log.as_posix(), name, sha)
        ran = [ln.partition(" · ") for ln in log.read_text(encoding="utf-8").splitlines()]
        w.check("DEPL-dShippedRelease-68 AC3: a lander exit %d holds the close, its worktree gone and the session's tree as it was%s"
                % (code, ", a killed one's worktree taken away first" if code == 6 else ""), rc == 3 and
                "records — held · %s · the lander's %s exited %d, and the next --deploy close %s %s makes them again" % (
                    line, act, code, name, sha[:8]) in said and [r[0] for r in ran] == calls and
                all(r[2].endswith("/close-wake/" + name) for r in ran) and (read_wake_state(w), read_session_tree(w)) ==
                (alone, tree) and w.read_ref(di.FX_MAIN) == tip, (rc, said[-4:], ran, read_wake_state(w), read_session_tree(w)))


def check_late_close(w, sha):
    """DEPL-dShippedRelease-68 AC1 after the records landing of `sha`, under `owner-orders`: the build unleased with its close
    not due, then the verdict green and the close landed past the fence, from a session's tree that is dirty and ahead, over what
    a killed one left whose git dir is gone from this clone."""
    name, lease, main = di.FX_BUILD, "refs/gov/leases/%s/build" % di.FX_BUILD, FIXTURE_REMOTE + "/main"
    rc, said = run_deploy(w, w.a, "unlease", name, sha)
    early = w.run_verb(w.a, "close", name, sha)
    w.check("DEPL-dShippedRelease-68 AC1: unleased with no verdict yet, its close is not due", rc == 0 and
            read_lease_word(w.a) == di.LEASE_OVER and early[0] == 3 and "held · check_core_settled" in early[1], (rc, said[-600:], early))
    write_core_plant(w, sha, "GREEN")
    write_main_commit(w, {".githooks/gate-env.sh": "GATE_POST_MERGE=local\n", ".governance/policy.toml":
                          '[landing]\norder = "%s"\n[review]\ndeploy = "owed"\n' % di.OWNER_ORDER})
    (alone, tree), tip, stood = write_wake_state(w), w.read_ref(di.FX_MAIN), w.read_ref(lease)
    write_fixture_files(w.a, {".git/gov/close-wake/%s/.git" % name: "gitdir: %s\n" % (w.a / ".git/worktrees/gone").as_posix()})
    rc, said = run_deploy(w, w.a, "close", name, sha, "--release-outcome", "verified")
    made = di.read_close_commit(name, sha, main, w.a)
    paths = read_git(w.hub, "diff", "--name-only", tip, "main")[1].splitlines()
    w.check("DEPL-dShippedRelease-68 AC1: the late transition reaches the default branch past the fence, records alone, and the "
            "build is closed", rc == 0 and "close — %s · closed · %s" % (name, sha[:8]) in said and
            "push-main: fence — none · terminal build\n" in said and "records — landed · %s\n" % name in said and
            "notice —" not in said and made and "release-outcome=verified" in read_git(
                w.a, "log", "-1", "--format=%(trailers:key=Gov-Transition,valueonly)", made)[1] and
            paths and all(p.startswith("memory/builds/%s/" % name) for p in paths), (rc, said[-1500:], made, paths))
    entries = [(e["slug"], e["left"]) for e in di.read_queue_entries(w.b)[2]]
    w.check("DEPL-dShippedRelease-125 AC24: neither records landing took the entry of the build's next run out of the queue", entries[-1:] == [
        (name, "")], entries)
    w.check("DEPL-dShippedRelease-73 S1: a review owed since the landing leaves its honest not-placed as it was",
            "landing review — %s · not placed · review.deploy=opt-in\n" % sha[:8] in said, said[:900])
    w.check("DEPL-dShippedRelease-68 S2: the turn is given back, the lease unmoved, its worktree gone, a killed one's too, the other "
            "one and the session's tree as they were, and the post-merge bar asked for from there", (w.read_ref(di.FX_TICKET),
            w.read_ref(lease), read_wake_state(w), read_session_tree(w)) == ("", stood, alone, tree) and
            said.count("post-merge bar — not started from this tree, which goes with its landing") == 1 and
            said.count("post-merge bar NOT started — no run-gates kit") == 1, (read_wake_state(w), read_session_tree(w), said[-900:]))
    tip = w.read_ref(di.FX_MAIN)
    again = w.run_verb(w.a, "close", name, sha)
    w.check("DEPL-dShippedRelease-68 S3: asked again it finds the transition there and owes nothing", again[0] == di.NOTHING_OWED and
            "its transition stands at %s" % str(made)[:8] in again[1] and w.read_ref(di.FX_MAIN) == tip, again)


def check_engine_records(w):
    """DEPL-dShippedRelease-93 AC1 and DEPL-dShippedRelease-4 AC4, AC6 and AC7 over one landing typed by hand, `--land --slug`
    and no `land` verb: it leaves the queue, its notice is found or posted, its recommendation is recorded once
    (DEPL-dShippedRelease-58 AC5), its lease stays while its records cannot land, they land ahead of the build queued behind
    it (DEPL-dShippedRelease-59) with its card's snapshot (DEPL-dShippedRelease-92), its close comes after its lease is over
    (DEPL-dShippedRelease-68), and a build is withdrawn beside it."""
    write_engine_world(w, "in-place")
    write_note(w)
    w.write_queue(di.FX_BUILD, di.FX_TWO)
    w.run_push_main(w.a, "--prepare", "--slug", di.FX_BUILD)
    sha = write_closed_run(w)
    check_queue_held(w)
    landed = w.run_push_main(w.a, "--land", "--slug", di.FX_BUILD)[0]
    check_landed_exit(w, sha, landed)
    check_unqueued_ask(w)
    mail = "refs/gov/mail/%s/a/%s" % (di.FX_BUILD, di.FX_SID)
    notice = w.read_ref(mail)
    rc, said = run_deploy(w, w.a, "notify", di.FX_BUILD)
    w.check("AC4: the notice that rode the landing's push is found, and none is posted", (landed, rc) == (0, 0) and
            "%s · already posted" % sha[:8] in said and w.read_ref(mail) == notice, (landed, rc, said))
    run_fixture_git(w.hub, "update-ref", mail, notice + "^")
    rc, said = run_deploy(w, w.a, "notify", di.FX_BUILD, sha)
    count = read_git(w.hub, "log", "--format=%H", "--fixed-strings", "--grep=subject: landing %s" % di.FX_BUILD, mail)[1].split()
    w.check("AC4: a missing one is posted, once", rc == 0 and "%s · posted" % sha[:8] in said and len(count) == 1, (said, count))
    carded = check_recommend_once(w)
    write_core_plant(w, sha, "GREEN")
    before, stood = w.read_ref(di.FX_MAIN), w.read_ref(mail)
    w.write_ticket("build:elsewhere")
    rc, said = run_deploy(w, w.a, "unlease", di.FX_BUILD, sha)
    w.check("AC6 and DEPL-dShippedRelease-59 AC4: with the records landing refused it holds, the mail ref and the build lease as "
            "they were", rc == 3 and "records — held · landing turn · the lander's --prepare exited 6" in said and w.read_ref(mail) == stood and
            read_lease_word(w.a) == di.LEASE_LIVE and w.read_ref(di.FX_MAIN) == before, (rc, said[-600:]))
    run_fixture_git(w.hub, "update-ref", "-d", di.FX_TICKET)
    check_records_held(w, sha, mail)
    unseen = w.a / ".git/info/exclude"
    kept = unseen.read_text(encoding="utf-8")
    unseen.write_text(kept + di.MAIL_COPIES + "\n", encoding="utf-8", newline="\n")
    run_fixture_git(w.a, "reset", "-q", "--hard", FIXTURE_REMOTE + "/main")   # the copies the held run committed go with it
    rc, said = run_deploy(w, w.a, "unlease", di.FX_BUILD, sha)
    unseen.write_text(kept, encoding="utf-8", newline="\n")
    w.check("AC6: with a copy git does not see, and so nothing to land, it holds by reading the default branch", rc == 3 and
            "records — nothing to land" in said and "is not on main at" in said and w.read_ref(mail) == stood and
            read_lease_word(w.a) == di.LEASE_LIVE, (rc, said[-600:]))
    check_records_order(w, sha, carded)
    check_late_close(w, sha)
    before = w.read_ref(di.FX_MAIN)
    w.write_lease(di.FX_TWO)
    rc, said = w.run_script(w.a, DRIVER, "--unlease", di.FX_TWO)
    w.check("AC7: a build withdrawn runs no records landing", rc == 0 and "build lease withdrawn" in said and "records —" not in
            said and w.read_ref(di.FX_MAIN) == before, (rc, said))


def check_engine_landed(w):
    """DEPL-dShippedRelease-4 AC5 to AC9 and AC13 and DEPL-dShippedRelease-56 AC3 over one landing, `in-place`: observed by the
    session that made it, whose walk is killed while the bar runs, then taken over, walked to its close and walked again by
    another on the other clone, and what the closed lease refuses after."""
    write_engine_world(w, "in-place")
    lease = "refs/gov/leases/%s/build" % di.FX_BUILD
    w.write_hub_commit(lease, (di.FX_LEASE % (di.FX_BUILD, di.FX_BUILD, "live")).replace("renews: -", "renews: yes"))   # it ages
    write_note(w)
    sha = write_closed_run(w)
    run_fixture_git(w.a, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    rc, said = w.run_script(w.a, DRIVER, "--landed", di.FX_BUILD)
    w.check("AC9 and AC13: under in-place --landed leaves the lease live and names the walk", rc == 0 and
            read_lease_word(w.a) == di.LEASE_LIVE and "next: --deploy run %s %s" % (di.FX_BUILD, sha) in said, (rc, said[-600:]))
    write_bar_start(w.a, sha)
    said = run_killed_walk(w, sha)
    got = read_record(w, w.b, sha)
    w.check("DEPL-dShippedRelease-56 AC3: the walk killed while the bar runs left the landing's record, read from the other clone",
            said.splitlines()[-1:] == ["deploy — item.deploy.record"] and "core — %s · running" % sha[:8] in said and got[0] == 0
            and dict(got[2])["core"] == "pending", (said[-600:], got))
    hub = run_fixture_git(w.a, "remote", "get-url", FIXTURE_REMOTE)
    run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, (w.top / "gone.git").as_posix())
    queued = w.run_script(w.a, DRIVER, "--lease", "renew", "build", di.FX_BUILD)
    run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, hub)
    run_fixture_git(w.b, "fetch", "-q", FIXTURE_REMOTE)
    w.write_lander_clone(w.b, di.FX_BUILD)
    di.run_runtime_verb(w.b, "session_binding.py", "set", FX_SID_NEXT, "node", "a")
    taker = {"CLAUDE_CODE_SESSION_ID": FX_SID_NEXT}
    early = read_lease_word(w.b)
    set_lease_aged(w.b, di.FX_BUILD)
    rc, said = w.run_script(w.b, DRIVER, "--lease", "take-over", "build", di.FX_BUILD, **taker)
    w.check("AC9: once it has aged a second node takes the build over", (early, rc) == (di.LEASE_LIVE, 0), (early, rc, said))
    write_core_plant(w, sha, "GREEN")
    given = write_unit_lease(w, "TOOL-fixture-1", di.LEASE_HANDED)
    stood = w.read_ref(given)
    end = check_closed_walk(w, w.b, sha, w.read_ref(di.FX_MAIN), **taker)
    refs = run_fixture_git(w.hub, "for-each-ref", "--format=%(refname)", di.LANDING_NS).split()
    w.check("DEPL-dShippedRelease-161: a unit lease given back before the landing, which nothing ends, held no close", w.read_ref(given) ==
            stood and di.check_unleased(di.FX_BUILD, sha, w.b) == (True, "unleased"), given)
    w.check("DEPL-dShippedRelease-95 AC2: a landing that tombstoned says no hand-over", read_record(w, w.b, sha)[2][-2:] == [
        ("handover-epoch", "-"), ("record-epoch", "1")], sha[:8])
    w.check("AC5: and raises no landing record of its own", refs == ["%s/%s" % (di.LANDING_NS, sha)], refs)
    rc, said = w.run_script(w.b, DRIVER, "--deploy", "run", di.FX_BUILD, sha, **taker)
    mail = run_fixture_git(w.hub, "for-each-ref", "--format=%(refname)", "refs/gov/mail/%s/" % di.FX_BUILD)
    w.check("AC5: a second walk lands nothing, posts nothing and writes no lease", rc == 0 and end == (w.read_ref(di.FX_MAIN),
            w.read_ref(lease)) and not mail and "unlease — %s · already closed" % di.FX_BUILD in said, (rc, mail, said[-900:]))
    rc, said = w.run_script(w.a, DRIVER, "--lease", "flush")
    w.check("AC8: a claim queued before the close lands nothing when it is replayed", queued[0] == 0 and "queued" in queued[1]
            and "yield" in said and w.read_ref(lease) == end[1], (queued, rc, said))
    rc, said = w.run_script(w.a, DRIVER, "--lease", "acquire", "build", di.FX_BUILD)
    pruned = w.run_script(w.a, DRIVER, "--lease", "prune", "build", di.FX_BUILD)
    w.check("AC8 and DEPL-dShippedRelease-69 AC3: nobody takes the closed build again, and its tombstone is never pruned", (rc, pruned[0]) == (1, 1) and
            "refused — tombstone" in said and w.read_ref(lease) == end[1] != "", (said, pruned))


def read_core_wait(w):
    """The keys of the one wait the fixture build holds on its core verdict, {} where the hub holds none."""
    refs = run_fixture_git(w.hub, "for-each-ref", "--format=%(contents:body)", "refs/gov/waits/%s/" % di.FX_BUILD)
    return dict(ln.split(": ", 1) for ln in refs.splitlines() if ": " in ln)


def check_engine_close(w):
    """DEPL-dShippedRelease-4 AC10, AC11 and AC13 and DEPL-dShippedRelease-56 AC1 and AC2 over one red landing under
    `primary`: the walk while its bar runs and again on the red, what `--landed` leaves, each term holding the close, the wait
    of a filed red woken and past its deadline, then the transition recorded, and a late close refused and held
    (DEPL-dShippedRelease-68)."""
    write_main_commit(w, di.render_fixture_specs(di.FX_BUILD, ["CLOSED"]), "specs")
    write_item_holder(w)
    red = write_core_landing(w, "red", record=False)
    write_bar_start(w.a, red)
    rc, said = run_deploy(w, w.a, "run", di.FX_BUILD, red)
    got = read_record(w, w.b, red)
    w.check("DEPL-dShippedRelease-56 AC1: the walk held on a running bar exits 3, and the landing's record reads pending", rc == 3
            and said.endswith("deploy — item.deploy.core · held · exit 3\n") and got[0] == 0 and
            dict(got[2])["core"] == "pending", (rc, said, got))
    carried = di.CARRIES.fullmatch(dict(got[2]).get("carries", ""))
    w.check("DEPL-dShippedRelease-78 AC8: and says what it carried, set by the walk", carried and carried[2] == red, got)
    rc, said = w.run_script(w.a, DRIVER, "--landed", di.FX_BUILD)
    w.check("AC13: under primary --landed leaves the lease live too, and names the walk", rc == 0 and "phase LANDED" in said and
            read_lease_word(w.a) == di.LEASE_LIVE and "next: --deploy run %s %s" % (di.FX_BUILD, red) in said, (rc, said[-500:]))
    run_fixture_git(w.a, "checkout", "-q", "-f", "HEAD", "--", ".")
    terms, head = ("check_unleased", "check_released", "check_core_settled", "check_landing_review"), read_git(w.a, "rev-parse", "HEAD")[1]

    def run_close(held):
        planted = {name: (lambda *_args, name=name: (held[name], "planted")) for name in held}
        with mock.patch.multiple(di, **planted):
            return w.run_verb(w.a, "close", di.FX_BUILD, red)
    for term in terms:
        rc, said = run_close({name: name != term for name in terms})
        w.check("AC10: %s false holds the close, named, nothing recorded" % term, rc == 3 and "close — %s · held · %s · planted" % (
            di.FX_BUILD, term) in said and read_git(w.a, "rev-parse", "HEAD")[1] == head, (rc, said))
    write_core_plant(w, red, "RED", "pushed")
    rc, said = run_close(dict.fromkeys(terms[:2], True))
    w.check("AC10: a red nobody filed holds it", rc == 3 and "check_core_settled · unfiled" in said and not read_core_wait(w), said)
    rc = di.run_deploy_items(di.FX_BUILD, red, w.a, before="item.deploy.distill", after=di.LAND_ITEM)
    refs = run_fixture_git(w.hub, "for-each-ref", "--format=%(refname)", di.LANDING_NS).split()
    w.check("DEPL-dShippedRelease-56 AC2: run again on the red the walk copies it and its patch key to that one record", (rc, refs,
            read_core_fields(w, red)) == (0, ["%s/%s" % (di.LANDING_NS, red)], ("red", di.derive_red_key(red))), (rc, refs))
    rc, said = run_deploy(w, w.a, "close", di.FX_BUILD, red)
    w.check("AC10: a live lease holds it", rc == 3 and "check_unleased · %s live" % di.FX_BUILD in said, (rc, said))
    w.write_lease(di.FX_BUILD, "landed")
    rc, said = run_deploy(w, w.a, "close", di.FX_BUILD, red)
    first = read_core_wait(w)
    w.check("AC10 and AC11: a filed red not yet green holds it, on a wait for every core verdict", rc == 3 and
            "check_core_settled · filed %s" % di.derive_red_key(red) in said and (first.get("state"), first.get("on"),
            first.get("record")) == ("open", "refs/gov/core-verdict/", red), (rc, said, first))

    def run_sweep(verdict=None):
        if verdict:
            w.write_hub_commit("refs/gov/core-verdict/%s" % (verdict * 40), "another landing's verdict\n")
        rc, said = di.run_runtime_verb(w.a, "waits.py", "sweep")
        print("\n".join(said))
        return rc, "\n".join(said), read_core_wait(w)
    rc, said, again = run_sweep("2")
    w.check("AC11: a verdict wakes it, the close is asked again, and it waits on with the seconds that were left", rc == 0 and
            "wait — woken" in said and "held · check_core_settled" in said and again.get("state") == "open" and
            0 < int(again.get("deadline-seconds", 0)) < int(first["deadline-seconds"]), (rc, said, again))
    write_main_commit(w, {".governance/policy.toml": "[flow]\nwait-ceiling = 0\n"})
    late = run_sweep("3")[2]
    time.sleep(2)
    raised = [run_sweep() for _ in (1, 2)]
    items = di.read_build_items(di.WAIT_ITEM, di.FX_BUILD, w.a)
    w.check("AC11: past the deadline it raises one owner item, by however many sweeps", late.get("deadline-seconds") == "0" and
            raised[0][2].get("state") == "raised" and len(items) == 1 and "raised 0" in raised[1][1], (late, raised, items))
    rc, said = run_deploy(w, w.a, "close", di.FX_BUILD, red)
    w.check("AC11: and asked again no wait is declared over it, the owner's item holding no mailbox open", rc == 3 and
            "the owner holds it" in said and read_core_wait(w).get("state") == "raised", (rc, said))
    w.run_script(w.a, DRIVER, "--close", di.FX_BUILD)
    run_fixture_git(w.a, "checkout", "-q", "-f", "HEAD", "--", ".")
    w.check("AC10: the driver's --close records no transition of this item", di.read_close_commit(
        di.FX_BUILD, red, "HEAD", w.a) is None, read_git(w.a, "log", "-1", "--format=%s")[1])
    rc, said = run_close(dict.fromkeys(terms, True))
    w.check("DEPL-dShippedRelease-68 S3: with every term true the close owes its transition and writes nothing in this tree",
            (rc, said, read_git(w.a, "rev-parse", "HEAD")[1]) == (0, "late-records — %s · %s\n" % (di.FX_BUILD, di.LEASE_OVER), head),
            (rc, said))
    rc, said = w.run_verb(w.a, "landing-records", di.FX_BUILD, red, "--closing", "--release-outcome", "verified")
    line = read_git(w.a, "log", "-1", "--format=%(trailers:key=Gov-Transition,valueonly)")[1]
    w.check("AC10: asked for it, the driver's verb records row T3, the release's outcome a field of it", rc == 0 and line.startswith(
        "deploying -> landed · build=%s · item=%s · sha=%s" % (di.FX_BUILD, di.CLOSE_ITEM, red[:8])) and
        "release-outcome=verified" in line, (rc, said, line))
    made, subject = read_git(w.a, "log", "-1", "--format=%H %s")[1].split(" ", 1)
    w.check("DEPL-dShippedRelease-59 S1: that commit's subject is the one a records landing takes for the build's move",
            subject.startswith(di.MOVE_SUBJECT % di.FX_BUILD), subject)
    rc, said = w.run_verb(w.a, "landing-records", di.FX_BUILD, red, "--closing")
    w.check("AC10: and once", rc == 0 and "stands at %s" % made[:8] in said and read_git(w.a, "rev-parse", "HEAD")[1] == made, said)
    check_late_held(w, red)


def write_carried_landing(w):
    """Three commits and a merge among them landed on main by a merge the lander prepares, the outcome record left in the clone `a`
    -> `(the tip before, the landed commit, the three)`."""
    prior, own = w.read_ref(di.FX_MAIN), "memory/builds/%s/%%s.txt" % di.FX_BUILD
    run_fixture_git(w.a, "checkout", "-q", "-B", "side", FIXTURE_REMOTE + "/main")
    three = [di.write_fixture_commit(w.a, {own % "side": "the side branch\n"}, "TOOL-%s-1: on a branch of its own" % di.FX_BUILD)]
    run_fixture_git(w.a, "checkout", "-q", "-B", "branch/%s-run" % di.FX_BUILD, FIXTURE_REMOTE + "/main")
    three += [di.write_fixture_commit(w.a, {own % n: n + "\n"}, "TOOL-%s-1: %s" % (di.FX_BUILD, n)) for n in ("one", "two")]
    run_fixture_git(w.a, "merge", "-q", "--no-ff", "-m", "merge the side branch", "side")
    run_fixture_git(w.a, "checkout", "-q", "-B", "landing", FIXTURE_REMOTE + "/main")
    run_fixture_git(w.a, "merge", "-q", "--no-ff", "-m", "merge: %s — land onto %s/main at %s" % (di.FX_BUILD, FIXTURE_REMOTE, prior[:8]),
                    "branch/%s-run" % di.FX_BUILD)
    sha = read_git(w.a, "rev-parse", "HEAD")[1]
    run_fixture_git(w.a, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    write_outcome_plant(w, sha, prior)
    return prior, sha, set(three)


def write_outcome_plant(w, sha, prior):
    """The outcome record a gated landing of `sha` onto `prior` leaves in the clone `a`."""
    write_fixture_files(di.resolve_outcome_path(sha, w.a).parent, {
        sha: "class: landed-gated\nlanding_prior_tip: %s\nallow: %s\nrun: plant\nbar: default\n" % (prior, sha)})


def check_landing_carries(w):
    """DEPL-dShippedRelease-27 AC1, AC3, AC4 and the second node of AC2: one landing of three commits and a merge, what it carried
    worked out by a clone that did not land it and then by the one that did, its native id, and its publication."""
    prior, sha, three = write_carried_landing(w)
    ref, rng = write_landing_plant(w, sha), "%s..%s" % (prior, sha)
    printer = "memory-tree", "record_causes.py", "--print-landing-ids"
    unread = [di.run_kit_verb(clone, *printer) for clone in (w.a, w.b)]
    w.check("AC3: a clone that read no landing prints no id, exit 3", unread == [(3, ["exit 3"])] * 2, unread)
    read_record(w, w.b, sha)
    at = w.read_ref(ref)
    rc, said = w.run_verb(w.b, "landing-carries", sha, "--at", at)
    w.check("AC2 carries-second-node: with no outcome record the range is the graph's, and its value ends on that", (rc, said) == (
        0, "%s · 3 commit(s) · %s\n" % (rng, di.PRIOR_DERIVED)), (rc, said))
    rc, said = run_deploy(w, w.a, "carries", sha)
    got = dict(read_record(w, w.b, sha)[2])["carries"]
    w.check("AC1 carries-merges: the driver sets the range the landing moved, its merges in no count", rc == 0 and got == rng + " · 3 commit(s)"
            and said.endswith("carries set\ncarries: %s\n" % got), (rc, said, got))
    w.check("AC1: the one reader answers those three, where the range from the default branch is empty", set(di.read_landing_carries(
        sha, w.b)) == three and not read_git(w.b, "rev-list", FIXTURE_REMOTE + "/main..HEAD")[1], sorted(three))
    rc, said = w.run_verb(w.b, "landing-carries", sha, "--at", w.read_ref(ref))
    w.check("a node whose range is derived leaves the recorded one", (rc, said) == (0, got + "\n"), (rc, said))
    forged = []
    for text in ("-", got.replace("3 commit", "9 commit"), "%s..%s · 0 commit(s)" % (sha, prior)):
        write_landing_plant(w, sha, carries=text)
        try:
            forged.append(di.read_landing_carries(sha, w.b))
        except ValueError as e:
            forged.append(str(e).split(": ")[0].split(" holds ")[0])
    w.check("a field that is unset, miscounts or names another landing is refused", forged == ["the record of %s states no range it carried" % (
        sha[:8]), "the range %s..%s" % (prior[:8], sha[:8]), "the record of %s states no range it carried" % sha[:8]], forged)
    write_outcome_plant(w, sha, sha)
    w.check("a landing run again, whose record names its own commit as the tip before it, reads the graph's", di.read_landing_prior(
        sha, w.a) == (prior, True), prior[:8])
    check_landing_class(w, sha, printer)
    check_publication_once(w, sha)
    loose = write_core_landing(w)
    write_landing_plant(w, sha, carries="%s · 3 commit(s)" % rng)
    for commit in (loose, sha):
        read_record(w, w.a, commit)
    for path in (w.a / ".git" / di.OUTCOME_DIR).glob("*"):
        path.unlink()
    with mock.patch.object(di, "derive_landing_merge", lambda *_args: None):   # the line of a repository that only ever fast-forwards
        got = w.run_verb(w.a, "outcome", loose)
        said = w.run_verb(w.a, "landing-carries", loose, "--at", w.read_ref("%s/%s" % (di.LANDING_NS, loose)))
        kept = w.run_verb(w.a, "landing-carries", sha, "--at", w.read_ref(ref))
    w.check("DEPL-dShippedRelease-106 AC6: on a line with no merge a landing keeps its class, and carries says that no range derives",
            got[0] == 0 and "class: landed-ungated\nlanding_prior_tip: -\nprior-source: prior-underived · " in got[1] and
            said == (0, di.CARRIES_UNDERIVED + "\n"), (got, said))
    w.check("DEPL-dShippedRelease-106 S14: and no such answer is written over a range", kept == (0, "%s · 3 commit(s)\n" % rng), kept)


def check_landing_class(w, sha, printer):
    """DEPL-dShippedRelease-27 AC3: the native class, through the playbook kit's own readers of the registry's row."""
    home = di.resolve_kit_dir("playbook", "edge_grammar.py", KIT)
    sys.path.insert(0, str(home))
    import edge_grammar
    row_of, name = edge_grammar.read_native_classes(home / "namespaces.toml", str(w.b)), "landing-" + sha[:12]
    got = di.run_kit_verb(w.b, *printer)
    w.check("AC3 landing-class: a clone that read the landing prints its id", got == (0, [name]), got)
    classes = [edge_grammar.derive_native_class(target, row_of) for target in (name, "landing-zz", "landing-" + sha)]
    members = [edge_grammar.read_native_members(row_of["landing"], clone, {}) for clone in (w.b, w.hub)]
    w.check("AC3: the class takes that id and no other shape, resolves it here and is unarmed where none was read",
            classes == ["landing", None, None] and list(members[0] or ()) == [name] and members[1] is None, (classes, members))


def check_publication_once(w, sha):
    """DEPL-dShippedRelease-27 AC4: one record per commit and address, and no record for an address that holds a credential or for a
    commit that did not land."""
    url = "https://example.invalid/atlas"
    said = [w.run_verb(w.a, "publish", sha[:12], url) for _ in (1, 2)]
    refs = run_fixture_git(w.hub, "for-each-ref", "--format=%(refname)", "refs/gov/release/%s/" % sha).split()
    text = read_git(w.hub, "log", "-1", "--format=%B", refs[0])[1] if refs else ""
    w.check("AC4 publication: a second publish of one pair writes nothing", said == [(0, "publish — recorded · %s · %s\n" % (sha[:8], url)), (
        0, "publish — already recorded · %s · %s\n" % (sha[:8], url))] and len(refs) == 1 and "environment: artifact:%s\n" % url in text and
        "outcome: verified" in text, (said, refs, text))
    loose = di.write_fixture_commit(w.a, {"own.txt": "unpushed\n"}, "unpushed")
    refused = [(sha, "http://example.invalid/atlas", "no https URL"), (sha, "https://u:p@example.invalid/", "a user or a password"),
               (sha, "https://u@example.invalid/", "a user or a password"), (sha, "https://example.invalid/?Access-Token=p4ss", "a credential"),
               (sha, "https://example.invalid/?X-Amz-Signature=p4ss", "a credential"), (sha, "https://example.invalid/#sig=p4ss", "a credential"),
               (sha, "https://example.invalid/a b", "no https URL"), (sha, "https:///atlas", "no https URL"),
               (loose, url, "does not contain it")]
    got = [w.run_verb(w.a, "publish", commit, address) for commit, address, _why in refused]
    w.check("AC4: an address that is no https one or holds a credential, and a commit that did not land, exit 2 and are not repeated",
            all(rc == 2 and why in text and "p4ss" not in text and "u:p" not in text for (rc, text), (_c, _a, why) in zip(got, refused)), got)
    unread, split = "https://user:p4ss@exa\u2100mple.invalid/", io.StringIO()
    got = [w.run_verb(w.a, "publish", *pair) for pair in ((sha, unread), (unread, sha), (unread, unread))]
    with contextlib.redirect_stderr(split), contextlib.suppress(SystemExit):
        w.run_verb(w.a, "publish", sha, *unread.replace("p4ss", "p4 ss").split())
    parts = ("user", "p4", "ss@", "exa", "\u2100", "mple", "invalid/")
    w.check("AC4: an address that does not parse, one typed in the commit's place and one the shell split are refused with no part of "
            "them said", got[0] == (2, "publish — refused · the address does not parse\n") and all(rc == 2 for rc, _text in got) and
            "error: unrecognized arguments\n" in split.getvalue() and not [part for part in parts for text in (
                *(text for _rc, text in got), split.getvalue().split("error: ")[-1]) if part in text], (got, split.getvalue()[-200:]))
    w.check("an address whose parameter only looks near one passes", di.check_publication("https://example.invalid/a?author=x&page=2#design=3") is
            None, url)
    with build_hidden_kit(script="release.py"):
        got = w.run_verb(w.a, "publish", sha, url + "/2")
    w.check("AC4: with no integrations kit it exits 2 naming it", got[0] == 2 and "no integrations kit" in got[1] and len(run_fixture_git(
        w.hub, "for-each-ref", "refs/gov/release/%s/" % sha).splitlines()) == 1, got)


#: The three commits a squash case makes, each with the trailers a session gives it, and what the union of them is, in git's own order,
#: the newest first: a value folded onto a second line whole, `none` left out beside a unit, a key of no table and the filler's own
#: keys left out too.
FX_SQUASHED = ("one\n\nPass: TOOL-fixture-1\nDecided: the first way\n  over the second\nGov-Session: s-one\nCo-Authored-By: Fx <fx@example.invalid>",
               "two\n\nthe body\n\nPass: TOOL-fixture-2\nDecided: a second choice\nGov-Session: s-two\nGov-Act: act-0123456789ab",
               "records: three\n\nPass: none")
FX_UNION = ["Pass: TOOL-fixture-2", "Decided: a second choice", "Pass: TOOL-fixture-1", "Decided: the first way over the second",
            "Gov-Squash: union"]


def write_squash_hook(w):
    """The clone `a`, ready to land, with this repository's own commit hook beside the stub push hook, the policy reader the lander asks,
    the kit and the two scripts that hook reads, and the session the owner's."""
    prefix = KIT.parent.name
    hook = next(d / ".githooks/prepare-commit-msg" for d in KIT.parents if (d / ".githooks/prepare-commit-msg").is_file())
    kits = [di.resolve_kit_dir(home, anchor, KIT) / anchor for home, anchor in (("runtime", "commit_keys.py"), ("policy", "policy.py"))]
    files = {"%s/%s/%s" % (prefix, p.parent.name, p.name): FX_LAUNCH % (str(p.parent), str(p), str(p)) for p in kits}
    for name in ("resolve-python.sh", "refuse-wrong-shell.sh"):
        shared = next(KIT.parent.glob("*/" + name))
        files["%s/%s/%s" % (prefix, shared.parent.name, name)] = shared.read_text(encoding="utf-8")
    write_fixture_files(w.a, {".git/gov/hooks/prepare-commit-msg": hook.read_text(encoding="utf-8"), **files})
    (w.a / ".git/gov/hooks/prepare-commit-msg").chmod(0o755)
    di.run_runtime_verb(w.a, "session_binding.py", "set", di.FX_SID, "owner", "yes")


def write_squash(w, name, *options):
    """Three commits on the branch `name` squashed onto the run branch and committed with git's own message, `options` more words of
    git's own -> `(the commit, its message)`."""
    run_fixture_git(w.a, "checkout", "-q", "-B", name)
    for n, text in enumerate(FX_SQUASHED):
        write_fixture_files(w.a, {"memory/builds/%s/%s-%d.txt" % (di.FX_BUILD, name, n): name + "\n"})
        run_fixture_git(w.a, "add", "-A")
        run_fixture_git(w.a, "-c", "core.hooksPath=/dev/null", "commit", "-q", "-m", text)
    run_fixture_git(w.a, "checkout", "-q", "branch/%s-run" % di.FX_BUILD)
    run_fixture_git(w.a, "merge", "-q", "--squash", name)
    run_fixture_git(w.a, *options, "commit", "-q", "--no-edit")
    return read_git(w.a, "log", "-1", "--format=%H%n%B")[1].split("\n", 1)


def write_squash_policy(w, value):
    """`commits.squash` set to `value` on the hub's main, and the clone `a` told."""
    return write_main_commit(w, {".governance/policy.toml": '[commits]\nsquash = "%s"\n' % value})


def check_landing_squash(w):
    """DEPL-dShippedRelease-27 AC5, AC6, AC7, AC8 and AC13, and the branch of AC2 that carries nothing foreign: a squash committed under the
    hook, refused by both landings under `refuse` and landed under the default, one the hook never saw, and one a host made."""
    w.write_lander_clone(w.a, di.FX_BUILD)
    write_squash_hook(w)
    write_squash_policy(w, "re-emit-union")
    made, message = write_squash(w, "kept")
    trailers = read_git(w.a, "log", "-1", "--format=%(trailers:only,unfold)")[1].splitlines()
    w.check("AC5 squash-reemit: the squash carries each trailer its commits had, once, and the mark last", trailers == FX_UNION and
            di.SQUASH_LINE in message, (made[:8], trailers))
    w.check("AC13 squash-filler: in the owner's session the squash carries no line of the filler's", "\nGov-Session:" not in message and
            "    Gov-Session: s-one" in message, message[-300:])
    run_fixture_git(w.a, "commit", "-q", "--allow-empty", "-m", "TOOL-%s-1: x" % di.FX_BUILD)
    plain = read_git(w.a, "log", "-1", "--format=%B")[1]
    w.check("AC13: a plain commit of the same session still does", plain == "TOOL-%s-1: x\n\nGov-Session: %s" % (di.FX_BUILD, di.FX_SID), plain)
    hook = (w.a / ".git/gov/hooks/prepare-commit-msg").read_text(encoding="utf-8")
    head = [ln for ln in hook.partition("\nset -u")[0].splitlines() if "squash" in ln]
    w.check("AC13: the hook's head comment names both arms on one line", any("the filler" in ln and "the squash arm" in ln for ln in head), head)
    refused = write_squash_policy(w, di.REFUSE_SQUASH)
    w.run_push_main(w.a, "--prepare", "--slug", di.FX_BUILD)
    carried = w.run_push_main(w.a, "--carry", "--slug", di.FX_BUILD)
    rc, said = w.run_push_main(w.a, "--land", "--slug", di.FX_BUILD)
    w.check("AC6 squash-refuse: --land refuses it before the push, though it carries the union", rc == 1 and w.read_ref(di.FX_MAIN) == refused and
            " · refused · 1 commit(s) · %s\n" % made[:8] in said and "REFUSING — commits.squash is refuse" in said and
            "gating + pushing" not in said, (rc, said[-500:]))
    run_fixture_git(w.a, "checkout", "-q", "-B", "main", "HEAD")
    rc, said = w.run_push_main(w.a, "--slug", di.FX_BUILD)
    w.check("AC6: and so does the attended landing", rc == 1 and w.read_ref(di.FX_MAIN) == refused and
            "REFUSING — commits.squash is refuse" in said and "gating + pushing" not in said, (rc, said[-500:]))
    run_fixture_git(w.a, "checkout", "-q", "branch/%s-run" % di.FX_BUILD)
    run_fixture_git(w.a, "branch", "-q", "-f", "main", refused)
    stood = [read_git(w.a, "rev-parse", "HEAD")[1], write_squash(w, "unread")[1]]
    w.check("AC5: under another value the hook leaves git's message as it is", "Gov-Squash" not in stood[1] and "\nPass:" not in stood[1], stood[1][-200:])
    run_fixture_git(w.a, "reset", "-q", "--hard", stood[0])
    prior = write_squash_policy(w, "re-emit-union")
    w.run_push_main(w.a, "--prepare", "--slug", di.FX_BUILD)
    rc, said = w.run_push_main(w.a, "--land", "--slug", di.FX_BUILD)
    sha = w.read_ref(di.FX_MAIN)
    w.check("AC5: under the default it lands", rc == 0 and sha == read_git(w.a, "rev-parse", "HEAD")[1] and " · kept · 1 commit(s)" in said, (
        rc, said[-300:]))
    got = di.derive_landing_carries(sha, w.a)
    count = len(read_git(w.a, "rev-list", "--no-merges", "%s..%s" % (prior, sha))[1].split())
    w.check("AC2 carries-carry-set and AC5: with nothing foreign in its carry set the landing still names its commits, and no loss",
            "FOREIGN" not in carried[1] and "carry " not in carried[1] and got == "%s..%s · %d commit(s)" % (prior, sha, count) and count > 1,
            (carried, got))
    write_landing_plant(w, sha)
    check_squash_loss(w, sha)


def check_squash_loss(w, landed):
    """DEPL-dShippedRelease-27 AC7 and AC8, past the landing of `landed`, which has a record: one commit a host's button left on main, then a
    landing of a squash the hook never saw, read under each value of the key."""
    run_fixture_git(w.b, "fetch", "-q", FIXTURE_REMOTE)
    hosted = write_main_commit(w, {"hosted.txt": "a button\n"}, "a squash a host made (#7)")
    run_fixture_git(w.a, "checkout", "-q", "-B", "branch/%s-run" % di.FX_BUILD, FIXTURE_REMOTE + "/main")
    lost = write_squash(w, "lost", "-c", "core.hooksPath=/dev/null")[0]
    run_fixture_git(w.a, "push", "-q", "--no-verify", FIXTURE_REMOTE, "HEAD:main")
    write_outcome_plant(w, lost, hosted)
    for mode, rc_of, loss in (("re-emit-union", 0, "lossy"), (di.ACCEPT_LOSS, 0, "lossy"), (di.REFUSE_SQUASH, 1, "refused")):
        rc, said = w.run_verb(w.a, "check-squash", hosted, lost, "--mode", mode)
        with mock.patch.object(di, "read_policy_value", lambda _key, _root, mode=mode: mode):
            got = di.derive_landing_carries(lost, w.a)
        w.check("AC7 squash-accept, squash-unmarked and AC8 squash-hosted: under %s the record names the loss and the commit no landing names" % mode,
                (rc, said) == (rc_of, "squash — %s · %s · 1 commit(s) · %s\n" % (lost[:8], loss, lost[:8])) and got ==
                "%s..%s · 1 commit(s) · squash: lossy · 1 commit(s) · outside: 1 commit(s)" % (hosted, lost), (rc, said, got))
    marked = di.derive_squash_commits("%s^..%s" % (landed, landed), w.a)
    w.check("AC7: where the loss is accepted a squash with the union is lossy too, and by the default none is", [union for _s, union in marked] ==
            [True] and [len(di.derive_squash_loss(marked, mode)) for mode in di.SQUASH_MODES] == [0, 0, 1], marked)
    w.check("a message that is not git's own squash owes nothing", di.derive_squash_union("x\n\n    Pass: TOOL-fixture-1\n") == [], "no lines")
    for ref in run_fixture_git(w.hub, "for-each-ref", "--format=%(refname)", di.LANDING_NS).split():
        run_fixture_git(w.hub, "update-ref", "-d", ref)
    w.check("with no landing on record nothing says where the last one was, so no commit is counted", di.derive_outside_commits(hosted, w.a) == [],
            hosted[:8])


# ------------------------------------------------------------------------------- the wait for a release
def set_release_policy(w, *lines, closes=di.AFTER_RELEASE, environments=("staging",)):
    """The policy file landed on main: `build.closes`, the listed `environments`, then `lines`."""
    write_main_commit(w, {".governance/policy.toml": "\n".join(["build.closes = %s" % json.dumps(closes), "release.environments = %s" % (
        json.dumps(list(environments))), *lines]) + "\n"})


def write_exit_plant(w, sha, outcome, environment="staging"):
    """The end of the release of `sha` on the hub, as the integrations kit's release program renders one -> its commit."""
    return w.write_hub_commit("refs/gov/%s/%s" % (di.EXIT_NS, sha), di.render_record_body(di.EXIT_HEAD, di.RELEASE_EXIT_FIELDS, {
        "sha": sha, "outcome": outcome, "environment": environment, "release-id": "0" * 40}))


def read_hold_waits(w, sha):
    """`{kind: keys}` of the waits the hold of the landed `sha` has on the hub."""
    waits = {}
    for body in run_fixture_git(w.hub, "for-each-ref", "--format=%(contents:body)%00", "refs/gov/waits/%s/" % di.FX_BUILD).split("\0"):
        keys = dict(ln.split(": ", 1) for ln in body.splitlines() if ": " in ln)
        if keys.get("record") == sha:
            waits[keys["kind"]] = keys
    return waits


def read_hold_word(w, sha):
    """`(the state of the wait on the release, that of the wait on an answer)`, '' for one never declared."""
    waits = read_hold_waits(w, sha)
    return tuple(waits.get(kind, {}).get("state", "") for kind in (di.RELEASE_WAIT, di.HOLD_WAIT))


def set_feed_age(clone, ref, minutes):
    """Every sighting the change feed of `clone` holds of `ref` moved to `minutes` ago, or dropped where that is None."""
    feed, kept = clone / ".git/gov-feed.log", []
    stamp = minutes is not None and time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 60 * minutes))
    for ln in feed.read_text(encoding="utf-8").splitlines(keepends=True):
        if "\t%s\t" % ref in ln:
            if not stamp:
                continue
            ln = re.sub(r"\d{4}-\d\d-\d\dT[\d:]+Z", stamp, ln)
        kept.append(ln)
    feed.write_text("".join(kept), encoding="utf-8", newline="\n")


def run_hold_sweep(w, walked, ends=0, **planted):
    """`(exit, output)` of the runtime kit's sweep over the clone `a`, in this process: the loop kit's program it runs is this
    module, `planted` over it, the walk of a hold that ended noted in `walked` and answering `ends`."""
    home = di.resolve_kit_dir("runtime", "waits.py", KIT)
    if str(home) not in sys.path:
        sys.path.insert(0, str(home))
    import owner_items
    import waits
    said, here = io.StringIO(), os.getcwd()

    def run_loop_verb(home, anchor, argv, repo, stdin_text=None, timeout=60):
        if (home, anchor) != ("loop", "deploy_items.py"):
            return held(home, anchor, argv, repo, stdin_text, timeout)
        got = io.StringIO()
        with contextlib.redirect_stdout(got), mock.patch.multiple(di, **{"run_deploy_items": lambda *_args, **ends_at: walked.append(
                ends_at) or ends, **planted}):
            return di.main([*argv, "--root", str(repo)]), got.getvalue(), ""
    held = owner_items.run_kit_verb
    try:
        os.chdir(w.a)
        with mock.patch.object(owner_items, "run_kit_verb", run_loop_verb), contextlib.redirect_stdout(said):
            rc = waits.sweep_waits(str(w.a))
    finally:
        os.chdir(here)
    print(said.getvalue(), end="", flush=True)
    return rc, said.getvalue()


def write_owner_answer(w, item, option):
    """The owner's `option` on `item`, posted by the runtime kit's own `answer` past a planted terminal proof."""
    return di.run_fixture_answer(w.a, item, option)


class NodeDied(BaseException):
    """What a planted death of the node raises, past every handler of a refusal."""


def run_node_death(*_args, **_named):
    raise NodeDied


def check_release_hold(w):
    """DEPL-dShippedRelease-5 AC1, AC2, AC3, AC5 and AC11 over one landing whose record is planted: what `build.closes` asks for,
    the clock, the ceiling and the one item it raises whatever node dies on the way, and a landed build's item past its deadline.
    An answer and the end of a release are `check_release_answers`', and the walk to the close `check_release_walk`'s."""
    write_item_holder(w)
    sha = write_landed_commit(w)
    ref = "%s/%s" % (di.LANDING_NS, sha)
    for closes in ("at-landing-maintain-owns", "at-landing", di.AFTER_RELEASE):
        set_release_policy(w, "build.release-ceiling = 1", closes=closes)
        rc, said = w.run_verb(w.a, "landing-body", di.FX_BUILD, sha)
        write_landing_plant(w, sha, closes=di.parse_landing_body(said.partition("\n")[2])["closes"])
        rc, said = (run_deploy(w, w.a, "released", di.FX_BUILD, sha) if closes == di.AFTER_RELEASE else
                    w.run_verb(w.a, "released", di.FX_BUILD, sha))
        waited = read_hold_word(w, sha)
        if closes != di.AFTER_RELEASE:
            w.check("AC1: under %s it passes on the record's own value and declares no wait" % closes, (rc, said, waited) == (
                0, "released — %s · pass · %s\n" % (sha[:8], closes), ("", "")), (rc, said, waited))
    w.check("AC1: under the third value it declares the wait, and the close alone is held", rc == 0 and waited == ("open", "") and
            "wait — deploy.released · %s" % sha in said and "released — waiting · close held · %s" % sha[:8] in said, (rc, said, waited))
    for environments, missing, want in (((), "refuse", 2), ((), "fallback-reported", 0)):
        set_release_policy(w, 'policy-file.on-missing-expansion = "%s"' % missing, environments=environments)
        rc, said = w.run_verb(w.a, "released", di.FX_BUILD, sha)
        held, why = di.check_released(di.FX_BUILD, sha, w.a)
        w.check("AC2: with no environment listed %s says so and the close reads it alike" % missing, rc == want and
                "policy-file.on-missing-expansion: %s" % missing in said and "release.environments lists none" in said and
                ("pass" in said) == held == (want == 0) and missing in why, (rc, said, held, why))
    got = (di.resolve_kit_dir("integrations", di.RELEASE_SCRIPT, KIT) / di.RELEASE_SCRIPT).read_text(encoding="utf-8")
    w.check("S5: the end of a release is read by the fields its writer writes", "RELEASE_EXIT_FIELDS = %s" % json.dumps(
        di.RELEASE_EXIT_FIELDS).replace("[", "(").replace("]", ")") in got and '"%s"' % di.EXIT_HEAD in got, di.RELEASE_EXIT_FIELDS)

    set_release_policy(w, "build.release-ceiling = 1", "run.owner-deadline = 48")
    set_feed_age(w.a, ref, 40)
    left = [di.derive_release_clock(di.FX_BUILD, sha, w.a)]
    set_feed_age(w.a, ref, None)
    left.append(di.derive_release_clock(di.FX_BUILD, sha, w.a))
    set_feed_age(w.a, ref, 40)
    di.set_waits_closed(di.FX_BUILD, sha, w.a, di.RELEASE_WAIT)
    w.run_verb(w.a, "released", di.FX_BUILD, sha)
    declared = int(read_hold_waits(w, sha)[di.RELEASE_WAIT]["deadline-seconds"])
    w.check("AC5: 40 minutes after the landing was first seen a wait is declared for the 20 left of the hour, and one nobody saw "
            "counts nothing", all(1140 <= n <= 1200 for n in (left[0], declared)) and 3540 <= left[1] <= 3600, (left, declared))

    # The ceiling, with a node that dies at each step on from it: before the item, after it, and before the wait it leaves behind.
    w.write_lease(di.FX_BUILD, "landed")
    set_release_policy(w, "build.release-ceiling = 0")
    di.set_waits_closed(di.FX_BUILD, sha, w.a, di.RELEASE_WAIT)
    rc, said = w.run_verb(w.a, "released-wake", di.FX_BUILD, sha)
    w.check("S5: a wake that finds nothing new declares the wait again", rc == 0 and read_hold_word(w, sha) == ("open", ""), said)
    walked, seen = [], []
    for dies in ("run_release_hold", "write_release_wait", "set_waits_closed", None):
        try:
            run_hold_sweep(w, walked, **({dies: run_node_death} if dies else {}))
        except NodeDied:
            pass
        seen.append((read_hold_word(w, sha), di.read_build_items(di.HOLD_ITEM, di.FX_BUILD, w.a)))
    items = [found for _word, found in seen]
    w.check("AC3: the sweep that raises the wait dies before the item and leaves the wait raised", seen[0] == (("raised", ""), []), seen)
    w.check("AC3: the next one raises the item and dies before its wait, and each one after it meets that same item", len(items[1]) == 1
            and items[1] == items[2] == items[3], items)
    w.check("AC3: the last leaves the wait on the answer open and the ceiling's own closed", [word for word, _found in seen[1:]] == [
        ("raised", ""), ("raised", "open"), ("closed", "open")], seen)
    rc, said = w.run_verb(w.a, "release-hold", di.FX_BUILD, sha)
    rows = [r for r in di.read_mail_table("project", w.a, "--open") if " %s " % di.HOLD_ITEM in r["subject"]]
    w.check("AC3: a second pass of the ceiling while it is open says so and adds none", rc == 0 and "owner item — already open" in said
            and len(rows) == 1 and rows[0]["subject"].split()[-1] == "%s-1" % sha[:12], (rc, said, rows))
    rc, said = di.run_runtime_verb(w.a, "owner_items.py", "raise", di.HOLD_ITEM, di.FX_BUILD, "--option", *di.HOLD_OPTIONS,
                                   "--recommend", di.KEEP_WAITING, "--key", "%s-1" % sha[:12])
    w.check("S6: the mailbox knows that key for its duplicate, for two nodes that raise at once", rc == 0 and
            said[-1].startswith("owner item — already open"), said)

    write_owner_answer(w, items[3][0][0], di.CLOSE_ANYWAY)
    rc, said = w.run_verb(w.a, "released", di.FX_BUILD, sha)
    w.check("S5: the owner's word to close without a release ends the hold, and the close reads it", (rc, di.check_released(
        di.FX_BUILD, sha, w.a), read_hold_word(w, sha)) == (0, (True, di.CLOSE_ANYWAY), ("closed", "closed")) and
        "released — %s · pass · %s" % (sha[:8], di.CLOSE_ANYWAY) in said, (rc, said))
    check_landed_park(w)


def check_release_answers(w):
    """DEPL-dShippedRelease-5 AC6 and AC7 over one landing whose record is planted and whose build is over: a release that ended
    unverified asks the owner, whose answer is counted once and starts the clock again, and the end of a release is the answer
    only where that release carried the landed commit."""
    write_item_holder(w)
    old, sha = w.read_ref(di.FX_MAIN), write_landed_commit(w)
    chain, walked = "refs/gov/%s/%s/%s" % (di.HOLD_NS, di.FX_BUILD, sha), []
    write_landing_plant(w, sha, closes=di.AFTER_RELEASE)
    set_release_policy(w, "build.release-ceiling = 1")
    w.write_lease(di.FX_BUILD, "landed")
    ended = write_exit_plant(w, sha, "held")
    rc, said = w.run_verb(w.a, "released-wake", di.FX_BUILD, sha)
    items = di.read_build_items(di.HOLD_ITEM, di.FX_BUILD, w.a)
    w.check("AC7: a release of this commit that ended held asks the owner, and no wait on a release stands beside that", rc == 0 and
            len(items) == 1 and "owner item — release-hold · %s" % di.FX_BUILD in said and read_hold_word(w, sha) == ("", "open"),
            (rc, said, items))
    write_owner_answer(w, items[0][0], di.KEEP_WAITING)
    rc, said = run_hold_sweep(w, walked)
    answers, waits = di.read_hold_answers(di.FX_BUILD, sha, w.a), read_hold_waits(w, sha)
    w.check("AC6: the owner's answer, mail to the project, wakes the build and is written down with the end it was given over", [
        (a["answer"], a["by"], a["exit-id"]) for a in answers] == [(di.KEEP_WAITING, "item %s" % items[0][0], ended)] and
        "wait — woken · %s" % di.HOLD_WAIT in said, (answers, said))
    w.check("S3 and S5: it starts the clock again, and nobody is asked twice about the one end", (waits[di.RELEASE_WAIT]["state"],
            waits[di.HOLD_WAIT]["state"]) == ("open", "closed") and 3540 <= int(waits[di.RELEASE_WAIT]["deadline-seconds"]) <= 3600 and
            len(di.read_build_items(di.HOLD_ITEM, di.FX_BUILD, w.a)) == 1, (waits, said))
    di.write_hold_answer(di.FX_BUILD, sha, di.KEEP_WAITING, [], "a node that lost", w.a)
    di.write_hold_answer(di.FX_BUILD, sha, di.KEEP_WAITING, answers, "planted", w.a)
    write_exit_plant(w, old, di.VERIFIED)
    rc, said = run_hold_sweep(w, walked)
    waits = read_hold_waits(w, sha)[di.RELEASE_WAIT]
    w.check("AC7: the end of another commit's release wakes the build, ends nothing and is waited past", "wait — woken" in said and
            waits["state"] == "open" and not walked and 3500 <= int(waits["deadline-seconds"]) <= 3600, (said, waits, walked))
    for mail in run_fixture_git(w.hub, "for-each-ref", "--format=%(refname)", "refs/gov/mail/").split():
        run_fixture_git(w.hub, "update-ref", "-d", mail)
    rc, count = w.run_verb(w.a, "measure-keep-waiting", di.FX_BUILD, sha)
    w.check("AC6: two answers read 2, one a slower node wrote again left out, past a wait declared again and with every mail ref gone",
            (rc, count) == (0, "2\n"), (rc, count))
    later = write_main_commit(w, {"later.txt": "a landing on top\n"}, "later")
    at = write_exit_plant(w, later, di.VERIFIED)
    held = di.check_released(di.FX_BUILD, sha, w.a)
    rc, said = run_hold_sweep(w, walked, ends=3)
    last = di.read_hold_answers(di.FX_BUILD, sha, w.a)[-1]
    w.check("AC7: a verified release of a later commit that holds this one wakes it a second time, is the answer, and walks the build "
            "from past its snapshot", (held, last["answer"], last["exit-id"], last["environment"]) == ((False, di.AFTER_RELEASE),
            di.VERIFIED, at, "staging") and walked == [{"after": di.SNAPSHOT_ITEM}], (held, last, walked, said))
    waits = read_hold_waits(w, sha)[di.RELEASE_WAIT]
    w.check("S5: a close another term holds is asked again an hour on", (waits["state"], waits["deadline-seconds"]) == (
        "open", str(di.CLOSE_AGAIN_S)) and di.check_released(di.FX_BUILD, sha, w.a) == (True, di.VERIFIED), waits)
    write_exit_plant(w, later, "rolled-back")
    rc, said = w.run_verb(w.a, "released", di.FX_BUILD, sha)
    w.check("S5: a hold that ended stays ended, whatever is released after it, and its waits close", (rc, said.partition("\n")[0],
            read_hold_word(w, sha)) == (0, "released — %s · pass · verified" % sha[:8], ("closed", "closed")), (rc, said))
    w.write_hub_commit(chain, "gov-release-hold %s/%s\n\nanswer: verified\n" % (di.FX_BUILD, sha))
    rc, said = w.run_verb(w.a, "released", di.FX_BUILD, sha)
    w.check("S4: a chain that holds what no answer renders ends nothing", rc == 2 and "is no answer" in said, (rc, said))


def check_waiting_limit(w):
    """DEPL-dShippedRelease-30 AC4 over one landing whose record is planted, whose build is over and whose ceiling has always passed:
    its owner answers `keep-waiting` three times. Twice the wait is declared again; the third time the hold is parked, no later
    ceiling asks a fourth time, and only the owner at a terminal, or a release that verifies, ends it."""
    write_item_holder(w)
    sha = write_landed_commit(w)
    chain, walked = "refs/gov/%s/%s/%s" % (di.HOLD_NS, di.FX_BUILD, sha), []
    write_landing_plant(w, sha, closes=di.AFTER_RELEASE)
    set_release_policy(w, "build.release-ceiling = 0", "run.owner-deadline = 48")
    w.write_lease(di.FX_BUILD, "landed")
    w.run_verb(w.a, "released-wake", di.FX_BUILD, sha)
    parked = "released — %s · parked at the third keep-waiting answer\n" % sha[:8]
    for turn in (1, 2, 3):
        run_hold_sweep(w, walked)
        items = di.read_build_items(di.HOLD_ITEM, di.FX_BUILD, w.a)
        write_owner_answer(w, items[-1][0], di.KEEP_WAITING)
        rc, said = run_hold_sweep(w, walked)
        words = [a["answer"] for a in di.read_hold_answers(di.FX_BUILD, sha, w.a)]
        got = (len(items), words, read_hold_word(w, sha), parked in said)
        w.check("AC4: answer %d %s" % (turn, "parks the hold, no wait left open" if turn == 3 else "declares the wait again"), got == (
            turn, [di.KEEP_WAITING] * turn + ([di.PARKED] if turn == 3 else []), ("closed" if turn == 3 else "open", "closed"), turn == 3),
            (rc, got, said))
    at = w.read_ref(chain)
    run_hold_sweep(w, walked)
    rc, said = w.run_verb(w.a, "release-hold", di.FX_BUILD, sha)
    w.check("AC4: past the ceiling, and asked by hand, it stays parked and opens no fourth item", rc == 0 and said == parked and w.read_ref(
        chain) == at and len(di.read_build_items(di.HOLD_ITEM, di.FX_BUILD, w.a)) == 3 and read_hold_word(w, sha) == ("closed", "closed"), (rc, said))
    w.check("and the close says what holds it", di.check_released(di.FX_BUILD, sha, w.a) == (False, "parked at the third keep-waiting answer"),
            di.check_released(di.FX_BUILD, sha, w.a))
    rc, said = run_loop_kit(w.a, "deploy_items.py", "hold-close", di.FX_BUILD, sha)
    w.check("AC4: hold-close with no terminal is refused, nothing written", rc == 2 and "no interactive terminal" in said and
            w.read_ref(chain) == at and not walked, (rc, said))
    import policy_edit
    with mock.patch.object(policy_edit, "check_terminal_proof", lambda: "tty-cli"), mock.patch.object(
            di, "run_deploy_items", lambda *_args, **ends_at: walked.append(ends_at) or 0):
        rc, said = w.run_verb(w.a, "hold-close", di.FX_BUILD, sha)
        last = di.read_hold_answers(di.FX_BUILD, sha, w.a)[-1]
        w.check("S8: the owner's at one ends it, his proof on the record, and walks the build on to its close", (rc, last["answer"], last["by"],
                walked) == (0, di.CLOSE_ANYWAY, "owner at a terminal, tty-cli", [{"after": di.SNAPSHOT_ITEM}]), (rc, last, walked, said))
        run_fixture_git(w.hub, "update-ref", chain, at + "~1")
        rc, said = w.run_verb(w.a, "hold-close", di.FX_BUILD, sha)
        w.check("S8: a hold that is not parked is its owner item's to answer, though its third answer was cut off before the park", rc == 2 and
                "is not parked, its last answer being keep-waiting" in said and w.read_ref(chain) != at, (rc, said))
        rc, said = w.run_verb(w.a, "released", di.FX_BUILD, sha)
        w.check("S8: and the next one to look parks it", rc == 0 and parked in said and di.read_hold_answers(di.FX_BUILD, sha, w.a)[-1][
            "answer"] == di.PARKED, (rc, said))
    write_exit_plant(w, sha, di.VERIFIED)
    with mock.patch.object(di, "check_unleased", lambda *_args: (True, "planted")):
        rc, said = w.run_verb(w.a, "close", di.FX_BUILD, sha)
    w.check("a release that verifies after all still ends a parked hold, at the close, which goes on to its next term", rc == 3 and
            "released — %s · answer: verified" % sha[:8] in said and "held · check_released" not in said, (rc, said))


def check_landed_park(w):
    """DEPL-dShippedRelease-5 AC11: the item of a build whose run is over, past the owner's deadline, is acked and stays the
    owner's to answer, under both values that would park it, where a live run's is parked and its lease released."""
    w.write_lease(di.FX_BUILD)
    w.write_lease(di.FX_TWO)
    di.write_fixture_commit(w.a, {"memory/builds/%s/RUN.md" % di.FX_TWO: di.render_fixture_run(di.FX_TWO, "BUILDING")}, "a live run")
    runs = [w.a / "memory/builds" / slug / "RUN.md" for slug in (di.FX_BUILD, di.FX_TWO)]
    before, lease = runs[0].read_text(encoding="utf-8"), w.read_ref("refs/gov/leases/%s/build" % di.FX_BUILD)
    for n, silence in enumerate(("wait", "remind-then-park")):
        set_release_policy(w, "run.owner-deadline = 0", 'run.on-owner-silence = "%s"' % silence)
        for slug in (di.FX_BUILD, di.FX_TWO)[:2 - n]:
            di.run_runtime_verb(w.a, "owner_items.py", "raise", di.HOLD_ITEM, slug, "--option", *di.HOLD_OPTIONS, "--recommend",
                                di.KEEP_WAITING, "--key", "park-%d" % n)
        said = "\n".join(di.run_runtime_verb(w.a, "owner_items.py", "decide")[1])
        print(said)
        states = {r["from-build"]: r["state"] for r in di.read_mail_table("project", w.a) if r["subject"].endswith(" park-%d" % n)}
        w.check("AC11: under %s a landed build's item is held, acked and never parked" % silence, said.count(
            "park refused: run terminal · deadline ") == 1 and states[di.FX_BUILD] == "acked" and w.read_ref(
                "refs/gov/leases/%s/build" % di.FX_BUILD) == lease, (said, states))
        if not n:
            w.check("AC11: and a live run's is parked as before, its lease released", "owner item — parked · " in said and
                    states[di.FX_TWO] == "acked" and di.read_build_leases(w.a).get(di.FX_TWO) == di.LEASE_HANDED, (said, states))
    after = [p.read_text(encoding="utf-8") for p in runs]
    w.check("AC11: the parked row is on the live run's record alone", [" decision · item " in text for text in after] == [False, True]
            and after[0] == before, after)


def check_release_walk(w):
    """DEPL-dShippedRelease-5 AC7, AC8 and AC9 over one landing, `in-place`: the walk held whole by `whole-close`, its holder gone,
    the build taken over on the other clone and walked under `close-only` to its tombstone, its close held, and then closed by
    the sweep alone once a release verified."""
    whole = {".governance/policy.toml": 'build.closes = "after-release-verifies"\nbuild.release-hold = "whole-close"\n'
                                        'release.environments = ["staging"]\n'}
    write_engine_world(w, "in-place", policy=whole)
    lease = "refs/gov/leases/%s/build" % di.FX_BUILD
    w.write_hub_commit(lease, (di.FX_LEASE % (di.FX_BUILD, di.FX_BUILD, "live")).replace("renews: -", "renews: yes"))   # it ages
    sha = write_closed_run(w)
    run_fixture_git(w.a, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    write_core_plant(w, sha, "GREEN")
    stood = w.read_ref(lease)
    rc, said = run_deploy(w, w.a, "run", di.FX_BUILD, sha)
    w.check("AC8: whole-close stops the walk at the release, the lease live and no snapshot made", rc == 3 and said.endswith(
        "deploy — item.deploy.released · held · exit 3\n") and "released — waiting · whole-close held · %s" % sha[:8] in said and
        w.read_ref(lease) == stood and "item.deploy.snapshot" not in said and dict(read_record(w, w.b, sha)[2]).get("closes") ==
        di.AFTER_RELEASE, (rc, said[-900:]))
    write_main_commit(w, {".governance/policy.toml": whole[".governance/policy.toml"].replace("whole-close", "close-only")})
    run_fixture_git(w.b, "fetch", "-q", FIXTURE_REMOTE)
    w.write_lander_clone(w.b, di.FX_BUILD)
    di.run_runtime_verb(w.b, "session_binding.py", "set", FX_SID_NEXT, "node", "a")
    taker = {"CLAUDE_CODE_SESSION_ID": FX_SID_NEXT}
    word = read_lease_word(w.b)
    set_lease_aged(w.b, di.FX_BUILD)
    taken = w.run_script(w.b, DRIVER, "--lease", "take-over", "build", di.FX_BUILD, **taker)[0]
    rc, said = w.run_script(w.b, DRIVER, "--deploy", "run", di.FX_BUILD, sha, **taker)
    refs = run_fixture_git(w.hub, "for-each-ref", "--format=%(refname)", di.LANDING_NS).split()
    w.check("AC9: the lease reads live until a second node takes it over, which walks the build to its tombstone", (word, taken,
            read_lease_word(w.b), refs) == (di.LEASE_LIVE, 0, di.LEASE_OVER, ["%s/%s" % (di.LANDING_NS, sha)]), (word, taken, refs))
    w.check("AC8: close-only lets it by the release and holds the close alone", rc == 3 and "released — waiting · close held" in said and
            "close — %s · held · check_released · %s" % (di.FX_BUILD, di.AFTER_RELEASE) in said and di.read_close_commit(
                di.FX_BUILD, sha, w.read_ref(di.FX_MAIN), w.b) is None, (rc, said[-1200:]))
    write_exit_plant(w, sha, di.VERIFIED)
    rc, said = di.run_runtime_verb(w.b, "waits.py", "sweep")
    print("\n".join(said))
    run_fixture_git(w.b, "fetch", "-q", FIXTURE_REMOTE)
    at = di.read_close_commit(di.FX_BUILD, sha, w.read_ref(di.FX_MAIN), w.b)
    w.check("AC7 and AC9: a verified release wakes it, and the sweep records and lands the close, the release its outcome", rc == 0 and at
            and "release-outcome=verified" in read_git(w.b, "log", "-1", "--format=%B", at)[1] and read_hold_word(w, sha) == (
                "closed", ""), (rc, at, said[-12:]))


# ------------------------------------------------------------------------------- the closing review's round 1
def check_wake_held(w):
    """H1: a landed build whose red was filed, its lease over, and the patch's verdict green. The sweep's wake runs its close while another
    landing holds the ticket, so the close is held and the wake is not done. The ticket given back, the next sweep runs that close again and
    the build is closed; the one after it has nothing to run."""
    write_engine_world(w, "in-place")
    sha = write_closed_run(w)
    run_fixture_git(w.a, "push", "-q", "--no-verify", FIXTURE_REMOTE, "HEAD:main")
    write_core_plant(w, sha, "RED", "pushed")
    write_landing_plant(w, sha, units="TOOL-%s-1" % di.FX_BUILD, core="red", review=FX_REVIEWED, **{"patch-key": di.derive_red_key(sha)})
    w.write_lease(di.FX_BUILD, "landed")
    di.write_patch_filing(di.FX_BUILD, sha, di.RED_TEXT % sha, w.a)
    rc, said = run_deploy(w, w.a, "close", di.FX_BUILD, sha)
    w.check("H1: a filed red holds the close, on a wait for the next verdict", rc == 3 and "held · check_core_settled · filed" in said and
            read_core_wait(w).get("state") == "open", (rc, said[-600:]))
    write_core_plant(w, sha, "GREEN")
    w.write_ticket("build:" + di.FX_TWO)
    line, swept = "wait — wake · core-settled · %s · %s" % (sha, di.FX_BUILD), []
    for turn in range(3):
        said = di.run_runtime_verb(w.a, "waits.py", "sweep")[1]
        print("\n".join(said))
        swept.append(([ln for ln in said if ln.startswith(line)], bool(di.read_close_commit(di.FX_BUILD, sha, w.read_ref(di.FX_MAIN), w.hub))))
        if turn == 0:
            run_fixture_git(w.hub, "update-ref", "-d", di.FX_TICKET)
    w.check("H1: a close that another landing held is not done, the next sweep lands it, and the one after runs none", swept == [
        ([line + " · not done, so the next sweep runs it again"], False), ([line], True), ([], True)], swept)


def check_answer_unproven(w):
    """H3: what anybody's reply to the owner's item is worth. The driver's plain `--mail answer` takes no decision on one. A reply put
    straight on a mailbox ref, as any push grant can, orders nothing where it lacks one fact of an answer: the proof, the first line,
    an option the item offers, the sender, or, for the silence rule's, the item's default and its deadline. The same reply with each of
    them is the owner's word, so every other one was read as a reply and refused for what it lacks."""
    di.run_runtime_verb(w.a, "session_binding.py", "set", di.FX_SID, "node", "a")
    w.write_queue(di.FX_BUILD)
    asked = w.run_verb(w.a, "admit", "--slug", di.FX_BUILD)
    row = next(r for r in di.read_mail_table("project", w.a) if di.ORDER_ITEM in r["subject"].split())
    item, order = row["id"], di.ORDER_OPTIONS[0]
    utc = re.search(r"^deadline: (\S+)$", read_git(w.a, "log", "-1", "--format=%B", row["commit"])[1], re.M)[1]

    def read_order():
        return di.read_build_items(di.ORDER_ITEM, di.FX_BUILD, w.a)
    write_fixture_files(w.top, {"answer.txt": "owner %s\n" % order})
    rc, said = w.run_script(w.a, DRIVER, "--mail", "answer", "project", item, (w.top / "answer.txt").as_posix())
    w.check("H3: a session's plain --mail answer takes no decision on an owner item, and says whose it is", (asked[0], rc) == (3, 2) and
            "mail — not written · %s is an owner item, and its owner decides it at a terminal" % item in said and read_order() == [
                (item, None)], (asked, rc, said))

    def write_reply(n, line, sender="project"):
        """One answer to the item on the mailbox ref of `sender` on the hub, past every verb."""
        keys = {"id": "%012x" % n, "build": sender, "from-tag": "a", "from-session": "planted", "to": "build:" + di.FX_BUILD, "kind": "answer",
                "item": "none", "pass": "none", "subject": row["subject"], "answers": item, "seq": "1", "after": "none", "content-key": "none",
                "deadline": "24", "default": "ack"}
        ref = "refs/gov/mail/%s/a/planted" % sender
        w.write_hub_commit(ref, "gov-mail %s/%s\n\n%s\n\n%s\n" % (sender, keys["id"], "\n".join("%s: %s" % pair for pair in keys.items()), line))
        return ref
    proven, silence = "owner %s · proof tty-cli" % order, "decided %%s · witness deadline %s · run.on-owner-silence apply-recommendation" % utc
    for n, (what, line, sender) in enumerate((
            ("with no proof", "owner " + order, "project"), ("with another word for a proof", "owner %s · proof mine" % order, "project"),
            ("on a later line", "I read it.\n" + proven, "project"), ("of an option the item does not offer", proven.replace(order, "land-now"), "project"),
            ("another build sent", proven, di.FX_TWO), ("of the silence rule ahead of the deadline", silence % di.ORDER_OPTIONS[1], "project"),
            ("of the silence rule that is not the default", silence % order, "project")), 1):
        ref = write_reply(n, line, sender)
        got = w.run_verb(w.a, "admit", "--slug", di.FX_BUILD) if n == 1 else (3, "not asked")
        state = next(r for r in di.read_mail_table("project", w.a) if r["id"] == item)["state"]
        w.check("H3: a decision %s orders no landing" % what, (state, read_order(), got[0]) == ("answered", [(item, None)], 3), (state, read_order(), got))
        run_fixture_git(w.hub, "update-ref", "-d", ref)
    write_reply(9, proven)
    got = w.run_verb(w.a, "admit", "--slug", di.FX_BUILD)
    w.check("H3: and one with each of them is the owner's order", (got[0], read_order()) == (0, [(item, order)]), (got, read_order()))


def check_queue_unreadable(w):
    """M5: one commit of the landing queue that is no row of it, then one build that another's README claims and does not parse. The
    first is named and passed over, and the build behind waits for the head as before. The second is passed over with its place kept, so
    the build behind is admitted, and is refused to the one build whose fault it is. A git that did not answer is neither: it stays a
    refusal for all."""
    w.write_queue(di.FX_BUILD, di.FX_TWO)
    tree = w.run_hub_input("", "mktree")
    bad = w.run_hub_input("garbage\n", "-c", "user.name=fx", "-c", "user.email=fx@invalid", "commit-tree", tree, "-p", w.read_ref(di.FX_QUEUE))
    run_fixture_git(w.hub, "update-ref", di.FX_QUEUE, bad)
    got = [w.run_verb(w.a, "admit", "--slug", slug) for slug in (di.FX_BUILD, di.FX_TWO)]
    w.check("M5: a commit of the queue that is no row of it is named, and the queue answers by the others", [rc for rc, _said in got] == [0, 3] and
            "landing queue — %s · passed over · it is no entry and no exit row\n" % bad[:8] in got[0][1], got)
    broken = {"memory/builds/tNext/README.md": "---\nslug: tNext\nsupersedes: %s\nno closing line\n" % di.FX_BUILD}
    write_main_commit(w, broken, "a README that does not parse")
    rc, said = w.run_verb(w.a, "admit", "--slug", di.FX_TWO)
    w.check("M5: a fault of the head holds no other build back, and is said", rc == 0 and
            "admit — %s · passed over, its place kept · it does not read: the README of tNext at " % di.FX_BUILD in said, (rc, said))
    rc, said = w.run_verb(w.a, "admit", "--slug", di.FX_BUILD)
    w.check("M5: and is a refusal to the build it is about", rc == 2 and "deploy.admit — refused · the README of tNext at " in said, (rc, said))
    real = di.read_git
    with mock.patch.object(di, "read_git", lambda root, *args, **more: (128, "") if args[0] == "ls-tree" and args[-1].endswith(
            "/builds/%s/" % di.FX_BUILD) else real(root, *args, **more)):
        rc, said = w.run_verb(w.a, "admit", "--slug", di.FX_TWO)
    w.check("M5: a git that did not answer of the head passes over nobody", rc == 2 and "git ls-tree exited 128" in said and "passed over, " not in said, (rc, said))


def check_land_unrecorded(w):
    """M3, and the ask DEPL-dShippedRelease-149: a lander that left no record of its landing and an exit that says nothing. The class is what
    the default branch holds: a landing that another push has covered since, one that never reached it, and one that nobody could ask
    about, which waits with why, gives no ticket back and leaves no queue."""
    w.write_lease(di.FX_BUILD)
    run_fixture_git(w.a, "checkout", "-q", "-B", "branch/%s-run" % di.FX_BUILD)

    def run_land(code, act):
        """`(exit, output, whether the ticket was given back, whether the build left the queue)` of `land` over a lander that does `act` and exits `code`."""
        calls = []
        di.write_fixture_commit(w.a, {"memory/builds/%s/own.txt" % di.FX_BUILD: act.__name__ + "\n"}, "TOOL-%s-1: work" % di.FX_BUILD)

        def run_planted(_root, *argv, **put):
            calls.append(argv[0])
            if argv[0] == "--land":
                pathlib.Path(put[di.ADMIT_HANDOVER]).touch()
                act()
            return code
        with mock.patch.object(di, "run_lander", run_planted):
            rc, said = w.run_verb(w.a, "land", "--build", di.FX_BUILD)
        return rc, said, "--release" in calls, " left the queue, " in said

    def set_buried():
        run_fixture_git(w.a, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
        w.write_landed(di.FX_TWO)

    def set_gone():
        run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, (w.top / "gone.git").as_posix())

    def set_nothing():
        """The lander pushed nothing."""
    for act, code, owed, outcome, left in ((set_buried, 0, 0, "landed-ungated", False), (set_nothing, 1, 4, "refused", True),
                                           (set_gone, 0, 3, "unreachable", False)):
        got = run_land(code, act)
        w.check("M3: with no record, a landing that ended on %s is %s" % (act.__name__, outcome), (got[0], got[2:]) == (owed, (left, left)) and
                " · %s · lander exit %d · route " % (outcome, code) in got[1].splitlines()[-1] and (
                    "the remote did not answer" in got[1]) == (act is set_gone), got)


def check_died_walk(w):
    """M6: the walk of a landing whose bar left its log and no word of when it began, so that no lander starts one again. Each walk stops at
    the core with exit 4, and the first of them has put the landing on record, its bar pending."""
    write_item_holder(w)
    sha = write_landed_commit(w)
    write_fixture_files(w.a / ".git", {di.CORE_LOG % sha[:8]: "a bar that died\n"})
    before = w.read_ref("%s/%s" % (di.LANDING_NS, sha))
    got = [run_deploy(w, w.a, "run", di.FX_BUILD, sha) for _walk in range(2)]
    held = dict(read_record(w, w.b, sha)[2])
    w.check("M6: a walk that a dead bar stops at exit 4 leaves the landing on record", before == "" and [rc for rc, _said in got] == [4, 4] and all(
        "deploy — item.deploy.core · stopped · exit 4" == said.strip().splitlines()[-1] for _rc, said in got) and (
            held.get("sha"), held.get("core")) == (sha, "pending"), (before, got, held))
    w.check("M6: and its owner is asked once", len(read_open_items(w)) == 1, read_open_items(w))


def check_wait_left(w):
    """M8: a disposal cut short once it had set the field leaves the wait on its review open. Each way in that finds the review disposed
    closes that wait: the disposal run again, a verb that would write a report of its own, and the walk's review."""
    write_item_holder(w)
    sha = write_core_landing(w, files=di.render_fixture_specs(di.FX_BUILD, ["CLOSED"]))
    write_landing_plant(w, sha, units="TOOL-%s-1" % di.FX_BUILD, core="green", review="pending")
    report = write_review_report(w, render_review_report(read_landing_range(w, sha)[0], sha, "CLEAN WITH FIXES", [(1, "confirmed")]))

    def read_wait():
        return next((ln.rpartition(" · ")[2] for ln in di.run_runtime_verb(w.a, "waits.py", "show", di.FX_BUILD)[1] if ln.startswith(
            "wait — %s · %s · " % (di.REVIEW_WAIT, sha))), "none")
    print(di.write_review_wait(di.FX_BUILD, sha, w.a))
    with mock.patch.object(di, "set_waits_closed", lambda *_args: None):
        got = w.run_verb(w.a, "dispose-landing", sha, report)
    w.check("M8: planted: the review reads disposed and its wait still stands", got[0] == 0 and read_wait() != "closed" and dict(
        read_record(w, w.a, sha)[2])["review"].startswith("disposed · 1 finding(s)"), (got, read_wait()))
    for argv in (("dispose-landing", sha, report), ("dispose-with-reason", sha, "--reason", "it is over"), ("review", di.FX_BUILD, sha)):
        stood = di.write_review_wait(di.FX_BUILD, sha, w.a)
        got = w.run_verb(w.a, *argv)
        w.check("M8: %s over a disposed review closes the wait that stood open" % argv[0], stood.startswith("wait — ") and got[0] == 0 and
                read_wait() == "closed", (stood, got, read_wait()))


#: Each case: its text, its check and the world it takes, the ones that take the longest first: one that started last would
#: run alone.
CASES = {
    "engine-two-runs-queue": ("a spec run landed, reviewed and closed, a late close over the lease it handed over, then its build "
                              "run, one build queued behind them", check_two_runs, {}),
    "engine-landed": ("one landing observed, its walk killed, then taken over, closed and walked again by another session",
                      check_engine_landed, {}),
    "engine-close": ("one red landing walked under its bar, its close held by each term, waited on, and recorded",
                     check_engine_close, {}),
    "landing-written": ("a landing recorded in one clone, read in the other, and walked to its close, and one its review holds "
                        "until a return of that review disposes it",
                        check_landing_written, {}),
    "core-republish": ("a failed publication and a refused bar planted", check_core_republish, {}),
    "engine-records": ("one queued landing by the lander typed by hand, its notice, and its records held from landing",
                       check_engine_records, {}),
    "engine-two-runs-late-close": ("a spec run whose closer is killed, closed late beside the build run that took its lease",
                                   check_late_beside, {}),
    "release-walk": ("one landing held whole for its release, taken over, tombstoned, and closed by the sweep once it verified",
                     check_release_walk, {}),
    "review-owed-linear-history": ("one landing whose review nothing can pin, each report that may not dispose it, and its owner's reason, on "
                                   "which it closes", check_linear_landing, {}),
    "engine-walk": ("a build before its landing: the walk's order, its verdict and its owner's word", check_engine_walk, {}),
    "landing-squash": ("a squash refused by both landings, landed by one, and one with its trailers lost", check_landing_squash, {}),
    "concurrent-draws": ("patches of one closed build drawing at once from two clones, and one of them killed", check_draw_race, {}),
    "patch-chain": ("a patch of a patch on the build both came from, and roots that are live, never leased and unknown",
                    check_patch_chain, {}),
    "release-retry": ("a promotion that always fails under a budget with one draw left, and its owner who orders it twice more",
                      check_release_retry, {}),
    "double-filing": ("one red filed by two sessions of its node, by a second clone and by a cadence", check_double_filing, {}),
    "lease-draw": ("a closed build drawn on over no lease, a tombstone and a lost one", check_lease_draw,
                   {"parent": di.FX_PARENT}),
    "core-routes": ("a green, a red and a running bar planted, the red landing's review pinned, fired and disposed, and the "
                    "green one's not fired", check_core_routes, {}),
    "core-ci": ("GATE_POST_MERGE=ci over a stub backend", check_core_ci, {}),
    "engine-spec-run-land": ("a spec run landed past a held parent, ahead of its flip and after it", check_spec_run_land,
                             {"parent": di.FX_PARENT, "rows": ("DEFERRED", "OPEN")}),
    "core-walk-unplanted": ("the core item run before its landing has a record, then the record", check_core_unplanted, {}),
    "core-settled-filed": ("a filed red under later landings and an exception", check_core_settled_filed, {}),
    "engine-queue-exit-fails": ("a landing whose exit row cannot be written", check_exit_fails, {}),
    "engine-spec-run-reentry": ("a spec run queued ahead of its flip and again after it", check_spec_run_reentry,
                                {"parent": di.FX_PARENT, "rows": ("DEFERRED", "OPEN")}),
    "release-hold": ("one landing that waits for its release: its clock, its ceiling under a node that dies, and its item left late",
                     check_release_hold, {}),
    "release-answers": ("one landing whose release ended unverified, its owner's answers, and the ends of two others",
                        check_release_answers, {}),
    "keep-waiting-third": ("one landing whose owner answers keep-waiting three times over a ceiling that has passed", check_waiting_limit, {}),
    "answer-unproven": ("landing.order = owner-orders, and replies to its item that each lack one fact of an answer", check_answer_unproven,
                        {"order": di.OWNER_ORDER}),
    "review-wait-left": ("a landing review disposed by a run that died ahead of closing its wait", check_wait_left, {}),
    "core-died-walk": ("a landing whose bar died and left its log alone, walked twice", check_died_walk, {}),
    "queue-unreadable": ("a landing queue with a commit that is no row of it, then with a head nobody can judge", check_queue_unreadable, {}),
    "land-unrecorded": ("a lander that leaves no record, over a landing covered since, none, and a remote that is gone", check_land_unrecorded, {}),
    "core-wake-held": ("a landed build whose verdict turned green while another landing held the ticket, swept three times", check_wake_held, {}),
    "core-undeclared": ("the core item on a tree that declares no post-merge bar", check_core_undeclared, {}),
    "core-record": ("three landed commits run through a stub bar, one publication refused", check_core_record, {}),
    "landing-carries": ("three commits and a merge landed, read by two clones and published", check_landing_carries, {}),
    "landing-idempotent": ("one landing recorded twice, and commits that are no landing", check_landing_idempotent, {}),
    "landing-takeover": ("a landing recorded from the clone that never landed it, its build with no lease, and landings whose units do not read",
                         check_landing_takeover, {}),
    "landing-forged": ("records any push grant could write", check_landing_forged, {}),
    "landing-field-race": ("fields of one record written at once", check_landing_field_race, {}),
    "landing-field-guard": ("fields no item may set and values no field may hold", check_landing_field_guard, {}),
    "landing-dark": ("RUN_CLAIMS off", check_landing_dark, {"claims": "off"}),
    "distill-unarmed": ("the distill check with no decision rows to join, run three times", check_distill_unarmed, {}),
    "distill-empty-join": ("a distill field that claims rows nobody joined", check_distill_empty_join, {}),
    "distill-no-reader": ("the decision rows' stand-in gone, and no reader of them", check_distill_no_reader, {}),
}
#: The criteria that name a case of their own and share the world of another: `--case` takes either name.
CASE_NAMES = {"carries-merges": "landing-carries", "carries-second-node": "landing-carries", "landing-class": "landing-carries",
              "publication": "landing-carries", "carries-carry-set": "landing-squash", "squash-reemit": "landing-squash",
              "squash-refuse": "landing-squash", "squash-accept": "landing-squash", "squash-unmarked": "landing-squash",
              "squash-hosted": "landing-squash", "squash-filler": "landing-squash", "engine-current": "engine-walk", "engine-current-stacked": "engine-walk", "engine-current-verdicts": "engine-walk", "engine-mandate": "engine-walk", "engine-notify": "engine-records",
              "engine-records-queued": "engine-records", "engine-records-owner-orders": "engine-records",
              "engine-records-unqueued": "engine-records", "engine-records-held": "engine-records",
              "engine-records-snapshot": "engine-records", "engine-records-foreign": "engine-records",
              "engine-late-close": "engine-records", "engine-late-close-held": "engine-close",
              "engine-late-close-released": "engine-two-runs-queue", "engine-unleased-dead-probe": "engine-two-runs-late-close",
              "engine-handover-forged": "engine-two-runs-late-close", "engine-handover-no-release": "engine-two-runs-late-close",
              "engine-mailbox": "engine-records", "engine-land-direct": "engine-records", "engine-order": "engine-landed",
              "engine-tombstone": "engine-landed", "engine-core-killed": "engine-landed", "engine-red-wait": "engine-close",
              "engine-landed-modes": "engine-close", "engine-core-running": "engine-close", "carries-walk": "engine-close", "core-ceiling-later-landing": "core-routes",
              "core-ceiling-no-log": "core-routes", "core-ceiling-growing-log": "core-routes", "linear-history": "landing-carries",
              "review-stalled": "engine-walk", "engine-core-refuse": "engine-walk", "engine-core-running-record-fails": "engine-walk",
              "engine-records-tree": "engine-records",
              "distill-idempotent": "distill-unarmed", "engine-to-land": "engine-spec-run-land",
              "engine-two-runs": "engine-two-runs-queue", "engine-unlease": "engine-landed", "draw-absent-ref": "lease-draw",
              "old-tombstone": "concurrent-draws", "draw-killed": "concurrent-draws", "root-live": "patch-chain",
              "pre-lease-root": "patch-chain", "no-root": "patch-chain", "draw-epoch": "patch-chain",
              "review-not-placed": "engine-landed", "review-owed": "engine-two-runs-queue", "review-clean": "engine-two-runs-queue",
              "review-range": "engine-two-runs-queue", "review-range-second-node": "engine-two-runs-queue",
              "review-range-no-merge": "core-routes", "review-rewalk": "engine-two-runs-queue",
              "review-forged-not-placed": "engine-two-runs-queue", "review-forged-disposed": "engine-two-runs-queue",
              "review-forged-other-build": "core-routes", "review-forged-traversal": "core-routes",
              "review-forged-verdict": "core-routes", "review-forged-blocked": "core-routes",
              "review-forged-count": "core-routes", "review-forged-old-report": "core-routes",
              "review-no-workflows-kit": "core-routes", "review-range-spellings": "core-routes", "review-values": "engine-walk",
              "review-disposed": "core-routes", "review-report-unwritten": "core-routes", "review-unbound-report": "core-routes",
              "review-symbolic-range": "core-routes", "review-shape-mismatch": "core-routes",
              "review-no-appendix": "core-routes", "review-unadjudicated": "engine-walk", "review-no-confirmed-row": "engine-walk",
              "review-row-unplaced": "engine-walk",
              "review-reason-record": "engine-walk",
              "review-trigger-landed": "core-routes",
              "review-cell-pipe": "core-routes", "review-pin-refused": "core-routes", "review-dead-remote": "core-routes",
              "review-none-pin-answers": "review-owed-linear-history", "review-pin-answers-later": "review-owed-linear-history",
              "reason-record-failures": "engine-walk", "record-clean-reuse": "core-routes", "review-count-at-term": "core-routes",
              "review-other-worktree": "landing-written", "review-path-plants": "landing-written", "field-cas-lost": "core-walk-unplanted", "queue-records-landing": "engine-records",
              "engine-epoch-malformed": "engine-two-runs-late-close", "engine-kill-before-witness": "engine-two-runs-late-close",
              "engine-no-lease-ref": "landing-takeover", "review-unadjudicated-way-out": "engine-walk",
              "record-clean-no-workflows-kit": "core-routes", "record-clean-twice": "core-routes", "review-door-dead": "core-routes",
              "review-disposal-pin-refused": "review-owed-linear-history",
              "review-harness-return": "landing-written", "review-initial": "landing-written",
              "review-trigger-fails": "core-routes", "review-close-unfired": "core-routes",
              "record-clean": "core-routes", "record-clean-refused": "core-routes", "record-clean-again": "core-routes",
              "record-clean-stale-key": "core-routes", "record-clean-pin-refused": "core-routes",
              "review-first-walk": "landing-written", "review-field-corrupt": "landing-written", "review-no-record": "landing-written",
              "engine-land-order": "landing-written", "engine-recommend-rewalk": "engine-records", "engine-wired": "engine-walk",
              "released-pass": "release-hold", "released-no-expansion": "release-hold", "release-ceiling-twice": "release-hold",
              "release-clock": "release-hold", "keep-waiting-count": "release-answers", "released-exit": "release-answers",
              "release-hold-landed-park": "release-hold", "release-hold-values": "release-walk", "killed-supervisor": "release-walk"}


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
    how.add_argument("--case", choices=[*CASES, *CASE_NAMES])
    args = ap.parse_args(argv)
    return run_case(CASE_NAMES.get(args.case, args.case)) if args.case else run_every_case()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
