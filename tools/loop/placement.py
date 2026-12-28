#!/usr/bin/env python3
"""placement.py — a disposition for every request, recorded with its reason, its facts re-checked (TOOL-dPlacedRequest-4).

    python placement.py place --request <key> --return <file> [--agent <agent id>] [--reenters <unit id>#<F-id>]
    python placement.py place --request <key> --declared <word> [<build>] [--return <file>] [--reenters <item>]
    python placement.py place --request <key> --owner <disposition record> [--return <file>]
    python placement.py place --late <disposition record>
    python placement.py check --request <key>
    python placement.py record --request <key>
    python placement.py breakpoint --request <key>
    python placement.py --fixture [--plant <case>]

Every verb runs in the repository at the current directory. `<key>` is a request's content key, the twelve
hex digits `request.py` derives, and its record is the node-local file `<git-common-dir>/requests/<key>.placement`
beside the request's local text `<key>.md`: one block per `place`, appended, the newest the placement and the
earlier ones the loop's history. A block is `key: value` lines, ending at a blank line:

    placed-utc · disposition · build · breakpoint · playbook · reason · evidence · observations · placer ·
    scenarios · facts · check · reenters

`disposition` is one member of the loop definition's one closed set, read through `loop_lib.read_dispositions`
and resolved through `resolve_disposition`, so an alias such as `attach` is written as the member it means and
a word outside both is refused naming it. `reason` and `evidence` pass the runlog kit's `render_redacted` and
are cut to `VALUE_CAP` bytes each. `reenters`, the item an owner's late answer re-enters, is written only when a
caller passes it, its shape held by `check_reenters_item`, and a block without it reads `none`; so is
`breakpoint`, the review breakpoint a `breakpoint` placement names, written only where the return carries it.

PLACE. Who places is the policy key `placement`, read through the policy kit's `resolve` at the landed
revision. Under `agent-places` the orientation scout's return, `--return <file>`, is the placement: a block of
`disposition`, `build`, `breakpoint`, `playbook`, `reason`, `evidence`, `observations`, `scenarios` and `facts` lines, the
observations `; ` joined or `none`, the scenarios the scout found admitted `+` joined, and the request facts
it read as `<name>=<value>` pairs `; ` joined, each name and value one tag segment (TOOL-dPlacedRequest-10). Under `declared-checked` the request's own declaration, `--declared <word> [<build>]`, is
the placement and a return is evidence only. Under `owner-places` `place` writes nothing without `--owner`:
it prints the return as evidence and `placement: owner item — <key>`; with `--owner` the owner's disposition
record naming `item.entry.place-owner` is the placement. Where the return names observations and
`probe.observations` reads `verify-before-place`, `place` opens a probe for each through `probe.py trigger
--cause observation --at item.entry.place` before it writes, and a probe record already holding a verdict is
added to the evidence instead.

THE TYPED CHANNEL (TOOL-dBoundRoles-12). Before it reads a key of any `--return`, `place` runs the roles kit's
`handoff.py check-return-file --role gov-orienter --file <file> --object`, found by `resolve_kit_dir` and run as
a subprocess: the return must pass the orientation scout's typed `return` template, a closed `outcome` among it,
and its `answers` line must name a work order whose marker carries `role=gov-orienter`. Each line it prints is
`placement: refused — return — <line>`, exit 1, and no block is written; any other exit is refused naming it and
the verb's first stderr line, and a roles kit that does not resolve exits 2 naming the three places looked, so
no return is ever read unchecked. A return is `key: value` lines or one JSON object, and one sent back by the
return check is the JSON (TOOL-dBoundRoles-89): where it is JSON the verb prints the object it graded, the one
`place` reads, each value a string on one line, and where it is lines it prints nothing and `place` reads them.
The return's `outcome`, which must read `placed`, and its `answers` are then admitted beside its block keys and
written to no block. So are the rows every role's return declares and answers (TOOL-dFurnishedOrders-19): the
`establishes` and `upstream` lists of a JSON return, and the `## Establishes` and `## Upstream` sections of one written
in lines, which the verb graded.

THE AGENT BINDING (TOOL-dBoundRoles-43 S43). `--agent <agent id>` binds the `--return` file to the scout that
wrote it: before the typed channel, `place` runs the roles kit's `handoff.py agent-return --agent <id>`, found
by `resolve_kit_dir` and run as a subprocess, and refuses, exit 1 and no block written, unless that agent's
`.meta.json` names `gov-orienter` and the file equals its last assistant text, CRLF folded and the edge
newlines cut, naming the byte mismatch; with no roles kit `--agent` exits 2 naming it, and `--agent` with no
`--return` is a usage error. Without `--agent` the file is read as the driver hands it.

THE LATE ANSWER (TOOL-dFurnishedOrders-16). `place --late <record>` places the owner's answer to a fork that was
decided at raise, whatever `placement` reads: the record is the one `--owner` admits, its `Disposition` `amend` and
its `Reason` opening `<unit id>#<F-id>`. `check_late_answer` holds that opening and asks the unattended driver's
`--fork-state <build> <item>`: `agent` alone is late. The block is `amend` onto the record's build, `reenters` the
item, placer `owner`, under the content key of the record's own text, and one `route-back` lap of the build's rework
budget is drawn on the unit id first. A spent budget names `flow.on-exhausted` and exits 3. Any other record or
state is refused, exit 1, naming its cause: no block is written and nothing is drawn.

CHECK. `check` re-evaluates the newest block's facts from their sources, never from the scout's text, and
writes its verdict into that block's `check:` line: `continue` and `amend` a build that exists, is not
terminal by the memory-tree kit's `derive_status`, and whose build lease the unattended driver's `--lease
status` prints free, released, stale or held under this node's fleet tag and this session
(TOOL-dPlacedRequest-34 S22), never `--claims`, which names no session; `new` the request's words held, its local
text or a prompt record of the named build whose `## The prompt` keys alike; `patch` a terminal build, or any build
where the request is a landing's own, `intake.py ratifies` answering `ratifies · landing` for it
(DEPL-dShippedRelease-69 S9): the red it repairs is filed while the build that landed is not yet closed;
`repeat` a path that names a `record-kind.playbook` record at HEAD, as the unattended kit's playbook leg answers
under `--resolve` (TOOL-dIndexedDesign-10); `unit` refused while `build.unit-holders` is unlanded; `breakpoint`
by `check_breakpoint` (TOOL-dPlacedRequest-5): a `breakpoint:` name `breakpoints.py`'s
`derive_placed_position` reads, `spec audit`, `gate review`, `closing review`, `landing review` or `item
<tag>`, a live build as `continue` reads one, an `item <tag>` among the build's composed rows, and the
request this session's own, the driver's `--request-consent` answering 0, a 1 refused `relayed`, since a
request known by its record's id alone is data with provenance and never consent; `ask` an ask of the build the evidence names, among the
rows the index generator's `--asks --build` prints; `none` a session card routing no unit. A request whose
intake record holds receipts none of which ratifies, the runtime kit's `intake.py ratifies` answering so, is
refused `intake <origins> does not ratify` under every disposition but `breakpoint` and `ask`, so a request no
owner session typed reaches an owner breakpoint or an ask and never a build (TOOL-dWellOiledMachine-27 S4). Ahead of all of
that, a `patch` of a landing's red whose one build is claimed under this request already prints `patch — already filed · <slug>`
and exits 0, whoever filed it and from whichever origin, the block's `check:` left as it is, so nothing more is claimed for it;
the claims are read from the remote first, and ones that do not read are the failed fact (DEPL-dShippedRelease-30 S7). A claimed
observation under `verify-before-place` is `observations-unverified` until its probe record carries a
verdict. A failed fact under `placement.check` = `refuse` prints `placement: refused — <disposition> ·
<fact>` and exits 1, the route back to `item.entry.place`; under `record` it writes `recorded <fact>` and
exits 0. A passed placement whose route enters Plan or Design is held by its `STAND_INS` row: `check` prints
`placement: held-owner`, and the owner item naming the claim ref once `refs/gov/claims/<slug>` exists, until
an owner's disposition record of that build names `item.entry.place` with its word; another word refuses it.

SCENARIOS. `check` re-evaluates every scenario predicate too (TOOL-dPlacedRequest-10). `new`, `amend`,
`patch` and `repeat` select scenarios: the `entry` fact is derived from the disposition by
`derive_entry_fact`, never read from the scout, and a typed `entry` that disagrees is the failed fact
`entry-mismatch <typed> <derived>`. Over the block's facts with that `entry`, the scenario kit's
`derive_admitted_scenarios` answers at HEAD from the scenario composition, gov's pack and the overlay, and
`flow.scenario-default`: a named scenario it does not admit is `scenario-predicate <tag>`, an admitted one
the block does not name `scenario-missing <tag>`, and the shared ones in another order `scenario-order`.
Where none admits, the default is the selection, written `<tag> (default)`, and a block naming none passes.
The other five dispositions select none: a block naming a scenario for one is `scenario-not-placed`. Every
failed fact prints its own line. On a pass, and under `record`, the block's `scenarios:` and `facts:` are
rewritten to the selection and the facts evaluated; `check` prints `placement: facts — <facts>`, and
`placement: scenario · unread · <why>` where the tree holds no scenario composition. A refused default or
composition refuses the check, exit 1.

THE PRE-CLAIM BUDGET (TOOL-dPlacedRequest-14). A placement that repeats one already made is a lap of the
request's entry loop, and draws on the budget keyed to its content key through the unattended driver's
`--request-draw <key> --cause <cause> --item item.entry.place` before its block is written, after every
other refusal: `research` where the request's probe record `<key>.probe.md` exists and the newest block's
evidence does not cite it, a probe round trip since the last placement; else `route-back` where any block's
`check:` reads refused; the first placement and a placement under `--owner` draw nothing, the owner's route
being no repetition, so the owner still places once the budget is spent. The driver's row is printed; on
`exhausted` `place` prints `placement: pre-claim budget exhausted — <key> · <spent>/<total>` and exits 3,
and where the driver drew nothing, a lost race or an unreachable remote among them, it prints `placement:
pre-claim draw not recorded — <why>` and exits 2 (TOOL-dPlacedRequest-34 S42); no block is written either way.

BREAKPOINT (TOOL-dPlacedRequest-5). `breakpoint` declares a passed `breakpoint` block on its build: with the
build's lease free or this node's, read as `check` reads `amend`'s and refused `live-holder` otherwise, it
writes the owner's disposition record through the memory-tree kit's record factory, `Item`
`item.entry.place`, `Disposition` `breakpoint`, `Channel` `prompt` and `Reason` `<name> · request <key>`,
under the build's lowest unit id, in the build's `build/` folder of this tree for the session's commit, and
prints `placement: declared — breakpoint <name> · <build> · <record>`. `breakpoints.py` lists the record and
the main loop fires it at its position through the driver's `--trigger`; where the build's newest transition
record is already in a step after the position's, `breakpoint` fires it at once, `--trigger <build> --subject
<s> --cause placement`, the subject `<build>-specs` for `spec audit`, `<build>` for `closing review` and the
position's item tag otherwise, printing the driver's lines, a refused trigger exit 1 with the record kept.
A placed `spec audit` is also the driver's fourth source of an owed spec audit, `placement`, read at the run's
BASE by `check_authorization`.

RECORD. `record` prints the newest block's `disposition`, its `reenters` where it is not `none`, `build`,
`playbook`, `reason`, `scenarios` and `facts` lines, the lines the claim commit carries, when its `check:`
reads `pass` or `recorded`; any other block prints nothing and exits 1. For the patch of a landing's red it prints one more,
`slug: <the one slug its build may have>`, the slug to hand `--entry-claim`, which takes no other (DEPL-dShippedRelease-30 S7).
Its `disposition`, `build`, `playbook`
and `reason` are read through the runtime kit's `ratify.py disposition --build <the block's build> --request
<key>`, found by `resolve_kit_dir` and run as a subprocess, so a build placed on another node, whose disposition
only its claim commit carries, reads as placed (TOOL-dWellOiledMachine-5 S5); a verb answering none, or not
within its bound, refuses, exit 1, and with no runtime kit the block's own lines print.

Exit 0 placed, passed, recorded, held or declared · 1 a refusal, named · 2 a usage error, a kit that does not
resolve or a pre-claim draw that drew nothing · 3 the pre-claim budget exhausted.
`--fixture --plant <case>` runs one case of `PLANTS` in a throwaway repository under the system temp folder,
printing `placement: <case> · ... · held` or `MISSED`; `--fixture` alone runs every case through
`loop_lib.run_selftest_cases`, the `loop placement fixtures` leg.

WHAT THIS DOES NOT CHECK: that the scout's reason is true, which is why `check` re-reads the facts; that the
request facts the scout read but `entry` are the request's, `check` re-running the predicates over them as
written, so a predicate on a fact the scout never supplies never admits; that a
stand-in's later item has landed, its row being deleted by the build that lands it; that a session's own
consent was typed rather than relayed into `--request`, the driver's predicate's own limit; that the agent
which wrote a `--return` file was spawned from the work order its `answers` names, the file carrying no
transcript; and anything outside this node, the record being node-local.
"""
import argparse
import datetime
import functools
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib

sys.dont_write_bytecode = True
KIT = pathlib.Path(__file__).absolute().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
from loop_lib import (SEG, LoopError, read_dispositions, read_memory_tree, read_steps, resolve_disposition,  # noqa: E402
                      resolve_kit_dir, resolve_memory_root, run_selftest_cases)
from loop_parents import read_policy_kit  # noqa: E402
from loop_witness import FIXTURE_REMOTE, read_clean_env, remove_tree, resolve_bash, run_fixture_git, write_fixture_files  # noqa: E402
from probe import ProbeRefused, read_build_records, resolve_git_paths  # noqa: E402
from request import KEY_HEX, derive_request_content_key, read_request_text  # noqa: E402

SAY = "placement"
PLACEMENT_KEY = "placement"  # the two keys, passed by name so the policy check's reader scan sees each read
CHECK_KEY = "placement.check"
#: A request's content key, as `request.py` derives it.
REQUEST_KEY = re.compile(r"[0-9a-f]{%d}" % KEY_HEX)
#: A block's keys, in the order they are written; `reenters` only where a caller passed an item.
BLOCK_KEYS = ("placed-utc", "disposition", "build", "breakpoint", "playbook", "reason", "evidence", "observations",
              "placer", "scenarios", "facts", "check", "reenters")
#: The keys a block writes only where they are not `none`.
SPARSE_KEYS = ("breakpoint", "reenters")
#: The keys a scout's return may carry.
RETURN_KEYS = ("disposition", "build", "breakpoint", "playbook", "reason", "evidence", "observations", "scenarios",
               "facts")
#: The typed channel (TOOL-dBoundRoles-12): the role whose return `place --return` admits, the two fields of its
#: return that are no block key, each read once the roles kit's `check-return-file` graded the return, and the
#: one `outcome` that carries a placement.
SCOUT_ROLE = "gov-orienter"
TYPED_RETURN_KEYS = ("outcome", "answers")
PLACED_OUTCOME = "placed"
#: The two fields of rows a graded return carries that no block holds, each a list in JSON and a `## <heading>` section of
#: `- ` lines beside `key: value` lines (TOOL-dFurnishedOrders-19).
RETURN_ROW_FIELDS = {"establishes": "## Establishes", "upstream": "## Upstream"}
OUTCOME_REFUSED = "the return's outcome is %s, not %s, so it carries no placement"
#: The outcome of a typed refusal, and what `place` says of one (TOOL-dBoundRoles-92 S18): the roles kit's verb
#: routes it to the actor it names, and no placement key of it is read.
REFUSED_OUTCOME = "refused"
RETURN_REFUSED = ("the return's outcome is refused (rule %s · actor %s), so it carries no placement: route it with "
                  "handoff.py route-refusal --return %s")
#: Shared interface I20: the `entry` fact each disposition that selects scenarios derives; the rest select none.
ENTRY_FACTS = {"new": "feature", "amend": "amendment", "patch": "patch", "repeat": "playbook-run"}
#: The mark a selection carries where no scenario admits the request and the default places it.
DEFAULT_MARK = " (default)"
#: The kit home of the kinds register and the namespaces table the fixture's scenario composition copies.
PLAYBOOK_HOME = "playbook"
#: The unattended kit's playbook leg, whose `--resolve` answers whether a path is a playbook record
PLAYBOOK_LEG = "check-playbook.sh"
#: The byte cap on `reason` and `evidence`, after redaction.
VALUE_CAP = 240
#: The item an owner's placement record names, and the item an owner's release of a held placement names.
OWNER_ITEM = "item.entry.place-owner"
PLACE_ITEM = "item.entry.place"
#: The bound on one pre-claim draw through the unattended driver, its fetch and at most four pushes, in seconds.
DRAW_BOUND = 900
#: The bound on a driver verb that pushes nothing, the consent read and a trigger, in seconds.
VERB_BOUND = 300
#: The dispositions a request whose intake holds no ratifying receipt may take (TOOL-dWellOiledMachine-27 S4): the
#: owner's breakpoint, or an ask; and the bound on the runtime kit's `intake.py ratifies`, one proof check inside it.
UNRATIFIED_DISPOSITIONS = ("breakpoint", "ask")
INTAKE_BOUND = 180
#: The one line `intake.py ratifies <key>` prints where the receipt that ratifies the request is a landing's.
LANDING_INTAKE = "intake — %s · ratifies · landing"
#: The claim lines `record` reads through the runtime kit's `ratify.py disposition` (TOOL-dWellOiledMachine-5 S5).
RATIFY_LINES = ("disposition", "build", "playbook", "reason")
#: The dispositions that open or reopen a build, the ones a claim carries.
NO_VALUE = "none"
#: One row per route a passed placement enters while its step's items are unbuilt (C2-F7): the dispositions
#: it holds, the later item whose landing arms the route, and the build that owns it, which deletes the row.
STAND_INS = ({"route": "step.plan", "dispositions": ("new",), "item": "item.plan.input", "owner": "dRankedPlan"},
             {"route": "step.design", "dispositions": ("amend", "patch", "repeat"), "item": "item.design.reentry",
              "owner": "dIndexedDesign"})
