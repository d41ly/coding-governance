#!/usr/bin/env python3
"""release.py — a landed commit promoted through a project's environments, one pass each (DEPL-dShippedRelease-15).

    python release.py tick [--ci]                    one pass for each listed environment, in their order
    python release.py item <name> [<environment>]    one `item.release.<name>` alone, over every environment where none is named
    python release.py judge <environment> <sha> real-failure|probe-failure|undecided
    python release.py record <sha> <environment> --outcome <outcome>
    python release.py read <sha> <environment>
    python release.py environments
    each with [--root <path>]

THE PASS. `item.release.pick` takes the environment's promotion lease, the run lease `release/<environment>`, picks a landed
commit and reads the deployment id the environment holds now. An approval, the promotion, its verify, the route of a failed
verify and the record follow, each a function here of the item's own name; the loop definition's rows say which comes after
which. A step that waits for an answer prints what it waits for and exits 3, the lease kept, and the next tick of this session
takes it up again. Its working facts are the file `<git-common-dir>/release/<environment>.pick`, a convenience of this node and
never an authority: another node has none, takes a stale lease over and picks again.

THE FENCE is the engine's compare-and-swap. Each `promote` and `rollback` names the deployment id this pass itself read or
made, so a holder that was taken over changes nothing: the engine refuses it, exit 3, and the pass records nothing and leaves the
lease to whoever holds it. Where the lease still stands at the pass's epoch nobody took over: an operator moved the environment
out of band, so the lease is handed back and the next tick picks anew over what stands there (DEPL-dShippedRelease-78 S59). A
record is written only while the lease still stands at the pass's epoch.

A SWAP THAT DOES NOT RUN, the engine's exit 5, is a red and no refusal: the environment may be down, so nothing is tried again
and nobody asked, the verify is passed by, and `item.release.route` acts on it as on a failed verify. The environment then holds
the deployment before it, still running, or the one just written, down. Which one is not known here, so a rollback reads its id
anew and names it only while the lease still stands: an id read under a lease that is gone may be the next holder's.

WHAT IS READ is `release.environments`, each environment's `release.env.<environment>.engine`, `.verify` and `.production`,
`deploy.runs`, `deploy.promotion` and `deploy.on-verify-fail`, all at the landed revision, and the adapters at
`point.flow.release` of the runtime kit's registry, whose header `adapters.py` grades. An empty list runs nothing.

THE RECORDS are refs, one commit each, written once: `refs/gov/release/<sha>/<environment>` says how one promotion ended, and
`refs/gov/release-exit/<sha>` that the commit's release is over, on a `verified` at the last environment or on any other end.

A RETRY of a promotion, the pass's own and each one its owner orders, first draws one `release-retry` on the rework budget of the
build that landed the commit (DEPL-dShippedRelease-30), so a release that keeps failing is bounded by the same count as every other
repeat. A spent budget makes no attempt and asks the owner, and one that another draw holds keeps the pass waiting for its next tick.

A DEAD READ of what a release rests on, the records first among them, is neither a stop nor an environment with none: the
pick prints `nothing · dead probe` with why, promotes nothing and hands the lease over, and a rollback that cannot read
which commit was verified last halts the environment. The next tick reads anew.

A RECORD OFF THE LINE is one on a commit that the default branch, as the remote has it now, does not hold on its first-parent
line: the branch was rewritten, or a commit of another branch was released. It may be what the environment runs, so its reads end
as a dead one, in that environment alone, until a person puts the commit back or deletes the record's ref; the line names it.

Exit 0 done, nothing to do or held elsewhere; 2 a dead read, a refused read, a refused setting or a usage refusal; 3 a pass
that waits. `read` exits 1 where there is no record, and 2 with `dead probe` where the remote did not say.

WHAT IT DOES NOT CHECK: that an engine whose header says `native` or `built` compares anything; that a record's writer was the
lease's holder, since any push grant can write the ref; and an environment's state between two passes.
"""
import argparse
import contextlib
import functools
import hashlib
import os
import pathlib
import re
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).absolute().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import adapters  # noqa: E402  which puts the loop and the runtime kit on the import path
import deploy_items as di  # noqa: E402
import locks  # noqa: E402
import redaction  # noqa: E402
from loop_lib import read_items  # noqa: E402
from loop_witness import read_git  # noqa: E402

SAY = "release"
#: The cadence word of every promotion lease, and the opening of the loop definition's items this module runs.
LEASE_WORD, ITEM_HEAD = "release", "item.release."
#: The records' namespaces, their first lines and their keys in the order written, pure literals: the record kinds hold the
#: same lists.
RELEASE_NS, EXIT_NS = "release", "release-exit"
RELEASE_HEAD, EXIT_HEAD = "gov-release %(sha)s/%(environment)s", "gov-release-exit %(sha)s"
RELEASE_FIELDS = ("sha", "environment", "outcome", "deployment-id", "prior-id", "engine", "epoch", "promotion", "route",
                  "witness")
RELEASE_EXIT_FIELDS = ("sha", "outcome", "environment", "release-id")
#: How a promotion ends.
RELEASE_OUTCOMES = ("verified", "held", "rolled-forward", "rolled-back", "halted", "unverified")
#: The exits of a deploy engine: done, refused with nothing swapped, refused by its compare-and-swap, unreachable, which any
#: exit that is none of these is too, and written, a swap that was made and does not run, which only a verb that swaps answers.
DONE, REFUSED, STALE, UNREACHABLE, WRITTEN = 0, 2, 3, 4, 5
#: What a failed call is called in the line that names it.
FAILED_WORDS = {REFUSED: "refused", UNREACHABLE: "unreachable", WRITTEN: "written and not running"}
#: The verbs of an engine that answer a deployment id, and what such an answer is: one line of one word. An environment that
#: holds nothing answers `none`.
READ_VERBS, DEPLOYMENT_ID = ("read-current", "read-back"), re.compile(r"[!-~]{1,200}")
#: The owner items, each with its options, the last recommended: the one that moves nothing in the environment, since silence
#: takes it.
OPTIONS = {"release-approval": ("approve", "refuse"), "release-operator": ("promoted", "refuse"),
           "release-halted": ("resume", "keep-halted")}
