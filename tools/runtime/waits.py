#!/usr/bin/env python3
"""waits.py — event waits (I29, TOOL-dWellOiledMachine-18): a wait woken by the record it waits on, and one sweep
raising each wait past its declared deadline once.

    python waits.py declare <kind> <record id> <build> --on <ref> --seconds <n> [--outcome <name>]
    python waits.py close <kind> <record id> <build>
    python waits.py sweep [--dry-run]
    python waits.py show <build>

THE RECORD is `refs/gov/waits/<build>/<wait id>` on the remote, the wait id the first 12 hex of SHA-256 over `<kind>
<record id> <build>`. Each state is one commit over the empty tree, built by `build_gov_commit` on the tip read and
written by `write_gov_ref`'s compare-and-swap, both reached by sourcing the unattended driver: its message the
header `gov-wait <build>/<wait id>`, a blank line and the keys `kind`, `record`, `build`, `on`, `after`,
`deadline-seconds`, `outcome`, `state`, `fleet-tag` and `session`, and `by` on a `woken`, `raised` or `closed`
commit. `on` is the ref the awaited record arrives at, every ref under a prefix when it ends in `/`, or `-` for a
timed wait no record ends; it is a ref under `refs/gov/` with a namespace and a name, or a whole namespace,
`refs/gov/<namespace>/`. `after` is its tip at the
declaration, or `-` where no ref is there; a prefix's tip is the first 12 hex of SHA-256 over its sorted `<ref>
<tip>` lines. A declaration on a key whose wait is not `open` appends a fresh `open` commit; on an `open` one it
prints `wait — already open · <wait id>`, exit 0. A kind outside WAIT_KINDS, an outcome outside WAIT_OUTCOMES or a
malformed value is refused, exit 2, before any write.

THE SWEEP, run once per node tick by `resume-tick.sh`: one bounded fetch of `refs/gov/waits/*`, then one of each
open wait's `on` ref, each into the cache `refs/gov/remote/`, the change feed's `add_feed_sightings` after each.
An open wait whose `on` tip differs from its `after` is written `woken`, `by` that tip; one whose declaration
commit `check_deadline_passed` reads past its `deadline-seconds` (rc 0) is written `raised`, `by` the sweep's
session, and only the writer that wins the compare-and-swap runs its outcome. rc 1 or 2 leaves it open, so a wait
no feed has sighted is never raised; a lost compare-and-swap changes nothing; an outcome WAIT_OUTCOMES marks
`holder-only` is raised only on the node whose fleet tag the wait names: the `hand-over` of a `limit-hold` wait
among them, which releases that node's leases of the build (TOOL-dWellOiledMachine-47 S2). A woken wait whose kind has a `wake`, on a
build `--claims` lists with no lease or one `released`, `landed` or `withdrawn`, runs that wake once under the
cadence lease `run/wake/<wait id>`, released `--as landed` after it; a live build lease is its holder's. A wait declared
again wakes again: its nth wake runs under `run/wake/<wait id>-<n>`, `<n>` the `woken` commits on its chain, since a
landed lease admits no second run (DEPL-dShippedRelease-4 S18). A wake answers True where it got done, and anything else is
not done, a remote that stopped answering and a close another landing held among its causes: its lease is released with no
`--as`, so the next sweep runs it again, for as long as its wait still reads `woken`.
An outcome WAIT_OUTCOMES marks `again` is owed for as long as its wait reads `raised`: a later sweep that finds one runs it
again and prints `wait — again`, so a node that died between the raise and the end of the outcome leaves nothing undone. That
outcome ends its own wait, by closing it or declaring it anew (DEPL-dShippedRelease-5).
`--dry-run` prints each line it would act on with ` (dry-run)` and writes nothing. The sweep ends by asking, in the
same call, whether each `open` wait it neither woke nor raised is past half its deadline; where one is, it runs
`wait_graph.run_wait_graph` once (TOOL-dWellOiledMachine-50 S1), and where none is, no graph is built.

Exit 0 done; 1 a lost compare-and-swap at a declaration or a close; 2 a refusal or a remote that did not answer.

WHAT IT DOES NOT CHECK: why an `on` ref moved, so a ref that moves for another reason wakes its wait early and the
waiter re-reads; the clock of the node that declared, since the deadline runs from each node's own first sighting.
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import os
import pathlib
import re
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hosts  # noqa: E402  the kit's bash rule
import launch  # noqa: E402  the kit's inline resolve_kit_dir
import owner_items  # noqa: E402  raise_owner_item, the owner-item outcome, and the driver's verbs


def run_owner_item(wait):
    """The `owner-item` outcome (S6): one owner item `wait-deadline` keyed by the wait id -> its exit."""
    return owner_items.raise_owner_item("wait-deadline", wait["build"], ["keep-waiting", "default"], "default",
                                        key=wait["id"])


def run_pause_ceiling(wait):
    """The `pause-ceiling` outcome (TOOL-dWellOiledMachine-3 S4): one owner item `owner-write` keyed by the wait id,
    asking to resume, withdraw or stay paused -> its exit. Owner-only, so silence parks the build past its deadline."""
    return owner_items.raise_owner_item("owner-write", wait["build"], ["resume", "withdraw", "stay-paused"],
                                        "stay-paused", key=wait["id"])


def run_turn_ceiling(wait):
    """The `turn-ceiling` outcome (DEPL-dShippedRelease-71 S4): one owner item `wait-deadline` keyed by the wait id,
    offering `leave-queue` beside what `owner-item` offers -> its exit. The loop kit's `deploy_items.py admit` reads the
    answer and takes the build out of the landing queue; this kit only asks."""
    return owner_items.raise_owner_item(
        "wait-deadline", wait["build"], ["keep-waiting", "leave-queue", "default"], "default", key=wait["id"],
        note=f"leave-queue: {wait['build']} leaves the landing queue once it holds another build back")


def run_review_ceiling(wait):
    """The `review-ceiling` outcome (DEPL-dShippedRelease-106 S49): one owner item `landing-review-stalled` of the build, keyed by the
    landed commit the wait names, on a review that was fired and never disposed -> its exit. Nothing runs when it is answered: the note says
    which command each option is."""
    sha = wait["record"]
    return owner_items.raise_owner_item(
        "landing-review-stalled", wait["build"], ["re-fire", "dispose-with-reason"], "re-fire", key=sha[:12],
        note=f"re-fire: run --deploy review {wait['build']} {sha} --refire · dispose-with-reason: run the loop kit's "
             f"deploy_items.py dispose-with-reason {sha} --reason <text>")


def run_request_wake(wait):
    """`owner-request`'s wake (TOOL-dWellOiledMachine-3 S7): `lifecycle.wake_request`, whether the request is over, imported here
    because lifecycle.py imports this module."""
    import lifecycle  # noqa: PLC0415
    return lifecycle.wake_request(wait)


def run_core_settled_wake(wait):
    """`core-settled`'s wake (DEPL-dShippedRelease-4 S13): the driver's `--deploy close` of the build at the landed commit
    the wait names, printed -> whether it closed the build. The close judges the verdict and, still held by the red, declares this
    wait again, which then reads `open` and wakes on the next verdict. Any other close that did not end 0, a dead read or a landing
    somebody else held, declares nothing and is run again by the next sweep."""
    rc, out, err = owner_items.run_kit_verb("unattended", "unattended.sh", ["--deploy", "close", wait["build"],
                                                                            wait["record"]], os.getcwd(), timeout=CLOSE_TIMEOUT_S)
    for ln in (out + err).splitlines() or [f"no output, exit {rc}"]:
        print(f"core-settled — {wait['build']} · {ln}")
    return rc == 0


def run_release_program(wait, verb):
    """The loop kit's `deploy_items.py <verb> <build> <sha>` of a build that waits on the release of its landed commit, run in
    the sweep's repository and printed one line each -> its exit; a kit that does not resolve is a line and exit 2. The bound
    is the close's, since a release that ended may land the build's last record."""
    try:
        rc, out, err = owner_items.run_kit_verb("loop", "deploy_items.py", [verb, wait["build"], wait["record"]], os.getcwd(),
                                                timeout=CLOSE_TIMEOUT_S)
    except owner_items.Refused as exc:
        rc, out, err = 2, f"unarmed · {exc}", ""
    for ln in (out + err).splitlines() or [f"no output, exit {rc}"]:
        print(f"{wait['kind']} — {wait['build']} · {ln}")
    return rc


def run_release_wake(wait):
    """`deploy.released`'s and `release-hold`'s wake (DEPL-dShippedRelease-5 S5): the loop kit's `released-wake`, which reads
    where the release stands and closes the build, asks the owner or declares the wait again, a close another term holds among
    those -> whether it did."""
    return run_release_program(wait, "released-wake") == 0


def run_release_hold_outcome(wait):
    """The `release-hold` outcome (DEPL-dShippedRelease-5 S6): past the ceiling of the release the loop kit's `release-hold`,
    which raises the owner's one item. A `release-hold` wait past its own deadline raises none, since its item is there: the
    release is read again, as its wake reads it."""
    return run_release_program(wait, "release-hold" if wait["kind"] == "deploy.released" else "released-wake")


def run_hand_over(wait):
    """The `hand-over` outcome (TOOL-dWellOiledMachine-47 S2): `supervise.hand_over` of the build and the act the
    limit-hold wait names, imported here because supervise.py imports this module."""
    import supervise  # noqa: PLC0415
    return supervise.hand_over(wait["build"], wait["record"])


def run_parent_route(wait):
    """The `parent-route` outcome (DEPL-dShippedRelease-11 S5): the loop kit's `loop_parents.py route` of the waiting
    build in `deploying`, run in the sweep's repository and printed one line each -> its exit. It moves nothing."""
    rc, out, err = owner_items.run_kit_verb("loop", "loop_parents.py", ["route", "--build", wait["build"], "--state",
                                                                        "deploying"], os.getcwd())
    for ln in (out + err).splitlines() or [f"no output, exit {rc}"]:
        print(f"parent-route — {wait['build']} · {wait['record']} · {ln}")
    return rc


