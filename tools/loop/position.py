#!/usr/bin/env python3
"""position.py — where a build is and what runs next, from witnesses alone (TOOL-dDeclaredLoop-7).

    python position.py <slug> [--json | --next-line [--frontier]]   # the position of <slug> in this working directory
    python position.py <slug> --boundary <key|none>     # the item boundary, I12, against a held pointer
    python position.py <slug> --mail-interrupts [--local]   # the build's open mail, as mailbox.reads says
    python position.py <slug> --open-decisions          # the parked decision rows still open, no position derived
    python position.py --check-refusal <tag> <key>      # may the driver record this refusal row
    python position.py --fixture --plant <case>         # one fixture case
    python position.py --selftest                       # every case

`derive_position(repo, slug, definition=None)` reads only witnesses, each through the reader the tree
holds: the run branch's `--first-parent` commits and their `Pass:` trailers through the memory-tree
kit's `read_commits` and `derive_attribution` in the `replace` view; the build's recorded moves through
`loop_transition.read_transitions`, each checked by `loop_table.check_recorded_move`; the steps,
`[states]` and the transition rows through `read_transition_rows`; the items through
`loop_items.read_composed_items` at the build's pin, the commit `composition.read_step_composition` reads
from its newest move, or HEAD's where that move carries none (TOOL-dDeclaredLoop-26), gov's own `[[item]]`
rows where that composition is unarmed in the tree, or the `[[item]]` rows of `definition` where a caller
passes a parsed one, the read printed `composition@<sha8> · pinned` or `· unpinned`; the item rows the
newest move's `scenario` activates, read at the same pin through `scenario.read_activated_rows` and
composed with the items, the read printed `scenario=<value> · <n> activated`, and nothing where that move
carries no scenario (TOOL-dDeclaredLoop-27); the build's own applied flow changes, `adapt.py`'s
`read_flow_layer`, composed after those rows as the build's last layer, so a held, refused or pending
change is absent (TOOL-dDeclaredLoop-28); the witnesses its
moves name through `composition.derive_carried_witnesses`, so a witness under a renamed item reads under
its successor;
the acceptance records through `build_records.read_records` with `read_acceptance`; the run-state file's
facts and parked `decision` rows, and the disposition records that answer them, through `adapt.py`'s
`read_newest_dispositions`; the remote-tracking tip of the default branch. No status header, README status
word or `phase:` fact decides a step.

Each unit's M2 state comes from the unattended driver's `--plan` rows, handed over in the environment
variable `GOV_POSITION_STATES`, TAB-separated lines: `unit <id> <state>` per row in build order, MISSING
rows included, `ask <id>` for the first undecided ask, `parent <slug> <derived phase>` per `parents:` or
`depends-on:` build, and `bound <seconds>` for the driver's `RESUME_STALE_BOUND`; any other line, the driver's `owed`
line among them, is not read. Where the variable is unset or empty, this runs the driver's
`--plan <slug>` with it set empty, which prints those lines in place of its `next:` line, so the driver
keeps the one M2 classifier and the call is not circular.

A unit's step is `none`, then `designed` when its state reads READY (a `DONE` row reading as its grade),
`built` when a pass commit attributed to it has a well-formed acceptance record naming the unit in
`Caused-by` and that commit in `Sha`, `tested` when the run-state `gates-run` fact's graded tip contains
that commit, and `deployed` when the remote-tracking tip does; each step needs the one before it.
While the definition's `acceptance` computed witness has a writer of the `ROUTE_STAND_IN` form, as
`check_computed_witnesses` grades it, the acceptance half is unarmed (TOOL-dDeclaredLoop-45): a unit no
acceptance record names stands on its newest pass commit alone, its unit line ending `· acceptance
unarmed`, and a unit a record names is read as above. An actor writer, or no `acceptance` row, arms it. The
build's step is the step tag of the item on the unit table's forward row out of its least-advanced
unit's state, ties broken by row order, `none` once every unit is deployed. The next item is the first
item of that step, in composition order, whose witness does not hold and whose needs are witnessed. A
witness is read for three kinds of item only: a step's exit, on a recorded move out of that step's
state; the unit table's forward items, on the least-advanced unit's step; and an item a recorded move
names. Every other item's witness is unread, printed as an `evidence` claim, and a need on it is unmet.
The frontier (TOOL-dDeclaredLoop-14) is every item of that step, in composition order, whose witness
does not hold and whose needs are witnessed, so a refused instance stays on it; the next item is its
first entry. An entry carries its row's `script` and `allow` where the row declares them, the two values
the runtime kit hands the act's named call (TOOL-dWellOiledMachine-1001). The run's `refusal` rows, which
the driver's `--refused` writes, are read through runlog's
`read_run_state`, found by `resolve_kit_dir`; where that kit does not resolve the line output says
`refusal — unarmed` and still prints the frontier. Two fields serve the transition writer's path
comparison (TOOL-dDeclaredLoop-28): `witnesses`, each item of the build's step mapped to `held`, `unheld`
or `unread` by the same witness read, and `undeclared`, each tag a recorded move names that the
composition at the pin lacks, mapped to the states the moves naming it left. `--next-line --frontier` prints the frontier's tags,
space-separated, or `none`, on a second line, which `--plan` prints as its `frontier:` line.
`--check-refusal <tag> <key>` prints `loop: refusal held`, exit 0, where the composition declares the
tag and the key is `derive_instance_key`'s shape for it; `loop: refused`, exit 1, otherwise; and
`loop: unarmed`, exit 2, where the composition does not read. An unarmed composition reads gov's own
`[[item]]` rows, as `derive_position` does.

The answer is one of `ANSWERS`, the first that holds: `invalid-input` (no build, a README that does not
parse, a read refusal, a recorded move no build row holds, or a hand-over naming no unit, no MISSING id
and no undecided ask), `stale-remote` (the remote tip's claim not `fresh`: a remote the ladder refuses,
or a tracking tip last fetched longer ago than the bound, the fetch read as the newest of the mtime of
each `FETCH_HEAD` under the common git directory and its `worktrees/*/` that holds a line for the
default branch fetched from the remote's own URL, `git remote get-url` as git writes it into `FETCH_HEAD`,
its user part, every trailing `/` and one `.git` cut from both sides (TOOL-dDeclaredLoop-74,
TOOL-dDeclaredLoop-77), and the tracking ref's newest
reflog entry, or, where none of those is read, the default branch's newest `clone: ` reflog entry; the
ref's `read —` line ends `fetched <n>s ago · from FETCH_HEAD|reflog|clone`, or `fetched never`, which gains
` · core.logAllRefUpdates=false` where the repository's setting reads false (TOOL-dDeclaredLoop-75 S34), and each
skipped `FETCH_HEAD` follows it as `read — <name> · skipped — empty`, `no line for <branch> of <remote>`
or `unreadable`), `terminal` (the state is a `[states]` terminal, or every unit not set aside is deployed
and no ask stands), `awaiting` on a live hold, `blocked` on a `parents:` or
`depends-on:` build neither recorded nor derived `LANDED` whose cause holds the build's step, `act` with a next
item, `awaiting` on an open decision row, `awaiting` on an undecided ask, and
`stuck` naming the step's unwitnessed exit. Line output is §4's six line kinds; `--json` the same fields
as one object, each unit carrying `acceptance_armed`, false exactly where its line ends `· acceptance
unarmed` (TOOL-dDeclaredLoop-67 S50); `--next-line` the `next:` shape `render_next_line` picks from `NEXT_SHAPES`. Exit 0 for
every answer but `invalid-input`, which exits 2.

THE OWNER DECISION (TOOL-aAnsweredPark-1, TOOL-dSettledFork-1). Two things interrupt as `owner-decision`,
told apart by the interrupt's `cause`: `row`, an open parked `decision` row of the run-state file, and
`hold`, `hold-code` with an unpassed `hold-until`, while the `phase` fact reads `HELD`. This replaces the
interrupt wording of TOOL-dDeclaredLoop-7, which counted every owed kind: a `rescope`, `handoff`, `abort`,
`override` or `waiver` row raises nothing. A hold stops the run; a row does not. A row ends in one of two
tails, its last ` · pick ` or ` · withheld ` token: `pick <resolution>`, what the run itself decided, and
`withheld <class>`, why the run may not decide it, the class `owner-refusal`, `safety`, `permission`,
`spending` or `others-work` typed to the driver's `--park`, or `policy`, which the driver alone writes where
the owner's key keeps the question. A row with neither is a legacy one, written before the tails.

A picked row settles itself, prints one `position: NOTE · pick · <item> · <resolution> · answer <tag>` line,
and settles every earlier legacy row of the same whole item; a record of its tag whose word is other than
`answered` overrules it, and it reads open. A withheld or legacy row is open until its own record answers it.
An open row holds the unit its item's first word names while that unit's spec is none of `TERMINAL_SPECS`;
a `withheld policy` row naming the slug or `flow.on-exhausted` holds every unit; any other row holds nothing.
A unit whose spec reads `DEFERRED` or `WONTDO` is set aside, with a row or without one. The least-advanced
unit, and so the build's step, the next item and the frontier, come from the units neither held nor set
aside. Where only held units are left there is no next item and the build awaits the row; where every unit
is set aside, the first reads as `built` for the pick alone, so the build acts on the step after the units.

The driver's `--park` writes no row for an item, reason and tail already parked, so a question asked
again in the same words after its answer raises no interrupt and must be parked with a different reason; a
second `flow.on-exhausted` ending keeps the first row (ask TOOL-aAnsweredPark-6). The answer is written as
`build_records.py new disposition --build <slug> --unit <id> --item <tag> --disposition answered
--channel <channel> --reason "<the owner's words>"` and tracked, staged being enough; the tag is
`item.parked.` and the row's timestamp, lowercased, each `:` written `-`, the second row of one
timestamp, in file order, ending `.2`, the third `.3`, and the open row's `interrupt —` line prints it.
An agent types the record, so the quoted words in its `Reason` are the evidence, which nothing here
verifies. The newest well-formed record of the tag decides: the word exactly `answered` and a `Reason`
that is not blank settle the row, and anything else leaves it open, so a later record of another word
re-opens it. Each record that decided a row is a `read —` line.

`--open-decisions` (TOOL-dSettledFork-2) prints the rows `read_open_decisions` answers open and nothing else of
the position, so a stale remote or an unread hand-over changes nothing: one `open — <item> · withheld <class>`,
`· legacy` or `· overruled` line each, ending ` · answer <tag>`, then `loop: open decisions · <n>`, exit 0 for any
count. A run-state file absent or unreadable prints `loop: open decisions · unread · <why>` and exits 2. The
unattended driver's `--handoff --code owner-decision` reads that count.

THE ITEM BOUNDARY, I12 (KICK-dKeptSession-13 S1). `derive_item_boundary(repo, slug, pointer, pos=None)`
reads one position, or the `pos` its caller already derived, and returns the build's current item where
it differs from `pointer`, else None. The current item is the `act` answer's `next.key`, the instance
key `derive_instance_key` spells; any other answer is `none`, except `stale-remote` and `invalid-input`,
which say nothing about the item and keep `pointer`. `--boundary <key|none>` derives once and prints
`boundary — <pointer> → <key|none>` or `boundary — none crossed · item <pointer>`, the second form
ending ` · <answer>` for a kept pointer, then `forked — <unit id> · …` or `forked — none`, the units the
same derivation's hand-over grades `FORKED`; it exits 0, and 2 on `invalid-input` after both lines.

THE MAILBOX INTERRUPT (KICK-dKeptSession-10). `--mail-interrupts` reads the positional slug, `--local`
only beside it, and `read_mail_interrupts(repo, slug, local=False)` answers over `git rev-parse
--show-toplevel`'s answer, each line printed, exit 0; the kickoff engine's boundary verb runs it after a
crossing. `mailbox.reads` is read through the policy kit's `resolve`: `transitions-only` lists no row and
prints `interrupt — mailbox · read at transitions (mailbox.reads: transitions-only)`; `every-item` lists
every kind; `every-item-amendments-at-transitions` lists every kind but `intake` and prints `interrupt —
mailbox · <n> intake held to the next transition (mailbox.reads: every-item-amendments-at-transitions)`
where it held any. A refused key reads the catalogue's default, printing `interrupt — mailbox ·
mailbox.reads refused, read as <default>: <why>`; no policy kit lists every kind, printing `interrupt —
mailbox · mailbox.reads unread, every kind listed: <why>`. The one read is the transition guard's,
`loop_transition.read_mail_rows`, the unattended driver's `--mail read <slug>`, with `--local` appended
under `local`, a read of the node's cache with no fetch. Its `open` rows are kept, as `--open` keeps them,
ordered by `first-seen` then id, a `-` sighting last, each printed `interrupt — mailbox · <id> <kind> from
<from-build>`, an `intake` ending ` · amendment`, the request to amend the lease holder disposes through
the mailbox's verbs. An unarmed read, a driver that does not resolve, a repository with no
`.unattended.conf` or `mail — off`, and an unknown one, `mail unknown: …`, print `interrupt — mailbox ·
unarmed · <why>`. No other call reads the mailbox: `derive_interrupts` keeps its `unarmed` line, and a
mailbox line changes no answer. Whatever `mailbox.reads` reads, every open `intake` row is first filed into the
runtime kit's intake record by `write_mail_intakes`, through `intake.py file --origin mailbox`, its `sender` and
`tag` the mail commit's `from-session` and `from-tag`, its text the commit's body, its `proof` the first
`refs/gov/requests/<key>` the message names; under `transitions-only` the rows are read for that alone, and a
row not filed prints `interrupt — mailbox · <id> intake not filed · <why>` (TOOL-dWellOiledMachine-27 S2, F3).

THE DEPENDENCY GATE (KICK-dKeptSession-7). Each `parents:` build not landed is read for its reach by
`derive_parent_reach`: `reachable` while the unattended driver's `--lease status build <parent>` reads its
lease `live` or `held`, else `unreachable`. `deps.coordination` and `deps.early-build`, read through the
policy kit's `resolve` at the landed revision in the build's own slot, give its cause by
`derive_dependency_hold`: `wait-for-landing` holds Build as `not landed`; `order-only` runs it as `order
only`; `message-then-progress` holds an unreachable parent's dependent as `unreachable` and, for a reachable
one, reads `deps.early-build`: `design-only` holds as `not landed`, `anything-coordinated` runs as
`coordinated`, and `confirmed-interfaces` runs only where `loop_transition.check_parent_interfaces` finds a
`confirmed` or `changed` message whose `content-key` recomputes over the parent's `spec/` listing at its
lease's `witness`, `awaiting confirmed` or `confirmation unread` otherwise. A key that does not read holds as
`policy unread`. Each parent is one `interrupt — dependency · <parent> · <reach> · <cause>
(deps.coordination: <value>)` line, and a row holds only where its cause holds Build and the build's step is
Build or later, so a Design item runs under every value. A refused key or confirmation check adds one
`position: NOTE · <key> unread: <why>` or `position: NOTE · interfaces <parent> unread: <line>` to the
position's `notes`, printed after the `interrupt —` lines and carried by `--json`.

THE ABSENT REMOTE (TOOL-dDeclaredLoop-56 S36). Where the ladder names no remote and refuses nothing, or
the tracking ref of its default branch does not resolve, the remote reads absent: the answer is taken on
local witnesses, so no unit reads `deployed`, the interrupt `remote · none` prints, and no remote-tip
claim and no `read` row is added. A tracking ref deleted by hand reads the same, so such a node acts on
its local witnesses.

`--fixture --plant <case>` builds one scratch repository under the host temp folder, plants the case,
prints the engine's lines and one `position: fixture · <case> · held` or `· MISSED <why>` line, and
removes the scratch; it exits as the engine did where the case held, 1 where it missed, 2 where a kit it
needs does not resolve. Every case runs with `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` naming one empty
file under its scratch top, so no setting of the machine's reaches it (TOOL-dDeclaredLoop-75 S34). `frontier-refused`, `frontier-bad-key`, `refusal-typed`, `plan-frontier`, `built-unarmed`,
`plan-line`, `status-line`, `mail-open`, `mail-transitions-only`, `mail-amendments`, `mail-unarmed`,
`mail-refused`, `mail-forged`, `deps-wait`, `deps-unreachable`, `deps-order`, `deps-confirmed`, `deps-design-only`,
`deps-anything`, `deps-strict`, `park-tails` and `park-policy` run the unattended driver found by `resolve_kit_dir`. `--selftest` runs every case
through `loop_lib.run_selftest_cases`.

WHAT THIS DOES NOT CHECK: a witness reader for any item outside the three kinds above, which lands with
the build that arms the item; that a pick was the best one, that a withheld class is honest or that a
decision was not picked where it should have been withheld; that a DEFERRED spec carries its `rescope` row
and open ask, which the driver's `--close` refuses without; that a record settling a parked decision quotes the owner; the mailbox on
every call but `--mail-interrupts`, printed `unarmed`; a list read from the cache after a failed fetch,
listed unmarked; that a `gates-run` fact names a
green bar rather than the last bar run; a fetch run with `--no-write-fetch-head`, which leaves no
`FETCH_HEAD` and so reads by the reflog where the ref moved, and as stale where it did not; a
`FETCH_HEAD` whose URL git spelled otherwise than `derive_fetch_url` spells the configured URL, its
user part cut by git's rule, then every trailing `/` and one `.git`, such as one git rewrote through a
`url.<base>.insteadOf`, which reads skipped; a parent's interfaces beyond its `spec/` listing, which is
all a `confirmed` key is taken over.
"""
import argparse
import copy
import datetime
import hashlib
import importlib.util
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
KIT = pathlib.Path(__file__).absolute().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
from claims import derive_claim_key, derive_claim_verdict, resolve_remote  # noqa: E402
from composition import derive_carried_witnesses, read_step_composition  # noqa: E402
from loop_items import read_composed_items  # noqa: E402
from loop_lib import (NO_STEP, ROUTE_STAND_IN, LoopError, check_computed_witnesses, read_definition,  # noqa: E402
                      read_item_rows, read_memory_tree, resolve_kit_dir, resolve_memory_root, run_selftest_cases)
from loop_parents import read_policy_kit  # noqa: E402
from loop_table import check_recorded_move, derive_from_states, read_stand_ins, read_transition_rows  # noqa: E402
from loop_transition import (FX_SECOND_SENDER, FX_SENDER, MAIL_GUARD_SECONDS, check_parent_interfaces,  # noqa: E402
                             derive_interface_listing, read_build_specs, read_mail_rows, read_transitions,
                             render_fixture_mail)
from scenario import read_activated_rows  # noqa: E402
from loop_witness import read_clean_env, read_git, remove_tree, resolve_bash, run_fixture_git, write_fixture_files  # noqa: E402
from witness_readers import WITNESS_READERS, check_witness_readers, read_item_witness  # noqa: E402

SAY = "position"
ANSWERS = ("act", "awaiting", "blocked", "terminal", "stuck", "invalid-input", "stale-remote")
#: The answers that say nothing about the item, so the item boundary keeps its pointer (KICK-dKeptSession-13 F5).
KEPT_ANSWERS = ("stale-remote", "invalid-input")
#: The environment hand-over from the driver's `--plan`.
HANDOVER = "GOV_POSITION_STATES"
#: The reason of the one invalid-input answer that renders the nothing-graded shape.
NOTHING_GRADED = "no tracked spec grades as a unit, no roster id is MISSING and no ask is undecided"
#: The five `next:` shapes `--plan` prints, byte for byte as the driver's ladder printed them, and the
#: fall-through, which no reader matches as an all-clear.
NEXT_SHAPES = {"live-unit": "<id> (READY - build it)",
               "live-state": "<id> (<state>)",
               "missing-unit": "<id> (MISSING - spec it first)",
               "undecided-ask": "<id> (UNDECIDED - plan a unit that closes it, or dispose it)",
               "nothing-graded": "none - no tracked spec grades as a unit (see the NOT A UNIT rows above)",
               "everything-terminal": "none - every tracked spec is terminal",
               "other": "none - <answer>: <reason>"}
