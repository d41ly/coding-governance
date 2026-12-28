#!/usr/bin/env python3
"""budget.py — a build's rework budget: one per build, frozen at Design's exit, drawn by every repetition and never by contention (TOOL-dDeclaredLoop-30).

    python budget.py draw --build <slug> --cause <cause> --item <item>
    python budget.py draw --request <key> | --request-text <file> --rows <file> --cause <cause> --item <item>
    python budget.py value
    python budget.py target --build <slug> --item <item>
    python budget.py ending --build <slug> [--explain] [--any-state]
    python budget.py origin --build <slug>
    python budget.py state --build <slug>
    python budget.py state --key run/<cadence>/<period>
    python budget.py ending --key run/<cadence>/<period>
    python budget.py count --build <slug> --item <item>
    python budget.py disposition --build <slug> --item <tag>
    python budget.py --fixture --plant <case>
    python budget.py --selftest

THE VALUE. `flow.rework-budget` is `<base>+<per-unit>`, or a bare count, a base with no per-unit share,
default `4+2`; `flow.route-backs` is a count, default 3. Both are read at HEAD through the policy kit's
`resolve`, the kit found by `loop_parents.py`'s `read_policy_kit`, and the catalogue's own pattern
refuses a value of another shape. Each row declares `raise-loosens`, so raising either is the owner's.

THE ROWS. A build's budget is the rows of its transition log records (`loop_transition.py`), each
record's lines after its fields, read in record order:

    budget · frozen · <units> unit(s) · <total>
    draw · <cause> · <item> · <spent>/<total> · <draw-id>

`total` is the freeze row's figure, else the base; `spent` is the count of draw rows, re-derived from
the rows alone. The draw id, `<UTC yyyymmddThhmmssZ>-<6 hex>`, is minted once per draw and written on
every home of that draw, so two worktrees making the same draw append two distinct rows that a union
merge keeps both of; rows carrying one id count as one draw, and a row written before the id, which
carries none, counts as its own (TOOL-dDeclaredLoop-61). A draw row's typed `spent` is what its writer counted, and two worktrees drawing at once
each count their own, so a row whose typed figure is not its ordinal is named in the reader's
`disagree` list and refuses nothing (TOOL-dDeclaredLoop-49); the typed `total` is not compared, since a
row drawn before the freeze carries the base. Before the build's first log record the
same rows sit in three homes (TOOL-dDeclaredLoop-48): its run-state file and each record the driver's
preflight rotated beside it, `RUN.<phase>.<blob8>.md`, an aborted or abandoned run's as a landed one's
(TOOL-dDeclaredLoop-60), each row prefixed by its UTC timestamp; the `budget` and `draw` fields of
its `Gov-Transition` trailers, `budget=frozen@<units>@<total>` and `draw=<cause>@<item>@<spent>+<total>`,
the `draw=` field carrying no id since its commit is its identity, each stamped with its commit's committer date in UTC (`read_trailer_rows`); and each row of a `RUN.md`
or a rotated record under the memory root's `builds/` folders suffixed ` · budget <slug>` after its id, read without the suffix, a
suffixed row counting for the build it names and never for its file's own. They are read oldest first
by UTC second, a tie broken by the typed `spent` with a freeze row first, and the transition writer
copies them into the first record it writes.

THE ROOT. A build's records are read under the root `resolve_memory_root` answers: the `MEMORY_ROOT` of
the driver's `.unattended.conf` wherever that file exists, because the unattended driver writes each
run-state file under its own root (`unattended.sh`'s `scaffold_runmd`), else `.memory-tree.conf`'s, and
two confs that name two roots refuse, `records root:`, before anything is read (TOOL-dDeclaredLoop-75 S5).

THE FREEZE. `freeze_budget` answers the row the transition writer writes on the move `designing` to
`building`: the base plus the per-unit share for each unit a tracked spec H1 of the build defines, once,
since a build holding a freeze row in any home writes no second. A build no recorded move names freezes
at its first draw made while it defines a spec, counting its units then.

THE DRAW. `record_draw(build, cause, item)` writes one draw row, the freeze row first where one is owed,
and answers `drawn`; once spent equals total it writes nothing and answers `exhausted`, and the build
ends as `flow.on-exhausted` names. The cause is one of `CAUSES`, and `patch:<slug>` is
derived, never given: a build that patches another draws on the root
`resolve_budget_root` walks to, by the `origin-slug` of its claim or, where its newest recorded move carries `scenario.patch`,
by the first build its README's `parents:` or `depends-on:` names, as
`patch:<its slug>`, so a patch of a patch draws on the build both came from. `release-retry` is a release's retry, the
release's own word.

THE DRAW ON A ROOT (DEPL-dShippedRelease-30). A patch build's draw and every `release-retry` is one record on the root's
build lease, by `deploy_items.py`'s `run_root_draw`: the lease of a build that is over is taken `--for draw`, the budget
counted over that very hold, and the row written as the record that ends it, `landed` again one epoch on, its `draw` key

    draw · <cause> · <item> · <spent>/<total>

with no draw id, its commit being its identity. So two draws on one root serialise on that lease's compare-and-swap, whichever
clone they come from. A root whose own run still has its lease, live, paused or between two runs, one that is still open on the
default branch, and one another draw holds through every try answer `contention`: nothing is drawn, and the draw site asks again
at its next act. A closed root that never had a lease gets its tombstone by its first draw. Where the repository takes no leases,
`RUN_CLAIMS` not on or no driver's conf, the draw is a row in a file, as every other draw is.

THE HOME OF EVERY OTHER DRAW. `draw` appends the rows to the build's
newest log record and commits that record alone, its subject `loop budget(<slug>): <cause> <spent>/<total>`,
or, with no log record, appends them to the run-state file (`write_budget_rows`), under any
`transitions.record` set; a build with neither refuses the draw. With no leases, where the originating build of a patch
draw holds no log record and the set holds no `log`, the rows go to the patch build's own run-state
file, each suffixed ` · budget <origin>`, and a patch build with none refuses the draw. The transition
writer's rows under a set without `log` take `render_budget_fields`. `classify_repeat` answers `contention` for a repetition
another build or the remote caused, which draws nothing; `count_returns` counts one item's draws against
`flow.route-backs`, a spec subject's `review-round` draws never ending its loop; `promotion_target` answers
`unit`, `ask` or `on-exhausted`; `budget_state` answers `open <spent>/<total>`, `spent` or
`unfrozen <spent>/<total>`. Those three and `ending` count a build's rows and the draws on its lease alike, `read_drawn_budget`,
the lease as this node's cache holds it, so none of them asks a remote.

THE PRE-CLAIM BUDGET (TOOL-dPlacedRequest-14). A request loops at entry before any build exists: placed,
refused by its check and placed again, or claimed under a slug another session holds and retried. Its
budget is keyed to the request's content key, `--request <key>`, or `--request-text <file>`, the key
`request.py`'s `derive_request_content_key` computes from the text, so no intake record is read. Its
total is the base of `flow.rework-budget`, since a request has no units and nothing is frozen. Its rows
live on the request record `refs/gov/requests/<key>`, one parented commit per row, which the unattended
driver's `--request-draw` reads and writes; `--rows <file>` is that ref's first-parent messages, each
opened by a `\\x01` byte, and `read_request_rows` counts the `draw · <cause> · <item> · <spent>/<total>`
lines of the messages whose header is `gov-request <key>`, a typed figure ignored, a malformed one
named on stderr and never counted. `derive_request_draw` answers the next row and writes nothing.

A CADENCE PERIOD'S BUDGET (TOOL-dWellOiledMachine-59 S4). The key `run/<cadence>/<period>` names a period
lease, `refs/gov/leases/run/<cadence>/<period>`. `derive_period_budget` answers its total, the base of
`flow.rework-budget`, and its spend, the `released` records on that lease's first-parent chain as the
clone's lease cache holds it, the namespace read off the unattended driver's `LEASE_CACHE` line: each is a
lap that ran its program and ended without the period's witness, derived and never typed. A wake refused
for a live holder or an unanswering remote writes no record, so contention draws nothing, and a chain the
cache lacks reads as no laps. `state --key` prints `open <spent>/<total>` or `exhausted <spent>/<total>`;
`ending --key` prints `loop: budget · ending · <ending|none> · <that state>`, the ending `derive_ending`'s
with no units where the period is exhausted, so `best-effort-ending` answers `close-incomplete`.

THE ENDING (TOOL-dDeclaredLoop-31). `derive_ending(value, units)` answers the ending a spent budget takes
under `flow.on-exhausted`'s `value`, `units` each unit's status: `park-for-owner` and `close-incomplete`
answer themselves; `best-effort-ending`, the default, answers `land-green` where every unit not `WONTDO`
is `CLOSED` and one is, `descope` where some unit is `CLOSED`, else `close-incomplete`. `read_ending`
answers the ending line from one `read_budget_rows` read, the value at HEAD, each spec's status header
through `loop_transition.py`'s `read_build_specs`, and the owner's newest disposition record of
`EXHAUSTED_ITEM` through `adapt.py`'s `read_disposition_release`.

Exit: `draw` prints `loop: budget · drawn · <row>` and exits 0, `loop: budget · exhausted · <slug> ·
<spent>/<total> · flow.on-exhausted` and exits 3, `loop: budget · contention · <root> · <why>` and exits 4, nothing drawn,
`loop: budget · refused · <why>` and exits 2, and
`loop: unarmed · <why>`, exit 2, where the policy or memory-tree kit does not resolve, never a default.
After a `drawn` or `exhausted` verdict, one `loop: budget · disagrees · <row> · typed <a>, derived <b>`
line per disagreeing row of the build drawn on, in the order read, so the verdict stays the first line.
A request's draw prints `draw · <cause> · <item> · <spent>/<total>` and exits 0, or `exhausted ·
<spent>/<total>` and exits 3, and refuses as a build's does, a `patch:` cause among them.
`value` prints `base <n> per-unit <n>`. `target` prints `loop: budget · target · <answer>`, exit 0,
`promotion_target`'s answer for a blocking item as the budget stands, `unit` or `on-exhausted`, which
the unattended driver reads after a round's draw (TOOL-dDeclaredLoop-32); it draws nothing. `ending` prints
`loop: budget · ending · <ending|none> · <open|unfrozen|spent> <spent>/<total> · open <ids|none> ·
disposed <word|unrecorded>`, exit 0, the ending `derive_ending`'s where the state is `spent` and `none`
otherwise, the ids the units whose status is neither `CLOSED` nor `WONTDO`; the unattended driver's
`--exhausted` reads it. With `--any-state` the ending is `derive_ending`'s whatever the state, which
`--exhausted --by spend-cap` reads to end a build while rework budget remains
(TOOL-dWellOiledMachine-990). With `--explain` it prints first `loop: budget · root <root> · from
<.unattended.conf|.memory-tree.conf|default>`, the pair `resolve_memory_root_source` answers, then one
`loop: budget · read <path>` line per entry of `read_budget_rows`' `read`, or `loop: budget · read none`,
then one `loop: budget · no draw id · <row>` line per draw row read with no draw id, which counts as its
own draw (TOOL-dDeclaredLoop-75 S2, S7). `origin` prints `loop: budget · origin · <slug|none>`, exit 0, the build
`derive_patch_origin` answers, the root whose budget a patch build draws on. `state` prints `budget_state`'s one line, `open
<spent>/<total>`, `spent` or `unfrozen <spent>/<total>`, bare, exit 0, and refuses as `origin` does; the
kickoff engine's card prints it as its `budget —` line (TOOL-dDeclaredLoop-104, KICK-dKeptSession-26 S6).
`count` prints `count_returns`' answer for one item, `<n> converging|non-converging`, bare, exit 0, and refuses
as `state` does: the adopt program's decisions verb reads it after each below-floor round's `re-dispatch`
draw, so its round bound is the budget's and never a caller's (TOOL-dLinkedLibrary-8 S6). `disposition` prints
`loop: budget · disposition · <tag> · <word> · <path>`, exit 0, for the newest well-formed disposition record of
the build whose `Item` is the tag, read by `adapt.py`'s `read_newest_dispositions`, the path repository-relative,
else `loop: budget · disposition · <tag> · unrecorded`, exit 1; a read it refuses exits 2 as `ending`'s does, and
it draws and writes nothing. A record neither staged nor committed is `unrecorded`. The runtime kit's `ratify.py`
reads the plan gate's record through it (TOOL-dWellOiledMachine-1003). After a draw appended to a transition log record,
`draw` reads `git check-attr merge` on that record once, and where it answers anything but `union`
prints, after the verdict, `loop: budget · notice · <record> merges as <answer>, not union: add
<root>/builds/*/build/*-transition-*.md merge=union to .gitattributes`, the root the module reads (S34):
two worktrees' draws on one record are two appended rows, which only a union merge keeps both of.
`--fixture --plant <case>` builds a scratch repository under the
host temp directory, runs the case and prints `held` or `MISSED`; `--selftest` runs every plant.

WHAT THIS DOES NOT CHECK: two racing draws in files, which are two rows, those on a root's lease alone being one after the
other; that a clone behind the default branch holds every row a root landed; a row typed by hand with a right
ordinal; two distinct draws minting one id, in one second with the same 24 random bits, which count
as one; two byte-identical rows written before the id, which a union merge of the record keeps once;
a claim this node never fetched, whose build is walked by its README instead; the `research` cause's site on a build, which no writer reaches yet; a period's `released` record written
with no lap run, a hand-over after an unread parent or an offer, which counts as a lap; and that a request's draw names
the lap its caller made, the cause and item being the caller's word.
"""
import argparse
import ast
import contextlib
import datetime
import io
import os
import pathlib
import re
import secrets
import shutil
import subprocess
import sys
import tempfile
import time

sys.dont_write_bytecode = True
KIT = pathlib.Path(__file__).absolute().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
# one module whether run or imported, so `deploy_items.py`, which reads a root's budget, reads it through this one
sys.modules.setdefault("budget", sys.modules[__name__])
from adapt import read_disposition_release, read_newest_dispositions, read_run_file  # noqa: E402
from claim import CACHE_NS, NO_VALUE, read_claim_body  # noqa: E402
from loop_lib import (LoopError, check_conf_name, derive_conf_constants, derive_conf_reads,  # noqa: E402
                      derive_fixture_boundary, load_tree_lib, read_memory_tree, resolve_kit_dir, resolve_memory_root, resolve_memory_root_source, run_selftest_cases)
from loop_parents import read_policy_kit  # noqa: E402
from loop_transition import (BUDGET_FIELDS, FX_BUILD, FX_SPEC, FX_UNIT, VALUE,  # noqa: E402
                             check_transition_channels, read_build_specs, read_build_unit_ids,
                             read_record_channels, read_transition_commits, read_transition_records,
                             read_transitions, render_transition_trailer, write_transition, write_transition_plant,
                             write_transition_record)
from loop_witness import (FIXTURE_REMOTE, read_clean_env, read_git, remove_tree, resolve_bash, run_fixture_git,  # noqa: E402
                          write_fixture_files)
from request import KEY_HEX, derive_request_content_key, read_request_text  # noqa: E402