#: The lease verdicts the claims reader prints for a lease nobody holds now.
FREE_VERDICTS = ("released", "terminal", "stale")
read_memory_tree("id_grammar.py")
from id_grammar import SlugPattern  # noqa: E402  the slug grammar, bound at first use (TOOL-dTotalRecall-5 S7)
SLUG = SlugPattern(lambda g: g.BUILD_SLUG_RE.pattern)
#: The fixture's builds: one live, one closed; its request key and its late answer's item.
FX_LIVE, FX_DONE, FX_NEW, FX_UNIT = "dLive", "dDone", "dFresh", "TOOL-dLive-1"
FX_KEY, FX_ITEM = "3f9c2a71d0e4", "TOOL-tFix-1#F2"
PLANTS = {"each-disposition": "one request placed per member of the set, each with its reason; a reasonless one refused",
          "unknown-word": "adopt refused naming the word and no block written; attach written as amend",
          "agent-places": "placement=agent-places: the scout's return is the placement, placer agent",
          "declared-checked": "placement=declared-checked: the declaration is the placement, placer declared",
          "owner-places": "placement=owner-places: no record prints the owner item and writes nothing; one is placer owner",
          "secret-reason": "a planted token redacted in the reason, and a 1 KB reason cut to 240 bytes",
          "patch-landing-origin": "a patch of a live build refused as not terminal, then checked over a stand-in intake kit: "
                                  "passed where it answers ratifies landing for the request, refused where it answers "
                                  "another origin, another request or more words, fails, prints nothing or is absent",
          "continue-closed": "continue onto a CLOSED build: refused under refuse, recorded under record",
          "amend-leased": "amend onto a build another node's lease holds: refused under refuse, recorded under record",
          "observation": "a claimed observation refused unverified until its probe record carries a verdict",
          "claim-lines": "record prints a passed new and a passed patch block's six lines, scenarios and facts after "
                         "reason, and nothing for a refused block",
          "routes-to-plan": "a passed new placement held for the owner, the owner item naming the claim ref",
          "owner-released": "the owner disposing another word refuses the placement; disposing its own word releases it",
          "prompt-continue": "the driver's prompt-mode check refuses a continue placement and admits a new one",
          "refusals": "each refusal branch the other plants do not reach: a bad key, an unreadable return, a bad "
                      "slug or path, a mismatched mode, each disposition's failing fact and a bad owner record",
          "repeat-playbook": "a repeat naming a playbook its repository tracks passed the check",
          "repeat-not-playbook": "a repeat naming the tracked README.md refused no step_selector line, then one naming a "
                                 "canon template and one naming no path",
          "late-answer": "a re-entering amend kept by check and printed after disposition; a malformed item refused",
          "late-placed": "place --late over a fork an agent mark decided: the amend block, its reenters line kept by "
                         "check and printed by record, one route-back lap drawn on the unit id; a spent budget exit 3; "
                         "--request or --reenters beside --late a usage error",
          "late-refused": "place --late over an absent and an open fork, an owner-decided one, a record with no Item, "
                          "another word and a Reason naming no fork: each refused exit 1 naming its cause, no block "
                          "and no draw",
          "predicate-fails": "a new placement naming scenario.patch refused scenario-predicate; naming scenario.feature "
                             "it passes",
          "scenario-missing": "a design-only new placement naming scenario.feature alone refused scenario-missing; "
                              "under record its scenarios rewritten to the selection",
          "entry-mismatch": "a new placement typing entry=patch refused entry-mismatch patch feature",
          "continue-with-scenario": "a continue placement naming scenario.feature refused scenario-not-placed",
          "no-admit": "an amend placement over a pack admitting no entry=amendment placed under scenario.feature "
                      "(default) and passed",
          "scenario-refusals": "each scenario refusal the other plants do not reach: a malformed tag or fact, a tag or "
                               "fact twice, the shared scenarios out of order, a default the pack holds no row of and a "
                               "hand-written block's malformed tag at check",
          "audit-request": "the owner's prompt \"audit the specs\" placed as a breakpoint on a designing build, "
                           "declared and pushed: the driver's preflight at that BASE owes the audit from placement",
          "audit-request-owed-only": "the same under review.blocks owed-only: the listed spec audit fired by the "
                                     "driver's --trigger with its listed cause, its line reading owed and blocks yes",
          "breakpoint-unnamed": "a breakpoint block with no breakpoint key refused naming it, then an unknown name, "
                                "an undeclared item and no build",
          "breakpoint-closed": "a spec audit placed on a CLOSED build refused not live",
          "relayed": "a breakpoint whose request has a record on the remote and no .typed line for this session "
                     "refused relayed; with the line planted it passes",
          "declare": "breakpoint over a passed block writes one disposition record, item.entry.place disposed "
                     "breakpoint through the prompt; over an unchecked block it is refused",
          "declare-held": "breakpoint on a build another node's lease holds refused live-holder, writing no record",
          "past-position": "a spec audit declared in designing fires nothing; declared in building, the stub driver "
                           "records one --trigger with cause placement",
          "return-untyped": "a return lacking outcome refused at place naming outcome's check_return line, and one "
                            "reading oriented refused, no block written; with outcome placed one block appended",
          "return-wrong-role": "a typed return answering a gov-researcher work order refused naming gov-researcher, "
                               "then one answering a file with no marker and one naming no work order, no block "
                               "written; re-pointed at a gov-orienter work order one block appended",
          "return-json": "a fenced JSON return naming build checked and placed, its block the lines' block; a whole-text "
                         "object and one with every key placed; a line break, a card key and an oriented outcome "
                         "refused, no block written; the return line's fields equal to RETURN_KEYS",
          "return-refused": "a refused return in key: value lines, then one as a fenced JSON block, each refused naming "
                            "route-refusal, its rule and its actor; a malformed refusal refused by its own defect "
                            "line; no block written",
          "return-sent-back": "a key: value return lacking outcome refused naming it, then the fenced JSON block the "
                              "send-back orders placed"}
#: The fixture's session, whose `.typed` line a breakpoint plant writes as the owner's own words.
FX_SESSION = "s-fx"
#: The fixture's rendered work orders (TOOL-dBoundRoles-12): the orientation scout's, whose return `place`
#: admits, and a researcher's, whose return it refuses; and the task-sha their markers and the returns carry.
FX_ORDER_ROLES = (SCOUT_ROLE, "gov-researcher")
FX_TASK_SHA = "0f1e2d3c4b5a"
#: The one row a fixture return establishes, in the row grammar the roles kit's return check holds.
FX_ROW = "placed · finding · the scout placed the request"


class PlacementRefused(ValueError):
    """A verb refused: its message is the line's reason; `code` its exit; `line`, where given, the whole line
    printed in place of the refusal's."""

    def __init__(self, why, code=1, line=None):
        super().__init__(why)
        self.code = code
        self.line = line


# ------------------------------------------------------------------------------------------ the record
def check_reenters_item(value):
    """`value` when it is one `<unit id>#<F-id>`, the `<F-id>` `F` and digits; ValueError naming it otherwise.
    The one check of that shape: TOOL-dFurnishedOrders-16 S9's `check_late_answer` calls it."""
    if not isinstance(value, str) or not re.fullmatch(r"(%s)#F[0-9]+" % read_build_records().ID.pattern, value):
        raise ValueError("%r is no <unit id>#<F-id> item, an F-id being F and digits" % (value,))
    return value


def parse_placement_scenarios(text):
    """The scenario tags of a `scenarios:` value, `+` joined, its `(default)` mark dropped; [] for `none` or
    nothing. ValueError naming a tag that is no `scenario.<segment>...` or a tag given twice."""
    text = (text or "").strip()
    if text.endswith(DEFAULT_MARK.strip()):
        text = text[:-len(DEFAULT_MARK.strip())].strip()
    if text in ("", NO_VALUE):
        return []
    tags = [t.strip() for t in text.split("+")]
    for tag in tags:
        head, _sep, rest = tag.partition(".")
        if head != "scenario" or not rest or not all(SEG.fullmatch(s) for s in rest.split(".")):
            raise ValueError("scenarios: %r is no scenario.<segment> tag" % tag)
    if len(set(tags)) != len(tags):
        raise ValueError("scenarios: %s names a scenario twice" % text)
    return tags


def parse_placement_facts(text):
    """`{name: value}` of a `facts:` value, `<name>=<value>` pairs `; ` joined, each name and value one tag
    segment; {} for `none` or nothing. ValueError naming a pair of another shape or a name given twice."""
    text = (text or "").strip()
    if text in ("", NO_VALUE):
        return {}
    facts = {}
    for pair in (p.strip() for p in text.split(";")):
        name, eq, value = pair.partition("=")
        if not (eq and SEG.fullmatch(name) and SEG.fullmatch(value)):
            raise ValueError("facts: %r is no <name>=<value> pair of two tag segments" % pair)
        if name in facts:
            raise ValueError("facts: %s is given twice" % name)
        facts[name] = value
    return facts


def render_placement_facts(facts):
    """`facts`, `{name: value}`, as a `facts:` value: `<name>=<value>` pairs `; ` joined, or `none`."""
    return "; ".join("%s=%s" % kv for kv in facts.items()) or NO_VALUE


def render_capped_value(text):
    """`text` with every secret the runlog kit's `render_redacted` finds replaced, cut to `VALUE_CAP` UTF-8
    bytes at a character boundary. LookupError where the runlog kit does not resolve."""
    runlog = resolve_kit_dir("runlog", "runlog_lib.py", KIT)
    if str(runlog) not in sys.path:
        sys.path.insert(0, str(runlog))
    from runlog_lib import render_redacted
    return render_redacted(text).encode("utf-8")[:VALUE_CAP].decode("utf-8", "ignore").rstrip()


def parse_placement_blocks(path):
    """Every block of the placement file at `path`, oldest first, each `{key: value}`; [] where it is absent."""
    try:
        text = pathlib.Path(path).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
    except FileNotFoundError:
        return []
    blocks, cur = [], {}
    for line in text.split("\n") + [""]:
        if not line.strip():
            if cur:
                blocks.append(cur)
            cur = {}
            continue
        key, sep, value = line.partition(": ")
        if sep:
            cur[key.strip()] = value.strip()
    return blocks


def read_placement(path):
    """The newest block of the placement file at `path`, `reenters` read `none` where the block carries no
    such line; None where the file holds no block."""
    blocks = parse_placement_blocks(path)
    if not blocks:
        return None
    return dict(blocks[-1], reenters=blocks[-1].get("reenters") or NO_VALUE)


def render_placement_block(block):
    """`block`'s lines in `BLOCK_KEYS` order, each of `SPARSE_KEYS` only where it is not `none`."""
    return ["%s: %s" % (k, block[k]) for k in BLOCK_KEYS
            if k in block and not (k in SPARSE_KEYS and block[k] == NO_VALUE)]


def write_placement_blocks(path, blocks):
    """The placement file at `path` rewritten from `blocks`, through a file of this process's own renamed over
    it, so a reader sees the old file or the new one."""
    tmp = path.with_name("%s.%d" % (path.name, os.getpid()))
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n\n".join("\n".join(render_placement_block(b)) for b in blocks) + "\n")
    os.replace(tmp, path)


def add_placement(store, key, fields, placer, reenters=None, before=None):
    """Append one block for request `key` to `<store>/<key>.placement`. `fields` holds the return's keys; its
    disposition is resolved to a member, its reason and evidence redacted and capped. `reenters`, when passed,
    is held by `check_reenters_item` before any write. `before`, where given, is called once every value has
    passed and before the write, and a refusal it raises writes nothing. -> the block written.
    PlacementRefused naming the value for a word outside the set, a missing reason or a malformed value;
    nothing is written then."""
    if reenters is not None:
        try:
            check_reenters_item(reenters)
        except ValueError as e:
            raise PlacementRefused("reenters: %s" % e) from None
    for k, v in fields.items():
        if not isinstance(v, str) or "\n" in v or "\r" in v:
            raise PlacementRefused("%s is not one line" % k)
    word = fields.get("disposition", "").strip()
    if not word:
        raise PlacementRefused("the return carries no disposition")
    try:
        member = resolve_disposition(KIT, word)
    except LoopError as e:
        raise PlacementRefused("the disposition %s is refused: %s" % (word, e)) from None
    reason = fields.get("reason", "").strip()
    if not reason:
        raise PlacementRefused("the disposition %s carries no reason, so the placement would be unrecorded" % member)
    build = fields.get("build", "").strip() or NO_VALUE
    if build != NO_VALUE and not SLUG.fullmatch(build):
        raise PlacementRefused("build %r is no build slug" % build)
    playbook = fields.get("playbook", "").strip() or NO_VALUE
    if playbook != NO_VALUE and (playbook.startswith(("/", "\\")) or ":" in playbook or ".." in playbook.split("/")):
        raise PlacementRefused("playbook %r is no repo-relative path" % playbook)
    observations = fields.get("observations", "").strip()
    count = 0 if observations in ("", NO_VALUE) else len([o for o in observations.split(";") if o.strip()])
    try:
        named = parse_placement_scenarios(fields.get("scenarios"))
        facts = parse_placement_facts(fields.get("facts"))
    except ValueError as e:
        raise PlacementRefused(str(e)) from None
    block = {"placed-utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
             "disposition": member, "build": build, "breakpoint": fields.get("breakpoint", "").strip() or NO_VALUE,
             "playbook": playbook,
             "reason": render_capped_value(reason) or "-",
             "evidence": render_capped_value(fields.get("evidence", "").strip() or NO_VALUE) or NO_VALUE,
             "observations": str(count), "placer": placer, "scenarios": "+".join(named) or NO_VALUE,
             "facts": render_placement_facts(facts), "check": "pending", "reenters": reenters or NO_VALUE}
    if before is not None:
        before()
    store.mkdir(parents=True, exist_ok=True)
    path = store / ("%s.placement" % key)
    write_placement_blocks(path, parse_placement_blocks(path) + [block])
    return block


def check_scout_return(root, path):
    """The return at `path` held to the orientation scout's typed channel before `place` reads a key
    (TOOL-dBoundRoles-12 S2): the roles kit's `handoff.py check-return-file --role gov-orienter`, found by
    `resolve_kit_dir` and run as a subprocess in `root`, since a kit imports no sibling kit. PlacementRefused
    whose line is one `placement: refused — return — <line>` per line the verb prints on its exit 1, or one
    naming the exit and the verb's first stderr line on any other exit but 0; LookupError naming the three
    places looked where the roles kit does not resolve, so no return is read unchecked. -> the JSON object the
    verb graded, which it prints for a JSON return, or None for `key: value` lines, where it prints nothing
    (TOOL-dBoundRoles-89 S4); PlacementRefused where what it printed is no JSON object."""
    handoff = resolve_kit_dir("roles", "handoff.py", KIT) / "handoff.py"
    try:
        p = subprocess.run([sys.executable, str(handoff), "check-return-file", "--role", SCOUT_ROLE, "--file",
                            str(pathlib.Path(path).absolute()), "--object"], cwd=str(root), capture_output=True,
                           text=True, encoding="utf-8", errors="replace",
                           env=read_clean_env(PYTHONIOENCODING="utf-8"), timeout=VERB_BOUND)
        rc, out, err = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        rc, out, err = None, "", "it did not answer within %ds" % VERB_BOUND
    if rc == 0:
        if not out.strip():
            return None
        try:
            graded = json.loads(out)
        except ValueError:
            graded = None
        if not isinstance(graded, dict):
            why = "check-return-file --object printed no JSON object: %s" % out.strip().split("\n")[0][:80]
            raise PlacementRefused(why, line="%s: refused — return — %s" % (SAY, why))
        return graded
    lines = [ln.strip() for ln in out.splitlines() if ln.strip()] if rc == 1 else []
    if not lines:
        lines = ["check-return-file exited %s: %s" % (rc, next((ln.strip() for ln in err.splitlines() if ln.strip()),
                                                               "it printed nothing on stderr"))]
    raise PlacementRefused("the return is refused", line="\n".join("%s: refused — return — %s" % (SAY, ln)
                                                                   for ln in lines))


def check_agent_return(root, path, agent_id):
    """The return at `path` bound to the agent `agent_id` that wrote it (TOOL-dBoundRoles-43 S43, §8 F15): the
    roles kit's `handoff.py agent-return --agent <id>`, found by `resolve_kit_dir` and run as a subprocess in
    `root`, prints the agent's `.meta.json` type and its last assistant text, and the file must equal that text,
    CRLF folded and the edge newlines cut, from an agent typed `SCOUT_ROLE`. PlacementRefused naming the byte
    mismatch, the type, or the verb's exit and first stderr line; LookupError naming the roles kit and the
    places looked where it does not resolve, so `--agent` never binds a file it cannot read the agent for."""
    try:
        handoff = resolve_kit_dir("roles", "handoff.py", KIT) / "handoff.py"
    except LookupError as e:
        raise LookupError("--agent reads the agent's own return through the roles kit, and %s" % e) from None
    try:
        p = subprocess.run([sys.executable, str(handoff), "agent-return", "--agent", agent_id], cwd=str(root),
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env=read_clean_env(PYTHONIOENCODING="utf-8"), timeout=VERB_BOUND)
        rc, out, err = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        rc, out, err = None, "", "it did not answer within %ds" % VERB_BOUND
    got = None
    if rc == 0:
        try:
            got = json.loads(out)
        except ValueError:
            got = None
    if not isinstance(got, dict):
        raise PlacementRefused("--agent %s: agent-return exited %s: %s" % (agent_id, rc, next(
            (ln.strip() for ln in err.splitlines() if ln.strip()), "it printed no JSON object")))
    if got.get("type") != SCOUT_ROLE:
        raise PlacementRefused("--agent %s is typed %s, not %s, so its text is no orientation return"
                               % (agent_id, got.get("type") or "unknown", SCOUT_ROLE))
    try:
        text = pathlib.Path(path).read_bytes().decode("utf-8-sig")
    except (OSError, UnicodeDecodeError) as e:
        raise PlacementRefused("the return %s cannot be read: %s" % (path, e)) from None

    def derive_lf_text(s):
        return str(s or "").replace("\r\n", "\n").strip("\n")
    if derive_lf_text(text) != derive_lf_text(got.get("text")):
        raise PlacementRefused("the return %s differs byte for byte from agent %s's last text, so it is no placement "
                               "that agent wrote" % (path, agent_id))