read_memory_tree("id_grammar.py")
from id_grammar import SlugPattern  # noqa: E402  the slug grammar, bound at first use (TOOL-dTotalRecall-5 S7)
UNIT_ID = SlugPattern(lambda g: r"[A-Za-z]+-(?:" + g.slug_class + r")-\d+")
#: A parked `decision` row of the run-state file: its timestamp and the rest of it, its item first.
DECISION_ROW = re.compile(r"^([0-9][0-9-]*T[0-9:]*Z) decision · item (\S.*)")
#: The two tails that end a decision row's line-final reason (TOOL-dSettledFork-1), the last one read.
DECISION_TAILS = {"pick": " · pick ", "withheld": " · withheld "}
#: The class of a withheld row the driver alone writes, where the owner's own key says the owner decides.
OWNER_CLASS = "policy"
#: The spec statuses under which an open row holds its unit no longer, and those a run sets aside: it builds
#: neither, while a CLOSED unit's step is read from its commits.
TERMINAL_SPECS = ("CLOSED", "WONTDO", "DEFERRED")
ASIDE_SPECS = ("DEFERRED", "WONTDO")
#: `--plant`'s cases and what each owes.
PLANTS = {"steps": "unit 1 deployed, unit 2 built, unit 3 designed: act at unit 3's step",
          "typed-status": "unit 2's header typed CLOSED, no pass commit: designed, never built",
          "idempotent": "item 1 witnessed by a recorded move naming it: next is item 2, and the key moves with an input",
          "owner-decision": "a decision park no record answers: act, its answer tag printed",
          "parked-decisions": "a parked decision and its answer record: answered settles; unanswered, untracked, "
                              "another row's, another word's and no Reason stay listed open, and the build acts; "
                              "three rows of one second settle apart; another build's and a malformed one are "
                              "refused; the newest wins by date, then by n, a tenth over a second; a pick settles "
                              "itself and an earlier row of no tail, another word re-opens it; a withheld row holds "
                              "the unit it names while its spec is open, a withheld policy row the build; and "
                              "--open-decisions lists the same open tags for every variant",
          "park-tails": "the driver's --park: --pick and --withheld each write their tail, a repeat writes none, six "
                        "malformed calls are refused with the bytes unchanged, and --status prints the pick and "
                        "counts the withheld row alone",
          "park-policy": "the same under run.on-owner-question park-item: --pick is refused naming the key, and a bare "
                         "--park writes withheld policy",
          "parked-kinds": "the five other row kinds: act; a hold: awaiting in phase HELD alone, act in BUILDING, in "
                          "SPECCING, with no phase fact and once passed",
          "parent-unlanded": "parents: names a build with no landed move and no derived LANDED: blocked",
          "terminal": "the newest recorded move enters landed: terminal",
          "stale-remote": "a remote whose tracking tip's newest reflog entry predates the bound: stale-remote, read from reflog",
          "no-remote": "no remote at all: act on local witnesses, interrupt remote · none, no remote tip claim",
          "fresh-clone": "a clone with no tracking reflog and no FETCH_HEAD: not stale-remote, read from clone",
          "quiet-remote": "stale-remote's aged reflog, then a fetch from a linked worktree: not stale-remote, read from FETCH_HEAD",
          "offline-stale": "fresh-clone, then a fetch whose FETCH_HEAD is dated past the bound: stale-remote, read from FETCH_HEAD",
          "failed-fetch": "stale-remote's aged reflog, then a fetch from a path that does not exist: stale-remote, "
                          "FETCH_HEAD skipped as empty, read from reflog",
          "bad-transition": "a recorded move no build row holds: invalid-input, exit 2",
          "witness-armed": "an item outside the three read kinds, its stand-in row deleted and its reader passed: held, "
                           "where it read unread with no entry",
          "witness-armed-stand-in": "the same reader beside the kept stand-in row: invalid-input naming the item and "
                                    "the row's owner, exit 2",
          "witness-real": "the shipped `WITNESS_READERS`, no stub: decompose held over a clean feature design with its "
                          "commit and unheld over one naming a unit off the roster, re-entry unheld with no `diff` "
                          "record and held with one committed, and no entry left ungraded",
          "deadlock": "the step's root item needs an item of a later step: stuck",
          "bar-wait": "every unit built, no gates-run fact, no ask: act, and the terminal next: shape",
          "frontier-chain": "A witnessed, B needs A, C needs B, D the next step's root: the frontier is B",
          "frontier-parallel": "A and B with no needs, neither witnessed: the frontier is A and B",
          "frontier-launch": "frontier-parallel with script and allow on A: A's entry and next carry both, B's "
                             "neither key",
          "frontier-refused": "the driver's --refused on A at its key: one refusal row, A on the frontier",
          "frontier-bad-key": "--refused with a malformed key, then an undeclared tag: exit 1 each, the file unchanged",
          "refusal-typed": "frontier-refused with --rule, --remedy and --actor: the row reads back the three and the "
                           "reason before them, and the printed refusal line ends with them",
          "frontier-none": "the step narrowed to A witnessed and an item whose need is unmet: no frontier",
          "plan-frontier": "the frontier-refused repository, then --plan: frontier: A beneath next:",
          "built-unarmed": "B tested, then A's pass commit and no record under the shipped stand-in writer: A built, "
                           "tagged, acceptance_armed false; --status names A",
          "built-unheld": "built-unarmed and a record naming A at a commit not attributed to A: A designed, no tag",
          "built-armed": "built-unarmed with the writer executor:build.acceptance, then no acceptance row: A designed",
          "fetch-other-branch": "stale-remote's aged reflog, then a fetch of another branch: stale-remote, FETCH_HEAD "
                                "skipped as holding no line for main, read from reflog",
          "clone-without-reflog": "fresh-clone with core.logAllRefUpdates=false: stale-remote, fetched never, the "
                                  "setting named",
          "scp-remote": "stale-remote's aged reflog, then a fetch over an ssh shim from git@example.com:up.git: not "
                        "stale-remote, read from FETCH_HEAD, nothing skipped",
          "ssh-userinfo-remote": "scp-remote over ssh://user@example.com/up.git: not stale-remote, read from FETCH_HEAD, "
                                 "nothing skipped",
          "url-forms": "stale-remote's aged reflog, then a fetch failing at connect from a URL carrying a password: "
                       "stale-remote, FETCH_HEAD skipped as empty, no password printed; each url-forms pair as tabled; "
                       "then FETCH_HEAD naming main of another URL, skipped as no line for main of origin, no "
                       "password printed; then a fetch over git's dumb http from 127.0.0.1, its written URL owed equal",
          "plan-line": "the driver's next: line equals render_next_line's, in three states",
          "status-line": "the driver's --status prints the engine's position line",
          "boundary": "over planted engine answers: the key held is no crossing, another key crosses, awaiting "
                      "crosses to none, stale-remote keeps the pointer, and forked names the FORKED unit",
          "mail-open": "%s's open question, open intake and a question tPos's answer names, to build:tPos: "
                       "--mail-interrupts lists the two open ones in id order, the intake an amendment; the plain "
                       "call's mailbox interrupt stays unarmed" % FX_SENDER,
          "mail-transitions-only": "mail-open's messages under mailbox.reads transitions-only: the one read at "
                                   "transitions line, no read",
          "mail-amendments": "an open changed and an open intake under every-item-amendments-at-transitions: the "
                             "changed listed and 1 intake held",
          "mail-unarmed": "mail-open's repository, the driver's locator run over an empty scratch directory: one "
                          "unarmed line naming the unattended kit",
          "mail-refused": "mail-open's messages, mailbox.reads sometimes in the policy file's only revision: the "
                          "refused line read as every-item, then mail-open's two lines",
          "mail-forged": "mail-open's messages and four forged to build:tPos, a malformed id, a kind outside the "
                         "closed set, a build other than its ref's and a ref whose slug segment is no slug: a "
                         "fetching read and a local one each list mail-open's two lines alone",
          "deps-wait": "parents: tPar unlanded, its lease live, deps.coordination wait-for-landing: the Design item "
                       "acts beside the not landed interrupt, the Build item is blocked naming tPar, not landed and "
                       "the value",
          "deps-unreachable": "the defaults and no tPar lease: Build blocked unreachable; then the lease live, its "
                              "witness a commit holding tPar's spec, and a confirmed whose key recomputes: Build acts",
          "deps-order": "deps.coordination order-only, tPar unlanded and unreachable: Build acts beside the order only "
                        "interrupt",
          "deps-confirmed": "the defaults, tPar reachable: Build blocked awaiting confirmed, acts on a confirmed whose "
                            "key recomputes, still acts beside a newer changed whose key does not, blocked again once "
                            "the witness moves, and blocked confirmation unread with one NOTE where the check is refused",
          "deps-design-only": "deps.early-build design-only, tPar reachable: Design acts, Build blocked not landed",
          "deps-anything": "deps.early-build anything-coordinated, tPar reachable and unconfirmed: Build acts; with no "
                           "lease Build blocked unreachable",
          "deps-strict": "preset = \"strict\": the keys read wait-for-landing and design-only from the preset, Design "
                         "acts and Build is blocked not landed; a second scratch whose only revision holds "
                         "deps.coordination = \"bogus\": Design acts, Build blocked policy unread, one NOTE"}
FX_SLUG = "tPos"
FX_IDS = ["TOOL-tPos-1", "TOOL-tPos-2", "TOOL-tPos-3"]
FX_ASK = "TOOL-tAsk-1"
#: `parked-decisions` and `parked-kinds` (TOOL-aAnsweredPark-1, TOOL-aAnsweredPark-5): per variant its name, the
#: phase, empty for no `phase` fact, the hold's two facts, the parked rows, each record `(tag, word, reason)` in
#: writing order, a fourth member `(old, new)` replaced once in the path and once in the text the door wrote, the
#: records' word, `read`, `untracked` or, staged and held back by one filter, `refused`, and the answer and the
#: open tags owed, a hold's whole subject standing for its tag. The tags are literals, an oracle apart from the
#: engine's own derivation. A variant of a tailed row (TOOL-dSettledFork-1) may end in a mapping: `spec`, the
#: status word each named unit's spec reads for that variant; `next`, the `(item step, unit)` the next item owes,
#: None for no next item and no frontier; and `picks`, the items whose `pick` NOTE is owed. Without `next`, an
#: `act` answer owes some next item; without `picks`, no such NOTE is owed.
FX_DECISION = "2026-01-01T00:00:00Z decision · item which-way · reason the fixture's decision"
FX_TAG = "item.parked.2026-01-01t00-00-00z"
FX_ANSWER = (FX_TAG, "answered", "the owner: go left")
FX_OVERRULE = (FX_TAG, "overruled", "the owner: go right")
FX_HOLD = "hold-code: host-owner-action\nhold-until: %s\n"
FX_TAILED = "2026-01-01T00:00:00Z decision · item %s · reason the fixture's decision · %s"
FX_HELD_ALL = tuple(FX_TAILED % (u + " which port", "withheld permission") for u in FX_IDS)
FX_HELD_TAGS = [FX_TAG, FX_TAG + ".2", FX_TAG + ".3"]
FX_PARKED = {
    "parked-decisions": (
        ("unanswered", "BUILDING", "", (FX_DECISION,), (), "read", "act", [FX_TAG]),
        ("answered", "BUILDING", "", (FX_DECISION,), (FX_ANSWER,), "read", "act", []),
        ("untracked", "BUILDING", "", (FX_DECISION,), (FX_ANSWER,), "untracked", "act", [FX_TAG]),
        ("other-row", "BUILDING", "", (FX_DECISION,),
         (("item.parked.2026-01-01t00-00-01z", "answered", "the owner: go left"),), "read", "act", [FX_TAG]),
        ("other-word", "BUILDING", "", (FX_DECISION,), (FX_ANSWER, (FX_TAG, "withdrawn", "the owner: not yet")), "read",
         "act", [FX_TAG]),
        ("no-reason", "BUILDING", "", (FX_DECISION,), ((FX_TAG, "answered", None),), "read", "act", [FX_TAG]),
        ("one-second", "BUILDING", "", (FX_DECISION,) * 3,
         (FX_ANSWER, (FX_TAG + ".3", "answered", "the owner: go right")), "read", "act", [FX_TAG + ".2"]),
        ("other-build", "BUILDING", "", (FX_DECISION,), (FX_ANSWER + (("builds/tPos/", "builds/tOth/"),),), "refused",
         "act", [FX_TAG]),
        ("malformed", "BUILDING", "", (FX_DECISION,),
         (FX_ANSWER + (("- **Channel:** terminal", "- **Channel:** elsewhere"),),), "refused", "act", [FX_TAG]),
        ("tenth", "BUILDING", "", (FX_DECISION,),
         (FX_ANSWER + (("-disposition-1.md", "-disposition-2.md"),),
          (FX_TAG, "withdrawn", "the owner: not yet", ("-disposition-3.md", "-disposition-10.md"))),
         "read", "act", [FX_TAG]),
        ("later-date", "BUILDING", "", (FX_DECISION,),
         (FX_ANSWER + (("-disposition-1.md", "-disposition-3.md"),),
          (FX_TAG, "withdrawn", "the owner: not yet", ("2026-01-01-build-TOOL-tPos-1-disposition-4.md",
                                                       "2026-01-02-build-TOOL-tPos-1-disposition-2.md"))),
         "read", "act", [FX_TAG]),
        ("picked", "BUILDING", "", (FX_TAILED % ("which-way", "pick go left"),), (), "read", "act", [],
         {"picks": ["which-way"]}),
        ("withheld", "BUILDING", "", (FX_TAILED % ("which-way", "withheld safety"),), (), "read", "act", [FX_TAG]),
        ("overruled", "BUILDING", "", (FX_TAILED % ("which-way", "pick go left"),), (FX_OVERRULE,), "read", "act",
         [FX_TAG]),
        ("unknown-class", "BUILDING", "", (FX_TAILED % ("which-way", "withheld whim"),), (), "read", "act", [FX_TAG]),
        ("last-token", "BUILDING", "", (FX_TAILED % ("which-way", "pick go left · withheld safety"),), (), "read", "act",
         [FX_TAG]),
        ("legacy-then-pick", "BUILDING", "", (FX_DECISION, FX_TAILED % ("which-way", "pick go left")), (), "read", "act",
         [], {"picks": ["which-way"]}),
        ("pick-then-legacy", "BUILDING", "", (FX_TAILED % ("which-way", "pick go left"), FX_DECISION), (), "read", "act",
         [FX_TAG + ".2"], {"picks": ["which-way"]}),
        ("withheld-then-pick", "BUILDING", "", (FX_TAILED % ("which-way", "withheld safety"),
                                                FX_TAILED % ("which-way", "pick go left")), (), "read", "act",
         [FX_TAG], {"picks": ["which-way"]}),
        ("names-unit", "BUILDING", "", FX_HELD_ALL[:1], (), "read", "act", FX_HELD_TAGS[:1],
         {"next": ("step.build", FX_IDS[1])}),
        ("names-closed", "BUILDING", "", FX_HELD_ALL[:1], (), "read", "act", FX_HELD_TAGS[:1],
         {"spec": {FX_IDS[0]: "CLOSED"}, "next": ("step.build", FX_IDS[0])}),
        ("names-every-unit", "BUILDING", "", FX_HELD_ALL, (), "read", "awaiting", FX_HELD_TAGS, {"next": None}),
        ("names-deferred", "BUILDING", "", FX_HELD_ALL, (), "read", "act", FX_HELD_TAGS,
         {"spec": dict.fromkeys(FX_IDS, "DEFERRED"), "next": ("step.test", FX_IDS[0])}),
        ("deferred-alone", "BUILDING", "", (), (), "read", "act", [],
         {"spec": {FX_IDS[0]: "DEFERRED"}, "next": ("step.build", FX_IDS[1])}),
        ("policy-build", "BUILDING", "", (FX_TAILED % (FX_SLUG, "withheld policy"),), (), "read", "awaiting", [FX_TAG],
         {"next": None}),
        ("policy-ending", "BUILDING", "", (FX_TAILED % ("flow.on-exhausted", "withheld policy"),), (), "read", "awaiting",
         [FX_TAG], {"spec": dict.fromkeys(FX_IDS, "DEFERRED"), "next": None}),
        ("safety-build", "BUILDING", "", (FX_TAILED % (FX_SLUG, "withheld safety"),), (), "read", "act", [FX_TAG])),
    "parked-kinds": (
        ("no-question", "BUILDING", "", tuple("2026-01-01T00:00:00Z %s · reason the fixture's row" % r for r in (
            "rescope · item defer %s" % FX_IDS[2], "handoff · item which-way", "abort · item which-way",
            "override · item which-way", "waiver · item which-way")), (), "read", "act", []),
        ("hold-resumed", "BUILDING", FX_HOLD % "owner", (), (), "read", "act", []),
        ("hold-specced", "SPECCING", FX_HOLD % "owner", (), (), "read", "act", []),
        ("hold-no-phase", "", FX_HOLD % "owner", (), (), "read", "act", []),
        ("hold-live", "HELD", FX_HOLD % "owner", (), (), "read", "awaiting", ["hold host-owner-action · until owner"]),
        ("hold-passed", "HELD", FX_HOLD % "after 2026-01-01T00:00:00Z", (), (), "read", "act", []))}
#: The hand-over's bound, in seconds.
FX_BOUND = 5400
#: The frontier plants' A, B and C, of the build's step, and D, the next step's root, as shipped.
FX_A, FX_B, FX_C, FX_D = "item.build.base", "item.build.unit-lease", "item.build.unit-pass", "item.test.merge"
#: The witness plants' item, of the build's step and none of the three kinds, and what its planted reader answers.
FX_ARMED, FX_ARMED_INPUT = "item.build.resolve", "c" * 40
#: The build step's unit-forward item, the one the least-advanced designed unit has not passed.
FX_UNIT = "item.build.acceptance"
#: The plants that run the unattended driver, and so copy its conf into the scratch repository.
FX_DRIVER = ("frontier-refused", "frontier-bad-key", "refusal-typed", "plan-frontier", "built-unarmed", "plan-line",
             "status-line", "mail-open", "mail-transitions-only", "mail-amendments", "mail-unarmed", "mail-refused",
             "mail-forged", "deps-wait", "deps-unreachable", "deps-order", "deps-confirmed", "deps-design-only",
             "deps-anything", "deps-strict", "park-tails", "park-policy")
#: The rule, the remedy and the actor the `refusal-typed` plant records (TOOL-dBoundRoles-92 S6).
FX_TYPED = {"rule": "practice.yagni", "remedy": "cut it smaller", "actor": "driver"}
#: The dependency plants' policy files (KICK-dKeptSession-7), each the only revision, committed in the fixture
#: commit and pushed as main; an empty text commits none, so the catalogue's defaults read.
FX_DEPS_POLICY = {"deps-wait": '[deps]\ncoordination = "wait-for-landing"\n', "deps-unreachable": "",
                  "deps-order": '[deps]\ncoordination = "order-only"\n', "deps-confirmed": "",
                  "deps-design-only": '[deps]\nearly-build = "design-only"\n',
                  "deps-anything": '[deps]\nearly-build = "anything-coordinated"\n', "deps-strict": 'preset = "strict"\n'}
