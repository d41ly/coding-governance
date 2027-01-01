#!/usr/bin/env python3
"""build_records.py — the typed build-folder record factory (PLAY-dOrderedCharter-7 S7, S8).

Extracted from `deviation_join.py` at its second instance, the exception kind. A typed record is one file,
`<MEMORY_ROOT>/builds/<build>/build/<date>-build-<unit id>-<kind>-<n>.md`, `<n>` unique within its build and
kind, its id the file's stem. Its fields are bold-key bullets, `- **Key:** value`, read with `FIELD`, the one
field grammar of this kit. Each kind in `KINDS` names its required fields, its closed sets and, as
`repeatable`, the fields it takes one line per value of, each read as a list, one line giving a list of one;
`read_record` refuses any other field given twice, a required field missing, a value outside its closed set, a
`Caused-by` that is not one id and a file name outside the grammar, naming each, and returns the fields
whatever it found. `read_records` reads a kind's TRACKED population, the one `design_lib.read_tracked_builds`
lists, and names two files of one build sharing one `<n>`. A kind's own rules ride in as hooks: the
deviation kind's `**After:**` pipe, `DEPARTS`, `FOLLOW` and `**Supersedes:**` stay in `deviation_join.py`.

THE EXCEPTION KIND and its stand-in door (S8): `build_records.py new exception --build <slug> --unit <id>
--principle <tag> --excuses <part> --reason <text> [--expires <YYYY-MM-DD>]` writes the next
`<date>-build-<unit id>-exception-<n>.md` in that build's `build/` folder of the session's own tree, its
`Serves: exception <unit id>`, for the session's own commit. It is the door the memory plan lists until
dTotalRecall's record door adopts it. The core gates read the register (`core.py exceptions`).

THE CHANGE KIND and its stand-in door (PLAY-dOrderedCharter-15 S7, S14): `write_change` is the one writer of a
record of an instruction unit's change, `read_changes` the register, by date, build and `<n>`, since a unit's
status is its last record. Its two callers are `instructions_edit.py` and `build_records.py new change --build
<slug> --unit <id> --tag <unit tag> --action <verb> --mark <mark> --before <pin> --after <pin> [--successor
<tag[,tag]>] [--promoted-from <source>]`, the door a build's builder records a kit manifest change through
while that command refuses every write. A pin is `none` or `<tag>@<hash8>`. `--tag` fills `Unit`, `--unit` names
the file and fills `Caused-by`, and `Proof` reads `DOOR_PROOF`, no flag, so no caller of the door claims a proof.
Two builds' same-day records of one tag order by slug, the read's known ceiling.

THE OVERRIDE KIND and its stand-in door (PLAY-dOrderedCharter-2 S4): `build_records.py new override --build
<slug> --unit <id> --rule <tag> --words <text> --session <id>` writes the next
`<date>-build-<unit id>-override-<n>.md`, a record of the owner setting a charter rule aside in so many words,
its fields `Rule` (the tag set aside), `Words` (the owner's words, verbatim), `Session`, `Value` (the
`charter.override` value it was taken under, read at the tree's landed revision through the policy kit's
`policy.py get`) and `Caused-by`. It refuses, exit 1 and writing nothing, under `absolute`, where no override
is taken, with any field empty, where no policy kit answers the key, and where `--rule` names no tag of the
playbook kit's practice catalogue, a practice or its `<practice>.<rule>`. It is a door the memory plan lists
until dTotalRecall's record door adopts it.

THE REDS AN OVERRIDE LEAVES (TOOL-aQueuedLanding-2): once the record is written and named, an override of one of
`BAR_RULES` files one ask in the same build's `BACKLOG.md`, through `write_owed_ask`: each leg whose row of the
gate ledger is red, with that row's status and sha, and `the whole bar is owed` where no whole bar judged HEAD or
one that did was not green. `check_bar_judged` holds what a whole bar is: a scoped run, one on a dirty or moved tree,
one its wall cut and one whose run record is gone are none. Its text holds HEAD's sha, so the same override recorded twice at one HEAD files
one ask. One `build-records: owed reds` line follows the `wrote` line: what was filed, or `none` where the bar at
HEAD left no leg red, or `NOT FILED` with the reason and the whole command that files the ask, or its text alone
where the tree's backlog is not the one that command writes. The record stands and the exit is 0
whatever the filing did. NOT CHECKED: that a listed leg is still in the manifest, or that a leg answered from the
reuse cache, which writes no ledger row, has turned green since its row. `--fixture --plant override-reds` stages
each answer.

THE RED-FIX KIND, its door and its join (TOOL-aNimbleMend-9): `build_records.py new red-fix --build <slug>
--unit <id> --leg <leg name> --red-line <line> --commit <rev>` writes the next
`<date>-build-<unit id>-red-fix-<n>.md`, the record of an inline red fix, after the fix: `Leg`, `Red line`,
`Files` and `Commit` (both derived from the commit, the sha in full), `Rerun` and `Caused-by`. `Rerun` is
derived too (TOOL-dLinkedLibrary-112), never typed: `derive_rerun` reads the leg's row of the bar runner's
gate ledger, `gate-ledger.tsv` in the worktree's own git dir, and writes `green · run <run id> · head <sha>`
only where that row is `ok` or `retried` at the fix or a descendant of it on HEAD's history, and
`OWED · VERIFYING · <reason>` everywhere else, the leg then due whole at VERIFYING. `read_rerun` is the
one parser of both forms, and reads any other text, a record written before this, as legacy. It refuses,
exit 1 and writing nothing, a rev naming no commit reachable from HEAD, a commit carrying no `Red-fix:`
trailer or none naming `--leg`, and an empty text flag. `build_records.py join red-fix [--staged] [--root
<path>]` joins every `Red-fix:` commit reachable from HEAD to its record both ways, findings J1 to J6 of
`check_red_fix_join`: exit 0 clean, 1 on a finding, 2 where git or the tracked population cannot be read,
its last line a summary. A fix at HEAD with no record is printed as owed, since its record is the next
commit; `--staged` grades HEAD alone and refuses that same fix, so the commit after a fix is its record's.
A PATH-LESS trailer commit, an empty commit or any merge, whose paths the join's one log pass reads empty,
owes no record (TOOL-aClearedLedger-9): the door refuses it saying so, and the join holds it out of the fix
count, prints one `path-less` line per trailer value and counts such commits last on the summary.
NOT CHECKED: that the record is the fix's direct child, that `Red line` is true, that the leg was red,
whether a merge's resolution changed a file, that the ledger is honest, or that a green head graded the
fix's tree rather than a later one. `--fixture --plant red-fix-join` stages the door's refusals, the
path-less cases and each finding; `--fixture --plant red-fix-rerun` each ledger reading and each form.

SEEN GREEN AFTER THE FIX (TOOL-dLinkedLibrary-114): `build_records.py seen red-fix --build <slug> --base <rev>
[--root <path>]` grades every red-fix record of `<slug>` whose `Commit` is in `<rev>..HEAD`, through
`check_red_fix_seen`: SEEN where its `Rerun` parses green, or the leg's ledger row reads `ok` or `retried`,
at a head at or after the fix on HEAD's history; RED where that row reads `fail` or `timeout` at such a
head; OWED otherwise. One line per record, `held` where the leg's manifest row's `chunk` is `selftests`,
then the summary; exit 0 all SEEN, 1 any OWED or RED, 2 where git, a record or the manifest cannot be
read. The unattended close's `gates-green` item reads it after its bar. NOT CHECKED: that a SEEN leg is
still green at HEAD, or a fix no record answers, J1's. `--fixture --plant red-fix-seen` stages each state.

THE DISPOSITION KIND and its stand-in door (TOOL-dDeclaredLoop-16 S4): `build_records.py new disposition
--build <slug> --unit <id> --item <tag> --disposition <word> --channel <channel> [--reason <text>]` writes the
next `<date>-build-<unit id>-disposition-<n>.md`, the owner's disposition of one loop item: `Item` (a tag
opening `item.`), `Disposition` (one word), `Channel` (`mailbox`, `terminal` or `prompt`, where the owner
answered), an optional `Reason` and `Caused-by`. It refuses, exit 1 and writing nothing, an `--item` that is no
such tag, a `--disposition` that is not one word, a `--channel` outside the closed set and an empty
`--reason`. It is the door every channel calls until a mailbox or a prompt writer adopts it. NOT CHECKED
here: that the word is a member of the item's closed outcome set, which is the loop kit's
`check_disposition_record`, since a kit imports no sibling; and that the item is declared.

THE ACCEPTANCE KIND (TOOL-dDeclaredLoop-17 S1): `<date>-build-<unit id>-acceptance-<n>.md`, a unit's
acceptance commands re-run at one commit: `Sha` (the full commit the re-run read), `Writer` (`executor` or
`stand-in`) and `Caused-by`, then one `run · <exit> · <hash12> · <command>` line per command, `RUN_LINE`.
`write_acceptance` is its one writer and `read_acceptance` its reader, which refuses a `Sha` that is not 40
hex, no run line, and a line opening `run ·` outside the grammar. It has no `new` door, so no flag types a
run line: the loop kit's re-run stand-in, `loop_witness.py acceptance`, computes them and calls the writer.

THE TRANSITION KIND (TOOL-dDeclaredLoop-3 S2): `<date>-build-<anchor id>-transition-<n>.md`, one build stage
move, the anchor the lowest unit id a spec H1 under the build defines: `Build`, `From`, `To`, `Item` and `Sha`,
then any extension field the move carries. `read_transition` is its reader, which refuses a `Sha` that is not
eight to forty hex digits and a `From` or `To` that is not one word. It has no `new` door: every field is
computed from the move, and the loop kit's transition writer, `loop_transition.py record`, calls `write_record`.

THE RECOMMENDATION KIND and its door (TOOL-dDeclaredLoop-22 S1): `build_records.py new recommendation --build
<slug> --unit <id> --stage <stage> --score <score> --source <source> --binds yes|no --reason <text> --role
<role> [--signals <text>] [--answers <record stem>]` writes the next `<date>-build-<unit id>-recommendation-<n>.md`,
one stage exit's review recommendation. A SCORE record, the unattended driver's `--recommend`, carries
`Signals` and `Role` `command`; a REASON record carries `Answers`, the stem of the score record it answers,
and the answering role. Both carry `Stage`, `Score` (`RECOMMEND_SCORES`), `Source`, `Binds`
(`RECOMMEND_BINDS`), `Reason` and `Caused-by`. `check_recommendation_fields` holds the shape both ways:
`Stage`, `Source` and `Role` one word each, exactly one of `Signals` and `Answers`, and `Role` `command`
exactly where `Signals` stands. The door also refuses an `Answers` naming no recommendation record of the
build; every refusal exits 1, writing nothing. `--fixture --plant recommendation` stages a score record, the
reason answering it, each refusal and their bindings.

THE WIDEN KIND (TOOL-dWitnessedBar-14 S5): `<date>-build-<unit id>-widen-<n>.md`, a population's growth
admitted with its reason: `Population`, `Keys` (each key backticked, its fields TAB-joined), `Reason` and
`Caused-by`. It has no `new` door: the ratchet pack's `ratchet.py widen` calls `write_record` and writes the
row `widened:<record stem>` beside it, and its `never gains` leg reads the record back through `read_record`.

THE CARD KIND (TOOL-dPlacedRequest-2 S8): `<date>-build-<anchor id>-card-<n>.md`, a build's orientation card
at one step, its snapshot, the anchor the transition kind's: `Build`, `Step` (one word), `Ref` (the card ref's
commit, eight to forty hex digits, or `none`), then the card's text in one `~~~~` fenced block. `read_card`
is its reader, which refuses each of those shapes and a record holding no fenced block. It has no `new`
door: the kickoff engine's snapshot calls `write_record`.

THE MAILBOX-MESSAGE KIND (KICK-dKeptSession-5 S12): `<date>-build-<anchor id>-mailbox-message-<n>.md`, one
mailbox message a build's transition disposed, the anchor the transition kind's: `Id`, `From` (the sender's
build), `To`, `Kind`, `Subject`, `Answers`, `State`, `Reply` and `Ref` (the message's ref on the remote), no
closed field, then the message's body in one `~~~~` fenced block. `read_mailbox_message` is its reader, which
refuses a missing field and a record holding no single fenced block. It has no `new` door: the loop kit's
transition writer calls `write_record`.

THE PROBE-TRIGGER AND PROBE KINDS (TOOL-dPlacedRequest-7 S6): `<date>-build-<unit id>-probe-trigger-<n>.md`, a
probe opened at an item boundary: `Cause`, `Asker`, `Subject`, `At` and `Key`, `none` where the trigger names no
position or content key. `<date>-build-<unit id>-probe-<n>.md`, the probe it opened: `Sha` (the pinned commit,
eight to forty hex digits), `Kind` (`PROBE_KINDS`), `Question`, `Losing`, `Asker` and `Trigger`, written at the
pin; `Verdict`, closed per `Kind` by `PROBE_VERDICTS`, beside `Judged` (`computed` or `claimed`, a claimed
judgment carrying no `Verdict`) and `Writer` (`stand-in` until the executor lands), written later; then a
`## Method` section of `METHOD_LINE` entries and the `RUN_LINE` lines. `read_probe_trigger` and `read_probe`
are their readers. Neither kind has a `new` door: the loop kit's `probe.py` computes every field and calls
`write_record`.

THE SHAPE-RUN KIND (TOOL-dTotalRecall-11): `<date>-build-<unit id>-shape-run-<n>.md`, in one of two forms,
its `Kind` choosing which; both carry `Kind`, `Agents`, `Out-tokens` and `Caused-by`, the entry's `required`.
The REVIEW form is one review exit's `review-shape` line as typed fields, `Kind` (`SHAPE_LINE_KINDS`) to
`Out-tokens` in the line's order and `Caused-by` the review record's stem, then each optional field the line
carries (`Merged`, `Trigger`, `Shape`, `Efforts`, `Role-sha`); `Intensity` and `At` are closed to
`SHAPE_INTENSITIES` and `SHAPE_STAGES`, the sets `shape_run.SHAPE_RE` compiles. The ACT form
(TOOL-dWellOiledMachine-962) is one non-review act's row: `Kind` `act`, the fields `SHAPE_ACT_FIELDS` lists
and no other, each value inside its `SHAPE_ACT_VALUES` pattern, `Act` the act id and `Caused-by` the
build's anchor unit. `SHAPE_FORM_FIELDS` names what each form requires beyond the four, and
`check_shape_run_fields` grades both, at the door and at the gate. Its door is the record door's
`gov_record.py new shape-run --review <path>` or `--act <act id>`, never this file's `new`, and `shape_run.py
--check` compares each review form with its review's line.

THE ACT KIND (TOOL-dWellOiledMachine-32 S7): `<date>-build-<unit id>-act-<n>.md`, one role act's identity, cost
and duration, written once at the act's exit: `Act` (its id), `Item`, `Work-order`, `Harness`, `Session`, `Node`,
`Cause`, `Epoch`, `Transcript`, `Tokens-in`, `Tokens-out` and `Wall`, then `Caused-by`, the build's anchor unit.
Its door is the record door's `gov_record.py new act`, called by the runtime kit's `act.py record`; the title
`act <act id>` keeps one write per act through the content key.

ONE LINE PER VALUE, at the one writer (PLAY-dOrderedCharter-49 S53): `write_record` refuses a field value
holding a CR or an LF, or opening `**<Word>:**`, before it writes anything, so no door's value forges a
field; every door's refusal exits 1, writing nothing. Its `lines`, written after the fields, are refused
the same way, and so is a line that reads as a field.

THE FLAKE KIND (TOOL-dWitnessedBar-8 S3): `<date>-build-<unit id>-flake-<n>.md`, one `test.flakes` run's
verdicts: `Run`, `Ended`, `Sha`, `Tree` and `Legs`, then one fenced block of TAB rows, `<leg> · <first rc> ·
<re-run rc or ->`, one per leg the run executed. It has no `new` door: the run-gates kit's `verdict_flow.py
flakes` loads this factory as `keep_tails.py` does and calls `write_record`. The body's one reader is
`read_flake_body`, its rows, and a row flaked where `derive_flaked` says so: its first rc a non-zero integer and
its re-run rc 0. Both kits that read flake records, run-gates and drift, read them through these two
(TOOL-dWitnessedBar-1 S7), so the grammar has this one home.

THE GATE-HEALTH KIND (TOOL-dWitnessedBar-1 S4): `<date>-build-<unit id>-gate-health-<n>.md`, one gate-health
measurement: `Measured` (the reliability bar, `<count>/10`), `Verdicts` (the `Run` of every flake record it
read) and `Legs` (`<armed>/<bar legs>`). It has no `new` door: the drift kit's `drift_report.py --gate-health
--write` loads this factory in-process and calls `write_record`, and the run-gates kit's `verdict_flow.py` reads
the newest one's `Measured` as `verdict.flakes.entry`'s `measured` threshold.

THE RECORD DOOR (TOOL-dTotalRecall-2): `write_new_record` is the one write of `gov_record.py new <kind>`, the
door of each kind whose registry row names it its writer (`read_kind_row`, `DOOR_WRITER`). It renders the row's
template, refuses the bytes by the kind's own check (`check_typed_record`, the reader the `read` verb
dispatches to), lists the kind's home for a record of the same content key (`derive_content_key` over the build,
the unit, the title, the cause, the edge lines and the fields, TOOL-dTotalRecall-117), reads the
build's authority (`check_mint_authority`) and mints: a typed kind through `write_record`, whose `check` hook
reads the exact bytes before the file opens, an empty id rule by the caller's `--name`, a `SEQ_RULE` by the
claim CLI's counter. The factory's own `new` doors stay their kinds' doors.

THE SPEC FOLD (TOOL-dQuickFold-1): `build_records.py fold <record> [<record> ...] [--says <text>] [--root <dir>]`
folds deviation records into the one spec under their build's `spec/` whose H1 defines their unit, the unit
their file name `<date>-build-<unit>-deviation-<n>` names and never their address's (TOOL-dQuickFold-5)
(`read_fold_spec`, through `tree_lib.parse_spec_h1`), with no agent: `write_spec_fold` bumps the status header's
rev to the departed `N` plus one and its date to the newest record's file-name date, and appends one entry after
the Revision log's last non-blank line, `derive_fold_line`'s `- rev-<N+1> · <date> · <scope> · fold: <clause>,
per <stem>[, <stem>]; no design change.` wrapped at `FOLD_WIDTH`, the scope the `§n`, `ACn` and `Sn` tokens of
the records' `Departs from` tails or else the log's own section number, the clause `--says` or `FOLD_CLAUSE`.
It writes no other byte, each line keeping its own ending: the header keeps its own, and each entry line takes
the ending of the line it follows. It commits nothing and renders no index. It folds only its own unit's
revision, a `Departs from` of `<unit>@rev-<N>` for the file name's unit; THE ADDRESS ROUTES, another unit,
another build's unit, a build slug or a clause, each exit 1 with one `FOLD_KEY` line naming the address, for
the spec writer. It admits only a record reading `Hand-off: spec-revised` with `Risk` editorial or additive,
the one hand-off saying the spec's text already moved; any other record exits 1 with one `FOLD_KEY` line
naming it. Its steps run in order: the record reads, the two-unit and two-build checks, the spec lookup, the
already-folded check, routing, then the checks only its own write needs. Exit 2 refuses through one helper,
each reason a `FOLD_REFUSALS` row, naming the record or the spec: an unreadable, misnamed or malformed record, a
path outside the root, records of two units, builds or departed revisions, no spec or two, no status header or
Revision log, a header rev other than `N`, a log naming some of the stems, an unnumbered log with no scope token,
and a `--says` blank or spanning lines. Exit 3 is a retry, every stem already named, a routed record's
included. Every exit but 0 writes nothing. NOT CHECKED: that the spec already carries each record's `After`,
and the record's approval. `--fixture --plant fold` replays dFreeFlow's fold of deviation 15 from this
repository's objects, printing `PASS fold replay`, or skips that replay aloud where they are absent, printing
`SKIP fold replay` and no replay PASS line; and prints `PASS fold refusals` over its synthetic cases, which
stage every address route, the digit-boundary rule, the section-number fallback, a mixed-ending spec and every
`FOLD_REFUSALS` key, cross-checked against the keys the verb passes.

`build_records.py read <path>` prints one record's fields and every refusal: exit 0 well-formed, 1 malformed,
2 an unreadable path or a pending kind. A kind with a reader of its own is read by it; `exception` by
`read_exception`; every other kind, `widen`, `leg-tail`, `flake` and `gate-health` among them, by
`read_record` and its `KINDS` entry alone.

ONE KIND LIST (PLAY-dOrderedCharter-42 S2): `KINDS`' keys are `tree_lib.TYPED_RECORD_KINDS`, the kinds the
bindings reader admits and joins to their file names, and an import whose table differs from that tuple
raises naming each kind. A kind whose fields a later unit owns holds a declared-pending entry,
`{"pending": "<unit id>"}`, which `read` and `write_record` each refuse naming the unit, the second before
any write; `--fixture --plant pending-kind` stages one in a copy of this module. `build_records.py --fixture --plant typed-kinds` writes one record of every typed
kind into a scratch git repository, through `new <kind>` where the kind has a door and `write_record`
otherwise, asserts `tree_lib.read_bindings` reads each `bound` and `gen_build_index.py --print-bindings`
prints no `A` row, and asserts no door takes another door's flags: exit 0 PASS, 1 FAIL naming each failure.
It also holds a `feature-design` record, untyped, to the same two reads, and a `fork` record whose `Class` is
outside its closed set to that one refusal (TOOL-dIndexedDesign-32), a `-diff-<n>.md` record bound `research` to
its `malformed` reading (TOOL-dIndexedDesign-34), the repeatable fields to `check_repeat_plant`, and the overlap
record's pair rows and its number beside an untracked one to `check_overlap_plant` (TOOL-dIndexedDesign-46).
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import os
import pathlib
import re
import subprocess
import sys
import textwrap

sys.dont_write_bytecode = True

KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
from design_lib import read_design_conf, read_tracked_builds  # noqa: E402  the tracked population
from tree_lib import RED_FIX_TRAILER, TYPED_RECORD_KINDS, parse_leg_rows  # noqa: E402  the reader's kind list, this table's keys
from tree_lib import unfenced_lines  # noqa: E402  the kit's one fence reader
from id_grammar import SlugPattern  # noqa: E402  the slug grammar, bound at first use (TOOL-dTotalRecall-5 S7)
from record_causes import ACT_RE  # noqa: E402  the act id's one compiled form (TOOL-dWellOiledMachine-35)

FX_REMOTE = "ori" "gin"   # the fixtures' remote, assembled as the remote-literals gate assembles its own
FIELD_KEY = r"[A-Z][a-z-]+(?: [a-z]+)?"                        # a field's name, whole (TOOL-dTotalRecall-121 S1)
FIELD = re.compile(r"^- \*\*(" + FIELD_KEY + r"):\*\* (.+)$")     # the instrument deviations.py's
ID = SlugPattern(lambda g: r"[A-Za-z]+-(?:" + g.slug_class + r")-\d+")   # a unit id, its slug the grammar's
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SLUG = SlugPattern(lambda g: g.BUILD_SLUG_RE.pattern)       # a build slug, every grammar one was minted under
PRINCIPLE = re.compile(r"^principle\.p[1-9]\d*$")
SEG = r"[a-z0-9][a-z0-9-]*"                                    # one segment of a tag, and one disposition word
TAG = SEG + r"(?:\." + SEG + r")+"
PIN = re.compile(TAG + r"@[0-9a-f]{8}")
FORGED_FIELD = re.compile(r"^\s*\*\*[A-Za-z][A-Za-z-]*(?: [a-z]+)?:\*\*")   # a value that would read as a field
CHANGE_ACTIONS = ("add", "edit", "remove", "rename", "split")   # the one list `instructions_edit.WRITE_VERBS` reads
ENDING_ACTIONS = ("remove", "rename", "split")                   # those that end a tag and so name a `Successor`
CHANGE_MARKS = ("editorial", "semantic")
OVERRIDE_TAKEN = ("explicit-override", "live-owner-wins")   # the `charter.override` values an override is taken under
PROOF = re.compile(r"tty-cli|none — \S.*")
DOOR_PROOF = "none — stand-in door"
DISPOSITION_CHANNELS = ("mailbox", "terminal", "prompt")   # where the owner answered a held item
ACCEPTANCE_WRITERS = ("executor", "stand-in")   # who re-ran an acceptance record's commands
RECOMMEND_SCORES = ("review", "no-review", "unarmed", "none")   # a recommendation's score, or a role's verdict
RECOMMEND_BINDS = ("yes", "no")
#: one re-run command of an acceptance record: its exit (an integer, or `timeout`), the first twelve hex
#: digits of the SHA-256 of its combined output, and the command as run
RUN_LINE = re.compile(r"run · (?P<exit>-?\d+|timeout) · (?P<hash>[0-9a-f]{12}) · (?P<command>\S.*)")
PROBE_KINDS = ("verification", "reproduction", "experiment")   # a probe's kind, closed (TOOL-dPlacedRequest-7)
#: a probe's verdict, closed per its kind
PROBE_VERDICTS = {"verification": ("confirmed", "refuted", "inconclusive", "unrunnable"),
                  "reproduction": ("confirmed", "refuted", "inconclusive", "unrunnable"),
                  "experiment": ("measured", "within-noise", "aborted", "unrunnable")}
PROBE_JUDGED = ("computed", "claimed")   # how a probe's judgment was reached, a fact beside its verdict
#: a shape-run record's `Kind`, the review forms' and the act form's (TOOL-dWellOiledMachine-962 S1)
SHAPE_KINDS = ("diff-review", "spec-audit", "act")
#: a review exit's closed words on its `review-shape` line (TOOL-dTotalRecall-11), which `shape_run.SHAPE_RE`
#: compiles from: the review's kind, its intensity and the stage it reached
SHAPE_LINE_KINDS = ("diff-review", "spec-audit")
SHAPE_INTENSITIES = ("full", "light")
SHAPE_STAGES = ("find", "verify", "synth")
#: what each `Kind`'s form requires beyond the kind's `required`
SHAPE_FORM_FIELDS = {**{k: ("Round", "Intensity", "At", "Raw", "Confirmed", "Refuted", "Unverified", "Blocker",
                            "High", "Medium", "Low") for k in SHAPE_LINE_KINDS},
                     "act": ("Workflow", "Shape", "Shape-match", "Act")}
#: every field an act form may carry, in record order
SHAPE_ACT_FIELDS = ("Kind", "Workflow", "Shape", "Shape-match", "Variant", "Effort", "Rerun", "Agents", "Efforts",
                    "Out-tokens", "Act", "Caused-by")
#: an act form's value grammars; a field absent here is one line, the door's own rule
SHAPE_ACT_VALUES = {"Shape": re.compile(r"[0-9a-f]{12}"), "Rerun": re.compile(r"\d+"), "Agents": re.compile(r"\d+"),
                    "Out-tokens": re.compile(r"\d+|unknown"), "Act": ACT_RE}
METHOD_MARKS = ("judge claimed", "visual")   # a method entry's optional trailing fields
#: one entry of a probe's method: the predicted `<exit>:<hash12>`, the command, which never holds the field
#: separator, then any of `METHOD_MARKS`, each after a ` · `
METHOD_LINE = re.compile(r"- method · (?P<exit>-?\d+|timeout):(?P<hash>[0-9a-f]{12}) · (?P<command>(?:(?! · )\S)"
                         r"(?:(?! · ).)*)(?P<marks>(?: · (?:judge claimed|visual))*)")

# kind -> its required fields, its closed sets, `(field, allowed values)` in refusal order, its `repeatable` fields, and,
# optional, `example`, a value the kind's check passes for each field with a pattern of its own, which the record door's
# `--help` prints (TOOL-aStraightErrand-2)
KINDS = {
    "deviation": {
        "required": ("Departs from", "Hand-off", "Before", "After", "Cause", "Reason", "Evidence", "Risk",
                     "Approver", "Follow-through", "Caused-by"),
        "closed": (("Hand-off", ("design-to-spec", "design-revised", "spec-revised", "spec-to-code",
                                 "code-to-record")),
                   ("Cause", ("design defect", "owner ruling", "builder discovery", "review finding", "external")),
                   ("Risk", ("editorial", "additive", "stricter", "loosening", "breaking"))),
        "example": {"Departs from": "<unit id>@rev-1", "Follow-through": "usage spec-revised"},
    },
    "exception": {
        "required": ("Principle", "Excuses", "Reason", "Caused-by"),
        "closed": (),
    },
    "override": {
        "required": ("Rule", "Words", "Session", "Value", "Caused-by"),
        "closed": (("Value", OVERRIDE_TAKEN),),
    },
    "change": {
        "required": ("Unit", "Action", "Before", "After", "Mark", "Proof", "Caused-by"),
        "closed": (("Mark", CHANGE_MARKS), ("Action", CHANGE_ACTIONS)),
    },
    "red-fix": {
        "required": ("Leg", "Red line", "Files", "Commit", "Rerun", "Caused-by"),
        "closed": (),
    },
    "disposition": {
        "required": ("Item", "Disposition", "Channel", "Caused-by"),
        "closed": (("Channel", DISPOSITION_CHANNELS),),
    },
    "acceptance": {
        "required": ("Sha", "Writer", "Caused-by"),
        "closed": (("Writer", ACCEPTANCE_WRITERS),),
    },
    "transition": {
        "required": ("Build", "From", "To", "Item", "Sha"),
        "closed": (),
    },
    "recommendation": {
        "required": ("Stage", "Score", "Source", "Binds", "Reason", "Role", "Caused-by"),
        "closed": (("Score", RECOMMEND_SCORES), ("Binds", RECOMMEND_BINDS)),
    },
    "widen": {   # TOOL-dWitnessedBar-14 S5: written by the ratchet pack's `ratchet.py widen`, no `new` door
        "required": ("Population", "Keys", "Reason", "Caused-by"),
        "closed": (),
    },
    "leg-tail": {   # TOOL-dWitnessedBar-25 S6: written by the run-gates kit's `keep_tails.py`, no `new` door;
        # the tail itself is one fenced block after the fields
        "required": ("Leg", "Hash", "Run", "Sha", "Cause"),
        "closed": (),
    },
    "flake": {   # TOOL-dWitnessedBar-8 S3: written by the run-gates kit's `verdict_flow.py flakes`, no `new` door;
        # one TAB row per executed leg in a fenced block after the fields
        "required": ("Run", "Ended", "Sha", "Tree", "Legs"),
        "closed": (),
    },
    "gate-health": {   # TOOL-dWitnessedBar-1 S4: written by the drift kit's `drift_report.py --gate-health --write`,
        # no `new` door
        "required": ("Measured", "Verdicts", "Legs"),
        "closed": (),
    },
    "card": {
        "required": ("Build", "Step", "Ref"),
        "closed": (),
    },
    "probe-trigger": {
        "required": ("Cause", "Asker", "Subject", "At", "Key"),
        "closed": (),
    },
    "probe": {
        "required": ("Sha", "Kind", "Question", "Losing", "Asker", "Trigger"),
        "closed": (("Kind", PROBE_KINDS), ("Judged", PROBE_JUDGED), ("Writer", ACCEPTANCE_WRITERS)),
    },
    "stream-plan": {   # TOOL-dTotalRecall-25 S6: one TOML fence, no field; `record_kinds.check_stream_plan` grades it
        "required": (),
        "closed": (),
    },
    "shape-run": {   # TOOL-dTotalRecall-11: one review exit's `review-shape` line or one act's row, written by
        # `gov_record.py new shape-run`; the fields both forms carry, `check_shape_run_fields` each form's rest
        "required": ("Kind", "Agents", "Out-tokens", "Caused-by"),
        "closed": (("Kind", SHAPE_KINDS), ("Intensity", SHAPE_INTENSITIES), ("At", SHAPE_STAGES)),
    },
    "mailbox-message": {   # KICK-dKeptSession-5 S12: written by the loop kit's transition writer, no `new` door;
        # the message's body is one fenced block after the fields
        "required": ("Id", "From", "To", "Kind", "Subject", "Answers", "State", "Reply", "Ref"),
        "closed": (),
    },
    "act": {   # TOOL-dWellOiledMachine-32 S7: one role act, written once at its exit by `gov_record.py new act`
        "required": ("Act", "Item", "Work-order", "Harness", "Session", "Node", "Cause", "Epoch", "Transcript",
                     "Tokens-in", "Tokens-out", "Wall"),
        "closed": (),
    },
    "quiesce": {   # TOOL-dWellOiledMachine-58 S8: one `--quiesce` of a build, written by `gov_record.py new quiesce`;
        # `Unit-leases` one `<ref> ack <id>` or `<ref> ceiling <utc>` per held unit lease, `; ` between, or `none`
        "required": ("Build", "Request", "Unit-leases", "Ceiling-hours"),
        "closed": (),
    },
    "census": {   # TOOL-dLinkedLibrary-8 S1: one practice of an adopter's tree, written by `adopt census` through
        # `gov_record.py new census`; `State` is `importable` or `refused: <why>`, so no closed set holds it
        "required": ("Class", "Practice", "Instances", "Paths", "Rank", "State", "Taken at", "Caused-by"),
        "closed": (),
    },
    "ruling": {   # TOOL-dLinkedLibrary-8 S1: the owner's ruling on one census record or one routed candidate,
        # written by `adopt practices --rule` or `adopt decisions --ratify` through `gov_record.py new ruling`
        "required": ("Subject", "Ruling", "Ruled by", "Reason", "Caused-by"),
        "closed": (("Ruling", ("import", "translate", "alongside", "retire", "ratified", "declined")),
                   ("Ruled by", ("owner",))),
    },
    "fork": {   # TOOL-dIndexedDesign-32 S1: one resolved fork of a spec, written by hand; `design_lib.py --decompose` joins it
        "required": ("Fork", "Level", "Class", "Resolver", "Options", "Pick"),
        "closed": (("Level", ("unit", "feature")), ("Class", ("fact", "preference", "goal")),
                   ("Resolver", ("agent", "owner"))),
    },
    "diff": {   # TOOL-dIndexedDesign-34 S1: a feature's interface changes, written by `design_lib.py --reentry --write`
        "required": ("Feature", "Base", "Head", "Change", "Affected", "Triggers", "Level", "Route"),
        "closed": (("Level", ("unit", "feature")),),
        "repeatable": ("Change",),
    },
    "inventory": {   # TOOL-dIndexedDesign-34 S1: written by hand; `gen_build_index.py --inventory` joins it
        "required": ("Input", "Of", "Verdict"),
        "closed": (),
        "repeatable": ("Of", "Verdict"),
    },
    "overlap": {   # TOOL-dIndexedDesign-38 S10: a build's cross-build overlaps, written by `design_lib.py --overlaps --record`
        "required": ("Policy", "Read at"),
        "closed": (),
    },
}
if set(KINDS) != set(TYPED_RECORD_KINDS):
    raise ImportError("build_records: the kind table and tree_lib.TYPED_RECORD_KINDS differ on "
                      + ", ".join(sorted(set(KINDS) ^ set(TYPED_RECORD_KINDS))))
DOORS = ("exception", "change", "override", "red-fix", "disposition", "recommendation")  # the kinds `new <kind>` writes; every other kind is `write_record`'s alone
PLANTS = ("typed-kinds", "pending-kind", "red-fix-join", "red-fix-rerun", "red-fix-seen", "recommendation", "ask-door",
          "door-header", "node-writer", "fold", "override-reds")
#: THE SPEC FOLD (TOOL-dQuickFold-1): the revision-log entry's wrap width, the one width that reproduces every
#: multi-line entry of dFreeFlow spec 3's section 9; the default clause, never a copy of a record's `After`; and
#: the one stable line a caller keys on to route a record to the spec writer
FOLD_WIDTH = 98
FOLD_CLAUSE = "the spec already carries each record's After"
FOLD_KEY = "the spec writer folds it"
FOLD_SAY = "build-records: fold · "
FOLD_ADMITS = (("Hand-off", "hand", ("spec-revised",)), ("Risk", "risk", ("editorial", "additive")))
# group 1 is the ordinal a record naming no section is folded under: a tagged heading holds none, so such a
# record takes the `no-scope` refusal (TOOL-dIndexedDesign-9 S8)
FOLD_LOG = re.compile(r"^## (?:(\d+)\. |\[section[.]revision-log\] )?Revision log\s*$")
FOLD_SCOPE = re.compile(r"(?<![A-Za-z0-9])(?:§\d+|AC\d+|S\d+)(?![A-Za-z0-9])")   # a scope token of a `Departs from` tail
#: THE SPEC FOLD (TOOL-dQuickFold-5 S4): every exit-2 reason of `write_spec_fold`, keyed by name, its
#: values `str.format` fields; the fold plant stages each key and cross-checks the set against the verb
FOLD_REFUSALS = {
    "says": "--says is blank or spans lines: the entry's clause is one line",
    "outside": "lies outside the root {root}",
    "not-deviation": "is no deviation record: its name is not <date>-build-<unit id>-deviation-<n>.md in a "
                     "build's build/ folder",
    "unreadable": "cannot be read: {exc}",
    "malformed": "is malformed: {field} {why}",
    "two-units": "records of two units: {first} in {first_path}, {other} in {other_path}",
    "two-builds": "records of two builds: {first} in {first_path}, {other} in {other_path}",
    "two-revs": "records of two departed revisions: {first} in {first_path}, {other} in {other_path}",
    "spec-count": "{count} specs under the {build} build's spec/ folder define {unit}, not one{listed}",
    "no-header": "holds no status header",
    "no-log": "holds no Revision log heading",
    "partial": "its Revision log names {named} and not {unnamed}",
    "header-rev": "the header reads rev-{header} and the records depart from rev-{rev}",
    "no-scope": "no record names a section and its Revision log heading is unnumbered",
}
SHA40 = re.compile(r"[0-9a-f]{40}")
#: how many taken `<n>` the mint steps past before it refuses (TOOL-dTotalRecall-43 S43), a bound, not a measure
MINT_RETRIES = 64
SAY_JOIN = "build-records: red-fix join"
SAY_SEEN = "build-records: red-fix seen"
#: the bar runner's gate ledger, a file of the worktree's own git dir, and the two `Rerun` forms derived from it
#: (TOOL-dLinkedLibrary-112 S2): `read_rerun` parses them, and any other text is legacy
GATE_LEDGER = "gate-ledger.tsv"
GREEN_STATUSES = ("ok", "retried")
RERUN_GREEN = re.compile(r"green · run (\S+) · head ([0-9a-f]{40})")
RERUN_OWED = re.compile(r"OWED · (VERIFYING) · (\S.*)")
#: the rules whose override leaves a bar unproven (TOOL-aQueuedLanding-2), the run ids that judged less than a
#: bar: a pass's quick checks, `pass_legs.py`'s PASS_RUN_PREFIX, and one paid leg, `unattended.sh`'s write_ledger_row,
#: and the verdicts of a run record that finished: `run-gates.sh` also writes REFUSED and TREE MOVED, which judged nothing
BAR_RULES = ("practice.bar", "practice.land")
PARTIAL_RUNS = ("pass-", "pay-")
BAR_VERDICTS = ("GREEN", "RED", "HOST")
#: PLAY-dOrderedCharter-55 S8's `pending-kind`: the exception kind's entry staged pending, in a copy of this module
PENDING_ENTRY = ('    "exception": {\n        "required": ("Principle", "Excuses", "Reason", "Caused-by"),\n'
                 '        "closed": (),\n    },\n', '    "exception": {"pending": "ARCH-tKinds-9"},\n')


def derive_stem(kind):
    """A `kind` record's stem as a regex, its `<n>` following."""
    return r"\d{4}-\d{2}-\d{2}-build-" + ID.pattern + "-" + re.escape(kind) + "-"