SAY = "wait"
#: The bound on a close run by a wake, which may land its record through the merge bar: the driver's own bar ceiling.
CLOSE_TIMEOUT_S = 21600
#: One row per outcome: whether only the node whose fleet tag the wait names may raise it, and what runs once the
#: raise is won; `default` writes the `raised` state only, which the waiter reads as its declared default taken. `again` marks
#: one that ends its wait itself, so it is run again for as long as that wait reads `raised` (DEPL-dShippedRelease-5).
WAIT_OUTCOMES = {"owner-item": {"holder-only": False, "run": run_owner_item},
                 "pause-ceiling": {"holder-only": False, "run": run_pause_ceiling},
                 "turn-ceiling": {"holder-only": False, "run": run_turn_ceiling},
                 "review-ceiling": {"holder-only": False, "run": run_review_ceiling},
                 "hand-over": {"holder-only": True, "run": run_hand_over},
                 "parent-route": {"holder-only": True, "run": run_parent_route},
                 "release-hold": {"holder-only": False, "run": run_release_hold_outcome, "again": True},
                 "default": {"holder-only": False, "run": None}}
#: One row per kind: its default outcome and its wake, a function of this kit taking the wait, or None. A wake answers True
#: where it got done and never its program's exit: `run_wait_wakes` runs any other answer again.
#: `limit-hold` is the supervisor's session-limit hold (TOOL-dWellOiledMachine-47 S1), timed, `on` `-`;
#: `parent-landing` a landing held for a parent, `on` the parent's mailbox prefix, where its `landed` notice is posted;
#: `landing-turn` a landing the queue or the landing ticket holds, `on` the ticket (DEPL-dShippedRelease-12 S9),
#: whose deadline asks the owner whether its build leaves the queue (DEPL-dShippedRelease-71 S4);
#: `landing-review` a landed build whose fired review nobody disposed, timed, `on` `-`: the disposal closes it (DEPL-dShippedRelease-106 S49);
#: `core-settled` a build whose landed commit's bar was red, `on` every core verdict, since its patch lands at a commit
#: nobody can name yet (DEPL-dShippedRelease-4 S13);
#: `deploy.released` a landed build whose release has not ended, `on` every release exit, since a later commit's release can
#: carry this one, and `release-hold` that build once its owner was asked, `on` the mail to the project, where an answer is
#: posted (DEPL-dShippedRelease-5 S2).
WAIT_KINDS = {"owner-request": {"outcome": "owner-item", "wake": run_request_wake},
              "pause": {"outcome": "pause-ceiling", "wake": None},
              "limit-hold": {"outcome": "hand-over", "wake": None},
              "parent-landing": {"outcome": "parent-route", "wake": None},
              "landing-turn": {"outcome": "turn-ceiling", "wake": None},
              "landing-review": {"outcome": "review-ceiling", "wake": None},
              "core-settled": {"outcome": "owner-item", "wake": run_core_settled_wake},
              "deploy.released": {"outcome": "release-hold", "wake": run_release_wake},
              "release-hold": {"outcome": "release-hold", "wake": run_release_wake}}