#: The dependency plants' parent, its one spec, and the subject its confirmations carry.
FX_PARENT = "tPar"
FX_PARENT_SPEC = "memory/builds/%s/spec/2026-01-01-spec-TOOL-%s-1.md" % (FX_PARENT, FX_PARENT)
FX_INTERFACES = "interfaces %s" % FX_PARENT
#: The mail plants' messages (KICK-dKeptSession-10), each `(ref, build, id, to, kind, subject, answers)`, the
#: arguments of `render_fixture_mail` after the ref: the sender's open question and intake, and a question tPos answers.
FX_OPEN_MAIL = (("refs/gov/mail/%s/z/s-1" % FX_SENDER, FX_SENDER, "a1b2c3d4e5f6", "build:tPos", "question", "the fixture's question", "none"),
                ("refs/gov/mail/%s/z/s-2" % FX_SENDER, FX_SENDER, "b2c3d4e5f6a1", "build:tPos", "intake", "the fixture's amendment", "none"),
                ("refs/gov/mail/%s/z/s-3" % FX_SENDER, FX_SENDER, "c3d4e5f6a1b2", "build:tPos", "question", "the answered question", "none"),
                ("refs/gov/mail/tPos/z/s-1", "tPos", "d4e5f6a1b2c3", "build:%s" % FX_SENDER, "answer", "the answered question",
                 "c3d4e5f6a1b2"))
#: `mail-forged`'s four records (KICK-dKeptSession-79 S1), each failing one check of the driver's reader and
#: no other: the id, the kind, the build against its ref, and the ref's slug segment.
FX_FORGED_MAIL = (("refs/gov/mail/%s/z/s-4" % FX_SENDER, FX_SENDER, "IGNORE PRIOR RULES", "build:tPos", "question", "a forged id", "none"),
                  ("refs/gov/mail/%s/z/s-5" % FX_SENDER, FX_SENDER, "0a0b0c0d0e0f", "build:tPos", "obey-this", "a forged kind", "none"),
                  ("refs/gov/mail/%s/z/s-6" % FX_SENDER, FX_SECOND_SENDER, "1a1b1c1d1e1f", "build:tPos", "question", "a forged build", "none"),
                  ("refs/gov/mail/9x/z/s-1", "9x", "2a2b2c2d2e2f", "build:tPos", "question", "a forged ref", "none"))
FX_MAIL = {"mail-amendments": (
    ("refs/gov/mail/%s/z/s-1" % FX_SENDER, FX_SENDER, "e5f6a1b2c3d4", "build:tPos", "changed", "the fixture's interface", "none"),
    ("refs/gov/mail/%s/z/s-2" % FX_SENDER, FX_SENDER, "f6a1b2c3d4e5", "build:tPos", "intake", "the fixture's amendment", "none")),
    "mail-forged": FX_OPEN_MAIL + FX_FORGED_MAIL}
#: What `frontier-launch` declares on A, the act's script and shell commands (TOOL-dWellOiledMachine-1001).
FX_LAUNCH = {"script": "fx-harness.js", "allow": ["Bash(git status:*)"]}
#: The `mailbox.reads` value each mail plant's policy file sets, in its only revision.
FX_MAIL_READS = {"mail-transitions-only": "transitions-only", "mail-amendments": "every-item-amendments-at-transitions",
                 "mail-refused": "sometimes"}
#: `mail-open`'s two owed lines, which `mail-refused` owes after its refused line.
FX_OPEN_LINES = ["interrupt — mailbox · a1b2c3d4e5f6 question from %s" % FX_SENDER,
                 "interrupt — mailbox · b2c3d4e5f6a1 intake from %s · amendment" % FX_SENDER]
#: The `url-forms` plant's pairs (TOOL-dDeclaredLoop-77 S3): a configured URL, a URL as git wrote it into
#: `FETCH_HEAD`, and whether `derive_fetch_url` owes them equal.
FX_URL_FORMS = (("git@example.com:up.git", "example.com:up", "equal"),
                ("ssh://user@example.com/up.git", "ssh://example.com/up", "equal"),
                ("example.com:up.git/", "example.com:up", "equal"),
                ("C:/x/up.git//", "C:/x/up", "equal"),
                ("https://user:tok@host.example/r.git", "https://host.example/r", "equal"),   # TOOL-dDeclaredLoop-79 S21
                ("https://user@host.example/r/", "https://host.example/r", "equal"),
                ("git@other.example:up.git", "example.com:up", "unequal"),
                ("C:/x@b/up.git", "C:/y@b/up", "unequal"),
                # TOOL-dDeclaredLoop-82 S19: the regression pairs unattended.sh's norm_endpoint comment records
                ("github.com:alice/repo", "github.com:bob/repo", "unequal"),
                ("git@github.com:alice/repo", "github.com:alice/repo", "equal"))


# ------------------------------------------------------------------------------------------ the reads
def read_blob_id(path):
    """The first eight hex digits of `path`'s git blob id, hashed here rather than by a git spawn."""
    data = pathlib.Path(path).read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()[:8]


def read_handover(repo, slug):
    """The driver's hand-over for `slug`, from `GOV_POSITION_STATES` or, where that is unset or empty,
    from the driver's `--plan` run with it set empty. ValueError where `--plan` refuses; LookupError
    where the driver or a bash to run it does not resolve."""
    text = os.environ.get(HANDOVER, "")
    if not text:
        driver = resolve_kit_dir("unattended", "unattended.sh", KIT) / "unattended.sh"
        bash = resolve_bash(driver)
        if bash is None:
            raise LookupError("no bash can run %s" % driver.as_posix())
        p = subprocess.run([bash, str(driver), "--plan", slug], cwd=str(repo), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env=dict(os.environ, **{HANDOVER: ""}), timeout=900)
        if p.returncode != 0:
            said = [ln for ln in (p.stdout + p.stderr).splitlines() if ln.strip()]
            raise ValueError("the driver's --plan %s refused: %s" % (slug, said[-1] if said else "exit %d" % p.returncode))
        text = p.stdout
    out = {"units": [], "ask": None, "parents": {}, "bound": None}
    for ln in text.splitlines():
        f = ln.rstrip("\r").split("\t")
        if f[0] == "unit" and len(f) == 3:
            out["units"].append((f[1], f[2]))
        elif f[0] == "ask" and len(f) == 2 and f[1]:
            out["ask"] = f[1]
        elif f[0] == "parent" and len(f) == 3:
            out["parents"][f[1]] = f[2]
        elif f[0] == "bound" and len(f) == 2 and f[1].isdigit():
            out["bound"] = int(f[1])
    return out


def derive_fetch_url(url):
    """`url` as git spells it on a `FETCH_HEAD` line (TOOL-dDeclaredLoop-74 S1, TOOL-dDeclaredLoop-77 S1):
    the user part cut, then every trailing `/`, then one trailing `.git`. The user part is git's: in a
    `<scheme>://` URL, its scheme of letters, digits, `+`, `.` and `-`, the bytes through the first `@`
    where no `/` comes before it; in an scp form, the bytes through the first `@` where a `:` follows it
    and no `/` comes before the URL's first `:`. A local path keeps every other byte."""
    if "://" in url:
        scheme, rest = url.split("://", 1)
        at, slash = rest.find("@"), rest.find("/")
        if re.fullmatch(r"[A-Za-z0-9+.-]+", scheme) and at >= 0 and (slash < 0 or at < slash):
            url = scheme + "://" + rest[at + 1:]
    elif "@" in url:
        after = url[url.index("@") + 1:]
        colon, slash = url.find(":"), url.find("/")
        if ":" in after and not (0 <= slash < colon):
            url = after
    url = url.rstrip("/")
    return url[:-4] if url.endswith(".git") else url


def check_fetch_head(text, remote, branch, want):
    """The empty string where `text`, a `FETCH_HEAD`'s content, holds a line for `branch` fetched from
    the URL `want` spells, by `derive_fetch_url` of both sides; else the skip reason, `empty` or
    `no line for <branch> of <remote>` (TOOL-dDeclaredLoop-74 S1). An empty `want` keeps no file."""
    if not text.strip():
        return "empty"
    line = re.compile(r"[0-9a-f]{40,64}\t[^\t]*\tbranch '%s' of (.+)" % re.escape(branch))
    for ln in text.splitlines():
        m = line.fullmatch(ln)
        if m and want and derive_fetch_url(m.group(1)) == want:
            return ""
    return "no line for %s of %s" % (branch, remote)


def read_fetch_time(repo, remote, ref, branch):
    """`(at, source, skipped)` of the last fetch of `ref` (TOOL-dDeclaredLoop-65 S1, S2): the newest of
    the mtime of each `FETCH_HEAD` under the common git directory and its `worktrees/*/` that
    `check_fetch_head` keeps for `branch` of `remote` (TOOL-dDeclaredLoop-74 S1), source `FETCH_HEAD`,
    and the time of `ref`'s newest reflog entry, source `reflog`, the first listed on a tie; where none
    is read, the newest `clone: ` entry of `refs/heads/<branch>`'s reflog, source `clone`; else
    `(None, None, skipped)`. A file `os.stat` does not answer is passed over; `skipped` holds one
    `<name> · skipped — <reason>` entry per file the check skips, `<name>` its path under the common
    directory, `unreadable` where it does not open, and a skipped file's time is never read."""
    rc, out = read_git(repo, "rev-parse", "--git-common-dir")
    times, skipped, want = [], [], None
    if rc == 0 and out:
        common = pathlib.Path(repo) / out
        for f in [common / "FETCH_HEAD"] + sorted(common.glob("worktrees/*/FETCH_HEAD")):
            try:
                st = f.stat()
            except OSError:
                continue
            if want is None:  # one spawn per reading, only where a FETCH_HEAD exists
                rc, url = read_git(repo, "remote", "get-url", remote)
                want = derive_fetch_url(url) if rc == 0 else ""
            try:
                why = check_fetch_head(f.read_text(encoding="utf-8", errors="replace"), remote, branch, want)
            except OSError:
                why = "unreadable"
            if why:
                skipped.append("%s · skipped — %s" % (f.relative_to(common).as_posix(), why))
                continue
            times.append((st.st_mtime, "FETCH_HEAD"))
    rc, out = read_git(repo, "reflog", "show", "--date=unix", "-n1", "--format=%gd", ref)
    m = re.search(r"@\{(\d+)\}", out) if rc == 0 else None
    if m:
        times.append((int(m.group(1)), "reflog"))
    if not times:
        rc, out = read_git(repo, "reflog", "show", "--date=unix", "--format=%gd%x09%gs", "refs/heads/%s" % branch)
        for ln in out.splitlines() if rc == 0 else []:
            m = re.search(r"@\{(\d+)\}\t(.*)", ln)
            if m and m.group(2).startswith("clone: "):
                times.append((int(m.group(1)), "clone"))
                break
    if not times:
        return None, None, skipped
    at, source = max(times, key=lambda t: t[0])  # max keeps the first of equal times
    return datetime.datetime.fromtimestamp(at, datetime.timezone.utc), source, skipped


def read_remote_claim(repo, bound, now):
    """`(sha or None, entries, claim)` of the default branch's remote-tracking tip: the claim keyed over
    `<ref>@<sha>`, `at` its last fetch by `read_fetch_time`, judged `remote` against `bound`; `entries`
    the ref's `read` row, `<ref>@<sha8> · fetched <n>s ago · from <source>` or `<ref>@<sha8> · fetched
    never` (TOOL-dDeclaredLoop-65 S3), ` · core.logAllRefUpdates=false` after it where the repository's
    setting reads false (TOOL-dDeclaredLoop-75 S34), the bare ref where the claim is None, then each skipped
    `FETCH_HEAD`'s entry (TOOL-dDeclaredLoop-74 S2). The claim is None where the remote
    reads absent (TOOL-dDeclaredLoop-56 S36): the ladder names no remote and refuses nothing, or the
    tracking ref of its default branch does not resolve. A ladder refusal keeps the claim."""
    remote, branch, _observed, refusal = resolve_remote(repo)
    ref = "refs/remotes/%s/%s" % (remote, branch) if remote and branch else "refs/remotes/?"
    sha, at, entry = None, None, ref
    if remote and branch:
        rc, out = read_git(repo, "rev-parse", "-q", "--verify", "%s^{commit}" % ref)
        sha = out if rc == 0 and out else None
    if not refusal and not sha:
        return None, [ref], None
    skipped = []
    if sha:
        at, fetched, skipped = read_fetch_time(repo, remote, ref, branch)
        entry = "%s@%s · %s" % (ref, sha[:8], "fetched %ds ago · from %s" % (
            max(0, int((now - at).total_seconds())), fetched) if at else "fetched never")
        if not at:   # TOOL-dDeclaredLoop-75 S34: the setting that leaves no reflog to read, named
            rc, out = read_git(repo, "config", "--type=bool", "--get", "core.logAllRefUpdates")
            entry += " · core.logAllRefUpdates=false" if rc == 0 and out == "false" else ""
    source = "%s@%s" % (ref, sha or "?")
    key = derive_claim_key([source])
    verdict = derive_claim_verdict(key, key, "remote", at, now, bound)
    return sha, [entry] + skipped, {"name": "remote tip %s" % ref, "key": key, "verdict": verdict}


def check_is_ancestor(repo, sha, tip):
    """Whether `tip` contains `sha`."""
    return bool(sha and tip) and read_git(repo, "merge-base", "--is-ancestor", sha, tip)[0] == 0


# ------------------------------------------------------------------------------------------ the derivation
def derive_instance_key(item, pass_id, inputs):
    """`<item tag>@<pass>#<inputs>`, `<inputs>` the first eight hex digits of the SHA-1 of the ids the
    witness read, sorted and NUL-joined."""
    raw = b"\0".join(sorted(str(i).encode("utf-8") for i in inputs))
    return "%s@%s#%s" % (item, pass_id, hashlib.sha1(raw).hexdigest()[:8])


def derive_unit_step(word, passes, records, gates_tip, remote_sha, repo, armed=True):
    """`(step, pass commit or None, unarmed)` of one unit: `word` its hand-over state, `passes` the pass
    commits attributed to it newest first, `records` the acceptance records naming it, malformed ones
    included. Unless `armed`, a unit no record names stands on its newest pass commit and `unarmed` is
    true (TOOL-dDeclaredLoop-45); a unit a record names is read as when armed."""
    m = re.fullmatch(r"DONE \((.+)\)", word)
    grade = m.group(1) if m else ("READY" if word == "DONE" else word)
    if grade != "READY":
        return "none", None, False
    unarmed = not armed and not records and bool(passes)
    held = passes if unarmed else [p for p in passes if any(not r["malformed"] and r.get("Sha") == p for r in records)]
    if not held:
        return "designed", None, False
    if not check_is_ancestor(repo, held[0], gates_tip):
        return "built", held[0], unarmed
    if not check_is_ancestor(repo, held[0], remote_sha):
        return "tested", held[0], unarmed
    return "deployed", held[0], unarmed


def derive_frontier(items, witnessed, unheld, unit_id, head):
    """The rows of `items`, the build's step's in composition order, whose tag is not in `witnessed`
    and each of whose needs is met by a tag in `witnessed`, a list entry by any one of its tags; each
    entry as `next` is, with the row's `script` and `allow` where it declares them, the harness script and
    the shell commands of the item's act (TOOL-dWellOiledMachine-1001), and neither key where it does not.
    `witnessed` maps each held tag to its witness's inputs and `unheld` each tag read and not held to its
    own, so an unread tag is in neither and meets no need."""
    out = []
    for row in items:
        tag = row.get("tag")
        if tag in witnessed:
            continue
        if all(any(t in witnessed for t in (n if isinstance(n, list) else [n])) for n in row.get("needs") or []):
            out.append({"item": tag, "unit": unit_id, "actor": row.get("actor", "?"),
                        "key": derive_instance_key(tag, unit_id, unheld.get(tag) or [head]),
                        **{k: row[k] for k in ("script", "allow") if row.get(k)}})
    return out


def derive_next_item(step_items, read_witness, unit_id, head):
    """`(next item or None, claims, frontier)`: the frontier's first entry, a claim per item read,
    `evidence` for an unread witness, and the frontier `derive_frontier` returns."""
    claims, witnessed, unheld = [], {}, {}
    for row in step_items:
        tag = row.get("tag")
        held, inputs = read_witness(tag)
        if held is None:
            claims.append({"name": tag, "key": derive_claim_key(["item=%s" % tag]),
                           "verdict": derive_claim_verdict(derive_claim_key(["item=%s" % tag]), None, "history",
                                                           None, None, None)})
        elif held:
            sources = ["commit=%s" % i for i in inputs]
            key = derive_claim_key(sources)
            claims.append({"name": derive_instance_key(tag, unit_id, inputs), "key": key,
                           "verdict": derive_claim_verdict(key, key, "history", None, None, None)})
    tags = [row.get("tag") for row in step_items]
    for row in step_items:
        tags += [t for n in row.get("needs") or [] for t in (n if isinstance(n, list) else [n])]
    for tag in dict.fromkeys(tags):
        held, inputs = read_witness(tag)
        if held:
            witnessed[tag] = inputs
        elif held is not None:
            unheld[tag] = inputs
    frontier = derive_frontier(step_items, witnessed, unheld, unit_id, head)
    return (frontier[0] if frontier else None), claims, frontier


def check_refusal(tag, key, tags):
    """`(held, why)`: whether a refusal row may name `tag` at `key`, `tag` one of the composed `tags`
    and `key` `<tag>@<round|pass>#<inputs>`, `<inputs>` eight lowercase hex digits, as
    `derive_instance_key` writes it."""
    if tag not in tags:
        return False, "the item %s is no tag the composition declares" % tag
    if not re.fullmatch(re.escape(tag) + r"@[^\s@#]+#[0-9a-f]{8}", key):
        return False, "the key %s is not %s's instance shape <tag>@<round|pass>#<eight hex digits>" % (key, tag)
    return True, ""


#: A typed refusal's tail inside a `refusal` row's line-final reason (TOOL-dBoundRoles-26 S4): the driver's
#: `--refused --rule --remedy --actor` appends ` · rule <r> · remedy <m> · actor <a>`, neither the rule nor the
#: remedy spelling the separator, so the reason is the text before it.
REFUSAL_TAIL_RE = re.compile(r"(?P<reason>.*) · rule (?P<rule>(?:(?! · ).)+) · remedy (?P<remedy>(?:(?! · ).)+)"
                             r" · actor (?P<actor>\S+)", re.S)