def derive_record_name(kind):
    """The name grammar of a `kind` record in a build's `build/` folder, `build` and `n` its groups."""
    return re.compile(r"(?:^|/)builds/(?P<build>[^/]+)/build/" + derive_stem(kind) + r"(?P<n>\d+)\.md$")


def render_record_name(day, unit, kind, n):
    """The file name `derive_record_name` reads, of one record: every writer and finding that names a file asks here."""
    return f"{day}-build-{unit}-{kind}-{n}.md"


def read_record(path, text, kind, check_line=None, check_fields=None):
    """-> (fields, malformed, name match) for one `kind` record. `check_line(key, value, next line)` returns
    the refusals of one field as it is read, `check_fields(fields)` those of the whole record before the
    `Caused-by` rule; both are a kind's own rules. A field the kind names `repeatable` reads as the list of its
    values in file order, whatever their count, and any other as a string."""
    lines = text.replace("\r\n", "\n").split("\n")
    spec = KINDS[kind]
    fields, bad, seen = {}, [], {}
    for n, ln in enumerate(lines):
        m = FIELD.match(ln)
        if not m:
            continue
        key, value = m.group(1), m.group(2).strip()
        many = key in spec.get("repeatable", ())
        if key in seen and not many:
            bad.append((key, f"is given twice, at lines {seen[key]} and {n + 1}"))
            continue
        seen[key] = n + 1
        fields[key] = [*fields.get(key, ()), value] if many else value
        if check_line:
            bad += check_line(key, value, lines[n + 1] if n + 1 < len(lines) else "")
    name = derive_record_name(kind).search(path)
    if not name:
        bad.append(("file name", f"is not <date>-build-<unit id>-{kind}-<n>.md in a build's build/ folder"))
    bad += [(k, "is missing") for k in spec["required"]
            if k not in fields or isinstance(fields[k], list) and not any(fields[k])]
    for key, allowed in spec["closed"]:
        if key in fields and fields[key] not in allowed:
            bad.append((key, f"{fields[key]} is outside {' · '.join(allowed)}"))
    if check_fields:
        bad += check_fields(fields)
    if "Caused-by" in fields and not re.fullmatch(r"`?[^\s`]+`?", fields["Caused-by"]):
        bad.append(("Caused-by", f"{fields['Caused-by']} is not one id"))
    return fields, bad, name


def read_records(root, conf, kind, reader):
    """Every TRACKED `<MEMORY_ROOT>/builds/*/build/*-<kind>-*.md`, sorted by path, each read by `reader(rel,
    text)` from its working copy, a dict carrying `build`, `n` and `malformed`; two files of one build at
    one `<n>` are each malformed, naming the other. A tracked path absent from the working tree is absent."""
    memory_root = (conf.get("MEMORY_ROOT") or "memory").strip().strip("/")
    glob = re.compile(re.escape(memory_root) + r"/builds/[^/]+/build/[^/]*-" + re.escape(kind) + r"-[^/]*\.md")
    # PLAY-dOrderedCharter-70 S4: a typed kind selects by its own name grammar, so `<kind>-plan-<n>.md` of another
    # kind is never read as one; the deviation kind keeps its instrument's glob, its one explicit exception.
    named = derive_record_name(kind) if kind != "deviation" else None
    keep = (lambda p: named.search(p)) if named else glob.fullmatch
    records = []
    for rel in sorted(p for p in read_tracked_builds(root, memory_root) if keep(p)):
        p = pathlib.Path(root, rel)
        if p.is_file():
            records.append(reader(rel, p.read_bytes().decode("utf-8", "replace")))
    shared = {}
    for r in records:
        if r["n"] is not None:
            shared.setdefault((r["build"], r["n"]), []).append(r)
    for (_b, n), group in shared.items():
        for r in group if len(group) > 1 else ():
            others = ", ".join(o["path"] for o in group if o is not r)
            r["malformed"].append(("file name", f"shares {kind}-{n} with {others}"))
    return records


# -------------------------------------------------------------------------------- the flake kind's body
def read_flake_body(text):
    """[(leg, first rc, re-run rc or -)], the TAB rows of a flake record's body (TOOL-dWitnessedBar-1 S7)."""
    return [tuple(ln.split("\t")) for ln in text.replace("\r\n", "\n").split("\n") if ln.count("\t") == 2]


def derive_flaked(first, rerun):
    """True where a flake row flaked: its first rc a non-zero integer and its re-run rc 0."""
    return first not in ("0", "-") and first.lstrip("-").isdigit() and rerun == "0"


# -------------------------------------------------------------------------------- the exception kind
def check_exception_fields(fields):
    """The exception kind's own field rules: `Principle` a principle tag, `Expires` a date."""
    bad = []
    if "Principle" in fields and not PRINCIPLE.match(fields["Principle"].strip("`")):
        bad.append(("Principle", f"{fields['Principle']} is not a principle.p<n> tag"))
    if "Expires" in fields and not DATE.match(fields["Expires"]):
        bad.append(("Expires", f"{fields['Expires']} is not a YYYY-MM-DD date"))
    return bad


def read_exception(path, text):
    """One exception record: its fields, keyed for the core gates, and `malformed`."""
    fields, bad, name = read_record(path, text, "exception", check_fields=check_exception_fields)
    return {"id": pathlib.PurePosixPath(path).stem, "path": path,
            "build": name.group("build") if name else None, "n": int(name.group("n")) if name else None,
            "principle": fields.get("Principle", "").strip("`"), "excuses": fields.get("Excuses", "").strip("`"),
            "reason": fields.get("Reason"), "expires": fields.get("Expires"), "caused_by": fields.get("Caused-by"),
            "malformed": bad}


def read_exceptions(root, conf=None):
    """The exception register: every tracked exception record of `root`, read by `read_exception`."""
    return read_records(root, read_design_conf(root) if conf is None else conf, "exception", read_exception)


def write_exception(root, build, unit, principle, excuses, reason, expires=None, today=None):
    """The stand-in door: the next exception record of `build`, written under `root`'s own memory tree.
    -> its repo-relative path. Every value is validated here, the write boundary; a refusal is ValueError."""
    for name, value in (("--excuses", excuses), ("--reason", reason)):
        if not value or not value.strip():
            raise ValueError(f"{name} is one non-empty line")
    if not PRINCIPLE.match(principle):
        raise ValueError(f"--principle {principle!r} is not a principle.p<n> tag")
    if expires is not None and not DATE.match(expires):
        raise ValueError(f"--expires {expires!r} is not a YYYY-MM-DD date")
    fields = [("Principle", principle), ("Excuses", excuses), ("Reason", reason)]
    if expires is not None:
        fields.append(("Expires", expires))
    fields.append(("Caused-by", unit))
    return write_record(root, build, unit, "exception", f"{principle} excused for {excuses}", fields, today)


# -------------------------------------------------------------------------------- the change kind
def check_change_fields(fields):
    """The change kind's own field rules: `Unit` a tag, the pin shapes, `Proof`, and `Successor` on an ending
    action alone: one tag on a rename, `none` on a removal, a list on a split, whose `After` holds one pin per
    successor in that order."""
    bad = []
    action, heir = fields.get("Action"), fields.get("Successor")
    if "Unit" in fields and not re.fullmatch(TAG, fields["Unit"]):
        bad.append(("Unit", f"{fields['Unit']} is no tag"))
    for key in ("Before", "After"):
        pins = fields.get(key, "none").split(",") if key == "After" and action == "split" else [fields.get(key, "none")]
        bad += [(key, f"{p} is neither none nor <tag>@<hash8>") for p in pins if p != "none" and not PIN.fullmatch(p)]
    if "Proof" in fields and not PROOF.fullmatch(fields["Proof"]):
        bad.append(("Proof", f"{fields['Proof']} is neither tty-cli nor none — <value>"))
    if action not in ENDING_ACTIONS:
        if heir is not None:
            bad.append(("Successor", f"is given on {action}, which ends no tag"))
        return bad
    if heir is None:
        return bad + [("Successor", f"is missing on {action}")]
    heirs = heir.split(",")
    if action == "remove" and heir != "none":
        bad.append(("Successor", f"{heir} on a removal, which is none"))
    if action != "remove" and not all(re.fullmatch(TAG, h) for h in heirs):
        bad.append(("Successor", f"{heir} is no tag or comma list of tags"))
    if action == "rename" and len(heirs) != 1:
        bad.append(("Successor", f"{heir} on a rename, which is one tag"))
    if action == "split" and [p.split("@")[0] for p in fields.get("After", "").split(",")] != heirs:
        bad.append(("After", f"{fields.get('After')} is not one pin per successor of {heir}, in its order"))
    return bad


def read_change(path, text):
    """One change record: its fields under their own names, the mapping `derive_status` reads, and `id`, `path`,
    `date`, `build`, `n` and `malformed`."""
    fields, bad, name = read_record(path, text, "change", check_fields=check_change_fields)
    stem = pathlib.PurePosixPath(path).stem
    return {**fields, "id": stem, "path": path, "date": stem[:10], "build": name.group("build") if name else None,
            "n": int(name.group("n")) if name else None, "malformed": bad}


def read_changes(root, conf=None):
    """The change register: every tracked change record of `root`, by date, build and `<n>` as a number."""
    records = read_records(root, read_design_conf(root) if conf is None else conf, "change", read_change)
    return sorted(records, key=lambda r: (r["date"], r["build"] or "", r["n"] or 0))


def write_change(root, build, unit, tag, action, mark, before, after, proof, successor=None, promoted_from=None,
                 today=None, lines=()):
    """The one writer of a change record, under `root`'s own memory tree. -> its repo-relative path. Every value
    is validated here, the write boundary; a refusal is ValueError. `lines`, written after the fields, are
    `write_record`'s, as the acceptance kind's are: the loop kit's flow proposal holds its row there
    (TOOL-dDeclaredLoop-28)."""
    fields = [("Unit", tag), ("Action", action), ("Before", before), ("After", after), ("Mark", mark)]
    fields += [("Successor", successor)] * (successor is not None)
    fields += [("Proof", proof)] + [("Promoted-from", promoted_from)] * (promoted_from is not None)
    fields.append(("Caused-by", unit))
    spec, held = KINDS["change"], dict(fields)
    bad = [f"{k} is one non-empty line" for k, v in fields if not v or not v.strip()]
    bad += [f"{k} {held[k]} is outside {' · '.join(allowed)}" for k, allowed in spec["closed"] if held[k] not in allowed]
    bad += [f"{k} {why}" for k, why in check_change_fields(held)]
    if bad:
        raise ValueError("; ".join(bad))
    return write_record(root, build, unit, "change", f"{action} {tag}", fields, today, lines)


# -------------------------------------------------------------------------------- the override kind
def check_override_fields(fields):
    """The override kind's own field rule: `Rule` the tag of the rule set aside."""
    rule = fields.get("Rule", "").strip("`")
    return [("Rule", f"{fields['Rule']} is no tag")] if "Rule" in fields and not re.fullmatch(TAG, rule) else []


def read_override(path, text):
    """One override record: its fields under their own names, and `id`, `path`, `build`, `n` and `malformed`."""
    fields, bad, name = read_record(path, text, "override", check_fields=check_override_fields)
    return {**fields, "id": pathlib.PurePosixPath(path).stem, "path": path,
            "build": name.group("build") if name else None, "n": int(name.group("n")) if name else None,
            "malformed": bad}


def read_override_value(root):
    """`charter.override` at `root`'s landed revision, through the policy kit's `policy.py get`, found beside
    this kit since a kit imports no sibling. ValueError where no policy kit answers or the reader refuses."""
    from tree_lib import read_policy_value   # noqa: E402  the kit's one policy read (TOOL-aNimbleMend-8 S7)
    try:
        return read_policy_value("charter.override", root)
    except LookupError as exc:
        raise ValueError(f"charter.override cannot be read, so no override is recorded: {exc}") from None


def read_rule_tags():
    """The tags an override's `Rule` may name: each practice of the playbook kit's catalogue and each of its
    `<practice>.<rule>` tags, read beside this kit since a kit imports no sibling. ValueError where no
    catalogue reads."""
    import tomllib
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    try:
        path = resolve_kit_dir("playbook", "practices.toml", KIT) / "practices.toml"
        rows = tomllib.loads(path.read_text(encoding="utf-8")).get("practice") or []
    except (LookupError, OSError, ValueError) as exc:
        raise ValueError(f"no practice catalogue reads, so no --rule can be checked: {exc}") from None
    return {r.get("tag") for r in rows} | {f"{r.get('tag')}.{n}" for r in rows for n in r.get("rules") or ()}


def write_override(root, build, unit, rule, words, session, today=None):
    """The stand-in door: the next override record of `build`, written under `root`'s own memory tree, its
    `Value` the key's at the landed revision. -> its repo-relative path. Every value is validated here, the
    write boundary; a refusal, `absolute` among them, is ValueError."""
    for name, value in (("--words", words), ("--session", session)):
        if not value or not value.strip():
            raise ValueError(f"{name} is one non-empty line")
    if not re.fullmatch(TAG, rule or ""):
        raise ValueError(f"--rule {rule!r} is no tag")
    if rule not in read_rule_tags():
        raise ValueError(f"--rule {rule} names no practice or practice rule of the practice catalogue")
    value = read_override_value(root)
    if value not in OVERRIDE_TAKEN:
        raise ValueError(f"charter.override is {value}: the charter outranks every live instruction and no "
                         f"override is taken")
    fields = [("Rule", rule), ("Words", words), ("Session", session), ("Value", value), ("Caused-by", unit)]
    return write_record(root, build, unit, "override", f"{rule} set aside by the owner", fields, today)


def write_owed_ask(root, build, unit, rule):
    """The reds an override of `rule` leaves, filed as one ask of `build` through the ask door
    (TOOL-aQueuedLanding-2). -> the one line to print, or an empty string where `rule` is none of `BAR_RULES`.
    It never raises: the override record is already on disk, and a caller that retried on a failure would
    write a second one, so every failure is a NOT FILED line that carries the ask's text, in the whole command
    that files it where this tree's backlog is the one the door writes."""
    if rule not in BAR_RULES:
        return ""
    import contextlib
    import io
    import shlex
    text, said, why = f"OWED REDS of the override of {rule} for {unit}.", io.StringIO(), ""
    mode, flags = "", []
    try:
        import backlog             # noqa: E402  the mode's one reader and the sibling resolver
        import gov_record          # noqa: E402  the ask door, imported here since it imports this module
        import routed_commits      # noqa: E402  imported here so no cycle forms at load
        from id_grammar import parse_id_parts   # noqa: E402  the one id parser
        head = routed_commits.run_git(root, "rev-parse", "HEAD").decode("utf-8", "replace").strip()
        rows = read_ledger_rows(root)
        # sorted, so a ledger rewritten in another order gives the same text and so the same content key
        red = [f"{leg} {row['status']} at {row['head'][:8]}" for leg, row in sorted(rows.items())
               if row and row["status"] not in GREEN_STATUSES]
        verdicts = check_bar_judged(root, head, rows)
        unread = f"{sum(row is None for row in rows.values())} unreadable ledger row(s)"
        if verdicts == {"GREEN"} and not red:
            return f"build-records: owed reds · none, the bar at {head[:8]} left no leg red · {unread}"
        whole = "" if verdicts == {"GREEN"} else (" A whole bar at that commit was not green, so the whole bar is owed."
                                                  if verdicts else " No bar judged that commit, so the whole bar is owed.")
        text = (f"OWED REDS of the override of {rule} for {unit} at {head[:8]}." + whole
                + (" Red at its newest ledger row: " + ", ".join(red) if red else ""))
        mode = backlog.read_conf(read_design_conf(root)).mode
        if mode != "builds":
            raise ValueError(f"{backlog.MODE_KEY} is {mode}, so this tree keeps no BACKLOG.md")
        try:
            top = next(up for up in KIT.parents if (up / ".git").exists())
            runner = backlog.resolve_kit_dir("run-gates", "run-gates.sh", KIT) / "run-gates.sh"
            bar = f"GATE_FULL=1 bash {runner.relative_to(top).as_posix()}"
        except (LookupError, StopIteration, ValueError):
            bar = "the whole merge bar"
        flags = ["--build", build, "--family", parse_id_parts(unit, root)[0], "--text", text,
                 "--sev", "HIGH", "an override set the bar aside, so nothing else holds what it left red",
                 "--clause", "accept", f"{bar} at the landed tip or a descendant is green, and each leg named here reads ok",
                 "--keep", "the reds are this build's own debt, filed with its override"]
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            rc = gov_record.write_new_ask(root, flags)
    except (Exception, SystemExit) as exc:   # noqa: BLE001  whatever stopped the filing, the record stands
        rc, why = None, "" if isinstance(exc, SystemExit) else str(exc) or type(exc).__name__
    last = (said.getvalue().strip().splitlines() or [""])[-1]
    if rc == 0:
        return f"build-records: owed reds · {last} · {len(red)} red · {unread}"
    if flags:   # the arguments the filing was handed, so the ask filed by hand has the key a later override derives
        door, top = KIT / "gov_record.py", pathlib.Path(root).resolve()
        door = door.relative_to(top) if door.is_relative_to(top) else door
        hand = f"once that is cured, file it with: {shlex.join(['python', door.as_posix(), 'new', 'ask', *flags])}"
    elif mode not in ("", "builds"):   # the door writes a BACKLOG.md, which such a tree does not read
        hand = f"file it in this tree's own backlog: {text}"
    else:
        hand = f"file it with gov_record.py new ask, which owes --build, --family, --sev, --clause accept and --keep: {text}"
    return (f"build-records: owed reds · NOT FILED · {' '.join((why or last or 'no reason was printed').split())} · "
            f"{hand}")


# -------------------------------------------------------------------------------- the red-fix kind
def read_red_fix(path, text):
    """One red-fix record: its fields under their own names, and `id`, `path`, `build`, `n` and `malformed`.
    Its own field rule: `Commit` is a full 40-hex sha."""
    fields, bad, name = read_record(
        path, text, "red-fix",
        check_fields=lambda f: [("Commit", f"{f['Commit']} is not a full 40-hex sha")]
        if "Commit" in f and not SHA40.fullmatch(f["Commit"]) else [])
    return {**fields, "id": pathlib.PurePosixPath(path).stem, "path": path,
            "build": name.group("build") if name else None, "n": int(name.group("n")) if name else None,
            "malformed": bad}


def read_git_file(root, rel):
    """The text of `rel` in `root`'s worktree git dir, where the bar runner keeps its ledger and its run records;
    an empty string for no git dir, no file or one that does not read."""
    import routed_commits   # noqa: E402  imported here so no cycle forms at load
    got = routed_commits.run_git(root, "rev-parse", "--absolute-git-dir", may_fail=True)
    if not got:
        return ""
    try:
        return (pathlib.Path(got.decode("utf-8", "replace").strip()) / rel).read_text(encoding="utf-8")
    except (OSError, ValueError):   # ValueError: bytes that are no UTF-8, or a name no path can hold
        return ""


def read_ledger_rows(root):
    """The gate ledger in `root`'s worktree git dir, by leg: `{"status", "run", "full", "head"}` from fields 3, 6, 7
    and 9 of the runner's nine-field grammar, `full` true where field 7 is `1`, the first row of a name deciding; None
    for a row short of the grammar, a run id that is not one token or a head that is not 40 hex, so no run or head
    reaches a record unchecked. Empty for no file or an unreadable one. A leg's name and status are as written, for
    the writer to check."""
    rows = {}
    for row in (ln.split("\t") for ln in read_git_file(root, GATE_LEDGER).splitlines() if ln.strip()):
        whole = len(row) >= 9 and re.fullmatch(r"\S+", row[5]) and SHA40.fullmatch(row[8])
        rows.setdefault(row[0], {"status": row[2], "run": row[5], "full": row[6] == "1", "head": row[8]} if whole else None)
    return rows


def check_bar_judged(root, head, rows):
    """The verdicts of the whole bars that judged the commit `head`, as a set; empty where none did. One row proves its
    own leg alone, so a row of `rows`, the map of `read_ledger_rows`, names such a bar only where all of these hold: it
    is at `head`; its `full` is true, which the runner writes under GATE_FULL on a clean tree that did not move; its run
    is none of `PARTIAL_RUNS`; and that run's record, `gate-run/<run>/verdict` beside the ledger, holds a verdict of
    `BAR_VERDICTS` and no `wall_breach`. A record the runner has swept is no proof, so the bar is then owed.
    THE RULE: HEAD is clear only where the set is not empty and every verdict in it is GREEN. Under a RED or HOST one
    the whole bar is owed whatever the rows say, because the ledger keeps one row a leg: a later run may have written
    over the red row, and a leg whose worker died never had one.
    WHAT IT DOES NOT CHECK: a leg that bar held back; a bar handed another manifest than this tree's; or a bar at `head`
    that is left out here, its rows all written over or its run cut by the wall, whose red another bar's GREEN then
    hides unless a row still holds it."""
    verdicts = set()
    for run in {row["run"] for row in rows.values() if row and row["head"] == head and row["full"]
                and not row["run"].startswith(PARTIAL_RUNS)}:
        record = dict(ln.partition("\t")[::2] for ln in read_git_file(root, f"gate-run/{run}/verdict").splitlines())
        if record.get("verdict") in BAR_VERDICTS and "wall_breach" not in record:
            verdicts.add(record["verdict"])
    return verdicts


def read_ledger_row(root, leg):
    """The gate ledger's row of `leg` as `read_ledger_rows` reads it; None for no row or one that does not read."""
    return read_ledger_rows(root).get(leg)


def derive_rerun(root, leg, sha):
    """The `Rerun` value of a red fix of `leg` at `sha`, from the ledger (TOOL-dLinkedLibrary-112 S1): the green
    form where the leg's last run is `ok` or `retried` at `sha` or a descendant of it that HEAD holds, and the
    OWED form, its reason naming which reading failed, everywhere else."""
    import routed_commits   # noqa: E402  imported here so no cycle forms at load
    row = read_ledger_row(root, leg)
    if row is None:
        return "OWED · VERIFYING · no ledger row for the leg"
    head8 = row["head"][:8]
    if row["status"] not in GREEN_STATUSES:
        return f"OWED · VERIFYING · its last run was {row['status']} at {head8}"
    if routed_commits.run_git(root, "merge-base", "--is-ancestor", sha, row["head"], may_fail=True) is None:
        return f"OWED · VERIFYING · its last green at {head8} does not follow the fix"
    if routed_commits.run_git(root, "merge-base", "--is-ancestor", row["head"], "HEAD", may_fail=True) is None:
        return f"OWED · VERIFYING · its last green at {head8} is not on HEAD"
    return f"green · run {row['run']} · head {row['head']}"


def read_rerun(value):
    """A red-fix record's `Rerun` value: `("green", run, head)`, `("owed", "VERIFYING", reason)`, or
    `("legacy", value)` for any other text, so a typed value never parses as green."""
    value = value.strip()
    if m := RERUN_GREEN.fullmatch(value):
        return ("green", m.group(1), m.group(2))
    if m := RERUN_OWED.fullmatch(value):
        return ("owed", m.group(1), m.group(2))
    return ("legacy", value)