RETRY_ITEM, AGAIN, UNVERIFY = "release-retry", {"promote": "retry", "verify": "verify-again"}, "record-unverified"
#: What a pass keeps about the retry of its promotion: none is under way, one is owed and not yet drawn on the budget, or it is
#: drawn and not yet made, so a pass cut off in between neither tries without a draw nor draws twice for one try.
RETRY_NONE, RETRY_OWED, RETRY_DRAWN = "-", "owed", "drawn"
#: What `gov-deployer` answers about a verify that needs judgment.
JUDGMENTS = ("real-failure", "probe-failure", "undecided")
#: A daily period of the cadence point, whose run lease sits beside the environments' own.
PERIOD_NAME = re.compile(r"\d{4}-\d{2}-\d{2}")
#: The seconds after which another run's hold on a pass of this node is read as a killed one's: longer than two tries of a
#: promotion, its verify and a rollback may take.
PASS_LOCK_STALE_S = 5 * adapters.RUN_BOUND_S
#: The driver's calls, each sourced by `run_queue_driver`: the landings and this module's records in one read; the lease taken,
#: a stale one taken over, after a read of it, since an act the remote does not answer is queued here and would hold the
#: environment later for a pass that never ran; one other act on it; and one record written where its ref does not exist, or
#: the commit of the one that stands.
READ_REFS_SH = r'''load_driver_conf || exit 2
[ "$RUN_CLAIMS" = on ] || { echo "RUN_CLAIMS is off, so no landing and no lease is read"; exit 2; }
read_gov_namespace quiet refs/gov/landing refs/gov/release refs/gov/release-exit || { echo "$GN_WHY"; exit 2; }
rm -rf "$GN_DIR"
'''
TAKE_LEASE_SH = r'''load_driver_conf || exit 2
run_promotion_lease() {
  said=$( ( main --lease "$1" run "$2" "$3" ) 2>/dev/null ) || :
  said=${said//$'\r'/}; said=${said##*$'\n'}
}
run_promotion_lease status "$2" "$3"
case "$said" in "lease not written — "*|"") printf '%s\n' "${said:-the lease does not read}"; exit 0 ;; esac
run_promotion_lease acquire "$2" "$3"
case "$said" in "lease refused — live-holder · "*"$LEASE_STALE_HINT") run_promotion_lease take-over "$2" "$3" ;; esac
printf '%s\n' "${said:-the lease verb printed nothing}"
'''
LEASE_ACT_SH = '( load_driver_conf && main --lease "$2" run "$3" "$4" ) 2>/dev/null'
WRITE_RECORD_SH = r'''load_driver_conf || exit 2
[ "$RUN_CLAIMS" = on ] || { echo "RUN_CLAIMS is off, so no record is written"; exit 2; }
for try in 1 2; do
  read_landing_ref "$2" "$3" || { echo "$LANDING_WHY"; exit 2; }
  [ -z "$LANDING_TIP" ] || { echo "tip $LANDING_TIP"; exit 0; }
  write_landing_ref "$2" "" "$4" "$3" && rc=0 || rc=$?
  [ "$rc" != 0 ] || { echo "tip $(GIT rev-parse --verify -q "refs/gov/remote/$3/$2^{commit}")"; exit 0; }
  [ "$rc" = 1 ] || break
done
echo "$GOVREF_WHY"; exit 2
'''


class ReleaseReadDead(ValueError):
    """A read that a release rests on did not answer, or named a release the line does not hold: neither a stop nor an
    environment that holds no release."""


def print_step(environment, *parts):
    """One `release —` line of an environment's pass."""
    print("%s — %s" % (SAY, " · ".join((environment, *parts))), flush=True)


# ------------------------------------------------------------------------------------------- the environments
def check_environment_name(name, root):
    """Why `name` is no environment, or None: git refuses it as the segment of a ref its lease and records need, or it is
    spelled as a day, which is the lease of the release program's own daily run."""
    if read_git(root, "check-ref-format", "refs/gov/%s/x/%s" % (RELEASE_NS, name))[0] != 0:
        return "git refuses it as a ref segment"
    return "it is spelled as a day, whose lease is the daily run's" if PERIOD_NAME.fullmatch(name) else None


def read_environments(root):
    """The environments of `release.environments` in their order, which is the order of promotion. ValueError on a name
    `check_environment_name` refuses, and on a value that does not resolve."""
    names = di.read_policy_value("release.environments", root)
    for name in names:
        why = check_environment_name(name, root)
        if why:
            raise ValueError("release.environments names %s, and %s" % (name, why))
    return names


def read_environment_value(environment, fact, root):
    """The value of `release.env.<environment>.<fact>`, a name that is no bare TOML key quoted."""
    segment = environment if re.fullmatch(r"[A-Za-z0-9_-]+", environment) else '"%s"' % environment
    return di.read_policy_value("release.env.%s.%s" % (segment, fact), root)


def resolve_environment_adapter(environment, fact, root):
    """The adapter row `release.env.<environment>.<fact>` names, `fact` `engine` or `verify`. ValueError naming the key where
    it is unset, and where the row is missing or its header is refused."""
    key, name = "release.env.%s.%s" % (environment, fact), read_environment_value(environment, fact, root)
    if not name:
        raise ValueError("%s is not set, so %s has no adapter to %s with" % (
            key, environment, "promote" if fact == "engine" else "verify"))
    try:
        return adapters.resolve_adapter(di.RELEASE_POINT, name, {"engine": "deploy-engine", "verify": "verify"}[fact])
    except ValueError as e:
        raise ValueError("%s names %s: %s" % (key, name, e)) from None


def resolve_engine(environment, root):
    """The environment's engine row. ValueError where `check_engine_runs` refuses it under this project's `deploy.runs`."""
    row = resolve_environment_adapter(environment, "engine", root)
    why = adapters.check_engine_runs(row, di.read_policy_value("deploy.runs", root))
    if why:
        raise ValueError(why)
    return row


# ------------------------------------------------------------------------------------- the pass's working file
def resolve_pass_path(environment, root, kind="pick"):
    """This node's file of the environment's pass, or with `kind` `verify` of what its verify said."""
    return di.resolve_common_dir(root) / di.RELEASE_DIR / ("%s.%s" % (environment, kind))


def read_pass(environment, root):
    """The facts of the pass under way in `environment`, {} for none."""
    path = resolve_pass_path(environment, root)
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    return dict(ln.split(": ", 1) for ln in text.splitlines() if ": " in ln)


def write_pass(environment, held, root, **facts):
    """The pass `held` with `facts` set, an underscore in a name read as a dash, on this node's disk whole or not at all."""
    held.update({key.replace("_", "-"): value for key, value in facts.items()})
    path = resolve_pass_path(environment, root)
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_name("%s.%d.tmp" % (path.name, os.getpid()))
    part.write_bytes("".join("%s: %s\n" % pair for pair in held.items()).encode("utf-8"))
    os.replace(part, path)


def remove_pass(environment, root):
    """The pass's files gone: it ended, or it is no longer this holder's."""
    for kind in ("pick", "verify"):
        resolve_pass_path(environment, root, kind).unlink(missing_ok=True)


def read_pass_owed(environment, root):
    """`read_pass`, ValueError where no commit is picked."""
    held = read_pass(environment, root)
    if not held.get("sha"):
        raise ValueError("%s has no pass under way: nothing is picked" % environment)
    return held


# ------------------------------------------------------------------------------------------------- the lease
def run_lease_act(act, environment, root):
    """The last line of `--lease <act> run release <environment>`. ValueError where the driver printed none."""
    _rc, said = di.run_queue_driver(root, LEASE_ACT_SH, act, LEASE_WORD, environment)
    return said[-1]


def check_lease_held(environment, epoch, root):
    """Whether the environment's lease still stands at `epoch`, live: a take-over moves the epoch, and so does a hand-over
    taken up. ValueError where the lease does not read, which is no answer."""
    said = run_lease_act("status", environment, root).split("\t")
    if len(said) < 6:
        if said[0].startswith("lease — none"):
            return False
        raise ValueError("the lease of %s does not read: %s" % (environment, said[0]))
    return (said[3], said[5]) == ("live", epoch)


def run_lease_release(environment, root):
    """The environment's lease handed over, its status `released`, so the next pass of any node takes it. ValueError where it
    was not."""
    said = run_lease_act("release", environment, root)
    if " · released · " not in said:
        raise ValueError("the lease of %s is not released: %s" % (environment, said))