def check_refused_return(path, said):
    """PlacementRefused where the return's fields `said` carry the outcome `refused` (TOOL-dBoundRoles-92 S18),
    by a text of its own naming its rule, its actor and `route-refusal` over the return at `path`."""
    if said.get("outcome") == REFUSED_OUTCOME:
        rule, actor = (" ".join(str(said.get(k) or NO_VALUE).split()) for k in ("rule", "actor"))
        why = RETURN_REFUSED % (rule, actor, path)
        raise PlacementRefused(why, line="%s: refused — return — %s" % (SAY, why))


def read_scout_return(path, graded=None):
    """`{key: value}` of the scout's return, its keys among `RETURN_KEYS`: the JSON object `graded`,
    `check_scout_return`'s answer (TOOL-dBoundRoles-89 S4), or, where it is None, the `key: value` lines of the
    file at `path`. The typed channel's two fields, `TYPED_RETURN_KEYS`, are admitted once each and left out of
    the result, `outcome` only where it reads `placed` (TOOL-dBoundRoles-12 §8 F5), and the rows of
    `RETURN_ROW_FIELDS`, in either shape, are passed over. PlacementRefused by
    `check_refused_return` for a refusal, in either shape, before any key is compared; for another
    `outcome` or a key outside them; for a JSON value that is no string on one line; and for an unreadable file,
    a line that is no `key: value` or a key given twice."""
    if graded is not None:
        check_refused_return(path, graded)
        why = OUTCOME_REFUSED % (graded["outcome"], PLACED_OUTCOME) \
            if graded.get("outcome", PLACED_OUTCOME) != PLACED_OUTCOME else None
        for key, value in graded.items():
            if key in RETURN_ROW_FIELDS:
                continue
            if why is None and key not in RETURN_KEYS + TYPED_RETURN_KEYS:
                why = "the return's key %s is none of %s" % (key, " ".join(RETURN_KEYS + TYPED_RETURN_KEYS))
            if why is None and (not isinstance(value, str) or "\n" in value or "\r" in value):
                why = "the return's %s is not one line of text" % key
        if why is not None:
            raise PlacementRefused(why, line="%s: refused — return — %s" % (SAY, why))
        return {k: v.strip() for k, v in graded.items() if k in RETURN_KEYS}
    try:
        text = pathlib.Path(path).read_bytes().decode("utf-8-sig").replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError) as e:
        raise PlacementRefused("the return %s cannot be read: %s" % (path, e)) from None
    said = {}
    for line in text.split("\n"):
        key, sep, value = line.partition(":")
        if sep:
            said.setdefault(key.strip(), value.strip())
    check_refused_return(path, said)
    fields, typed, rows = {}, {}, False
    for n, line in enumerate(text.split("\n"), 1):
        if not line.strip():
            continue
        rows = line.rstrip() in RETURN_ROW_FIELDS.values() or rows and line.startswith("- ")
        if rows:   # a row section's heading, or a row under one
            continue
        key, sep, value = line.partition(":")
        key = key.strip()
        if not sep or key not in RETURN_KEYS + TYPED_RETURN_KEYS:
            raise PlacementRefused("the return's line %d is no key: value of %s"
                                   % (n, " ".join(RETURN_KEYS + TYPED_RETURN_KEYS)))
        held = typed if key in TYPED_RETURN_KEYS else fields
        if key in held:
            raise PlacementRefused("the return gives %s twice" % key)
        held[key] = value.strip()
    if typed.get("outcome", PLACED_OUTCOME) != PLACED_OUTCOME:
        raise PlacementRefused(OUTCOME_REFUSED % (typed["outcome"], PLACED_OUTCOME))
    return fields


def read_owner_record(path):
    """`(disposition, build, record id, reason)` of the owner's disposition record at `path`, which must name
    `OWNER_ITEM` with a member of the set as written. PlacementRefused otherwise."""
    br = read_build_records()
    p = pathlib.Path(path)
    try:
        text = p.read_bytes().decode("utf-8", "replace")
    except OSError as e:
        raise PlacementRefused("the owner's record %s cannot be read: %s" % (path, e)) from None
    rec = br.read_disposition(p.as_posix(), text)
    item, word = rec.get("Item", "").strip("`"), rec.get("Disposition", "").strip("`")
    if rec["malformed"] or item != OWNER_ITEM:
        raise PlacementRefused("%s is no well-formed disposition record naming %s" % (path, OWNER_ITEM))
    if word not in read_dispositions(KIT):
        raise PlacementRefused("the owner's record disposes %s, no member of the set" % word)
    return word, rec.get("build") or NO_VALUE, rec["id"], rec.get("Reason", "")


def read_placement_policy(root, *keys):
    """`{key: value}` of each policy key, read through the policy kit's `resolve` at the landed revision.
    PlacementRefused (exit 2) on a policy refusal; LookupError where the policy kit does not resolve."""
    policy, _guard = read_policy_kit()
    try:
        return {k: policy.resolve(k, str(root)).value for k in keys}
    except policy.Refusal as e:
        raise PlacementRefused("the policy does not resolve: %s" % e, 2) from None


def read_probe_verdict(store, key):
    """The `Verdict` of the request's entry-time probe record `<key>.probe.md`, or None where it holds none."""
    path = store / ("%s.probe.md" % key)
    if not path.is_file():
        return None
    field = read_build_records().FIELD
    for line in path.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n").split("\n"):
        m = field.match(line)
        if m and m.group(1) == "Verdict":
            return m.group(2).strip()
    return None


def run_observation_probes(root, store, key, subjects):
    """The evidence the probe program adds for `subjects`: the request's probe record where it carries a
    verdict, else one `probe.py trigger` per subject at `PLACE_ITEM`, a trigger already open answering exit 1.
    PlacementRefused (exit 2) where a trigger refuses."""
    verdict = read_probe_verdict(store, key)
    if verdict is not None:
        return ["requests/%s.probe.md %s" % (key, verdict)]
    for subject in subjects:
        p = subprocess.run([sys.executable, str(KIT / "probe.py"), "trigger", "--cause", "observation", "--asker",
                            PLACE_ITEM, "--subject", subject, "--request", key, "--at", PLACE_ITEM],
                           cwd=str(root), capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env=read_clean_env(PYTHONIOENCODING="utf-8"))
        if p.returncode not in (0, 1):
            raise PlacementRefused("the observation probe did not open: %s" % (p.stdout + p.stderr).strip()[-300:], 2)
    return []


def write_placement(args, root, store):
    """The `place` verb: one block written by the value of `placement`, or the owner item printed."""
    value = read_placement_policy(root, PLACEMENT_KEY, "probe.observations")
    mode, observe = value[PLACEMENT_KEY], value["probe.observations"]
    if args.agent and not args.ret:
        raise PlacementRefused("--agent binds a --return file to the agent that wrote it, and no --return is given", 2)
    if args.ret and args.agent:
        check_agent_return(root, args.ret, args.agent)
    fields = read_scout_return(args.ret, check_scout_return(root, args.ret)) if args.ret else {}
    if mode == "owner-places" and not args.owner:
        for k in RETURN_KEYS:
            if k in fields:
                print("%s: evidence — %s: %s" % (SAY, k, render_capped_value(fields[k])))
        print("%s: owner item — %s" % (SAY, args.request))
        return 0
    if (mode == "owner-places") != bool(args.owner) or (mode == "declared-checked") != bool(args.declared):
        raise PlacementRefused("placement is %s, which takes %s" % (mode, {
            "agent-places": "--return and neither --declared nor --owner",
            "declared-checked": "--declared <word> [<build>]",
            "owner-places": "--owner <record>"}.get(mode, "no verb this tool reads")), 2)
    if mode == "agent-places":
        if not args.ret:
            raise PlacementRefused("placement is agent-places, which takes --return <file>", 2)
        placer = "agent"
    elif mode == "declared-checked":
        if len(args.declared) > 2:
            raise PlacementRefused("--declared takes a word and at most one build", 2)
        fields = dict(fields, disposition=args.declared[0],
                      build=args.declared[1] if len(args.declared) == 2 else NO_VALUE,
                      reason=fields.get("reason") or "the request declares %s" % args.declared[0])
        placer = "declared"
    else:
        word, build, rid, _reason = read_owner_record(args.owner)
        fields = dict(fields, disposition=word, build=build, reason="the owner's disposition record %s" % rid,
                      evidence="; ".join(x for x in (rid, fields.get("evidence")) if x))
        placer = "owner"
    subjects = [o.strip() for o in fields.get("observations", "").split(";") if o.strip() and o.strip() != NO_VALUE]
    if subjects and observe == "verify-before-place":
        more = run_observation_probes(root, store, args.request, subjects)
        if more:
            fields["evidence"] = "; ".join(x for x in [fields.get("evidence", "")] + more if x and x != NO_VALUE)
    cause = None if placer == "owner" else derive_request_draw_cause(store, args.request)
    draw = functools.partial(run_request_draw_verb, root, args.request, cause) if cause else None
    block = add_placement(store, args.request, fields, placer, args.reenters, draw)
    print("%s: placed — %s %s · %s · placer %s · check pending" % (
        SAY, block["disposition"], block["build"], args.request, placer))
    return 0


def check_late_answer(record, root):
    """`(build, item, record id)` of the owner's late answer at `record` (TOOL-dFurnishedOrders-16 S9): a record
    `read_owner_record` admits disposing `amend`, its `Reason` opening `<unit id>#<F-id>`, whose fork the unattended
    driver's `--fork-state` answers `agent`, decided at raise. PlacementRefused naming the cause for any other record
    or state, exit 2 where the driver answered no state; LookupError where the driver or a bash does not resolve."""
    word, build, rid, reason = read_owner_record(record)
    if word != "amend":
        raise PlacementRefused("the owner's record %s disposes %s, and a late answer is an amend" % (rid, word))
    head = (reason.split() or [""])[0].strip("`").rstrip(".,;:").strip("`")
    try:
        item = check_reenters_item(head)
    except ValueError as e:
        raise PlacementRefused("the owner's record %s re-enters nothing, its Reason not opening with its fork: %s" % (
            rid, e)) from None
    try:
        rc, lines, err = run_unattended_verb(root, VERB_BOUND, "--fork-state", build, item)
    except subprocess.TimeoutExpired:
        raise PlacementRefused("--fork-state %s %s did not answer within %d s" % (build, item, VERB_BOUND), 2) from None
    state = lines[-1] if lines else ""
    if rc != 0 or state not in ("agent", "owner", "open", "absent"):
        raise PlacementRefused("--fork-state %s %s answered no state: %s" % (build, item, state or err or "exit %d" % rc), 2)
    if state != "agent":
        raise PlacementRefused("%s re-enters nothing, its fork reading %s: %s" % (item, state, {
            "absent": "no spec of build %s holds that F-item under per-item reading" % build,
            "open": "it was not decided at raise, so the owner's mark in its F-item releases it",
            "owner": "the owner already decided it"}[state]))
    return build, item, rid


def write_late_placement(record, root, store):
    """`place --late` (TOOL-dFurnishedOrders-16 S8): one amend block re-entering the fork the owner's late answer names,
    after one `route-back` lap drawn on its unit; exit 3 and no block where that budget is spent."""
    build, item, rid = check_late_answer(record, root)
    key = derive_request_content_key(read_request_text(record))

    def run_late_draw():
        from budget import ENDING_KEY, record_draw   # it imports this module's fixtures, so here and only for the draw
        try:
            answer, said = record_draw(build, "route-back", item.split("#")[0], root)
        except ValueError as e:
            raise PlacementRefused("the draw on %s drew nothing, so no block is written: %s" % (build, e), 2) from None
        if answer != "drawn":
            raise PlacementRefused("the rework budget is spent, %s, so %s ends the build and no block is written" % (
                said, ENDING_KEY), 3)
        print(said)

    block = add_placement(store, key, {"disposition": "amend", "build": build, "evidence": rid, "reason":
                                       "the owner's late answer to %s, disposition record %s" % (item, rid)},
                          "owner", item, run_late_draw)
    print("%s: placed — %s %s · %s · placer owner · check pending" % (SAY, block["disposition"], build, key))
    return 0


def derive_request_draw_cause(store, key):
    """The cause a placement of request `key` draws on its pre-claim budget (TOOL-dPlacedRequest-14 S4, S5), or
    None for its first: `research` where the request's probe record exists and the newest block's evidence does
    not cite it, else `route-back` where any block's check reads refused, else None."""
    blocks = parse_placement_blocks(store / ("%s.placement" % key))
    if not blocks:
        return None
    if (store / ("%s.probe.md" % key)).is_file() and "requests/%s.probe.md" % key not in blocks[-1].get("evidence", ""):
        return "research"
    return "route-back" if any(b.get("check", "").startswith("refused") for b in blocks) else None


def run_request_draw_verb(root, key, cause):
    """One draw on request `key`'s pre-claim budget at `PLACE_ITEM`: the unattended driver's `--request-draw`
    run at `root` as a process, its lines printed. -> None on a draw. PlacementRefused, exit 3 with the
    exhausted line, on a spent budget, and exit 2 where nothing was drawn; LookupError where the driver or a
    bash to run it does not resolve."""
    try:
        rc, lines, err = run_unattended_verb(root, DRAW_BOUND, "--request-draw", key, "--cause", cause,
                                             "--item", PLACE_ITEM)
    except subprocess.TimeoutExpired:
        why = "the draw on %s did not return within %d s, so nothing was drawn and no block is written" % (
            key, DRAW_BOUND)
        raise PlacementRefused(why, 2, "%s: pre-claim draw not recorded — %s" % (SAY, why)) from None
    if rc == 3:
        spent = next((ln.split(" · ", 1)[1] for ln in lines if ln.startswith("exhausted · ")), "unread")
        raise PlacementRefused("pre-claim budget exhausted", 3,
                               "%s: pre-claim budget exhausted — %s · %s" % (SAY, key, spent))
    for line in lines:
        print(line)
    if rc != 0:
        why = "the draw on %s drew nothing, so no block is written: %s" % (
            key, lines[-1] if lines else (err or "exit %d" % rc))
        raise PlacementRefused(why, 2, "%s: pre-claim draw not recorded — %s" % (SAY, why))


def run_unattended_verb(root, bound, *argv, driver=None, env=None):
    """The unattended driver run at `root` as a process for `argv` within `bound` seconds: `(exit, its
    non-blank stdout lines, the tail of its stderr)`. `driver` is this tree's driver where None, else the
    script a fixture stands in; `env`, where given, the variables set over this process's environment.
    LookupError where the driver or a bash to run it does not resolve; subprocess.TimeoutExpired where the
    bound fires."""
    driver = driver or resolve_kit_dir("unattended", "unattended.sh", KIT) / "unattended.sh"
    bash = resolve_bash(driver)
    if bash is None:
        raise LookupError("no bash can run %s" % pathlib.Path(driver).as_posix())
    p = subprocess.run([bash, pathlib.Path(driver).as_posix(), *argv], cwd=str(root), capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=read_clean_env(**(env or {})), timeout=bound)
    return p.returncode, [ln.rstrip("\r") for ln in p.stdout.splitlines() if ln.strip()], p.stderr.strip()[-300:]


# ------------------------------------------------------------------------------------------ the facts
def derive_build_status(root, build):
    """The status of `build` by the memory-tree kit's `derive_status` over its README and its specs' headers,
    or None where the build has no README. PlacementRefused where the README or a header does not read."""
    read_memory_tree("gen_build_index.py")
    import gen_build_index
    from loop_transition import read_build_specs
    readme = pathlib.Path(root, resolve_memory_root(root), "builds", build, "README.md")
    if not readme.is_file():
        return None
    try:
        fm = gen_build_index.parse_front_matter(str(readme), build)
        units = [{"status": s} for _uid, s in read_build_specs(build, root) if s]
        return gen_build_index.derive_status(units, fm, readme.as_posix())
    except (gen_build_index.Problem, ValueError, OSError) as e:
        raise PlacementRefused("the build %s's status does not read: %s" % (build, e)) from None


def read_terminal_statuses():
    """The memory-tree kit's TERMINAL statuses."""
    read_memory_tree("tree_lib.py")
    from tree_lib import TERMINAL
    return TERMINAL


def read_build_lease(root, build):
    """None where the build lease of `build` is free, or held under this node's fleet tag by this session, as
    the unattended driver's `--lease status build <build>` prints it (TOOL-dPlacedRequest-34 S22), else the
    fact that fails: `read_lease_class` with its two admitting classes read as one."""
    cls = read_lease_class(root, build)
    return None if cls in ("free", "mine") else cls