def write_red_fix(root, build, unit, leg, red_line, commit, today=None):
    """The door: the next red-fix record of `build`, written under `root`'s own memory tree after the fix,
    its `Commit` the full sha `commit` resolves to and its `Files` that commit's paths, both read from the
    commit and never from a flag, and its `Rerun` derived from the gate ledger by `derive_rerun`.
    -> its repo-relative path. Every value is validated here, the write boundary; a refusal, a commit that
    is no `Red-fix:` commit of `leg` among them, is ValueError."""
    import routed_commits   # noqa: E402  the trailer's one read; imported here so no cycle forms at load
    for name, value in (("--leg", leg), ("--red-line", red_line), ("--commit", commit)):
        if not value or not value.strip():
            raise ValueError(f"{name} is one non-empty line")
    leg = leg.strip()
    try:
        got = routed_commits.run_git(root, "rev-parse", "--verify", "--quiet", "--end-of-options",
                                     commit.strip() + "^{commit}", may_fail=True)
        sha = (got or b"").decode("utf-8", "replace").strip()
        if not SHA40.fullmatch(sha) or routed_commits.run_git(root, "merge-base", "--is-ancestor", sha, "HEAD",
                                                               may_fail=True) is None:
            raise ValueError(f"--commit {commit!r} names no commit reachable from HEAD")
        fix = routed_commits.read_routed_commits(root, ["-1", sha])[0]
    except routed_commits.Refusal as exc:
        raise ValueError(str(exc)) from None
    if not fix["red_fix"]:
        raise ValueError(f"commit {sha[:8]} carries no `{RED_FIX_TRAILER}:` trailer, so it is no red fix")
    if leg not in fix["red_fix"]:
        raise ValueError(f"--leg {leg!r} is no `{RED_FIX_TRAILER}:` trailer value of {sha[:8]}, whose legs are: "
                         + " · ".join(fix["red_fix"]))
    if not fix["paths"]:
        raise ValueError(f"commit {sha[:8]} touches no path, so it owes no red-fix record and the join asks none")
    fields = [("Leg", leg), ("Red line", red_line), ("Files", ", ".join(sorted(fix["paths"]))), ("Commit", sha),
              ("Rerun", derive_rerun(root, leg, sha)), ("Caused-by", unit)]
    return write_record(root, build, unit, "red-fix", f"{leg} fixed in {sha[:8]}", fields, today)


def check_red_fix_join(root, staged=False):
    """`join red-fix`: every `Red-fix:` commit reachable from HEAD against every tracked red-fix record, each
    trailer value owing one record whose `Commit` is that sha and whose `Leg` is that value.
    -> (exit, lines), the last line of exit 0 and 1 a summary.

    J1 a fix commit below HEAD with a value no record answers · J2 a record whose `Commit` is no fix commit
    of the population · J3 a record whose `Leg` is no trailer value of its commit · J4 a record whose `Files`
    differs from the commit's paths · J5 two records answering one commit and leg · J6 a record malformed by
    `read_record`. A value at HEAD with no record is printed as owed and is no finding. `staged` reads HEAD
    alone: an unanswered value there is J1, J2 is not graded since the population is one commit, and a HEAD
    with no trailer is held. Exit 2 where git fails or the tracked population cannot be read; a repository
    with no commit holds an empty population.

    PATH-LESS (TOOL-aClearedLedger-9): a trailer commit whose `paths` is empty in the one log pass, an empty
    commit or any merge, owes no record. It is outside the fix set, so it raises no J1 at any depth and a
    record naming it is J2; each of its trailer values is printed on a `path-less` line and the summary
    counts such commits last. NOT CHECKED: whether a merge's resolution changed a file, or whether a
    path-less commit should carry the trailer at all."""
    import routed_commits                  # noqa: E402  imported here so no cycle forms at load
    from design_lib import DesignRefusal   # noqa: E402
    try:
        born = routed_commits.run_git(root, "rev-parse", "--verify", "--quiet", "HEAD^{commit}", may_fail=True)
        commits = routed_commits.read_routed_commits(root, ["-1", "HEAD"] if staged else ["HEAD"]) if born else []
        records = read_records(root, read_design_conf(root), "red-fix", read_red_fix)
    except (routed_commits.Refusal, DesignRefusal, OSError, ValueError) as exc:
        return 2, [f"{SAY_JOIN} · refused · {exc}"]
    head = commits[0]["sha"] if commits else None
    trailed = {c["sha"]: list(dict.fromkeys(c["red_fix"])) for c in commits if c["red_fix"]}
    paths = {c["sha"]: ", ".join(sorted(c["paths"])) for c in commits if c["red_fix"] and c["paths"]}
    fixes = {sha: legs for sha, legs in trailed.items() if sha in paths}   # the commits that owe a record
    bare = {sha: legs for sha, legs in trailed.items() if sha not in paths}
    if staged and not trailed:
        return 0, [f"{SAY_JOIN} · held under --staged · HEAD carries no `{RED_FIX_TRAILER}:` trailer"]
    found, answers, owed = [], {}, 0
    said = [f"{SAY_JOIN} · path-less · {sha[:8]} · {leg} · touches no path, so it owes no record"
            for sha, legs in bare.items() for leg in legs]
    for r in records:
        if r["malformed"]:
            found += [f"J6 · {r['path']} · {key} {why}" for key, why in r["malformed"]]
            continue
        sha, leg = r["Commit"], r["Leg"]
        if sha not in fixes:
            if not staged:
                found.append(f"J2 · {r['path']} · Commit {sha} is no `{RED_FIX_TRAILER}:` commit reachable from HEAD")
            continue
        if leg not in fixes[sha]:
            found.append(f"J3 · {r['path']} · Leg {leg} is no trailer value of {sha[:8]}, whose legs are: "
                         + " · ".join(fixes[sha]))
            continue
        if r["Files"] != paths[sha]:
            found.append(f"J4 · {r['path']} · Files {r['Files']} differs from {sha[:8]}'s paths: {paths[sha]}")
        answers.setdefault((sha, leg), []).append(r["path"])
    found += [f"J5 · {' · '.join(held)} · two records answer {sha[:8]} · {leg}"
              for (sha, leg), held in answers.items() if len(held) > 1]
    for sha, leg in ((s, v) for s, legs in fixes.items() for v in legs):
        if (sha, leg) in answers:
            continue
        if sha == head and not staged:   # owed and not late: the record is the next commit
            owed += 1
            said.append(f"{SAY_JOIN} · owed · {sha[:8]} · {leg}")
        else:
            found.append(f"J1 · {sha[:8]} · {leg} · the fix commit has no red-fix record")
    lines = [f"{SAY_JOIN} · {f}" for f in found] + said
    lines.append(f"{SAY_JOIN} · {len(fixes)} fix commit(s) · {len(records)} record(s) · {owed} owed · "
                 f"{len(bare)} path-less")
    return (1 if found else 0), lines


def check_red_fix_seen(root, build, base):
    """`seen red-fix` (TOOL-dLinkedLibrary-114 S1, S2): every tracked red-fix record of `build` whose `Commit`
    is in `base..HEAD`, graded SEEN, RED or OWED, first match winning. SEEN: its `Rerun` parses green, or
    `read_ledger_row` reads `ok` or `retried`, at a head that descends from the fix and is on HEAD's history.
    RED: the ledger row reads `fail` or `timeout` at such a head. OWED: every other reading, a head before
    the fix or off HEAD's history and a status the runner does not write among them. The `held` or `bar`
    column is the leg's manifest row's `chunk`, a leg the manifest lacks reading `bar`.
    -> (exit, lines): 0 every record SEEN, 1 any OWED or RED, 2 where git, a record of `build` or the
    manifest cannot be read, naming which; the last line of 0 and 1 a summary."""
    import routed_commits                  # noqa: E402  imported here so no cycle forms at load
    from design_lib import DesignRefusal   # noqa: E402

    def check_ancestor(a, b):
        return routed_commits.run_git(root, "merge-base", "--is-ancestor", a, b, may_fail=True) is not None

    def check_after(fix, head):   # a head at or after the fix, on HEAD's history
        return check_ancestor(fix, head) and check_ancestor(head, "HEAD")

    try:
        got = routed_commits.run_git(root, "rev-parse", "--verify", "--quiet", "--end-of-options",
                                     base + "^{commit}", may_fail=True)
        base_sha = (got or b"").decode("utf-8", "replace").strip()
        if not SHA40.fullmatch(base_sha):
            return 2, [f"{SAY_SEEN} · refused · git · --base {base!r} names no commit"]
        conf = read_design_conf(root)
        records = [r for r in read_records(root, conf, "red-fix", read_red_fix) if r["build"] == build]
    except (routed_commits.Refusal, DesignRefusal, OSError, ValueError) as exc:
        return 2, [f"{SAY_SEEN} · refused · the records · {exc}"]
    lines, rc, held = [], 0, None
    seen = owed = red = 0
    for r in records:
        if r["malformed"]:
            lines += [f"{SAY_SEEN} · {r['id']} · unreadable · {key} {why}" for key, why in r["malformed"]]
            rc = 2
            continue
        fix, leg = r["Commit"], r["Leg"]
        if fix == base_sha or not check_ancestor(base_sha, fix) or not check_ancestor(fix, "HEAD"):
            continue
        if held is None:   # the manifest, read once and only for a population that holds a record
            manifest = routed_commits.resolve_leg_manifest(root, conf)
            try:
                held = parse_leg_rows(pathlib.Path(root, manifest).read_text(encoding="utf-8")) if manifest else None
            except (OSError, ValueError):
                held = None
            if held is None:
                return 2, [f"{SAY_SEEN} · refused · the manifest · "
                           + (f"{manifest} does not read as a leg manifest" if manifest else "no leg manifest resolves")]
        where = "held" if (held.get(leg) or {}).get("chunk") == "selftests" else "bar"
        rerun = read_rerun(r.get("Rerun", ""))
        row = read_ledger_row(root, leg)
        if rerun[0] == "green" and check_after(fix, rerun[2]):
            state, why = "SEEN", f"record run {rerun[1]}"
        elif row and row["status"] in GREEN_STATUSES and check_after(fix, row["head"]):
            state, why = "SEEN", f"ledger run {row['run']}"
        elif row and row["status"] in ("fail", "timeout") and check_after(fix, row["head"]):
            state, why = "RED", f"its last run was {row['status']} at {row['head'][:8]}"
        else:
            state, why = "OWED", rerun[2] if rerun[0] == "owed" else "no green at or after the fix"
        seen, owed, red = seen + (state == "SEEN"), owed + (state == "OWED"), red + (state == "RED")
        lines.append(f"{SAY_SEEN} · {r['id']} · {leg} · {state} · {where} · {why}")
    lines.append(f"{SAY_SEEN} · {seen + owed + red} record(s) · {seen} seen · {owed} owed · {red} red")
    return rc or (1 if owed or red else 0), lines


# -------------------------------------------------------------------------------- the disposition kind
def check_disposition_fields(fields):
    """The disposition kind's own field rules: `Item` a tag opening `item.`, `Disposition` one word."""
    bad = []
    item, word = fields.get("Item"), fields.get("Disposition")
    if item is not None and not (item.startswith("item.") and re.fullmatch(TAG, item)):
        bad.append(("Item", f"{item} is no tag opening item."))
    if word is not None and not re.fullmatch(SEG, word):
        bad.append(("Disposition", f"{word} is not one word"))
    return bad


def read_disposition(path, text):
    """One disposition record: its fields under their own names, and `id`, `path`, `build`, `n` and
    `malformed`."""
    fields, bad, name = read_record(path, text, "disposition", check_fields=check_disposition_fields)
    return {**fields, "id": pathlib.PurePosixPath(path).stem, "path": path,
            "build": name.group("build") if name else None, "n": int(name.group("n")) if name else None,
            "malformed": bad}


def write_disposition(root, build, unit, item, disposition, channel, reason=None, today=None):
    """The stand-in door: the next disposition record of `build`, written under `root`'s own memory tree.
    -> its repo-relative path. Every value is validated here, the write boundary; a refusal is ValueError.
    The word's membership of the item's outcome set is not read here: that join is the loop kit's."""
    fields = [("Item", item), ("Disposition", disposition), ("Channel", channel)]
    fields += [("Reason", reason)] * (reason is not None)
    fields.append(("Caused-by", unit))
    bad = [f"{k} is one non-empty line" for k, v in fields if not v or not v.strip()]
    if channel not in DISPOSITION_CHANNELS:
        bad.append(f"Channel {channel} is outside {' · '.join(DISPOSITION_CHANNELS)}")
    bad += [f"{k} {why}" for k, why in check_disposition_fields(dict(fields))]
    if bad:
        raise ValueError("; ".join(bad))
    return write_record(root, build, unit, "disposition", f"{item} disposed {disposition}", fields, today)


# -------------------------------------------------------------------------------- the acceptance kind
def read_acceptance(path, text):
    """One acceptance record: its fields under their own names, `runs` its run lines as `(command, exit,
    hash)`, and `id`, `path`, `build`, `n` and `malformed`. Its own rules: `Sha` is a full 40-hex sha, at
    least one line reads `RUN_LINE`, and every line opening `run ·` matches it."""
    opened = [ln.strip() for ln in text.replace("\r\n", "\n").split("\n") if ln.startswith("run ·")]
    runs = [(m.group("command"), m.group("exit"), m.group("hash")) for ln in opened if (m := RUN_LINE.fullmatch(ln))]

    def check_fields(fields):
        bad = [("run line", f"{ln!r} is not run · <exit> · <hash12> · <command>")
               for ln in opened if not RUN_LINE.fullmatch(ln)]
        if not opened:
            bad.append(("run line", "is missing: the record holds one run · <exit> · <hash12> · <command> line per "
                                    "command re-run"))
        if "Sha" in fields and not SHA40.fullmatch(fields["Sha"]):
            bad.append(("Sha", f"{fields['Sha']} is not a full 40-hex sha"))
        return bad

    fields, bad, name = read_record(path, text, "acceptance", check_fields=check_fields)
    return {**fields, "runs": runs, "id": pathlib.PurePosixPath(path).stem, "path": path,
            "build": name.group("build") if name else None, "n": int(name.group("n")) if name else None,
            "malformed": bad}


def write_acceptance(root, build, unit, sha, writer, runs, today=None):
    """The one writer of an acceptance record, under `root`'s own memory tree: `runs` is `[(command, exit,
    hash12)]`, each written as one run line after the fields. -> its repo-relative path. Every value is
    validated here, the write boundary; a refusal is ValueError. The kind has no `new` door: its run lines
    are computed by the caller and never typed from a flag."""
    bad = []
    if not SHA40.fullmatch(sha or ""):
        bad.append(f"Sha {sha!r} is not a full 40-hex sha")
    if writer not in ACCEPTANCE_WRITERS:
        bad.append(f"Writer {writer} is outside {' · '.join(ACCEPTANCE_WRITERS)}")
    if not runs:
        bad.append("no run: an acceptance record holds one run line per command re-run")
    lines = [f"run · {code} · {digest} · {command}" for command, code, digest in runs]
    bad += [f"run line {ln!r} is not run · <exit> · <hash12> · <command>" for ln in lines if not RUN_LINE.fullmatch(ln)]
    if bad:
        raise ValueError("; ".join(bad))
    fields = [("Sha", sha), ("Writer", writer), ("Caused-by", unit)]
    return write_record(root, build, unit, "acceptance", f"re-run at {sha[:8]}", fields, today, lines)


# -------------------------------------------------------------------------------- the transition kind
def read_transition(path, text):
    """One transition record: its fields under their own names, and `id`, `path`, `build`, `n` and
    `malformed`. Its own rules: `Sha` is eight to forty hex digits, and `From` and `To` are single words."""
    def check_fields(fields):
        bad = [(k, f"{fields[k]} is not one word") for k in ("From", "To")
               if k in fields and not re.fullmatch(SEG, fields[k])]
        if "Sha" in fields and not re.fullmatch(r"[0-9a-f]{8,40}", fields["Sha"]):
            bad.append(("Sha", f"{fields['Sha']} is not eight to forty hex digits"))
        return bad

    fields, bad, name = read_record(path, text, "transition", check_fields=check_fields)
    return {**fields, "id": pathlib.PurePosixPath(path).stem, "path": path,
            "build": name.group("build") if name else None, "n": int(name.group("n")) if name else None,
            "malformed": bad}


# -------------------------------------------------------------------------------- the card kind
def read_card(path, text):
    """One card record: its fields under their own names, `card` the text of its fenced block, and `id`,
    `path`, `build`, `n` and `malformed`. Its own rules: `Build` a slug, `Step` one word, `Ref` `none` or eight
    to forty hex digits, and one `~~~~` fenced block after the fields."""
    lines = text.replace("\r\n", "\n").split("\n")
    fences = [i for i, ln in enumerate(lines) if ln == "~~~~"]
    card = "\n".join(lines[fences[0] + 1:fences[1]]) if len(fences) >= 2 else None

    def check_fields(fields):
        bad = [] if card is not None else [("card", "is missing: the record holds the card's text in one ~~~~ fenced block")]
        if "Build" in fields and not SLUG.fullmatch(fields["Build"]):
            bad.append(("Build", f"{fields['Build']} is not a build slug"))
        if "Step" in fields and not re.fullmatch(SEG, fields["Step"]):
            bad.append(("Step", f"{fields['Step']} is not one word"))
        if "Ref" in fields and not re.fullmatch(r"none|[0-9a-f]{8,40}", fields["Ref"]):
            bad.append(("Ref", f"{fields['Ref']} is neither none nor eight to forty hex digits"))
        return bad

    fields, bad, name = read_record(path, text, "card", check_fields=check_fields)
    return {**fields, "card": card, "id": pathlib.PurePosixPath(path).stem, "path": path,
            "build": name.group("build") if name else None, "n": int(name.group("n")) if name else None,
            "malformed": bad}


# -------------------------------------------------------------------------------- the mailbox-message kind
def read_mailbox_message(path, text):
    """One mailbox-message record: its fields under their own names, `body` the text of its fenced block, and
    `id`, `path`, `build`, `n` and `malformed`. Its own rule beside `KINDS`' required fields: exactly one
    `~~~~` fenced block after the fields, two `~~~~` lines and no third."""
    lines = text.replace("\r\n", "\n").split("\n")
    fences = [i for i, ln in enumerate(lines) if ln == "~~~~"]
    body = "\n".join(lines[fences[0] + 1:fences[1]]) if len(fences) == 2 else None

    def check_fields(_fields):
        return [] if body is not None else [("body", "is malformed: the record holds the message's body in one "
                                                     "~~~~ fenced block, and it holds %d ~~~~ line(s)" % len(fences))]

    fields, bad, name = read_record(path, text, "mailbox-message", check_fields=check_fields)
    return {**fields, "body": body, "id": pathlib.PurePosixPath(path).stem, "path": path,
            "build": name.group("build") if name else None, "n": int(name.group("n")) if name else None,
            "malformed": bad}


# -------------------------------------------------------------------------------- the probe kinds
def read_probe_trigger(path, text):
    """One probe-trigger record: its fields under their own names, and `id`, `path`, `build`, `n` and
    `malformed`. Its own rules: `Asker` an item tag, and `At` an item tag or `none`."""
    def check_fields(fields):
        return [(k, f"{fields[k]} is not an item tag{' or none' if k == 'At' else ''}") for k in ("Asker", "At")
                if k in fields and not (re.fullmatch(r"item\." + TAG, fields[k]) or (k == "At" and fields[k] == "none"))]

    fields, bad, name = read_record(path, text, "probe-trigger", check_fields=check_fields)
    return {**fields, "id": pathlib.PurePosixPath(path).stem, "path": path,
            "build": name.group("build") if name else None, "n": int(name.group("n")) if name else None,
            "malformed": bad}


def check_probe_fields(fields, lines):
    """The probe kind's own rules over its `fields` and its `lines`: `Sha` eight to forty hex digits; a
    `Verdict` inside its `Kind`'s `PROBE_VERDICTS` and standing exactly where `Judged` is `computed`; every
    line opening `- method ·` a `METHOD_LINE` and every line opening `run ·` a `RUN_LINE`."""
    bad = []
    if "Sha" in fields and not re.fullmatch(r"[0-9a-f]{8,40}", fields["Sha"]):
        bad.append(("Sha", f"{fields['Sha']} is not eight to forty hex digits"))
    allowed = PROBE_VERDICTS.get(fields.get("Kind"))
    if "Verdict" in fields and allowed and fields["Verdict"] not in allowed:
        bad.append(("Verdict", f"{fields['Verdict']} is outside {' · '.join(allowed)}, a {fields['Kind']}'s verdicts"))
    if ("Verdict" in fields) != (fields.get("Judged") == "computed") and "Judged" in fields:
        bad.append(("Verdict", f"stands where Judged is {fields['Judged']}: a computed judgment carries a verdict and "
                               f"a claimed one none"))
    if "Verdict" in fields and "Judged" not in fields:
        bad.append(("Judged", "is missing beside Verdict"))
    bad += [("method", f"{ln!r} is not - method · <exit>:<hash12> · <command>[ · <mark>]")
            for ln in lines if ln.startswith("- method ·") and not METHOD_LINE.fullmatch(ln)]
    bad += [("run line", f"{ln!r} is not run · <exit> · <hash12> · <command>")
            for ln in lines if ln.startswith("run ·") and not RUN_LINE.fullmatch(ln)]
    return bad


def read_probe(path, text):
    """One probe record: its fields under their own names, `method` its entries as `(exit, hash, command,
    marks)`, `runs` its run lines as `(command, exit, hash)`, and `id`, `path`, `build`, `n` and `malformed`."""
    lines = [ln.strip() for ln in text.replace("\r\n", "\n").split("\n")]
    method = [(m.group("exit"), m.group("hash"), m.group("command"), tuple(x for x in METHOD_MARKS
                                                                          if f" · {x}" in m.group("marks")))
              for ln in lines if (m := METHOD_LINE.fullmatch(ln))]
    runs = [(m.group("command"), m.group("exit"), m.group("hash")) for ln in lines if (m := RUN_LINE.fullmatch(ln))]
    fields, bad, name = read_record(path, text, "probe", check_fields=lambda f: check_probe_fields(f, lines))
    return {**fields, "method": method, "runs": runs, "id": pathlib.PurePosixPath(path).stem, "path": path,
            "build": name.group("build") if name else None, "n": int(name.group("n")) if name else None,
            "malformed": bad}


# -------------------------------------------------------------------------------- the shape-run kind
def check_shape_run_fields(fields):
    """The shape-run kind's own rules over one record's `fields`, per its `Kind`'s form
    (TOOL-dWellOiledMachine-962 S2): each field `SHAPE_FORM_FIELDS` requires of that form and the record lacks;
    on an act form, each field outside `SHAPE_ACT_FIELDS` and each value outside its `SHAPE_ACT_VALUES` pattern.
    `Made-by` and `Origin` are the door's own fields on every typed record, so no form names them
    (TOOL-dSteadyHold-1 S4). A `Kind` outside `SHAPE_KINDS` is the closed set's refusal and adds none here."""
    kind = fields.get("Kind")
    bad = [(k, "is missing") for k in SHAPE_FORM_FIELDS.get(kind, ()) if k not in fields]
    if kind == "act":
        bad += [(k, f"is outside the act form's fields, {' · '.join(SHAPE_ACT_FIELDS)}") for k in fields
                if k not in SHAPE_ACT_FIELDS and k not in ("Made-by", "Origin")]
        bad += [(k, f"{fields[k]} is not {pattern.pattern}") for k, pattern in SHAPE_ACT_VALUES.items()
                if k in fields and not pattern.fullmatch(fields[k])]
    return bad


def read_shape_run(path, text):
    """One shape-run record: its fields under their own names, and `id`, `path`, `build`, `n` and `malformed`,
    graded by `check_shape_run_fields`."""
    fields, bad, name = read_record(path, text, "shape-run", check_fields=check_shape_run_fields)
    return {**fields, "id": pathlib.PurePosixPath(path).stem, "path": path,
            "build": name.group("build") if name else None, "n": int(name.group("n")) if name else None,
            "malformed": bad}


# -------------------------------------------------------------------------------- the recommendation kind
def check_recommendation_fields(fields):
    """The recommendation kind's own field rules, both ways: `Stage`, `Source` and `Role` one word each;
    exactly one of `Signals` (a score record) and `Answers` (a reason record); `Role` `command` exactly where
    `Signals` stands."""
    bad = [(k, f"{fields[k]} is not one word") for k in ("Stage", "Source", "Role")
           if k in fields and not re.fullmatch(SEG, fields[k])]
    if ("Signals" in fields) == ("Answers" in fields):
        bad.append(("Answers", "and Signals: a record carries exactly one, Signals on a score record and "
                               "Answers on a reason record"))
    if "Role" in fields and (fields["Role"] == "command") != ("Signals" in fields):
        bad.append(("Role", f"{fields['Role']} is not command exactly where Signals stands"))
    return bad


def read_recommendation(path, text):
    """One recommendation record: its fields under their own names, and `id`, `path`, `build`, `n` and
    `malformed`."""
    fields, bad, name = read_record(path, text, "recommendation", check_fields=check_recommendation_fields)
    return {**fields, "id": pathlib.PurePosixPath(path).stem, "path": path,
            "build": name.group("build") if name else None, "n": int(name.group("n")) if name else None,
            "malformed": bad}


def write_recommendation(root, build, unit, stage, score, source, binds, reason, role, signals=None,
                         answers=None, today=None):
    """The door: the next recommendation record of `build`, written under `root`'s own memory tree, a score
    record where `signals` is given and a reason record where `answers` names the score record's stem.
    -> its repo-relative path. Every value is validated here, the write boundary; a refusal is ValueError."""
    fields = [("Stage", stage), ("Score", score)] + [("Signals", signals)] * (signals is not None)
    fields += [("Source", source), ("Binds", binds), ("Reason", reason), ("Role", role)]
    fields += [("Answers", answers)] * (answers is not None)
    fields.append(("Caused-by", unit))
    held = dict(fields)
    bad = [f"{k} is one non-empty line" for k, v in fields if not v or not v.strip()]
    bad += [f"{k} {held[k]} is outside {' · '.join(allowed)}" for k, allowed in KINDS["recommendation"]["closed"]
            if held[k] not in allowed]
    bad += [f"{k} {why}" for k, why in check_recommendation_fields(held)]
    if answers is not None and not bad:
        memory_root = (read_design_conf(root).get("MEMORY_ROOT") or "memory").strip().strip("/")
        answered = pathlib.Path(root, memory_root, "builds", build, "build", f"{answers}.md")
        if not (re.fullmatch(derive_stem("recommendation") + r"\d+", answers) and answered.is_file()):
            bad.append(f"Answers {answers} names no recommendation record of {build}")
    if bad:
        raise ValueError("; ".join(bad))
    return write_record(root, build, unit, "recommendation", f"{stage} review", fields, today)


def check_field_keys(fields, kind=None):
    """Why one of `fields`' names is refused, or an empty string: outside `FIELD_KEY` whole, or given twice
    (TOOL-dTotalRecall-121 S1) and not `repeatable` in `kind`, which the record door never passes. Both writers call
    it before any other read of the fields, so a name holding a line break cannot forge a record line."""
    seen = set()
    for key, _value in fields:
        if not re.fullmatch(FIELD_KEY, key):
            return f"the field name {key!r} is outside the key grammar {FIELD_KEY}"
        if key in seen and key not in KINDS.get(kind, {}).get("repeatable", ()):
            return f"the field {key} is given twice, and a record names each field once"
        seen.add(key)
    return ""