def run_stale_drop(environment, held, root):
    """The end of a pass whose compare-and-swap the engine refused -> `dropped`. The pass is over, and nothing is recorded; its lease is
    handed back where it still stands at the pass's epoch, read anew, since no other holder is there to do it."""
    print_step(environment, "stale", "compare-and-swap refused")
    remove_pass(environment, root)
    if check_lease_held(environment, held["epoch"], root):
        run_lease_release(environment, root)
        print_step(environment, "lease handed back", "%s was moved with no pass of ours, and the next tick picks anew" % environment)
    return "dropped"


# ----------------------------------------------------------------------------------------------- the records
def run_driver_read(root, script, *args):
    """`(exit, its lines)` of the driver's `script`, one that reads the remote: a call cut off at its bound is no answer, as one
    whose remote did not answer is, and never a refusal of what was read."""
    try:
        return di.run_queue_driver(root, script, *args)
    except ValueError as e:
        return di.EXIT_REFUSED, [str(e)]


@functools.lru_cache(maxsize=None)   # a walk asks it of every commit of the line, and git answers once
def derive_environment_segment(environment):
    """The last segment of a release record's ref: a name that is a legal ref segment as itself, and any other, an artifact's
    address among them, as `env-` and the first 12 hex digits of its SHA-256, its record's `environment` key carrying the
    name."""
    legal = "/" not in environment and re.fullmatch(r"[!-~]+", environment) and read_git(
        HERE, "check-ref-format", "refs/gov/%s/x/%s" % (RELEASE_NS, environment))[0] == 0
    return environment if legal else "env-" + hashlib.sha256(environment.encode("utf-8")).hexdigest()[:12]


def derive_release_ref(sha, environment):
    """The ref of the release record of (`sha`, `environment`)."""
    return "refs/gov/%s/%s/%s" % (RELEASE_NS, sha, derive_environment_segment(environment))


def read_record(space, tail, head, keys, root, at=None):
    """`(state, got)` of the record at `refs/gov/<space>/<tail>`, in the states of `read_landing`: `recorded` with its fields,
    `absent` with None, `refused` with why its text is no record, `dead probe` with why nothing was read. `at` names its commit
    where the caller has just fetched it, `-` for none."""
    try:
        if at is None:
            rc, said = run_driver_read(root, di.READ_LANDING_SH, tail, space)
            if rc != 0:
                return di.DEAD, said[-1]
            at = said[-1].removeprefix("tip ")
        if at == "-":
            return di.ABSENT, None
        text, why = di.read_record_message(root, at, 2)   # its commit was fetched by name, so one failure is asked again
        if text is None:
            return di.DEAD, "the record's commit %s does not read: %s" % (at[:8], why)
        fields = di.parse_record_body(head, keys, text)
    except LookupError as e:
        return di.DEAD, str(e)
    except ValueError as e:
        return di.REFUSED, str(e)
    if fields["outcome"] not in RELEASE_OUTCOMES:
        return di.REFUSED, "its outcome %s is none of %s" % (fields["outcome"][:40], ", ".join(RELEASE_OUTCOMES))
    return di.RECORDED, fields


def read_release(sha, environment, root, at=None):
    """`read_record` of the release of the full `sha` into `environment`, `refused` too where the text names another. It does
    not check who wrote it."""
    tail = derive_release_ref(sha, environment).split("/", 3)[3]
    state, got = read_record(RELEASE_NS, tail, RELEASE_HEAD, RELEASE_FIELDS, root, at)
    if state == di.RECORDED and (got["sha"], got["environment"]) != (sha, environment):
        return di.REFUSED, "it names %s in %s" % (got["sha"][:8], got["environment"])
    return state, got


def write_record(space, tail, head, keys, fields, root):
    """The record of `fields` at `refs/gov/<space>/<tail>`, through the driver's one writer and so the record door, unless one
    stands there -> `(its commit, its fields)`, the ones that stand. ValueError where neither is so."""
    rc, said = di.run_queue_driver(root, WRITE_RECORD_SH, tail, space, di.render_record_body(head, keys, fields))
    if rc != 0:
        raise ValueError("the record refs/gov/%s/%s is not written: %s" % (space, tail, said[-1]))
    at = said[-1].removeprefix("tip ")
    state, got = read_record(space, tail, head, keys, root, at)
    if state != di.RECORDED:
        raise ValueError("the record refs/gov/%s/%s stands and is %s: %s" % (space, tail, state, got))
    return at, got


def write_release(sha, environment, fields, root):
    """The one release record of (`sha`, `environment`), `fields` its values and `-` for each it leaves out -> the record's
    commit, the standing one where the same outcome is recorded already. ValueError on an outcome that is none of
    `RELEASE_OUTCOMES`, on a sha that is no full commit id, and where another outcome stands, which nothing rewrites."""
    if fields.get("outcome") not in RELEASE_OUTCOMES:
        raise ValueError("the outcome %s is none of %s" % (fields.get("outcome"), ", ".join(RELEASE_OUTCOMES)))
    if not environment.strip():
        raise ValueError("a release names its environment")
    full = di.resolve_full_sha(sha, root)
    whole = {**dict.fromkeys(RELEASE_FIELDS, "-"), **fields, "sha": full, "environment": environment}
    at, got = write_record(RELEASE_NS, derive_release_ref(full, environment).split("/", 3)[3], RELEASE_HEAD, RELEASE_FIELDS,
                           whole, root)
    if got["outcome"] != whole["outcome"] or got["environment"] != environment:
        raise ValueError("the release of %s into %s is recorded %s already, and a record is written once" % (
            full[:8], got["environment"], got["outcome"]))
    print_step(environment, "recorded", full[:8], whole["outcome"])
    return at


def write_release_exit(sha, outcome, environment, release_id, root):
    """The exit record of the release of `sha`: how it ended, where, and the commit of the release record that says so. The
    first one stands, since a commit's release ends once -> its commit."""
    at, got = write_record(EXIT_NS, sha, EXIT_HEAD, RELEASE_EXIT_FIELDS, {
        "sha": sha, "outcome": outcome, "environment": environment, "release-id": release_id}, root)
    print_step(got["environment"], "exit", sha[:8], got["outcome"])
    return at


def check_exit_owed(environment, outcome, root):
    """Whether a release that ended `outcome` in `environment` is over: any end but `verified`, or that in the last one."""
    return outcome != "verified" or environment == read_environments(root)[-1]


# ---------------------------------------------------------------------------------------------- owner's answers
def derive_item_key(held, environment, *more):
    """The key of an owner item of a pass: the commit's first 8 digits, the environment and what tells two such items apart."""
    return " ".join((held["sha"][:8], environment, *more))


def read_owner_answer(kind, options, key, held, root):
    """The option of `options` that the owner item `kind` under `key` was answered, None while it is open. Where there is none
    it is raised, the last option recommended. ValueError where it is neither raised nor open."""
    found = di.read_build_items(kind, held["build"], root, key)
    if not found:
        rc, said = di.run_runtime_verb(root, "owner_items.py", "raise", kind, held["build"], "--option", *options,
                                       "--recommend", options[-1], "--key", key)
        print("\n".join(said))
        if rc != 0:
            raise ValueError("the owner item %s of %s is not raised: %s" % (kind, key, said[-1]))
        return None
    return found[-1][1] if found[-1][1] in options else None