def read_lease_class(root, build, session=None):
    """`free` where the build lease of `build` is free, `mine` where it is held under this node's fleet tag by
    this session, as the unattended driver's `--lease status build <build>` prints it (TOOL-dPlacedRequest-34
    S22), else the fact that fails (TOOL-dTotalRecall-2 S6). An unreadable lease is a fact, never a pass; a
    session the harness exposes none of holds no lease. `session`, where given, is compared in place of
    `CLAUDE_CODE_SESSION_ID`: the record door's node writer passes its build run's session
    (TOOL-dWellOiledMachine-32 S12)."""
    import shlex
    from breakpoints import ONE_STREAM, run_sourced   # it runs the driver, so here and only for the facts that read a lease
    try:
        rc, out = run_sourced(root, ONE_STREAM + '( load_driver_conf && main --lease status build %s ); rc=$?; '
                                    't=$(resolve_fleet_tag 2>/dev/null) || t=-; printf "fleet-tag\\t%%s\\n" "$t"; exit $rc'
                                    % shlex.quote(build))
    except (LookupError, OSError, subprocess.TimeoutExpired) as e:
        return "the build lease of %s could not be read: %s" % (build, e)
    lines = [ln.rstrip("\r") for ln in out.splitlines()]
    mine = next((ln.split("\t", 1)[1] for ln in lines if ln.startswith("fleet-tag\t")), "-")
    if rc != 0:
        return "the build lease of %s could not be read: %s" % (build, next(
            (ln for ln in reversed(lines) if ln and not ln.startswith("fleet-tag\t")), "exit %d" % rc))
    if any(ln.startswith(("lease — off · ", "lease — none · ")) for ln in lines):
        return "free"
    row = next((ln.split("\t") for ln in lines if ln.startswith("%s/build\t" % build) and ln.count("\t") == 5), None)
    if row is None:
        return "the build lease of %s could not be read: --lease status printed no row" % build
    _tail, tag, sess, _status, verdict, _epoch = row
    if verdict in FREE_VERDICTS:
        return "free"
    me = (session if session is not None else os.environ.get("CLAUDE_CODE_SESSION_ID")) or "absent"
    if verdict in ("live", "held") and tag == mine and mine != "-" and sess == me and me != "absent":
        return "mine"
    return "the build lease of %s reads %s, held by %s session %s" % (build, verdict, tag, sess)


def read_held_prompt(root, build, key):
    """True where a prompt record of `build` holds a `## The prompt` whose words key to `key`."""
    folder = pathlib.Path(root, resolve_memory_root(root), "builds", build, "prompts")
    for rec in sorted(folder.glob("*.md")) if folder.is_dir() else []:
        lines, on, said = rec.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n").split("\n"), False, []
        for line in lines:
            if line.startswith("## "):
                on = line.rstrip() == "## The prompt"
                continue
            if on:
                said.append(line)
        try:
            if said and derive_request_content_key("\n".join(said)) == key:
                return True
        except ValueError:
            continue
    return False


def check_ask_filed(root, build, evidence):
    """None where an id `evidence` names is an ask row the index generator prints for `build`, else the fact."""
    ids = set(re.findall(r"\b%s\b" % read_build_records().ID.pattern, evidence))
    gen = pathlib.Path(read_memory_tree("gen_build_index.py")) / "gen_build_index.py"
    p = subprocess.run([sys.executable, str(gen), "--asks", "--build", build], cwd=str(root), capture_output=True,
                       text=True, encoding="utf-8", errors="replace", env=read_clean_env(PYTHONIOENCODING="utf-8"))
    if p.returncode != 0:
        return "the asks of %s could not be read: %s" % (build, (p.stdout + p.stderr).strip()[-200:])
    filed = {ln.split("|")[1].strip() for ln in p.stdout.splitlines() if ln.startswith("| ") and ln.count("|") > 2}
    if not ids & filed:
        return "no ask of %s the evidence names is filed" % build
    return None


def read_session_route(common):
    """The units this session's orientation card routes, `- unit:` lines of its `## route` sections; [] with
    no session, no card or no route."""
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    card = pathlib.Path(common, "orientation", "%s.md" % sid)
    if not sid or sid == "absent" or not card.is_file():
        return []
    on, units = False, []
    for line in card.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n").split("\n"):
        if line.startswith("## "):
            on = line.rstrip() == "## route"
        elif on and line.startswith("- unit:"):
            units.append(line[len("- unit:"):].strip())
    return units


def check_playbook_record(root, path):
    """None where `path` names a `record-kind.playbook` record at HEAD, as the unattended kit's playbook leg answers
    under `--resolve` (TOOL-dIndexedDesign-10 S4), else the leg's own reason line; the fact where the block names no
    path, and where no unattended kit resolves beside this one."""
    if path == NO_VALUE:
        return "names no playbook"
    try:
        leg = resolve_kit_dir("unattended", PLAYBOOK_LEG, KIT) / PLAYBOOK_LEG
    except LookupError:
        return "no unattended kit, so no playbook record can resolve"
    try:
        rc, lines, err = run_unattended_verb(root, VERB_BOUND, "--resolve", path, "--at", "HEAD", driver=leg)
    except subprocess.TimeoutExpired:
        return "the playbook resolver passed its bound of %d seconds" % VERB_BOUND
    if rc == 0 and lines == ["playbook: %s" % path]:   # a leg older than `--resolve` grades the tree and exits 0
        return None
    return lines[-1] if rc and lines else err or "the playbook resolver exited %d and named no playbook" % rc


def check_disposition_fact(root, common, store, key, block):
    """None where the facts `block`'s disposition rests on hold, read from their sources now, else the fact."""
    word, build = block.get("disposition", ""), block.get("build", NO_VALUE)
    if word in ("continue", "amend", "patch"):
        if build == NO_VALUE:
            return "names no build"
        status = derive_build_status(root, build)
        if status is None:
            return "the build %s does not exist" % build
        terminal = status in read_terminal_statuses()
        if word == "patch":
            return None if terminal or test_landing_intake(root, key) else (
                "the build %s is %s, not terminal, so there is nothing to patch" % (build, status))
        if terminal:
            return "the build %s is %s, not live" % (build, status)
        return read_build_lease(root, build)
    if word == "new":
        if (store / ("%s.md" % key)).is_file() or (build != NO_VALUE and read_held_prompt(root, build, key)):
            return None
        return "the request's words are held neither as requests/%s.md nor as a prompt record of %s" % (key, build)
    if word == "repeat":
        return check_playbook_record(root, block.get("playbook", NO_VALUE))
    if word == "unit":
        return "build.unit-holders is not landed, so the build's driver alone drives its units"
    if word == "breakpoint":
        return check_breakpoint(root, key, block)
    if word == "ask":
        return "names no build" if build == NO_VALUE else check_ask_filed(root, build, block.get("evidence", ""))
    if word == "none":
        units = read_session_route(common)
        return "the session's card routes %s, a tracked write" % " ".join(units) if units else None
    return "%s is no disposition this check reads" % word


def read_intake_answer(root, key):
    """`(exit, its last line, the tail of its stderr)` of the runtime kit's `intake.py ratifies <key>`, found by
    `resolve_kit_dir` and run in `root`. LookupError where the runtime kit does not resolve; subprocess.TimeoutExpired
    past `INTAKE_BOUND`."""
    script = resolve_kit_dir("runtime", "intake.py", KIT) / "intake.py"
    p = subprocess.run([sys.executable, str(script), "ratifies", key], cwd=str(root), stdin=subprocess.DEVNULL,
                       capture_output=True, encoding="utf-8", errors="replace", timeout=INTAKE_BOUND)
    return p.returncode, (p.stdout.replace("\r", "").strip().splitlines() or [""])[-1], p.stderr.strip()[-200:]


def test_landing_intake(root, key):
    """Whether request `key` is a landing's own: the runtime kit answers `ratifies · landing` for it, that whole line and
    exit 0 (DEPL-dShippedRelease-69 S9). A kit that is absent, fails or says anything else is no, so the caller's own
    requirement stands."""
    try:
        return read_intake_answer(root, key)[:2] == (0, LANDING_INTAKE % key)
    except (LookupError, OSError, subprocess.TimeoutExpired):
        return False


def check_intake_fact(root, key, word):
    """None where request `key`'s intake ratifies it, holds no receipt, or `word` is one of
    `UNRATIFIED_DISPOSITIONS`, else the fact `intake <origins> does not ratify` (TOOL-dWellOiledMachine-27 S4), read
    by `read_intake_answer`; an unread answer is a fact, never a pass. LookupError where the runtime kit does not
    resolve."""
    if word in UNRATIFIED_DISPOSITIONS:
        return None
    try:
        rc, line, err = read_intake_answer(root, key)
    except subprocess.TimeoutExpired:
        return "the intake of %s was not read within %d s" % (key, INTAKE_BOUND)
    said = line.rpartition(" · does not ratify · ")
    if rc == 0 or (rc == 1 and line.endswith("%s · none" % key)):
        return None
    if rc == 1 and said[1]:
        return "intake %s does not ratify" % said[2]
    return "the intake of %s was not read: %s" % (key, line or err or "exit %d" % rc)


def check_breakpoint(root, key, block):
    """None where a `breakpoint` block's facts hold, read from their sources now (TOOL-dPlacedRequest-5 S2,
    S3), else the fact: its `breakpoint:` name one `derive_placed_position` reads, its build live as
    `continue` reads one, an `item <tag>` among the build's composed rows, and the request this session's
    own, the driver's `--request-consent <key>` answering 0; a 1 is `relayed`, and an unread answer a fact,
    never a pass. LookupError where the driver or a bash to run it does not resolve."""
    from breakpoints import PLACED_TAG, derive_placed_position, read_build_item_rows
    name, build = block.get("breakpoint", NO_VALUE), block.get("build", NO_VALUE)
    if name == NO_VALUE:
        return "names no breakpoint: a breakpoint block carries breakpoint: <name>, a review or item <tag>"
    try:
        position = derive_placed_position(name)[1]
    except ValueError as e:
        return str(e)
    if build == NO_VALUE:
        return "names no build"
    status = derive_build_status(root, build)
    if status is None:
        return "the build %s does not exist" % build
    if status in read_terminal_statuses():
        return "the build %s is %s, not live" % (build, status)
    if name.startswith(PLACED_TAG):
        try:
            tags = [r.get("tag") for r in read_build_item_rows(build, root)]
        except ValueError as e:
            return "the composed rows at %s's pin do not read: %s" % (build, e)
        if position not in tags:
            return "the item %s is not declared by the composed rows at %s's pin" % (position, build)
    try:
        rc, lines, err = run_unattended_verb(root, VERB_BOUND, "--request-consent", key)
    except subprocess.TimeoutExpired:
        return "the consent of %s could not be read within %d s" % (key, VERB_BOUND)
    if rc == 0:
        return None
    said = " / ".join(lines) or err or "exit %d" % rc
    return ("relayed: %s" % said) if rc == 1 else "the consent of %s could not be read: %s" % (key, said)


def read_owner_release(root, build):
    """`(stem, word)` of the owner's newest disposition record of `build` naming `PLACE_ITEM`, or None; a
    placed breakpoint's declaration, which names that item too, is no release."""
    if build == NO_VALUE:
        return None
    from adapt import read_disposition_release
    from breakpoints import read_placed_breakpoints
    try:
        placed = {b["id"] for b in read_placed_breakpoints(build, root)}
    except ValueError as e:
        raise PlacementRefused(str(e)) from None
    return read_disposition_release(root, build, PLACE_ITEM, placed)


def derive_entry_fact(disposition):
    """The `entry` fact `disposition` derives by shared interface I20, `ENTRY_FACTS`; None for a disposition
    that selects no scenario."""
    return ENTRY_FACTS.get(disposition)


def derive_placed_scenarios(facts, rows, default):
    """`(tags, defaulted)`: the scenario kit's `derive_admitted_scenarios` over `facts` and the composed
    `rows`, and whether no row admitted the request, so the default's tag alone is the selection. ValueError
    where `default` names no composed scenario."""
    from scenario import check_default, derive_admitted_scenarios
    fallback = check_default(default, rows)
    probe = "%s(default)" % NO_VALUE   # a row with no predicate, so it is answered only where none admits
    tags = derive_admitted_scenarios(facts, rows + [{"tag": "scenario.%s" % probe}], probe)
    return ([fallback], True) if tags == ["scenario.%s" % probe] else (tags, False)


def check_placement_scenarios(root, block):
    """`(failed facts, scenarios value, facts value, notes)` of `block`'s scenarios re-evaluated: the
    selection's `scenarios:` and the evaluated `facts:` value, both None where nothing was selected, and the
    lines `check` prints before its verdict. PlacementRefused where the composition or the default is
    refused; LookupError where the policy kit does not resolve."""
    from scenario import DEFAULT_KEY, read_scenario_policy, read_scenario_rows
    named = parse_placement_scenarios(block.get("scenarios"))
    entry = derive_entry_fact(block.get("disposition"))
    if entry is None:
        return (["scenario-not-placed %s" % "+".join(named)] if named else []), None, None, []
    facts = parse_placement_facts(block.get("facts"))
    failed = ["entry-mismatch %s %s" % (facts["entry"], entry)] if facts.get("entry", entry) != entry else []
    facts["entry"] = entry
    evaluated = render_placement_facts(facts)
    notes = ["%s: facts — %s" % (SAY, evaluated)]
    try:
        rows = read_scenario_rows(root)
        if rows is None:
            return failed, None, evaluated, notes + [
                "%s: scenario · unread · the scenario composition at HEAD answers unarmed" % SAY]
        want, defaulted = derive_placed_scenarios(facts, rows, read_scenario_policy(root, DEFAULT_KEY, "HEAD"))
    except ValueError as e:
        raise PlacementRefused(str(e)) from None
    failed += ["scenario-predicate %s" % t for t in named if t not in want]
    if not (defaulted and not named):
        failed += ["scenario-missing %s" % t for t in want if t not in named]
    if [t for t in named if t in want] != [t for t in want if t in named]:
        failed.append("scenario-order")
    return failed, "+".join(want) + (DEFAULT_MARK if defaulted else ""), evaluated, notes


def read_red_claim(root, key, block):
    """`(line, fact)` of the claim of the one build that patches the red `block` places, every claim fetched first: the line
    `read_filed_patch` answers where it is of this request, or the fact that the claims do not read; both None for any other
    placement, for a claim nobody made, and where no unattended kit is here to hold one."""
    from claim import derive_red_patch, read_filed_patch   # it imports this module's fixtures, so here
    from deploy_items import READ_KEPT_CLAIMS_SH, run_queue_driver
    slug = derive_red_patch(root, key, block.get("disposition"), block.get("build", NO_VALUE))
    if slug is None:
        return None, None
    try:
        rc, said = run_queue_driver(root, READ_KEPT_CLAIMS_SH)
    except LookupError:
        return None, None
    except ValueError as e:
        rc, said = 2, [str(e)]
    return (read_filed_patch(root, key, slug), None) if rc == 0 else (None, "the claims were not read, so whether %s is filed is "
                                                                      "unknown: %s" % (slug, said[-1]))


def check_placement(root, common, store, key):
    """The `check` verb over request `key`'s newest block. -> `(exit, lines)`, the verdict written into the
    block's `check:` line first, and its `scenarios:` and `facts:` rewritten on a pass or under `record`. A red's patch
    that is filed already is the one answer that writes nothing."""
    path = store / ("%s.placement" % key)
    blocks = parse_placement_blocks(path)
    if not blocks:
        return 1, ["%s: refused — no placement · %s" % (SAY, key)]
    block = blocks[-1]
    filed, unread = read_red_claim(root, key, block)
    if filed:
        return 0, [filed]
    value = read_placement_policy(root, CHECK_KEY, "probe.observations")
    fact = None
    if block.get("observations", "0") not in ("0", "") and value["probe.observations"] == "verify-before-place" \
            and read_probe_verdict(store, key) is None:
        fact = "observations-unverified: requests/%s.probe.md carries no verdict" % key
    fact = fact or unread or check_intake_fact(root, key, block.get("disposition", "")) \
        or check_disposition_fact(root, common, store, key, block)
    try:
        failed, chosen, evaluated, notes = check_placement_scenarios(root, block)
    except ValueError as e:   # a malformed line in a block written by hand
        raise PlacementRefused(str(e)) from None
    failed = ([fact] if fact else []) + failed
    word, build = block.get("disposition", "-"), block.get("build", NO_VALUE)
    recorded = value[CHECK_KEY] == "record"
    if not failed or recorded:
        block.update({k: v for k, v in (("scenarios", chosen), ("facts", evaluated)) if v is not None})
    if failed:
        block["check"] = "%s %s" % ("recorded" if recorded else "refused", " · ".join(failed))
        write_placement_blocks(path, blocks)
        return (0 if recorded else 1), notes + ["%s: %s — %s · %s" % (SAY, "recorded" if recorded else "refused",
                                                                         word, f) for f in failed]
    block["check"] = "pass"
    write_placement_blocks(path, blocks)
    row = next((r for r in STAND_INS if word in r["dispositions"]), None)
    answer = read_owner_release(root, build) if row else None
    if answer and answer[1] != word:   # the owner disposed otherwise: a rejection, back to placing
        block["check"] = "refused the owner disposed %s by %s" % (answer[1], answer[0])
        write_placement_blocks(path, blocks)
        return 1, notes + ["%s: refused — %s · the owner disposed %s by %s" % (SAY, word, answer[1], answer[0])]
    if row is None or answer:
        return 0, notes + ["%s: pass — %s %s%s" % (SAY, word, build,
                                                   " · released by %s" % answer[0] if answer else "")]
    lines = []
    claim = "refs/gov/claims/%s" % build
    held = build != NO_VALUE and subprocess.run(["git", "show-ref", "--verify", "--quiet", claim], cwd=str(root),
                                                env=read_clean_env()).returncode == 0
    if held:
        lines.append("%s: owner item — %s %s · claim %s" % (SAY, word, build, claim))
    lines.append("%s: held-owner — %s %s · %s enters %s, whose item %s is unbuilt (%s) · released by an owner "
                 "disposition record naming %s%s" % (SAY, word, build if build != NO_VALUE else key, word, row["route"],
                                                      row["item"], row["owner"], PLACE_ITEM,
                                                      "" if held else " · the owner item follows the claim"))
    return 0, notes + lines


def print_claim_lines(block):
    """The claim lines of `block`: `disposition`, `reenters` where it is not `none`, `build`, `playbook`,
    `reason`, `scenarios` and `facts`, the last two `none` for a block written before TOOL-dPlacedRequest-10.
    -> `(exit, lines)`: 1 and no line for a block whose `check:` is neither `pass` nor `recorded`."""
    if block is None or not (block.get("check") == "pass" or block.get("check", "").startswith("recorded")):
        return 1, []
    keys = ["disposition"] + (["reenters"] if block.get("reenters", NO_VALUE) != NO_VALUE else []) + [
        "build", "playbook", "reason", "scenarios", "facts"]
    return 0, ["%s: %s" % (k, block.get(k, NO_VALUE)) for k in keys]