def add_to_index(root, rel):
    """git's refusal to stage `rel`, or an empty string where it is staged (TOOL-dTotalRecall-121 S3)."""
    p = subprocess.run(["git", "add", "--", rel], cwd=str(root), capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    return "" if p.returncode == 0 else (p.stderr.strip() or f"git add exited {p.returncode}")


def write_prior_bytes(root, rel, wrote, prior):
    """Undo this call's write of `rel` where the file still holds `wrote`: removed where `prior` is None, else put back.
    -> what happened, for the refusal. A file another writer moved is left as it stands (TOOL-dTotalRecall-122 S1).
    WHAT IT DOES NOT CHECK: a writer inside the spawn-free window between its read and its replace."""
    path = pathlib.Path(root, rel)
    if (path.read_bytes() if path.is_file() else None) != wrote:
        return "and it moved since it was written, so it is left as it stands, unstaged"
    if prior is None:
        path.unlink()
        return "so it was removed"
    from legacy_ledger import _write_atomic  # noqa: E402  the kit's one temp-file-and-replace write
    _write_atomic(path, prior)
    return "so it was put back as it was"


def derive_next_record_number(root, slug, kind):
    """The number the next `kind` record of the build `slug` takes under `root` (TOOL-dIndexedDesign-53 S3): one more than
    the highest `-<kind>-<n>.md` among the files of its `build/` folder on disk, tracked or not. It creates nothing, so
    `write_record`'s exclusive create is what holds two writers apart."""
    memory_root = (read_design_conf(root).get("MEMORY_ROOT") or "memory").strip().strip("/")
    name, out = re.compile(derive_stem(kind) + r"(\d+)\.md"), pathlib.Path(root, memory_root, "builds", slug, "build")
    taken = [int(m.group(1)) for p in out.glob(f"*-{kind}-*.md") if (m := name.fullmatch(p.name))]
    return max(taken, default=0) + 1


def write_record(root, build, unit, kind, title, fields, today=None, lines=(), check=None, place=None):
    """The record writer every door shares: the next `kind` record of `build` under `root`'s own memory tree,
    headed `# <unit> <kind> <n> — <title>`, then `Serves: <kind> <unit>` bolded, each `(key, value)` of
    `fields` as a bold-key bullet and, after one blank line, each of `lines` as written (TOOL-dDeclaredLoop-17
    S1), each refused as a value is; a field's name is refused by `check_field_keys`. `place(text)`, where given, returns the text with the record door's
    edge lines placed under their headings (TOOL-dTotalRecall-19 S6). `check(rel, text)`, where given, reads
    the bytes about to be written and raises ValueError to refuse them, before the file is opened
    (TOOL-dTotalRecall-2 S4). -> its repo-relative path. A refusal is ValueError."""
    if kind not in KINDS:
        raise ValueError(f"{kind!r} is not a typed kind: " + ", ".join(KINDS))
    if "pending" in KINDS[kind]:   # PLAY-dOrderedCharter-55 S8: refused before any write, as `read` refuses it
        raise ValueError(f"the {kind} kind is pending on {KINDS[kind]['pending']}, which gives it fields, so no "
                         f"record of it is written")
    why = check_field_keys(fields, kind)
    if why:
        raise ValueError(why)
    if not SLUG.match(build):
        raise ValueError(f"--build {build!r} is not a build slug")
    if not ID.fullmatch(unit):
        raise ValueError(f"--unit {unit!r} is not a unit id")
    from backlog import check_line_break   # noqa: E402  the kit's one line-break rule (TOOL-dTotalRecall-43 S37)
    forged = [key for key, value in fields if check_line_break(key, value) or FORGED_FIELD.match(value)]
    if forged:
        raise ValueError(f"{', '.join(forged)}: a value is one line and never opens **<Word>:**, so it cannot "
                         f"forge a field")
    forged = [ln for ln in lines if check_line_break("a line", ln) or FORGED_FIELD.match(ln) or FIELD.match(ln)]
    if forged:
        raise ValueError(f"{forged[0]!r}: a line after the fields is one line that never reads as a field, so it "
                         f"cannot forge one")
    memory_root = (read_design_conf(root).get("MEMORY_ROOT") or "memory").strip().strip("/")
    folder = pathlib.Path(root, memory_root, "builds", build)
    if not folder.is_dir():
        raise ValueError(f"{memory_root}/builds/{build}/ is no build folder of this tree")
    out = folder / "build"
    n = derive_next_record_number(root, build, kind)
    day = today or datetime.date.today().isoformat()
    for _attempt in range(MINT_RETRIES):
        path = out / render_record_name(day, unit, kind, n)
        body = [f"# {unit} {kind} {n} — {title}", "", f"**Serves:** {kind} {unit}", ""]  # census: kept cause-writer door: its Caused-by is a field the door passes in fields
        body += [f"- **{key}:** {value}" for key, value in fields]
        body += [""] + list(lines) if lines else []
        text = "\n".join(body) + "\n"
        if place:
            text = place(text)
        if check:
            check(path.relative_to(root).as_posix(), text)
        out.mkdir(exist_ok=True)
        try:
            with open(path, "x", encoding="utf-8", newline="\n") as fh:   # never over a record already there
                fh.write(text)
        except FileExistsError:   # TOOL-dTotalRecall-43 S43: a writer took <n> between the count and the create
            n += 1
            continue
        return path.relative_to(root).as_posix()
    raise ValueError(f"{MINT_RETRIES} {kind} numbers in a row were taken between the count and the create in "
                     f"{out.relative_to(root).as_posix()}; nothing written")


# -------------------------------------------------------------------------------- the record door
# TOOL-dTotalRecall-2: `gov_record.py new <kind>` is the thin adapter over `write_new_record`, the door of each
# kind whose registry row names it its writer.
#: The writer cell of a kind this door writes; `{}` the kind.
DOOR_WRITER = "gov_record.py new {}"
#: An id rule's counter mint, the one shape a `<seq>` is minted in.
SEQ_RULE = "<FAMILY>-<slug>-<seq>"


def check_typed_record(rel, text, kind):
    """`[(field, why)]`, the refusals of one typed `kind` record at `rel`: the kind's own reader where it has
    one, `deviation_join.read_record` for a deviation, else `read_record` by its `KINDS` entry alone. The
    `read` verb and the record door both call it, so the write boundary and the gate are one predicate."""
    if kind == "deviation":
        import deviation_join  # noqa: E402  the deviation kind's own rules live with its join
        return deviation_join.read_record(rel, text)["malformed"]
    readers = {"change": read_change, "override": read_override, "red-fix": read_red_fix,
               "disposition": read_disposition, "acceptance": read_acceptance, "transition": read_transition,
               "recommendation": read_recommendation, "card": read_card, "probe-trigger": read_probe_trigger,
               "probe": read_probe, "exception": read_exception, "mailbox-message": read_mailbox_message,
               "shape-run": read_shape_run}
    if kind in readers:
        return readers[kind](rel, text)["malformed"]
    return read_record(rel, text, kind)[1]   # TOOL-dWitnessedBar-8 §8 F12: no rules of its own


def derive_content_key(kind, fields, given=None):
    """The content key of one record: the first 12 hex digits of the SHA-256 of the LF-folded text of the kind
    name, the given name where the row mints none, and each `(key, value)` of `fields` in schema order, the
    formula of the roles kit's `derive_section_sha`. Derived from the fields, never stored beside them."""
    text = "\n".join([kind, given or ""] + [f"{key}: {value}" for key, value in fields])
    return hashlib.sha256(text.replace("\r\n", "\n").encode("utf-8")).hexdigest()[:12]


def read_kind_row(root, kind):
    """The `[[record-kind]]` row of `kind`, read through `tree_lib.resolve_kind`, whose writer is this door;
    ValueError naming `record-kinds.toml` where the registry or the row is absent, and naming the row's
    writer where another door writes the kind (S2)."""
    import record_kinds  # noqa: E402  the registry's reader, a sibling of this file
    from tree_lib import resolve_kind
    try:
        rows = record_kinds.read_record_kinds(root)
    except record_kinds.RecordKindsError as exc:
        raise ValueError(str(exc)) from None
    if rows is None:
        raise ValueError(f"no {record_kinds.REGISTRY} in this tree, so no kind has a door")
    name = resolve_kind(kind)
    row = next((r for r in rows if r.get("name") == name), None)
    if row is None:
        raise ValueError(f"no [[record-kind]] row of {record_kinds.REGISTRY} names {kind}")
    if row.get("writer") != DOOR_WRITER.format(name):
        raise ValueError(f"its door is {row.get('writer')}, the writer {record_kinds.REGISTRY} names, and each "
                         f"kind has one door")
    return row


def check_mint_authority(root, build):
    """The lines a mint under `build` prints, after its authority reads: `read_mint_authority`'s lines."""
    return read_mint_authority(root, build)[0]


def read_host_name():
    """This node's name as `lib-unattended.sh#read_host_name` spells it: `COMPUTERNAME`, else the host name,
    lowercased; '' where neither answers."""
    import socket
    return (os.environ.get("COMPUTERNAME") or socket.gethostname() or "").strip().lower()


def read_run_facts(root, build):
    """The `## Run facts` keys `session`, `prior-session` and `keepalive` of `<memory root>/builds/<build>/RUN.md`,
    those it carries, of the run this host holds (TOOL-dWellOiledMachine-87 S1); None where the file does not read
    or its `host:` fact is not this host's `read_host_name`, since the file is tracked and another host's run
    reaches this clone (TOOL-dWellOiledMachine-63 S2): both node-writer arms read the hosted run alone."""
    memory_root = (read_design_conf(root).get("MEMORY_ROOT") or "memory").strip().strip("/")
    path = pathlib.Path(root, memory_root, "builds", build, "RUN.md")
    try:
        lines = path.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n").split("\n")
    except OSError:
        return None
    on, facts = False, {}
    for line in lines:
        if line.startswith("## "):
            on = line.rstrip() == "## Run facts"
        elif on:
            key, sep, value = line.partition(":")
            if sep and key in ("session", "host", "prior-session", "keepalive") and key not in facts:
                facts[key] = value.strip()
    me = read_host_name()
    if not me or facts.pop("host", "").lower() != me:
        return None
    return facts


def read_run_session(root, build):
    """The `session:` fact `read_run_facts` answers, its build run's session, or None where the file or the fact is
    absent (TOOL-dWellOiledMachine-32 S12) or the run is not this host's."""
    return (read_run_facts(root, build) or {}).get("session") or None


def read_mint_authority(root, build):
    """`(lines, made-by)` of a mint under `build`: the lines it prints, after its authority reads, and the
    `Made-by` stand-in the record names, `lease-<build>` where it mints under the build lease this session
    holds and `owner` otherwise (TOOL-dTotalRecall-19 S4). The authority: the build lease, classed by the loop
    kit's `read_lease_class` where the unattended driver resolves, `mine` admitting and any fact refusing;
    then, the lease free or unread for want of a kit, the claim's `session` in this node's cache ref
    (`gen_build_index.read_claim_lines`), this session's admitting and another's refusing; with neither, or a
    claim naming no session, the charter's per-session rule, named: an unnamed holder is never read as this
    session, and a named one refuses a session that has no id of its own (TOOL-dTotalRecall-121 S2).
    THE NODE WRITER (TOOL-dWellOiledMachine-32 S12): a process with `CLAUDE_CODE_SESSION_ID` unset or empty
    has the lease classed against `read_run_session`, the session its build's run on this host names, so it mints under
    `lease-<build>` where that run holds the lease live under this node's fleet tag, and under no other lease;
    with no run session it reads as before, and the claim arm is unchanged.
    ValueError naming the holder or the fact (S6, §4 "Minting")."""
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    lines, loop = [], None
    for home, anchor in (("unattended", "unattended.sh"), ("loop", "placement.py")):
        try:
            loop = resolve_kit_dir(home, anchor, KIT)
        except LookupError:
            lines, loop = [f"unarmed — no {home} kit"], None
            break
    if loop is not None:
        if str(loop) not in sys.path:
            sys.path.insert(0, str(loop))
        import placement  # noqa: E402  the loop kit's lease comparison, kept one (§8 F6)
        run = None if os.environ.get("CLAUDE_CODE_SESSION_ID") else read_run_session(root, build)
        cls = placement.read_lease_class(root, build) if run is None else placement.read_lease_class(root, build, run)
        if cls == "mine":
            return lines, f"lease-{build}"
        if cls != "free":
            raise ValueError(cls)
    import gen_build_index  # noqa: E402  the claim's cache ref and its reader
    claim = gen_build_index.read_claim_lines(str(root), build)
    if claim is not None:
        sessions = [ln[len("session: "):].strip() for ln in claim if ln.startswith("session: ")]
        me = os.environ.get("CLAUDE_CODE_SESSION_ID") or "absent"
        holder = sessions[-1] if sessions else "absent"   # the oldest commit, the claim itself
        if holder == "absent":
            return lines + [f"minted under the session rule: the claim of {build} names no session"], "owner"
        if holder != me:
            raise ValueError(f"the claim of {build} ({gen_build_index.CLAIM_CACHE_NS}/{build}) is held by session "
                             f"{holder}, not this session {me}")
        return lines, "owner"
    return lines + [f"minted under the session rule: no claim or lease for {build}"], "owner"


def write_seq_mint(root, family, build, key):
    """The counter mint of one `<FAMILY>-<slug>-<seq>` id, `key` its claimant: `gov-claim.sh ask <family>
    <build> --claimant <key>` through the claim CLI's one caller seam, and on its `local … · no remote`
    answer the driver's floor `derive_ask_seq`, run sourced. The counter ref is the authority, so no lease
    or claim is read. Its callers are the `fields` door's `<seq>` rule and the ask handler of
    `gov_record.py` (TOOL-dTotalRecall-7 §4). -> `(word, said, lines)`, `word` `minted` or `waiting`,
    `said` the id or the waiting line, `lines` the `local` line where the floor minted; ValueError for
    every refusal."""
    import gen_build_index  # noqa: E402  the claim CLI's one caller seam
    try:
        rc, said = gen_build_index.run_claim_cli(str(root), "ask", family, build, "--claimant", key)
    except gen_build_index.Problem as exc:
        raise ValueError(str(exc)) from None
    if rc == 4:
        return "waiting", said, []
    if rc != 0:
        raise ValueError(said)
    if not said.startswith("local "):
        return "minted", said.split(" ", 1)[1].strip(), []
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    try:
        resolve_kit_dir("unattended", "unattended.sh", KIT)
        loop = resolve_kit_dir("loop", "breakpoints.py", KIT)
    except LookupError:
        raise ValueError("unarmed — no unattended kit") from None
    if str(loop) not in sys.path:
        sys.path.insert(0, str(loop))
    from breakpoints import run_sourced   # noqa: E402  the driver's one floor, never a third copy
    rc, out = run_sourced(root, "derive_ask_seq %s %s" % (family, build))
    if rc != 0 or not out.strip().isdigit():
        raise ValueError(f"derive_ask_seq {family} {build} answered exit {rc}: {out.strip()[-200:]}")
    return "minted", f"{family}-{build}-{out.strip()}", [said]


def parse_edge_flags(edges, eg):
    """`[(anchor, type, targets)]` of the door's `--edge "<anchor> <type>=<target>[,<target>]"` values, in the
    order given (TOOL-dTotalRecall-19 S6), `eg` the playbook kit's `edge_grammar`. ValueError for a value
    holding a line break (`backlog.check_line_break`, TOOL-dTotalRecall-43 S37), a type
    `edges.toml` lacks, a target `parse_edge_target` cannot classify and a second line of one type under
    one heading; the anchor is the render's to find."""
    from backlog import check_line_break   # noqa: E402  the kit's one line-break rule (TOOL-dTotalRecall-43 S37)
    types, out, seen = eg.read_edge_types(), [], set()
    for spelled in edges:
        broken = check_line_break("--edge", spelled)
        if broken:
            raise ValueError(f"{broken}: an edge is one line, so it cannot forge a header line")
        anchor, _sp, pair = spelled.strip().partition(" ")
        kind, eq, rest = pair.strip().partition("=")
        if not anchor or not eq or not kind or not rest:
            raise ValueError(f"--edge {spelled!r} is not \"<anchor> <type>=<target>[,<target>]\"")
        if kind not in types:
            raise ValueError(f"--edge {spelled!r}: {kind} is no type of edges.toml's closed set")
        targets = rest.split(",")
        bad = [t for t in targets if eg.parse_edge_target(t) is None]
        if bad:
            raise ValueError(f"--edge {spelled!r}: the target {bad[0]!r} matches no address form of the edge grammar")
        if (anchor, kind) in seen:
            raise ValueError(f"--edge {spelled!r}: a second {kind} line under #{anchor}, and a heading holds one "
                             f"line per type")
        seen.add((anchor, kind))
        out.append((anchor, kind, targets))
    return out


def render_edge_lines(text, rows):
    """`text` with each of `rows`' `**Edges:** <type>=<targets>` lines on the lines after the heading whose
    derived anchor is its anchor, in the order given (S6); ValueError for an anchor no heading of `text`
    carries. The anchors are the playbook kit's `derive_anchor` over every unfenced ATX heading."""
    if not rows:
        return text
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    kit = resolve_kit_dir("playbook", "tag_index.py", KIT)
    if str(kit) not in sys.path:
        sys.path.append(str(kit))
    from tag_index import derive_anchor, read_authored_anchors   # noqa: E402  the one anchor rule (TOOL-dTotalRecall-10)
    from tree_lib import unfenced_lines
    heads = [(n, m) for n, line in unfenced_lines(text) for m in [re.match(r"#{1,6} (.*\S)", line or "")] if m]
    # TOOL-dTotalRecall-43 S44: the authored tags' anchors seed `seen` before any heading derives one
    lines, at, seen = text.split("\n"), {}, read_authored_anchors(m.group(1) for _n, m in heads)
    for n, m in heads:
        if m:
            at.setdefault(derive_anchor(m.group(1), seen), n)
    lack = [a for a, _k, _t in rows if a not in at]
    if lack:
        raise ValueError(f"--edge {lack[0]}: the rendered record carries no heading of that anchor; its anchors are "
                         + (", ".join(sorted(a for a in at if a)) or "none"))
    for n in sorted(set(at[a] for a, _k, _t in rows), reverse=True):
        lines[n:n] = [f"**Edges:** {k}={','.join(t)}" for a, k, t in rows if at[a] == n]
    return "\n".join(lines)


def derive_record_origin(root, reconstructed_from=None, imported_from=None):
    """A record's origin (TOOL-dLinkedLibrary-8 S2), derived and never typed: `written`; or, `reconstructed_from`
    a `(sha, [source path…])` pair, `reconstructed@<sha8> <sources>` once the sha names a commit and each source
    is a file at it; or, `imported_from` a path, `imported:<path>` once the path is tracked and outside the memory
    root. ValueError naming the flag that does not hold, both given, or a source given with no sha."""
    if reconstructed_from is not None and imported_from is not None:
        raise ValueError("--reconstructed-from and --imported-from name two origins, and a record has one")
    if imported_from is not None:
        rel = str(imported_from).replace("\\", "/").strip()
        memory_root = (read_design_conf(root).get("MEMORY_ROOT") or "memory").strip().strip("/")
        tracked = subprocess.run(["git", "ls-files", "--", f":(literal){rel}"], cwd=str(root), capture_output=True,
                                 text=True, encoding="utf-8").stdout.strip()
        if not rel or tracked != rel:
            raise ValueError(f"--imported-from {imported_from}: no tracked file of this tree, so nothing was imported")
        if rel == memory_root or rel.startswith(memory_root + "/"):
            raise ValueError(f"--imported-from {rel} is under the memory root {memory_root}/, and an import comes from "
                             f"outside it")
        return f"imported:{rel}"
    if reconstructed_from is None:
        return "written"
    sha, sources = reconstructed_from
    if not sha:
        raise ValueError("--source names a reconstruction's sources and --reconstructed-from <sha> its commit; "
                         "give both or neither")
    if not sources:
        raise ValueError(f"--reconstructed-from {sha} names no --source <path>, and a reconstruction reads one")
    got = subprocess.run(["git", "rev-parse", "--verify", "--quiet", "--end-of-options", f"{sha}^{{commit}}"], cwd=str(root),
                         capture_output=True, text=True, encoding="utf-8")
    full = got.stdout.strip()
    if got.returncode != 0 or not SHA40.fullmatch(full):
        raise ValueError(f"--reconstructed-from {sha} names no commit of this repository")
    for src in sources:
        rel = str(src).replace("\\", "/").strip()
        kind = subprocess.run(["git", "cat-file", "-t", f"{full}:{rel}"], cwd=str(root), capture_output=True,
                              text=True, encoding="utf-8").stdout.strip()
        if not rel or any(c.isspace() for c in rel) or kind != "blob":
            raise ValueError(f"--source {src} is no file at {full[:8]}, so the reconstruction cannot be verified")
    return f"reconstructed@{full[:8]} " + " ".join(str(s).replace("\\", "/").strip() for s in sources)


def write_new_record(root, kind, build, unit, title, fields, name=None, caused_by=None, edges=(),
                     reconstructed_from=None, imported_from=None):
    """The record door's one write (TOOL-dTotalRecall-2 S1-S8): the `kind` record of `build` serving `unit`,
    headed `title`, `fields` its `(key, value)` pairs in the caller's order, `name` the stem a row with an
    empty `id-rule` takes. In order: the row (S2), the render and its refusal by the kind's own check (S3,
    S4), the listing of the kind's home for a record of the same content key (S5), the authority (S6), then
    the mint and the write, staged (S8), and removed by `write_prior_bytes` where git will not stage it, unless
    another writer moved it (TOOL-dTotalRecall-122 S1). -> `(word, path or line, key,
    lines)`, `word` one of `wrote`, `exists` and `waiting`, `lines` the authority's. ValueError for every
    refusal, nothing written.

    The header (TOOL-dTotalRecall-19 S2 to S6): `caused_by`, or a `Caused-by` field, is the record's cause,
    refused where absent on a kind whose row is no `root` or where it does not resolve
    (`record_causes.check_cause_target`); `**Made-by:**` and `**Caused-by:**` follow the Serves line, a typed
    kind's `- **Made-by:**` and `- **Caused-by:**` fields following its row's, `Made-by` `lease-<build>` under
    the build lease and `owner` otherwise; `edges`, the `--edge` values, are each a `**Edges:**` line under
    its heading. The render is read back through `tree_lib.read_header_edges` and the edge parser before
    any write.

    The content key (TOOL-dTotalRecall-117) holds everything the caller supplies, the build, the unit, the title,
    the cause, the edge lines and the fields, read back from the record's bytes by `read_key_fields`, the one
    reader of both sides of the compare; `Made-by`, `Origin`, the date and the minted `<n>` stay out. A listed record
    whose header refuses to read has no key: it is never `exists`, and at the call's own path it is the refusal.

    The origin (TOOL-dLinkedLibrary-8 S2): `derive_record_origin(root, reconstructed_from, imported_from)`, refused
    before anything is rendered, a typed kind's `- **Origin:**` field after its `- **Made-by:**` and an untyped
    kind's `**Origin:**` line after its last header line; a caller's `Origin` field is refused as `Made-by` is."""
    import fnmatch
    import record_kinds  # noqa: E402  the registry's template and field check
    from tree_lib import BIND_RE, TYPED_RECORD_KINDS, read_header_edges
    root = pathlib.Path(root)
    row = read_kind_row(root, kind)
    kind = row["name"]
    schema = row.get("schema") if isinstance(row.get("schema"), dict) else {}
    if schema.get("form") != "fields":
        raise ValueError(f"its schema form is {schema.get('form')}, written only by a kind handler")
    rule, home, typed = row.get("id-rule") or "", row.get("home"), kind in TYPED_RECORD_KINDS
    fields = list(fields)
    why = check_field_keys(fields)
    if why:
        raise ValueError(why)
    if any(k == "Made-by" for k, _v in fields):
        raise ValueError("--field Made-by: the door writes Made-by from the authority it mints under")
    if any(k == "Origin" for k, _v in fields):
        raise ValueError("--field Origin: the door derives Origin, written unless --reconstructed-from or "
                         "--imported-from names another")
    origin = derive_record_origin(root, reconstructed_from, imported_from)
    named = [v for k, v in fields if k == "Caused-by"]
    if named and caused_by and named[0] != caused_by:
        raise ValueError(f"--caused-by {caused_by} and --field Caused-by={named[0]} name two causes, and a record "
                         f"names one")
    cause = caused_by or (named[0] if named else None)
    if not cause and row.get("root") is not True:
        raise ValueError(f"Caused-by is required: the {kind} row of {record_kinds.REGISTRY} is no root, so its "
                         f"record names its cause (--caused-by <unit id or record key>)")
    if cause and not typed:
        fields = [(k, v) for k, v in fields if k != "Caused-by"]   # an untyped record's cause is a header line
    elif cause and not named:
        fields.append(("Caused-by", cause))
    for flag, value in (("--build", build), ("--unit", unit), ("--title", title)):
        if not value:
            raise ValueError(f"{flag} is required")
    if not SLUG.match(build):
        raise ValueError(f"--build {build!r} is not a build slug")
    if not ID.fullmatch(unit):
        raise ValueError(f"--unit {unit!r} is not a unit id")
    from backlog import check_line_break   # noqa: E402  the kit's one line-break rule (TOOL-dTotalRecall-43 S37)
    forged = [key for key, value in [("title", title)] + list(fields) + [("Caused-by", cause or "")]
              if check_line_break(key, value) or FORGED_FIELD.match(value)]
    if forged:
        raise ValueError(f"{', '.join(forged)}: a value is one line and never opens **<Word>:**, so it cannot "
                         f"forge a field")
    edge_rows = []
    if edges:
        import gen_build_index   # noqa: E402  the route to the playbook kit's edge grammar
        from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
        try:
            eg = gen_build_index.load_edge_grammar(resolve_kit_dir("playbook", "edge_grammar.py", KIT))
        except LookupError as exc:
            raise ValueError(f"--edge: the edge grammar does not resolve: {exc}") from None
        edge_rows = parse_edge_flags(edges, eg)
    if cause:
        import record_causes   # noqa: E402  the cause's one resolution (TOOL-dTotalRecall-19 S5)
        cause = cause.strip("`")
        why = record_causes.check_cause_target(root, cause)
        if why:
            raise ValueError(f"Caused-by {cause} does not resolve: {why}")
    order = [f for f in schema.get("fields", []) if f != "Serves"]
    given = dict(fields)
    ordered = [(f, given[f]) for f in order if f in given] + [(k, v) for k, v in fields if k not in order]
    template = record_kinds.render_template([row], kind).split("\n")
    head_re = re.compile(re.escape(template[0]).replace(re.escape("<unit id>"), r"(?P<unit>\S+)")
                         .replace(re.escape("<n>"), r"\d+").replace(re.escape("<title>"), r"(?P<title>.*)"))

    def render_text(n, made_by="owner"):
        """The template filled, `n` the record's minted `<n>`, its header naming `made_by`."""
        head = template[0].replace("<unit id>", unit).replace("<n>", str(n)).replace("<title>", title)
        body = [head, "", f"**Serves:** {kind} {unit}"]
        if not typed:
            body += [f"**Made-by:** {made_by}"] + ([f"**Caused-by:** {cause}"] if cause else [])
            body += [f"**Origin:** {origin}"]
        body += [""]
        body += [f"- **{f}:** {given[f]}" if f in given else f"- **{f}:** " for f in order]
        body += [f"- **{k}:** {v}" for k, v in ordered if k not in order]
        body += [f"- **Made-by:** {made_by}", f"- **Origin:** {origin}"] if typed else []
        return render_edge_lines("\n".join(body) + "\n", edge_rows)

    def read_ordered_fields(text):
        """A record's `(key, value)` field lines, the row's fields first in schema order, then the rest,
        `Made-by` and `Origin` left out: who minted a record, and how, is no part of what it says."""
        pairs = [(m.group(1), m.group(2).strip()) for ln in text.replace("\r\n", "\n").split("\n")
                 if (m := FIELD.match(ln)) and m.group(1) not in ("Made-by", "Origin")]
        seen = dict(pairs)
        return [(f, seen[f]) for f in order if f in seen] + [(k, v) for k, v in pairs if k not in order]

    def read_key_fields(path, text):
        """The `(key, value)` pairs of what the caller of one record supplied, read back from its bytes; None
        where its header refuses to read (TOOL-dTotalRecall-117 S1, S2)."""
        lines = text.replace("\r\n", "\n").split("\n")
        m = head_re.fullmatch(lines[0])
        try:
            cause = [t for e in read_header_edges(text, path) if e["type"] == "caused-by" for t in e["targets"]]
        except ValueError:
            return None
        at = re.search(r"/builds/([^/]+)/", path)
        serves = next((ln for ln in lines if (b := BIND_RE.match(ln)) and b.group("key") == "Serves"), "")
        edges = [ln for ln in lines if ln.startswith("**Edges:** ")]
        return [("build", at.group(1) if at else ""), ("head", "" if m is None else repr(m.groupdict())), ("serves", serves),
                ("cause", " ".join(cause)), *(("edge", ln) for ln in edges), *read_ordered_fields(text)]

    def check_header(rel, text, made_by):
        """The render's header read back through the one header reader and its edge lines through the one
        edge parser (TOOL-dTotalRecall-19 S2, S6): each reads what the door meant to write."""
        try:
            got = {e["type"]: e["targets"] for e in read_header_edges(text, rel)}
        except ValueError as exc:
            raise ValueError(f"the header reads back refused: {exc}") from None
        want = {"made-by": [made_by], **({"caused-by": [cause]} if cause else {})}
        if got != want:
            raise ValueError(f"the header reads back {got}, not {want}")
        if edge_rows:
            parsed = eg.parse_edge_lines(text, rel)
            if [(e["type"], e["targets"]) for e in parsed] != [(k, t) for _a, k, t in edge_rows]:
                raise ValueError(f"the edge lines read back {parsed}, not the --edge values given")

    def check_text(rel, text, made_by="owner"):
        """The kind's own check over the bytes at `rel`: S4's refusal, naming each field and its reason."""
        check_header(rel, text, made_by)
        if typed:
            bad = check_typed_record(rel, text, kind)
        else:
            missing, misplaced = record_kinds.derive_field_lines(text, schema.get("fields", []))
            bad = [(f, "is missing") for f in missing] + [(f, "is out of the row's order") for f in misplaced]
        if bad:
            raise ValueError("; ".join(f"{key} {why}" for key, why in bad))

    # the placement: the row's home with the build for its `builds/*/` segment, and the name its rule gives
    memory_root = (read_design_conf(root).get("MEMORY_ROOT") or "memory").strip().strip("/")
    if not pathlib.Path(root, memory_root, "builds", build).is_dir():
        raise ValueError(f"{memory_root}/builds/{build}/ is no build folder of this tree")
    glob = str(home).replace("builds/*/", f"builds/{build}/", 1)
    folder = glob.rsplit("/", 1)[0]
    if "*" in folder or "builds/*/" not in str(home):
        raise ValueError(f"its home {home} places no record under one build")
    today = datetime.date.today().isoformat()
    seq = None
    if typed:
        if name:
            raise ValueError(f"--name names a record of a row that mints none, and {kind} mints its own")
        rel = f"{memory_root}/builds/{build}/build/{today}-build-{unit}-{kind}-1.md"   # provisional, for the check
        given_id = None
    elif not rule:
        if not name:
            raise ValueError(f"--name <stem> is required: the {kind} row's id-rule is empty, so no grammar "
                             f"mints its name")
        if name in (".", "..") or any(c in name for c in "/\\") or not name.strip():
            raise ValueError(f"--name {name!r} is not one path segment")
        rel = f"{folder}/{name}.md"
        if not fnmatch.fnmatchcase(rel, glob):
            raise ValueError(f"--name {name}: {rel} misses the {kind} row's home {home}")
        hit = next((k for k in TYPED_RECORD_KINDS if derive_record_name(k).search(rel)), None)
        if hit:
            raise ValueError(f"--name {name}: {rel} is a {hit} record's name, graded by that kind alone")
        given_id = name
    elif rule == SEQ_RULE + ".md":
        if name:
            raise ValueError(f"--name names a record of a row that mints none, and {kind} mints its own")
        seq = (unit.split("-", 1)[0], build)   # the counter's family is the serving unit's
        rel, given_id = f"{folder}/{seq[0]}-{build}-0.md", None   # provisional, for the check
    else:
        raise ValueError(f"its id-rule {rule} holds a placeholder this door mints only in a typed kind")
    text = render_text(1)
    check_text(rel, text)
    key = derive_content_key(kind, read_key_fields(rel, text), given_id)

    # the listing: a record of the kind whose re-derived key matches is the same write
    grammars = {k: derive_record_name(k) for k in TYPED_RECORD_KINDS}
    for path in record_kinds.read_tracked(root, str(home)):
        hits = [k for k, g in grammars.items() if g.search(path)]
        if (kind not in hits) if typed else hits:
            continue
        p = pathlib.Path(root, path)
        if not p.is_file():
            continue
        stem = p.stem if not rule else None
        supplied = read_key_fields(path, p.read_bytes().decode("utf-8", "replace"))
        other = None if supplied is None else derive_content_key(kind, supplied, stem)   # an unread header has no key
        if other == key:
            return "exists", path, key, []
        if given_id is not None and path == rel:
            raise ValueError(f"{path} already holds the record {given_id}, its content key "
                             f"{other or 'unread, its header refusing to read'}, not {key}")
    if given_id is not None and pathlib.Path(root, rel).exists():
        raise ValueError(f"{rel} already exists, untracked: a different value under an existing id")

    # the authority and the mint
    lines, made_by = ([], "owner") if seq else read_mint_authority(root, build)
    if typed:
        def check_written(at, written):
            """The bytes `write_record` is about to write: the template's render, refused by the kind's check."""
            nonlocal text
            n = re.search(r"-(\d+)\.md$", at).group(1)
            if written != render_text(n, made_by):
                raise ValueError(f"the factory's layout and the {kind} template disagree at {at}")
            check_text(at, written, made_by)
            text = written   # the bytes a refused stage undoes
        rel = write_record(root, build, unit, kind, title, ordered + [("Made-by", made_by), ("Origin", origin)], today,
                           check=check_written, place=lambda text: render_edge_lines(text, edge_rows))
    else:
        if seq:
            word, minted, floor = write_seq_mint(root, seq[0], build, key)
            if word == "waiting":
                return "waiting", minted, key, lines
            lines = lines + floor
            rel = f"{folder}/{minted}.md"
        text = render_text(1, made_by)
        check_text(rel, text, made_by)
        pathlib.Path(root, rel).parent.mkdir(parents=True, exist_ok=True)
        with open(pathlib.Path(root, rel), "x", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    refused = add_to_index(root, rel)
    if refused:
        undone = write_prior_bytes(root, rel, text.encode("utf-8"), None)
        raise ValueError(f"{rel} was not staged, {undone}: {refused}")
    return "wrote", rel, key, lines


# -------------------------------------------------------------------------------- the fixture
# each door's flags over the fixture, and a flag only it takes, which every other door refuses
DOOR_ARGV = {
    "exception": (["--principle", "principle.p1", "--excuses", "the fixture", "--reason", "the typed-kinds round trip"],
                  ["--principle", "principle.p1"]),
    "change": (["--tag", "unit.fixture", "--action", "add", "--mark", "semantic", "--before", "none",
                "--after", "unit.fixture@0123abcd"], ["--tag", "unit.fixture"]),
    "override": (["--rule", "practice.verify", "--words", "skip the bar on this one", "--session", "fixture"],
                 ["--rule", "practice.verify"]),
    # the fixture's first commit carries the trailer, so HEAD is a fix of this leg when the door runs
    "red-fix": (["--leg", "the fixture leg", "--red-line", "FAIL the fixture leg", "--commit", "HEAD"],
                ["--leg", "the fixture leg"]),
    "disposition": (["--item", "item.plan.exit", "--disposition", "continue", "--channel", "terminal"],
                    ["--item", "item.plan.exit"]),
    "recommendation": (["--stage", "design", "--score", "review", "--source", "scored-signals-and-reasoning",
                        "--binds", "no", "--reason", "pending", "--role", "command",
                        "--signals", "3 units in the generated region"], ["--stage", "design"]),
}


def run_door(root, kind, unit, flags):
    """`new <kind>` over the fixture's build: `(exit, what it printed)`, argparse's refusal an exit too."""
    import contextlib
    import io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        try:
            rc = main(["new", kind, "--root", str(root), "--build", "tKinds", "--unit", unit, *flags])
        except SystemExit as exc:
            rc = exc.code
    return rc, buf.getvalue()


def check_bindings(root, plant, written, run_git):
    """`written`, `[(kind, rel)]` tracked in the fixture's repository: each read `bound` as its kind by
    `tree_lib.read_bindings`, and `gen_build_index.py --print-bindings` printing its `S` row and no `A` row.
    -> the failures, an empty `written` among them."""
    import subprocess
    from tree_lib import read_bindings   # noqa: E402
    bad = []
    tracked = [p for p in run_git("ls-files").split("\n") if p]
    binds = read_bindings(str(root), tracked, read_design_conf(root))
    for kind, rel in written:
        rec = binds.get(rel) or {"state": "absent", "kind": None, "why": "not read"}
        if rec["state"] != "bound" or rec["kind"] != kind:
            bad.append(f"{kind}: {rel} reads {rec['state']} as {rec['kind']} — {rec['why']}")
        else:
            print(f"build-records: {plant} · {kind} · {rel} · bound")
    p = subprocess.run([sys.executable, str(KIT / "gen_build_index.py"), "--print-bindings"], cwd=root,
                       capture_output=True, text=True, encoding="utf-8")
    lines = p.stdout.splitlines()
    if p.returncode != 0:
        bad.append(f"--print-bindings exited {p.returncode}: {(p.stdout + p.stderr).strip()[:300]}")
    bad += [f"--print-bindings printed {ln}" for ln in lines if ln.startswith("A\t")]
    # no A row is an answer only where the predicate read the records: each owes its S row
    bad += [f"--print-bindings printed no S row for {rel}" for kind, rel in written
            if not any(ln.startswith(f"S\t{rel}\t{kind}\t") for ln in lines)]
    if not written:
        bad.append("no typed kind was written, so no A row proves nothing")
    return bad


#: the fields the `typed-kinds` plant gives the kinds that declare a repeatable field, as `read_record` returns them
REPEAT_FIELDS = {
    "inventory": {"Input": "memory/builds/tKinds/README.md@0123abcd", "Of": ["tKinds @ 0123abcd", "tOld @ 4567cdef"],
                  "Verdict": ["ARCH-tKinds-1 · kept · its door stands", "ARCH-tOld-1 · retired · nothing reads it"]},
    "diff": {"Feature": "feature.record-door", "Base": "0123abcd", "Head": "4567cdef",
             "Change": ["close record · interface added · additive", "record door · contract changed · breaking"],
             "Affected": "ARCH-tKinds-1", "Triggers": "interface-change", "Level": "feature",
             "Route": "item.design.decompose"},
}


def derive_field_pairs(fields, most=None):
    """`fields`, a reader's answer, as the `(key, value)` pairs a writer takes, at most `most` of each list."""
    return [(key, one) for key, value in fields.items()
            for one in (value[:most] if isinstance(value, list) else [value])]


def check_repeat_plant(root, written):
    """TOOL-dIndexedDesign-43 S1, S2 and TOOL-dIndexedDesign-53 S14 over `written`'s record of each `REPEAT_FIELDS`
    kind: read back whole with no refusal, a list per repeatable field, a list of one where a line stands alone,
    a field of blank lines alone missing, and a field the kind does not name still refused twice, at the read and
    at the write. -> the failures."""
    bad = []
    for kind, fields in REPEAT_FIELDS.items():
        if kind not in written:
            bad.append(f"{kind}: no record of it was written, so its repeatable fields went unread")
            continue
        rel, once = written[kind], {k: v[:1] if isinstance(v, list) else v for k, v in fields.items()}
        alone = "\n".join(f"- **{k}:** {v}" for k, v in derive_field_pairs(fields, 1))
        for said, text, want in (("as written", (root / rel).read_text(encoding="utf-8"), fields),
                                 ("one line per field", alone, once)):
            got, refused, _name = read_record(rel, text, kind)
            if refused or got != want:
                bad.append(f"{kind}: {said}, it read back {got} refused {refused}, not {want}")
        for many in (k for k, v in fields.items() if isinstance(v, list)):
            blank = "\n".join(f"- **{k}:** {'  ' if k == many else v}" for k, v in derive_field_pairs(fields))
            if read_record(rel, blank, kind)[1] != [(many, "is missing")]:
                bad.append(f"{kind}: two blank {many} lines are not refused as missing")
        key = next(iter(fields))
        if [k for k, why in read_record(rel, f"{alone}\n- **{key}:** x", kind)[1] if "is given twice" in why] != [key]:
            bad.append(f"{kind}: a second {key} line is not refused as given twice")
        if "is given twice" not in check_field_keys([(key, "x"), (key, "y")], kind):
            bad.append(f"{kind}: the writer takes a second {key} field")
    return bad


def check_overlap_plant(root, unit):
    """TOOL-dIndexedDesign-46 S3, S8 over the fixture build, whose one overlap record no `git add` has reached: two more
    of another day, whose names never clash with it, take the next two numbers and move no byte of it, each reads back
    with its pair rows passed over, and one with no `Read at` is refused naming that field alone. -> the failures."""
    folder, bad = pathlib.Path(root, "memory/builds/tKinds/build"), []
    held = {p.name: p.read_bytes() for p in folder.glob("*-overlap-*.md")}
    rows = [f"- {unit} · ARCH-tOther-{n} · kits/a.py · unacknowledged" for n in (1, 2)]
    said = [("Policy", "warn"), ("Read at", "0123abcd"), ("Caused-by", unit)]
    wrote = [write_record(root, "tKinds", unit, "overlap", "two pairs", said, today="2026-01-02", lines=rows) for _row in rows]
    if len(held) != 1 or [rel.rpartition("-")[2] for rel in wrote] != ["2.md", "3.md"]:
        bad.append(f"overlap: beside {sorted(held)}, untracked, two writes made {wrote}, not numbers 2 and 3")
    if any((folder / name).read_bytes() != body for name, body in held.items()):
        bad.append("overlap: a write moved the untracked record before it")
    text = (root / wrote[0]).read_text(encoding="utf-8")
    for what, body, want in (("two pair rows", text, []),
                             ("no `Read at`", text.replace("- **Read at:** 0123abcd\n", ""), [("Read at", "is missing")])):
        got = check_typed_record(wrote[0], body, "overlap")
        if got != want or not all(row in body for row in rows):
            bad.append(f"overlap: a record with {what} read back {got}, not {want}")
    return bad


def derive_flags(flags, flag, value):
    """`flags` with `flag`'s value replaced by `value`, or `flag value` appended where it is absent."""
    if flag not in flags:
        return [*flags, flag, value]
    at = flags.index(flag) + 1
    return [*flags[:at], value, *flags[at + 1:]]


def check_recommendation_plant(root, unit, run_git):
    """`--fixture --plant recommendation` (TOOL-dDeclaredLoop-22 AC1), over the fixture's committed build: a
    score record numbered 1 and a reason record numbered 2 answering it, each read back by `read` with every
    field; `--score maybe`, `--binds perhaps`, a two-word `--stage`, an `--answers` naming no record and a
    score record carrying `--answers` each exit 1 naming the field, writing nothing; both bound. -> failures."""
    import contextlib
    import io
    bad, written = [], []
    folder = root / "memory/builds/tKinds/build"
    score = DOOR_ARGV["recommendation"][0]
    reason = ["--stage", "design", "--score", "review", "--source", "scored-signals-and-reasoning", "--binds", "no",
              "--reason", "two units share a seam", "--role", "gov-spec-writer"]
    for n, flags, own in ((1, score, "Signals"), (2, reason, "Answers")):
        if n == 2:
            flags = derive_flags(flags, "--answers", pathlib.PurePosixPath(written[0][1]).stem)
        rc, said = run_door(root, "recommendation", unit, flags)
        got = re.search(r"wrote (\S+-recommendation-(\d+)\.md)", said)
        if rc != 0 or not got or got.group(2) != str(n):
            bad.append(f"record {n}: new recommendation exited {rc}, not 0 writing recommendation-{n}: "
                       f"{said.strip()[:200]}")
            return bad
        written.append(("recommendation", got.group(1)))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = main(["read", str(root / got.group(1))])
        missing = [k for k in (*KINDS["recommendation"]["required"], own) if f" · {k}: " not in buf.getvalue()]
        if rc != 0 or missing:
            bad.append(f"record {n}: read exited {rc}, missing {missing}: {buf.getvalue().strip()[:300]}")
        print(f"build-records: recommendation · record {n} · {got.group(1)} · read exit {rc}")
    held = sorted(p.name for p in folder.glob("*.md"))
    nowhere = f"2026-01-01-build-{unit}-recommendation-9"
    for field, flags in (("Score", derive_flags(score, "--score", "maybe")),
                         ("Binds", derive_flags(score, "--binds", "perhaps")),
                         ("Stage", derive_flags(score, "--stage", "design review")),
                         ("Answers", derive_flags(reason, "--answers", nowhere)),
                         ("Answers", derive_flags(score, "--answers", pathlib.PurePosixPath(written[0][1]).stem))):
        rc, said = run_door(root, "recommendation", unit, flags)
        if rc != 1 or (f"refused · {field}" not in said and f"; {field}" not in said):
            bad.append(f"{field}: exited {rc}, not 1 naming {field}: {said.strip()[:200]}")
        print(f"build-records: recommendation · refusal · {field} · exit {rc}")
    if sorted(p.name for p in folder.glob("*.md")) != held:
        bad.append("a refused recommendation door wrote a record")
    run_git("add", "-A")
    return bad + check_bindings(root, "recommendation", written, run_git)


#: the `Rerun` text of record 2026-12-14-build-TOOL-dLinkedLibrary-4-red-fix-22, typed before the door derived it
LEGACY_RERUN = ("test_codebase_map.py exits 0; check_gate_coverage.py ok over 5 artifacts; the three gate-coverage "
                "arms called directly pass; the suite awaits VERIFYING")


def check_red_fix_rerun_plant(root, unit, run_git):
    """`--fixture --plant red-fix-rerun` (TOOL-dLinkedLibrary-112 S4), over the fixture's committed build: a
    commit before the fix, the fix carrying the trailer, its child on HEAD and a side-branch descendant, then
    per case a ledger planted under the git dir and the door run: `ok` and `retried` at the child write the
    green form; `fail` at the child, `ok` before the fix, `ok` on the side branch and no ledger the OWED form.
    Each value is parsed back, and two typed values parse as legacy. -> the failures."""
    leg, bad = DOOR_ARGV["red-fix"][1][1], []

    def write_commit(name, *message):
        (root / name).write_text(name + "\n", encoding="utf-8")
        run_git("add", "-A")
        run_git("-c", "user.name=fx", "-c", "user.email=fx@example.invalid", "-c", "commit.gpgsign=false",
                "commit", "-q", *(x for m in message for x in ("-m", m)))
        return run_git("rev-parse", "HEAD").strip()

    before = write_commit("before.txt", "a commit before the fix")
    fix = write_commit("fix.txt", "the fix", f"{RED_FIX_TRAILER}: {leg}")
    run_git("checkout", "-q", "-b", "side")
    side = write_commit("side.txt", "a side-branch descendant of the fix")
    run_git("checkout", "-q", "main")
    child = write_commit("child.txt", "a child of the fix")
    ledger = pathlib.Path(run_git("rev-parse", "--absolute-git-dir").strip()) / GATE_LEDGER
    for case, status, head, form, needle in (
            ("ok at the child", "ok", child, "green", f"green · run run-ok · head {child}"),
            ("retried at the child", "retried", child, "green", f"green · run run-retried · head {child}"),
            ("fail at the child", "fail", child, "owed", f"its last run was fail at {child[:8]}"),
            ("ok before the fix", "ok", before, "owed", "does not follow the fix"),
            ("ok on the side branch", "ok", side, "owed", "is not on HEAD"),
            ("no ledger file", None, None, "owed", "no ledger row for the leg")):
        if status:   # another leg's row first, so the read keys on the name
            ledger.write_text(f"another leg\t1.0\tok\tk\t1\trun-other\t\tb\t{child}\n"
                              f"{leg}\t2.5\t{status}\tk\t2\trun-{status}\t\tb\t{head}\n", encoding="utf-8")
        elif ledger.exists():
            ledger.unlink()
        rc, said = run_door(root, "red-fix", unit, ["--leg", leg, "--red-line", "FAIL the fixture leg",
                                                    "--commit", fix[:8]])
        rel = (re.search(r"wrote (\S+)", said) or [None, ""])[1]
        rerun = read_red_fix(rel, (root / rel).read_bytes().decode("utf-8")).get("Rerun", "") if rc == 0 and rel else ""
        opening = "green · run" if form == "green" else "OWED · VERIFYING"
        parsed = read_rerun(rerun)[0]
        if rc != 0 or not rerun.startswith(opening) or needle not in rerun or parsed != form:
            bad.append(f"{case}: exited {rc}, Rerun {rerun!r} parsed {parsed}, not opening {opening!r} with "
                       f"{needle!r} and parsed {form}: {said.strip()[:200]}")
        print(f"build-records: red-fix-rerun · {case} · exit {rc} · Rerun {rerun}")
        print(f"build-records: red-fix-rerun · parse · {case} · read_rerun returned {parsed}")
    for case, value in (("the red-fix-22 record's Rerun", LEGACY_RERUN), ("a hand-typed value", "the fixture leg · green"),
                        ("a green form with a short head", f"green · run run-ok · head {child[:8]}")):
        parsed = read_rerun(value)
        if parsed != ("legacy", value):
            bad.append(f"parse, {case}: read_rerun returned {parsed}, not legacy")
        print(f"build-records: red-fix-rerun · parse · {case} · read_rerun returned {parsed[0]}")
    return bad


def check_red_fix_seen_plant(root, unit, run_git):
    """`--fixture --plant red-fix-seen` (TOOL-dLinkedLibrary-114 S5), over the fixture's committed build: a fix
    before the base, the base, one fix a leg after it, a side commit off HEAD's history and a tip, each
    fix's record written through the door, then a planted ledger and `seen red-fix` run over the range. One
    leg a case, since the ledger holds one row a leg: a green Rerun, ledger `ok` and `fail` after the fix,
    `ok` at the base, `fail` off HEAD and a held leg with no row; the fix before the base is not printed.
    Then the exits: 1 over the whole range, 0 over the tail whose records are all SEEN. -> the failures."""
    bad = []

    def write_commit(name, *message):
        (root / name).write_text(name + "\n", encoding="utf-8")
        run_git("add", "-A")
        run_git("-c", "user.name=fx", "-c", "user.email=fx@example.invalid", "-c", "commit.gpgsign=false",
                "commit", "-q", *(x for m in message for x in ("-m", m)))
        return run_git("rev-parse", "HEAD").strip()

    def run_seen(base):
        p = subprocess.run([sys.executable, str(pathlib.Path(__file__).resolve()), "seen", "red-fix", "--build",
                            "tKinds", "--base", base, "--root", str(root)], capture_output=True, text=True,
                           encoding="utf-8")
        return p.returncode, (p.stdout + p.stderr).strip()

    (root / "legs.json").write_text('[{"name": "seen-held", "chunk": "selftests"}, {"name": "seen-ok", "chunk": '
                                    '"records"}]\n', encoding="utf-8")
    with open(root / ".memory-tree.conf", "a", encoding="utf-8", newline="\n") as fh:
        fh.write('LEG_MANIFEST="legs.json"\n')
    early = write_commit("early.txt", "a fix before the base", f"{RED_FIX_TRAILER}: seen-early")
    base = write_commit("base.txt", "the base")
    # the SEEN legs last, so the range after `seen-fail`'s fix holds them alone
    order = ("seen-base", "seen-side", "seen-held", "seen-fail", "seen-green", "seen-ok")
    fixes = {leg: write_commit(f"{leg}.txt", f"fix {leg}", f"{RED_FIX_TRAILER}: {leg}") for leg in order}
    run_git("checkout", "-q", "-b", "side")
    side = write_commit("side.txt", "a side commit, after every fix and off HEAD's history")
    run_git("checkout", "-q", "main")
    tip = write_commit("tip.txt", "the tip")
    ledger = pathlib.Path(run_git("rev-parse", "--absolute-git-dir").strip()) / GATE_LEDGER

    def write_ledger(rows):
        ledger.write_text("".join(f"{leg}\t1.0\t{status}\tk\t1\trun-{leg}\t\tb\t{head}\n"
                                  for leg, status, head in rows), encoding="utf-8")

    for leg, sha in (("seen-early", early), *fixes.items()):
        write_ledger([("seen-green", "ok", tip)] if leg == "seen-green" else [])   # the green case's Rerun alone is green
        rc, said = run_door(root, "red-fix", unit, ["--leg", leg, "--red-line", f"FAIL {leg}", "--commit", sha[:8]])
        if rc != 0:
            bad.append(f"door, {leg}: exited {rc}: {said.strip()[:200]}")
    if bad:
        return bad
    run_git("add", "-A")
    run_git("-c", "user.name=fx", "-c", "user.email=fx@example.invalid", "-c", "commit.gpgsign=false",
            "commit", "-qm", "the records")
    write_ledger([("seen-ok", "ok", tip), ("seen-fail", "fail", tip), ("seen-base", "ok", base), ("seen-side", "fail", side)])
    rc, said = run_seen(base)
    print("\n".join(f"build-records: red-fix-seen · {ln}" for ln in said.splitlines()))
    for case, leg, state, where, needle in (
            ("a green Rerun", "seen-green", "SEEN", "bar", "record run run-seen-green"),
            ("ledger ok after the fix", "seen-ok", "SEEN", "bar", "ledger run run-seen-ok"),
            ("ledger fail after the fix", "seen-fail", "RED", "bar", f"its last run was fail at {tip[:8]}"),
            ("ledger ok at the base", "seen-base", "OWED", "bar", ""),
            ("ledger fail off HEAD", "seen-side", "OWED", "bar", ""),
            ("a held leg with no row", "seen-held", "OWED", "held", "")):
        if not any(f" · {leg} · {state} · {where} · " in ln and needle in ln for ln in said.splitlines()):
            bad.append(f"{case}: no line reads {leg} · {state} · {where}{' with ' + needle if needle else ''}: "
                       f"{said[:600]}")
    if "seen-early" in said:
        bad.append(f"the fix before the base is printed, so the base bound is not applied: {said[:600]}")
    last = (said.splitlines() or [""])[-1]
    for case, at, want, summary in (
            ("the whole range", base, 1, "6 record(s) · 2 seen · 3 owed · 1 red"),
            ("the all-SEEN tail", fixes["seen-fail"], 0, "2 record(s) · 2 seen · 0 owed · 0 red")):
        if at != base:
            rc, said = run_seen(at)
            last = (said.splitlines() or [""])[-1]
        if rc != want or last != f"{SAY_SEEN} · {summary}":
            bad.append(f"exit, {case}: exited {rc}, not {want}, its last line {last!r}, not the summary {summary!r}")
        print(f"build-records: red-fix-seen · exit · {case} · {rc} · {last}")
    return bad


def check_door_kits(*kits):
    """`no <home> kit beside this one` for the first `(home, anchor)` of `kits` that does not resolve, the reason a
    door's plant is skipped, else an empty string."""
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    for home, anchor in kits:
        try:
            resolve_kit_dir(home, anchor, KIT)
        except LookupError:
            return f"no {home} kit beside this one"
    return ""


def seed_ask_repo(top, name, policy=None):
    """The `ask-door` plant's seed (TOOL-dTotalRecall-7 AC4): a git repository `top/name` whose one commit on
    `main` holds a `.memory-tree.conf` declaring `example:EXMP`, this kit's `record-kinds.toml` at its kit
    path, and the build folder `tDoor` with its README and no `BACKLOG.md`, plus `policy` as its
    `.governance/policy.toml` where given; no remote. -> its path."""
    import record_kinds  # noqa: E402  the registry's kit path
    import subprocess
    root = pathlib.Path(top, name)
    files = {".memory-tree.conf": 'MEMORY_ROOT=memory\nFAMILIES="example:EXMP"\n',
             "memory/builds/tDoor/README.md": "# tDoor\n",
             f"{record_kinds.derive_kit_rel()}/{record_kinds.REGISTRY}": (KIT / record_kinds.REGISTRY).read_bytes().decode("utf-8")}
    if policy is not None:
        files[".governance/policy.toml"] = policy
    for rel, text in files.items():
        pathlib.Path(root, rel).parent.mkdir(parents=True, exist_ok=True)
        with open(pathlib.Path(root, rel), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    for argv in (("init", "-q", "--template="), ("symbolic-ref", "HEAD", "refs/heads/main"),
                 ("config", "user.name", "fx"), ("config", "user.email", "fx@example.invalid"),
                 ("config", "commit.gpgsign", "false"), ("config", "core.autocrlf", "false"),
                 ("add", "-A"), ("commit", "-qm", "the ask-door seed")):
        subprocess.run(["git", *argv], cwd=str(root), capture_output=True, check=True)
    return root


def run_ask_door(root, *flags):
    """`gov_record.py new ask --build tDoor <flags>` run from this kit in the seed `root`: `(exit, output)`."""
    import subprocess
    p = subprocess.run([sys.executable, str(KIT / "gov_record.py"), "new", "ask", "--build", "tDoor", *flags],
                       cwd=str(root), capture_output=True, text=True, encoding="utf-8", errors="replace",
                       stdin=subprocess.DEVNULL, timeout=600)
    return p.returncode, (p.stdout + p.stderr).strip()


#: The renderer plants of TOOL-dTotalRecall-41 AC3 and AC4, each the body of `plant(ask_id, filed, text, unit,
#: pointer, clauses)` over `real`, the renderer it rebinds.
RENDER_PLANTS = {
    "drop-clauses": "return real(ask_id, filed, text, unit, pointer)",
    "second-ask": "return real(ask_id, filed, text, unit, pointer, clauses) + '\\n' + "
                  "real(ask_id + '9', filed, 'planted', clauses=clauses)",
}


#: The stage plants of TOOL-dTotalRecall-122 S1, each the body of `plant(root, rel)` over `real`, the stage it
#: rebinds: another writer's `foreign` line lands in the file, and git refuses the stage or takes both.
STAGE_PLANTS = {
    "foreign-refused": "return 'planted: git refused'",
    "foreign-staged": "return real(root, rel)",
}
FOREIGN_LINE = "- EXMP-tDoor-99 · filed 2026-01-01 · another writer's ask"


def check_node_writer_plant():
    """`--fixture --plant node-writer` (TOOL-dWellOiledMachine-32 AC10): the record door's node writer in a clone of
    a seed holding this kit's registry and a build `xLeased` whose `RUN.md` names `session: s-run` and this host's
    `host:` (TOOL-dWellOiledMachine-63 §8 F2), over a bare
    remote, each call a `new deviation` with `CLAUDE_CODE_SESSION_ID` removed unless the case sets it: under a
    live build lease held by this node's fleet tag and `s-run` it writes, its `Made-by` `lease-xLeased`; under one
    held by `s-other`, or by another fleet tag, it is refused exit 2 naming the holder; and with
    `CLAUDE_CODE_SESSION_ID=s-other` under the `s-run` lease it is refused. -> `(failures, cases)`, or `(None,
    why)` where the unattended or the loop kit does not resolve beside this one."""
    import subprocess
    import tempfile
    import backlog  # noqa: E402  the sibling resolver
    import record_kinds  # noqa: E402  the registry's kit path
    from deviation_join import remove_tree   # noqa: E402  the kit's fixture helper
    if absent := check_door_kits(("unattended", "unattended.sh"), ("loop", "breakpoints.py")):
        return None, absent
    bad, cases, top = [], [0], pathlib.Path(tempfile.mkdtemp(prefix="nw-"))
    unit = "TOOL-xLeased-2"

    def run_git(root, *args):
        return subprocess.run(["git", *args], cwd=str(root), capture_output=True, text=True, encoding="utf-8",
                              check=True).stdout

    def run_deviation(root, reason, session=None):
        env = {k: v for k, v in os.environ.items() if k != "CLAUDE_CODE_SESSION_ID"}
        if session is not None:
            env["CLAUDE_CODE_SESSION_ID"] = session
        fields = (f"Departs from={unit}@rev-1", "Hand-off=spec-to-code", "Before=b", "After=a",
                  "Cause=builder discovery", f"Reason={reason}", "Evidence=e", "Risk=additive", "Approver=p",
                  "Follow-through=gap x", f"Caused-by={unit}")
        p = subprocess.run([sys.executable, str(KIT / "gov_record.py"), "new", "deviation", "--build", "xLeased",
                            "--unit", unit, "--title", "t", *(x for f in fields for x in ("--field", f))],
                           cwd=str(root), capture_output=True, text=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=600, env=env)
        return p.returncode, (p.stdout + p.stderr).strip()

    def check_case(case, got, rc, needles):
        lack = [n for n in needles if n not in got[1]]
        cases[0] += 1
        if got[0] != rc or lack:
            bad.append(f"{case}: exited {got[0]}, not {rc}; missing {lack}: {got[1][:300]}")
        print(f"build-records: node-writer · {case} · exit {got[0]}")

    try:
        seed = top / "seed"
        files = {".memory-tree.conf": 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n', ".unattended.conf": 'RUN_CLAIMS="on"\n',
                 "memory/builds/xLeased/README.md": "---\nslug: xLeased\n---\n\n# xLeased\n",
                 "memory/builds/xLeased/RUN.md": "# xLeased - run state\n\n## Run facts\nphase: RUNNING\nsession: s-run\n"
                                                 f"host: {read_host_name()}\n",
                 f"memory/builds/xLeased/spec/2026-09-01-spec-{unit}.md":
                     f"# {unit} — the leased unit\n\n**Status:** INPROGRESS · rev-1 · 2026-09-01 · node d · Tier-2 · base 0123abcd\n",
                 f"{record_kinds.derive_kit_rel()}/{record_kinds.REGISTRY}": (KIT / record_kinds.REGISTRY).read_bytes().decode("utf-8")}
        for rel, text in files.items():
            pathlib.Path(seed, rel).parent.mkdir(parents=True, exist_ok=True)
            pathlib.Path(seed, rel).write_bytes(text.encode("utf-8"))
        for argv in (("init", "-q", "--template="), ("symbolic-ref", "HEAD", "refs/heads/main"),
                     ("config", "user.name", "fx"), ("config", "user.email", "fx@example.invalid"),
                     ("config", "commit.gpgsign", "false"), ("config", "core.autocrlf", "false"),
                     ("add", "-A"), ("commit", "-qm", "the node-writer seed")):
            run_git(seed, *argv)
        run_git(top, "init", "-q", "--bare", "--template=", "r.git")
        run_git(seed, "push", "-q", (top / "r.git").as_posix(), "HEAD:refs/heads/main")
        run_git(top / "r.git", "symbolic-ref", "HEAD", "refs/heads/main")
        run_git(top, "clone", "-q", "-c", "core.autocrlf=false", (top / "r.git").as_posix(), "a")
        a = top / "a"
        for argv in (("config", "user.name", "fx"), ("config", "user.email", "fx@example.invalid"),
                     ("config", "core.autocrlf", "false")):
            run_git(a, *argv)
        loop = str(backlog.resolve_kit_dir("loop", "breakpoints.py", KIT))
        if loop not in sys.path:
            sys.path.insert(0, loop)
        from breakpoints import run_sourced   # noqa: E402  the driver's fleet tag, as the lease reader reads it
        _rc, mine = run_sourced(a, "load_driver_conf >/dev/null 2>&1; resolve_fleet_tag 2>/dev/null")
        mine = mine.strip() or "-"

        def write_lease(tag, session):
            now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            msg = (f"gov-claim xLeased/build\n\nslug: xLeased\nnode: {tag}\nhost: h\nsession: {session}\nkeepalive: k\n"
                   f"status: live\nlease-utc: {now}\nbeat-utc: {now}\nepoch: 1\nkind: build\nfleet-tag: {tag}\nrenews: yes")
            tree = subprocess.run(["git", "mktree"], cwd=str(a), input="", capture_output=True, text=True,
                                  encoding="utf-8", check=True).stdout.strip()
            run_git(a, "push", "-q", "-f", FX_REMOTE, f"{run_git(a, 'commit-tree', tree, '-m', msg).strip()}:"
                                                     "refs/gov/leases/xLeased/build")

        write_lease(mine, "s-other")
        check_case("another session's lease", run_deviation(a, "r1"), 2,
                   [f"refused deviation: the build lease of xLeased reads live, held by {mine} session s-other"])
        write_lease("z", "s-run")
        check_case("another node's lease", run_deviation(a, "r2"), 2,
                   ["refused deviation: the build lease of xLeased reads live, held by z session s-run"])
        write_lease(mine, "s-run")
        check_case("a session of its own under the run's lease", run_deviation(a, "r3", session="s-other"), 2,
                   [f"refused deviation: the build lease of xLeased reads live, held by {mine} session s-run"])
        check_case("the run's own lease", run_deviation(a, "r4"), 0, ["wrote memory/builds/xLeased/build/"])
        made = [ln for p in sorted((a / "memory/builds/xLeased/build").glob("*-deviation-*.md"))
                for ln in p.read_bytes().decode("utf-8").splitlines() if ln.startswith("- **Made-by:**")]
        cases[0] += 1
        if made != ["- **Made-by:** lease-xLeased"]:
            bad.append(f"the run's own lease: the records' Made-by lines read {made}, not one lease-xLeased")
    except (subprocess.CalledProcessError, OSError) as exc:
        bad.append(f"the fixture could not be built: {exc}")
    finally:
        remove_tree(top)
    return bad, cases[0]


def check_door_header_plant():
    """`--fixture --plant door-header` (TOOL-dTotalRecall-19 AC1 to AC3, AC5): the record door's header in a
    clone of a seed holding this kit's registry, over a bare remote: a `log` with no `--caused-by` refused
    naming `Caused-by` with a clean status; a cause the corpus does not define refused; `Made-by` `owner`
    with the lease free and `lease-<slug>` with this session's lease taken first, each read back through
    `tree_lib.read_header_edges`; one `--edge` line under its heading; and an unregistered type, an anchor
    the record lacks and two lines of one type under one heading each refused with nothing written; then
    `root = true` on the `log` row, which admits no cause. TOOL-dTotalRecall-43 adds `field-newline` and
    `edge-newline` (AC37), each refused with nothing written, and the mint beside an untracked draft and
    under `mint-collision` (AC43). TOOL-dTotalRecall-121 adds `field-name-newline` and `field-name-twice`,
    each refused with nothing written, and `index-lock`: the clone's index lock held, the door refuses
    naming git's refusal with the record gone, and the same call with the lock gone writes. TOOL-dTotalRecall-117 adds the content key's cases: the replay `exists`, and the
    same call with another unit, title, cause, edge, no edge or build, and a typed pair differing in its unit,
    each refused or a fresh `wrote` and none `exists`. TOOL-dTotalRecall-122 adds `foreign line`, another
    writer's line kept where the stage is refused, and `unread header`, a record of two cause lines refused and
    never `exists`. -> `(failures, cases)`, or `(None, why)` where a kit the door runs beside does not resolve."""
    import subprocess
    import tempfile
    import backlog  # noqa: E402  the sibling resolver
    import record_kinds  # noqa: E402  the registry's kit path
    from deviation_join import remove_tree   # noqa: E402  the kit's fixture helper
    from tree_lib import read_bindings, read_header_edges, read_text
    if absent := check_door_kits(("unattended", "unattended.sh"), ("loop", "breakpoints.py"),
                                 ("playbook", "edge_grammar.py")):
        return None, absent
    bad, cases, top = [], [0], pathlib.Path(tempfile.mkdtemp(prefix="hdr-"))
    unit, folder = "TOOL-dTotalRecall-2", "memory/builds/dTotalRecall/prompts"
    conf = {"MEMORY_ROOT": "memory", "FAMILIES": "tooling:TOOL"}

    def run_git(root, *args):
        return subprocess.run(["git", *args], cwd=str(root), capture_output=True, text=True, encoding="utf-8",
                              check=True).stdout

    def run_door(root, *flags):
        p = subprocess.run([sys.executable, str(KIT / "gov_record.py"), "new", *flags], cwd=str(root),
                           capture_output=True, text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                           timeout=600, env={**os.environ, "CLAUDE_CODE_SESSION_ID": "s-mine"})
        return p.returncode, (p.stdout + p.stderr).strip()

    def check_case(case, got, rc, needles, root, bans=()):
        status = run_git(root, "status", "--porcelain").strip() if rc and root is not None else ""
        lack, held = [n for n in needles if n not in got[1]], [b for b in bans if b in got[1]]
        cases[0] += 1
        if got[0] != rc or lack or held or status:
            bad.append(f"{case}: exited {got[0]}, not {rc}; missing {lack}; carrying {held}; status {status!r}: {got[1][:300]}")
        print(f"build-records: door-header · {case} · exit {got[0]}")

    def read_header(root, name):
        rel = f"{folder}/{name}.md"
        try:
            text = read_text(str(root / rel))
        except OSError:
            return {}
        edges = read_header_edges(text, rel, read_bindings(str(root), [rel], conf).get(rel))
        return {e["type"]: (e.get("kind"), e["targets"]) if e["type"] == "serves" else e["targets"] for e in edges}

    try:
        seed = top / "seed"
        files = {".memory-tree.conf": 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n', ".unattended.conf": 'RUN_CLAIMS="on"\n',
                 "memory/builds/dTotalRecall/README.md": "---\nslug: dTotalRecall\n---\n\n# dTotalRecall\n",
                 "memory/builds/dOther/README.md": "---\nslug: dOther\n---\n\n# dOther\n",
                 f"memory/builds/dTotalRecall/spec/2026-09-01-spec-{unit}.md":
                     f"# {unit} — the door\n\n**Status:** INPROGRESS · rev-1 · 2026-09-01 · node d · Tier-2 · base 0123abcd\n",
                 f"{record_kinds.derive_kit_rel()}/{record_kinds.REGISTRY}": (KIT / record_kinds.REGISTRY).read_bytes().decode("utf-8")}
        for rel, text in files.items():
            pathlib.Path(seed, rel).parent.mkdir(parents=True, exist_ok=True)
            pathlib.Path(seed, rel).write_bytes(text.encode("utf-8"))
        for argv in (("init", "-q", "--template="), ("symbolic-ref", "HEAD", "refs/heads/main"),
                     ("config", "user.name", "fx"), ("config", "user.email", "fx@example.invalid"),
                     ("config", "commit.gpgsign", "false"), ("config", "core.autocrlf", "false"),
                     ("add", "-A"), ("commit", "-qm", "the door-header seed")):
            run_git(seed, *argv)
        run_git(top, "init", "-q", "--bare", "--template=", "r.git")
        run_git(seed, "push", "-q", (top / "r.git").as_posix(), "HEAD:refs/heads/main")
        run_git(top / "r.git", "symbolic-ref", "HEAD", "refs/heads/main")
        run_git(top, "clone", "-q", "-c", "core.autocrlf=false", (top / "r.git").as_posix(), "a")
        a = top / "a"
        for argv in (("config", "user.name", "fx"), ("config", "user.email", "fx@example.invalid"),
                     ("config", "core.autocrlf", "false")):
            run_git(a, *argv)
        base = ["log", "--build", "dTotalRecall", "--unit", unit, "--title", "A note"]
        check_case("causeless", run_door(a, *base, "--name", "n0"), 2, ["refused log", "Caused-by"], a)   # AC1
        check_case("unresolved cause", run_door(a, *base, "--name", "n0", "--caused-by", "TOOL-dTotalRecall-99"), 2,
                   ["Caused-by TOOL-dTotalRecall-99 does not resolve"], a)
        for case, edge, needle in (("edge type", "a-note implemnts=feature.x", "implemnts is no type"),   # AC3
                                   ("edge anchor", "nope implements=feature.x", "no heading of that anchor"),
                                   ("edge twice", "a-note implements=feature.y", "a second implements line")):
            twice = ["--edge", "a-note implements=feature.x"] if case == "edge twice" else []
            check_case(case, run_door(a, *base, "--name", "n0", "--caused-by", unit, *twice, "--edge", edge), 2, [needle], a)
        # TOOL-dTotalRecall-43 AC37: a line break in a --field value or an --edge is refused, nothing written
        check_case("field-newline", run_door(a, *base, "--name", "n0", "--caused-by", unit, "--field",
                                             "Note=x\n- **Supersedes:** y"), 2, ["Note", "a value is one line"], a)
        check_case("edge-newline", run_door(a, *base, "--name", "n0", "--caused-by", unit, "--edge",
                                            "a-note implements=feature.x\n**Caused-by:** X"), 2,
                   ["--edge holds a line feed"], a)
        # TOOL-dTotalRecall-121 AC1: a field name outside the grammar or given twice; AC3: a stage git refuses
        check_case("field-name-newline", run_door(a, *base, "--name", "n0", "--caused-by", unit, "--field",
                                                  "Note\n**Commissions:** TOOL-dTotalRecall-3\n- **Z=v"), 2,
                   ["the field name 'Note\\n**Commissions", "outside the key grammar"], a)
        check_case("field-name-twice", run_door(a, *base, "--name", "n0", "--caused-by", unit, "--field", "Note=x",
                                                "--field", "Note=y"), 2, ["the field Note is given twice"], a)
        lock, locked = a / ".git" / "index.lock", f"{folder}/n-lock.md"
        lock.write_bytes(b"")
        check_case("index-lock", run_door(a, *base, "--name", "n-lock", "--caused-by", unit), 2,
                   [f"{locked} was not staged, so it was removed: ", "index.lock"], a)
        if (a / locked).exists():
            bad.append("index-lock: the record git would not stage is still there")
        lock.unlink()
        check_case("index-lock gone", run_door(a, *base, "--name", "n-lock", "--caused-by", unit), 0,
                   [f"wrote {locked}"], a)
        # TOOL-dTotalRecall-122 AC1: the stage refused over a record another writer appended to
        foreign = a / folder / "n-foreign.md"
        check_case("foreign line", run_planted_door(a, "foreign-refused", *base[1:], "--name", "n-foreign",
                                                    "--caused-by", unit, kind=("log",)), 2,
                   [f"{folder}/n-foreign.md was not staged, and it moved since it was written", "planted: git refused"],
                   None)
        if not foreign.is_file() or FOREIGN_LINE.encode("utf-8") not in foreign.read_bytes():
            bad.append("foreign line: the bytes another writer appended are gone")
        foreign.unlink(missing_ok=True)
        name = "2026-11-23-prompt-TOOL-dTotalRecall-2-owner"
        check_case("made-by owner", run_door(a, *base, "--name", name, "--caused-by", unit, "--edge",
                                             "a-note implements=feature.x"), 0, [f"wrote {folder}/{name}.md"], a)   # AC2
        got = read_header(a, name)
        if got != {"serves": ("log", [unit]), "made-by": ["owner"], "caused-by": [unit]}:
            bad.append(f"made-by owner: the header reads back {got}")
        lines = (a / folder / f"{name}.md").read_bytes().decode("utf-8").split("\n")
        if lines[:2] != ["# A note", "**Edges:** implements=feature.x"]:
            bad.append(f"made-by owner: the edge line is not under its heading: {lines[:3]}")
        # TOOL-dTotalRecall-117 AC1: the content key holds each supplied input, so the replay alone is `exists`; each
        # record is committed before the next case, so a refusal's clean status reads that case's door alone
        run_git(a, "commit", "-q", "--allow-empty", "-m", "the made-by owner record")
        edge, other, where = "a-note implements=feature.x", "TOOL-dTotalRecall-3", f"{folder}/{name}.md"
        call = {"--build": "dTotalRecall", "--unit": unit, "--title": "A note", "--name": name, "--caused-by": unit,
                "--edge": edge}
        for case, flags, rc, needle in (
                ("replay", {}, 0, f"exists {where} key "),
                ("unit", {"--unit": other}, 2, "already holds the record"),
                ("title", {"--title": "B note", "--edge": "b-note implements=feature.x"}, 2, "already holds the record"),
                ("cause", {"--caused-by": name}, 2, "already holds the record"),
                ("edge", {"--edge": "a-note implements=feature.y"}, 2, "already holds the record"),
                ("no edge", {"--edge": None}, 2, "already holds the record"),
                ("build", {"--build": "dOther"}, 0, f"wrote {where.replace('/dTotalRecall/', '/dOther/', 1)}")):
            got = run_door(a, "log", *(t for k, v in {**call, **flags}.items() if v is not None for t in (k, v)))
            check_case(case, got, rc, [needle], a, () if case == "replay" else ("exists ",))
        # TOOL-dTotalRecall-122 AC7: a listed record of two cause lines has no key, so it is refused and never `exists`
        again = [*base, "--name", "n-unread", "--caused-by", unit]
        got = run_door(a, *again)
        if got[0] != 0:
            bad.append(f"unread header: the record was not written: {got[1][:300]}")
        run_git(a, "commit", "-q", "-m", "the record before its second cause")
        unread = a / folder / "n-unread.md"
        line = f"**Caused-by:** {unit}\n".encode("utf-8")
        unread.write_bytes(unread.read_bytes().replace(line, line * 2, 1))
        run_git(a, "commit", "-q", "-a", "-m", "its second cause")
        check_case("unread header", run_door(a, *again), 2, ["unread, its header refusing to read"], a, ("exists ",))
        typed =[t for k, v in (("Departs from", f"{unit}@rev-1"), ("Hand-off", "spec-to-code"), ("Before", "b"),
                                ("After", "a"), ("Cause", "builder discovery"), ("Reason", "r"), ("Evidence", "e"),
                                ("Risk", "additive"), ("Approver", "p"), ("Follow-through", "gap x"),
                                ("Caused-by", unit)) for t in ("--field", f"{k}={v}")]
        pair = []
        for who in (unit, other):
            run_git(a, "commit", "-q", "--allow-empty", "-m", "the record before")
            pair.append(run_door(a, "deviation", "--build", "dOther", "--unit", who, "--title", "t", *typed))
        check_case("typed", pair[1], 0, [f"-build-{other}-deviation-2.md key "], a, ("exists ",))
        if f"-build-{unit}-deviation-1.md key " not in pair[0][1]:
            bad.append(f"typed: the first deviation was not written: {pair[0][1][:300]}")
        run_git(a, "commit", "-q", "--allow-empty", "-m", "the typed pair")
        loop = str(backlog.resolve_kit_dir("loop", "breakpoints.py", KIT))
        if loop not in sys.path:
            sys.path.insert(0, loop)
        from breakpoints import run_sourced   # noqa: E402  the driver's fleet tag, as the lease reader reads it
        _rc, tag = run_sourced(a, "load_driver_conf >/dev/null 2>&1; resolve_fleet_tag 2>/dev/null")
        tag, now = tag.strip() or "-", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        msg = (f"gov-claim dTotalRecall/build\n\nslug: dTotalRecall\nnode: {tag}\nhost: h\nsession: s-mine\nkeepalive: k\n"
               f"status: live\nlease-utc: {now}\nbeat-utc: {now}\nepoch: 1\nkind: build\nfleet-tag: {tag}\nrenews: yes")
        tree = subprocess.run(["git", "mktree"], cwd=str(a), input="", capture_output=True, text=True, encoding="utf-8", check=True).stdout.strip()
        lease = run_git(a, "commit-tree", tree, "-m", msg).strip()
        run_git(a, "push", "-q", "-f", run_git(a, "remote").strip(), f"{lease}:refs/gov/leases/dTotalRecall/build")
        name = "2026-11-23-prompt-TOOL-dTotalRecall-2-lease"
        check_case("made-by lease", run_door(a, *base, "--name", name, "--caused-by", name.replace("lease", "owner")),
                   0, [f"wrote {folder}/{name}.md"], a)   # AC2 under the lease, its cause a record key
        got = read_header(a, name).get("made-by")
        if got != ["lease-dTotalRecall"]:
            bad.append(f"made-by lease: Made-by reads {got}, not lease-dTotalRecall")
        reg = a / record_kinds.derive_kit_rel() / record_kinds.REGISTRY
        reg.write_bytes(reg.read_bytes().replace(b'writer = "gov_record.py new log"\n',
                                                 b'writer = "gov_record.py new log"\nroot = true\n', 1))
        check_case("root log", run_door(a, *base, "--name", "n5"), 0, [f"wrote {folder}/n5.md"], a)   # AC5
        # TOOL-dTotalRecall-43 AC43: the mint counts an untracked draft and leaves it byte-identical; the plant
        # `mint-collision` creates the counted <n> between the count and the create, and <n+1> is written
        out, day = a / "memory/builds/dTotalRecall/build", datetime.date.today().isoformat()
        out.mkdir(parents=True, exist_ok=True)
        draft = out / f"{day}-build-{unit}-deviation-1.md"
        draft.write_bytes(b"an untracked draft\n")
        got = write_record(a, "dTotalRecall", unit, "deviation", "t", [("Caused-by", unit)])
        cases[0] += 1
        if not got.endswith("-deviation-2.md") or draft.read_bytes() != b"an untracked draft\n":
            bad.append(f"mint beside a draft: wrote {got}, the draft {'kept' if draft.is_file() else 'gone'}")
        print(f"build-records: door-header · mint beside a draft · {got.rsplit('/', 1)[-1]}")
        raced = []

        def write_racing_record(rel, _text):
            """The racing writer: the first <n> the mint is about to create, taken before it opens."""
            if not raced:
                raced.append(rel)
                pathlib.Path(a, rel).write_bytes(b"a racing writer\n")
        got = write_record(a, "dTotalRecall", unit, "deviation", "t", [("Caused-by", unit)], check=write_racing_record)
        cases[0] += 1
        if not (raced and raced[0].endswith("-deviation-3.md") and got.endswith("-deviation-4.md")):
            bad.append(f"mint-collision: the plant took {raced}, and the mint wrote {got}, not -deviation-4.md")
        print(f"build-records: door-header · mint-collision · {got.rsplit('/', 1)[-1]}")
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError, ValueError, LookupError) as exc:
        bad.append(f"the fixture could not be built: {exc}")
    finally:
        remove_tree(top)
    return bad, cases[0]


def run_planted_door(root, plant, *flags, kind=("ask", "--build", "tDoor")):
    """`gov_record.py new <kind> <flags>` in a child Python that first rebinds `backlog.render_ask_row` to the
    `RENDER_PLANTS` body `plant` (TOOL-dTotalRecall-41 AC3, AC4), or `build_records.add_to_index` to one that
    adds FOREIGN_LINE, under `## Asks` where the file holds it, and then runs the `STAGE_PLANTS` body (TOOL-dTotalRecall-122 AC1), then
    runs `gov_record.main`: `(exit, output)`."""
    import subprocess
    if plant in STAGE_PLANTS:
        rebind = ("import build_records\n"
                  "real = build_records.add_to_index\n"
                  "def plant(root, rel):\n"
                  f"    path, line = pathlib.Path(root, rel), {FOREIGN_LINE + chr(10)!r}.encode('utf-8')\n"
                  "    head, asks, rest = path.read_bytes().partition(b'## Asks\\n')\n"
                  "    path.write_bytes(head + asks + line + rest if asks else head + line)\n"
                  f"    {STAGE_PLANTS[plant]}\n"
                  "build_records.add_to_index = plant\n")
    else:
        rebind = ("import backlog\n"
                  "real = backlog.render_ask_row\n"
                  "def plant(ask_id, filed, text, unit=False, pointer='', clauses=()):\n"
                  f"    {RENDER_PLANTS[plant]}\n"
                  "backlog.render_ask_row = plant\n")
    code = ("import pathlib, sys\n"
            "for s in (sys.stdout, sys.stderr):\n"
            "    s.reconfigure(encoding='utf-8', errors='replace')\n"
            "sys.path.insert(0, sys.argv[1])\n"
            f"{rebind}"
            "import gov_record\n"
            "sys.exit(gov_record.main(['new', *sys.argv[2:]]))\n")
    p = subprocess.run([sys.executable, "-c", code, str(KIT), *kind, *flags], cwd=str(root), capture_output=True, text=True,
                       encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=600)
    return p.returncode, (p.stdout + p.stderr).strip()


def check_ask_plant():
    """`--fixture --plant ask-door` (TOOL-dTotalRecall-7 AC4 to AC7, AC10 to AC12; TOOL-dTotalRecall-41 AC1 to
    AC4): the ask door's refuse, undeclared-family, value-refusal, planted-renderer, index-lock
    (TOOL-dTotalRecall-121 AC3, over no file and over a held one), foreign-row (the same two) and foreign-read-back
    (TOOL-dTotalRecall-122 AC1), file, replay and grade cases in one seed, the refused read in a seed whose one commit
    holds an invalid `asks.acceptance`, and the refused and filed cases over a bare remote, each seed under
    the host temp directory and the door run from this kit. -> `(failures, cases)`, or `(None, why)` where
    a kit the door runs beside does not resolve."""
    import subprocess
    import tempfile
    import backlog  # noqa: E402  the parser, the predicate and the verdicts the cases read
    from deviation_join import remove_tree   # noqa: E402  the kit's fixture helper
    if absent := check_door_kits(("policy", "policy.py"), ("unattended", "unattended.sh"), ("loop", "breakpoints.py")):
        return None, absent
    bad, cases = [], [0]
    rel, first = "memory/builds/tDoor/BACKLOG.md", "EXMP-tDoor-1"
    base = ["--family", "EXMP", "--text", "x", "--sev", "LOW", "a fixture ask"]
    accept = ["--clause", "accept", "the leg is green"]
    grammar = backlog.build_grammar(("EXMP",))
    top = pathlib.Path(tempfile.mkdtemp(prefix="ask-"))

    def run_git(root, *args):
        return subprocess.run(["git", *args], cwd=str(root), capture_output=True, text=True, encoding="utf-8",
                              check=True).stdout

    def check_case(case, got, rc, needles, root=None):
        """One case: its exit, each needle in its output, and where `root` is given a clean status."""
        status = run_git(root, "status", "--porcelain").strip() if root is not None else ""
        lack = [n for n in needles if n not in got[1]]
        cases[0] += 1
        if got[0] != rc or lack or status:
            bad.append(f"{case}: exited {got[0]}, not {rc}; missing {lack}; status {status!r}: {got[1][:300]}")
        print(f"build-records: ask-door · {case} · exit {got[0]}")

    def read_backlog(root):
        """The seed's backlog parsed under `EXMP`, and the verdicts of a corpus of it under the clean conf."""
        parsed = backlog.parse_file(rel, (root / rel).read_bytes().decode("utf-8"), grammar)
        return parsed, backlog.derive_verdicts(backlog.build_corpus([parsed]), backlog._CLEAN_CONF)

    try:
        a = seed_ask_repo(top, "a")
        check_case("refuse", run_ask_door(a, *base), 2, ["asks.acceptance", "accept", "seen … run"], a)   # AC4
        check_case("undeclared family", run_ask_door(a, *derive_flags(base, "--family", "NOPE"), "--clause", "accept",
                                                     "y"), 2, ["--family", "NOPE", "EXMP"], a)   # AC10
        check_case("no family", run_ask_door(a, *base[2:], "--clause", "accept", "y"), 2, ["--family"], a)
        # TOOL-dTotalRecall-41 AC1 to AC3, each before the first filing, so the "file" case's id proves none minted
        check_case("text-newline", run_ask_door(a, *derive_flags(base, "--text", "x\n- X-a-2 · filed 2026-02-01 · "
                                                                "injected"), *accept), 2, ["--text", "a line feed"], a)
        check_case("text-separator", run_ask_door(a, *derive_flags(base, "--text", "x · accept y")), 2,
                   ["--text", "the row separator"], a)
        check_case("pointer-cr", run_ask_door(a, *base, "--pointer", "a\rb", *accept), 2,
                   ["--pointer", "a carriage return"], a)
        check_case("sev-newline", run_ask_door(a, *base[:-1], "w\n- SEV · X-a-1 · HIGH · z", *accept), 2,
                   ["--sev", "a line feed"], a)
        check_case("graded-args-not-row", run_planted_door(a, "drop-clauses", *base, *accept), 2,
                   ["asks.acceptance", "states no acceptance"], a)
        # TOOL-dTotalRecall-121 AC3: the index lock held, git's refusal named and no BACKLOG.md left; the `file` case
        # is the same call with the lock gone
        lock = a / ".git" / "index.lock"
        lock.write_bytes(b"")
        check_case("index-lock", run_ask_door(a, *base, *accept), 2,
                   [f"{rel} was not staged, so it was removed", "index.lock"], a)
        if (a / rel).exists():
            bad.append("index-lock: the BACKLOG.md git would not stage is still there")
        lock.unlink()
        # TOOL-dTotalRecall-122 AC1: each foreign case keeps the line another writer appended and says the file moved
        moved, foreign = f"{rel} was not staged, and it moved since it was written", FOREIGN_LINE.encode("utf-8")
        check_case("foreign row", run_planted_door(a, "foreign-refused", *base, *accept), 2,
                   [moved, "planted: git refused"])
        if not (a / rel).is_file() or foreign not in (a / rel).read_bytes():
            bad.append("foreign row: the bytes another writer appended are gone")
        (a / rel).unlink(missing_ok=True)
        got = run_ask_door(a, *base, *accept)   # AC5
        check_case("file", got, 0, [f"wrote {rel} {first} key "])
        key = (re.search(rf"^wrote {re.escape(rel)} {first} key ([0-9a-f]{{12}})$", got[1], re.M) or [None, None])[1]
        if key is None:
            bad.append(f"file: no `wrote {rel} {first} key <12 hex digits>` line: {got[1][:300]}")
            return bad, cases[0]
        parsed, verdicts = read_backlog(a)
        asks = [x for x in parsed.asks if x.id == first]
        sevs = [r for r in parsed.rows if r.verb == backlog.SEV_VERB and r.target == first and r.value == "LOW"]
        graded = asks and backlog.check_ask_acceptable({label: tuple(backlog.read_clause_values(asks[0].clauses, label))
                                                        for label in backlog.CLAUSE_LABELS})
        named = sorted({v.code for v in verdicts if first in v.text} & {12, 14})
        if len(parsed.asks) != 1 or len(asks) != 1 or not graded or len(sevs) != 1 or named:
            bad.append(f"file: the backlog reads {len(parsed.asks)} ask(s), {len(sevs)} LOW SEV row(s) naming {first}, "
                       f"graded {bool(graded)}, named under {named}")
        held = (a / rel).read_bytes()
        check_case("replay", run_ask_door(a, *base, *accept), 0, [f"exists {rel} {first} key {key}"])   # AC12
        if (a / rel).read_bytes() != held or len(read_backlog(a)[0].asks) != 1:
            bad.append("replay: the backlog's bytes moved, or it no longer reads one ask")
        status = run_git(a, "status", "--porcelain")
        # TOOL-aQueuedLanding-2, the closing review's M5 and round 2's M3: a replay whose --keep or --sev the filed rows
        # do not hold, `filed` a status row put beside them first. Each printed remedy is applied as printed, and the
        # backlog must then hold the row supplied and no V4, which two rows of one class on one ask are
        kept, sev = f"- KEEP · {first} · its own debt", f"- SEV · {first} · LOW · a fixture ask"
        for case, flags, filed, old, row in (
                ("replay adding a KEEP", [*base, *accept, "--keep", "its own debt"], "", "", kept),
                ("replay at another level", derive_flags([*base, *accept], "--sev", "HIGH"), "", sev,
                 f"- SEV · {first} · HIGH · a fixture ask"),
                ("replay for another reason", [*base[:-1], "another reason", *accept], "", sev,
                 f"- SEV · {first} · LOW · another reason"),
                *((name, [*base, *accept, "--keep", "its own debt"], was, was, kept) for name, was in (
                    ("replay rewording a KEEP", f"- KEEP · {first} · an older debt"),
                    ("replay keeping a deferred ask", f"- DEFERRED · {first} · until EXMP-tDoor-9 · later")))):
            start = held + (f"{filed}\n".encode("utf-8") if filed else b"")
            (a / rel).write_bytes(start)
            was_status = run_git(a, "status", "--porcelain")
            got = run_ask_door(a, *flags)
            check_case(case, got, 2, [f"already holds this ask as {first}", f"edit its row `{old}` to `{row}`" if old else
                                      f"write by hand, under {backlog.H_DISPOSITIONS}, `{row}`"])
            if (a / rel).read_bytes() != start or run_git(a, "status", "--porcelain") != was_status:
                bad.append(f"{case}: the backlog's bytes or the status moved on a refused replay")
            told = re.findall(rf"- [A-Z]+ · {first} · [^`\n]+", got[1])   # one row to add, or two, the old and the new
            text = start.decode("utf-8")
            text = text.replace(told[0], told[1], 1) if len(told) == 2 else text + "".join(f"{r}\n" for r in told)
            after = backlog.parse_file(rel, text, grammar)
            if row not in text.splitlines() or after.verdicts:
                bad.append(f"{case}: the printed remedy applied leaves {[r.raw for r in after.rows]}, under "
                           f"{[f'V{v.code}' for v in after.verdicts]}")
        (a / rel).write_bytes(held)
        check_case("two-rows-added", run_planted_door(a, "second-ask", *base, *accept), 2,
                   ["add 2 ask(s)", "nothing was minted or written"])   # TOOL-dTotalRecall-41 AC4
        if (a / rel).read_bytes() != held or run_git(a, "status", "--porcelain") != status:
            bad.append("two-rows-added: the backlog's bytes or the status moved on a refused filing")
        lock.write_bytes(b"")
        check_case("index-lock held file", run_ask_door(a, *derive_flags(base, "--text", "y"), *accept), 2,
                   [f"{rel} was not staged, so it was put back as it was", "index.lock"])
        lock.unlink()
        if (a / rel).read_bytes() != held or run_git(a, "status", "--porcelain") != status:
            bad.append("index-lock held file: the backlog's bytes or the status moved on a filing git would not stage")
        for case, plant, rc, needle in (
                ("foreign row held file", "foreign-refused", 2, moved),
                ("foreign read-back", "foreign-staged", 3, "and it moved since it was written")):
            check_case(case, run_planted_door(a, plant, *derive_flags(base, "--text", "y"), *accept), rc, [needle])
            if foreign not in (a / rel).read_bytes():
                bad.append(f"{case}: the bytes another writer appended are gone")
            (a / rel).write_bytes(held)
            run_git(a, "add", "--", rel)
        (a / ".governance").mkdir(exist_ok=True)
        with open(a / ".governance/policy.toml", "w", encoding="utf-8", newline="\n") as fh:
            fh.write('asks.acceptance = "grade"\n')
        run_git(a, "add", "-A")
        run_git(a, "commit", "-qm", "asks.acceptance graded")
        got = run_ask_door(a, *base)   # AC6
        check_case("grade", got, 0, ["graded: not ready (R5)", f"wrote {rel} "])
        gid = (re.search(rf"^wrote {re.escape(rel)} (\S+) key", got[1], re.M) or [None, "NONE"])[1]
        if not any(v.code == 14 and gid in v.text for v in read_backlog(a)[1]):
            bad.append(f"grade: V14 does not name {gid}, the id the grade case filed")
        b = seed_ask_repo(top, "b", 'asks.acceptance = "bogus"\n')   # AC7
        check_case("refused read", run_ask_door(b, *base), 2, ["asks.acceptance", "policy: refused"], b)
        c = seed_ask_repo(top, "c")   # AC11
        run_git(top, "init", "-q", "--bare", "--template=", "c.git")
        run_git(top / "c.git", "symbolic-ref", "HEAD", "refs/heads/main")
        run_git(c, "remote", "add", FX_REMOTE, (top / "c.git").as_posix())
        rem = run_git(c, "remote").strip()
        run_git(c, "push", "-q", rem, "main")
        check_case("refused on a remote", run_ask_door(c, *base), 2, ["asks.acceptance"], c)
        refs = run_git(c, "ls-remote", rem, "refs/gov/claims/asks/*").strip()
        if refs:
            bad.append(f"refused on a remote: the refused filing left a counter ref on origin: {refs}")
        check_case("filed on a remote", run_ask_door(c, *base, *accept), 0, [f"wrote {rel} {first} key "])
        refs = run_git(c, "ls-remote", rem, "refs/gov/claims/asks/*").strip().splitlines()
        if len(refs) != 1 or not refs[0].endswith("refs/gov/claims/asks/EXMP-tDoor"):
            bad.append(f"filed on a remote: origin holds {refs}, not the one counter ref of EXMP-tDoor")
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError, ValueError) as exc:
        bad.append(f"the fixture could not be built: {exc}")
    finally:
        remove_tree(top)
    return bad, cases[0]


def check_owed_plant():
    """`--fixture --plant override-reds` (TOOL-aQueuedLanding-2 AC1 to AC6): `new override` run from this kit over a
    planted gate ledger, each case a copy of one seed with a bare remote of its own, under `BACKLOG_MODE="builds"`
    unless it says otherwise. -> `(failures, cases)`, or `(None, why)` where a kit the command runs beside does
    not resolve."""
    import shlex
    import shutil
    import tempfile
    import backlog          # noqa: E402  the parser and the verdicts the cases read
    import routed_commits   # noqa: E402  the leg manifest's one resolver
    from deviation_join import remove_tree   # noqa: E402  the kit's fixture helper
    if absent := check_door_kits(("policy", "policy.py"), ("playbook", "practices.toml"),
                                 ("unattended", "unattended.sh"), ("loop", "breakpoints.py")):
        return None, absent
    bad, cases, unit = [], [0], "EXMP-tDoor-7"
    rel, whole = "memory/builds/tDoor/BACKLOG.md", "the whole bar is owed"
    top = pathlib.Path(tempfile.mkdtemp(prefix="owed-"))

    def run_git(root, *args):
        return subprocess.run(["git", *args], cwd=str(root), capture_output=True, text=True, encoding="utf-8",
                              check=True).stdout

    def write_ledger(root, rows, full="1"):   # (leg, status, run, head[, its own field 7]) each, else `full`
        (root / ".git" / GATE_LEDGER).write_text("".join(
            f"{leg}\t1.0\t{status}\tk\t1\t{run}\t{(*own, full)[0]}\tb\t{sha}\n"
            for leg, status, run, sha, *own in rows), encoding="utf-8", newline="\n")

    def build_case(name, rows=(), full="1", record="verdict\tGREEN\n"):
        """A copy of the seed over the ledger `rows`, each of their runs with the run record `record`, its own where that
        is a map by run, or none for an empty one."""
        root, bare = top / name, top / f"{name}.git"
        shutil.copytree(top / "seed", root)
        shutil.copytree(top / "seed.git", bare)
        run_git(root, "remote", "set-url", FX_REMOTE, bare.as_posix())
        if rows:
            write_ledger(root, rows, full)
        for run in {row[2] for row in rows} if record else ():
            (root / ".git/gate-run" / run).mkdir(parents=True)
            (root / ".git/gate-run" / run / "verdict").write_text(
                f"ended\tz\n{record[run] if isinstance(record, dict) else record}", encoding="utf-8", newline="\n")
        return root

    def read_asks(root):
        """The case's one-build backlog parsed under `EXMP`, or None where the file is absent."""
        if not (root / rel).is_file():
            return None
        return backlog.parse_file(rel, (root / rel).read_bytes().decode("utf-8"), backlog.build_grammar(("EXMP",)))

    def check_case(case, root, says, holds=(), lacks=(), asks=1, records=1, rule="practice.bar"):
        """One override of `rule` in `root`: exit 0 with its record on disk, a first line naming it, then one line
        holding each of `says`, or none where `says` is empty; and `asks` asks, 0 for no BACKLOG.md, the one ask's
        text, or the line where none was filed, holding each of `holds` and none of `lacks`."""
        p = subprocess.run([sys.executable, str(KIT / "build_records.py"), "new", "override", "--root", str(root),
                            "--build", "tDoor", "--unit", unit, "--rule", rule, "--words", "skip the bar on this one",
                            "--session", "fixture"], cwd=str(root), capture_output=True, text=True, encoding="utf-8",
                           errors="replace", stdin=subprocess.DEVNULL, timeout=600)
        lines, parsed = p.stdout.splitlines() or [""], read_asks(root)
        owed = lines[1] if len(lines) == 2 else ""
        found = len(list((root / "memory/builds/tDoor/build").glob("*-override-*.md")))
        body = parsed.asks[0].text if parsed is not None and parsed.asks else owed
        wrong = [f"exited {p.returncode}"] if p.returncode else []
        wrong += [] if lines[0].startswith("build-records: wrote ") else [f"its first line is {lines[0]!r}"]
        wrong += [] if len(lines) == 1 + bool(says) else [f"{len(lines)} line(s) printed"]
        wrong += [f"its line lacks {s!r}" for s in says if s not in owed]
        wrong += [] if found == records else [f"{found} override record(s), not {records}"]
        wrong += [] if (len(parsed.asks) if parsed else 0) == asks and (parsed is None) == (asks == 0) else [
            f"{len(parsed.asks) if parsed else 'no'} ask(s), not {asks}"]
        wrong += [f"the ask lacks {s!r}" for s in holds if s not in body]
        wrong += [f"the ask holds {s!r}" for s in lacks if s in body]
        cases[0] += 1
        if wrong:
            bad.append(f"{case}: {'; '.join(w[:200] for w in wrong[:4])}: {(p.stdout + p.stderr).strip()[-400:]}")
        print(f"build-records: override-reds · {case} · exit {p.returncode} · {owed[:150]}")
        return owed

    try:
        seed = seed_ask_repo(top, "seed")
        with open(seed / ".memory-tree.conf", "a", encoding="utf-8", newline="\n") as fh:
            fh.write('BACKLOG_MODE="builds"\n')
        run_git(seed, "commit", "-qam", "asks live in the builds")
        run_git(top, "init", "-q", "--bare", "--template=", "seed.git")
        run_git(top / "seed.git", "symbolic-ref", "HEAD", "refs/heads/main")
        run_git(seed, "remote", "add", FX_REMOTE, (top / "seed.git").as_posix())
        run_git(seed, "push", "-q", FX_REMOTE, "main")
        parent, head = run_git(seed, "rev-parse", "HEAD~1", "HEAD").split()
        rows = [("leg b", "fail", "run-1", head), ("leg green", "ok", "run-1", head), ("leg a", "timeout", "run-1", head)]
        both = (f"leg a timeout at {head[:8]}, leg b fail at {head[:8]}",)

        a = build_case("reds", rows, record="verdict\tRED\nfailed\t2\n")   # AC1
        check_case("two red legs", a, [f"· wrote {rel} EXMP-tDoor-1 key ", "· 2 red · 0 unreadable"], (*both, whole),
                   ("leg green",))
        parsed = read_asks(a)
        if parsed is not None:
            verbs = [(r.verb, r.value) for r in parsed.rows]
            corpus = backlog.build_corpus([parsed], builds={"tDoor": "CLOSED"})
            named = sorted({v.code for v in backlog.derive_verdicts(corpus, backlog._CLEAN_CONF)} & {10, 12, 14})
            if ("SEV", "HIGH") not in verbs or "KEEP" not in [v for v, _ in verbs] or named or not any(
                    label == "accept" and "each leg named here reads ok" in value for label, value in parsed.asks[0].clauses):
                bad.append(f"two red legs: the rows read {verbs}, the clauses {parsed.asks[0].clauses}, and a closed "
                           f"build is named under {named}")
        write_ledger(a, rows[::-1])   # AC4
        check_case("a second record", a, [f"· exists {rel} EXMP-tDoor-1 key "], both, records=2)

        check_case("no ledger", build_case("none"), ["· 0 red ·"], (whole,), ("Red at",))   # AC2
        check_case("a green bar at the parent", build_case("parent", [("leg a", "ok", "run-1", parent)]), ["· 0 red ·"],
                   (whole,), ("Red at",))
        check_case("partial runs alone", build_case("partial", [("leg a", "ok", "pass-1", head),
                                                                ("leg b", "retried", "pay-1", head)]), ["· 0 red ·"], (whole,))
        check_case("a red leg at the parent", build_case("stale", [("leg a", "fail", "run-1", parent)]), ["· 1 red ·"],
                   (whole, f"leg a fail at {parent[:8]}"))
        check_case("the landing rule", build_case("land"), ["· 0 red ·"], (whole, "practice.land"), rule="practice.land")

        green = build_case("green", [("leg a", "ok", "run-1", head), ("leg b", "retried", "run-1", head)])   # AC3
        with open(green / ".git" / GATE_LEDGER, "a", encoding="utf-8", newline="\n") as fh:
            fh.write("leg short\t1.0\tfail\n")
        check_case("a green bar", green, [f"none, the bar at {head[:8]}", "· 1 unreadable"], asks=0)
        check_case("another rule", build_case("verify"), [], asks=0, rule="practice.verify")

        # the closing review's H2: a row at HEAD whose run was no whole bar, in the five ways a run falls short
        greens = [("leg a", "ok", "run-1", head)]
        check_case("a green row of a scoped bar", build_case("scoped", greens, full=""), ["· 0 red ·"], (whole,))
        check_case("a red row of a scoped bar", build_case("scoped-red", [("leg a", "fail", "run-1", head)], full="",
                                                           record="verdict\tRED\n"), ["· 1 red ·"],
                   (whole, f"leg a fail at {head[:8]}"))
        check_case("a bar its wall cut", build_case("wall", greens, record="verdict\tRED\nwall_breach\t900\n"),
                   ["· 0 red ·"], (whole,))
        check_case("a bar with no run record", build_case("swept", greens, record=""), ["· 0 red ·"], (whole,))
        check_case("a bar that refused", build_case("refused", greens, record="verdict\tREFUSED\n"), ["· 0 red ·"],
                   (whole,))

        # round 2's H1: a whole bar at HEAD that was RED, its red row written over by a later run or never written
        unclean, lost = f"A whole bar at that commit was not green, so {whole}", "verdict\tRED\nfailed\t1\n"
        fixed = [("leg a", "ok", "run-2", head, ""), ("leg b", "ok", "run-1", head)]
        scoped = {"run-1": lost, "run-2": "verdict\tGREEN\n"}
        check_case("a red row written over", build_case("over", fixed, record=scoped), ["· 0 red ·"], (unclean,))
        check_case("a red row written over beside another red",
                   build_case("over-red", [*fixed, ("leg c", "fail", "run-1", head)],
                              record={**scoped, "run-1": "verdict\tRED\nfailed\t2\n"}), ["· 1 red ·"],
                   (unclean, f"leg c fail at {head[:8]}"))
        check_case("a green and a red bar", build_case("two-bars", [("leg a", "ok", "run-2", head),
                                                                    ("leg b", "ok", "run-1", head)], record=scoped),
                   ["· 0 red ·"], (unclean,))
        check_case("a dead leg alone", build_case("dead", greens, record=lost), ["· 0 red ·"], (unclean,))
        check_case("a dead leg beside a failed one", build_case("dead-red", [*greens, ("leg b", "fail", "run-1", head)],
                                                                record="verdict\tRED\nfailed\t2\n"), ["· 1 red ·"],
                   (unclean, f"leg b fail at {head[:8]}"))

        locked = build_case("locked", rows)   # AC5
        (locked / ".git/index.lock").write_bytes(b"")
        owed = check_case("the index locked", locked, ["NOT FILED", "index.lock", " --keep "], both, asks=0)
        # the closing review's L1: the line's own command, run as printed once the lock is gone, files the very ask a
        # later override at this HEAD finds
        (locked / ".git/index.lock").unlink()
        told = shlex.split(owed.partition("file it with: ")[2])
        ran = subprocess.run([sys.executable, *told[1:]], cwd=str(locked), capture_output=True, text=True, encoding="utf-8",
                             errors="replace", stdin=subprocess.DEVNULL, timeout=600) if told[:1] == ["python"] else None
        if ran is None or ran.returncode or f"wrote {rel} " not in ran.stdout:
            bad.append(f"the printed command: {(ran.stdout + ran.stderr).strip()[-300:] if ran else 'the line holds none'}")
        check_case("the printed command", locked, [f"· exists {rel} "], both, records=2)
        gone = build_case("gone", rows)
        remove_tree(top / "gone.git")
        check_case("the remote gone", gone, ["NOT FILED", " --keep "], both, asks=0)
        shards = build_case("shards", rows)
        conf = (shards / ".memory-tree.conf").read_text(encoding="utf-8")
        (shards / ".memory-tree.conf").write_text(conf.replace('"builds"', '"shards"'), encoding="utf-8", newline="\n")
        check_case("asks kept in shards", shards, ["NOT FILED", "BACKLOG_MODE is shards", "in this tree's own backlog: "],
                   both, ("gov_record.py",), asks=0)

        legs = []   # AC6
        if home := next((up for up in KIT.parents if (up / ".git").exists()), None):
            manifest = routed_commits.resolve_leg_manifest(home, read_design_conf(home))
            if manifest and (home / manifest).is_file():
                legs = sorted(parse_leg_rows((home / manifest).read_text(encoding="utf-8")))
        legs = legs or [f"fixture leg {n}" for n in range(300)]
        check_case("every leg red", build_case("every", [(leg, "fail", "run-1", head) for leg in legs]),
                   [f"· {len(legs)} red ·"], [f" {leg} fail at {head[:8]}" for leg in legs], (whole,))
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError, ValueError) as exc:
        bad.append(f"the fixture could not be built: {exc}")
    finally:
        remove_tree(top)
    return bad, cases[0]