def read_retry_answer(what, environment, held, root):
    """What the owner says of a `what`, `promote` or `verify`, that failed twice or gave no answer: `AGAIN`'s word for it, or
    `UNVERIFY`; None while the item is open, its line printed. The verify's item has a key of its own, since a commit whose
    promotion was asked about may be asked about again, and so has each one after an order that a spent budget could not follow."""
    answer = read_owner_answer(RETRY_ITEM, (AGAIN[what], UNVERIFY), derive_item_key(
        held, environment, *(["verify"] if what == "verify" else [held["turn"]] if held.get("turn") else [])), held, root)
    if answer is None:
        write_pass(environment, held, root, asked=what)
        print_step(environment, "held", "%s of %s waits for an owner" % (what, held["sha"][:8]))
    return answer


# ------------------------------------------------------------------------------------------------- the engine
def run_engine_verb(row, verb, args, root):
    """`(exit, the deployment id or None)` of the engine `row`'s `verb` with `args`, the one caller of an engine: `DONE`,
    `REFUSED`, `STALE`, `WRITTEN` or `UNREACHABLE`, as any other exit is, a run cut off and one that never started among them. A
    verb of `READ_VERBS` writes nothing, so its `WRITTEN` is unreachable, and so is an answer of it that is not one word: an id
    nobody can read is never an empty one."""
    rc, out, err = adapters.run_adapter_argv(row, "run", (verb, *args), root)
    said = [ln.strip() for ln in out.splitlines() if ln.strip()]
    at = said[0] if len(said) == 1 and DEPLOYMENT_ID.fullmatch(said[0]) else None
    if rc not in (DONE, REFUSED, STALE, UNREACHABLE, WRITTEN) or verb in READ_VERBS and (
            rc == WRITTEN or rc == DONE and at is None):
        why = "its answer is no deployment id" if rc == DONE else "exit %d" % rc
        rc = UNREACHABLE
    else:
        why = ""
    if rc not in (DONE, STALE) and not (verb == "read-back" and rc == REFUSED):
        last = (err.strip().splitlines() or [why])[-1]
        print("%s — engine %s · %s · %s%s" % (SAY, row["name"], verb, FAILED_WORDS[rc],
                                              " · %s" % redaction.render_redacted(last) if last else ""), flush=True)
    return rc, at


def run_engine_move(row, verb, environment, sha, expect, held, root, tries=2):
    """`verb`, `promote` or `rollback`, of `sha` into `environment` over the deployment `expect` -> `(word, the id it left)`:
    `done`; `stale` where the engine refused the compare-and-swap; `written` where it swapped and that does not run, which is
    never tried again; `failed` where every one of `tries` was refused or unreachable, or what the engine then runs could not be read
    back. An environment that runs `sha` already is done, but only while the lease stands, since a holder taken over reads
    another's work there.

    `expect` None is an environment whose last swap was written and does not run. Each try reads the id it holds now, `lost`
    where the lease is gone by then, and always asks for the swap: a `sha` that still runs there is not what was written."""
    for _try in range(tries):
        over = expect
        if expect is None:
            rc, over = run_engine_verb(row, "read-current", (environment,), root)
            if rc != DONE:
                continue
            if not check_lease_held(environment, held["epoch"], root):
                return "lost", None
            print_step(environment, verb, "over %s" % over)
        else:
            rc, at = run_engine_verb(row, "read-back", (environment, sha), root)
            if rc == DONE and check_lease_held(environment, held["epoch"], root):
                return "done", at
        rc, _at = run_engine_verb(row, verb, (environment, sha, "--expect", over), root)
        if rc in (STALE, WRITTEN):
            return {STALE: "stale", WRITTEN: "written"}[rc], None
        if rc == DONE:
            rc, at = run_engine_verb(row, "read-back", (environment, sha), root)
            return ("done", at) if rc == DONE else ("failed", None)
    return "failed", None


# -------------------------------------------------------------------------------------------------- the walk
def check_releases_placed(environment, line, releases):
    """`ReleaseReadDead` where a release record of `environment` among `releases` is on a commit that `line` does not hold, as a
    default branch that was rewritten leaves it, or a release of a commit of another branch: whether it is newer than the commits
    of the line is not known, so the environment has no stop and no floor. The records of other environments are not its own."""
    segment, placed = derive_environment_segment(environment), set(line)
    off = sorted(tail for tail in releases if tail.partition("/")[2] == segment and tail.partition("/")[0] not in placed)
    if off:
        raise ReleaseReadDead("%s off this clone's line, the default branch as the remote has it now%s: put the commit back on "
                              "that branch, or delete refs/gov/%s/%s from the remote" % (off[0][:8], ", and %d more like it" % (
                                  len(off) - 1) if off[1:] else "", RELEASE_NS, off[0]))


def read_release_line(environment, root):
    """`(commits, landings, releases, exits)`: the default branch's first-parent line as the remote advertises it now, newest
    first, then the commit of each landing record by its sha, of each release record by its ref under the namespace, and of
    each exit record by its sha, all read in one fetch, so a node that never fetched them reads what every other does. The line
    is read after the records, so a commit that lands between the two is on it.
    `ReleaseReadDead` where the remote or git does not answer, which is never an empty line, a walk of the line past
    `READ_BOUND_S` seconds and one that names no commit among them, where the line does not hold a
    release of `environment`, as `check_releases_placed` says, and first of all where the clone is shallow: a release under the cut
    would read as none, or as one off the line (DEPL-dShippedRelease-144 S29)."""
    rc, shallow = read_git(root, "rev-parse", "--is-shallow-repository")
    if rc != 0 or shallow != "false":
        raise ReleaseReadDead("shallow clone · the default branch's line is cut short here: run git fetch --unshallow" if rc == 0 else
                              "whether this clone holds the whole history does not read: git exited %d" % rc)
    rc, said = run_driver_read(root, READ_REFS_SH)
    if rc != 0:
        raise ReleaseReadDead("the landings and the releases do not read: %s" % said[-1])
    tip, why = di.read_advertised_tip(root)
    if not tip:
        raise ReleaseReadDead("the default branch does not read: %s" % why)
    rc, line = di.run_remote_git(root, di.READ_BOUND_S, "rev-list", "--first-parent", tip, "--")   # the one bounded git, whatever it asks
    if rc != 0 or not line.strip():
        raise ReleaseReadDead("the line of %s does not read: git rev-list %s" % (tip[:8], "exited %d" % rc if rc else "named no commit"))
    held = {"landing": {}, RELEASE_NS: {}, EXIT_NS: {}}
    rc, rows = read_git(root, "for-each-ref", "--format=%(refname) %(objectname)", *(
        "refs/gov/remote/%s/" % space for space in held))
    if rc != 0:
        raise ReleaseReadDead("the landings and the releases fetched here do not read: git exited %d" % rc)
    for row in rows.splitlines():
        name, at = row.split(" ")
        space, tail = name.split("/", 4)[3:]
        held[space][tail] = at
    check_releases_placed(environment, line.split(), held[RELEASE_NS])
    return line.split(), held["landing"], held[RELEASE_NS], held[EXIT_NS]