def read_record_lines(root, key, block):
    """`record`'s lines: `print_claim_lines` of `block`, its `disposition`, `build`, `playbook` and `reason` read
    through the runtime kit's `ratify.py disposition --build <block's build> --request <key>`, found by
    `resolve_kit_dir` and run in `root` (TOOL-dWellOiledMachine-5 S5), the block's own where the runtime kit does
    not resolve; then `slug:`, the one slug the patch of a landing's red may be claimed under (DEPL-dShippedRelease-30 S7).
    -> `(exit, lines)`: 1 and one refusal line where that verb answers none or not within its bound."""
    from claim import derive_red_patch   # it imports this module's fixtures, so here
    rc, lines = print_claim_lines(block)
    if rc != 0:
        return rc, lines
    slug = derive_red_patch(root, key, block.get("disposition"), block.get("build", NO_VALUE))
    lines += ["slug: %s" % slug] if slug else []
    try:
        script = resolve_kit_dir("runtime", "ratify.py", KIT) / "ratify.py"
    except LookupError:
        return rc, lines
    try:
        p = subprocess.run([sys.executable, str(script), "disposition", "--build", block.get("build", NO_VALUE),
                            "--request", key], cwd=str(root), stdin=subprocess.DEVNULL, capture_output=True,
                           encoding="utf-8", errors="replace", timeout=INTAKE_BOUND, env=read_clean_env())
    except subprocess.TimeoutExpired:
        return 1, ["%s — refused · the disposition of %s was not read within %d s" % (SAY, key, INTAKE_BOUND)]
    read = dict(ln.split(": ", 1) for ln in p.stdout.replace("\r", "").splitlines() if ": " in ln)
    if p.returncode != 0 or not set(RATIFY_LINES) <= set(read):
        said = p.stdout.strip() or p.stderr.strip() or "exit %d" % p.returncode
        return 1, ["%s — refused · the disposition of %s was not read: %s" % (SAY, key, said[-200:])]
    return 0, [("%s: %s" % (k, read[k])) if k in RATIFY_LINES else line
               for line, k in ((ln, ln.split(": ", 1)[0]) for ln in lines)]


# ------------------------------------------------------------------------------------------ the breakpoint
def check_position_passed(root, build, position):
    """True where `build`'s newest transition record is in a step after the one item tag `position` sits in,
    by the gov steps' order; False with no transition, and for a state or an item no step row names."""
    from breakpoints import read_build_item_rows
    from loop_transition import read_transitions
    moves = read_transitions(build, root)
    if not moves:
        return False
    steps = read_steps(KIT)
    row = next((r for r in read_build_item_rows(build, root) if r.get("tag") == position), {})
    at = next((s["order"] for s in steps if s["tag"] == row.get("step")), None)
    now = next((s["order"] for s in steps if s["state"] == moves[0].get("to")), None)
    return at is not None and now is not None and now > at


def write_breakpoint_declaration(root, store, key, driver=None):
    """The `breakpoint` verb over request `key`'s newest block, which must be a passed `breakpoint` block
    (TOOL-dPlacedRequest-5 S4, S6). -> `(exit, lines)`: 1 and no record where the build's lease is held
    elsewhere, `live-holder`; else the owner's disposition record written under the build's lowest unit id,
    and, where the build is already past the position, `--trigger` run at once with cause `placement`
    through `driver`, this tree's driver where None, a refused trigger exit 1 with the record kept.
    PlacementRefused where the record factory or a read refuses."""
    from breakpoints import PLACED_REQUEST, derive_placed_position
    from loop_transition import read_build_specs
    block = read_placement(store / ("%s.placement" % key))
    if not block or block.get("disposition") != "breakpoint" or block.get("check") != "pass":
        return 1, ["%s: refused — breakpoint · %s holds no passed breakpoint placement: check it first" % (SAY, key)]
    build, name = block.get("build", NO_VALUE), block.get("breakpoint", NO_VALUE)
    held = read_build_lease(root, build)
    if held:
        return 1, ["%s: refused — breakpoint · live-holder · %s" % (SAY, held)]
    try:
        _relation, position, _cause = derive_placed_position(name)
        units = sorted((uid for uid, _status in read_build_specs(build, root)), key=lambda u: int(u.rsplit("-", 1)[1]))
        if not units:
            raise ValueError("the build %s has no unit spec, so no record can name its first unit" % build)
        past = check_position_passed(root, build, position)   # every read before the one write
        rel = read_build_records().write_disposition(str(root), build, units[0], PLACE_ITEM, "breakpoint", "prompt",
                                                     "%s%s%s" % (name, PLACED_REQUEST, key))
    except ValueError as e:
        raise PlacementRefused(str(e)) from None
    lines = ["%s: declared — breakpoint %s · %s · %s" % (SAY, name, build, rel)]
    if not past:
        return 0, lines
    subject = {"spec audit": "%s-specs" % build, "closing review": build}.get(name, position)
    try:
        rc, said, err = run_unattended_verb(root, VERB_BOUND, "--trigger", build, "--subject", subject, "--cause",
                                            "placement", driver=driver)
    except subprocess.TimeoutExpired:
        rc, said, err = 2, [], "no answer within %d s" % VERB_BOUND
    if rc != 0:
        return 1, lines + said + ["%s: trigger refused — %s · %s · the declaration kept for its position" % (
            SAY, build, said[-1] if said else err or "exit %d" % rc)]
    return 0, lines + said + ["%s: fired — --trigger %s --subject %s --cause placement" % (SAY, build, subject)]


# ------------------------------------------------------------------------------------------ the fixture
def write_scenario_composition(root, drop=()):
    """A scenario composition written into the fixture `root`, uncommitted: the kinds register and the
    namespaces table of the playbook kit this tree resolves, the scenario schema and gov's pack beside this
    file, each at its place under the tool root, the pack without the scenarios `drop` tags."""
    from loop_items import derive_definition_rel
    from scenario import PACK, render_scenario_row
    kit_rel = pathlib.PurePosixPath(derive_definition_rel()).parent
    playbook = resolve_kit_dir(PLAYBOOK_HOME, "kinds.toml", KIT)
    rows = tomllib.loads((KIT / PACK).read_text(encoding="utf-8")).get("scenario", [])
    files = {(kit_rel.parent / playbook.name / n).as_posix(): (playbook / n).read_text(encoding="utf-8")
             for n in ("kinds.toml", "namespaces.toml")}
    files[(kit_rel / "scenario-schema.toml").as_posix()] = (KIT / "scenario-schema.toml").read_text(encoding="utf-8")
    files[(kit_rel / PACK).as_posix()] = "\n".join(render_scenario_row(r) for r in rows if r.get("tag") not in drop)
    write_fixture_files(root, files)


def write_placement_fixture(top, policy="", driver=False, remote=False, scenarios=None):
    """A repository under `top` holding a live build and a closed one, the stub policy file `policy` and, with
    `driver`, the unattended driver's conf copied from this tree with `RUN_CLAIMS` on where `remote`, a bare
    remote beside it then; with `scenarios`, the tags gov's pack drops there, a scenario composition by
    `write_scenario_composition`, else none. -> the repository."""
    root = top / "repo"
    run_fixture_git(top, "init", "-q", "--template=", str(root))
    run_fixture_git(root, "symbolic-ref", "HEAD", "refs/heads/main")
    fm = "---\nslug: %s\nnode: a\nopened: 2026-11-01\nstreams: tooling\nroster: TOOL\nids: TOOL-%s-1\n---\n\n# %s\n"
    spec = "# TOOL-%s-1 — a unit\n\n**Status:** %s · rev-1 · 2026-11-01 · node a · Tier-2 · base 0123abcd\n"
    files = {".memory-tree.conf": 'MEMORY_ROOT=memory\nFAMILIES="tool:TOOL"\nBACKLOG_MODE=builds\n',
             ".governance/policy.toml": policy, "memory/project/stale-header-waiver.txt": "",
             "memory/builds/%s/BACKLOG.md" % FX_LIVE: "# %s — asks\n\n## Asks\n\n- TOOL-%s-9 · filed 2026-11-01 · an "
                                                      "ask filed against the live build\n" % (FX_LIVE, FX_LIVE),
             **dict(render_fixture_work_order(r) for r in FX_ORDER_ROLES)}
    for build, status in ((FX_LIVE, "INPROGRESS"), (FX_DONE, "CLOSED")):
        files["memory/builds/%s/README.md" % build] = fm % (build, build, build)
        files["memory/builds/%s/spec/2026-11-01-spec-TOOL-%s-1.md" % (build, build)] = spec % (build, status)
    if driver:
        src = next((d for d in (KIT, *KIT.parents) if (d / ".unattended.conf").is_file()), None)
        if src is None:
            raise LookupError("the driver plants copy .unattended.conf from this tree, which holds none")
        files[".unattended.conf"] = (src / ".unattended.conf").read_text(encoding="utf-8") + \
            '\nSPEC_TOKENS_CLI=""\nRUN_CLAIMS="%s"\n' % ("on" if remote else "off")
    write_fixture_files(root, files)
    if scenarios is not None:
        write_scenario_composition(root, scenarios)
    run_fixture_git(root, "add", "-A")
    run_fixture_git(root, "commit", "-q", "-m", "the placement fixture")
    if remote:
        run_fixture_git(top, "init", "-q", "--bare", "--template=", str(top / "origin.git"))
        run_fixture_git(root, "remote", "add", FIXTURE_REMOTE, str(top / "origin.git"))
        run_fixture_git(root, "push", "-q", FIXTURE_REMOTE, "main")
        run_fixture_git(root, "fetch", "-q", FIXTURE_REMOTE)
    return root


def render_fixture_work_order(role):
    """`(repo-relative path, text)` of the fixture's work order for `role`, its marker line naming `role` and
    `FX_TASK_SHA` in the grammar the roles kit's `MARKER_RE` reads, after its `**Serves:**` line as
    `handoff.py render` writes one (TOOL-dBoundRoles-12)."""
    rel = "orders/%s.md" % role
    marker = "<!-- gov:handoff role=%s build=%s unit=%s item=- path=%s role-sha=%s task-sha=%s -->" % (
        role, FX_LIVE, FX_UNIT, rel, "a" * 12, FX_TASK_SHA)
    return rel, "**Serves:** journal %s\n\n%s\n\n## Role\n\nthe role\n\n## Task\n\nplace the request\n" % (FX_UNIT, marker)  # census: kept cause-writer fixture: the work order its fixture plants


def render_fixture_return(fields, outcome=PLACED_OUTCOME, role=SCOUT_ROLE):
    """An orientation return's text (TOOL-dBoundRoles-12): `outcome: <outcome>` unless `outcome` is None, an
    `answers` line naming the fixture's work order of `role` unless `role` is None, then each of `fields` as a
    `key: value` line, in its order, and one row under `## Establishes` (TOOL-dFurnishedOrders-19)."""
    head = [("outcome", outcome)] if outcome is not None else []
    if role is not None:
        head.append(("answers", "%s task-sha=%s" % (render_fixture_work_order(role)[0], FX_TASK_SHA)))
    return "".join("%s: %s\n" % kv for kv in head + list(fields.items())) + "\n%s\n%s" % (
        RETURN_ROW_FIELDS["establishes"], "- %s\n" % FX_ROW)


def read_fixture_fields(text):
    """The JSON object holding what `render_fixture_return`'s `text` says: its `key: value` lines, and its one row as
    the `establishes` list."""
    return dict([ln.split(": ", 1) for ln in text.split("\n\n")[0].splitlines()], establishes=[FX_ROW])


def write_foreign_lease(root, build, fields=(), remote=FIXTURE_REMOTE):
    """A build lease of `build` held live by another node's fleet tag, pushed to the fixture's remote, `remote`
    naming it; `fields` are extra `(key, value)` pairs after the twelve, such as `witness`, which the position
    engine's dependency plants pass with their own remote (KICK-dKeptSession-7)."""
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    msg = "gov-claim %s/build\n\n" % build + "".join("%s: %s\n" % kv for kv in (
        ("slug", build), ("node", "z"), ("host", "elsewhere"), ("session", "s-other"), ("keepalive", "k-other"),
        ("status", "live"), ("lease-utc", now), ("beat-utc", now), ("epoch", "1"), ("kind", "build"),
        ("fleet-tag", "z"), ("renews", "yes")) + tuple(fields))
    write_fixture_gov_ref(root, "refs/gov/leases/%s/build" % build, msg, remote=remote)


def write_fixture_gov_ref(root, ref, msg, remote=FIXTURE_REMOTE, parent=None):
    """One commit over the empty tree, its message `msg`, pushed to `ref` on the fixture's remote, `remote`
    naming it, as the position engine's mail plants pass their own (KICK-dKeptSession-10): parentless, or
    with `parent`, where given, its one parent, so a plant lands a second message on a ref after the first
    (KICK-dKeptSession-53 S7). -> the commit's sha; the callers passing no `parent` ignore it."""
    tree = subprocess.run(["git", "mktree"], cwd=str(root), input="", capture_output=True, text=True, encoding="utf-8", check=True,
                          env=read_clean_env()).stdout.strip()
    sha = run_fixture_git(root, "commit-tree", tree, *(("-p", parent) if parent else ()), "-m", msg)
    run_fixture_git(root, "push", "-q", remote, "%s:%s" % (sha, ref))
    return sha


def read_fleet_row():
    """The first node row of the playbook kit's fleet registry, the one read a fixture's user and its node tag
    both come from. LookupError where the kit or a row naming a user does not resolve."""
    path = resolve_kit_dir(PLAYBOOK_HOME, "fleet.toml", KIT) / "fleet.toml"
    rows = tomllib.loads(path.read_text(encoding="utf-8")).get("node", [])
    if not rows or not isinstance(rows[0].get("user"), str) or not rows[0]["user"]:
        raise LookupError("%s holds no node row naming a user" % path.as_posix())
    return rows[0]


def read_fleet_user():
    """The user of `read_fleet_row`'s row, whom a pre-claim draw plant runs as, so the driver resolves a fleet
    tag for the request record it creates. LookupError as that read raises it."""
    return read_fleet_row()["user"]


def write_fixture_binding(root, env):
    """The session `env` names in CLAUDE_CODE_SESSION_ID bound in the clone at `root`, as a real session is
    before it runs the driver, so the record door reads a writer for it: `node` the tag of `read_fleet_row`'s
    row, which the driver stamps for `read_fleet_user`, and `owner` machine, whose text is never published.
    Written by the runtime kit's `session_binding.py set`, the record's one writer, run in `root` under `env`.
    LookupError where that kit does not resolve; CalledProcessError where the binder refuses."""
    binder = resolve_kit_dir("runtime", "session_binding.py", KIT) / "session_binding.py"
    for field, value in (("node", read_fleet_row()["tag"]), ("owner", "machine")):
        subprocess.run([sys.executable, str(binder), "set", env["CLAUDE_CODE_SESSION_ID"], field, value], cwd=str(root),
                       env=env, check=True, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       timeout=120)


def write_typed_request(root, store, text, typed=True):
    """The request `text` kept as the driver's `--request` keeps it, `<key>.md` in `store`, and, where
    `typed`, its `<key>.typed` line for `FX_SESSION` beside it, the session tab the kept copy's blob, so the
    fixture's session reads as having typed it here. The blob is hashed `--no-filters`, as the driver's
    writer and its consent read hash it (TOOL-dPlacedRequest-43 S23), so no node's config moves it.
    -> its content key."""
    key = derive_request_content_key(text)
    write_fixture_files(store, {"%s.md" % key: text})
    if typed:
        blob = run_fixture_git(root, "hash-object", "--no-filters", "--", str(store / ("%s.md" % key)))
        write_fixture_files(store, {"%s.typed" % key: "%s\t%s\n" % (FX_SESSION, blob)})
    return key