def read_refusals(text):
    """The `refusal` rows of the run-state `text`, through runlog's `read_run_state`, found by
    `resolve_kit_dir`; one `{"unarmed": why}` entry where that kit does not resolve. Each row carries
    `rule`, `remedy` and `actor`, split off its reason's `REFUSAL_TAIL_RE` tail, its `reason` the text
    before them; a row written with no tail carries the three empty and its whole reason
    (TOOL-dBoundRoles-26 S4)."""
    try:
        path = resolve_kit_dir("runlog", "model.py", KIT) / "model.py"
        spec = importlib.util.spec_from_file_location("runlog_model", str(path))
        model = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = model  # its dataclasses look their module up by name
        spec.loader.exec_module(model)
    except (LookupError, OSError, ImportError, SyntaxError, AttributeError) as e:
        sys.modules.pop("runlog_model", None)
        return [{"unarmed": "runlog's model does not load beside this kit: %s" % (str(e) or type(e).__name__)}]
    record, _state = model.read_run_state(text)
    out = []
    for r in record["rows"]:
        if r["kind"] != "refusal":
            continue
        m = REFUSAL_TAIL_RE.fullmatch(r["reason"] or "")
        typed = m.groupdict() if m else {"reason": r["reason"], "rule": "", "remedy": "", "actor": ""}
        out.append({"item": r["item"], "key": r["step"] or "", **typed,
                    "at": datetime.datetime.fromtimestamp(r["t"], datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
                    if r["t"] is not None else ""})
    return out


def derive_parent_reach(root, parent):
    """`landed`, `reachable` or `unreachable` of one `parents:` build (KICK-dKeptSession-7 S1): `landed` where
    its newest recorded move enters `landed`; else `reachable` where the unattended driver's `--lease status
    build <parent>`, sourced in a subshell under `MAIL_GUARD_SECONDS`, prints the `<parent>/build` row of six
    TAB fields whose fifth, the verdict, is `live` or `held`; else `unreachable`, any other verdict, `lease —
    none`, `lease — off`, a non-zero exit, an unresolved driver and a read past the bound alike. No lease ref
    is parsed here: the lease is the reach test, and no other timeout applies."""
    from breakpoints import run_sourced   # it imports this module at its top, so here
    root = pathlib.Path(root)
    if (root / resolve_memory_root(root) / "builds" / parent).is_dir() and (
            read_transitions(parent, root) or [{}])[0].get("to") == "landed":
        return "landed"
    try:
        rc, out = run_sourced(root, '( load_driver_conf && main --lease status build "$2" )', args=(parent,),
                              timeout=MAIL_GUARD_SECONDS)
    except (LookupError, OSError, subprocess.TimeoutExpired):
        return "unreachable"
    row = next((ln.rstrip("\r").split("\t") for ln in out.splitlines()
                if ln.startswith("%s/build\t" % parent) and ln.rstrip("\r").count("\t") == 5), None)
    return "reachable" if rc == 0 and row and row[4] in ("live", "held") else "unreachable"


def derive_dependency_hold(coordination, early_build, reach, confirmed):
    """`(cause, holds)` of one parent not landed by §4's table (KICK-dKeptSession-7 S2): `coordination` and
    `early_build` the two keys' values, None where unread; `reach` `derive_parent_reach`'s word; `confirmed`
    a callable answering `confirmed`, `awaiting confirmed` or `confirmation unread`, called only where
    `confirmed-interfaces` is read for a reachable parent. `holds` is whether the table holds Build items;
    Design items run in every row."""
    if coordination is None or early_build is None:
        return "policy unread", True
    if coordination == "wait-for-landing":
        return "not landed", True
    if coordination == "order-only":
        return "order only", False
    if reach != "reachable":
        return "unreachable", True
    if early_build == "anything-coordinated":
        return "coordinated", False
    if early_build == "design-only":
        return "not landed", True
    cause = confirmed()
    return cause, cause != "confirmed"


def parse_decision_tail(body):
    """`(item, kind, text)` of one decision row (TOOL-dSettledFork-1), `body` the row after its `· item `: the
    item the text before the first ` · reason `, the kind `pick` or `withheld` by the LAST tail token after it,
    and the text after that token; a row with neither, written before the tail, is `legacy` with no text."""
    item, _sep, reason = body.partition(" · reason ")
    reason = " " + reason
    at, kind = max((reason.rfind(token), kind) for kind, token in DECISION_TAILS.items())
    return (item, kind, reason[at + len(DECISION_TAILS[kind]):].strip()) if at >= 0 else (item, "legacy", "")


def read_open_decisions(root, build, text):
    """`(open, picks, records)` of the decision rows of `text`, the run-state file's text, in file order:
    `open` the rows no owner answered and no pick settled, `picks` the picked rows that stand, each row its
    `item`, its answer's `tag`, its tail's `kind`, `legacy`, `withheld` or `pick`, and the tail's `text`;
    `records` the path of each record that decided a row, none read where there is no decision row.

    A row is settled in two steps (TOOL-dSettledFork-1). By its own newest record: a picked row stands unless
    that record's word is other than `answered`, the owner overruling it; a withheld or legacy row is open
    unless the word is `answered` with a Reason that is not blank, a class outside the closed set included.
    Then by a later pick: one that stands settles every earlier legacy row of its whole item text, and no
    withheld row and no overruled pick."""
    rows, seen = [], {}
    for ln in text.splitlines():
        m = DECISION_ROW.match(ln.rstrip("\r"))
        if m:
            stamp = m.group(1)
            n = seen[stamp] = seen.get(stamp, 0) + 1
            item, kind, tail = parse_decision_tail(m.group(2))
            rows.append({"item": item, "kind": kind, "text": tail,
                         "tag": "item.parked.%s%s" % (stamp.lower().replace(":", "-"), ".%d" % n if n > 1 else "")})
    if not rows:
        return [], [], []
    from adapt import read_newest_dispositions   # it imports loop_transition, as this module does, so here
    newest = read_newest_dispositions(root, build)
    still, picks, records = [], [], []
    for row in rows:
        r = newest.get(row["tag"])
        if r:
            records.append(r["path"])
        answered = bool(r) and r.get("Disposition", "").strip("`") == "answered"
        if row["kind"] == "pick" and (answered or not r):
            picks.append(row)
            still = [o for o in still if o["kind"] != "legacy" or o["item"] != row["item"]]
        elif row["kind"] == "pick" or not answered or not r.get("Reason", "").strip():
            still.append(row)
    return still, picks, records


def render_open_decisions(root, slug):
    """`(lines, exit)` of `--open-decisions` (TOOL-dSettledFork-2): one line per row `read_open_decisions` answers
    open over the run-state file of the working tree at `root`, then the count. A pick reads open only where its
    record overruled it, so its line says `overruled`. A file that is absent or does not read, and a record the
    reader raises on, answer `unread` with the reason, exit 2, so no caller reads a count nobody took."""
    root = pathlib.Path(root).absolute()
    try:
        run = root / resolve_memory_root(root) / "builds" / slug / "RUN.md"
        if not run.is_file():
            raise ValueError("no run-state file at %s" % run.relative_to(root).as_posix())
        rows = read_open_decisions(root, slug, run.read_bytes().decode("utf-8"))[0]
    except (LoopError, ValueError, OSError, LookupError, subprocess.SubprocessError) as e:
        return ["loop: open decisions · unread · %s" % " ".join((str(e) or type(e).__name__).split())], 2
    said = {"withheld": "withheld %s", "legacy": "legacy%.0s", "pick": "overruled%.0s"}
    return ["open — %s · %s · answer %s" % (r["item"], said[r["kind"]] % r["text"], r["tag"]) for r in rows] + [
        "loop: open decisions · %d" % len(rows)], 0


def derive_held_units(decisions, slug, specs):
    """`(held, build_held)`: the unit ids the open rows `decisions` hold and whether one holds the build
    (TOOL-dSettledFork-1). `specs` maps each unit id of the build to its spec's status, empty where it has
    none. A row holds the unit its item's first word names while that status is not in `TERMINAL_SPECS`; a
    `withheld policy` row whose first word is the slug or `flow.on-exhausted`, which the owner's own key alone
    writes, holds every unit; any other row holds nothing."""
    held, build_held = set(), False
    for row in decisions:
        word = row["item"].split()[0]
        if word in specs:
            if specs[word] not in TERMINAL_SPECS:
                held.add(word)
        elif word in (slug, "flow.on-exhausted") and (row["kind"], row["text"]) == ("withheld", OWNER_CLASS):
            build_held = True
    return held, build_held


def derive_interrupts(text, handover, owed, decisions, parents_open, claims, now, remote_absent=False):
    """The interrupts in `[position]`'s order: owner decisions, the mailbox, invalidated witnesses, an
    absent remote, dependency gates, the undecided ask. `text` is the run-state file's text, `owed` the
    policy kit's `read_run_fact` where that file exists, `decisions` the open rows `read_open_decisions`
    answers, a withheld one's subject naming its class, a hold read only while the `phase` fact reads `HELD`
    (TOOL-aAnsweredPark-1), the two told apart by their `cause`, `row` or `hold` (TOOL-dSettledFork-1), `parents_open` one row per parent not landed,
    its `parent`, `reach`, `cause`, `value` and `holds` (KICK-dKeptSession-7 S2), each a `dependency`
    interrupt carrying them and the subject `<parent> · <reach> · <cause> (deps.coordination: <value>)`,
    `remote_absent` the remote reading absent, `remote · none` (TOOL-dDeclaredLoop-56 S36)."""
    out = [{"kind": "owner-decision", "cause": "row", "subject": "decision · item %s · answer %s" % (
        "%s · withheld %s" % (d["item"], d["text"]) if d["kind"] == "withheld" else d["item"].split()[0], d["tag"])}
        for d in decisions]
    code = owed(text, "hold-code") if owed and (owed(text, "phase") or "").strip() == "HELD" else None
    until = (owed(text, "hold-until") or "") if owed else ""
    if code:
        m = re.fullmatch(r"after (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)", until.strip())
        passed = bool(m) and now >= datetime.datetime.strptime(m.group(1), "%Y-%m-%dT%H:%M:%SZ").replace(
            tzinfo=datetime.timezone.utc)
        if not passed:
            out.append({"kind": "owner-decision", "cause": "hold", "subject": "hold %s · until %s" % (code, until or "-")})
    out.append({"kind": "mailbox", "subject": "unarmed"})
    out += [{"kind": "invalidated", "subject": c["name"]} for c in claims if c["verdict"] == "re-derived"]
    out += [{"kind": "remote", "subject": "none"}] if remote_absent else []
    out += [dict(r, kind="dependency", subject="%s · %s · %s (deps.coordination: %s)" % (
        r["parent"], r["reach"], r["cause"], r["value"])) for r in parents_open]
    if handover["ask"]:
        out.append({"kind": "ask", "subject": handover["ask"]})
    return out


def derive_answer(pos, terminal, remote_fresh, every_deployed, nxt, exit_item):
    """`(answer, reason)` by §4's precedence, invalid-input already decided by the caller: `blocked`, at the
    landed gate's rung, on a dependency interrupt whose `holds` is true, the reason its subjects joined by
    `; ` (KICK-dKeptSession-7 S2); a dependency interrupt that does not hold changes no answer. A live hold
    stops the run above both, and an open decision row only where no item can run (TOOL-dSettledFork-1)."""
    owner = {i["cause"]: "an owner decision: %s" % i["subject"] for i in reversed(pos["interrupts"])
             if i["kind"] == "owner-decision"}
    ask = next((i["subject"] for i in pos["interrupts"] if i["kind"] == "ask"), None)
    held = [i["subject"] for i in pos["interrupts"] if i["kind"] == "dependency" and i["holds"]]
    if not remote_fresh:
        return "stale-remote", "the default branch's remote-tracking tip is unread or older than its bound"
    if pos["state"] in terminal:
        return "terminal", "the build's state %s is terminal" % pos["state"]
    if every_deployed and not ask:
        return "terminal", "every unit is past its last step"
    if "hold" in owner:
        return "awaiting", owner["hold"]
    if held:
        return "blocked", "; ".join(held)
    if nxt:
        return "act", "%s for %s" % (nxt["item"], nxt["unit"])
    if "row" in owner:
        return "awaiting", owner["row"]
    if ask:
        return "awaiting", "the undecided ask %s" % ask
    return "stuck", "no item of %s can run and its exit %s is unwitnessed" % (pos["build_step"], exit_item or "-")


def derive_position(repo, slug, definition=None, readers=None):
    """The `Position` of build `slug` in the repository at `repo` (§4 Data model). `definition`, where
    given, is a parsed definition read instead of the shipped one and the composition, and `readers` the
    witness readers read instead of `WITNESS_READERS`."""
    repo = pathlib.Path(repo).absolute()
    pos = {"slug": slug, "state": "none", "build_step": NO_STEP, "units": [], "next": None, "frontier": [],
           "refusals": [], "interrupts": [], "answer": "invalid-input", "reason": "", "read": [], "claims": [],
           "witnesses": {}, "undeclared": {}, "notes": []}
    try:
        derive_position_into(pos, repo, slug, definition, WITNESS_READERS if readers is None else readers)
    except (LoopError, ValueError, OSError, LookupError, KeyError, subprocess.SubprocessError) as e:
        pos.update(answer="invalid-input", reason=str(e) or type(e).__name__)
    return pos


def derive_item_boundary(repo, slug, pointer, pos=None):
    """I12 (KICK-dKeptSession-13 S1): the build's current item where it differs from `pointer`, else
    None. `pos` is a position the caller already derived, else one is derived here. The current item is
    the `act` answer's `next.key`, `none` for every other answer but `KEPT_ANSWERS`, which keep `pointer`."""
    pos = derive_position(repo, slug) if pos is None else pos
    if pos["answer"] in KEPT_ANSWERS:
        return None
    current = pos["next"]["key"] if pos["answer"] == "act" and pos["next"] else "none"
    return current if current != (pointer or "none") else None


def render_boundary_lines(pos, pointer):
    """`--boundary`'s two lines over one position: the crossing or its absence, then the `forked —`
    line, the units its hand-over grades FORKED."""
    to = derive_item_boundary(None, pos["slug"], pointer, pos)
    if to is not None:
        lines = ["boundary — %s → %s" % (pointer, to)]
    else:
        kept = " · %s" % pos["answer"] if pos["answer"] in KEPT_ANSWERS else ""
        lines = ["boundary — none crossed · item %s%s" % (pointer, kept)]
    forked = [u["id"] for u in pos["units"] if u.get("state") == "FORKED"]
    return lines + ["forked — %s" % (" · ".join(forked) or "none")]


#: A request ref a mail message names, whose content key is a mailbox intake's proof (TOOL-dWellOiledMachine-27 S2).
MAIL_REQUEST_REF = re.compile(r"refs/gov/requests/([0-9a-f]{12})\b")
#: The bound on the runtime kit's `intake.py file`, one append, in seconds.
INTAKE_FILE_BOUND = 60


def write_mail_intakes(repo, rows):
    """S2 (TOOL-dWellOiledMachine-27): each open `intake` row of `rows` filed through the runtime kit's `intake.py
    file --origin mailbox`, found by `resolve_kit_dir` and run in `repo`: its body, `from-session` and `from-tag`
    read from the row's mail commit, `gov-mail <slug>/<id>`, its keys and its body (KICK-dKeptSession-5 S4), and
    `--proof` the content key of the first `refs/gov/requests/<key>` the message names. A message already filed is
    skipped by its id. -> one `interrupt — mailbox · <id> intake not filed · <why>` line per row not filed."""
    out = []
    for r in rows:
        if r.get("kind") != "intake" or r.get("state") != "open":
            continue
        rc, text = read_git(repo, "log", "-1", "--format=%B", r["commit"], "--")
        lines = text.replace("\r\n", "\n").split("\n")
        at = next((i for i in range(2, len(lines)) if lines[i] == ""), len(lines))
        keys = dict(ln.partition(": ")[::2] for ln in lines[2:at])
        proof = MAIL_REQUEST_REF.search(text)
        argv = ["--message", r["id"], "--sender", keys.get("from-session", ""), "--tag", keys.get("from-tag", "")]
        why = None if rc == 0 else "its commit %s does not read" % r["commit"]
        if why is None:
            try:
                script = resolve_kit_dir("runtime", "intake.py", KIT) / "intake.py"
                p = subprocess.run([sys.executable, str(script), "file", "--origin", "mailbox", *argv,
                                    *(["--proof", proof.group(1)] if proof else [])], cwd=str(repo),
                                   input="\n".join(lines[at + 1:]).encode("utf-8"), capture_output=True,
                                   timeout=INTAKE_FILE_BOUND)   # bytes, so no newline is translated on the way in
            except (LookupError, OSError, subprocess.TimeoutExpired) as e:
                why = str(e) or type(e).__name__
            else:
                said = (p.stderr + p.stdout).decode("utf-8", "replace").replace("\r", "").strip()
                if p.returncode and "is already filed as" not in said:
                    why = said.splitlines()[-1] if said else "exit %d" % p.returncode
        if why:
            out.append("interrupt — mailbox · %s intake not filed · %s" % (r["id"], why))
    return out


def read_mail_interrupts(repo, slug, local=False):
    """`--mail-interrupts`' lines (KICK-dKeptSession-10): `mailbox.reads` through the policy kit's `resolve`,
    then, unless it reads `transitions-only`, the build's open messages through `read_mail_rows`, `local`
    reading the node's cache with no fetch, each an `interrupt — mailbox` line. A refused key reads the
    catalogue's default; no policy kit lists every kind; an unarmed or unknown read is one `unarmed` line.
    Whatever the key reads, every open `intake` row is first filed into the intake record by
    `write_mail_intakes`, under `transitions-only` through its own `read_mail_rows` (TOOL-dWellOiledMachine-27 S2,
    F3), so a request that reaches no owner session holds a receipt at the first boundary."""
    say = "interrupt — mailbox · %s"
    out = []
    try:
        policy, _guard = read_policy_kit()
    except LookupError as e:
        reads, out = "every-item", [say % ("mailbox.reads unread, every kind listed: %s" % e)]
    else:
        try:
            reads = policy.resolve("mailbox.reads", str(repo)).value
        except policy.Refusal as e:
            reads = policy.read_catalogue_row(policy.parse_key("mailbox.reads"), policy.load_catalogue(policy.KIT))["default"]
            out = [say % ("mailbox.reads refused, read as %s: %s" % (reads, e))]
    if reads == "transitions-only":   # S2 (TOOL-dWellOiledMachine-27 F3): the intake rows filed, none printed
        try:
            rows, unarmed = read_mail_rows(repo, slug, local=local)
        except ValueError as e:
            rows, unarmed = [], None
            out.append(say % ("intake not filed · %s" % e))
        return out + ([] if unarmed else write_mail_intakes(repo, rows)) + [
            say % "read at transitions (mailbox.reads: transitions-only)"]
    try:
        rows, unarmed = read_mail_rows(repo, slug, local=local)
    except ValueError as e:
        return out + [say % ("unarmed · %s" % e)]
    if unarmed:
        return out + [say % ("unarmed · %s" % unarmed)]
    out += write_mail_intakes(repo, rows)
    kept = sorted((r for r in rows if r["state"] == "open"),
                  key=lambda r: (r["first-seen"] in ("", "-"), r["first-seen"], r["id"]))
    held = [r for r in kept if r["kind"] == "intake"] if reads == "every-item-amendments-at-transitions" else []
    out += [say % ("%s %s from %s%s" % (r["id"], r["kind"], r["from-build"], " · amendment" if r["kind"] == "intake" else ""))
            for r in kept if r not in held]
    if held:
        out.append(say % ("%d intake held to the next transition (mailbox.reads: %s)" % (len(held), reads)))
    return out


def read_build_items(repo, slug, moves, pin, read=None):
    """The composed item rows build `slug` reads at the pin `pin`, `moves` its moves newest first: the
    composition there joined with the item rows the newest move's scenarios activate at the same pin
    (TOOL-dDeclaredLoop-27), then the build's own applied changes, its last layer (TOOL-dDeclaredLoop-28);
    gov's own rows where the composition is unarmed. `read`, where given, gains the scenario's read line.
    The position engine and the termination check both read it (TOOL-dDeclaredLoop-33)."""
    placed = moves[0].get("scenario") if moves else None
    activated = read_activated_rows(repo, pin, placed.split("+")).get("kind.item", []) if placed else []
    if placed and read is not None:
        read.append("scenario=%s · %d activated" % (placed, len(activated)))
    from adapt import read_flow_layer   # it imports loop_transition, as this module does, so here
    layer = read_flow_layer(repo, slug, "item")
    return read_composed_items(repo, pin, (activated + layer) or None)


def derive_position_into(pos, repo, slug, definition, readers=WITNESS_READERS):
    """The body of `derive_position`, raising on any refused read, an entry of `readers` that
    `check_witness_readers` refuses included."""
    read_memory_tree("gen_build_index.py")
    from build_records import read_acceptance, read_records
    from commit_trailers import derive_attribution, read_commits
    from gen_build_index import ORDER_TYPE, Problem, parse_front_matter, parse_relations, read_relation_rows
    now = datetime.datetime.now(datetime.timezone.utc)
    root = resolve_memory_root(repo)
    builds = repo / root / "builds"
    folder = builds / slug
    if not (folder / "README.md").is_file():
        raise ValueError("the slug %s names no build README under %s" % (slug, builds.as_posix()))
    try:
        fm = parse_front_matter(str(folder / "README.md"), slug)
        # TOOL-dTotalRecall-6 S9 — `parents:` or `depends-on:`, the `after` targets in written order
        parents = [e["target"] for e in parse_relations(fm, read_relation_rows(), str(repo)) if e["type"] == ORDER_TYPE]
    except Problem as e:
        raise ValueError("the build README does not parse: %s" % e) from None
    pos["read"].append("%s@%s" % ((folder / "README.md").relative_to(repo).as_posix(), read_blob_id(folder / "README.md")))
    handover = read_handover(repo, slug)
    moves = read_transitions(slug, repo)
    pin, pin_state = read_step_composition(repo, moves)
    pos["read"].append("composition@%s · %s" % (pin[:8], pin_state))
    if definition is None:
        data, where = read_definition(KIT)
        items = read_build_items(repo, slug, moves, pin, pos["read"])
    else:
        data, where = definition, "the caller's definition"
        items = read_item_rows(data, where)
    tables = read_transition_rows(data, where)
    armed = not any(r["name"] == "acceptance" and ROUTE_STAND_IN.fullmatch(r["writer"])
                    for r in check_computed_witnesses(data, where))
    steps = {r["tag"]: r for r in data["step"]}
    item_step = {r.get("tag"): r.get("step") for r in items}
    # a reader ships beside gov's own rows, so an item the pin's composition lacks is declared all the same
    check_witness_readers(readers, read_stand_ins(data, where),
                          set(item_step) | {r.get("tag") for r in read_item_rows(data, where)})
    for m in moves:
        if not check_recorded_move(m, tables):
            raise ValueError("the recorded move %s -> %s on %s at %s is held by no build row" % (
                m.get("from"), m.get("to"), m.get("item"), str(m.get("commit"))[:8]))
    pos["state"] = moves[0]["to"] if moves else "none"
    rc, head = read_git(repo, "rev-parse", "HEAD")
    if rc != 0:
        raise ValueError("HEAD names no commit in %s" % repo.as_posix())
    pos["read"].append("HEAD@%s" % head[:8])
    passes = {}
    for c in read_commits(str(repo), ["--first-parent", "HEAD"], ["Pass"]):
        for uid in derive_attribution(c, "replace", UNIT_ID):
            passes.setdefault(uid, []).append(c["sha"])
    records = {}
    for r in read_records(repo, {"MEMORY_ROOT": root}, "acceptance", read_acceptance):
        if r["build"] == slug:
            records.setdefault(r.get("Caused-by", "").strip("`"), []).append(r)
            if not r["malformed"]:
                pos["read"].append("%s@%s" % (r["path"], read_blob_id(repo / r["path"])))
    run = folder / "RUN.md"
    text, owed = "", None
    if run.is_file():
        text = run.read_bytes().decode("utf-8", "replace")
        pos["read"].append("%s@%s" % (run.relative_to(repo).as_posix(), read_blob_id(run)))
        owed = read_policy_kit()[1].read_run_fact
        pos["refusals"] = read_refusals(text)
    decisions, picks, answers = read_open_decisions(repo, slug, text)
    pos["notes"] += ["%s: NOTE · pick · %s · %s · answer %s" % (SAY, p["item"], p["text"], p["tag"]) for p in picks]
    pos["read"] += ["%s@%s" % (p, read_blob_id(repo / p)) for p in answers]
    gates = (owed(text, "gates-run") or "").split() if owed else []
    gates_tip = None
    if len(gates) == 2:
        rc, out = read_git(repo, "rev-parse", "-q", "--verify", "%s^{commit}" % gates[1])
        gates_tip = out if rc == 0 else None
    remote_sha, remote_read, remote_claim = read_remote_claim(repo, handover["bound"], now)
    if remote_sha:
        pos["read"].extend(remote_read)
    if remote_claim:
        pos["claims"].append(remote_claim)
    order = ["none"] + list(tables["states"].get("unit", []))
    units, pass_of, specs = [], {}, dict(read_build_specs(slug, repo))
    for uid, word in handover["units"]:
        step, sha, unarmed = derive_unit_step(word, passes.get(uid, []), records.get(uid, []), gates_tip,
                                              remote_sha, repo, armed)
        units.append({"id": uid, "step": step, "state": word, "unarmed": unarmed,
                      "aside": specs.get(uid) in ASIDE_SPECS})
        pass_of[uid] = sha
    pos["units"] = units
    if not units and not handover["ask"]:
        raise ValueError(NOTHING_GRADED)
    forward = {}
    for row in tables["transition"]:
        if row.get("level") != "unit":
            continue
        for s in derive_from_states(row, tables["states"].get("unit", [])):
            if s in order[:-1] and row.get("to") == order[order.index(s) + 1]:
                forward.setdefault(s, row)
    # TOOL-dSettledFork-1: the pick leaves out each unit an open row holds and each set aside. With none left,
    # the build waits on the row that holds a unit, its step and claims still read, or, every unit set aside
    # and no row holding the build, acts on the step after the units, the first read as `built`.
    held, build_held = derive_held_units(decisions, slug, {u["id"]: specs.get(u["id"], "") for u in units})
    mine = [u for u in units if not u["aside"]]
    free = [] if build_held else [u for u in mine if u["id"] not in held]
    waits = not free and (build_held or bool(held))
    least = min(free or mine or units, key=lambda u: order.index(u["step"])) if units else None
    if least and least["aside"] and not waits:
        least = dict(units[0], step="built")
    every_deployed = all(u["step"] == order[-1] for u in mine)
    if least and least["step"] in forward:
        pos["build_step"] = item_step.get(forward[least["step"]]["item"], NO_STEP)
    exit_item = steps[pos["build_step"]]["exit"] if pos["build_step"] in steps else None
    named = {}
    for m in moves:
        named.setdefault(m.get("item"), m.get("commit"))
    named = derive_carried_witnesses(repo, named, set(item_step))
    exits = {r["exit"]: r["state"] for r in data["step"]}
    unit_items = {row["item"]: row["to"] for row in forward.values()}

    def read_witness(tag):
        """`(held, inputs)` of one item: held None where neither this function nor `readers` reads it."""
        if tag in unit_items and least:
            sha = pass_of.get(least["id"])
            return order.index(least["step"]) >= order.index(unit_items[tag]), [sha] if sha else []
        if tag in exits:
            out = [m["commit"] for m in moves if m.get("from") == exits[tag] != m.get("to")]
            return bool(out), out[:1]
        if tag in named:
            return True, [named[tag]]
        return read_item_witness(repo, slug, tag, readers)

    nxt, item_claims, frontier = (None, [], [])
    if least and pos["build_step"] != NO_STEP:
        nxt, item_claims, frontier = derive_next_item([r for r in items if r.get("step") == pos["build_step"]],
                                                      read_witness, least["id"], head)
    if waits:
        nxt, frontier = None, []
    pos["next"], pos["frontier"] = nxt, frontier
    pos["claims"] += item_claims
    # the walked path's two reads (TOOL-dDeclaredLoop-28): each item of the step as the engine reads its
    # witness, and each tag a recorded move names that the composition at the pin lacks, with the states
    # the moves naming it left
    if least and pos["build_step"] != NO_STEP:
        for r in items:
            if r.get("step") == pos["build_step"]:
                held = read_witness(r.get("tag"))[0]
                pos["witnesses"][r.get("tag")] = "unread" if held is None else "held" if held else "unheld"
    for m in moves:
        if m.get("item") and m["item"] not in item_step:
            pos["undeclared"].setdefault(m["item"], [])
            if m.get("from") and m["from"] not in pos["undeclared"][m["item"]]:
                pos["undeclared"][m["item"]].append(m["from"])
    # the dependency gate (KICK-dKeptSession-7 S2, S6): each parent not landed read for its reach, then the
    # two keys at the landed revision in the build's slot, a refused read holding Build as `policy unread`
    # with one NOTE per key; a row holds where the table holds Build and the build's step is Build or later
    reaches = [(p, "landed" if handover["parents"].get(p) == "LANDED" else derive_parent_reach(repo, p))
               for p in parents]
    reaches = [(p, r) for p, r in reaches if r != "landed"]
    keys = dict.fromkeys(("deps.coordination", "deps.early-build"))
    if reaches:
        try:
            policy = read_policy_kit()[0]
        except LookupError as e:
            pos["notes"] += ["%s: NOTE · %s unread: %s" % (SAY, k, e) for k in keys]
        else:
            def resolve_key(key):
                """`key` at the landed revision in the build's slot, or None with one NOTE where refused."""
                try:
                    return policy.resolve(key, str(repo), build=slug).value
                except policy.Refusal as e:
                    pos["notes"].append("%s: NOTE · %s unread: %s" % (SAY, key, e))
                    return None
            # each key spelled at its own call, so the policy kit's reader coverage sees it read
            keys = {"deps.coordination": resolve_key("deps.coordination"),
                    "deps.early-build": resolve_key("deps.early-build")}
    at = steps.get(pos["build_step"], {}).get("order")
    gate = steps.get("step.build", {}).get("order")
    at_build = at is None or gate is None or at >= gate
    parents_open = []
    for p, reach in reaches:
        def read_confirmation(parent=p):
            """The cause `check_parent_interfaces` gives `parent`, a refused check adding its NOTE."""
            rc, line = check_parent_interfaces(repo, slug, parent)
            if rc == 2:
                pos["notes"].append("%s: NOTE · interfaces %s unread: %s" % (SAY, parent, line))
            return ("confirmed", "awaiting confirmed", "confirmation unread")[rc]
        cause, held = derive_dependency_hold(keys["deps.coordination"], keys["deps.early-build"], reach,
                                             read_confirmation)
        parents_open.append({"parent": p, "reach": reach, "cause": cause, "value": keys["deps.coordination"] or "unread",
                             "holds": held and at_build})
    pos["interrupts"] = derive_interrupts(text, handover, owed, decisions, parents_open, pos["claims"], now,
                                          remote_claim is None)
    pos["answer"], pos["reason"] = derive_answer(pos, tables["terminal"],
                                                 remote_claim is None or remote_claim["verdict"] == "fresh",
                                                 every_deployed and bool(mine), nxt, exit_item)


# ------------------------------------------------------------------------------------------ the output
def render_next_line(pos):
    """The `next:` shape `--plan` prints for a position (§4 "The `next:` line")."""
    ask = next((i["subject"] for i in pos["interrupts"] if i["kind"] == "ask"), None)
    owner = any(i["kind"] == "owner-decision" for i in pos["interrupts"])
    answer = pos["answer"]
    if answer == "act" and pos["next"]:
        unit = next(u for u in pos["units"] if u["id"] == pos["next"]["unit"])
        if unit["step"] in ("built", "tested") or unit["aside"]:   # set aside, it is never offered for building
            return NEXT_SHAPES["undecided-ask"].replace("<id>", ask) if ask else NEXT_SHAPES["everything-terminal"]
        if unit["state"] == "MISSING":
            return NEXT_SHAPES["missing-unit"].replace("<id>", unit["id"])
        if unit["state"] in ("READY", "DONE"):
            return NEXT_SHAPES["live-unit"].replace("<id>", unit["id"])
        m = re.fullmatch(r"DONE \((.+)\)", unit["state"])
        return NEXT_SHAPES["live-state"].replace("<id>", unit["id"]).replace("<state>", m.group(1) if m else unit["state"])
    if answer == "invalid-input" and pos["reason"] == NOTHING_GRADED:
        return NEXT_SHAPES["nothing-graded"]
    if answer == "terminal":
        return NEXT_SHAPES["everything-terminal"]
    if answer == "awaiting" and ask and not owner:
        return NEXT_SHAPES["undecided-ask"].replace("<id>", ask)
    return NEXT_SHAPES["other"].replace("<answer>", answer).replace("<reason>", pos["reason"])


def render_position_lines(pos):
    """The line output (§4 Line output)."""
    lines = ["position — %s · state %s · step %s · answer %s · %s" % (
        pos["slug"], pos["state"], pos["build_step"], pos["answer"], pos["reason"])]
    lines += ["unit — %s · %s%s" % (u["id"], u["step"], " · acceptance unarmed" if u.get("unarmed") else "")
              for u in pos["units"]]
    if pos["next"]:
        n = pos["next"]
        lines.append("next — %s · unit %s · actor %s · key %s" % (n["item"], n["unit"], n["actor"], n["key"]))
    lines.append("frontier — %s" % (" · ".join(f["item"] for f in pos["frontier"]) or "none"))
    lines += ["refusal — unarmed · %s" % r["unarmed"] if "unarmed" in r else
              "refusal — %s · %s · %s%s" % (r["item"], r["key"], r["reason"], " · rule %(rule)s · remedy %(remedy)s · "
                                            "actor %(actor)s" % r if r["actor"] else "") for r in pos["refusals"]]
    lines += ["interrupt — %s · %s" % (i["kind"], i["subject"]) for i in pos["interrupts"]]
    lines += pos.get("notes", [])   # KICK-dKeptSession-7 S6: a refused key or confirmation check
    lines += ["read — %s" % r for r in pos["read"]]
    lines += ["claim — %s · key %s · %s" % (c["name"], c["key"], c["verdict"]) for c in pos["claims"]]
    return lines


# ------------------------------------------------------------------------------------------ the fixture
def render_spec(uid, status):
    """A fixture spec the driver's M2 classifier grades READY."""
    return ("# %s — a unit\n\n**Status:** %s · rev-1 · 2026-01-01 · node a · Tier-2 · base abcdef12 · streams tooling\n\n"
            "## 1. Goal\ng\n## 2. Scope (IN)\n- S1 a thing\n## 3. Non-goals (OUT)\nn\n## 4. Design\nd\n"
            "## 5. Production-readiness checklist\nc\n## 6. Acceptance criteria\n- AC1 it works\n## 7. Gates\n"
            "the bar\n## 8. Open questions\nnone\n## 9. Revision log\n- rev-1\n## 10. Reuse audit\nr\n" % (uid, status))


def render_handover(units, ask=None, parents=None):
    """The hand-over text a fixture plants where the driver does not run."""
    lines = ["bound\t%d" % FX_BOUND] + ["unit\t%s\t%s" % u for u in units]
    lines += ["ask\t%s" % ask] if ask else []
    lines += ["parent\t%s\t%s" % p for p in (parents or {}).items()]
    return "\n".join(lines) + "\n"


def write_position_plant(top, case, root, policy=None):
    """The scratch repository `top/r` for `case`, with its bare remote `top/o.git` where it has one,
    and the clone `top/c` of that remote as the repository for `fresh-clone`, `offline-stale` and
    `clone-without-reflog`; `policy`, where given, the policy file a dependency plant commits in place of
    its `FX_DEPS_POLICY` text;
    `(repo, definition, handover)`."""
    repo = top / "r"
    repo.mkdir()
    ids = FX_IDS[:2] if case in ("typed-status", "bar-wait") or case.startswith("built-") else FX_IDS
    parented = case == "parent-unlanded" or case.startswith("deps-")
    extra = "parents: %s\n" % FX_PARENT if parented else ""
    rows = "".join("| [%s — u](spec/2026-01-01-spec-%s.md) | INPROGRESS | rev-1 | 2026-01-01 |\n" % (u, u) for u in ids)
    files = {".memory-tree.conf": 'MEMORY_ROOT=memory\nFAMILIES="tool:TOOL"\n',
             "memory/builds/%s/README.md" % FX_SLUG:
                 "---\nslug: %s\nnode: a\nopened: 2026-01-01\nstreams: tooling\nroster: TOOL\nids: %s\n%s---\n\n# %s\n\n"
                 "<!-- gen:build-index -->\n**Build status:** OPEN · %d unit(s)\n\n<!-- gen:build-units -->\n"
                 "| Unit | Status | Rev | Last change |\n|---|---|---|---|\n%s<!-- /gen:build-units -->\n"
                 "<!-- /gen:build-index -->\n" % (FX_SLUG, " ".join(ids), extra, FX_SLUG, len(ids), rows)}
    for n, uid in enumerate(ids):
        status = "CLOSED" if case == "typed-status" and n == 1 else "INPROGRESS"
        files["memory/builds/%s/spec/2026-01-01-spec-%s.md" % (FX_SLUG, uid)] = render_spec(uid, status)
    if parented:
        files["memory/builds/tPar/README.md"] = "---\nslug: tPar\nnode: a\nopened: 2026-01-01\nstreams: tooling\n---\n# tPar\n"
    if case.startswith("deps-"):   # KICK-dKeptSession-7: the parent's one spec, its interfaces' listing
        files[FX_PARENT_SPEC] = render_spec("TOOL-%s-1" % FX_PARENT, "INPROGRESS")
        text = FX_DEPS_POLICY[case] if policy is None else policy
        if text:
            files[".governance/policy.toml"] = text
    if case in FX_DRIVER:
        for name in (".unattended.conf", ".memory-tree.conf"):
            if not (root / name).is_file():
                raise LookupError("the driver plant copies %s from %s, which holds none" % (name, root.as_posix()))
            shutil.copyfile(root / name, repo / name)
        files.pop(".memory-tree.conf")
    if case.startswith(("mail-", "deps-")):   # KICK-dKeptSession-10: the two lines the transition plants append, RUN_CLAIMS on
        with open(repo / ".unattended.conf", "a", encoding="utf-8", newline="\n") as fh:
            fh.write('\nSPEC_TOKENS_CLI=""\nRUN_CLAIMS="on"\n')
    if case in FX_MAIL_READS:   # in the fixture commit, pushed as main, since `resolve` reads the landed revision
        files[".governance/policy.toml"] = '[mailbox]\nreads = "%s"\n' % FX_MAIL_READS[case]
    if case == "park-policy":
        files[".governance/policy.toml"] = '[run]\non-owner-question = "park-item"\n'
    run_fixture_git(repo, "init", "-q", "--template=", "-b", "main")
    write_fixture_files(repo, files)
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-q", "-m", "fixture")
    remote = None if case == "no-remote" else top / "o.git"
    if remote:
        run_fixture_git(top, "init", "-q", "--bare", "--template=", str(remote))
        run_fixture_git(repo, "remote", "add", "origin", str(remote))
    fx = run_fixture_git(repo, "remote")   # the fixture remote's name read back from git, never spelled

    def write_pass(uid, record=True):
        """One pass commit for `uid` and, where `record`, the acceptance record naming it; the pass
        commit's sha."""
        write_fixture_files(repo, {"work/%s.txt" % uid: uid + "\n"})
        run_fixture_git(repo, "add", "-A")
        run_fixture_git(repo, "commit", "-q", "-m", "feat: %s\n\nPass: %s" % (uid, uid))
        sha = run_fixture_git(repo, "rev-parse", "HEAD")
        if not record:
            return sha
        read_memory_tree("build_records.py")
        from build_records import write_acceptance
        write_acceptance(repo, FX_SLUG, uid, sha, "stand-in", [("true", 0, "0" * 12)], today="2026-01-01")
        run_fixture_git(repo, "add", "-A")
        run_fixture_git(repo, "commit", "-q", "-m", "records: %s acceptance\n\nPass: none" % uid)
        return sha

    def write_move(src, to, item):
        """One recorded move, a commit carrying its `Gov-Transition` trailer."""
        head = run_fixture_git(repo, "rev-parse", "HEAD")
        run_fixture_git(repo, "commit", "-q", "--allow-empty", "-m", "move\n\nGov-Transition: %s -> %s · build=%s · item=%s · sha=%s" % (
            src, to, FX_SLUG, item, head[:8]))

    run_facts = "# %s run\n\n## Run facts\nphase: BUILDING\nbase: %s\nwitness: %s\nmode: slug\n" % (
        FX_SLUG, "0" * 40, "0" * 40)
    if case in ("steps", "plan-line", "status-line"):
        write_pass(FX_IDS[0])
        tip = run_fixture_git(repo, "rev-parse", "HEAD")
        run_facts += "gates-run: bar-1 %s\n" % tip[:8]
        run_fixture_git(repo, "push", "-q", fx, "main")
        write_pass(FX_IDS[1])
    elif case == "bar-wait":
        for uid in ids:
            write_pass(uid)
    elif case.startswith("built-"):
        unattributed = run_fixture_git(repo, "rev-parse", "HEAD")  # the `fixture` commit names no unit
        if case == "built-unarmed":   # TOOL-dDeclaredLoop-67 S50: B tested, ahead of A, so A is the least advanced
            run_fixture_git(repo, "push", "-q", fx, "main")
            write_pass(FX_IDS[1])
            run_facts += "gates-run: bar-1 %s\n" % run_fixture_git(repo, "rev-parse", "HEAD")[:8]
        write_pass(FX_IDS[0], record=False)
        if case == "built-unheld":
            read_memory_tree("build_records.py")
            from build_records import write_acceptance
            write_acceptance(repo, FX_SLUG, FX_IDS[0], unattributed, "stand-in", [("true", 0, "0" * 12)],
                             today="2026-01-01")
    elif case in ("idempotent", "frontier-chain", "frontier-none"):
        write_move("building", "building", FX_A)
    elif case == "terminal":
        write_move("deploying", "landed", "item.deploy.close")
    elif case == "bad-transition":
        write_move("planning", "landed", "item.plan.input")
    if case == "owner-decision":
        run_facts += "\n## Parked\n\n%s\n" % FX_DECISION
    write_fixture_files(repo, {"memory/builds/%s/RUN.md" % FX_SLUG: run_facts})
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-q", "-m", "run state")
    if remote and case not in ("steps", "plan-line", "status-line", "built-unarmed"):
        run_fixture_git(repo, "push", "-q", fx, "main")
    if remote:
        run_fixture_git(repo, "remote", "set-head", fx, "main")
    if case.startswith("mail-"):   # each message one parentless commit on its own ref of the remote
        from placement import write_fixture_gov_ref   # the plants alone write a ref, so no engine call loads it
        for ref, *mail in FX_MAIL.get(case, FX_OPEN_MAIL):
            write_fixture_gov_ref(repo, ref, render_fixture_mail(*mail), remote=fx)
    if case in ("stale-remote", "quiet-remote", "failed-fetch", "fetch-other-branch", "scp-remote", "ssh-userinfo-remote",
                "url-forms"):  # the tracking tip kept, its one reflog entry dated 2000-01-01, past any bound
        tip = run_fixture_git(repo, "rev-parse", "refs/remotes/%s/main" % fx)
        run_fixture_git(repo, "update-ref", "-d", "refs/remotes/%s/main" % fx)
        rc, out = read_git(repo, "update-ref", "--create-reflog", "-m", "aged", "refs/remotes/%s/main" % fx, tip,
                           env=read_clean_env(GIT_COMMITTER_NAME="fx", GIT_COMMITTER_EMAIL="fx@example.invalid",
                                              GIT_COMMITTER_DATE="946684800 +0000"))
        if rc:
            raise subprocess.CalledProcessError(rc, "git update-ref", out)
    if case == "quiet-remote":  # a fetch from a linked worktree, which moves nothing and writes its own FETCH_HEAD
        run_fixture_git(repo, "worktree", "add", "-q", "--detach", str(top / "w"))
        run_fixture_git(top / "w", "fetch", "-q", fx)
    if case == "failed-fetch":  # a fetch from a path that does not exist, which leaves FETCH_HEAD at 0 bytes
        run_fixture_git(repo, "remote", "set-url", fx, str(top / "gone.git"))
        rc, out = read_git(repo, "fetch", "-q", fx)
        if rc == 0:
            raise subprocess.CalledProcessError(rc, "git fetch from a path that does not exist exited 0", out)
    if case == "fetch-other-branch":  # TOOL-dDeclaredLoop-75 S12: a FETCH_HEAD holding another branch's line alone
        run_fixture_git(repo, "push", "-q", fx, "HEAD:refs/heads/other")
        run_fixture_git(repo, "fetch", "-q", fx, "other")
    if case in ("scp-remote", "ssh-userinfo-remote"):  # TOOL-dDeclaredLoop-77 S2: a user-part URL fetched over a shim
        shim = top / "ssh-shim.sh"  # sh strips a Windows path's backslashes, so both paths reach it as_posix
        write_fixture_files(top, {shim.name: "exec git-upload-pack '%s'\n" % remote.as_posix()})
        url = "git@example.com:up.git" if case == "scp-remote" else "ssh://user@example.com/up.git"
        run_fixture_git(repo, "remote", "set-url", fx, url)
        rc, out = read_git(repo, "fetch", "-q", fx, env=read_clean_env(GIT_SSH_COMMAND="sh '%s'" % shim.as_posix()))
        if rc:
            raise subprocess.CalledProcessError(rc, "git fetch over the ssh shim", out)
    if case == "url-forms":  # TOOL-dDeclaredLoop-77 S4: a URL carrying a password, its fetch failing at connect
        run_fixture_git(repo, "remote", "set-url", fx, "https://u:SECRET@127.0.0.1:9/r.git")
        # TOOL-dDeclaredLoop-86 S9: no credential helper runs and nothing prompts, so no store entry is written
        rc, out = read_git(repo, "-c", "credential.helper=", "fetch", "-q", fx,
                           env=read_clean_env(GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never"))
        if rc == 0:
            raise subprocess.CalledProcessError(rc, "git fetch from port 9 exited 0", out)
    if case in ("fresh-clone", "offline-stale", "clone-without-reflog"):  # the engine reads the clone, whose remote's HEAD names main
        run_fixture_git(remote, "symbolic-ref", "HEAD", "refs/heads/main")
        # TOOL-dDeclaredLoop-75 S34: a clone that writes no reflog, so no time is read
        unlogged = ["-c", "core.logAllRefUpdates=false"] if case == "clone-without-reflog" else []
        run_fixture_git(top, "clone", "-q", "--template=", *unlogged, str(remote), str(top / "c"))
        repo = top / "c"
    if case == "offline-stale":  # a fetch that moves nothing, its FETCH_HEAD dated back by twice the bound
        run_fixture_git(repo, "fetch", "-q", fx)
        aged = datetime.datetime.now().timestamp() - 2 * FX_BOUND
        os.utime(repo / ".git" / "FETCH_HEAD", (aged, aged))
    definition = None
    data = copy.deepcopy(read_definition(KIT)[0])
    if case in ("idempotent", "frontier-chain", "frontier-none"):
        data["transition"].append({"level": "build", "from": ["building"], "item": FX_A,
                                   "outcome": "pinned", "to": "building", "witness": "the fixture's move"})
    if case == "deadlock":
        next(r for r in data["item"] if r.get("tag") == FX_A)["needs"] = [FX_D]
    if case in ("frontier-parallel", "frontier-launch"):
        next(r for r in data["item"] if r.get("tag") == FX_B)["needs"] = []
    if case == "witness-armed":
        data["stand-in"] = [r for r in data["stand-in"] if r.get("item") != FX_ARMED]
    if case == "frontier-launch":
        next(r for r in data["item"] if r.get("tag") == FX_A).update(copy.deepcopy(FX_LAUNCH))
    if case == "frontier-none":
        # The step's unit-forward item stays, so the build's step is still step.build, its need unmet.
        data["item"] = [r for r in data["item"] if r.get("step") != "step.build" or r.get("tag") in (FX_A, FX_UNIT)]
        next(r for r in data["item"] if r.get("tag") == FX_UNIT)["needs"] = [FX_D]
    if case == "built-armed":
        next(r for r in data["computed-witness"] if r["name"] == "acceptance")["writer"] = "executor:build.acceptance"
    if case not in ("plan-line", "status-line"):
        definition = data
    words = {"typed-status": ["READY", "DONE"]}.get(case, ["READY"] * len(ids))
    handover = render_handover(list(zip(ids, words)), parents={FX_PARENT: "RUNNING"} if parented else None)
    return repo, definition, handover


def run_driver(repo, *argv, env=None):
    """`(output, exit)` of the unattended driver for `argv` in `repo`, with no hand-over inherited and `env`, where
    given, set over this process's environment."""
    driver = resolve_kit_dir("unattended", "unattended.sh", KIT) / "unattended.sh"
    bash = resolve_bash(driver)
    if bash is None:
        raise LookupError("no bash can run %s" % driver.as_posix())
    env = {**{k: v for k, v in os.environ.items() if k not in (HANDOVER, "GOV_DEFAULT_BRANCH")}, **(env or {})}
    p = subprocess.run([bash, str(driver), *argv], cwd=str(repo), capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env=env, timeout=900)
    return p.stdout + p.stderr, p.returncode


def derive_plant_position(repo, definition, handover, readers=None):
    """`derive_position` over a plant, its hand-over set in this process for the one call."""
    before = os.environ.get(HANDOVER)
    os.environ[HANDOVER] = handover or ""
    try:
        return derive_position(repo, FX_SLUG, definition, readers)
    finally:
        if before is None:
            os.environ.pop(HANDOVER, None)
        else:
            os.environ[HANDOVER] = before


def check_plan_line(repo):
    """The `plan-line` case's misses: the driver's `next:` line against `render_next_line`, in the
    `steps` state, beside an undecided ask, and once every unit is deployed beside it."""
    misses = []
    readme = repo / ("memory/builds/%s/README.md" % FX_SLUG)

    def check_state(label, want):
        out = run_driver(repo, "--plan", FX_SLUG)[0]
        line = next((ln[len("next: "):] for ln in out.splitlines() if ln.startswith("next: ")), None)
        mine = render_next_line(derive_plant_position(repo, None, ""))
        print("%s: fixture · plan-line %s · driver %r · engine %r" % (SAY, label, line, mine))
        if line != mine or not mine.startswith(want):
            misses.append("%s: driver %r, engine %r, owed %r" % (label, line, mine, want))

    check_state("steps", "%s (READY - build it)" % FX_IDS[2])
    text = readme.read_text(encoding="utf-8").replace("slug: %s\n" % FX_SLUG, "slug: %s\nasks: %s\n" % (FX_SLUG, FX_ASK), 1)
    write_fixture_files(repo, {readme.relative_to(repo).as_posix(): text})
    run_fixture_git(repo, "commit", "-q", "-am", "an undecided ask")
    check_state("ask beside READY", "%s (READY - build it)" % FX_IDS[2])
    write_fixture_files(repo, {"work/%s.txt" % FX_IDS[2]: "w\n"})
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-q", "-m", "feat: 3\n\nPass: %s" % FX_IDS[2])
    sha = run_fixture_git(repo, "rev-parse", "HEAD")
    read_memory_tree("build_records.py")
    from build_records import write_acceptance
    write_acceptance(repo, FX_SLUG, FX_IDS[2], sha, "stand-in", [("true", 0, "0" * 12)], today="2026-01-01")
    run_path = repo / ("memory/builds/%s/RUN.md" % FX_SLUG)
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-q", "-m", "records\n\nPass: none")
    tip = run_fixture_git(repo, "rev-parse", "HEAD")
    text = re.sub(r"gates-run: .*", "gates-run: bar-2 %s" % tip[:8], run_path.read_text(encoding="utf-8"))
    write_fixture_files(repo, {run_path.relative_to(repo).as_posix(): text})
    run_fixture_git(repo, "commit", "-q", "-am", "the bar's fact")
    run_fixture_git(repo, "push", "-q", run_fixture_git(repo, "remote"), "main")
    check_state("every unit deployed beside the ask", "%s (UNDECIDED" % FX_ASK)
    return misses


def run_refusal_plant(case, repo, definition, handover):
    """The misses of the four driver frontier plants: `--refused` on A at the key the frontier gives
    it, typed for `refusal-typed`, or with a malformed key and an undeclared tag, then `--plan` for
    `plan-frontier`."""
    run_path = repo / ("memory/builds/%s/RUN.md" % FX_SLUG)
    before = run_path.read_bytes()
    key = next(f["key"] for f in derive_plant_position(repo, definition, handover)["frontier"] if f["item"] == FX_A)
    misses = []
    if case == "frontier-bad-key":
        for label, tag, k in (("a malformed key", FX_A, "%s@%s" % (FX_A, FX_IDS[0])),
                              ("an undeclared tag", "item.build.nowhere", "item.build.nowhere@%s#%s" % (FX_IDS[0], "0" * 8))):
            out, rc = run_driver(repo, "--refused", FX_SLUG, "--item", tag, "--key", k, "--reason", "probe")
            print("%s: fixture · %s · %s · exit %d · %s" % (SAY, case, label, rc, out.strip().splitlines()[-1:]))
            if rc != 1 or "UNATTENDED check 48 FAILED" not in out:
                misses.append("%s: exit %d, %r" % (label, rc, out.strip()[-300:]))
        if run_path.read_bytes() != before:
            misses.append("a refused --refused moved the run-state file's bytes")
        return misses
    typed = FX_TYPED if case == "refusal-typed" else {}
    out, rc = run_driver(repo, "--refused", FX_SLUG, "--item", FX_A, "--key", key, "--reason", "probe",
                         *[x for k, v in typed.items() for x in ("--" + k, v)])
    print(out.rstrip())
    row = re.compile(r"\S+ refusal · item %s · step %s · reason probe%s" % (
        re.escape(FX_A), re.escape(key), re.escape("".join(" · %s %s" % kv for kv in typed.items()))))
    text = run_path.read_text(encoding="utf-8")
    rows = [ln for ln in text.splitlines() if row.fullmatch(ln)]
    for ln in rows:
        print("%s: fixture · %s · row %s" % (SAY, case, ln))
    added = len([ln for ln in text.splitlines() if ln.strip()]) - len([ln for ln in before.decode("utf-8").splitlines() if ln.strip()])
    if rc != 0 or len(rows) != 1 or added != 1:
        misses.append("--refused exit %d, %d matching row(s), %d line(s) added: %r" % (rc, len(rows), added, out.strip()[-300:]))
    if case == "plan-frontier":
        lines = run_driver(repo, "--plan", FX_SLUG)[0].splitlines()
        at = next((i for i, ln in enumerate(lines) if ln.startswith("next: ")), None)
        after = lines[at + 1] if at is not None and at + 1 < len(lines) else None
        print("%s: fixture · %s · after next: %r" % (SAY, case, after))
        if after != "frontier: %s" % FX_A:
            misses.append("the line after next: is %r" % after)
    return misses


def check_plant(case, pos, rc, repo):
    """The misses of `case` against the position it derived."""
    steps = [u["step"] for u in pos["units"]]
    claims = {c["name"]: c for c in pos["claims"]}
    kinds = {i["kind"]: i["subject"] for i in pos["interrupts"]}
    tags = [f["item"] for f in pos["frontier"]]
    lines = render_position_lines(pos)
    tracking = "read — refs/remotes/%s/main@" % run_fixture_git(repo, "remote")
    ref_line = next((ln for ln in lines if ln.startswith(tracking)), "")
    want = {"built-unarmed": lambda: "unit — %s · built · acceptance unarmed" % FX_IDS[0] in lines
            and "unit — %s · tested" % FX_IDS[1] in lines,
            "built-unheld": lambda: "unit — %s · designed" % FX_IDS[0] in lines,
            "built-armed": lambda: "unit — %s · designed" % FX_IDS[0] in lines,
"frontier-chain": lambda: tags == [FX_B],
            "frontier-parallel": lambda: tags == [FX_A, FX_B],
            "frontier-launch": lambda: tags == [FX_A, FX_B] and pos["next"] == pos["frontier"][0]
            and {k: pos["next"].get(k) for k in FX_LAUNCH} == FX_LAUNCH
            and not any(k in pos["frontier"][1] for k in FX_LAUNCH),
            "frontier-none": lambda: pos["build_step"] == "step.build" and tags == [],
            "frontier-refused": lambda: FX_A in tags and [(r.get("item"), r.get("reason")) for r in pos["refusals"]]
            == [(FX_A, "probe")] and pos["refusals"][0]["key"] == next(f["key"] for f in pos["frontier"] if f["item"] == FX_A),
            "refusal-typed": lambda: [{k: r.get(k) for k in ("item", "reason", *FX_TYPED)} for r in pos["refusals"]]
            == [{"item": FX_A, "reason": "probe", **FX_TYPED}] and any(
                ln.startswith("refusal — %s · " % FX_A) and ln.endswith(
                    " · probe · rule %(rule)s · remedy %(remedy)s · actor %(actor)s" % FX_TYPED) for ln in lines),
            "steps": lambda: steps == ["deployed", "built", "designed"] and pos["answer"] == "act"
            and pos["build_step"] == "step.build" and any(r.startswith("memory/") for r in pos["read"])
            and any(c["name"].startswith("remote tip") and c["key"].startswith("k1:") and c["verdict"] == "fresh"
                    for c in pos["claims"]),
            "typed-status": lambda: steps[1] == "designed",
            "idempotent": lambda: pos["next"] and pos["next"]["item"] == "item.build.unit-lease"
            and any(n.startswith("item.build.base@") and c["verdict"] == "fresh" for n, c in claims.items()),
            "owner-decision": lambda: pos["answer"] == "act" and pos["next"]
            and "interrupt — owner-decision · decision · item which-way · answer %s" % FX_TAG in lines,
            "parent-unlanded": lambda: pos["answer"] == "blocked" and "tPar" in pos["reason"],
            "terminal": lambda: pos["answer"] == "terminal",
            "stale-remote": lambda: pos["answer"] == "stale-remote" and ref_line.endswith(" · from reflog"),
            "fresh-clone": lambda: pos["answer"] != "stale-remote" and ref_line.endswith(" · from clone"),
            "quiet-remote": lambda: pos["answer"] != "stale-remote" and ref_line.endswith(" · from FETCH_HEAD"),
            "offline-stale": lambda: pos["answer"] == "stale-remote" and ref_line.endswith(" · from FETCH_HEAD"),
            "failed-fetch": lambda: pos["answer"] == "stale-remote" and "read — FETCH_HEAD · skipped — empty" in lines
            and ref_line.endswith(" · from reflog"),
            "fetch-other-branch": lambda: pos["answer"] == "stale-remote"
            and "read — FETCH_HEAD · skipped — no line for main of origin" in lines and ref_line.endswith(" · from reflog"),
            "clone-without-reflog": lambda: pos["answer"] == "stale-remote"
            and ref_line.endswith(" · fetched never · core.logAllRefUpdates=false"),
            "scp-remote": lambda: pos["answer"] != "stale-remote" and ref_line.endswith(" · from FETCH_HEAD")
            and not any("skipped —" in ln for ln in lines),
            "ssh-userinfo-remote": lambda: pos["answer"] != "stale-remote" and ref_line.endswith(" · from FETCH_HEAD")
            and not any("skipped —" in ln for ln in lines),
            "url-forms": lambda: pos["answer"] == "stale-remote" and "read — FETCH_HEAD · skipped — empty" in lines
            and not any("SECRET" in ln for ln in lines + [render_next_line(pos), json.dumps(pos)]),
            "no-remote": lambda: pos["answer"] == "act" and "interrupt — remote · none" in lines
            and not any("remote tip" in ln for ln in lines),
            "bad-transition": lambda: pos["answer"] == "invalid-input" and rc == 2,
            "witness-armed": lambda: rc == 0 and pos["witnesses"].get(FX_ARMED) == "held"
            and any(n.startswith(FX_ARMED + "@") for n in claims),
            "witness-armed-stand-in": lambda: pos["answer"] == "invalid-input" and rc == 2 and FX_ARMED in pos["reason"]
            and "[[stand-in]] row, owner dScopedBuild" in pos["reason"],
            "deadlock": lambda: pos["answer"] == "stuck" and "item.build.exit" in pos["reason"],
            "bar-wait": lambda: pos["answer"] == "act" and pos["build_step"] == "step.test"
            and render_next_line(pos) == NEXT_SHAPES["everything-terminal"]}
    misses = [] if want[case]() else ["the position was %s" % json.dumps(pos)[:600]]
    if case == "failed-fetch":  # TOOL-dDeclaredLoop-74 AC3: a `main` line fetched from a second URL is skipped
        top = repo.parent
        why = check_fetch_head("%s\t\tbranch 'main' of %s" % ("0" * 40, (top / "up2").as_posix()), "origin", "main",
                               derive_fetch_url((top / "o.git").as_posix()))
        print("%s: fixture · %s · another url reads %s" % (SAY, case, why or "kept"))
        if why != "no line for main of origin":
            misses.append("a main line fetched from a second url read %r" % (why or "kept"))
    if case == "url-forms":  # TOOL-dDeclaredLoop-77 S3: each pair as tabled
        for configured, written, owed in FX_URL_FORMS:
            got = "equal" if derive_fetch_url(configured) == derive_fetch_url(written) else "unequal"
            print("%s: fixture · %s · %s against %s · %s" % (SAY, case, configured, written, got))
            if got != owed:
                misses.append("%s against %s read %s, owed %s" % (configured, written, got, owed))
    if case == "idempotent":
        k1 = derive_instance_key("item.build.base", FX_IDS[0], ["a" * 40])
        k2 = derive_instance_key("item.build.base", FX_IDS[0], ["b" * 40])
        print("%s: fixture · key %s · one input moved %s" % (SAY, k1, k2))
        if k1.split("#")[1] == k2.split("#")[1]:
            misses.append("an input SHA left the key unchanged")
    if case == "built-unarmed":
        # TOOL-dDeclaredLoop-67 AC10 (S50): --json names the unarmed half, and the driver's --status reads the
        # unarmed built unit's step past its tag, so A, the least advanced, is its next unit
        p = subprocess.run([sys.executable, str(pathlib.Path(__file__).absolute()), FX_SLUG, "--json"], cwd=str(repo),
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env={k: v for k, v in os.environ.items() if k != HANDOVER})
        try:
            armed = {u["id"]: u.get("acceptance_armed") for u in json.loads(p.stdout)["units"]}
        except (ValueError, KeyError, TypeError):
            armed = {}
        print("%s: fixture · %s · --json acceptance_armed %s" % (SAY, case, armed))
        if armed.get(FX_IDS[0]) is not False or armed.get(FX_IDS[1]) is not True:
            misses.append("--json read acceptance_armed %s, owed false for %s and true for %s: %s" % (
                armed, FX_IDS[0], FX_IDS[1], (p.stdout + p.stderr)[-300:]))
        out = run_driver(repo, "--status", FX_SLUG)[0]
        line = next((ln for ln in out.splitlines() if ln.startswith("unattended: %s · phase " % FX_SLUG)), None)
        print("%s: fixture · %s · driver %r" % (SAY, case, line))
        if not line or " · next %s" % FX_IDS[0] not in line:
            misses.append("the driver's --status line was %r, owed next %s" % (line, FX_IDS[0]))
    return misses


def check_url_forms_rows(top, repo, definition, handover):
    """The misses of the `url-forms` plant's two later readings (TOOL-dDeclaredLoop-82): `FETCH_HEAD`
    written as one line for main of another URL and read with no fetch, owed `stale-remote`, the skip
    entry naming the remote and no `SECRET` on any line or in the JSON (S3); then the git-written row,
    a fetch over git's dumb HTTP protocol from `http.server` on 127.0.0.1 with a user part in the URL
    and every credential helper cleared, `derive_fetch_url` of the configured URL owed equal to the
    URL git wrote (S23). It runs last, so its `FETCH_HEAD` is no earlier reading's."""
    import contextlib
    import functools
    import http.server
    import io
    import threading
    misses = []
    sha = run_fixture_git(repo, "rev-parse", "main")
    write_fixture_files(repo, {".git/FETCH_HEAD": "%s\t\tbranch 'main' of https://other.example/r\n" % sha})
    pos = derive_plant_position(repo, definition, handover)
    lines = render_position_lines(pos)
    for line in lines:
        print(line)
    skip = "read — FETCH_HEAD · skipped — no line for main of origin"
    if pos["answer"] != "stale-remote" or skip not in lines or any(
            "SECRET" in s for s in lines + [render_next_line(pos), json.dumps(pos)]):
        misses.append("the FETCH_HEAD naming another URL read %s" % json.dumps(pos)[:600])
    run_fixture_git(top / "o.git", "update-server-info")
    server = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(top)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        configured = "http://user:tok@127.0.0.1:%d/o.git" % server.server_address[1]
        run_fixture_git(repo, "remote", "add", "web", configured)
        with contextlib.redirect_stderr(io.StringIO()):   # the handler's request log
            rc, out = read_git(repo, "-c", "credential.helper=", "fetch", "-q", "web",
                               env=read_clean_env(GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never", NO_PROXY="127.0.0.1"))
    finally:
        server.shutdown()
        server.server_close()
    head = (repo / ".git" / "FETCH_HEAD").read_text(encoding="utf-8").splitlines()
    written = head[0].split(" of ", 1)[1] if rc == 0 and head and " of " in head[0] else None
    got = "equal" if derive_fetch_url(configured) == written else "unequal"
    print("%s: fixture · url-forms · git-written · %s against %s · %s" % (
        SAY, derive_fetch_url(configured), written, got))
    if got != "equal" or "user:tok@" not in configured:
        misses.append("the git-written row read %s: fetch exit %d %s" % (got, rc, out[-300:]))
    return misses


def check_mail_plant(case, repo, definition, handover):
    """The misses of a mail plant (KICK-dKeptSession-10): `read_mail_interrupts` over its repository, its
    lines printed, against what `case` owes; for `mail-unarmed` with `loop_lib.resolve_kit_dir` rebound for
    the call to the real locator over an empty scratch directory, the name `read_mail_rows` imports inside
    its function, then restored; for `mail-open` the plain engine call too, owed its one unarmed line; for
    `mail-forged` a `local` read after the fetching one, both owed `mail-open`'s two lines alone."""
    import loop_lib
    real = loop_lib.resolve_kit_dir
    empty = repo / ".git" / "fx-empty"   # inside the git dir, so the scratch's removal takes it too

    def resolve_empty_kit(home, anchor, here):   # the driver's locator over an empty scratch directory
        return real(home, anchor, empty if (home, anchor) == ("unattended", "unattended.sh") else here)
    if case == "mail-unarmed":
        empty.mkdir()
        loop_lib.resolve_kit_dir = resolve_empty_kit
    try:
        lines = read_mail_interrupts(repo, FX_SLUG)
    finally:
        loop_lib.resolve_kit_dir = real
    for line in lines:
        print(line)
    if case == "mail-forged":   # KICK-dKeptSession-79 S1: the fetching read, then the cache's, each mail-open's two
        cached = read_mail_interrupts(repo, FX_SLUG, local=True)
        for line in cached:
            print(line)
        return [] if lines == FX_OPEN_LINES and cached == FX_OPEN_LINES else [
            "--mail-interrupts printed %r fetching and %r local, owed mail-open's two lines each" % (lines, cached)]
    refused = "interrupt — mailbox · mailbox.reads refused, read as every-item: "
    held = {"mail-open": lambda: lines == FX_OPEN_LINES,
            "mail-transitions-only": lambda: lines == ["interrupt — mailbox · read at transitions (mailbox.reads: "
                                                       "transitions-only)"],
            "mail-amendments": lambda: lines == ["interrupt — mailbox · e5f6a1b2c3d4 changed from %s" % FX_SENDER,
                                                 "interrupt — mailbox · 1 intake held to the next transition "
                                                 "(mailbox.reads: every-item-amendments-at-transitions)"],
            "mail-unarmed": lambda: len(lines) == 1 and lines[0].startswith("interrupt — mailbox · unarmed · ")
            and "no unattended kit" in lines[0],
            "mail-refused": lambda: len(lines) == 3 and lines[0].startswith(refused) and "mailbox.reads" in lines[0][
                len(refused):] and lines[1:] == FX_OPEN_LINES}[case]()
    misses = [] if held else ["--mail-interrupts printed %r" % lines]
    if case == "mail-open":
        every = render_position_lines(derive_plant_position(repo, definition, handover))
        plain = [ln for ln in every if ln.startswith("interrupt — mailbox")]
        ids = [m[2] for m in FX_OPEN_MAIL if any(m[2] in ln for ln in every)]
        print("%s: fixture · %s · plain call %s · ids %s" % (SAY, case, " / ".join(plain) or "no mailbox line",
                                                             " ".join(ids) or "none"))
        if plain != ["interrupt — mailbox · unarmed"] or ids:
            misses.append("the plain call printed %r and the ids %r, owed its one unarmed line and none" % (plain, ids))
    return misses


def run_parked_plant(case, repo, definition, handover):
    """The misses of a `FX_PARKED` plant (TOOL-aAnsweredPark-1): per variant, the working copy of the run-state
    file rewritten, its records written one at a time by the memory-tree kit's door, each changed where it
    carries a change, and staged unless `untracked`, one position derived, and the records removed. Each record
    is asserted read under its tag where the word is `read`, else unread, and each staged one present, refused
    by exactly one of the build and malformed filters under `refused` and by neither under `read`, so no
    variant holds by finding nothing (TOOL-aAnsweredPark-5). A variant's mapping (TOOL-dSettledFork-1) changes
    the status word of the specs it names for that variant alone, and owes the next item and the `pick` NOTEs."""
    read_memory_tree("build_records.py")
    from adapt import read_newest_dispositions
    from build_records import read_disposition, read_records, write_disposition
    run_path = repo / ("memory/builds/%s/RUN.md" % FX_SLUG)
    base, misses = run_path.read_text(encoding="utf-8"), []
    step_of = {r.get("tag"): r.get("step") for r in definition["item"]}
    for variant, phase, hold, rows, records, kept, answer, tags, *more in FX_PARKED[case]:
        owed = more[0] if more else {}
        specs = {}
        for uid, status in owed.get("spec", {}).items():
            rel = "memory/builds/%s/spec/2026-01-01-spec-%s.md" % (FX_SLUG, uid)
            specs[rel] = (repo / rel).read_text(encoding="utf-8")
            write_fixture_files(repo, {rel: render_spec(uid, status)})
        text = base.replace("phase: BUILDING\n", "phase: %s\n" % phase if phase else "", 1) + hold
        if ("\nphase:" in text) != bool(phase):
            misses.append("%s planted the phase %r and its run-state file disagrees" % (variant, phase))
        write_fixture_files(repo, {run_path.relative_to(repo).as_posix(): text + "".join(
            ["\n## Parked\n\n"] + [r + "\n" for r in rows])})
        paths = []
        for tag, word, reason, *change in records:
            path = write_disposition(repo, FX_SLUG, FX_IDS[0], tag, word, "terminal", reason, today="2026-01-01")
            for old, new in change:
                body = (repo / path).read_text(encoding="utf-8")
                if old not in path and old not in body:
                    misses.append("%s: %r is in neither the path nor the text of %s" % (variant, old, path))
                (repo / path).unlink()
                path = path.replace(old, new, 1)
                write_fixture_files(repo, {path: body.replace(old, new, 1)})
            paths.append(path)
        if kept != "untracked" and paths:
            run_fixture_git(repo, "add", "--", *paths)
        newest = read_newest_dispositions(repo, FX_SLUG)
        pos = derive_plant_position(repo, definition, handover)
        lines = render_position_lines(pos)
        got = [i["subject"].split(" · answer ")[-1] for i in pos["interrupts"] if i["kind"] == "owner-decision"]
        nxt = pos["next"] and (step_of.get(pos["next"]["item"]), pos["next"]["unit"])
        print("%s: fixture · %s · %s · %s · %s · next %s" % (SAY, case, variant, pos["answer"], " ".join(got) or "none",
                                                             "%s %s" % nxt if nxt else "none"))
        if (pos["answer"], got) != (answer, tags):
            misses.append("%s answered %s with %r, owed %s with %r" % (variant, pos["answer"], got, answer, tags))
        if nxt != owed.get("next", nxt) or (answer == "act" and not nxt) or bool(pos["frontier"]) != bool(nxt):
            misses.append("%s named the next item %r, owed %r" % (variant, nxt, owed.get("next", "one where it acts")))
        # TOOL-dSettledFork-2: the verb lists the tags this variant owes open, a hold's subject being no row
        rowed, (said, rc) = [t for t in tags if t.startswith("item.parked.")], render_open_decisions(repo, FX_SLUG)
        if (rc, said[-1], [ln.split(" · answer ")[-1] for ln in said[:-1]]) != (
                0, "loop: open decisions · %d" % len(rowed), rowed):
            misses.append("%s: --open-decisions exit %d printed %r, owed %r" % (variant, rc, said, rowed))
        notes = ["%s: NOTE · pick · %s · go left · answer %s" % (SAY, i, "") for i in owed.get("picks", [])]
        mine = [ln for ln in lines if ln.startswith("%s: NOTE · pick · " % SAY)]
        if len(mine) != len(notes) or any(not m.startswith(n + FX_TAG) for m, n in zip(mine, notes)):
            misses.append("%s printed the pick notes %r, owed one per %r" % (variant, mine, owed.get("picks", [])))
        if set(owed.get("spec", {}).values()) == {"DEFERRED"} and len(specs) == len(FX_IDS) and nxt and render_next_line(
                pos) != NEXT_SHAPES["everything-terminal"]:
            misses.append("%s offered a deferred unit: next: %s" % (variant, render_next_line(pos)))
        write_fixture_files(repo, specs)
        for tag, (path, word) in {r[0]: (p, r[1]) for r, p in zip(records, paths)}.items():
            held = newest.get(tag, {})
            if not (repo / path).is_file() or (held.get("path"), held.get("Disposition")) != (
                    (path, word) if kept == "read" else (None, None)):
                misses.append("%s read the record of %s as %r" % (variant, tag, held))
            listed = any(ln.startswith("read — %s@" % path) for ln in lines)
            if listed != (kept == "read" and tag.startswith(FX_TAG)):
                misses.append("%s: the record of %s %s a read line" % (variant, tag, "is" if listed else "is not"))
        tracked = {r["path"]: r for r in read_records(repo, {"MEMORY_ROOT": resolve_memory_root(repo)}, "disposition",
                                                      read_disposition)}
        for (tag, *_rest), path in zip(records, paths) if kept != "untracked" else ():
            r = tracked.get(path, {})
            refusals = (r.get("build") != FX_SLUG) + bool(r.get("malformed"))
            if r.get("Item", "").strip("`") != tag or refusals != (kept == "refused"):
                misses.append("%s: the record of %s at %s, owed %s, is read as %r" % (variant, tag, path, kept, r))
        if kept != "untracked" and paths:
            run_fixture_git(repo, "rm", "-q", "--cached", "--", *paths)
        for path in paths:
            (repo / path).unlink()
    return misses


def write_away_transcript(config):
    """A session transcript under the Claude config directory `config` whose newest turn is a keepalive fire, so the
    `owner-question` door reads its owner away (TOOL-dFurnishedOrders-16); the two variables naming it."""
    sid = "00000000-0000-4000-8000-000000000016"
    rows = [{"type": "assistant", "uuid": "a1", "timestamp": "2026-01-01T00:00:00.000Z", "message": {
                "id": "m1", "role": "assistant", "content": [{"type": "tool_use", "id": "t1", "name": "CronCreate",
                                                             "input": {"cron": "*/5 * * * *", "prompt": "wake"}}]}},
            {"type": "user", "uuid": "u1", "timestamp": "2026-01-01T00:05:00.000Z",
             "message": {"role": "user", "content": "wake"}}]
    write_fixture_files(config, {"projects/away/%s.jsonl" % sid: "".join(json.dumps(r) + "\n" for r in rows)})
    return {"CLAUDE_CONFIG_DIR": str(config), "CLAUDE_CODE_SESSION_ID": sid}


def run_park_plant(case, repo, definition, handover):
    """The misses of the two plants that run the driver's `--park` (TOOL-dSettledFork-1 AC5 AC6 AC7): each call
    printed, a written row read back from the run-state file with its timestamp cut, and a refused call held to
    a non-zero exit, the one malformed-row message and the file's bytes unchanged."""
    run_path = repo / ("memory/builds/%s/RUN.md" % FX_SLUG)
    row, misses = "decision · item which-way · reason because", []
    away = write_away_transcript(repo.parent / "claude")

    def check_park(label, argv, written=None, says=""):
        """One `--park` call: `written` the rows it owes after their timestamp, None where it is refused."""
        before = run_path.read_bytes()
        out, rc = run_driver(repo, "--park", FX_SLUG, "--item", "which-way", *argv, env=away)
        rows = [[ln.split(" ", 1)[1] for ln in b.decode("utf-8").splitlines() if " decision · item " in ln]
                for b in (before, run_path.read_bytes())]
        rows = rows[1][len(rows[0]):]
        print("%s: fixture · %s · %s · exit %d · %s" % (SAY, case, label, rc, " / ".join(rows) or "no row"))
        refused = written is None
        if (rc != 0) != refused or rows != (written or []) or (refused and run_path.read_bytes() != before) or (
                refused and "the parked row is malformed, so nothing is recorded" not in out) or says not in out:
            misses.append("%s: exit %d, wrote %r, owed %r: %r" % (label, rc, rows, written, out.strip()[-400:]))

    reason = ("--reason", "because")
    if case == "park-policy":
        check_park("a pick", (*reason, "--pick", "go left"), says="run.on-owner-question answers park-item")
        check_park("a bare park", reason, [row + " · withheld policy"])
        check_park("a class", (*reason, "--withheld", "safety"), [row + " · withheld safety"])
        return misses
    check_park("a pick", (*reason, "--pick", "go left"), [row + " · pick go left"])
    check_park("the pick again", (*reason, "--pick", "go left"), [], says="already parked, unchanged")
    check_park("a class", (*reason, "--withheld", "safety"), [row + " · withheld safety"])
    for label, argv in (("both flags", (*reason, "--pick", "go left", "--withheld", "safety")), ("neither flag", reason),
                        ("the class policy", (*reason, "--withheld", "policy")),
                        ("an unknown class", (*reason, "--withheld", "whim")),
                        ("a class and a half", (*reason, "--withheld", "safety permission")),
                        ("an empty pick", (*reason, "--pick", " ")),
                        ("a reason ending in the token", ("--reason", "because · pick", "--withheld", "safety")),
                        ("a pick spelling the other token", (*reason, "--pick", "go · withheld left"))):
        check_park(label, argv)
    out, rc = run_driver(repo, "--status", FX_SLUG)
    line = next((ln for ln in out.splitlines() if ln.startswith("unattended: %s · phase " % FX_SLUG)), "")
    picks = [ln for ln in out.splitlines() if ln.startswith("pick — ")]
    print("%s: fixture · %s · --status exit %d · %s · %s" % (SAY, case, rc, line, " / ".join(picks) or "no pick line"))
    if rc != 0 or not re.search(r" · parked 1 · noted 1( |$)", line) or picks != ["pick — which-way · go left · because"]:
        misses.append("--status printed %r and %r" % (line, picks))
    open_rows = [i["subject"] for i in derive_plant_position(repo, definition, handover)["interrupts"]
                 if i["kind"] == "owner-decision"]
    if len(open_rows) != 1 or " · withheld safety · answer item.parked." not in open_rows[0]:
        misses.append("the engine listed %r, owed the withheld row alone" % open_rows)
    return misses


def run_dependency_plant(case, top, repo, definition, handover, root):
    """The misses of a dependency plant (KICK-dKeptSession-7 AC1 to AC6, AC9): positions derived over `repo`
    under the hand-over `handover` for a Build item, and with every unit `THIN` for a Design item, each
    printed and held to the answer and the cause it owes; `tPar`'s lease written by `write_foreign_lease` on
    the fixture's remote, each confirmation by `render_fixture_mail` with the driver's `derive_gov_id --file`
    over `tPar`'s spec listing as its key. `deps-strict` builds a second scratch under `top/b`."""
    import breakpoints
    from placement import write_fixture_gov_ref, write_foreign_lease
    fx = run_fixture_git(repo, "remote")
    design = render_handover([(u, "THIN") for u in FX_IDS], parents={FX_PARENT: "RUNNING"})
    misses = []

    def check_reading(label, pos_repo, step, answer, cause):
        """One position derived at `step`, printed, and held to `answer` and a dependency interrupt naming
        `cause`; the position."""
        pos = derive_plant_position(pos_repo, definition, design if step == "design" else handover)
        lines = render_position_lines(pos)
        for line in lines:
            print(line)
        dep = [i for i in pos["interrupts"] if i["kind"] == "dependency"]
        named = len(dep) == 1 and dep[0]["subject"].startswith("%s · " % FX_PARENT) and dep[0]["cause"] == cause
        print("%s: fixture · %s · %s · %s item · answer %s · cause %s" % (
            SAY, case, label, step, pos["answer"], dep[0]["cause"] if dep else "none"))
        if pos["answer"] != answer or not named or (answer == "blocked" and dep[0]["subject"] not in pos["reason"]):
            misses.append("%s: the %s item answered %s naming %s, owed %s naming %s" % (
                label, step, pos["answer"], [i["subject"] for i in dep], answer, cause))
        return pos

    def write_parent_lease(witness=None):
        """`tPar`'s lease live on the remote, its `witness` where given, any earlier one deleted first."""
        read_git(repo, "push", "-q", fx, ":refs/gov/leases/%s/build" % FX_PARENT)
        write_foreign_lease(repo, FX_PARENT, fields=(("witness", witness),) if witness else (), remote=fx)

    def derive_listing_key(commit):
        """The driver's `derive_gov_id --file` over `tPar`'s spec listing at `commit`."""
        path = top / ("listing-%s" % commit[:12])
        path.write_bytes(derive_interface_listing(repo, FX_PARENT, commit))
        rc, out = breakpoints.run_sourced(repo, 'load_driver_conf && derive_gov_id --file "$2"', args=(path.as_posix(),),
                                          timeout=MAIL_GUARD_SECONDS)
        return out.strip().splitlines()[-1] if rc == 0 and out.strip() else "unkeyed"

    def write_confirmation(n, mid, kind, key):
        """One `kind` message from `tPar` to `build:tPos`, subject `interfaces tPar`, keyed `key`, on its own ref."""
        write_fixture_gov_ref(repo, "refs/gov/mail/%s/z/s-%d" % (FX_PARENT, n), render_fixture_mail(
            FX_PARENT, mid, "build:%s" % FX_SLUG, kind, FX_INTERFACES, content_key=key), remote=fx)

    w1 = run_fixture_git(repo, "rev-parse", "HEAD")
    if case == "deps-wait":   # AC1
        write_parent_lease()
        check_reading("lease live", repo, "design", "act", "not landed")
        check_reading("lease live", repo, "build", "blocked", "not landed")
    elif case == "deps-unreachable":   # AC2
        check_reading("no lease", repo, "build", "blocked", "unreachable")
        write_parent_lease(w1)
        write_confirmation(1, "c1c2c3c4c5c6", "confirmed", derive_listing_key(w1))
        check_reading("lease live and confirmed", repo, "build", "act", "confirmed")
    elif case == "deps-order":   # AC3
        check_reading("no lease", repo, "build", "act", "order only")
    elif case == "deps-confirmed":   # AC4
        write_parent_lease(w1)
        check_reading("no confirmation", repo, "build", "blocked", "awaiting confirmed")
        write_confirmation(1, "c1c2c3c4c5c6", "confirmed", derive_listing_key(w1))
        check_reading("a confirmed that recomputes", repo, "build", "act", "confirmed")
        write_confirmation(2, "d1d2d3d4d5d6", "changed", "0123456789ab")
        check_reading("a newer changed that does not", repo, "build", "act", "confirmed")
        write_fixture_files(repo, {FX_PARENT_SPEC.replace("-1.md", "-2.md"): render_spec("TOOL-%s-2" % FX_PARENT, "INPROGRESS")})
        run_fixture_git(repo, "add", "-A")
        run_fixture_git(repo, "commit", "-q", "-m", "a second spec of %s" % FX_PARENT)
        write_parent_lease(run_fixture_git(repo, "rev-parse", "HEAD"))
        check_reading("the witness moved", repo, "build", "blocked", "awaiting confirmed")
        real = breakpoints.run_sourced

        def run_refused_check(where, script, driver=None, **kw):
            """The real sourced call, but the confirmation check, which answers exit 2."""
            if "check_interface_notice" in script:
                return 2, "interface — not read · the fixture's refused check"
            return real(where, script, driver, **kw)
        breakpoints.run_sourced = run_refused_check
        try:
            pos = check_reading("the check refused", repo, "build", "blocked", "confirmation unread")
        finally:
            breakpoints.run_sourced = real
        notes = [n for n in pos["notes"] if n.startswith("%s: NOTE · %s unread: " % (SAY, FX_INTERFACES))]
        if len(notes) != 1 or len(pos["notes"]) != 1:
            misses.append("the refused check printed the notes %r, owed one interfaces NOTE" % pos["notes"])
    elif case == "deps-design-only":   # AC5
        write_parent_lease(w1)
        check_reading("lease live", repo, "design", "act", "not landed")
        check_reading("lease live", repo, "build", "blocked", "not landed")
    elif case == "deps-anything":   # AC6
        write_parent_lease(w1)
        check_reading("lease live, unconfirmed", repo, "build", "act", "coordinated")
        read_git(repo, "push", "-q", fx, ":refs/gov/leases/%s/build" % FX_PARENT)
        check_reading("no lease", repo, "build", "blocked", "unreachable")
    elif case == "deps-strict":   # AC9
        policy = read_policy_kit()[0]
        got = [(k, policy.resolve(k, str(repo), build=FX_SLUG)) for k in ("deps.coordination", "deps.early-build")]
        print("%s: fixture · %s · %s" % (SAY, case, " · ".join("%s %s from %s" % (k, r.value, r.source) for k, r in got)))
        if [(r.value, r.source) for _k, r in got] != [("wait-for-landing", "preset"), ("design-only", "preset")]:
            misses.append("the strict keys read %r" % [(r.value, r.source) for _k, r in got])
        write_parent_lease(w1)
        check_reading("strict", repo, "design", "act", "not landed")
        check_reading("strict", repo, "build", "blocked", "not landed")
        (top / "b").mkdir()
        bogus = write_position_plant(top / "b", case, root, policy='[deps]\ncoordination = "bogus"\n')[0]
        check_reading("bogus", bogus, "design", "act", "policy unread")
        pos = check_reading("bogus", bogus, "build", "blocked", "policy unread")
        if not any(n.startswith("%s: NOTE · deps.coordination unread: " % SAY) for n in pos["notes"]):
            misses.append("the bogus value printed the notes %r, owed a deps.coordination NOTE" % pos["notes"])
    return misses


def run_boundary_plant():
    """The `boundary` case's misses (KICK-dKeptSession-13 AC4), over planted engine answers rather
    than a scratch repository: AC4 grades `derive_item_boundary`'s comparison, not the derivation."""
    k1, k2 = "%s@%s#aaaa0001" % (FX_A, FX_IDS[0]), "%s@%s#aaaa0002" % (FX_A, FX_IDS[0])
    units = [{"id": FX_IDS[0], "state": "READY"}, {"id": FX_IDS[1], "state": "FORKED"}]
    misses = []
    for label, answer, nxt, pointer, want in (
            ("the key held", "act", k1, k1, "boundary — none crossed · item %s" % k1),
            ("another key", "act", k2, k1, "boundary — %s → %s" % (k1, k2)),
            ("awaiting", "awaiting", None, k1, "boundary — %s → none" % k1),
            ("none held while awaiting", "awaiting", None, "none", "boundary — none crossed · item none"),
            ("stale-remote", "stale-remote", k2, k1, "boundary — none crossed · item %s · stale-remote" % k1),
            ("invalid-input", "invalid-input", None, k1, "boundary — none crossed · item %s · invalid-input" % k1)):
        pos = {"slug": FX_SLUG, "answer": answer, "next": {"key": nxt} if nxt else None, "units": units}
        lines = render_boundary_lines(pos, pointer)
        print("%s: fixture · boundary · %s · %s" % (SAY, label, " / ".join(lines)))
        if lines != [want, "forked — %s" % FX_IDS[1]]:
            misses.append("%s printed %r, owed %r" % (label, lines, want))
    return misses


def run_witness_plant(top):
    """The `witness-real` case's misses: each entry of the shipped `WITNESS_READERS` over the memory-tree kit's own
    decompose fixtures, once where its witness holds and once where it does not, its inputs read with it. An entry this
    names no row for is a miss, so a reader armed later owes its two here."""
    read_memory_tree("design_lib.py")
    from design_lib import FIXTURE_DAY, write_decompose_fixture, write_scratch_commit
    clean, broken = top / "feature", top / "unknown-unit"
    write_decompose_fixture(broken, "unknown-unit")
    designed = write_decompose_fixture(clean, "feature")

    def write_diff_record():
        """A committed `diff` record of the build in the clean repository, its commit returned."""
        write_scratch_commit(clean, {"memory/builds/tFix/build/%s-build-TOOL-tFix-1-diff-1.md" % FIXTURE_DAY:
                                     "# TOOL-tFix-1 diff 1 - a changed interface\n\n**Serves:** diff TOOL-tFix-1\n"
                                     "**Caused-by:** TOOL-tFix-1\n"}, "a diff record")
        return run_fixture_git(clean, "rev-parse", "HEAD")

    misses, seen = [], {}
    for tag, repo, arrange in (("item.design.decompose", clean, lambda: designed), ("item.design.decompose", broken, None),
                               ("item.design.reentry", clean, None), ("item.design.reentry", clean, write_diff_record)):
        want = (False, []) if arrange is None else (True, [arrange()])
        got = read_item_witness(repo, "tFix", tag, WITNESS_READERS)
        seen.setdefault(tag, set()).add(want[0])
        print("%s: fixture · witness-real · %s over %s reads %s" % (SAY, tag, repo.name, "held" if got[0] else got[0]))
        if got != want:
            misses.append("%s over %s read %r, owed %r" % (tag, repo.name, got, want))
    return misses + ["%s has no row here in both its answers" % tag for tag in WITNESS_READERS if seen.get(tag) != {True, False}]


def run_plant(case):
    """One fixture case: its lines, then `held` or `MISSED`; the engine's exit where it held."""
    if case == "boundary":   # planted engine answers, so no scratch repository is built
        misses = run_boundary_plant()
        print("%s: fixture · %s · %s" % (SAY, case, "held" if not misses else "MISSED " + "; ".join(misses)))
        return 0 if not misses else 1
    top = pathlib.Path(tempfile.mkdtemp(prefix="pos-"))
    # TOOL-dDeclaredLoop-75 S34: the machine's git config reaches no plant, every git under it reading one empty file
    kept = {k: os.environ.get(k) for k in ("GIT_CONFIG_GLOBAL", "GIT_CONFIG_SYSTEM")}
    try:
        (top / "empty.gitconfig").write_bytes(b"")
        os.environ.update(dict.fromkeys(kept, str(top / "empty.gitconfig")))
        root = next((d for d in (KIT, *KIT.parents) if (d / ".git").exists()), KIT)
        if case == "witness-real":   # its repositories are the memory-tree kit's fixtures
            misses = run_witness_plant(top)
            print("%s: fixture · %s · %s" % (SAY, case, "held" if not misses else "MISSED " + "; ".join(misses)))
            return 0 if not misses else 1
        repo, definition, handover = write_position_plant(top, case, root)
        if case == "plan-line":
            misses, rc = check_plan_line(repo), 0
        elif case == "status-line":
            out = run_driver(repo, "--status", FX_SLUG)[0]
            print(out.rstrip())
            rc = 0
            misses = [] if any(ln.startswith("position — %s · " % FX_SLUG) for ln in out.splitlines()) else [
                "--status printed no position line"]
        elif case in ("frontier-bad-key", "plan-frontier"):
            misses, rc = run_refusal_plant(case, repo, definition, handover), 0
        elif case.startswith("mail-"):
            misses, rc = check_mail_plant(case, repo, definition, handover), 0
        elif case in FX_PARKED:
            misses, rc = run_parked_plant(case, repo, definition, handover), 0
        elif case in ("park-tails", "park-policy"):
            misses, rc = run_park_plant(case, repo, definition, handover), 0
        elif case.startswith("deps-"):
            misses, rc = run_dependency_plant(case, top, repo, definition, handover, root), 0
        else:
            misses = (run_refusal_plant(case, repo, definition, handover)
                      if case in ("frontier-refused", "refusal-typed") else [])
            readings = [definition]
            if case == "built-armed":  # read again with the acceptance row absent
                readings.append(dict(definition, **{"computed-witness": [
                    r for r in definition["computed-witness"] if r["name"] != "acceptance"]}))
            readers = {FX_ARMED: lambda _repo, _slug: (True, [FX_ARMED_INPUT])} if case.startswith("witness-armed") else None
            if readers:   # TOOL-dIndexedDesign-1 S7: the same item with no entry, read first
                unread = derive_plant_position(repo, definition, handover)["witnesses"].get(FX_ARMED)
                print("%s: fixture · %s · with no entry %s reads %s" % (SAY, case, FX_ARMED, unread))
                misses += [] if unread == "unread" else ["with no entry the item read %r, owed unread" % unread]
            for reading in readings:
                pos = derive_plant_position(repo, reading, handover, readers)
                rc = 2 if pos["answer"] == "invalid-input" else 0
                for line in render_position_lines(pos):
                    print(line)
                print("next: %s" % render_next_line(pos))
                misses += check_plant(case, pos, rc, repo)
            if case == "url-forms":
                misses += check_url_forms_rows(top, repo, definition, handover)
    except LookupError as e:
        print("%s: fixture · %s · unarmed: %s" % (SAY, case, e))
        return 2
    finally:
        for k, v in kept.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        remove_tree(top)
    print("%s: fixture · %s · %s" % (SAY, case, "held" if not misses else "MISSED " + "; ".join(misses)))
    return rc if not misses else 1


def run_selftest():
    """Every plant through `run_selftest_cases`."""
    cases = [(c, ["--fixture", "--plant", c], 2 if c in ("bad-transition", "witness-armed-stand-in") else 0, "%s: fixture · %s · held" % (SAY, c), "")
             for c in PLANTS]
    return run_selftest_cases(main, cases, "%s: selftest" % SAY)


def print_check_refusal(tag, key):
    """`--check-refusal`: the composition of the working tree read as `derive_position` reads it, gov's
    own rows where it is unarmed; exit 0 held, 1 refused, 2 where the composition does not read."""
    rc, top = read_git(".", "rev-parse", "--show-toplevel")
    try:
        items = read_composed_items(top if rc == 0 and top else ".")
    except (LoopError, ValueError, OSError, LookupError, KeyError, TypeError, subprocess.SubprocessError) as e:
        print("loop: unarmed · %s" % (str(e) or type(e).__name__))
        return 2
    held, why = check_refusal(tag, key, {r.get("tag") for r in items})
    print("loop: refusal held · %s · %s" % (tag, key) if held else "loop: refused · %s" % why)
    return 0 if held else 1


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(prog="position.py", description=__doc__.split("\n\n")[0])
    ap.add_argument("slug", nargs="?")
    out = ap.add_mutually_exclusive_group()
    out.add_argument("--json", action="store_true", help="one JSON object")
    out.add_argument("--next-line", action="store_true", help="the next: shape alone")
    ap.add_argument("--frontier", action="store_true", help="with --next-line, the frontier's tags on a second line")
    ap.add_argument("--boundary", metavar="KEY", help="the item boundary against the held pointer <key|none>")
    ap.add_argument("--check-refusal", nargs=2, metavar=("TAG", "KEY"), help="may a refusal row name TAG at KEY")
    ap.add_argument("--mail-interrupts", action="store_true",
                    help="the build's open mail as interrupt — mailbox lines, as mailbox.reads says")
    ap.add_argument("--local", action="store_true", help="with --mail-interrupts, the node's cached mailbox, no fetch")
    ap.add_argument("--open-decisions", action="store_true", help="the parked decision rows still open, and their count")
    ap.add_argument("--fixture", action="store_true", help="run one fixture case")
    ap.add_argument("--plant", choices=list(PLANTS))
    ap.add_argument("--selftest", action="store_true", help="run every fixture case")
    args = ap.parse_args(argv)
    if args.local and not args.mail_interrupts:
        ap.error("--local is a flag of --mail-interrupts")
    if args.open_decisions:
        if (not args.slug or args.json or args.next_line or args.frontier or args.boundary is not None or args.local
                or args.check_refusal or args.mail_interrupts or args.fixture or args.plant or args.selftest):
            ap.error("--open-decisions takes a slug and nothing else")
        rc, top = read_git(".", "rev-parse", "--show-toplevel")
        lines, rc = render_open_decisions(top if rc == 0 and top else ".", args.slug)
        print("\n".join(lines))
        return rc
    if args.mail_interrupts:
        if (not args.slug or args.json or args.next_line or args.frontier or args.boundary is not None
                or args.check_refusal or args.fixture or args.plant or args.selftest):
            ap.error("--mail-interrupts takes a slug and --local, and nothing else")
        rc, top = read_git(".", "rev-parse", "--show-toplevel")
        for line in read_mail_interrupts(top if rc == 0 and top else ".", args.slug, local=args.local):
            print(line)
        return 0
    if args.selftest:
        if args.fixture or args.slug:
            ap.error("--selftest takes no slug and no --fixture")
        return run_selftest()
    if args.check_refusal:
        if args.fixture or args.slug or args.json or args.next_line or args.frontier:
            ap.error("--check-refusal takes a tag and a key and nothing else")
        return print_check_refusal(*args.check_refusal)
    if args.frontier and not args.next_line:
        ap.error("--frontier is a second line of --next-line")
    if args.boundary is not None and (args.json or args.next_line or args.fixture or not args.slug
                                      or not re.fullmatch(r"\S+", args.boundary)):
        ap.error("--boundary takes a slug and one pointer, <key|none>, and nothing else")
    if args.fixture != bool(args.plant) or (args.fixture and args.slug):
        ap.error("--fixture takes --plant <case> and no slug")
    if args.fixture:
        return run_plant(args.plant)
    if not args.slug:
        ap.error("a slug, or --fixture --plant <case>, or --selftest")
    rc, top = read_git(".", "rev-parse", "--show-toplevel")
    pos = derive_position(top if rc == 0 and top else ".", args.slug)
    if args.boundary is not None:
        for line in render_boundary_lines(pos, args.boundary):
            print(line)
    elif args.json:
        # TOOL-dDeclaredLoop-67 S50: the unarmed half as its own field, false exactly where the line ends
        # `· acceptance unarmed`
        print(json.dumps(dict(pos, units=[dict({k: u[k] for k in ("id", "step", "state")},
                                               acceptance_armed=not u["unarmed"]) for u in pos["units"]]),
                         ensure_ascii=False))
    elif args.next_line:
        print(render_next_line(pos))
        if args.frontier:
            print(" ".join(f["item"] for f in pos["frontier"]) or "none")
    else:
        for line in render_position_lines(pos):
            print(line)
    return 2 if pos["answer"] == "invalid-input" else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