WAIT_NS = "refs/gov/waits"
CACHE_NS = "refs/gov/remote/"
RECORD_KEYS = ("kind", "record", "build", "on", "after", "deadline-seconds", "outcome", "state", "fleet-tag",
               "session")
#: A build lease row of `--claims` in one of these states, or no row, leaves a woken wait's wake to the sweep (S4).
UNHELD = ("absent", "released", "landed", "withdrawn")
SEGMENT_RE = re.compile(r"[A-Za-z0-9_][A-Za-z0-9._-]{0,63}")
SESSION_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}")
#: The bound on one sourced driver call or one driver verb, each holding at most two bounded reads of the remote.
DRIVER_TIMEOUT_S = 300
PREAMBLE = '. "$1" || exit 2; load_driver_conf || exit 2; shift; '
#: One bounded fetch of the refspecs given into the cache, then the feed's sightings; rc 2 naming why.
FETCH_SH = r'''read_wait_remote() {
  local d rc
  [ "$#" -gt 0 ] || return 0
  resolve_claim_remote >/dev/null 2>&1 || { echo "the clone does not declare exactly one remote"; return 2; }
  d=$(mktemp -d) || { echo "no scratch directory to bound the read in"; return 2; }
  observe_remote "$d/fetch" fetch --no-tags --no-write-fetch-head --no-auto-maintenance --prune "$CR_URL" "$@"; rc=$?
  rm -rf "$d"
  [ "$rc" = 0 ] || { echo "the remote did not answer, git fetch exited $rc: $CR_URL"; return 2; }
  add_feed_sightings refs/gov/remote/
}
'''
#: The fetch, this node's fleet tag (`-` where none resolves) and, for a declaration, the build's slug shape.
READ_SH = FETCH_SH + r'''t=$(resolve_fleet_tag 2>/dev/null) || t=-
echo "tag $t"
[ -z "${WAIT_SLUG:-}" ] || check_slug_shape "$WAIT_SLUG" || { echo "the build is no build-folder name: $WAIT_SLUG"; exit 3; }
read_wait_remote "$@" || exit 2
'''
#: The `on` refs' fetch, then one `deadline <commit> <rc>` line per `<ref> <commit> <seconds>` triple after `--`.
SIGHT_SH = FETCH_SH + r'''s=()
while [ "$#" -gt 0 ] && [ "$1" != -- ]; do s+=("$1"); shift; done
[ "$#" -eq 0 ] || shift
read_wait_remote ${s[@]+"${s[@]}"} || exit 2
while [ "$#" -ge 3 ]; do check_deadline_passed "$1" "$2" "$3"; echo "deadline $2 $3 $?"; shift 3; done
'''
#: One state written: the commit built on the tip read and pushed with that tip expected; prints the commit, then
#: GOVREF_WHY on a line of its own. rc as `write_gov_ref`'s.
WRITE_SH = r'''c=$(build_gov_commit "$2" "$3") || { echo "-"; echo "the commit could not be built in this clone"; exit 2; }
resolve_claim_remote >/dev/null 2>&1 || { echo "$c"; echo "the clone does not declare exactly one remote"; exit 2; }
[ -n "$RUNLOG_GITDIR" ] || resolve_runlog_dirs || :
resolve_gov_door; GOVREF_RUNNER=observe_remote; GOVREF_REMOTE=$CR_NAME; GOVREF_GITDIR=$RUNLOG_GITDIR
write_gov_ref "$1" "$2" "$c"; rc=$?
echo "$c"; echo "$GOVREF_WHY"; exit "$rc"
'''