def read_line_release(sha, environment, releases, root):
    """The fields of the release record of `sha` in `environment` among `releases`, None where there is none. ValueError where
    one stands and is no record, `ReleaseReadDead` where it does not read: a commit nobody can say the end of is neither one the
    environment has nor one it is without."""
    at = releases.get(derive_release_ref(sha, environment).split("/", 3)[3])
    if not at:
        return None
    state, got = read_release(sha, environment, root, at)
    if state != di.RECORDED:
        raise (ReleaseReadDead if state == di.DEAD else ValueError)("the release of %s into %s is %s: %s" % (
            sha[:8], environment, state, got))
    return got


def check_line_green(sha, at, root):
    """The landing record of `sha`, whose commit is `at`, where its full bar is green, else None, a record that no landing
    bears out named. `ReleaseReadDead` where the record or the verdict did not read, since neither no nor yes was said."""
    for what, (state, got) in (("landing record", di.read_landing(sha, root, at)),
                               ("core verdict", di.read_core_verdict(sha, root))):
        if state == di.DEAD:
            raise ReleaseReadDead("the %s of %s does not read: %s" % (what, sha[:8], got))
        if state == di.REFUSED:
            print("%s — %s passed over · its %s is refused: %s" % (SAY, sha[:8], what, got))
        if state != di.RECORDED:
            return None
        if what == "landing record":
            landing = got
        elif got["verdict"] != "GREEN":
            return None
    return landing


def read_pick_candidate(environment, before, root):
    """`(landing, newest)`: the landing record of the newest commit of the first-parent line that is green and that
    `environment` is without, among those verified in the environment `before` it where there is one, else None; and `(sha,
    fields)` of the newest commit that has a release record here, else None. The walk ends there, whatever the record's
    outcome, so it never goes under `derive_pick_floor`: every commit under it was passed over by that release and is
    superseded here. One under a `rolled-forward` is older than what the environment runs. An environment with no record has
    no such end, and takes the newest green commit alone. A record that does not read raises, as `read_line_release` says."""
    line, landings, releases, exits = read_release_line(environment, root)
    landing = None
    for sha in line:
        got = read_line_release(sha, environment, releases, root)
        if got:
            if check_exit_owed(environment, got["outcome"], root) and sha not in exits:   # a pass killed before its last write
                write_release_exit(sha, got["outcome"], environment,
                                   releases[derive_release_ref(sha, environment).split("/", 3)[3]], root)
            return landing, (sha, got)
        if landing or sha not in landings:
            continue
        if before and (read_line_release(sha, before, releases, root) or {}).get("outcome") != "verified":
            continue
        landing = check_line_green(sha, landings[sha], root)
    return landing, None


def derive_pick_floor(environment, root):
    """The floor of `environment`: the newest commit of the first-parent line whose release there reads `verified`, else None.
    No other outcome sets it. No pick goes to it or under it, and a rollback goes back to it. `ReleaseReadDead` where the records
    do not read, or one is on a commit off the line, which is no answer that there is none."""
    line, _landings, releases, _exits = read_release_line(environment, root)
    return next((sha for sha in line if (read_line_release(sha, environment, releases, root) or {}).get("outcome") ==
                 "verified"), None)


# ------------------------------------------------------------------------------------------------- the items
def check_approval_owed(environment, root):
    """Whether promoting into `environment` waits for the owner, by `deploy.promotion`."""
    value = di.read_policy_value("deploy.promotion", root)
    return value == "owner-approves-each" or (
        value == "owner-approves-prod" and read_environment_value(environment, "production", root) == "true")


def run_release_pick(environment, root):
    """`item.release.pick`: the environment's lease taken, a stale one taken over, and under it the newest landed commit it is
    without, with the deployment id it holds now -> `owed` or `none-owed`, as `deploy.promotion` says; `skip` where the lease is
    held elsewhere or the environment is halted; `nothing`, the lease handed over and the release that ended the walk named,
    where there is one. The pass this node had under way at the same epoch goes on instead. Every setting and both adapters
    are read, and both probes run, before the lease is asked for. ValueError on a refusal and `ReleaseReadDead` on a read that did
    not answer, the lease handed over where it was taken for nothing. Where the remote does not take that either, a line says so
    and the first reason stands."""
    names = read_environments(root)
    if environment not in names:
        raise ValueError("%s is no environment of release.environments" % environment)
    engine, verify = resolve_engine(environment, root), resolve_environment_adapter(environment, "verify", root)
    owed = "owed" if check_approval_owed(environment, root) else "none-owed"
    for row, words in ((engine, (environment,)), (verify, ())):
        why = adapters.check_adapter_probe(row, root, words)
        if why:
            raise ValueError("the %s adapter %s cannot answer: %s" % (row["kind"], row["name"], why))
    said = di.run_queue_driver(root, TAKE_LEASE_SH, LEASE_WORD, environment)[1][-1]
    took = re.fullmatch(r"lease — run/%s/%s · (?!queued |follow-leases ).* · epoch (\d+)" % (
        LEASE_WORD, re.escape(environment)), said)
    if not took:
        if said.startswith("lease refused — live-holder · "):
            print_step(environment, "skip", "held elsewhere")
            return "skip"
        raise ValueError("the lease of %s is not taken: %s" % (environment, said))
    held = read_pass(environment, root)
    if held.get("epoch") == took[1]:
        print_step(environment, "resumed", held["sha"][:8])
        return owed
    remove_pass(environment, root)
    try:
        before = names[names.index(environment) - 1] if names.index(environment) else None
        landing, newest = read_pick_candidate(environment, before, root)
        halted = newest and newest[1]["outcome"] == "halted" and not check_halt_over(environment, newest[0], root)
        rc, at = (DONE, None) if halted or not landing else run_engine_verb(engine, "read-current", (environment,), root)
        if rc != DONE:
            raise ValueError("the deployment %s holds now does not read, so nothing is picked" % environment)
    except (ValueError, LookupError):
        try:
            run_lease_release(environment, root)
        except ValueError as e:
            print_step(environment, str(e))
        raise
    if at is None:
        run_lease_release(environment, root)
        print_step(environment, *(("skip", "halted at %s, and no owner answered resume" % newest[0][:8]) if halted else (
            "nothing", *(("stopped at %s" % newest[0][:8], newest[1]["outcome"]) if newest else ()))))
        return "skip" if halted else "nothing"
    write_pass(environment, {}, root, sha=landing["sha"], id=at, epoch=took[1], build=landing["builds"].split()[0],
               engine=engine["name"])
    print_step(environment, "picked", landing["sha"][:8], "over %s" % at)
    return owed


def check_halt_over(environment, sha, root):
    """Whether the owner answered `resume` to the halt of `environment` at `sha`. An item that is open, or answered to stay
    halted, by the owner or by silence, keeps it. `ReleaseReadDead` where the landing or the mailbox does not read, since an
    answer nobody read is neither."""
    state, landing = di.read_landing(sha, root)
    if state != di.RECORDED:
        raise (ReleaseReadDead if state == di.DEAD else ValueError)("the landing of %s, where %s is halted, is %s: %s" % (
            sha[:8], environment, state, landing))
    try:
        found = di.read_build_items("release-halted", landing["builds"].split()[0], root,
                                    derive_item_key({"sha": sha}, environment))
    except ValueError as e:
        raise ReleaseReadDead("whether an owner resumed %s does not read: %s" % (environment, e)) from None
    return any(option == "resume" for _id, option in found)