def write_audit_request_fixture(top, policy):
    """The repository `top/r` holding build `tRun` in designing, one Tier-2 unit, its run-state file and
    mandate, the unattended conf the loop witness kit's hold plant preflights and the policy file `policy`,
    pushed to a bare `top/o.git`; then the owner's prompt "audit the specs" kept as this session's own words,
    placed as a `breakpoint` `spec audit` on tRun, checked, declared, and the declaration committed and pushed,
    so the remote's main is a BASE holding it. -> `(repo, key, [(verb, exit, output)])`."""
    from loop_witness import HOLD_CONF
    repo, origin, unit = top / "r", top / "o.git", "TOOL-tRun-1"
    spec = "memory/builds/tRun/spec/2026-08-01-spec-%s.md" % unit
    run_fixture_git(top, "init", "-q", "-b", "main", "--template=", str(repo))
    write_fixture_files(repo, {
        ".unattended.conf": HOLD_CONF, ".memory-tree.conf": 'MEMORY_ROOT=memory\nFAMILIES="tool:TOOL"\n',
        ".governance/policy.toml": policy, "memory/project/stale-header-waiver.txt": "",
        "memory/builds/tRun/README.md": "---\nslug: tRun\nnode: a\nopened: 2026-08-01\nstreams: tooling\nroster: TOOL\n"
                                        "ids: %s\n---\n\n# tRun\n\n<!-- gen:build-index -->\n**Build status:** OPEN · "
                                        "1 unit(s)\n\n<!-- gen:build-units -->\n| Unit | Status | Rev | Last change |\n"
                                        "|---|---|---|---|\n| [%s — the unit](spec/2026-08-01-spec-%s.md) | INPROGRESS | "
                                        "rev-1 | 2026-08-01 |\n<!-- /gen:build-units -->\n<!-- /gen:build-index -->\n"
                                        % (unit, unit, unit),
        spec: "# %s — the unit\n\n**Status:** INPROGRESS · rev-1 · 2026-08-01 · node a · Tier-2 · base 0123abcd\n" % unit,
        "memory/builds/tRun/RUN.md": "# tRun — run state\n\n<!-- run:generated -->\n<!-- /run:generated -->\n\n"
                                     "## Mandate\n<!-- run:mandate -->\nThe owner authorizes build tRun to merge "
                                     "to main and to push.\n<!-- /run:mandate -->\n\n## Run facts\n\n## Parked\n",
        "memory/guides/BUILD-METHOD.md": "# build method (stub)\n\n## M1\n\nExistence is what the driver tests.\n",
        **dict([render_fixture_work_order(SCOUT_ROLE)])})
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-q", "-m", "base")
    run_fixture_git(repo, "commit", "-q", "--allow-empty", "-m", "move\n\nGov-Transition: planning -> designing · "
                    "build=tRun · item=item.plan.exit · sha=%s" % run_fixture_git(repo, "rev-parse", "HEAD")[:8])
    run_fixture_git(top, "init", "-q", "--bare", "--template=", str(origin))
    run_fixture_git(top, "--git-dir", str(origin), "symbolic-ref", "HEAD", "refs/heads/main")
    for where in (("-C", str(repo)), ("--git-dir", str(origin))):   # the driver commits in both
        run_fixture_git(top, *where, "config", "user.email", "fx@example.invalid")
        run_fixture_git(top, *where, "config", "user.name", "fx")
    run_fixture_git(repo, "remote", "add", FIXTURE_REMOTE, str(origin))
    run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
    run_fixture_git(repo, "fetch", "-q", FIXTURE_REMOTE)
    store = pathlib.Path(run_fixture_git(repo, "rev-parse", "--path-format=absolute", "--git-common-dir")) / "requests"
    key = write_typed_request(repo, store, "audit the specs\n")
    ret = top / "return.txt"
    ret.write_text(render_fixture_return({"disposition": "breakpoint", "build": "tRun", "breakpoint": "spec audit",
                                          "reason": "the owner asked for the specs to be audited before building"}),
                   encoding="utf-8", newline="\n")
    said = []
    for verb, argv in (("place", ("place", "--request", key, "--return", str(ret))),
                       ("check", ("check", "--request", key)), ("breakpoint", ("breakpoint", "--request", key))):
        said.append((verb,) + run_placement_command(repo, *argv, session=FX_SESSION))
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-q", "-m", "the owner's placed spec audit")
    run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")
    run_fixture_git(repo, "fetch", "-q", FIXTURE_REMOTE)
    return repo, key, said


def check_audit_request_plant(case, top, seen, bad):
    """`audit-request` and `audit-request-owed-only` (TOOL-dPlacedRequest-5 AC1) in a fixture under `top`,
    each observation appended to `seen` and each miss to `bad`."""
    from breakpoints import read_breakpoints
    policy = '[review]\nblocks = "owed-only"\n' if case == "audit-request-owed-only" else ""
    repo, key, said = write_audit_request_fixture(top, policy)
    for verb, rc, out in said:
        seen.append("%s exit %d" % (verb, rc))
        if rc != 0:
            bad.append("%s exited %d: %s" % (verb, rc, out[-300:]))
    if not list((repo / "memory" / "builds" / "tRun" / "build").glob("*-disposition-*.md")):
        bad.append("no disposition record was declared for %s" % key)
    env = {"GOV_DEFAULT_BRANCH": "main", "CLAUDE_CODE_SESSION_ID": FX_SESSION, "CLAUDE_PID": "999999999"}
    if case == "audit-request":
        base = run_fixture_git(repo, "rev-parse", "HEAD")
        run_fixture_git(repo, "checkout", "-q", "-b", "unit")
        run_fixture_git(repo, "commit", "-q", "--allow-empty", "-m", "unit work")
        run_fixture_git(repo, "update-ref", "refs/heads/main", "HEAD")   # a first preflight refuses a carried branch
        try:
            rc, lines, err = run_unattended_verb(repo, DRAW_BOUND, "--preflight", "tRun", "--keepalive-id", "k1", env=env)
        finally:
            run_fixture_git(repo, "update-ref", "refs/heads/main", base)
        line = next((ln for ln in lines if ln.startswith("unattended: spec-audit — ")), "none")
        seen.append("preflight exit %d · %s" % (rc, line))
        if rc != 0 or "placement" not in line or "owed" not in line or "not owed" in line:
            bad.append("the preflight exited %d, its spec-audit line %r: %s" % (rc, line, (lines[-3:], err)))
        return
    try:
        listed = [b for b in read_breakpoints("tRun", repo) if b["name"] == "spec audit"]
    except ValueError as e:
        bad.append("the list refused: %s" % e)
        listed = []
    cause = listed[0]["cause"] if listed else "none"
    seen.append("listed spec audit · %s %s · %s" % (listed[0]["relation"], listed[0]["position"], cause) if listed
                else "no spec audit listed")
    rc, lines, err = run_unattended_verb(repo, VERB_BOUND, "--trigger", "tRun", "--subject", "tRun-specs", "--cause",
                                         cause, env=env)
    out = " / ".join(lines) or err
    seen.append("trigger exit %d" % rc)
    if rc != 0 or '"trigger": "owed"' not in out or '"blocks": "yes"' not in out:
        bad.append("the trigger with cause %s exited %d: %s" % (cause, rc, out[-300:]))