class Refused(Exception):
    """A refusal, printed as one `wait — refused · <why>` line, exit 2."""


def run_git(repo, *args):
    """git's stdout, CR dropped, in `repo` with every `GIT_` variable removed; '' where git refuses."""
    p = subprocess.run(["git", *args], cwd=str(repo), capture_output=True, encoding="utf-8", errors="replace",
                       stdin=subprocess.DEVNULL, timeout=120,
                       env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")})
    return p.stdout.replace("\r", "") if p.returncode == 0 else ""


def run_sourced_driver(repo, script, *args, env=None):
    """(exit, stdout) of `script` run by bash in `repo` after the unattended driver is sourced and its conf loaded;
    `args` are the script's `$1` onward. A driver or bash that does not resolve raises Refused; the bound, exit 124."""
    try:
        driver = launch.resolve_kit_dir("unattended", "unattended.sh", HERE) / "unattended.sh"
        bash = hosts.resolve_bash(driver.as_posix())
    except LookupError as exc:
        raise Refused(str(exc)) from None
    run_env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    run_env.update(env or {})
    try:
        p = subprocess.run([bash, "-c", PREAMBLE + script, "_", driver.as_posix(), *args], cwd=str(repo),
                           capture_output=True, encoding="utf-8", errors="replace", env=run_env,
                           timeout=DRIVER_TIMEOUT_S, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return 124, f"the driver printed nothing within {DRIVER_TIMEOUT_S} s"
    return p.returncode, p.stdout.replace("\r", "")


def derive_wait_id(kind, record, build):
    return hashlib.sha256(f"{kind} {record} {build}".encode("utf-8")).hexdigest()[:12]


def derive_utc(epoch):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(int(epoch)))


def check_on_ref(on):
    """None where `on` is `-`, a ref under `refs/gov/` with a namespace and a name, a prefix ending in `/`, or a whole
    namespace, `refs/gov/<namespace>/` (DEPL-dShippedRelease-4 S18); else why not. The cache namespace is refused, since a
    wait on it would read this node's own copy."""
    if on == "-":
        return None
    parts = on[:-1].split("/") if on.endswith("/") else on.split("/")
    if parts[:2] != ["refs", "gov"] or len(parts) < (3 if on.endswith("/") else 4) or parts[2] == "remote":
        return f"--on {on!r} is no ref under refs/gov/<namespace>/<name>, no whole refs/gov/<namespace>/, nor -"
    if not all(SEGMENT_RE.fullmatch(p) and ".." not in p and not p.endswith(".lock") for p in parts[2:]):
        return f"--on {on!r} holds a segment that is no plain ref name"
    return None


def derive_on_refspec(on):
    """The one glob refspec fetching `on` into the cache: the prefix itself, or an exact ref's parent, since git
    refuses an exact refspec the remote does not hold."""
    base = on[:-1] if on.endswith("/") else on.rsplit("/", 1)[0]
    return f"+{base}/*:{CACHE_NS}{base[len('refs/gov/'):]}/*"


def read_on_tip(repo, on):
    """The cached tip of `on`, a prefix's digest of its sorted `<ref> <tip>` lines, or `-` where nothing is there."""
    if on == "-":
        return "-"
    tail = on[len("refs/gov/"):]
    pairs = []
    for ln in run_git(repo, "for-each-ref", "--format=%(refname) %(objectname)", CACHE_NS + tail.rstrip("/")).split("\n"):
        ref, _, sha = ln.partition(" ")
        if sha:
            pairs.append(("refs/gov/" + ref[len(CACHE_NS):], sha))
    if not on.endswith("/"):
        return next((sha for ref, sha in pairs if ref == on), "-")
    lines = sorted(f"{ref} {sha}\n" for ref, sha in pairs if ref.startswith(on))
    return hashlib.sha256("".join(lines).encode("utf-8")).hexdigest()[:12] if lines else "-"


def render_wait_record(wid, fields):
    head = f"gov-wait {fields['build']}/{wid}"
    keys = RECORD_KEYS + (("by",) if fields.get("by") else ())
    return head + "\n\n" + "\n".join(f"{k}: {fields[k]}" for k in keys)


def parse_wait_record(ref, tip, text):
    """The wait at `ref`: its keys, `ref`, `id` and `tip`; ValueError where the record is not one, its header or key
    not the ref's, or a key missing."""
    lines = text.replace("\r", "").strip("\n").split("\n")
    build, _, wid = ref[len(WAIT_NS) + 1:].partition("/")
    if not lines or lines[0] != f"gov-wait {build}/{wid}":
        raise ValueError(f"{ref} opens {lines[0] if lines else 'nothing'!r}, not gov-wait {build}/{wid}")
    fields = {}
    for ln in lines[2:]:
        k, sep, v = ln.partition(": ")
        if sep and k in RECORD_KEYS + ("by",) and k not in fields:
            fields[k] = v
    missing = [k for k in RECORD_KEYS if k not in fields]
    if missing:
        raise ValueError(f"{ref} lacks {', '.join(missing)}")
    if fields["build"] != build or derive_wait_id(fields["kind"], fields["record"], build) != wid:
        raise ValueError(f"{ref} records another key than its own")
    return {**fields, "ref": ref, "id": wid, "tip": tip}


def read_waits(repo, build=None):
    """Every wait the cache holds, of `build` or all; a record that does not parse prints its line and is skipped."""
    pre = f"{CACHE_NS}waits/" + (f"{build}/" if build else "")
    out = run_git(repo, "for-each-ref", "--format=%(refname)%00%(objectname)%00%(contents)%1e", pre)
    waits = []
    for row in out.split("\x1e"):
        cells = row.lstrip("\n").split("\x00")
        if len(cells) != 3:
            continue
        ref = "refs/gov/" + cells[0][len(CACHE_NS):]
        try:
            waits.append(parse_wait_record(ref, cells[1], cells[2]))
        except ValueError as exc:
            print(f"{SAY} — unread · {exc}")
    return waits


def read_session():
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    return sid if SESSION_RE.fullmatch(sid) else "absent"


def read_node(repo, refspecs, slug=""):
    """This node's fleet tag after one fetch of `refspecs`; Refused naming why the fetch or the slug failed."""
    rc, out = run_sourced_driver(repo, READ_SH, *refspecs, env={"WAIT_SLUG": slug})
    if rc != 0:
        raise Refused(owner_items.read_last_line(out, f"the read exited {rc}"))
    m = re.search(r"^tag (\S+)$", out, re.M)
    return m[1] if m else "-"


def write_wait_state(repo, wait, state, by):
    """(exit, the commit or `-`, why) of one state written over `wait`'s tip, its compare-and-swap that tip."""
    fields = {**{k: wait[k] for k in RECORD_KEYS}, "state": state, "by": by}
    rc, out = run_sourced_driver(repo, WRITE_SH, wait["ref"], wait["tip"], render_wait_record(wait["id"], fields))
    lines = out.split("\n")
    return rc, (lines[-3] if len(lines) >= 3 else "-"), (lines[-2] if len(lines) >= 2 else "") or f"exit {rc}"


def print_written(rc, wid, why):
    print(f"{SAY} — {'lost' if rc == 1 else 'not written'} · {wid} · {why}")
    return 1 if rc == 1 else 2


def declare_wait(kind, record, build, on, seconds, outcome=None, repo=None):
    """S2: one wait declared, or `already open` -> the exit."""
    repo = repo or os.getcwd()
    if kind not in WAIT_KINDS:
        raise Refused(f"the kind {kind!r} is none of {', '.join(WAIT_KINDS)}")
    outcome = outcome or WAIT_KINDS[kind]["outcome"]
    if outcome not in WAIT_OUTCOMES:
        raise Refused(f"the outcome {outcome!r} is none of {', '.join(WAIT_OUTCOMES)}")
    if not SEGMENT_RE.fullmatch(record):
        raise Refused(f"the record id {record!r} is no plain ref segment")
    if not SEGMENT_RE.fullmatch(build):
        raise Refused(f"the build {build!r} is no plain ref segment")
    if not re.fullmatch(r"[0-9]{1,9}", str(seconds)):
        raise Refused(f"--seconds {seconds!r} is no whole number of seconds")
    why = check_on_ref(on)
    if why:
        raise Refused(why)
    wid = derive_wait_id(kind, record, build)
    ref = f"{WAIT_NS}/{build}/{wid}"
    specs = [f"+{WAIT_NS}/{build}/*:{CACHE_NS}waits/{build}/*"] + ([derive_on_refspec(on)] if on != "-" else [])
    tag = read_node(repo, specs, slug=build)
    have = next((w for w in read_waits(repo, build) if w["id"] == wid), None)
    if have and have["state"] == "open":
        print(f"{SAY} — already open · {wid}")
        return 0
    wait = {"kind": kind, "record": record, "build": build, "on": on, "after": read_on_tip(repo, on),
            "deadline-seconds": str(int(seconds)), "outcome": outcome, "state": "open", "fleet-tag": tag,
            "session": read_session(), "ref": ref, "id": wid, "tip": have["tip"] if have else ""}
    now = time.time()
    rc, _commit, why = write_wait_state(repo, wait, "open", "")
    if rc != 0:
        return print_written(rc, wid, why)
    print(f"{SAY} — {kind} · {record} · {build} · deadline {derive_utc(now + int(seconds))}")
    return 0


def set_wait_closed(kind, record, build, repo=None):
    """The waiter's own end of its wait: `closed`, `by` its session -> the exit."""
    repo = repo or os.getcwd()
    if not (SEGMENT_RE.fullmatch(record) and SEGMENT_RE.fullmatch(build)):
        raise Refused("the record id and the build are plain ref segments")
    wid = derive_wait_id(kind, record, build)
    read_node(repo, [f"+{WAIT_NS}/{build}/*:{CACHE_NS}waits/{build}/*"])
    wait = next((w for w in read_waits(repo, build) if w["id"] == wid), None)
    if wait is None:
        raise Refused(f"no wait {wid} of {kind} · {record} · {build} is on the remote")
    if wait["state"] == "closed":
        print(f"{SAY} — already closed · {wid}")
        return 0
    rc, _commit, why = write_wait_state(repo, wait, "closed", read_session())
    if rc != 0:
        return print_written(rc, wid, why)
    print(f"{SAY} — closed · {kind} · {record} · {build}")
    return 0


def check_wait_arrived(wait, tip):
    """Whether the awaited record arrived: the `on` tip read now differs from the one read at the declaration."""
    return wait["on"] != "-" and tip != wait["after"]


def check_wait_raisable(wait):
    """Only an `open` wait is raised: a `woken`, `raised` or `closed` one never again."""
    return wait["state"] == "open"


def derive_half_seconds(wait):
    """Half the wait's deadline in whole seconds, the wait graph's trigger (TOOL-dWellOiledMachine-50 S1)."""
    s = wait["deadline-seconds"]
    return str(int(s) // 2) if s.isdigit() else s


def check_half_passed(passed, wait):
    """Whether `check_deadline_passed` read the wait past half its deadline, rc 0, in the sweep's one sighting call."""
    return passed.get((wait["tip"], derive_half_seconds(wait))) == "0"


def derive_wake_name(repo, wait):
    """The name of the lease this wake of `wait` runs under: its id for the first, `<id>-<n>` for the nth, `<n>` the
    `woken` commits on its chain."""
    chain = run_git(repo, "log", "--first-parent", "--format=%B%x1e", wait["tip"])
    n = sum("\nstate: woken\n" in f"\n{body}\n" for body in chain.split("\x1e"))
    return f"{wait['id']}-{n}" if n > 1 else wait["id"]


def check_wake_due(wait, claims, name):
    """S4: a woken wait whose kind has a wake, on a build no lease holds, whose wake lease, `name`, has not landed."""
    return (wait["state"] == "woken" and bool((WAIT_KINDS.get(wait["kind"]) or {}).get("wake"))
            and claims.get(wait["build"], "absent") in UNHELD and claims.get(f"run/wake/{name}") != "landed")


def write_wake_lease(repo, name, act, landed=True):
    """`--lease acquire|release run wake <name>`, the release `--as landed` unless the wake is owed again -> (exit, its last
    line)."""
    argv = ["--lease", act, "run", "wake", name] + (["--as", "landed"] if act == "release" and landed else [])
    rc, out = owner_items.run_driver(repo, *argv)
    return rc, owner_items.read_last_line(out)


def run_wait_wakes(repo, waits, dry_run):
    """S4: each woken wait `check_wake_due` admits runs its kind's wake once, under its cadence lease."""
    if not any(w["state"] == "woken" and (WAIT_KINDS.get(w["kind"]) or {}).get("wake") for w in waits):
        return
    rc, out = owner_items.run_driver(repo, "--claims")
    if rc != 0:
        print(f"{SAY} — wakes not run · --claims exited {rc} · {owner_items.read_last_line(out)}")
        return
    claims = {c[0]: c[2] for c in (ln.split("\t") for ln in out.split("\n")) if len(c) >= 3}
    for w in waits:
        name = derive_wake_name(repo, w)
        if not check_wake_due(w, claims, name):
            continue
        line = f"{SAY} — wake · {w['kind']} · {w['record']} · {w['build']}"
        if dry_run:
            print(line + " (dry-run)")
            continue
        rc, said = write_wake_lease(repo, name, "acquire")
        if rc != 0:
            print(f"{SAY} — wake skipped · {name} · {said}")
            continue
        with contextlib.chdir(repo):
            done = WAIT_KINDS[w["kind"]]["wake"](w) is True
        print(line + ("" if done else " · not done, so the next sweep runs it again"))
        rc, said = write_wake_lease(repo, name, "release", done)
        if rc != 0:
            print(f"{SAY} — wake lease not released · {name} · {said}")


def run_wait_outcome(repo, wait):
    """The outcome of `wait` run in `repo`; a refusal of the owner item is one line."""
    try:
        with contextlib.chdir(repo):
            WAIT_OUTCOMES[wait["outcome"]]["run"](wait)
    except owner_items.Refused as exc:
        print(f"{owner_items.SAY} — refused · {exc}")


def sweep_waits(repo, dry_run=False):
    """S3 to S6: wake each open wait whose record arrived, raise each past its deadline once -> the exit."""
    say = " (dry-run)" if dry_run else ""
    tag = read_node(repo, [f"+{WAIT_NS}/*:{CACHE_NS}waits/*"])
    waits = read_waits(repo)
    live = [w for w in waits if w["state"] == "open" or check_wait_raisable(w)]
    specs = sorted({derive_on_refspec(w["on"]) for w in live if w["on"] != "-"})
    triples = [x for w in live if check_wait_raisable(w)
               for s in (w["deadline-seconds"], derive_half_seconds(w)) for x in (w["ref"], w["tip"], s)]
    rc, out = run_sourced_driver(repo, SIGHT_SH, *specs, "--", *triples)
    if rc != 0:
        raise Refused(owner_items.read_last_line(out, f"the read exited {rc}"))
    passed = {(m[1], m[2]): m[3] for m in re.finditer(r"^deadline ([0-9a-f]+) ([0-9]+) ([0-9]+)$", out, re.M)}
    session, woken, raised, acted = read_session(), 0, 0, set()
    for w in live:
        tip = read_on_tip(repo, w["on"])
        if w["state"] == "open" and check_wait_arrived(w, tip):
            if not dry_run:
                rc, commit, why = write_wait_state(repo, w, "woken", tip)
                if rc != 0:
                    print(f"{SAY} — {'lost' if rc == 1 else 'not written'} · {w['id']} · {why}")
                    continue
                w.update(state="woken", tip=commit)   # the chain this wake is counted on
            woken += 1
            acted.add(w["id"])
            print(f"{SAY} — woken · {w['kind']} · {w['record']} · {w['build']}{say}")
            continue
        outcome = WAIT_OUTCOMES.get(w["outcome"])
        if not check_wait_raisable(w) or passed.get((w["tip"], w["deadline-seconds"])) != "0" or outcome is None:
            continue
        if outcome["holder-only"] and w["fleet-tag"] != tag:
            continue
        if not dry_run:
            rc, _commit, why = write_wait_state(repo, w, "raised", session)
            if rc != 0:
                print(f"{SAY} — {'lost' if rc == 1 else 'not written'} · {w['id']} · {why}")
                continue
        raised += 1
        acted.add(w["id"])
        print(f"{SAY} — raised · {w['kind']} · {w['record']} · {w['build']} · {w['outcome']}{say}")
        if outcome["run"] and not dry_run:
            run_wait_outcome(repo, w)
    for w in waits:   # raised by an earlier sweep and not ended since: that sweep's outcome did not get to its end
        if w["state"] == "raised" and (WAIT_OUTCOMES.get(w["outcome"]) or {}).get("again"):
            print(f"{SAY} — again · {w['kind']} · {w['record']} · {w['build']} · {w['outcome']}{say}")
            if not dry_run:
                run_wait_outcome(repo, w)
    run_wait_wakes(repo, waits, dry_run)
    print(f"waits — {len([w for w in waits if w['state'] == 'open'])} open · woken {woken} · raised {raised}{say}")
    still = [w for w in live if w["state"] == "open" and w["id"] not in acted]
    if any(check_half_passed(passed, w) for w in still):
        import wait_graph  # noqa: PLC0415  wait_graph.py imports this module
        wait_graph.run_wait_graph(repo, still, dry_run)
    return 0


def read_declared_utc(repo, wait):
    """The deadline of `wait`: its newest `open` commit's time plus its seconds, or `-` where none reads."""
    out = run_git(repo, "log", "--first-parent", "--format=%ct%x1f%B%x1e", "-n", "64", wait["tip"])
    for row in out.split("\x1e"):
        when, _, body = row.lstrip("\n").partition("\x1f")
        if "\nstate: open\n" in f"\n{body}\n" and when.strip().isdigit():
            return derive_utc(int(when) + int(wait["deadline-seconds"] or 0))
    return "-"


def print_waits(build, repo=None):
    """`show`: one I29 line per wait of the build, with its state -> the exit."""
    repo = repo or os.getcwd()
    if not SEGMENT_RE.fullmatch(build):
        raise Refused(f"the build {build!r} is no plain ref segment")
    read_node(repo, [f"+{WAIT_NS}/{build}/*:{CACHE_NS}waits/{build}/*"])
    for w in read_waits(repo, build):
        print(f"{SAY} — {w['kind']} · {w['record']} · {build} · deadline {read_declared_utc(repo, w)} · {w['state']}")
    return 0


def build_parser():
    ap = argparse.ArgumentParser(prog="waits.py")
    sub = ap.add_subparsers(dest="verb", required=True)
    p = sub.add_parser("declare")
    for name in ("kind", "record", "build"):
        p.add_argument(name)
    p.add_argument("--on", required=True)
    p.add_argument("--seconds", required=True)
    p.add_argument("--outcome")
    p = sub.add_parser("close")
    for name in ("kind", "record", "build"):
        p.add_argument(name)
    sub.add_parser("sweep").add_argument("--dry-run", action="store_true")
    sub.add_parser("show").add_argument("build")
    return ap


def main(argv) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", newline="\n")
    try:
        args = build_parser().parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code else 0
    try:
        if args.verb == "declare":
            return declare_wait(args.kind, args.record, args.build, args.on, args.seconds, args.outcome)
        if args.verb == "close":
            return set_wait_closed(args.kind, args.record, args.build)
        if args.verb == "sweep":
            return sweep_waits(os.getcwd(), args.dry_run)
        return print_waits(args.build)
    except Refused as exc:
        print(f"{SAY} — refused · {exc}")
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