def run_release_auto(environment, root):
    """`item.release.approve-auto`: the pick passes on its green verdict, `deploy.promotion`'s value kept -> `pass`. ValueError
    where the owner's approval is owed, so the item run by hand passes nothing the policy holds."""
    held = read_pass_owed(environment, root)
    if not held.get("approval"):
        if check_approval_owed(environment, root):
            raise ValueError("deploy.promotion leaves %s to the owner" % environment)
        write_pass(environment, held, root, approval="auto", promotion=di.read_policy_value("deploy.promotion", root))
    return "pass"


def run_release_approval(environment, root):
    """`item.release.approve-owner`: the owner's answer on this commit and environment -> `approved`, or `refused` with the
    outcome `held`; None while the item is open."""
    held = read_pass_owed(environment, root)
    if held.get("approval"):
        return "refused" if held["approval"] == "refused" else "approved"
    answer = read_owner_answer("release-approval", OPTIONS["release-approval"], derive_item_key(held, environment), held, root)
    if answer is None:
        print_step(environment, "held", "%s waits for an approval" % held["sha"][:8])
        return None
    word = {"approve": "approved", "refuse": "refused"}[answer]
    write_pass(environment, held, root, approval=word, promotion=di.read_policy_value("deploy.promotion", root),
               **({"outcome": "held"} if word == "refused" else {}))
    print_step(environment, word, held["sha"][:8])
    return word


def run_operator_promote(environment, engine, held, root):
    """The promotion the operator runs by hand: asked for by an owner item, and believed only once the engine reads the commit
    back -> the word of `run_release_promote`. ValueError where the engine does not answer, which is asked again."""
    answer = read_owner_answer("release-operator", OPTIONS["release-operator"], derive_item_key(held, environment), held, root)
    if answer is None:
        print_step(environment, "held", "the operator promotes %s over %s" % (held["sha"][:8], held["id"]))
        return None
    rc, at = run_engine_verb(engine, "read-back", (environment, held["sha"]), root) if answer == "promoted" else (REFUSED, None)
    if rc == UNREACHABLE:
        raise ValueError("whether %s runs in %s is not read back" % (held["sha"][:8], environment))
    if rc == DONE:
        write_pass(environment, held, root, deployment_id=at)
        print_step(environment, "promoted", held["sha"][:8], "by the operator, as %s" % at)
        return "promoted"
    write_pass(environment, held, root, outcome="unverified")
    print_step(environment, "unverified", "the operator answered %s and %s runs another commit" % (answer, environment))
    return "unverified"


def run_retry_draw(environment, held, root):
    """One `release-retry` drawn on the budget of the build that landed the pass's commit, by the loop kit's `budget.py draw`, which
    names the build of the first landing where that build is a patch -> whether it was drawn, False for a spent budget, or None
    where another draw or a live run holds that budget's lease, which the next tick asks again. ValueError on a draw refused or not
    answered."""
    rc, said = di.run_kit_verb(root, "loop", "budget.py", "draw", "--build", held["build"], "--cause", "release-retry",
                               "--item", ITEM_HEAD + "promote")
    print_step(environment, "retry", held["sha"][:8], said[0])
    if rc not in (0, 3, 4):
        raise ValueError("the retry of %s into %s is not drawn, so it is not made: %s" % (held["sha"][:8], environment, said[0]))
    return {0: True, 3: False}.get(rc)


def run_promote_tries(environment, engine, held, root):
    """The engine's `promote` of the pass tried until it does not fail, twice at most, each try but the first of a commit drawn on
    the budget before it is made, so both tries an owner orders are -> `run_engine_move`'s answer; `("spent", None)` where no draw
    is left for the next one, which is then not made; None where the draw has to wait. An environment that turns out to run the
    commit already, while the lease stands, needs no retry, so nothing is drawn for one. A pass that finds a try owed makes that
    one alone."""
    owed = held.get("retry", RETRY_NONE) != RETRY_NONE
    for again in (True,) if owed else (held.get("asked") == "promote", True):
        if again and held.get("retry") != RETRY_DRAWN:
            rc, at = run_engine_verb(engine, "read-back", (environment, held["sha"]), root)
            if rc == DONE and check_lease_held(environment, held["epoch"], root):
                write_pass(environment, held, root, retry=RETRY_NONE)
                return "done", at
            write_pass(environment, held, root, retry=RETRY_OWED)
            drawn = run_retry_draw(environment, held, root)
            if drawn is None:
                return None
            write_pass(environment, held, root, retry=RETRY_DRAWN if drawn else RETRY_NONE)
            if not drawn:
                return "spent", None
        word, at = run_engine_move(engine, "promote", environment, held["sha"], held["id"], held, root, tries=1)
        write_pass(environment, held, root, retry=RETRY_NONE)
        if word != "failed":
            break
    return word, at


def run_release_promote(environment, root):
    """`item.release.promote`: the picked commit promoted over the deployment id read at the pick -> `promoted`; `dropped`
    where the compare-and-swap was refused, by `run_stale_drop`; `red` where the engine wrote it
    and it does not run, kept as the pass's verdict with no deployment id; `unverified` where the engine refused or did not
    answer twice and the owner says to record it so, or said to try again and it failed again; None while that is asked, or while
    a retry waits for its draw. Each retry draws first, by `run_promote_tries`, and one that finds the budget spent asks the owner
    and tries nothing, as often as that owner orders it (DEPL-dShippedRelease-30 S6)."""
    held = read_pass_owed(environment, root)
    if held.get("deployment-id"):
        return "promoted"
    if held.get("verdict") == "red":
        return "red"
    if held.get("approval") not in ("auto", "approved"):
        raise ValueError("%s is not approved into %s" % (held["sha"][:8], environment))
    engine = resolve_engine(environment, root)
    if di.read_policy_value("deploy.runs", root) == "operator":
        return run_operator_promote(environment, engine, held, root)
    answer = read_retry_answer("promote", environment, held, root) if held.get("asked") == "promote" else AGAIN["promote"]
    if answer is None:
        return None
    if answer == AGAIN["promote"]:
        made = run_promote_tries(environment, engine, held, root)
        if made is None:
            return None
        word, at = made
        while word == "spent":
            answer = read_retry_answer("promote", environment, held, root)
            if answer != AGAIN["promote"]:
                break
            write_pass(environment, held, root, turn=str(int(held.get("turn", "0")) + 1))
        if word == "spent" and answer is None:
            return None
        if word == "stale":
            return run_stale_drop(environment, held, root)
        if word == "done":
            write_pass(environment, held, root, deployment_id=at)
            print_step(environment, "promoted", held["sha"][:8], "as %s" % at)
            return "promoted"
        if word == "written":
            write_pass(environment, held, root, verdict="red")
            print_step(environment, "red", held["sha"][:8], FAILED_WORDS[WRITTEN])
            return "red"
        if word == "failed" and held.get("asked") != "promote" and read_retry_answer("promote", environment, held, root) is None:
            return None
    write_pass(environment, held, root, outcome="unverified")
    print_step(environment, "unverified", "%s was not promoted" % held["sha"][:8])
    return "unverified"


