#!/usr/bin/env python3
"""deploy_items.py — the programs of Deploy's items: `parents` runs `item.deploy.parents` (DEPL-dShippedRelease-11),
`land` runs `item.deploy.land` through the landing queue and the lander (DEPL-dShippedRelease-12), `read-landing`
reads the landing record `item.deploy.record` writes (DEPL-dShippedRelease-1), `check-distill` reads back what
`item.deploy.distill` set on it (DEPL-dShippedRelease-2), and `core` runs `item.deploy.core`, the full bar on the landed
commit, whose verdict `read-core-verdict` and `core-settled` read (DEPL-dShippedRelease-13). `run` walks them, and
`current`, `mandate`, `notify`, `snapshot` and `close` are the items around the landing (DEPL-dShippedRelease-4).
`check-wired` joins every item to its verb of the driver and its adapter row (DEPL-dShippedRelease-58). `review` places the
landing review the policy asks for, before `item.deploy.notify`, and `dispose-landing` files what it found
(DEPL-dShippedRelease-14), its report named by a path from the root or by the absolute one the harness returned
(DEPL-dShippedRelease-133). `record-clean` writes the report of a review that found nothing, whose harness returns none, and
disposes it (DEPL-dShippedRelease-113), where each key of that return says so (DEPL-dShippedRelease-135) and its `key` names the
range of this landing (DEPL-dShippedRelease-142); on the return of a review
that deferred it writes nothing and holds (DEPL-dShippedRelease-114). `dispose-with-reason` writes the report of a review nobody could
finish, a person's reason its one finding, and disposes that (DEPL-dShippedRelease-130). `publish` records what a commit was
published as, `landing-carries` derives what a landing moved, and `check-squash` and `squash-union` read a squash for the lander and the commit hook (DEPL-dShippedRelease-27).
`released` runs `item.deploy.released`: a build that closes once its release verifies waits here, and `released-wake` and
`release-hold` are what the runtime kit's sweep runs on that wait (DEPL-dShippedRelease-5). The third time its owner answers
`keep-waiting` the hold is parked, and `hold-close` is that owner's word at a terminal that ends it. `run_root_draw` is one draw on
the budget a build shares with every patch after it, for the kit's `budget.py` (DEPL-dShippedRelease-30).

    python deploy_items.py parents --build <slug> [--root <path>]
    python deploy_items.py admit --slug <slug> [--root <path>]
    python deploy_items.py land --build <slug> [--root <path>]
    python deploy_items.py outcome <sha> [--root <path>]
    python deploy_items.py records-landing | late-records --slug <slug> [--root <path>]
    python deploy_items.py queue-exit --slug <slug> --tree <tree> | --sha <sha> --why <why> [--root <path>]
    python deploy_items.py read-landing <sha> [--at <commit>] [--root <path>]
    python deploy_items.py check-distill <sha> [--at <commit>] [--root <path>]
    python deploy_items.py core <slug> <sha> [--root <path>]
    python deploy_items.py read-core-verdict <sha> [--root <path>]
    python deploy_items.py core-settled <sha> [--root <path>]
    python deploy_items.py derive-red-key <sha> [--root <path>]
    python deploy_items.py run <slug> [<sha>] [--to-land] [--root <path>]
    python deploy_items.py current | mandate | snapshot <slug> [--root <path>]
    python deploy_items.py notify <slug> <sha> [--root <path>]
    python deploy_items.py review <slug> <sha> [--refire] [--root <path>]
    python deploy_items.py released | released-wake | release-hold | hold-close <slug> <sha> [--root <path>]
    python deploy_items.py measure-keep-waiting <slug> <sha> [--root <path>]
    python deploy_items.py dispose-landing <sha> <report> [--root <the return's root>]
    python deploy_items.py record-clean <sha> <return.json> [--root <path>]
    python deploy_items.py dispose-with-reason <sha> --reason <text> [--root <path>]
    python deploy_items.py confirmed-finding <sha> <finding id> [--root <path>]
    python deploy_items.py publish <sha> <url> [--root <path>]
    python deploy_items.py close <slug> <sha> [--root <path>]
    python deploy_items.py carry-forward | handover-epoch | build-status --slug <slug> [--sha <sha>] [--root <path>]
    python deploy_items.py handover-landing --slug <slug> --epoch <n> [--root <path>]
    python deploy_items.py check-wired [--root <path>]
    python deploy_items.py --fixture --plant <case> [--value <v>]
    python deploy_items.py --selftest

`parents` exits 0 for `land`, 3 for `awaiting`, 4 for `route`; `admit` 0 for admitted, 3 for not yet, 4 for a
remote that did not answer; `records-landing` 0 for a landing of records alone, 1 for any other; `late-records` 0 where the
build's lease lets a landing of them go without a fence, 1 where it does not; `land` 0 for a landing the
remote holds, 3 for one that waits or that admission stopped, 4 for a route back; `outcome`
0, 1 for `unlanded`; `queue-exit` 0 for a row written; `read-landing` 0 for a record, 1 for none or a refused one;
`check-distill` as `read-landing`, and 1 for a field that claims a join nobody made; `core` 0 for a green or a red on the
landing record or left for the record's own write to copy, 3 while the bar runs, 4 with an owner item raised;
`read-core-verdict` 0 for a verdict or `none`, 1 for a refused record; `core-settled` 0 for settled, 1 for open; `run` 0
for a walk to its end, else the exit of the item that stopped it; `current` 1 for stale; `mandate` 1 for a missing
authorization; `notify` 1 for a notice not posted; `review` 0 where no review is placed or one is disposed, 3 for one fired and not yet
disposed, or for a landing whose pin refuses, else the exit of the trigger that refused it; `dispose-landing` 0 for each finding filed and the record set; `record-clean` as `dispose-landing`, 3 for a review
that deferred, and 0 for one that is disposed already; `dispose-with-reason` as `dispose-landing`, and 0 for a review that is disposed
already; `confirmed-finding` 0 for a confirmed finding of the landing's disposed review, 1 for any other id, 2 where that review is not
disposed or its report does not read as the landing's; `released` 0 where the build waits for no release, or its release ended, or `build.release-hold` holds the close alone, 3
where it holds the whole build; `released-wake` and `release-hold` 0 for a step taken, else the exit that kept it from being
taken; `hold-close` as `released-wake`, and 2 where standard error is no interactive terminal or the hold is not parked;
`measure-keep-waiting` 0 with the count; `close` 0 for a transition the default branch is owed, 5 for one it
holds, 3 for a term that does not hold; `check-wired` 1 for an item not wired; `carry-forward` 0 for a landing that
deferred a unit, 1 for none; `handover-epoch` 0 for a landing that handed its build's lease over, 1 for one that did not;
`handover-landing` 0 where a landing handed the lease over at that epoch, 1 where none did;
`build-status` 0 for a build closed at the commit, 1 for any other and for `absent`, no
README there; `publish` 0 for a publication recorded, now or already. Each exits 2 on a refused read.
`--root` is the tree a verb works on, but for `dispose-landing`, which works on the tree it is called in: there it is the tree the
review ran in, what an absolute report path is stripped of.
`landing-body`, `landing-change` and `landing-distill` are the unattended driver's: they print the text its `--deploy
record`, `field`, `distill` and `carries` write, `landing-carries` for the last, and write nothing. `check-squash` is the lander's, 1
where `commits.squash` refuses a squash, and `squash-union` the commit hook's: it prints the trailers a squash owes. So is `landing-records`, which commits what a records landing
carries, 0 with a commit to land and 5 with none; `--closing` records there the transition `close` found owed, 3 for one the
writer refuses. Run an item through the driver, `--deploy <item>`: it names the verb the record door reads, and lands what
`close` owes. README.md, "The Deploy items", states the reads and what they do not check.
"""
import argparse
import ast
import calendar
import contextlib
import io
import json
import os
import pathlib
import posixpath
import re
import subprocess
import sys
import tempfile
import time
import tomllib

sys.dont_write_bytecode = True
KIT = pathlib.Path(__file__).absolute().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
from claims import resolve_remote  # noqa: E402
from loop_lib import (derive_needs_order, derive_rel_path, read_definition, read_items, read_memory_tree,  # noqa: E402
                      resolve_kit_dir, resolve_memory_root, run_selftest_cases)
from loop_parents import (WITHDRAWN_PHASE, check_parent_ended, derive_parent_route, read_parent_edges,  # noqa: E402
                          read_parent_move, read_parent_run, read_policy_kit, resolve_kept_tip)
from loop_table import read_stand_ins  # noqa: E402
from loop_witness import (FIXTURE_REMOTE, read_clean_env, read_git, remove_tree, resolve_bash, resolve_commit,  # noqa: E402
                          run_fixture_git, write_fixture_files)

# `unittest.mock` is imported inside each fixture function that patches with it and never here: it loads asyncio, and that
# alone was more than half of what every verb of this file took to start (DEPL-dShippedRelease-153).
SAY, SAY_LAND = "deploy.parents", "deploy.land"
#: The item `land` runs, whose row holds its routes.
LAND_ITEM = "item.deploy.land"
#: The exit of each verdict word: a hold and a route are never a pass.
EXITS = {"land": 0, "awaiting": 3, "route": 4}
#: The exit of a refused read and of a kit that does not resolve.
EXIT_REFUSED = 2
#: The exit of `admit`, and of the driver's two reads it makes, where the remote did not answer: neither admitted nor held.
EXIT_UNANSWERED = 4
#: The status word of a README's generated region, and one row of its units table, its Status cell third from the
#: right, since a title may hold a `|`, and its unit's id the first word of its link.
STATUS_LINE = re.compile(r"^\*\*Build status:\*\* ([A-Z]+)\b", re.M)
UNIT_ROW = re.compile(r"^\| \[(\S*).*\]\(spec/.*\| ([^|]+?) \|[^|\n]*\|[^|\n]*\|[ \t\r]*$", re.M)
#: The terminal states a recorded move ends a parent in at Plan, each reading `withdrawn` here, and the one a
#: replacement absorbs. The build status DEFERRED is none of them: it says units wait for a build run.
PLAN_ENDS = ("deferred", "retired", "refused", "answered")
MERGED = "merged"
#: The build status of a build whose every unit was retired, so that nothing of it is ever landed (DEPL-dShippedRelease-106 S35).
RETIRED = "WONTDO"
#: The relation keys whose holder replaces its target, and the two that replace a `merged` target alone.
REPLACING_KEYS = ("supersedes",)
MERGING_KEYS = ("patches", "amends")
#: The subject `loop_transition.py` gives the commit of a build's move, and the one the kickoff engine gives the card it saves
#: after that move. Neither carries a `Pass:` trailer, and they are the two commits beside a `Pass: none` one that a records
#: landing holds (DEPL-dShippedRelease-59, DEPL-dShippedRelease-68).
MOVE_SUBJECT, CARD_SUBJECT = "loop transition(%s): ", "card snapshot(%s): "
#: The bounds, in seconds, on one read of the remote, one fetch of its heads and one call of the driver or of a
#: runtime verb.
READ_BOUND_S, FETCH_BOUND_S, WAIT_BOUND_S = 60, 300, 600
#: The landing queue's namespace: one ref per default branch, one commit per entry, the chain its order. This node's
#: copy sits under `QUEUE_CACHE`, where the driver's reader puts it.
QUEUE_NS, QUEUE_CACHE = "refs/gov/landing-queue", "refs/gov/remote/landing-queue"
#: The keys of one entry, in the order written; the driver names the last, this node's own tag.
QUEUE_KEYS = ("slug", "tree", "sha", "fleet-tag")
#: The commits of the queue's chain that this process has said it passes over, so an ask that reads the chain again says it once.
QUEUE_PASSED = set()
#: The entry's key for its own parents' answer, `ADMITS` where the node that queued it read `test_parents_admit` true
#: (DEPL-dShippedRelease-81). No required key: an entry without it reads `no`, as any other value does.
ADMIT_KEY, ADMITS = "parents-admit", "yes"
#: The keys of one exit row, in the order written, the first telling it from an entry, and the two reasons written here:
#: a landing the lander refused, and the owner's answer (DEPL-dShippedRelease-71). The driver adds this node's tag.
EXIT_KEYS = ("exit", "slug", "tree", "why")
LEFT_REFUSED, LEFT_OWNER = "refused", "owner"
#: The reason the lander writes, through `queue-exit`: the build landed. It alone takes out every earlier entry of its
#: slug, whatever the tree, since the tree that landed need not be one that was queued (DEPL-dShippedRelease-93).
LEFT_LANDED = "landed"
#: The reason the lander writes, through the same verb, where the default branch held the commit already and nothing was pushed: the commit
#: that queued the entry was in it. It is about its own tree alone, so an entry of the build's next run keeps its place.
LEFT_CONTAINED = "contained"
#: The class of a landing that admission stopped with no answer, and the owner item that landing raises with its two options, the first
#: recommended (DEPL-dShippedRelease-106 S11): no gate judged the tree, so nothing goes back to Test and the build keeps its place.
ADMISSION_ERROR = "admission-error"
ADMISSION_ITEM, ADMISSION_OPTIONS = "landing-admission", ("land-again", "stop-landing")
#: What a landing of records alone may move beside its build's folder, each a path from the memory root: the index the commit hook
#: renders again where a record moves the build's row of it (DEPL-dShippedRelease-106 S55).
RECORDS_RENDERS = ("LIVE.md",)
#: What a spec run that closed a unit may move outside the memory root (DEPL-dShippedRelease-106 S31): the rendered manifest of the gate
#: legs and the readings its ceilings rest on, by name, and in a file that declares a leg the lines that say a ceiling.
CEILING_FILES, CEILING_HOMES = ("gate-legs.json", "ceiling-evidence.txt"), ("registry.toml", "kit.toml")
CEILING_LINE = re.compile(r"[+-]ceiling = \d+\s*")
#: The environment name under which `land` hands the lander, and so the lander's own ask of `admit`, the path of a file
#: that `admit` makes where it admits. Only that file tells a gate's refusal from a landing that ended before admission was
#: reached, which the lander records as `refused` alike (DEPL-dShippedRelease-103).
ADMIT_HANDOVER = "GOV_ADMIT_MARK"
#: The owner item a wait past its deadline raises, and the option of a `landing-turn` wait's that takes its build out of
#: the queue; the runtime kit's `waits.py` offers it on that wait alone.
WAIT_ITEM, LEAVE_OPTION = "wait-deadline", "leave-queue"
#: The one build lease verdict of `--claims` that lets an entry hold the others back, the one a finished build reads, and
#: the one a hand-over leaves.
LEASE_LIVE, LEASE_OVER, LEASE_HANDED = "live", "terminal", "released"
#: The verdict of a lease whose record or age nobody could read, and the word for a name `--claims` prints no row of.
LEASE_UNKNOWN, LEASE_NONE = "unknown", "none"
#: How a landing of records goes without a fence past a lease that is not terminal, and the causes of the driver's fence read
#: that say another run holds that lease, or nobody. `offline` is none of them, and a cause not named here lets nothing by
#: (DEPL-dShippedRelease-94).
LATE_CARRIED, FENCE_CAUSES = "carry-forward", ("live-holder", "tombstone", "offered")
FENCE_REFUSED, FENCE_HELD, FENCE_NO_LEASE = "lease refused — ", "fence — refs/gov/leases/", "fence — none · no lease on the remote"
#: The parent states that take a build out of the queue.
QUEUE_ENDS = ("landed", "withdrawn", "superseded")
#: The default of `landing.order` and the line every run under it prints, no plan priority existing yet
#: (DEPL-dShippedRelease-12 section 8 F4).
PLAN_ORDER = "plan-priority-then-first-verified"
PLAN_REASON = "landing.order: %s reads first-verified — no plan priority in this tree" % PLAN_ORDER
#: The value that leaves the order to the owner, the item's kind and its two options, the second recommended.
OWNER_ORDER, ORDER_ITEM, ORDER_OPTIONS = "owner-orders", "landing-order", ("land-next", "hold")
#: The driver's calls, each sourced by `run_queue_driver`: one namespace's bounded read into this node's cache, or
#: `queue off` where the repository takes no leases; the rows of `--claims`; the one line of a build's lease; the fence read of one build's lease, its answer
#: alone; and one entry written by compare-and-swap on the tip read. A read the remote did not answer exits
#: `EXIT_UNANSWERED`, by the driver's own flag and never its text.
READ_QUEUE_SH = r'''load_driver_conf || exit 2
[ "$RUN_CLAIMS" = on ] || { echo "queue off"; exit 0; }
read_gov_namespace quiet "$2" || { echo "$GN_WHY"; [ -z "$GN_OFFLINE" ] || exit 4; exit 2; }
rm -rf "$GN_DIR"; echo "queue on"
'''
READ_LEASES_SH = r'''load_driver_conf || exit 2
print_claims; rc=$?
[ -z "$CL_OFFLINE" ] || { echo "$CL_WHY"; exit 4; }
exit "$rc"
'''
READ_LEASE_SH = '( load_driver_conf && main --lease status build "$2" ) 2>/dev/null'
READ_FENCE_SH = '( load_driver_conf && main --lease fence build "$2" ) 2>/dev/null'
WRITE_QUEUE_SH = r'''load_driver_conf || exit 2
t=$(resolve_fleet_tag 2>/dev/null) || t=-
c=$(build_gov_commit "$3" "$4"$'\n'"fleet-tag: $t") || { echo "the commit could not be built in this clone"; exit 2; }
resolve_claim_remote >/dev/null 2>&1 || { echo "the clone does not declare exactly one remote"; exit 2; }
[ -n "$RUNLOG_GITDIR" ] || resolve_runlog_dirs || :
resolve_gov_door; GOVREF_RUNNER=observe_remote; GOVREF_REMOTE=$CR_NAME; GOVREF_GITDIR=$RUNLOG_GITDIR
write_gov_ref "$2" "$3" "$c"; rc=$?
echo "$GOVREF_WHY"; exit "$rc"
'''
#: The lander, at the tool root beside this kit, and where it writes one outcome record per sha.
LANDER, OUTCOME_DIR = "push-main.sh", "gov/landing-outcome"
#: `item.deploy.land`'s outcome where the lander's class is spelled otherwise, the class an exit stands for where the
#: lander left no record, and the exit of `land` for each outcome.
CLASS_OUTCOMES = {"nothing-pushed": "already-held"}
EXIT_CLASSES = {2: "argument", 3: "unreachable", 5: "held", 6: "held"}
LAND_EXITS = {"landed-gated": 0, "landed-ungated": 0, "already-held": 0, "held": 3, "unreachable": 3, ADMISSION_ERROR: 3,
              "refused": 4, "argument": 2}


#: The landing record's namespace, one ref per landed sha, and this node's copy of it.
LANDING_NS, LANDING_CACHE = "refs/gov/landing", "refs/gov/remote/landing"
#: The record's fields in the order written, a pure literal: the `landing` row of the record kinds holds the same list.
LANDING_FIELDS = ("sha", "builds", "units", "outcome", "pre-push", "core", "patch-key", "closes", "distill", "review",
                  "carries", "handover-epoch", "record-epoch")
#: The record's first line.
LANDING_HEAD = "gov-landing %(sha)s"
#: The lander's classes that are a landing, and the fields a later item sets, with what each holds until then.
LANDING_CLASSES = ("landed-gated", "landed-ungated", "nothing-pushed")
LANDING_UNSET = {"core": "pending", "patch-key": "-", "distill": "pending", "review": "unfired", "carries": "-",
                 "handover-epoch": "-"}
#: The one of them no item sets by `--deploy field`: the driver's closer alone writes it, off the lease's own history, and the
#: driver refuses it at that verb. And what `record-epoch` says of a build with no lease (DEPL-dShippedRelease-123).
CLOSER_FIELD, EPOCH_NONE = "handover-epoch", "-"
#: An epoch as a lease states it, and the line `deploy.unlease` ends the record of a lease on where it hands that lease over: it
#: names the landing, so the epoch of that hand-over is read again whoever holds the lease since. And this node's copy of the
#: leases, as the driver fetches them (DEPL-dShippedRelease-95).
EPOCH, HANDOVER_LINE, LEASE_CACHE = re.compile(r"[1-9][0-9]{0,17}"), "handover: %s", "refs/gov/remote/leases/%s/build"
#: What stands ahead of a draw's row on the lease record that holds it, how often one draw tries for the root's lease, and the
#: seconds between two tries. Then the four words `run_root_draw` answers with (DEPL-dShippedRelease-30).
DRAW_KEY, DRAW_ATTEMPTS, DRAW_PAUSE_S = "draw: ", 5, 2
DRAWN, EXHAUSTED, CONTENTION, LEASES_OFF = "drawn", "exhausted", "contention", "off"
#: One act of the lease verb on a root, `$2` onward its words, or the word of a switched-off verb where this repository has no
#: conf of the driver and so no lease. The refusals of that verb that say the read did not answer, the ones that say another draw
#: holds the lease or took it first, and the start of a write whose push did not complete, which the next try may make.
ROOT_LEASE_SH = r"""[ -f "$(git rev-parse --show-toplevel)/.unattended.conf" ] || { echo "lease — off · no .unattended.conf"; exit 0; }
( load_driver_conf && main --lease "${@:2}" ) 2>/dev/null
"""
LEASE_UNREAD, LEASE_TAKEN = "lease refused — offline · ", re.compile(r"lease refused — (?:epoch-fence · |live-holder · .* · status held · )")
PUSH_DEAD = re.compile(r"lease not written — (?:the push was |git push exited )")
#: What the driver says of a default branch whose tip nobody has fetched here, which one fetch mends.
TIP_UNFETCHED = "a tip this clone does not have"
#: What `--deploy review` writes on `review` once its trigger fired: no other item writes it, so it reads as a review still open
#: and never as one nobody placed (DEPL-dShippedRelease-60).
REVIEW_FIRED = "pending"
#: The class of a commit the default branch does not contain, read from the remote alone: the lander writes it nowhere.
UNLANDED = "unlanded"
#: The subject the lander writes on the merge it prepares, a git extended regex and a Python one: it names the tip it merged
#: onto. And what `prior-source` says of a prior tip read from the graph, and of one the graph does not answer.
LANDER_MERGE = r"^merge: .* land onto [^ ]+ at ([0-9a-f]{8})$"
PRIOR_DERIVED, PRIOR_UNDERIVED = "prior-derived", "prior-underived"
#: What `carries` says of a landing whose range has no start, since nobody can say what tip it was made on.
CARRIES_UNDERIVED = "- · prior underived"
#: The record's `carries` (DEPL-dShippedRelease-27): the range the landing moved, the count of its commits that are no merge, then one
#: clause each for the squashes in it that lost their trailers, for the commits of the default branch before it that no landing names,
#: and for a range that starts at a tip the graph answered.
CARRIES = re.compile(r"([0-9a-f]{40,64})\.\.([0-9a-f]{40,64}) · (\d+) commit\(s\)(?: · squash: lossy · \d+ commit\(s\))?"
                     r"(?: · outside: \d+ commit\(s\))?(?: · " + PRIOR_DERIVED + ")?")
#: The line git opens a squash's own message on, the trailer that says its commits' trailers were written again, and the values of
#: `commits.squash`, the default first.
SQUASH_LINE, SQUASH_KEY, SQUASH_UNION = "Squashed commit of the following:", "Gov-Squash", "union"
SQUASH_MODES = REEMIT, REFUSE_SQUASH, ACCEPT_LOSS = ("re-emit-union", "refuse", "accept-loss")
#: How far back from the tip before a landing `derive_outside_commits` reads, in commits of the first-parent line.
OUTSIDE_BOUND = 200
#: The environment a publication is recorded under, beside no environment of `release.environments`, and what a parameter of its
#: address is named where it holds a credential: one of these words anywhere in the name, or one of these names.
ARTIFACT, CREDENTIAL_WORDS = "artifact:%s", ("token", "secret", "passw", "apikey", "credential", "signature")
CREDENTIAL_NAMES = ("auth", "code", "key", "pwd", "sig")
#: The states `read_landing` answers and the exit of `read-landing` for each. A dead probe is no answer, never `absent`.
RECORDED, ABSENT, REFUSED, DEAD = "recorded", "absent", "refused", "dead probe"
LANDING_EXITS = {RECORDED: 0, ABSENT: 1, REFUSED: 1, DEAD: 2}
#: The exits of `landing-change` and `landing-distill` where the record did not read: none, a dead probe, and a refused one.
CHANGE_EXITS = {ABSENT: 1, DEAD: 2, REFUSED: 3}
#: `item.deploy.distill` confirms the rows of the item `DISTILL_SOURCE`, which the build `DISTILL_OWNER` owes with their
#: reader, a function of this module named `DISTILL_READER`. Until both are here the record says `UNARMED`, never green.
DISTILL_SOURCE, DISTILL_OWNER, DISTILL_READER = "item.build.distill", "dScopedBuild", "read_distill_join"
UNARMED = "unarmed"
#: The driver's one read of a record's ref, sourced as the queue's is.
READ_LANDING_SH = r'''load_driver_conf || exit 2
read_landing_ref "$2" "${3:-landing}" || { echo "$LANDING_WHY"; exit 2; }
echo "tip ${LANDING_TIP:--}"
'''
#: And its read of every landing record into this node's cache.
READ_LANDINGS_SH = r'''load_driver_conf || exit 2
read_gov_namespace quiet refs/gov/landing || { echo "$GN_WHY"; exit 2; }
rm -rf "$GN_DIR"
'''
#: The core verdict the post-merge script writes per landed sha: its namespace under `refs/gov/`, the directory of its
#: copies in the git common dir, its keys in the order written, the words two of them hold, and the keys printed.
CORE_NS, CORE_DIR = "core-verdict", "gate-post-merge.d"
CORE_FIELDS = ("sha", "verdict", "published", "why", "run_id", "source", "node", "stamped")
CORE_VERDICTS = ("GREEN", "RED", "REFUSED")
CORE_PUBLISHED = ("pushed", "cleared", "kept", "none", "failed")
CORE_PRINTED = ("verdict", "published", "run_id")
#: The exit of `read-core-verdict` for each state. No verdict yet is an answer; a dead probe is not.
CORE_EXITS = {RECORDED: 0, ABSENT: 0, REFUSED: 1, DEAD: 2}
#: The lander's start record, its log of one commit's bar and the stamp it leaves beside that log as the bar starts, all in the git
#: common dir. The record is one file a later landing's start replaces, so it dates no commit; the log is written on while the bar runs.
CORE_START, CORE_LOG, CORE_STAMP = "gate-post-merge.start", "gate-post-merge-%s.log", "gate-post-merge-%s.started"
#: The owner item of a core verdict, and its two options, the first recommended.
CORE_ITEM, CORE_OPTIONS = "core-verdict", ("rerun", "leave-open")
#: What the `core —` line says of a verdict no landing record took: none exists yet, or the write failed.
RECORD_PENDING, NOT_RECORDED = "record pending", "not recorded"
#: The text of the one patch request a red files, Maintain's own, and what an exception that excuses the red names.
RED_TEXT, EXCUSED = "default-branch-red %s", "landing:%s"
#: That request as a text already kept, whole, and the letter each digit of its key is written as in the slug of its one build,
#: since a build slug holds letters alone (DEPL-dShippedRelease-30 S7).
RED_REQUEST, SLUG_LETTERS = re.compile(re.escape(RED_TEXT % "") + r"([0-9a-f]{40}|[0-9a-f]{64})"), str.maketrans("0123456789", "ghijklmnop")
#: The text of the patch request one finding of a landing review files, by the landed sha and the finding's id.
FINDING_TEXT = "landing-review %s %s"
#: The one reader of what a review report states, the review harness kit's script asked by its `--facts`: the states of the
#: report's table of findings that it answers (DEPL-dShippedRelease-116), its three words for an opening that states no one range,
#: the last for one with an end nobody can compare, such as `HEAD` (DEPL-dShippedRelease-112), an end of the range that it answers
#: else (DEPL-dShippedRelease-109), and what it says a report's first line binds it as, the first being a review of a diff. Then what
#: it says of the count the harness's own line states, beside a whole number: no count on that line, and no such line
#: (DEPL-dShippedRelease-117).
FACTS_SCRIPT, FACTS_TABLES = "review_replay.py", ("ok", "no-appendix", "malformed")
FACTS_RANGES, RANGE_END = ("none", "ambiguous", "symbolic"), re.compile(r"[0-9a-f]{7,40}")
FACTS_KINDS = ("diff-review", "spec-audit", None)
FACTS_SHAPES = ("-", None)
#: What a table of findings that nobody can count by is refused on, ahead of what is wrong with it.
TABLE_UNREAD = "its table of findings does not read: "
#: The review harness kit's script that pins the review of a landing, what its refusal opens on, and where a pin's base is from:
#: the lander's record on this node, or the graph.
PIN_SCRIPT, PIN_REFUSED, PIN_RECORDED = "review_pin.py", "review_pin: REFUSED, --landing: ", "recorded"
#: The class that a refusal of it opens on, where it says something of the landing, and what a report nobody could hold to a range gives
#: its one finding as the place of: this, then the class.
PIN_CLASS, PIN_REF = re.compile(r"([a-z]+(?:-[a-z]+)*) · (.+)"), "pin:"
#: What the disposal and the close say in an install without that kit.
NO_REVIEW_KIT = "no workflows kit"
#: What the close says of a landing disposed with no range that the pin has one for now (DEPL-dShippedRelease-144 S30).
PIN_ANSWERS = "pin now answers"
#: How a path that names its own root starts, `C:/x`, `C:\x`, `//host/x` and `/x` alike; `C:x` does not.
ABSOLUTE_PATH = re.compile(r"([A-Za-z]:)?[\\/]")
#: The two values of a landing record's `review` field that let its build close: no review placed, by the policy it names, and
#: one disposed, with its count and its report (DEPL-dShippedRelease-14).
REVIEW_PASSES = re.compile(r"not-placed · (?P<policy>\S.*)|disposed · (?P<count>\d+) finding\(s\) · (?P<report>\S.*)")
#: The line a review report states its verdict on, whatever it says, and the verdicts it may state: the set a review record is
#: graded by, which `check_verdict_set` reads out of the memory-tree kit's script (DEPL-dShippedRelease-84).
VERDICT_LINE = re.compile(r"^## Verdict:(.*)$", re.M)
REPORT_VERDICTS = ("CLEAN", "CLEAN WITH FIXES", "BLOCKED")
HYGIENE_SCRIPT, GRADED_VERDICT = "check-memory-hygiene.sh", re.compile(r'\bv != "([^"]*)"')
#: What the review harness writes in the verdict cell of a finding, and the ones of them that say somebody judged it
#: (DEPL-dShippedRelease-118). Then the harness's script, and its two lists of those words: what it asks a skeptic to answer, and what
#: it takes into its ledger, beside the word it writes there for a finding that has none of them.
REPORT_ROW_VERDICTS = ("confirmed", "refuted", "uncertain", "unverified")
ROW_JUDGED = REPORT_ROW_VERDICTS[:2]
HARNESS_SCRIPT, HARNESS_WORD = "tier2-review.js", re.compile(r"'([^']*)'")
HARNESS_ASKS = re.compile(r"^const VERDICT_SCHEMA = .*?^ +verdict: \{ type: 'string', enum: \[([^\]]*)\]", re.M | re.S)
HARNESS_WRITES = re.compile(r"^const ledger = .*?^ +verdict: v && \[([^\]]*)\]\.indexOf\(v\.verdict\) !== -1 \? v\.verdict : ('[^']*')",
                            re.M | re.S)
#: The words of a return that `record-clean` takes for a clean one: the harness's `exit` of a review that ran to its end, how the
#: `shape` line of a review of a diff starts, and its `note` where no finding was raised and where every one was refuted
#: (DEPL-dShippedRelease-135), and how the `key` of a review of a diff starts, ahead of its round (DEPL-dShippedRelease-142). Then where
#: the harness's script states each: the `exit` and the `note` of a return with no report, in the arm that did not defer, the start of
#: the line with the `kind` a run has where its caller names none, and the key, with the two ends that stand in it after the round.
CLEAN_EXIT, CLEAN_SHAPE = "complete", "review-shape kind=diff-review"
CLEAN_NOTES = ("clean: 0 findings", "all findings adjudicated and refuted")
CLEAN_KEY = "diff-review-r"
CLEAN_WORDS = (CLEAN_EXIT, CLEAN_SHAPE, *CLEAN_NOTES, CLEAN_KEY)
HARNESS_CLEAN_EXIT = re.compile(r"\(deferred \? renderDeferral\(.*\) : \{ exit: '([^']*)'")
HARNESS_CLEAN_NOTE = re.compile(r"^ +(?:const note =|note:) deferred\n +\? .*\n +: '([^']*)',?$", re.M)
HARNESS_SHAPE = re.compile(r"^function renderShapeLine\(fields\) \{\n +return `(\S+ kind=)\$\{fields\.kind\} ", re.M)
HARNESS_KIND = re.compile(r"^const kind = a\.kind === undefined \? '([^']*)'", re.M)
HARNESS_KEY = re.compile(r"^function deriveReviewKey\(b, h\) \{\n +return `\$\{kind\}([^$`]*)\$\{round\}-\$\{isSpec \? specSubject : "
                         r"deriveSubjectPair\(b, h\)\}-\$\{", re.M)
HARNESS_PAIR = re.compile(r"^function deriveSubjectPair\(b, h\) \{\n.*\n +\? String\(b\)\.slice\(0, 12\) \+ '-' \+ "
                          r"String\(h\)\.slice\(0, 12\)$", re.M)
#: What a return of the review harness says where its review found nothing and it wrote no report: each key that `record-clean` reads
#: and what it has to say, in the order they are read (DEPL-dShippedRelease-135). A key that a return lacks is read as `NOT_RETURNED`,
#: which is what none of them says but `unverified` and `uncertain`: the harness leaves both out where no finding was raised. A false
#: is no zero. The record is written from `note`, `round` and `appendix` (DEPL-dShippedRelease-113). The `key` is read last: its round,
#: then the first twelve digits of each end of the range that the harness ran over, which `write_clean_record` compares with the
#: landing's. A run over an end that was no full sha has `unresolved-` there and names no range (DEPL-dShippedRelease-142).
NOT_RETURNED = object()
REVIEW_KEY = re.compile(CLEAN_KEY + "([1-9][0-9]*)-([0-9a-f]{12})-([0-9a-f]{12})-")
CLEAN_RETURN = (("report", lambda said: said is None), ("exit", lambda said: said == CLEAN_EXIT), ("pending", lambda said: said == []),
                ("confirmed", lambda said: said == [] or test_no_count(said)),
                ("unverified", lambda said: said is NOT_RETURNED or test_no_count(said)),
                ("uncertain", lambda said: said is NOT_RETURNED or test_no_count(said)),
                ("blockers", lambda said: said is None), ("note", lambda said: said in CLEAN_NOTES),
                ("shape", lambda said: isinstance(said, str) and (said + " ").startswith(CLEAN_SHAPE + " ")),
                ("round", lambda said: type(said) is int and said > 0), ("appendix", lambda said: isinstance(said, str)),
                ("key", lambda said: isinstance(said, str) and REVIEW_KEY.match(said) is not None))
#: What a return says in `exit` where an agent of its review never came back: the review is to be run again, and what the return says
#: so far is no result (DEPL-dShippedRelease-114).
REVIEW_DEFERRED = "deferred-platform"
#: The label of the range in the opening that `render_landing_record` writes, which a review harness spells as it likes, so no reader goes by it.
LANDING_RANGE_LABEL = "Reviewed range"
#: What the review harness folds to one space in a cell of its table of findings: each character that some reader ends a line on.
CELL_BREAKS = re.compile("[\r\n\x0b\x0c\x1c-\x1e\x85\u2028\u2029]+")
#: The columns of the table that `write_reason_record` writes: the ones the reader of a report asks for, and the reason.
REASON_COLUMNS = ("id", "lens", "ref", "verdict", "reason")
#: The backend `GATE_POST_MERGE=ci` reads, the one line its `read` prints, the line of a refusal, and how the refusal of a name
#: that no descriptor declares opens.
REMOTE_BACKEND = "remote-ci"
REMOTE_LINE = re.compile(r"verdict: remote-ci · (GREEN|RED|NONE|HELD|DEAD PROBE) · [0-9a-f]+ · (.*)")
REMOTE_REFUSED = re.compile(r"verdict-backends: refused · (.*)")
NO_BACKEND = "verdict = %s names no declared verdict backend"
#: The line `verdict_backends.py read` ends on, whichever backend answered: its state.
VERDICT_READ = re.compile(r"verdict: \S+ · (GREEN|RED|NONE|HELD|DEAD PROBE) · .*")
#: The driver's calls of the core item: one key of the gate-env file committed at a sha, by the driver's copy of the
#: lander's parser; one field set on the landing record; and the claims and the landing records fetched into this node's
#: caches.
READ_POLICY_KEY_SH = r'''load_driver_conf || exit 2
printf 'value %s\n' "$(read_policy_key "$(GIT show "$2:.githooks/gate-env.sh" 2>/dev/null)" "$3")"
'''
SET_FIELD_SH = '( load_driver_conf && main --deploy field "${@:2}" )'
SET_CARRIES_SH = '( load_driver_conf && main --deploy carries "$2" )'
#: The driver's answer to whether a build's run is a spec run, by its exit: 0 yes, 1 no, 2 unread (DEPL-dShippedRelease-106 S36).
SPEC_RUN_SH = '( load_driver_conf && main --spec-run "$2" ) 2>/dev/null'
#: The wait on a review that was fired (DEPL-dShippedRelease-106 S49): past its deadline the runtime kit's `waits.py` asks the owner.
REVIEW_WAIT = "landing-review"
#: The owner item of a review nobody finished, as that kit's `waits.py` raises it too, and its two answers.
REVIEW_ITEM, REVIEW_OPTIONS = "landing-review-stalled", ("re-fire", "dispose-with-reason")
#: The driver's one review trigger, asked for a landing: `$2` the build, `$3` the landed sha and `$4` the breakpoint's cause.
TRIGGER_REVIEW_SH = '( load_driver_conf && main --trigger "$2" --subject "landing:$3" --cause "$4" )'
READ_PATCHES_SH = r'''load_driver_conf || exit 2
read_gov_namespace quiet refs/gov/claims refs/gov/landing || { echo "$GN_WHY"; exit 2; }
rm -rf "$GN_DIR"
'''
#: The walk (DEPL-dShippedRelease-4): the step whose items it runs, the tag of its landing, and the items it judges here.
DEPLOY_STEP, MANDATE_ITEM, CLOSE_ITEM = "step.deploy", "item.deploy.mandate", "item.deploy.close"
SNAPSHOT_ITEM = "item.deploy.snapshot"
SAY_WALK, SAY_CLOSE, SAY_WIRED = "deploy", "close", "wired"
#: The driver's verb of the landing review, which is a breakpoint of the walk and no item of it.
REVIEW_VERB = "review"
#: The runtime kit's point whose adapter rows run a command item for the supervisor (DEPL-dShippedRelease-58).
ADAPTER_POINT = "point.command-adapters"
#: The release slot (DEPL-dShippedRelease-15): the point a green core verdict opens, the kind of the rows run there, and where
#: this node keeps what each run said, under the git common dir.
RELEASE_POINT, RUNNER_KIND, RELEASE_DIR = "point.flow.release", "release-runner", "release"
#: The runtime kit's point registry, beside its `points.py`, and the program that fills the tokens of one of its rows: the kit's
#: folder and the repository are its words, the row its stdin, and it prints the argv or says why there is none.
POINTS_FILE = "points.toml"
RENDER_ARGV_PY = """import json, sys
sys.path.insert(0, sys.argv[1])
import supervise
row = json.load(sys.stdin)
try:
    print(json.dumps(supervise.render_adapter_argv(row["run"], row, *sys.argv[1:])))
except LookupError as e:
    sys.exit(str(e))
"""
#: The one item the walk writes past before it stops, whatever stopped it, and the item run beside its wait
#: (DEPL-dShippedRelease-56). The full bar runs for the length of a landing's wait, and a bar that nobody may run here, as under
#: `policy-file.on-missing-expansion = "refuse"`, gives none for good, as does one that died and that no lander starts again: the landing is
#: on record for each (DEPL-dShippedRelease-106 S54).
WALK_RECORD_ON_HOLD = {"item.deploy.core": "item.deploy.record"}
#: The item whose record the walk fills in with what the landing carried, as soon as the record stands.
CARRIED_BY = "item.deploy.record"
#: The exit that says there is nothing left to land. No other exit and no crash reads as it.
NOTHING_OWED = 5
#: The comparison record's fields in the order written, a pure literal: the `comparison` row of the record kinds holds the
#: same list.
COMPARISON_FIELDS = ("sha", "tree", "verdict-tree", "tip", "mode", "result")
#: The values of `build.closes` under which a landing closes its build, the wait a filed red holds it on, and the file
#: names of the mailbox copies in a build folder.
CLOSES_AT_LANDING, CORE_WAIT, MAIL_COPIES = ("at-landing", "at-landing-maintain-owns"), "core-settled", "*-mailbox-message-*.md"
#: The third value of `build.closes`, which waits for a release, and that of `build.release-hold` under which the walk stops too.
AFTER_RELEASE, WHOLE_CLOSE = "after-release-verifies", "whole-close"
#: The chain of answers on one release hold (DEPL-dShippedRelease-5): its namespace under `refs/gov/`, one ref per build and
#: landed commit, its first line, its fields in the order written, and the answers it takes. `VERIFIED` and `CLOSE_ANYWAY` end
#: the hold, `KEEP_WAITING` starts its clock again, and `PARKED` stops it, which the `KEEP_WAITING_LIMIT`th `KEEP_WAITING` does
#: (DEPL-dShippedRelease-30 S8).
HOLD_NS, HOLD_HEAD, HOLD_FIELDS = "release-hold", "gov-release-hold %s/%s", ("answer", "by", "exit-id", "environment", "outcome")
KEEP_WAITING, CLOSE_ANYWAY, VERIFIED, PARKED = "keep-waiting", "close-unreleased", "verified", "parked"
HOLD_ENDS, HOLD_ANSWERS, KEEP_WAITING_LIMIT = (VERIFIED, CLOSE_ANYWAY), (KEEP_WAITING, CLOSE_ANYWAY, VERIFIED, PARKED), 3
PARKED_WORDS = "parked at the third keep-waiting answer"
#: The two waits of a hold and the kind of its owner item, with the item's options, the second recommended. An answer is mail to
#: the project, posted under the project's name and not the build's, so that is where the second wait looks.
RELEASE_WAIT, HOLD_WAIT, HOLD_ITEM = "deploy.released", "release-hold", "release-hold"
HOLD_OPTIONS, ANSWER_MAIL = (CLOSE_ANYWAY, KEEP_WAITING), "refs/gov/mail/project/"
#: The seconds after which a close that its release lets by, and another term or another landing holds, is asked again.
CLOSE_AGAIN_S = 3600
#: The record that a landed commit's release is over, as the integrations kit's release program writes it: its namespace, its
#: first line and its fields, that program's own. And the kit's anchor.
EXIT_NS, EXIT_HEAD, RELEASE_EXIT_FIELDS = "release-exit", "gov-release-exit %(sha)s", ("sha", "outcome", "environment", "release-id")
RELEASE_SCRIPT = "release.py"
#: What a records landing commits by itself, each a glob from the build folder: the mailbox copies and the review records.
LANDING_RECORDS = ("build/" + MAIL_COPIES, "reviews/*.md")
#: The driver's calls of the walk: the items it runs, a comparison written on the tip read, the held owner gates of a
#: build, the claims fetched, and the notice of a landing built and pushed.
READ_VERBS_SH = r'''load_driver_conf || exit 2
echo "slug $DEPLOY_SLUG_VERBS"; echo "sha $DEPLOY_SHA_VERBS"
'''
WRITE_COMPARISON_SH = r'''load_driver_conf || exit 2
[ "$RUN_CLAIMS" = on ] || { echo "not recorded: RUN_CLAIMS is off"; exit 0; }
read_landing_ref "$2" comparison || { echo "$LANDING_WHY"; exit 2; }
if [ -n "$LANDING_TIP" ] && [ "$(GIT log -1 --format=%B "$LANDING_TIP" --)" = "$3" ]; then echo "recorded already"; exit 0; fi
write_landing_ref "$2" "$LANDING_TIP" "$3" comparison || { echo "$GOVREF_WHY"; exit 2; }
echo recorded
'''
READ_GATES_SH = r'''load_driver_conf || exit 2
_og_tags=""; _og_why=""
read_held_gates "$2" || exit 2
echo "held $_og_tags"; echo "why $_og_why"
'''
READ_CLAIMS_SH = r'''load_driver_conf || exit 2
[ "$RUN_CLAIMS" = on ] || exit 0
read_gov_namespace quiet refs/gov/claims || { echo "$GN_WHY"; exit 2; }
rm -rf "$GN_DIR"
'''
#: The same read where a repository with no conf of the driver has no claims to read.
READ_KEPT_CLAIMS_SH = '[ -f "$(git rev-parse --show-toplevel)/.unattended.conf" ] || exit 0\n' + READ_CLAIMS_SH
#: The calls of the release hold: its chain fetched, an answer written on the tip read, every exit record fetched, and the
#: first sighting this node has of each commit of a ref, `$2` the ref and the commits after it.
READ_HOLD_SH = r'''load_driver_conf || exit 2
read_landing_ref "$3" "release-hold/$2" || { echo "$LANDING_WHY"; exit 2; }
echo "tip ${LANDING_TIP:--}"
'''
WRITE_HOLD_SH = r'''load_driver_conf || exit 2
[ "$RUN_CLAIMS" = on ] || { echo "RUN_CLAIMS is off, so no answer is written"; exit 2; }
resolve_claim_remote >/dev/null 2>&1 || { echo "the clone does not declare exactly one remote"; exit 2; }
write_landing_ref "$3" "$4" "$5" "release-hold/$2" && exit 0 || rc=$?
echo "$GOVREF_WHY"; exit "$rc"
'''
READ_EXITS_SH = r'''load_driver_conf || exit 2
read_gov_namespace quiet refs/gov/release-exit || { echo "$GN_WHY"; exit 2; }
rm -rf "$GN_DIR"
'''
READ_SIGHTED_SH = r'''load_driver_conf || exit 2
add_feed_sightings refs/gov/remote/
ref=$2; shift 2
for at in "$@"; do printf '%s\t%s\n' "$ref" "$at"; done | read_first_seen | while read -r seen; do echo "seen $seen"; done
'''
POST_NOTICE_SH = r'''load_driver_conf || exit 2
out=$( ( main --mail landing "$2" "$3" ) ); out=${out//$'\r'/}; echo "$out"
case "$out" in "notice — refs/gov/mail/"*" "*" "*) ;; *) exit 1 ;; esac
read -r ref tip chain <<<"${out#"notice — "}"
[ "$tip" != 0 ] || tip=""
mapfile -t made < <(GIT rev-list --reverse "$chain" ${tip:+"^$tip"} | tr -d '\r')
resolve_claim_remote >/dev/null 2>&1 || { echo "the clone does not declare exactly one remote"; exit 2; }
[ -n "$RUNLOG_GITDIR" ] || resolve_runlog_dirs || :
resolve_gov_door; GOVREF_RUNNER=observe_remote; GOVREF_REMOTE=$CR_NAME; GOVREF_GITDIR=$RUNLOG_GITDIR
write_gov_ref "$ref" "$tip" "$chain" "${made[@]:0:${#made[@]}-1}" || { echo "$GOVREF_WHY"; exit 2; }
'''


class RemoteUnanswered(ValueError):
    """A read that failed because the remote did not answer, which refuses nothing: asked again, it may answer."""


class GitUnread(ValueError):
    """A git read that failed: it says nothing of what it was asked for, so nobody takes it for an empty answer."""


class RecordUndisposed(Exception):
    """A record of a landing's review was written and its disposal did not complete: `code` is the disposal's exit."""

    def __init__(self, code):
        super().__init__(code)
        self.code = code


class PriorUnderived(ValueError):
    """Nothing says what tip of the default branch a landing was made on: the lander left no record of it here, and the history holds no
    merge that names one. It is an answer about the landing, where any other `ValueError` is a read that failed."""


class RangeUnpinned(ValueError):
    """This node cannot tell where the range of a landing starts, so it can hold no review report to it."""


class PinRefused(RangeUnpinned):
    """The review harness kit pins no range of a landing on this node, so there is no tip to compare a review's with. Its text is
    `<cls> · <why>`, `cls` the word that kit classes the refusal by (DEPL-dShippedRelease-125 S30)."""

    def __init__(self, cls, why):
        super().__init__("%s · %s" % (cls, why))
        self.cls = cls


class RangeUnreadable(ValueError):
    """A review report states a range with an end that is a name, which moves, so no node can hold a landing to it."""


class ShapeDiffers(ValueError):
    """The table of a review report confirms more findings than the line the review harness stated their count on, or fewer: a
    copy that lost a row, or gained one."""


class AppendixMissing(ValueError):
    """A review report holds no table of findings, and its verdict or the review harness's own line says that there are some."""


class FindingsMissing(ValueError):
    """The table of a review report holds no finding at all, or none that is confirmed beside a verdict which says that there are
    some."""


class RowsUnjudged(ValueError):
    """The table of a review report holds a finding that nobody confirmed or refuted, so the review is not over."""


def read_policy_value(key, root):
    """The value `key` resolves to at the landed revision, by the policy kit's `resolve`. ValueError naming the
    key on a refusal, and where the landed file sets this key to a value its row refuses, which `resolve` answers
    from the last valid revision; LookupError where the policy kit does not resolve."""
    policy, _guard = read_policy_kit()
    try:
        hit = policy.resolve(key, str(root))
        bad = policy.read_revision(str(root))["problems"] if hit.source == "last-valid" else ()
    except policy.Refusal as e:
        raise ValueError("%s does not resolve: %s" % (key, e)) from None
    why = next((p.why for p in bad if p.key == key), None)
    if why:
        raise ValueError("%s is set to a refused value at the landed revision: %s" % (key, why))
    return hit.value


def read_record_message(root, at, tries):
    """`(message, why)` of the commit `at` of a record this node's cache holds, git asked up to `tries` times: `(None, why)` where no
    try answered, `why` the last one's exit and the last line git wrote, so a read that failed is never said to be a commit that is
    not here (DEPL-dShippedRelease-165). A caller whose own fetch named `at` asks twice, since that commit has to be here."""
    for _try in range(tries):
        p = subprocess.run(["git", "-C", str(root), "log", "-1", "--format=%B", at, "--"], capture_output=True, encoding="utf-8",
                           errors="replace", stdin=subprocess.DEVNULL, env=read_clean_env())
        if p.returncode == 0:
            return p.stdout.strip(), ""
    said = p.stderr.strip().splitlines() or ["it wrote nothing"]
    return None, "git log exited %d, %s" % (p.returncode, said[-1])


def read_git_answer(root, *args):
    """The stdout of the git read `args`, for a caller to whom an empty one is an answer: no entry, no file moved, a clean tree.
    `GitUnread` naming the command and its exit where git did not answer. `check_git_reads` holds this module to it."""
    rc, said = read_git(root, *args)
    if rc != 0:
        raise GitUnread("git %s did not answer, exit %d, so what it reads is unknown" % (args[0], rc))
    return said


def run_remote_git(root, bound, *args):
    """A git command that asks the remote, stopped after `bound` seconds and never prompting: `(exit, stdout)`."""
    try:
        p = subprocess.run(["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=bound, env=read_clean_env(GIT_TERMINAL_PROMPT="0"))
    except subprocess.TimeoutExpired:
        return 124, ""
    return p.returncode, p.stdout


def read_advertised_tip(root):
    """`(sha, why)`: the default branch's tip as the remote advertises it now, its heads fetched first, `why`
    empty where that fetch held, so every ref read after it is current; `(None, why)` where the tip is unread.
    The remote and branch are the ladder's, the branch the remote's own `HEAD` where the ladder names none."""
    remote, branch, _observed, refusal = resolve_remote(root)
    if not remote:
        return None, refusal or "this clone has no remote"
    ref = "refs/heads/%s" % branch if branch else "HEAD"
    rc, out = run_remote_git(root, READ_BOUND_S, "ls-remote", "--", remote, ref)
    if rc != 0:
        return None, "the remote did not answer, git ls-remote exited %d" % rc
    sha = next((s for s, _tab, name in (ln.partition("\t") for ln in out.splitlines()) if name.strip() == ref), None)
    if not sha:
        return None, "the remote advertises no %s" % ref
    rc, _out = run_remote_git(root, FETCH_BOUND_S, "fetch", "--quiet", "--no-tags", "--no-write-fetch-head", "--",
                              remote, "+refs/heads/*:refs/remotes/%s/*" % remote)
    if resolve_commit(root, sha) is None:
        return None, "the advertised tip %s was not fetched, git fetch exited %d" % (sha[:8], rc)
    return sha, "the remote's other heads were not fetched, git fetch exited %d" % rc if rc else ""


def read_readme_edges(text, build, root, where):
    """The relation edges the build README `text` of `build` declares, by the memory-tree kit's `parse_relations`,
    which reads a file. ValueError naming `where` it was read where it does not parse."""
    read_memory_tree("gen_build_index.py")
    from gen_build_index import Problem, parse_front_matter, parse_relations, read_relation_rows
    with tempfile.TemporaryDirectory(prefix="deploy-readme-") as scratch:
        write_fixture_files(scratch, {"README.md": text + "\n"})
        try:
            return parse_relations(parse_front_matter(str(pathlib.Path(scratch, "README.md")), build),
                                   read_relation_rows(), str(root))
        except Problem as e:
            raise ValueError("the README of %s at %s does not read: %s" % (build, where, e)) from None


def read_replacing_builds(slug, root, tip, keys):
    """The builds whose README at `tip` declares one of the relation `keys` over the build `slug`, sorted, by
    the memory-tree kit's `parse_relations`. ValueError where a README naming it there does not read."""
    memory_root = resolve_memory_root(root)
    rc, out = read_git(root, "grep", "-E", "-e", "^(%s)[ \t]*:" % "|".join(keys), tip, "--",
                       ":(top,glob)%s/builds/*/README.md" % memory_root)
    if rc > 1:
        raise GitUnread("the relations of the READMEs at %s do not read, git grep exited %d" % (tip[:8], rc))
    # each line is `<tip>:<path>:<the line>`; only a README naming the slug on one is parsed
    paths = dict.fromkeys(ln.split(":")[1] for ln in out.splitlines() if slug in ln.split(":", 2)[2])
    found = []
    for path in paths:
        build = path.split("/")[-2]
        edges = read_readme_edges(read_git_answer(root, "show", "%s:%s" % (tip, path)), build, root, tip[:8])
        if any(e["key"] in keys and e["owner"] == slug for e in edges):
            found.append(build)
    return sorted(found)


def read_unit_rows(text):
    """`[(id, Status word)]` of each unit row, in table order, of the generated units region of the README `text`; `[]`
    where the region holds no row or is not there."""
    read_memory_tree("gen_build_index.py")
    from gen_build_index import UNITS_CLOSE, UNITS_OPEN
    units = re.search("^%s$(.*?)^%s$" % (re.escape(UNITS_OPEN), re.escape(UNITS_CLOSE)), text, re.M | re.S)
    return UNIT_ROW.findall(units[1]) if units else []


def read_build_rows(text):
    """The Status words of `read_unit_rows`."""
    return [word for _uid, word in read_unit_rows(text)]


def read_commit_readme(slug, sha, root):
    """The README of `slug` at the commit `sha`, None where that commit holds none. ValueError where the commit does not
    read here, which is neither."""
    path = "%s/builds/%s/README.md" % (resolve_memory_root(root), slug)
    rc, held = read_git(root, "ls-tree", "--full-tree", "--name-only", sha, "--", path)
    if rc != 0:
        raise ValueError("the tree of %s does not read here, git ls-tree exited %d" % (sha[:8], rc))
    return read_git(root, "show", "%s:%s" % (sha, path))[1] if held else None


def read_deferred_units(slug, sha, root):
    """The units of `slug` whose rows read `DEFERRED` in its README at the landed `sha`: what that landing carries forward.
    ValueError where the commit does not read here, holds no README of it, or holds one whose units table has no row that reads
    (DEPL-dShippedRelease-138 S36), so an unread landing is never one that finished: its lease would end for good.
    WHAT IT DOES NOT CHECK: a table that lost some of its rows and not all."""
    text = read_commit_readme(slug, sha, root)
    rows = read_unit_rows(text or "")
    if not rows:
        raise ValueError("%s holds no %s %s" % (sha[:8], "README of" if text is None else "row that reads in the units table of", slug))
    return [uid for uid, word in rows if word == "DEFERRED"]


def test_carry_forward_landing(slug, sha, root):
    """Whether the landing of `sha` closed `slug` by carry-forward, at least one unit row at that commit `DEFERRED`: another
    run of the slug owes those units, so its lease is handed over and never ended (DEPL-dShippedRelease-69 S1). It is not
    `test_spec_run_landing`, which wants every row so: a build run that shipped a unit and deferred one carries too."""
    return bool(read_deferred_units(slug, sha, root))


def print_carry_forward(slug, sha, root):
    """The verb `carry-forward`, for the driver's closer: the units `read_deferred_units` finds, printed -> 0, 1 for none.
    The line and the exit say the same, so a crash, whose exit is 1 too, is not read as none. ValueError, a dead probe, on a landing
    that function does not read."""
    full = resolve_full_sha(sha, root)
    try:
        units = read_deferred_units(slug, full, root)
    except ValueError as e:
        raise ValueError("%s · %s" % (DEAD, e)) from None
    print("carry-forward — %s · %s" % (slug, "deferred %s" % " ".join(units) if units else "no unit deferred"))
    return 0 if units else 1


def read_handovers(slug, root):
    """`[(landed sha, epoch)]` of each record of the build lease of `slug` that ends on a `HANDOVER_LINE`, newest first, the epoch None
    where that record is no release at an epoch: the one reader of the hand-overs on a lease's history (DEPL-dShippedRelease-123).
    It reads this node's copy of the lease, which the caller has just had fetched. ValueError where that copy does not read."""
    ref, opens = LEASE_CACHE % slug, HANDOVER_LINE % ""
    if resolve_commit(root, ref) is None:
        return []
    rc, said = read_git(root, "log", "--first-parent", "--format=%B%x00", "--grep=^" + opens, ref, "--")
    if rc != 0:
        raise ValueError("the history of the build lease of %s does not read here, git log exited %d" % (slug, rc))
    found = []
    for lines in (text.splitlines() for text in said.split("\0")):
        record = dict(ln.split(": ", 1) for ln in lines if ": " in ln)
        handed = record.get("status") == LEASE_HANDED and EPOCH.fullmatch(record.get("epoch", ""))
        found += [(ln[len(opens):], int(record["epoch"]) if handed else None) for ln in lines if ln.startswith(opens)]
    return found


def read_handover_epoch(slug, sha, root):
    """The epoch at which the landing of the full `sha` handed the build lease of `slug` over, None where it did not: that of the
    newest of `read_handovers` naming it, whatever was written on the lease since. ValueError where the record that names it is no
    release, which is not no hand-over (DEPL-dShippedRelease-95)."""
    named = [epoch for landed, epoch in read_handovers(slug, root) if landed == sha]
    if named and named[0] is None:
        raise ValueError("the record of the build lease of %s that names %s is no hand-over" % (slug, sha[:8]))
    return named[0] if named else None


def print_handover_landing(slug, epoch, root):
    """The verb `handover-landing`, for the driver's `--lease released`: the landing that handed the build lease of `slug` over at
    `epoch`, printed -> 0, 1 for none. ValueError where none does and a record naming a landing is no hand-over, since that one may
    have been it. The line and the exit say the same, as `print_carry_forward`'s do."""
    found = read_handovers(slug, root)
    landed = next((sha for sha, at in found if at == epoch), None)
    if landed is None and any(at is None for _sha, at in found):
        raise ValueError("a record of the build lease of %s that names a landing is no hand-over" % slug)
    print("handover — %s · epoch %d · %s" % (slug, epoch, landed or "none"))
    return 0 if landed else 1


def print_handover_epoch(slug, sha, root):
    """The verb `handover-epoch`, for the driver's closer: `read_handover_epoch`, printed -> 0, 1 for none. The line and the exit
    say the same, as `print_carry_forward`'s do."""
    epoch = read_handover_epoch(slug, resolve_full_sha(sha, root), root)
    print("handover — %s · %s" % (slug, "epoch %d" % epoch if epoch else "none"))
    return 0 if epoch else 1


def print_build_status(slug, sha, root):
    """The verb `build-status`, for the driver's draw: the build status word of `slug` at the commit `sha`, `none` where its
    README holds no such line, `absent` where there is no README -> 0 for a word of the memory-tree kit's `TERMINAL`, else
    1. ValueError where the commit does not read here."""
    full = resolve_full_sha(sha, root)
    read_memory_tree("tree_lib.py")
    from tree_lib import TERMINAL
    word = "absent" if read_commit_readme(slug, full, root) is None else read_build_status(slug, full, root)[0] or "none"
    print("build-status — %s · %s" % (slug, word))
    return 0 if word in TERMINAL else 1


def read_build_status(slug, tip, root):
    """`(status, closed)` of the build `slug` from its README's generated index region at `tip`: the word of the
    `**Build status:**` line, None where there is none, and whether its units table holds a `CLOSED` row."""
    read_memory_tree("gen_build_index.py")
    from gen_build_index import MARK_CLOSE, MARK_OPEN
    text = read_git(root, "show", "%s:%s/builds/%s/README.md" % (tip, resolve_memory_root(root), slug))[1]
    index = re.search("^%s$(.*?)^%s$" % (re.escape(MARK_OPEN), re.escape(MARK_CLOSE)), text, re.M | re.S)
    status = STATUS_LINE.search(index[1]) if index else None
    return status and status[1], "CLOSED" in read_build_rows(text)


def test_parent_landed(slug, tip, root):
    """Whether the parent `slug` shipped units: its README at `tip` holds a `CLOSED` unit row, and its build
    status reads CLOSED, or DEFERRED where the policy kit's `derive_landed_builds` names it at the landed
    revision, a build run that carried a unit forward. A refusal of that reader is not landed, its reason printed.
    No run record is read here: a spec run lands one too, and ships nothing."""
    status, closed = read_build_status(slug, tip, root)
    if not closed or status != "DEFERRED":
        return closed and status == "CLOSED"
    policy, _guard = read_policy_kit()
    import check_policy
    try:
        return slug in check_policy.derive_landed_builds(str(root), [slug])
    except policy.Refusal as e:
        print("%s — %s · the landed builds do not read: %s" % (SAY, slug, e))
        return False


def read_landing_rows(build, root):
    """`read_build_rows` of the README of `build` at `HEAD`, the commit that lands, read when this is called."""
    path = "%s/builds/%s/README.md" % (resolve_memory_root(root), build)
    return read_build_rows(read_git(root, "show", "HEAD:%s" % path)[1])


def test_ceilings_alone(root):
    """Whether what `HEAD` adds to the default branch as the remote advertises it moves nothing that ships but the ceilings of gate legs
    (DEPL-dShippedRelease-106 S31): each path is under the memory root, is one of `CEILING_FILES`, or is one of `CEILING_HOMES` whose every
    changed line says a ceiling. A rename reads as both its paths. ValueError where the tip or the range does not read.
    WHAT IT DOES NOT CHECK: that a file of `CEILING_FILES` moved by a ceiling alone. The manifest is rendered from those homes, so another
    change of it has its own line there, and the bar refuses a manifest that is not their render."""
    tip, why = read_advertised_tip(root)
    if not tip:
        raise ValueError("the advertised tip is unread: %s" % why)
    memory = resolve_memory_root(root) + "/"
    for path in read_added_paths(tip, root):
        name = path.rpartition("/")[2]
        if path.startswith(memory) or name in CEILING_FILES:
            continue
        rc, said = read_git(root, "diff", "--no-renames", "--unified=0", "%s...HEAD" % tip, "--", ":(top,literal)" + path)
        moved = [ln for ln in said.splitlines() if ln[:1] in "+-" and not re.match(r"(\+\+\+|---) ", ln)]
        if rc != 0 or name not in CEILING_HOMES or not moved or not all(map(CEILING_LINE.fullmatch, moved)):
            return False
    return True


def test_spec_run_landing(build, root):
    """Whether the landing of `build` is a spec run's, the one rule of it (DEPL-dShippedRelease-106 S31, S32 and S36). Its README at `HEAD`
    holds at least one unit row that reads `DEFERRED` and none that reads anything but that, `WONTDO` or `CLOSED`; a `CLOSED` row only
    where `test_ceilings_alone`; and the driver's `--spec-run` says that its run is one. No row at all is no spec run, and a spec run
    reads as one only once it has flipped its units, rendered the region and committed it (DEPL-dShippedRelease-82). An answer of no
    that the rows alone do not give is printed with why, a read that failed among them."""
    rows = set(read_landing_rows(build, root))
    if "DEFERRED" not in rows or not rows <= {"DEFERRED", RETIRED, "CLOSED"}:
        return False
    try:
        why = "a unit is CLOSED and the landing moves more than ceilings" if "CLOSED" in rows and not test_ceilings_alone(root) else ""
        if not why:
            rc, said = run_queue_driver(root, SPEC_RUN_SH, build)
            why = "" if rc == 0 else said[-1]
    except (ValueError, LookupError) as e:
        why = str(e)
    if why:
        print("%s — %s · no spec run · %s" % (SAY, build, why))
    return not why


def derive_parent_state(slug, root, tip):
    """`(state, link, detail)` of the parent `slug` at the advertised tip `tip`, the first of `absent`, `landed`,
    `superseded`, `withdrawn` and `held` that holds; `link` is the replacement's slug on `superseded`, else None.
    Only an end reads `withdrawn`: a recorded move to one, a build status of `RETIRED`, or the phase `ABORTED` whatever its halt code. A
    build status of DEFERRED is no end, so a parent carried forward falls through to `held`. ValueError on a read that is
    refused or two replacements."""
    folder = "%s/builds/%s/" % (resolve_memory_root(root), slug)
    rc, out = read_git(root, "ls-tree", "--full-tree", "--name-only", tip, "--", folder)
    if rc != 0:
        raise GitUnread("the tree of the tip %s does not read, git ls-tree exited %d" % (tip[:8], rc))
    names = {ln.rpartition("/")[2] for ln in out.splitlines()}
    if "README.md" not in names:
        return "absent", None, "the tip %s holds no %sREADME.md" % (tip[:8], folder)
    if test_parent_landed(slug, tip, root):
        return "landed", None, "its units shipped, build status %s at %s" % (read_build_status(slug, tip, root)[0], tip[:8])
    _policy, guard = read_policy_kit()
    run = read_git(root, "show", "%s:%sRUN.md" % (tip, folder))[1] if "RUN.md" in names else ""
    phase = guard.read_run_fact(run, "phase") if run else None
    moved = read_parent_move(slug, root)
    links = read_replacing_builds(slug, root, tip, REPLACING_KEYS + (MERGING_KEYS if moved == MERGED else ()))
    if len(links) > 1:
        raise ValueError("%s is replaced by %s at %s, and a link moves to one build" % (slug, " and ".join(links), tip[:8]))
    if links:
        return "superseded", links[0], "by %s" % links[0]
    if moved in PLAN_ENDS:
        return "withdrawn", None, "its last recorded move is to %s" % moved
    if read_build_status(slug, tip, root)[0] == RETIRED:
        return "withdrawn", None, "every unit of it is retired, build status %s at %s" % (RETIRED, tip[:8])
    text = read_parent_run(slug, root, tip)
    last = guard.read_run_fact(text, "phase") if text else None
    if last == WITHDRAWN_PHASE or check_parent_ended(slug, text, moved, root):
        return "withdrawn", None, "it ended, last move %s, phase %s" % (moved or "none", last or "none")
    return "held", None, "not landed at %s, phase %s" % (tip[:8], phase or "none")


def read_parent_state(slug, root):
    """`(state, link)` of the parent `slug` at the tip the remote advertises now (I7): `derive_parent_state`'s
    answer, or `held` where the remote does not answer, so a network fault never reads landed."""
    tip, _why = read_advertised_tip(root)
    return derive_parent_state(slug, root, tip)[:2] if tip else ("held", None)


def resolve_parent_chain(slug, build, root, tip):
    """The parent `slug` of `build` followed through each `superseded` link to its end: `[(slug, state,
    detail)]`. ValueError naming the cycle where a link names a build the chain already holds, `build` too."""
    chain, walked = [build, slug], []
    while True:
        state, link, detail = derive_parent_state(chain[-1], root, tip)
        walked.append((chain[-1], state, detail))
        if state != "superseded":
            return walked
        if link in chain:
            raise ValueError("a supersede cycle: %s" % " -> ".join(chain[chain.index(link):] + [link]))
        chain.append(link)


def write_parent_link(build, old, new, root):
    """The parent `old` of `build` replaced by `new` on the README's own `parents:` or `depends-on:` line, kept
    once, in the working tree and uncommitted. ValueError where no edge names `old`."""
    path = pathlib.Path(root) / resolve_memory_root(root) / "builds" / build / "README.md"
    key = next((e["key"] for e in read_parent_edges(build, root) if e["target"] == old), None)
    if key is None:
        raise ValueError("%s names no parent %s to move" % (path.as_posix(), old))
    text = path.read_bytes().decode("utf-8")
    line = re.search(r"^%s[ \t]*:([^\r\n]*)" % re.escape(key), text, re.M)
    kept = list(dict.fromkeys(new if p == old else p for p in line[1].split()))
    path.write_bytes((text[:line.start(1)] + " " + " ".join(kept) + text[line.end(1):]).encode("utf-8"))


def check_carries_unlanded(head, parent, tip, root):
    """None where `head` is proved to hold no commit of `parent`'s kept branch that `tip` lacks, else why it is
    not. The branch is read at its local ref and its remote-tracking one; a parent with neither is not proved."""
    text, why = read_parent_run(parent, root, tip), "%s has no run record naming a kept branch" % parent
    tips = set()
    if text:
        try:
            tips.add(resolve_kept_tip(parent, text, root)[1])
        except ValueError as e:
            why = str(e)
        _policy, guard = read_policy_kit()
        branch = (guard.read_run_fact(text, "run-branch") or "").strip().removeprefix("refs/heads/")
        tips.add(resolve_commit(root, "refs/remotes/%s/%s" % (resolve_remote(root)[0], branch)) if branch else None)
    tips.discard(None)
    if not tips:
        return why
    reads = [read_git(root, "rev-list", *shas, "^%s" % tip) for shas in (sorted(tips), [head])]
    if any(rc != 0 for rc, _out in reads):
        return "the commits of %s past the tip do not read" % parent
    shared = set(reads[0][1].split()) & set(reads[1][1].split())
    return "the head holds %d unlanded commit(s) of %s, %s among them" % (
        len(shared), parent, min(shared)[:8]) if shared else None


def run_runtime_verb(root, anchor, *argv, text=None):
    """`run_kit_verb` of the runtime kit."""
    return run_kit_verb(root, "runtime", anchor, *argv, text=text)


def run_kit_verb(root, home, anchor, *argv, text=None):
    """`(exit, the lines said)` of the script `anchor` of the kit `home` run in `root`, `text` on its stdin or nothing, as UTF-8
    bytes with each line end as it stands, which a text-mode pipe on Windows would rewrite; a kit that does not resolve, a script
    that does not start and a call past `WAIT_BOUND_S` each answer exit 2 with the reason."""
    try:
        script = resolve_kit_dir(home, anchor, KIT) / anchor
        given = {"stdin": subprocess.DEVNULL} if text is None else {"input": text.encode("utf-8")}
        p = subprocess.run([sys.executable, str(script), *argv], cwd=str(root), **given, capture_output=True, timeout=WAIT_BOUND_S)
    except (LookupError, OSError) as e:
        return 2, [str(e)]
    except subprocess.TimeoutExpired:
        return 2, ["%s did not answer within %d s" % (anchor, WAIT_BOUND_S)]
    out, err = (said.decode("utf-8", "replace").replace("\r\n", "\n").replace("\r", "\n").strip() for said in (p.stdout, p.stderr))
    return p.returncode, (out or err or "exit %d" % p.returncode).splitlines()


def write_deploy_wait(kind, record, build, ref, hours, root):
    """The wait `kind` of `build` on `record` declared by the runtime kit's `waits.py`, `on` the ref or prefix `ref`,
    its deadline `hours` from now -> the line it said."""
    rc, said = run_wait_declare(kind, record, build, ref, int(float(hours) * 3600), root)
    return said if rc == 0 else "no wait declared: %s" % said


def run_wait_declare(kind, record, build, ref, seconds, root):
    """`(exit, the last line)` of `waits.py declare` of that wait, `seconds` its deadline from now."""
    rc, said = run_runtime_verb(root, "waits.py", "declare", kind, record, build, "--on", ref, "--seconds", str(seconds))
    return rc, said[-1]


def write_parent_wait(build, parent, root):
    """The `parent-landing` wait of `build` on `parent`, on the parent's own mailbox prefix, where its `landed`
    notice is posted, to `flow.wait-ceiling` -> the line it said."""
    return write_deploy_wait("parent-landing", parent, build, "refs/gov/mail/%s/" % parent,
                             read_policy_value("flow.wait-ceiling", root), root)


def print_parent_routes(build, ended, root):
    """The route `deps.on-parent-withdrawn` answers `build` in deploying with, one line each: `derive_parent_route`'s,
    and where that read holds no parent of `ended` withdrawn, or refuses, the key's value and the parents."""
    try:
        lines = derive_parent_route(build, "deploying", root)
    except ValueError as e:
        lines = ["unanswered · %s" % e]
    lines = [ln for ln in lines if ln != "route none"]
    if not any(ln.startswith("route ") for ln in lines):
        lines.append("route %s · parent %s · an end the parent route does not read, so the caller records the move" % (
            read_policy_value("deps.on-parent-withdrawn", root), " ".join(ended)))
    for line in lines:
        print("%s — deps.on-parent-withdrawn · %s" % (SAY, line))


def read_landing_parents(build, root):
    """`(the value of deps.landing, the advertised tip or None, rows)`, every read the answer of `deploy.parents` rests
    on, nothing declared and no file written. A row is `(chain, admits, why)`, one per parent the README names: the
    parent's `resolve_parent_chain`, whether its end admits the landing, and why it does or does not where `test-decides`
    judged it. A landed end admits and a withdrawn one never does; a held or absent one admits only where `test-decides`
    proves the head free of it and the head's tree holds a green verdict. The landing of a spec run with a parent carries no product, so
    it has no row, and None for the value, unread. ValueError on a refused read; LookupError where a kit is missing."""
    parents = [e["target"] for e in read_parent_edges(build, root)]
    if parents and test_spec_run_landing(build, root):   # with no parent there is nothing to be exempt from, and the read costs a process
        return None, None, []
    tip, why = read_advertised_tip(root) if parents else (None, "")
    landing = read_policy_value("deps.landing", root)
    chains = [resolve_parent_chain(p, build, root, tip) if tip else [(p, "held", "the advertised tip is unread: %s" % why)]
              for p in parents]
    decides = bool(tip) and landing == "test-decides"
    red = (why or check_head_verdict(root)) if decides else None
    rows = []
    for chain in chains:
        slug, state, _detail = chain[-1]
        judged = decides and state not in ("landed", "withdrawn")
        held = (check_carries_unlanded("HEAD", slug, tip, root) or red) if judged else None
        rows.append((chain, state == "landed" or judged and not held, held or (
            "admitted: the head holds none of its unlanded commits and its tree is green" if judged else "")))
    return landing, tip, rows


def test_parents_admit(build, root, rows=None):
    """Whether the parents of `build` admit its landing, true exactly where `run_deploy_parents` answers `land`: every
    row of `read_landing_parents` admits, a build with no parent and a spec run having none. `rows` are that reader's
    where the caller holds them. Without them they are read here with nothing printed, and a read that gave no answer is none here
    either (DEPL-dShippedRelease-125 S33): ValueError on a refused one, `RemoteUnanswered` where the advertised tip is unread, which
    the verb holds on, and LookupError where a kit is missing."""
    if rows is None:
        with contextlib.redirect_stdout(io.StringIO()):
            _value, tip, rows = read_landing_parents(build, root)
        if rows and not tip:
            raise RemoteUnanswered("the parents of %s do not read: %s" % (build, rows[0][0][-1][2]))
    return all(admits for _chain, admits, _why in rows)


def run_deploy_parents(build, root):
    """`item.deploy.parents` for `build`: each parent's state, then one verdict -> the exit `EXITS` gives it. The verdict
    is `land` where `test_parents_admit` says so, else `route` where a parent is withdrawn, else `awaiting`, with a wait
    declared for each parent that holds. A build that did not get `land` and has no `CLOSED` row is told what a spec run
    still owes, since its rows are read before its flip. The replacing link is written only once every parent has read.
    ValueError on a refused read; LookupError where a kit is missing."""
    landing, tip, rows = read_landing_parents(build, root)
    ended = [chain[-1][0] for chain, _admits, _why in rows if chain[-1][1] == "withdrawn"]
    verdict = "land" if test_parents_admit(build, root, rows) else "route" if ended else "awaiting"
    if landing is None:
        print("%s — %s · spec run · 0 unit(s) built" % (SAY, verdict))
        return EXITS[verdict]
    for chain, admits, why in rows:
        slug, state, detail = chain[-1]
        for old, was, said in chain[:-1]:
            print("%s — %s · %s · %s" % (SAY, old, was, said))
        if len(chain) > 1:
            write_parent_link(build, chain[0][0], slug, root)
            detail += " · link moved from %s in the working tree: commit it before the landing" % chain[0][0]
        detail += " · %s" % why if why else ""
        if not admits and state != "withdrawn":
            detail += " · %s" % write_parent_wait(build, slug, root) if tip else " · no wait declared"
        print("%s — %s · %s · %s" % (SAY, slug, state, detail), flush=True)
    if ended:
        print_parent_routes(build, ended, root)
    words = [] if verdict == "land" else read_landing_rows(build, root)
    short = sum(word not in ("DEFERRED", RETIRED) for word in words)
    if short and "CLOSED" not in words:
        print("%s — %d of %d unit row(s) at HEAD not DEFERRED · a spec run lands past its parents once every row is: set the "
              "units DEFERRED, render the build index, commit, then ask again" % (SAY, short, len(words)))
    print("%s — %s · %d parent(s) (deps.landing: %s)" % (SAY, verdict, len(rows), landing))
    return EXITS[verdict]


def check_head_verdict(root):
    """None where the runner's full verdict of `HEAD`'s tree is green, else why not, by `check_tree_verdict`."""
    from loop_transition import check_tree_verdict
    return check_tree_verdict(pathlib.Path(root).absolute(), read_git(root, "rev-parse", "HEAD^{tree}")[1])


# ------------------------------------------------------------------------- the landing queue and the landing
def run_queue_driver(root, script, *args):
    """`(exit, its lines)` of `script` run after the unattended driver is sourced, in `root`, by `run_sourced`;
    `args` are its `$2` onward. It is opened by `ONE_STREAM`, so the last line is its answer, or why there is none, whatever notice the
    driver gave ahead of it. ValueError past `WAIT_BOUND_S`; LookupError where the driver does not resolve."""
    from breakpoints import ONE_STREAM, run_sourced
    try:
        rc, out = run_sourced(root, ONE_STREAM + script, args=args, timeout=WAIT_BOUND_S)
    except subprocess.TimeoutExpired:
        raise ValueError("the unattended driver did not answer within %d s" % WAIT_BOUND_S) from None
    return rc, [ln for ln in out.replace("\r", "").splitlines() if ln.strip()] or ["no output, exit %d" % rc]


def read_queue_entries(root):
    """`(ref, tip, entries)` of the default branch's landing queue as the remote holds it now: the entries oldest
    first, each a dict of `QUEUE_KEYS`, `ADMIT_KEY` and `left`, the `why` of the first exit row after it that names its
    slug and either its tree or the reason `LEFT_LANDED`, else empty; `tip` empty where there is no queue yet, and `entries` None where this repository takes no
    leases. The chain position is the only order; no clock is read. A commit that is neither an entry nor an exit row grants nobody a
    place and is passed over, one line naming it: nothing takes a commit off that chain, so a refusal here would stop every build of every
    node for good. `RemoteUnanswered` where the remote did not answer; ValueError on no default branch or a read refused here, a log
    that failed among them, which is no empty queue."""
    branch = resolve_remote(root)[1]
    if not branch:
        raise ValueError("the landing queue has no name: this clone's remote names no default branch, so set it with "
                         "git remote set-head")
    ref = "%s/%s" % (QUEUE_NS, branch)
    rc, said = run_queue_driver(root, READ_QUEUE_SH, QUEUE_NS)
    if rc != 0:
        raise (RemoteUnanswered if rc == EXIT_UNANSWERED else ValueError)("the landing queue does not read: %s" % said[-1])
    if said[-1] == "queue off":
        return ref, "", None
    tip = resolve_commit(root, "%s/%s" % (QUEUE_CACHE, branch))
    if not tip:
        return ref, "", []
    entries = []
    for record in read_git_answer(root, "log", "--first-parent", "--reverse", "--format=%H%n%B%x00", tip).split("\0"):
        lines = record.replace("\r", "").strip().splitlines()
        entry = dict(ln.split(": ", 1) for ln in lines[2:] if ": " in ln)
        if lines and not all(entry.get(k) for k in (EXIT_KEYS if "exit" in entry else QUEUE_KEYS)):
            if lines[0] not in QUEUE_PASSED:
                print("landing queue — %s · passed over · it is no entry and no exit row" % lines[0][:8])
                QUEUE_PASSED.add(lines[0])
            continue
        if "exit" in entry:
            for e in entries:
                if e["slug"] == entry["slug"] and (entry["why"] == LEFT_LANDED or e["tree"] == entry["tree"]):
                    e["left"] = e["left"] or entry["why"]
        elif lines:
            entries.append({ADMIT_KEY: "no", **entry, "left": ""})
    return ref, tip, entries


def write_queue_row(slug, root, derive_row):
    """One commit about `slug` appended to the landing queue -> what was done, one line. `derive_row(entries)` answers
    `(the key lines or None for no write, the line to answer)`. A lost compare-and-swap reads again and tries once more;
    ValueError where that is lost too, or the write did not complete."""
    from breakpoints import check_slug
    check_slug(slug)
    for _attempt in range(2):
        ref, tip, entries = read_queue_entries(root)
        if entries is None:
            return "not queued: RUN_CLAIMS is not on in .unattended.conf"
        row, done = derive_row(entries)
        if row is None:
            return done
        text = "gov-landing-queue %s\n\n%s" % (ref[len(QUEUE_NS) + 1:], row)
        rc, said = run_queue_driver(root, WRITE_QUEUE_SH, ref, tip, text)
        if rc == 0:
            return done
        if rc != 1:
            break
    raise ValueError("the landing queue took no row of %s: %s" % (slug, said[-1]))


def write_queue_entry(slug, tree, sha, root):
    """One entry of `slug` for the tree `tree` appended by `write_queue_row`, unless the chain holds one still standing
    -> what was done, one line. One that left by an exit row is passed over for good, so the same tree joins again at the
    tail (DEPL-dShippedRelease-103). The entry carries no authority: it names a build, a tree, a commit and a node. Its
    `ADMIT_KEY` is `test_parents_admit`'s answer over the checkout `root`, the one that holds the build's rows and head,
    asked before the queue is read so no slow read stands between that read and the write. Where that gives no answer nothing is written
    and it raises, since a `no` nobody meant would stand for the tree. Where the newest standing entry of the build carries the other
    answer, one more is appended with this one, and the build keeps the place of its first: a parent's verdict turns with no new tree
    (DEPL-dShippedRelease-125 S33). A build whose README `root` does not hold is asked nothing and reads `no`: the queue takes whoever
    asks (DEPL-dShippedRelease-59 S2), and only a checkout that holds the build can answer for it."""
    held = (pathlib.Path(root) / resolve_memory_root(root) / "builds" / slug / "README.md").is_file()
    admits = ADMITS if held and test_parents_admit(slug, root) else "no"

    def derive_entry(entries):
        place = next((n for n, e in enumerate(entries, 1) if (e["slug"], e["tree"], e["left"]) == (slug, tree, "")), None)
        said = [e[ADMIT_KEY] for e in entries if e["slug"] == slug and not e["left"]][-1:]
        if place and said == [admits]:
            return None, "already queued, entry %d" % place
        return "slug: %s\ntree: %s\nsha: %s\n%s: %s" % (slug, tree, sha, ADMIT_KEY, admits), "queued, entry %d%s" % (
            len(entries) + 1, ", its place kept: %s reads %s now" % (ADMIT_KEY, admits) if place else "")
    return write_queue_row(slug, root, derive_entry)


def write_queue_exit(slug, tree, why, root):
    """One exit row appended by `write_queue_row`: the entries of `slug` for the tree `tree` before it, or for any tree
    where `why` is `LEFT_LANDED`, are passed over from now on -> what was done, one line. No entry is taken off the chain."""
    row = "exit: yes\nslug: %s\ntree: %s\nwhy: %s" % (slug, tree, why)
    return write_queue_row(slug, root, lambda _entries: (row, "tree %s left the queue, %s" % (tree[:8], why)))


def run_queue_exit(slug, tree, why, root, sha=None):
    """The verb `queue-exit`, the shell door of `write_queue_exit` and, with no `tree`, of `write_build_exits`, which the lander calls once
    a landing is known: what was done, printed -> 0. With no tree each one of the build's still standing leaves, as `land` has them leave
    on a refusal (DEPL-dShippedRelease-106 S56). ValueError on a `tree` that is no full object id, since it is written as one line of a
    commit, and on none for a landed build, whose row names the tree that landed. Under `LEFT_CONTAINED` the row is of a commit found on the default
    branch, `sha`, and only the entries that it holds leave: each whose own commit is `sha` or one before it."""
    if (why == LEFT_CONTAINED) != (sha is not None) or sha and tree:
        raise ValueError("--why %s goes with --sha, the landed commit, and no other reason does" % LEFT_CONTAINED)
    if sha:
        full = resolve_full_sha(sha, root)
        held = [e for e in read_queue_entries(root)[2] or [] if e["slug"] == slug and read_git(
            root, "merge-base", "--is-ancestor", e["sha"], full)[0] == 0]   # a commit this clone lacks is none it can say that of
        said = write_build_exits(slug, why, held, root)
    elif tree is None and why != LEFT_LANDED:
        said = write_build_exits(slug, why, read_queue_entries(root)[2] or [], root)
    elif tree and re.fullmatch(r"[0-9a-f]{40}([0-9a-f]{24})?", tree):
        said = write_queue_exit(slug, tree, why, root)
    else:
        raise ValueError("%s is no full tree id" % (repr(tree) if tree else "no --tree"))
    print("deploy.queue-exit — %s · %s" % (slug, said))
    return 0


def write_build_exits(slug, why, entries, root):
    """An exit row for each tree of `slug` still standing in `entries`: a build re-prepared on a moved branch queued more
    than one, and the oldest would keep its place at the head -> what was done, one line. ValueError where a write did
    not complete, its entry still standing."""
    trees = dict.fromkeys(e["tree"] for e in entries if e["slug"] == slug and not e["left"])
    return "; ".join(write_queue_exit(slug, tree, why, root) for tree in trees) or "no entry to leave"


def read_build_leases(root):
    """`{name: verdict}` of every claim and lease on the remote, by the rows of the unattended driver's `--claims`; a
    build lease's name is its slug. `RemoteUnanswered` where the remote did not answer, ValueError on any other failure."""
    rc, said = run_queue_driver(root, READ_LEASES_SH)
    if rc != 0:
        raise (RemoteUnanswered if rc == EXIT_UNANSWERED else ValueError)("the build leases do not read: %s" % said[-1])
    return {cells[0]: cells[4] for cells in (ln.split("\t") for ln in said) if len(cells) >= 5}


def derive_queue_skip(entry, leases, root, tip):
    """`(kind, why)` where the queue passes over `entry`, else None: `left` where an exit row took it out, `over` where
    its build is finished with the queue, `idle` where nobody runs its build, a paused one's `held` lease included, and
    `parent` where a parent of it has not landed and its `ADMIT_KEY` does not read `ADMITS`, the last two keeping its
    place. The lease is read first, since it costs nothing more and an old entry's is gone. The parents are read off its
    README at the commit it queued, else at the tip `tip`, and not at all under `ADMITS`, which the node that queued it
    wrote off rows and a head no other node holds."""
    slug = entry["slug"]
    lease = leases.get(slug, "absent")
    if entry["left"]:
        return "left" if lease == LEASE_LIVE else "over", "it left at an exit row, %s" % entry["left"]
    if lease != LEASE_LIVE:
        return "over" if lease == LEASE_OVER else "idle", "its build lease reads %s" % lease
    state = derive_parent_state(slug, root, tip)[0]
    if state in QUEUE_ENDS:
        return "over", "it reads %s" % state
    if entry[ADMIT_KEY] == ADMITS:
        return None
    path = "%s/builds/%s/README.md" % (resolve_memory_root(root), slug)
    texts = [(at, read_git(root, "show", "%s:%s" % (at, path))) for at in (entry["sha"], tip)]
    at, text = next(((at, out) for at, (rc, out) in texts if rc == 0), (tip, ""))
    if text:
        read_memory_tree("gen_build_index.py")
        from gen_build_index import ORDER_TYPE
        for edge in read_readme_edges(text, slug, root, at[:8]):
            if edge["type"] == ORDER_TYPE:
                state = derive_parent_state(edge["target"], root, tip)[0]
                if state != "landed":
                    return "parent", "its parent %s reads %s" % (edge["target"], state)
    return None


def derive_landing_queue(root, asking=None):
    """`(the value of landing.order, the entries)`: `read_queue_entries`' rows in chain order, each with a `skip`,
    `derive_queue_skip`'s answer: an entry that left by an exit row on its own, every other over its build's newest
    entry still standing. So the head is the first with none; None for the entries where this repository takes no
    leases. An entry that nobody can judge, its build's README broken or two builds replacing it, is `idle` with why and keeps its place,
    but for one of the build `asking`, whose own fault it is to repair: a fault of one build holds no other back. ValueError on that one,
    where the value, the queue or the leases do not read and where git did not answer, which says nothing of an entry; and
    `RemoteUnanswered` where the remote is why or the advertised tip is unread, since that would pass over nothing."""
    value = read_policy_value("landing.order", root)
    _ref, _tip, entries = read_queue_entries(root)
    if not entries:
        return value, entries
    leases = read_build_leases(root)
    newest = {e["slug"]: e for e in entries if not e["left"]}
    tip, why = read_advertised_tip(root) if any(leases.get(b) == LEASE_LIVE for b in newest) else (None, "")
    if why and not tip:
        raise RemoteUnanswered("the advertised tip is unread: %s" % why)

    def derive_skip(entry):
        try:
            return derive_queue_skip(entry, leases, root, tip)
        except (RemoteUnanswered, GitUnread):
            raise
        except ValueError as e:
            if entry["slug"] == asking:
                raise
            return "idle", "it does not read: %s" % e
    skips = {slug: derive_skip(e) for slug, e in newest.items()}
    return value, [{**e, "skip": derive_skip(e) if e["left"] else skips[e["slug"]]} for e in entries]


def read_mail_table(who, root, *flags):
    """The rows of the driver's `--mail read <who>`, a dict of `loop_transition.py`'s `MAIL_COLUMNS` each."""
    from loop_transition import MAIL_COLUMNS
    rc, said = run_queue_driver(root, '( load_driver_conf && main --mail read "${@:2}" )', who, *flags)
    if rc != 0:
        raise ValueError("the mailbox of %s does not read: %s" % (who, said[-1]))
    return [dict(zip(MAIL_COLUMNS, ln.split("\t"))) for ln in said if ln.count("\t") >= len(MAIL_COLUMNS) - 1]


def read_build_items(kind, build, root, key=None, *flags):
    """`(id, option)` of each owner item of `kind` that `build` raised, oldest first, under the key `key` alone where one is given, the
    option None while none is disposed, by the runtime kit's `owner_items.py read`: the one reader of an answer, which takes the owner's
    word with its proof, or the silence rule's, and no other reply. `flags` are that verb's, `--local` for a caller that has just fetched
    the mail. ValueError where the mailbox or that kit does not answer."""
    rc, said = run_runtime_verb(root, "owner_items.py", "read", kind, build, *flags)
    if rc != 0:
        raise ValueError("the owner items of %s do not read: %s" % (build, said[-1]))
    rows = [ln.split("\t") for ln in said if ln.count("\t") == 3]
    return [(item, None if option == "-" else option) for item, named, _utc, option in rows if key is None or named.split() == key.split()]


def write_owner_exit(head, entries, root):
    """Whether the owner took `head`, a build holding another back, out of the queue, its line printed: a `wait-deadline`
    item of it answered `leave-queue`, the option its `landing-turn` wait alone offers. One answer is spent once: a build
    whose chain holds an exit row for the owner keeps the place it queues for afterwards. An item that does not read, or
    an exit that is not written, is said and answers False, since the queue's own answer stands without it."""
    if any(e["slug"] == head and e["left"] == LEFT_OWNER for e in entries):
        return False
    try:
        if LEAVE_OPTION not in [option for _id, option in read_build_items(WAIT_ITEM, head, root)]:
            return False
        said = write_build_exits(head, LEFT_OWNER, entries, root)
    except (ValueError, LookupError) as e:
        print("admit — %s · no exit by its owner item · %s" % (head, e))
        return False
    print("admit — %s · the owner answered %s · %s" % (head, LEAVE_OPTION, said))
    return True


def check_owner_order(build, root):
    """Whether the owner ordered `build` to land, one line printed: its one `landing-order` item, raised here on the
    first ask through the runtime kit's `owner_items.py`, disposes `land-next`."""
    item, option = next(iter(read_build_items(ORDER_ITEM, build, root)), (None, None))
    said = "item %s · %s" % (item, option or "not disposed")
    if item is None:
        _rc, lines = run_runtime_verb(root, "owner_items.py", "raise", ORDER_ITEM, build, "--option", *ORDER_OPTIONS,
                                      "--recommend", ORDER_OPTIONS[1])
        said = next((ln for ln in lines if ln.startswith("owner item — ")), lines[-1])
    admitted = option == ORDER_OPTIONS[0]
    print("admit — %s · %s · landing.order: %s · %s" % (build, "admitted" if admitted else "not yet", OWNER_ORDER, said))
    return admitted


def read_added_paths(tip, root):
    """The paths, from the root of the repository, that differ between `HEAD` and the commit it left the default branch at, `tip` its tip as
    the remote advertises it: what a landing of `HEAD` would change, whoever made each commit of it and a merge's own edits among it. A
    rename is both its paths. ValueError where git does not read it, which is no empty list."""
    rc, said = read_git(root, "diff", "--no-renames", "--name-only", "-z", "%s...HEAD" % tip)
    if rc != 0:
        raise ValueError("what HEAD adds to %s does not read, git diff exited %d" % (tip[:8], rc))
    return [path for path in said.split("\0") if path]


def derive_records_rule(slug, root):
    """The one test of whether a path is the records of `slug`: it is in the build's folder, or it is one of `RECORDS_RENDERS`."""
    memory = resolve_memory_root(root)
    folder, renders = "%s/builds/%s/" % (memory, slug), {"%s/%s" % (memory, name) for name in RECORDS_RENDERS}
    return lambda path: path.startswith(folder) or path in renders


def read_records_commits(slug, root, *revs):
    """The non-merge commits `git log <revs>` names, newest first, by one git process: the memory-tree kit's `read_commits`
    rows with their `Pass:` values, each with `own`, whether every path it changes is the records of `slug` by `derive_records_rule`, a
    rename read as both its paths. ValueError where git does not read them, which is no empty list."""
    read_memory_tree("commit_trailers.py")
    from commit_trailers import read_commits
    test_own = derive_records_rule(slug, root)
    try:
        commits = read_commits(str(root), ["--no-merges", *revs], ["Pass"], files=True)
    except OSError as e:
        raise ValueError("the commits of %s do not read: %s" % (" ".join(revs), e)) from None
    return [{**c, "own": all(map(test_own, c["paths"]))} for c in commits]


def test_records_commit(sha, slug, root, commit=None):
    """Whether a records landing of `slug` may hold the commit `sha` (DEPL-dShippedRelease-92 S1): no merge, it changes
    nothing but the build's records, by `derive_records_rule`, and it carries `Pass: none`, or no `Pass:` at all under the subject of the build's
    move or of the card saved after it. `commit` is its row of a range `read_records_commits` has read, so that a range costs
    one read; with none the commit is read here. What it does not check: who wrote that subject, which any commit can carry."""
    if commit is None:
        commit = next(iter(read_records_commits(slug, root, "--no-walk", sha)), None)
    if commit is None or not commit["own"]:
        return False
    passed = commit["trailers"]["Pass"]
    return passed == ["none"] or not passed and commit["subject"].startswith((MOVE_SUBJECT % slug, CARD_SUBJECT % slug))


def read_recorded_landings(slug, root):
    """The sha of each landing record that reads and names `slug`, the records fetched when this is first asked and each read
    as it is asked for. `RemoteUnanswered` where the remote did not answer; ValueError where they do not read."""
    rc, said = run_queue_driver(root, READ_QUEUE_SH, LANDING_NS)
    if rc != 0:
        raise (RemoteUnanswered if rc == EXIT_UNANSWERED else ValueError)("the landing records do not read: %s" % said[-1])
    for sha, at in read_build_landings({slug}, root):
        state, got = read_landing(sha, root, at)
        if state == DEAD:
            raise RemoteUnanswered("the landing record of %s does not read: %s" % (sha[:8], got))
        if state == RECORDED:
            yield sha


def test_records_landing(slug, root):
    """Whether what `root`'s HEAD would land is `slug`'s records and nothing else, for a build that has landed: the range of
    the commits the default branch lacks holds one at least and `test_records_commit` is true of each, each path `read_added_paths` finds
    is the build's records too, and a landing record that reads names the build (DEPL-dShippedRelease-59 S1, DEPL-dShippedRelease-92 S2).
    The paths are read off the tree beside the commits, since no commit's own list says what a merge changed by hand
    (DEPL-dShippedRelease-106 S30): a merge the lander prepared passes unless it had a kit's version to mint or another file to render, and
    such a landing waits for its turn as any other. `RemoteUnanswered` where the remote did not answer, which is neither answer."""
    tip, why = read_advertised_tip(root)
    if not tip:
        raise RemoteUnanswered("the advertised tip is unread: %s" % why)
    commits = read_records_commits(slug, root, "%s..HEAD" % tip)
    if not commits or not all(test_records_commit(c["sha"], slug, root, c) for c in commits) or not all(
            map(derive_records_rule(slug, root), read_added_paths(tip, root))):
        return False
    return next(read_recorded_landings(slug, root), None) is not None


def print_records_landing(slug, root):
    """The verb `records-landing`, `test_records_landing`'s shell door: its answer, printed -> 0 for true, 1 for false."""
    held = test_records_landing(slug, root)
    print("records-landing — %s · %s" % (slug, "records alone" if held else "no landing of records alone"))
    return 0 if held else 1


def test_newest_carried(slug, root):
    """Whether the newest landing of `slug` carries units forward, by `test_carry_forward_landing` at its commit: the landing
    whose hand-over the build's lease is in. The slug names no commit, so the landing records do; the newest is the one no
    other recorded landing contains, by history and no clock, and where two are, each has to carry. False with no record."""
    shas = list(read_recorded_landings(slug, root))
    if not shas:
        return False
    rc, newest = read_git(root, "merge-base", "--independent", *shas)
    if rc != 0 or not newest:
        raise ValueError("the landings of %s have no order here, git merge-base exited %d" % (slug, rc))
    return all(test_carry_forward_landing(slug, sha, root) for sha in newest.split())


def derive_fence_cause(rc, said):
    """`(cause, why)` of the driver's one fence read, which exited `rc` and said the lines `said`: the cause where it names a
    lease this session does not hold, one of `FENCE_CAUSES`, or `LEASE_NONE` for no lease on the remote; empty with why for a fence
    line, which says that this session holds it; and `DEAD` with why for any other. Leases off, `offline`, a cause not listed, an exit
    and a line that do not belong together and more lines than one are each no answer."""
    line = said[0] if len(said) == 1 else ""
    if (rc, line) == (0, FENCE_NO_LEASE):
        return LEASE_NONE, ""
    if rc == 0 and line.startswith(FENCE_HELD):
        return "", "this session holds its build lease, so the landing without the flag is its route"
    cause = line.removeprefix(FENCE_REFUSED).split(" ")[0] if rc == 1 and line.startswith(FENCE_REFUSED) else ""
    return (cause, "") if cause in FENCE_CAUSES else (DEAD, "the fence read names no other holder, exit %d: %s" % (rc, said[-1]))


def test_late_records_lease(slug, root):
    """Whether the build lease of `slug` lets a landing of its records go without a fence, one line saying how or why not
    (DEPL-dShippedRelease-94 S1). `--claims` reads it terminal; or its newest landing carries units forward, so that the lease
    is another run's or nobody's, and the driver's fence read says so by its cause. A lease this session holds is fenced
    instead. ValueError, a dead probe, on whatever was not read, the claims, a lease nobody can read, the landings or the fence: it lets
    nothing by, and it is no answer that the lease does not (DEPL-dShippedRelease-125 S18). What it does not check: a lease
    written after the read, which `test_records_landing` confines to the build's own records."""
    try:
        word = read_build_leases(root).get(slug, LEASE_NONE)
        if word == LEASE_UNKNOWN:
            raise ValueError("the build lease of %s reads '%s', and nobody can say whose it is" % (slug, word))
        how, why = LEASE_OVER if word == LEASE_OVER else "", ""
        if not how:
            why = "its build lease reads '%s', not terminal, and its newest landing hands no unit to another run" % word
            if test_newest_carried(slug, root):
                cause, why = derive_fence_cause(*run_queue_driver(root, READ_FENCE_SH, slug))
                if cause == DEAD:
                    raise ValueError(why)
                how = cause and "%s · %s" % (LATE_CARRIED, cause)
    except ValueError as e:
        raise ValueError("%s · %s" % (DEAD, e)) from None
    print("late-records — %s · %s" % (slug, how or "refused · %s" % why))
    return bool(how)


def test_queue_entry_owed(build, entries, root):
    """Whether `build`, asking to land, has no entry to be answered by: none in `entries` still stands. One passed over
    for its parent, its lease or its end stands. A build that left owes one again as `write_queue_entry` gives it one,
    unless the default branch holds its HEAD, so that a landed build is not put back by a later ask
    (DEPL-dShippedRelease-59 S2)."""
    mine = [e for e in entries if e["slug"] == build]
    if any(not e["left"] for e in mine):
        return False
    return not mine or check_landing_held(resolve_full_sha("HEAD", root), root) is not None


def check_landing_admitted(build, root):
    """Whether the landing queue admits `build` now -> 0 admitted, 3 not yet, the head and the value named, or
    `EXIT_UNANSWERED` where the remote did not answer. A refused read raises, and no failure is ever a 0 or a 3. A landing
    `test_records_landing` calls true is admitted whatever the order. A build `test_queue_entry_owed` says has no entry is
    queued here with `root`'s HEAD, then answered as any other. Under
    `owner-orders` its owner item alone decides. Otherwise the first entry not passed over is the head and admits its
    build; one passed over for its lease or its end is admitted where there is no head,
    since it would wait for nobody. A build whose parent holds it waits, the reason said. Another build at the
    head whose owner answered `leave-queue` is taken out by `write_owner_exit`, and the queue read again."""
    try:
        value, entries = derive_landing_queue(root, build)
        if entries is not None and test_records_landing(build, root):
            print("admit — %s · records-only · no queue order" % build)
            return EXITS["land"]
        if entries is not None and test_queue_entry_owed(build, entries, root):
            head, tree = (read_git(root, "rev-parse", "--verify", name)[1] for name in ("HEAD", "HEAD^{tree}"))
            print("admit — %s · %s" % (build, write_queue_entry(build, tree, head, root)))
            value, entries = derive_landing_queue(root, build)
    except RemoteUnanswered as e:
        print("admit — %s · unreachable · %s" % (build, e))
        return EXIT_UNANSWERED
    if entries is None:
        print("admit — %s · admitted · no landing queue: RUN_CLAIMS is not on in .unattended.conf" % build)
        return EXITS["land"]
    head = next((e["slug"] for e in entries if not e["skip"]), None)
    if value != OWNER_ORDER and head not in (None, build) and write_owner_exit(head, entries, root):
        return check_landing_admitted(build, root)
    if value == PLAN_ORDER:
        print(PLAN_REASON)
    if value == OWNER_ORDER:
        return EXITS["land" if check_owner_order(build, root) else "awaiting"]
    # a standing entry speaks for its build, and one that left only where the build has no other
    said = {e["slug"]: e["skip"] for e in sorted(entries, key=lambda e: not e["left"])}
    skips = {slug: skip for slug, skip in said.items() if skip}
    for slug, (kind, why) in skips.items():
        if kind != "over":
            place = "out of the queue" if kind == "left" else "its place kept"
            print("admit — %s · passed over, %s · %s" % (slug, place, why))
    admitted = head in (None, build) and skips.get(build, ("",))[0] != "parent"
    print("admit — %s · %s · head %s · landing.order: %s" % (build, "admitted" if admitted else "not yet", head or "none", value))
    return EXITS["land" if admitted else "awaiting"]


def run_admit(build, root):
    """The verb `admit`: `check_landing_admitted`'s exit, and where that admits, the file `ADMIT_HANDOVER` names made. A
    file that cannot be made changes no answer: the landing goes on, and a refusal of it then keeps the build's place."""
    rc, mark = check_landing_admitted(build, root), os.environ.get(ADMIT_HANDOVER)
    if rc == EXITS["land"] and mark:
        with contextlib.suppress(OSError):
            pathlib.Path(mark).touch()
    return rc


def resolve_common_dir(root):
    """The git common dir every worktree of this clone shares."""
    rc, common = read_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if rc != 0:
        raise ValueError("%s is no git repository" % pathlib.Path(root).as_posix())
    return pathlib.Path(common)


def resolve_outcome_path(sha, root):
    """The lander's outcome record of `sha`, in the git common dir."""
    return resolve_common_dir(root) / OUTCOME_DIR / sha


def read_outcome_stamp(sha, root):
    """When the outcome record of `sha` was written, None where there is none."""
    path = resolve_outcome_path(sha, root)
    return path.stat().st_mtime_ns if path.is_file() else None


def resolve_full_sha(sha, root):
    """The full sha of the commit `sha` names here, or `sha` where it is a full one this clone lacks; else ValueError."""
    full = resolve_commit(root, sha) or sha
    if not re.fullmatch(r"[0-9a-f]{40}([0-9a-f]{24})?", full):
        raise ValueError("%s names no commit here and is no full sha" % sha)
    return full


def derive_landing_merge(sha, root, subject=None):
    """`(the merge, its parents, its subject)` of the nearest merge at or under `sha` on its first-parent line, the one a landing ends on,
    None where that line holds none: the one walk to it (DEPL-dShippedRelease-106 S78). With `subject`, a git extended regex, merges of
    another subject are passed over. ValueError where the line does not read."""
    rc, said = read_git(root, "rev-list", "--first-parent", "--min-parents=2", "--max-count=1", *(
        ["--extended-regexp", "--grep=" + subject] if subject else []), "--format=%P%n%s", sha, "--")
    if rc != 0:
        raise ValueError("the first-parent line of %s does not read, git rev-list exited %d" % (sha, rc))
    if not said:
        return None
    head, parents, title = (said + "\n").split("\n")[:3]
    return head.split()[1], parents.split(), title


def test_shallow(root):
    """Whether this clone was cut short, so that a commit it lacks may be in the history all the same."""
    return read_git(root, "rev-parse", "--is-shallow-repository")[1] == "true"


def derive_landing_prior_tip(sha, root):
    """The tip of the default branch before the landing of `sha`, read from the graph where no outcome record is
    (DEPL-dShippedRelease-52): the first parent of the nearest merge at or under `sha` on its first-parent line that the
    lander prepared, the merge naming that parent as the tip it was made on. `PriorUnderived` where there is none or it names another, and
    ValueError where the line does not read, each exit 2 at a command line.

    A merge that names no tip is passed over, never answered with its first parent: a close that is itself a merge, and
    the attended landing's own reconcile, have a commit of the build there. So a landing that brought no prepared merge
    answers an older tip, and its range reads wider than it was and never narrower."""
    found = derive_landing_merge(sha, root, LANDER_MERGE)
    if found is None:
        raise PriorUnderived("no merge the lander prepared is on the first-parent line of %s%s" % (
            sha, ", as far as this shallow clone holds it" if test_shallow(root) else ""))
    merge, parents, title = found
    named = re.search(LANDER_MERGE, title)
    if not named or not parents[0].startswith(named[1]):
        raise PriorUnderived("under %s the merge %s does not name its own first parent as the tip it was made on" % (sha, merge[:8]))
    return parents[0]


def read_landing_outcome(sha, root):
    """The outcome of the landing of `sha`, a dict holding `class` and `landing_prior_tip`: the record the lander wrote
    on this node, `from` `record`; else what the remote says, `from` `remote`. There a commit the default branch does not
    contain is `UNLANDED`, no landing, and one it contains is `landed-ungated`, since no evidence of a bar is here, with a
    `prior-source`: `PRIOR_DERIVED` beside the tip `derive_landing_prior_tip` answers, or `PRIOR_UNDERIVED` and why, the
    tip then `-`, where that refuses or where no landing ended on the commit, the default branch's first-parent line
    lacking it. ValueError where neither the record nor the remote can be read, and where a shallow clone does not find the commit under
    the tip, since what was cut off may hold it (DEPL-dShippedRelease-106 S52)."""
    full = resolve_full_sha(sha, root)
    path = resolve_outcome_path(full, root)
    if path.is_file():
        fields = dict(ln.split(": ", 1) for ln in path.read_text(encoding="utf-8").splitlines() if ": " in ln)
        if not fields.get("class") or not fields.get("landing_prior_tip"):
            raise ValueError("the outcome record %s names no class or no prior tip" % path.as_posix())
        return {"sha": full, "from": "record", **fields}
    tip, held = read_held_tip(full, root)
    got = {"sha": full, "from": "remote", "class": "landed-ungated" if held else UNLANDED, "landing_prior_tip": "-"}
    if not held:
        if test_shallow(root):
            raise ValueError("this clone is shallow, so it cannot say whether the default branch contains %s: git fetch --unshallow" % full)
        return got
    try:
        if full not in read_git(root, "rev-list", "--first-parent", tip, "--not", full + "^@", "--")[1].split():
            raise ValueError("%s is not on the first-parent line of the default branch, so no landing ended on it" % full)
        return {**got, "landing_prior_tip": derive_landing_prior_tip(full, root), "prior-source": PRIOR_DERIVED}
    except ValueError as e:
        return {**got, "prior-source": "%s · %s" % (PRIOR_UNDERIVED, e)}


def print_landing_outcome(sha, root):
    """`read_landing_outcome` printed, one `key: value` line each -> 0, or 1 for `UNLANDED`."""
    got = read_landing_outcome(sha, root)
    for key, value in got.items():
        print("%s: %s" % (key, value))
    return 1 if got["class"] == UNLANDED else 0


def run_lander(root, *argv, **put):
    """The exit of the lander at the tool root run in `root` with `argv`, `put` set in its environment and its output
    this process's own. One attempt a call: a race routes to Test, where a second attempt would push a merge no verdict
    covers. No bound is set, since the push runs the merge bar, which has its own."""
    script = KIT.parent / LANDER
    bash = resolve_bash(script)
    if not script.is_file() or bash is None:
        raise LookupError("no lander %s that a bash here can run" % script.as_posix())
    sys.stdout.flush()
    return subprocess.run([bash, script.as_posix(), *argv], cwd=str(root), stdin=subprocess.DEVNULL,
                          env=read_clean_env(GOV_PUSH_MAIN_MAX_RETRIES="1", **put)).returncode


def run_queued_lander(build, root):
    """`(the exit of the lander's --land for build, whether the landing queue admitted it)`, the second read off the file
    `ADMIT_HANDOVER` names and never off the lander's text: false where `admit` did not answer its 0, a crash included."""
    with tempfile.TemporaryDirectory(prefix="deploy-admit-") as scratch:
        mark = pathlib.Path(scratch, "admitted")
        rc = run_lander(root, "--land", "--slug", build, **{ADMIT_HANDOVER: str(mark)})
        return rc, mark.is_file()


def derive_landing_class(rc, before, root):
    """`(sha, class)` of a landing whose lander exited `rc`. `before` holds each candidate commit's record stamp from
    before the run, the head's first: only a record written since is this run's. The lander may have made the landing
    merge itself, or prepared another after a race, so the head it left is read before the one it was given. A record of a
    landing that an earlier run made says what this run found as `again`. With no fresh record the exit says, and an exit that
    says nothing asks the remote: a landing is one that the default branch contains, whatever landed on it since, and a remote that did
    not answer is `unreachable` with why, since nobody saw a refusal."""
    head = resolve_commit(root, "HEAD")
    for sha in dict.fromkeys((head, *before)):
        stamp = read_outcome_stamp(sha, root)
        if stamp is not None and stamp != before.get(sha):
            got = read_landing_outcome(sha, root)
            return sha, got.get("again", got["class"])
    if rc in EXIT_CLASSES:
        return head, EXIT_CLASSES[rc]
    try:
        return head, "refused" if check_landing_held(head, root) else "landed-ungated"
    except RemoteUnanswered as e:
        print("%s — %s · lander exit %d and no record of it · %s" % (SAY_LAND, head[:8], rc, e))
        return head, "unreachable"


def write_refused_exit(build, admitted, root):
    """The exit rows of `build`, whose landing was refused -> what was done, one line. Only a landing the queue `admitted`
    writes one: short of that no gate judged the tree, and the build keeps its place where admission was not reached
    (DEPL-dShippedRelease-103)."""
    try:
        entries = read_queue_entries(root)[2]
        if entries is None:
            return "no landing queue"
        return write_build_exits(build, LEFT_REFUSED, entries, root) if admitted else (
            "its place kept, the landing queue did not admit it")
    except (ValueError, LookupError) as e:
        return "queue exit not written · %s" % e


def write_admission_item(build, sha, root):
    """The owner item `ADMISSION_ITEM` of `build`, whose landing of `sha` the queue neither admitted nor held back -> the line it said. The
    commit is its key, so a landing tried again on it asks nothing twice. Nothing runs when it is answered."""
    _rc, said = run_runtime_verb(root, "owner_items.py", "raise", ADMISSION_ITEM, build, "--option", *ADMISSION_OPTIONS,
                                 "--recommend", ADMISSION_OPTIONS[0], "--key", sha[:8])
    return next((ln for ln in said if ln.startswith("owner item — ")), said[-1])


def run_deploy_land(build, root):
    """`item.deploy.land` for `build`: its entry written to the landing queue, then the lander, which asks the queue
    for admission itself, then the outcome's route off the item's own row -> the exit `LAND_EXITS` gives it. A
    landing that waits declares the one `landing-turn` wait of its build on the landing ticket, and a refused one
    gives its ticket back and, where the queue had admitted it, leaves the queue, so a build going back to Test holds the
    branch from nobody. One that admission itself stopped, `ADMISSION_ERROR`, gives its ticket back too and keeps its place, waits, and raises
    one owner item for its commit, since no gate judged the tree and there is nothing to test again (DEPL-dShippedRelease-106 S11). ValueError
    on a refused read before the lander ran; LookupError where a kit is missing."""
    from loop_items import read_composed_items
    routes = next(r["routes"] for r in read_composed_items(root) if r["tag"] == LAND_ITEM)
    hours = read_policy_value("leases.expiry-hours", root)   # read now, so no refusal comes after the push
    head, tree = (read_git(root, "rev-parse", "--verify", name)[1] for name in ("HEAD", "HEAD^{tree}"))
    try:
        said = write_queue_entry(build, tree, head, root)
    except (ValueError, LookupError) as e:   # the lander's own admission queues a build with no entry, or refuses it
        said = "not queued: %s" % e
    print("%s — %s · %s · %s" % (SAY_LAND, build, head[:8], said))
    before = {head: read_outcome_stamp(head, root)}
    rc, admitted = run_queued_lander(build, root)
    sha, cls = derive_landing_class(rc, before, root)
    outcome, tail = CLASS_OUTCOMES.get(cls, cls), ""
    if outcome in ("refused", ADMISSION_ERROR):
        run_lander(root, "--release", "--slug", build)
        tail = " · %s" % (write_refused_exit(build, admitted, root) if outcome == "refused" else write_admission_item(build, sha, root))
    if outcome == "held":
        branch = resolve_remote(root)[1]
        tail = " · %s" % write_deploy_wait("landing-turn", branch.replace("/", "-"), build,
                                           "refs/gov/landing-ticket/%s" % branch, hours, root)
    print("%s — %s · %s · %s · lander exit %d · route %s%s" % (SAY_LAND, build, sha[:8], outcome, rc, routes[outcome], tail))
    return LAND_EXITS[outcome]


# --------------------------------------------------------------------------------------- the landing record
def render_record_body(head, keys, fields):
    """The text of a record kept as one ref: the header `head`, which names its own fields as `%(sha)s` does, a blank line and
    one `<key>: <value>` line per field of `keys`, in that order. ValueError on a missing, unknown or empty field, and on a
    value holding a control character, a line end among them, so no value can write a second line."""
    for what, odd in (("unknown", set(fields) - set(keys)), ("missing", set(keys) - set(fields))):
        if odd:
            raise ValueError("it has the %s field(s) %s" % (what, ", ".join(sorted(odd))))
    for key in keys:
        if not fields[key].strip() or re.search(r"[\x00-\x1f\x7f\x85\u2028\u2029]", fields[key]):
            raise ValueError("the field %s is empty or holds a control character" % key)
    return "%s\n\n%s\n" % (head % fields, "\n".join("%s: %s" % (k, fields[k]) for k in keys))


def parse_record_body(head, keys, text):
    """`render_record_body`'s fields back from its text. ValueError naming what is wrong: a field unknown or missing,
    or any other text its own fields do not render, a repeated or misplaced line and a header of another sha among
    them."""
    fields = dict(ln.split(": ", 1) for ln in text.split("\n")[2:] if ": " in ln)
    if render_record_body(head, keys, fields).strip() != text.strip():
        raise ValueError("its text is not what its own fields render, a line repeated, out of order or of another sha")
    return fields


def render_landing_body(fields):
    """The landing record's text, by `render_record_body`."""
    return render_record_body(LANDING_HEAD, LANDING_FIELDS, fields)


def parse_landing_body(text):
    """`render_landing_body`'s fields back from its text, by `parse_record_body`."""
    return parse_record_body(LANDING_HEAD, LANDING_FIELDS, text)


def check_landing_body(text, sha):
    """The fields of the record `text` read at the ref of `sha`. ValueError where it does not parse, names another
    sha, its outcome is no landing, or its `builds` or `units` hold a word that is no build folder's name or no unit id, since a path is
    made of each: any push grant can write the ref, so what it says is a claim."""
    from breakpoints import check_slug
    fields = parse_landing_body(text)
    if fields["sha"] != sha:
        raise ValueError("its sha field names %s" % fields["sha"][:40])
    if fields["outcome"] not in LANDING_CLASSES:
        raise ValueError("its outcome %s is none of %s" % (fields["outcome"], ", ".join(LANDING_CLASSES)))
    for build in fields["builds"].split():
        check_slug(build)
    read_landing_units(sha, fields)
    return fields


def read_held_tip(sha, root):
    """`(tip, held)`: the default branch's tip as the remote advertises it now, and whether it contains `sha`.
    `RemoteUnanswered` where the remote does not say."""
    tip, why = read_advertised_tip(root)
    if not tip:
        raise RemoteUnanswered("the advertised tip is unread: %s" % why)
    return tip, read_git(root, "merge-base", "--is-ancestor", sha, tip)[0] == 0


def check_landing_held(sha, root):
    """None where the default branch, as the remote advertises it now, contains `sha`, else why not. `RemoteUnanswered`
    where the remote does not say."""
    tip, held = read_held_tip(sha, root)
    return None if held else "the default branch does not contain it, its tip %s" % tip[:8]


def read_landing(sha, root, at=None):
    """`(state, got)` of the landing record of the full `sha`, the one reader of `refs/gov/landing/`: `recorded` with
    its fields, `absent` with None, `refused` with why the claim fails, or `dead probe` with why nothing was read.
    `at` names the record's commit where the caller has just fetched it; otherwise the ref is fetched here. What it
    does not check: `core`, `review` and the rest against what they stand for, which a true sha does not vouch for."""
    tries = 2 if at is None else 1
    try:
        if at is None:
            rc, said = run_queue_driver(root, READ_LANDING_SH, sha)
            if rc != 0:
                return DEAD, said[-1]
            at = said[-1].removeprefix("tip ")
        if at == "-":
            return ABSENT, None
        text, why = read_record_message(root, at, tries)
        if text is None:
            return DEAD, "the record's commit %s does not read: %s" % (at[:8], why)
        try:
            fields = check_landing_body(text, sha)
        except ValueError as e:
            return REFUSED, str(e)
        why = check_landing_held(sha, root)
    except (ValueError, LookupError) as e:
        return DEAD, str(e)
    return (REFUSED, why) if why else (RECORDED, fields)


def read_build_landings(builds, root):
    """`[(sha, the record's commit)]` of each landing record in this node's cache whose `builds` names one of `builds`. The
    caller fetched the cache, and what a record says is a claim until `read_landing` reads it."""
    found = []
    for record in read_git_answer(root, "for-each-ref", "--format=%(refname:lstrip=4) %(objectname)%0a%(contents)%00",
                                  LANDING_CACHE).split("\0"):
        head, _sep, text = record.strip().partition("\n")
        named = re.search(r"^builds: (.*)$", text, re.M)
        if named and set(builds) & set(named[1].split()):
            found.append(tuple(head.split()))
    return found


def render_landing_unread(state, got):
    """Why a term of the close holds on a landing record that did not read: its state, and why where there is a why."""
    return "the landing record is %s%s" % (state, " · %s" % got if got else "")


def print_landing_state(sha, state, got):
    """The one line of a landing whose record did not read: its state, and why where there is a why."""
    print("landing — %s · %s%s" % (sha[:8], state, " · %s" % got if got else ""))


def print_landing(sha, root, at=None):
    """`read_landing` printed: a `<key><TAB><value>` line per field, or one `landing — <sha8> · <state>` line -> the
    state's exit."""
    full = resolve_full_sha(sha, root)
    state, got = read_landing(full, root, at)
    if state == RECORDED:
        print("\n".join("%s\t%s" % (key, got[key]) for key in LANDING_FIELDS))
    else:
        print_landing_state(full, state, got)
    return LANDING_EXITS[state]


def derive_landing_gate(got):
    """The `pre-push` value of a landing whose outcome is `got`: the gate run id the lander recorded, else `ungated`
    and why. A node with no outcome record says so and infers no gate."""
    if got["from"] == "remote":
        return "ungated · no outcome record on this node"
    if got["class"] == "nothing-pushed":
        return "ungated · the default branch held it already"
    if got["class"] == "landed-ungated":
        return "ungated · %s" % ("no allow record names it" if got.get("allow", "none") == "none" else
                                 "the pre-push bar read %s" % got.get("bar", "none"))
    run = got.get("run", "none")
    return run if run != "none" else "gated · the outcome record names no gate run"


def derive_core_fields(sha, root):
    """The `core` and `patch-key` a landing record of the full `sha` starts with, by `read_core_verdict`: `item.deploy.core`
    runs before the record exists, so the record copies the verdict that item had no field to set. No verdict, a refused
    record and a dead probe leave both as `LANDING_UNSET` has them, for that item's next run to set. A red's key goes in
    only where this node filed its patch, since `read_core_settlement` reads that field as the filing."""
    fields = {key: LANDING_UNSET[key] for key in ("core", "patch-key")}
    state, got = read_core_verdict(sha, root)
    if state == RECORDED:
        fields["core"] = got["verdict"].lower()
        if got["verdict"] == "RED" and read_patch_receipt(derive_red_key(sha), sha, root):
            fields["patch-key"] = derive_red_key(sha)
    return fields


def derive_record_epoch(slug, sha, root):
    """The `record-epoch` of the landing record of the full `sha`: the epoch at which that landing held the build lease of `slug`,
    `EPOCH_NONE` where the remote holds none. That is the lease's epoch now, except where this landing handed it over before it had a
    record: the next run may hold it by then, so the hand-over's own epoch is the one. No `handover-epoch` below it is this
    landing's (DEPL-dShippedRelease-123 S2). ValueError where the lease does not read."""
    epoch = read_lease_epoch(slug, root)   # first, since it fetches what the other reads
    return str(read_handover_epoch(slug, sha, root) or epoch or EPOCH_NONE)


def run_deploy_record(build, sha, root):
    """`item.deploy.record`'s text for the landing of `sha` by `build`: the tip before it on the first line, then the
    record's body, which the unattended driver writes -> 0; 1 naming why it is no landing, nothing written. The units
    are the ones the run froze at its close, read at `sha`, the core verdict the one `derive_core_fields` copies and the epoch
    `derive_record_epoch`'s, which no later write moves.
    ValueError where a source does not read."""
    full = resolve_full_sha(sha, root)
    got = read_landing_outcome(full, root)
    why = ("its outcome is %s" % got["class"] if got["class"] not in LANDING_CLASSES else check_landing_held(full, root))
    if why:
        print("landing — %s · refused · %s" % (full[:8], why))
        return 1
    path = "%s/builds/%s/RUN.md" % (resolve_memory_root(root), build)
    rc, text = read_git(root, "show", "%s:%s" % (full, path))
    _policy, guard = read_policy_kit()
    units = guard.read_run_fact(text, "units-at-landing") if rc == 0 else None
    if not units:
        raise ValueError("%s at %s holds no units-at-landing fact, so what landed is unsaid" % (path, full[:8]))
    fields = {"sha": full, "builds": build, "units": " ".join(units.split()), "outcome": got["class"],
              "pre-push": derive_landing_gate(got), "closes": read_policy_value("build.closes", root), **LANDING_UNSET,
              "record-epoch": derive_record_epoch(build, full, root), **derive_core_fields(full, root)}
    print("%s\n%s" % (got["landing_prior_tip"], render_landing_body(fields)), end="")
    return 0


def print_landing_change(sha, key, value, at, root):
    """The body of the record at the commit `at` with `key` set to `value`, printed for the driver to write, and nothing
    where it holds that value -> 0; else one line and `CHANGE_EXITS`'s exit. ValueError on a key no item sets and on a
    value the record cannot hold."""
    full = resolve_full_sha(sha, root)
    if key not in LANDING_UNSET:
        raise ValueError("%s is not settable: %s are" % (key, ", ".join(k for k in LANDING_UNSET if k != CLOSER_FIELD)))
    state, got = read_landing(full, root, at)
    if state != RECORDED:
        print_landing_state(full, state, got)
        return CHANGE_EXITS[state]
    if got[key] != value:
        print(render_landing_body({**got, key: value}), end="")
    return 0


def test_distill_armed(stand_ins):
    """Whether the decision rows can be joined: no row of `stand_ins` names `DISTILL_SOURCE`, so its build has landed, and
    `DISTILL_READER` is in this module. Either one alone joins nothing."""
    return DISTILL_READER in globals() and not any(r.get("item") == DISTILL_SOURCE for r in stand_ins)


def derive_distill_line(sha, stand_ins):
    """The line `item.deploy.distill` leaves for the landing of `sha`, `distill: unarmed · <reason> · <sha>`: the reason
    is the stand-in of the item that owes the rows, or that no reader of them is here. ValueError where both the rows and
    their reader are here, since no join is written and `unarmed` would no longer be true."""
    if test_distill_armed(stand_ins):
        raise ValueError("%s is here and %s has no stand-in, but nothing joins them: %s owes the join" % (
            DISTILL_READER, DISTILL_SOURCE, DISTILL_OWNER))
    owner = next((r.get("owner") for r in stand_ins if r.get("item") == DISTILL_SOURCE), None)
    return "distill: %s · %s · %s" % (UNARMED, "stand-in %s" % owner if owner else "no join reader", sha)


def check_distill_field(record, stand_ins):
    """None where the `distill` field of `record` may stand, else why not. While no join can be made, only
    `unarmed · <reason> · <the record's sha>` may: `pending` on a record past the item, and any word that claims rows,
    are a green with nothing joined."""
    parts = record["distill"].split(" · ")
    unarmed = len(parts) == 3 and parts[0] == UNARMED and parts[2] == record["sha"]
    return None if unarmed or test_distill_armed(stand_ins) else "empty join read green"


def run_deploy_distill(slug, sha, root, at=None):
    """`item.deploy.distill`'s line for the landing of `sha` by `slug`, printed for the driver to set on the record, and a
    `NOTE` line after it where the stand-in is gone and the reader is not here -> 0; else one line and `CHANGE_EXITS`'s
    exit. ValueError where the record is another build's. It reads no decision log: an empty one says nothing."""
    full = resolve_full_sha(sha, root)
    state, got = read_landing(full, root, at)
    if state != RECORDED:
        print_landing_state(full, state, got)
        return CHANGE_EXITS[state]
    if slug not in got["builds"].split():
        raise ValueError("the landing of %s is the build %s's, not %s's" % (full[:8], got["builds"], slug))
    stand_ins = read_stand_ins(*read_definition(KIT))
    print(derive_distill_line(full, stand_ins))
    if not any(r.get("item") == DISTILL_SOURCE for r in stand_ins):
        print("NOTE distill — %s has no stand-in row and no %s is here, so nothing is joined: %s owes the reader" % (
            DISTILL_SOURCE, DISTILL_READER, DISTILL_OWNER))
    return 0


def print_distill_check(sha, root, at=None):
    """`check_distill_field` over the record of the landing of `sha`, printed -> 0 where the field may stand, 1 where it
    may not, and `LANDING_EXITS`'s exit where no record reads."""
    full = resolve_full_sha(sha, root)
    state, got = read_landing(full, root, at)
    if state != RECORDED:
        print_landing_state(full, state, got)
        return LANDING_EXITS[state]
    why = check_distill_field(got, read_stand_ins(*read_definition(KIT)))
    print("distill — %s · %s" % (full[:8], why or got["distill"]))
    return 1 if why else 0


# ------------------------------------------------------------------------------------- what a landing carried
def read_landing_prior(sha, root):
    """`(tip, derived)`: the tip of the default branch before the landing of the full `sha`, and whether the graph answered it.
    The tip the lander recorded is taken as it is, but not where it holds `sha` already, as a landing run again, or from another
    clone, records it: no range starts there, so the wider one `derive_landing_prior_tip` answers does. ValueError for a commit
    that is no landing, and where neither tip reads."""
    got = read_landing_outcome(sha, root)
    tip, remote = got["landing_prior_tip"], got["from"] == "remote"
    if got["class"] not in LANDING_CLASSES:
        raise ValueError("%s is no landing, its outcome is %s" % (sha[:8], got["class"]))
    if remote and tip == "-":
        raise PriorUnderived(got["prior-source"])
    if tip != "-" and read_git(root, "merge-base", "--is-ancestor", sha, tip)[0] != 0:
        return tip, remote
    return derive_landing_prior_tip(sha, root), True


def read_range_commits(rng, keys, root, *options):
    """The commits of `rng` that are no merge, by the memory-tree kit's one trailer reader, `options` more words of its `git log`.
    ValueError where git reads no such range."""
    read_memory_tree("commit_trailers.py")
    import commit_trailers
    try:
        return commit_trailers.read_commits(str(root), ["--no-merges", *options, rng], keys)
    except OSError as e:
        raise ValueError("the range %s does not read: %s" % (rng, str(e).splitlines()[0])) from None


def derive_squash_commits(rng, root):
    """`[(sha, whether it carries the union)]` of each squash in `rng`, newest first: a commit whose message holds the line git opens
    a squash's own message on. An install whose trailer table lacks the key wrote the union on none. It does not see a squash whose
    message somebody wrote anew, which reads as any other commit."""
    read_memory_tree("commit_trailers.py")
    import commit_trailers
    keys = (SQUASH_KEY,) if SQUASH_KEY in commit_trailers.read_key_table()[0] else ()
    return [(c["sha"], SQUASH_UNION in c["trailers"].get(SQUASH_KEY, ())) for c in read_range_commits(
        rng, keys, root, "--extended-regexp", "--grep=^%s$" % SQUASH_LINE)]


def derive_squash_loss(squashes, mode):
    """The squashes of `squashes`, `derive_squash_commits`' answer, that lost their trailers under `mode`: each that carries no union,
    and each at all where the project accepts the loss."""
    return [sha for sha, union in squashes if not union or mode == ACCEPT_LOSS]


def check_squash_landing(prior, sha, root, mode=None):
    """Whether `commits.squash` lets the commits `<prior>..<sha>` land, one line printed for what they hold -> 0, or 1 where the value
    is `refuse` and one of them is a squash, whatever it carries: the value says that a squash does not land. `mode` is the value
    where the caller read it, as the lander does. ValueError on another value and on a range that does not read."""
    mode = mode or read_policy_value("commits.squash", root)
    if mode not in SQUASH_MODES:
        raise ValueError("commits.squash reads %s, none of %s" % (mode, ", ".join(SQUASH_MODES)))
    squashes = derive_squash_commits("%s..%s" % (prior, sha), root)
    refused = mode == REFUSE_SQUASH and bool(squashes)
    named = [found for found, _union in squashes] if refused else derive_squash_loss(squashes, mode)
    word = "refused" if refused else "lossy" if named else "kept" if squashes else "none"
    print("squash — %s · %s" % (sha[:8], word if word == "none" else "%s · %d commit(s)%s" % (
        word, len(named or squashes), "".join(" · " + found[:8] for found in named[:5]))))
    return 1 if refused else 0


def derive_outside_commits(prior, root):
    """The commits of the default branch that no landing names, from the tip `prior` back along the first-parent line to the newest
    commit with a landing record, `OUTSIDE_BOUND` commits at most: each with one parent, as a squash button of a host leaves one,
    which never runs the lander. Nothing where the remote holds no landing record yet, since the last landing before `prior` is then
    unsaid. ValueError where the records or the line do not read.
    WHAT IT DOES NOT CHECK: who wrote a record, or what such a commit is; a lander's own commit that nobody recorded counts too."""
    rc, said = run_queue_driver(root, READ_LANDINGS_SH)
    if rc != 0:
        raise ValueError("the landing records do not read: %s" % said[-1])
    named = set(read_git_answer(root, "for-each-ref", "--format=%(refname:lstrip=4)", LANDING_CACHE).split())
    rc, line = read_git(root, "rev-list", "--first-parent", "--parents", "--max-count=%d" % OUTSIDE_BOUND, prior, "--")
    if rc != 0:
        raise ValueError("the first-parent line of %s does not read, git rev-list exited %d" % (prior[:8], rc))
    found = []
    for commit, *parents in (row.split() for row in line.splitlines() if named):
        if commit in named:
            break
        found += [commit] if len(parents) == 1 else []
    return found


def derive_landing_carries(sha, root):
    """What the landing of the full `sha` carried, one line of the form `CARRIES`: the range from the tip before it, since the default
    branch holds `sha` once it is pushed, the count of its commits that are no merge, the lander's own among them, and a clause each
    for squashes that lost their trailers, for commits that came outside a landing and for a range whose start the graph answered.
    `CARRIES_UNDERIVED` where nothing says what tip it was made on, no range read (DEPL-dShippedRelease-106 S14).
    The list is `read_landing_carries`' to derive, and is never stored."""
    try:
        prior, derived = read_landing_prior(sha, root)
    except PriorUnderived:
        return CARRIES_UNDERIVED
    rng = "%s..%s" % (prior, sha)
    lost = derive_squash_loss(derive_squash_commits(rng, root), read_policy_value("commits.squash", root))
    outside = derive_outside_commits(prior, root)
    return " · ".join([rng, "%d commit(s)" % len(read_range_commits(rng, (), root)),
                       *(["squash: lossy", "%d commit(s)" % len(lost)] if lost else []),
                       *(["outside: %d commit(s)" % len(outside)] if outside else []), *([PRIOR_DERIVED] if derived else [])])


def read_landing_carries(sha, root):
    """The commits the landing of the full `sha` carried, newest first, off the range its record states. ValueError where no record
    reads, where `carries` is unset or states no range that ends on `sha`, and where that range holds another count than it says:
    any push grant can write the field, so what it says is a claim."""
    state, got = read_landing(sha, root)
    if state != RECORDED:
        raise ValueError(render_landing_unread(state, got))
    said = CARRIES.fullmatch(got["carries"])
    if not said or said[2] != sha:
        raise ValueError("the record of %s states no range it carried: %s" % (sha[:8], got["carries"][:60]))
    rc, commits = read_git(root, "rev-list", "--no-merges", "%s..%s" % (said[1], said[2]), "--")
    if rc != 0 or len(commits.split()) != int(said[3]):
        raise ValueError("the range %s..%s holds no %s commit(s) here" % (said[1][:8], said[2][:8], said[3]))
    return commits.split()


def print_landing_carries(sha, root, at=None):
    """`derive_landing_carries` of the landing of `sha`, printed for the driver to set on its record -> 0; one line and
    `CHANGE_EXITS`'s exit where no record reads. A range the lander's own record gave stands over one that the graph would give, and any
    range over none, so a node that did not land it never writes over the better answer."""
    full = resolve_full_sha(sha, root)
    state, got = read_landing(full, root, at)
    if state != RECORDED:
        print_landing_state(full, state, got)
        return CHANGE_EXITS[state]
    said, held = derive_landing_carries(full, root), CARRIES.fullmatch(got["carries"])
    print(got["carries"] if held and held[2] == full and (said == CARRIES_UNDERIVED or said.endswith(PRIOR_DERIVED) and
                                                          not got["carries"].endswith(PRIOR_DERIVED)) else said)
    return 0


def read_filler_keys():
    """The trailer keys that say who made one commit, the runtime kit's `GOV_KEYS`, read as text since that module loads its kit."""
    text = (resolve_kit_dir("runtime", "commit_keys.py", KIT) / "commit_keys.py").read_text(encoding="utf-8")
    said = re.search(r'^GOV_KEYS = \(("[^)]*)\)', text, re.M)
    if not said:
        raise ValueError("the runtime kit's commit_keys.py states no GOV_KEYS")
    return re.findall(r'"([^"]+)"', said[1])


def derive_squash_union(text):
    """The trailer lines a squash of git's own message `text` owes, its last the mark that they were written: each line git indented
    by four spaces that reads `<Key>: <value>` for a key of the trailer table, but the four that say who made one commit, a value
    folded onto the lines under it joined, each line once, in the order found. A `Pass: none` is left out beside a `Pass:` that names
    a unit, since one `none` takes the units off every reader of the commit. Nothing where the message is no squash's."""
    if SQUASH_LINE not in text.splitlines():
        return []
    read_memory_tree("commit_trailers.py")
    import commit_trailers
    keys = {key.lower(): key for key in commit_trailers.read_key_table()[0]
            if key not in (*read_filler_keys(), SQUASH_KEY)}
    found, last = [], False
    for line in text.splitlines():
        said = re.fullmatch(r"    ([A-Za-z0-9-]+)[ \t]*:[ \t]*(\S.*?)[ \t]*", line)
        if said and said[1].lower() in keys:
            found.append([keys[said[1].lower()], said[2]])
        elif last and re.match(r"    [ \t]+\S", line):
            found[-1][1] += " " + line.strip()
            continue
        last = bool(said) and said[1].lower() in keys
    units = any(key == "Pass" and value != "none" for key, value in found)
    return list(dict.fromkeys("%s: %s" % (key, value) for key, value in found
                              if not (units and key == "Pass" and value == "none"))) + ["%s: %s" % (SQUASH_KEY, SQUASH_UNION)]


def print_squash_union(path, root):
    """`derive_squash_union` of the message file `path`, printed for the commit hook to append, and nothing where `commits.squash` is
    another value than `re-emit-union` -> 0."""
    if read_policy_value("commits.squash", root) == REEMIT:
        print("\n".join(derive_squash_union(pathlib.Path(path).read_text(encoding="utf-8", errors="surrogateescape"))))
    return 0


def check_publication(url):
    """None where `url` may be written into a record that everyone who reads the remote reads, else why not, in words that never repeat
    it: it is `https`, names a host, and holds no user, no password and no parameter named as a credential is. It does not read the
    path, so a secret spelled there passes."""
    import urllib.parse
    try:
        at = urllib.parse.urlsplit(url)
        named = [key.lower() for part in (at.query, at.fragment) for key, _value in urllib.parse.parse_qsl(part, keep_blank_values=True)]
        if at.scheme != "https" or not at.hostname or re.search(r"[\s\x00-\x1f\x7f]", url):
            return "the address is no https URL of one word"
    except ValueError:   # its text repeats the part with the user and the password
        return "the address does not parse"
    if "@" in at.netloc:
        return "the address names a user or a password"
    if any(key in CREDENTIAL_NAMES or any(word in key.replace("-", "").replace("_", "") for word in CREDENTIAL_WORDS) for key in named):
        return "a parameter of the address is named as a credential is, and the whole address is published"
    return None


def write_publication(sha, url, root):
    """`publish`: that the commit `sha` of the default branch is what `url` shows, one release record of the integrations kit in the
    environment `artifact:<url>`, which no release pass picks, since `release.environments` names none -> 0, for one that stands
    already too. ValueError on an address `check_publication` refuses, on a commit the default branch does not contain, and where that
    kit does not resolve or write. The address is judged first: the refusal of a commit repeats what it was given, which is the address
    where the two were typed the wrong way round."""
    why = check_publication(url)
    if why:
        raise ValueError(why)
    full = resolve_full_sha(sha, root)
    why = check_landing_held(full, root)
    if why:
        raise ValueError(why)
    where = ARTIFACT % url
    if "outcome\tverified" in run_kit_verb(root, "integrations", "release.py", "read", full, where)[1]:
        print("publish — already recorded · %s · %s" % (full[:8], url))
        return 0
    rc, said = run_kit_verb(root, "integrations", "release.py", "record", full, where, "--outcome", "verified")
    if rc != 0:
        raise ValueError(said[-1])
    print("publish — recorded · %s · %s" % (full[:8], url))
    return 0


# ---------------------------------------------------------------------------------------- the core verdict
def parse_core_verdict(text, sha):
    """The fields of the core verdict `text` read for `sha`. ValueError naming what is wrong: another sha, a header,
    key or order that is not the writer's, or a verdict or a publication that is none of its words."""
    lines = text.strip().split("\n")
    pairs = [ln.partition(": ") for ln in lines[2:]]
    fields = {key: value for key, _sep, value in pairs}
    if fields.get("sha") != sha:
        raise ValueError("its sha field names %s" % (fields.get("sha") or "nothing")[:40])
    if lines[0] != "gov-core-verdict %s" % sha or tuple(key for key, _sep, _value in pairs) != CORE_FIELDS:
        raise ValueError("its header or its keys are not those the post-merge script writes")
    for key, words in (("verdict", CORE_VERDICTS), ("published", CORE_PUBLISHED)):
        if fields[key] not in words:
            raise ValueError("its %s %s is none of %s" % (key, fields[key][:40], ", ".join(words)))
    return fields


def read_core_verdict(sha, root):
    """`(state, got)` of the core verdict of the full `sha`, the one reader of `refs/gov/core-verdict/`: `recorded` with
    its fields, `absent` with None, `refused` with why the record fails, or `dead probe` where the remote did not answer
    and this clone holds no copy. One fetch of the ref, then the copy the post-merge script keeps here. Where both read, a
    verdict answers before a refusal, which judged nothing, and the later `stamped` between two of one kind, since a ref
    write that failed leaves the newer one in the copy alone. What it does not check: that a bar ran, since any push grant
    can write the ref."""
    found, unread = [], None
    try:
        rc, said = run_queue_driver(root, READ_LANDING_SH, sha, CORE_NS)
        at = said[-1].removeprefix("tip ") if rc == 0 else "-"
        unread = None if rc == 0 else said[-1]
    except (ValueError, LookupError) as e:
        at, unread = "-", str(e)
    try:
        if at != "-":
            text, why = read_record_message(root, at, 2)
            if text is None:
                return DEAD, "the verdict's commit %s does not read: %s" % (at[:8], why)
            found.append(parse_core_verdict(text, sha))
        copy = resolve_common_dir(root) / CORE_DIR / sha
        if copy.is_file():
            found.append(parse_core_verdict(copy.read_text(encoding="utf-8"), sha))
    except ValueError as e:
        return REFUSED, str(e)
    if found:
        return RECORDED, max(found, key=lambda fields: (fields["verdict"] != "REFUSED", fields["stamped"]))
    return (DEAD, unread) if unread else (ABSENT, None)


def print_core_line(sha, *parts):
    """The one `core —` line of an answer: the commit, then `parts`."""
    print("core — %s · %s" % (sha[:8], " · ".join(part for part in parts if part)), flush=True)


def print_core_verdict(sha, root):
    """`read_core_verdict` printed: a `<key><TAB><value>` line per key of `CORE_PRINTED`, `verdict<TAB>none` where there is
    no record, else one `core —` line -> the state's exit in `CORE_EXITS`."""
    full = resolve_full_sha(sha, root)
    state, got = read_core_verdict(full, root)
    if state in (RECORDED, ABSENT):
        print("\n".join("%s\t%s" % (key, got[key]) for key in CORE_PRINTED) if got else "verdict\tnone")
    else:
        print_core_line(full, state, got)
    return CORE_EXITS[state]


def derive_red_key(sha):
    """The content key of the one patch request the red of the landed `sha` files, the text both its readers key."""
    from request import derive_request_content_key
    return derive_request_content_key(RED_TEXT % sha)


def derive_patch_slug(key, origin_slug):
    """The one slug of the build that patches a red: the node letter of the build that landed it, then `Patch`, then the request's
    `key` with each digit written as a letter. Two nodes that file one red name one slug by it, and so meet in one claim."""
    return "%sPatch%s" % (origin_slug[0], key.translate(SLUG_LETTERS))


def read_red_request(key, root):
    """The landed sha whose red the request `key` asks to be patched, off the text this node keeps of it, else None. The text says so
    alone and whole, and keys to `key`, so more words, or another request's text under this name, is none."""
    kept = resolve_common_dir(root) / "requests" / ("%s.md" % key)
    hit = RED_REQUEST.fullmatch(kept.read_text(encoding="utf-8", errors="replace").strip()) if kept.is_file() else None
    return hit[1] if hit and derive_red_key(hit[1]) == key else None


def read_core_start(sha, root):
    """When the post-merge run that shows for `sha` began, in epoch seconds: what the stamp the lander left as it started says, else the
    start record where it names this commit; None for neither. Never the log's own time, which moves for as long as the bar writes
    (DEPL-dShippedRelease-106 S59)."""
    stamp, start = (resolve_common_dir(root) / name for name in (CORE_STAMP % sha[:8], CORE_START))
    for path in (stamp, start):
        fields = dict(ln.split("\t", 1) for ln in path.read_text(encoding="utf-8").splitlines() if "\t" in ln) if path.is_file() else {}
        if fields.get("sha") == sha:
            return calendar.timegm(time.strptime(fields.get("started", ""), "%Y-%m-%dT%H:%M:%SZ"))
    return None


def write_core_item(slug, sha, cause, root):
    """The owner item `core-verdict` of the landing of `sha` raised for `cause`, its lines printed -> whether it stands; one
    already open does. `cause` and the commit are its key, so two causes of one landing are two questions."""
    rc, said = run_runtime_verb(root, "owner_items.py", "raise", CORE_ITEM, slug, "--option", *CORE_OPTIONS,
                                "--recommend", CORE_OPTIONS[0], "--key", "%s-%s" % (sha[:8], cause))
    print("\n".join(said))
    return rc == 0


def run_core_bar(slug, sha, root):
    """The bar on `sha` started by the lander unless a run for it shows, then its wait: 3 while it is inside
    `runtime.act-ceiling`, 4 with the owner item raised past it or where nothing here says when that run began, so that no run is waited
    for with no clock, 2 where nothing could be started or raised."""
    rc = run_lander(root, "--post-merge", sha, "--slug", slug)
    if rc != 0:
        print_core_line(sha, "not started", "lander exit %d" % rc)
        return EXIT_REFUSED
    since, hours = read_core_start(sha, root), read_policy_value("runtime.act-ceiling", root)
    if since is not None and time.time() - since <= float(hours) * 3600:
        print_core_line(sha, "running")
        return EXITS["awaiting"]
    print_core_line(sha, "no verdict", "nothing on this node says when its run began" if since is None else
                    "its run began over runtime.act-ceiling, %s h, ago" % hours)
    return EXITS["route"] if write_core_item(slug, sha, "no-verdict", root) else EXIT_REFUSED


def read_remote_core(sha, root):
    """`(word, why)` of the landed `sha` under `GATE_POST_MERGE=ci`: `GREEN` or `RED` where the backend `remote-ci`
    witnessed it, `running` where its run gave no verdict yet, `unread` where it held or did not answer, and `local` where a
    local run must decide: a green that is only a claim, or no such backend under `policy-file.on-missing-expansion =
    "fallback-reported"`. ValueError where the backends do not read, or under `refuse`."""
    resolve_kit_dir("run-gates", "verdict_backends.py", KIT)   # a kit that is not here is a refusal of its own
    rc, said = run_kit_verb(root, "run-gates", "verdict_backends.py", "read", "--backend", REMOTE_BACKEND, "--sha", sha)
    refused = REMOTE_REFUSED.fullmatch(said[-1]) if rc == EXIT_REFUSED else None
    if refused and refused[1].startswith(NO_BACKEND % REMOTE_BACKEND):
        missing = read_policy_value("policy-file.on-missing-expansion", root)
        why = "GATE_POST_MERGE is ci and no %s backend is registered · policy-file.on-missing-expansion: %s" % (
            REMOTE_BACKEND, missing)
        if missing == "refuse":
            raise ValueError(why)
        return "local", why
    if refused:
        raise ValueError("the verdict backends do not read: %s" % refused[1])
    answer = REMOTE_LINE.fullmatch(said[-1])
    if not answer:
        raise ValueError("the backend %s did not answer: %s" % (REMOTE_BACKEND, said[-1]))
    state, why = answer.groups()
    if state == "GREEN" and not why.startswith("witness witnessed:"):
        state = "local"
    return {"NONE": "running", "HELD": "unread", "DEAD PROBE": "unread"}.get(state, state), "%s %s" % (REMOTE_BACKEND, why)


def run_core_publish(sha, got, root):
    """The post-merge script's `--publish` of the verdict `got` of `sha`, no bar run, its last line printed: the one
    publisher of `refs/gov/bar-red` and the one writer of the record. What it made of it is on the record."""
    script = resolve_kit_dir("run-gates", "post-merge.sh", KIT) / "post-merge.sh"
    bash = resolve_bash(script)
    if bash is None:
        raise LookupError("no bash can run %s" % script.as_posix())
    argv = [bash, script.as_posix(), "--publish", sha, "--remote", resolve_remote(root)[0], "--verdict", got["verdict"],
            "--run-id", got["run_id"], "--source", got["source"]]
    try:
        p = subprocess.run(argv, cwd=str(root), stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8",
                           errors="replace", env=read_clean_env(), timeout=WAIT_BOUND_S)
    except subprocess.TimeoutExpired:
        raise ValueError("the publication of %s did not end within %d s" % (sha[:8], WAIT_BOUND_S)) from None
    print((p.stdout.replace("\r", "").strip() or p.stderr.strip() or "post-merge: exit %d" % p.returncode).splitlines()[-1])


def read_patch_receipt(key, sha, root):
    """Whether this node's intake record of `key` holds the receipt a red of `sha` files."""
    rc, said = run_runtime_verb(root, "intake.py", "show", key)
    return rc == 0 and any(ln.startswith("origin=landing ") and "sha=%s" % sha in ln.split() for ln in said)


def write_patch_filing(slug, sha, text, root):
    """The one patch request `text` of the landing of `sha`, filed as `slug`'s unless this node's intake holds it -> its key.
    A second node files the same text and so the same key. ValueError where it is not filed."""
    from request import derive_request_content_key
    key = derive_request_content_key(text)
    if not read_patch_receipt(key, sha, root):
        rc, said = run_runtime_verb(root, "intake.py", "file", "--origin", "landing", "--build", slug, "--sha", sha, text=text)
        if rc != 0:
            raise ValueError("the patch request %s is not filed: %s" % (text, said[-1]))
        print(said[-1])
    return key


def write_core_fields(sha, fields, landing, root):
    """Each of `fields` set on the landing record of `sha` through the driver's `--deploy field`, one that `landing`, the
    record's fields as just read, already holds passed over, the driver's line printed -> the word for the `core —` line:
    '' where every one stands, `RECORD_PENDING` where there is no record yet, so its writer copies the verdict by
    `derive_core_fields`, else `NOT_RECORDED`. Pending is the setter's exit and its `absent` line both: a loop kit that
    crashed under it exits 1 as well."""
    for key, value in fields.items():
        if landing.get(key) != value:
            rc, said = run_queue_driver(root, SET_FIELD_SH, sha, key, value)
            print(said[-1])
            if rc != 0:
                absent = rc == CHANGE_EXITS[ABSENT] and said[-1].endswith(" · %s" % ABSENT)
                return RECORD_PENDING if absent else NOT_RECORDED
    return ""


def resolve_core_mark(sha, act, root):
    """The file that says `act`, the re-run of a refused bar or the second try of a publication, was spent on `sha` here."""
    home = resolve_common_dir(root) / CORE_DIR
    home.mkdir(parents=True, exist_ok=True)
    return home / ("%s.%s" % (sha, act))


def run_core_refused(slug, sha, got, landing, root):
    """The route of a bar that REFUSED `sha`: one re-run after a fetch, its wait, and at the second refusal the record's
    `core` set to `refused` and the owner item raised -> the exit. The mark names the refusal it answered by its stamp, so
    the first one read again while the re-run is under way is a wait and no second refusal. The refused run's log is kept
    under another name, since the lander starts nothing where one shows."""
    mark = resolve_core_mark(sha, "rerun", root)
    answered = mark.read_text(encoding="utf-8") if mark.is_file() else None
    if answered is None:
        read_advertised_tip(root)   # the fetch: a commit this clone had not seen land is a refusal's first cause
        common = resolve_common_dir(root)
        log, start = common / (CORE_LOG % sha[:8]), common / CORE_START
        try:
            (common / (CORE_STAMP % sha[:8])).unlink(missing_ok=True)   # the run that follows starts its own clock
            if log.is_file():
                os.replace(log, log.with_suffix(".refused.log"))
            if start.is_file() and sha in start.read_text(encoding="utf-8"):
                start.unlink()
        except OSError as e:
            raise ValueError("the refused run of %s is not over: %s" % (sha[:8], e)) from None
        mark.write_text(got["stamped"], encoding="utf-8")
        print_core_line(sha, "refused", got["why"], "run once more after a fetch")
    if answered in (None, got["stamped"]):
        return run_core_bar(slug, sha, root)
    missed = write_core_fields(sha, {"core": "refused"}, landing, root)
    print_core_line(sha, "refused", "twice", got["why"], missed)
    return EXITS["route"] if write_core_item(slug, sha, "refused", root) and missed != NOT_RECORDED else EXIT_REFUSED


def run_core_republish(slug, sha, got, root):
    """The publication of `sha` that failed beside its verdict tried once more, and the owner item raised where it failed
    again. It decides no exit: the verdict already took its route."""
    mark = resolve_core_mark(sha, "republished", root)
    if not mark.is_file():
        mark.write_text(got["stamped"], encoding="utf-8")
        run_core_publish(sha, got, root)
        state, got = read_core_verdict(sha, root)
        if state != RECORDED:
            return
    if got["published"] == "failed":
        write_core_item(slug, sha, "publication", root)


def run_deploy_core(slug, sha, root):
    """`item.deploy.core` for the landing of `sha` by `slug`: the verdict of the full bar on it read, or that bar started,
    and the route it takes -> 0 for a green and a red, each on the landing record or, where none exists yet, left for its
    writer to copy, the red with its patch filed first; 2 for no answer or a write not made, run again; 3 while the bar
    runs; 4 with an owner item raised. ValueError on a refused read and on another build's landing; LookupError where a kit is missing."""
    full = resolve_full_sha(sha, root)
    if resolve_commit(root, full) is None and not (read_advertised_tip(root) and resolve_commit(root, full)):
        raise ValueError("%s is not in this clone, and a fetch did not bring it" % full[:8])
    state, landing = read_landing(full, root)
    landing = landing if state == RECORDED else {}
    if landing and slug not in landing["builds"].split():
        raise ValueError("the landing of %s is the build %s's, not %s's" % (full[:8], landing["builds"], slug))
    state, got = read_core_verdict(full, root)
    if state == ABSENT:
        rc, said = run_queue_driver(root, READ_POLICY_KEY_SH, full, "GATE_POST_MERGE")
        if rc != 0:
            raise ValueError("GATE_POST_MERGE at %s does not read: %s" % (full[:8], said[-1]))
        word, why = read_remote_core(full, root) if said[-1] == "value ci" else ("local", "")
        if word in CORE_VERDICTS:
            run = re.search(r"\brun (\d+)\b", why)   # the remote's own run id, where its line names one
            run_core_publish(full, {"verdict": word, "run_id": run[1] if run else "-", "source": REMOTE_BACKEND}, root)
            state, got = read_core_verdict(full, root)
            if state == ABSENT:
                raise ValueError("the %s of %s was not recorded" % (word, why))
        elif word != "local":
            print_core_line(full, "running" if word == "running" else "no answer", why)
            return EXITS["awaiting"] if word == "running" else EXIT_REFUSED
        else:
            if why:
                print_core_line(full, "a local run decides", why)
            return run_core_bar(slug, full, root)
    if state != RECORDED:
        print_core_line(full, state, got)
        return EXIT_REFUSED
    if got["verdict"] == "REFUSED":
        return run_core_refused(slug, full, got, landing, root)
    fields = {"core": got["verdict"].lower()}
    if got["verdict"] == "RED":
        fields = {"patch-key": write_patch_filing(slug, full, RED_TEXT % full, root), **fields}
    missed = write_core_fields(full, fields, landing, root)
    if got["verdict"] == "GREEN" and missed != NOT_RECORDED:
        run_release_slot(full, root)
    print_core_line(full, fields["core"], fields.get("patch-key") and "patch %s" % fields["patch-key"], missed)
    if got["published"] == "failed":
        run_core_republish(slug, full, got, root)
    return EXIT_REFUSED if missed == NOT_RECORDED else EXITS["land"]


def read_core_exception(sha, root):
    """The id of the exception record that excuses the red of `sha`, its `Excuses` reading `landing:<sha>`, admitted under
    `core.exceptions` by the playbook kit's register, else None. ValueError where that register does not read."""
    kit = resolve_kit_dir("playbook", "core.py", KIT)
    if str(kit) not in sys.path:
        sys.path.insert(0, str(kit))
    import core
    try:
        _register, admitted = core.read_register(root, core.read_value(root, "core.exceptions"))
    except (core.PolicyRefused, core.CoreRefused) as e:
        raise ValueError("the exceptions do not read: %s" % e) from None
    return next((record for (_principle, part), record in admitted.items() if part == EXCUSED % sha), None)


def read_patch_green(sha, key, root):
    """The landed commit that settles the red of `sha` by its patch, else None: it contains `sha`, its core verdict is
    `GREEN`, and its landing record names a build whose claim carries `key`, the patch's. Both namespaces are fetched
    once and read here; only a landing of such a build is then read by `read_landing`. ValueError on an unread remote."""
    from claim import CACHE_NS, read_claim_body
    rc, said = run_queue_driver(root, READ_PATCHES_SH)
    if rc != 0:
        raise ValueError("the claims and the landings do not read: %s" % said[-1])
    refs = read_git(root, "log", "--source", "--glob=%s/*" % CACHE_NS, "--format=%S", "--fixed-strings",
                    "--grep=content-key: %s" % key)[1].split()
    patches = {b for b in (ref.rpartition("/")[2] for ref in refs) if read_claim_body(root, b).get("content-key") == key}
    for later, _at in read_build_landings(patches, root):
        if later == sha or read_git(root, "merge-base", "--is-ancestor", sha, later)[0] != 0:
            continue
        state, landing = read_landing(later, root)
        if state == RECORDED and patches & set(landing["builds"].split()):
            state, got = read_core_verdict(later, root)
            if state == RECORDED and got["verdict"] == "GREEN":
                return later
    return None


def read_core_settlement(sha, root):
    """`(settled, words)`: whether the landing of the full `sha` may close on its core verdict, and why. A green settles it.
    A red that filed no patch never does, whatever else exists; a filed one is settled by an exception on this landing or
    by its own patch landed green on top of it. Filed is the record's `patch-key`, or this node's receipt where it took no
    record. ValueError where a read is refused, which settles nothing."""
    state, got = read_core_verdict(sha, root)
    verdict = got["verdict"] if state == RECORDED else None
    if verdict != "RED":
        return (True, "green") if verdict == "GREEN" else (False, "no verdict")
    key = derive_red_key(sha)
    state, landing = read_landing(sha, root)
    if not (state == RECORDED and landing["patch-key"] == key) and not read_patch_receipt(key, sha, root):
        return False, "unfiled"
    record = read_core_exception(sha, root)
    if record:
        return True, "excepted %s" % record
    green = read_patch_green(sha, key, root)
    return (True, "patch-green %s" % green) if green else (False, "filed %s" % key)


def print_core_settlement(sha, root):
    """`read_core_settlement` printed, `settled · <why>` -> 0, or `open · <why>` -> 1."""
    settled, words = read_core_settlement(resolve_full_sha(sha, root), root)
    print("%s · %s" % ("settled" if settled else "open", words))
    return 0 if settled else 1


# ------------------------------------------------------------------------------- the walk and its other items
def read_deploy_verbs(root):
    """`{item: whether it takes the landed commit}` of the items the unattended driver runs by `--deploy`, off its own two
    lists. ValueError where it does not say, since no list is no item run."""
    rc, said = run_queue_driver(root, READ_VERBS_SH)
    lists = dict(ln.partition(" ")[::2] for ln in said)
    if rc != 0 or not lists.get("slug") or not lists.get("sha"):
        raise ValueError("the driver's --deploy verbs do not read: %s" % said[-1])
    return {**dict.fromkeys(lists["slug"].split(), False), **dict.fromkeys(lists["sha"].split(), True)}


def read_point_adapters(point, path=None):
    """The adapter rows at `point` of the registry at `path`, the runtime kit's own by default, read as TOML data and never
    through that kit's module: whatever imports this file for one name would load that kit too. LookupError where the kit does
    not resolve, ValueError where the registry does not read."""
    path = path or resolve_kit_dir("runtime", "points.py", KIT) / POINTS_FILE
    rows = tomllib.loads(pathlib.Path(path).read_text(encoding="utf-8")).get("adapter") or []
    return [row for row in rows if isinstance(row, dict) and row.get("point") == point]


def read_command_adapters():
    """The adapter rows at `ADAPTER_POINT`."""
    return read_point_adapters(ADAPTER_POINT)


def render_runner_argv(row, root):
    """The `run` argv of the adapter `row` for the repository `root`, each token filled by the runtime kit's supervisor in a
    process of its own. LookupError with what that process said where the kit, or the one the row names, does not resolve, or
    where it gave no argv."""
    home = resolve_kit_dir("runtime", "points.py", KIT)
    try:
        p = subprocess.run([sys.executable, "-B", "-P", "-X", "utf8", "-c", RENDER_ARGV_PY, str(home), str(root)], input=json.dumps(row),
                           capture_output=True, encoding="utf-8", errors="replace", timeout=WAIT_BOUND_S)
    except subprocess.TimeoutExpired:
        raise LookupError("its argv was not rendered within %d s" % WAIT_BOUND_S) from None
    if p.returncode != 0:
        raise LookupError((p.stderr.strip() or "its argv was not rendered, exit %d" % p.returncode).splitlines()[-1])
    return json.loads(p.stdout)


def run_release_slot(sha, root):
    """The release slot of the landing of `sha`, opened by its green core verdict: each `RUNNER_KIND` row at `RELEASE_POINT`
    started in `root` in a process that outlives this one, what it says in a log named by the commit, and the count printed.
    The core reads its own point here and names no kit, so with no row there it starts nothing. A runner whose kit is not
    installed, or that cannot start, prints `unarmed` and why. It decides nothing: the verdict took its route already, and
    the runner's daily row at the cadence point meets a landing this slot missed.
    WHAT IT DOES NOT CHECK: how a runner ends, which its own records say."""
    started = 0
    try:
        rows = [row for row in read_point_adapters(RELEASE_POINT) if row.get("kind") == RUNNER_KIND]
        log = resolve_common_dir(root) / RELEASE_DIR / ("slot-%s.log" % sha[:8])
        if rows:
            log.parent.mkdir(parents=True, exist_ok=True)
        for row in rows:
            try:
                argv = render_runner_argv(row, root)
                with open(log, "ab") as said:
                    subprocess.Popen(argv, cwd=str(root), stdin=subprocess.DEVNULL, stdout=said, stderr=subprocess.STDOUT,
                                     env=read_clean_env(), **({"creationflags": subprocess.CREATE_NO_WINDOW |
                                                               subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else
                                                              {"start_new_session": True}))
                started += 1
            except (LookupError, OSError) as e:
                print("release slot — %s · unarmed · %s" % (row.get("name"), e))
    except (LookupError, OSError, ValueError) as e:
        print("release slot — unarmed · %s" % e)
    print("release slot — %d runner(s)" % started, flush=True)


def check_deploy_items_wired(root):
    """Whether every item of `step.deploy` that no `[[stand-in]]` row holds can run: a verb of the unattended driver, for the
    walk, and one adapter row whose `run` is that verb, for the supervisor -> 0, 1 with a line per item that cannot. A row's
    `owed` names the unit that builds a verb the driver lacks: it excuses the verb alone, its item printed `unarmed`, and
    is refused itself once the driver holds that verb. The last line counts the items and the adapter rows that serve them. ValueError
    on a definition with no such item, which would pass by joining nothing. It does not check that a verb does its item's work."""
    rows = [row for row in read_items(KIT) if row["step"] == DEPLOY_STEP]
    if not rows:
        raise ValueError("the loop definition holds no item of %s" % DEPLOY_STEP)
    held = {row.get("item") for row in read_stand_ins(*read_definition(KIT))}
    verbs, adapters, missed, counted = read_deploy_verbs(root), read_command_adapters(), 0, []
    for row in rows:
        tag, (kind, _colon, command) = row["tag"], row["actor"].partition(":")
        if tag in held:
            continue
        name = tag.rpartition(".")[2]
        serving = [a for a in adapters if kind == "command" and command in (a.get("commands") or [])]
        counted += serving
        owed = " ".join(a["owed"] for a in serving if a.get("owed"))
        why = []
        if len(serving) != 1:
            why.append("%s for %s" % ("%d adapter rows" % len(serving) if serving else "no adapter row", row["actor"]))
        elif serving[0].get("run", [])[-3:] != ["--deploy", name, "{slug}"]:
            why.append("the adapter %s does not run --deploy %s {slug}" % (serving[0].get("name"), name))
        if owed and name in verbs:
            why.append("its adapter is owed %s, and the driver holds --deploy %s" % (owed, name))
        elif not owed and name not in verbs:
            why.append("no --deploy %s in the driver" % name)
        if why:
            missed += 1
            print("%s — %s · refused · %s" % (SAY_WIRED, tag, " · ".join(why)))
        elif owed:
            print("%s — %s · unarmed · owed %s" % (SAY_WIRED, tag, owed))
    print("%s — %d item(s) · %d adapter row(s)%s" % (SAY_WIRED, len(rows), len({id(a) for a in counted}),
                                                     " · %d refused" % missed if missed else ""))
    return 1 if missed else 0


def run_deploy_item(name, slug, sha, root):
    """The exit of the driver's `--deploy <name> <slug>`, `sha` its last word where it takes one, its output this process's
    own. No bound is set: an item may land a commit through the merge bar, which has its own."""
    script = resolve_kit_dir("unattended", "unattended.sh", KIT) / "unattended.sh"
    bash = resolve_bash(script)
    if bash is None:
        raise LookupError("no bash can run %s" % script.as_posix())
    sys.stdout.flush()
    return subprocess.run([bash, script.as_posix(), "--deploy", name, slug, *([sha] if sha else [])], cwd=str(root),
                          stdin=subprocess.DEVNULL, env=read_clean_env()).returncode


def write_walk_carries(sha, root):
    """What the landing of `sha` carried set on its record by the driver's `--deploy carries`, its last line printed. It decides
    nothing: a landing the lander did not prepare has no range to state, and the next walk asks again where the remote was gone
    (DEPL-dShippedRelease-78 S13)."""
    try:
        said = run_queue_driver(root, SET_CARRIES_SH, sha)[1][-1]
    except (ValueError, LookupError) as e:
        said = "carries — not set · %s" % e
    print("%s — %s" % (SAY_WALK, said), flush=True)


def run_deploy_items(slug, sha, root, before=None, after=None):
    """The items of `step.deploy` run for `slug` in their needs order, from the one after `after` up to, and not, `before`:
    the walk. The order is `derive_needs_order`'s over the rows of the loop definition, a `needs` entry that is a list read
    as each of its tags. An item a `[[stand-in]]` row holds prints `stand-in` and its owner, one the driver has no verb for
    prints `unarmed` and its owner, and the walk goes on past both, neither read as done. The first exit that is not 0 stops
    it and is its own, 3 being held and no failure; every item is idempotent, so a re-run resumes -> that exit, or 0. An
    item of `WALK_RECORD_ON_HOLD` that is held, gave no answer or left its route to the owner has the item it names run first, and where
    that one fails its exit is the walk's: a landing with no record is no wait on a bar. The walk stops either way, and the re-run meets that item again.
    The landing review is a breakpoint and no item, so it
    has no row: the walk runs its verb ahead of the item `STAGE_REVIEWS` places it before, whatever the policy says, since the
    verb is what writes `not-placed` where it places none, and stops on its exit as on an item's. Nor has what the landing
    carried: `write_walk_carries` follows `CARRIED_BY` wherever that ends 0.
    ValueError on needs that hold a cycle or name neither end; LookupError where the driver does not resolve."""
    rows = {row["tag"]: row for row in read_items(KIT) if row["step"] == DEPLOY_STEP}
    order = derive_needs_order(list(rows), {tag: [need for entry in row.get("needs", ()) for need in (
        entry if isinstance(entry, list) else [entry])] for tag, row in rows.items()})
    for end in (before, after):
        if end is not None and end not in rows:
            raise ValueError("%s is no item of %s, so the walk has no end there" % (end, DEPLOY_STEP))
    from breakpoints import STAGE_REVIEWS
    review, _relation, place = STAGE_REVIEWS["deploy"]
    rows[review] = {"owner": "DEPL-dShippedRelease-14"}   # no item: how the walk names a driver with no verb for it
    owners = {row.get("item"): row.get("owner") for row in read_stand_ins(*read_definition(KIT))}
    verbs = read_deploy_verbs(root)

    def run_walk_item(tag):
        name = REVIEW_VERB if tag == review else tag.rpartition(".")[2]
        if tag in owners or name not in verbs:
            print("%s — %s · %s" % (SAY_WALK, tag, "stand-in %s" % owners[tag] if tag in owners else
                                    "unarmed · no --deploy %s · %s" % (name, rows[tag].get("owner"))), flush=True)
            return 0
        print("%s — %s" % (SAY_WALK, tag), flush=True)
        rc = run_deploy_item(name, slug, sha if verbs[name] else None, root)
        if rc == 0 and tag == CARRIED_BY:
            write_walk_carries(sha, root)
        stopped = rc in (EXITS["awaiting"], EXITS["route"], EXIT_REFUSED)
        failed = run_walk_item(WALK_RECORD_ON_HOLD[tag]) if stopped and tag in WALK_RECORD_ON_HOLD else 0
        if rc != 0:
            print("%s — %s · %s · exit %d" % (SAY_WALK, tag, "held" if rc == EXITS["awaiting"] else "stopped", rc), flush=True)
        return failed or rc
    walked = order[order.index(after) + 1 if after else 0:order.index(before) if before else len(order)]
    for tag in [step for item in walked for step in ([review, item] if item == place else [item])]:
        rc = run_walk_item(tag)
        if rc != 0:
            return rc
    print("%s — %s · walked%s" % (SAY_WALK, slug, " to the landing" if before else ""))
    return 0


def write_comparison(fields, root):
    """The comparison record of `fields` at `refs/gov/comparison/<sha>`, one commit on the tip read, none where that tip
    says the same -> what was done, one line. ValueError where a write that was due did not complete."""
    body = "gov-comparison %s\n\n%s" % (fields["sha"], "\n".join("%s: %s" % (key, fields[key]) for key in COMPARISON_FIELDS))
    rc, said = run_queue_driver(root, WRITE_COMPARISON_SH, fields["sha"], body)
    if rc != 0:
        raise ValueError("the comparison of %s is not recorded: %s" % (fields["sha"][:8], said[-1]))
    return said[-1]


def read_prepared_merge(root, tip):
    """`(merge, its first parent, its second)` of the landing merge HEAD holds: the nearest merge on HEAD's first-parent line, as
    the lander's `check_prepared_merge` finds it, so a records commit above it hides nothing (DEPL-dShippedRelease-78 S30). None
    where that merge is in the history of `tip` already, or was made on a commit the default branch does not hold."""
    found = derive_landing_merge("HEAD", root)

    def test_held(commit):
        return read_git(root, "merge-base", "--is-ancestor", commit, tip)[0] == 0
    return (found[0], *found[1][:2]) if found and test_held(found[1][0]) and not test_held(found[0]) else None


def derive_merge_stale(root, merge, tip):
    """Why the verdict of `merge`, `read_prepared_merge`'s answer, cannot stand for the tree about to land, or "": there is none, it
    was not made on `tip`, or a commit above it moves a file outside the memory root, whose tree nobody judged. `GitUnread` where git
    does not say what moved."""
    if not merge or merge[1] != tip:
        return "HEAD holds no landing merge onto the tip %s" % tip[:8]
    moved = read_git_answer(root, "diff", "--name-only", merge[0], "HEAD", "--", ":(top)", ":(top,exclude)" + resolve_memory_root(root))
    return "a commit above the merge %s moves %s, so its verdict covers another tree" % (merge[0][:8], moved.splitlines()[0]) if moved else ""


def run_deploy_current(root):
    """`item.deploy.current`: whether a green verdict still stands for the tree about to land -> 0 `current`, 1 `stale`,
    whose route is back to Test, or 2 where the verdict is neither green nor red, nothing recorded. Under `verdict.tree`
    `prepared-merge` the commit compared is the landing merge `read_prepared_merge` finds, stale by `derive_merge_stale` with no
    verdict asked; under `build-tip` it is that merge's own side, or HEAD where no merge is made, and the tip is not compared.
    The verdict is the registry's, `verdict_backends.py read`, whose line is printed where it says `HELD`, `NONE` or `DEAD PROBE`:
    a network that failed costs no second Test, and a tree nobody judged is no stale one (DEPL-dShippedRelease-78 S65).
    ValueError where the tip or the verdict does not read, or the record is not written."""
    mode = read_policy_value("verdict.tree", root)
    tip, why = read_advertised_tip(root)
    if not tip:
        raise ValueError("the advertised tip is unread: %s" % why)
    merge = read_prepared_merge(root, tip)
    subject = merge[2 if mode == "build-tip" else 0] if merge else resolve_commit(root, "HEAD")
    missed = "" if mode == "build-tip" else derive_merge_stale(root, merge, tip)
    green = False
    if not missed:
        rc, said = run_kit_verb(root, "run-gates", "verdict_backends.py", "read", "--sha", subject)
        word = VERDICT_READ.fullmatch(said[-1])
        if not word or rc != (word[1] != "GREEN"):
            raise ValueError("the verdict of %s does not read: %s" % (subject[:8], said[-1]))
        if word[1] not in ("GREEN", "RED"):
            print("current — %s · no answer · %s%s" % (subject[:8], said[-1], " · run the merge bar on it, then ask again" if (
                word[1] == "NONE") else ""))
            return EXIT_REFUSED
        green = word[1] == "GREEN"
        missed = "" if green else said[-1]
    tree = read_git(root, "rev-parse", "%s^{tree}" % subject)[1]
    result = "stale" if missed else "current"
    noted = write_comparison({"sha": subject, "tree": tree, "verdict-tree": tree if green else "none", "tip": tip, "mode": mode,
                              "result": result}, root)
    print("current — %s · %s · %s · tip %s · %s%s" % (subject[:8], result, mode, tip[:8], noted, missed and " · %s" % missed))
    return 1 if missed else 0


def run_deploy_mandate(slug, root):
    """`item.deploy.mandate`: whether the owner let this build land, by what `autonomy` asks for -> 0 with the witness, 1
    naming what is missing. Under `plan-only` it is the plan's ratification: the driver's `--authorization`, or, for a build
    placed as a patch or a repeat, `check_patch_ratified`'s word. Under `three-gates` and `every-stage` the plan alone never
    passes: the owner gate before this item must read released, off the driver's own read of the gates. ValueError where
    the gates do not read."""
    from claim import check_patch_ratified, read_claim_body
    autonomy = read_policy_value("autonomy", root)
    if autonomy != "plan-only":
        rc, said = run_queue_driver(root, READ_GATES_SH, slug)
        held, why = (next((ln.partition(" ")[2] for ln in said if ln.startswith(word)), None) for word in ("held", "why"))
        if rc != 0 or held is None or why and not held:
            raise ValueError("the owner gates of %s do not read: %s" % (slug, why or said[-1]))
        missing = MANDATE_ITEM in held.split()
        print("mandate — %s · %s · the owner gate before %s %s" % (slug, autonomy, MANDATE_ITEM, "is held · %s" % why if missing
                                                                    else "is released"))
        return 1 if missing else 0
    rc, said = run_queue_driver(root, READ_CLAIMS_SH)   # another node placed it, so its claim is read afresh
    if rc != 0:
        raise ValueError("the claims do not read: %s" % said[-1])
    placed = read_claim_body(root, slug).get("disposition")
    if placed in ("patch", "repeat"):
        word = check_patch_ratified(root, slug)
        print("mandate — %s · %s · a placed %s reads %s" % (slug, autonomy, placed, word))
        return 0 if word in ("auto", "ratified") else 1
    rc, said = run_queue_driver(root, '( load_driver_conf && main --authorization "$2" )', slug)
    print("\n".join(said))
    print("mandate — %s · %s · the plan's authorization %s" % (slug, autonomy, "stands" if rc == 0 else "does not read met"))
    return 0 if rc == 0 else 1


def read_unposted(slug, sha, root):
    """The dependents of `slug` that no `landed` message of its own names for the landing of the full `sha`, by the build's
    sent mail as the remote holds it. ValueError where the mailbox or the dependents do not read."""
    from loop_transition import read_dependents, read_mail_rows
    owed = read_dependents(root, slug)
    rows, unarmed = read_mail_rows(root, slug, sent=True) if owed else ([], None)
    if unarmed:
        raise ValueError("the mail %s sent is not read: %s" % (slug, unarmed))
    told = {r["to"] for r in rows if r["kind"] == "landed" and r["subject"] == "landing %s" % slug
            and sha in read_git(root, "log", "-1", "--format=%B", r["commit"], "--")[1].splitlines()}
    return owed, [d for d in owed if "build:%s" % d not in told]


def test_lease_ended(word, slug, sha, root):
    """Whether the build lease of `slug`, whose verdict is `word`, is over as far as the landing of `sha` goes: terminal, or handed
    over by that landing, whoever holds it now (DEPL-dShippedRelease-95). The lease's records are read only for the second."""
    return word == LEASE_OVER or read_handover_epoch(slug, sha, root) is not None


def run_deploy_notify(slug, sha, root):
    """`item.deploy.notify`: every dependent of `slug` holds the notice of the landing of `sha` -> 0; 1 where one could not
    be posted. The notice rides the landing's own push, so this finds each and posts what is missing: an attended landing,
    or a push that carried none. A message is known by its commit's sha, so none is posted twice. A build whose lease is
    over, or handed over by this landing, has closed its mailbox, its messages now records: a post there would open it
    again, with no lease left to close it under or in the mailbox of the run that took it, so nothing is posted."""
    full = resolve_full_sha(sha, root)
    owed, missing = read_unposted(slug, full, root)
    if missing and test_lease_ended(read_build_leases(root).get(slug), slug, full, root):
        missing, done = [], "the mailbox is closed"
    elif missing:
        rc, said = run_queue_driver(root, POST_NOTICE_SH, slug, full)
        print("\n".join(said))
        missing = read_unposted(slug, full, root)[1]
        done = "posted" if not missing else "not posted to %s" % " ".join(missing)
    else:
        done = "already posted" if owed else "no dependent"
    print("notify — %s · %s" % (full[:8], done))
    return 1 if missing else 0


def run_deploy_snapshot(slug, root):
    """`item.deploy.snapshot`: the card's terminal snapshot, committed in this tree by the kickoff engine, its lines printed
    -> 0; 2 where a card record was due and none was written. An equal snapshot, a store with no build folder and a tree
    with no kickoff engine write none, and say so."""
    from loop_transition import write_card_follow
    said = write_card_follow(root, slug, "landed", True)
    print("\n".join(said))
    failed = ("card — build-folder not written", "card — skipped: the follow", "card — skipped: card.")
    return EXIT_REFUSED if not said or any(ln.startswith(failed) for ln in said) else 0


# ------------------------------------------------------------------------------- the wait for a release
def derive_release_gap(root):
    """Why no release can end here, '' where one can: `release.environments` lists none, or no integrations kit is installed,
    which holds the program that writes the end of a release. `policy-file.on-missing-expansion` says what that does to a build
    that waits for one: ValueError naming the key under `refuse`, and the words of a reported pass under
    `fallback-reported`."""
    missing = [] if read_policy_value("release.environments", root) else ["release.environments lists none"]
    try:
        resolve_kit_dir("integrations", RELEASE_SCRIPT, KIT)
    except LookupError:
        missing.append("no integrations kit is installed")
    if not missing:
        return ""
    value = read_policy_value("policy-file.on-missing-expansion", root)
    said = "policy-file.on-missing-expansion: %s · build.closes waits for a release, and %s" % (value, " and ".join(missing))
    if value == "refuse":
        raise ValueError(said)
    return said


def read_hold_answers(build, sha, root):
    """The answers on the release hold of `build` over the landed `sha`, oldest first, the one reader of
    `refs/gov/release-hold/`: a dict of `HOLD_FIELDS` each, and `commit`. ValueError where the chain does not read or holds
    what no answer renders: any push grant can write it, and what it says closes a build."""
    rc, said = run_queue_driver(root, READ_HOLD_SH, build, sha)
    if rc != 0:
        raise ValueError("the release hold of %s does not read: %s" % (build, said[-1]))
    tip, answers = next((ln.removeprefix("tip ") for ln in said if ln.startswith("tip ")), ""), []
    if tip == "-":
        return answers
    rc, out = read_git(root, "log", "--first-parent", "--reverse", "--format=%H%x00%B%x1e", tip, "--")
    if rc != 0:
        raise ValueError("the release hold of %s does not read at %s" % (build, tip[:8]))
    for row in filter(str.strip, out.split("\x1e")):
        at, _nul, text = row.strip().partition("\0")
        try:
            fields = parse_record_body(HOLD_HEAD % (build, sha), HOLD_FIELDS, text)
        except ValueError as e:
            raise ValueError("the release hold of %s holds a record that is no answer, %s: %s" % (build, at[:8], e)) from None
        if fields["answer"] not in HOLD_ANSWERS:
            raise ValueError("the release hold of %s holds the answer %s, which is none" % (build, fields["answer"][:40]))
        answers.append({**fields, "commit": at})
    return answers


def measure_keep_waiting(build, sha, root, answers=None):
    """How many times the release hold of `build` over `sha` was answered `KEEP_WAITING`, by its owner or by the silence rule,
    off `answers` where the caller read them (shared interface I14)."""
    return sum(a["answer"] == KEEP_WAITING for a in (read_hold_answers(build, sha, root) if answers is None else answers))


def write_hold_answer(build, sha, answer, answers, by, root, ended=None):
    """`answer` appended to the release hold of `build` over `sha`, the one writer of that chain: `answers` as the caller read
    them, `by` who or what decided and `ended` the exit record in view. The write is a compare-and-swap on the last commit of
    `answers`; a lost one reads the chain again and applies the answer again, three attempts at most. Another node that
    counted the same answer first, parked the hold first, or ended it, leaves nothing to write. ValueError where the write did not
    complete."""
    turn, body = measure_keep_waiting(build, sha, root, answers), render_record_body(HOLD_HEAD % (build, sha), HOLD_FIELDS, {
        "answer": answer, "by": by, "exit-id": ended["id"] if ended else "-", "environment": ended["environment"] if ended else "-",
        "outcome": ended["outcome"] if ended else "-"})
    for _try in range(3):
        rc, said = run_queue_driver(root, WRITE_HOLD_SH, build, sha, answers[-1]["commit"] if answers else "", body)
        if rc == 0:
            print("released — %s · answer: %s · by %s" % (sha[:8], answer, by))
            return
        if rc != 1:
            break
        answers = read_hold_answers(build, sha, root)
        last = answers[-1]["answer"] if answers else ""
        if last in HOLD_ENDS or last == answer == PARKED or measure_keep_waiting(build, sha, root, answers) != turn:
            return
    raise ValueError("the answer %s of %s is not written: %s" % (answer, build, said[-1]))


def check_keep_waiting_limit(build, sha, root, answers=None):
    """Whether the release hold of `build` over the landed `sha` is parked, parked here and now where its last of `answers`, read
    anew without them, is the `KEEP_WAITING_LIMIT`th `KEEP_WAITING` (DEPL-dShippedRelease-30 S8). A parked hold has no wait open, so no
    ceiling asks its owner again; a release that verifies still ends it, and so does the owner by `hold-close`. An answer the
    silence rule gave counts as the owner's own. ValueError where the chain does not read or the write did not complete."""
    answers = read_hold_answers(build, sha, root) if answers is None else answers
    last = answers[-1]["answer"] if answers else ""
    if last != PARKED:
        if last != KEEP_WAITING or measure_keep_waiting(build, sha, root, answers) < KEEP_WAITING_LIMIT:
            return False
        write_hold_answer(build, sha, PARKED, answers, "the limit of %d" % KEEP_WAITING_LIMIT, root)
    set_waits_closed(build, sha, root, RELEASE_WAIT, HOLD_WAIT)
    print("released — %s · %s" % (sha[:8], PARKED_WORDS))
    return True


def run_hold_close(build, sha, root):
    """The verb `hold-close`: the owner's `CLOSE_ANYWAY` on a parked release hold, given at an interactive terminal and nowhere else,
    then what a wake of that hold runs, its close among it -> that exit. A hold that has ended already is passed on the same way.
    ValueError with no terminal, ahead of any read, and on a hold that is not parked, whose owner item is the place to answer."""
    from policy_edit import check_terminal_proof
    proof = check_terminal_proof()
    if proof is None:
        raise ValueError("standard error is no interactive terminal, and only the owner, at one, ends a parked hold")
    full = resolve_full_sha(sha, root)
    answers = read_hold_answers(build, full, root)
    last = answers[-1]["answer"] if answers else "-"
    if last == PARKED:
        write_hold_answer(build, full, CLOSE_ANYWAY, answers, "owner at a terminal, %s" % proof, root)
    elif last not in HOLD_ENDS:
        raise ValueError("the release hold of %s over %s is not parked, its last answer being %s: answer its %s owner item" % (
            build, full[:8], last, HOLD_ITEM))
    return run_released_wake(build, full, root)


def read_release_exit_for(sha, root, fetched=False):
    """The newest exit record of a release that carried the landed `sha`, its fields and `id`, its commit, else None: a commit
    that contains `sha` carried it, so a later landing's release answers for this one. The records are fetched unless the
    caller has just had them fetched. One that does not parse, or names another commit than its ref, is said and passed over.
    ValueError where the remote does not answer. It does not check who wrote a record, which any push grant can."""
    if not fetched:
        rc, said = run_queue_driver(root, READ_EXITS_SH)
        if rc != 0:
            raise ValueError("the ends of the releases do not read: %s" % said[-1])
    for record in read_git_answer(root, "for-each-ref", "--sort=-committerdate", "--format=%(refname:lstrip=4) %(objectname)%0a%(contents)%00",
                                  "refs/gov/remote/%s" % EXIT_NS).split("\0"):
        head, _sep, text = record.strip().partition("\n")
        if not head or read_git(root, "merge-base", "--is-ancestor", sha, head.split()[0])[0] != 0:
            continue
        landed, at = head.split()
        try:
            fields = parse_record_body(EXIT_HEAD, RELEASE_EXIT_FIELDS, text)
            if fields["sha"] != landed:
                raise ValueError("its sha field names %s" % fields["sha"][:40])
        except ValueError as e:
            print("released — %s · the end of the release of %s is refused · %s" % (sha[:8], landed[:8], e))
            continue
        return {**fields, "id": at}
    return None


def derive_release_clock(build, sha, root, answers=None):
    """The whole seconds left of `build.release-ceiling` for the release hold of `build` over `sha`, at least 0. They are
    counted from the last `KEEP_WAITING` answer, else from the landing record, on this node's own clock: from the first time
    its change feed saw that record or one written after it. A record no feed has seen counts nothing as elapsed, so a wait may
    end late and never early. ValueError where no landing record is here or the feed does not read."""
    answers = read_hold_answers(build, sha, root) if answers is None else answers
    since = max((n for n, a in enumerate(answers) if a["answer"] == KEEP_WAITING), default=None)
    if since is None:
        ref = "%s/%s" % (LANDING_NS, sha)
        commits = read_git(root, "rev-list", "--first-parent", "%s/%s" % (LANDING_CACHE, sha), "--")[1].split()
    else:
        ref, commits = "refs/gov/%s/%s/%s" % (HOLD_NS, build, sha), [a["commit"] for a in answers[since:]]
    if not commits:
        raise ValueError("the landing record of %s is not here, so its wait has no start" % sha[:8])
    rc, said = run_queue_driver(root, READ_SIGHTED_SH, ref, *commits)
    if rc != 0:
        raise ValueError("this node's feed does not read: %s" % said[-1])
    seen = min((ln.removeprefix("seen ") for ln in said if re.fullmatch(r"seen \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", ln)), default=None)
    ceiling = float(read_policy_value("build.release-ceiling", root)) * 3600
    gone = max(0, time.time() - calendar.timegm(time.strptime(seen, "%Y-%m-%dT%H:%M:%SZ"))) if seen else 0
    return int(max(0, ceiling - gone))


def write_release_wait(kind, build, sha, ref, seconds, root):
    """The wait `kind` of the release hold declared and its line printed. ValueError where it is not, since a hold nothing
    wakes is a build that never closes."""
    rc, said = run_wait_declare(kind, sha, build, ref, seconds, root)
    if rc != 0:
        raise ValueError("no wait %s of %s is declared: %s" % (kind, build, said))
    print(said)


def set_waits_closed(build, sha, root, *kinds):
    """Each wait of `kinds` the hold of `build` over `sha` has, closed unless it is, its line printed. One that does not close
    is said and nothing more: it wakes or raises later, and what runs then closes it."""
    _rc, said = run_runtime_verb(root, "waits.py", "show", build)
    for kind in kinds:
        line = next((ln for ln in said if ln.startswith("wait — %s · %s · " % (kind, sha))), " · closed")
        if not line.endswith(" · closed"):
            print(run_runtime_verb(root, "waits.py", "close", kind, sha, build)[1][-1])


def read_hold_item(build, sha, turn, root, *flags):
    """`(id, option)` of the owner item the release hold asks for the `turn`th time, the option None while nobody answered, and
    `(None, None)` where there is none. The turn is in its key, so an answer moves the key and the next ceiling asks anew."""
    found = read_build_items(HOLD_ITEM, build, root, "%s-%d" % (sha[:12], turn), *flags)
    return next((item for item in found if item[1] in HOLD_OPTIONS), found[0] if found else (None, None))


def run_release_hold(build, sha, turn, item, root):
    """The owner asked: the one item of this `turn` raised, unless `item` is it already, then the wait on an answer declared,
    and only then the wait on the release closed (S6). That last wait reads `raised` until then, and the sweep runs a raised
    one again, so a node that dies anywhere in between leaves a wait that brings the next one here, to the same item. ValueError
    where the item or the wait is not there."""
    if item:
        print("owner item — already open · %s" % item)
    else:
        rc, said = run_runtime_verb(root, "owner_items.py", "raise", HOLD_ITEM, build, "--option", *HOLD_OPTIONS,
                                    "--recommend", KEEP_WAITING, "--key", "%s-%d" % (sha[:12], turn))
        print("\n".join(said))
        if rc != 0:
            raise ValueError("the owner item of the release hold of %s is not raised: %s" % (build, said[-1]))
    write_release_wait(HOLD_WAIT, build, sha, ANSWER_MAIL, int(float(read_policy_value("run.owner-deadline", root)) * 3600), root)
    set_waits_closed(build, sha, root, RELEASE_WAIT)


def run_release_step(build, sha, root, due=False, asks=True):
    """The release hold of `build` over the landed `sha` moved as far as the records on the remote let it go -> why its close
    may go on, '' while it waits. In this order: a hold that ended is over; a verified release ends it; no release that can
    come ends it as `derive_release_gap` says; one that is parked, or was just answered `KEEP_WAITING` for the last time, stays so
    and asks nobody; an answer of the owner is written down, once; and then either the owner is asked,
    because a release ended otherwise, the ceiling passed or the question is open already, or the wait on a release is declared
    with the seconds left. Each step is safe to take again, so it runs from the item, from a wake and from the ceiling alike.
    `due` says that the caller is the ceiling: that stands only while the wait still reads `raised`, since an answer counted
    meanwhile has closed it. Without `asks` no item is raised, for a caller whose build's mail is about to be pruned.
    A record that arrives between a read and the wait declared after it wakes nothing, so each is read once more from what that
    declaration fetched. ValueError where a read or a write did not complete, which ends nothing."""
    while True:
        answers = read_hold_answers(build, sha, root)
        if answers and answers[-1]["answer"] in HOLD_ENDS:
            return answers[-1]["answer"]
        ended = read_release_exit_for(sha, root)
        if ended and ended["outcome"] == VERIFIED:
            write_hold_answer(build, sha, VERIFIED, answers, os.environ.get("CLAUDE_CODE_SESSION_ID") or "absent", root, ended)
            continue
        gap = derive_release_gap(root)
        if gap:
            return gap
        if check_keep_waiting_limit(build, sha, root, answers):
            return ""
        turn = measure_keep_waiting(build, sha, root, answers) + 1
        item, option = read_hold_item(build, sha, turn, root)
        if option:
            if option == KEEP_WAITING:
                set_waits_closed(build, sha, root, RELEASE_WAIT, HOLD_WAIT)
            write_hold_answer(build, sha, option, answers, "item %s" % item, root, ended)
            continue
        news = ended and ended["id"] not in [a["exit-id"] for a in answers]
        if due and not item:
            _rc, said = run_runtime_verb(root, "waits.py", "show", build)
            due = any(ln.startswith("wait — %s · %s · " % (RELEASE_WAIT, sha)) and ln.endswith(" · raised") for ln in said)
        if asks and (item or due or news):
            run_release_hold(build, sha, turn, item, root)
            if not read_hold_item(build, sha, turn, root, "--local")[1]:
                return ""
        else:
            write_release_wait(RELEASE_WAIT, build, sha, "refs/gov/%s/" % EXIT_NS, derive_release_clock(build, sha, root, answers), root)
            if read_release_exit_for(sha, root, fetched=True) == ended:
                return ""


def test_release_held(root):
    """Whether `build.release-hold` holds the whole build while its landing waits for a release, its leases and its mail left as
    they are, and not its close alone (S7)."""
    return read_policy_value("build.release-hold", root) == WHOLE_CLOSE


def run_deploy_released(slug, sha, root):
    """`item.deploy.released`: whether the landing of `sha` by `slug` has the release that `build.closes`, as the landing record
    holds it, asks for -> 0 where it asks for none, or the release ended or no longer matters; where it still waits, 3 under
    `build.release-hold` `whole-close`, which stops the walk here, and 0 under `close-only`, which holds the close alone. The
    walk then ends the build's leases, and with them its mail, so an item raised here would go with it: `close` asks the owner
    after that. ValueError on another build's landing, a value no policy sets, and a refused read (DEPL-dShippedRelease-5)."""
    full = resolve_full_sha(sha, root)
    state, got = read_landing(full, root)
    if state != RECORDED:
        print_landing_state(full, state, got)
        return LANDING_EXITS[state]
    if slug not in got["builds"].split():
        raise ValueError("the landing of %s is the build %s's, not %s's" % (full[:8], got["builds"], slug))
    closes = got["closes"]
    if closes not in (*CLOSES_AT_LANDING, AFTER_RELEASE):
        raise ValueError("the landing record of %s holds closes %s, which no policy sets" % (full[:8], closes[:40]))
    whole = closes == AFTER_RELEASE and test_release_held(root)
    passed = closes if closes != AFTER_RELEASE else run_release_step(slug, full, root, asks=whole)
    if passed:
        print("released — %s · pass · %s" % (full[:8], passed))
        if closes == AFTER_RELEASE:
            set_waits_closed(slug, full, root, RELEASE_WAIT, HOLD_WAIT)
        return EXITS["land"]
    print("released — waiting · %s held · %s" % (WHOLE_CLOSE if whole else "close", full[:8]))
    return EXITS["awaiting" if whole else "land"]


def run_released_wake(build, sha, root, due=False):
    """What the runtime kit's sweep runs on the wait of a release: `run_release_step`, `due` where the wait passed its ceiling
    -> 0 for a step taken. A hold that ended, on a build whose lease is over or was handed over by this landing, goes on to its
    close, the walk from the item after the snapshot: those before it write in the tree they run in, and this tree is whatever one the
    sweep runs in. A close that another term or another landing holds, exit 3, is asked again by the same wait an hour on. A
    lease still held is its holder's, whose next `--deploy released` finds the hold ended."""
    full = resolve_full_sha(sha, root)
    state, got = read_landing(full, root)
    if state != RECORDED:
        print_landing_state(full, state, got)
        return LANDING_EXITS[state]
    passed = got["closes"] if got["closes"] != AFTER_RELEASE else run_release_step(build, full, root, due)
    if not passed:
        return 0
    print("released — %s · pass · %s" % (full[:8], passed))
    word, rc = read_build_leases(root).get(build, LEASE_NONE), 0
    if test_lease_ended(word, build, full, root):
        rc = run_deploy_items(build, full, root, after=SNAPSHOT_ITEM)
        if rc == EXITS["awaiting"]:
            set_waits_closed(build, full, root, HOLD_WAIT)
            write_release_wait(RELEASE_WAIT, build, full, "refs/gov/%s/" % EXIT_NS, CLOSE_AGAIN_S, root)
            return 0
    else:
        print("released — %s · its build lease reads %s, so its holder's --deploy released takes this on" % (build, word))
    if rc == 0:
        set_waits_closed(build, full, root, RELEASE_WAIT, HOLD_WAIT)
    return rc


# ------------------------------------------------------------------------------------------ the landing review
def read_review_cause(slug, sha, root):
    """The cause of the breakpoint that places a review of the landing of the full `sha` by `slug`, None where none does: the
    reviewer's one where `STAGE_REVIEWS` puts Deploy's, by position and not by name, since `review.breakpoints` names its own
    `breakpoint`. The policy and the build's folder are read as the landed commit holds them, so the item that records the
    answer and the close that derives it again read one thing, whatever changed since (DEPL-dShippedRelease-73).
    ValueError on a policy that does not read, which is no answer and never no review."""
    from breakpoints import STAGE_REVIEWS, read_breakpoints
    _name, relation, position = STAGE_REVIEWS["deploy"]
    return next((b["cause"] for b in read_breakpoints(slug, root, at=sha) if
                 (b["disposer"], b["relation"], b["position"]) == ("reviewer", relation, position)), None)


def write_review_wait(slug, sha, root, again=False):
    """The wait `REVIEW_WAIT` on the fired review of the landing of the full `sha`, to `flow.wait-ceiling`, past which the runtime kit's sweep
    raises the owner's one item -> the line of what stands (DEPL-dShippedRelease-106 S49). It names no ref, since any field of the landing
    record would move that one: the disposal closes it. One that was raised is the owner's and is not declared over, unless the review was
    fired `again`, which starts the clock anew."""
    if again:
        set_waits_closed(slug, sha, root, REVIEW_WAIT)
    else:
        said = run_runtime_verb(root, "waits.py", "show", slug)[1]
        mine = next((ln for ln in said if ln.startswith("wait — %s · %s · " % (REVIEW_WAIT, sha))), " · closed")
        if not mine.endswith(" · closed"):
            return "the owner holds it: %s" % mine if mine.endswith(" · raised") else mine
    return write_deploy_wait(REVIEW_WAIT, sha, slug, "-", read_policy_value("flow.wait-ceiling", root), root)


def write_pin_item(slug, sha, refusal, root):
    """The owner item `REVIEW_ITEM` of the landing of the full `sha`, whose review nothing can run since the pin gives `refusal`, a
    `PinRefused` -> the line it said (DEPL-dShippedRelease-125 S31). Its key names the class, so a walk run again asks nothing twice, and
    the answer that ends such a review is the one recommended. Nothing runs when it is answered."""
    _rc, said = run_runtime_verb(root, "owner_items.py", "raise", REVIEW_ITEM, slug, "--option", *REVIEW_OPTIONS,
                                 "--recommend", REVIEW_OPTIONS[1], "--key", "%s-%s" % (sha[:12], refusal.cls))
    return next((ln for ln in said if ln.startswith("owner item — ")), said[-1])


def run_deploy_review(slug, sha, root, refire=False):
    """The landing review of `sha` placed, or said not to be (DEPL-dShippedRelease-14 S1) -> 0 with the record's `review` set to
    `not-placed` and the policy value that placed none; 3 with a review fired through the driver's `--trigger`, the field
    `pending`, and the arguments of its run printed, for the walk to hold on until `dispose-landing` answers it. A trigger that
    refuses is its own exit and leaves the field as it was; the pin is read ahead of it, so no review is fired that nobody could
    run. Where the pin refuses with a class, the landing has no range on this node: nothing fires, the field stays, the owner has one
    item by `write_pin_item`, and it is 3 again, for the disposal which that item names to end (DEPL-dShippedRelease-125 S31).
    ValueError on another build's landing and on a refused read.
    The field is read first (DEPL-dShippedRelease-60), so a walk run again fires nothing: a review disposed or not placed is
    printed as it stands -> 0, and one fired already is held on again -> 3, its arguments printed, or why this node cannot pin
    them, and its wait, by `write_review_wait`. Only the value the record starts with goes on to fire, or one fired already where `refire`
    asks for another, for a review whose agents never came back. So does one a person disposed with no range to review, where
    `check_review_field` finds that the pin answers now (DEPL-dShippedRelease-144 S30): nothing reviewed that landing, and now something
    can. ValueError on a `refire` of anything else, and on any value this item does not write.
    WHAT IT DOES NOT CHECK: a trigger that fired where the field was then not written, or two walks at once. Either fires a
    second review of the one landing, and the last write of the field stands."""
    full = resolve_full_sha(sha, root)
    state, got = read_landing(full, root)
    if state != RECORDED:
        print_landing_state(full, state, got)
        return LANDING_EXITS[state]
    if slug not in got["builds"].split():
        raise ValueError("the landing of %s is the build %s's, not %s's" % (full[:8], got["builds"], slug))
    held = got["review"]
    if refire and held != REVIEW_FIRED and check_review_field(slug, full, held, root) != PIN_ANSWERS:
        raise ValueError("the review of %s reads %r, and only one that reads %s is fired again, or one disposed with no range that has "
                         "one now" % (full[:8], held, REVIEW_FIRED))
    passed = REVIEW_PASSES.fullmatch(held)
    if passed and not refire:
        if passed["report"]:   # a disposal cut short after its field left the wait open, and nothing else closes it
            set_waits_closed(slug, full, root, REVIEW_WAIT)
        print("review — %s · %s" % (full[:8], held))
        return EXITS["land"]
    if held not in (LANDING_UNSET["review"], REVIEW_FIRED) and not refire:
        raise ValueError("the landing record of %s holds the review %r, which no item writes, so no review is fired" % (full[:8], held))
    waiting = held == REVIEW_FIRED and not refire
    cause = "fired already" if waiting else read_review_cause(slug, full, root)
    if cause is None:
        from breakpoints import read_policy_values
        value = "not-placed · review.deploy=%s" % read_policy_values(root, full)["review.deploy"]
        if write_core_fields(full, {"review": value}, got, root):
            return EXIT_REFUSED
        print("review — %s · %s" % (full[:8], value))
        return EXITS["land"]
    rc, pin = run_kit_verb(root, "workflows", PIN_SCRIPT, "--landing", full)
    if not waiting:
        refusal = derive_pin_refusal(rc, pin)
        if refusal is not None:
            print(write_pin_item(slug, full, refusal, root))
            print("review — %s · %s · pin refused · %s" % (full[:8], held, refusal))
            return EXITS["awaiting"]
        if rc != 0:
            raise ValueError("the landing %s is not pinned, so no review of it is fired: %s" % (full[:8], pin[-1]))
        rc, said = run_queue_driver(root, TRIGGER_REVIEW_SH, slug, full, cause)
        print("\n".join(said))
        if rc != 0:
            return rc
        if write_core_fields(full, {"review": REVIEW_FIRED}, got, root):
            return EXIT_REFUSED
    print(write_review_wait(slug, full, root, again=refire))
    print("review — %s · %s · %s" % (full[:8], REVIEW_FIRED, cause))
    print(pin[-1])
    return EXITS["awaiting"]


def read_report_verdict(text):
    """The one verdict the review report `text` states, a member of `REPORT_VERDICTS`; None where it has no `VERDICT_LINE`, more
    than one, or one that says anything else, a member with a tally after it among them (DEPL-dShippedRelease-84)."""
    stated = [said.strip(" \t\r\v\f") for said in VERDICT_LINE.findall(text)]
    return stated[0] if len(stated) == 1 and stated[0] in REPORT_VERDICTS else None


def test_verdict_borne_out(verdict, count):
    """Whether `verdict`, `read_report_verdict`'s answer, may dispose a review of `count` findings, the number a record states: None
    never, and BLOCKED only where that is above 0, since a review that blocks on nothing has disposed nothing."""
    return verdict is not None and (verdict != "BLOCKED" or count > 0)


def read_harness_verdicts(text):
    """`(what it does, the words)` for each list of row verdicts in the review harness's script `text`: what its ledger writes, then what
    it asks a skeptic for, each with the ledger's word for a finding that has no verdict. A list it does not hold has no words."""
    writes, asks = HARNESS_WRITES.search(text), HARNESS_ASKS.search(text)
    unjudged = HARNESS_WORD.findall(writes[2]) if writes else []
    return [("writes", HARNESS_WORD.findall(writes[1]) + unjudged if writes else []),
            ("asks for", HARNESS_WORD.findall(asks[1]) + unjudged if asks else [])]


def read_clean_words(text):
    """`(what it does, the words)`, one pair: what the review harness's script `text` puts in a return of a finished review of a diff that
    wrote no report, in the order of `CLEAN_WORDS`, a word that two of its returns share once. One it does not state is left out."""
    shape, kind, key = HARNESS_SHAPE.search(text), HARNESS_KIND.search(text), HARNESS_KEY.search(text)
    return [("returns", [*dict.fromkeys(HARNESS_CLEAN_EXIT.findall(text)), *([shape[1] + kind[1]] if shape and kind else []),
                         *HARNESS_CLEAN_NOTE.findall(text), *([kind[1] + key[1]] if kind and key and HARNESS_PAIR.search(text) else [])])]


def check_verdict_set(case, here=KIT):
    """`(held, why)`: whether the closed set of the row `case` of `VERDICT_SETS` is the one that the script of its other kit states,
    each time it does, the kit being that of the install `here` is a kit of. A tree with no such kit is not graded, and a script that
    does not state the set where it is looked for holds another one.
    WHAT IT DOES NOT CHECK: that the hygiene script finds and trims the line as `read_report_verdict` does, that whoever copies
    the harness's table into a report copies its words, and that a clean return of the harness holds its counts as `CLEAN_RETURN`
    reads them, or that it has no third one, put together in another way."""
    name, held, kit, script, read_stated = VERDICT_SETS[case]
    try:
        text = (resolve_kit_dir(kit, script, here) / script).read_text(encoding="utf-8")
    except LookupError:
        return True, "not graded · no %s kit" % kit
    for does, stated in read_stated(text):
        if sorted(stated) != sorted(held):
            return False, "MISSED · %s holds %s and %s %s %s" % (name, " / ".join(held), script, does, " / ".join(stated) or "none")
    return True, "held"


def read_report_facts(text, root):
    """What the review report `text` states, read by the review harness kit's own parser in a process of its own, since a kit
    imports no sibling (DEPL-dShippedRelease-116): `table`, one of `FACTS_TABLES`; `rows`, every row of its table of findings by
    the names of its columns, whatever its verdict, a `-` cell None; `why`, what is wrong with a table that is not `ok`;
    `range`, the `[base, head]` its opening states or one of `FACTS_RANGES` (DEPL-dShippedRelease-109); `kind`, what its
    first line binds it as, one of `FACTS_KINDS` (DEPL-dShippedRelease-112); and `shape`, how many confirmed findings the review
    harness's own line says there are, or one of `FACTS_SHAPES` (DEPL-dShippedRelease-117).
    LookupError where this install has no such kit. ValueError on a dead probe, which says nothing of the report: a script that
    does not start, exits other than 0 or does not answer in time, or whose answer is not those facts."""
    resolve_kit_dir("workflows", FACTS_SCRIPT, KIT)
    rc, said = run_kit_verb(root, "workflows", FACTS_SCRIPT, "--facts", "-", text=text)
    try:
        facts = json.loads("\n".join(said)) if rc == 0 else None
    except ValueError:
        facts = None
    rows, stated = (facts.get("rows"), facts.get("range")) if isinstance(facts, dict) else (None, None)
    if not isinstance(rows, list) or facts.get("table") not in FACTS_TABLES or not all(
            isinstance(row, dict) and row.keys() >= {"id", "verdict"} for row in rows):
        raise ValueError("dead probe · %s --facts read no findings, exit %d · %s" % (FACTS_SCRIPT, rc, said[-1][:200]))
    if stated not in FACTS_RANGES and not (isinstance(stated, list) and len(stated) == 2 and all(
            isinstance(end, str) and RANGE_END.fullmatch(end) for end in stated)):
        raise ValueError("dead probe · %s --facts read no range, exit %d · %s" % (FACTS_SCRIPT, rc, said[-1][:200]))
    if "kind" not in facts or facts["kind"] not in FACTS_KINDS:   # a key left out is no null, which says no binding
        raise ValueError("dead probe · %s --facts read no binding, exit %d · %s" % (FACTS_SCRIPT, rc, said[-1][:200]))
    counted = facts.get("shape", "")
    if counted not in FACTS_SHAPES and not (type(counted) is int and counted >= 0):
        raise ValueError("dead probe · %s --facts read no shape, exit %d · %s" % (FACTS_SCRIPT, rc, said[-1][:200]))
    return facts


def check_report_table(facts, verdict):
    """Whether the table of a review report, by its `facts` and its `verdict`, is one its findings can be read off: nothing on a
    pass, else ValueError, a malformed table among them. A report with none passes only
    where the review says twice that it found nothing: its verdict is CLEAN, and the harness's own line, where the report has it,
    states 0. AppendixMissing on every other one, a line with no count among them, since a table lost on the way and a review that
    found nothing leave the same 0 rows (DEPL-dShippedRelease-115). A table that is there has a row under every verdict, since the
    harness writes none over no finding, and a confirmed one under every verdict but CLEAN: FindingsMissing where it does not, whatever
    that line counts (DEPL-dShippedRelease-136).
    WHAT IT DOES NOT CHECK: a CLEAN report that lost that line with its table, or that kept a refuted row and lost a confirmed one."""
    if facts["table"] == "malformed":
        raise ValueError(TABLE_UNREAD + str(facts.get("why")))
    if facts["table"] == "no-appendix":
        if verdict != "CLEAN" or facts["shape"] not in (None, 0):
            raise AppendixMissing("no appendix under %s" % verdict)
    elif not facts["rows"]:
        raise FindingsMissing("table holds no row")
    elif verdict != "CLEAN" and not any(row["verdict"] == "confirmed" for row in facts["rows"]):
        raise FindingsMissing("no confirmed row under %s" % verdict)


def check_row_verdicts(rows):
    """The rows of `rows`, those of a report's table, whose finding nobody confirmed or refuted: the verdict is `uncertain` or
    `unverified`, or it is no member of `REPORT_ROW_VERDICTS` at all, an empty cell and another spelling of a member among them
    (DEPL-dShippedRelease-118)."""
    return [row for row in rows if row["verdict"] not in ROW_JUDGED]


def derive_confirmed_rows(facts, verdict):
    """The rows of `facts`, `read_report_facts`' answer, whose verdict is `confirmed`, none for a report with no table: the ones
    `derive_report_count` counts and `dispose-landing` files. RowsUnjudged, a ValueError, with how many there are, where
    `check_row_verdicts` answers any row, whatever the report's `verdict`: a review that is not over has no count
    (DEPL-dShippedRelease-118). That is asked first, so a table where nobody confirmed anything yet is not said to have lost a row.
    ValueError where `check_report_table` raises it of that verdict, so nobody has a count of a report that lost its table or its rows,
    and on a confirmed finding with no id of its own. ShapeDiffers, one more, where the
    harness's own line states another count than the table has such rows
    (DEPL-dShippedRelease-117). The rows are the count, and that line only a guard on it: a report with no such line, or none with a
    count, takes its rows as they are.
    WHAT IT DOES NOT CHECK: that the line under the head is no finding (DEPL-dShippedRelease-143), a harness's line that was changed
    with the table, or that lost its own spelling, and a row nobody judged that was lost on the way: that line counts those too, and
    nothing reads it for them."""
    unjudged = check_row_verdicts(facts["rows"])
    if unjudged:
        raise RowsUnjudged("%d finding(s) not adjudicated" % len(unjudged))
    check_report_table(facts, verdict)
    found = [row for row in facts["rows"] if row["verdict"] == "confirmed"]
    if not all(row["id"] for row in found) or len({row["id"] for row in found}) != len(found):
        raise ValueError(TABLE_UNREAD + "a confirmed finding has no id of its own")
    if facts["table"] == "ok" and facts["shape"] not in (*FACTS_SHAPES, len(found)):
        raise ShapeDiffers("%d row(s) against confirmed=%d" % (len(found), facts["shape"]))
    return found


def derive_report_count(facts, verdict):
    """How many findings a report of that `verdict` confirms by its `facts`: the count `dispose-landing` writes and the one
    `check_review_field` holds that field to (DEPL-dShippedRelease-85). ValueError where `derive_confirmed_rows` raises it."""
    return len(derive_confirmed_rows(facts, verdict))


def parse_confirmed_findings(text, facts):
    """The rows of `derive_confirmed_rows`, for `dispose-landing` to file, `facts` being those of the report `text`. ValueError where
    that raises, and where `read_report_verdict` finds no verdict: the close would call that review forged. No row comes back beside
    BLOCKED without a finding to file, so `test_verdict_borne_out` has nothing to add here."""
    verdict = read_report_verdict(text)
    if verdict is None:
        raise ValueError("it does not state one verdict: it needs one ## Verdict: line, and that line one of %s" % ", ".join(
            REPORT_VERDICTS))
    return derive_confirmed_rows(facts, verdict)


def derive_pin_refusal(rc, said):
    """The `PinRefused` of a run of `PIN_SCRIPT` that exited `rc` and said the lines `said`, None where it did not refuse, or refused with
    no class: that one is a read which did not answer, and says nothing of the landing."""
    refused = PIN_CLASS.fullmatch(said[-1][len(PIN_REFUSED):]) if rc == 2 and said[-1].startswith(PIN_REFUSED) else None
    return PinRefused(*refused.groups()) if refused else None


def read_pin_range(sha, root):
    """`(base, source)` of the range a review of the landing of the full `sha` is pinned to on this node, `source` either
    `PIN_RECORDED` or `PRIOR_DERIVED`: what the review harness kit's `PIN_SCRIPT` answers in a process of its own (DEPL-dShippedRelease-109).
    PinRefused, by `derive_pin_refusal`, where it refuses. LookupError where this install has no such kit, as `read_report_facts`
    raises it. ValueError on a dead probe: it does not start or answer in time, exits
    otherwise, refuses with no class, or prints no such pin."""
    resolve_kit_dir("workflows", PIN_SCRIPT, KIT)
    rc, said = run_kit_verb(root, "workflows", PIN_SCRIPT, "--landing", sha)
    refusal = derive_pin_refusal(rc, said)
    if refusal is not None:
        raise refusal
    try:
        pin = json.loads(said[-1]) if rc == 0 else None
    except ValueError:
        pin = None
    base, source = (pin.get("base"), pin.get("base-source")) if isinstance(pin, dict) else (None, None)
    if not isinstance(base, str) or not RANGE_END.fullmatch(base) or source not in (PIN_RECORDED, PRIOR_DERIVED):
        raise ValueError("dead probe · %s --landing read no pin, exit %d · %s" % (PIN_SCRIPT, rc, said[-1][:200]))
    return base, source


def test_report_bound(facts):
    """Whether the first line of a review report, by its `facts`, binds it as the review of a diff (DEPL-dShippedRelease-112). A
    report with no such line is bound to nothing, and an audit of a spec reviewed no landing."""
    return facts["kind"] == FACTS_KINDS[0]


def test_range_names_landing(start, end, sha, root):
    """Whether the range `start` to `end` that a review ran over is the one of the landing of the full `sha` and no other
    (DEPL-dShippedRelease-90): it ends on `sha`, and it starts at the tip before the landing, either end cut short
    as the review likes. That tip is the one the review was pinned from, by `read_pin_range`, and two nodes may answer two of them.
    Where the lander's record is here it is the recorded one, and the one `derive_landing_prior_tip` answers passes too: a node
    with no record pins from it, and it is never the later of the two. Where no record is here, a review that starts between the
    derived tip and `sha` may start at the recorded one, which this node cannot tell. RangeUnpinned then, and where no tip reads
    here at all: no answer, so neither a pass nor another landing's range. ValueError where the pin's own read is dead.
    WHAT IT DOES NOT CHECK: that whoever wrote the range read it."""
    if not sha.startswith(end):
        return False
    tip, source = read_pin_range(sha, root)
    if tip.startswith(start):
        return True
    if source == PIN_RECORDED:
        try:
            return derive_landing_prior_tip(sha, root).startswith(start)
        except ValueError as e:
            if read_git(root, "rev-parse", "--is-shallow-repository")[1] == "true":
                raise RangeUnpinned(str(e)) from None
            return False   # the graph answers no node a tip, so no review was pinned from one
    rc, inner = read_git(root, "rev-list", sha + "^@", "--not", tip, "--")
    if rc != 0 or any(commit.startswith(start) for commit in inner.split()):
        raise RangeUnpinned("this node holds no outcome record of %s, and its review starts at %s, past the tip %s that is derived "
                            "here" % (sha[:8], start[:8], tip[:8]))
    return False


def derive_excused_class(facts, verdict):
    """The class of refusal that a report which states no range names, by its `facts` and its `verdict`, '' for any other report: it reads
    `BLOCKED` on one confirmed finding, whose place is `PIN_REF` and that class, as `dispose-with-reason` writes it."""
    found = [row["ref"] or "" for row in facts["rows"] if row["verdict"] == "confirmed"]
    if not test_report_bound(facts) or (facts["range"], verdict, len(found)) != ("none", "BLOCKED", 1) or not found[0].startswith(PIN_REF):
        return ""
    return found[0].removeprefix(PIN_REF)


def test_pin_excused(facts, verdict, sha, root):
    """Whether a report that states no range, by its `facts` and its `verdict`, is the one that `dispose-with-reason` writes of a landing
    this node can pin no range of: `derive_excused_class` reads off it the class the pin of the full `sha`
    refuses with now (DEPL-dShippedRelease-125 S31). Where the pin answers, or refuses with another class, no such report stands. The
    pin is asked last, and `read_pin_range`'s ValueError of a dead one is no answer here either."""
    named = derive_excused_class(facts, verdict)
    if not named:
        return False
    try:
        read_pin_range(sha, root)
    except PinRefused as e:
        return named == e.cls
    return False


def test_pin_answers(sha, root):
    """Whether the pin of the landing of the full `sha` gives a range on this node now. The ValueError and the LookupError of
    `read_pin_range` where it says neither."""
    try:
        return bool(read_pin_range(sha, root))
    except PinRefused:
        return False


def test_report_names_landing(facts, verdict, sha, root):
    """Whether the opening of a review report, by its `facts`, states the range of the landing of the full `sha` and no other: there is
    one, and `test_range_names_landing` finds that it is this landing's, or raises what that raises. One that states none names it only
    where `test_pin_excused` finds so by its `verdict`. A report that is no
    `test_report_bound` one names no landing. RangeUnreadable where its range has an end that is a name: that is no answer on any
    node, and no other landing's range either (DEPL-dShippedRelease-112)."""
    if not test_report_bound(facts):
        return False
    if facts["range"] == "symbolic":
        raise RangeUnreadable("range unreadable")
    if test_pin_excused(facts, verdict, sha, root):
        return True
    return facts["range"] not in FACTS_RANGES and test_range_names_landing(*facts["range"], sha, root)


def write_review_patches(slug, sha, rows, root):
    """One patch request filed for the finding of each row of `rows`, `derive_confirmed_rows`' answer, of the review of the landing
    of `sha` by `slug`; one this node filed already files nothing."""
    for row in rows:
        write_patch_filing(slug, sha, FINDING_TEXT % (sha, row["id"]), root)


def derive_reviews_folder(slug, root):
    """The one folder the review reports of the build `slug` sit in, from the root and ending on a slash."""
    return "%s/builds/%s/reviews/" % (resolve_memory_root(root), slug)


def test_report_path(report, slug, root):
    """Whether `report` spells a path directly under `derive_reviews_folder` that ends in `.md`, the only file of that folder
    `LANDING_RECORDS` lands, from the root with `/` between its parts: none of them empty, `.` or `..`, and no colon, backslash or
    control character in it. What stands at that path is the caller's to read."""
    folder = derive_reviews_folder(slug, root)
    return (report.startswith(folder) and "/" not in report[len(folder):] and report.endswith(".md") and report.isprintable()
            and not {":", "\\"} & set(report) and not {"", ".", ".."} & set(report.split("/")))


# >>> path_key_py -- canonical copy: path_key.py in the gov lib dir (byte-identical; gated)
def derive_path_key(path, msys=True) -> str:
    """A path in one spelling, so two copies of one path compare equal (TOOL-dTotalRecall-53 S24 S33). Forward
    slashes, no trailing slash, the MSYS `/c/` form folded to `c:/` and the drive letter lowercased on every
    platform, as a transcript written on Windows reads the same anywhere; and on Windows, whose paths are
    case-blind, the whole path lowercased, not the drive letter alone. Without `msys` a `/c/` stays what it says, a
    folder of one letter at the root, for a caller whose paths are all of this platform (DEPL-dShippedRelease-144)."""
    s = str(path or "").replace("\\", "/").rstrip("/")
    m = re.match(r"/([A-Za-z])(/|$)", s) if msys else None
    if m:
        s = f"{m.group(1)}:{s[2:]}"
    if re.match(r"[A-Za-z]:", s):
        s = s[0].lower() + s[1:]
    return s.lower() if os.name == "nt" else s
# <<< path_key_py


def derive_review_tree(base_dir, root):
    """The tree a review ran in, `root` where `base_dir` names none: the text of its path, a relative one taken from `root`."""
    said = str(base_dir or root)
    return said if ABSOLUTE_PATH.match(said) else "%s/%s" % (root, said)


def derive_report_path(report, base_dir, root):
    """`report`, the path a review harness returned, as a path from the root of the tree that review ran in, by
    `derive_review_tree`, each `\\` read as `/` and each `.`, `..` and doubled or last slash folded: a relative one as it says, and an
    absolute one with that tree stripped. The two are compared by `derive_path_key`, whole parts at a time and with no regard to case
    behind a drive letter, and what is left keeps the letters it was given. ValueError on one that is not inside that tree, which one
    that climbs out by a `..` is not. It compares text and asks no disk, so a tree under another name, a short 8.3 one or a link among
    them, is outside; `test_report_path` judges what is left (DEPL-dShippedRelease-133, DEPL-dShippedRelease-144 S15 and S28)."""
    def read_parts(path):
        plain = posixpath.normpath(path.replace("\\", "/"))
        key = derive_path_key(plain, msys=os.name == "nt")
        return plain.split("/"), (key.lower() if re.match("[a-z]:", key) else key).split("/")
    tree = derive_review_tree(base_dir, root)
    parts, key = read_parts(report)
    if ABSOLUTE_PATH.match(report):
        base = read_parts(tree)[1]
        parts = parts[len(base) - len(key):] if key[:len(base)] == base and len(key) > len(base) else [".."]
    if parts[0] == "..":
        raise ValueError("report outside %s · %s" % (tree, report))
    return "/".join(parts)


def read_review_bytes(report, base_dir, root):
    """`(bytes, whether this tree lacks them)` of the review record at `report`, a `test_report_path` one: the file `root` holds there, else
    the one of the tree the review ran in, by `derive_review_tree` (DEPL-dShippedRelease-144 S14). FileNotFoundError where neither holds
    one, and FileExistsError where both do and they are not the same bytes, since which of the two the review wrote is not known here."""
    here, there = (pathlib.Path(tree, report) for tree in (
        root, derive_path_key(derive_review_tree(base_dir, root.as_posix()), msys=os.name == "nt") + "/"))
    held, ran = (path.read_bytes() if path.is_file() else None for path in (here, there))
    if held is None and ran is None:
        raise FileNotFoundError(report)
    if held is not None and ran not in (None, held):
        raise FileExistsError(report)
    return (ran, True) if held is None else (held, False)


def run_review_disposal(sha, report, root, base_dir=None):
    """`dispose-landing`: each confirmed finding of the review record `report`, `derive_report_path` of it from `base_dir`, the tree
    the review ran in and `root` where none is named, filed as a patch request of the build that landed `sha`, and only then the
    landing record's `review` set to `disposed`, `derive_report_count` of it and that path from the root -> 0; 2 where the field was not written. A second run files nothing and writes nothing. ValueError on a report that
    does not read or states no verdict, on a path the close would call forged, by `test_report_path`, and where this node cannot
    tell the landing's range, the field as it was. A report whose opening does not state that range, by
    `test_report_names_landing`, files nothing either: what it states is printed, exit 2, the field as it was
    (DEPL-dShippedRelease-110). So does one that is no `test_report_bound` one, asked before its verdict and its table are read, and
    one whose range has an end that is a name, each on a line of its own (DEPL-dShippedRelease-112), one whose table is
    `ShapeDiffers`, both counts on that line (DEPL-dShippedRelease-117), one that is `AppendixMissing`, its verdict on that line
    (DEPL-dShippedRelease-115), one with `FindingsMissing`, which of the two on that line (DEPL-dShippedRelease-136), and one with
    `RowsUnjudged`, how many on that line (DEPL-dShippedRelease-118). One that is not directly in the build's own reviews folder is
    named and never read (DEPL-dShippedRelease-144 S28). No byte is written into the
    report, so the range the close reads there is the review's own (DEPL-dShippedRelease-90). The report is read with each of its line ends as one newline, as git's own output is for the close.
    The rows it files are the ones it counts, from one `read_report_facts`; an install without that reader's kit disposes nothing and says so, exit 2 (DEPL-dShippedRelease-116).
    A report outside `base_dir`, and one neither tree holds, disposes nothing either, each on a line that names it, exit 2. One that
    stands only in the tree the review ran in is copied here as it is, to the same path, once every check above let it by, so the
    records landing of the build takes it, and a filing that raises takes the copy away again; where the two trees hold two files at that
    path nothing is copied or filed, exit 2 (DEPL-dShippedRelease-144 S14)."""
    full = resolve_full_sha(sha, root)
    try:
        report = derive_report_path(report, base_dir, root.as_posix())
    except ValueError as e:
        print("dispose — %s · %s" % (full[:8], e))
        return EXIT_REFUSED
    state, got = read_landing(full, root)
    if state != RECORDED:
        print_landing_state(full, state, got)
        return LANDING_EXITS[state]
    slug = got["builds"].split()[0]
    if not test_report_path(report, slug, root):
        print("dispose — %s · report outside reviews · %s: name a .md file directly under %s by its path from the root" % (
            full[:8], report, derive_reviews_folder(slug, root)))
        return EXIT_REFUSED
    try:
        held, lacked = read_review_bytes(report, base_dir, root)
    except (FileNotFoundError, FileExistsError) as e:
        print("dispose — %s · report %s this tree · %s" % (full[:8], "differs in" if isinstance(e, FileExistsError) else "not in", report))
        return EXIT_REFUSED
    except OSError as e:
        raise ValueError("the report %s disposes nothing: %s" % (report, e)) from None
    try:
        text = held.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
        facts = read_report_facts(text, root)
        if not test_report_bound(facts):
            print("dispose — %s · report carries no diff-review binding" % full[:8])
            return EXIT_REFUSED
        rows = parse_confirmed_findings(text, facts)
        named = test_report_names_landing(facts, read_report_verdict(text), full, root)
    except LookupError:
        print("dispose — %s · %s" % (full[:8], NO_REVIEW_KIT))
        return EXIT_REFUSED
    except RangeUnreadable as e:
        print("dispose — %s · %s · symbolic end" % (full[:8], e))
        return EXIT_REFUSED
    except (ShapeDiffers, AppendixMissing, FindingsMissing, RowsUnjudged) as e:
        print("dispose — %s · %s" % (full[:8], e))
        return EXIT_REFUSED
    except ValueError as e:
        raise ValueError("the report %s disposes nothing: %s" % (report, e)) from None
    if not named:
        stated = facts["range"]
        print("dispose — %s · report states %s" % (full[:8], stated if stated in FACTS_RANGES else "...".join(end[:8] for end in stated)))
        return EXIT_REFUSED

    def write_disposal():
        """Each finding filed, then the field set -> the verb's exit."""
        write_review_patches(slug, full, rows, root)
        value = "disposed · %d finding(s) · %s" % (derive_report_count(facts, read_report_verdict(text)), report)
        if write_core_fields(full, {"review": value}, got, root):
            return EXIT_REFUSED
        set_waits_closed(slug, full, root, REVIEW_WAIT)   # whatever the field read before: an earlier run may have been cut short here
        print("dispose — %s · %s" % (full[:8], value))
        return 0
    if not lacked:
        return write_disposal()
    from policy_edit import write_guarded
    print("dispose — %s · copied from the tree the review ran in · %s" % (full[:8], report))
    return write_guarded(root / report, lambda path: path.write_bytes(held), write_disposal)


def read_disposed_findings(sha, root):
    """The ids of the confirmed findings of the landing of `sha`, off the report that its record says disposed its review. The report is
    the one the default branch holds, and where no landing has carried it there yet the file in `root`, which the disposal left there.
    ValueError on a review not disposed, on a report that neither holds, and on one the close would refuse: another count than the field
    states, or another landing's range."""
    full = resolve_full_sha(sha, root)
    state, got = read_landing(full, root)
    if state != RECORDED:
        raise ValueError(render_landing_unread(state, got))
    slug, passed = got["builds"].split()[0], REVIEW_PASSES.fullmatch(got["review"])
    if not (passed and passed["report"] and test_report_path(passed["report"], slug, root)):
        raise ValueError("the review of %s is not disposed by a report: it reads %s" % (full[:8], got["review"]))
    held, here = read_landing_report(slug, got["review"], root), pathlib.Path(root, passed["report"])
    if held is None and not here.is_file():
        raise ValueError("the report %s is neither on the default branch nor here" % passed["report"])
    text = held[2] if held else here.read_text(encoding="utf-8")
    facts = read_report_facts(text, root)
    rows = parse_confirmed_findings(text, facts)
    if len(rows) != int(passed["count"]) or not test_report_names_landing(facts, read_report_verdict(text), full, root):
        raise ValueError("the report %s is not the one the landing of %s was disposed by" % (passed["report"], full[:8]))
    return [row["id"] for row in rows]


def check_confirmed_finding(sha, finding, root):
    """`confirmed-finding`, which the runtime kit's intake asks before a request that names `finding` is ratified: whether it is one of
    `read_disposed_findings`, with no regard to case, as a request's key has none -> 0 it is, 1 it is not, one line said."""
    held = read_disposed_findings(sha, root)
    known = finding.casefold() in [one.casefold() for one in held]
    print("finding — %s · %s · %s" % (sha[:8], finding, "confirmed" if known else "none of the %d confirmed" % len(held)))
    return 0 if known else 1


def read_harness_return(path):
    """The return of one run of the review harness, off the JSON file at `path`, a byte order mark let by. ValueError where the file
    does not read or parse, or holds anything but one object."""
    try:
        got = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as e:
        raise ValueError("the return %s does not read: %s" % (path, e)) from None
    if not isinstance(got, dict):
        raise ValueError("the return %s holds no object" % path)
    return got


def test_no_count(said):
    """Whether `said`, a value of a return, is the number 0: a false is none, nor is a 0.0, which the harness never writes."""
    return type(said) is int and said == 0


def derive_unclean_key(harness_return):
    """The first key of `CLEAN_RETURN` that `harness_return` lacks or that says something else there, None for a return which says
    that a review of a diff ran to its end, left no finding confirmed or unjudged, and wrote no report. Whose range its `key` names is
    not asked here: `write_clean_record` compares it with the landing's."""
    return next((key for key, test in CLEAN_RETURN if not test(harness_return.get(key, NOT_RETURNED))), None)


def derive_deferred_agents(harness_return):
    """What the review that `harness_return` tells of did not do, on one line: the agents its `pending` names, `-` where it names
    none. None for a return that is no deferral: its `exit` is not `REVIEW_DEFERRED`, or it holds a report or does not say that
    there is none, so the key that `derive_unclean_key` names first refuses it (DEPL-dShippedRelease-114)."""
    if derive_unclean_key(harness_return) != "exit" or harness_return.get("exit") != REVIEW_DEFERRED:
        return None
    pending = harness_return.get("pending")
    return ", ".join(" ".join(str(agent).split()) for agent in pending) if isinstance(pending, list) and pending else "-"


def render_landing_record(units, base, sha, round, verdict, title, body):
    """The record of a review of the landing of `units`, `base` to `sha`, that no review harness wrote: the opening in the order that
    harness orders it of a report's writer, the binding line, the cause line, the title, the range line with its `round` and the
    heading that states `verdict`, then `body`. With `base` None it states no range (DEPL-dShippedRelease-130). The one place of this
    file that writes a report's opening."""
    return "\n".join([
        "**Serves:** diff-review " + " ".join(units), "**Caused-by:** " + units[0], "# " + title,
        *(["**%s:** `%s...%s`. **ROUND %d.**" % (LANDING_RANGE_LABEL, base[:8], sha[:8], round)] if base else []),
        "## Verdict: " + verdict, body]) + "\n"


def render_clean_record(units, base, sha, harness_return):
    """The record of the review of `base` to `sha`, the landing of `units`, that `harness_return` tells of, by
    `render_landing_record`: the return's `note`, one of `CLEAN_NOTES`, and its `appendix` where it holds one."""
    return render_landing_record(
        units, base, sha, harness_return["round"], "CLEAN", "Landing review of %s — no report returned" % sha[:8], "\n".join([
            "The harness returned no report: %s." % harness_return["note"],
            *(["", harness_return["appendix"].strip("\n")] if harness_return["appendix"].strip() else [])]))


def read_undisposed_landing(say, sha, root):
    """`(fields, None)` of the landing record of the full `sha` where its review is not disposed yet, else `(None, the exit)`, the one
    line of it printed: what stands, under the verb `say`, exit 0, or the state of a record that did not read. The wait on a review that is
    disposed is closed here too, since the disposal which owed that may have been cut short after it set the field."""
    state, got = read_landing(sha, root)
    if state != RECORDED:
        print_landing_state(sha, state, got)
        return None, LANDING_EXITS[state]
    passed = REVIEW_PASSES.fullmatch(got["review"])
    if passed and passed["report"]:
        set_waits_closed(got["builds"].split()[0], sha, root, REVIEW_WAIT)
        print("%s — %s · %s" % (say, sha[:8], got["review"]))
        return None, 0
    return got, None


def read_landing_units(sha, got):
    """The unit ids of `got`, the landing record of the full `sha`, for the opening of a review's record. ValueError where it names
    none, or anything else."""
    from position import UNIT_ID
    units = got["units"].split()
    if not units or not all(UNIT_ID.fullmatch(unit) for unit in units):
        raise ValueError("the landing record of %s names no unit a review could serve: its units read %r" % (sha[:8], got["units"]))
    return units


def read_landing_records(sha, root):
    """Each record of a review of the landing of the full `sha` that `write_landing_report` left in `root`, whatever its date and its
    build, as `(path from the root, its text)`, in the order of their paths."""
    folder = derive_reviews_folder("*", root)
    return [(path.relative_to(root).as_posix(), path.read_text(encoding="utf-8")) for path in sorted(root.glob("%s*-landing-%s.md" % (
        folder, sha[:8])))]


def write_landing_report(say, sha, got, text, root):
    """`text`, the record of a review of the landing of the full `sha` that `got` is the landing record of, put in the reviews folder
    of the build that landed it, its path printed under the verb `say`, and then disposed as any report is -> `run_review_disposal`'s
    exit. It is written once, through a temporary file and a rename: a record of this landing that a run cut short left there and
    that says the same is the one disposed, whatever its date. ValueError, nothing written, where one there says something else, where
    more than one is there, each named, since which of them stands is a person's to say (DEPL-dShippedRelease-144 S10 and S27), where
    the landing record steers the path out of its build's reviews folder, and where the disposal raises, which takes a record written
    here away again and no other. So does a disposal that answers no 0, but where the landing's `review` names that record by then, or
    nobody can read whether it does: a field whose write was answered too late would be left pointing at no file."""
    from policy_edit import write_guarded
    folder = derive_reviews_folder(got["builds"].split()[0], root)
    stood = read_landing_records(sha, root)
    if len(stood) > 1:
        raise ValueError("%s are %d records of this landing, and one is all it has: keep the one that stands" % (
            " and ".join(path for path, _said in stood), len(stood)))
    if stood and stood[0][1] != text:
        raise ValueError("%s is a record of this landing already and says something else, so it is not written over" % stood[0][0])
    report = stood[0][0] if stood else "%s%s-review-%s-landing-%s.md" % (
        folder, time.strftime("%Y-%m-%d", time.gmtime()), read_landing_units(sha, got)[0], sha[:8])
    if not test_report_path(report, got["builds"].split()[0], root):
        raise ValueError("the landing record names a path outside the reviews of a build, so nothing is written: %s" % report)
    print("%s — %s · %s" % (say, sha[:8], report))
    if stood:
        return run_review_disposal(sha, report, root)

    def write_disposed():
        code = run_review_disposal(sha, report, root)
        if code != 0:
            state, now = read_landing(sha, root)
            if state != DEAD and not (state == RECORDED and now["review"].endswith(" · " + report)):
                raise RecordUndisposed(code)
        return code
    try:
        return write_guarded(root / report, text, write_disposed)
    except RecordUndisposed as e:
        return e.code


def write_clean_record(sha, harness_return, root):
    """`record-clean` (DEPL-dShippedRelease-113): the report of a review of the landing of `sha` that found nothing, which the harness
    returns and does not write, written and disposed by `write_landing_report` -> its exit. 2 with the key named and nothing written
    where `harness_return` is no `CLEAN_RETURN`, and 0 with what stands printed and nothing written where the landing's review is
    disposed already. 3 with the agents that never came back printed, nothing written and the field as it was, where the review deferred
    (DEPL-dShippedRelease-114). 2 and nothing written, too, by the key `key`, where that one names another round than `round` or a
    range that is not this landing's by `test_range_names_landing`, so the clean return of an earlier landing is refused
    (DEPL-dShippedRelease-142), and where this node has no answer to that: `pin refused` where there is no tip here to compare
    with, `unpinned` where the review may have run from the tip that only the node which landed it holds, and `NO_REVIEW_KIT` where
    this install has no kit that pins one (DEPL-dShippedRelease-138 S17). The range in the record is
    the one the `key` names, so the close's term `landing` reads what the review ran over. ValueError, nothing written, where the
    landing record names no unit, where the pin's own read is dead, and where `write_landing_report` raises it.
    WHAT IT DOES NOT CHECK: that the harness wrote the return, whose `key` is no signature, and which round of this landing's
    review it is of: each ran over the same commits."""
    say, full = "record-clean", resolve_full_sha(sha, root)
    key, deferred = derive_unclean_key(harness_return), derive_deferred_agents(harness_return)
    if key and deferred is None:
        print("%s — %s · not a clean return · %s" % (say, full[:8], key))
        return EXIT_REFUSED
    got, ended = read_undisposed_landing(say, full, root)
    if got is None:
        return ended
    if deferred is not None:
        print("landing review — %s · %s · %s" % (full[:8], REVIEW_DEFERRED, deferred))
        return EXITS["awaiting"]
    units = read_landing_units(full, got)
    round, start, end = REVIEW_KEY.match(harness_return["key"]).groups()
    try:
        why = None if round == str(harness_return["round"]) and test_range_names_landing(start, end, full, root) else (
            "not a clean return · key")
    except LookupError:
        why = NO_REVIEW_KIT
    except RangeUnpinned as e:
        why = "%s · %s" % ("pin refused" if isinstance(e, PinRefused) else "unpinned", e)
    if why:
        print("%s — %s · %s" % (say, full[:8], why))
        return EXIT_REFUSED
    return write_landing_report(say, full, got, render_clean_record(units, start, full, harness_return), root)


def render_cell(text):
    """`text` as one cell of a table, as the review harness folds one: each run of `CELL_BREAKS` a space, each bar escaped, so no text
    makes a second row, a second cell or a line of its own."""
    return CELL_BREAKS.sub(" ", text).replace("|", "\\|")


def write_reason_record(sha, reason, ref, root, base):
    """The report of a review of the landing of the full `sha` that nobody could finish, written and disposed by
    `write_landing_report` -> its exit (DEPL-dShippedRelease-130): it blocks on one confirmed finding, which holds `reason` and is of
    `ref`. `base` is where the range starts, None where the caller could tell none, and no pin is read here. That report states no
    range, so `test_report_names_landing` is asked of it first: where it admits none without one, nothing is written, exit 2. 0 and
    the state's exit as `read_undisposed_landing` answers them, which is read here since the record's units are.
    WHAT IT DOES NOT CHECK: who gave the reason, or that it is true."""
    say = "dispose-with-reason"
    got, ended = read_undisposed_landing(say, sha, root)
    if got is None:
        return ended
    text = render_landing_record(
        read_landing_units(sha, got), base, sha, 1, "BLOCKED", "Landing review of %s — disposed with a reason" % sha[:8], "\n".join([
            "The owner disposed this landing's review with the reason below.", "", "## Appendix — every finding", "",
            "| %s |" % " | ".join(REASON_COLUMNS), "|%s" % ("---|" * len(REASON_COLUMNS)),
            "| %s |" % " | ".join(render_cell(cell) for cell in ("1", "owner", ref, "confirmed", reason.strip()))]))
    if base is None and not test_report_names_landing(read_report_facts(text, root), read_report_verdict(text), sha, root):
        print("%s — %s · no report without a range disposes this landing" % (say, sha[:8]))
        return EXIT_REFUSED
    return write_landing_report(say, sha, got, text, root)


def scan_sites(node, read_tails, owner="the module"):
    """Where a module holds something, in order: `read_tails` is asked of `node` and of each node under it, and answers None to be asked of
    the ones below, or a tail for each find there, which follows the name of the function or the class it stands in, `owner` outside of
    any."""
    owner = getattr(node, "name", owner) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) else owner
    tails = read_tails(node)
    if tails is not None:
        return [owner + tail for tail in tails]
    return [site for child in ast.iter_child_nodes(node) for site in scan_sites(child, read_tails, owner)]


def read_node_texts(node):
    """Each text that a literal in or under `node` holds, the widest first."""
    return [part.value for part in ast.walk(node) if isinstance(part, ast.Constant) and isinstance(part.value, str)]


def read_text_sites(tree, text):
    """`scan_sites` of each literal of `tree` that holds `text`, ` compares it` behind the name where it stands in a comparison."""
    def read_tails(node):
        if isinstance(node, ast.Compare):
            return [" compares it" for said in read_node_texts(node) if text in said]
        return [""] if isinstance(node, ast.Constant) and isinstance(node.value, str) and text in node.value else None
    return scan_sites(tree, read_tails)


def check_opening_sites(source):
    """`(held, why)`: whether the module `source` leaves the opening of a review's record to `render_landing_record`: the label of its range
    is spelled once, by the constant `LANDING_RANGE_LABEL`, which that function alone reads, so no reader of a report goes by it; the
    binding line is spelled there alone; and the clean record is rendered through it (DEPL-dShippedRelease-138 S1 to S3 and S47). A text
    that is not found where it is looked for is a miss too.
    WHAT IT DOES NOT CHECK: any other module, and a text put together at run time."""
    tree, writer, clean = ast.parse(source), render_landing_record.__name__, render_clean_record.__name__
    label = next((said for top in tree.body if isinstance(top, ast.Assign) and getattr(top.targets[0], "id", "") == "LANDING_RANGE_LABEL"
                  for said in read_node_texts(top)), None)
    binding = next((said.split(" ")[0] for top in tree.body if getattr(top, "name", "") == writer for said in read_node_texts(top)
                    if said.startswith("**")), None)

    def read_name_sites(name):
        """`scan_sites` of each read of `name` in `tree`, but for one that asks its own name, as the constants above do."""
        return scan_sites(tree, lambda node: [""] if isinstance(node, ast.Name) and node.id == name and isinstance(
            node.ctx, ast.Load) else [] if isinstance(node, ast.Attribute) and node.attr == "__name__" else None)
    for what, sites, want in (
            ("the label", label and read_text_sites(tree, label), ["the module"]), ("its constant", read_name_sites("LANDING_RANGE_LABEL"), [writer]),
            ("the binding line", binding and read_text_sites(tree, binding), [writer]),
            ("the opening", read_name_sites(writer), [clean, write_reason_record.__name__]), (clean, read_name_sites(clean), [write_clean_record.__name__])):
        if sites != want:
            return False, "%s is in %s, not in %s" % (what, ", ".join(sites or ()) or "nothing", " and ".join(want))
    return True, "the opening is spelled in %s" % writer


def read_table_sites(source):
    """`(heading, sites)` of the module `source`: the heading of a report's table of findings, as `write_reason_record` there spells it,
    '' where it spells none, and each place that spells it, in order: the function or the class it is in, `the module` outside of
    any, and `<name> compares it` where it stands in a comparison."""
    tree = ast.parse(source)
    said = [text for top in tree.body if getattr(top, "name", None) == write_reason_record.__name__ for text in read_node_texts(top)]
    heading = next((line for text in said for line in text.splitlines() if line.startswith("## ")), "")
    return heading, read_text_sites(tree, heading.strip("# ")) if heading else []


def check_table_sites(source):
    """`(held, why)`: whether the module `source` spells the heading of a report's table of findings in `write_reason_record` alone, once
    and in no comparison, by `read_table_sites`, so that nothing in it reads that table beside the review harness kit's parser
    (DEPL-dShippedRelease-130 S4). A module whose writer spells no heading is a miss: nothing was looked for.
    WHAT IT DOES NOT CHECK: any other module, a heading put together at run time, and a reader that goes by the table's columns."""
    heading, sites = read_table_sites(source)
    return sites == [write_reason_record.__name__], ("%s is spelled in %s" % (heading, ", ".join(sites)) if heading else
                                                     "%s spells no heading" % write_reason_record.__name__)


#: The git reads whose empty answer says something, and each function that drops the exit of one with why a failed one does no harm
#: there: the ones that were looked at. The last five are plants' own, over a repository the plant made.
GIT_READS = ("diff", "log", "status", "for-each-ref")
GIT_READS_REVIEWED = {
    "read_unposted": "a notice that did not read is built again, and the driver builds none that the mailbox holds",
    "read_patch_green": "a claim that did not read settles no red, and the close is asked again",
    "write_core_wait": "no line at all is refused there",
    "read_close_commit": "the driver asks once more, ahead of the transition it writes",
    **dict.fromkeys(("read_holder", "check_queue_answer", "check_spec_rule", "check_queue_out", "check_owner_leave"), "a plant's own")}


def check_git_reads(source):
    """`(held, why)`: whether the module `source` drops the exit of a git read of `GIT_READS`, `read_git(...)[1]`, in the functions of
    `GIT_READS_REVIEWED` alone and in each of them, so a new one goes through `read_git_answer` or is looked at, and a name that drops
    none any more is taken off (DEPL-dShippedRelease-144).
    WHAT IT DOES NOT CHECK: any other module, an exit that is given a name and never tested, and a verb that is no literal."""
    def read_tails(node):
        if not (isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Constant) and node.slice.value == 1 and isinstance(
                node.value, ast.Call) and getattr(node.value.func, "id", "") == read_git.__name__):
            return None
        verb = getattr(node.value.args[1], "value", "")
        return [" · " + verb] if verb in GIT_READS else None
    sites = scan_sites(ast.parse(source), read_tails)
    found = {site.partition(" · ")[0] for site in sites}
    new, gone = [site for site in sites if site.partition(" · ")[0] not in GIT_READS_REVIEWED], sorted(set(GIT_READS_REVIEWED) - found)
    if new or gone:
        return False, " · ".join([*(["a failed read is taken for an empty answer in " + ", ".join(new)] if new else []),
                                  *(["none is dropped any more in " + ", ".join(gone)] if gone else [])])
    return True, "%d read(s) drop their exit, each in a function that was looked at" % len(sites)


def run_reason_disposal(sha, reason, root):
    """`dispose-with-reason` (DEPL-dShippedRelease-130): the review of the landing of `sha` ended by a person's `reason`, for one whose
    agents never came back or that nobody can run -> `write_reason_record`'s exit. A review disposed already is printed and stays, exit
    0, ahead of any read of its range. Where this node cannot tell that range, why is printed and the report states none, its finding
    placed at the class of that refusal, by which `test_pin_excused` lets it stand. ValueError,
    nothing written, on a reason that is blank or reads `-`, the harness's word for an empty cell, and where the pin does not answer."""
    if reason.strip() in ("", "-"):
        raise ValueError("the reason is empty, and it is all that the record says")
    full = resolve_full_sha(sha, root)
    got, ended = read_undisposed_landing("dispose-with-reason", full, root)
    if got is None:
        return ended
    try:
        base, ref = read_pin_range(full, root)[0], "landing:" + full[:8]
    except PinRefused as e:
        base, ref = None, PIN_REF + e.cls
        print("dispose-with-reason — %s · no range · %s" % (full[:8], e))
    except LookupError:   # nor could that kit read the record
        print("dispose-with-reason — %s · %s" % (full[:8], NO_REVIEW_KIT))
        return EXIT_REFUSED
    return write_reason_record(full, reason, ref, root, base)


# ------------------------------------------------------------------------------------------ the close
def read_lease_epoch(slug, root):
    """The epoch of the build lease of `slug` as the remote holds it now, whoever holds it, None where the remote holds none: the
    sixth field of the one line of the driver's `--lease status`. ValueError where that read is dead: its exit, any other line,
    leases off among them, or an epoch that is no positive integer, since the driver prints a malformed record's as it stands."""
    rc, said = run_queue_driver(root, READ_LEASE_SH, slug)
    row = said[-1].split("\t")
    if rc == 0 and said[-1].startswith("lease — none · "):
        return None
    if rc != 0 or len(row) != 6 or not EPOCH.fullmatch(row[5]):
        raise ValueError("the build lease of %s does not read, exit %d: %s" % (slug, rc, " ".join(row)))
    return int(row[5])


def check_handed_over(slug, sha, root):
    """What the landing of `sha`, which carries units forward, says of its hand-over -> None where it says none, so that the leases
    themselves are the answer; else `(held, why)`. Its `handover-epoch` is a claim any push grant can write, so it stands only where it
    is no earlier than `record-epoch`, the lease is at no epoch below it, and the lease's own history hands this landing over at it:
    then the leases and the mail there now are the next run's (DEPL-dShippedRelease-95 S3). Any other value is `forged`, and a read
    that failed is a dead probe (DEPL-dShippedRelease-123 S5).
    WHAT IT DOES NOT CHECK: who wrote the lease's history, which a push grant can write too, in the open."""
    state, got = read_landing(sha, root)
    if state != RECORDED:
        return False, render_landing_unread(state, got)
    handed, bound = got[CLOSER_FIELD], got["record-epoch"]
    if handed == LANDING_UNSET[CLOSER_FIELD]:
        return None
    if not EPOCH.fullmatch(handed):
        return False, render_forged_epoch("%s is no epoch" % handed[:40])
    if bound != EPOCH_NONE and not (EPOCH.fullmatch(bound) and int(bound) <= int(handed)):
        return False, render_forged_epoch("%s is below record-epoch %s" % (handed, bound[:40]))
    try:
        epoch = read_lease_epoch(slug, root)
        named = read_handover_epoch(slug, sha, root)
    except (ValueError, LookupError) as e:
        return False, "%s · %s" % (DEAD, e)
    if epoch is None or epoch < int(handed):
        return False, render_forged_epoch("%s is above the lease's epoch %s" % (handed, epoch or EPOCH_NONE))
    if named != int(handed):
        return False, render_forged_epoch("the lease's history hands %s over at %s, not at %s" % (
            sha[:8], "epoch %d" % named if named else "no epoch", handed))
    why = "carried · epoch %d ≥ %s" % (epoch, handed)
    print("check_unleased — %s" % why)
    return True, why


def render_forged_epoch(why):
    """Why `check_unleased` holds on a hand-over the landing record states and nothing bears out."""
    return "forged · %s · %s" % (CLOSER_FIELD, why)


def check_unleased(slug, sha, root):
    """`(held, why)`: whether the build is over on the remote as far as the landing of `sha` goes. One that carried units forward
    is where its record says at which epoch it handed the build lease over, by `check_handed_over`. Any other is where its build
    lease is terminal, no unit lease is held, and its mailbox is closed; a build with no lease at all is not. A unit lease that
    reads `released` under a terminal build lease is nobody's, and nothing would end it, so it holds nothing
    (DEPL-dShippedRelease-161). An owner item keeps no mailbox open: the sweep raises one about a build whose leases are gone, and
    no lease is left to prune it under."""
    carried = test_carry_forward_landing(slug, sha, root)
    handed = check_handed_over(slug, sha, root) if carried else None
    if handed is not None:
        return handed
    rows = {name: word for name, word in read_build_leases(root).items() if name == slug or name.startswith(slug + "/unit/")}
    live = ["%s %s" % (name, word) for name, word in sorted(rows.items()) if word != LEASE_OVER and (
        name == slug or word != LEASE_HANDED)] or ([] if slug in rows else ["no build lease"])
    if live:
        return False, ", ".join(live) + (" · its landing says no hand-over: run --deploy unlease %s %s" % (slug, sha[:8]) if carried
                                         else "")
    rc, out = run_remote_git(root, READ_BOUND_S, "ls-remote", "--", resolve_remote(root)[0], "refs/gov/mail/%s/*" % slug)
    if rc != 0:
        raise ValueError("the mail refs of %s do not read, git ls-remote exited %d" % (slug, rc))
    refs = {ln.partition("\t")[2].strip() for ln in out.splitlines() if ln.strip()}
    if refs:
        from loop_transition import read_mail_rows
        rows, _unarmed = read_mail_rows(root, slug, sent=True)
        asked = {r["ref"] for r in rows} - {r["ref"] for r in rows if not r["subject"].startswith("owner item ")}
        refs -= asked
    return not refs, "%d mail ref(s) not closed" % len(refs) if refs else "unleased"


def check_released(slug, sha, root):
    """`(held, why)`: whether the `closes` value the landing recorded lets the build close now. One that waits for a release
    lets it by once the hold's chain ends on a verified release or on the owner's word to close without one, or where
    `derive_release_gap` says that no release can come and the policy lets that pass. It reads the chain and raises nothing:
    `run_release_step` is what moves a hold on (DEPL-dShippedRelease-5 S7)."""
    state, got = read_landing(sha, root)
    if state != RECORDED:
        return False, render_landing_unread(state, got)
    closes = got["closes"]
    if closes != AFTER_RELEASE:
        return closes in CLOSES_AT_LANDING, closes
    answers = read_hold_answers(slug, sha, root)
    if answers and answers[-1]["answer"] in HOLD_ENDS:
        return True, answers[-1]["answer"]
    try:
        gap = derive_release_gap(root)
    except ValueError as e:
        return False, str(e)
    return bool(gap), gap or (PARKED_WORDS if answers and answers[-1]["answer"] == PARKED else closes)


def check_core_settled(sha, root):
    """`(held, why)`: `read_core_settlement`'s answer on the landed commit's full bar, no rule added."""
    return read_core_settlement(sha, root)


def read_landing_report(slug, value, root, rev=None):
    """`(count, path, text)` of the report the `disposed` field `value` names: the count it states, the path, a `test_report_path`
    of the build `slug`, and the file there in the commit `rev`, which is the tip the remote advertises now where none is given.
    None where `value` does not parse, names any other path, or that commit holds no file at it (DEPL-dShippedRelease-83).
    ValueError where the tip does not read: no answer, so not a forgery."""
    passed = REVIEW_PASSES.fullmatch(value)
    if not (passed and passed["report"] and test_report_path(passed["report"], slug, root)):
        return None
    if rev is None:
        rev, why = read_advertised_tip(root)
        if not rev:
            raise ValueError("%s · the advertised tip is unread: %s" % (DEAD, why))
    rc, text = read_git(root, "cat-file", "blob", "%s:%s" % (rev, passed["report"]))
    return (int(passed["count"]), passed["report"], text) if rc == 0 else None


def check_review_field(slug, sha, value, root, rev=None):
    """'' where `value`, the `review` field of the landing of the full `sha` by `slug`, stands by what no writer of the field
    controls, else `forged`, and for a `disposed` one `forged · <term>`, the first term that fails (DEPL-dShippedRelease-73).
    `not-placed` stands where `read_review_cause` places no review of that landing. `disposed` stands where each term does, in this
    order: `path`, `read_landing_report` finds its report in the commit `rev` (DEPL-dShippedRelease-83); `verdict`, the one
    `read_report_verdict` finds in it is `test_verdict_borne_out` by the count stated (DEPL-dShippedRelease-84); `count`, that one
    is the report's `derive_report_count`, which a table nobody can count by has none of (DEPL-dShippedRelease-85), nor one that the
    harness's own line counts otherwise (DEPL-dShippedRelease-117), nor a report whose verdict or whose line says that it lost its
    table (DEPL-dShippedRelease-115), nor one whose table has no row, or no confirmed one beside another verdict than CLEAN
    (DEPL-dShippedRelease-136), nor one with a finding nobody judged (DEPL-dShippedRelease-118); `landing`, it is
    a diff's review and its opening states the range of this landing, by `test_report_names_landing` (DEPL-dShippedRelease-90). Where
    this node cannot tell that range the answer is `unpinned` and why, `pin refused`, a class and why where nothing here pins one
    (DEPL-dShippedRelease-125 S30), and `range unreadable` where the report's own has an end that is
    a name (DEPL-dShippedRelease-112): neither is a pass or a forgery. Nor is `PIN_ANSWERS`, for the report of a landing that had no
    range when a person disposed it, where the pin gives one now: that landing can be reviewed (DEPL-dShippedRelease-144 S30). It is `NO_REVIEW_KIT` where this install has no
    reader of the report (DEPL-dShippedRelease-116). Any other value is forged. ValueError where the placement, the advertised tip,
    that reader or the pin does not answer: no answer either."""
    if value.partition(" · ")[0] != "disposed":
        passed = REVIEW_PASSES.fullmatch(value)
        return "" if passed and read_review_cause(slug, sha, root) is None else "forged"
    report = read_landing_report(slug, value, root, rev)
    if report is None:
        return "forged · path"
    count, _path, text = report
    verdict = read_report_verdict(text)
    if not test_verdict_borne_out(verdict, count):
        return "forged · verdict"
    try:
        facts = read_report_facts(text, root)
    except LookupError:   # what this install holds says nothing of who wrote the field
        return NO_REVIEW_KIT
    try:
        listed = derive_report_count(facts, verdict)
    except ValueError:   # `dispose-landing` refuses that report, so it never wrote this field
        listed = None
    if listed != count:
        return "forged · count"
    try:
        if test_report_names_landing(facts, verdict, sha, root):
            return ""
        return PIN_ANSWERS if derive_excused_class(facts, verdict) and test_pin_answers(sha, root) else "forged · landing"
    except LookupError:
        return NO_REVIEW_KIT
    except PinRefused as e:
        return "pin refused · %s" % e
    except RangeUnpinned as e:
        return "unpinned · %s" % e
    except RangeUnreadable as e:
        return str(e)


def check_landing_review(slug, sha, root, rev=None):
    """`(held, why)`: whether the `review` field of the landing record lets the build close (DEPL-dShippedRelease-14 S2): a review
    disposed does, and so does one the policy placed nowhere, on a line that says nobody reviewed the landing, so that this
    pass never reads as a clean review. Each does only where `check_review_field` finds it stands, a report read in the commit
    `rev`. `pending` holds, and `unfired`, each named, any other value by that function's answer, and a record
    that does not read."""
    state, got = read_landing(sha, root)
    if state != RECORDED:
        return False, render_landing_unread(state, got)
    value = got.get("review", "")
    if value in (LANDING_UNSET["review"], REVIEW_FIRED):
        return False, value
    why = check_review_field(slug, sha, value, root, rev)
    if why:
        return False, why
    policy = REVIEW_PASSES.fullmatch(value)["policy"]
    if policy:
        print("landing review — %s · not placed · %s" % (sha[:8], policy))
    return True, value


def check_close_due(slug, sha, root, rev=None):
    """None where the build may close as far as its landing goes, else `(the term, why)`: the terms of `run_deploy_close`
    after the leases, which the records landing asks while the lease is still live. `rev` is the commit the review's report is
    read in, the advertised tip where none is given: the landing that brings the report names its own HEAD, since no tip holds
    the report before that landing is pushed."""
    for name, check in (("check_released", check_released), ("check_core_settled", lambda _slug, *landing: check_core_settled(*landing)),
                        ("check_landing_review", lambda *landing: check_landing_review(*landing, rev))):
        held, why = check(slug, sha, root)
        if not held:
            return name, why
    return None


def write_core_wait(slug, sha, root):
    """The wait of a close held on a filed red, declared on every core verdict, since the patch's lands at a commit nobody
    can name yet -> one line. Its clock runs from the landing record's first commit, so a wake that settled nothing never
    restarts it; past it one owner item is raised and no wait is declared over that raise."""
    born = read_git(root, "log", "--reverse", "--format=%ct", "%s/%s" % (LANDING_CACHE, sha), "--")[1].split()
    if not born:
        raise ValueError("the landing record of %s is not here, so its wait has no start" % sha[:8])
    left = max(0.0, float(read_policy_value("flow.wait-ceiling", root)) * 3600 - (time.time() - int(born[0])))
    if not left:
        _rc, said = run_runtime_verb(root, "waits.py", "show", slug)
        mine = next((ln for ln in said if " %s · %s · " % (CORE_WAIT, sha) in ln), "")
        if mine.endswith(" · raised"):
            return "the owner holds it: %s" % mine
    return write_deploy_wait(CORE_WAIT, sha, slug, "refs/gov/%s/" % CORE_NS, left / 3600, root)


def read_close_commit(slug, sha, rev, root):
    """The commit reachable from `rev` that recorded the close of `slug` over the landing of `sha`, else None: by its
    trailer, or, where `transitions.record` writes none, by its record in the build folder."""
    found = read_git(root, "log", "-1", "--format=%H", "--fixed-strings",
                     "--grep= · build=%s · item=%s · sha=%s" % (slug, CLOSE_ITEM, sha[:8]), rev, "--")[1]
    if found:
        return found
    glob = ":(top,glob)%s/builds/%s/build/*-transition-*.md" % (resolve_memory_root(root), slug)
    paths = read_git(root, "grep", "-lF", "--all-match", "-e", "**Item:** %s" % CLOSE_ITEM, "--or", "-e",
                     "**Sha:** %s" % sha[:8], rev, "--", glob)[1].splitlines()
    return read_git(root, "log", "-1", "--format=%H", rev, "--", paths[0].partition(":")[2])[1] if paths else None


def read_foreign_commit(slug, tip, root):
    """The newest non-merge commit HEAD holds past `tip` that changes a path outside the build folder of `slug`, a rename
    out of another folder among them, else ''. ValueError where the range does not read, which is no ''."""
    return next((c["sha"][:8] for c in read_records_commits(slug, root, "%s..HEAD" % tip) if not c["own"]), "")


def check_records_tree(slug, sha, root):
    """None where a commit of the records of `slug` can be made in `root` and landed, else why not: the branch checked out
    is a run branch holding the landed `sha`, the tree is clean save the `LANDING_RECORDS` about to be committed, and what the
    branch holds beyond the default branch is `slug`'s build folder alone, so no other work rides a records landing. `GitUnread` where
    git does not say what the tree holds, which is no clean tree."""
    branch = read_git(root, "symbolic-ref", "--short", "HEAD")[1]
    if not branch or branch == resolve_remote(root)[1]:
        return "%s: check out a run branch that holds %s" % (
            "HEAD is detached" if not branch else "%s is the default branch" % branch, sha[:8])
    if read_git(root, "merge-base", "--is-ancestor", sha, "HEAD")[0] != 0:
        return "the branch %s does not hold %s" % (branch, sha[:8])
    folder = "%s/builds/%s" % (resolve_memory_root(root), slug)
    dirt = read_git_answer(root, "status", "--porcelain", "--untracked-files=all", "--", ":(top)", *(
        ":(top,exclude,glob)%s/%s" % (folder, part) for part in LANDING_RECORDS))
    if dirt:
        return "the tree is not clean: %s" % " ".join(dirt.splitlines()[0].split())
    tip, why = read_advertised_tip(root)
    if not tip:
        raise ValueError("the advertised tip is unread: %s" % why)
    other = read_foreign_commit(slug, tip, root)
    return "%s changes a path outside %s/, and a records landing carries no other work" % (other, folder) if other else None


def print_standing_close(slug, sha, rev, root):
    """Whether `rev` holds the transition that closed `slug` over the landing of `sha`, one line naming it where it does."""
    at = read_close_commit(slug, sha, rev, root)
    if at:
        print("%s — %s · its transition stands at %s" % (SAY_CLOSE, slug, at[:8]))
    return bool(at)


def write_close_transition(slug, sha, root, release=None):
    """The build's transition into its landed state, row T3 of the loop table, recorded by `loop_transition.py record` in
    this tree unless it stands already -> 0 it is here and owes its landing, `NOTHING_OWED` the default branch holds it, 3
    the writer refused the move, open mail among its reasons, 2 it did not write. `release` is the release's outcome, a
    field of the record, and where none is given it is the answer the build's release hold ended on, if it was held."""
    tip, why = read_advertised_tip(root)
    if not tip:
        raise ValueError("the advertised tip is unread: %s" % why)
    for rev, rc in ((tip, NOTHING_OWED), ("HEAD", 0)):
        if print_standing_close(slug, sha, rev, root):
            return rc
    why = check_records_tree(slug, sha, root)
    if why:
        raise ValueError(why)
    if release is None:
        release = next((a["answer"] for a in read_hold_answers(slug, sha, root)[-1:] if a["answer"] in HOLD_ENDS), None)
    rc, said = run_kit_verb(root, "loop", "loop_transition.py", "record", "--build", slug, "--from", "deploying", "--item",
                            CLOSE_ITEM, "--outcome", "closed", "--witness", sha,
                            *(["--field", "release-outcome=%s" % release] if release else []))
    if rc == 0:
        print("\n".join(said))
        return 0
    held = rc == 1 and said[-1].startswith("refused — ")   # the writer's own word: a crash exits 1 as well
    print("%s — %s · %s · %s" % (SAY_CLOSE, slug, "held · transition" if held else "not recorded", said[-1]))
    return EXITS["awaiting"] if held else EXIT_REFUSED


def run_deploy_close(slug, sha, root):
    """`item.deploy.close`: the build closes where its leases are over, its release lets it, its landed commit's bar is
    settled and its landing review is disposed or was not placed -> 0 its transition is owed, `NOTHING_OWED` the default branch holds it; 3 naming the first term that does not
    hold, and on a filed red the wait that asks again. On a release that has not ended it moves the hold on first, since from
    here nothing prunes the item that asks the owner (DEPL-dShippedRelease-5). It writes nothing in `root`: no lease is left to land by from here, so
    the driver records and lands the transition in a tree of its own (DEPL-dShippedRelease-68 S3), which is owed only where
    the lander would let it by, `test_late_records_lease` (DEPL-dShippedRelease-94 S4)."""
    full = resolve_full_sha(sha, root)
    held, why = check_unleased(slug, full, root)
    term = check_close_due(slug, full, root) if held else ("check_unleased", why)
    if term and term[0] == "check_released" and term[1] in (AFTER_RELEASE, PARKED_WORDS) and run_release_step(slug, full, root):
        term = check_close_due(slug, full, root)
    if term is None:
        tip, why = read_advertised_tip(root)
        if not tip:
            raise ValueError("the advertised tip is unread: %s" % why)
        if print_standing_close(slug, full, tip, root):
            return NOTHING_OWED
        why = "no lander would land its record now"
        try:
            if test_late_records_lease(slug, root):
                return 0
        except ValueError as e:
            why = str(e)
        term = ("test_late_records_lease", why)
    print("%s — %s · held · %s · %s" % (SAY_CLOSE, slug, *term))
    if term[0] == "check_core_settled" and term[1].startswith("filed "):
        print("%s — %s · %s" % (SAY_CLOSE, slug, write_core_wait(slug, full, root)))
    return EXITS["awaiting"]


def run_landing_records(slug, sha, root, closing=False, release=None):
    """What the driver's records landing carries, made ready: the `LANDING_RECORDS` of `slug` committed, and the transition
    where its close is due, so one landing holds both. A close that is not due, or a move the writer refuses, holds nothing
    back: `deploy.close` lands it later -> 0 with commits to land, `NOTHING_OWED` with none, the lines printed. ValueError on
    a tree they cannot land from. Under `closing` it is that later landing: the caller has judged the close, so the
    transition alone is recorded, `release` a field of it -> `write_close_transition`'s exit."""
    full = resolve_full_sha(sha, root)
    if closing:
        return write_close_transition(slug, full, root, release)
    why = check_records_tree(slug, full, root)
    if why:
        raise ValueError(why)
    globs = [":(top,glob)%s/builds/%s/%s" % (resolve_memory_root(root), slug, part) for part in LANDING_RECORDS]
    owed = [part for part in globs if read_git_answer(root, "status", "--porcelain", "--untracked-files=all", "--", part)]
    if owed:
        read_git(root, "add", "--", *owed)   # git adds nothing at all where one pattern names no file
        rc, _out = read_git(root, "commit", "-q", "-m", "records(%s): landing records for %s" % (slug, full[:8]),
                            "-m", "Pass: none")
        if rc != 0:
            raise ValueError("git could not commit the mailbox copies and review records of %s, which stay staged" % slug)
    term = check_close_due(slug, full, root, "HEAD")   # the report of its review is in what it lands, and on no tip yet
    if term is None:
        write_close_transition(slug, full, root)
    else:
        print("records — %s · its close waits · %s · %s" % (slug, *term))
    tip, why = read_advertised_tip(root)
    if not tip:
        raise ValueError("the advertised tip is unread: %s" % why)
    if read_git(root, "merge-base", "--is-ancestor", "HEAD", tip)[0] == 0:
        print("records — nothing to land")
        return NOTHING_OWED
    return 0


# ------------------------------------------------------------------------------- the shared budget of a chain of patches
def read_lease_draws(slug, root, at=None):
    """The draw rows on the build lease of `slug`, oldest first: the `draw` key of each record on the first-parent chain of the
    commit `at`, else of this node's copy of that lease, [] where there is none. ValueError where the chain does not read."""
    at = at or resolve_commit(root, LEASE_CACHE % slug)
    if at is None:
        return []
    rc, said = read_git(root, "log", "--first-parent", "--reverse", "--format=%B%x00", "--grep=^" + DRAW_KEY, at, "--")
    if rc != 0:
        raise ValueError("the draws on the build lease of %s do not read here, git log exited %d" % (slug, rc))
    return [ln.removeprefix(DRAW_KEY) for text in said.split("\0") for ln in text.splitlines() if ln.startswith(DRAW_KEY)]


def read_root_budget(root_slug, root, at=None):
    """The budget of the build `root_slug` with every draw on it counted: `budget.py`'s `read_budget_rows` of its own rows, then
    each row of `read_lease_draws` over `at` added to `spent` and `draws`, so the count and the total stay derived and the frozen
    total is the root's (DEPL-dShippedRelease-30 S3). `read` names the lease where it gave a row. ValueError on a row that is no
    draw, which no writer of this kit makes. Without `at` it reads this node's copy of the lease and asks no remote."""
    from budget import ROW, read_budget_rows   # it imports this module, so here
    held, leased = read_budget_rows(root_slug, root), read_lease_draws(root_slug, root, at)
    for row in leased:
        hit = ROW.fullmatch(row)
        if not hit or hit.group(3) is None:
            raise ValueError("the draw row %r on the build lease of %s is outside its grammar" % (row, root_slug))
        held["draws"].append((hit.group(3), hit.group(4)))
    held["spent"] += len(leased)
    held["read"] += ["refs/gov/leases/%s/build" % root_slug] if leased else []
    return held


def run_root_lease(root, act, slug, *flags):
    """`(exit, its line)` of the driver's `--lease <act> build <slug>` with `flags`: the last line of its own the verb printed."""
    rc, said = run_queue_driver(root, ROOT_LEASE_SH, act, "build", slug, *flags)
    return rc, next((ln for ln in reversed(said) if ln.startswith("lease ")), said[-1])


def test_draw_landed(slug, at, row, root):
    """Whether the draw `row` made over the hold `at` is on the lease of `slug`, off this node's copy: a record there whose parent
    is that hold and whose `draw` key is that row. A push whose answer was lost is told from one that failed by it."""
    rc, said = read_git(root, "log", "--first-parent", "--format=%P%x00%B%x1e", LEASE_CACHE % slug, "--")
    return rc == 0 and any(text.strip().startswith(at + "\0") and DRAW_KEY + row in text.splitlines() for text in said.split("\x1e"))


def run_draw_release(slug, root):
    """The hold of this session on the lease of `slug` given back, `landed` again, asked until the driver answers, `DRAW_ATTEMPTS`
    times at most -> '' where it is no longer this session's hold, given back now or taken by another, else the driver's line."""
    for n in range(DRAW_ATTEMPTS):
        if n:
            time.sleep(DRAW_PAUSE_S)
        rc, said = run_root_lease(root, "release", slug, "--as", "landed")
        if rc in (0, 1) and not said.startswith(LEASE_UNREAD):
            return ""
    return said


def run_held_draw(slug, cause, item, root):
    """One draw over the hold this session has just taken on the lease of `slug` -> `(DRAWN, its row)`, `(EXHAUSTED, the count)`, or
    `(None, why)` where another took the hold meanwhile or the push did not complete, and nothing was drawn. The budget is counted
    over the hold's own commit and the row is written on that commit alone, so no draw made between the two is ever missed. That
    write is the release too; on every other way out of here, an error among them, the hold is given back first. ValueError where
    the budget does not read, the remote did not answer, the driver refused the write or the hold could not be given back."""
    at, row = resolve_commit(root, LEASE_CACHE % slug), None
    try:
        held = read_root_budget(slug, root, at)
        if held["spent"] < held["total"]:
            row = "draw · %s · %s · %d/%d" % (cause, item, held["spent"] + 1, held["total"])
            rc, said = run_root_lease(root, "draw", slug, "--row", row, "--after", at)
            if rc == 0:
                return DRAWN, row
    except BaseException:   # an interrupt too: no way out leaves the root held
        run_draw_release(slug, root)
        raise
    left = run_draw_release(slug, root)
    if row and test_draw_landed(slug, at, row, root):
        return DRAWN, row
    if left:
        raise ValueError("the hold of a draw on %s is not given back, and stops every other session's draw on it until it reads "
                         "stale: %s" % (slug, left))
    if not row:
        return EXHAUSTED, "%s · %d/%d" % (slug, held["spent"], held["total"])
    if rc == 1 and not said.startswith(LEASE_UNREAD) or PUSH_DEAD.match(said):
        return None, said
    raise ValueError("no draw is made on %s: %s" % (slug, said))


def run_root_draw(slug, cause, item, root):
    """One draw on the budget of the build `slug`, over but for the draws on it, as one record on its build lease
    (DEPL-dShippedRelease-30 S2) -> `(DRAWN, its row)`; `(EXHAUSTED, "<slug> · <spent>/<total>")`, nothing written;
    `(CONTENTION, why)`, nothing drawn, where another draw held the lease through `DRAW_ATTEMPTS` tries, or the build's own run
    still has it, which no try outlasts and the caller's next act asks again; `(LEASES_OFF, why)` where this repository takes no
    leases, so the row belongs in a file. The driver's `--for draw` takes the lease by compare-and-swap, over a tombstone, over a
    killed draw's stale hold, or over nothing where the build is closed on the default branch, and `run_held_draw` ends it again.
    ValueError for a build that branch does not hold, a remote that does not answer and any other refusal.
    WHAT IT DOES NOT CHECK: that the root's own rows in this tree are the ones it landed: a clone behind the default branch counts
    fewer."""
    fetched = False
    for n in range(DRAW_ATTEMPTS):
        if n:
            time.sleep(DRAW_PAUSE_S)
        rc, said = run_root_lease(root, "acquire", slug, "--for", "draw")
        if said.startswith("lease — off · "):
            return LEASES_OFF, said
        if rc == 0:
            answer, said = run_held_draw(slug, cause, item, root)
            if answer:
                return answer, said
        elif TIP_UNFETCHED in said and not fetched:
            fetched = True
            read_advertised_tip(root)
        elif rc == 1 and not said.startswith(LEASE_UNREAD) and not LEASE_TAKEN.match(said):
            return CONTENTION, said
        elif rc != 1 and not PUSH_DEAD.match(said) or said.startswith(LEASE_UNREAD):
            raise ValueError("no draw is made on %s: %s" % (slug, said))
    if PUSH_DEAD.match(said):
        raise ValueError("no draw is made on %s: %s" % (slug, said))
    return CONTENTION, said


# ------------------------------------------------------------------------------------------ the plants
FX_BUILD, FX_LONE, FX_PARENT, FX_NEXT = "fixture", "fx", "tParent", "tNext"
FX_KEPT = "refs/heads/branch/tParent-run"
PLANTS = {
    "parent-landed": "the parent's README reading CLOSED pushed by another clone, so this one's tracking ref is stale",
    "parent-closed": "the parent's README reading CLOSED at the tip, no run record",
    "parent-retired": "the parent's README reading CLOSED, its one unit row WONTDO",
    "parent-wontdo": "the parent's README and its one unit reading WONTDO, no run record",
    "status-right-index": "no repository: a unit row whose title holds bars and a status word",
    "parent-rotated": "the parent's rotated RUN.LANDED record at the tip, its README reading OPEN",
    "parent-rotated-then-building": "a spec run's rotated RUN.LANDED record beside a live RUN.md reading "
                                    "phase: BUILDING, every row and the README DEFERRED",
    "parent-spec-run-landed": "a spec run's merge on the tip, phase LANDING, every row and the README DEFERRED",
    "parent-spec-run-closed": "parent-spec-run-landed, one of its two rows CLOSED",
    "parent-carried-forward": "a build run's merge on the tip, phase LANDING, one row CLOSED, one and the README DEFERRED",
    "parent-carried-unread": "parent-carried-forward, the landed conf declaring no FAMILIES",
    "parents-at-head": "two parents, one CLOSED and one of a landed spec run, every parent's state read and no verb run",
    "parents-at-head-forced": "parents-at-head, test_parent_landed forced true, which the read must red",
    "parent-branch-only": "the parent's landing committed on the local main and not pushed",
    "parent-held": "the parent's run record reading phase: BUILDING",
    "parent-withdrawn": "the parent's run record reading phase: ABORTED",
    "parent-deferred": "the parent's run record reading phase: ABORTED, every row and the README DEFERRED",
    "parent-incomplete": "parent-withdrawn, its record halted budget-exhausted",
    "parent-moved-deferred": "the parent's last recorded move to deferred",
    "parent-absent": "no folder of the parent at the tip",
    "parent-superseded": "a landed README declaring supersedes: tParent",
    "parent-merged": "the parent's last recorded move to merged, a landed README declaring patches: of its unit",
    "superseded-held": "parent-superseded, the replacement still building",
    "supersede-cycle": "each of two READMEs superseding the other",
    "spec-run-landing": "parent-held, every unit row of the landing build DEFERRED",
    "spec-run-one-closed": "spec-run-landing, one of its two rows CLOSED",
    "no-parents": "the build fx, its README naming no parent",
    "remote-gone": "parent-landed, the remote's address naming nothing",
    "decides-clear": "a held parent, the head sharing no commit of its kept branch, the head's tree green",
    "decides-carries": "decides-clear, the head holding the kept branch's commit",
    "decides-red": "decides-clear, the head's tree verdict red",
    "decides-no-branch": "decides-clear, the kept branch on no ref",
    "decides-remote-kept": "decides-carries, the kept branch on the remote alone, unfetched here",
    "loose-after-valid": "a landed policy file that was valid, then set deps.landing outside its values",
    "parents-one-rule": "a table of plants, the verb's exit beside test_parents_admit's answer over each",
    "verdicts-one-set": "no plant: REPORT_VERDICTS beside the set this tree's hygiene script grades a review record by",
    "wired-row-cut": "check-wired over this tree, the adapter row of one item cut from a copy of the registry",
    "table-one-writer": "no plant: where this module spells the heading of a report's table of findings",
    "table-second-reader": "this module's text with one more function, which compares a line with that heading",
    "opening-one-writer": "no plant: where this module spells the opening of a review's record",
    "opening-second-reader": "this module's text with one more check_review_field, which goes by the label of a report's range",
    "row-verdicts-one-set": "no plant: REPORT_ROW_VERDICTS beside the words this tree's review harness writes for a finding",
    "clean-words-one-set": "no plant: CLEAN_WORDS beside the words this tree's review harness returns where it writes no report",
    "git-reads-answered": "no plant: where this module drops the exit of a git read whose empty answer says something",
    "git-read-dropped": "this module's text with one more function, which reads a log that way"}
#: The plants whose parent landed a run: whether its base specs every roster unit, which with an open ask there
#: tells a build run from a spec run, then the status of each unit the run left.
RUN_PLANTS = {"parent-spec-run-landed": (False, ("DEFERRED", "DEFERRED")),
              "parent-spec-run-closed": (False, ("CLOSED", "DEFERRED")),
              "parent-carried-forward": (True, ("CLOSED", "DEFERRED")),
              "parent-carried-unread": (True, ("CLOSED", "DEFERRED")),
              "parents-at-head": (False, ("DEFERRED", "DEFERRED")),
              "parents-at-head-forced": (False, ("DEFERRED", "DEFERRED"))}
#: The status of each unit of the landing build, where a plant sets them, and of the parent, whose README reads
#: DEFERRED in each.
LANDING_ROWS = {"spec-run-landing": ("DEFERRED", "DEFERRED"), "spec-run-one-closed": ("CLOSED", "DEFERRED")}
#: What the driver's ask witness runs where a plant's landing build is a spec run: the memory-tree kit's generator, in a script of the
#: plant since the driver splits the value into words, and the line of the driver's conf that names it.
FX_ASKS, FX_ASKS_KEY = '#!/usr/bin/env bash\nexec "%s" "%s" --asks "$@"\n', 'ASKS_CMD="bash asks.sh"\n'
DEFERRED_PARENTS = ("parent-deferred", "parent-rotated-then-building")
#: The plants whose parent's run record reads `ABORTED`.
ABORTED_PLANTS = ("parent-withdrawn", "parent-deferred", "parent-incomplete")
#: The rows of `parents-one-rule`: a plant, its `deps.landing`, and the exit its verb owes, both answers among them.
ONE_RULE = "parents-one-rule"
RULE_ROWS = (("parent-landed", None, 0), ("parent-superseded", None, 0), ("parent-held", None, 3),
             ("parent-withdrawn", None, 4), ("spec-run-landing", None, 0), ("spec-run-one-closed", None, 3),
             ("decides-clear", "test-decides", 0), ("decides-red", "test-decides", 3), ("supersede-cycle", None, 2),
             ("remote-gone", None, 3))
#: The cases that run `check_verdict_set` over this tree and build no repository. Each: the constant and its members, the kit and the
#: script that state the same words, and how to read that script for `(what it does, the members)`.
VERDICT_SETS = {
    "verdicts-one-set": ("REPORT_VERDICTS", REPORT_VERDICTS, "memory-tree", HYGIENE_SCRIPT,
                         lambda text: [("grades", GRADED_VERDICT.findall(text))]),
    "row-verdicts-one-set": ("REPORT_ROW_VERDICTS", REPORT_ROW_VERDICTS, "workflows", HARNESS_SCRIPT, read_harness_verdicts),
    "clean-words-one-set": ("CLEAN_WORDS", CLEAN_WORDS, "workflows", HARNESS_SCRIPT, read_clean_words)}
#: The cases that read where this module spells a thing, and build no repository: the check and what is added to the module's text, where
#: `%r` is given the heading in the module's own words.
SITE_PLANTS = {
    "table-one-writer": (check_table_sites, ""),
    "table-second-reader": (check_table_sites, "\n\ndef read_planted_table(line):\n    return line.strip() == %r\n"),
    "opening-one-writer": (check_opening_sites, ""),
    "opening-second-reader": (check_opening_sites, "\n\ndef check_review_field(text):\n    return LANDING_RANGE_LABEL in text\n"),
    "git-reads-answered": (check_git_reads, ""),
    "git-read-dropped": (check_git_reads, "\n\ndef read_planted_log(root):\n    return read_git(root, 'log', '-1')[1]\n")}
#: The plants naming two parents, `FX_NEXT` the one that landed a run.
HEAD_PLANTS = ("parents-at-head", "parents-at-head-forced")


def render_fixture_readme(slug, relation="", status="OPEN", units=()):
    """One build README: front matter, `relation` as one more line of it, the authored roster, and the generated
    region, its status line `status` and a row per word of `units`, one of `status` where none is given."""
    units = units or (status,)
    roster = "".join("| %d | `TOOL-%s-%d` |\n" % (n, slug, n) for n in range(1, len(units) + 1))
    rows = "".join("| [TOOL-%s-%d — a unit](spec/2026-01-01-spec-TOOL-%s-%d.md) | %d | 1 | %s | rev-1 | 2026-01-01 |\n" % (
        slug, n, slug, n, n, word) for n, word in enumerate(units, 1))
    return ("---\nslug: %s\nnode: a\nopened: 2026-01-01\nstreams: tooling\nroster: none\nids: none\n%s---\n# %s\n\n"
            "<!-- roster:units -->\n| # | Unit |\n|---|---|\n%s<!-- /roster:units -->\n\n<!-- gen:build-index -->\n"
            "**Build status:** %s · %d unit(s)\n\n<!-- gen:build-units -->\n"
            "| Unit | Order | Tier | Status | Rev | Last change |\n|---|---|---|---|---|---|\n%s"
            "<!-- /gen:build-units -->\n<!-- /gen:build-index -->\n" % (
                slug, relation and relation + "\n", slug, roster, status, len(units), rows))


def render_fixture_run(slug, phase, base=None):
    """One run-state file of `slug` in `phase`, its `base:` fact where one is given."""
    return "# %s\n\n## Run facts\nphase: %s\nrun-branch: %s\n%s" % (
        slug, phase, FX_KEPT, "base: %s\n" % base if base else "")


def render_fixture_specs(slug, units):
    """`{path: text}`: one spec of `slug` per status word of `units`."""
    return {"memory/builds/%s/spec/2026-01-01-spec-TOOL-%s-%d.md" % (slug, slug, n):
            "# TOOL-%s-%d — a unit\n\n**Status:** %s · rev-1 · 2026-01-01 · node a · Tier-1 · base 0123abcd\n" % (slug, n, word)
            for n, word in enumerate(units, 1)}


def write_spec_run(repo, slug, relation, words, claims="on"):
    """A spec run of `slug` committed in `repo`, as the driver's `check_spec_run` reads one: a base whose README plans a unit per word of
    `words` and specs none, beside an open ask of the build's own, then the rows `words` and a run-state file that pins that base."""
    folder, generator = "memory/builds/%s/" % slug, resolve_kit_dir("memory-tree", "gen_build_index.py", KIT) / "gen_build_index.py"
    planned = re.sub(r"(?m)^\| \[.*\n", "", render_fixture_readme(slug, relation, "OPEN", ("OPEN",) * len(words)))
    base = write_fixture_commit(repo, {
        ".unattended.conf": FX_CONF % claims + FX_ASKS_KEY, "asks.sh": FX_ASKS % tuple(
            pathlib.Path(path).absolute().as_posix() for path in (sys.executable, generator)),
        folder + "README.md": planned,
        folder + "BACKLOG.md": "# %s backlog\n\n- TOOL-%s-9 · filed 2026-01-01 · build every roster unit\n" % (slug, slug)}, "the base of the run")
    write_fixture_commit(repo, {folder + "README.md": render_fixture_readme(slug, relation, "DEFERRED", words),
                                folder + "RUN.md": render_fixture_run(slug, "LANDING", base)}, "the rows of the run")


def write_fixture_commit(repo, files, subject):
    """`files` written under `repo` and committed as `subject` -> the commit."""
    write_fixture_files(repo, files)
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-q", "--allow-empty", "-m", subject)
    return run_fixture_git(repo, "rev-parse", "HEAD")


def write_parent_run(repo, slug, units):
    """A run of the build `slug` landed by a merge on `repo`'s main and pushed, as a run lands: its record in
    `LANDING` naming the base it forked from, its specs and README carrying the status words `units`."""
    base = run_fixture_git(repo, "rev-parse", "HEAD")
    folder = "memory/builds/%s/" % slug
    run_fixture_git(repo, "checkout", "-q", "-b", "run")
    write_fixture_commit(repo, {folder + "README.md": render_fixture_readme(slug, "", "DEFERRED", units),
                                folder + "RUN.md": render_fixture_run(slug, "LANDING", base),
                                **render_fixture_specs(slug, units)}, "the parent's run")
    run_fixture_git(repo, "checkout", "-q", "main")
    run_fixture_git(repo, "merge", "-q", "--no-ff", "-m", "land the parent's run", "run")
    run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")


def write_deploy_plant(top, case, value):
    """The plant `case` at `top`, a bare remote and the clones `a` and `b` -> `(the clone a, the build)`. `value`
    is the landed policy file's `deps.landing`; the head of `a` is a run branch of the build."""
    a, b, builds = top / "a", top / "b", "memory/builds/"
    build = FX_LONE if case == "no-parents" else FX_BUILD
    decides = case.startswith("decides-")
    phase = WITHDRAWN_PHASE if case in ABORTED_PLANTS else "BUILDING"
    run_fixture_git(top, "init", "-q", "--bare", "--template=", "-b", "main", "hub.git")
    run_fixture_git(top, "init", "-q", "--template=", "-b", "main", "a")
    parents = [FX_PARENT, FX_NEXT] if case in HEAD_PLANTS else [] if build == FX_LONE else [FX_PARENT]
    families = "" if case == "parent-carried-unread" else 'FAMILIES="tooling:TOOL"\n'
    files = {".memory-tree.conf": "MEMORY_ROOT=memory\n" + families,
             builds + build + "/README.md": render_fixture_readme(
                 build, "parents: " + " ".join(parents) if parents else "",
                 "DEFERRED" if case in LANDING_ROWS else "OPEN", LANDING_ROWS.get(case, ()))}
    if case != "parent-absent":
        files[builds + FX_PARENT + "/README.md"] = render_fixture_readme(
            FX_PARENT, "supersedes: " + FX_NEXT if case == "supersede-cycle" else "",
            "CLOSED" if case in ("parent-closed", "parent-retired", *HEAD_PLANTS)
            else "DEFERRED" if case in DEFERRED_PARENTS else RETIRED if case == "parent-wontdo" else "OPEN",
            (RETIRED,) if case in ("parent-retired", "parent-wontdo") else ())
    if case == "parent-wontdo":
        files.update(render_fixture_specs(FX_PARENT, (RETIRED,)))
    if case in ("parent-rotated", "parent-rotated-then-building"):
        files[builds + FX_PARENT + "/RUN.LANDED.0123abcd.md"] = render_fixture_run(FX_PARENT, "LANDED")
    if case not in ("parent-absent", "parent-closed", "parent-rotated", "parent-wontdo"):
        files[builds + FX_PARENT + "/RUN.md"] = render_fixture_run(FX_PARENT, phase) + (
            "halt-code: budget-exhausted\n" if case == "parent-incomplete" else "")
    if case in RUN_PLANTS:  # the base of the run the parent lands below, its ask open under either kind
        specced, units = RUN_PLANTS[case]
        runner = parents[-1]
        files[builds + runner + "/README.md"] = render_fixture_readme(runner, "", "OPEN", ("OPEN",) * len(units))
        files[builds + runner + "/BACKLOG.md"] = "# %s backlog\n\n- TOOL-%s-9 · filed 2026-01-01 · build every roster unit\n" % (
            runner, runner)
        files.update(render_fixture_specs(runner, ("OPEN",) * len(units)) if specced else {})
    if case in ("parent-superseded", "superseded-held", "parent-merged", "supersede-cycle"):
        files[builds + FX_NEXT + "/README.md"] = render_fixture_readme(
            FX_NEXT, "patches: TOOL-tParent-1" if case == "parent-merged" else "supersedes: " + FX_PARENT,
            "CLOSED" if case in ("parent-superseded", "parent-merged") else "OPEN")
    if case == "loose-after-valid":
        write_fixture_commit(a, {".governance/policy.toml": '[deps]\nlanding = "test-decides"\n'}, "a valid policy file")
    if value is not None:
        files[".governance/policy.toml"] = '[deps]\nlanding = "%s"\n' % value
    write_fixture_commit(a, files, "fixture")
    if case in LANDING_ROWS:
        write_spec_run(a, build, "parents: " + FX_PARENT, LANDING_ROWS[case])
    if case in ("parent-moved-deferred", "parent-merged"):
        write_fixture_commit(a, {}, "the parent's end\n\nGov-Transition: planning -> %s · build=%s · item=item.plan.exit · "
                             "sha=0123abcd" % ("deferred" if case == "parent-moved-deferred" else MERGED, FX_PARENT))
    run_fixture_git(a, "remote", "add", FIXTURE_REMOTE, (top / "hub.git").as_posix())
    run_fixture_git(a, "push", "-q", FIXTURE_REMOTE, "main")
    run_fixture_git(a, "remote", "set-head", FIXTURE_REMOTE, "main")
    run_fixture_git(top, "clone", "-q", "--template=", "-o", FIXTURE_REMOTE, "hub.git", "b")
    landed = {builds + FX_PARENT + "/README.md": render_fixture_readme(FX_PARENT, "", "CLOSED")}
    if case == "parent-branch-only":
        write_fixture_commit(a, landed, "the parent's landing, unpushed")
    if case in ("parent-landed", "remote-gone"):
        write_fixture_commit(b, landed, "the parent's landing")
        run_fixture_git(b, "push", "-q", FIXTURE_REMOTE, "main")
    if case in RUN_PLANTS:
        write_parent_run(b, runner, units)
    if case == "remote-gone":
        run_fixture_git(a, "remote", "set-url", FIXTURE_REMOTE, (top / "gone.git").as_posix())
    kept = "HEAD"
    if decides:
        run_fixture_git(b, "checkout", "-q", "-b", "kept")
        kept = write_fixture_commit(b, {"kept.txt": "the parent's work\n"}, "the parent's work")
        if case == "decides-remote-kept":
            run_fixture_git(b, "push", "-q", FIXTURE_REMOTE, "kept:" + FX_KEPT)
        run_fixture_git(a, "fetch", "-q", (top / "b").as_posix(), "kept")
        if case not in ("decides-no-branch", "decides-remote-kept"):
            run_fixture_git(a, "update-ref", FX_KEPT, kept)
    carries = case in ("decides-carries", "decides-remote-kept")
    run_fixture_git(a, "checkout", "-q", "-b", "branch/%s-run" % build, kept if carries else "HEAD")
    write_fixture_commit(a, {"own.txt": "the build's own work\n"}, "the build's own work")
    if decides:
        from loop_transition import VERDICT_DIR
        tree = run_fixture_git(a, "rev-parse", "HEAD^{tree}")
        write_fixture_files(a / ".git" / VERDICT_DIR, {
            tree: "tree\t%s\nverdict\t%s\n" % (tree, "RED" if case == "decides-red" else "GREEN")})
    return a, build


def check_parents_at_head(build, root):
    """`read_parent_state` over every parent `build`'s README names, a line each -> 1 where one reads `landed`
    beside a build status of DEFERRED that `derive_landed_builds` does not name, or no parent was read, else 0."""
    parents = [e["target"] for e in read_parent_edges(build, root)]
    tip, _why = read_advertised_tip(root)
    read_policy_kit()
    import check_policy
    carried = check_policy.derive_landed_builds(str(root), parents)
    bad = []
    for slug in parents:
        state, status = read_parent_state(slug, root)[0], read_build_status(slug, tip, root)[0]
        if state == "landed" and status == "DEFERRED" and slug not in carried:
            bad.append(slug)
        print("deploy: fixture · %s · %s · build status %s%s" % (
            slug, state, status, " · no landed build run carried it" if slug in bad else ""))
    return 1 if bad or not parents else 0


def check_parents_rule(case, value, owed):
    """One row of `RULE_ROWS`: the plant `case` built and asked twice, `test_parents_admit` then the verb, a line printed
    -> whether the verb exits `owed`, the test is true on exit 0 alone and gives no answer where the verb refuses or the remote is
    gone, and the test printed nothing, declared no wait and wrote no file, where the verb declares one on a hold."""
    from unittest import mock
    top, waits, said = pathlib.Path(tempfile.mkdtemp(prefix="dp-")), [], io.StringIO()
    try:
        root, build = write_deploy_plant(top, case, value)
        with mock.patch.dict(globals(), {"write_parent_wait": lambda *args: waits.append(args) or "a wait"}):
            with contextlib.redirect_stdout(said):
                try:
                    admits = test_parents_admit(build, root)
                except ValueError:
                    admits = None
            quiet = not (said.getvalue() or waits or run_fixture_git(root, "status", "--porcelain"))
            rc = main(["parents", "--build", build, "--root", str(root)])
    finally:
        remove_tree(top)
    gone = case == "remote-gone"   # with no tip to read a parent at, a hold has nothing to wait on
    held = rc == owed and admits is (None if rc == EXIT_REFUSED or gone else rc == EXITS["land"]) and quiet and bool(waits) == (
        rc == EXITS["awaiting"] and not gone)
    print("deploy: fixture · %s · %s · %s %s · exit %d · test_parents_admit %s%s" % (
        ONE_RULE, "ok" if held else "MISSED", case, value or "unset", rc, admits,
        "" if quiet else " · not quiet"), flush=True)
    return held


# ---------------------------------------------------------------------- the queue's and the landing's plants
FX_TWO, FX_SID = "fixtureTwo", "00000000-0000-4000-8000-000000000012"
FX_QUEUE, FX_TICKET, FX_MAIN = QUEUE_NS + "/main", "refs/gov/landing-ticket/main", "refs/heads/main"
#: The conf the driver and the lander read, its RUN_CLAIMS the plant's.
FX_CONF = """MEMORY_ROOT=memory
UNITS_REGION_CUTOFF="2026-08-19"
SPEC_THIN_CUTOFF=""
SPEC_AUDIT_DEFAULT=""
PROMPT_BRIEF_CUTOFF="2099-01-01"
PROMPT_BRIEF_SKELETON_CUTOFF="2099-01-01"
LANDER="echo land"
LANDER_MODE="primary"
BYPASS_BAN="--no-verify"
GATE_CMD="true"
GATE_BOUND="3600"
GATE_WALL="21600"
UNIT_STALL_BOUND="1800"
RESUME_STALE_BOUND="5400"
RUN_CLAIMS="%s"
"""
#: One build lease as the driver writes it, live and never aged, of the fixture's own session on fleet tag `a`.
FX_LEASE = ("gov-claim %s/build\n\nslug: %s\nnode: -\nhost: fx\nsession: " + FX_SID + "\nkeepalive: absent\nstatus: %s\n"
            "lease-utc: 2026-01-01T00:00:00Z\nbeat-utc: 2026-01-01T00:00:00Z\nepoch: 1\nkind: build\nfleet-tag: a\n"
            "renews: -\nwitness: none\noffer: none\noffer-deadline: none\nlast-fetch: -\nclock-offset: -\n")
#: The stub hook of the landing plants: on a push of main it runs the clone's one-shot script, then writes what the
#: case's `bar` word says, `red` refusing the push, `lost` failing it with no verdict, `mute` leaving no record, any other
#: the class of the vetted bar.
FX_HOOK = """#!/usr/bin/env bash
gd=$(git rev-parse --git-dir)
while read -r _l s r _o; do
  [ "$r" = refs/heads/main ] || continue
  if [ -f "%(once)s" ]; then mv -f "%(once)s" "%(once)s.ran"; ( unset GIT_DIR GIT_WORK_TREE; bash "%(once)s.ran" >&2 ); fi
  bar=$(<"%(bar)s")
  case "$bar" in
    red) printf 'gate-red\\tplanted\\n' > "$gd/pre-push-refusal"; exit 1 ;;
    lost) exit 1 ;;
    mute) ;;
    *) printf '%%s\\tplant\\n' "$s" > "$gd/pre-push-allow"; printf '%%s\\tbar\\tblob\\n' "$bar" > "$gd/pre-push-bar" ;;
  esac
done
exit 0
"""
#: `INT` sent to a lander whose push is inside its hook: the ticket's holder half a second later, then the exit.
FX_SIGNAL = """set -m
cd "$1" || exit 9
rm -f "$4/in" "$4/go"
bash "$2" --land --slug fixture >"$4/signalled" 2>&1 & p=$!
for ((i = 0; i < 600; i++)); do [ -f "$4/in" ] && break; sleep 0.1; done
kill -INT "$p"; sleep 0.5
echo "during $(git --git-dir="$3" for-each-ref --format='%(contents:lines=1)' refs/gov/landing-ticket/)"
: > "$4/go"; wait "$p"; echo "exit $?"
"""


#: The owner's answer as he gives it at his terminal: the runtime kit's own `answer`, in a process whose terminal proof is planted.
FX_ANSWER_PY = """import sys
sys.path.insert(0, sys.argv[1])
import owner_items
owner_items.profile.check_terminal_proof = lambda: "tty-cli"
sys.exit(owner_items.main(["answer", *sys.argv[2:]]))
"""


def run_fixture_answer(root, item, option):
    """`(exit, output)` of the owner's answer `option` to the owner item `item`, given in `root` by `FX_ANSWER_PY`."""
    p = subprocess.run([sys.executable, "-B", "-c", FX_ANSWER_PY, str(resolve_kit_dir("runtime", "owner_items.py", KIT)), item, option],
                       cwd=str(root), stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8", errors="replace",
                       env=read_clean_env(), timeout=WAIT_BOUND_S)
    said = p.stdout + p.stderr
    print(said, end="", flush=True)
    return p.returncode, said


class LandingWorld:
    """One plant's scratch world: `hub.git`, the clones `a` and `b` of one main holding the builds `fixture` and
    `fixtureTwo`, and the checks the plant makes, printed as they are made. `child` is the build that names `parent`,
    a spec run of the unit rows `rows` by `write_spec_run` where they are given."""

    def __init__(self, top, case, claims="on", order=None, parent=None, child=FX_BUILD, rows=()):
        self.top, self.case, self.child, self.missed = top, case, child, 0
        self.hub, self.a, self.b, self.bar = top / "hub.git", top / "a", top / "b", top / "bar"
        files = {".memory-tree.conf": 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n', ".unattended.conf": FX_CONF % claims}
        for slug in (FX_BUILD, FX_TWO):
            mine = slug == child
            files["memory/builds/%s/README.md" % slug] = render_fixture_readme(
                slug, "parents: " + parent if parent and mine else "", "DEFERRED" if rows and mine else "OPEN",
                rows if mine else ())
        if parent:
            files["memory/builds/%s/README.md" % parent] = render_fixture_readme(parent)
            files["memory/builds/%s/RUN.md" % parent] = render_fixture_run(parent, "BUILDING")
        if order:
            files[".governance/policy.toml"] = '[landing]\norder = "%s"\n' % order
        run_fixture_git(top, "init", "-q", "--bare", "--template=", "-b", "main", "hub.git")
        run_fixture_git(top, "clone", "-q", "--template=", "-o", FIXTURE_REMOTE, "hub.git", "a")
        for key, value in (("user.name", "fx"), ("user.email", "fx@invalid"), ("core.autocrlf", "false")):
            run_fixture_git(self.a, "config", key, value)
        write_fixture_commit(self.a, files, "fixture")
        if rows:
            write_spec_run(self.a, child, "parents: " + parent if parent else "", rows, claims)
        run_fixture_git(self.a, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
        run_fixture_git(self.a, "remote", "set-head", FIXTURE_REMOTE, "main")
        run_fixture_git(top, "clone", "-q", "--template=", "-o", FIXTURE_REMOTE, "hub.git", "b")
        for key, value in (("user.name", "fx"), ("user.email", "fx@invalid"), ("core.autocrlf", "false")):
            run_fixture_git(self.b, "config", key, value)

    def check(self, label, held, got):
        """One check of the plant, printed; a miss reds the plant."""
        self.missed += not held
        print("deploy: fixture · %s · %s · %s · %s" % (self.case, "ok" if held else "MISSED", label, got), flush=True)

    def run_verb(self, clone, *argv):
        """`(exit, what it printed)` of this module's `argv` over `clone`: `--root` names it, but for `dispose-landing`, whose
        `--root` is another tree's, so that one is called from inside the clone (DEPL-dShippedRelease-133)."""
        said, here = io.StringIO(), os.getcwd()
        inside = argv[0] == "dispose-landing"
        try:
            if inside:
                os.chdir(clone)
            with contextlib.redirect_stdout(said):
                rc = main([*argv] if inside else [*argv, "--root", str(clone)])
        finally:
            if inside:
                os.chdir(here)
        print(said.getvalue(), end="", flush=True)
        return rc, said.getvalue()

    def write_hub_commit(self, ref, text):
        """`text` as a parentless commit at `ref` of the hub, whatever stood there -> the commit."""
        tree = self.run_hub_input("", "mktree")
        sha = self.run_hub_input(text, "-c", "user.name=fx", "-c", "user.email=fx@invalid", "commit-tree", tree)
        run_fixture_git(self.hub, "update-ref", ref, sha)
        return sha

    def run_hub_input(self, text, *args):
        """A git command in the hub given `text` on its input -> its output."""
        return subprocess.run(["git", *args], cwd=str(self.hub), input=text.encode("utf-8"), capture_output=True, check=True,
                              env=read_clean_env()).stdout.decode("ascii").strip()

    def write_lease(self, slug, status="live"):
        self.write_hub_commit("refs/gov/leases/%s/build" % slug, FX_LEASE % (slug, slug, status))

    def write_ticket(self, holder, seconds=600):
        """A landing ticket of `holder` on the hub, whoever held it."""
        now = int(time.time())
        return self.write_hub_commit(FX_TICKET, "holder: %s\nuntil: %d\nsince: %d\n" % (holder, now + seconds, now))

    def read_ref(self, ref):
        """The hub's commit at `ref`, '' where it holds none."""
        return resolve_commit(self.hub, ref) or ""

    def read_holder(self):
        """The holder of the hub's landing ticket, '' where it holds none."""
        return (read_git(self.hub, "log", "-1", "--format=%B", FX_TICKET, "--")[1] if self.read_ref(FX_TICKET) else
                "").partition("\n")[0].removeprefix("holder: ")

    def write_queue(self, *slugs):
        """Each build of `slugs` queued by `write_queue_entry` from the clone `a`, in order, under a live lease."""
        head, tree = (read_git(self.a, "rev-parse", name)[1] for name in ("HEAD", "HEAD^{tree}"))
        for slug in slugs:
            self.write_lease(slug)
            print("deploy: fixture · %s · %s" % (slug, write_queue_entry(slug, tree, head, self.a)))

    def read_queue(self):
        """The slugs of the queue on the remote, in chain order."""
        return [e["slug"] for e in read_queue_entries(self.b)[2]]

    def write_landed(self, slug):
        """`slug` landed: its README on the hub's main closed with a CLOSED unit."""
        run_fixture_git(self.b, "checkout", "-q", "main")
        run_fixture_git(self.b, "pull", "-q", FIXTURE_REMOTE, "main")
        write_fixture_commit(self.b, {"memory/builds/%s/README.md" % slug: render_fixture_readme(slug, "", "CLOSED")}, "landed")
        run_fixture_git(self.b, "push", "-q", FIXTURE_REMOTE, "HEAD:main")

    def render_launchers(self, loop_kit=True):
        """`{path: text}` of the kits a lander calls, each at this tree's prefix as a launcher of the real one."""
        prefix = derive_rel_path(KIT.parent, next(d for d in KIT.parents if (d / ".git").exists()))
        launch = "import runpy, sys\nsys.path.insert(0, %r)\nsys.argv[0] = %r\nrunpy.run_path(%r, run_name='__main__')\n"
        files = {}
        for home, anchor in (("loop", "deploy_items.py"), ("memory-tree", "gov_record.py")):
            script = resolve_kit_dir(home, anchor, KIT) / anchor
            if home != "loop" or loop_kit:
                files["%s/%s/%s" % (prefix, home, anchor)] = launch % (str(script.parent), str(script), str(script))
        home, anchor = "unattended", "unattended.sh"
        driver = resolve_kit_dir(home, anchor, KIT) / anchor
        files["%s/%s/%s" % (prefix, home, anchor)] = '#!/usr/bin/env bash\nexec bash "%s" "$@"\n' % driver.as_posix()
        return files

    def write_lander_clone(self, clone, slug, loop_kit=True):
        """`clone` made ready to land `slug` with this tree's own lander: the kits it calls as `render_launchers` gives
        them, unseen by git, the stub hook at the trusted hooks path, the session bound to the node `a`, and a run branch
        holding one commit."""
        files = self.render_launchers(loop_kit)
        prefix = derive_rel_path(KIT.parent, next(d for d in KIT.parents if (d / ".git").exists()))
        files[".git/gov/hooks/pre-push"] = FX_HOOK % {"once": (self.top / ("once-" + clone.name)).as_posix(),
                                                      "bar": self.bar.as_posix()}
        files[".git/info/exclude"] = "/%s/\n" % prefix
        write_fixture_files(clone, files)
        (clone / ".git/gov/hooks/pre-push").chmod(0o755)
        run_fixture_git(clone, "config", "core.hooksPath", (clone / ".git/gov/hooks").as_posix())
        run_runtime_verb(clone, "session_binding.py", "set", FX_SID, "node", "a")
        run_fixture_git(clone, "checkout", "-q", "-B", "branch/%s-run" % slug, FIXTURE_REMOTE + "/main")
        write_fixture_commit(clone, {"memory/builds/%s/own.txt" % slug: "the build's work\n"}, "TOOL-%s-1: work" % slug)

    def write_admit_stub(self, clone, code):
        """The loop kit's launcher in `clone` replaced by an `admit` that prints its call and exits `code`."""
        prefix = derive_rel_path(KIT.parent, next(d for d in KIT.parents if (d / ".git").exists()))
        write_fixture_files(clone, {"%s/%s/%s" % (prefix, KIT.name, pathlib.Path(__file__).name):
                                    "import sys\nprint('admit stub', sys.argv[1:])\nsys.exit(%d)\n" % code})

    def write_once(self, clone, *lines):
        """The one-shot script the next push of main from `clone` runs inside its hook."""
        write_fixture_files(self.top, {"once-" + clone.name: "\n".join(lines) + "\n"})

    def run_push_main(self, clone, *argv, **put):
        """`(exit, output)` of the lander in `clone`, `put` set in its environment."""
        return self.run_script(clone, KIT.parent / LANDER, *argv, **put)

    def run_recorded_lander(self, clone, *argv, **put):
        """`(exit, output, class)` of the lander in `clone`, the class the one it recorded for the HEAD it was given, or
        `no record`: an earlier run's record of that commit is deleted first."""
        path = resolve_outcome_path(read_git(clone, "rev-parse", "HEAD")[1], clone)
        path.unlink(missing_ok=True)
        rc, said = self.run_push_main(clone, *argv, **put)
        return rc, said, read_landing_outcome(path.name, clone)["class"] if path.is_file() else "no record"

    def run_script(self, clone, script, *argv, **put):
        """`(exit, output)` of the shell `script` run with `argv` in `clone`, `put` set in its environment."""
        p = subprocess.run([resolve_bash(script), script.as_posix(), *argv], cwd=str(clone), stdin=subprocess.DEVNULL,
                           capture_output=True, encoding="utf-8", errors="replace", env=read_clean_env(**put),
                           timeout=WAIT_BOUND_S)
        said = (p.stdout + p.stderr).replace("\r", "")
        print(said, end="", flush=True)
        return p.returncode, said


def check_two_enqueue(w):
    """AC1: b's write is preceded by a's whole append, stamped far ahead of it, so b loses the compare-and-swap
    once and appends behind it."""
    from unittest import mock
    real, lost = run_queue_driver, []

    ahead = {name: "2090-01-01T00:00:00Z" for name in ("GIT_COMMITTER_DATE", "GIT_AUTHOR_DATE")}

    def run_beaten(root, script, *args):
        if script is WRITE_QUEUE_SH and not lost:
            lost.append(1)
            with mock.patch.dict(os.environ, ahead):
                w.write_queue(FX_BUILD)
        rc, said = real(root, script, *args)
        lost.extend([rc] if script is WRITE_QUEUE_SH else [])
        return rc, said
    head, tree = (read_git(w.b, "rev-parse", name)[1] for name in ("HEAD", "HEAD^{tree}"))
    with mock.patch.dict(globals(), {"run_queue_driver": run_beaten}):
        said = write_queue_entry(FX_TWO, tree, head, w.b)
    w.check("both appends stand in one chain, the loser behind the winner", w.read_queue() == [FX_BUILD, FX_TWO], w.read_queue())
    w.check("the second append lost once and was retried", lost == [1, 0, 1, 0], (lost, said))
    again = write_queue_entry(FX_TWO, tree, head, w.b)
    w.check("a repeat of a slug and tree adds none", again == "already queued, entry 2" and len(w.read_queue()) == 2, again)
    other = write_queue_entry(FX_TWO, head, head, w.b)
    w.check("a new tree of one build is a new entry", other == "queued, entry 3", other)


def check_queue_order(w):
    """AC2 and AC3: two queued builds, the second held until the first lands."""
    w.write_queue(FX_BUILD, FX_TWO)
    second, said = w.run_verb(w.a, "admit", "--slug", FX_TWO)
    first, _said = w.run_verb(w.a, "admit", "--slug", FX_BUILD)
    w.check("the second queued exits 3 and the first 0", (second, first) == (3, 0), (second, first))
    w.check("the held line names the head", " · not yet · head %s · " % FX_BUILD in said, said.splitlines()[-1])
    w.check("the default's reason is printed, and under no other value",
            (PLAN_REASON in said.splitlines()) == (w.case == "queue-default"), said.splitlines()[0])
    unqueued = w.run_verb(w.a, "admit", "--slug", FX_NEXT)[0]
    w.check("a build with no entry waits behind the head", unqueued == 3, unqueued)
    w.write_landed(FX_BUILD)
    second = w.run_verb(w.a, "admit", "--slug", FX_TWO)[0]
    w.check("after the first lands the second exits 0", second == 0, second)


def check_queue_skips(w):
    """S2: a head whose parent has not landed, and one whose lease is gone, each keep their place and hold nobody."""
    w.write_queue(FX_BUILD, FX_TWO)
    if w.case == "queue-lease-gone":
        w.write_lease(FX_BUILD, "released")
    second, said = w.run_verb(w.a, "admit", "--slug", FX_TWO)
    first = w.run_verb(w.a, "admit", "--slug", FX_BUILD)[0]
    why = "its build lease reads released" if w.case == "queue-lease-gone" else "its parent %s reads held" % FX_PARENT
    w.check("the build behind is admitted, the head not", (second, first) == (0, 3), (second, first))
    w.check("the skip is said", "admit — %s · passed over, its place kept · %s" % (FX_BUILD, why) in said, said.splitlines()[0])
    w.check("the entry stays", w.read_queue() == [FX_BUILD, FX_TWO], w.read_queue())


def check_queue_answer(w):
    """DEPL-dShippedRelease-81 AC2 and AC3: the head's parent is held. A spec run's entry says its parents admit it, so
    it is the head; one with a built unit says they do not, so it is passed over. An entry with no such key reads `no`."""
    spec_run = w.case == "queue-spec-run"
    behind = FX_TWO if w.child == FX_BUILD else FX_BUILD
    if not spec_run:
        write_fixture_commit(w.a, {"own.txt": "what the closed unit built\n"}, "TOOL-%s-1: built" % w.child)
    w.write_queue(w.child, behind)
    entry = read_git(w.hub, "log", "-1", "--skip=1", "--format=%B", FX_QUEUE)[1]
    keys = dict(ln.split(": ", 1) for ln in entry.splitlines() if ": " in ln)
    w.check("the entry carries its parents' answer", (keys["slug"], keys.get(ADMIT_KEY)) == (
        w.child, ADMITS if spec_run else "no"), keys)
    got = tuple(w.run_verb(w.b, "admit", "--slug", slug)[0] for slug in (w.child, behind))
    w.check("a second node admits the head alone", got == ((0, 3) if spec_run else (3, 0)), got)
    w.check("both entries stay", w.read_queue() == [w.child, behind], w.read_queue())
    if spec_run:
        bare = "\n".join(ln for ln in entry.splitlines() if not ln.startswith(ADMIT_KEY)) + "\n"
        w.write_hub_commit(FX_QUEUE, bare)
        rc, said = w.run_verb(w.b, "admit", "--slug", w.child)
        w.check("the same entry with no key is passed over", rc == 3 and "its parent %s reads held" % FX_PARENT in said, rc)


def check_same_tree_admit(w):
    """DEPL-dShippedRelease-125 AC23: the head's parent is held, and then it admits the head's tree as it stands, as a verdict that turns
    green does under `test-decides`. Asked again the build gets one more entry that says so, keeps the place of its first and lands
    ahead of the build behind it; a third time nothing is written. A read of the parents that is refused, and one that the remote did not
    answer, write no entry."""
    from unittest import mock
    w.write_queue(FX_BUILD, FX_TWO)
    head, tree = (read_git(w.a, "rev-parse", name)[1] for name in ("HEAD", "HEAD^{tree}"))

    def read_admits():
        return [(e["slug"], e["tree"] == tree, e[ADMIT_KEY], e["left"]) for e in read_queue_entries(w.b)[2]]
    held = w.run_verb(w.b, "admit", "--slug", FX_BUILD)[0]
    with mock.patch.dict(globals(), {"test_parents_admit": lambda *_args: True}):
        said = [write_queue_entry(FX_BUILD, tree, head, w.a) for _ask in range(2)]
    want = [(FX_BUILD, True, "no", ""), (FX_TWO, True, ADMITS, ""), (FX_BUILD, True, ADMITS, "")]
    w.check("the turned answer is one more entry of the same tree, and is written once", said == [
        "queued, entry 3, its place kept: %s reads %s now" % (ADMIT_KEY, ADMITS), "already queued, entry 1"] and read_admits() == want, (said, read_admits()))
    got = [w.run_verb(w.b, "admit", "--slug", slug)[0] for slug in (FX_TWO, FX_BUILD)]
    w.check("held before, the build is the head now", (held, got) == (3, [3, 0]), (held, got))
    whole, got = run_fixture_git(w.a, "remote", "get-url", FIXTURE_REMOTE).strip(), []
    for plant in ("a refused read", "the remote gone"):
        if plant == "the remote gone":
            run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, (w.top / "gone.git").as_posix())
        refused = {"read_parent_edges": mock.Mock(side_effect=ValueError("planted: a README that does not read"))}
        with mock.patch.dict(globals(), refused if plant == "a refused read" else {}):
            try:
                got.append(write_queue_entry(FX_BUILD, "9" * 40, head, w.a))
            except ValueError as e:
                got.append((type(e).__name__, str(e).partition(": ")[0]))
    run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, whole)
    w.check("a read of the parents that gave no answer writes no entry", got == [("ValueError", "planted"), (
        "RemoteUnanswered", "the parents of %s do not read" % FX_BUILD)] and read_admits() == want, (got, read_admits()))


def check_spec_rule(w):
    """DEPL-dShippedRelease-106 AC15: the one rule of a spec run's landing, asked by `parents` past a held parent. A retired unit beside the
    deferred one passes, and so does a closed one where the landing moves a ceiling alone. That ceiling's row with its command moved too, a
    build run that deferred every unit, a README with no row and one with no deferred row each hold."""
    from unittest import mock
    folder, declared = "memory/builds/%s/" % FX_BUILD, '[[gate_leg]]\nname = "a leg"\nargv = ["%s"]\nceiling = %d\n'
    readme = lambda *words: {folder + "README.md": render_fixture_readme(FX_BUILD, "parents: " + FX_PARENT, "DEFERRED", words)}   # noqa: E731
    write_fixture_commit(w.a, {"legs/kit.toml": declared % ("run", 10)}, "a kit")
    run_fixture_git(w.a, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    base = read_git(w.a, "log", "-1", "--format=%H", "--grep=the base of the run")[1]
    specced = write_fixture_commit(w.a, readme("OPEN", "OPEN"), "every unit specced")
    no_run = "%s — %s · no spec run · " % (SAY, FX_BUILD)
    with mock.patch.dict(globals(), {"write_parent_wait": lambda *_args: "a wait"}):
        for label, files, owed, needle in (
                ("a retired unit beside a deferred one", readme(RETIRED, "DEFERRED"), 0, "%s — land · spec run" % SAY),
                ("a closed unit and a raised ceiling", {**readme("CLOSED", "DEFERRED"), "legs/kit.toml": declared % ("run", 20),
                                                        "legs/gate-legs.json": "[]\n"}, 0, "%s — land · spec run" % SAY),
                ("the command of that leg moved too", {"legs/kit.toml": declared % ("walk", 20)}, 3, no_run + "a unit is CLOSED and "),
                ("a build run that deferred every unit", {**readme("DEFERRED", "DEFERRED"), folder + "RUN.md": render_fixture_run(
                    FX_BUILD, "LANDING", specced)}, 3, no_run + "spec-run — %s · no · " % FX_BUILD),
                ("no unit row", {folder + "RUN.md": render_fixture_run(FX_BUILD, "LANDING", base), folder + "README.md": re.sub(
                    r"(?m)^\| \[.*\n", "", readme("OPEN")[folder + "README.md"])}, 3, "%s — awaiting · 1 parent(s)" % SAY),
                ("no deferred row", readme(RETIRED, RETIRED), 3, "%s — awaiting · 1 parent(s)" % SAY)):
            write_fixture_commit(w.a, files, label)
            rc, said = w.run_verb(w.a, "parents", "--build", FX_BUILD)
            w.check("%s exits %d" % (label, owed), rc == owed and needle in said, (rc, said.strip()))
        run_fixture_git(w.a, "rm", "-q", "--", folder + "RUN.md")
        write_fixture_commit(w.a, readme("DEFERRED", "DEFERRED"), "no run-state file")
        rc, said = w.run_verb(w.a, "parents", "--build", FX_BUILD)
        w.check("DEPL-dShippedRelease-125 AC11: no run-state file exits 3, and says so", rc == 3 and
                no_run + "spec-run — %s · unread · there is no run-state file " % FX_BUILD in said, (rc, said.strip()))


def check_row_status(text):
    """`(held, the words)` of the plant `status-right-index` (DEPL-dShippedRelease-106 AC28): the Status of a row is the third cell from its
    right end, whatever the bars and the status words in its title."""
    words = read_build_rows(text)
    return words == ["DEFERRED"], words


def check_outcome_faults(w):
    """DEPL-dShippedRelease-106 AC29: `outcome` where the default branch is not found to hold the commit. A clone cut above it cannot say,
    exit 2, and says how to; a value that is no full id is refused; and an id this whole clone has never seen is `UNLANDED`, exit 1, since
    a killed node may have made a merge that it never pushed."""
    landed = read_git(w.a, "rev-parse", "HEAD")[1]
    w.write_landed(FX_TWO)
    cut = w.top / "cut"
    run_fixture_git(w.top, "clone", "-q", "--template=", "-o", FIXTURE_REMOTE, "--depth", "1", "file://" + w.hub.as_posix(), "cut")
    for label, clone, sha, owed, needle in (
            ("a shallow clone", cut, landed, EXIT_REFUSED, "this clone is shallow, so it cannot say whether the default branch contains " + landed),
            ("the whole one", w.b, landed, 0, "class: landed-ungated"), ("no full id", w.b, landed[:39] + "g", EXIT_REFUSED, "is no full sha"),
            ("an id nobody holds", w.b, "0" * 39 + "1", 1, "class: " + UNLANDED)):
        rc, said = w.run_verb(clone, "outcome", sha)
        w.check("%s exits %d" % (label, owed), rc == owed and needle in said, (rc, said.strip()))


def check_queue_out(w, why, rows):
    """The queue's `rows` read back as `(slug, left)`, the head `FX_BUILD` out by `why`, and the build behind admitted."""
    got = [(e["slug"], e["left"]) for e in read_queue_entries(w.b)[2]]
    w.check("the queue holds the exit, and takes no entry off the chain", got == rows, got)
    keys = [ln.partition(": ") for ln in read_git(w.hub, "log", "-1", "--format=%b", FX_QUEUE)[1].splitlines()]
    row = {key: value for key, _sep, value in keys}
    w.check("the chain ends on an exit row naming %s" % why, [key for key, _sep, _v in keys if key][:4] == list(EXIT_KEYS)
            and (row["slug"], row["why"]) == (FX_BUILD, why), row)
    rc, said = w.run_verb(w.b, "admit", "--slug", FX_TWO)
    w.check("the build behind is admitted, the exit said", rc == 0 and
            "admit — %s · passed over, out of the queue · it left at an exit row, %s" % (FX_BUILD, why) in said, rc)


def check_head_refused(w):
    """DEPL-dShippedRelease-71 AC1: a head queued for an older tree, then for the one the bar refuses, leaves with both;
    the build behind is admitted while the head's lease is live, and the head's new tree queues behind it."""
    w.write_lander_clone(w.a, FX_BUILD)
    head = read_git(w.a, "rev-parse", "HEAD")[1]
    w.write_lease(FX_BUILD)
    write_queue_entry(FX_BUILD, read_git(w.a, "rev-parse", FIXTURE_REMOTE + "/main^{tree}")[1], head, w.a)
    w.write_queue(FX_TWO)
    held = w.run_verb(w.b, "admit", "--slug", FX_TWO)[0]
    w.check("before the refusal the head holds the build behind", held == 3, held)
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    w.bar.write_text("red", encoding="utf-8")
    rc, said = w.run_verb(w.a, "land", "--build", FX_BUILD)
    w.check("the head's landing is refused and says it left", rc == 4 and " · refused · lander exit 1 · " in said and
            said.count("left the queue, refused") == 2, (rc, said.splitlines()[-1]))
    w.check("its lease still reads live", read_build_leases(w.a)[FX_BUILD] == LEASE_LIVE, read_build_leases(w.a))
    check_queue_out(w, LEFT_REFUSED, [(FX_BUILD, LEFT_REFUSED), (FX_TWO, ""), (FX_BUILD, LEFT_REFUSED)])
    write_fixture_commit(w.a, {"memory/builds/%s/own.txt" % FX_BUILD: "tested again\n"}, "TOOL-%s-1: again" % FX_BUILD)
    again = write_queue_entry(FX_BUILD, *(read_git(w.a, "rev-parse", name)[1] for name in ("HEAD^{tree}", "HEAD")), w.a)
    w.check("the re-test appends at the tail", (again, w.read_queue()[-1]) == ("queued, entry 4", FX_BUILD), again)
    order = [w.run_verb(w.a, "admit", "--slug", slug)[0] for slug in (FX_TWO, FX_BUILD)]
    w.check("and waits behind the build it held", order == [0, 3], order)


def check_same_tree(w):
    """DEPL-dShippedRelease-103 AC1: a refused head tried again with nothing changed queues its tree again at the tail,
    waits there by position and lands from there, its standing entry adding no other."""
    w.write_lander_clone(w.a, FX_BUILD)
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    w.write_queue(FX_BUILD, FX_TWO)
    w.bar.write_text("red", encoding="utf-8")
    rc, said = w.run_verb(w.a, "land", "--build", FX_BUILD)
    w.check("the head's landing is refused", rc == 4 and " · already queued, entry 1" in said, (rc, said.splitlines()[-1]))
    check_queue_out(w, LEFT_REFUSED, [(FX_BUILD, LEFT_REFUSED), (FX_TWO, "")])
    w.bar.write_text("default", encoding="utf-8")
    rc, said = w.run_verb(w.a, "land", "--build", FX_BUILD)
    w.check("run again on the same tree it queues again and waits", rc == 3 and " · queued, entry 3" in said, rc)
    entries = read_queue_entries(w.b)[2]
    w.check("the new entry stands at the tail, for the tree that left", [(e["slug"], e["left"]) for e in entries] ==
            [(FX_BUILD, LEFT_REFUSED), (FX_TWO, ""), (FX_BUILD, "")] and entries[0]["tree"] == entries[2]["tree"], len(entries))
    order = [w.run_verb(w.b, "admit", "--slug", slug)[0] for slug in (FX_TWO, FX_BUILD)]
    w.check("admission answers by position", order == [0, 3], order)
    w.run_verb(w.b, "queue-exit", "--slug", FX_TWO, "--tree", entries[1]["tree"], "--why", LEFT_LANDED)
    rc, said = w.run_verb(w.a, "land", "--build", FX_BUILD)
    w.check("the build before it gone, it lands off the entry it has", rc == 0 and " · already queued, entry 3" in said, rc)


def check_exit_key(w):
    """DEPL-dShippedRelease-103 AC2: an exit row `refused` or `owner` takes out its own tree alone, so a build's later tree
    keeps its place at the head; a `landed` one takes out every tree of its slug and of no other."""
    w.write_queue(FX_BUILD, FX_TWO)
    head, first = (read_git(w.a, "rev-parse", name)[1] for name in ("HEAD", "HEAD^{tree}"))
    second, third = head, read_git(w.a, "rev-parse", "HEAD:memory")[1]   # any object ids the queue has not seen
    for tree in (second, third):
        write_queue_entry(FX_BUILD, tree, head, w.a)

    def read_standing():
        """`(the trees of the build not passed over, whether fixtureTwo's entry is one)`, by `derive_landing_queue`."""
        standing = [e for e in derive_landing_queue(w.b)[1] if not e["skip"]]
        return [e["tree"] for e in standing if e["slug"] == FX_BUILD], FX_TWO in [e["slug"] for e in standing]
    for tree, why, owed in ((first, LEFT_REFUSED, ([second, third], True)), (second, LEFT_OWNER, ([third], True)),
                            (first, LEFT_LANDED, ([], True))):
        w.run_verb(w.a, "queue-exit", "--slug", FX_BUILD, "--tree", tree, "--why", why)
        got = read_standing()
        w.check("a row %s leaves %d tree(s) of the build standing, and the other build" % (why, len(owed[0])), got == owed, got)


def check_admit_crash(w):
    """DEPL-dShippedRelease-103 AC3 and DEPL-dShippedRelease-106 AC5: a landing that admission itself stopped, by a crash, a refused read or
    an exit nobody defined, waits under the outcome `ADMISSION_ERROR`, writes no exit row, so the build keeps its place at the head, and asks
    its owner once for the one commit."""
    w.write_lander_clone(w.a, FX_BUILD)
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    w.write_queue(FX_BUILD, FX_TWO)
    tip = w.read_ref(FX_QUEUE)
    for code in (1, 2, 7):
        w.write_admit_stub(w.a, code)
        rc, said = w.run_verb(w.a, "land", "--build", FX_BUILD)
        w.check("over an admit exit %d the landing waits, its ticket given back" % code, (rc, w.read_ref(FX_TICKET)) == (3, "") and
                " · %s · lander exit 1 · route %s · owner item — " % (ADMISSION_ERROR, LAND_ITEM) in said, (rc, said.splitlines()[-1]))
        w.check("the queue gains no commit", w.read_ref(FX_QUEUE) == tip, w.read_ref(FX_QUEUE)[:8])
    items = read_build_items(ADMISSION_ITEM, FX_BUILD, w.a)
    w.check("the three raise one item, for the one commit", len(items) == 1 and " · owner item — already open · " in said, items)
    order = [w.run_verb(w.b, "admit", "--slug", slug)[0] for slug in (FX_BUILD, FX_TWO)]
    w.check("the build is still the head", order == [0, 3], order)


def check_refused_direct(w):
    """DEPL-dShippedRelease-106 AC5: the lander's own `--land --slug`, typed by hand and refused by the bar, takes each tree of its build out
    of the queue as `land` does, so the second build is admitted; one that admission stopped takes out none and is recorded so."""
    w.write_lander_clone(w.a, FX_BUILD)
    w.write_queue(FX_BUILD, FX_TWO)
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    tip = w.read_ref(FX_QUEUE)
    loop, real = next(item for item in w.render_launchers().items() if item[0].endswith("/" + pathlib.Path(__file__).name))
    w.write_admit_stub(w.a, 2)
    got = w.run_recorded_lander(w.a, "--land", "--slug", FX_BUILD)
    w.check("over an admit exit 2 the outcome is its own and the queue gains no commit", (got[0], got[2], w.read_ref(FX_QUEUE)) == (
        1, ADMISSION_ERROR, tip), got[::2])
    write_fixture_files(w.a, {loop: real})
    w.bar.write_text("red", encoding="utf-8")
    rc, said, cls = w.run_recorded_lander(w.a, "--land", "--slug", FX_BUILD)
    w.check("a red bar refuses it, and the lander says its trees left", (rc, cls) == (1, "refused") and
            "push-main: deploy.queue-exit — %s · tree " % FX_BUILD in said and " left the queue, %s" % LEFT_REFUSED in said, (rc, cls))
    check_queue_out(w, LEFT_REFUSED, [(FX_BUILD, LEFT_REFUSED), (FX_TWO, "")])


def check_head_held(w):
    """DEPL-dShippedRelease-71 AC2: a paused head is passed over with its place kept, and holds the others again on
    resume, a build queued meanwhile included."""
    w.write_queue(FX_BUILD, FX_TWO)
    held = w.run_verb(w.a, "admit", "--slug", FX_TWO)[0]
    w.write_lease(FX_BUILD, "held")
    paused, said = w.run_verb(w.a, "admit", "--slug", FX_TWO)
    w.check("the build behind waits for a live head and not for a paused one", (held, paused) == (3, 0), (held, paused))
    w.check("the skip is said", "admit — %s · passed over, its place kept · its build lease reads held" % FX_BUILD in said, paused)
    w.write_queue(FX_NEXT)
    w.write_lease(FX_BUILD)
    order = [w.run_verb(w.a, "admit", "--slug", slug)[0] for slug in (FX_BUILD, FX_TWO, FX_NEXT)]
    w.check("on resume the head is admitted ahead of the tail", order == [0, 3, 3], order)


def check_owner_leave(w):
    """DEPL-dShippedRelease-71 AC3: the head's `landing-turn` wait past its deadline raises the item the owner answers.
    The build behind asks from the other clone; an open item moves nothing, and an answer is spent once."""
    run_runtime_verb(w.a, "session_binding.py", "set", FX_SID, "node", "a")
    w.write_queue(FX_BUILD, FX_TWO)
    print(write_deploy_wait("landing-turn", "main", FX_BUILD, FX_TICKET, 1 / 3600, w.a))
    time.sleep(3)
    print("\n".join(run_runtime_verb(w.a, "waits.py", "sweep")[1]))
    items = [r for r in read_mail_table("project", w.a) if r["subject"].split()[2:4] == [WAIT_ITEM, FX_BUILD]]
    body = read_git(w.a, "log", "-1", "--format=%B", items[0]["commit"])[1] if items else ""
    w.check("the wait raises one item offering the option", len(items) == 1 and
            "\noptions: keep-waiting+%s+default\nrecommended: default\n" % LEAVE_OPTION in body, [r["id"] for r in items])
    rc = w.run_verb(w.b, "admit", "--slug", FX_TWO)[0]
    w.check("with no answer the live head holds the build behind", rc == 3 and w.read_queue() == [FX_BUILD, FX_TWO], rc)
    for item in items[:1]:
        run_fixture_answer(w.a, item["id"], LEAVE_OPTION)
    rc, said = w.run_verb(w.b, "admit", "--slug", FX_TWO)
    w.check("answered, the build behind is admitted by its next ask", rc == 0 and "admit — %s · the owner answered %s · tree " % (
        FX_BUILD, LEAVE_OPTION) in said, rc)
    check_queue_out(w, LEFT_OWNER, [(FX_BUILD, LEFT_OWNER), (FX_TWO, "")])
    head = read_git(w.a, "rev-parse", "HEAD")[1]
    write_queue_entry(FX_BUILD, head, head, w.a)   # any object id the queue has not seen, for a tree tested again
    w.write_landed(FX_TWO)
    w.write_queue(FX_NEXT)
    rc = w.run_verb(w.b, "admit", "--slug", FX_NEXT)[0]
    w.check("one answer takes out no tree queued after it", rc == 3 and read_queue_entries(w.b)[2][2]["left"] == "", rc)


def check_owner_orders(w):
    """AC4: no disposition holds the build and raises one item over two runs; the owner's answer decides."""
    run_runtime_verb(w.a, "session_binding.py", "set", FX_SID, "node", "a")
    w.write_queue(FX_BUILD)
    asked = [w.run_verb(w.a, "admit", "--slug", FX_BUILD) for _n in range(2)]
    items = [r for r in read_mail_table("project", w.a) if ORDER_ITEM in r["subject"].split()]
    w.check("with no order each run exits 3", [rc for rc, _said in asked] == [3, 3], [said.strip() for _rc, said in asked])
    w.check("two runs raise one item", len(items) == 1, [r["id"] for r in items])
    option = ORDER_OPTIONS[w.case == "owner-orders-hold"]
    for item in items[:1]:
        run_fixture_answer(w.a, item["id"], option)
    rc, said = w.run_verb(w.a, "admit", "--slug", FX_BUILD)
    w.check("answered %s it exits %d" % (option, 3 * (option == "hold")), rc == (3 if option == "hold" else 0), said.strip())


def check_one_turn(w):
    """AC5: b lands inside a's push, so it meets a's ticket with no wait."""
    w.write_lander_clone(w.a, FX_BUILD)
    w.write_lander_clone(w.b, FX_TWO)
    w.run_push_main(w.b, "--prepare", "--slug", FX_TWO)
    w.run_push_main(w.b, "--release", "--slug", FX_TWO)
    prepared = w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)[0]
    script = (KIT.parent / LANDER).as_posix()
    w.write_once(w.a, 'cd "%s" && bash "%s" --land --slug %s > "%s/second" 2>&1; echo $? > "%s/second-rc"' % (
        w.b.as_posix(), script, FX_TWO, w.top.as_posix(), w.top.as_posix()))
    rc = w.run_push_main(w.a, "--land", "--slug", FX_BUILD)[0]
    said = pathlib.Path(w.top, "second").read_text(encoding="utf-8")
    second = pathlib.Path(w.top, "second-rc").read_text(encoding="utf-8").strip()
    tip = read_git(w.a, "rev-parse", "HEAD")[1]
    w.check("the holder lands", (prepared, rc, w.read_ref(FX_MAIN)) == (0, 0, tip), (prepared, rc))
    w.check("the other exits 6 having pushed nothing", second == "6" and "build:%s holds it" % FX_BUILD in said, said[-300:])
    w.check("the ticket is gone after the first's exit", w.read_ref(FX_TICKET) == "", w.read_holder())
    w.run_push_main(w.b, "--prepare", "--slug", FX_TWO)
    rc = w.run_push_main(w.b, "--land", "--slug", FX_TWO)[0]
    w.check("the second then lands", rc == 0 and w.read_ref(FX_MAIN) == read_git(w.b, "rev-parse", "HEAD")[1], rc)


def check_turn_released(w):
    """AC6: a landing refused at the carry check, one that lost a race and one that landed ungated each leave no
    ticket through `land`; and an `INT` inside the push leaves it until the lander exits."""
    w.write_lander_clone(w.a, FX_BUILD)
    run_fixture_git(w.a, "checkout", "-q", "main")
    write_fixture_commit(w.a, {"memory/builds/%s/own.txt" % FX_TWO: "foreign\n"}, "TOOL-%s-1: foreign" % FX_TWO)
    run_fixture_git(w.a, "checkout", "-q", "-B", "branch/%s-run" % FX_BUILD, "main")
    write_fixture_commit(w.a, {"memory/builds/%s/own.txt" % FX_BUILD: "over it\n"}, "TOOL-%s-1: over it" % FX_BUILD)
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    kept = w.read_holder()
    rc, said = w.run_verb(w.a, "land", "--build", FX_BUILD)
    w.check("refused at the carry check, the ticket --prepare kept is given back",
            (rc, kept, w.read_ref(FX_TICKET)) == (4, "build:" + FX_BUILD, "") and "lander exit 1" in said,
            (rc, kept, w.read_holder()))
    run_fixture_git(w.a, "checkout", "-q", "main")
    run_fixture_git(w.a, "reset", "-q", "--hard", FIXTURE_REMOTE + "/main")
    run_fixture_git(w.a, "checkout", "-q", "-B", "branch/%s-run" % FX_BUILD, "main")
    write_fixture_commit(w.a, {"memory/builds/%s/own.txt" % FX_BUILD: "again\n"}, "TOOL-%s-1: again" % FX_BUILD)
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    w.write_once(w.a, 'cd "%s" && git commit -q --allow-empty -m "TOOL-%s-2: raced"' % (w.b.as_posix(), FX_TWO),
                 'git push -q --no-verify %s HEAD:refs/heads/main' % FIXTURE_REMOTE)
    rc, said = w.run_verb(w.a, "land", "--build", FX_BUILD)
    w.check("refused at a race, no ticket is left", (rc, w.read_ref(FX_TICKET)) == (4, "") and " · refused · " in said,
            (rc, w.read_holder()))
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    w.bar.write_text("mute", encoding="utf-8")
    rc, said = w.run_verb(w.a, "land", "--build", FX_BUILD)
    w.check("landed with no allow record, no ticket is left",
            (rc, w.read_ref(FX_TICKET)) == (0, "") and "landed-ungated · lander exit 4" in said, (rc, w.read_holder()))
    write_fixture_commit(w.a, {"memory/builds/%s/own.txt" % FX_BUILD: "signalled\n"}, "TOOL-%s-1: signalled" % FX_BUILD)
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    w.bar.write_text("default", encoding="utf-8")
    w.write_once(w.a, ': > "%s/in"' % w.top.as_posix(),
                 'for ((i = 0; i < 300; i++)); do [ -f "%s/go" ] && break; sleep 0.1; done' % w.top.as_posix())
    write_fixture_files(w.top, {"signal.sh": FX_SIGNAL})
    script = KIT.parent / LANDER
    argv = [resolve_bash(script), *(path.as_posix() for path in (w.top / "signal.sh", w.a, script, w.hub, w.top))]
    p = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8", errors="replace",
                       env=read_clean_env(), timeout=WAIT_BOUND_S)
    lines = p.stdout.replace("\r", "").splitlines()
    w.check("an INT inside the push keeps the ticket until the lander exits",
            lines == ["during holder: build:" + FX_BUILD, "exit 0"] and w.read_ref(FX_TICKET) == "", (lines, w.read_holder()))


def check_stale_holder(w):
    """AC7: the ticket passes to another build between a's fence and its push, inside the hook."""
    w.write_lander_clone(w.a, FX_BUILD)
    w.write_lease(FX_BUILD)
    prepared = w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)[0]
    before = [w.read_ref(r) for r in (FX_MAIN, "refs/gov/leases/%s/build" % FX_BUILD)]
    own = w.read_ref(FX_TICKET)
    stolen = w.write_ticket("build:" + FX_TWO)
    run_fixture_git(w.hub, "update-ref", FX_TICKET, own)
    w.write_once(w.a, 'git --git-dir="%s" update-ref %s %s' % (w.hub.as_posix(), FX_TICKET, stolen))
    rc, said = w.run_push_main(w.a, "--land", "--slug", FX_BUILD)
    after = [w.read_ref(r) for r in (FX_MAIN, "refs/gov/leases/%s/build" % FX_BUILD)]
    w.check("the push carried a fence", "push-main: fence — refs/gov/leases/%s/build" % FX_BUILD in said, prepared)
    w.check("the push is rejected whole", rc != 0 and before == after, (rc, before == after))
    named = next((ln for ln in said.splitlines() if "turn was taken over while it pushed: " in ln), "no such line")
    w.check("the line names the ticket's new holder", "pushed: build:%s holds" % FX_TWO in named, named)
    w.check("it reads as a race, never unfenced", "push-main: push rejected" in said and "unfenced" not in said, rc)
    w.check("the new holder keeps its ticket", w.read_ref(FX_TICKET) == stolen, w.read_holder())


def check_no_turn(w):
    """AC8: a landing with no queue to ask says so once and lands as it did."""
    w.write_lander_clone(w.a, FX_BUILD, loop_kit=False)
    why = "RUN_CLAIMS reads 'off'" if w.case == "no-turn-claims-off" else "no loop kit holding deploy_items.py"
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    rc, said = w.run_push_main(w.a, "--land", "--slug", FX_BUILD)
    lines = [ln for ln in said.splitlines() if ln.startswith("push-main: no landing turn — ")]
    w.check("one line says why", len(lines) == 1 and why in lines[0], lines)
    w.check("it lands", rc == 0 and w.read_ref(FX_MAIN) == read_git(w.a, "rev-parse", "HEAD")[1], rc)


def check_admission_refused(w):
    """DEPL-dShippedRelease-72 AC2: a `landing.order` its row refuses is an exit 2 naming the key, never an answer, and
    the lander, asking the same `admit`, lands nothing on it. Once a valid revision precedes the refused one, so `land`
    reads its other key, it waits as `ADMISSION_ERROR` and writes no exit row, since no gate judged the tree (DEPL-dShippedRelease-71).
    The build is queued as by a node that read its parents ahead of that revision, whose key none reads under it."""
    from unittest import mock
    with mock.patch.dict(globals(), {"test_parents_admit": lambda *_args: True}):
        w.write_queue(FX_BUILD)
    rc, said = w.run_verb(w.a, "admit", "--slug", FX_BUILD)
    w.check("a refused policy value exits 2 and names its key", rc == EXIT_REFUSED and "landing.order" in said and
            "admitted" not in said and "not yet" not in said, (rc, said.strip()))
    w.write_lander_clone(w.a, FX_BUILD)
    prior = w.read_ref(FX_MAIN)
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    rc, said = w.run_push_main(w.a, "--land", "--slug", FX_BUILD)
    w.check("the lander exits 1 on it, naming the exit and the key, nothing pushed", rc == 1 and "admit exit 2" in said and
            "landing.order" in said and w.read_ref(FX_MAIN) == prior, rc)
    for order in ("first-verified", "nonsense"):
        write_fixture_commit(w.b, {".governance/policy.toml": '[landing]\norder = "%s"\n' % order}, "policy")
    run_fixture_git(w.b, "push", "-q", FIXTURE_REMOTE, "HEAD:main")
    w.run_push_main(w.a, "--release", "--slug", FX_BUILD)
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    rc, said = w.run_verb(w.a, "land", "--build", FX_BUILD)
    left = [e["left"] for e in read_queue_entries(w.a)[2]]
    w.check("land waits on it and the build keeps its place", rc == 3 and left == ["", ""] and " · %s · " % ADMISSION_ERROR in said.splitlines()[-1],
            (rc, left, said.splitlines()[-1]))


def check_admission_unanswered(w):
    """DEPL-dShippedRelease-72 AC2: the remote gone before the queue's read, before the leases' and before the tip's is
    the exit 4 each time, over a build the queue admits while the remote answers."""
    from unittest import mock
    w.write_queue(FX_BUILD)
    rc, said = w.run_verb(w.a, "admit", "--slug", FX_BUILD)
    w.check("the remote answering, the build is admitted", rc == EXITS["land"], (rc, said.strip()))
    live, gone = w.hub.as_posix(), (w.top / "gone.git").as_posix()
    real = run_queue_driver
    for answered, read in enumerate(("the landing queue does not read", "the build leases do not read",
                                     "the advertised tip is unread")):
        run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, live if answered else gone)
        calls = []

        def run_counted(root, script, *args):
            """The driver's call, the remote taken away once `answered` of them have been answered."""
            got = real(root, script, *args)
            calls.append(script)
            if len(calls) == answered:
                run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, gone)
            return got
        with mock.patch.dict(globals(), {"run_queue_driver": run_counted}):
            rc, said = w.run_verb(w.a, "admit", "--slug", FX_BUILD)
        w.check("gone after %d read(s) it exits 4" % answered, rc == EXIT_UNANSWERED and
                "admit — %s · unreachable · %s: " % (FX_BUILD, read) in said, (rc, said.strip()))


#: What a stub `admit` exits with, against the exits of `--land` and of the attended landing, the class each records and
#: a needle of the lander's line. 1 is a traceback, 2 a refused read, 7 an exit nobody defined.
ADMISSION_EXITS = ((1, 1, 1, ADMISSION_ERROR, "admit exit 1"), (2, 1, 1, ADMISSION_ERROR, "admit exit 2"),
                   (7, 1, 1, ADMISSION_ERROR, "admit exit 7"), (4, 3, 2, "unreachable", "admit exit 4"),
                   (3, 5, 5, "held", "(exit 5)"))


def check_admission_exits(w):
    """DEPL-dShippedRelease-72 AC1 and AC3: `admit` stubbed beside the lander, each exit but 0 stopping both landings
    with nothing pushed and its class recorded, a held one alone giving the ticket back; then 0, which lands."""
    w.write_lander_clone(w.a, FX_BUILD)
    prior = w.read_ref(FX_MAIN)

    def run_stubbed(code, *argv):
        """`run_recorded_lander` over an `admit` that exits `code`."""
        w.write_admit_stub(w.a, code)
        return w.run_recorded_lander(w.a, *argv)
    for code, owed, _attended, cls, needle in ADMISSION_EXITS:
        w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
        rc, said, got = run_stubbed(code, "--land", "--slug", FX_BUILD)
        w.check("--land over an admit exit %d exits %d, %s" % (code, owed, cls), (rc, got) == (owed, cls) and needle in said
                and "admit stub ['admit', '--slug', '%s']" % FX_BUILD in said, (rc, got))
        w.check("nothing is pushed, and the ticket is %s" % ("given back" if cls == "held" else "kept"),
                (w.read_ref(FX_MAIN), w.read_holder()) == (prior, "" if cls == "held" else "build:" + FX_BUILD),
                w.read_holder())
    w.run_push_main(w.a, "--release", "--slug", FX_BUILD)
    run_fixture_git(w.a, "checkout", "-q", "-B", "main", "HEAD")
    for code, _land, owed, cls, needle in ADMISSION_EXITS:
        rc, said, got = run_stubbed(code, "--slug", FX_BUILD)
        w.check("the attended landing over an admit exit %d exits %d, %s, nothing pushed" % (code, owed, cls),
                (rc, got, w.read_ref(FX_MAIN), w.read_ref(FX_TICKET)) == (owed, cls, prior, "") and needle in said, (rc, got))
    rc = run_stubbed(0, "--slug", FX_BUILD)[0]
    tip = read_git(w.a, "rev-parse", "HEAD")[1]
    w.check("an admit exit 0 lands", rc == 0 and w.read_ref(FX_MAIN) == tip != prior, rc)


def check_admission_no_python(w):
    """DEPL-dShippedRelease-72 S1: every launcher name the lander tries is a stub that runs nothing, so nothing can ask
    the queue, and both landings stop with exit 1 and nothing pushed. The clone is prepared while a python resolves.
    A later stage refuses for want of a python too, so the line owed is the one that names the queue."""
    w.write_lander_clone(w.a, FX_BUILD)
    prior, stubs = w.read_ref(FX_MAIN), w.top / "no-python"
    names = ("python3", "python", "py")
    write_fixture_files(stubs, {name: "#!/usr/bin/env bash\nexit 49\n" for name in names})
    for name in names:
        (stubs / name).chmod(0o755)
    path = str(stubs) + os.pathsep + os.environ["PATH"]
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    for landing, argv in (("--land", ["--land"]), ("the attended landing", [])):
        if not argv:
            w.run_push_main(w.a, "--release", "--slug", FX_BUILD)
            run_fixture_git(w.a, "checkout", "-q", "-B", "main", "HEAD")
        rc, said, got = w.run_recorded_lander(w.a, *argv, "--slug", FX_BUILD, PATH=path)
        w.check("%s with no python exits 1, %s, nothing pushed" % (landing, ADMISSION_ERROR),
                (rc, got, w.read_ref(FX_MAIN)) == (1, ADMISSION_ERROR, prior) and
                "the landing queue could not be asked about '%s', no usable python launcher" % FX_BUILD in said, (rc, got))


#: Each class's plant: the outcome and exit `land` owes, the lander's exit, and the class the record holds.
CLASS_PLANTS = {"class-gated": ("landed-gated", 0, 0, "landed-gated"),
                "class-ungated": ("landed-ungated", 0, 0, "landed-ungated"),
                "class-held-already": ("already-held", 0, 0, "landed-gated"), "class-refused": ("refused", 4, 1, "refused"),
                "class-unreachable": ("unreachable", 3, 3, "unreachable"), "class-queue": ("held", 3, 5, "held"),
                "class-turn": ("held", 3, 6, "held"), "class-argument": ("argument", 2, 2, None)}


def check_landing_class(w):
    """AC9, AC10 and AC11: one class driven through `land`, its route off the item's row, its record read back, and a
    landed one read from the clone that never landed it."""
    outcome, owed, exited, cls = CLASS_PLANTS[w.case]
    w.write_lander_clone(w.a, FX_BUILD)
    prior = w.read_ref(FX_MAIN)
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    sha = read_git(w.a, "rev-parse", "HEAD")[1]
    w.bar.write_text({"class-refused": "red", "class-ungated": "stub"}.get(w.case, "default"), encoding="utf-8")
    if w.case == "class-held-already":
        w.run_push_main(w.a, "--land", "--slug", FX_BUILD)
        landed = resolve_outcome_path(sha, w.a).read_text(encoding="utf-8")
    if w.case == "class-queue":
        w.write_queue(FX_TWO)
    if w.case == "class-turn":
        w.write_ticket("build:" + FX_TWO)
    if w.case == "class-unreachable":
        run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, (w.top / "gone.git").as_posix())
    if w.case == "class-argument":
        run_fixture_git(w.a, "config", "core.hooksPath", (w.top / "a").as_posix())
    rc, said = w.run_verb(w.a, "land", "--build", FX_BUILD)
    from loop_lib import read_definition, read_item_rows
    route = next(r["routes"][outcome] for r in read_item_rows(*read_definition(KIT)) if r["tag"] == LAND_ITEM)
    w.check("land answers the class and its route", rc == owed and "%s — %s · %s · %s · lander exit %d · route %s" % (
        SAY_LAND, FX_BUILD, sha[:8], outcome, exited, route) in said, (rc, said.splitlines()[-1]))
    if w.case == "class-queue":
        w.check("a landing the queue holds gives its ticket back", w.read_ref(FX_TICKET) == "", w.read_holder())
    if outcome == "held":
        w.check("one landing-turn wait is declared", " · wait — landing-turn · main · %s · deadline " % FX_BUILD in said,
                said.splitlines()[-1])
    if cls is None:
        w.check("an argument refusal leaves no record", read_outcome_stamp(sha, w.a) is None, read_outcome_stamp(sha, w.a))
        return
    got = dict(ln.split(": ", 1) for ln in w.run_verb(w.a, "outcome", sha)[1].splitlines())
    w.check("outcome prints the class", (got["class"], got["from"]) == (cls, "record"), got)
    if w.case == "class-held-already":
        w.check("DEPL-dShippedRelease-78 S52: the record of the landing stands whole, with what the second run found beside it", resolve_outcome_path(
            sha, w.a).read_text(encoding="utf-8") == landed + "again: nothing-pushed\n", got)
    if outcome in ("landed-gated", "landed-ungated", "already-held"):
        first = got["landing_prior_tip"]
        w.check("the prior tip is the tip before the push", first == prior != sha, first[:8])
        other = dict(ln.split(": ", 1) for ln in w.run_verb(w.b, "outcome", sha)[1].splitlines())
        w.check("a second node reads it landed-ungated and derives the same tip", (other["class"], other["from"], other[
            "landing_prior_tip"], other["prior-source"]) == ("landed-ungated", "remote", prior, PRIOR_DERIVED), other)


#: The invocations of the lander's `--records-after-close` that are no call of it, and the whole line each is refused with.
LATE_USAGE = ((("--land", "--slug", FX_BUILD, "--records-after-close", "--records-after-close"),
               "push-main: --records-after-close is given twice."),
              (("--slug", FX_BUILD, "--records-after-close"), "push-main: --records-after-close is --land's alone: push-main.sh "
               "--land --slug <slug> --records-after-close"),
              (("--prepare", "--slug", FX_BUILD, "--records-after-close"), "push-main: --records-after-close is --land's alone: "
               "push-main.sh --land --slug <slug> --records-after-close"),
              (("--land", "--records-after-close"), "push-main: --land needs --slug <slug>, a build-folder name: a letter, then "
               "letters, digits or dashes: ''"))


def check_late_refusals(w):
    """DEPL-dShippedRelease-68 AC2 and DEPL-dShippedRelease-94 AC3: `--land --records-after-close` over a prepared merge of
    records alone, a landing record naming the build. A call of another shape is an argument refusal. Of a landing that deferred
    nothing, no lease on the remote and a live one; an answer about the lease that failed, and one of exit 0 the lander does not
    know; of a landing that carries a unit forward, a lease handed over before the turn and this session's before the push, and
    a product file in the range under one still handed over; and no loop kit beside the lander are each refused with exit 1, one
    line saying why and the remote's tip where it was. All but the fifth leave the turn that `--prepare` took untouched."""
    carried = w.read_ref(FX_MAIN)
    w.write_landed(FX_BUILD)
    run_fixture_git(w.a, "fetch", "-q", FIXTURE_REMOTE)
    w.write_lander_clone(w.a, FX_BUILD)
    prior = w.read_ref(FX_MAIN)
    for argv, line in LATE_USAGE:
        rc, said = w.run_push_main(w.a, *argv)
        w.check("%s exits 2" % " ".join(argv), rc == 2 and said.splitlines() == [line], (rc, said))

    def write_landing(sha):
        """The landing record of `sha` on the hub, the build's one."""
        w.write_hub_commit("%s/%s" % (LANDING_NS, sha), render_landing_body({
            "sha": sha, "builds": FX_BUILD, "units": "TOOL-%s-1" % FX_BUILD, "outcome": "landed-gated", "pre-push": "plant",
            "closes": "at-landing", "record-epoch": EPOCH_NONE, **LANDING_UNSET}))
    write_landing(prior)
    run_fixture_git(w.a, "reset", "-q", "--hard", FIXTURE_REMOTE + "/main")
    write_fixture_commit(w.a, {"memory/builds/%s/note.md" % FX_BUILD: "late\n"}, "records(%s): late\n\nPass: none" % FX_BUILD)
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    turn = w.read_ref(FX_TICKET)
    kits = w.render_launchers()
    loop, lease = next(p for p in kits if p.endswith("/" + pathlib.Path(__file__).name)), "refs/gov/leases/%s/build" % FX_BUILD
    said_by = "its lease does not let them by, late-records exit %%d: late-records — %s · %%s" % FX_BUILD
    finished = "refused · its build lease reads '%s', not terminal, and its newest landing hands no unit to another run"

    def run_late(label, why, moved=False):
        """One landing under the flag, refused with `why` in its line, the turn renewed first where `moved`."""
        rc, said, cls = w.run_recorded_lander(w.a, "--land", "--slug", FX_BUILD, "--records-after-close")
        lines = [ln for ln in said.splitlines() if ln.startswith("push-main: --records-after-close refused for ")]
        w.check("%s is refused, exit 1, nothing pushed" % label, (rc, cls, w.read_ref(FX_MAIN), lines) == (1, "refused", prior, [
            "push-main: --records-after-close refused for '%s', so nothing was pushed (exit 1): %s" % (FX_BUILD, why)]) and
            moved == (w.read_ref(FX_TICKET) != turn), (rc, cls, lines or said[-300:]))
    run_late("a build with no lease", said_by % (1, finished % LEASE_NONE))
    w.write_lease(FX_BUILD)
    held = w.read_ref(lease)
    run_late("a live lease", said_by % (1, finished % LEASE_LIVE))
    for label, code, answer in (("a lease that was not read", 1, "refused · the remote did not answer"),
                                ("an answer of exit 0 the lander does not know", 0, "let by")):
        write_fixture_files(w.a, {loop: "import sys\nsys.stdout.reconfigure(encoding='utf-8')\nprint('late-records — %s · %s')\n"
                                  "sys.exit(%d)\n" % (FX_BUILD, answer, code)})
        run_late(label, said_by % (code, answer))
    run_fixture_git(w.hub, "update-ref", "-d", "%s/%s" % (LANDING_NS, prior))
    write_landing(carried)
    w.write_lease(FX_BUILD, LEASE_HANDED)
    # the first ask's last read, then the lease taken by this session: the second ask is over another holder than the first
    write_fixture_files(w.a, {loop: "import atexit, subprocess, sys\nif sys.argv[1] == 'records-landing':\n    atexit.register("
                              "subprocess.run, %r)\n%s" % (["git", "--git-dir", w.hub.as_posix(), "update-ref", lease, held], kits[loop])})
    run_late("a lease handed over at the first ask and this session's at the second", said_by % (
        1, "refused · this session holds its build lease, so the landing without the flag is its route"), moved=True)
    turn = w.read_ref(FX_TICKET)
    write_fixture_files(w.a, {loop: kits[loop]})
    w.write_lease(FX_BUILD, LEASE_HANDED)
    write_fixture_commit(w.a, {"product.txt": "x\n"}, "records(%s): x\n\nPass: none" % FX_BUILD)
    run_late("DEPL-dShippedRelease-94 AC3: a product file in the range under a released lease", "HEAD is not its records alone, "
             "records-landing exit 1: records-landing — %s · no "
             "landing of records alone" % FX_BUILD)
    (w.a / loop).unlink()
    run_late("a lander with no loop kit beside it", "no loop kit holding deploy_items.py beside this lander")


def check_attended_landing(w):
    """DEPL-dShippedRelease-150: the attended landing, which takes no `--land`, over a default green bar records
    `landed-gated` with the run id its push's hook wrote, under the commit it pushed: once with the branch left alone,
    and once with a commit made on it inside the push, which the record is not about."""
    w.write_lander_clone(w.a, FX_BUILD)
    run_fixture_git(w.a, "checkout", "-q", "-B", "main", "HEAD")
    for when, moves in (("the branch left alone", False), ("a commit made on the branch inside the push", True)):
        prior = w.read_ref(FX_MAIN)
        write_fixture_commit(w.a, {"memory/builds/%s/own.txt" % FX_BUILD: when + "\n"}, "TOOL-%s-1: %s" % (FX_BUILD, when))
        if moves:
            w.write_once(w.a, 'cd "%s" && git commit -q --allow-empty -m "TOOL-%s-1: later"' % (w.a.as_posix(), FX_BUILD))
        rc = w.run_push_main(w.a, "--slug", FX_BUILD)[0]
        sha = w.read_ref(FX_MAIN)
        w.check("the attended landing lands, " + when, rc == 0 and sha != prior and
                moves == (read_git(w.a, "rev-parse", "HEAD")[1] != sha), (rc, sha[:8]))
        got = read_landing_outcome(sha, w.a)
        w.check("its record is gated and names the hook's run",
                [got.get(k) for k in ("from", "class", "allow", "run", "bar", "landing_prior_tip")] ==
                ["record", "landed-gated", sha, "plant", "default", prior], got)


def check_attended_held(w):
    """The closing review's M2: the attended landing from a main that holds nothing the remote lacks, with two builds queued from their run
    branch. Held back by the queue, and then by the ticket, it records `held` and writes no exit row, though the remote holds the commit it
    stood on. Admitted, it finds nothing to push, and the entry of the build stands: main never held the commit that queued it."""
    w.write_lander_clone(w.a, FX_BUILD)
    w.write_queue(FX_BUILD, FX_TWO)
    run_fixture_git(w.a, "checkout", "-q", "-B", "main", FIXTURE_REMOTE + "/main")
    stood = w.read_ref(FX_QUEUE)

    def run_attended(slug):
        rc, said, cls = w.run_recorded_lander(w.a, "--slug", slug)
        return rc, cls, w.read_ref(FX_QUEUE) == stood, [e["left"] for e in read_queue_entries(w.b)[2]]
    got = run_attended(FX_TWO)
    w.check("held back by the queue it is held, and no build leaves the queue", got == (5, "held", True, ["", ""]), got)
    w.write_ticket("build:" + FX_TWO)
    got = run_attended(FX_BUILD)
    w.check("held back by the ticket it is held, and no build leaves the queue", got == (6, "held", True, ["", ""]), got)
    run_fixture_git(w.hub, "update-ref", "-d", FX_TICKET)
    got = run_attended(FX_BUILD)
    w.check("admitted with nothing to push it says so, and its build keeps its place", got == (0, "nothing-pushed", True, ["", ""]), got)


def check_landed_again(w):
    """The closing review's M7 over a full landing: `--land` run once more on the landed commit, still the tip, after the build's next run
    queued. The entry of the commit that landed, which stands as a lander that died ahead of its exit row leaves it, goes by that commit;
    the next run's keeps its place, and is no longer behind any."""
    w.write_lander_clone(w.a, FX_BUILD)
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    sha, tree = (read_git(w.a, "rev-parse", name)[1] for name in ("HEAD", "HEAD^{tree}"))
    run_fixture_git(w.a, "push", "-q", "--no-verify", FIXTURE_REMOTE, "HEAD:main")
    w.write_lease(FX_BUILD)
    print(write_queue_entry(FX_BUILD, tree, sha, w.a))
    nxt = write_fixture_commit(w.a, {"memory/builds/%s/own.txt" % FX_BUILD: "the next run\n"}, "TOOL-%s-1: more" % FX_BUILD)
    print(write_queue_entry(FX_BUILD, read_git(w.a, "rev-parse", "HEAD^{tree}")[1], nxt, w.a))
    w.write_queue(FX_TWO)
    run_fixture_git(w.a, "reset", "-q", "--hard", sha)
    for turn, owed in (("once", " left the queue, " + LEFT_CONTAINED), ("twice", " · no entry to leave")):
        rc, said, cls = w.run_recorded_lander(w.a, "--land", "--slug", FX_BUILD)
        entries = [(e["slug"], e["left"]) for e in read_queue_entries(w.b)[2]]
        w.check("landed again %s it takes out the entry of the landed commit alone" % turn, (rc, cls) == (0, "nothing-pushed") and owed in said and
                entries == [(FX_BUILD, LEFT_CONTAINED), (FX_BUILD, ""), (FX_TWO, "")], (rc, cls, entries, said.splitlines()[-1]))
    order = [w.run_verb(w.b, "admit", "--slug", slug)[0] for slug in (FX_BUILD, FX_TWO)]
    w.check("and the next run is the head", order == [0, 3], order)
    got = [w.run_verb(w.a, "queue-exit", "--slug", FX_BUILD, *argv)[0] for argv in (
        ("--why", LEFT_CONTAINED), ("--sha", sha, "--why", LEFT_LANDED), ("--sha", sha, "--tree", tree, "--why", LEFT_CONTAINED))]
    w.check("the reason and the commit go together, and with no tree", got == [EXIT_REFUSED] * 3, got)


def check_attended_lost(w):
    """DEPL-dShippedRelease-151: the remote gone after the attended landing's fetch, its push failed with no verdict of the
    hook: the record of the commit it pushed reads `unreachable`, as `--land`'s does, and never `refused`."""
    w.write_lander_clone(w.a, FX_BUILD)
    prior = w.read_ref(FX_MAIN)
    w.bar.write_text("lost", encoding="utf-8")
    lose = 'cd "%s" && git remote set-url %s "%s"' % (w.a.as_posix(), FIXTURE_REMOTE, (w.top / "gone.git").as_posix())
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    for landing, argv in (("--land", ["--land"]), ("the attended landing", [])):
        if not argv:
            run_fixture_git(w.a, "remote", "set-url", FIXTURE_REMOTE, w.hub.as_posix())
            w.run_push_main(w.a, "--release", "--slug", FX_BUILD)
            run_fixture_git(w.a, "checkout", "-q", "-B", "main", "HEAD")
        w.write_once(w.a, lose)
        rc, said, got = w.run_recorded_lander(w.a, *argv, "--slug", FX_BUILD)
        w.check("%s over a remote gone inside its push exits 1, unreachable, nothing pushed" % landing,
                (rc, got, w.read_ref(FX_MAIN)) == (1, "unreachable", prior) and "could not reach" in said, (rc, got))


def check_outcome_remote(w):
    """DEPL-dShippedRelease-70 AC1, AC2 and AC3: `outcome` where no node holds a record of the commit, a later landing on
    top each time: the landed commit, one that never left its run branch, and a landed one behind a dead remote."""
    w.write_lander_clone(w.a, FX_BUILD)
    prior = w.read_ref(FX_MAIN)
    w.run_push_main(w.a, "--prepare", "--slug", FX_BUILD)
    sha = read_git(w.a, "rev-parse", "HEAD")[1]
    nodes = (("the node that made it", w.a), ("a second node", w.b))
    if w.case == "outcome-unlanded":
        run_fixture_git(w.a, "push", "-q", FIXTURE_REMOTE, "HEAD:refs/heads/branch/%s-run" % FX_BUILD)
    else:
        landed = w.run_push_main(w.a, "--land", "--slug", FX_BUILD)[0]
        path = resolve_outcome_path(sha, w.a)
        w.check("the lander left a record, deleted here", landed == 0 and path.is_file(), (landed, path.name[:8]))
        path.unlink(missing_ok=True)
    w.write_landed(FX_TWO)
    w.check("a later landing is the tip", w.read_ref(FX_MAIN) not in (sha, prior), w.read_ref(FX_MAIN)[:8])
    owed = (1, UNLANDED, "-") if w.case == "outcome-unlanded" else (0, "landed-ungated", prior)
    for name, clone in nodes:
        rc, said = w.run_verb(clone, "outcome", sha)
        got = dict(ln.split(": ", 1) for ln in said.splitlines() if ": " in ln)
        w.check("%s reads %s, exit %d" % (name, owed[1], owed[0]), got.get("from") == "remote" and
                (rc, got.get("class"), got.get("landing_prior_tip")) == owed, (rc, got))
    if w.case == "outcome-unlanded":
        rc, said = w.run_verb(w.b, "landing-body", FX_BUILD, sha)
        w.check("no landing record is rendered for it", rc == 1 and said.strip() == "landing — %s · refused · its outcome is %s" % (
            sha[:8], UNLANDED), (rc, said.strip()))
    if w.case == "outcome-dead-remote":
        for name, clone in nodes:
            run_fixture_git(clone, "remote", "set-url", FIXTURE_REMOTE, (w.top / "gone.git").as_posix())
            rc, said = w.run_verb(clone, "outcome", sha)
            w.check("%s reads no class off a dead remote" % name, rc == EXIT_REFUSED and "class: " not in said and
                    "did not answer" in said, (rc, said.strip()))


def check_git_unanswered(w):
    """The closing review's M4: each of the five reads whose empty answer says something, that one call failed as git fails one: an exit
    128 and no output. The verb ends 2, names the read, and writes nothing, where the same call answered goes on."""
    from unittest import mock
    real, wrote, folder = read_git, [], "memory/builds/%s/reviews/" % FX_BUILD
    w.write_queue(FX_BUILD)

    def run_unanswered(test, *argv, **patches):
        """`(exit, output)` of the verb `argv` in the clone `a`, whole, and then with the git reads that `test` is true of failed."""
        got = []
        for fails in (lambda args: False, test):
            with mock.patch.dict(globals(), {**patches, "read_git": lambda root, *args, **more: (128, "") if fails(args) else real(
                    root, *args, **more)}):
                got.append(w.run_verb(w.a, *argv))
        return got

    def check_named(label, verb, held, got):
        w.check("%s ends 2 on a git %s that failed, and says so" % (label, verb), got[1][0] == EXIT_REFUSED and
                "refused · git %s did not answer, exit 128" % verb in got[1][1] and held, got)
    main = read_git(w.a, "rev-parse", "HEAD")[1]
    run_fixture_git(w.a, "checkout", "-q", "-B", "branch/%s-run" % FX_BUILD)
    write_fixture_commit(w.a, {"own.txt": "the build's work\n"}, "TOOL-%s-1: work" % FX_BUILD)
    run_fixture_git(w.a, "checkout", "-q", "--detach", main)
    run_fixture_git(w.a, "merge", "-q", "--no-ff", "-m", "prepared", "branch/%s-run" % FX_BUILD)
    write_fixture_commit(w.a, {"above.txt": "nobody judged it\n"}, "TOOL-%s-1: above the merge" % FX_BUILD)
    got = run_unanswered(lambda args: args[0] == "diff", "current", FX_BUILD, run_kit_verb=lambda *_args: (
        0, ["verdict: planted · GREEN · fx"]), write_comparison=lambda fields, _root: wrote.append(fields["result"]) or "noted")
    check_named("current, a product commit above its merge", "diff", got[0][0] == 1 and wrote == ["stale"], (*got, wrote))

    run_fixture_git(w.a, "checkout", "-q", "-B", "branch/%s-run" % FX_BUILD, main)
    record = {folder + "2026-01-01-review-TOOL-%s-1-landing.md" % FX_BUILD: "a record\n"}
    write_fixture_files(w.a, {**record, "stray.txt": "x\n"})
    got = run_unanswered(lambda args: args[0] == "status" and ":(top)" in args, "landing-records", FX_BUILD, main)
    check_named("landing-records over a stray file", "status", "the tree is not clean: ?? stray.txt" in got[0][1] and main == read_git(
        w.a, "rev-parse", "HEAD")[1], got)
    (w.a / "stray.txt").unlink()
    with mock.patch.dict(globals(), {"read_git": lambda root, *args, **more: (128, "") if args[0] == "status" and args[-1].startswith(
            ":(top,glob)") else real(root, *args, **more)}):
        failed = w.run_verb(w.a, "landing-records", FX_BUILD, main)
    held = main == read_git(w.a, "rev-parse", "HEAD")[1] and run_fixture_git(w.a, "status", "--porcelain") != ""
    whole = w.run_verb(w.a, "landing-records", FX_BUILD, main)
    check_named("landing-records over a review record it owes", "status", held and whole[0] == 0 and main != read_git(
        w.a, "rev-parse", "HEAD")[1], (whole, failed))

    w.write_hub_commit("%s/%s" % (LANDING_NS, main), render_landing_body({
        "sha": main, "builds": FX_BUILD, "units": "TOOL-%s-1" % FX_BUILD, "outcome": "landed-gated", "pre-push": "plant",
        "closes": "at-landing", "record-epoch": EPOCH_NONE, **LANDING_UNSET}))
    at = run_queue_driver(w.a, READ_LANDING_SH, main)[1][-1].removeprefix("tip ")
    got = run_unanswered(lambda args: args[0] == "for-each-ref", "landing-carries", main, "--at", at,
                         read_landing_prior=lambda sha, _root: (sha, True))
    check_named("landing-carries", "for-each-ref", got[0][0] == 0 and " · 0 commit(s)" in got[0][1] and ".." not in got[1][1], got)
    tip = w.read_ref(FX_QUEUE)
    with mock.patch.dict(globals(), {"read_git": lambda root, *args, **more: (128, "") if args[:2] == ("log", "--first-parent") else real(
            root, *args, **more)}):
        failed = w.run_verb(w.a, "queue-exit", "--slug", FX_BUILD, "--why", LEFT_REFUSED)
    held = w.read_ref(FX_QUEUE) == tip
    whole = w.run_verb(w.a, "queue-exit", "--slug", FX_BUILD, "--why", LEFT_REFUSED)
    check_named("queue-exit over a standing entry", "log", held and whole[0] == 0 and " left the queue, refused" in whole[1], (whole, failed))


def check_record_path(w):
    """The closing review's M1: a landing record whose `builds` or `units` climbs out of the repository is refused at its read, so no verb
    writes by it. One that got past that read writes nothing either, by the path itself. And a record that `write_landing_report` has just
    written is taken away where its disposal does not end 0, but for one the landing's `review` names by then."""
    from unittest import mock
    sha, unit, outside = read_git(w.a, "rev-parse", "HEAD")[1], "TOOL-%s-1" % FX_BUILD, w.top / "outside"
    ref, reviews = "%s/%s" % (LANDING_NS, sha), w.a / "memory/builds" / FX_BUILD / "reviews"
    fields = {"sha": sha, "builds": FX_BUILD, "units": unit, "outcome": "landed-gated", "pre-push": "plant", "closes": "at-landing",
              "record-epoch": EPOCH_NONE, **LANDING_UNSET}
    pinned = {"read_pin_range": lambda *_args: ("1" * 40, PIN_RECORDED)}

    def run_reason(**patches):
        with mock.patch.dict(globals(), {**pinned, **patches}):
            return w.run_verb(w.a, "dispose-with-reason", sha, "--reason", "the review died")
    climbs = {"builds": "../../../outside", "units": "../../../../../outside/x-1"}
    for key, word in climbs.items():
        w.write_hub_commit(ref, render_landing_body({**fields, key: word}))
        got = run_reason()
        w.check("a landing record whose %s climbs out of the repository is refused, and no file is written" % key, got[0] == 1 and
                "landing — %s · refused · " % sha[:8] in got[1] and word in got[1] and not outside.exists() and not reviews.exists(), got)
    got = run_reason(read_landing=lambda *_args: (RECORDED, {**fields, "builds": climbs["builds"]}))
    w.check("and one that was let by is refused by its path, ahead of the write", got[0] == EXIT_REFUSED and
            "names a path outside the reviews of a build, so nothing is written" in got[1] and not outside.exists(), got)
    w.write_hub_commit(ref, render_landing_body(fields))
    got = run_reason(run_review_disposal=lambda *_args: EXIT_REFUSED)
    w.check("a record whose disposal is refused is taken away again", got[0] == EXIT_REFUSED and not list(reviews.glob("*")), got)

    def run_late_disposal(_sha, report, _root):
        """The field's write lands and its answer is lost."""
        w.write_hub_commit(ref, render_landing_body({**fields, "review": "disposed · 1 finding(s) · " + report}))
        return EXIT_REFUSED
    got = run_reason(run_review_disposal=run_late_disposal)
    w.check("but not one that the landing's review names by then", got[0] == EXIT_REFUSED and len(list(reviews.glob("*"))) == 1, got)


#: Each plant of the queue and of the landing: its text, its check, and the world it takes.
LANDING_PLANTS = {
    "two-enqueue": ("two clones appending at once, the one that reads first writing last", check_two_enqueue, {}),
    "queue-first-verified": ("landing.order = first-verified, two builds queued", check_queue_order, {"order": "first-verified"}),
    "queue-default": ("no policy file, two builds queued", check_queue_order, {}),
    "queue-parent-held": ("the first queued build's parent not landed", check_queue_skips, {"parent": FX_PARENT}),
    "queue-spec-run": ("the first queued build a spec run, its parent not landed", check_queue_answer,
                       {"parent": FX_PARENT, "rows": LANDING_ROWS["spec-run-landing"]}),
    "queue-one-closed": ("queue-spec-run on fixtureTwo, one of its two rows CLOSED", check_queue_answer,
                         {"parent": FX_PARENT, "child": FX_TWO, "rows": LANDING_ROWS["spec-run-one-closed"]}),
    "queue-same-tree-admit": ("the first queued build's parent not landed, then admitting the same tree", check_same_tree_admit,
                              {"parent": FX_PARENT}),
    "spec-run-rule": ("a spec run landing past a held parent, over each set of rows the one rule tells apart", check_spec_rule,
                      {"parent": FX_PARENT, "rows": LANDING_ROWS["spec-run-landing"]}),
    "queue-lease-gone": ("the first queued build's lease released", check_queue_skips, {}),
    "head-refused": ("the head's landing refused, its lease live", check_head_refused, {}),
    "head-refused-same-tree": ("the head's landing refused, then run again on the same tree", check_same_tree, {}),
    "refused-direct": ("the head's landing by the lander alone, stopped by admission, then refused by the bar", check_refused_direct, {}),
    "exit-key": ("an exit row for one tree of a build with two others queued", check_exit_key, {}),
    "admit-crash": ("`admit` stubbed to fail beside the lander, under `land`", check_admit_crash, {}),
    "head-held": ("the head's lease held, then live again", check_head_held, {}),
    "owner-leave": ("the owner answering leave-queue on a live head", check_owner_leave, {}),
    "owner-orders-no-order": ("landing.order = owner-orders, no disposition, then land-next", check_owner_orders,
                              {"order": OWNER_ORDER}),
    "owner-orders-hold": ("landing.order = owner-orders, the item answered hold", check_owner_orders, {"order": OWNER_ORDER}),
    "two-nodes-one-turn": ("a second clone landing while the first pushes", check_one_turn, {}),
    "turn-released-on-failure": ("landings refused, raced and ungated, and an INT inside a push", check_turn_released, {}),
    "stale-holder": ("the turn taken over between a landing's fence and its push", check_stale_holder, {}),
    "no-turn-claims-off": ("RUN_CLAIMS off", check_no_turn, {"claims": "off"}),
    "no-turn-no-kit": ("no loop kit beside the lander", check_no_turn, {}),
    "admission-refused": ("landing.order = nonsense", check_admission_refused, {"order": "nonsense"}),
    "admission-unanswered": ("the remote gone before each read `admit` makes of it", check_admission_unanswered, {}),
    "admission-exits": ("`admit` stubbed to each exit beside the lander", check_admission_exits, {}),
    "admission-no-python": ("no python launcher the lander can run", check_admission_no_python, {}),
    "records-after-close": ("the lander's `--records-after-close` where the build's lease is this session's or its landing "
                            "deferred nothing, or more than its records would land", check_late_refusals,
                            {"rows": LANDING_ROWS["spec-run-one-closed"]}),
    "class-attended": ("an attended landing over a default green bar", check_attended_landing, {}),
    "attended-held": ("an attended landing with nothing of its own, held back and then admitted", check_attended_held, {}),
    "landed-again": ("a landed commit landed again once the build's next run queued", check_landed_again, {}),
    "class-attended-lost": ("the remote gone inside a landing's push", check_attended_lost, {}),
    "outcome-buried": ("a landed commit with no outcome record, one later landing on top", check_outcome_remote, {}),
    "outcome-unlanded": ("a commit on its run branch alone, which the default branch does not contain", check_outcome_remote, {}),
    "outcome-dead-remote": ("a landed commit with no outcome record, the remote gone", check_outcome_remote, {}),
    "git-unanswered": ("one git read failed at a time, where an empty answer says something", check_git_unanswered, {}),
    "record-path": ("a landing record that names a folder outside the repository", check_record_path, {}),
    "outcome-shallow": ("a landed commit read in a clone cut above it, and two ids that are none", check_outcome_faults, {}),
    **{case: ("a landing of the class %s" % (row[3] or row[0]), check_landing_class, {}) for case, row in CLASS_PLANTS.items()}}
PLANTS.update({case: row[0] for case, row in LANDING_PLANTS.items()})


#: The plants a self-test runs at once, and the seconds one may take: the dearest took 146 on a loaded node (DEPL-dShippedRelease-78 S12).
SELFTEST_JOBS, PLANT_BOUND_S = 6, 600


def run_landing_plant(top, case, text, check, world):
    """The plant `case`, its `check` run over a world of the keywords `world` at `top` -> 0 where every check of it holds,
    else 1. The fixture is one session on fleet tag `a`, whatever node and session run it, and waits for no ticket."""
    from unittest import mock
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GOV_"))}
    env.update(CLAUDE_CODE_SESSION_ID=FX_SID, GOV_NODE="a", GOV_RUNLOG="0", GOV_LANDING_TICKET_WAIT="0",
               GOV_NODE_HOME=str(top / "node-home"), PYTHONIOENCODING="utf-8")
    with mock.patch.dict(os.environ, env, clear=True):
        print("deploy: fixture · plant %s · %s" % (case, text))
        w = LandingWorld(top, case, **world)
        w.bar.write_text("default", encoding="utf-8")
        check(w)
    print("deploy: fixture · %s · %s" % (case, "MISSED · %d check(s)" % w.missed if w.missed else "held"))
    return 1 if w.missed else 0


def run_landing_fixture(case):
    """The plant `case` of `LANDING_PLANTS` over a scratch world -> `run_landing_plant`'s exit."""
    top = pathlib.Path(tempfile.mkdtemp(prefix="dl-"))
    try:
        return run_landing_plant(top, case, *LANDING_PLANTS[case])
    finally:
        remove_tree(top)


def run_fixture(case, value):
    """The plant `case` built, `read_parent_state`'s answer printed, then the verb run over it -> its exit, and
    the build's parent line as the verb left it. A plant of `HEAD_PLANTS` runs `check_parents_at_head` alone, and one
    of `LANDING_PLANTS` its own check, `wired-row-cut` runs `check_deploy_items_wired` over this tree, `ONE_RULE` runs `check_parents_rule` over every row of `RULE_ROWS`, a row of
    `VERDICT_SETS` `check_verdict_set`, and one of `SITE_PLANTS` the check it names."""
    from unittest import mock
    if case in LANDING_PLANTS:
        return run_landing_fixture(case)
    if case == "status-right-index":
        text = render_fixture_readme(FX_BUILD, "", "OPEN", ("DEFERRED",)).replace(" — a unit](", " — a step of `- run: |`, | CLOSED | or not](")
        held, words = check_row_status(text)
        print("deploy: fixture · %s · %s · %s" % (case, "held" if held else "MISSED", " ".join(words) or "no row"))
        return 0 if held else 1
    if case == ONE_RULE:
        missed = [row[0] for row in RULE_ROWS if not check_parents_rule(*row)]
        print("deploy: fixture · %s · %s" % (case, "MISSED · " + " ".join(missed) if missed else "held"))
        return 1 if missed else 0
    if case in VERDICT_SETS:
        held, why = check_verdict_set(case)
        print("deploy: fixture · %s · %s" % (case, why))
        return 0 if held else 1
    if case == "wired-row-cut":
        rows = (resolve_kit_dir("runtime", "points.py", KIT) / POINTS_FILE).read_text(encoding="utf-8").split("[[adapter]]")
        kept = [row for row in rows if '"%s"' % LAND_ITEM.removeprefix("item.") not in row]
        with tempfile.TemporaryDirectory(prefix="dp-") as top:
            copy = pathlib.Path(top, POINTS_FILE)
            copy.write_text("[[adapter]]".join(kept), encoding="utf-8")
            with mock.patch.dict(globals(), {"read_command_adapters": lambda: read_point_adapters(ADAPTER_POINT, copy)}):
                return check_deploy_items_wired(KIT) if len(kept) == len(rows) - 1 else 0
    if case in SITE_PLANTS:
        source, (check, more) = pathlib.Path(__file__).read_text(encoding="utf-8"), SITE_PLANTS[case]
        held, why = check(source + (more % read_table_sites(source)[0] if "%r" in more else more))
        print("deploy: fixture · %s · %s · %s" % (case, "held" if held else "MISSED", why))
        return 0 if held else 1
    top = pathlib.Path(tempfile.mkdtemp(prefix="dp-"))
    try:
        repo, build = write_deploy_plant(top, case, value)
        print("deploy: fixture · plant %s · %s" % (case, PLANTS[case]))
        if case in HEAD_PLANTS:
            forced = {"test_parent_landed": lambda slug, tip, root: True} if case == "parents-at-head-forced" else {}
            with mock.patch.dict(globals(), forced):
                return check_parents_at_head(build, repo)
        if build != FX_LONE:
            print("deploy: fixture · state %s · link %s" % tuple(x or "none" for x in read_parent_state(FX_PARENT, repo)))
        if case == "parent-wontdo":   # the reader DEPL-dShippedRelease-106 F4 weighed and left: it calls such a build landed
            read_policy_kit()
            import check_policy
            print("deploy: fixture · derive_landed_builds · %s" % (" ".join(check_policy.derive_landed_builds(str(repo), [FX_PARENT])) or "none"))
        rc = main(["parents", "--build", build, "--root", str(repo)])
        readme = (repo / "memory/builds" / build / "README.md").read_text(encoding="utf-8")
        print("deploy: fixture · %s" % next((ln for ln in readme.splitlines() if ln.startswith("parents:")), "parents: none"))
        return rc
    finally:
        remove_tree(top)


def run_plants(argvs):
    """What each of `argvs`, the words of one plant, ended on: a function that prints one's output and answers its exit, as `main`
    does over it. Each plant runs once, in a process of its own, `SELFTEST_JOBS` at once (DEPL-dShippedRelease-78 S12): one after
    another they outlast the leg that runs them. One cut off at `PLANT_BOUND_S` answers no exit a case owes."""
    import concurrent.futures

    def run_plant(argv):
        try:
            p = subprocess.run([sys.executable, str(pathlib.Path(__file__).absolute()), *argv], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, encoding="utf-8", errors="replace", timeout=PLANT_BOUND_S)
        except subprocess.TimeoutExpired:
            return -1, "deploy: selftest · %s · cut off past its %d s bound" % (" ".join(argv), PLANT_BOUND_S)
        return p.returncode, p.stdout
    todo = [list(argv) for argv in dict.fromkeys(map(tuple, argvs))]
    with concurrent.futures.ThreadPoolExecutor(max_workers=SELFTEST_JOBS) as pool:
        ended = {tuple(argv): got for argv, got in zip(todo, pool.map(run_plant, todo))}

    def print_plant(argv):
        rc, said = ended[tuple(argv)]
        print(said)
        return rc
    return print_plant


def run_selftest():
    """Every plant's owed exit and lines through `run_selftest_cases`, a case per line a criterion names."""
    hold, decides = "hold-until-parent-lands", "test-decides"
    verdict = "%s — %%s · 1 parent(s) (deps.landing: %%s)" % SAY
    state = "deploy: fixture · state "
    owed = [("parent-landed", None, 0, state + "landed", ""), ("parent-landed", None, 0, verdict % ("land", hold), ""),
            ("parent-closed", None, 0, state + "landed", ""), ("parent-branch-only", None, 3, state + "held", ""),
            ("parent-retired", None, 3, state + "held", ""), ("parent-rotated", None, 3, state + "held", ""),
            ("parent-rotated-then-building", None, 3, state + "held", ""),
            ("parent-rotated-then-building", None, 3, "%s — %s · held" % (SAY, FX_PARENT), "phase BUILDING"),
            ("parent-spec-run-landed", None, 3, state + "held", ""), ("parent-spec-run-closed", None, 3, state + "held", ""),
            ("parent-carried-forward", None, 0, state + "landed", ""),
            ("parent-carried-unread", None, 3, "%s — %s · the landed builds do not read: " % (SAY, FX_PARENT), "FAMILIES"),
            ("parents-at-head", None, 0, "deploy: fixture · %s · landed · " % FX_PARENT, "CLOSED"),
            ("parents-at-head", None, 0, "deploy: fixture · %s · held · " % FX_NEXT, "DEFERRED"),
            ("parents-at-head-forced", None, 1, "deploy: fixture · %s · landed · " % FX_NEXT, "no landed build run"),
            ("parent-held", None, 3, verdict % ("awaiting", hold), ""), ("parent-withdrawn", None, 4, state + "withdrawn", ""),
            ("parent-withdrawn", hold, 4, "%s — deps.on-parent-withdrawn · route replan" % SAY, "deploying → planning"),
            ("parent-withdrawn", decides, 4, "%s — deps.on-parent-withdrawn · route replan" % SAY, "deploying → planning"),
            ("parent-deferred", None, 4, state + "withdrawn", ""),
            ("parent-deferred", None, 4, "%s — %s · withdrawn" % (SAY, FX_PARENT), "phase ABORTED"),
            ("parent-incomplete", None, 4, state + "withdrawn", ""),
            ("parent-wontdo", None, 4, state + "withdrawn", ""), ("parent-wontdo", None, 4, "deploy: fixture · derive_landed_builds · " + FX_PARENT, ""),
            ("status-right-index", None, 0, "deploy: fixture · status-right-index · held · DEFERRED", ""),
            ("parent-moved-deferred", None, 4, state + "withdrawn", ""),
            ("parent-moved-deferred", None, 4, "%s — deps.on-parent-withdrawn · route replan" % SAY, FX_PARENT),
            ("spec-run-landing", None, 0, "%s — land · spec run · 0 unit(s) built" % SAY, ""),
            ("spec-run-landing", None, 0, state + "held", ""),
            ("spec-run-landing", decides, 0, "%s — land · spec run · 0 unit(s) built" % SAY, ""),
            ("spec-run-one-closed", None, 3, verdict % ("awaiting", hold), ""),
            ("parent-absent", None, 3, state + "absent", ""),
            ("parent-superseded", None, 0, state + "superseded · link " + FX_NEXT, ""),
            ("parent-superseded", None, 0, "deploy: fixture · parents: " + FX_NEXT, ""),
            ("parent-merged", None, 0, state + "superseded · link " + FX_NEXT, ""),
            ("superseded-held", None, 3, "%s — %s · held" % (SAY, FX_NEXT), "link moved from " + FX_PARENT),
            ("supersede-cycle", None, 2, "%s — refused · " % SAY, "%s -> %s -> %s" % (FX_PARENT, FX_NEXT, FX_PARENT)),
            ("supersede-cycle", None, 2, "deploy: fixture · parents: " + FX_PARENT, ""),
            ("no-parents", None, 0, "%s — land · 0 parent(s)" % SAY, ""),
            ("remote-gone", None, 3, "%s — %s · held" % (SAY, FX_PARENT), "the remote did not answer"),
            ("remote-gone", decides, 3, verdict % ("awaiting", decides), ""),
            ("decides-clear", decides, 0, verdict % ("land", decides), ""),
            ("decides-clear", None, 3, verdict % ("awaiting", hold), ""),
            ("decides-carries", decides, 3, "%s — %s · held" % (SAY, FX_PARENT), "unlanded commit(s)"),
            ("decides-red", decides, 3, "%s — %s · held" % (SAY, FX_PARENT), "not GREEN"),
            ("decides-no-branch", decides, 3, "%s — %s · held" % (SAY, FX_PARENT), "no kept branch"),
            ("decides-remote-kept", decides, 3, "%s — %s · held" % (SAY, FX_PARENT), "unlanded commit(s)"),
            ("parent-held", "loose", 2, "%s — refused · " % SAY, "deps.landing"),
            ("loose-after-valid", "loose", 2, "%s — refused · " % SAY, "deps.landing")]
    cases = [("%s %s" % (plant, value or "unset"), ["--fixture", "--plant", plant] + (["--value", value] if value else []),
              rc, opening, needle) for plant, value, rc, opening, needle in owed]
    cases += [(plant, ["--fixture", "--plant", plant], 0, "deploy: fixture · %s · held" % plant, "")
              for plant in (ONE_RULE, *LANDING_PLANTS)]
    cases += [(plant, ["--fixture", "--plant", plant], 0, "deploy: fixture · %s · " % plant, "") for plant in VERDICT_SETS]
    count = len([row for row in read_items(KIT) if row["step"] == DEPLOY_STEP])
    cases += [("check-wired over this tree", ["check-wired", "--root", str(KIT)], 0, "%s — %d item(s) · " % (SAY_WIRED, count), " adapter row(s)"),
              ("wired-row-cut", ["--fixture", "--plant", "wired-row-cut"], 1, "%s — %s · refused · no adapter row for command:%s" % (
                  SAY_WIRED, LAND_ITEM, LAND_ITEM.removeprefix("item.")), "")]
    cases += [("table-one-writer", ["--fixture", "--plant", "table-one-writer"], 0, "deploy: fixture · table-one-writer · held · ",
               " is spelled in %s" % write_reason_record.__name__),
              ("table-second-reader", ["--fixture", "--plant", "table-second-reader"], 1,
               "deploy: fixture · table-second-reader · MISSED · ", "read_planted_table compares it"),
              ("opening-one-writer", ["--fixture", "--plant", "opening-one-writer"], 0, "deploy: fixture · opening-one-writer · held · ",
               " is spelled in %s" % render_landing_record.__name__),
              ("opening-second-reader", ["--fixture", "--plant", "opening-second-reader"], 1,
               "deploy: fixture · opening-second-reader · MISSED · ", check_review_field.__name__),
              ("git-reads-answered", ["--fixture", "--plant", "git-reads-answered"], 0, "deploy: fixture · git-reads-answered · held · ",
               " read(s) drop their exit"),
              ("git-read-dropped", ["--fixture", "--plant", "git-read-dropped"], 1, "deploy: fixture · git-read-dropped · MISSED · ",
               "read_planted_log · log")]
    return run_selftest_cases(run_plants([case[1] for case in cases]), cases, "deploy: selftest")


def main(argv):
    """The command line: a verb, one plant under `--fixture`, or `--selftest` -> the exit."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    ap = argparse.ArgumentParser(prog="deploy_items.py", description=__doc__.split("\n\n")[0])
    ap.add_argument("--selftest", action="store_true", help="run every plant's case")
    ap.add_argument("--fixture", action="store_true", help="run one plant over a scratch repository")
    ap.add_argument("--plant", choices=list(PLANTS))
    ap.add_argument("--value", help="the scratch policy file's deps.landing; none commits no file")
    sub = ap.add_subparsers(dest="verb")
    pp = sub.add_parser("parents", help="hold, route or admit a build's landing by its parents' states")
    pp.add_argument("--build", required=True)
    pp.add_argument("--root", default=".")
    pa = sub.add_parser("admit", help="ask whether the landing queue lets a build land now, queueing one that has no entry")
    pa.add_argument("--slug", required=True)
    pa.add_argument("--root", default=".")
    for name, text in (("records-landing", "say whether HEAD would land a landed build's records and nothing else"),
                       ("late-records", "say whether a build's lease lets a landing of its records go without a fence")):
        pn = sub.add_parser(name, help=text)
        pn.add_argument("--slug", required=True)
        pn.add_argument("--root", default=".")
    pl = sub.add_parser("land", help="queue a build, run the lander once and route its outcome")
    pl.add_argument("--build", required=True)
    pl.add_argument("--root", default=".")
    po = sub.add_parser("outcome", help="print the outcome of the landing of a commit")
    po.add_argument("sha")
    po.add_argument("--root", default=".")
    pq = sub.add_parser("queue-exit", help="write the row that takes a build out of the landing queue, for the lander")
    pq.add_argument("--slug", required=True)
    pq.add_argument("--tree", help="the full id of the tree that left; without it each tree of the build still in the queue leaves, but for "
                    "a landed one")
    pq.add_argument("--sha", help="the commit the default branch held already, for the entries it contains")
    pq.add_argument("--why", required=True, choices=(LEFT_LANDED, LEFT_CONTAINED, LEFT_REFUSED, LEFT_OWNER))
    pq.add_argument("--root", default=".")
    pd = sub.add_parser("read-landing", help="print the landing record of a commit")
    pd.add_argument("sha")
    pd.add_argument("--at", help="the record's commit, already fetched, or - for none; without it the ref is fetched")
    pd.add_argument("--root", default=".")
    pk = sub.add_parser("check-distill", help="check that the distill field of a landing record claims no join nobody made")
    pk.add_argument("sha")
    pk.add_argument("--at", help="the record's commit, as read-landing takes it")
    pk.add_argument("--root", default=".")
    pr = sub.add_parser("core", help="read the full bar's verdict on a landed commit, or start that bar, and take its route")
    pr.add_argument("build")
    pr.add_argument("sha")
    pr.add_argument("--root", default=".")
    for name, text in (("read-core-verdict", "print the full bar's verdict on a landed commit"),
                       ("core-settled", "say whether a landing may close on its core verdict"),
                       ("derive-red-key", "print the key of the one patch request a red of a landed commit files")):
        pv = sub.add_parser(name, help=text)
        pv.add_argument("sha")
        pv.add_argument("--root", default=".")
    for name, text in (("carry-forward", "say whether a landing deferred a unit, so its build is handed over and not closed"),
                       ("handover-epoch", "print the epoch at which a landing handed its build's lease over, off this node's copy of it"),
                       ("build-status", "print a build's status word at a commit, and say whether it is closed there")):
        pv = sub.add_parser(name, help=text)
        pv.add_argument("--slug", required=True)
        pv.add_argument("--sha", default="HEAD")
        pv.add_argument("--root", default=".")
    pg = sub.add_parser("handover-landing", help="print the landing that handed a build's lease over at an epoch, off this node's copy of it")
    pg.add_argument("--slug", required=True)
    pg.add_argument("--epoch", required=True, type=int)
    pg.add_argument("--root", default=".")
    px = sub.add_parser("check-wired", help="check that every deploy item has a verb of the driver and an adapter row")
    px.add_argument("--root", default=".")
    pw = sub.add_parser("run", help="walk Deploy's items in their needs order through the unattended driver")
    pw.add_argument("build")
    pw.add_argument("sha", nargs="?")
    pw.add_argument("--to-land", action="store_true", help="the items before the landing, not those after it")
    pw.add_argument("--root", default=".")
    for name, text in (("current", "say whether a green verdict stands for the tree about to land"),
                       ("mandate", "say whether the owner let this build land"),
                       ("snapshot", "commit the build card's terminal snapshot")):
        pi = sub.add_parser(name, help=text)
        pi.add_argument("build")
        pi.add_argument("--root", default=".")
    for name, text in (("notify", "find each dependent's notice of a landing and post what is missing"),
                       ("review", "place the review of a landing the policy asks for, or record that it asks for none"),
                       ("released", "say whether a landing has the release its build waits for, and wait for it where it has none"),
                       ("released-wake", "read where the release of a landing stands and move its build on, for the wait sweep"),
                       ("release-hold", "the same once the wait passed build.release-ceiling: the owner is asked, for the wait sweep"),
                       ("measure-keep-waiting", "print how many times a release hold was answered keep-waiting"),
                       ("hold-close", "end a parked release hold without a release, for the owner at a terminal, and move its build on"),
                       ("close", "grade the close's terms and say whether its transition is owed, for the driver"),
                       ("landing-records", "commit what a records landing carries and say whether any is owed, for the driver")):
        pi = sub.add_parser(name, help=text)
        pi.add_argument("build")
        pi.add_argument("sha")
        if name == "review":
            pi.add_argument("--refire", action="store_true", help="fire a review that was fired already once more, for one that never came back")
        if name == "landing-records":
            pi.add_argument("--closing", action="store_true", help="record the transition of a close already judged, alone")
            pi.add_argument("--release-outcome", help="under --closing, the release's outcome, a field of that record")
        pi.add_argument("--root", default=".")
    pz = sub.add_parser("dispose-landing", help="file each finding of a landing review as a patch request, then record it disposed")
    pz.add_argument("sha")
    pz.add_argument("report", help="the review record, a path from the root, or the absolute one the harness returned")
    pz.add_argument("--root", help="the tree the review ran in, the harness return's `root` (default: the tree this runs in, where "
                    "the record is read and the findings are filed)")
    pj = sub.add_parser("record-clean", help="write the report of a landing review that found nothing, then record it disposed")
    pj.add_argument("sha")
    pj.add_argument("returned", metavar="return.json", help="what the review harness returned, as JSON, a path from the root")
    pj.add_argument("--root", default=".")
    ph = sub.add_parser("dispose-with-reason", help="end a landing review nobody could finish, a reason its one finding")
    ph.add_argument("sha")
    ph.add_argument("--reason", required=True, help="why the review ends here, in a person's words")
    ph.add_argument("--root", default=".")
    pf = sub.add_parser("confirmed-finding", help="say whether a finding is a confirmed one of a landing's disposed review")
    pf.add_argument("sha")
    pf.add_argument("finding", help="the finding's id, as the report's table gives it")
    pf.add_argument("--root", default=".")
    pt = sub.add_parser("landing-distill", help="print the distill line the driver's --deploy distill sets, and write nothing")
    pt.add_argument("build")
    pt.add_argument("sha")
    pt.add_argument("--at", required=True)
    pt.add_argument("--root", default=".")
    pf = sub.add_parser("landing-carries", help="print what a landing carried, for the driver's --deploy carries, and write nothing")
    pf.add_argument("sha")
    pf.add_argument("--at", required=True)
    pf.add_argument("--root", default=".")
    pe = sub.add_parser("check-squash", help="say whether commits.squash lets the squashes of a range land, for the lander")
    pe.add_argument("prior", help="the tip of the default branch before the landing")
    pe.add_argument("sha")
    pe.add_argument("--mode", choices=SQUASH_MODES, help="the value of commits.squash, where the caller read it")
    pe.add_argument("--root", default=".")
    pi = sub.add_parser("squash-union", help="print the trailers a squash's message owes, for the commit hook, and write nothing")
    pi.add_argument("message", help="the file git holds the message in")
    pi.add_argument("--root", default=".")
    pi = sub.add_parser("publish", help="record that a commit of the default branch is what a public address shows")
    pi.add_argument("sha")
    pi.add_argument("url")
    pi.add_argument("--root", default=".")
    pb = sub.add_parser("landing-body", help="print the record the driver's --deploy record writes, and write nothing")
    pb.add_argument("build")
    pb.add_argument("sha")
    pb.add_argument("--root", default=".")
    pc = sub.add_parser("landing-change", help="print a record with one field set, its value on stdin, and write nothing")
    pc.add_argument("sha")
    pc.add_argument("key")
    pc.add_argument("--at", required=True)
    pc.add_argument("--root", default=".")
    args, extra = ap.parse_known_args(argv)
    if extra:   # `parse_args` would repeat them, and under `publish` they can be the rest of an address the shell split
        ap.error("unrecognized arguments" + ("" if args.verb == "publish" else ": " + " ".join(extra)))
    if args.selftest:
        if args.fixture or args.verb:
            ap.error("--selftest takes no verb and no --fixture")
        return run_selftest()
    if args.fixture != bool(args.plant) or (args.fixture and args.verb):
        ap.error("--fixture takes --plant <case> and no verb")
    if args.fixture:
        return run_fixture(args.plant, args.value)
    if not args.verb:
        ap.error("a verb, or --fixture --plant <case>, or --selftest")
    root = pathlib.Path(args.root or ".")
    say = "landing" if "landing" in args.verb else {"publish": "publish", "check-squash": "squash", "squash-union": "squash"}.get(
        args.verb, "deploy.%s" % args.verb)
    try:
        if args.verb == "admit":
            return run_admit(args.slug, root)
        if args.verb == "records-landing":
            return print_records_landing(args.slug, root)
        if args.verb == "late-records":
            return 0 if test_late_records_lease(args.slug, root) else 1
        if args.verb == "land":
            return run_deploy_land(args.build, root)
        if args.verb == "outcome":
            return print_landing_outcome(args.sha, root)
        if args.verb == "queue-exit":
            return run_queue_exit(args.slug, args.tree, args.why, root, args.sha)
        if args.verb == "read-landing":
            return print_landing(args.sha, root, args.at)
        if args.verb == "check-distill":
            return print_distill_check(args.sha, root, args.at)
        if args.verb == "core":
            return run_deploy_core(args.build, args.sha, root)
        if args.verb == "read-core-verdict":
            return print_core_verdict(args.sha, root)
        if args.verb == "core-settled":
            return print_core_settlement(args.sha, root)
        if args.verb == "derive-red-key":
            print(derive_red_key(resolve_full_sha(args.sha, root)))
            return 0
        if args.verb == "run":
            ends = {"before": LAND_ITEM} if args.to_land else {"after": LAND_ITEM}
            return run_deploy_items(args.build, args.sha and resolve_full_sha(args.sha, root), root, **ends)
        if args.verb == "check-wired":
            return check_deploy_items_wired(root)
        if args.verb == "carry-forward":
            return print_carry_forward(args.slug, args.sha, root)
        if args.verb == "handover-epoch":
            return print_handover_epoch(args.slug, args.sha, root)
        if args.verb == "handover-landing":
            return print_handover_landing(args.slug, args.epoch, root)
        if args.verb == "build-status":
            return print_build_status(args.slug, args.sha, root)
        if args.verb == "current":
            return run_deploy_current(root)
        if args.verb == "mandate":
            return run_deploy_mandate(args.build, root)
        if args.verb == "notify":
            return run_deploy_notify(args.build, args.sha, root)
        if args.verb == "review":
            return run_deploy_review(args.build, args.sha, root, args.refire)
        if args.verb == "released":
            return run_deploy_released(args.build, args.sha, root)
        if args.verb in ("released-wake", "release-hold"):
            return run_released_wake(args.build, args.sha, root, due=args.verb == "release-hold")
        if args.verb == "hold-close":
            return run_hold_close(args.build, args.sha, root)
        if args.verb == "measure-keep-waiting":
            print(measure_keep_waiting(args.build, resolve_full_sha(args.sha, root), root))
            return 0
        if args.verb == "dispose-landing":
            rc, top = read_git(".", "rev-parse", "--show-toplevel")
            if rc != 0:
                raise ValueError("the working directory sits in no git work tree")
            return run_review_disposal(args.sha, args.report, pathlib.Path(top), args.root)
        if args.verb == "record-clean":
            return write_clean_record(args.sha, read_harness_return(root / args.returned), root)
        if args.verb == "dispose-with-reason":
            return run_reason_disposal(args.sha, args.reason, root)
        if args.verb == "confirmed-finding":
            return check_confirmed_finding(args.sha, args.finding, root)
        if args.verb == "snapshot":
            return run_deploy_snapshot(args.build, root)
        if args.verb == "close":
            return run_deploy_close(args.build, args.sha, root)
        if args.verb == "landing-records":
            return run_landing_records(args.build, args.sha, root, args.closing, args.release_outcome)
        if args.verb == "landing-carries":
            return print_landing_carries(args.sha, root, args.at)
        if args.verb == "check-squash":
            return check_squash_landing(args.prior, args.sha, root, args.mode)
        if args.verb == "squash-union":
            return print_squash_union(args.message, root)
        if args.verb == "publish":
            return write_publication(args.sha, args.url, root)
        if args.verb == "landing-distill":
            return run_deploy_distill(args.build, args.sha, root, args.at)
        if args.verb == "landing-body":
            return run_deploy_record(args.build, args.sha, root)
        if args.verb == "landing-change":
            value = sys.stdin.buffer.read().decode("utf-8")
            return print_landing_change(args.sha, args.key, value, args.at, root)
        return run_deploy_parents(args.build, root)
    except LookupError as e:
        print("%s — unarmed · %s" % (say, e))
    except ValueError as e:
        print("%s — refused · %s" % (say, e))
    return EXIT_REFUSED


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