def read_fold_spec(root, build, unit):
    """The spec paths, repo-relative, under `<MEMORY_ROOT>/builds/<build>/spec/` at any depth whose
    `tree_lib.parse_spec_h1` id is `unit`, sorted; `MEMORY_ROOT` and `FAMILIES` read by `read_design_conf`."""
    from tree_lib import parse_spec_h1   # noqa: E402  the one predicate for the id a spec defines
    conf = read_design_conf(root)
    memory_root = (conf.get("MEMORY_ROOT") or "memory").strip("/")
    families = [p.split(":", 1)[1] for p in (conf.get("FAMILIES") or "").split() if ":" in p]
    folder = pathlib.Path(root, memory_root, "builds", build, "spec")
    found = []
    for path in sorted(folder.rglob("*.md")) if folder.is_dir() else ():
        rel = path.relative_to(root).as_posix()
        try:
            text = path.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        hit = parse_spec_h1(rel, text.replace("\r\n", "\n"), memory_root, families)
        if hit and hit[1] == unit:
            found.append(rel)
    return found


def derive_fold_line(rev, date, scope, clause, stems):
    """The revision-log entry of a fold, wrapped: `- rev-<rev> · <date> · <scope> · fold: <clause>, per
    <stem>[, <stem>]; no design change.` at `FOLD_WIDTH`, a two-space continuation, no word or stem split."""
    text = f"- rev-{rev} · {date} · {scope} · fold: {clause}, per {', '.join(stems)}; no design change."
    return textwrap.wrap(text, width=FOLD_WIDTH, subsequent_indent="  ", break_long_words=False,
                         break_on_hyphens=False)