def run_verify_adapter(environment, sha, root):
    """`(exit, what it said)` of the environment's verify adapter on `sha`, the text redacted."""
    row = resolve_environment_adapter(environment, "verify", root)
    rc, out, err = adapters.run_adapter_argv(row, "run", (environment, sha), root)
    return rc, redaction.render_redacted(out + err)


def set_verify_verdict(environment, held, word, root):
    """The verdict `word` of the pass's verify kept, with the outcome it settles -> `word`."""
    write_pass(environment, held, root, verdict=word, judgment="-",
               **({"outcome": {"green": "verified", "unverified": "unverified"}[word]} if word != "red" else {}))
    print_step(environment, "verify", held["sha"][:8], word)
    return word


def run_dead_verify(environment, held, root):
    """The route of a verify that gave no verdict: the owner's item, whose answer `verify-again` holds for one more run ->
    None while it is open or a run is owed, or `unverified`."""
    again = held.get("asked") == "verify-again"
    answer = UNVERIFY if again else read_retry_answer("verify", environment, held, root)
    if answer == AGAIN["verify"]:
        write_pass(environment, held, root, asked=answer, judgment="-")
        return answer
    return None if answer is None else set_verify_verdict(environment, held, "unverified", root)


def run_release_verify(environment, root):
    """`item.release.verify`: the environment's verify adapter on the promoted commit -> `green`, `red` or `unverified`; None
    while a judgment or an owner's answer is owed. Exit 0 is green, 1 red and 3 needs judgment, its output kept for
    `gov-deployer`; any other exit is a dead probe, which is neither."""
    held = read_pass_owed(environment, root)
    if held.get("verdict"):
        return held["verdict"]
    if not held.get("deployment-id"):
        raise ValueError("%s is not promoted into %s" % (held["sha"][:8], environment))
    if held.get("asked") == "verify" and run_dead_verify(environment, held, root) != AGAIN["verify"]:
        return held.get("verdict")
    while held.get("judgment") != "owed":
        rc, said = run_verify_adapter(environment, held["sha"], root)
        write_pass(environment, held, root, witness=hashlib.sha256(said.encode("utf-8")).hexdigest())
        if rc in (0, 1):
            return set_verify_verdict(environment, held, "red" if rc else "green", root)
        if rc == 3:
            resolve_pass_path(environment, root, "verify").write_bytes(said.encode("utf-8"))
            write_pass(environment, held, root, judgment="owed")
            break
        print_step(environment, "verify", held["sha"][:8], "dead probe, exit %d" % rc)
        if run_dead_verify(environment, held, root) != AGAIN["verify"]:
            return held.get("verdict")
    print_step(environment, "verify", held["sha"][:8], "needs judgment",
               resolve_pass_path(environment, root, "verify").as_posix())
    return None


def write_failure_ask(environment, sha, root):
    """The one ask of a verify that failed, filed in this node's intake under the text its reading and offender key it by; one
    filed already files nothing. ValueError where it is not filed."""
    from request import derive_request_content_key
    text = "release-verify-failed %s %s" % (sha, environment)
    rc, said = di.run_runtime_verb(root, "intake.py", "show", derive_request_content_key(text))
    if rc == 0 and any(ln.startswith("origin=cadence filer=%sroute " % ITEM_HEAD) for ln in said):
        return
    rc, said = di.run_runtime_verb(root, "intake.py", "file", "--origin", "cadence", "--filer", ITEM_HEAD + "route", text=text)
    if rc != 0:
        raise ValueError("the ask %s is not filed: %s" % (text, said[-1]))
    print(said[-1])


def run_release_rollback(environment, held, root):
    """`rollback-and-ask`: the environment put back on the last commit verified in it, over the deployment this pass made, or,
    where that does not run, over the one it holds now, and verified again -> `rolled-back`; `dropped` where the
    compare-and-swap was refused, or the lease was gone before one; `halted` where there is no such commit, where the records do
    not say which it is, where the engine or that verify did not answer green, a rollback written and not running among them, and
    where the operator alone runs the engine. A read that did not answer is kept in the pass, so a halt whose owner item the same
    remote did not take is a halt still at the next tick, and no rollback."""
    if held.get("floor") == di.DEAD:
        return "halted"
    try:
        target = derive_pick_floor(environment, root)
    except ReleaseReadDead as e:
        write_pass(environment, held, root, floor=di.DEAD)
        print_step(environment, "rollback", di.DEAD, str(e))
        return "halted"
    if target is None:
        print_step(environment, "no verified commit to roll back to")
        return "halted"
    if di.read_policy_value("deploy.runs", root) == "operator":
        print_step(environment, "the operator rolls back to %s" % target[:8])
        return "halted"
    word, at = run_engine_move(resolve_engine(environment, root), "rollback", environment, target, held.get("deployment-id"),
                               held, root)
    if word == "stale":
        return run_stale_drop(environment, held, root)
    if word == "lost":
        print_step(environment, "dropped", "the lease moved past epoch %s, and nothing is rolled back" % held["epoch"])
        return "dropped"
    rc = run_verify_adapter(environment, target, root)[0] if word == "done" else None
    print_step(environment, "rollback to %s" % target[:8], {"written": FAILED_WORDS[WRITTEN]}.get(word, word) if (
        rc is None) else "as %s, verify exit %d" % (at, rc))
    return "rolled-back" if rc == 0 else "halted"


def run_release_route(environment, root):
    """`item.release.route`: a red, a failed verify or a promotion that does not run, acted on as `deploy.on-verify-fail` says,
    that value and the outcome kept for the release record -> `rolled-forward`, `rolled-back` or `halted`, each with its one ask
    filed, a halt with an owner item too; `dropped` where a rollback met another holder's deployment, which records nothing."""
    held = read_pass_owed(environment, root)
    if held.get("route"):
        return held["outcome"]
    if held.get("verdict") != "red":
        raise ValueError("no promotion and no verify of %s failed in %s" % (held["sha"][:8], environment))
    value = di.read_policy_value("deploy.on-verify-fail", root)
    word = {"roll-forward": "rolled-forward", "halt-and-alert": "halted"}.get(value) or run_release_rollback(
        environment, held, root)
    if word == "dropped":
        remove_pass(environment, root)
        return word
    write_failure_ask(environment, held["sha"], root)
    if word == "halted":
        read_owner_answer("release-halted", OPTIONS["release-halted"], derive_item_key(held, environment), held, root)
    write_pass(environment, held, root, route=value, outcome=word)
    print_step(environment, "route", value, word)
    return word


def run_release_record(environment, root):
    """`item.release.record`: the pass's end written as the release record, then the exit record where the commit's release is
    over, then the lease handed over -> `next` for a commit that goes on to the next environment, else `exit`. A pass whose
    lease no longer stands at its epoch records nothing and releases nothing, `dropped`."""
    held = read_pass_owed(environment, root)
    if held.get("outcome") not in RELEASE_OUTCOMES:
        raise ValueError("the pass of %s in %s has not ended" % (held["sha"][:8], environment))
    if not check_lease_held(environment, held["epoch"], root):
        print_step(environment, "dropped", "the lease moved past epoch %s, and nothing is recorded" % held["epoch"])
        remove_pass(environment, root)
        return "dropped"
    fields = {"prior-id": held["id"], **{k: held[k] for k in RELEASE_FIELDS if k in held}}
    at = write_release(held["sha"], environment, fields, root)
    over = check_exit_owed(environment, held["outcome"], root)
    if over:
        write_release_exit(held["sha"], held["outcome"], environment, at, root)
    run_lease_release(environment, root)
    remove_pass(environment, root)
    return "exit" if over else "next"