SAY = "loop"
BUDGET_KEY = "flow.rework-budget"
ROUTE_KEY = "flow.route-backs"
ENDING_KEY = "flow.on-exhausted"
#: The `Item` of the owner's disposition record that leaves an exhaustion park (TOOL-dDeclaredLoop-31).
EXHAUSTED_ITEM = "item.flow.on-exhausted"
#: The statuses `derive_ending` reads: a unit witnessed green, and one that counts for nothing.
CLOSED, WONTDO = "CLOSED", "WONTDO"
CAUSES = ("route-back", "fix-pass", "review-round", "re-dispatch", "research", "release-retry")
RELEASE_RETRY = CAUSES[-1]
PATCH = "patch:"
PATCH_SCENARIO = "scenario.patch"
#: How many builds `resolve_budget_root` walks past before it refuses the chain.
ROOT_STEPS = 32
#: The repetitions another build or the remote caused: each re-verifies in its turn and draws nothing.
CONTENTION = ("stale-verdict", "conflicted-merge", "lease-wait", "remote-unreachable")
FREEZE_ROW = "budget · frozen · %d unit(s) · %d"
#: The UTC timestamp a run-state row opens with.
STAMP = "%Y-%m-%dT%H:%M:%SZ"
#: A draw row's id is the optional seventh group, so a row written before it still reads (TOOL-dDeclaredLoop-61).
ROW = re.compile(r"budget · frozen · (\d+) unit\(s\) · (\d+)|draw · (\S+) · (\S+) · (\d+)/(\d+)(?: · ([0-9]{8}T[0-9]{6}Z-[0-9a-f]{6}))?")
RUN_ROW = re.compile(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ) ((?:budget|draw) · .*)")
#: A run-state row a patch build wrote for its originating build, ` · budget <slug>` after the row.
SUFFIXED = re.compile(r"(.*) · budget (\S+)")
#: The trailer values of the two budget fields, `budget` and `draw`: a cause never holds `@`, so a
#: `draw` value splits at its first `@` and its last.
TRAILER_ROWS = {"budget": re.compile(r"frozen@(\d+)@(\d+)"), "draw": re.compile(r"([^@]+)@(.+)@(\d+)\+(\d+)")}
#: The driver's archive pathspec: every record its preflight rotated, whatever phase it ended in.
ROTATED = "RUN.*.md"
#: A request's pre-claim row (TOOL-dPlacedRequest-14), the header word of each commit on its record, and the
#: byte the driver opens each first-parent message with in `--rows`.
REQUEST_ROW = re.compile(r"draw · (\S+) · (\S+) · (\d+)/(\d+)")
REQUEST_HEADER = "gov-request"
REQUEST_SEP = "\x01"
#: A cadence period's budget key (TOOL-dWellOiledMachine-59 S4), its cadence the lease grammar's segment, and
#: the unattended driver's line naming where a clone caches the remote's lease tips.
PERIOD_KEY = re.compile(r"run/([a-z0-9][a-z0-9-]*)/([A-Za-z0-9][A-Za-z0-9-]*)")
LEASE_CACHE_LINE = re.compile(r'^LEASE_CACHE="([^"]+)"', re.M)
#: The item a pre-claim plant's slug retry draws on, the claiming item's own tag.
CLAIM_ITEM = "item.entry.claim"
PLANTS = {"mint-each-lap": "frozen at two units, a unit minted and fix-pass drawn on each lap, nine laps",
          "before-freeze": "designing back to planning and forward again, four laps, then a fifth route back",
          "stale-verdict": "a gates verdict staled by another build's landing, re-verified",
          "patch-draw": "fix-pass drawn by tFixPatch, a patch of the landed tFix, then the derived cause given",
          "route-backs": "one item drawn four times under flow.route-backs = 3, another once, then spent",
          "value": "flow.rework-budget set to 4+2, 6 and 4+, each the policy file's one revision",
          "unknown-cause": "a draw given the cause retry",
          "patch-of-patch": "a root, a patch of it and a patch of that patch, by their claims, then by their READMEs "
                            "alone, then two claims naming each other, a chain past the walk's length and a claim "
                            "that names no origin",
          "release-retry-cause": "a draw given the cause release-retry, then one given no-such",
          "driver-draws": "flow.rework-budget = 0+1 over three units: the driver's two review rounds of one subject, a "
                          "second generation, two dispatches, then a third over the spent budget",
          "spent-spec-round": "flow.rework-budget = 0, a spec subject's and the build slug's second rounds",
          "re-entry": "designing to building at three units, back, then building again at four",
          "pre-spec": "two draws before any spec or move, then a spec, the first move and a third draw",
          "unrecorded": "a draw on two specs and no move, the run-state file rotated, then a second draw",
          "trailer-only": "transitions.record = [\"trailer\"]: designing to building, fix-pass drawn, then back",
          "patch-trailer-only": "transitions.record = [\"trailer\"]: tFix landed by a trailer, tFixPatch drawing on it",
          "log-dropped": "planning to designing under the default set, then [\"trailer\"] and designing back",
          "parallel-append": "one item drawn alike on main and on a branch, the rows differing in their draw id alone, "
                             "merged under this tree's attribute, then drawn",
          "parallel-append-uneven": "one item drawn on main and two others on a branch, each draw only appending, "
                                    "merged under this tree's attribute",
          "draw-id-rows": "one log record given two identical id-less draw rows, each named by ending --explain, "
                          "one id-bearing row twice, then a malformed id",
          "draws-survive-rotation": "two draws, the run-state file rotated as an aborted run's, then a third draw",
          "patch-archived": "patch-trailer-only through its patch draw, then tFixPatch's run-state file rotated "
                            "as an aborted run's",
          "ending": "a CLOSED and an INPROGRESS unit under flow.rework-budget = 0 and a continue disposition, "
                    "then the default value",
          "disposition": "two disposition records of item.plan.exit in two commits and a third of another item, read by "
                         "disposition, then an item no record names, then two confs naming two records roots",
          "driver-exhausted": "the driver's --exhausted unspent, then spent under close-incomplete with one unit "
                              "open: the rounds, the dispatches and the budget-exhausted abort",
          "driver-exhausted-by": "the driver's --exhausted --by over an open budget: the bare form and an unknown "
                                 "cause refused, spend-cap parked once under its derived pick, then a fresh "
                                 "plant under on-exhausted = lap, a value the catalogue refuses",
          "unattended-root": "the build moved under records, the driver's conf naming MEMORY_ROOT=records and the "
                             "memory tree's conf none, two draws",
          "confs-disagree": "the driver's conf naming MEMORY_ROOT=records beside the memory tree's memory, one draw",
          "no-own-conf-read": "this module's own file graded on its syntax tree for a reader call or a conf name, "
                              "no scratch repository, then a kit pair whose tree_lib lacks derive_constant_charges, "
                              "its loader run in a fresh process: tree_lib lacking derive_constant_charges",
          "root-source": "MEMORY_ROOT=records in the driver's conf, then in the memory tree's conf, then neither, then "
                         "each conf alone with the key unset, each folder's root and the conf it came from",
          "attr-missing": "a draw appended to a log record in a scratch repository with no .gitattributes, then one "
                          "under the union line",
          "patch-concurrent": "the sourced driver's draw for tFixPatch, then for tFixPatchTwo, a patch of the same root, "
                              "its claims read standing in with the other one live",
          "unset-driver-root": "the driver's conf setting no MEMORY_ROOT beside the memory tree's records, one draw; "
                               "then the build moved under records, both confs naming it, a draw and ending --explain",
          "patch-claims-unread": "the sourced driver's draw for tFixPatch, its claims read standing in as failed, which "
                                 "it no longer asks",
          "trailing-slash-agree": "the driver's conf naming MEMORY_ROOT=memory/ beside the memory tree's memory, "
                                  "one draw",
          "no-confs": "the memory tree's conf taken out and no driver's conf written, the root read",
          "driver-root-readers": "the build moved under records, the driver's conf naming MEMORY_ROOT=records and the "
                                 "memory tree's conf no root, then each reader of a build's folder: the ending's "
                                 "disposition, the position engine's README and acceptance reads, a withdrawn parent, "
                                 "an upstream record and the actor list's builds folder, then that folder again with "
                                 "the memory tree's conf naming memory",
          "conf-read-forms": "the conf-read rule over scratch modules beside a loop_lib binding the driver's conf's "
                             "name: a constant, the same line in fixture code, a bash string, an aliased reader, "
                             "docstrings alone, a Path binding, an annotated binding and a star import of the "
                             "loop_lib, a joined path, an os.path.join call, a multi-argument Path and an aliased "
                             "from-import, a join naming no conf, a global loader rebinding a name to the driver's "
                             "conf's path, one holding the memory tree's conf in a with, a walrus, a for target and "
                             "a with target, a global loader naming no conf and one naming the driver's conf in its "
                             "docstring alone, an annotation-only binding, a subscript target and a for body each "
                             "naming a conf, then a name bound to a conf's path by a global in a class body and "
                             "by a walrus in a default, a keyword-only default, a lambda default, a class base and "
                             "a decorator, beside a walrus in a function body and one in a class body binding none, "
                             "each row's loop_lib also run to compare the names it binds with the rule's, then "
                             "the first module with no loop_lib beside it, then with the "
                             "memory-tree kit's tree_lib unlocatable, blocked from import, unparseable, raising "
                             "at import and lacking both names the loop_lib reads, then a module calling each "
                             "conf reader the loop_lib declares, in three spellings",
          "state-answers": "three builds, one frozen at its exit from designing with one draw, one under "
                           "flow.rework-budget = 0 and one never frozen, each read by state and by budget_state"}
#: The pre-claim plants (TOOL-dPlacedRequest-14 AC1 to AC6), each over a placement fixture, a bare scratch
#: remote, the unattended driver's `--request-draw` and `placement.py` run as processes.
REQUEST_PLANTS = {"placement-loop": "one recorded request placed, its check refusing each time: four re-placements "
                                    "drawing 1/4 to 4/4, then a fifth exhausted, writing no block",
                  "no-intake": "the same loop with no intake record and no request ref, the record created at the "
                               "first draw, then the rows keyed by --request-text",
                  "rows-on-ref": "two draws on a recorded request: two row commits, each parented on the tip before "
                                 "it, and no line of the request's text on the remote",
                  "two-nodes": "two clones drawing on one key at once, the second's push held until the first wrote",
                  "unreachable": "a draw and a re-placement with the remote unreachable, then a kept text keying to "
                                 "another request, a key with neither record nor kept text, and a deleted record "
                                 "created again from its kept text",
                  "slug-retry": "the claiming item's slug retry drawn as entry.claim draws it, the cause retry, then "
                                "budget.py's own request refusals and a malformed row",
                  "owner-after-exhausted": "a spent request placed again, then placed by the owner's record"}
PLANTS.update(REQUEST_PLANTS)
PLANT_RUN = "# %s run\n\n## Run facts\nphase: BUILDING\n" % FX_BUILD
PLANT_TRAILER = '[transitions]\nrecord = ["trailer"]\n'
PLANT_SPEC = "# TOOL-%s-%d — a unit\n\n**Status:** INPROGRESS · rev-1 · 2026-01-01\n"
PATCH_BUILD = "tFixPatch"


# ------------------------------------------------------------------------------------------ the reads
def read_budget_value(root):
    """`(base, per-unit, route-backs)` at HEAD of `root`. ValueError naming the key on a policy refusal
    or a value of neither form; LookupError where the policy kit does not resolve."""
    policy, _guard = read_policy_kit()

    def read_one(key):
        try:
            return policy.resolve(key, str(root), "HEAD").value
        except policy.Refusal as e:
            raise ValueError("%s does not resolve at HEAD: %s" % (key, e)) from None

    # one call per key, each passing its constant by name, so reader coverage reads both
    # (TOOL-dLandedOwners-2)
    got = {BUDGET_KEY: read_one(BUDGET_KEY)}
    got[ROUTE_KEY] = read_one(ROUTE_KEY)
    value = got[BUDGET_KEY]
    hit = re.fullmatch(r"([0-9]+)\+([0-9]+)", value) if isinstance(value, str) else None
    if hit:
        return int(hit.group(1)), int(hit.group(2)), got[ROUTE_KEY]
    if isinstance(value, int) and not isinstance(value, bool):
        return value, 0, got[ROUTE_KEY]
    raise ValueError("%s is %r, neither <base>+<per-unit> nor a bare count" % (BUDGET_KEY, value))


def read_budget_rows(build, root, moves=None):
    """The build's budget, re-derived from its rows: `rows` its home's rows oldest first, `home` the path a
    draw appends to or None, `record` True where that home is a log record, `carried` the rows of its
    run-state files, its trailers and the ` · budget <slug>` rows, which the build's first log record
    copies, `frozen_any` whether any home holds a freeze row, `spent`,
    `total`, `freeze` the row a draw writes first under the unrecorded-build rule or None, `draws` each
    draw row's `(cause, item)`, `route-backs`, and `disagree`, each draw row whose typed spent is not its
    ordinal as `<row> · typed <a>, derived <b>`, in the order read: the figure is what its writer
    counted, and the count is re-derived from the rows, rows carrying one draw id counting once. `read`,
    the repository-relative paths the rows were taken from: the log records where any exists, else each
    run-state file and rotated record that gave a row, and `trailers` where a trailer row was taken
    (TOOL-dDeclaredLoop-75 S7). `moves`, the build's recorded moves where the
    caller read them. ValueError on a row outside its grammar; LookupError where a kit does not
    resolve."""
    root = pathlib.Path(root)
    records = read_transition_records(build, root)
    run = read_run_file(root, build)
    # its own run-state files, each row it holds for itself; and, for a build holding no log record, its
    # trailers' fields and the rows each build's RUN.md and rotated records hold for it under ` · budget <slug>`
    # (TOOL-dDeclaredLoop-48)
    files = [(path, None) for path in sorted(run.parent.glob(ROTATED)) + [run]]
    # `RUN.*.md` never matches `RUN.md`, so no file is read twice under one owner (TOOL-dDeclaredLoop-60)
    named = sorted(run.parent.parent.glob("*/RUN.md")) + sorted(run.parent.parent.glob("*/" + ROTATED))
    files += [] if records else [(path, build) for path in named]
    carried = [] if records else read_trailer_rows(build, root)
    read = [rec["path"] for rec in records] or (["trailers"] if carried else [])
    for path, owner in files:
        if path.is_file():
            before = len(carried)
            for ln in path.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n").split("\n"):
                hit = RUN_ROW.fullmatch(ln.rstrip())
                mark = SUFFIXED.fullmatch(hit.group(2)) if hit else None
                if hit and owner is None and not mark:
                    carried.append((hit.group(1), hit.group(2)))
                elif mark and owner is not None and mark.group(2) == owner:
                    carried.append((hit.group(1), mark.group(1)))
            if len(carried) > before and not records:
                read.append(path.relative_to(root).as_posix())
    order = []
    for ts, text in carried:   # oldest first by UTC second, a tie broken by the typed spent, a freeze row first
        hit = ROW.fullmatch(text)
        order.append((ts, -1 if hit and hit.group(2) is not None else int(hit.group(5)) if hit else 0, text))
    carried = [text for _ts, _n, text in sorted(order, key=lambda r: r[:2])]
    held = []
    for rec in records:
        text = pathlib.Path(root, rec["path"]).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
        held += [ln.rstrip() for ln in text.split("\n") if ln.startswith(("budget · ", "draw · "))]
    rows = held if records else carried
    frozen, draws, disagree, seen = None, [], [], set()
    for row in rows:
        hit = ROW.fullmatch(row)
        if not hit:
            raise ValueError("the budget row %r of %s is outside its grammar" % (row, build))
        if hit.group(2) is not None:
            frozen = int(hit.group(2)) if frozen is None else frozen
            continue
        if hit.group(7) is not None and hit.group(7) in seen:   # a copy of a draw already counted
            continue
        seen.add(hit.group(7))
        draws.append((hit.group(3), hit.group(4)))
        if int(hit.group(5)) != len(draws):   # what its writer counted; two worktrees each count their own
            disagree.append("%s · typed %s, derived %d" % (row, hit.group(5), len(draws)))
    base, per, route_backs = read_budget_value(root)
    frozen_any = any(r.startswith("budget · ") for r in held + carried)
    total, freeze = (frozen if frozen is not None else base), None
    if not frozen_any:
        units = read_build_unit_ids(build, root)
        if units and not (read_transitions(build, root) if moves is None else moves):
            total = base + per * len(units)
            freeze = FREEZE_ROW % (len(units), total)
    home = records[-1]["path"] if records else (run.relative_to(root).as_posix() if run.is_file() else None)
    return {"rows": rows, "home": home, "record": bool(records), "carried": [] if records else carried,
            "frozen_any": frozen_any, "spent": len(draws), "total": total, "freeze": freeze, "draws": draws,
            "route-backs": route_backs, "disagree": disagree, "read": read}


def read_trailer_rows(build, root):
    """The build's `(stamp, row)` pairs from the `budget` and `draw` fields of its `Gov-Transition`
    trailers, oldest first, each stamped with its commit's committer date in UTC. ValueError naming the
    commit on a value outside its grammar."""
    out = []
    for commit, fields in read_transition_commits(build, root)[0]:
        when = datetime.datetime.fromisoformat(commit["date"].replace("Z", "+00:00"))
        stamp = when.astimezone(datetime.timezone.utc).strftime(STAMP)
        for name in BUDGET_FIELDS:
            hit = TRAILER_ROWS[name].fullmatch(fields[name]) if name in fields else None
            if name in fields and not hit:
                raise ValueError("commit %s carries %s=%s, outside its grammar %s" % (
                    commit["sha"][:8], name, fields[name], TRAILER_ROWS[name].pattern))
            if hit and name == "budget":
                out.append((stamp, FREEZE_ROW % (int(hit.group(1)), int(hit.group(2)))))
            elif hit:
                out.append((stamp, "draw · %s · %s · %s/%s" % hit.groups()))
    return out


def read_patch_parent(build, root, moves=None):
    """The build a patch build patches, by its own records: where the newest recorded move of `build` carries
    `scenario.patch`, the first slug its README's `parents:` or `depends-on:` names, the `after` targets of the
    memory-tree kit's `parse_relations` (TOOL-dTotalRecall-6 S9). None for any other build; ValueError where a
    patch build's README names no parent."""
    moves = read_transitions(build, root) if moves is None else moves
    if not moves or PATCH_SCENARIO not in moves[0].get("scenario", "").split("+"):
        return None
    read_memory_tree("gen_build_index.py")
    from gen_build_index import ORDER_TYPE, Problem, parse_front_matter, parse_relations, read_relation_rows
    readme = pathlib.Path(root, resolve_memory_root(root), "builds", build, "README.md")
    try:
        fm = parse_front_matter(str(readme), build)
        parents = [e["target"] for e in parse_relations(fm, read_relation_rows(), root) if e["type"] == ORDER_TYPE]
    except (Problem, OSError) as e:
        raise ValueError("the patch build %s's README does not read: %s" % (build, e)) from None
    if not parents:
        raise ValueError("%s is a patch build and its README names no parents: or depends-on:, so its draw has no "
                         "originating budget" % build)
    return parents[0]


def resolve_budget_root(slug, root, moves=None):
    """The build whose budget a patch chain ending at `slug` draws on, `slug` itself where it patches nothing
    (DEPL-dShippedRelease-69 S5): each build's origin the `origin-slug` of its claim, as this node's cache holds it, or
    `read_patch_parent`'s where no claim is here, walked until a build has none. `moves`, the recorded moves of `slug` where
    the caller read them. ValueError naming the chain on a cycle and on one longer than `ROOT_STEPS`."""
    chain = [slug]
    while True:
        if read_git(root, "rev-parse", "--verify", "--quiet", "%s/%s" % (CACHE_NS, chain[-1]))[0] == 0:
            origin = read_claim_body(root, chain[-1]).get("origin-slug", NO_VALUE)
        else:
            origin = read_patch_parent(chain[-1], root, moves if len(chain) == 1 else None) or NO_VALUE
        if origin == NO_VALUE:
            return chain[-1]
        chain.append(origin)
        if origin in chain[:-1] or len(chain) > ROOT_STEPS + 1:
            raise ValueError("the origins of %s %s, so no budget is its root: %s" % (
                slug, "run in a cycle" if origin in chain[:-1] else "pass %d builds" % ROOT_STEPS, " -> ".join(chain)))


def derive_patch_origin(build, root, moves=None):
    """The build whose budget `build`'s draws land on where `build` is a patch build: the root `resolve_budget_root`
    walks to from it, never a patch between the two. None for any other build; ValueError as that walk refuses."""
    top = resolve_budget_root(build, root, moves)
    return None if top == build else top


def read_drawn_budget(build, root):
    """`read_budget_rows` of `build` with the rows its lease holds added, `deploy_items.py`'s `read_root_budget`: what every
    reader of a budget's state asks, since a patch's draw on a closed build is on that build's lease and in no file of it
    (DEPL-dShippedRelease-30 S3)."""
    from deploy_items import read_root_budget   # it loads the deploy items, so here and only for a read of a budget's state
    return read_root_budget(build, root)


def read_lease_cache_ref(tail):
    """`<cache>/<tail>`, the clone's copy of the remote's lease `refs/gov/leases/<tail>`: the cache namespace
    is the unattended kit's own `LEASE_CACHE` line, read from its driver rather than spelled twice.
    LookupError where the kit does not resolve; ValueError where its driver declares no cache."""
    sh = resolve_kit_dir("unattended", "unattended.sh", KIT) / "unattended.sh"
    hit = LEASE_CACHE_LINE.search(sh.read_text(encoding="utf-8"))
    if not hit:
        raise ValueError("unattended.sh declares no LEASE_CACHE, so no period lease is read")
    return "%s/%s" % (hit.group(1), tail)


def derive_period_budget(cadence, period, root="."):
    """`(spent, total)` of one cadence period (TOOL-dWellOiledMachine-59 S4): `total` the base of
    `flow.rework-budget`, a period having no units; `spent` the `released` records on the first-parent
    chain of the period lease in the clone's cache, each a lap that ran and ended unwitnessed. A chain the
    cache lacks reads as no laps; contention writes no record and so draws nothing."""
    base, _per, _routes = read_budget_value(root)
    rc, out = read_git(root, "log", "--first-parent", "--format=%x01%B",
                       read_lease_cache_ref("run/%s/%s" % (cadence, period)), "--")
    laps = [m for m in out.split("\x01") if "\nstatus: released\n" in "\n%s\n" % m.replace("\r", "")]
    return (len(laps) if rc == 0 else 0), base


def read_period_key(key):
    """`(cadence, period)` of the key `run/<cadence>/<period>`; ValueError on any other shape."""
    hit = PERIOD_KEY.fullmatch(key)
    if not hit:
        raise ValueError("the key %r is not run/<cadence>/<period>" % key)
    return hit.group(1), hit.group(2)


def budget_state(build, root=".", held=None):
    """`open <spent>/<total>`, `spent`, or `unfrozen <spent>/<total>` where no freeze row is held; `held`,
    what `read_drawn_budget` answered where the caller read it, else a fresh read. A cadence period's key,
    `run/<cadence>/<period>`, answers `open <spent>/<total>` or `exhausted <spent>/<total>` from
    `derive_period_budget` (TOOL-dWellOiledMachine-59 S4)."""
    if build.startswith("run/"):
        spent, total = derive_period_budget(*read_period_key(build), root=root)
        return "%s %d/%d" % ("exhausted" if spent >= total else "open", spent, total)
    held = read_drawn_budget(build, root) if held is None else held
    if held["spent"] >= held["total"]:
        return "spent"
    return "%s %d/%d" % ("open" if held["frozen_any"] else "unfrozen", held["spent"], held["total"])