def run_placement_command(root, *argv, session="absent", user=None):
    """This script as a process in `root` under the session id `session` and, where given, the user `user`:
    `(exit, stdout and stderr)`."""
    env = read_clean_env(PYTHONIOENCODING="utf-8", CLAUDE_CODE_SESSION_ID=session)
    if user is not None:
        env["USERNAME"] = user
    p = subprocess.run([sys.executable, str(pathlib.Path(__file__).absolute()), *argv], cwd=str(root),
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    return p.returncode, (p.stdout + p.stderr).strip()


def run_placement_plant(case):
    """One case of `PLANTS`: its `placement: <case> · ... · held` or `MISSED` line; 0 held, 1 missed."""
    top = pathlib.Path(tempfile.mkdtemp(prefix="pl-")).absolute()
    seen, bad = [], []
    try:
        check_placement_plant(case, top, seen, bad)
    except (subprocess.CalledProcessError, OSError, LookupError, ValueError) as e:
        bad.append("the plant could not run: %s" % (getattr(e, "stderr", None) or e))
    finally:
        remove_tree(top)
    print("%s: %s · %s · %s" % (SAY, case, " · ".join(seen) or "-", "held" if not bad else "MISSED " + "; ".join(bad)))
    return 0 if not bad else 1


def check_placement_plant(case, top, seen, bad):
    """Run `case` in a fixture under `top`, appending each observation to `seen` and each miss to `bad`."""
    if case in ("audit-request", "audit-request-owed-only"):
        return check_audit_request_plant(case, top, seen, bad)
    policy = {"agent-places": '', "declared-checked": 'placement = "declared-checked"\n',
              "owner-places": 'placement = "owner-places"\n'}.get(case, "")
    # predicate-fails places again after a refused check, a lap its pre-claim draw takes over the remote
    driver = case in ("amend-leased", "late-answer", "late-placed", "late-refused", "prompt-continue",
                      "continue-with-scenario", "no-admit", "predicate-fails", "relayed", "declare", "declare-held", "past-position")
    scenarios = {"predicate-fails": (), "scenario-missing": (), "entry-mismatch": (), "continue-with-scenario": (),
                 "no-admit": ("scenario.amendment",), "claim-lines": (),
                 "scenario-refusals": ("scenario.amendment",)}.get(case)
    root = write_placement_fixture(top, policy, driver=driver,
                                   remote=case in ("amend-leased", "predicate-fails", "relayed", "declare-held"),
                                   scenarios=scenarios)
    store = pathlib.Path(run_fixture_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")) / "requests"
    rets = top / "returns"
    rets.mkdir()

    def write_request_text():
        """The request's local text, as the driver's `--request` keeps it."""
        write_fixture_files(store, {"%s.md" % FX_KEY: "make it so\n"})

    def write_return(name, outcome=PLACED_OUTCOME, role=SCOUT_ROLE, **fields):
        path = rets / ("%s.txt" % name)
        path.write_text(render_fixture_return(fields, outcome, role), encoding="utf-8", newline="\n")
        return str(path)

    def check_case(what, got, rc, *needles):
        """One observation: `got`, `(exit, output)`, owed `rc` and an output holding every needle."""
        seen.append("%s exit %d" % (what, got[0]))
        if got[0] != rc or not all(n in got[1] for n in needles):
            bad.append("%s: exit %d, owed %d holding %s: %s" % (what, got[0], rc, " and ".join(map(repr, needles)),
                                                                 got[1][-300:]))

    def read_newest_block(key=FX_KEY):
        return read_placement(store / ("%s.placement" % key)) or {}

    def run_placed_return(key=FX_KEY, *more, user=None, **fields):
        return run_placement_command(root, "place", "--request", key, "--return", write_return(key, **fields), *more,
                                     user=user)

    def write_policy_commit(text):
        write_fixture_files(root, {".governance/policy.toml": text})
        run_fixture_git(root, "commit", "-q", "-am", "policy")
        if case == "amend-leased":
            run_fixture_git(root, "push", "-q", FIXTURE_REMOTE, "main")
            run_fixture_git(root, "fetch", "-q", FIXTURE_REMOTE)

    if case == "each-disposition":   # AC1
        members = read_dispositions(KIT)
        for n, word in enumerate(members):
            key = "%012x" % (0xa00 + n)
            check_case(word, run_placed_return(key, disposition=word, build=FX_LIVE, reason="placed as %s" % word), 0,
                   "placement: placed — %s" % word)
            got = read_newest_block(key)
            if got.get("disposition") != word or not got.get("reason"):
                bad.append("%s's block reads %s" % (word, got))
        check_case("no reason", run_placed_return("%012x" % 0xaff, disposition="new", build=FX_NEW), 1, "carries no reason")
        if (store / ("%012x.placement" % 0xaff)).exists():
            bad.append("a reasonless placement wrote a block")
    elif case == "unknown-word":   # AC2
        check_case("adopt", run_placed_return(disposition="adopt", reason="r"), 1, "adopt")
        if (store / ("%s.placement" % FX_KEY)).exists():
            bad.append("adopt wrote a block")
        check_case("attach", run_placed_return(disposition="attach", build=FX_LIVE, reason="r"), 0, "placed — amend")
        if read_newest_block().get("disposition") != "amend":
            bad.append("attach was written as %s" % read_newest_block().get("disposition"))
    elif case in ("agent-places", "declared-checked", "owner-places"):   # AC3
        ret = write_return("scout", disposition="continue", build=FX_LIVE, reason="the scout read it as continue")
        if case == "agent-places":
            check_case("place", run_placement_command(root, "place", "--request", FX_KEY, "--return", ret), 0, "placer agent")
            want = ("agent", "continue")
        elif case == "declared-checked":
            check_case("place", run_placement_command(root, "place", "--request", FX_KEY, "--declared", "new", FX_NEW,
                                                  "--return", ret), 0, "placer declared")
            want = ("declared", "new")
        else:
            check_case("no record", run_placement_command(root, "place", "--request", FX_KEY, "--return", ret), 0,
                   "placement: owner item — %s" % FX_KEY, "evidence — disposition: continue")
            if (store / ("%s.placement" % FX_KEY)).exists():
                bad.append("owner-places with no record wrote a block, taking the scout's return as the placement")
            rel = read_build_records().write_disposition(str(root), FX_LIVE, FX_UNIT, OWNER_ITEM, "amend", "terminal")
            check_case("the owner's record", run_placement_command(root, "place", "--request", FX_KEY, "--owner",
                                                               str(root / rel), "--return", ret), 0, "placer owner")
            want = ("owner", "amend")
        got = read_newest_block()
        if (got.get("placer"), got.get("disposition")) != want:
            bad.append("the block reads placer %s disposition %s, owed %s %s" % (
                got.get("placer"), got.get("disposition"), *want))
    elif case == "secret-reason":   # AC5
        token = "ghp_" + "a1B2" * 9
        run_placed_return(disposition="new", build=FX_NEW, reason="the owner pasted %s into the request" % token)
        got = read_newest_block()
        seen.append("reason %s" % got.get("reason", "")[:60])
        if token in got.get("reason", "") or "<redacted:" not in got.get("reason", ""):
            bad.append("the reason was written raw: %s" % got.get("reason"))
        run_placed_return("%012x" % 0xb0b, disposition="new", build=FX_NEW, reason="x" * 1024)
        size = len(read_newest_block("%012x" % 0xb0b).get("reason", "").encode("utf-8"))
        seen.append("a 1024-byte reason written as %d bytes" % size)
        if size != VALUE_CAP:
            bad.append("a 1 KB reason was written as %d bytes, not %d" % (size, VALUE_CAP))
    elif case == "patch-landing-origin":   # DEPL-dShippedRelease-69 AC8
        from unittest import mock
        run_placed_return(disposition="patch", build=FX_LIVE, reason="the landing's bar is red")
        refused = ("placement: refused — patch", "%s is INPROGRESS, not terminal" % FX_LIVE)
        check_case("no intake", run_placement_command(root, "check", "--request", FX_KEY), 1, *refused)
        kit, real = top / "stand-in", resolve_kit_dir

        def resolve_stand_in(home, anchor, *rest):
            """The stand-in for the runtime kit, LookupError where the plant took it out, every other kit this tree's."""
            if home == "runtime" and not (kit / anchor).is_file():
                raise LookupError("no runtime kit")
            return kit if home == "runtime" else real(home, anchor, *rest)

        def run_check(line, code=0):
            """`(exit, output)` of the check over an intake kit that prints `line` and exits `code`."""
            write_fixture_files(kit, {"intake.py": "import sys\nsys.stdout.reconfigure(encoding='utf-8')\nprint(%r)\n"
                                                   "sys.exit(%d)\n" % (line, code)})
            rc, lines = check_placement(root, store.parent, store, FX_KEY)
            return rc, "\n".join(lines)
        landing, block = LANDING_INTAKE % FX_KEY, read_newest_block()
        with mock.patch.dict(globals(), resolve_kit_dir=resolve_stand_in):
            check_case("landing", run_check(landing), 0, "placement: held-owner — patch %s" % FX_LIVE)
            if read_newest_block().get("check") != "pass":
                bad.append("the landing's patch reads check: %s" % read_newest_block().get("check"))
            for what, line in (("cadence", landing.replace("landing", "cadence")), ("more words", landing + " · none"),
                               ("another request", LANDING_INTAKE % ("0" * 12)), ("nothing", "")):
                check_case(what, run_check(line), 1, *refused)
            check_case("a failure", run_check(landing, 3), 1, "placement: refused — patch · the intake of %s was not read" % FX_KEY)
            for what in ("failing", "absent"):   # the check above stops at the intake's own fact, so the patch rule is asked alone
                if what == "absent":
                    (kit / "intake.py").unlink()
                fact = check_disposition_fact(root, store.parent, store, FX_KEY, block)
                seen.append("%s · %s" % (what, fact))
                if not fact or refused[1] not in fact:
                    bad.append("over an intake kit %s the patch rule answered %r" % (what, fact))
    elif case in ("continue-closed", "amend-leased"):   # AC6
        word, build = ("continue", FX_DONE) if case == "continue-closed" else ("amend", FX_LIVE)
        if case == "amend-leased":
            write_foreign_lease(root, FX_LIVE)
        run_placed_return(disposition=word, build=build, reason="the scout says %s is live and free" % build)
        fact = "is CLOSED, not live" if case == "continue-closed" else "the build lease of %s reads" % FX_LIVE
        check_case("refuse", run_placement_command(root, "check", "--request", FX_KEY), 1,
               "placement: refused — %s" % word, fact)
        write_policy_commit('[placement]\ncheck = "record"\n')
        check_case("record", run_placement_command(root, "check", "--request", FX_KEY), 0, "placement: recorded — %s" % word)
        if not read_newest_block().get("check", "").startswith("recorded "):
            bad.append("the block's check reads %s, not recorded" % read_newest_block().get("check"))
        if case == "amend-leased":   # a lease the reader cannot read is a fact, never a pass
            run_fixture_git(root, "remote", "remove", FIXTURE_REMOTE)
            check_case("unreadable", run_placement_command(root, "check", "--request", FX_KEY), 0,
                       "placement: recorded — amend", "could not be read")
    elif case == "observation":   # AC7
        write_request_text()
        check_case("place", run_placed_return(disposition="new", build=FX_NEW, reason="r", observations="the card drops its route"),
               0, "placed — new")
        if not (store / ("%s.probe-trigger.md" % FX_KEY)).is_file():
            bad.append("no probe was opened for the observation")
        check_case("unverified", run_placement_command(root, "check", "--request", FX_KEY), 1, "observations-unverified")
        (store / ("%s.probe.md" % FX_KEY)).write_text("# probe\n\n- **Verdict:** confirmed\n", encoding="utf-8")
        check_case("verified", run_placement_command(root, "check", "--request", FX_KEY), 0, "held-owner — new",
                   "placement: scenario · unread")   # the fixture holds no scenario composition
    elif case == "claim-lines":   # AC8, and TOOL-dPlacedRequest-10 AC7
        write_request_text()
        run_placed_return(disposition="new", build=FX_NEW, reason="a new widget", evidence="memory/x.md#widget",
                          scenarios="scenario.feature")
        run_placement_command(root, "check", "--request", FX_KEY)
        got = run_placement_command(root, "record", "--request", FX_KEY)
        owed = ["disposition: new", "build: %s" % FX_NEW, "playbook: none", "reason: a new widget",
                "scenarios: scenario.feature", "facts: entry=feature"]
        check_case("record pass", got, 0, *owed)
        if got[1].splitlines() != owed:
            bad.append("record printed %r, not exactly %r" % (got[1].splitlines(), owed))
        run_placed_return(disposition="patch", build=FX_DONE, reason="the landed fix regressed",
                          scenarios="scenario.patch", facts="entry=patch; design-only=false")
        check_case("patch check", run_placement_command(root, "check", "--request", FX_KEY), 0, "held-owner — patch")
        got = run_placement_command(root, "record", "--request", FX_KEY)
        owed = ["disposition: patch", "build: %s" % FX_DONE, "playbook: none", "reason: the landed fix regressed",
                "scenarios: scenario.patch", "facts: entry=patch; design-only=false"]
        check_case("record patch", got, 0)
        if got[1].splitlines() != owed:
            bad.append("record printed %r, not exactly %r" % (got[1].splitlines(), owed))
        run_placed_return(disposition="patch", build=FX_LIVE, reason="r", scenarios="scenario.patch")
        check_case("refused", run_placement_command(root, "check", "--request", FX_KEY), 1, "refused — patch")
        got = run_placement_command(root, "record", "--request", FX_KEY)
        check_case("record refused", got, 1)
        if got[1]:
            bad.append("record printed %r for a refused block" % got[1])
    elif case in ("routes-to-plan", "owner-released"):   # AC9
        write_request_text()
        run_placed_return(disposition="new", build=FX_LIVE, reason="a new build")
        run_fixture_git(root, "update-ref", "refs/gov/claims/%s" % FX_LIVE, "HEAD")
        if case == "routes-to-plan":
            check_case("held", run_placement_command(root, "check", "--request", FX_KEY), 0,
                   "held-owner — new %s" % FX_LIVE, "owner item — new %s · claim refs/gov/claims/%s" % (FX_LIVE, FX_LIVE))
        else:
            read_build_records().write_disposition(str(root), FX_LIVE, FX_UNIT, PLACE_ITEM, "ask", "terminal")
            run_fixture_git(root, "add", "-A")
            run_fixture_git(root, "commit", "-q", "-m", "the owner's rejection")
            check_case("rejected", run_placement_command(root, "check", "--request", FX_KEY), 1,
                       "placement: refused — new · the owner disposed ask by ")
            read_build_records().write_disposition(str(root), FX_LIVE, FX_UNIT, PLACE_ITEM, "new", "terminal")
            run_fixture_git(root, "add", "-A")
            run_fixture_git(root, "commit", "-q", "-m", "the owner's release")
            got = run_placement_command(root, "check", "--request", FX_KEY)
            check_case("released", got, 0, "placement: pass — new %s" % FX_LIVE)
            if "held-owner" in got[1]:
                bad.append("a released placement is still held")
    elif case == "prompt-continue":   # AC10
        from breakpoints import run_sourced
        rec = "memory/builds/%s/prompts/2026-11-01-prompt-mandate.md" % FX_NEW
        fm = "---\nslug: %s\nnode: a\nopened: 2026-11-01\nstreams: tooling\nroster: TOOL\nids: TOOL-%s-1\n" \
             "authorized-by: prompt\n---\n\n# %s\n" % (FX_NEW, FX_NEW, FX_NEW)
        write_request_text()
        for word, build, rc in (("continue", FX_LIVE, 1), ("new", FX_NEW, 0)):
            write_fixture_files(root, {"memory/builds/%s/README.md" % FX_NEW: fm, rec: (
                "# Run mandate\n\n## The prompt\n\n> make it so\n\n## Placement\n\nrequest: %s\ndisposition: %s\n"
                "build: %s\n" % (FX_KEY, word, build))})
            if word == "new":
                run_placed_return(disposition="new", build=FX_NEW, reason="the prompt opens a build")
            run_fixture_git(root, "add", "-A")
            run_fixture_git(root, "commit", "-q", "-m", "the prompt record, %s" % word)
            base = run_fixture_git(root, "rev-parse", "HEAD")
            got = run_sourced(root, 'load_driver_conf || exit 2; AUTH_MODE=prompt; AUTH_CONF_AT=%s; '
                                    'check_prompt_placement %s %s' % (base, FX_NEW, base))
            if rc:
                check_case(word, got, 1, "UNATTENDED check 119 FAILED", "the disposition continue", FX_LIVE)
            else:
                check_case(word, got, 0)
                if "check 119" in got[1]:
                    bad.append("a passed new placement was refused: %s" % got[1][-300:])
    elif case == "refusals":   # every refusal branch the plants above do not reach
        check_case("bad key", run_placement_command(root, "check", "--request", "XYZ"), 2, "no content key")
        check_case("no placement", run_placement_command(root, "check", "--request", FX_KEY), 1,
                   "refused — no placement")
        ret = rets / "odd.txt"
        for what, text, owed in (("odd line", "a sentence with no key\n", "is no key: value"),
                                 ("twice", "reason: a\nreason: b\n", "gives reason twice")):
            ret.write_text(render_fixture_return({}) + text, encoding="utf-8")
            check_case(what, run_placement_command(root, "place", "--request", FX_KEY, "--return", str(ret)), 1, owed)
        check_case("slug", run_placed_return(disposition="new", build="../x", reason="r"), 1, "is no build slug")
        check_case("playbook", run_placed_return(disposition="repeat", playbook="../etc/pb.md", reason="r"), 1,
                   "no repo-relative path")
        check_case("declared", run_placement_command(root, "place", "--request", FX_KEY, "--declared", "new"), 2,
                   "placement is agent-places")
        if (store / ("%s.placement" % FX_KEY)).exists():
            bad.append("a refused place wrote a block")
        card = pathlib.Path(store.parent, "orientation", "s-fx.md")
        write_fixture_files(card.parent, {card.name: "# card\n\n## route\n- build: %s\n- unit: %s\n" % (FX_LIVE, FX_UNIT)})
        for n, (fields, fact) in enumerate((
                ({"disposition": "unit", "build": FX_LIVE}, "build.unit-holders is not landed"),
                ({"disposition": "breakpoint", "build": FX_LIVE}, "names no breakpoint"),
                ({"disposition": "repeat", "playbook": "playbooks/none.md"}, "not tracked at"),
                ({"disposition": "ask", "build": FX_LIVE, "evidence": "TOOL-%s-8" % FX_LIVE}, "no ask of %s" % FX_LIVE),
                ({"disposition": "none"}, "routes %s" % FX_UNIT),
                ({"disposition": "new", "build": FX_NEW}, "held neither"),
                ({"disposition": "patch", "build": FX_NEW}, "%s does not exist" % FX_NEW),
                ({"disposition": "continue"}, "names no build"))):
            key = "%012x" % (0xc00 + n)
            run_placed_return(key, reason="the scout's word", **fields)
            check_case(fields["disposition"], run_placement_command(root, "check", "--request", key, session="s-fx"), 1,
                       "placement: refused — %s" % fields["disposition"], fact)
        run_placed_return("%012x" % 0xcff, disposition="ask", build=FX_LIVE, reason="r",
                          evidence="TOOL-%s-9; TOOL-%s-90" % (FX_LIVE, FX_LIVE))
        check_case("ask filed", run_placement_command(root, "check", "--request", "%012x" % 0xcff), 0, "pass — ask")
        write_policy_commit('placement = "owner-places"\n')
        check_case("owner not a record", run_placement_command(root, "place", "--request", FX_KEY, "--owner",
                                                               str(rets / "odd.txt")), 1, "no well-formed disposition record")
        rel = read_build_records().write_disposition(str(root), FX_LIVE, FX_UNIT, OWNER_ITEM, "adopt", "terminal")
        check_case("owner word", run_placement_command(root, "place", "--request", FX_KEY, "--owner", str(root / rel)),
                   1, "disposes adopt, no member")
    elif case in ("repeat-playbook", "repeat-not-playbook"):   # TOOL-dIndexedDesign-10 AC7
        text = "# a playbook\n\n```toml\nstep_selector = \"^x\"\n```\n"
        write_fixture_files(root, {"playbooks/pb.md": text, "playbooks/pb.template.md": text, "README.md": "# the tree\n"})
        run_fixture_git(root, "add", "-A")
        run_fixture_git(root, "commit", "-q", "-m", "a playbook, its template and a README")
        cases = [("playbooks/pb.md", 0, "held-owner — repeat")] if case == "repeat-playbook" else [
            ("README.md", 1, "no step_selector line"), ("playbooks/pb.template.md", 1, "a template is the canon"),
            (NO_VALUE, 1, "names no playbook")]
        for n, (path, rc, owed) in enumerate(cases):
            key = "%012x" % (0xd00 + n)
            run_placed_return(key, disposition="repeat", playbook=path, reason="run it again")
            check_case(path, run_placement_command(root, "check", "--request", key), rc, owed,
                       *(["placement: refused — repeat ·"] if rc else []))
    elif case == "late-answer":   # AC12
        try:
            add_placement(store, FX_KEY, {"disposition": "amend", "build": FX_LIVE, "reason": "r"}, "owner",
                          FX_ITEM.split("#")[0])
            bad.append("reenters TOOL-tFix-1 was not refused")
        except PlacementRefused as e:
            seen.append("TOOL-tFix-1 refused: %s" % str(e)[:60])
        if (store / ("%s.placement" % FX_KEY)).exists():
            bad.append("a malformed item wrote a block")
        add_placement(store, FX_KEY, {"disposition": "amend", "build": FX_LIVE, "reason": "the owner's late answer"},
                      "owner", FX_ITEM)
        if read_newest_block().get("reenters") != FX_ITEM:
            bad.append("read_placement returned reenters %s" % read_newest_block().get("reenters"))
        check_case("check", run_placement_command(root, "check", "--request", FX_KEY), 0, "— amend %s" % FX_LIVE)
        if read_newest_block().get("check") != "pass" or read_newest_block().get("reenters") != FX_ITEM:
            bad.append("check did not pass keeping the reenters line: %s" % read_newest_block())
        got = run_placement_command(root, "record", "--request", FX_KEY)
        lines = got[1].splitlines()
        if lines[:2] != ["disposition: amend", "reenters: %s" % FX_ITEM]:
            bad.append("record printed %r, the item not right after disposition" % lines)
        add_placement(store, FX_KEY, {"disposition": "amend", "build": FX_LIVE, "reason": "a plain amend"}, "agent")
        if read_newest_block().get("reenters") != NO_VALUE:
            bad.append("a block without the line read %s" % read_newest_block().get("reenters"))
        run_placement_command(root, "check", "--request", FX_KEY)
        got = run_placement_command(root, "record", "--request", FX_KEY)
        check_case("record plain", got, 0, "disposition: amend", "reason: a plain amend")
        if "reenters:" in got[1]:
            bad.append("a block without the line printed one: %s" % got[1])
    elif case in ("late-placed", "late-refused"):   # TOOL-dFurnishedOrders-16 AC8, AC9
        spec, runmd = ("memory/builds/%s/%s" % (FX_LIVE, n) for n in ("spec/2026-11-01-spec-%s.md" % FX_UNIT, "RUN.md"))
        mark = "RESOLVED (%s, 2026-11-01%s): a.\n"
        text = (root / spec).read_text(encoding="utf-8") + "\n## 8. Open questions\n\n" + "".join(
            "- **F%d — which way?** Options: a or b. %s" % row for row in (
                (1, mark % ("agent", ", delegated")), (2, "\n"), (3, mark % ("owner", "")),
                (4, 'A mark is spelled "%s".\n' % (mark % ("agent", "")).strip())))
        conf = (root / ".memory-tree.conf").read_text(encoding="utf-8")
        write_fixture_files(root, {spec: text, runmd: "# %s\n\n## Parked decisions\n" % FX_LIVE, ".memory-tree.conf":
                                   conf + 'FORK_ITEM_CUTOFF="2026-01-01"\nFORK_RECORD_CUTOFF=""\n'})
        run_fixture_git(root, "add", "-A")
        run_fixture_git(root, "commit", "-q", "-m", "a unit with four forks")

        def write_answer(reason, word="amend", item=True):
            """The owner's record by the memory-tree kit's own door, its `Item` line then cut where `item` is false."""
            path = root / read_build_records().write_disposition(root, FX_LIVE, FX_UNIT, OWNER_ITEM, word, "prompt", reason)
            if not item:
                write_fixture_files(root, {path.relative_to(root).as_posix(): "".join(
                    ln for ln in path.read_text(encoding="utf-8").splitlines(True) if "**Item:**" not in ln)})
            return str(path)

        def read_draws():
            return [ln for ln in (root / runmd).read_text(encoding="utf-8").splitlines() if " draw · " in ln]

        fork = "%s#F%%d" % FX_UNIT
        if case == "late-placed":
            record = write_answer("`%s`: take b, not a" % (fork % 1))
            key = derive_request_content_key(read_request_text(record))
            check_case("--request beside --late", run_placement_command(root, "place", "--late", record, "--request", key), 2)
            check_case("--reenters beside --late", run_placement_command(root, "place", "--late", record, "--reenters",
                                                                         fork % 1), 2, "takes the owner's record alone")
            check_case("late", run_placement_command(root, "place", "--late", record), 0,
                       "placed — amend %s · %s · placer owner" % (FX_LIVE, key))
            block = read_newest_block(key)
            if (block.get("disposition"), block.get("reenters")) != ("amend", fork % 1):
                bad.append("the late block reads %s" % block)
            if len(read_draws()) != 1 or " draw · route-back · %s · 1/" % FX_UNIT not in read_draws()[0]:
                bad.append("one placement drew %s" % read_draws())
            check_case("check", run_placement_command(root, "check", "--request", key), 0, "— amend %s" % FX_LIVE)
            check_case("record", run_placement_command(root, "record", "--request", key), 0,
                       "disposition: amend\nreenters: %s" % (fork % 1))
            total = int(read_draws()[0].split("/", 1)[1].split()[0]) if read_draws() else 0
            from budget import record_draw
            for _n in range(total - 1):
                record_draw(FX_LIVE, "route-back", FX_UNIT, root)
            before = (store / ("%s.placement" % key)).read_bytes()
            check_case("late over a spent budget", run_placement_command(root, "place", "--late", record), 3,
                       "flow.on-exhausted")
            if (store / ("%s.placement" % key)).read_bytes() != before or len(read_draws()) != total:
                bad.append("a spent budget wrote a block or a draw")
        else:
            for what, needle, args in (
                    ("absent F-item", "reading absent", (fork % 9,)),
                    ("absent unit", "reading absent", ("TOOL-%s-7#F1: b" % FX_LIVE,)),
                    ("open", "reading open", (fork % 2,)),
                    ("quoted mark", "reading open", (fork % 4,)),
                    ("owner-decided", "reading owner", (fork % 3,)),
                    ("no Item", "no well-formed disposition record", (fork % 1, "amend", False)),
                    ("another word", "a late answer is an amend", (fork % 1, "new")),
                    ("no fork", "its Reason not opening with its fork", ("take b for F1",))):
                check_case(what, run_placement_command(root, "place", "--late", write_answer(*args)), 1, needle)
            if list(store.glob("*.placement")) or read_draws():
                bad.append("a refused late answer wrote a block or a draw: %s" % read_draws())
    elif case in ("predicate-fails", "scenario-missing", "entry-mismatch"):   # TOOL-dPlacedRequest-10 AC1 to AC3
        write_request_text()
        named, facts, owed = {"predicate-fails": ("scenario.patch", "none", "scenario-predicate scenario.patch"),
                              "scenario-missing": ("scenario.feature", "design-only=true",
                                                   "scenario-missing scenario.design-only"),
                              "entry-mismatch": ("scenario.feature", "entry=patch", "entry-mismatch patch feature")}[case]
        run_placed_return(disposition="new", build=FX_NEW, reason="a new widget", scenarios=named, facts=facts)
        check_case("refuse", run_placement_command(root, "check", "--request", FX_KEY), 1,
                   "placement: refused — new · %s" % owed)
        if case == "predicate-fails":   # the re-placement after a refused check draws the first pre-claim lap
            write_fixture_gov_ref(root, "refs/gov/requests/%s" % FX_KEY, "gov-request %s\n\ncontent-key: %s" % (FX_KEY, FX_KEY))
            check_case("re-placed", run_placed_return(disposition="new", build=FX_NEW, reason="a new widget",
                                                      scenarios="scenario.feature", user=read_fleet_user()),
                       0, "draw · route-back · %s · 1/4" % PLACE_ITEM, "placed — new")
            check_case("named right", run_placement_command(root, "check", "--request", FX_KEY), 0, "held-owner — new")
            if read_newest_block().get("check") != "pass":
                bad.append("the right scenario's block reads check %s" % read_newest_block().get("check"))
        elif case == "scenario-missing":
            write_policy_commit('[placement]\ncheck = "record"\n')
            check_case("record", run_placement_command(root, "check", "--request", FX_KEY), 0,
                       "placement: recorded — new · %s" % owed)
            got = read_newest_block().get("scenarios")
            seen.append("scenarios %s" % got)
            if got != "scenario.feature+scenario.design-only":
                bad.append("under record the block's scenarios read %s, not the selection" % got)
    elif case == "continue-with-scenario":   # TOOL-dPlacedRequest-10 AC4
        run_placed_return(disposition="continue", build=FX_LIVE, reason="r")
        check_case("no scenario", run_placement_command(root, "check", "--request", FX_KEY), 0, "pass — continue")
        run_placed_return(disposition="continue", build=FX_LIVE, reason="r", scenarios="scenario.feature")
        check_case("named", run_placement_command(root, "check", "--request", FX_KEY), 1,
                   "placement: refused — continue · scenario-not-placed scenario.feature")
    elif case == "no-admit":   # TOOL-dPlacedRequest-10 AC6
        run_placed_return(disposition="amend", build=FX_LIVE, reason="widen the live build")
        check_case("check", run_placement_command(root, "check", "--request", FX_KEY), 0, "held-owner — amend",
                   "facts — entry=amendment")
        got = read_newest_block()
        seen.append("scenarios %s" % got.get("scenarios"))
        if (got.get("scenarios"), got.get("check")) != ("scenario.feature (default)", "pass"):
            bad.append("the block reads scenarios %s check %s, owed scenario.feature (default) pass" % (
                got.get("scenarios"), got.get("check")))
    elif case == "scenario-refusals":   # every scenario refusal branch the plants above do not reach
        write_request_text()
        for what, fields, owed in (("tag", {"scenarios": "feature"}, "no scenario.<segment> tag"),
                                   ("tag twice", {"scenarios": "scenario.feature+scenario.feature"}, "twice"),
                                   ("fact", {"facts": "design only"}, "no <name>=<value> pair"),
                                   ("fact twice", {"facts": "a=b; a=c"}, "facts: a is given twice")):
            check_case(what, run_placed_return(disposition="new", build=FX_NEW, reason="r", **fields), 1, owed)
        if (store / ("%s.placement" % FX_KEY)).exists():
            bad.append("a malformed scenario or fact wrote a block")
        run_placed_return(disposition="new", build=FX_NEW, reason="r", facts="design-only=true",
                          scenarios="scenario.design-only+scenario.feature")
        check_case("order", run_placement_command(root, "check", "--request", FX_KEY), 1,
                   "placement: refused — new · scenario-order")
        write_policy_commit('[flow]\nscenario-default = "amendment"\n')   # a value the pack here holds no row of
        check_case("default", run_placement_command(root, "check", "--request", FX_KEY), 1, "flow.scenario-default",
                   "scenario.amendment is not in the scenario composition")
        hand = store / ("%s.placement" % FX_KEY)   # a block written by hand, past place's own refusal
        hand.write_bytes(hand.read_bytes() + ("\ndisposition: new\nbuild: %s\nreason: r\nscenarios: feature\n"
                                              % FX_NEW).encode("utf-8"))
        check_case("hand-written", run_placement_command(root, "check", "--request", FX_KEY), 1,
                   "no scenario.<segment> tag")
    elif case in ("breakpoint-unnamed", "breakpoint-closed"):   # TOOL-dPlacedRequest-5 AC2
        rows = ((("unnamed", {"build": FX_LIVE}, "names no breakpoint"),
                 ("unknown name", {"build": FX_LIVE, "breakpoint": "design review"}, "is none of spec audit"),
                 ("undeclared item", {"build": FX_LIVE, "breakpoint": "item item.build.nothing"}, "is not declared"),
                 ("no build", {"breakpoint": "spec audit"}, "names no build"),
                 ("unopened build", {"build": FX_NEW, "breakpoint": "spec audit"}, "%s does not exist" % FX_NEW))
                if case == "breakpoint-unnamed" else
                (("closed", {"build": FX_DONE, "breakpoint": "spec audit"}, "%s is CLOSED, not live" % FX_DONE),))
        for n, (what, fields, fact) in enumerate(rows):
            key = "%012x" % (0xd00 + n)
            run_placed_return(key, disposition="breakpoint", reason="the owner asked for a review", **fields)
            check_case(what, run_placement_command(root, "check", "--request", key), 1,
                       "placement: refused — breakpoint · ", fact)
    elif case == "relayed":   # TOOL-dPlacedRequest-5 AC3
        key = write_typed_request(root, store, "audit the specs\n", typed=False)
        write_fixture_gov_ref(root, "refs/gov/requests/%s" % key, "gov-request %s\n\ncontent-key: %s" % (key, key))
        run_placed_return(key, disposition="breakpoint", build=FX_LIVE, breakpoint="spec audit", reason="the owner asked")
        check_case("relayed", run_placement_command(root, "check", "--request", key, session=FX_SESSION), 1,
                   "placement: refused — breakpoint · relayed")
        write_typed_request(root, store, "audit the specs\n")
        check_case("typed", run_placement_command(root, "check", "--request", key, session=FX_SESSION), 0,
                   "placement: pass — breakpoint %s" % FX_LIVE)
    elif case in ("declare", "declare-held"):   # TOOL-dPlacedRequest-5 AC4
        key = write_typed_request(root, store, "audit the specs\n")
        if case == "declare-held":
            write_foreign_lease(root, FX_LIVE)
        run_placed_return(key, disposition="breakpoint", build=FX_LIVE, breakpoint="spec audit", reason="the owner asked")
        folder = root / "memory" / "builds" / FX_LIVE / "build"
        if case == "declare":
            check_case("unchecked", run_placement_command(root, "breakpoint", "--request", key), 1,
                       "no passed breakpoint placement")
        check_case("check", run_placement_command(root, "check", "--request", key, session=FX_SESSION), 0,
                   "placement: pass — breakpoint %s" % FX_LIVE)
        got = run_placement_command(root, "breakpoint", "--request", key, session=FX_SESSION)
        recs = sorted(folder.glob("*-disposition-*.md")) if folder.is_dir() else []
        if case == "declare-held":
            check_case("held", got, 1, "placement: refused — breakpoint · live-holder")
            if recs:
                bad.append("a refused declaration wrote %s" % recs[0].name)
            return
        check_case("declare", got, 0, "placement: declared — breakpoint spec audit · %s" % FX_LIVE)
        if len(recs) != 1:
            bad.append("the build's folder holds %d disposition records, not one" % len(recs))
            return
        text = recs[0].read_text(encoding="utf-8")
        rec = read_build_records().read_disposition(recs[0].relative_to(root).as_posix(), text)
        got = {k: rec.get(k) for k in ("Item", "Disposition", "Channel", "Reason")}
        seen.append("record %s · %s" % (recs[0].name, " · ".join("%s %s" % kv for kv in got.items())))
        if rec["malformed"] or got != {"Item": PLACE_ITEM, "Disposition": "breakpoint", "Channel": "prompt",
                                       "Reason": "spec audit · request %s" % key} \
                or "**Serves:** disposition TOOL-%s-1" % FX_LIVE not in text:  # census: kept cause-writer fixture: the disposition record its fixture reads back
            bad.append("the record reads %s, malformed %s" % (got, rec["malformed"]))
        bare = "dBare"   # a live build whose README names no unit spec: nothing to name the record under
        write_fixture_files(root, {"memory/builds/%s/README.md" % bare: "---\nslug: %s\nnode: a\nopened: 2026-11-01\n"
                                   "streams: tooling\nroster: TOOL\nids: TOOL-%s-1\nstatus: OPEN\n---\n\n# %s\n"
                                   % (bare, bare, bare)})
        run_placed_return(key, disposition="breakpoint", build=bare, breakpoint="closing review", reason="r")
        check_case("bare check", run_placement_command(root, "check", "--request", key, session=FX_SESSION), 0,
                   "placement: pass — breakpoint %s" % bare)
        check_case("no unit", run_placement_command(root, "breakpoint", "--request", key), 1,
                   "the build %s has no unit spec" % bare)
        if (root / "memory" / "builds" / bare / "build").exists():
            bad.append("a build with no unit gained a record")
    elif case == "past-position":   # TOOL-dPlacedRequest-5 AC6
        key = write_typed_request(root, store, "audit the specs\n")
        run_placed_return(key, disposition="breakpoint", build=FX_LIVE, breakpoint="spec audit", reason="the owner asked")
        check_case("check", run_placement_command(root, "check", "--request", key, session=FX_SESSION), 0,
                   "placement: pass — breakpoint %s" % FX_LIVE)
        log, stub = top / "trigger-calls.log", top / "stub-driver.sh"
        stub.write_text('printf "%%s\\n" "$*" >> "%s"\n' % log.as_posix(), encoding="utf-8", newline="\n")
        calls = []
        for src, state, item, owed in (("planning", "designing", "item.plan.exit", 0),
                                       ("designing", "building", "item.design.exit", 1)):
            run_fixture_git(root, "commit", "-q", "--allow-empty", "-m", "move\n\nGov-Transition: %s -> %s · build=%s · "
                            "item=%s · sha=%s" % (src, state, FX_LIVE, item, run_fixture_git(root, "rev-parse", "HEAD")[:8]))
            rc, lines = write_breakpoint_declaration(root, store, key, driver=stub)
            calls = log.read_text(encoding="utf-8").splitlines() if log.is_file() else []
            seen.append("%s exit %d · %d call(s)" % (state, rc, len(calls)))
            if rc != 0 or len(calls) != owed:
                bad.append("declared in %s it exited %d with %d call(s), owed %d: %s" % (state, rc, len(calls), owed,
                                                                                      " / ".join(lines)))
        if calls != ["--trigger %s --subject %s-specs --cause placement" % (FX_LIVE, FX_LIVE)]:
            bad.append("the stub driver recorded %s" % calls)
        folder = root / "memory" / "builds" / FX_LIVE / "build"
        kept = len(list(folder.glob("*-disposition-*.md")))
        stub.write_text("echo 'UNATTENDED check 37 FAILED — the stub refuses'\nexit 1\n", encoding="utf-8", newline="\n")
        rc, lines = write_breakpoint_declaration(root, store, key, driver=stub)
        seen.append("refused trigger exit %d" % rc)
        if rc != 1 or "trigger refused — %s · UNATTENDED check 37 FAILED" % FX_LIVE not in " / ".join(lines) \
                or len(list(folder.glob("*-disposition-*.md"))) != kept + 1:
            bad.append("a refused trigger exited %d, the record not kept: %s" % (rc, " / ".join(lines)))
    elif case in ("return-untyped", "return-wrong-role"):   # TOOL-dBoundRoles-12 AC1, AC2
        fields = {"disposition": "continue", "build": FX_LIVE, "reason": "the scout read it as continue"}
        said = "placement: refused — return — "
        if case == "return-untyped":
            rows = (("untyped", {"outcome": None}, said + "outcome — a required field is absent"),
                    ("oriented", {"outcome": "oriented"}, "the return's outcome is oriented, not placed"))
        else:
            rows = (("researcher's", {"role": "gov-researcher"}, said + "answers — the return answers a "
                     "gov-researcher work order"),
                    ("no marker", {"role": None, "answers": ".memory-tree.conf task-sha=%s" % FX_TASK_SHA},
                     said + "answers — .memory-tree.conf carries no gov:handoff marker line"),
                    ("unanswered", {"role": None}, said + "answers — the return names no work order it answers"))
        for n, (what, how, owed) in enumerate(rows):
            check_case(what, run_placement_command(root, "place", "--request", FX_KEY, "--return",
                                                   write_return("r%d" % n, **dict(fields, **how))), 1, owed)
        if (store / ("%s.placement" % FX_KEY)).exists():
            bad.append("a refused return wrote a block")
        check_case("typed", run_placement_command(root, "place", "--request", FX_KEY, "--return",
                                                  write_return("typed", **fields)), 0, "placement: placed — continue")
        got = parse_placement_blocks(store / ("%s.placement" % FX_KEY))
        if len(got) != 1 or "outcome" in got[0] or "answers" in got[0]:
            bad.append("the typed return wrote %d block(s), owed one holding no typed field: %s" % (len(got), got))
    elif case == "return-refused":   # TOOL-dBoundRoles-92 AC20
        refusal = {"rule": "practice.yagni", "remedy": "ask for less", "actor": "driver"}
        lines = render_fixture_return(refusal, REFUSED_OUTCOME)
        shapes = {"lines": lines, "malformed": render_fixture_return(dict(refusal, actor="nobody"), REFUSED_OUTCOME),
                  "json": "The refusal:\n\n```json\n%s\n```\n" % json.dumps(
                      read_fixture_fields(lines), indent=1)}
        for what, text in shapes.items():
            ret = rets / ("refused-%s.md" % what)
            ret.write_text(text, encoding="utf-8", newline="\n")
            got = run_placement_command(root, "place", "--request", FX_KEY, "--return", str(ret))
            if what == "malformed":
                check_case(what, got, 1, "placement: refused — return — actor — ")
                continue
            check_case(what, got, 1, "placement: refused — return — the return's outcome is refused (rule practice.yagni · "
                       "actor driver), so it carries no placement: route it with handoff.py route-refusal --return ",
                       ret.name)
        if (store / ("%s.placement" % FX_KEY)).exists():
            bad.append("a refused return wrote a block")
    elif case in ("return-json", "return-sent-back"):   # TOOL-dBoundRoles-89 AC1, AC2, AC4, AC5
        fields = {"disposition": "new", "build": FX_NEW, "reason": "the scout read it as new"}
        typed = read_fixture_fields(render_fixture_return(fields))
        fenced = "The placement:\n\n```json\n%s\n```\n"
        ret = rets / "sent.md"

        def run_json_return(key, shape, **more):
            ret.write_text(shape % json.dumps(dict(typed, **more), indent=1), encoding="utf-8", newline="\n")
            return run_placement_command(root, "place", "--request", key, "--return", str(ret))
        if case == "return-sent-back":
            check_case("first", run_placed_return(outcome=None, **fields), 1,
                       "placement: refused — return — outcome — a required field is absent")
            if (store / ("%s.placement" % FX_KEY)).exists():
                bad.append("the return lacking outcome wrote a block")
            check_case("sent back", run_json_return(FX_KEY, fenced), 0, "placement: placed — new")
            return
        kit = resolve_kit_dir("roles", "handoff.py", KIT)
        ret.write_text(fenced % json.dumps(typed), encoding="utf-8", newline="\n")
        p = subprocess.run([sys.executable, str(kit / "handoff.py"), "check-return-file", "--role", SCOUT_ROLE, "--file",
                            str(ret)], cwd=str(root), capture_output=True, text=True, encoding="utf-8",
                           errors="replace", env=read_clean_env(PYTHONIOENCODING="utf-8"))
        check_case("checked", (p.returncode, p.stdout + p.stderr), 0)
        check_case("fenced", run_json_return("%012x" % 0xd00, fenced), 0, "placement: placed — new")
        check_case("lines", run_placed_return("%012x" % 0xd01, **fields), 0, "placement: placed — new")
        blocks = [dict(read_newest_block("%012x" % n), **{"placed-utc": ""}) for n in (0xd00, 0xd01)]
        if blocks[0] != blocks[1]:
            bad.append("the JSON return's block %s is not the lines' block %s" % tuple(blocks))
        check_case("whole", run_json_return("%012x" % 0xd02, "%s\n"), 0, "placement: placed — new")
        owed = {"disposition": "breakpoint", "build": FX_LIVE, "breakpoint": "spec audit", "playbook": "pb/one.md"}
        check_case("every key", run_json_return("%012x" % 0xd03, fenced, **owed), 0, "placement: placed — breakpoint")
        got = read_newest_block("%012x" % 0xd03)
        if {k: got.get(k) for k in owed} != owed:
            bad.append("the return's %s were written as %s" % (owed, got))
        for n, (what, more, said) in enumerate((
                ("line break", {"reason": "a reason\ncheck: pass"}, "the return's reason is not one line of text"),
                ("card", {"card": "the card"}, "the return's key card is none of"),
                ("oriented", {"outcome": "oriented"}, "the return's outcome is oriented, not placed"))):
            key = "%012x" % (0xe00 + n)
            check_case(what, run_json_return(key, fenced, **more), 1, said)
            if (store / ("%s.placement" % key)).exists():
                bad.append("the %s return wrote a block" % what)
        line = next(ln for ln in (kit / "agents" / ("%s.agent.md" % SCOUT_ROLE)).read_text(encoding="utf-8").splitlines()
                    if ln.startswith("return: "))
        names = [f.split(":")[0].strip() for f in line.partition(":")[2].split(",")]
        if sorted(n for n in names if n not in ("outcome", "card")) != sorted(RETURN_KEYS):
            bad.append("the return line's fields %s, less outcome and card, are not %s" % (names, list(RETURN_KEYS)))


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
    ap = argparse.ArgumentParser(prog="placement.py", description=__doc__.split("\n\n")[0])
    ap.add_argument("--fixture", action="store_true", help="run one fixture case, or every case")
    ap.add_argument("--plant", choices=list(PLANTS))
    sub = ap.add_subparsers(dest="verb")
    pl = sub.add_parser("place", help="write one placement block")
    keyed = pl.add_mutually_exclusive_group(required=True)
    keyed.add_argument("--request")
    keyed.add_argument("--late", help="the owner's disposition record answering a fork already decided")
    pl.add_argument("--return", dest="ret")
    pl.add_argument("--agent")
    pl.add_argument("--declared", nargs="+")
    pl.add_argument("--owner")
    pl.add_argument("--reenters")
    for verb, what in (("check", "re-check the newest block's facts"), ("record", "print the claim lines"),
                       ("breakpoint", "declare a passed breakpoint placement on its build")):
        sub.add_parser(verb, help=what).add_argument("--request", required=True)
    args = ap.parse_args(argv)
    if args.fixture:
        if args.verb:
            ap.error("--fixture takes no verb")
        if args.plant:
            return run_placement_plant(args.plant)
        check_suite_grant(os.path.basename(sys.argv[0]), "the loop placement fixtures leg")
        os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
        cases = [(p, ["--fixture", "--plant", p], 0, "%s: %s · " % (SAY, p), "· held") for p in PLANTS]
        return run_selftest_cases(main, cases, "%s: fixtures" % SAY)
    if args.plant or args.verb is None:
        ap.error("a verb, place, check, record or breakpoint, or --fixture [--plant <case>]")
    late = args.verb == "place" and args.late is not None
    if late and any(v is not None for v in (args.ret, args.agent, args.declared, args.owner, args.reenters)):
        ap.error("place --late takes the owner's record alone, which names the build and the item")
    if not late and not REQUEST_KEY.fullmatch(args.request):
        print("%s — refused · --request %r is no content key of %d hex digits" % (SAY, args.request, KEY_HEX))
        return 2
    try:
        root, common = resolve_git_paths()
        store = common / "requests"
        if late:
            return write_late_placement(args.late, root, store)
        if args.verb == "place":
            return write_placement(args, root, store)
        if args.verb == "check":
            rc, lines = check_placement(root, common, store, args.request)
        elif args.verb == "breakpoint":
            rc, lines = write_breakpoint_declaration(root, store, args.request)
        else:
            block = read_placement(store / ("%s.placement" % args.request))
            rc, lines = read_record_lines(root, args.request, block)
        for line in lines:
            print(line)
        return rc
    except (PlacementRefused, ProbeRefused) as e:
        print(getattr(e, "line", None) or "%s — refused · %s" % (SAY, e))
        return e.code
    except (LookupError, LoopError, OSError) as e:
        print("%s — refused · unarmed · %s" % (SAY, e))
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