# -------------------------------------------------------------------------------------------------- the pass
#: Each item of the program by its name in the loop definition.
ITEMS = {"pick": run_release_pick, "approve-owner": run_release_approval, "approve-auto": run_release_auto,
         "promote": run_release_promote, "verify": run_release_verify, "route": run_release_route, "record": run_release_record}


def run_one_pass(environment, root, run):
    """`run()` while no other process of this node works on `environment`, else 0 with a line that says so: two ticks of one
    session hold one lease, so the lease alone does not keep them apart."""
    with contextlib.ExitStack() as held:
        try:
            held.enter_context(locks.hold_lock(resolve_pass_path(environment, root, "lock"), wait_s=0.5,
                                               stale_s=PASS_LOCK_STALE_S))
        except TimeoutError:
            print_step(environment, "skip", "another run of this node works on it")
            return 0
        return run()


def run_release_items(environment, root, start="pick"):
    """The items from `start` on, each followed by the one the loop definition routes its outcome to -> 0 at the program's end,
    3 where one waits."""
    routes = {row["tag"]: row["routes"] for row in read_items(di.KIT) if row["tag"].startswith(ITEM_HEAD)}
    tag = ITEM_HEAD + start
    while tag in routes:
        word = ITEMS[tag.removeprefix(ITEM_HEAD)](environment, root)
        if word is None:
            return di.EXITS["awaiting"]
        tag = routes[tag][word]
    return 0


def run_over_environments(run, names):
    """`run` over each environment of `names` in order, one that refuses, or whose releases did not read, named and the next one
    still run -> the first exit that is not 0, a refusal before a wait."""
    ends = []
    for name in names:
        try:
            ends.append(run(name))
        except ReleaseReadDead as e:
            print_step(name, "nothing", di.DEAD, str(e))
            ends.append(di.EXIT_REFUSED)
        except (ValueError, LookupError) as e:
            print_step(name, "refused", str(e))
            ends.append(di.EXIT_REFUSED)
    return di.EXIT_REFUSED if di.EXIT_REFUSED in ends else max(ends, default=0)


def run_release_tick(root, ci=False):
    """`tick`: one pass for each listed environment, each under its own lease, where `deploy.runs` lets this place run it: the
    adopter's own job says `ci` and runs under `adopter-ci` alone, and a node's tick runs under every other value. The commit's
    build needs no lease, since a release outlives it."""
    names = read_environments(root)
    if not names:
        print("%s — no environments" % SAY)
        return 0
    runs = di.read_policy_value("deploy.runs", root)
    if ci and runs != "adopter-ci":
        raise ValueError("--ci runs under deploy.runs = adopter-ci alone, and it reads %s" % runs)
    if runs == "adopter-ci" and not ci:
        print("%s — adopter-ci · the project's own job runs the pass, and release.py read answers for it" % SAY)
        return 0
    return run_over_environments(lambda name: run_one_pass(name, root, lambda: run_release_items(name, root)), names)


def run_release_judge(environment, sha, answer, root):
    """`judge`: what `gov-deployer` said of the verify that needed it. `real-failure` goes on as a red and `probe-failure` as a
    dead probe, and `undecided` asks the owner. ValueError where no judgment of that commit is owed."""
    held = read_pass(environment, root)
    if held.get("judgment") != "owed" or held.get("sha") != di.resolve_full_sha(sha, root):
        raise ValueError("no judgment of %s in %s is owed" % (sha[:8], environment))
    if answer == "real-failure":
        set_verify_verdict(environment, held, "red", root)
    else:
        print_step(environment, "verify", held["sha"][:8], "judged %s" % answer)
        if run_dead_verify(environment, held, root) is None:
            return di.EXITS["awaiting"]
    return run_release_items(environment, root, "verify")


def print_release(sha, environment, root):
    """`read_release` printed, a `<key><TAB><value>` line per field, or one line with its state -> the exit of `read-landing`
    for that state."""
    full = di.resolve_full_sha(sha, root)
    state, got = read_release(full, environment, root)
    if state == di.RECORDED:
        print("\n".join("%s\t%s" % (key, got[key]) for key in RELEASE_FIELDS))
    else:
        print_step(environment, full[:8], *(part for part in (state, got) if part))
    return di.LANDING_EXITS[state]


def main(argv):
    """The command line -> the exit."""
    if hasattr(sys.stdout, "reconfigure"):   # a fixture runs a verb under a captured stream
        sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    ap = argparse.ArgumentParser(prog="release.py", description="Promote landed commits through the project's environments.")
    sub = ap.add_subparsers(dest="verb", required=True)
    pt = sub.add_parser("tick", help="run one pass for each listed environment")
    pt.add_argument("--ci", action="store_true", help="this is the project's own job, under deploy.runs = adopter-ci")
    pi = sub.add_parser("item", help="run one item of the release program alone")
    pi.add_argument("name", choices=list(ITEMS))
    pi.add_argument("environment", nargs="?")
    pj = sub.add_parser("judge", help="answer a verify that needs judgment")
    pj.add_argument("environment")
    pj.add_argument("sha")
    pj.add_argument("answer", choices=JUDGMENTS)
    pr = sub.add_parser("record", help="write the one release record of a commit and an environment or an artifact")
    pr.add_argument("sha")
    pr.add_argument("environment")
    pr.add_argument("--outcome", required=True, choices=RELEASE_OUTCOMES)
    pd = sub.add_parser("read", help="print the release record of a commit in an environment")
    pd.add_argument("sha")
    pd.add_argument("environment")
    pe = sub.add_parser("environments", help="print the environments in their order of promotion")
    for parser in (pt, pi, pj, pr, pd, pe):
        parser.add_argument("--root", default=".")
    args = ap.parse_args(argv)
    root = pathlib.Path(args.root)
    try:
        if args.verb == "tick":
            return run_release_tick(root, args.ci)
        if args.verb in ("item", "judge"):
            names = read_environments(root)
            if args.environment and args.environment not in names:
                raise ValueError("%s is no environment of release.environments" % args.environment)
        if args.verb == "item":
            return run_over_environments(lambda name: run_one_pass(name, root, lambda: di.EXITS["awaiting"] if ITEMS[args.name](
                name, root) is None else 0), [args.environment] if args.environment else names)
        if args.verb == "judge":
            return run_one_pass(args.environment, root, lambda: run_release_judge(
                args.environment, args.sha, args.answer, root))
        if args.verb == "record":
            write_release(args.sha, args.environment, {"outcome": args.outcome}, root)
            return 0
        if args.verb == "read":
            return print_release(args.sha, args.environment, root)
        print("\n".join(read_environments(root)) or "%s — no environments" % SAY)
        return 0
    except (ValueError, LookupError) as e:
        print("%s — refused · %s" % (SAY, e))
        return di.EXIT_REFUSED


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