def classify_repeat(event):
    """The cause a repetition `event` draws, or `contention` for one another build or the remote caused,
    which draws nothing. ValueError on an event of neither set."""
    if event in CONTENTION:
        return "contention"
    if event in CAUSES:
        return event
    raise ValueError("the repetition %r is neither a cause, %s, nor contention, %s" % (
        event, " ".join(CAUSES), " ".join(CONTENTION)))


def count_returns(build, item, root="."):
    """`(n, converging or non-converging)`: the draws naming `item`, and whether they passed
    `flow.route-backs`. A spec subject's `review-round` draws are counted and never end its loop."""
    held = read_drawn_budget(build, root)
    mine = [cause for cause, it in held["draws"] if it == item]
    spec_rounds = item != build and mine and all(c == "review-round" for c in mine)
    return len(mine), "non-converging" if len(mine) > held["route-backs"] and not spec_rounds else "converging"


def promotion_target(build, item, blocking, root="."):
    """Where an item past its early limit goes: `unit` for a blocking item while the budget remains,
    `ask` for a non-blocking one, `on-exhausted` for a blocking one once the budget is spent."""
    if not blocking:
        return "ask"
    return "on-exhausted" if budget_state(build, root) == "spent" else "unit"


def derive_ending(value, units):
    """The ending a spent budget takes under `flow.on-exhausted` = `value`, `units` `{id: status}`: the value
    itself for `park-for-owner` and `close-incomplete`; under `best-effort-ending`, `land-green` where every
    unit not WONTDO is CLOSED and one is, `descope` where some unit is CLOSED, else `close-incomplete`, so a
    build with no units lands nothing. ValueError naming the key on any other value. Never a draw."""
    if value in ("park-for-owner", "close-incomplete"):
        return value
    if value != "best-effort-ending":
        raise ValueError("%s is %r, none of best-effort-ending, park-for-owner and close-incomplete" % (
            ENDING_KEY, value))
    counted = [s for s in units.values() if s != WONTDO]
    if counted and all(s == CLOSED for s in counted):
        return "land-green"
    return "descope" if CLOSED in counted else "close-incomplete"


def read_ending_value(root):
    """`flow.on-exhausted` at HEAD of `root`; ValueError naming the key on a policy refusal."""
    policy, _guard = read_policy_kit()
    try:
        return policy.resolve(ENDING_KEY, str(root), "HEAD").value
    except policy.Refusal as e:
        raise ValueError("%s does not resolve at HEAD: %s" % (ENDING_KEY, e)) from None


def read_period_ending(key, root):
    """The ending line of the cadence period `key`: `loop: budget · ending · <ending|none> · <open|exhausted>
    <spent>/<total>`, the ending `derive_ending`'s with no units where the period is exhausted, so
    `best-effort-ending` and `close-incomplete` answer `close-incomplete` (TOOL-dWellOiledMachine-59 S5)."""
    state = budget_state(key, root)
    ending = derive_ending(read_ending_value(root), {}) if state.startswith("exhausted ") else "none"
    return "%s: budget · ending · %s · %s" % (SAY, ending, state)


def read_ending(build, root, held=None, any_state=False):
    """The ending line of `build` at HEAD of `root`: `loop: budget · ending · <ending|none> · <state word>
    <spent>/<total> · open <ids|none> · disposed <word|unrecorded>`; `held`, what `read_drawn_budget`
    answered where the caller read it, else a fresh read; `any_state`, the ending `derive_ending`'s in
    every state rather than only a spent one. ValueError on a value or a row the grammar refuses;
    LookupError where a kit does not resolve."""
    root = pathlib.Path(root)
    held = read_drawn_budget(build, root) if held is None else held
    state = budget_state(build, root, held).split(" ", 1)[0]
    value = read_ending_value(root)
    units = dict(read_build_specs(build, root))
    ending = derive_ending(value, units) if any_state or state == "spent" else "none"
    opened = [uid for uid, status in units.items() if status not in (CLOSED, WONTDO)]
    disposed = read_disposition_release(root, build, EXHAUSTED_ITEM, ())
    return "%s: budget · ending · %s · %s %d/%d · open %s · disposed %s" % (
        SAY, ending, state, held["spent"], held["total"], " ".join(opened) or "none",
        disposed[1] if disposed else "unrecorded")


# ------------------------------------------------------------------------------------------ the writers
class DrawContention(ValueError):
    """The root of a draw is under a lease another draw or the root's own run holds, so nothing was drawn: no refusal, and the
    same draw made later may be."""


def freeze_budget(build, root):
    """The freeze row of `build` at HEAD, `budget · frozen · <units> unit(s) · <total>`, or None where any
    home of the build already holds one. The transition writer writes it on `designing` to `building`."""
    held = read_budget_rows(build, root, moves=[None])   # a non-empty `moves` skips the unrecorded-build read
    if held["frozen_any"]:
        return None
    base, per, _routes = read_budget_value(root)
    units = len(read_build_unit_ids(build, root))
    return FREEZE_ROW % (units, base + per * units)


def read_merge_attribute(root, rel):
    """What `git check-attr merge` answers for `rel` in `root`: `union`, `unspecified`, `set` or another
    driver; `unread` where git cannot answer."""
    rc, out = read_git(root, "check-attr", "merge", "--", rel)
    return out.rsplit(": ", 1)[-1].strip() if rc == 0 and out else "unread"