def write_spec_fold(root, paths, says=None):
    """`build_records.py fold` (TOOL-dQuickFold-1 S1 to S5, TOOL-dQuickFold-5 S1 to S4): fold the deviation
    records at `paths` into the one spec of the unit their file names name, a header rev bump and one
    revision-log entry, writing no other byte; a record addressing anything else is routed with exit 1.
    -> `(exit, lines)`: 0 folded, 1 a record the spec writer folds (`FOLD_KEY`), 2 refused, 3 already folded;
    every exit but 0 writes nothing. NOT CHECKED: that the spec already carries each record's `After`, or
    that the record's approval holds; both are read as the record states them."""
    from deviation_join import ADDRESS_REV, read_record as read_deviation   # noqa: E402  the kind's reader
    from legacy_ledger import _write_atomic   # noqa: E402  the kit's one temp-file-and-replace write
    from tree_lib import HDR_RE   # noqa: E402  the status header grammar

    def derive_refusal(what, key, **values):
        return 2, [f"{FOLD_SAY}{what} · refused · {FOLD_REFUSALS[key].format(**values)}"]

    def derive_other(key):
        return next((r for r in records if r[key] != records[0][key]), None)

    root = pathlib.Path(root).resolve()
    shown = paths[0].replace("\\", "/")
    if pathlib.Path(paths[0]).is_absolute() and pathlib.Path(paths[0]).resolve().is_relative_to(root):
        shown = pathlib.Path(paths[0]).resolve().relative_to(root).as_posix()
    if says is not None:
        says = says.strip().removesuffix(".")
        if says.splitlines() != [says] or not says.strip():
            return derive_refusal(shown, "says")
    records, seen = [], set()
    for given in paths:
        path = pathlib.Path(given)
        if not path.is_absolute():
            path = path if path.exists() or not (root / path).exists() else root / path
        path = path.resolve()
        try:
            rel = path.relative_to(root).as_posix()
        except ValueError:
            return derive_refusal(given.replace("\\", "/"), "outside", root=root.as_posix())
        if rel in seen:
            continue
        seen.add(rel)
        if not derive_record_name("deviation").search(rel):
            return derive_refusal(rel, "not-deviation")
        try:
            text = path.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            return derive_refusal(rel, "unreadable", exc=exc)
        rec = read_deviation(rel, text)
        if rec["malformed"]:
            field, why = rec["malformed"][0]
            return derive_refusal(rel, "malformed", field=field, why=why)
        # the unit the verb acts on is the file name's; an address naming any other target is routed
        rec["unit"] = rec["id"][len("0000-00-00-build-"):rec["id"].rindex("-deviation-")]
        hit = ADDRESS_REV.fullmatch(rec["address"])
        rec["rev"] = int(hit.group("n")) if hit and hit.group("unit") == rec["unit"] else None
        records.append(rec)
    first = records[0]
    other = derive_other("unit")
    if other:
        return derive_refusal(first["path"], "two-units", first=first["unit"], first_path=first["path"],
                              other=other["unit"], other_path=other["path"])
    other = derive_other("build")
    if other:
        return derive_refusal(first["path"], "two-builds", first=first["build"], first_path=first["path"],
                              other=other["build"], other_path=other["path"])
    unit, build = first["unit"], first["build"]
    specs = read_fold_spec(root, build, unit)
    if len(specs) != 1:
        return derive_refusal(first["path"], "spec-count", count=len(specs), build=build, unit=unit,
                              listed=f": {', '.join(specs)}" if specs else "")
    spec = specs[0]
    raw = (root / spec).read_bytes().decode("utf-8")
    # each line keeps its own ending: its `\r` before the `\n` is held beside it and written back
    lines, cr = zip(*((p.removesuffix("\r"), p.endswith("\r")) for p in raw.split("\n")))
    lines, cr = list(lines), list(cr)
    head = next((i for i, ln in enumerate(lines) if HDR_RE.match(ln)), None)
    log = next((n - 1 for n, ln in unfenced_lines("\n".join(lines)) if ln is not None and FOLD_LOG.match(ln)), None)
    end, number, section = 0, None, ""
    if log is not None:
        end = next((i for i in range(log + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        number, section = FOLD_LOG.match(lines[log]).group(1), "\n".join(lines[log:end])
    records.sort(key=lambda r: (r["id"][:10], r["n"]))
    # a stem is named where no digit continues it, so deviation-1 is not read inside deviation-15
    named = [r for r in records if re.search(r"(?<!\d)" + re.escape(r["id"]) + r"(?!\d)", section)]
    if named and len(named) == len(records):
        return 3, [f"{FOLD_SAY}{r['path']} · already folded · {spec} section {number or 'Revision log'} names "
                   f"{r['id']}" for r in records]
    if named:
        return derive_refusal(spec, "partial", named=", ".join(r["id"] for r in named),
                              unnamed=", ".join(r["id"] for r in records if r not in named))
    routed = []
    for r in records:
        if r["rev"] is None:
            routed.append(f"{FOLD_SAY}{r['path']} · {FOLD_KEY} · Departs from {r['departs']}, not {unit}@rev-<N>: "
                          f"the verb folds only its own unit's revision")
        elif any(r[k] not in allowed for _f, k, allowed in FOLD_ADMITS):
            routed.append(f"{FOLD_SAY}{r['path']} · {FOLD_KEY} · Hand-off {r['hand']}, Risk {r['risk']}: the fold "
                          f"rewrites a section")
    if routed:
        return 1, routed
    if head is None:
        return derive_refusal(spec, "no-header")
    if log is None:
        return derive_refusal(spec, "no-log")
    other = derive_other("rev")
    if other:
        return derive_refusal(first["path"], "two-revs", first=f"rev-{first['rev']}", first_path=first["path"],
                              other=f"rev-{other['rev']}", other_path=other["path"])
    rev = first["rev"]
    m = HDR_RE.match(lines[head])
    if int(m.group("rev")) != rev:
        return derive_refusal(spec, "header-rev", header=m.group("rev"), rev=rev)
    scope = []
    for r in records:
        tail = re.search(r"\[([^\]]*)\]", r["departs"])
        scope += [t for t in FOLD_SCOPE.findall(tail.group(1) if tail else "") if t not in scope]
    if not scope:
        if not number:
            return derive_refusal(spec, "no-scope")
        scope = [f"§{number}"]
    date = max(r["id"][:10] for r in records)
    entry = derive_fold_line(rev + 1, date, " ".join(scope), says or FOLD_CLAUSE, [r["id"] for r in records])
    last = max(i for i in range(log, end) if lines[i].strip())
    put = entry if last > log else ["", *entry]
    lines[last + 1:last + 1] = put
    cr[last + 1:last + 1] = [cr[last]] * len(put)   # an inserted line takes the ending of the line it follows
    hdr = lines[head]
    lines[head] = (hdr[:m.start("rev")] + str(rev + 1) + hdr[m.end("rev"):m.start("date")] + date
                   + hdr[m.end("date"):])
    out = "\n".join(ln + "\r" * ending for ln, ending in zip(lines, cr))
    _write_atomic(root / spec, out.encode("utf-8"))
    return 0, [f"{FOLD_SAY}{spec} · rev-{rev} -> rev-{rev + 1} · per {', '.join(r['id'] for r in records)}"]


#: the fold plant's replay (TOOL-dQuickFold-1 S6): dFreeFlow spec 3 at rev-4 and at rev-5, deviation 15, the
#: paths fold-3 (103e3e831) wrote them at, and the clause it wrote
FOLD_BLOBS = {"before": "daea43fe3956104cfecb7203539c03f8119ec212", "after": "c6984824250d569a46142dc2db15b0548037a670",
              "record": "e8247a81c8a40d64e7eead8293ba0aa16b4a1230"}
FOLD_REPLAY = ("memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-3.md",
               "memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-3-deviation-15.md")
FOLD_REPLAY_SAYS = ("each figure of the risks line, and the old budget, carries its own PINNED citation on its own "
                    "line, and the rev-4 line names no figure")
FOLD_DEFAULT_ENTRY = ("- rev-5 · 2026-12-14 · §5 §9 · fold: the spec already carries each record's After, per\n"
                      "  2026-12-14-build-TOOL-dFreeFlow-3-deviation-15; no design change.\n")
#: the plant's `fallback` entry (TOOL-dQuickFold-5 S5): the log's own section number, the newer file-name date,
#: and a second line 97 characters wide, so a `FOLD_WIDTH` of 96 or less wraps it otherwise
FOLD_SMALL_ENTRY = ("- rev-5 · 2026-01-03 · §9 · fold: the spec already carries each record's After, per\n"
                    "  2026-01-02-build-TOOL-tFold-1-deviation-8, 2026-01-03-build-TOOL-tFold-1-deviation-9; no design\n"
                    "  change.\n")


def check_fold_plant():
    """`--fixture --plant fold` (TOOL-dQuickFold-1 S6, AC1 to AC5): a scratch git repository holding dFreeFlow
    spec 3 at rev-4 and deviation 15, read from the repository holding this kit, folded with fold-3's clause
    and committed (`replay`, equal to the rev-5 blob outside the generated region), its diff (`body`), a
    second fold over it (`retry`) and a fold with no `--says` (`default`); then, against small specs and
    records written from one template each (TOOL-dQuickFold-5 S5), two records the spec writer folds, one
    record of each hand-off in one call (TOOL-aBusyIdler-1), the four address routes and the retry of a
    routed one, the digit-boundary rule, the section-number fallback with its date and wrap rules, a
    mixed-ending spec, and one case per `FOLD_REFUSALS` key, every case but the three that write comparing
    every spec's bytes before and after. The key cross-check last: the table's keys, the keys staged, and
    the key literals `write_spec_fold` passes its refusal helper, with one `return 2` in its source. NOT
    CHECKED: a key passed through a variable, which the literal scan cannot read, and a refusal written
    without returning.
    -> `(failures, refusal case names, skipped)`, `skipped` the why where the replay's blobs are absent."""
    import ast
    import contextlib
    import inspect
    import io
    import string
    import tempfile
    from deviation_join import remove_tree   # noqa: E402  the kit's fixture helper
    from tree_lib import HDR_RE, SPEC_RECORDS_CLOSE, SPEC_RECORDS_OPEN, check_marker_line   # noqa: E402
    bad, cases, names, staged = [], [0], [], set()
    top = pathlib.Path(tempfile.mkdtemp(prefix="fold-")).resolve()

    def run_git(*args):
        return subprocess.run(["git", "-c", "user.name=fx", "-c", "user.email=fx@example.invalid", "-c",
                               "commit.gpgsign=false", "-c", "core.autocrlf=false", *args], cwd=str(top),
                              capture_output=True, check=True).stdout

    def run_fold(*argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            try:
                rc = main(["fold", *argv, "--root", str(top)])
            except SystemExit as exc:
                rc = exc.code
        return rc, buf.getvalue()

    def read_specs():
        return {p: p.read_bytes() for p in sorted((top / "memory/builds").glob("*/spec/*.md"))}

    def run_case(argv):
        return run_fold(*(str(top / a) if a.startswith("memory/") else a for a in argv))

    def check_case(case, argv, rc, needles, key=None):
        """One case writing nothing: its exit, its needles, and every spec's bytes as they were."""
        cases[0] += 1
        held = read_specs()
        got = run_case(argv)
        lack = [n for n in needles if n not in got[1]]
        moved = [p.name for p, data in read_specs().items() if held.get(p) != data]
        if got[0] != rc or lack or moved:
            bad.append(f"{case}: exited {got[0]}, not {rc}; missing {lack}; spec(s) changed {moved}:"
                       f" {got[1].strip()[:300]}")
        print(f"build-records: fold · {case} · exit {got[0]}")
        if case != "retry":   # the replay's own case, counted on its own PASS line
            names.append(case)
        staged.add(key)

    def check_written(case, argv, spec, want, needles):
        """One case folding `spec`: exit 0, its needles, `spec` equal to `want` where given and no other spec
        moved; the spec's bytes restored after, so a later case reads the same template."""
        cases[0] += 1
        held = read_specs()
        got = run_case(argv)
        now = read_specs()
        lack = [n for n in needles if n not in got[1]]
        moved = [p.name for p, data in now.items() if held.get(p) != data and p != top / spec]
        wrong = want is not None and now.get(top / spec) != want
        if got[0] != 0 or lack or moved or wrong:
            bad.append(f"{case}: exited {got[0]}, not 0; missing {lack}; other spec(s) changed {moved}"
                       f"{'; the spec differs from its want' if wrong else ''}: {got[1].strip()[:300]}")
        print(f"build-records: fold · {case} · exit {got[0]}")
        names.append(case)
        (top / spec).write_bytes(held[top / spec])

    def derive_outside_region(data):
        kept, inside = [], False
        for ln in data.decode("utf-8").split("\n"):
            if check_marker_line(ln, SPEC_RECORDS_CLOSE):
                inside = False
            if not inside:
                kept.append(ln)
            if check_marker_line(ln, SPEC_RECORDS_OPEN):
                inside = True
        return "\n".join(kept)

    blobs = {}
    for key, sha in FOLD_BLOBS.items():
        p = subprocess.run(["git", "cat-file", "blob", sha], cwd=str(KIT), capture_output=True)
        if p.returncode == 0:
            blobs[key] = p.stdout
    skipped = None if len(blobs) == len(FOLD_BLOBS) else (
        f"blob(s) {', '.join(FOLD_BLOBS[k][:8] for k in FOLD_BLOBS if k not in blobs)} absent from the "
        f"repository holding this kit")
    small = "memory/builds/tFold/spec/2026-01-02-spec-TOOL-tFold-1.md"
    folder = "memory/builds/tFold/build"

    def derive_spec(unit, header=True, log="## 9. Revision log", named=""):
        """A fixture spec from the one template: its H1, the status header at rev-4, a Revision log of one
        entry with `named` after it, and a section 10; `header` or `log` falsy leaves that part out."""
        status = "**Status:** CLOSED · rev-4 · 2026-01-02 · node d · Tier-2 · base 0123abcd\n\n" if header else ""
        logged = f"{log}\n\n- rev-1 · 2026-01-01 · initial draft.\n{named}\n" if log else ""
        return (f"# {unit} — a unit the fold plant folds into\n\n{status}{logged}## 10. Reuse audit\n\n"
                "none\n").encode("utf-8")

    def write_deviation(n, address, hand="spec-revised", risk="additive", unit="TOOL-tFold-1", date="2026-01-02",
                        build="tFold", tail="§4"):
        rel = f"memory/builds/{build}/build/{date}-build-{unit}-deviation-{n}.md"
        fields = (("Departs from", f"{address} [{tail}]" if tail else address), ("Hand-off", hand),
                  ("Before", "the spec said one thing"), ("After", "the code does another"),
                  ("Cause", "builder discovery"), ("Reason", "the fold plant stages it"),
                  ("Evidence", "the fold plant's constants"), ("Risk", risk), ("Approver", "author, the fold plant"),
                  ("Follow-through", "usage spec-revised"), ("Caused-by", unit))
        text = (f"# {unit} deviation {n} — a planted record\n\n**Serves:** deviation {unit}\n\n"  # census: kept cause-writer fixture: a record head its fixture plants
                + "".join(f"- **{k}:** {v}\n" for k, v in fields if v is not None))
        (top / rel).parent.mkdir(parents=True, exist_ok=True)
        (top / rel).write_bytes(text.encode("utf-8"))
        return rel

    def derive_needle(key):
        """A refusal's reason text up to its first field, or its first literal where a field opens it."""
        return next(lit for lit, *_ in string.Formatter().parse(FOLD_REFUSALS[key]) if lit.strip())

    def derive_record_id(rel):
        return pathlib.PurePosixPath(rel).stem

    try:
        spec_dir = "memory/builds/tFold/spec"
        files = {".memory-tree.conf": b'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n',
                 small: derive_spec("TOOL-tFold-1"),
                 f"{spec_dir}/2026-01-02-spec-TOOL-tFold-2.md": derive_spec("TOOL-tFold-2"),
                 f"{spec_dir}/2026-01-02-spec-TOOL-tFold-4.md": derive_spec("TOOL-tFold-4"),
                 f"{spec_dir}/2026-01-03-spec-TOOL-tFold-4.md": derive_spec("TOOL-tFold-4"),
                 f"{spec_dir}/2026-01-02-spec-TOOL-tFold-5.md": derive_spec("TOOL-tFold-5", header=False),
                 f"{spec_dir}/2026-01-02-spec-TOOL-tFold-6.md": derive_spec("TOOL-tFold-6", log=None),
                 f"{spec_dir}/2026-01-02-spec-TOOL-tFold-7.md": derive_spec("TOOL-tFold-7", log="## Revision log"),
                 f"{folder}/2026-01-02-build-TOOL-tFold-1-red-fix-1.md":
                     b"# TOOL-tFold-1 red-fix 1 - a record of another kind\n",
                 f"{folder}/2026-01-02-build-TOOL-tFold-1-deviation-14.md": b"# TOOL-tFold-1 deviation 14 \xff\n"}
        if not skipped:
            files.update({FOLD_REPLAY[0]: blobs["before"], FOLD_REPLAY[1]: blobs["record"]})
        for rel, data in files.items():
            (top / rel).parent.mkdir(parents=True, exist_ok=True)
            (top / rel).write_bytes(data)
        recs = {"to-code": write_deviation(1, "TOOL-tFold-1@rev-4", "spec-to-code", "editorial"),
                "loosening": write_deviation(2, "TOOL-tFold-1@rev-4", "spec-revised", "loosening"),
                "rev": write_deviation(3, "TOOL-tFold-1@rev-3", "spec-revised", "editorial"),
                "one": write_deviation(4, "TOOL-tFold-1@rev-4"),
                "cross-unit": write_deviation(5, "`TOOL-tFold-2@rev-4`", risk="editorial"),
                "foreign-build": write_deviation(6, "`TOOL-dOther-3@rev-4`"),
                "7": write_deviation(7, "TOOL-tFold-1@rev-4"),
                "71": write_deviation(71, "TOOL-tFold-1@rev-4"),
                "8": write_deviation(8, "TOOL-tFold-1@rev-4", tail=None),
                "9": write_deviation(9, "TOOL-tFold-1@rev-4", date="2026-01-03", tail=None),
                "mixed": write_deviation(10, "TOOL-tFold-1@rev-4"),
                "slug": write_deviation(11, "dFoldPlant"),
                "clause": write_deviation(12, "cl-dFoldPlant-0001@0123abcd"),
                "malformed": write_deviation(13, "TOOL-tFold-1@rev-4", risk=None),
                "other-unit": write_deviation(15, "TOOL-tFold-2@rev-4", unit="TOOL-tFold-2"),
                "other-build": write_deviation(16, "TOOL-tFold-1@rev-4", build="tOther"),
                **{u: write_deviation(1, f"{u}@rev-4", unit=u, tail=None if u == "TOOL-tFold-7" else "§4")
                   for u in ("TOOL-tFold-3", "TOOL-tFold-4", "TOOL-tFold-5", "TOOL-tFold-6", "TOOL-tFold-7")}}
        run_git("init", "-q", "--template=")
        run_git("add", "-A")
        run_git("commit", "-qm", "the fold seed")
        if not skipped:
            spec, rec = FOLD_REPLAY
            got = run_fold(str(top / rec), "--says", FOLD_REPLAY_SAYS + ".")
            run_git("commit", "-qm", "the fold", "--", spec)
            folded = run_git("cat-file", "blob", f"HEAD:{spec}")
            cases[0] += 1
            same = derive_outside_region(folded) == derive_outside_region(blobs["after"])
            if got[0] != 0 or "rev-4 -> rev-5" not in got[1] or not same:
                bad.append(f"replay: exited {got[0]} and the committed spec {'equals' if same else 'differs from'} "
                           f"blob {FOLD_BLOBS['after'][:8]} outside the generated region: {got[1].strip()[:300]}")
            print(f"build-records: fold · replay · exit {got[0]}")
            diff = run_git("diff", "-U0", "HEAD~1", "HEAD", "--", spec).decode("utf-8").split("\n")
            minus = [ln[1:] for ln in diff if ln.startswith("-") and not ln.startswith("---")]
            plus = [ln[1:] for ln in diff if ln.startswith("+") and not ln.startswith("+++")]
            cases[0] += 1
            if (len(minus) != 1 or not HDR_RE.match(minus[0]) or len(plus) < 2 or not HDR_RE.match(plus[0])
                    or not plus[1].startswith("- rev-5 · ") or not all(ln.startswith("  ") for ln in plus[2:])):
                bad.append(f"body: the replay's diff moves more than the header and one appended entry: "
                           f"-{minus} +{plus}")
            print(f"build-records: fold · body · {len(minus)} line(s) out, {len(plus)} in")
            check_case("retry", [rec], 3, ["already folded", rec])
            (top / spec).write_bytes(blobs["before"])
            got = run_fold(str(top / rec))
            after = derive_outside_region(blobs["after"])
            entry = after[after.index("- rev-5 · "):after.index("\n\n## 10. ")] + "\n"
            want = after.replace(entry, FOLD_DEFAULT_ENTRY, 1)
            cases[0] += 1
            if got[0] != 0 or derive_outside_region((top / spec).read_bytes()) != want:
                bad.append(f"default: exited {got[0]} and the entry is not the FOLD_CLAUSE entry byte for byte: "
                           f"{got[1].strip()[:300]}")
            print(f"build-records: fold · default · exit {got[0]}")
            run_git("checkout", "-q", "--", spec)
        held = (top / small).read_bytes()
        for case, argv, rc, needles in (
                ("spec-writer, spec-to-code", [recs["to-code"]], 1, [FOLD_KEY, recs["to-code"]]),
                ("spec-writer, loosening", [recs["loosening"]], 1, [FOLD_KEY, recs["loosening"]]),
                # one record of each hand-off in one call: the one the verb admits alone is not folded past the other
                ("spec-writer, one of each hand-off", [recs["one"], recs["to-code"]], 1, [FOLD_KEY, recs["to-code"]]),
                ("cross-unit", [recs["cross-unit"]], 1, [FOLD_KEY, "TOOL-tFold-2@rev-4", "TOOL-tFold-1@rev-<N>"]),
                ("foreign-build", [recs["foreign-build"]], 1, [FOLD_KEY, "TOOL-dOther-3@rev-4"]),
                ("slug", [recs["slug"]], 1, [FOLD_KEY, "Departs from dFoldPlant [§4]"]),
                ("clause", [recs["clause"]], 1, [FOLD_KEY, "cl-dFoldPlant-0001@0123abcd"])):
            check_case(case, argv, rc, needles)
        # the routed record's retry: the already-folded check runs before routing
        (top / small).write_bytes(derive_spec("TOOL-tFold-1", named=f"- rev-4 · 2026-01-02 · §4 · per "
                                                                     f"{derive_record_id(recs['slug'])}.\n"))
        check_case("slug-folded", [recs["slug"]], 3, ["already folded", recs["slug"]])
        # a stem is named only where no digit continues it: deviation-7 is not read inside deviation-71
        (top / small).write_bytes(derive_spec("TOOL-tFold-1", named=f"- rev-4 · 2026-01-02 · §4 · per "
                                                                     f"{derive_record_id(recs['71'])}.\n"))
        check_written("digit-boundary", [recs["7"]], small, None, ["rev-4 -> rev-5"])
        check_case("partial", [recs["7"], recs["71"]], 2,
                   ["refused", f"names {derive_record_id(recs['71'])} and not {derive_record_id(recs['7'])}"], "partial")
        (top / small).write_bytes(held)
        # no tail: the log's own section number, the newest file-name date, and the wrap at FOLD_WIDTH
        want = held.decode("utf-8").replace("rev-4 · 2026-01-02", "rev-5 · 2026-01-03", 1)
        check_written("fallback", [recs["8"], recs["9"]], small,
                      want.replace("initial draft.\n", "initial draft.\n" + FOLD_SMALL_ENTRY, 1).encode("utf-8"),
                      ["rev-4 -> rev-5"])
        # one CRLF line, the header: it keeps its CRLF, the entry takes the LF of the line it follows
        mixed = held.split(b"\n")
        mixed[2] += b"\r"
        (top / small).write_bytes(b"\n".join(mixed))
        entry = "\n".join(derive_fold_line(5, "2026-01-02", "§4", FOLD_CLAUSE, [derive_record_id(recs["mixed"])])) + "\n"
        want = b"\n".join(mixed).decode("utf-8").replace("rev-4 · 2026-01-02", "rev-5 · 2026-01-02", 1)
        check_written("mixed-ending", [recs["mixed"]], small,
                      want.replace("initial draft.\n", "initial draft.\n" + entry, 1).encode("utf-8"),
                      ["rev-4 -> rev-5"])
        (top / small).write_bytes(held)
        for key, case, argv in (
                ("says", "says, blank", [recs["one"], "--says", "  "]),
                ("says", "says, spanning lines", [recs["one"], "--says", "one clause\nand a forged second line"]),
                ("outside", "outside", [str(top.parent / f"{derive_record_id(recs['one'])}.md")]),
                ("not-deviation", "not-deviation", [f"{folder}/2026-01-02-build-TOOL-tFold-1-red-fix-1.md"]),
                ("unreadable", "unreadable", [f"{folder}/2026-01-02-build-TOOL-tFold-1-deviation-14.md"]),
                ("malformed", "malformed", [recs["malformed"]]),
                ("two-units", "two-units", [recs["one"], recs["other-unit"]]),
                ("two-builds", "two-builds", [recs["one"], recs["other-build"]]),
                ("two-revs", "two-revs", [recs["one"], recs["rev"]]),
                ("spec-count", "spec-count, none", [recs["TOOL-tFold-3"]]),
                ("spec-count", "spec-count, two", [recs["TOOL-tFold-4"]]),
                ("no-header", "no-header", [recs["TOOL-tFold-5"]]),
                ("no-log", "no-log", [recs["TOOL-tFold-6"]]),
                ("header-rev", "header-rev", [recs["rev"]]),
                ("no-scope", "no-scope", [recs["TOOL-tFold-7"]])):
            check_case(case, argv, 2, ["refused", derive_needle(key)], key)
    except (subprocess.CalledProcessError, OSError, ValueError) as exc:
        bad.append(f"the fixture could not be built: {exc}")
    finally:
        remove_tree(top)
    # the key cross-check: the table, the keys staged, and the literals the verb passes its one refusal helper
    source = inspect.getsource(write_spec_fold)
    passed = {n.args[1].value for n in ast.walk(ast.parse(source)) if isinstance(n, ast.Call)
              and getattr(n.func, "id", None) == "derive_refusal" and len(n.args) > 1
              and isinstance(n.args[1], ast.Constant)}
    for key in sorted(set(FOLD_REFUSALS) - staged):
        bad.append(f"refusal {key} has no case")
    for key in sorted((passed | staged) - set(FOLD_REFUSALS) - {None}):
        bad.append(f"refusal {key} is passed or staged and FOLD_REFUSALS lacks it")
    for key in sorted(set(FOLD_REFUSALS) - passed):
        bad.append(f"refusal {key} is in FOLD_REFUSALS and write_spec_fold never passes it")
    spelled = len(re.findall(r"\breturn 2\b", source))
    if spelled != 1:
        bad.append(f"write_spec_fold spells `return 2` {spelled} times, not once in its refusal helper")
    return bad, names, skipped


def run_fixture(plant):
    """`--fixture --plant typed-kinds` (PLAY-dOrderedCharter-42 S4): one record of every kind of
    `TYPED_RECORD_KINDS`, read at run time, in a build folder of a scratch git repository under the host
    temp directory, each read back `bound` as its kind and `--print-bindings` printing no `A` row, and each
    door refusing the flag only another door takes."""
    import subprocess
    import tempfile
    from deviation_join import remove_tree, set_env_aside   # noqa: E402  the kit's fixture helpers
    from tree_lib import GIT_ENV_LEAKS, read_bindings        # noqa: E402
    unit, bad, written = "ARCH-tKinds-1", [], {}
    if plant == "fold":   # TOOL-dQuickFold-1 S6: the replay of dFreeFlow's fold-3 and every refusal
        with set_env_aside(GIT_ENV_LEAKS):
            bad, names, skipped = check_fold_plant()
        if skipped:   # a skipped replay prints no PASS line of its own, so an arm with no skip branch reds
            print(f"build-records: SKIP fold replay — {skipped}, so its 4 cases are UNEXERCISED here")
        for why in bad:
            print(f"build-records: FAIL fold · {why}")
        if bad:
            return 1
        print(f"build-records: PASS fold refusals — {len(names)} cases: {'; '.join(names)}")
        if not skipped:
            print("build-records: PASS fold replay — 4 cases: replay, body, retry, default")
        return 0
    if plant in ("ask-door", "door-header", "node-writer", "override-reds"):   # TOOL-dTotalRecall-7, -19, TOOL-dWellOiledMachine-32: a door's cases, each in a seed of its own
        with set_env_aside(GIT_ENV_LEAKS):
            bad, cases = {"ask-door": check_ask_plant, "door-header": check_door_header_plant,
                          "node-writer": check_node_writer_plant, "override-reds": check_owed_plant}[plant]()
        if bad is None:
            print(f"build-records: SKIP {plant} — {cases}, so its cases are UNEXERCISED here")
            return 0
        for why in bad:
            print(f"build-records: FAIL {plant} · {why}")
        if bad:
            return 1
        print(f"build-records: PASS {plant} — {cases} cases: " + (
            "refuse, family, index-lock, foreign row, foreign read-back, file, six replays, grade, refused read, remote" if plant == "ask-door"
            else "another session's lease, another node's lease, a session of its own, the run's own lease, its Made-by" if plant == "node-writer"
            else "red legs, no bar, green bar, five bars short of whole, five red bars, another rule, a second record, three failed "
                 "filings, the command a failed one prints, every leg red" if plant == "override-reds"
            else "causeless, unresolved cause, three edge refusals, field-newline, edge-newline, field-name-newline, "
                 "field-name-twice, index-lock, index-lock gone, foreign line, made-by owner, "
                 "replay, unit, title, cause, edge, no edge, build, unread header, typed, made-by lease, root log, mint beside a draft, mint-collision"))
        return 0
    root = pathlib.Path(tempfile.mkdtemp(prefix="br-"))
    if plant == "pending-kind":   # PLAY-dOrderedCharter-55 S8: a copy of this module with one kind pending
        import contextlib
        import io
        import types
        try:
            source = pathlib.Path(__file__).read_text(encoding="utf-8")
            if source.count(PENDING_ENTRY[0]) != 1:
                bad.append("the exception kind's entry is not where the plant stages it")
            mod = types.ModuleType("build_records_pending")
            mod.__file__ = __file__
            try:
                exec(compile(source.replace(PENDING_ENTRY[0], PENDING_ENTRY[1]), __file__, "exec"), mod.__dict__)
                print(f"build-records: {plant} · the module imports with exception pending on ARCH-tKinds-9")
            except ImportError as exc:
                bad.append(f"the import refused a pending entry: {exc}")
                mod = None
            if mod is not None:
                folder = root / "memory/builds/tKinds/build"
                folder.mkdir(parents=True)
                (root / ".memory-tree.conf").write_text("MEMORY_ROOT=memory\n", encoding="utf-8")
                rec = folder / f"2026-01-01-build-{unit}-exception-1.md"
                rec.write_text(f"# {unit} exception 1 — t\n\n**Serves:** exception {unit}\n", encoding="utf-8")  # census: kept cause-writer fixture: a record head its fixture plants
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    rc = mod.main(["read", str(rec)])
                if rc != 2 or "pending on ARCH-tKinds-9" not in buf.getvalue():
                    bad.append(f"read exited {rc}, not 2 naming the unit: {buf.getvalue().strip()[:200]}")
                held = sorted(p.name for p in folder.iterdir())
                try:
                    mod.write_record(root, "tKinds", unit, "exception", "t", [("Caused-by", unit)])
                    bad.append("write_record wrote a pending kind")
                except ValueError as exc:
                    if "pending on ARCH-tKinds-9" not in str(exc):
                        bad.append(f"write_record refused without naming the unit: {exc}")
                if sorted(p.name for p in folder.iterdir()) != held:
                    bad.append("write_record wrote a file for a pending kind")
                print(f"build-records: {plant} · read exited {rc}; write_record refused, writing nothing")
        finally:
            remove_tree(root)
        for why in bad:
            print(f"build-records: FAIL {plant} · {why}")
        if bad:
            return 1
        print(f"build-records: PASS {plant} — the import, read and write_record each hold a pending kind")
        return 0
    try:
        with set_env_aside(GIT_ENV_LEAKS):
            def run_git(*args):
                return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, encoding="utf-8",
                                      check=True).stdout
            run_git("init", "-q", "--template=")
            with open(root / ".memory-tree.conf", "w", encoding="utf-8", newline="\n") as fh:
                fh.write('MEMORY_ROOT=memory\nFAMILIES="arch:ARCH"\n')
            spec = root / "memory/builds/tKinds/spec/2026-01-01-spec-ARCH-tKinds-1.md"
            spec.parent.mkdir(parents=True)
            with open(spec, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(f"# {unit} — a unit\n\n**Status:** INPROGRESS · rev-1 · 2026-01-01 · node a · Tier-2 · "
                         "base 0123abcd\n")
            # the override door reads `charter.override` at the landed revision, so main holds a commit
            run_git("symbolic-ref", "HEAD", "refs/heads/main")
            run_git("add", "-A")
            run_git("-c", "user.name=fx", "-c", "user.email=fx@example.invalid", "-c", "commit.gpgsign=false",
                    "commit", "-qm", "the fixture build", "-m", f"{RED_FIX_TRAILER}: {DOOR_ARGV['red-fix'][1][1]}")
            if plant == "red-fix-join":   # TOOL-aNimbleMend-9 S7: the door's refusals and each finding of the join
                leg, folder = DOOR_ARGV["red-fix"][1][1], root / "memory/builds/tKinds/build"
                door = ["--leg", leg, "--red-line", "FAIL the fixture leg"]
                cases = [0]

                def run_join(*flags):
                    p = subprocess.run([sys.executable, str(pathlib.Path(__file__).resolve()), "join", "red-fix",
                                        "--root", str(root), *flags], capture_output=True, text=True, encoding="utf-8")
                    return p.returncode, (p.stdout + p.stderr).strip()

                def write_commit(subject, *trailers, verb=("commit", "-q")):
                    run_git("add", "-A")
                    run_git("-c", "user.name=fx", "-c", "user.email=fx@example.invalid", "-c", "commit.gpgsign=false",
                            *verb, "-m", subject, *(x for t in trailers for x in ("-m", t)))
                    return run_git("rev-parse", "HEAD").strip()

                def check_case(case, got, rc, *needles):
                    """One case: the exit, and one printed line holding every needle."""
                    line = next((ln for ln in got[1].splitlines() if all(n in ln for n in needles)), None)
                    cases[0] += 1
                    if got[0] != rc or line is None:
                        bad.append(f"{case}: exited {got[0]}, not {rc} with one line holding {' and '.join(needles)}: "
                                   f"{got[1][:400]}")
                    print(f"build-records: {plant} · {case} · exit {got[0]} · {line}")

                fix = run_git("rev-parse", "HEAD").strip()
                check_case("owed at HEAD", run_join(), 0, "owed", fix[:8], leg)
                check_case("staged, unrecorded at HEAD", run_join("--staged"), 1, "J1", fix[:8])
                rc, said = run_door(root, "red-fix", unit, door + ["--commit", fix[:8]])
                rel = (re.search(r"wrote (\S+)", said) or [None, ""])[1]
                rec = read_red_fix(rel, (root / rel).read_bytes().decode("utf-8")) if rc == 0 and rel else {}
                files = ".memory-tree.conf, memory/builds/tKinds/spec/2026-01-01-spec-ARCH-tKinds-1.md"
                cases[0] += 1
                if rec.get("Commit") != fix or rec.get("Files") != files or rec.get("malformed"):
                    bad.append(f"door: exited {rc} from the rev {fix[:8]} and wrote Commit {rec.get('Commit')}, Files "
                               f"{rec.get('Files')}, malformed {rec.get('malformed')}: {said.strip()[:200]}")
                print(f"build-records: {plant} · door · exit {rc} · from {fix[:8]} · Commit {rec.get('Commit')} · "
                      f"Files {rec.get('Files')}")
                if not bad:
                    run_git("add", "--", rel)
                    check_case("staged, recorded at HEAD", run_join("--staged"), 0, "1 fix commit(s)")
                    plain = write_commit("the record")
                    check_case("clean", run_join(), 0, "1 fix commit(s) · 1 record(s) · 0 owed")
                    # TOOL-aClearedLedger-9 S5: a path-less fix commit owes no record, at HEAD and below it
                    bare = write_commit("an empty fix", f"{RED_FIX_TRAILER}: {leg}", verb=("commit", "-q", "--allow-empty"))
                    check_case("path-less at HEAD", run_join(), 0, "path-less", bare[:8], leg)
                    check_case("staged, path-less at HEAD", run_join("--staged"), 0, "path-less", bare[:8], leg)
                    for case, flags, why in (
                            ("a commit with no trailer", door + ["--commit", plain[:8]], ""),
                            ("a --leg no trailer names", ["--leg", "another leg", *door[2:], "--commit", fix[:8]], ""),
                            ("a rev that names no commit", door + ["--commit", "no-such-rev"], ""),
                            ("a commit that touches no path", door + ["--commit", bare[:8]], "owes no red-fix record")):
                        rc, said = run_door(root, "red-fix", unit, flags)
                        held = len(list(folder.glob("*-red-fix-*.md")))
                        cases[0] += 1
                        if rc != 1 or held != 1 or why not in said:
                            bad.append(f"refusal, {case}: exited {rc}, not 1, with {held} record(s), not 1"
                                       f"{', saying ' + why if why else ''}: {said.strip()[:200]}")
                        print(f"build-records: {plant} · refusal · {case} · exit {rc} · {held} record(s)")
                    run_git("checkout", "-q", "-b", "side")
                    (root / "side.txt").write_text("a side branch\n", encoding="utf-8")
                    write_commit("a side commit")
                    run_git("checkout", "-q", "main")
                    write_commit("a merge carrying the trailer", f"{RED_FIX_TRAILER}: {leg}",
                                 verb=("merge", "-q", "--no-ff", "side"))
                    (root / "after.txt").write_text("one commit on the merge\n", encoding="utf-8")
                    write_commit("one commit on two path-less fixes")
                    check_case("path-less below HEAD", run_join(), 0, "0 owed · 2 path-less")
                    text = (root / rel).read_bytes().decode("utf-8")
                    twin = rel.replace("-red-fix-1.md", "-red-fix-2.md")
                    for case, old, new, needles in (
                            ("J2, a record naming a path-less commit", fix, bare, (rel, bare)),
                            ("J4", "- **Files:** .memory-tree.conf, ", "- **Files:** ", (rel,)),
                            ("J3", f"- **Leg:** {leg}", "- **Leg:** another leg", (rel, leg)),
                            ("J2", fix, "0" * 40, (rel, "0" * 40)),
                            # the derived line: this repository holds no ledger, so the OWED form
                            ("J6", "- **Rerun:** OWED · VERIFYING · no ledger row for the leg\n", "",
                             (rel, "Rerun is missing")),
                            ("J5", None, None, (rel, twin))):
                        if old is not None and old not in text:
                            bad.append(f"{case}: the record does not hold {old!r}, so the plant stages nothing")
                        with open(root / (rel if old is not None else twin), "w", encoding="utf-8", newline="\n") as fh:
                            fh.write(text.replace(old, new) if old is not None else text)
                        run_git("add", "-A")
                        check_case(case, run_join(), 1, f"· {case[:2]} ·", *needles)
                        if old is None:
                            run_git("rm", "-qf", "--", twin)
                        with open(root / rel, "w", encoding="utf-8", newline="\n") as fh:
                            fh.write(text)
                    (root / "fixed.txt").write_text("a second fix\n", encoding="utf-8")
                    late = write_commit("a second fix", f"{RED_FIX_TRAILER}: {leg}")
                    (root / "later.txt").write_text("one more commit\n", encoding="utf-8")
                    write_commit("one more commit on an unrecorded fix")
                    check_case("J1", run_join(), 1, "· J1 ·", late[:8], leg)
                for why in bad:
                    print(f"build-records: FAIL {plant} · {why}")
                if not bad:
                    print(f"build-records: PASS {plant} — {cases[0]} cases: the door, its refusals, owed, --staged, "
                          f"path-less and J1 to J6")
                return 1 if bad else 0
            if plant == "recommendation":   # TOOL-dDeclaredLoop-22 AC1: the door, its refusals, the bindings
                bad += check_recommendation_plant(root, unit, run_git)
                for why in bad:
                    print(f"build-records: FAIL {plant} · {why}")
                if not bad:
                    print(f"build-records: PASS {plant} — a score record, the reason answering it, five refusals "
                          f"writing nothing, and both bound")
                return 1 if bad else 0
            if plant == "red-fix-rerun":   # TOOL-dLinkedLibrary-112 S4: each ledger reading and each Rerun form
                bad += check_red_fix_rerun_plant(root, unit, run_git)
                for why in bad:
                    print(f"build-records: FAIL {plant} · {why}")
                if not bad:
                    print(f"build-records: PASS {plant} — six ledger readings, two green and four OWED, each parsed "
                          f"back, and three typed values legacy")
                return 1 if bad else 0
            if plant == "red-fix-seen":   # TOOL-dLinkedLibrary-114 S5: each state, the base bound and both exits
                bad += check_red_fix_seen_plant(root, unit, run_git)
                for why in bad:
                    print(f"build-records: FAIL {plant} · {why}")
                if not bad:
                    print(f"build-records: PASS {plant} — six legs, two SEEN, one RED and three OWED, the fix before "
                          f"the base unprinted, and exit 1 over the range and 0 over its all-SEEN tail")
                return 1 if bad else 0
            try:
                read_override_value(root)
                unarmed = set()
            except ValueError as exc:
                print(f"build-records: {plant} · unarmed · the override door needs a policy kit: {exc}")
                unarmed = {"override"}
            for kind in TYPED_RECORD_KINDS:
                if kind in DOORS and kind not in unarmed:
                    rc, said = run_door(root, kind, unit, DOOR_ARGV[kind][0])
                    got = re.search(r"wrote (\S+)", said)
                    if rc != 0 or not got:
                        bad.append(f"{kind}: new {kind} exited {rc}")
                        continue
                    written[kind] = got.group(1)
                    for other in (d for d in DOORS if d not in (kind, *unarmed)):
                        rc, said = run_door(root, kind, unit, DOOR_ARGV[kind][0] + DOOR_ARGV[other][1])
                        if rc != 2:
                            bad.append(f"{kind}: new {kind} took {other}'s {DOOR_ARGV[other][1][0]}, exiting {rc}")
                else:
                    written[kind] = write_record(root, "tKinds", unit, kind, "the typed-kinds round trip",
                                                 derive_field_pairs(REPEAT_FIELDS.get(kind, {"Caused-by": unit})))
            bad += check_repeat_plant(root, written) + check_overlap_plant(root, unit)
            # PLAY-dOrderedCharter-49 S53: a value forging a field and a --rule the catalogue lacks each refuse,
            # exit 1, naming why, and write nothing
            held = sorted(p.name for p in (root / "memory/builds/tKinds/build").glob("*.md"))
            refusals = [("exception", DOOR_ARGV["exception"][0][:4] + ["--reason", "a\nExpires: 2099-01-01"],
                         "cannot forge a field"),
                        ("override", ["--rule", "practice.verify", "--words", "**Value:** owner", "--session", "fx"],
                         "cannot forge a field"),
                        ("override", ["--rule", "practice.nosuch", "--words", "w", "--session", "fx"],
                         "names no practice or practice rule")]
            for kind, flags, why in refusals:
                if kind in unarmed:
                    continue
                rc, said = run_door(root, kind, unit, flags)
                if rc != 1 or why not in said:
                    bad.append(f"{kind}: {flags[-3:]} exited {rc}, not 1 naming `{why}`: {said.strip()[:200]}")
            if sorted(p.name for p in (root / "memory/builds/tKinds/build").glob("*.md")) != held:
                bad.append("a refused door wrote a record")
            # PLAY-dOrderedCharter-70 S4: a research record whose name holds `-change-` is no change record
            research = "memory/builds/tKinds/build/2026-01-01-build-ARCH-tKinds-1-change-plan-2.md"
            with open(root / research, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(f"# {unit} — a change plan\n\n**Serves:** research {unit}\n")  # census: kept cause-writer fixture: a record head its fixture plants
            # TOOL-dIndexedDesign-32: the untyped kind whose name ends in a segment, and a fork of an unlisted `Class`
            feature = "memory/builds/tKinds/build/2026-01-01-build-ARCH-tKinds-1-feature-record-door.md"
            with open(root / feature, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(f"# Feature design — feature.record-door\n\n**Serves:** feature-design {unit}\n")  # census: kept cause-writer fixture: a record head its fixture plants
            fork = [("Fork", "F1"), ("Level", "unit"), ("Class", "preferences"), ("Resolver", "agent"),
                    ("Options", "(a) > (b)"), ("Pick", "(a)")]
            refused = check_typed_record(written["fork"], "\n".join(f"- **{k}:** {v}" for k, v in fork), "fork")
            if refused != [("Class", "preferences is outside fact · preference · goal")]:
                bad.append(f"fork: a record whose Class is `preferences` read back {refused}, not its Class alone refused")
            run_git("add", "-A")
            changes = [r["path"] for r in read_changes(root)]
            if research in changes or changes != [written.get("change")]:
                bad.append(f"read_changes selected {changes}, not the change record alone")
            bad += check_bindings(root, plant, [*written.items(), ("feature-design", feature)], run_git)
            # TOOL-dIndexedDesign-34: a file on a typed kind's stem says it is one, planted after the clean reads
            misnamed = "memory/builds/tKinds/build/2026-01-01-build-ARCH-tKinds-1-diff-2.md"
            with open(root / misnamed, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(f"# {unit} diff 2\n\n**Serves:** research {unit}\n")  # census: kept cause-writer fixture: a record head its fixture plants
            got = read_bindings(str(root), [misnamed], read_design_conf(root))[misnamed]
            if got["state"] != "malformed" or "named as a diff record" not in got["why"]:
                bad.append(f"diff: {misnamed}, bound `research`, reads {got['state']} — {got['why']}")
    except (subprocess.CalledProcessError, OSError, ValueError) as exc:
        bad.append(f"the fixture could not be built: {exc}")
    finally:
        remove_tree(root)
    for why in bad:
        print(f"build-records: FAIL {plant} · {why}")
    if bad:
        return 1
    print(f"build-records: PASS {plant} — {len(written)} typed kinds bound, --print-bindings printed no A row")
    return 0


def main(argv):
    ap = argparse.ArgumentParser(prog="build_records.py", description=__doc__.split("\n\n")[0])
    ap.add_argument("--fixture", action="store_true", help="run a plant's round trip over a scratch repository")
    ap.add_argument("--plant", choices=PLANTS)
    sub = ap.add_subparsers(dest="verb")
    new = sub.add_parser("new", help="write the next record of a kind through its door")
    doors = new.add_subparsers(dest="kind", required=True)
    for door in DOORS:
        one = doors.add_parser(door, allow_abbrev=False)
        one.add_argument("--build", required=True)
        one.add_argument("--unit", required=True)
        one.add_argument("--root", default=".")
    doors.choices["exception"].add_argument("--principle", required=True)
    doors.choices["exception"].add_argument("--excuses", required=True)
    doors.choices["exception"].add_argument("--reason", required=True)
    doors.choices["exception"].add_argument("--expires")
    change = doors.choices["change"]
    for flag in ("--tag", "--action", "--mark", "--before", "--after"):
        change.add_argument(flag, required=True)
    change.add_argument("--successor")
    change.add_argument("--promoted-from")
    for flag in ("--rule", "--words", "--session"):
        doors.choices["override"].add_argument(flag, required=True)
    for flag in ("--leg", "--red-line", "--commit"):
        doors.choices["red-fix"].add_argument(flag, required=True)
    for flag in ("--item", "--disposition", "--channel"):
        doors.choices["disposition"].add_argument(flag, required=True)
    doors.choices["disposition"].add_argument("--reason")
    for flag in ("--stage", "--score", "--source", "--binds", "--reason", "--role"):
        doors.choices["recommendation"].add_argument(flag, required=True)
    doors.choices["recommendation"].add_argument("--signals")
    doors.choices["recommendation"].add_argument("--answers")
    read = sub.add_parser("read", help="read one record and name every refusal")
    read.add_argument("path")
    join = sub.add_parser("join", help="join every Red-fix: commit to its red-fix record, both ways")
    join.add_argument("joined", choices=("red-fix",))
    join.add_argument("--staged", action="store_true", help="grade HEAD alone against the records in the index")
    join.add_argument("--root", default=".")
    fold = sub.add_parser("fold", help="fold spec-revised editorial or additive deviation records into their spec: "
                                       "a rev bump and one revision-log entry")
    fold.add_argument("records", nargs="+")
    fold.add_argument("--says", help="the entry's clause, one line; default: " + FOLD_CLAUSE)
    fold.add_argument("--root", default=".")
    seen = sub.add_parser("seen", help="list each red-fix record of a build's range whose leg is not seen green after it")
    seen.add_argument("seen", choices=("red-fix",))
    seen.add_argument("--build", required=True)
    seen.add_argument("--base", required=True, help="the range's base rev; the range is <base>..HEAD")
    seen.add_argument("--root", default=".")
    args = ap.parse_args(argv)
    if args.fixture:
        if args.verb or not args.plant:
            ap.error("--fixture takes --plant <case> and no verb")
        return run_fixture(args.plant)
    if args.plant:
        ap.error("--plant takes --fixture")
    if args.verb is None:
        ap.error("a verb, new, read, join, seen or fold, or --fixture --plant <case>")
    if args.verb == "fold":
        rc, lines = write_spec_fold(args.root, args.records, args.says)
        if hasattr(sys.stdout, "reconfigure"):   # a caller keys on these lines: UTF-8 and LF whatever the host
            sys.stdout.reconfigure(encoding="utf-8", newline="\n")
        print("\n".join(lines))
        return rc
    if args.verb in ("join", "seen"):
        root = pathlib.Path(args.root).absolute()
        rc, lines = (check_red_fix_join(root, args.staged) if args.verb == "join"
                     else check_red_fix_seen(root, args.build, args.base))
        if hasattr(sys.stdout, "reconfigure"):   # check 31 reads these lines: UTF-8 and LF whatever the host
            sys.stdout.reconfigure(encoding="utf-8", newline="\n")
        print("\n".join(lines))
        return rc
    if args.verb == "new":
        root = pathlib.Path(args.root).absolute()
        try:
            if args.kind == "change":
                rel = write_change(root, args.build, args.unit, args.tag, args.action, args.mark, args.before,
                                   args.after, DOOR_PROOF, args.successor, args.promoted_from)
            elif args.kind == "override":
                rel = write_override(root, args.build, args.unit, args.rule, args.words, args.session)
            elif args.kind == "red-fix":
                rel = write_red_fix(root, args.build, args.unit, args.leg, args.red_line, args.commit)
            elif args.kind == "disposition":
                rel = write_disposition(root, args.build, args.unit, args.item, args.disposition, args.channel,
                                        args.reason)
            elif args.kind == "recommendation":
                rel = write_recommendation(root, args.build, args.unit, args.stage, args.score, args.source,
                                           args.binds, args.reason, args.role, args.signals, args.answers)
            else:
                rel = write_exception(root, args.build, args.unit, args.principle, args.excuses, args.reason,
                                      args.expires)
        except (ValueError, OSError) as exc:
            print(f"build-records: refused · {exc}", file=sys.stderr)
            return 1
        print(f"build-records: wrote {rel}", flush=True)   # the record is named before the filing starts
        if args.kind == "override" and (owed := write_owed_ask(root, args.build, args.unit, args.rule)):
            if hasattr(sys.stdout, "reconfigure"):   # a leg's name may hold what the host's code page does not
                sys.stdout.reconfigure(encoding="utf-8", newline="\n")
            print(owed)
        return 0
    rel = args.path.replace("\\", "/")
    kind = next((k for k in KINDS if derive_record_name(k).search(rel)), None)
    try:
        text = pathlib.Path(args.path).read_bytes().decode("utf-8", "replace")
    except OSError as exc:
        print(f"build-records: refused · {exc}", file=sys.stderr)
        return 2
    if kind is None:
        print(f"build-records: {rel} · malformed · file name is no typed record's: " + ", ".join(KINDS))
        return 1
    if "pending" in KINDS[kind]:
        print(f"build-records: {rel} · the {kind} kind is pending on {KINDS[kind]['pending']}, which gives it fields")
        return 2
    bad = check_typed_record(rel, text, kind)
    for ln in text.replace("\r\n", "\n").split("\n"):
        if m := FIELD.match(ln):
            print(f"build-records: {rel} · {m.group(1)}: {m.group(2).strip()}")
    for key, why in bad:
        print(f"build-records: {rel} · malformed · {key} {why}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