def record_draw(build, cause, item, root=".", lines=None, moves=None, notes=None, merges=None):
    """`("drawn", row)` after writing one draw row of `build`, a freeze row before it where one is owed,
    or `("exhausted", "<slug> · <spent>/<total>")` writing nothing. A patch build's draw, and a `RELEASE_RETRY`,
    is one record on the build lease of the root it draws on, `deploy_items.py`'s `run_root_draw`, whatever `lines`
    holds, and `DrawContention` where that lease is not free (DEPL-dShippedRelease-30). Every other draw, and
    those two where this repository takes no leases, is a row in a file: where `lines` is a list the rows are
    added to it, the transition writer's record, and no file is written, save a patch build's, which
    lands on its originating build's home, or, where that build holds no log record and the set holds no
    `log`, on the patch build's own run-state file, each row suffixed ` · budget <origin>` and the answer
    with it. Where `notes` is a list it is extended with the `disagree` entries of the build drawn on, and
    where `merges` is one, a draw committed to a log record adds `(record, its merge attribute)` to it.
    ValueError on a cause outside `CAUSES`, a derived cause given, an item outside `VALUE`, or a
    build with no home, a patch build with no run-state file under that rule among them."""
    check_draw_cause(cause, item)
    root = pathlib.Path(root).absolute()
    moves = read_transitions(build, root) if moves is None else moves
    origin, suffix = derive_patch_origin(build, root, moves), ""
    cause = PATCH + build if origin and cause != RELEASE_RETRY else cause
    if origin or cause == RELEASE_RETRY:
        from deploy_items import CONTENTION, LEASES_OFF, run_root_draw   # as in `read_drawn_budget`
        answer, said = run_root_draw(origin or build, cause, item, root)
        if answer == CONTENTION:
            raise DrawContention("%s · %s" % (origin or build, said))
        if answer != LEASES_OFF:
            return answer, said
    if origin:
        patch, build, lines, moves = build, origin, None, None
    held = read_budget_rows(build, root, moves)
    if origin and not held["record"] and "log" not in read_record_channels(root, "HEAD"):
        run = read_run_file(root, patch)
        if not run.is_file():
            raise ValueError("the patch build %s has no run-state file, and its draw on %s, which holds no transition "
                             "log record under a set without log, has no other home" % (patch, origin))
        held["home"], suffix = run.relative_to(root).as_posix(), " · budget %s" % origin
    if notes is not None:
        notes.extend(held["disagree"])
    if held["spent"] >= held["total"]:
        return "exhausted", "%s · %d/%d" % (build, held["spent"], held["total"])
    # the draw id, one per draw and the same on every home it is written to (TOOL-dDeclaredLoop-61)
    row = "draw · %s · %s · %d/%d · %s-%s" % (cause, item, held["spent"] + 1, held["total"], datetime.datetime.now(
        datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ"), secrets.token_hex(3))
    add = ([held["freeze"]] if held["freeze"] else []) + [row]
    if lines is not None:
        lines.extend(add)
        return "drawn", row
    if held["home"] is None:
        raise ValueError("%s has neither a transition log record nor a run-state file, so the draw has no "
                         "home" % build)
    path = pathlib.Path(root, held["home"])
    if not held["record"]:
        write_budget_rows(path, [r + suffix for r in add], False)
        return "drawn", row + suffix
    before = path.read_bytes()
    write_budget_rows(path, add, True)
    subject = "loop budget(%s): %s %d/%d" % (build, cause, held["spent"] + 1, held["total"])
    if read_git(root, "commit", "-q", "--only", "-m", subject, "--", held["home"])[0] != 0:
        path.write_bytes(before)
        raise ValueError("git could not commit the draw on %s, so nothing is drawn" % held["home"])
    if merges is not None:   # TOOL-dDeclaredLoop-67 S34: the record's merge rule, read once
        merges.append((held["home"], read_merge_attribute(root, held["home"])))
    return "drawn", row


def check_draw_cause(cause, item):
    """None where `cause` is one of `CAUSES` and `item` a value of `VALUE`; ValueError naming the cause for a
    `patch:` cause, which is derived and never given, or one outside the closed set, and naming the item."""
    if cause.startswith(PATCH):
        raise ValueError("the cause %s is derived: a patch build's draw is named patch:<its slug> from its "
                         "scenario, so it is never given" % cause)
    if cause not in CAUSES:
        raise ValueError("the cause %s is outside the closed set: %s %s<slug>" % (cause, " ".join(CAUSES), PATCH))
    if not VALUE.fullmatch(item or ""):
        raise ValueError("the item %r is outside [A-Za-z0-9._:+@-]+" % item)


# ------------------------------------------------------------------------------------------ the pre-claim budget
def read_request_rows(text, key):
    """`(rows, malformed)` of request `key`'s record, `text` its first-parent messages each opened by
    `REQUEST_SEP`, as the unattended driver's `--request-draw` hands them over: `rows` each draw row's
    `(cause, item)` in the order read, `malformed` each line opening `draw` outside the grammar or the
    closed cause set, and the header of each message that is no `gov-request <key>`. A row's typed figures
    are never read: the count is the rows'."""
    rows, malformed = [], []
    for msg in text.split(REQUEST_SEP):
        lines = [ln.rstrip("\r") for ln in msg.split("\n") if ln.strip()]
        if not lines:
            continue
        if lines[0] != "%s %s" % (REQUEST_HEADER, key):
            malformed.append(lines[0])
            continue
        for line in lines[1:]:
            if not line.startswith("draw"):
                continue
            hit = REQUEST_ROW.fullmatch(line)
            if hit and hit.group(1) in CAUSES and VALUE.fullmatch(hit.group(2)):
                rows.append(hit.group(1, 2))
            else:
                malformed.append(line)
    return rows, malformed


def derive_request_draw(cause, item, spent, total):
    """`("draw", "draw · <cause> · <item> · <spent + 1>/<total>")` for a request whose record holds `spent`
    rows of `total`, or `("exhausted", "exhausted · <spent>/<total>")` once they meet. It writes nothing:
    the driver's `--request-draw` commits the row. ValueError as `check_draw_cause` refuses."""
    check_draw_cause(cause, item)
    if spent >= total:
        return "exhausted", "exhausted · %d/%d" % (spent, total)
    return "draw", "draw · %s · %s · %d/%d" % (cause, item, spent + 1, total)


def print_request_draw(args, root):
    """`draw --request <key> | --request-text <file> --rows <file>`: the line `derive_request_draw` answers,
    its exit 0 or 3, each malformed row named on stderr first. ValueError for a key that is no content key,
    a text that does not key, no `--rows` or a cause refused; OSError where a file cannot be read;
    LookupError where the policy or memory-tree kit does not resolve."""
    if args.rows is None:
        raise ValueError("a request's draw takes --rows <file>, its record's first-parent messages")
    if args.request_text is not None:
        key = derive_request_content_key(read_request_text(args.request_text))
    elif re.fullmatch(r"[0-9a-f]{%d}" % KEY_HEX, args.request):
        key = args.request
    else:
        raise ValueError("--request %r is no content key of %d hex digits" % (args.request, KEY_HEX))
    rows, malformed = read_request_rows(pathlib.Path(args.rows).read_bytes().decode("utf-8", "replace"), key)
    for line in malformed:
        print("%s: budget · malformed request row, not counted · %s" % (SAY, line), file=sys.stderr)
    answer, said = derive_request_draw(args.cause, args.item, len(rows), read_budget_value(root)[0])
    print(said)
    return 3 if answer == "exhausted" else 0


def write_budget_rows(path, rows, record):
    """`rows` appended to the file at `path`: to a log record where `record`, its first rows after one
    blank line, else to a run-state file, each after its UTC stamp."""
    text = path.read_bytes().decode("utf-8", "replace")
    if record:
        lead = "" if any(ln.startswith(("budget · ", "draw · ")) for ln in text.split("\n")) else "\n"
        body = "".join(r + "\n" for r in rows)
    else:
        stamp = datetime.datetime.now(datetime.timezone.utc).strftime(STAMP)
        lead = "" if text.endswith("\n") or not text else "\n"
        body = "".join("%s %s\n" % (stamp, r) for r in rows)
    with open(path, "ab") as fh:
        fh.write((lead + body).encode("utf-8"))


def render_budget_fields(rows):
    """The trailer fields of a move's budget `rows`: `budget=frozen@<units>@<total>` for a freeze row and
    `draw=<cause>@<item>@<spent>+<total>` for a draw row. ValueError on a row outside the grammar, a second
    row of one kind, or a value outside `VALUE`."""
    out = {}
    for row in rows:
        hit = ROW.fullmatch(row)
        if not hit:
            raise ValueError("the budget row %r is outside its grammar" % row)
        name = "budget" if hit.group(2) is not None else "draw"
        value = "frozen@%s@%s" % hit.group(1, 2) if name == "budget" else "%s@%s@%s+%s" % hit.group(3, 4, 5, 6)
        if name in out:
            raise ValueError("the move carries a second %s row, %r, and its trailer holds one %s field" % (
                name, row, name))
        if not VALUE.fullmatch(value):
            raise ValueError("the %s field %r is outside [A-Za-z0-9._:+@-]+" % (name, value))
        out[name] = value
    return out


# ------------------------------------------------------------------------------------------ the plants
def write_budget_plant(top, case):
    """The scratch repository at `top` for `case`: the transition writer's plant, then this case's specs,
    run-state file and policy file, committed."""
    write_transition_plant(top, {"pre-spec": "pre-spec"}.get(case, "default"))
    units = {"mint-each-lap": 2, "unrecorded": 2, "re-entry": 3, "ending": 2}.get(case, 1)
    files = {FX_SPEC.replace(FX_UNIT, "TOOL-%s-%d" % (FX_BUILD, n)): PLANT_SPEC % (FX_BUILD, n)
             for n in range(2, units + 1)}
    if case == "ending":   # the second unit witnessed green, the first open, and nothing left to draw
        files[FX_SPEC.replace(FX_UNIT, "TOOL-%s-2" % FX_BUILD)] = (PLANT_SPEC % (FX_BUILD, 2)).replace("INPROGRESS", CLOSED)
        files[".governance/policy.toml"] = "[flow]\nrework-budget = 0\n"
    if case in ("pre-spec", "unrecorded", "trailer-only", "draws-survive-rotation", "confs-disagree",
                "unset-driver-root", "trailing-slash-agree", "no-confs"):
        files["memory/builds/%s/RUN.md" % FX_BUILD] = PLANT_RUN
    if case == "route-backs":
        files[".governance/policy.toml"] = "[flow]\nroute-backs = 3\nrework-budget = 6\n"
    if case in ("trailer-only", "patch-trailer-only", "patch-archived"):
        files[".governance/policy.toml"] = PLANT_TRAILER
    write_fixture_files(top, files)
    run_fixture_git(top, "add", "-A")
    run_fixture_git(top, "commit", "-q", "--allow-empty", "-m", "the budget plant")


def run_request_draw_plant(case):
    """One plant of `REQUEST_PLANTS`: its lines, then `loop: fixture · <case> · held` or `MISSED <why>`; 0 held,
    1 missed, 2 where a kit does not resolve."""
    from placement import (FX_DONE, FX_LIVE, OWNER_ITEM, PLACE_ITEM, parse_placement_blocks, read_fleet_user,
                           write_fixture_binding, write_placement_fixture)
    from probe import read_build_records
    top = pathlib.Path(tempfile.mkdtemp(prefix="loop-rq-")).absolute()
    misses, held = [], None
    try:
        print("%s: fixture · plant %s · %s" % (SAY, case, PLANTS[case]))

        def check(cond, why):
            """A miss named where `cond` does not hold."""
            if not cond:
                misses.append(why)

        driver = resolve_kit_dir("unattended", "unattended.sh", KIT) / "unattended.sh"
        bash = resolve_bash(driver)
        if bash is None:
            raise LookupError("no bash can run %s" % driver.as_posix())
        env = read_clean_env(USERNAME=read_fleet_user(), CLAUDE_CODE_SESSION_ID="s-fx", GOV_RUNLOG="0",
                             PYTHONIOENCODING="utf-8")
        root = write_placement_fixture(top, 'placement = "declared-checked"\n', driver=True, remote=True)
        write_fixture_binding(root, env)
        origin = top / "origin.git"
        store = pathlib.Path(run_fixture_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")) / "requests"
        text = "Keep the lander's push bounded, zq-budget-marker-14\n"
        key = derive_request_content_key(text)
        write_fixture_files(store, {"%s.md" % key: text})
        ref = "refs/gov/requests/%s" % key

        def run_tool(argv, repo=root, put=None):
            """`(exit, output)` of `argv` run as a process in `repo` under the plant's environment, echoed."""
            p = subprocess.run(argv, cwd=str(repo), capture_output=True, text=True, encoding="utf-8", errors="replace",
                               env=dict(env, **(put or {})), timeout=900)
            out = (p.stdout + p.stderr).strip()
            print("%s: fixture · %s · exit %d · %s" % (SAY, " ".join(argv[2:4]), p.returncode, out.replace("\n", " / ")[-500:]))
            return p.returncode, out

        def run_driver_verb(*argv, repo=root):
            """The unattended driver run in `repo` with `argv`."""
            return run_tool([bash, driver.as_posix(), *argv], repo)

        def run_draw(cause="route-back", item=PLACE_ITEM, repo=root):
            """One `--request-draw` of the plant's request."""
            return run_driver_verb("--request-draw", key, "--cause", cause, "--item", item, repo=repo)

        def run_placement_verb(*argv):
            """`placement.py` run in the fixture with `argv` and the plant's request."""
            return run_tool([sys.executable, str(KIT / "placement.py"), *argv, "--request", key])

        def read_ref_rows():
            """`[(sha, parents, message)]` of the remote's request ref, newest first along its first parents."""
            rc, out = read_git(origin, "log", "--first-parent", "--format=%x01%H%x02%P%x02%B", ref)
            return [tuple(m.split("\x02", 2)) for m in out.split("\x01") if m.strip()] if rc == 0 else []

        def read_block_count():
            """The blocks of the request's placement file."""
            return len(parse_placement_blocks(store / ("%s.placement" % key)))

        if case != "no-intake":   # the request recorded first, by the driver's own verb
            rc, out = run_driver_verb("--request", (store / ("%s.md" % key)).as_posix())
            check(rc == 0 and "recorded %s" % ref in out, "the request was not recorded: %s" % out[-200:])
        if case in ("placement-loop", "no-intake"):   # AC1, AC2
            check(case != "no-intake" or not read_ref_rows(), "the no-intake plant began with a request ref")
            place = ("place", "--declared", "continue", FX_DONE)
            rc, out = run_placement_verb(*place)
            check(rc == 0 and "draw · " not in out, "the first placement drew or did not place: %s" % out[-200:])
            for lap in range(1, 6):
                rc, out = run_placement_verb("check")
                check(rc == 1 and "refused — continue" in out, "check %d did not refuse: %s" % (lap, out[-200:]))
                rc, out = run_placement_verb(*place)
                if lap <= 4:
                    check(rc == 0 and "draw · route-back · %s · %d/4" % (PLACE_ITEM, lap) in out,
                          "re-placement %d did not draw %d/4: %s" % (lap, lap, out[-200:]))
                else:
                    check(rc == 3 and "placement: pre-claim budget exhausted — %s · 4/4" % key in out,
                          "re-placement 5 was not refused exhausted: %s" % out[-200:])
            check(read_block_count() == 5, "the loop wrote %d blocks, not 5" % read_block_count())
            check(len(read_ref_rows()) == 5, "the request ref holds %d commits, not the create and 4 rows" % len(read_ref_rows()))
            if case == "no-intake":
                check(read_git(origin, "rev-parse", "--verify", ref)[0] == 0,
                      "no record keyed request_content_key of the text, %s, was created" % key)
                rows = top / "rows.txt"
                rows.write_bytes(read_git(origin, "log", "--first-parent", "--format=%x01%B", ref)[1].encode("utf-8"))
                rc, out = run_tool([sys.executable, str(KIT / "budget.py"), "draw", "--request-text",
                                    (store / ("%s.md" % key)).as_posix(), "--rows", str(rows), "--cause", "route-back",
                                    "--item", PLACE_ITEM])
                check(rc == 3 and out == "exhausted · 4/4", "--request-text over the ref's rows answered %r" % out)
        elif case == "rows-on-ref":   # AC3
            for lap in (1, 2):
                rc, out = run_draw()
                check(rc == 0 and out.endswith("draw · route-back · %s · %d/4" % (PLACE_ITEM, lap)),
                      "draw %d answered %r" % (lap, out[-200:]))
            got = read_ref_rows()
            print("%s: fixture · ref · %s" % (SAY, " | ".join("%s<-%s %s" % (s[:7], p[:7] or "none", m.strip().replace("\n", " "))
                                                       for s, p, m in got)))
            check(len(got) == 3 and got[0][1] == got[1][0] and got[1][1] == got[2][0] and not got[2][1],
                  "the row commits are not each parented on the tip before them")
            check([m.strip().split("\n")[-1] for _s, _p, m in got[:2]] ==
                  ["draw · route-back · %s · 2/4" % PLACE_ITEM, "draw · route-back · %s · 1/4" % PLACE_ITEM]
                  and all(m.startswith("gov-request %s" % key) for _s, _p, m in got), "the row messages read %r" % got)
            check("zq-budget-marker-14" not in read_git(origin, "cat-file", "--batch-all-objects", "--batch")[1],
                  "a line of the request's text reached the remote")
        elif case == "two-nodes":   # AC4: the second clone's push held until the first has written
            shutil.copytree(root, top / "c2")   # a second clone, its untracked driver conf carried with it
            shim, at, go = top / "shim", (top / "at").as_posix(), (top / "go").as_posix()
            shim.mkdir()
            write_fixture_files(shim, {"git": '#!/bin/sh\ncase " $* " in *" push "*) if [ ! -e "%s.done" ]; then '
                                              ': > "%s"; n=0; while [ ! -e "%s" ] && [ $n -lt 1500 ]; do sleep 0.2; '
                                              'n=$((n+1)); done; : > "%s.done"; fi ;; esac\nexec "%s" "$@"\n'
                                              % (at, at, go, at, pathlib.Path(shutil.which("git")).as_posix())})
            # The shim goes first INSIDE bash: Git's `bin` launcher puts its own git folder ahead of a caller's PATH.
            held = subprocess.Popen([bash, "-c", 'PATH="$(cd "$0" && pwd):$PATH" exec bash "$@"', shim.as_posix(),
                                     driver.as_posix(), "--request-draw", key, "--cause", "route-back", "--item",
                                     PLACE_ITEM], cwd=str(top / "c2"), stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                    text=True, encoding="utf-8", errors="replace", env=env)
            for _n in range(1500):
                if os.path.exists(at) or held.poll() is not None:
                    break
                time.sleep(0.2)
            check(os.path.exists(at), "the second clone's draw never reached its push")
            rc, out = run_draw()
            check(rc == 0 and out.endswith("· 1/4"), "the first clone drew %r, not 1/4" % out[-200:])
            pathlib.Path(go).write_bytes(b"")
            out = held.communicate(timeout=900)[0].strip()
            print("%s: fixture · second clone · exit %d · %s" % (SAY, held.returncode, out.replace("\n", " / ")))
            check(held.returncode == 0 and out.endswith("· 2/4") and out.count("lost the race, re-read") == 1,
                  "the second clone did not re-read once and draw 2/4: %r" % out[-300:])
            counts = [m.strip().split(" · ")[-1] for _s, _p, m in read_ref_rows()[:2]]
            check(counts == ["2/4", "1/4"], "the ref's rows read %r, not 2/4 over 1/4" % counts)
        elif case == "unreachable":   # AC4, then the placement that draws nothing writes no block (S6)
            place = ("place", "--declared", "continue", FX_DONE)
            run_placement_verb(*place)
            run_placement_verb("check")
            run_fixture_git(root, "remote", "set-url", FIXTURE_REMOTE, (top / "gone.git").as_posix())
            rc, out = run_draw()
            check(rc == 2 and "not drawn, contention" in out, "an unreachable remote answered %d %r" % (rc, out[-200:]))
            rc, out = run_placement_verb(*place)
            check(rc == 2 and "pre-claim draw not recorded — " in out and "drew nothing, so no block is written" in out
                  and read_block_count() == 1,
                  "a re-placement with the remote unreachable answered %d, %d blocks: %r" % (rc, read_block_count(), out[-200:]))
            run_fixture_git(root, "remote", "set-url", FIXTURE_REMOTE, origin.as_posix())
            check(len(read_ref_rows()) == 1, "an unreachable draw added a row")
            write_fixture_files(store, {"abcdefabcdef.md": "Words that key to another request\n"})
            rc, out = run_driver_verb("--request-draw", "abcdefabcdef", "--cause", "route-back", "--item", PLACE_ITEM)
            check(rc == 2 and ", not abcdefabcdef, so no record is created" in out and len(read_git(origin, "for-each-ref", "refs/gov/requests")[1].splitlines()) == 1,
                  "a kept text keying to another request answered %d %r" % (rc, out[-200:]))
            # TOOL-dPlacedRequest-34 AC41: neither a record nor a kept text draws nothing and creates no ref;
            # a record deleted from the origin is created again from the kept text, parentless, under the row.
            rc, out = run_driver_verb("--request-draw", "0123456789ab", "--cause", "route-back", "--item", PLACE_ITEM)
            check(rc == 2 and "--request <file>" in out
                  and read_git(origin, "rev-parse", "-q", "--verify", "refs/gov/requests/0123456789ab")[0] != 0,
                  "a key with no record and no kept text answered %d %r, or a ref was created" % (rc, out[-200:]))
            gone = read_git(origin, "update-ref", "-d", ref)[0] == 0 and read_git(origin, "rev-parse", "-q", "--verify", ref)[0] != 0
            rc, out = run_draw()
            got = read_ref_rows()
            check(gone and rc == 0 and out.endswith("draw · route-back · %s · 1/4" % PLACE_ITEM) and len(got) == 2
                  and got[0][1] == got[1][0] and not got[1][1],
                  "a deleted record with its kept text answered %d %r over %d commit(s), not a row on a re-created "
                  "parentless record" % (rc, out[-200:], len(got)))
        elif case == "slug-retry":   # AC5: the draw entry.claim makes before a fresh slug, TOOL-dPlacedRequest-21's site
            rc, out = run_draw(item=CLAIM_ITEM)
            check(rc == 0 and out.endswith("draw · route-back · %s · 1/4" % CLAIM_ITEM), "the slug retry drew %r" % out)
            rc, out = run_draw(cause="retry", item=CLAIM_ITEM)
            check(rc == 2 and "the cause retry is outside the closed set" in out, "the cause retry answered %r" % out)
            check(len(read_ref_rows()) == 2, "the refused cause added a row")
            rows = top / "rows.txt"   # the record's messages, one malformed row and one under another key appended
            rows.write_bytes((read_git(origin, "log", "--first-parent", "--format=%x01%B", ref)[1] +
                              "\n\x01%s %s\n\ndraw · route-back · %s · two/4\n\x01%s 0123456789ab\n\ndraw · route-back · "
                              "%s · 1/4\n" % (REQUEST_HEADER, key, PLACE_ITEM, REQUEST_HEADER, PLACE_ITEM)).encode("utf-8"))
            budget = [sys.executable, str(KIT / "budget.py"), "draw"]
            for argv, owed in ((["--request", key, "--rows", str(rows)], (0, "draw · route-back · %s · 2/4" % PLACE_ITEM)),
                               (["--request", "XYZ", "--rows", str(rows)], (2, "'XYZ' is no content key")),
                               (["--request", key], (2, "takes --rows <file>")),
                               (["--build", FX_LIVE, "--rows", str(rows)], (2, "--rows is a request's record"))):
                rc, out = run_tool(budget + argv + ["--cause", "route-back", "--item", PLACE_ITEM])
                check(rc == owed[0] and owed[1] in out, "budget.py draw %s answered %d %r" % (" ".join(argv[:2]), rc, out[-300:]))
                if argv[2:3] == ["--rows"] and argv[0] == "--request" and rc == 0:
                    check("malformed request row, not counted · draw · route-back · %s · two/4" % PLACE_ITEM in out
                          and "not counted · %s 0123456789ab" % REQUEST_HEADER in out,
                          "the malformed rows were not named: %r" % out[-300:])
        elif case == "owner-after-exhausted":   # AC6
            place = ("place", "--declared", "continue", FX_DONE)
            run_placement_verb(*place)
            run_placement_verb("check")
            for _lap in range(4):
                run_draw()
            rc, out = run_placement_verb(*place)
            check(rc == 3 and "pre-claim budget exhausted" in out, "the spent request was placed: %s" % out[-200:])
            write_fixture_files(root, {".governance/policy.toml": 'placement = "owner-places"\n'})
            rel = read_build_records().write_disposition(str(root), FX_LIVE, "TOOL-%s-1" % FX_LIVE, OWNER_ITEM, "amend",
                                                         "terminal")
            run_fixture_git(root, "add", "-A")
            run_fixture_git(root, "commit", "-q", "-m", "the owner places")
            run_fixture_git(root, "push", "-q", FIXTURE_REMOTE, "main")
            run_fixture_git(root, "fetch", "-q", FIXTURE_REMOTE)
            rc, out = run_placement_verb("place", "--owner", str(root / rel))
            check(rc == 0 and "placer owner" in out and "draw · " not in out, "the owner's placement answered %s" % out[-200:])
            check(read_block_count() == 2 and len(read_ref_rows()) == 5,
                  "the owner's placement left %d blocks and %d ref commits, not 2 and 5" % (read_block_count(), len(read_ref_rows())))
    except LookupError as e:
        print("%s: fixture · %s · unarmed: %s" % (SAY, case, e))
        return 2
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError, ValueError) as e:
        misses.append("the plant could not run: %s" % (getattr(e, "stderr", None) or e))
    finally:
        if held is not None and held.poll() is None:
            held.kill()
            held.communicate()
        remove_tree(top)
    print("%s: fixture · %s · %s" % (SAY, case, "held" if not misses else "MISSED " + "; ".join(misses)))
    return 0 if not misses else 1


def run_budget_plant(case):
    """One plant: its lines, then `loop: fixture · <case> · held` or `MISSED <why>`; 0 held, 1 missed, 2
    where a kit does not resolve."""
    if case in REQUEST_PLANTS:
        return run_request_draw_plant(case)
    top = pathlib.Path(tempfile.mkdtemp(prefix="loop-budget-")).absolute()
    misses, here = [], os.getcwd()
    try:
        print("%s: fixture · plant %s · %s" % (SAY, case, PLANTS[case]))

        def run_verb(argv, repo=top):
            """`(exit, output)` of this module's `main(argv)` run at `repo`'s top level, the output echoed."""
            out = io.StringIO()
            os.chdir(repo)
            try:
                with contextlib.redirect_stdout(out):
                    rc = main(argv)
            finally:
                os.chdir(here)
            print(out.getvalue().rstrip())
            return rc, out.getvalue()

        def run_move(state, item, outcome, fields=None):
            """One move of the plant's build through the transition writer, given `fields`: None, or the refusal."""
            try:
                write_transition(top, FX_BUILD, state, item, outcome, "HEAD", {}, fields or {})
            except ValueError as e:
                print("%s: fixture · move %s · refused · %s" % (SAY, state, e))
                return str(e)
            return None

        def write_spec(n):
            """The plant build's n-th unit, its spec committed."""
            write_fixture_files(top, {FX_SPEC.replace(FX_UNIT, "TOOL-%s-%d" % (FX_BUILD, n)): PLANT_SPEC % (FX_BUILD, n)})
            run_fixture_git(top, "add", "-A")
            run_fixture_git(top, "commit", "-q", "-m", "unit %d" % n)

        def parse_draw_id(row):
            """`(row, id)`: a budget row with its draw id cut by `ROW`'s id group, and the id, None where it
            carries none."""
            hit = ROW.fullmatch(row)
            return (row[:hit.end(6)], hit.group(7)) if hit and hit.group(7) else (row, None)

        def read_rows(build=FX_BUILD):
            """The build's rows, printed, each answered with its draw id cut; a miss where a draw row carries none."""
            rows = read_budget_rows(build, top)["rows"]
            print("%s: fixture · rows %s · %s" % (SAY, build, " | ".join(rows) or "none"))
            cut = [parse_draw_id(r) for r in rows]
            check(all(i for r, i in cut if r.startswith("draw · ")), "a draw row carries no draw id")
            return [r for r, _i in cut]

        def check(cond, why):
            """A miss named where `cond` does not hold."""
            if not cond:
                misses.append(why)

        def run_driver_case():
            """The driver plants: this tree's unattended driver run in a scratch repository through `position.py`'s
            plant and `run_driver`; the misses."""
            from position import FX_IDS, FX_SLUG, run_driver, write_position_plant
            root = next((d for d in (KIT, *KIT.parents) if (d / ".git").exists()), KIT)
            policy = '[review.design]\nrounds = "fixed-count"\nround-count = 3\n'
            policy += {"spent-spec-round": "\n[flow]\nrework-budget = 0\n",
                       "driver-draws": '\n[flow]\nrework-budget = "0+1"\n'}.get(case, "")

            def write_driver_plant(at, text):
                """The position plant under `at` with the policy `text` committed and landed: `(repo, run-state file)`."""
                at.mkdir(exist_ok=True)
                repo = write_position_plant(at, "plan-line", root)[0]
                write_fixture_files(repo, {".governance/policy.toml": text})
                with open(repo / ".unattended.conf", "a", encoding="utf-8", newline="\n") as fh:
                    fh.write('\nSPEC_TOKENS_CLI=""\nRUN_CLAIMS="off"\n')
                # The copied conf names a design this repository does not hold, so an armed carries join refuses every
                # dispatch at check 49 before its draw. The key is blanked on its own line, as the driver's test of it
                # reads any line with a value.
                conf = repo / ".memory-tree.conf"
                conf.write_text(re.sub(r"(?m)^SPEC_CARRIES_CUTOFF=.*$", 'SPEC_CARRIES_CUTOFF=""',
                                       conf.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
                run_fixture_git(repo, "add", "-A")
                run_fixture_git(repo, "commit", "-q", "-m", "the budget plant's policy")
                # the review bounds read the landed revision
                run_fixture_git(repo, "push", "-q", run_fixture_git(repo, "remote"), "main")
                return repo, repo / "memory" / "builds" / FX_SLUG / "RUN.md"

            repo, run = write_driver_plant(top, policy)
            missed = []

            def run_round(subject, blockers):
                """One `--review` round: `(exit, output)`, echoed."""
                out, rc = run_driver(repo, "--review", FX_SLUG, "--subject", subject, "--verdict", "BLOCKED", "--blockers",
                                     str(blockers))
                print("%s: fixture · review %s · exit %d · %s" % (SAY, subject, rc, out.strip().replace("\n", " / ")[:400]))
                return rc, out

            def read_count(text):
                """How many lines of the run-state file hold `text`."""
                return run.read_text(encoding="utf-8").count(text)

            if case == "driver-draws":
                unit = FX_IDS[0]
                run_round(unit, 3)
                check_one = read_count("draw · ")
                run_round(unit, 2)
                run_round("%s-spec-set-r2" % FX_SLUG, 1)
                for n in (1, 2, 3):   # the second dispatch draws the budget's last, so the third finds it spent
                    out, rc = run_driver(repo, "--dispatch", FX_SLUG, "--pass", unit, "--writes", "work/a.txt")
                    print("%s: fixture · dispatch %d · exit %d · %s" % (SAY, n, rc, out.strip().replace("\n", " / ")[:300]))
                    if rc != (n == 3) or read_count(" dispatch · item ") != min(n, 2):
                        missed.append("dispatch %d exited %d over %d dispatch row(s)" % (n, rc, read_count(" dispatch · item ")))
                if "budget · exhausted · %s · 3/3" % FX_SLUG not in out:
                    missed.append("the third dispatch was not refused naming the spent budget")
                cut = [parse_draw_id(ln.split(" ", 1)[1]) for ln in run.read_text(encoding="utf-8").split("\n")
                       if RUN_ROW.fullmatch(ln)]
                rows = [r for r, _i in cut]
                print("%s: fixture · rows %s · %s" % (SAY, FX_SLUG, " | ".join(rows) or "none"))
                if not all(i for r, i in cut if r.startswith("draw · ")):
                    missed.append("a draw row carries no draw id")
                owed = [FREEZE_ROW % (3, 3), "draw · review-round · %s · 1/3" % unit,
                        "draw · review-round · %s-spec-set-r2 · 2/3" % FX_SLUG, "draw · re-dispatch · %s · 3/3" % unit]
                if check_one != 0:
                    missed.append("the first round drew")
                if rows != owed:
                    missed.append("the rows read %s" % " | ".join(rows))
            elif case == "driver-exhausted":   # TOOL-dDeclaredLoop-31: AC2, AC3 and AC4
                before = run.read_bytes()
                out, rc = run_driver(repo, "--exhausted", FX_SLUG)
                print("%s: fixture · exhausted unspent · exit %d · %s" % (SAY, rc, out.strip().replace("\n", " / ")[:400]))
                if rc != 1 or "unfrozen" not in out or run.read_bytes() != before:
                    missed.append("--exhausted under the default budget was not refused naming unfrozen, the file unchanged")
                abort = ("--abort", FX_SLUG, "--code", "budget-exhausted", "--reason", "r")
                out, rc = run_driver(repo, *abort)
                print("%s: fixture · abort unrecorded · exit %d · %s" % (SAY, rc, out.strip().replace("\n", " / ")[:400]))
                if rc != 1 or run.read_bytes() != before:
                    missed.append("the budget-exhausted abort with no exhaustion row was not refused")
                for uid in FX_IDS[1:]:   # one unit left open, the others witnessed green
                    spec = repo / "memory" / "builds" / FX_SLUG / "spec" / ("2026-01-01-spec-%s.md" % uid)
                    text = spec.read_text(encoding="utf-8").replace("**Status:** INPROGRESS", "**Status:** " + CLOSED)
                    write_fixture_files(repo, {spec.relative_to(repo).as_posix(): text})
                write_fixture_files(repo, {".governance/policy.toml": policy + '\n[flow]\nrework-budget = 0\n'
                                                                               'on-exhausted = "close-incomplete"\n'})
                run_fixture_git(repo, "add", "-A")
                run_fixture_git(repo, "commit", "-q", "-m", "the budget spent, one unit open")
                run_fixture_git(repo, "push", "-q", run_fixture_git(repo, "remote"), "main")
                owner = "only the owner raises %s" % BUDGET_KEY
                row = "decision · item %s · reason ending close-incomplete · spent 0/0 · open %s" % (ENDING_KEY, FX_IDS[0])
                run_round(FX_SLUG, 3)
                rc, out = run_round(FX_SLUG, 2)
                if rc != 1 or "--exhausted %s" % FX_SLUG not in out:
                    missed.append("the build slug's second round was not refused naming --exhausted")
                for n in (1, 2):
                    out, rc = run_driver(repo, "--exhausted", FX_SLUG)
                    print("%s: fixture · exhausted %d · exit %d · %s" % (SAY, n, rc, out.strip().replace("\n", " / ")[:400]))
                    if rc != 0 or read_count(row) != 1 or owner not in out:
                        missed.append("--exhausted %d did not leave one row %s, naming that %s" % (n, row, owner))
                rc, out = run_round(FX_SLUG, 1)
                if rc != 1 or "close-incomplete" not in out or owner not in out:
                    missed.append("a round after the exhaustion row was not refused naming its ending")
                for _n in range(2):
                    out, rc = run_driver(repo, "--dispatch", FX_SLUG, "--pass", FX_IDS[0], "--writes", "work/a.txt")
                    print("%s: fixture · dispatch · exit %d · %s" % (SAY, rc, out.strip().replace("\n", " / ")[:300]))
                if rc != 1 or "close-incomplete" not in out or owner not in out:
                    missed.append("the second dispatch was not refused naming the ending")
                for item in ("keepalive-reaped", "parked-decisions-surfaced"):
                    run_driver(repo, "--attest", FX_SLUG, "--item", item)
                out, rc = run_driver(repo, *abort)
                print("%s: fixture · abort unfiled · exit %d · %s" % (SAY, rc, out.strip().replace("\n", " / ")[:400]))
                if rc != 1 or FX_IDS[0] not in out:
                    missed.append("the abort with %s unfiled was not refused naming it" % FX_IDS[0])
                run_driver(repo, "--rescope", FX_SLUG, "--act", "defer", "--item", FX_IDS[0], "--reason", "r")
                out, rc = run_driver(repo, *abort)
                print("%s: fixture · abort filed · exit %d · %s" % (SAY, rc, out.strip().replace("\n", " / ")[:400]))
                text = run.read_text(encoding="utf-8") if run.is_file() else ""
                if rc != 0 or "phase: ABORTED" not in text or "halt-code: budget-exhausted" not in text \
                        or read_git(repo, "rev-parse", "--verify", "main")[0] != 0:
                    missed.append("the abort with every open unit filed did not end the run ABORTED under budget-exhausted")
            elif case == "driver-exhausted-by":   # TOOL-dWellOiledMachine-990: AC1 and AC2, the steps of its §4
                said = "%s: fixture · step %d · exit %d · %s"
                row = "decision · item %s · reason ending " % ENDING_KEY
                run_round(FX_IDS[0], 3)
                run_round(FX_IDS[0], 2)
                state = budget_state(FX_SLUG, repo)
                print("%s: fixture · step 1 · %s" % (SAY, state))
                if state.split(" ", 1)[0] != "open":
                    missed.append("step 1: the budget read %s, not open" % state)
                tail = " · cause spend-cap · pick %s" % read_ending(FX_SLUG, repo, any_state=True).split(" · ")[2]
                for step, by, owed in ((2, (), ("only once its rework budget is spent",)),
                                       (3, ("--by", "lap"), ("outside the closed set", "spend-cap"))):
                    before = run.read_bytes()
                    out, rc = run_driver(repo, "--exhausted", FX_SLUG, *by)
                    print(said % (SAY, step, rc, out.strip().replace("\n", " / ")[:400]))
                    if rc != 1 or not all(w in out for w in owed) or run.read_bytes() != before:
                        missed.append("step %d: --exhausted %s was not refused naming %s, the file unchanged" % (
                            step, " ".join(by) or "bare", " and ".join(owed)))
                for step in (4, 5):
                    out, rc = run_driver(repo, "--exhausted", FX_SLUG, "--by", "spend-cap")
                    print(said % (SAY, step, rc, out.strip().replace("\n", " / ")[:400]))
                    rows = [ln for ln in run.read_text(encoding="utf-8").split("\n") if row in ln]
                    if rc != 0 or len(rows) != 1 or not rows[0].endswith(tail) \
                            or " · spent %s · " % state.split(" ", 1)[-1] not in rows[0]:
                        missed.append("step %d: --by spend-cap did not leave one row ending%s, spent %s: %s" % (
                            step, tail, state, " | ".join(rows) or "none"))
                    if step == 5 and "already recorded, unchanged" not in out:
                        missed.append("step 5: the second --by spend-cap did not print the standing ending")
                repo, run = write_driver_plant(top / "lap", policy + '\n[flow]\non-exhausted = "lap"\n')
                run_round(FX_IDS[0], 3)
                run_round(FX_IDS[0], 2)
                before = run.read_bytes()
                out, rc = run_driver(repo, "--exhausted", FX_SLUG, "--by", "spend-cap")
                print(said % (SAY, 6, rc, out.strip().replace("\n", " / ")[:400]))
                if rc != 1 or "budget.py ending --any-state does not answer" not in out or run.read_bytes() != before:
                    missed.append("step 6: --by spend-cap under on-exhausted = lap, a value the catalogue refuses, "
                                  "was not refused naming budget.py ending --any-state, the file unchanged")
            else:
                run_round(FX_IDS[0], 3)
                rc, out = run_round(FX_IDS[0], 2)
                if rc != 0 or read_count("review · item %s · " % FX_IDS[0]) != 2:
                    missed.append("the spec subject's second round under a spent budget was not recorded")
                run_round(FX_SLUG, 3)
                rc, out = run_round(FX_SLUG, 2)
                if rc != 1 or ENDING_KEY not in out or read_count("review · item %s · " % FX_SLUG) != 1:
                    missed.append("the build slug's second round was not refused naming %s" % ENDING_KEY)
                if read_count("draw · ") or read_count("budget · "):
                    missed.append("a spent budget wrote a row")
            return missed

        if case in ("driver-draws", "spent-spec-round", "driver-exhausted", "driver-exhausted-by"):
            misses += run_driver_case()
        elif case == "value":
            for value, owed in (('"4+2"', "base 4 per-unit 2"), ("6", "base 6 per-unit 0"), ('"4+"', BUDGET_KEY)):
                repo = top / ("v%d" % len(value))
                repo.mkdir()
                run_fixture_git(repo, "init", "-q", "--template=", "-b", "main")
                write_fixture_files(repo, {".governance/policy.toml": "[flow]\nrework-budget = %s\n" % value})
                run_fixture_git(repo, "add", "-A")
                run_fixture_git(repo, "commit", "-q", "-m", "policy")
                rc, out = run_verb(["value"], repo)
                check(owed in out and rc == (2 if owed == BUDGET_KEY else 0), "value %s read %r, exit %d" % (
                    value, out.strip(), rc))
        elif case == "state-answers":   # KICK-dKeptSession-26 AC6 (S6): each of budget_state's three answers
            for name in ("open", "spent", "unfrozen"):
                repo = top / name
                repo.mkdir()
                write_budget_plant(repo, case)
                if name == "open":   # frozen at one unit, 4+2, then one draw
                    write_transition(repo, FX_BUILD, "designing", "item.design.exit", "recorded", "HEAD", {}, {})
                    record_draw(FX_BUILD, "fix-pass", FX_UNIT, repo)
                elif name == "spent":
                    write_fixture_files(repo, {".governance/policy.toml": "[flow]\nrework-budget = 0\n"})
                    run_fixture_git(repo, "add", "-A")
                    run_fixture_git(repo, "commit", "-q", "-m", "a spent budget")
                rc, out = run_verb(["state", "--build", FX_BUILD], repo)
                owed = budget_state(FX_BUILD, repo)
                print("%s: fixture · state-answers · %s · budget_state %s" % (SAY, name, owed))
                check(rc == 0 and out.strip() == owed and owed.split(" ")[0] == name,
                      "the %s build's state read %r, exit %d, where budget_state answers %r" % (name, out.strip(), rc, owed))
        elif case == "no-own-conf-read":   # TOOL-dDeclaredLoop-76 AC1: this module's own file, no scratch tree
            own = pathlib.Path(__file__)
            try:
                bound = [f.name for f in derive_fixture_boundary(ast.parse(own.read_text(encoding="utf-8"), str(own)))]
                hits = derive_conf_reads(own)
            except SyntaxError as e:
                bound, hits = [], []
                check(False, "%s does not parse: %s" % (own.name, e))
            except LoopError as e:   # TOOL-dDeclaredLoop-86 S21: a missing loop_lib or a stale tree_lib, a miss
                bound, hits = [], []
                check(False, str(e))
            print("%s: fixture · fixture boundary: %d functions — %s" % (SAY, len(bound), ", ".join(bound) or "none"))
            for line, kind in hits:
                print("%s: fixture · conf read · %s:%d %s" % (SAY, own.name, line, kind))
            check(not hits, "%d conf read(s) in %s" % (len(hits), own.name))
            # TOOL-dDeclaredLoop-80 AC2: the boundary's lasting arm, a whole-token match over defs alone; its
            # loop_lib.py stub binds no conf name (TOOL-dDeclaredLoop-86 S15)
            staged = top / "staged.py"
            write_fixture_files(top, {staged.name: 'def check_plant_root(tree): return tree / ".unattended.conf"\n'
                                      'async def build_fixture_tree(t): return ".memory-tree.conf"\n'
                                      'def read_planted_root(t): return ".unattended.conf"\n'
                                      'class fixture_rows:\n    CONF = ".memory-tree.conf"\n',
                                      "loop_lib.py": "NOTHING = 0\n"})
            bound = [f.name for f in derive_fixture_boundary(ast.parse(staged.read_text(encoding="utf-8")))]
            try:
                hits = derive_conf_reads(staged)
            except LoopError as e:
                hits = []
                check(False, str(e))
            print("%s: fixture · %s · fixture boundary: %d functions — %s" % (SAY, staged.name, len(bound),
                                                                             ", ".join(bound) or "none"))
            for line, kind in hits:
                print("%s: fixture · conf read · %s:%d %s" % (SAY, staged.name, line, kind))
            check(bound == ["check_plant_root", "build_fixture_tree"] and hits == [(3, "conf name"), (5, "conf name")],
                  "%s answered boundary %s and hits %s, owed the first two defs and lines 3 and 5" % (
                      staged.name, bound, hits))
            # TOOL-dDeclaredLoop-90 S5: the skew of a memory-tree kit older than TOOL-dDeclaredLoop-88, a kit
            # pair whose tree_lib lacks derive_constant_charges, its loader run in a fresh process
            import subprocess
            skew = "tree_lib lacking derive_constant_charges"
            try:
                mt = pathlib.Path(load_tree_lib().__file__).parent
            except LoopError as e:
                mt = None
                check(False, "%s: %s" % (skew, e))
            if mt:
                pair = top / "skew"
                for kit, name in ((KIT, "loop_lib.py"), (mt, "tree_lib.py")):
                    (pair / kit.name).mkdir(parents=True)
                    shutil.copyfile(kit / name, pair / kit.name / name)
                with open(pair / mt.name / "tree_lib.py", "a", encoding="utf-8", newline="\n") as fh:
                    fh.write('\nglobals().pop("derive_constant_charges", None)\n')
                probe = ("import sys; sys.path.insert(0, sys.argv[1]); import loop_lib\n"
                         "try: loop_lib.load_tree_lib()\n"
                         "except loop_lib.LoopError as e: print(e); sys.exit(1)\n")
                p = subprocess.run([sys.executable, "-I", "-c", probe, str(pair / KIT.name)], capture_output=True,
                                   text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
                print("%s: fixture · no-own-conf-read · %s · exit %d · %s" % (
                    SAY, skew, p.returncode, (p.stdout + p.stderr).strip() or "no output"))
                check(p.returncode == 1 and "derive_constant_charges" in p.stdout
                      and "govkit update --kits memory-tree" in p.stdout and "Traceback" not in p.stdout + p.stderr,
                      "%s: exit %d, owed exit 1 naming derive_constant_charges and the update command, no "
                      "traceback" % (skew, p.returncode))
        elif case == "root-source":   # TOOL-dDeclaredLoop-76 AC3: each root paired with the conf it came from
            for name, confs, owed in (("driver", {".unattended.conf": "MEMORY_ROOT=records\n"}, ("records", ".unattended.conf")),
                                      ("tree", {".memory-tree.conf": "MEMORY_ROOT=records\n"}, ("records", ".memory-tree.conf")),
                                      ("neither", {}, ("memory", "default")),
                                      # TOOL-dDeclaredLoop-82 AC15 (S15): each conf alone, the key unset
                                      ("driver-unset", {".unattended.conf": 'PHASES_EXTRA=""\n'},
                                       ("memory", ".unattended.conf")),
                                      ("tree-unset", {".memory-tree.conf": 'FAMILIES="tool:TOOL"\n'},
                                       ("memory", ".memory-tree.conf"))):
                folder = top / name
                folder.mkdir()
                run_fixture_git(folder, "init", "-q", "--template=", "-b", "main")
                write_fixture_files(folder, confs)
                try:
                    got = (resolve_memory_root_source(folder), resolve_memory_root(folder))
                except ValueError as e:   # a read_driver_conf refusal, a LoopError, is a ValueError
                    got = ("refused", str(e))
                print("%s: fixture · root-source · %s · %s · %s" % (SAY, name, got[0], got[1]))
                check(got == (owed, owed[0]), "%s answered %s, owed %s" % (name, got, owed))
        elif case == "conf-read-forms":   # TOOL-dDeclaredLoop-82 AC1, AC10, AC16 (S1, S10, S16): one row per form
            first = "import loop_lib as ll\ndef read_root(tree): return (tree / ll.UNATTENDED_CONF).read_text()\n"
            rows = (("constant", first, [(2, "conf constant")]),
                    ("fixture-code", first.replace("read_root", "check_plant_root"), []),
                    ("bash-string", "import subprocess\ndef read_root_bash():\n    return subprocess.run(['bash', "
                                    "'-c', '. \"$ROOT/.unattended.conf\"; printf %s \"$MEMORY_ROOT\"'])\n",
                     [(3, "conf name")]),
                    ("aliased-reader", "from loop_lib import read_driver_conf as rdc\n"
                                       "def read_root(tree): return rdc(tree, ['MEMORY_ROOT'])\n",
                     [(2, "reader call")]),
                    ("docstrings", '"""Names .unattended.conf."""\nclass Rows:\n    """Names .unattended.conf."""\n'
                                   'def read_rows():\n    """Names .unattended.conf."""\n'
                                   'async def read_rows_later():\n    """Names .unattended.conf."""\n', []))
            write_fixture_files(top / "with-lib", {"loop_lib.py": 'UNATTENDED_CONF = ".unattended.conf"\n'})
            for name, text, owed in rows:
                write_fixture_files(top / "with-lib", {name + ".py": text})
                got = derive_conf_reads(top / "with-lib" / (name + ".py"))
                print("%s: fixture · conf-read-forms · %s · %s" % (SAY, name, ", ".join(
                    "line %d %s" % hit for hit in got) or "no hit"))
                check(got == owed, "%s answered %s, owed %s" % (name, got, owed))
            # TOOL-dDeclaredLoop-86 S13: a Path binding, an annotated binding and a star import, each a folder
            # holding its module beside a loop_lib.py binding a conf's name in that form
            for name, lib, text in (
                    ("path-binding", 'from pathlib import Path\nUNATTENDED_CONF_PATH = Path(".unattended.conf")\n',
                     "import loop_lib as ll\ndef read_root(tree): return tree / ll.UNATTENDED_CONF_PATH\n"),
                    ("annotated-binding", 'CONF: str = ".memory-tree.conf"\n',
                     "import loop_lib as ll\ndef read_root(tree): return tree / ll.CONF\n"),
                    ("star-import", 'CONF = ".unattended.conf"\n',
                     "from loop_lib import *\ndef read_root(tree): return tree / CONF\n")):
                write_fixture_files(top / name, {"loop_lib.py": lib, name + ".py": text})
                got = derive_conf_reads(top / name / (name + ".py"))
                print("%s: fixture · conf-read-forms · %s · %s" % (SAY, name, ", ".join(
                    "line %d %s" % hit for hit in got) or "no hit"))
                check(got == [(2, "conf constant")], "%s answered %s, owed one conf constant" % (name, got))
            # TOOL-dDeclaredLoop-87 S3: the repo's own binding idioms, each inside the class and outside 86's
            # shape list, then a join naming no conf, the liveness negative
            for name, lib, opens, reads, owed in (
                    ("joined-path", 'CONF = ROOT / ".unattended.conf"\n', "import loop_lib as ll", "ll.CONF",
                     [(2, "conf constant")]),
                    ("os-path-join", 'CONF = os.path.join(ROOT, ".memory-tree.conf")\n', "import loop_lib as ll",
                     "ll.CONF", [(2, "conf constant")]),
                    ("multi-argument-path", 'CONF = Path(ROOT, "cfg", ".unattended.conf")\n',
                     "import loop_lib as ll", "ll.CONF", [(2, "conf constant")]),
                    ("aliased-from-import", 'CONF = ROOT / ".unattended.conf"\n', "from loop_lib import CONF as C",
                     "C", [(2, "conf constant")]),
                    ("non-conf-join", 'OTHER = ROOT / "other.toml"\n', "import loop_lib as ll", "ll.OTHER", []),
                    # TOOL-dDeclaredLoop-89 S3: a global loader and module-level walrus, for and with targets,
                    # then a global loader naming no conf and one naming it in its docstring alone
                    ("global-loader", 'CONF = None\ndef load(): global CONF; CONF = HERE.parent / ".unattended.conf"\n',
                     "import loop_lib as ll", "ll.CONF", [(2, "conf constant")]),
                    ("with-held-loader", 'def read_kit_conf():\n    global KIT_CONF\n'
                                         '    with open(ROOT / ".memory-tree.conf") as fh:\n'
                                         '        KIT_CONF = fh.read()\n',
                     "import loop_lib as ll", "ll.KIT_CONF", [(2, "conf constant")]),
                    ("walrus-target", 'if (WCONF := ROOT / ".unattended.conf").exists(): pass\n',
                     "import loop_lib as ll", "ll.WCONF", [(2, "conf constant")]),
                    ("for-target", 'for FCONF in (ROOT / ".memory-tree.conf",): pass\n', "import loop_lib as ll",
                     "ll.FCONF", [(2, "conf constant")]),
                    ("with-target", 'with open(ROOT / ".unattended.conf") as FH: pass\n', "import loop_lib as ll",
                     "ll.FH", [(2, "conf constant")]),
                    ("plain-global", "def reset(): global COUNTER; COUNTER = 0\n", "import loop_lib as ll",
                     "ll.COUNTER", []),
                    ("docstring-loader", 'def note(): """Reads .unattended.conf."""; global NOTE; NOTE = 1\n',
                     "import loop_lib as ll", "ll.NOTE", []),
                    # TOOL-dDeclaredLoop-90 S2: charge rule 2's whole predicate, a conf name in a value-less
                    # annotation, in a subscript target and in a module-level for body
                    ("annotation-only", 'ANNO: Literal[".unattended.conf"]\n', "import loop_lib as ll", "ll.ANNO",
                     [(2, "conf constant")]),
                    ("subscript-target", 'D[".memory-tree.conf"] = 1\n', "import loop_lib as ll", "ll.D",
                     [(2, "conf constant")]),
                    ("for-body", 'for _i in range(1): FOR_BODY = ROOT / ".unattended.conf"\n', "import loop_lib as ll",
                     "ll.FOR_BODY", [(2, "conf constant")])):
                write_fixture_files(top / name, {"loop_lib.py": lib,
                                                 name + ".py": "%s\ndef read_root(): return open(%s).read()\n" % (
                                                     opens, reads)})
                got = derive_conf_reads(top / name / (name + ".py"))
                print("%s: fixture · conf-read-forms · %s · %s" % (SAY, name, ", ".join(
                    "line %d %s" % hit for hit in got) or "no hit"))
                check(got == owed, "%s answered %s, owed %s" % (name, got, owed))
            # TOOL-dDeclaredLoop-91 S3, S4: the module-scope group, a name bound in a part of a definition Python
            # evaluates in module scope, then a walrus in a function body and one in a class body, the liveness
            # negatives; each row's loop_lib.py also runs by exec, and every name it binds to a conf's path must
            # be one derive_conf_constants answers, the over-report of the lambda row's own target aside
            for name, lib, reads, owed in (
                    ("class-global", "class Cfg:\n"
                                     "    global CONF_K\n"
                                     '    CONF_K = ROOT / ".unattended.conf"\n', "ll.CONF_K", [(2, "conf constant")]),
                    ("default-walrus", "def f(x=(DCONF := ROOT\n"
                                       '                  / ".memory-tree.conf")): pass\n', "ll.DCONF",
                     [(2, "conf constant")]),
                    ("keyword-default-walrus", "def fk(*, y=(KWCONF := ROOT\n"
                                               '                     / ".unattended.conf")): pass\n', "ll.KWCONF",
                     [(2, "conf constant")]),
                    ("lambda-default-walrus", "g = lambda x=(LCONF := ROOT\n"
                                              '              / ".unattended.conf"): x\n', "ll.LCONF",
                     [(2, "conf constant")]),
                    ("class-base-walrus", "class KB(type(BCONF :=\n"
                                          '                ".memory-tree.conf")): pass\n', "ll.BCONF",
                     [(2, "conf constant")]),
                    ("decorator-walrus", '@(lambda fn, _=(DECO := ROOT / ".unattended.conf"): fn)\n'
                                         "def h(): pass\n", "ll.DECO", [(2, "conf constant")]),
                    ("function-body-walrus", "def h2():\n"
                                             '    (HLOCAL := ".unattended.conf")\n', "ll.HLOCAL", []),
                    ("class-body-walrus", "class K2:\n"
                                          '    KATTR = (KW := ".unattended.conf")\n', "ll.KW", [])):
                write_fixture_files(top / name, {"loop_lib.py": lib,
                                                 name + ".py": "import loop_lib as ll\ndef read_root(): return open(%s)"
                                                               ".read()\n" % reads})
                got = derive_conf_reads(top / name / (name + ".py"))
                print("%s: fixture · conf-read-forms · %s · %s" % (SAY, name, ", ".join(
                    "line %d %s" % hit for hit in got) or "no hit"))
                check(got == owed, "%s answered %s, owed %s" % (name, got, owed))
                ns = {"ROOT": pathlib.PurePath(".")}
                exec(lib, ns)   # the row's own literal above, no input from outside the plant
                bound = {k for k, v in ns.items() if k != "__builtins__" and check_conf_name(ast.Constant(str(v)))}
                missed = ", ".join(sorted(bound - derive_conf_constants(top / name / "loop_lib.py")))
                print("%s: fixture · parity · %s · missed %s" % (SAY, name, missed or "none"))
                check(not missed, "%s: the rule missed %s, which the execution bound" % (name, missed))
            write_fixture_files(top / "no-lib", {"constant.py": first})
            try:
                got = "answered %s" % derive_conf_reads(top / "no-lib" / "constant.py")
            except LoopError as e:   # TOOL-dDeclaredLoop-86 S13: a missing sibling is a refusal, never an empty set
                got = "raised %s" % e
            print("%s: fixture · conf-read-forms · constant, no loop_lib beside it · %s" % (SAY, got))
            check(got.startswith("raised") and "loop_lib.py" in got, "the module with no loop_lib beside it %s" % got)
            # TOOL-dDeclaredLoop-88 S33: the route to tree_lib unlocatable, blocked from import and unparseable,
            # each a LoopError naming the update command, never a traceback
            import unittest.mock
            import loop_lib
            broken = top / "broken-tree-lib"
            write_fixture_files(broken, {"tree_lib.py": "def derive_docstring_ids(:\n"})
            # TOOL-dDeclaredLoop-94 S21: one raising at import and one lacking both names, each its own folder
            raising, lacking = top / "raising-tree-lib", top / "lacking-tree-lib"
            write_fixture_files(raising, {"tree_lib.py": 'raise RuntimeError("fx stand-in")\n'})
            write_fixture_files(lacking, {"tree_lib.py": "FX_NEITHER = 1\n"})

            def read_unlocatable(anchor):
                raise LookupError("no memory-tree kit holding %s: looked in fx-a, fx-b and fx-c" % anchor)
            for name, folder, swap, block, owed in (
                    ("unlocatable", broken, read_unlocatable, False, "looked in"),
                    ("blocked", broken, loop_lib.read_memory_tree, True, "None in sys.modules"),
                    ("unparseable", broken, lambda anchor: broken, False, "SyntaxError"),
                    ("raising", raising, lambda anchor: raising, False, "RuntimeError"),
                    ("lacking both", lacking, lambda anchor: lacking, False,
                     "derive_docstring_ids, derive_constant_charges")):
                with contextlib.ExitStack() as stack:
                    stack.enter_context(unittest.mock.patch.dict(sys.modules))
                    stack.enter_context(unittest.mock.patch.object(sys, "path", [str(folder), *sys.path]))
                    stack.enter_context(unittest.mock.patch.object(loop_lib, "read_memory_tree", swap))
                    sys.modules.pop("tree_lib", None)
                    if block:
                        sys.modules["tree_lib"] = None
                    try:
                        got = "answered %s" % derive_conf_reads(top / "with-lib" / "constant.py")
                    except LoopError as e:
                        got = "raised %s" % e
                print("%s: fixture · conf-read-forms · tree_lib %s · %s" % (SAY, name, got))
                check(got.startswith("raised") and "govkit update --kits memory-tree" in got and owed in got,
                      "tree_lib %s %s, owed a LoopError naming %r and the update command" % (name, got, owed))
            # TOOL-dDeclaredLoop-98 S1 to S3: a call of each declared conf reader in three spellings, each call
            # line owed a reader call; the tuple is read, never typed here
            members = loop_lib.CONF_READERS
            check(members, "CONF_READERS is empty")
            lines, owed = ["import loop_lib", "import loop_lib as ll"], {}
            for i, m in enumerate(members):
                lines.append("from loop_lib import %s as r%d" % (m, i))
                for tag, callee in (("a", "loop_lib." + m), ("b", "ll." + m), ("c", "r%d" % i)):
                    lines.append("def call_%d_%s(tree): return %s(tree)" % (i, tag, callee))
                    owed[len(lines)] = (m, callee)
            write_fixture_files(top / "with-lib", {"reader_calls.py": "\n".join(lines) + "\n"})
            got = {line for line, kind in derive_conf_reads(top / "with-lib" / "reader_calls.py")
                   if kind == "reader call"}
            print("%s: fixture · conf-read-forms · declared readers seen · %d/%d calls answered · %s" % (
                SAY, len(got & owed.keys()), len(owed), ", ".join(members)))
            for line, (m, callee) in owed.items():
                check(line in got, "declared reader not answered: %s as %s" % (m, callee))
        else:
            write_budget_plant(top, case)
        draw = ["draw", "--build", FX_BUILD, "--cause", "fix-pass", "--item"]
        if case == "mint-each-lap":
            run_move("designing", "item.design.exit", "recorded")
            for lap in range(1, 10):
                write_spec(lap + 2)
                rc, out = run_verb(draw + ["TOOL-%s-%d" % (FX_BUILD, lap + 2)])
                owed = (0, "drawn · draw · fix-pass") if lap < 9 else (3, "exhausted · %s · 8/8" % FX_BUILD)
                check(rc == owed[0] and owed[1] in out and ("%d/8" % lap in out or lap == 9),
                      "lap %d answered %r" % (lap, out.strip()))
            rows = read_rows()
            check(rows.count(FREEZE_ROW % (2, 8)) == 1, "the freeze row is not budget · frozen · 2 unit(s) · 8")
            check(sum(r.startswith("draw · ") for r in rows) == 8 and all(r.endswith("/8") for r in rows[1:]),
                  "the draws are not eight, each of 8")
        elif case == "before-freeze":
            run_move("planning", "item.plan.exit", "recorded")
            for _lap in range(4):
                run_move("designing", "item.design.decompose", "goal-fork")
                run_move("planning", "item.plan.exit", "recorded")
            count = len(read_transition_records(FX_BUILD, top))
            refused = run_move("designing", "item.design.decompose", "goal-fork")
            check(refused and "spent" in refused, "the fifth route back was not refused as spent")
            check(len(read_transition_records(FX_BUILD, top)) == count, "the refused move wrote a record")
            homes = [r for r in read_transition_records(FX_BUILD, top) if "draw · route-back" in pathlib.Path(
                top, r["path"]).read_text(encoding="utf-8")]
            rows = read_rows()
            check(rows == ["draw · route-back · item.design.decompose · %d/4" % n for n in range(1, 5)],
                  "the draws do not read 1/4 to 4/4")
            check(len(homes) == 4, "the four draws sit on %d record(s), not four" % len(homes))
        elif case == "stale-verdict":
            run_move("planning", "item.plan.exit", "recorded")
            before = read_rows()
            answer = classify_repeat("stale-verdict")
            print("%s: fixture · classify_repeat · stale-verdict · %s" % (SAY, answer))
            if answer != "contention":   # a repetition that is not contention draws, as the driver's sites do
                record_draw(FX_BUILD, answer, FX_UNIT, top)
            check(answer == "contention", "a verdict staled by another build's landing classified %s" % answer)
            check(read_rows() == before, "the re-verification wrote a draw row")
        elif case in ("patch-draw", "patch-trailer-only", "patch-archived"):
            head = run_fixture_git(top, "rev-parse", "HEAD")
            move = {"build": FX_BUILD, "from": "deploying", "to": "landed", "item": "item.deploy.close", "sha": head[:8]}
            files = {"memory/builds/%s/README.md" % PATCH_BUILD:
                     "---\nslug: %s\nnode: a\nopened: 2026-01-01\nstreams: tooling\nroster: TOOL\n"
                     "ids: TOOL-%s-1\nparents: %s\n---\n# %s\n" % (PATCH_BUILD, PATCH_BUILD, FX_BUILD, PATCH_BUILD)}
            if case == "patch-draw":
                write_transition_record(top, FX_UNIT, move)
            else:   # tFix lands by its trailer alone, and the patch build holds a run-state file
                files["memory/builds/%s/RUN.md" % PATCH_BUILD] = PLANT_RUN.replace(FX_BUILD, PATCH_BUILD)
            write_fixture_files(top, files)
            run_fixture_git(top, "add", "-A")
            run_fixture_git(top, "commit", "-q", "-m", "landed\n\n%s" % render_transition_trailer(move))
            patch = {"build": PATCH_BUILD, "from": "planning", "to": "designing", "item": "item.plan.exit",
                     "sha": head[:8], "scenario": PATCH_SCENARIO}
            run_fixture_git(top, "commit", "-q", "--allow-empty", "-m", "patch\n\n%s" % render_transition_trailer(patch))
            patch_draw = ["draw", "--build", PATCH_BUILD, "--cause", "fix-pass", "--item", "item.deploy.close"]
            rc, out = run_verb(patch_draw)
            row = "draw · patch:%s · item.deploy.close · 1/4" % PATCH_BUILD
            check(rc == 0 and row in out, "the patch build's draw printed %r" % out.strip())
            if case == "patch-trailer-only":
                patch_run = read_run_file(top, PATCH_BUILD)
                marks = [SUFFIXED.fullmatch(hit.group(2)) for hit in map(
                    RUN_ROW.fullmatch, patch_run.read_text(encoding="utf-8").split("\n")) if hit]
                held = [parse_draw_id(m.group(1)) + (m.group(2),) for m in marks if m]
                check(len(held) == len(marks) and (row, FX_BUILD) in [(r, b) for r, _i, b in held]
                      and all(i for r, i, _b in held if r.startswith("draw · ")),
                      "the run-state file of %s does not carry %s, its draw id, then · budget %s" % (
                          PATCH_BUILD, row, FX_BUILD))
                states = (budget_state(FX_BUILD, top), budget_state(PATCH_BUILD, top))
                print("%s: fixture · budget_state · %s %s · %s %s" % (SAY, FX_BUILD, states[0], PATCH_BUILD, states[1]))
                check(states == ("unfrozen 1/4", "unfrozen 0/4"), "the states read %s and %s" % states)
                patch_run.unlink()
                rc, out = run_verb(patch_draw)
                check(rc == 2 and "refused" in out and PATCH_BUILD in out,
                      "the draw with no run-state file of %s was not refused naming it" % PATCH_BUILD)
            elif case == "patch-archived":   # the patch build's record rotated as the driver's preflight rotates it
                patch_run = read_run_file(top, PATCH_BUILD)
                shutil.move(str(patch_run), str(patch_run.with_name("RUN.ABORTED.0000bbbb.md")))
                write_fixture_files(top, {patch_run.relative_to(top).as_posix(): PLANT_RUN.replace(FX_BUILD, PATCH_BUILD)})
                states = (budget_state(FX_BUILD, top), budget_state(PATCH_BUILD, top))
                print("%s: fixture · budget_state · %s %s · %s %s" % (SAY, FX_BUILD, states[0], PATCH_BUILD, states[1]))
                check(states == ("unfrozen 1/4", "unfrozen 0/4"), "the states read %s and %s" % states)
            else:
                newest = read_transition_records(FX_BUILD, top)[-1]["path"]
                check(row in pathlib.Path(top, newest).read_text(encoding="utf-8"), "%s does not carry the row" % newest)
                state = read_transitions(FX_BUILD, top)[0]["to"]
                print("%s: fixture · %s reads %s" % (SAY, FX_BUILD, state))
                check(state == "landed", "%s reads %s after the draw" % (FX_BUILD, state))
                rc, out = run_verb(["draw", "--build", FX_BUILD, "--cause", "patch:%s" % PATCH_BUILD, "--item", "x"])
                check(rc == 2 and "derived" in out, "the derived cause given was not refused as derived")
        elif case == "route-backs":
            run_move("planning", "item.plan.exit", "recorded")
            for item in ["TOOL-%s-1" % FX_BUILD] * 4 + ["TOOL-%s-2" % FX_BUILD]:
                record_draw(FX_BUILD, "fix-pass", item, top)
            looped = count_returns(FX_BUILD, "TOOL-%s-1" % FX_BUILD, top)
            other = count_returns(FX_BUILD, "TOOL-%s-2" % FX_BUILD, top)
            targets = [promotion_target(FX_BUILD, "TOOL-%s-1" % FX_BUILD, b, top) for b in (True, False)]
            record_draw(FX_BUILD, "fix-pass", "TOOL-%s-2" % FX_BUILD, top)
            targets.append(promotion_target(FX_BUILD, "TOOL-%s-1" % FX_BUILD, True, top))
            print("%s: fixture · returns %s · %s · targets %s" % (SAY, looped, other, " ".join(targets)))
            check(looped == (4, "non-converging"), "the item returned four times reads %s" % (looped,))
            check(other == (1, "converging"), "the other item reads %s" % (other,))
            check(targets == ["unit", "ask", "on-exhausted"], "the targets read %s" % " ".join(targets))
        elif case == "patch-of-patch":   # DEPL-dShippedRelease-69 AC4
            root_build, mid, last = "tRoot", "tMid", "tLast"
            head = run_fixture_git(top, "rev-parse", "HEAD")[:8]
            readme = "---\nslug: %s\nnode: a\nopened: 2026-01-01\nstreams: tooling\nroster: TOOL\nids: TOOL-%s-1\n%s---\n# %s\n"
            write_fixture_files(top, {"memory/builds/%s/README.md" % b: readme % (b, b, "parents: %s\n" % p if p else "", b)
                                      for b, p in ((root_build, ""), (mid, root_build), (last, mid))})
            run_fixture_git(top, "add", "-A")
            run_fixture_git(top, "commit", "-q", "-m", "three builds")
            for b in (mid, last):
                patch = {"build": b, "from": "planning", "to": "designing", "item": "item.plan.exit", "sha": head,
                         "scenario": PATCH_SCENARIO}
                run_fixture_git(top, "commit", "-q", "--allow-empty", "-m", "patch\n\n%s" % render_transition_trailer(patch))
            tree = run_fixture_git(top, "rev-parse", "HEAD^{tree}")

            def write_claims(origins):
                """Each build's claim in this clone's cache, `origin-slug` its origin, a None origin a claim naming none."""
                for b, origin in origins.items():
                    body = "gov-claim claims/%s\n\nsession: s\n%s" % (b, "origin-slug: %s\n" % origin if origin else "")
                    run_fixture_git(top, "update-ref", "%s/%s" % (CACHE_NS, b), run_fixture_git(
                        top, "commit-tree", tree, "-m", body))

            def read_roots(*builds):
                """What `resolve_budget_root` answers for each of `builds`, a refusal its text, printed."""
                got = []
                for b in builds:
                    try:
                        got.append(resolve_budget_root(b, top))
                    except ValueError as e:
                        got.append(str(e))
                print("%s: fixture · roots %s · %s" % (SAY, " ".join(builds), " | ".join(got)))
                return got
            check(read_roots(root_build, mid, last) == [root_build] * 3, "with no claim here the READMEs do not lead to the root")
            write_claims({root_build: None, mid: root_build, last: mid})
            check(read_roots(root_build, mid, last) == [root_build] * 3, "the claims do not lead to the root")
            rc, out = run_verb(["origin", "--build", last])
            check(rc == 0 and out.strip().endswith(" · origin · %s" % root_build), "origin of a patch of a patch printed %r" % out)
            write_claims({root_build: last})
            rc, out = run_verb(["origin", "--build", last])
            check(rc == 2 and "run in a cycle" in out and mid in out and root_build in out, "a cycle was not refused naming it: %r" % out)
            write_claims({mid: root_build, root_build: mid})
            got = read_roots(mid)
            check(got[0].endswith("%s -> %s -> %s" % (mid, root_build, mid)), "two claims naming each other read %r" % got)
            chained = ["tStep%s" % chr(65 + n // 26) + chr(97 + n % 26) for n in range(ROOT_STEPS + 2)]
            write_claims({b: p for b, p in zip(chained, chained[1:] + [None])})
            got = read_roots(chained[1], chained[0])
            check(got[0] == chained[-1] and "pass %d builds" % ROOT_STEPS in got[1], "a chain past the walk's length read %r" % got)
        elif case == "release-retry-cause":   # DEPL-dShippedRelease-69 AC5
            run_move("planning", "item.plan.exit", "recorded")
            rc, out = run_verb(["draw", "--build", FX_BUILD, "--cause", "release-retry", "--item", "item.release.promote"])
            rows = read_rows()
            check(rc == 0 and rows == ["draw · release-retry · item.release.promote · 1/4"], "the draw exited %d and left %r" % (rc, rows))
            rc, out = run_verb(["draw", "--build", FX_BUILD, "--cause", "no-such", "--item", "item.release.promote"])
            check(rc == 2 and "no-such" in out and " release-retry " in out and read_rows() == rows,
                  "the cause no-such was not refused listing the closed set: %r" % out)
        elif case == "unknown-cause":
            run_move("planning", "item.plan.exit", "recorded")
            rc, out = run_verb(["draw", "--build", FX_BUILD, "--cause", "retry", "--item", FX_UNIT])
            check(rc == 2 and "retry" in out and "route-back" in out, "the cause retry was not refused by name")
            check(read_rows() == [], "the refused cause wrote a row")
        elif case == "re-entry":
            run_move("designing", "item.design.exit", "recorded")
            run_move("building", "item.build.unit-pass", "spec-wrong")
            write_spec(4)
            run_move("designing", "item.design.exit", "recorded")
            rows = read_rows()
            check([r for r in rows if r.startswith("budget · ")] == [FREEZE_ROW % (3, 10)],
                  "the records do not carry one budget · frozen · 3 unit(s) · 10 row")
        elif case == "pre-spec":
            run_verb(draw + [FX_UNIT])
            run_verb(draw + [FX_UNIT])
            write_spec(1)
            run_move("planning", "item.plan.exit", "recorded")
            run_verb(draw + [FX_UNIT])
            run_text = read_run_file(top, FX_BUILD).read_text(encoding="utf-8")
            first = read_transition_records(FX_BUILD, top)[0]["path"]
            text = pathlib.Path(top, first).read_text(encoding="utf-8")
            owed = ["draw · fix-pass · %s · %d/4" % (FX_UNIT, n) for n in (1, 2, 3)]
            print("%s: fixture · first record %s" % (SAY, first))
            check(sum(r in run_text for r in owed[:2]) == 2 and owed[2] not in run_text,
                  "the run-state file does not carry the first two rows alone")
            held = [parse_draw_id(ln) for ln in text.split("\n") if ln.startswith("draw · ")]
            copied = [parse_draw_id(hit.group(2))[1] for hit in map(RUN_ROW.fullmatch, run_text.split("\n")) if hit]
            check([r for r, _i in held] == owed, "the first log record does not carry the three rows in order")
            check(all(i for _r, i in held) and [i for _r, i in held[:2]] == copied,
                  "the first log record's rows do not carry draw ids, its two copies the ids of the run-state rows")
        elif case == "trailer-only":
            run_move("designing", "item.design.exit", "recorded")
            run_verb(draw + [FX_UNIT])
            run_move("building", "item.build.unit-pass", "spec-wrong")
            trailers = [t for _c, t in read_transition_commits(FX_BUILD, top)[0]]
            for t in trailers:
                print("%s: fixture · trailer %s" % (SAY, render_transition_trailer(t).split(": ", 1)[1]))
            run_text = read_run_file(top, FX_BUILD).read_text(encoding="utf-8")
            state = budget_state(FX_BUILD, top)
            print("%s: fixture · budget_state · %s" % (SAY, state))
            check(len(trailers) == 2 and trailers[0].get("budget") == "frozen@1@6",
                  "the move into building does not carry budget=frozen@1@6")
            held = [parse_draw_id(hit.group(2)) for hit in map(RUN_ROW.fullmatch, run_text.split("\n")) if hit]
            check(any(r == "draw · fix-pass · %s · 1/6" % FX_UNIT for r, _i in held)
                  and all(i for r, i in held if r.startswith("draw · ")),
                  "RUN.md does not carry the fix-pass draw 1/6, each of its draw rows with a draw id")
            check(len(trailers) == 2 and trailers[1].get("draw") == "route-back@item.build.unit-pass@2+6",
                  "the backward move does not carry draw=route-back@item.build.unit-pass@2+6")
            check(state == "open 2/6", "budget_state answers %s" % state)
            lines, findings = check_transition_channels(FX_BUILD, top)
            for text in findings + lines:
                print("%s: fixture · check · %s" % (SAY, text))
            check(not findings and lines[-1].endswith(" 0 finding(s)"), "the channel check reads %s" % lines[-1])
            refused = run_move("designing", "item.design.exit", "recorded", {"draw": "x"})
            check(refused and "--field draw is derived" in refused, "the field draw=x was not refused as derived")
        elif case == "log-dropped":
            run_move("planning", "item.plan.exit", "recorded")
            write_fixture_files(top, {".governance/policy.toml": PLANT_TRAILER})
            run_fixture_git(top, "add", "-A")
            run_fixture_git(top, "commit", "-q", "-m", "transitions.record drops log")
            run_move("designing", "item.design.decompose", "goal-fork")
            newest = read_transition_records(FX_BUILD, top)[-1]["path"]
            row = "draw · route-back · item.design.decompose · 1/4"
            shown = run_fixture_git(top, "show", "--name-only", "--format=%(trailers:key=Gov-Transition,valueonly)")
            state = budget_state(FX_BUILD, top)
            print("%s: fixture · move · %s · budget_state · %s" % (SAY, " / ".join(ln for ln in shown.split("\n") if ln), state))
            held = [parse_draw_id(ln) for ln in pathlib.Path(top, newest).read_text(encoding="utf-8").split("\n")
                    if ln.startswith("draw · ")]
            check(any(r == row for r, _i in held) and all(i for _r, i in held),
                  "%s does not carry %s, each of its draw rows with a draw id" % (newest, row))
            check(newest in shown.split("\n") and "draw=" not in shown,
                  "the move's commit does not hold %s alone of the budget, its trailer free of draw=" % newest)
            check(state == "unfrozen 1/4", "budget_state answers %s" % state)
        elif case in ("parallel-append", "parallel-append-uneven"):
            run_move("planning", "item.plan.exit", "recorded")
            rel = read_transition_records(FX_BUILD, top)[0]["path"]
            # the merge attribute this tree answers for the record's path, never a literal in the plant
            rc, repo_top = read_git(KIT, "rev-parse", "--show-toplevel")
            attr = "unspecified"
            if rc == 0:
                attr = read_git(repo_top, "check-attr", "merge", "--", rel)[1].rsplit(": ", 1)[-1] or attr
            print("%s: fixture · this tree's merge attribute for %s · %s" % (SAY, rel, attr))
            if attr not in ("unspecified", "unset"):
                write_fixture_files(top, {".gitattributes": "%s merge=%s\n" % (rel, attr)})
                run_fixture_git(top, "add", "-A")
                run_fixture_git(top, "commit", "-q", "-m", "the merge attribute")
            run_fixture_git(top, "branch", "side")
            path = pathlib.Path(top, rel)
            # parallel-append draws main's item again on side, its id alone differing; the uneven case two others
            for branch, n in [("main", 1)] + [("side", n) for n in ((1,) if case == "parallel-append" else (2, 3))]:
                run_fixture_git(top, "checkout", "-q", branch)
                before = path.read_bytes()
                record_draw(FX_BUILD, "fix-pass", "TOOL-%s-%d" % (FX_BUILD, n), top)
                after = path.read_bytes()
                check(after.startswith(before) and len(after) > len(before),
                      "the draw of TOOL-%s-%d on %s rewrote %s rather than appending to it" % (FX_BUILD, n, branch, rel))
            run_fixture_git(top, "checkout", "-q", "main")
            rc = read_git(top, "merge", "--no-edit", "side")[0]
            print("%s: fixture · merge side · exit %d" % (SAY, rc))
            check(rc == 0, "the merge of side conflicted on %s, whose merge attribute here is %s" % (rel, attr))
            if rc == 0 and case == "parallel-append-uneven":
                try:
                    state, rows = budget_state(FX_BUILD, top), read_rows()
                except ValueError as e:
                    state, rows = "refused: %s" % e, []
                print("%s: fixture · budget_state · %s" % (SAY, state))
                check(len(rows) == 3 and all(r.startswith("draw · ") for r in rows) and len(set(rows)) == 3,
                      "the merged record does not carry three distinct draw rows, none twice")
                check(state == "unfrozen 3/4", "budget_state answers %s" % state)
            elif rc == 0:
                try:   # the typed-figure refusal reads as a miss, not a traceback
                    state = budget_state(FX_BUILD, top)
                    rows = read_rows()
                    ids = {parse_draw_id(r)[1] for r in read_budget_rows(FX_BUILD, top)["rows"]}
                except ValueError as e:
                    state, rows, ids = "refused: %s" % e, [], set()
                print("%s: fixture · budget_state · %s" % (SAY, state))
                check(state == "unfrozen 2/4", "budget_state answers %s" % state)
                check(rows == ["draw · fix-pass · TOOL-%s-1 · 1/4" % FX_BUILD] * 2 and len(ids) == 2 and None not in ids,
                      "the record does not carry both 1/4 rows of one item, their draw ids differing")
                rc, out = run_verb(draw + ["TOOL-%s-3" % FX_BUILD])
                lines = out.strip().split("\n")
                third = parse_draw_id(lines[0].split(" · drawn · ", 1)[-1])
                check(rc == 0 and lines[0].startswith("%s: budget · drawn · " % SAY) and third[0].endswith(" 3/4")
                      and third[1] and len(lines) == 2 and lines[1].endswith("typed 1, derived 2"),
                      "the third draw answered %r, exit %d" % (out.strip(), rc))
        elif case == "draw-id-rows":
            run_move("planning", "item.plan.exit", "recorded")
            path = pathlib.Path(top, read_transition_records(FX_BUILD, top)[-1]["path"])
            row = "draw · fix-pass · %s · %%d/4" % FX_UNIT
            bad = "%s · not-an-id" % (row % 4)
            states = []
            for add in ([row % 1] * 2, ["%s · 20261116T000000Z-0a1b2c" % (row % 3)] * 2, [bad]):
                write_budget_rows(path, add, True)
                try:
                    states.append(budget_state(FX_BUILD, top))
                except ValueError as e:
                    states.append("refused: %s" % e)
                if len(states) == 1:   # TOOL-dDeclaredLoop-75 AC2: each id-less row named, before the id-bearing step
                    rc, out = run_verb(["ending", "--build", FX_BUILD, "--explain"])
                    named = [ln for ln in out.splitlines() if ln.startswith("%s: budget · no draw id · " % SAY)]
                    check(rc == 0 and named == ["%s: budget · no draw id · %s" % (SAY, row % 1)] * 2,
                          "ending --explain over two id-less rows named %r, exit %d" % (named, rc))
            print("%s: fixture · budget_state · %s" % (SAY, " / ".join(states)))
            check(states[0] == "unfrozen 2/4", "two identical id-less rows read %s" % states[0])
            check(states[1] == "unfrozen 3/4", "one id-bearing row twice reads %s" % states[1])
            check(states[2].startswith("refused: ") and repr(bad) in states[2] and "outside its grammar" in states[2],
                  "the row ending · not-an-id reads %s" % states[2])
        elif case == "unrecorded":
            run_verb(draw + [FX_UNIT])
            run = read_run_file(top, FX_BUILD)
            rotated = run.with_name("RUN.LANDED.0000aaaa.md")
            shutil.move(str(run), str(rotated))
            write_fixture_files(top, {run.relative_to(top).as_posix(): PLANT_RUN})
            run_verb(draw + [FX_UNIT])
            old, new = rotated.read_text(encoding="utf-8"), run.read_text(encoding="utf-8")
            check(FREEZE_ROW % (2, 8) in old and "fix-pass · %s · 1/8" % FX_UNIT in old,
                  "the first file does not carry the freeze at 2 units and 1/8")
            check("fix-pass · %s · 2/8" % FX_UNIT in new and "budget · " not in new,
                  "the new file does not carry 2/8 alone")
        elif case == "ending":   # TOOL-dDeclaredLoop-31: AC1's line under a spent budget, then the default value
            read_memory_tree("build_records.py")
            from build_records import write_disposition
            write_disposition(top, FX_BUILD, FX_UNIT, EXHAUSTED_ITEM, "continue", "terminal")
            run_fixture_git(top, "add", "-A")
            run_fixture_git(top, "commit", "-q", "-m", "the owner's disposition")
            rc, out = run_verb(["ending", "--build", FX_BUILD])
            owed = "%s: budget · ending · descope · spent 0/0 · open %s · disposed continue" % (SAY, FX_UNIT)
            check(rc == 0 and out.strip() == owed, "the spent build's ending read %r, exit %d" % (out.strip(), rc))
            write_fixture_files(top, {".governance/policy.toml": "[flow]\n"})
            run_fixture_git(top, "add", "-A")
            run_fixture_git(top, "commit", "-q", "-m", "the default value")
            rc, out = run_verb(["ending", "--build", FX_BUILD])
            check(rc == 0 and "ending · none · unfrozen" in out, "the default value's ending read %r" % out.strip())
        elif case == "disposition":   # TOOL-dWellOiledMachine-1003 AC1, AC2
            read_memory_tree("build_records.py")
            from build_records import write_disposition
            tag, rels, shas = "item.plan.exit", [], []
            for item, word in ((tag, "rejected"), (tag, "ratified"), (EXHAUSTED_ITEM, "continue")):
                rels.append(write_disposition(top, FX_BUILD, FX_UNIT, item, word, "terminal"))
                run_fixture_git(top, "add", "-A")
                run_fixture_git(top, "commit", "-q", "-m", "the owner's disposition")
                shas.append(run_fixture_git(top, "rev-parse", "HEAD"))
            folder = top / "memory" / "builds" / FX_BUILD

            def read_folder():
                """`{path: bytes}` of the build's folder."""
                return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*") if p.is_file()}

            before, ask = read_folder(), ["disposition", "--build", FX_BUILD, "--item"]
            said = "%s: budget · disposition · " % SAY
            rc, out = run_verb(ask + [tag])
            check(rc == 0 and out == "%s%s · ratified · %s\n" % (said, tag, rels[1]),
                  "the newest record read %r, exit %d" % (out, rc))
            added = run_fixture_git(top, "log", "--first-parent", "--diff-filter=A", "-1", "--format=%H", "--",
                                    out.strip().split(" · ")[-1])
            check(added == shas[1], "the printed path was added by %s, owed %s" % (added, shas[1]))
            rc, out = run_verb(ask + ["item.test.exit"])
            check(rc == 1 and out == said + "item.test.exit · unrecorded\n", "no record read %r, exit %d" % (out, rc))
            write_fixture_files(top, {".unattended.conf": "MEMORY_ROOT=records\n"})
            rc, out = run_verb(ask + [tag])
            check(rc == 2 and out.startswith("%s: budget · refused · records root:" % SAY),
                  "two confs naming two roots read %r, exit %d" % (out, rc))
            check(read_folder() == before, "a disposition call changed the build's folder")
        elif case == "draws-survive-rotation":
            run_verb(draw + [FX_UNIT])
            run_verb(draw + [FX_UNIT])
            run = read_run_file(top, FX_BUILD)
            shutil.move(str(run), str(run.with_name("RUN.ABORTED.0000aaaa.md")))   # an aborted run's record
            write_fixture_files(top, {run.relative_to(top).as_posix(): PLANT_RUN})
            run_verb(draw + [FX_UNIT])
            state = budget_state(FX_BUILD, top)
            print("%s: fixture · budget_state · %s" % (SAY, state))
            check(state == "open 3/6", "budget_state answers %s" % state)
            check("budget · " not in run.read_text(encoding="utf-8"), "the fresh RUN.md holds a budget · row")
        elif case == "unattended-root":   # TOOL-dDeclaredLoop-72 AC1: the root the driver's conf names
            run_fixture_git(top, "mv", "memory", "records")
            write_fixture_files(top, {".memory-tree.conf": 'FAMILIES="tool:TOOL"\n', ".unattended.conf": "MEMORY_ROOT=records\n",
                                      "records/builds/%s/RUN.md" % FX_BUILD: PLANT_RUN})
            run_fixture_git(top, "add", "-A")
            run_fixture_git(top, "commit", "-q", "-m", "the driver's records root")
            rcs = [run_verb(draw + [FX_UNIT])[0] for _n in range(2)]
            text = (top / "records" / "builds" / FX_BUILD / "RUN.md").read_text(encoding="utf-8")
            state = budget_state(FX_BUILD, top)
            print("%s: fixture · budget_state · %s" % (SAY, state))
            check(rcs == [0, 0], "the draws exited %s" % rcs)
            check(FREEZE_ROW % (1, 6) in text and all("fix-pass · %s · %d/6 · " % (FX_UNIT, n) in text for n in (1, 2)),
                  "the run-state file under records/ does not hold the freeze row and both draws")
            check(state == "open 2/6", "budget_state answers %s" % state)
        elif case == "attr-missing":   # TOOL-dDeclaredLoop-67 AC11 (S34): a log record no union line covers
            run_move("planning", "item.plan.exit", "recorded")
            notice = "%s: budget · notice · " % SAY
            for name, attrs, owed in (("no .gitattributes", None, 1), ("the union line", "merge=union", 0)):
                if attrs:
                    write_fixture_files(top, {".gitattributes": "%s/builds/*/build/*-transition-*.md %s\n" % (
                        resolve_memory_root(top), attrs)})
                    run_fixture_git(top, "add", "-A")
                    run_fixture_git(top, "commit", "-q", "-m", "the transition records merge as union")
                rc, out = run_verb(draw + [FX_UNIT])
                said = [ln for ln in out.splitlines() if ln.startswith(notice)]
                check(rc == 0 and len(said) == owed and all("merge=union to .gitattributes" in ln for ln in said),
                      "under %s the draw exited %d printing %d notice(s), owed %d: %r" % (name, rc, len(said), owed,
                                                                                         out.strip()))
        elif case in ("patch-concurrent", "patch-claims-unread"):
            # DEPL-dShippedRelease-30 S2: two live patches of one root both draw, in turn, and no claim is read for it;
            # with leases off, as here, their rows are the root's record's
            import subprocess
            from loop_lib import resolve_kit_dir
            from loop_witness import HOLD_CONF, read_clean_env, resolve_bash
            driver = resolve_kit_dir("unattended", "unattended.sh", KIT) / "unattended.sh"
            bash = resolve_bash(driver)
            if bash is None:
                raise LookupError("no bash can run %s" % driver.as_posix())
            head = run_fixture_git(top, "rev-parse", "HEAD")
            landed = {"build": FX_BUILD, "from": "deploying", "to": "landed", "item": "item.deploy.close", "sha": head[:8]}
            write_transition_record(top, FX_UNIT, landed)
            peer = PATCH_BUILD + "Two"
            readme = ("---\nslug: %s\nnode: a\nopened: 2026-01-01\nstreams: tooling\nroster: TOOL\nids: TOOL-%s-1\n"
                      "parents: %s\n---\n# %s\n")
            write_fixture_files(top, dict({"%s/builds/%s/README.md" % (resolve_memory_root(top), b): readme % (
                b, b, FX_BUILD, b) for b in (PATCH_BUILD, peer)}, **{".unattended.conf": HOLD_CONF}))
            run_fixture_git(top, "add", "-A")
            run_fixture_git(top, "commit", "-q", "-m", "landed\n\n%s" % render_transition_trailer(landed))
            for b in (PATCH_BUILD, peer):
                patch = {"build": b, "from": "planning", "to": "designing", "item": "item.plan.exit",
                         "sha": head[:8], "scenario": PATCH_SCENARIO}
                run_fixture_git(top, "commit", "-q", "--allow-empty", "-m", "patch\n\n%s" % render_transition_trailer(patch))
            record = pathlib.Path(top, read_transition_records(FX_BUILD, top)[-1]["path"])
            stand_in = {"patch-concurrent": 'CLAIM_ROWS=$(printf "%s\\tnode-b\\tlive\\t5\\tlive\\t-\\t-\\t-\\t-\\t-\\t-" '
                                            '"$fx_claimed"); return 0;',
                        "patch-claims-unread": 'CL_WHY="fx: the remote did not answer"; return 1;'}[case]
            script = ('load_driver_conf || exit 3; fx_claimed=$1; read_claims() { %s }; '
                      'run_budget_draw "$2" fix-pass item.deploy.close; '
                      'printf "draw · rc %%s · %%s\\n" "$_bd_rc" "$_bd_why"' % stand_in)
            runs = ((PATCH_BUILD, peer), (peer, PATCH_BUILD))[:1 if case == "patch-claims-unread" else 2]
            for n, (drawer, claimed) in enumerate(runs, 1):
                p = subprocess.run([bash, "-c", '. "$1" || exit 2; shift; ' + script, "_", driver.as_posix(), claimed,
                                    drawer], cwd=str(top), capture_output=True, text=True, encoding="utf-8",
                                   errors="replace", env=dict(read_clean_env(), GOV_DEFAULT_BRANCH="main"), timeout=600)
                said = next((ln for ln in p.stdout.splitlines() if ln.startswith("draw · rc ")), "no draw line")
                print("%s: fixture · %s · %s · exit %d · %s" % (SAY, case, drawer, p.returncode, said))
                row = "draw · patch:%s · item.deploy.close · %d/4" % (drawer, n)
                check(said.startswith("draw · rc 0 · %s: budget · drawn · %s" % (SAY, row)) and row in record.read_text(
                    encoding="utf-8") and read_drawn_budget(FX_BUILD, top)["spent"] == n,
                      "the draw of %s read %r: %s" % (drawer, said, p.stderr.strip()[-300:]))
        elif case == "confs-disagree":   # TOOL-dDeclaredLoop-72 AC3: two confs naming two roots
            write_fixture_files(top, {".unattended.conf": "MEMORY_ROOT=records\n"})
            run_fixture_git(top, "add", "-A")
            run_fixture_git(top, "commit", "-q", "-m", "the driver's conf naming another root")
            run = top / "memory" / "builds" / FX_BUILD / "RUN.md"
            before = run.read_bytes()
            rc, out = run_verb(draw + [FX_UNIT])
            owed = ("%s: budget · refused · records root: .unattended.conf says records, .memory-tree.conf says memory "
                    "— the driver writes under records" % SAY)
            check(rc == 2 and out.strip() == owed, "the draw answered %r, exit %d" % (out.strip(), rc))
            check(run.read_bytes() == before, "the refused draw changed the run-state file")
        elif case == "unset-driver-root":   # TOOL-dDeclaredLoop-75 AC6, AC7 (S6, S7): the driver's default root
            write_fixture_files(top, {".unattended.conf": 'PHASES_EXTRA=""\n',
                                      ".memory-tree.conf": 'MEMORY_ROOT=records\nFAMILIES="tool:TOOL"\n'})
            run_fixture_git(top, "add", "-A")
            run_fixture_git(top, "commit", "-q", "-m", "the driver's conf naming no root, the memory tree's records")
            run = top / "memory" / "builds" / FX_BUILD / "RUN.md"
            before = run.read_bytes()
            rc, out = run_verb(draw + [FX_UNIT])
            owed = "records root: .unattended.conf says memory, .memory-tree.conf says records"
            check(rc == 2 and owed in out, "the draw answered %r, exit %d, owed %r" % (out.strip(), rc, owed))
            check(run.read_bytes() == before, "the refused draw changed the run-state file")
            # the second half: the build moved under records, both confs naming it; one draw, so a file gives a row
            run_fixture_git(top, "mv", "memory", "records")
            write_fixture_files(top, {".unattended.conf": "MEMORY_ROOT=records\n"})
            run_fixture_git(top, "add", "-A")
            run_fixture_git(top, "commit", "-q", "-m", "both confs naming records")
            drawn = run_verb(draw + [FX_UNIT])[0]
            rc, out = run_verb(["ending", "--build", FX_BUILD, "--explain"])
            lines = out.strip().split("\n")
            check(drawn == 0 and rc == 0 and lines[0] == "%s: budget · root records · from .unattended.conf" % SAY
                  and len(lines) > 1 and lines[1].startswith("%s: budget · read records/builds/%s/" % (SAY, FX_BUILD)),
                  "the agreeing tree drew exit %d and explained %r, exit %d" % (drawn, out.strip(), rc))
        elif case == "trailing-slash-agree":   # TOOL-dDeclaredLoop-79 S20: one root spelled two ways agrees
            write_fixture_files(top, {".unattended.conf": "MEMORY_ROOT=memory/\n"})
            run_fixture_git(top, "add", "-A")
            run_fixture_git(top, "commit", "-q", "-m", "the driver's conf naming memory/")
            run = top / "memory" / "builds" / FX_BUILD / "RUN.md"
            rc, out = run_verb(draw + [FX_UNIT])
            check(rc == 0 and "fix-pass · %s · 1/" % FX_UNIT in run.read_text(encoding="utf-8"),
                  "the draw answered %r, exit %d, its row not under memory" % (out.strip(), rc))
        elif case == "no-confs":   # TOOL-dDeclaredLoop-79 S25: neither conf, the default root, no traceback
            run_fixture_git(top, "rm", "-q", ".memory-tree.conf")
            run_fixture_git(top, "commit", "-q", "-m", "no memory tree conf")
            try:
                got = resolve_memory_root(top)
            except Exception as e:   # noqa: BLE001  any raise is the miss this plant reads
                got = "%s: %s" % (type(e).__name__, e)
            print("%s: fixture · no-confs · root %s" % (SAY, got))
            check(got == "memory", "resolve_memory_root answered %r" % got)
        elif case == "driver-root-readers":   # TOOL-dDeclaredLoop-116 AC1 to AC5: each reader follows the driver's root
            read_memory_tree("build_records.py")
            from build_records import write_acceptance, write_disposition
            from loop_lib import read_builds_dir
            from loop_parents import read_withdrawn_parents
            from position import HANDOVER, derive_position, render_handover
            from upstream import write_upstream_record
            readme = "---\nslug: %s\nnode: a\nopened: 2026-01-01\nstreams: tooling\nroster: none\nids: none\n%s---\n# %s\n"
            write_fixture_files(top, {"memory/builds/%s/README.md" % FX_BUILD: readme % (FX_BUILD, "parents: tPar\n", FX_BUILD),
                                      "memory/builds/tPar/README.md": readme % ("tPar", "", "tPar"),
                                      "memory/builds/tPar/RUN.md": "# tPar run\n\n## Run facts\nphase: ABORTED\n"})
            run_fixture_git(top, "add", "-A")
            run_fixture_git(top, "commit", "-q", "-m", "a pass\n\nPass: %s" % FX_UNIT)
            sha = run_fixture_git(top, "rev-parse", "HEAD")
            write_acceptance(top, FX_BUILD, FX_UNIT, sha, "stand-in", [("true", 0, "0" * 12)], today="2026-01-01")
            write_disposition(top, FX_BUILD, FX_UNIT, EXHAUSTED_ITEM, "continue", "terminal")
            run_fixture_git(top, "add", "-A")
            run_fixture_git(top, "commit", "-q", "-m", "the unit's records")
            run_fixture_git(top, "mv", "memory", "records")   # the move, as unattended-root makes it
            write_fixture_files(top, {".memory-tree.conf": 'FAMILIES="tool:TOOL"\n', ".unattended.conf": "MEMORY_ROOT=records\n",
                                      "records/builds/%s/RUN.md" % FX_BUILD: PLANT_RUN})
            run_fixture_git(top, "add", "-A")
            run_fixture_git(top, "commit", "-q", "-m", "the driver's records root")
            said = "%s: fixture · driver-root-readers · %%s · %%s" % SAY
            rc, out = run_verb(["ending", "--build", FX_BUILD])
            print(said % ("ending", out.strip()))
            check(rc == 0 and out.strip().endswith("disposed continue"), "ending read %r, exit %d" % (out.strip(), rc))
            before = os.environ.get(HANDOVER)
            os.environ[HANDOVER] = render_handover([(FX_UNIT, "READY")])
            try:
                pos = derive_position(top, FX_BUILD)
            finally:
                if before is None:
                    os.environ.pop(HANDOVER, None)
                else:
                    os.environ[HANDOVER] = before
            print(said % ("position", "read %s · reason %s" % (" | ".join(pos["read"]) or "none", pos["reason"] or "none")))
            folder = "records/builds/%s/" % FX_BUILD
            check(any(r.startswith(folder + "README.md@") for r in pos["read"])
                  and any(r.startswith(folder + "build/") and "-acceptance-" in r for r in pos["read"]),
                  "the position engine read no README and acceptance record under records: %s" % (pos["reason"] or pos["read"]))
            try:
                parents = read_withdrawn_parents(FX_BUILD, top)
            except ValueError as e:
                parents = str(e)
            print(said % ("parents", sorted(parents) if isinstance(parents, dict) else parents))
            check(isinstance(parents, dict) and list(parents) == ["tPar"] and "phase: ABORTED" in (parents["tPar"] or ""),
                  "the withdrawn parents read %r" % parents)
            owed = "records/builds/%s/build/2026-01-01-build-%s-upstream-1.md" % (FX_BUILD, FX_UNIT)
            try:
                got = write_upstream_record(top, FX_BUILD, FX_UNIT, "item.design.unit-spec", ["a line"], today="2026-01-01")
            except ValueError as e:
                got = str(e)
            print(said % ("upstream", got))
            check(got == owed and (top / owed).is_file(), "the upstream record answered %r, owed %r" % (got, owed))
            for name, conf in (("builds-dir", 'FAMILIES="tool:TOOL"\nDESIGN_RECORD="x"\n'),
                               ("builds-dir disagree", 'FAMILIES="tool:TOOL"\nDESIGN_RECORD="x"\nMEMORY_ROOT=memory\n')):
                write_fixture_files(top, {".memory-tree.conf": conf})   # the working file alone, both readers read it
                builds, why = read_builds_dir(KIT, top)
                print(said % (name, "%s · %s" % (builds.relative_to(top).as_posix() if builds else "none", why or "none")))
                if name == "builds-dir":
                    check((builds, why) == (top / "records" / "builds", ""), "%s answered %r, %r" % (name, builds, why))
                else:
                    check(builds is None and why.startswith("records root:"), "%s answered %r, %r" % (name, builds, why))
    except LookupError as e:
        print("%s: fixture · %s · unarmed: %s" % (SAY, case, e))
        return 2
    finally:
        os.chdir(here)
        remove_tree(top)
    print("%s: fixture · %s · %s" % (SAY, case, "held" if not misses else "MISSED " + "; ".join(misses)))
    return 0 if not misses else 1


def run_selftest():
    """Every plant, each held."""
    cases = [(c, ["--fixture", "--plant", c], 0, "%s: fixture · %s · held" % (SAY, c), "") for c in PLANTS]
    return run_selftest_cases(main, cases, "%s: budget selftest" % SAY)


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
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if argv == ["--selftest"]:
        check_suite_grant(os.path.basename(sys.argv[0]), "the loop budget fixtures leg")
        os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
        return run_selftest()
    if len(argv) == 3 and argv[:2] == ["--fixture", "--plant"] and argv[2] in PLANTS:
        return run_budget_plant(argv[2])
    root = pathlib.Path.cwd()
    try:
        if argv == ["value"]:
            base, per, _routes = read_budget_value(root)
            print("base %d per-unit %d" % (base, per))
            return 0
        if argv[:1] == ["draw"]:
            ap = argparse.ArgumentParser(prog="budget.py draw", description="draw one repetition on a build's budget, "
                                                                            "or on a request's before any build exists")
            who = ap.add_mutually_exclusive_group(required=True)
            for flag in ("--build", "--request", "--request-text"):
                who.add_argument(flag)
            for flag in ("--cause", "--item"):
                ap.add_argument(flag, required=True)
            ap.add_argument("--rows")
            args = ap.parse_args(argv[1:])
            if args.build is None:   # TOOL-dPlacedRequest-14: the pre-claim budget, keyed to the request
                return print_request_draw(args, root)
            if args.rows is not None:
                raise ValueError("--rows is a request's record; a build's draw reads its own homes")
            notes, merges = [], []
            answer, said = record_draw(args.build, args.cause, args.item, root, notes=notes, merges=merges)
            if answer == "exhausted":
                print("%s: budget · exhausted · %s · %s" % (SAY, said, ENDING_KEY))
            else:
                print("%s: budget · drawn · %s" % (SAY, said))
            for note in notes:   # after the verdict, which the driver keeps as the first line
                print("%s: budget · disagrees · %s" % (SAY, note))
            for record, merge in merges:
                if merge != "union":
                    print("%s: budget · notice · %s merges as %s, not union: add %s/builds/*/build/*-transition-*.md "
                          "merge=union to .gitattributes" % (SAY, record, merge, resolve_memory_root(root)))
            return 3 if answer == "exhausted" else 0
        if argv[:1] == ["target"]:
            ap = argparse.ArgumentParser(prog="budget.py target", description="where a blocking item's open work goes")
            for flag in ("--build", "--item"):
                ap.add_argument(flag, required=True)
            args = ap.parse_args(argv[1:])
            print("%s: budget · target · %s" % (SAY, promotion_target(args.build, args.item, True, root)))
            return 0
        if argv[:1] == ["origin"]:   # TOOL-dDeclaredLoop-67 S35: the build a patch build's draws land on
            ap = argparse.ArgumentParser(prog="budget.py origin", description="the build a patch build draws on")
            ap.add_argument("--build", required=True)
            print("%s: budget · origin · %s" % (SAY, derive_patch_origin(ap.parse_args(argv[1:]).build, root) or "none"))
            return 0
        if argv[:1] == ["state"]:   # KICK-dKeptSession-26 S6: the one line the card's `budget —` prints
            ap = argparse.ArgumentParser(prog="budget.py state", description="the state of a build's rework budget, "
                                                                             "or of a cadence period's")
            who = ap.add_mutually_exclusive_group(required=True)
            who.add_argument("--build")
            who.add_argument("--key", help="run/<cadence>/<period>, TOOL-dWellOiledMachine-59 S4")
            args = ap.parse_args(argv[1:])
            if args.key is not None:
                read_period_key(args.key)   # the shape refused before any read
            print(budget_state(args.build or args.key, root))
            return 0
        if argv[:1] == ["count"]:   # TOOL-dLinkedLibrary-8 S6: one item's draws against flow.route-backs
            ap = argparse.ArgumentParser(prog="budget.py count", description="one item's draws and whether they "
                                                                             "passed flow.route-backs")
            for flag in ("--build", "--item"):
                ap.add_argument(flag, required=True)
            args = ap.parse_args(argv[1:])
            print("%d %s" % count_returns(args.build, args.item, root))
            return 0
        if argv[:1] == ["disposition"]:   # TOOL-dWellOiledMachine-1003: the record that releases an item, by its path
            ap = argparse.ArgumentParser(prog="budget.py disposition", description="the newest disposition record of "
                                                                                   "one item, its word and its path")
            for flag in ("--build", "--item"):
                ap.add_argument(flag, required=True)
            args = ap.parse_args(argv[1:])
            held = read_newest_dispositions(root, args.build).get(args.item)
            word = held.get("Disposition", "").strip("`") if held else "unrecorded"
            print(" · ".join(["%s: budget · disposition" % SAY, args.item, word] + ([held["path"]] if held else [])))
            return 0 if held else 1
        if argv[:1] == ["ending"]:
            ap = argparse.ArgumentParser(prog="budget.py ending", description="the ending a spent budget takes")
            who = ap.add_mutually_exclusive_group(required=True)
            who.add_argument("--build")
            who.add_argument("--key", help="run/<cadence>/<period>, TOOL-dWellOiledMachine-59 S5")
            ap.add_argument("--explain", action="store_true")
            ap.add_argument("--any-state", action="store_true",
                            help="the ending flow.on-exhausted derives whatever the budget's state")
            args = ap.parse_args(argv[1:])
            if args.key is not None:
                if args.explain or args.any_state:
                    raise ValueError("--explain and --any-state read a build's budget, and a period key takes neither")
                read_period_key(args.key)
                print(read_period_ending(args.key, root))
                return 0
            said = []
            if args.explain:   # TOOL-dDeclaredLoop-75 S2, S7: the root, its source, and what was read
                said.append("%s: budget · root %s · from %s" % ((SAY,) + resolve_memory_root_source(root)))
            held = read_drawn_budget(args.build, root)
            if args.explain:
                said += ["%s: budget · read %s" % (SAY, p) for p in held["read"] or ["none"]]
                said += ["%s: budget · no draw id · %s" % (SAY, r) for r in held["rows"]
                         if (m := ROW.fullmatch(r)) and m.group(3) is not None and m.group(7) is None]
            said.append(read_ending(args.build, root, held, args.any_state))
            print("\n".join(said))
            return 0
    except LookupError as e:
        print("%s: unarmed · %s" % (SAY, e))
        return 2
    except DrawContention as e:
        print("%s: budget · contention · %s" % (SAY, e))
        return 4
    except (ValueError, OSError) as e:
        print("%s: budget · refused · %s" % (SAY, e))
        return 2
    print("usage: python budget.py draw --build <slug> | --request <key> --rows <file> | --request-text <file> --rows <file> --cause <%s> --item <item> | value | target --build <slug> --item <item> | ending --build <slug> [--explain] [--any-state] | ending --key run/<cadence>/<period> | origin --build <slug> | state --build <slug> | state --key run/<cadence>/<period> | count --build <slug> --item <item> | disposition --build <slug> --item <tag> | --fixture --plant <%s> "
          "| --selftest" % ("|".join(CAUSES), "|".join(PLANTS)), file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
