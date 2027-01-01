"""roles_lib — the one reader of the role catalogue, and the one composition of a role (TOOL-aOrientedCast-1).

Reads the role files under `agents/`, the workflow table `workflows.toml`, the memory-tree conf and
the governing doc: its practices' rule tags and its carried sections (TOOL-aOrientedCast-16). It is
also the one reader of the owner's stand-in waiver registry and of the stand-in declarations under
the builds' `prompts/` folders (TOOL-aOrientedCast-19), and of the governing doc's micro-format
fence, `<!-- microformats -->` to `<!-- /microformats -->`, whose `agent` and `returned` shapes
`handoff.py agents` fills (TOOL-aOrientedCast-20): each marker a whole line and the last definition
of a head winning, as the hooks kit's format guard reads the fence (TOOL-aOrientedCast-25). Its
`extract_prompt_marker` reads an `Agent` prompt's marker line as the hooks kit's spawn guard does.
`render_role` is the one composition of a role with the repository's own rules for it, the overlay's
level-5 units selecting it, which `read_role_units` reads (TOOL-dBoundRoles-19), and `render_charter_blocks`
the one composition of the charter text a role carries, the protocol sections its `slices` name
(`resolve_slices`, TOOL-dFurnishedOrders-8) closing it: every consumer that hands a role to an agent
calls both, so a role reaches an agent the same way by every route. `render_static_block` composes the
two into the agent file's body, the block R5 measures against the role's `budget`, and
`check_single_carry` keeps `instructions.task-charter` from carrying the charter twice (TOOL-dBoundRoles-15).
`render_role_section` is the one composition of a handoff's `## Role` section and `derive_section_sha` the
one hash of it, so the role index's `role-sha` and a handoff marker's are one value (TOOL-dBoundRoles-6).
`derive_fact_key` is the one key of a handed fact and `derive_fact_class` its one class, written on the
`FACT_RE` line `render_fact_line` composes (TOOL-dBoundRoles-13). `render_handed_fence` fences each handed
value and `read_unfenced_lines` is the one fence walker every reader of a fact or marker line walks, so a
line quoted inside handed content is content (TOOL-dBoundRoles-38). `check_return` is the one checker of a
direct return against its role's typed `return` template, shared interface I16 (TOOL-dBoundRoles-5). Stdlib only; every text read
folds CRLF to LF and names its encoding.

The front-matter grammar: a `---` block at line 1, one `key: value` per line at COLUMN 0, values kept
RAW (a list is comma-separated on one line, the form Claude Code's own `tools:` takes). An indented,
a repeated or an unknown key is refused, because a simple parser drops an indented key without a
word and a repeated one silently keeps the last. The keys are the rows of `role-schema.toml` beside
this file, read by `load_role_schema` at import (TOOL-dBoundRoles-2): `never` is parsed by
`parse_never_entries` and graded by `check_never_entries`, `return` by `parse_return_template`, and
`render_role` closes a role with the `## Never`, `## Ceiling` and `## Return` sections
`render_role_fields` composes, then the `## Trust` block `render_trust_block` composes from its `verifies`
and the two policy keys `read_role_posture` reads (TOOL-dFurnishedOrders-5).
"""
import datetime
import functools
import hashlib
import json
import os
import pathlib
import re
import shlex
import signal
import subprocess
import tempfile
import tomllib

KIT_ROLES_VERSION = "1.47"

#: The closed `reads` vocabulary, one literal: each family and its field names. A key is
#: `<family>:<field>`, its tag `field.<family>.<field>` (TOOL-dBoundRoles-14), either spelling legal in a
#: `reads` value and a trailing `?` marking one optional. The tag index reads this assignment from the
#: committed blob, so it stays one literal.
READ_FAMILIES = {"task": ("title", "goal", "in", "out", "todo", "reuse", "acceptance", "gates"),
                 "card": ("route", "records", "classes", "read", "open", "reuse"),
                 "brief": ("prompt", "goal", "items", "acceptance", "gates", "non-goals", "limitations"),
                 # `work-order`, the destination's resolved work order, is filled only by `handoff.py render
                 # --for <role>`, never by an `--input` (TOOL-dBoundRoles-4 S1); so is `spec-drift`, what moved
                 # under the destination's spec (TOOL-aCountedHours-27)
                 "input": ("spec", "diff", "question", "prompt", "work-order", "spec-drift"),
                 # the rows an item's upstream items established, handed on by `handoff.py render --upstream`,
                 # legal only optional since only an item naming upstream items has them (TOOL-dDeclaredLoop-29)
                 "upstream": ("rows",)}
READ_KEYS = frozenset("%s:%s" % (f, n) for f, names in READ_FAMILIES.items() for n in names)
#: The brief sub-heads no role is handed, each with its reason: `check_roles.py`'s R18 refuses a sub-head
#: that is neither here nor a `brief` key above (TOOL-dTwinnedHeads-1).
UNHANDED_BRIEF_HEADS = {"Reuse": "the reuse slot hands the same matter to every role given a unit, as `task:reuse`"}

#: The reasoning-effort levels a role or a stage may take (TOOL-aOrientedCast-10). Read from Claude
#: Code 2.1.292, whose agent loader and `Workflow` `agent()` options both take these five names; the
#: integer form only the loader accepts is refused, so one level is legal on both carriers.
EFFORT_LEVELS = tuple("low medium high xhigh max".split())
#: The floor every resolved or declared level holds (TOOL-dBoundRoles-23 S5), its one spelling: a level below
#: it passes `check_effort_floor` only from a `roles.effort.*` key of the guarded policy file, and only while
#: that file's `policy-file.guard` is `owner-only`, under which the owner's terminal commit writes there.
EFFORT_FLOOR = "medium"
EFFORT_POLICY_FILE = ".governance/policy.toml"
EFFORT_POLICY_PREFIX = "roles.effort."
EFFORT_GUARD_KEY, EFFORT_GUARD_OWNER = "policy-file.guard", "owner-only"
POLICY_EFFORT_KEYS = ("default", "roles", "stages")
#: The workflows running the design review, whose stage keys the first entry holds, so `review.design.effort`
#: reaches both (TOOL-dIndexedDesign-3 S4). `closing-review` shares two of those keys and is the Build review.
DESIGN_REVIEW_WORKFLOWS = ("spec-review", "spec-write")
#: One word of a model id, a run of lower-case letters and digits (TOOL-aProfiledEffort-1):
#: `resolve_profile` splits a lower-cased id into them, and a profile's `match` entry is exactly one.
MODEL_SEGMENT_RE = re.compile(r"[a-z0-9]+")
#: The policy file's tables (TOOL-aOrientedCast-11 adds `gates`).
POLICY_TABLES = ("effort", "gates")
#: The gate manifest's file name under the tool root: the leg list the merge-bar runner reads.
GATE_MANIFEST = "gate-legs.json"

#: The only render token a role body or an overlay may carry.
MEMORY_ROOT_TOKEN = "{{MEMORY_ROOT}}"
#: The kit's repo-relative folder, a token of gov's own role bodies alone (TOOL-aStraightErrand-1 S7).
KIT_DIR_TOKEN = "{{KIT_DIR}}"
BODY_TOKENS = (MEMORY_ROOT_TOKEN, KIT_DIR_TOKEN)
TOKEN_RE = re.compile(r"\{\{[^{}]*\}\}")
FRONT_MATTER_RE = re.compile(r"---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", re.S)
CONF_LINE_RE = re.compile(
    r"^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)=(?:\"([^\"]*)\"|'([^']*)'|(\S*))(?:\s+#.*)?\s*$")
#: The playbook render's region markers. A charter rendered into a larger file sits between them,
#: and only that span is read, so an adopter's own sections around it never reach an agent.
PLAYBOOK_OPEN, PLAYBOOK_CLOSE = "<!-- gov:playbook -->", "<!-- /gov:playbook -->"
#: The practices' marker pair inside the region (PLAY-dOrderedCharter-2 S6): the rule lines sit between them,
#: each marker a whole line, so a role's tag resolves to its practice line whatever the headings say.
PRACTICES_OPEN, PRACTICES_CLOSE = "<!-- gov:practices -->", "<!-- /gov:practices -->"
#: A charter seeded before the markers holds its practices under a numbered first heading, read through
#: this pattern alone until it is reseeded.
SECTION_ONE_RE = re.compile(r"^## 1\. ")
#: A practice's rule line, `- [<tag>] <text>`; the whole line is the rule.
RULE_LINE_RE = re.compile(r"^- \[([a-z0-9][a-z0-9-]*)\] ")
#: One entry of a role's `rules` value: a tag, a trailing `?` marking it optional.
RULE_KEY_RE = re.compile(r"^[a-z0-9][a-z0-9-]*\??$")
#: The charter headings every agent type carries whole, in this order (§8 F3). `## Protocols`, a list of whole
#: documents, is none: a role is handed the sections its `slices` name instead (TOOL-dFurnishedOrders-8 S5).
CARRIED_SECTIONS = ("Facts",)
#: A backticked path ending in `.md` in the charter's `## Protocols` section: a protocol's file, whose name
#: `parse_charter` returns in `protocol_files` and the catalogue checker's R5 and R10 ban from a body.
PROTOCOL_PATH_RE = re.compile(r"`([^`\s]*\.md)`")
#: One entry of a role's `slices` value: the playbook kit's section tag of one `##` section of a document.
SLICE_TAG_RE = re.compile(r"^(?P<doc>doc\.[a-z0-9][a-z0-9-]*)#[a-z0-9][a-z0-9-]*$")
#: The `instructions.slices` values, the first the one a read of None, no policy kit, takes.
SLICE_MODES = ("handed", "pointer")
#: The line of an entry no resolver could place, and the note a render prints once for that case.
NO_RESOLVER = "no tag resolver"
NO_RESOLVER_NOTE = "doc tags unresolved: no gov_tag.py; each slice renders as its tag alone"
#: The input classes a role's `verifies` may name (TOOL-dFurnishedOrders-5 S1): the pinned artifact a reviewer
#: checks, a finding a skeptic checks, a red a tester checks. `none` alone says the role verifies nothing.
VERIFY_CLASSES = ("subject", "claim", "verdict")
#: The `roles.trust` and `roles.verifier-context` values a render takes where no policy kit answers, the one
#: place this kit types them; with one, each key's own value or catalogue default is read.
ROLE_POSTURE = ("keyed", "cold")
#: The `## Trust` block's lines (TOOL-dFurnishedOrders-5 §4): the first keyed by `roles.trust`, the next two
#: under either value, and a verifier's context line keyed by `roles.verifier-context`.
TRUST_LINES = {
    "keyed": "- Acts on: every keyed fact its work order hands it, as given (roles.trust: keyed).",
    "witnessed-only": "- Acts on: witnessed and decided facts as given; an upstream role's claimed fact is re-checked "
                      "against its source before use (roles.trust: witnessed-only)."}
TRUST_FIXED_LINES = (
    "- A claim about code counts as verified when this item read that code, or was handed it with its key.",
    "- A claimed fact guides and decides nothing: a verdict, a position, a landing or a gate rests on a "
    "re-derivation.")
CONTEXT_LINES = {
    "cold": "- Context: cold — its packet holds the artifact, the criterion and the claim, and the author's "
            "reasoning is withheld.",
    "warm": "- Context: warm — its packet may also hold the author's packet and reasoning."}
#: A v3.x charter's numbered heading, kept only to tell a pre-tag charter from an unknown doc.
SECTION_RE = re.compile(r"^## (§\d+) — ")
LEGACY_NOTE = ("%s is a pre-tag charter: it carries `## §<n> — ` headings and no practice rule tag, "
               "so no role's rules resolve and no agent type or handoff carries the charter; reseed "
               "the charter template from gov, then re-render")
HARNESS_RE = re.compile(r"^\{prefix\}/([^/{}\s]+)/([^/{}\s]+)$")
#: A `{{TOOL_ROOT}}<home>/<file>` citation, the shape `derive_kit_paths` reads (render-doc.sh:162).
TOOL_ROOT_CITE_RE = re.compile(r"\{\{TOOL_ROOT\}\}([\w.-]+)/([\w.-]+)")
#: A build slug, as `handoff.py render --build` takes it and a stand-in waiver row names it: bound
#: below the resolver, from the memory-tree kit's slug grammar (TOOL-dTotalRecall-5 S7).
#: The rendered handoff's marker line; `handoff.py` reads this one pattern (TOOL-aOrientedCast-19), every
#: reader by group name. `item=` is optional, so a marker written before it parses with `item` None; the
#: renderer always writes it, the item tag or `-` (TOOL-dBoundRoles-17 S1).
MARKER_RE = re.compile(r"^<!-- gov:handoff role=(?P<role>\S+) build=(?P<build>\S+) "
                       r"unit=(?P<unit>\S+)(?: item=(?P<item>\S+))? path=(?P<path>\S+) "
                       r"role-sha=(?P<role_sha>[0-9a-f]{12}) task-sha=(?P<task_sha>[0-9a-f]{12}) -->$", re.M)
#: A handed fact's line (TOOL-dBoundRoles-13 S3): the one grammar of the line `render_handoff` writes atop each
#: `reads` block, its key `derive_fact_key`'s and its class `derive_fact_class`'s; the hooks kit's spawn guard
#: spells it again, as a kit imports no sibling kit. A text's fact lines are read only on the lines
#: `read_unfenced_lines` yields, so a fact line quoted inside handed content is content (TOOL-dBoundRoles-38 S4).
#: The optional ` stale=<source path>@<blob12>`, or `@absent`, marks a claimed record a cited source of which moved
#: after it (TOOL-dFurnishedOrders-1 S6); a source path may hold a space, where a key may not. ` stale=unchecked`,
#: FACT_UNCHECKED, marks a claimed record nothing checked for one (TOOL-dFurnishedOrders-29 S23).
FACT_UNCHECKED = "unchecked"
FACT_RE = re.compile(r"^<!-- gov:fact key=(?P<key>\S+) class=(?P<class>witnessed|decided|claimed)"
                     r"(?: stale=(?P<stale>.+@(?:[0-9a-f]{12}|absent)|unchecked))? -->$", re.M)
#: An anchor (TOOL-dBoundRoles-24 S1): a backticked span whose text opens with a fact-key prefix `derive_fact_key`
#: writes, `blob:`, `record:` or `cmd:`, its text the group `span`. The group `key` is set only where the span is a
#: whole key of its form, `blob:<path>@<12 hex>:<lo>-<hi>`, `record:<id>@<12 hex>` or `cmd:<12 hex>:<12 hex>`; a
#: span the prefix opens with any other shape is a malformed anchor. A blob's `lo <= hi` is `check_anchors`'.
FACT_KEY_PATTERN = (r"blob:[^`\s]+@[0-9a-f]{12}:[1-9][0-9]*-[1-9][0-9]*"
                    r"|record:[^`\s]+@[0-9a-f]{12}|cmd:[0-9a-f]{12}:[0-9a-f]{12}")
ANCHOR_RE = re.compile(r"`(?P<span>(?P<key>" + FACT_KEY_PATTERN + r")|(?:blob|record|cmd):[^`]*)`")
#: The `--input` names whose value is typed on the command line rather than read from a file: each is keyed
#: `cmd:` over the fixed argv `--input`, NUL, `<name>`, which is how `derive_fact_class` tells it `claimed`.
ARGUMENT_INPUTS = ("diff", "question")
#: A record's status header whose tail carries `ratified <date>`, which classes its facts `decided`.
RATIFIED_RE = re.compile(r"^\*\*Status:\*\*.*\bratified [0-9]{4}-[0-9]{2}-[0-9]{2}\b", re.M)
#: An `item=` tag the renderer admits: `item.<step>.<name>`, the loop kit's item tag shape, its segment the
#: loop kit's `SEG`, the adopter form `item.<step>.adopter.<name>` included (TOOL-dBoundRoles-17 S3).
ITEM_VALUE_RE = re.compile(r"^item(\.[a-z0-9][a-z0-9-]*){2,}$")
#: A return's header line naming the work order it answers (TOOL-dBoundRoles-17 S4): the value
#: `derive_answers_value` writes, behind the bold key. A harness return's `answers` field is the same
#: value without the key.
ANSWERS_RE = re.compile(r"^\*\*Answers:\*\* (?P<path>\S+) task-sha=(?P<task_sha>[0-9a-f]{12})$", re.M)
ANSWERS_KEY = "**Answers:**"
#: A harness or direct return's `answers` value: `ANSWERS_RE`'s body without its bold key, derived from it
#: so the two cannot drift (TOOL-dBoundRoles-5 S1, the form TOOL-dBoundRoles-17 §4 grades `answers` by).
ANSWERS_VALUE_RE = re.compile(ANSWERS_RE.pattern.replace("^" + re.escape(ANSWERS_KEY) + " ", "^", 1))
#: The work-order legacy population's home under `<MEMORY_ROOT>/project/`, seeded once (R16), and the
#: line a seed that failed leaves at its head, the memory-tree kit's `legacy_ledger.UNARMED_LEAD`.
WORK_ORDER_LEGACY = "work-order-legacy.txt"
LEGACY_UNARMED_LEAD = "# unarmed · "
#: The owner's stand-in waiver registry under `<MEMORY_ROOT>/project/`, and the file-name tail a
#: handoff rendered by a stand-in carries before `.md` (TOOL-aOrientedCast-19).
STAND_IN_WAIVER = "role-stand-in-waiver.txt"
STAND_IN_TAIL = "-stand-in"
WAIVER_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
WAIVER_OWNER_RE = re.compile(r"^owner \S+$")
#: The governing doc's micro-format fence and one definition line inside it (TOOL-aOrientedCast-20).
MICROFORMATS_OPEN, MICROFORMATS_CLOSE = "<!-- microformats -->", "<!-- /microformats -->"
MICROFORMAT_LINE_RE = re.compile(r"^- `(.*)`$")
#: The one line an agent-type or handoff render prints with no playbook kit, so no registry ranks its
#: blocks (PLAY-dOrderedCharter-5 F4); `%s` is the resolver's refusal, which names where it looked.
UNRANKED_NOTE = "envelope — unarmed · no playbook kit, so the blocks render unranked: %s"
#: Where an agent role's type renders, repo-relative: the file whose body `render_static_block` composes.
AGENTS_REL = ".claude/agents"
#: The work-order template under a kit directory, and its slot line; a ranked section's `LEAD_SLOTS` open
#: its envelope (PLAY-dOrderedCharter-5 S2). `render_role_section` reads the template of the kit it is handed.
WORK_ORDER_REL = "templates/work-order.template.md"
WORK_ORDER_SLOT_RE = re.compile(r"<!-- slot: ([a-z-]+) -->")
WORK_ORDER_LEAD_SLOTS = ("practices",)
WORK_ORDER_TASK_RE = re.compile(r"^## Task$", re.M)
#: The record kind `work-order`, `record-kind.work-order` (TOOL-dBoundRoles-3 S6, §8 F1): its folder, its name
#: grammar, `handoff.py#derive_prompt_name`'s, its door, its required parts in order (the marker with `item=`, the
#: two sections and the five blocks of an item's task) and its readers, on the one line a grep of its name prints.
#: dTotalRecall's registry reads it when it lands.
WORK_ORDER_KIND = {"kind": "work-order", "tag": "record-kind.work-order", "folder": "<MEMORY_ROOT>/builds/<slug>/prompts/", "name": "<date>-prompt-<unit id>-<n>-<role without gov-><tail>.md", "door": "handoff.py render --item", "parts": ("<!-- gov:handoff ... item=<tag> ... -->", "## Role", "## Task", "### item", "### inputs", "### allowance", "### return", "### witness"), "readers": ("handoff.py#check_handoff", "spawn-guard.js rule 6", "check_roles.py R16")}
#: The five blocks an item's work order carries at the end of `## Task`, in order: the kind's parts after the
#: marker and the two sections, so `render_handoff` writes and `check_handoff` reads one list.
WORK_ORDER_BLOCKS = WORK_ORDER_KIND["parts"][3:]
#: The two launch blocks an item's work order carries beside them (TOOL-dWellOiledMachine-1001): the harness script
#: the item's act calls and the shell commands it may run. Apart from the five, which `check_handoff` requires, so a
#: work order rendered before them still passes `check`. They show the two values; the act's named call enforces them.
WORK_ORDER_LAUNCH_BLOCKS = ("### script", "### allow")
#: The work order's frame, shared interface I15 (TOOL-dBoundRoles-23 S1): aScoutedSeam's prompt skeleton, its
#: nine slots in order. Every block of the work-order template's `reads` fill carries one, and `derive_frame`
#: sorts that fill by it; the practices, the card's block and the opening line ahead of it carry none (§8 F5).
FRAME_SLOTS = ("role", "material", "boundaries", "population", "upstream", "contract", "added", "no-stop", "return")
#: The bound on a list the frame renders, and on a return's `list` field where no population sets one (S3,
#: §4 "The bound"), pinned from the night pass two's reuse-scout contract, "at most twelve seams" (NT-10).
FRAME_LIST_BOUND = 12
#: A `list` field's bound as a work order's `### return` block states it, and the pattern `check_return`
#: reads it back by, so the bound lives in the rendered work order and nowhere else.
RETURN_BOUND_LINE = "%s: at most %d entries"
RETURN_BOUND_RE = re.compile(r"^(?P<field>[A-Za-z][A-Za-z0-9_-]*): at most (?P<bound>[0-9]+) entries$")
#: The work order's slots an optional component fills (TOOL-dFurnishedOrders-4 S1, shared interface J4): the
#: closed set of their heads and of the states one renders in, each spelled by `render_slot` and nowhere else.
ORDER_SLOTS = ("memory", "code-notes", "legacy", "house-index", "map", "code", "problems", "bug-classes",
               "instructions")
SLOT_STATES = ("filled", "searched-empty", "not-installed", "not-seeded")
#: The code-notes slot's cap in bytes, which no policy key moves (TOOL-dFurnishedOrders-11 S2).
CODE_NOTES_BYTES = 2048
#: The bound on one read of the legacy slot, and how many of its `read` calls run at once (S3).
LEDGER_BOUND_S = 30
LEDGER_READERS = 8
#: The two typed role sets of `derive_role_set` (TOOL-dFurnishedOrders-12 S1), each slot re-checked against the role
#: files at every call; the first is the default of `memory.project-map`.
ROLE_SETS = {
    "structural-roles": ("gov-orienter", "gov-planner", "gov-architect", "gov-spec-writer", "gov-reviewer",
                         "gov-researcher"),
    "working-roles": ("gov-spec-writer", "gov-builder", "gov-tester", "gov-researcher", "gov-architect", "gov-reviewer"),
}
#: The bound on one run of the project map's renderer, whose first run may build the tag index it reads.
MAP_BOUND_S = 180
#: The bound on one run of the code record's reader, about twice its own ceiling on one derivation.
CODE_BOUND_S = 60
#: One row of the `### code` slot (TOOL-dFurnishedOrders-17 S3), a range and a name and never a body: `<path>:<line>-<end>
#: · <kind> <name> · <relation>`, the relation `def`, or `caller`, `callee` or `test` and the seed's definition, or
#: `<path> · sibling`. A path opens as no heading, marker or quote does. CODE_RELATIONS is the order rows are handed in.
CODE_ROW_RE = re.compile(r"^[^\s`#<>](?:[^\t`]*[^\s`])?(?::[0-9]+-[0-9]+ · [a-z]+ [^\s`]+ · "
                         r"(?:def|(?:caller|callee|test) [^\s`]+)| · sibling)$")
CODE_RELATIONS = ("def", "caller", "callee", "test", "sibling")
#: A spec's sub-head naming its bug classes, and one bullet of it (TOOL-dFurnishedOrders-4 S2, J5).
BUG_CLASS_HEAD = "### Bug classes"
BUG_CLASS_RE = re.compile(r"^- `([^`\s]+)`")
#: The charter's drive section heading and one drive line, `- <stage> · <role> — ` (PLAY-dOrderedCharter-6).
DRIVE_HEAD = "## Drive — "
DRIVE_LINE_RE = re.compile(r"^- \S+ · (\S+) — ")


class RolesError(Exception):
    """The one exception of this kit; its message names the file and the rule."""


#: The role kind's field declaration beside this file (TOOL-dBoundRoles-2 S1), and the closed values of
#: each row's three graded keys.
ROLE_SCHEMA = "role-schema.toml"
SCHEMA_OWNERS = ("claude", "gov")
SCHEMA_SHAPES = ("slot", "text", "list", "class", "bool", "entries", "template", "int", "tag", "choice")
SCHEMA_REQUIRED = ("every", "agent", "optional")
#: A row's key: a hyphenated word, letters and digits opening on a letter, single hyphens between them
#: (TOOL-dBoundRoles-1 S1), so `acts-as` loads and `-x`, `x-` and `x--y` do not.
SCHEMA_KEY_RE = r"[A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)*"


def load_schema_document():
    """`role-schema.toml` beside this file, parsed; RolesError, R2, naming the file where it is absent or no TOML."""
    path = pathlib.Path(__file__).absolute().parent / ROLE_SCHEMA
    try:
        with open(path, "rb") as fh:
            return tomllib.load(fh)
    except OSError as e:
        raise RolesError("%s: R2 — the role schema cannot be read — %s" % (path.as_posix(), e.strerror))
    except tomllib.TOMLDecodeError as e:
        raise RolesError("%s: R2 — the role schema is not valid TOML — %s" % (path.as_posix(), e))


def load_role_schema():
    """The `[[field]]` rows of `role-schema.toml` beside this file, in file order, each a dict holding
    `key`, `owner`, `shape`, `required` and `empty` (False unless the row says true); a `tag` row also its
    namespace word `ns`, and a `choice` row its closed set `values`, a list of strings or the name of a
    tuple constant of this module, read as that tuple (TOOL-dBoundRoles-43 S8). An absent file, one
    that is not TOML, a `[kind]` whose name is not `role`, or a row with a missing, repeated or
    out-of-set value raises RolesError naming the file, R2."""
    data = load_schema_document()
    where = (pathlib.Path(__file__).absolute().parent / ROLE_SCHEMA).as_posix()
    if not isinstance(data.get("kind"), dict) or data["kind"].get("name") != "role":
        raise RolesError("%s: R2 — [kind] name is not \"role\"" % where)
    rows, seen = data.get("field"), set()
    if not isinstance(rows, list) or not rows or not all(isinstance(r, dict) for r in rows):
        raise RolesError("%s: R2 — 'field' is not a non-empty array of tables" % where)
    out = []
    for i, r in enumerate(rows, 1):
        for name, allowed in (("owner", SCHEMA_OWNERS), ("shape", SCHEMA_SHAPES), ("required", SCHEMA_REQUIRED)):
            if r.get(name) not in allowed:
                raise RolesError("%s: R2 — field %d's %s %r is not one of %s"
                                 % (where, i, name, r.get(name), " ".join(allowed)))
        key = r.get("key")
        if not isinstance(key, str) or not re.fullmatch(SCHEMA_KEY_RE, key):
            raise RolesError("%s: R2 — field %d's key %r is not one word" % (where, i, key))
        if key in seen:
            raise RolesError("%s: R2 — field key '%s' is repeated" % (where, key))
        if not isinstance(r.get("empty", False), bool):
            raise RolesError("%s: R2 — field '%s' empty is not true or false" % (where, key))
        seen.add(key)
        row = {"key": key, "owner": r["owner"], "shape": r["shape"], "required": r["required"],
               "empty": r.get("empty", False)}
        if r["shape"] == "tag":
            if not isinstance(r.get("ns"), str) or not re.fullmatch(r"[a-z][a-z0-9-]*", r["ns"]):
                raise RolesError("%s: R2 — field '%s' is shaped tag and its ns %r is no namespace word"
                                 % (where, key, r.get("ns")))
            row["ns"] = r["ns"]
        if r["shape"] == "choice":
            values = r.get("values")
            if isinstance(values, str):
                values = globals().get(values) if re.fullmatch(r"[A-Z][A-Z0-9_]*", values) else None
            if not isinstance(values, (list, tuple)) or not values or not all(isinstance(v, str) for v in values):
                raise RolesError("%s: R2 — field '%s' is shaped choice and its values %r name no list of strings "
                                 "nor a constant of roles_lib.py holding one" % (where, key, r.get("values")))
            row["values"] = tuple(values)
        out.append(row)
    return out


#: Every front-matter key a role file may carry, in the schema's order: derived from it, never typed.
FRONT_MATTER_KEYS = tuple(r["key"] for r in load_role_schema())

#: THE OUTCOME TABLE (TOOL-dBoundRoles-26 S3, §4): each refusal arm's actor kind, a `build:<slug>` actor's kind
#: `build`, mapped to its route, whether the item goes back to the refused agent (`bounded` by `roles.retries`,
#: or `never`) and the rework draw TOOL-dDeclaredLoop-30 takes for it. Only `self` re-offers the item; every
#: other route is taken in the driver step that read the return. `load_refusal_arm` holds its keys to the
#: arm's actor kinds both ways, and `resolve_refusal_route` is its one reader.
REFUSAL_ROUTES = {"self": ("retry", "bounded", "re-dispatch"),
                  "producer": ("route-back", "never", "route-back"),
                  "driver": ("driver", "never", "re-dispatch"),
                  "owner": ("owner", "never", "none"),
                  "build": ("ask", "never", "none")}


def load_refusal_arm():
    """The `[return.refusal]` table of `role-schema.toml` beside this file (TOOL-dBoundRoles-26 S1), the arm
    every role's `return` carries, as `{"outcome", "fields", "optional", "actors"}`: `outcome` one closed-set
    value, `fields` its named fields, `actor` among them, `optional` the `(name, type, True)` triples of the
    fields the refusal breaker adds, read by `parse_return_template` (TOOL-dWellOiledMachine-1006 S1), and
    `actors` each actor form, a `<kind>:<slug>` form naming its slug by the placeholder `<slug>`. RolesError,
    R2, naming the file where the table is absent or breaks one of those shapes, or where the actor kinds are
    not `REFUSAL_ROUTES`' keys, both ways."""
    arm = (load_schema_document().get("return") or {}).get("refusal")
    where = (pathlib.Path(__file__).absolute().parent / ROLE_SCHEMA).as_posix()
    if not isinstance(arm, dict):
        raise RolesError("%s: R2 — [return.refusal] is absent, so no role's return carries the refusal arm" % where)
    outcome, fields, actors = arm.get("outcome"), arm.get("fields"), arm.get("actors")
    if not isinstance(outcome, str) or not RETURN_VALUE_RE.match(outcome):
        raise RolesError("%s: R2 — [return.refusal] outcome %r is not %s" % (where, outcome, RETURN_VALUE_RE.pattern))
    if not isinstance(fields, list) or "actor" not in fields or not all(
            isinstance(f, str) and RETURN_NAME_RE.match(f) and f != "outcome" for f in fields):
        raise RolesError("%s: R2 — [return.refusal] fields %r is no list of field names holding actor" % (where, fields))
    try:   # the template grammar wants an `outcome`, so the arm's own leads and is dropped
        optional = parse_return_template("outcome:%s, %s" % (outcome, arm.get("optional")))[1:]
    except RolesError as e:
        raise RolesError("%s: %s, in [return.refusal] optional" % (where, e))
    bad = [name for name, _kind, spare in optional if not spare or name in fields or name == "answers"]
    if bad:
        raise RolesError("%s: R2 — [return.refusal] optional names %s, which is no `<name>:<type>?` entry of a "
                         "field the arm does not already hold" % (where, ", ".join(bad)))
    if not isinstance(actors, list) or not actors or not all(
            isinstance(a, str) and re.fullmatch(r"[a-z]+(:<slug>)?", a) for a in actors):
        raise RolesError("%s: R2 — [return.refusal] actors %r is no list of <kind> or <kind>:<slug> forms"
                         % (where, actors))
    kinds = [a.split(":")[0] for a in actors]
    if sorted(kinds) != sorted(REFUSAL_ROUTES):
        raise RolesError("%s: R2 — [return.refusal] actors name the kinds %s, and REFUSAL_ROUTES routes %s"
                         % (where, ", ".join(kinds), ", ".join(REFUSAL_ROUTES)))
    return {"outcome": outcome, "fields": list(fields), "optional": optional, "actors": list(actors)}


def derive_return_arms(schema):
    """`[(arm, outcome, fields), ...]`, one per `[return.<arm>]` table of `schema`, the parsed `role-schema.toml`,
    in file order (TOOL-dFurnishedOrders-15 S1): the one factory of the arms every role's `return` carries
    beside its own template. A table declaring no `outcome` is no arm and yields nothing. RolesError, R2, naming
    the table whose `lead` is no non-empty line, whose `outcome` is no closed-set value or is another arm's, whose
    `fields` is no list of field names, or whose set for a field, the key `<field>s`, is no list of values."""
    out, held = [], {}
    for arm, table in (schema.get("return") or {}).items():
        if not isinstance(table, dict) or "outcome" not in table:
            continue
        lead, outcome, fields = table.get("lead"), table["outcome"], table.get("fields")
        if not isinstance(lead, str) or not lead.strip() or "\n" in lead or "\r" in lead:
            raise RolesError("R2 — [return.%s] lead %r is not one non-empty line" % (arm, lead))
        if not isinstance(outcome, str) or not RETURN_VALUE_RE.match(outcome):
            raise RolesError("R2 — [return.%s] outcome %r is not %s" % (arm, outcome, RETURN_VALUE_RE.pattern))
        if outcome in held:
            raise RolesError("R2 — [return.%s] outcome %s is [return.%s]'s" % (arm, outcome, held[outcome]))
        if not isinstance(fields, list) or not fields or not all(
                isinstance(f, str) and RETURN_NAME_RE.match(f) and f != "outcome" for f in fields):
            raise RolesError("R2 — [return.%s] fields %r is no list of field names" % (arm, fields))
        for key in (f + "s" for f in fields if f + "s" in table):
            if not isinstance(table[key], list) or not table[key] or not all(
                    isinstance(v, str) and v.strip() for v in table[key]):
                raise RolesError("R2 — [return.%s] %s %r is no list of values" % (arm, key, table[key]))
        held[outcome] = arm
        out.append((arm, outcome, list(fields)))
    return out


def load_return_arms():
    """`{arm: table}` of `derive_return_arms` over the kit's own schema, in its order, `optional` the refusal's
    triples as `load_refusal_arm` reads them and `[]` on every other arm. RolesError, R2, where the factory
    or `load_refusal_arm` refuses a table, an absent refusal table included, so no role renders or is checked
    without the refusal arm."""
    refusal, schema = load_refusal_arm(), load_schema_document()
    try:
        arms = derive_return_arms(schema)
    except RolesError as e:
        raise RolesError("%s: %s" % ((pathlib.Path(__file__).absolute().parent / ROLE_SCHEMA).as_posix(), e))
    return {arm: dict(schema["return"][arm], optional=refusal["optional"] if arm == "refusal" else [])
            for arm, _outcome, _fields in arms}


def load_return_fields():
    """The `(name, type, optional)` triples of the fields every role's `return` carries beside its own template
    (TOOL-dFurnishedOrders-19 S1): each `[return.<name>]` table of the kit's schema declaring no `outcome`, which
    `derive_return_arms` yields no arm for, its `fields` entries in the grammar of a role's own `return`. RolesError,
    R2, naming the table whose `fields` is no such list."""
    out = []
    for name, table in (load_schema_document().get("return") or {}).items():
        if isinstance(table, dict) and "outcome" not in table:
            try:   # the template grammar wants an `outcome`, so one leads and is dropped
                out += parse_return_template(", ".join(["outcome:none"] + list(table["fields"])))[1:]
            except (RolesError, KeyError, TypeError) as e:
                raise RolesError("R2 — [return.%s] declares no outcome, so it is a table of fields, and its `fields` "
                                 "is no list of <name>:<type>[?] entries: %s" % (name, e))
    return out


def load_return_template(value):
    """The template a return is read against: `parse_return_template`'s triples of a role's own `return` value, then
    `load_return_fields`' (TOOL-dFurnishedOrders-19 S1). RolesError, R2, as those two raise, and where the role's own
    template names one of the shared fields."""
    own, shared = parse_return_template(value), load_return_fields()
    for name, _kind, _optional in shared:
        if name in [n for n, _k, _o in own]:
            raise RolesError("R2 — return field '%s' is declared once for every role, in %s; drop it"
                             % (name, ROLE_SCHEMA))
    return own + shared


#: Where each writer class's output lives, spelled as `output` must carry it (R14) and as a rendered
#: role's ceiling names it. The product class has no single folder, so its spelling is the conf key
#: that declares its paths.
WRITE_FOLDERS = {"spec": "{{MEMORY_ROOT}}/builds/<slug>/spec/",
                 "review": "{{MEMORY_ROOT}}/builds/<slug>/reviews/",
                 "product": "ROUTED_PATHS", "records": "{{MEMORY_ROOT}}/"}
#: A `never` entry's limit and enforcer are split at the first of these (TOOL-dBoundRoles-2 S2).
NEVER_SEP = " — "
#: The stated absence of an enforcer, its reason non-empty: R13's `unenforced — <why>` spelling.
UNENFORCED_PREFIX = "unenforced — "
#: A gate-leg enforcer, the leg's manifest name after it.
LEG_PREFIX = "leg: "
#: A script enforcer's first word: a file name ending in one of these.
ENFORCER_SCRIPT_RE = re.compile(r"^[^\s/\\]+\.(?:js|py|sh)$")
#: The return template's grammar (TOOL-dBoundRoles-2 S4): a field name, a closed set's value, the named types.
RETURN_NAME_RE = re.compile(r"^[a-z][A-Za-z0-9-]*$")
RETURN_VALUE_RE = re.compile(r"^[a-z][a-z0-9-]*$")
RETURN_TYPES = ("text", "sha", "path", "list", "int")
#: How a rendered `## Return` names each named type.
RETURN_TYPE_WORDS = {"text": "text", "sha": "a sha", "path": "a path", "list": "a list", "int": "an integer"}
#: A direct return read against its template (TOOL-dBoundRoles-5 S1): a `sha` value's shape, the fenced
#: `json` block the return object is read from, the last one of the reply, and a `key: value` line naming
#: a field in the template's name grammar.
RETURN_SHA_RE = re.compile(r"^[0-9a-fA-F]{7,40}$")
RETURN_JSON_FENCE_RE = re.compile(r"^ {0,3}(`{3,})json[ \t]*\n(.*?)^ {0,3}\1[ \t]*$", re.M | re.S)
RETURN_LINE_RE = re.compile(r"^(%s):[ \t]*(.*?)[ \t]*$" % RETURN_NAME_RE.pattern[1:-1])
#: What a return establishes (TOOL-dFurnishedOrders-19): the field `[return.establishes]` declares, the `## <heading>`
#: section a return with no JSON holds instead, the kinds and the grammar of its row, `<row id> · <kind> · <text>`,
#: the loop kit's `ESTABLISH_KINDS` and row less the `- ` marker; and the field answering each handed row, its
#: section and its three answers. A rendered `## Return` names the first field's rows by `ESTABLISHES_WORDS`.
ESTABLISHES_FIELD, ESTABLISHES_HEAD = "establishes", "Establishes"
UPSTREAM_FIELD, UPSTREAM_HEAD = "upstream", "Upstream"
#: The `reads` key of the work order a prompt writer frames, one `### <key>:<unit id>` block per unit of a batch; the
#: framing fields its return carries, each `(return field, block key)`; and the field a batch's return answers its
#: units in (TOOL-dFurnishedOrders-2 S4), which `render_return_schema` shapes over the units.
WORK_ORDER_KEY = "input:work-order"
FRAMING_FIELDS = (("job", "framing:job"), ("open", "framing:open"), ("population", "framing:population"),
                  ("added", "framing:added"), ("nostop", "framing:no-stop"))
TASKS_FIELD = "tasks"
ESTABLISH_KINDS = ("seam", "criterion", "interface", "fork", "finding", "repair")
UPSTREAM_ANSWERS = ("used", "bypassed", "not-applicable")
ROW_SEP = " · "
ROW_ID_PATTERN = "^[a-z0-9][a-z0-9-]*$"
ROW_PATTERN = r"%s · (%s) · \S.*$" % (ROW_ID_PATTERN[:-1], "|".join(ESTABLISH_KINDS))
ESTABLISHES_WORDS = "a list of rows, each `<row id> · <kind> · <text>`, the kind one of %s" % ", ".join(ESTABLISH_KINDS)
#: Every JSON Schema keyword `render_return_schema` emits, which are all `check_return_schema` evaluates, and the
#: types it knows. draft-07, the agent runtime's draft.
SCHEMA_KEYWORDS = ("type", "enum", "const", "pattern", "minLength", "required", "properties", "additionalProperties",
                   "items", "maxItems", "contains", "allOf", "anyOf")
SCHEMA_TYPES = {"object": dict, "array": list, "string": str, "integer": int}
#: The schema of each named return type.
RETURN_TYPE_SCHEMAS = {"text": {"type": "string"}, "path": {"type": "string"},
                       "sha": {"type": "string", "pattern": "^[0-9a-f]{7,40}$"},
                       "list": {"type": "array"}, "int": {"type": "integer"}}
#: The blank lines at either end of a `text` value read over several lines (TOOL-dUncutBrief-2 S1). Each side holds
#: a newline, so a value on one line never matches, and the first line kept keeps its indent.
RETURN_EDGE_RE = re.compile(r"\n\s*\Z|\A\s*\n")
#: A body line carrying a limit, which belongs in `never` (R5's body arm).
PROHIBITION_RE = re.compile(r"(?i)\b(never|do not|don't|must not)\b")


def parse_never_entries(value):
    """`[(limit, enforcer)]` of a `never` value, in order: the `;`-separated entries, each split at its
    first ` — `, both halves stripped; an entry with no ` — ` has the enforcer ''."""
    out = []
    for entry in (value or "").split(";"):
        entry = entry.strip()
        if entry:
            limit, _sep, enforcer = entry.partition(NEVER_SEP)
            out.append((limit.strip(), enforcer.strip()))
    return out


def resolve_enforcer_path(tool_root, name):
    """The path of the script `name` in the tool root or one directory under it, the root first and then
    the directories in name order; None where neither holds it."""
    root = pathlib.Path(tool_root)
    if (root / name).is_file():
        return root / name
    try:
        dirs = sorted(d for d in root.iterdir() if d.is_dir())
    except OSError:
        return None
    return next((d / name for d in dirs if (d / name).is_file()), None)


def check_never_entries(value, tool_root, notes=None):
    """The defects of a `never` value against the install at `tool_root`, one string per entry that fails
    (TOOL-dBoundRoles-2 S2). Each entry's enforcer is, in this order: a script, its first word a `.js`,
    `.py` or `.sh` file `resolve_enforcer_path` finds; a gate leg, `leg: <name>`, a leg of the tool root's
    gate manifest, checked only when that manifest reads and a note appended to `notes` otherwise; or a
    stated absence, `unenforced — <why>`, its reason non-empty. An empty value, an entry with no ` — `, an
    enforcer of none of the three forms, a script no kit holds and a leg the manifest lacks each fail."""
    entries, defects, legs = parse_never_entries(value), [], False
    if not entries:
        return ["never names no limit; each entry is '<limit> — <enforcer>'"]
    for limit, enforcer in entries:
        shown = "'%s'" % (limit + (NEVER_SEP + enforcer if enforcer else ""))
        first = enforcer.split()[0] if enforcer.split() else ""
        if not limit or not enforcer:
            defects.append("never entry %s names no enforcer; write '<limit> — <enforcer>', the enforcer a "
                           "script, 'leg: <name>' or 'unenforced — <why>'" % shown)
        elif ENFORCER_SCRIPT_RE.match(first):
            if resolve_enforcer_path(tool_root, first) is None:
                defects.append("never entry %s names %s, which no kit holds: no file of that name sits in the "
                               "tool root or one directory under it" % (shown, first))
        elif enforcer.startswith(LEG_PREFIX):
            leg = enforcer[len(LEG_PREFIX):].strip()
            if legs is False:
                legs = load_gate_leg_names(tool_root)
            if not leg:
                defects.append("never entry %s names no leg after 'leg: '" % shown)
            elif legs is None:
                if notes is not None:
                    notes.append("%s cannot be read, so the never entry %s's leg is not checked"
                                 % ((pathlib.Path(tool_root) / GATE_MANIFEST).as_posix(), shown))
            elif leg not in legs:
                defects.append("never entry %s names the leg '%s', which %s does not hold"
                               % (shown, leg, (pathlib.Path(tool_root) / GATE_MANIFEST).as_posix()))
        elif enforcer.startswith(UNENFORCED_PREFIX.rstrip()) and first == "unenforced":
            if not enforcer.startswith(UNENFORCED_PREFIX) or not enforcer[len(UNENFORCED_PREFIX):].strip():
                defects.append("never entry %s states no enforcer without a reason; write 'unenforced — <why>'"
                               % shown)
        else:
            defects.append("never entry %s names an enforcer of no known form; write a script, "
                           "'leg: <name>' or 'unenforced — <why>'" % shown)
    return defects


def parse_return_template(value):
    """`[(name, type, optional)]` of a `return` template, in order (TOOL-dBoundRoles-2 S4): `type` one of
    RETURN_TYPES, or a closed set as a tuple of values, a bare word none of the named types being a set
    of one. RolesError, R2, on an empty template or entry, an entry that is not `<name>:<type>[?]`, a
    repeated name, an empty set, a value named twice in one set, or no required `outcome` whose type is
    a closed set."""
    out, names = [], set()
    entries = [e.strip() for e in (value or "").split(",")]
    if not (value or "").strip():
        raise RolesError("R2 — the return template is empty; it holds an 'outcome:<value>|<value>' entry")
    for entry in entries:
        name, sep, kind = entry.partition(":")
        name, kind = name.strip(), kind.strip()
        optional = kind.endswith("?")
        kind = kind[:-1].strip() if optional else kind
        if not sep or not RETURN_NAME_RE.match(name):
            raise RolesError("R2 — return entry %r is not '<name>:<type>[?]', the name %s"
                             % (entry, RETURN_NAME_RE.pattern))
        if name in names:
            raise RolesError("R2 — return field '%s' is named twice" % name)
        names.add(name)
        if kind in RETURN_TYPES:
            out.append((name, kind, optional))
            continue
        values = [v.strip() for v in kind.split("|")]
        if not kind or not all(values):
            raise RolesError("R2 — return field '%s' has an empty type or an empty value in its set" % name)
        for v in values:
            if not RETURN_VALUE_RE.match(v):
                raise RolesError("R2 — return field '%s' value %r is not %s" % (name, v, RETURN_VALUE_RE.pattern))
        if len(set(values)) != len(values):
            raise RolesError("R2 — return field '%s' names a value twice in its set" % name)
        out.append((name, tuple(values), optional))
    if not any(n == "outcome" and isinstance(t, tuple) and not o for n, t, o in out):
        raise RolesError("R2 — the return template holds no required 'outcome' field whose type is a closed "
                         "set of values")
    return out


def render_return_arm(table):
    """The one line naming the arm of `table`, a `[return.<arm>]` table, under a role's `## Return`
    (TOOL-dFurnishedOrders-15 S1): its `lead`, its `outcome: <value>`, then each field, `one of` its set where the
    table holds one under `<field>s`, else `text`. `optional` fields are not named: a hook writes them, no role does.
    A table with a `row-kind` takes one more line, the row a role that finishes declares and the arm's `note`
    (TOOL-dFurnishedOrders-7 S2, S3)."""
    fields = ["%s (%s)" % (f, "one of " + ", ".join(table[f + "s"]) if f + "s" in table else "text")
              for f in table["fields"]]
    line = "Or %s, returning outcome: %s; %s." % (table["lead"], table["outcome"], "; ".join(fields))
    if "row-kind" not in table:
        return line
    return "%s\n\nWhere you finish instead, declare it in `%s` as a `%s` row, its text `%s`. %s" % (
        line, ESTABLISHES_FIELD, table["row-kind"], table["row-text"], table["note"])


def check_return_arm(obj, arm, table):
    """The defect lines of a return object `obj` read against the arm `arm` of `table`; `[]` for a valid one. Each
    field absent or not a non-empty string, a value outside the field's set, `<field>s`, and a free value spelling
    the record's separator ` · ` or a line break, is one line naming the field."""
    defects = []
    for name in table["fields"]:
        value, forms = obj.get(name), table.get(name + "s")
        shown = json.dumps(value, ensure_ascii=False)[:80]
        if not isinstance(value, str) or not value.strip():
            defects.append("%s — the %s arm's %s is absent or empty" % (name, arm, name))
        elif forms:
            if derive_form_kind(value, forms) is None:
                defects.append("%s — %s is none of %s" % (name, shown, ", ".join(forms)))
        elif " · " in value or "\n" in value or "\r" in value:
            defects.append("%s — %s spells the record's separator ' · ' or a line break; it is one line"
                           % (name, shown))
    return defects


#: A repair's text (TOOL-dFurnishedOrders-7 S1): the fact as handed, the fact as found and the key of what was read,
#: `check_repair_fields` grading each value.
REPAIR_RE = re.compile(r"handed=(?P<handed>.*?) · found=(?P<found>.*) · read=(?P<read>.*)", re.S)
REPAIR_FIELDS = ("handed", "found", "read")


def check_repair_fields(fields):
    """The defect lines of a repair's three values, each opening with its field's name: a `handed` or `read` that is no
    whole `FACT_KEY_PATTERN` key, a `blob:` range running backwards included, and a `found` that is empty or not one line, or
    spells the ` · ` separator or the ` → ` pointer arrow, either of which would split the ask row it is filed in."""
    defects = []
    for name in ("handed", "read"):
        value = fields.get(name)
        whole = isinstance(value, str) and re.fullmatch(FACT_KEY_PATTERN, value)
        if whole and value.startswith("blob:"):
            lo, hi = value.rsplit(":", 1)[1].split("-")
            whole = int(lo) <= int(hi)
        if not whole:
            defects.append("%s — %s is no fact key: blob:<path>@<12 hex>:<lo>-<hi>, record:<id>@<12 hex> or "
                           "cmd:<12 hex>:<12 hex>" % (name, json.dumps(value, ensure_ascii=False)[:80]))
    found = fields.get("found")
    if not isinstance(found, str) or not found.strip() or len(found.splitlines()) != 1 or ROW_SEP in found or " → " in found:
        defects.append("found — %s is not one non-empty line free of ' · ' and ' → '"
                       % json.dumps(found, ensure_ascii=False)[:80])
    return defects


def parse_repair_line(text):
    """`{"handed", "found", "read"}` of a repair's text, `handed=<key> · found=<one line> · read=<key>`
    (TOOL-dFurnishedOrders-7 S1), the one reader of that grammar. RolesError naming the field that is absent or that
    `check_repair_fields` refuses."""
    text = str(text)
    m = REPAIR_RE.fullmatch(text)
    if not m:
        gone = next((f for f in REPAIR_FIELDS if not re.search(r"(?:^| · )%s=" % f, text)), REPAIR_FIELDS[0])
        raise RolesError("%s — the repair %s is not `handed=<key> · found=<one line> · read=<key>`"
                         % (gone, json.dumps(text, ensure_ascii=False)[:80]))
    fields = dict(m.groupdict(), found=m.group("found").strip())
    defects = check_repair_fields(fields)
    if defects:
        raise RolesError("; ".join(defects))
    return fields


def check_refusal_arm(obj, arm=None):
    """The defect lines of a refused return object `obj` read against the refusal arm (TOOL-dBoundRoles-26 S2),
    `arm` `load_refusal_arm`'s when None; `[]` for a valid refusal. `check_return_arm`'s lines, an `actor` none of
    the arm's forms and a `<kind>:<slug>` form's slug off `SLUG_RE` among them, then one line for an `optional`
    field that is present and `check_return_value` refuses; an absent optional field is no defect."""
    arm = arm or load_refusal_arm()
    defects = check_return_arm(obj, "refusal", arm)
    for name, kind, _optional in arm["optional"]:
        if name in obj:
            defects += check_return_value(name, kind, obj[name], ".")
    return defects


def derive_form_kind(value, forms):
    """The kind of `value` under `forms`, an arm field's set: the form itself for a bare one, `<kind>` for
    `<kind>:<slug>` whose slug matches `SLUG_RE`; None for any other value."""
    for form in forms:
        kind, sep, _slug = form.partition(":")
        if (not sep and value == form) or (sep and value.startswith(kind + ":")
                                           and SLUG_RE.match(value[len(kind) + 1:])):
            return kind
    return None


def render_role_fields(keys, gates=()):
    """The `## Never`, `## Ceiling` and `## Return` sections of a role's front matter `keys`
    (TOOL-dBoundRoles-2 S6), the gate legs `gates` granted it. `## Never` and `## Return` render only
    where their key is non-empty; the ceiling always renders, an absent value as `none`. `## Return` names the
    fields of `load_return_template`, the shared ones after the role's own (TOOL-dFurnishedOrders-19 S1), and closes
    with `render_return_arm`'s line for each of `load_return_arms`', the arms every role carries
    (TOOL-dFurnishedOrders-15 S1)."""
    out = []
    entries = parse_never_entries(keys.get("never", ""))
    if entries:
        lines = []
        for limit, enforcer in entries:
            if enforcer.startswith(UNENFORCED_PREFIX):
                lines.append("- %s — unenforced: %s" % (limit, enforcer[len(UNENFORCED_PREFIX):].strip()))
            else:
                lines.append("- %s — enforced by %s" % (limit, enforcer) if enforcer else "- %s" % limit)
        out.append("## Never\n\n" + "\n".join(lines))
    writes = keys.get("writes") or "none"
    folder = WRITE_FOLDERS.get(writes)
    out.append("## Ceiling\n\n- tools: %s\n- writes: %s\n- gate legs: %s" % (
        keys.get("tools") or "none", writes + (", in " + folder if folder else ""),
        ", ".join(gates) if gates else "none"))
    if keys.get("return"):
        fields = []
        for name, kind, optional in load_return_template(keys["return"]):
            what = ESTABLISHES_WORDS if name == ESTABLISHES_FIELD else \
                "one of " + ", ".join(kind) if isinstance(kind, tuple) else RETURN_TYPE_WORDS[kind]
            fields.append("%s (%s%s)" % (name, what, ", optional" if optional else ""))
        out.append("\n\n".join(["## Return", "Return one object holding these fields, in this order: %s."
                                % "; ".join(fields), *map(render_return_arm, load_return_arms().values())]))
    return "\n\n".join(out)


def parse_role_verifies(value):
    """The input classes a role's raw `verifies` value names, comma-separated, in order; `[]` for `none`, an
    empty value and None, so a role with classes is a verifier (TOOL-dFurnishedOrders-5 S1). A `subject-reads`
    value has the same grammar and is read here too, its entries `input:` slots (TOOL-dFurnishedOrders-22), a group
    of them joined by `|` kept as the one entry it is written as (TOOL-dFurnishedOrders-32)."""
    entries = [e.strip() for e in (value or "").split(",") if e.strip()]
    return [] if entries == ["none"] else entries


def check_role_verifies(value):
    """The defect of a non-empty raw `verifies` value, or None: an entry outside VERIFY_CLASSES, `none` beside a
    class among them, or a class named twice."""
    entries = parse_role_verifies(value)
    if (value or "").strip() and (any(e not in VERIFY_CLASSES for e in entries) or len(set(entries)) != len(entries)
                                  or not entries and value.strip() != "none"):
        return "verifies '%s' is not none, nor a list of distinct classes of %s" % (value, " ".join(VERIFY_CLASSES))
    return None


def check_role_subject(keys):
    """The defects of a role's `subject-reads` against its own `verifies` and `reads`, front matter `keys`
    (TOOL-dFurnishedOrders-22 S2): a verifier declaring no slot, a slot on a role that verifies nothing, and an
    entry that is no `input:` key, that `reads` does not list or that is named twice. An entry may be a group, two
    or more slots joined by `|` that name one subject, the first the work order hands: each member is held to the
    same three, and a group of fewer than two is a defect (TOOL-dFurnishedOrders-32 S1). `[]` where either field
    is absent, which R2 names."""
    if not keys.get("verifies") or not keys.get("subject-reads"):
        return []
    classes, entries = parse_role_verifies(keys["verifies"]), parse_role_verifies(keys["subject-reads"])
    reads = {parse_read_key(e)[0] for e in keys.get("reads", "").split(",")}
    out = []
    if classes and not entries:
        out.append("subject-reads '%s' is a verifier with no subject slot: verifies '%s' and no input it re-checks"
                   % (keys["subject-reads"], keys["verifies"]))
    if entries and not classes:
        out.append("subject-reads '%s' is a subject slot on a role that verifies nothing" % keys["subject-reads"])
    seen = set()
    for entry in entries:
        members, where = entry.split("|"), ""
        if len(members) > 1:
            where = " of the group '%s'" % entry
            named = [m for m in members if m]
            if len(named) < 2:
                out.append("subject-reads entry '%s' is a group of %s member: a group joins two or more slots by '|'"
                           % (entry, "one" if named else "no"))
                members = named
        for slot in members:
            if not slot.startswith("input:"):
                out.append("subject-reads entry '%s'%s is no 'input:<slot>' key, the spelling of a work order's heading"
                           % (slot, where))
            elif slot not in reads:
                out.append("subject-reads entry '%s'%s is a slot the role's reads does not list" % (slot, where))
            if slot in seen:
                out.append("subject-reads entry '%s'%s is named twice" % (slot, where))
            seen.add(slot)
    return out


def read_role_posture(root):
    """`(roles.trust, roles.verifier-context)` in the repository at `root`, each its catalogue default where
    unset; with no policy kit, which `read_policy_setting` notes, ROLE_POSTURE (TOOL-dFurnishedOrders-5 S3)."""
    return (read_policy_setting("roles.trust", root, with_default=True) or ROLE_POSTURE[0],
            read_policy_setting("roles.verifier-context", root, with_default=True) or ROLE_POSTURE[1])


def render_trust_block(keys, trust, context):
    """The `## Trust` block of a role's front matter `keys` under the two policy values (TOOL-dFurnishedOrders-5
    S2): what the role acts on as given, when a claim counts as verified, and what it verifies, a verifier's
    context line last. RolesError naming the key for a value it holds no line for."""
    for key, value, lines in (("roles.trust", trust, TRUST_LINES), ("roles.verifier-context", context, CONTEXT_LINES)):
        if value not in lines:
            raise RolesError("%s — the value %r is not one of %s" % (key, value, " ".join(lines)))
    classes = parse_role_verifies(keys.get("verifies"))
    said = (["- Verifies: %s — re-checks its subject, and only its subject." % ", ".join(classes),
             CONTEXT_LINES[context]] if classes else ["- Verifies: none."])
    return "## Trust\n\n" + "\n".join([TRUST_LINES[trust], *TRUST_FIXED_LINES, *said])


def derive_allowance(declaration, slug, granted, memory_root, routed):
    """The allowance of an item's work order as repo-relative path prefixes, in order (TOOL-dBoundRoles-3 S3, §4
    "The allowance"), from `declaration`, the loop kit's `declaration` verb's answer: `[]` for `none`; for `spec`,
    `review` and `records` the class's `WRITE_FOLDERS` folder, its `{{MEMORY_ROOT}}` the conf's `memory_root` and
    `<slug>` the render's build; for `product` each path of `granted`, the caller's `--allowance` values, once,
    each under an entry of `routed`, the conf's `ROUTED_PATHS` value, by that key's grammar: an entry ending `/`
    covers itself and every path under it, any other entry names one file. RolesError naming the item and the
    class or the path for an allowance outside `WRITE_FOLDERS` and `none`, a `product` item granted no path, a
    path granted to any other class, and a granted path that is empty, absolute, climbs through `..` or sits
    under no entry."""
    tag, allowance, granted = declaration.get("tag"), declaration.get("allowance"), list(granted or ())
    if allowance != "none" and allowance not in WRITE_FOLDERS:
        raise RolesError("the item %s declares the allowance %r, which is none of none, %s"
                         % (tag, allowance, ", ".join(WRITE_FOLDERS)))
    if allowance != "product":
        if granted:
            raise RolesError("--allowance %s: the item %s's allowance is the %s class, which takes no granted "
                             "path; only a product item does" % (granted[0], tag, allowance))
        return [] if allowance == "none" else [
            WRITE_FOLDERS[allowance].replace(MEMORY_ROOT_TOKEN, memory_root).replace("<slug>", slug)]
    if not granted:
        raise RolesError("the item %s's allowance is the product class, which takes only the paths the dispatch "
                         "grants: pass --allowance <path> once per path of the unit's --dispatch --writes set" % tag)
    entries = [e[2:] if e.startswith("./") else e for e in (routed or "").split()]
    out = []
    for path in granted:
        p = path.replace("\\", "/")
        p = p[2:] if p.startswith("./") else p
        if not p or p.startswith(("/", "~")) or re.match(r"^[A-Za-z]:", p) or ".." in p.split("/"):
            raise RolesError("--allowance %s is not a repo-relative path inside the repository" % path)
        if not any(p == e or (e.endswith("/") and (p == e.rstrip("/") or p.startswith(e))) for e in entries):
            raise RolesError("--allowance %s sits under no ROUTED_PATHS entry (%s): an allowance reaches no path "
                             "outside the routed paths" % (path, " ".join(entries) or "none declared"))
        if p not in out:
            out.append(p)
    return out


# >>> resolve_kit_dir — canonical copy: resolve_kit_dir.py in gov's lib dir (byte-identical; gated)
def resolve_kit_dir(home, anchor, here):
    """The directory holding <anchor> of the kit gov homes at <tool root>/<home>, in THIS install.

    1. receipt — a `.governance/install.json` row whose `path` exists inside this tree and whose
       `source` ends in <home>/<anchor>, or a `rendered` row whose `source`, its template, sits
       directly under <home>/ and whose `path` names a file <anchor>. The only record of a RENAMED
       kit dir: no probe finds a memory-recall kit an adopter homed at `scripts/recall/`.
    2. probe — <here>/<home>/<anchor>, then <here>/../<home>/<anchor>.
    3. refuse — LookupError naming the three places looked; never a guessed prefix.
    A receipt row whose path escapes the tree or does not exist is skipped, never followed.
    """
    import json
    import pathlib
    here = pathlib.Path(here).absolute()  # never resolve(): a junction must not move it
    root = next((d for d in (here, *here.parents) if (d / ".git").exists()), here)
    receipt = root / ".governance" / "install.json"
    try:
        rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        rows = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("path"):
            continue
        src = str(row.get("source") or "").split("/")
        made = row.get("role") == "rendered" and str(row["path"]).split("/")[-1] == anchor
        if src[-2:] != [home, anchor] and not (made and src[-2:-1] == [home]):
            continue
        hit = (root / str(row["path"])).absolute()
        if hit.is_file() and root in hit.parents and ".." not in hit.parts:
            return hit.parent
    probes = (here / home, here.parent / home)
    for cand in probes:
        if (cand / anchor).is_file():
            return cand
    raise LookupError("no %s kit holding %s in this install: looked in %s, %s and %s" % (
        home, anchor, receipt.as_posix(), probes[0].as_posix(), probes[1].as_posix()))
# <<< resolve_kit_dir


# >>> derive_rel_path -- canonical copy: rel_path.py in the gov lib dir (byte-identical; gated)
def derive_rel_path(path, root):
    """<path> relative to <root>, joined with "/"; the absolute path where no relative one exists, as
    between two Windows drives.

    An answer that is absolute, or whose first segment is "..", names nothing under <root>: a caller that
    keeps only the paths under it tests both.
    """
    import os
    try:
        rel = os.path.relpath(path, root)
    except ValueError:
        rel = os.path.abspath(path)
    return rel.replace(os.sep, "/")
# <<< derive_rel_path


def load_slug_pattern(build, flags=0):
    """A pattern whose slug is the memory-tree kit's slug grammar's (TOOL-dTotalRecall-5 S7), `build`
    taking that grammar: found through the resolver above, which this kit requires, and bound at first
    use, so importing this library resolves no conf and reads no policy."""
    import sys  # noqa: PLC0415 — only the sibling kit's path needs it
    kit = str(resolve_kit_dir("memory-tree", "id_grammar.py", pathlib.Path(__file__).resolve().parent))
    if kit not in sys.path:
        sys.path.append(kit)
    import id_grammar  # noqa: PLC0415 — the sibling kit, reached through the resolver above
    return id_grammar.SlugPattern(build, flags)


SLUG_RE = load_slug_pattern(lambda g: g.BUILD_SLUG_RE.pattern)


# >>> render_envelope — canonical copy: envelope.py in the gov lib dir (byte-identical; gated)
def render_envelope(doc, level, direction, body):
    """`body` between the opener and the closer naming `doc`; an empty body renders the two lines alone."""
    if body and not body.endswith("\n"):
        body += "\n"
    return "[%s · Level %d · %s]\n%s[/%s]\n" % (doc, level, direction, body, doc)


def read_envelopes(text):
    """Each whole line of `text` that is an envelope line, in order: `(line number, "open", doc, level,
    direction)` for an opener and `(line number, "close", doc, None, None)` for a closer."""
    import re
    opener = re.compile(r"^\[([^\[\]/][^\[\]]*?) · Level (\d+) · ([^\]]*)\]$")
    closer = re.compile(r"^\[/([^\[\]]+)\]$")
    found = []
    for n, line in enumerate(text.replace("\r\n", "\n").split("\n"), 1):
        m = opener.match(line)
        if m:
            found.append((n, "open", m.group(1), int(m.group(2)), m.group(3)))
            continue
        m = closer.match(line)
        if m:
            found.append((n, "close", m.group(1), None, None))
    return found
# <<< render_envelope


# The marker-region factory (TOOL-dLinkedLibrary-18 S6), INLINED byte-identically from the canonical
# copy named on its marker line and gated by the resolve-python self-test's parity table: the charter's
# playbook and practices regions and the microformats fence here, and `check_roles.py`'s catalogue
# region through this module.
# >>> region_py -- canonical copy: region.py in the gov lib dir (byte-identical; gated)
import collections


class RegionError(ValueError):
    """A marker region refused. `rule` is `absent`, `malformed`, `count`, `order`, `nesting`,
    `orphan`, `unclosed`, `crossed`, `mismatched` or `body`; the message names the marker and the rule, and a
    reader with a fallback for an absent region keeps it by catching the `absent` rule."""

    def __init__(self, message, rule):
        super().__init__(message)
        self.rule = rule


class Span(collections.namedtuple("Span", "family name open close depth")):
    """One span of a marker family: the family's index in the list given, its name, the 0-based
    open and close line indexes, and its depth, 1 for an outermost span."""
    __slots__ = ()


def check_marker_line(line, mark, labelled=False):
    """True when `line`, ONE trailing CR stripped, is the marker `mark`: equal to it, or, `labelled`,
    `mark`, one space and any text. One CR, never all of them: awk's `sub(/\\r$/, "")` removes one."""
    line = line[:-1] if line.endswith("\r") else line
    return line == mark or (labelled and line.startswith(mark + " "))


def scan_pair(lines, open_mark, close_mark, labelled=False):
    """`(o, c)`, the 0-based indexes of the one open and the one close marker line of `lines`, the
    close after the open; RegionError naming the marker and the rule otherwise."""
    found = {open_mark: [], close_mark: []}
    for i, line in enumerate(lines):
        hit = [m for m in found if check_marker_line(line, m, labelled)]
        if hit:
            found[hit[0]].append(i)
            continue
        bare = line[:-1] if line.endswith("\r") else line
        for m in found:
            if bare.startswith(m):
                raise RegionError("line %d: %r begins with the marker %r and is not it, so it is a "
                                  "malformed marker" % (i + 1, bare, m), "malformed")
    opens, closes = found[open_mark], found[close_mark]
    if not opens and not closes:
        raise RegionError("no %r / %r marker pair" % (open_mark, close_mark), "absent")
    if len(opens) != 1 or len(closes) != 1:
        raise RegionError("%d %r and %d %r marker line(s), where a pair is exactly one of each"
                          % (len(opens), open_mark, len(closes), close_mark), "count")
    if closes[0] < opens[0]:
        raise RegionError("the %r marker at line %d precedes its open %r at line %d"
                          % (close_mark, closes[0] + 1, open_mark, opens[0] + 1), "order")
    return opens[0], closes[0]


def read_region(text, open_mark, close_mark, labelled=False):
    """The lines of `text` between its one marker pair, as split on newline; RegionError otherwise."""
    lines = text.split("\n")
    o, c = scan_pair(lines, open_mark, close_mark, labelled)
    return lines[o + 1:c]


def set_region(text, open_mark, close_mark, body, labelled=False):
    """`text` with `body` written between its one marker pair, both marker lines and every byte
    outside them kept; RegionError, before any write, otherwise. `body` is the text from the open
    line's newline to the close line: `""` writes no line, and a body not ending in a newline gets one.
    A body line that begins with either marker, the prefix `scan_pair` reads as a marker or a MALFORMED
    one, is refused under the rule `body`, naming it, since the write would leave a pair no later read
    accepts."""
    lines = text.split("\n")
    o, c = scan_pair(lines, open_mark, close_mark, labelled)
    for i, line in enumerate(body.split("\n")):
        for m in (open_mark, close_mark):
            if line.startswith(m):
                raise RegionError("body line %d: %r begins with the marker %r, so the written region would "
                                  "hold a marker line" % (i + 1, line, m), "body")
    if body and not body.endswith("\n"):
        body += "\n"
    return "\n".join(lines[:o + 1]) + "\n" + body + "\n".join(lines[c:])


def scan_regions(text, open_mark, close_mark, labelled=False):
    """`[(o, c), ...]`, every pair of a repeated, non-nested region in file order; RegionError on a
    malformed marker, an open inside another, a close with none open, or an open never closed."""
    pairs, at = [], None
    for i, line in enumerate(text.split("\n")):
        bare = line[:-1] if line.endswith("\r") else line
        if check_marker_line(line, open_mark, labelled):
            if at is not None:
                raise RegionError("line %d: %r opens inside another, opened at line %d"
                                  % (i + 1, open_mark, at + 1), "nesting")
            at = i
        elif check_marker_line(line, close_mark, labelled):
            if at is None:
                raise RegionError("line %d: %r closes with none open" % (i + 1, close_mark), "orphan")
            pairs.append((at, i))
            at = None
        elif bare.startswith(open_mark) or bare.startswith(close_mark):
            raise RegionError("line %d: %r begins with a marker and is not one, so it is a malformed "
                              "marker" % (i + 1, bare), "malformed")
    if at is not None:
        raise RegionError("line %d: %r is never closed" % (at + 1, open_mark), "unclosed")
    return pairs


def scan_family(text, families):
    """`[Span, ...]` in file order: every span of the marker families given, each family
    `(open_lead, close_lead, tail)`, a marker being its lead, a name of `[A-Za-z0-9_.-]`, then `tail`
    exactly, or with `tail` None nothing or a space and any text. Spans nest by depth across every
    family; RegionError on a malformed marker, an orphan close, an unclosed open, a crossed pair and a
    close naming another name."""
    allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_.-")
    stack, spans = [], []
    for i, line in enumerate(text.split("\n")):
        bare = line[:-1] if line.endswith("\r") else line
        for f, (open_lead, close_lead, tail) in enumerate(families):
            closing = bare.startswith(close_lead)
            if not closing and not bare.startswith(open_lead):
                continue
            rest = bare[len(close_lead if closing else open_lead):]
            n = 0
            while n < len(rest) and rest[n] in allowed:
                n += 1
            name, after = rest[:n], rest[n:]
            if tail is None:
                bad = after != "" and not after.startswith(" ")
            else:
                bad = after != tail
            if not name or bad:
                raise RegionError("line %d: %r begins with the marker %r and is not one, so it is a "
                                  "malformed marker" % (i + 1, bare, close_lead if closing else open_lead),
                                  "malformed")
            if not closing:
                stack.append((f, name, i))
            elif not stack:
                raise RegionError("line %d: %r closes with none open, an orphan close" % (i + 1, bare),
                                  "orphan")
            elif stack[-1][:2] != (f, name):
                held = [s for s in stack if s[:2] == (f, name)]
                if held:
                    raise RegionError("line %d: %r closes across %r opened at line %d, a crossed pair"
                                      % (i + 1, bare, families[stack[-1][0]][0] + stack[-1][1],
                                         stack[-1][2] + 1), "crossed")
                raise RegionError("line %d: %r closes, but the open one is %r at line %d, a close "
                                  "naming another name" % (i + 1, bare, families[stack[-1][0]][0]
                                                           + stack[-1][1], stack[-1][2] + 1),
                                  "mismatched")
            else:
                f0, name0, at = stack.pop()
                spans.append(Span(f0, name0, at, i, len(stack) + 1))
            break
    if stack:
        f, name, at = stack[-1]
        raise RegionError("line %d: %r is never closed, an unclosed open"
                          % (at + 1, families[f][0] + name), "unclosed")
    return sorted(spans, key=lambda s: s.open)
# <<< region_py


def read_cap_answer(request, root, kit_dir):
    """`(value, mode, rule)` the policy kit answers for ONE census cap (TOOL-dGroundRules-9), `request`
    in its CLI grammar, `<cap>[=default:<n>]`, read in the repository at `root`. The kit is found by
    `resolve_kit_dir` from `kit_dir`, and its caps script, run as a process with `resolve --explain` for at most
    CODE_BOUND_S, answers: a value is the policy file's where it sets one, else what was handed in, None for a
    family. No kit, a run that fails, and a run that prints no row or no rule each answer the handed-in value
    under `refuse`, as before that unit, the rule saying why. It calls `run_bounded` itself, since the row comes
    on stdout and the rule on stderr (TOOL-dFurnishedOrders-42 S7).
    The roles kit's reach into the policy kit's caps, which `check_roles` and `handoff` share; a policy
    key is read through `read_policy_setting` instead."""
    import sys
    cap, _eq, how = request.partition("=")
    held = int(how.split(":", 1)[1]) if how.startswith("default:") else None
    try:
        script = resolve_kit_dir("policy", "budgets.py", kit_dir) / "budgets.py"
    except LookupError as exc:
        return held, "refuse", "no policy kit answered: %s; a breach refuses as before" % exc
    env = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "PYTHONIOENCODING": "utf-8"}
    try:
        status, out, err = run_bounded([sys.executable, str(script), "resolve", "--explain", request], str(root),
                                       CODE_BOUND_S, env=env)
    except OSError as exc:
        status, why = None, "%s did not run: %s" % (script.name, str(exc).split("\n")[0])
    else:
        said = [ln.strip() for ln in err.splitlines() if ln.strip()]
        why = "%s passed its %s s bound" % (script.name, CODE_BOUND_S) if status == "TIMEOUT" \
            else said[-1] if status and said else "%s exited %s with no row and rule for %s" % (script.name, status, cap)
    if status == 0:
        row = next((r for r in (ln.split("\t") for ln in out.splitlines()) if len(r) == 4 and r[0] == cap), None)
        rule = next((ln.split(" · ")[1] for ln in said if ln.startswith("budgets: %s · " % cap)), None)
        if row and rule and re.fullmatch(r"-|[0-9]+", row[1]):
            return None if row[1] == "-" else int(row[1]), row[2], rule
    return held, "refuse", "the policy reader refused: %s; a breach refuses as before" % why


def render_warn_marker(subject, detail):
    """The marker line the gate runner reads on the line after a size warning, `gate-warn`, `size`, the subject and the
    detail, tab-separated, each TAB, CR or LF inside a field written as a space: the policy kit's own
    `render_warn_marker` spelled again, since a kit imports no sibling kit (TOOL-dFurnishedOrders-42 S7). Arm 76 of
    `adopt-roles.test.sh` compares the two."""
    subject, detail = (re.sub(r"[\t\r\n]", " ", str(text)) for text in (subject, detail))
    return "gate-warn\tsize\t%s\t%s" % (subject, detail)


#: The policy kit's refusal of a key whose catalogue row carries a derived default, its `DERIVED_WHY`
#: (the policy kit's `policy.py#DERIVED_WHY`) spelled again, since a kit imports no sibling kit, under the
#: name the playbook kit spells it: a key refused with it is unset (TOOL-dBoundRoles-21 §8 F8).
POLICY_DERIVED_LINE = "a derived default no reader computes yet"
#: Each `(key, root)` read this process, mapped to `(value, source)`, `(None, None)` for an unset key, so
#: a key is read once per process and root (TOOL-dBoundRoles-21 §8 F7); under None, the one note printed
#: when no policy kit answers.
_POLICY_ANSWERS = {}


def read_policy_setting(key, root, with_default=False):
    """The value of the policy key `key` in the repository at `root`, or None where it is unset
    (TOOL-dBoundRoles-21 S1). It runs `<policy kit>/policy.py get <key> --json` in `root`, the kit found
    through `resolve_kit_dir` from this file's own directory, since a kit imports no sibling kit, so `get`
    reads the landed revision. A `source` of `file` or `last-valid` answers the `value`; `default`
    answers None, or the value under `with_default`. A refusal whose stderr carries POLICY_DERIVED_LINE
    is an unset key, None in both forms; any other refusal raises RolesError naming the key and the
    reader's line. No policy kit answers None for every key and prints one note on stderr. Each key is
    read once per process and root, its answer kept in `_POLICY_ANSWERS`.

    WHAT THIS DOES NOT CHECK: that POLICY_DERIVED_LINE still equals the policy kit's `DERIVED_WHY`, a
    reword there turning every unset key into a refusal; nor which row a derived refusal names."""
    import sys
    at = (key, pathlib.Path(root).absolute().as_posix())
    if at not in _POLICY_ANSWERS:
        try:
            kit = resolve_kit_dir("policy", "policy.py", pathlib.Path(__file__).absolute().parent)
        except LookupError as exc:
            if None not in _POLICY_ANSWERS:
                _POLICY_ANSWERS[None] = str(exc)
                print("roles: note — no policy kit answers, so every roles.effort and roles.model key "
                      "reads unset: %s" % exc, file=sys.stderr)
            return None
        text, why = run_slot_reader([kit / "policy.py", "get", key, "--json"], root, CODE_BOUND_S)
        if why is None:
            try:
                hit = json.loads(text)
                _POLICY_ANSWERS[at] = (hit["value"], hit["source"])
            except (ValueError, KeyError, TypeError):
                raise RolesError("%s — the policy reader printed no value and source: %r" % (key, text))
        elif POLICY_DERIVED_LINE in why:
            _POLICY_ANSWERS[at] = (None, None)
        else:
            raise RolesError("%s — the policy reader refused: %s" % (key, why))
    value, source = _POLICY_ANSWERS[at]
    if value is None or not (with_default or source in ("file", "last-valid")):
        return None
    return value


#: TOOL-dBoundRoles-11 S5: the question kinds the owner-question reader answers, and the answer words.
OWNER_QUESTION_KEY = "run.on-owner-question"
OWNER_QUESTION_KINDS = ("fork", "owner-gate", "ratification", "owner-write", "refusal")
OWNER_QUESTION_ANSWERS = ("resolve", "park-item", "park-build", "stop-run", "owner", "choose-ending")
#: The endings best effort chooses among once the build's rework budget is spent (TOOL-dBoundRoles-26 S5, §8 F3),
#: ranked most work kept first: the key's three ending values, in this order.
OWNER_ENDINGS = OWNER_QUESTION_ANSWERS[1:4]


#: TOOL-dFurnishedOrders-16 S1: the policy key of the owner's posture, the member a value adds that says the owner is
#: asked live, and the bound in seconds on the posture read, a sibling kit's verb run as a process. PINNED 2026-12-23 by
#: fork F1 of the spec of TOOL-dFurnishedOrders-34. It stands above the verb's own fetch, which the unattended driver ends
#: at its `REMOTE_BOUND`: a lower figure cuts off a slow remote's answer, and inside a run an unread posture is away. So it
#: ends only a verb that is itself stuck, and it is revisited when `REMOTE_BOUND` moves.
ATTENDANCE_KEY, ASK_LIVE, ATTENDANCE_BOUND = "attendance", "ask-live", 120
#: TOOL-dFurnishedOrders-28 S3: the bound in seconds on the turn read. PINNED 2026-12-23 by its spec's fork F2, and
#: revisited by the hung read of arm 41 of `adopt-roles.test.sh`.
TURNS_BOUND = 10
#: A machine path or a remote's address inside a cause `derive_attended` writes into a committed record, each masked
#: whole (TOOL-dFurnishedOrders-73 S13). A rooted path, opened by a drive, a slash or two backslashes, runs over its
#: spaces to the next comma, semicolon or quote, or a colon no slash follows, and stops before ` and ` where another
#: rooted path opens. It errs toward masking: words after an unquoted path with no mark between go with it.
CAUSE_PATH_RE = re.compile(
    r"\S*@\S*|(?:\S*:[\\/]|(?<![\w\\.])\\\\+(?=\w)|(?<![\w.])/(?=\S))\S*"
    r"(?:(?<![,;:'\"`)])(?: (?!and (?:[A-Za-z]:)?[\\/])(?:[^,;:'\"`]|:(?=[\\/]))*))?")


def derive_attended(root, session=None, build=None, since=None, transcripts=None):
    """`(attended, source)`, whether the owner attends the repository at `root` (TOOL-dFurnishedOrders-16 S1), the one
    site that says so. The posture is read first: with `build`, the word the runtime kit's `lifecycle.py attendance
    --build <build>` prints, that build's newest override in force, else the policy value; with no `build` or no runtime
    kit, `attendance` by `read_policy_setting`, its catalogue default for an unset key. Where the loop kit's row of that
    value adds `ask-live` the owner attends, source `attendance=<value>`. Else the newest turn of `session`, the
    `CLAUDE_CODE_SESSION_ID` of this process for None, decides, read through the runlog kit's `runlog.py turns`: an owner
    turn attends, source `owner-turn <via>`; a keepalive fire, or no turn, is away, source `away: attendance=<value>,
    last turn keepalive`. A posture or a turn that cannot be read attends, source `unread: <why>`: holding an
    item decides nothing for the owner, and reading him away would. A session with no transcript is turns unread, the
    verb's exit 3, and never a session with no turn. A last line `untimed <n>` is no turn and counts the records whose
    time the verb could not read (TOOL-dFurnishedOrders-37 S10, S19); any other line that is neither `<utc> owner
    <via>` nor `<utc> keepalive` leaves the turns unread.

    `since`, a UTC stamp, is the start of the run that asks (TOOL-dFurnishedOrders-26): every turn printed is read, and
    only an owner turn after it attends, source `owner-turn <via> at <utc>` of the newest, so the prompt that launched
    the run never does; none is away, source `away: attendance=<value>, no owner turn since <since>`. The verb prints
    whole seconds, so a turn of the second `since` names falls before it. A line whose time does not parse is skipped,
    and the source ends ` (<n> unparsed)`, `<n>` those lines and the `untimed` count together. Turns that cannot be read are away here, source `away: unread since <since>:
    <why>` (TOOL-dFurnishedOrders-28): inside a run a held question has no reader and no deadline, so the hold is the
    stall. A posture that cannot be read leaves the turns to decide (TOOL-dFurnishedOrders-33): an owner turn after
    `since` attends as above, and anything else is away, source `away: unread since <since>: <why>`, `<why>` the
    posture's cause, then `; ` and the turns' own where they cannot be read either.

    `transcripts` is the projects folder the turns are read under in place of Claude Code's own
    (TOOL-dFurnishedOrders-29 S29), so a fixture reads the transcripts it planted and no live session's.

    WHAT THIS DOES NOT CHECK: that the owner still sits at the session his newest turn opened, however old it is; and,
    with no `since`, that the turn is not the prompt that launched an unattended run."""
    here = pathlib.Path(__file__).absolute().parent
    session = session or os.environ.get("CLAUDE_CODE_SESSION_ID", "")

    def run_posture_reader(bound, home, script, *argv):   # -> its stdout lines; RolesError where it did not answer
        text, why = run_slot_reader([resolve_kit_dir(home, script, here) / script, *argv], root, bound,
                                    env={"CLAUDE_CODE_SESSION_ID": session}, answers=True)
        out = [ln.strip() for ln in text.splitlines() if ln.strip()]
        if why and out and re.fullmatch(re.escape(script) + r" exited -?\d+", why):
            why = out[-1]   # a refusal the verb printed on stdout alone keeps its words
        if why:
            raise RolesError(why if why.startswith(script) else "%s: %s" % (script, why))
        return out

    def render_cause(exc):   # a caller writes the source into a committed record: no remote URL or machine path in it
        return CAUSE_PATH_RE.sub("<path>", " ".join(str(exc).split()))

    causes = []   # why the posture, then the turns, could not be read
    try:
        value = None
        if build:
            try:
                printed = run_posture_reader(ATTENDANCE_BOUND, "runtime", "lifecycle.py", "attendance", "--build=%s" % build)
                if not printed:
                    raise RolesError("lifecycle.py attendance printed no value")
                value = printed[-1]
            except LookupError:
                pass   # no runtime kit, so no override can stand: the policy value
        if value is None:
            value = read_policy_setting(ATTENDANCE_KEY, root, with_default=True)
        if value is None:
            raise RolesError("no policy kit answers %s" % ATTENDANCE_KEY)
        kit, loop_lib = load_loop_lib(here)
        adds = loop_lib.read_attendance(kit).get(value)
        if adds is None:
            raise RolesError("no [[attendance]] row of the loop definition declares %s" % value)
        if ASK_LIVE in adds:
            return True, "attendance=%s" % value
    except (RolesError, LookupError, ImportError, ValueError) as exc:   # the loop kit's LoopError is a ValueError
        causes.append(render_cause(exc))
        if since is None:
            return True, "unread: %s" % causes[0]
    try:
        if not session:
            raise RolesError("no session id names a transcript")
        start = None if since is None else datetime.datetime.fromisoformat(since)
        if start and start.tzinfo is None:
            raise RolesError("the run's start %s names no zone" % since)
        turns = run_posture_reader(TURNS_BOUND, "runlog", "runlog.py", "turns", "--session=%s" % session,
                                   *(["--transcripts=%s" % transcripts] if transcripts else ()))
        unparsed = int(turns.pop().split()[1]) if turns and re.fullmatch(r"untimed \d+", turns[-1]) else 0
        if not all(re.fullmatch(r"\S+ (?:owner \S+|keepalive)", line) for line in turns):
            raise RolesError("runlog.py turns printed a line outside its grammar")
    except (RolesError, LookupError, ValueError) as exc:
        causes.append(render_cause(exc))
        if since is None:
            return True, "unread: %s" % causes[0]
        return False, "away: unread since %s: %s" % (since, "; ".join(causes))
    if start:
        newest = start, None
        for utc, _sep, who in (line.partition(" ") for line in turns):
            try:
                at = datetime.datetime.fromisoformat(utc)
                if at > newest[0] and who.startswith("owner "):
                    newest = at, "owner-turn %s at %s" % (who[len("owner "):], utc)
            except (ValueError, TypeError):   # a time with no zone does not compare
                unparsed += 1
        source = newest[1] or ("away: unread since %s: %s" % (since, causes[0]) if causes else
                               "away: attendance=%s, no owner turn since %s" % (value, since))
        return newest[1] is not None, source + (" (%d unparsed)" % unparsed if unparsed else "")
    _utc, _sep, who = "".join(turns[-1:]).partition(" ")
    if who.startswith("owner "):
        return True, "owner-turn %s" % who[len("owner "):]
    return False, "away: attendance=%s, last turn keepalive" % value


def resolve_owner_question(kind, attended, repo, budget_spent=False):
    """'resolve' | 'park-item' | 'park-build' | 'stop-run' | 'owner' | 'choose-ending', the key read once by
    `read_policy_setting` (TOOL-dBoundRoles-11 S5). A question of kind `fork`, `owner-gate` or `refusal`, an
    `owner` refusal's (TOOL-dBoundRoles-26 S5), raised while the owner is away answers
    `run.on-owner-question`'s value at the landed revision of `repo`, its catalogue default
    `best-effort-recorded` read as `resolve`: the role that meets the fork resolves it by `principle.p18` and
    records it. With `budget_spent`, the build's rework budget spent as `budget.py`'s `ending` line states,
    `best-effort-recorded` answers `choose-ending` instead, its options `OWNER_ENDINGS` alone and never
    `resolve`, so best effort takes no further lap. A question raised while the owner attends, a
    `ratification` and an `owner-write` each answer `owner`, the cases the key leaves to the owner and
    `run.on-owner-silence`. An unknown kind raises RolesError naming it; a refused read raises the reader's
    RolesError, naming the key and the reader's line; no policy kit, the reader's None, raises RolesError
    naming the key and the absent kit. A value outside the catalogue's four raises RolesError naming it.

    WHAT THIS DOES NOT CHECK: which build or item asked, or that `budget_spent` is true of the build, which
    the caller reads."""
    if kind not in OWNER_QUESTION_KINDS:
        raise RolesError("%s — the question kind '%s' is none of %s" % (OWNER_QUESTION_KEY, kind,
                                                                        ", ".join(OWNER_QUESTION_KINDS)))
    if attended or kind in ("ratification", "owner-write"):
        return "owner"
    value = read_policy_setting(OWNER_QUESTION_KEY, repo, with_default=True)
    if value is None:
        raise RolesError("%s — no policy kit answers it beside the roles kit, so no owner-question can be "
                         "answered for the owner: install the policy kit, or the owner answers" % OWNER_QUESTION_KEY)
    answer = "resolve" if value == "best-effort-recorded" else value
    if answer not in OWNER_QUESTION_ANSWERS[:4]:   # the four the key's values answer; `owner` is never one
        raise RolesError("%s — reads %r, none of best-effort-recorded, park-item, park-build and stop-run"
                         % (OWNER_QUESTION_KEY, value))
    return "choose-ending" if answer == "resolve" and budget_spent else answer


def check_effort_floor(level, source, root=None):
    """Refuse a level below `EFFORT_FLOOR` by its source (TOOL-dBoundRoles-23 S5, S6, §4 "The floor"). `source`
    names where the level was read: a `roles.effort.*` key, which `read_policy_setting` reads from the policy
    file, or any other source, the house file, a role's declaration or a stage row. A level at the floor or
    above, or one outside `EFFORT_LEVELS` (the level checks name that), passes. Below it, a policy-file key
    passes only while `policy-file.guard`, read through `read_policy_setting` in the repository at `root` (the
    working directory when None), is `owner-only` or unread, the owner's terminal commit being what writes
    the file there; under any other value RolesError names the guard and its value. Every other source is a
    RolesError naming the level, its source, the floor and the owner as the remedy's actor.

    WHAT THIS DOES NOT CHECK: whose commit wrote a policy-file level. The policy guard answers that at the
    commit: under `owner-only` it refuses a live run's change to the policy file (TOOL-dBoundRoles-95), within
    the limits its own header lists. A level an agent wrote while the key read another value reads here as
    the owner's once the key is `owner-only` again."""
    if level not in EFFORT_LEVELS or EFFORT_LEVELS.index(level) >= EFFORT_LEVELS.index(EFFORT_FLOOR):
        return
    remedy = ("only the owner sets a lower level, as a %s* key in the guarded policy file %s"
              % (EFFORT_POLICY_PREFIX, EFFORT_POLICY_FILE))
    if str(source).startswith(EFFORT_POLICY_PREFIX):
        guard = read_policy_setting(EFFORT_GUARD_KEY, root if root is not None else ".", with_default=True)
        if guard is None or guard == EFFORT_GUARD_OWNER:
            return
        raise RolesError("%s from %s in %s is below the floor %s, and %s is %s, under which an agent's change "
                         "may write that file; %s, while %s is %s"
                         % (level, source, EFFORT_POLICY_FILE, EFFORT_FLOOR, EFFORT_GUARD_KEY, guard, remedy,
                            EFFORT_GUARD_KEY, EFFORT_GUARD_OWNER))
    raise RolesError("%s from %s is below the floor %s; %s" % (level, source, EFFORT_FLOOR, remedy))


def check_load_set(root, kit_dir, blocks, points=(), reach=False):
    """`(refused, lines)` of the playbook kit's load-set check for `blocks`, `[(slot, role block bytes)]`
    (PLAY-dOrderedCharter-11 S4): ONE run of its `check` verb, each slot's reader set checked for a missing
    required unit and its block measured against its body ceiling, and each of `points`, `[(load point,
    bytes)]`, measured against its own cap: the `code` slot's block (PLAY-dOrderedCharter-27). With `reach`
    the same run also prints each reader's reach units, one `load-set — reach ·` line each, for the caller
    to take out of the notes (PLAY-dOrderedCharter-21). The kit
    is found by `resolve_kit_dir` and run as a subprocess, since a kit imports no sibling kit; with none
    found the check is one `unarmed` line and the render proceeds. The caller places each line: a `Missing required unit:` line
    in the reader's text, a `**Load gaps:**` line in the prompt record, any other as a note."""
    import sys
    try:
        kit = resolve_kit_dir("playbook", "load_sets.py", kit_dir)
    except LookupError as exc:
        return False, ["load-set — unarmed · no playbook kit: %s" % exc]
    argv = [sys.executable, str(kit / "load_sets.py"), "check", "--root", str(root)]
    for slot, size in blocks:
        argv += ["--reader", "role." + slot, "--load-point", "role.%s=%d" % (slot, size)]
    for name, size in points:
        argv += ["--load-point", "%s=%d" % (name, size)]
    if reach:
        argv.append("--reach")
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    try:
        status, out, err = run_bounded(argv, str(root), 120, env=env)
        if status == "TIMEOUT":
            raise subprocess.TimeoutExpired(argv, 120)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return True, ["load-set — refused · the load-set check did not run: %s" % exc]
    lines = [ln for ln in (out + err).splitlines() if ln.strip()]
    if status not in (0, 1):
        return True, lines or ["load-set — refused · the load-set check exited %d" % status]
    return status == 1, lines


def load_text(path):
    """A file's text, UTF-8, CRLF folded to LF; a missing file raises RolesError naming it."""
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read().replace("\r\n", "\n")
    except OSError as e:
        raise RolesError("%s: cannot be read — %s" % (pathlib.Path(path).as_posix(), e.strerror))


def read_conf_key(path, key):
    """The LAST `<key>=` assignment's value in a shell-style conf, or None when the key is absent.

    The hooks kit's conf grammar, ported line for line: an optional `export`, a double-quoted,
    single-quoted or bare value, a trailing `# comment` only behind whitespace. The key is compared
    as a string and never put into a regex.
    """
    value = None
    for line in load_text(path).split("\n"):
        m = CONF_LINE_RE.match(line)
        if m and m.group(1) == key:
            value = next(g for g in (m.group(2), m.group(3), m.group(4)) if g is not None)
    return value


def resolve_charter_path(root):
    """The governing doc: the `CHARTER` value of `<root>/.memory-tree.conf`, refused when absent."""
    conf = pathlib.Path(root) / ".memory-tree.conf"
    if not conf.is_file():
        raise RolesError("%s: R0 — no .memory-tree.conf, so no CHARTER declares the governing doc"
                         % conf.as_posix())
    value = read_conf_key(conf, "CHARTER")
    if not value:
        raise RolesError("%s: R0 — declares no CHARTER key, so the governing doc is undeclared"
                         % conf.as_posix())
    charter = pathlib.Path(root) / value
    if not charter.is_file():
        raise RolesError("%s: R0 — CHARTER names %s, which is not a file" % (conf.as_posix(), value))
    return charter


def load_document_registry(kit_dir):
    """The rows of the playbook kit's document registry, `documents.toml`, found from `kit_dir` by
    `resolve_kit_dir`. No playbook kit raises its LookupError, which the caller prints as one
    `UNRANKED_NOTE` and renders unranked; a registry that is there and does not read raises RolesError
    naming it (PLAY-dOrderedCharter-5 F4)."""
    reg = resolve_kit_dir("playbook", "documents.toml", kit_dir) / "documents.toml"
    try:
        rows = tomllib.loads(reg.read_text(encoding="utf-8")).get("document") or []
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
        raise RolesError("%s: the document registry does not read, so no envelope can rank a block — %s"
                         % (reg.as_posix(), exc))
    return [r for r in rows if isinstance(r, dict)] if isinstance(rows, list) else []


def read_envelope_row(rows, rel, memory_root):
    """`(level, direction)` of the registry row among `rows` whose path matches the document `rel`, else
    None (PLAY-dOrderedCharter-3 S4); `rows` None, no registry, reads as None too, so a tree without one
    renders no envelope. A row's `*` holds within one segment, and a held row envelopes nothing."""
    import fnmatch
    want = rel.split("/")
    for row in rows or []:
        path = str(row.get("path", "")).replace("{memory_root}", memory_root).split("/")
        if "hold" not in row and len(path) == len(want) and all(
                fnmatch.fnmatchcase(w, p) for w, p in zip(want, path)):
            level, direction = row.get("level"), row.get("direction")
            ok = isinstance(level, int) and not isinstance(level, bool) and isinstance(direction, str)
            return (level, direction) if ok else None
    return None


def parse_sections(lines):
    """`[(heading line, its 1-based number, the lines after it)]` for each `## ` section of `lines`, a section
    ending at the line before the next `## ` heading or at the last line. A heading `read_unfenced_lines` does not
    yield, one inside a fence, opens no section (TOOL-dFurnishedOrders-8 S2)."""
    heads = [n for n, ln in read_unfenced_lines("\n".join(lines)) if ln is not None and ln.startswith("## ")]
    return [(lines[n - 1], n, lines[n:end - 1]) for n, end in zip(heads, heads[1:] + [len(lines) + 1])]


def parse_charter(text, where):
    """The governing doc as `{"shape", "rules", "carried", "protocol_files"}`; RolesError (R0) on a doc this kit
    cannot read.

    Only the playbook region is read when the text holds its marker pair; a malformed pair, or practices
    pair, is R0, and a text holding neither marker is read whole. A
    section is `parse_sections`'. The `- [<tag>] ` lines between the
    practices markers, each a whole line with the opener first, are the rules, kept whole in charter
    order; a charter carrying no such pair, one seeded before them, has its rules read from the
    section `SECTION_ONE_RE` heads. Each CARRIED_SECTIONS name is the first section headed by it, as
    `(heading, body)` with the body's blank edges trimmed. `protocol_files` is the sorted file names the
    backticked `.md` paths of a `## Protocols` section end in, `[]` where the doc holds no such section, which no
    role carries and no check requires (TOOL-dFurnishedOrders-8 S5). With a rule the shape is `tagged` and every
    carried section is required; with none and a `## §<n> — ` heading it is `legacy`, carrying nothing;
    otherwise the doc is refused. `where` is the path every message names.
    """
    text = text.replace("\r\n", "\n")
    try:   # the region's lines, `scan_pair`'s (TOOL-dLinkedLibrary-18 S6); no pair keeps the whole text
        lines = text.split("\n")
        o, c = scan_pair(lines, PLAYBOOK_OPEN, PLAYBOOK_CLOSE)
        text = "\n".join(lines[o + 1:c])
    except RegionError as e:
        if e.rule != "absent":
            raise RolesError("%s: R0 — the governing doc's playbook region is malformed: %s" % (where, e))
    # PLAY-dOrderedCharter-3 S4: an envelope's opener or closer is no section's line, so none rides into a
    # Charter block, where the closer would read as another document's
    enveloped = {n for n, *_ in read_envelopes(text)}
    kept = [ln for n, ln in enumerate(text.split("\n"), 1) if n not in enveloped]
    sections = [(head, body) for head, _n, body in parse_sections(kept)]

    def read_section(name):
        return next(((head, body) for head, body in sections
                     if head == "## " + name or head.startswith("## %s " % name)), None)

    protocol_files = sorted({m.rsplit("/", 1)[-1] for m in PROTOCOL_PATH_RE.findall(
        "\n".join((read_section("Protocols") or ("", []))[1]))})
    try:
        held = read_region("\n".join(kept), PRACTICES_OPEN, PRACTICES_CLOSE)
    except RegionError as e:
        if e.rule != "absent":
            raise RolesError("%s: R0 — the governing doc's practices region is malformed: %s" % (where, e))
        # a charter seeded before the markers
        held = next((body for head, body in sections if SECTION_ONE_RE.match(head)), [])
    rules = {}
    for line in held:
        m = RULE_LINE_RE.match(line)
        if m and m.group(1) in rules:
            raise RolesError("%s: R0 — the governing doc repeats the practice rule tag [%s]"
                             % (where, m.group(1)))
        if m:
            rules[m.group(1)] = line
    if not rules:
        if any(SECTION_RE.match(ln) for ln in text.split("\n")):
            return {"shape": "legacy", "rules": {}, "carried": [], "protocol_files": protocol_files}
        raise RolesError("%s: R0 — the governing doc carries no practice rule tag, between the practices "
                         "markers or under a numbered first heading, and no '## §<n> — ' heading, so it is "
                         "no charter this kit reads" % where)
    carried = []
    for name in CARRIED_SECTIONS:
        hit = read_section(name)
        if hit is None:
            raise RolesError("%s: R0 — the governing doc carries practice rule tags and no '## %s' "
                             "section, which every role agent carries" % (where, name))
        body = list(hit[1])
        while body and not body[0].strip():
            body.pop(0)
        while body and not body[-1].strip():
            body.pop()
        carried.append((hit[0][3:], "\n".join(body)))
    return {"shape": "tagged", "rules": rules, "carried": carried, "protocol_files": protocol_files}


def extract_microformat_shapes(text):
    """`{head: definition}` for every ``- `<definition>` `` line between the fence's two markers,
    each marker a whole line: the first line that is exactly `<!-- microformats -->` and the first
    that is exactly `<!-- /microformats -->`, CRLF folded. Keyed by the text before the
    definition's first ` — `; a head defined twice keeps its last definition. `{}` when the pair is
    absent or `read_region` refuses it (TOOL-dLinkedLibrary-18 S6). This is how the hooks kit's format
    guard and the run-log kit's prose reader read the fence (TOOL-aOrientedCast-20, TOOL-aOrientedCast-25)."""
    try:
        held = read_region(text.replace("\r\n", "\n"), MICROFORMATS_OPEN, MICROFORMATS_CLOSE)
    except RegionError:
        return {}
    shapes = {}
    for line in held:
        m = MICROFORMAT_LINE_RE.match(line)
        if m:
            shapes[m.group(1).split(" — ", 1)[0]] = m.group(1)
    return shapes


def read_unfenced_lines(text):
    """`(line number, line)` for every line of `text` outside a fence, then `(opened at, None)` when the
    text leaves one open (TOOL-dBoundRoles-38 S3). A fence opens on a line of at most three spaces of
    indent and then three or more backticks or three or more tildes, and closes only on a line of the
    same character whose run is at least as long, with nothing after it but whitespace; a fence line is
    yielded by neither end. The hooks kit's `readUnfencedLines` is the same walker. `tree_lib.unfenced_lines`'
    shape, copied with the length rule: a shorter run inside a longer fence is content. CommonMark's info-string
    rule holds too (TOOL-dBoundRoles-50 S9): a backtick run whose line holds a backtick after the run opens no
    fence, so an inline span of three backticks is a line of text."""
    fence, opened_at = "", 0
    for n, line in enumerate(str(text).split("\n"), 1):
        m = re.match(r" {0,3}(`{3,}|~{3,})(.*)", line, re.S)
        if not fence:
            if m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
                fence, opened_at = m.group(1), n
                continue
            yield n, line
        elif m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) \
                and re.fullmatch(r"[ \t\r]*", m.group(2)):
            fence = ""
    if fence:
        yield opened_at, None


def render_handed_fence(content):
    """`content` between an opening and a closing line of backticks and nothing else, the run one more
    than the longest run of backticks anywhere in `content` and at least three, so no line of it can
    close the fence (TOOL-dBoundRoles-38 S1). The content's bytes sit unchanged between the opening
    line's newline and the closing line; an empty value is an empty fence."""
    content = str(content)
    bar = "`" * max([3] + [len(run) + 1 for run in re.findall(r"`+", content)])
    return "%s\n%s%s%s" % (bar, content, "" if not content or content.endswith("\n") else "\n", bar)


def check_block_fences(section, extents):
    """One refusal line per fence defect of `section`, walked by `read_unfenced_lines`, at each block's extents
    (TOOL-dBoundRoles-48 S1); `[]` when every block holds. `extents` lists one record per block, `(key, first,
    last, fence, handed)` (TOOL-dBoundRoles-58 S17): its first and last line in `section`, `fence` the `(opening,
    closing)` lines of the fence its content sits in or None, and `handed` whether its content is handed or
    authored. A line names the key and the line for each block whose first line the walk reads inside a fence,
    each handed block whose heading or fact line it reads inside one and each handed content line it reads outside
    its fence. So a walk that ends balanced after an authored block flipped the fence state across a handed one
    still refuses. A walk that leaves a fence open is `check_open_fence`'s, not refused here (S30)."""
    read = {n for n, line in read_unfenced_lines(section) if line is not None}
    lines, out = str(section).split("\n"), []
    for key, first, _last, fence, handed in extents:
        if first not in read:
            out.append("%s — its first line, line %d of the ## Task section, is read inside a fence a block before "
                       "it left open, so the block would stand as content; close that fence in the value that "
                       "opened it and render again" % (key, first))
        if not handed or fence is None:
            continue
        hidden = next((n for n in range(first, fence[0]) if lines[n - 1].strip() and n not in read), None)
        if hidden is not None:
            out.append("%s — line %d of the ## Task section, its heading or fact line, is read inside a fence, so "
                       "the handed block would not stand as one; close the fence a block before it opened and "
                       "render again" % (key, hidden))
        out += ["%s — line %d of the ## Task section, inside the handed fence of lines %d-%d, is read outside "
                "a fence, so the handed content would stand as executor lines; close the fence a block before "
                "it opened and render again" % (key, n, fence[0], fence[1])
                for n in range(fence[0] + 1, fence[1]) if n in read]
    return out


def check_open_fence(section, extents):
    """The one refusal of a `section` whose walk leaves a fence open (TOOL-dBoundRoles-38 S5), in a list, `[]` when
    every fence closes: the line the fence opened at, named by the innermost block of `extents`,
    `check_block_fences`' records, holding it."""
    opened = next((n for n, line in read_unfenced_lines(section) if line is None), None)
    if opened is None:
        return []
    holder = [e[0] for e in extents if e[1] <= opened <= e[2]]
    return ["%s — a fence opened at line %d of the ## Task section is never closed, so the section ends inside it "
            "and every fact line after it would be read as content; close it in the value that opened it and "
            "render again" % (holder[-1] if holder else "the ## Task section", opened)]


def render_graded_section(section, extents):
    """The graded text of `section` (TOOL-dBoundRoles-41 S1): the same lines with the content of every handed block
    of `extents`, `check_block_fences`' records, left out (TOOL-dBoundRoles-58 S17). A fenced handed block keeps its
    heading and fact line, and a handed block with no fence, the practices cut from the charter or the card
    block, its first line; every other line stands, so only the text the order authors is graded."""
    cut = set()
    for _key, first, last, fence, handed in extents:
        if handed:
            cut.update(range(fence[0] - 1 if fence else first + 1, last + 1))
    return "\n".join(line for n, line in enumerate(str(section).split("\n"), 1) if n not in cut)


#: The line shapes a typed input may not carry (TOOL-dBoundRoles-45 S2), each one a handoff's reader acts on: a
#: level-three heading, a fact line, a `gov:handoff` marker line and a framing line on every line, fenced or not,
#: and a level-one or level-two heading, which only an unfenced reader acts on, on an unfenced line alone, its
#: third item True (TOOL-dBoundRoles-58 S22).
AUTHORED_LINE_SHAPES = (("a heading", re.compile(r"### "), False), ("a heading", re.compile(r"#{1,2} "), True),
                        ("a fact line", FACT_RE, False), ("a gov:handoff marker line", MARKER_RE, False),
                        ("a Framed by: line", re.compile(r"Framed by:"), False))


def check_authored_lines(value, field):
    """One refusal line per line of `value` that matches a shape of `AUTHORED_LINE_SHAPES`, naming `field` and
    the line's number, then one more where `read_unfenced_lines(value)` ends on its open-fence yield, naming
    the line the fence opened at; `[]` for a value that would stand as text alone. A typed input is written
    unfenced, so a line of one of those shapes would stand as an executor line; a fence the value opens and
    closes is legal (TOOL-dBoundRoles-45 S2). The value is split at its newlines alone and every carriage return
    is dropped from a line before it is matched, as `extract_prompt_marker` and the hooks kit's
    `extractHandoffMarker` read one (TOOL-dBoundRoles-58 S21); the handed value keeps them."""
    text, out = str(value).replace("\r", ""), []
    walked = list(read_unfenced_lines(text))
    unfenced = {n for n, line in walked if line is not None}
    for n, line in enumerate(text.split("\n"), 1):
        what = next((what for what, shape, bare in AUTHORED_LINE_SHAPES
                     if shape.match(line) and (not bare or n in unfenced)), None)
        if what:
            out.append("%s — line %d reads as %s, which a typed input may not carry: it is written unfenced, so "
                       "the line would stand as one; hand quoted text as a file through --input spec=<path>"
                       % (field, n, what))
    out +=["%s — a fence opened at line %d of the value is never closed, so every line after it would be read "
            "as content; close it in the value and render again" % (field, n)
            for n, line in walked if line is None]
    return out


def extract_prompt_marker(prompt):
    """The `MARKER_RE` match of the marker line an `Agent` prompt opens with, read as the hooks
    kit's spawn guard reads it (its rule 6): exactly one line outside every fence, carriage returns
    removed, is a whole marker line, and it is the prompt's first line once CRLF is folded, the two ends
    trimmed and that line's trailing whitespace dropped. None otherwise (TOOL-aOrientedCast-25); a marker
    line inside a fence is handed content and is not counted (TOOL-dBoundRoles-38 S4). A prompt whose walk
    leaves a fence open is None too, since its lines after the fence's opening read as neither
    (TOOL-dBoundRoles-50 S17)."""
    text = str(prompt)
    walked = list(read_unfenced_lines(text))
    if any(raw is None for _n, raw in walked):
        return None
    marks = [ln for ln in (raw.replace("\r", "") for _n, raw in walked) if MARKER_RE.fullmatch(ln)]
    first = text.replace("\r\n", "\n").strip().split("\n")[0].rstrip()
    return MARKER_RE.fullmatch(first) if len(marks) == 1 and first == marks[0] else None


def extract_unfenced_marker(text):
    """The `MARKER_RE` match, over `text` itself, of the first marker line `read_unfenced_lines` yields, so a
    marker quoted inside a fence is content and never the file's own (TOOL-dBoundRoles-50 S11); None where no
    unfenced line is a marker line, or where the walk leaves a fence open (S17). Every reader of a file's own
    marker reads it here: `check_handoff`, `print_agent_lines`, `scan_stand_in_declarations`,
    `scan_work_orders` and the render self-test's `check_ranked_arms`."""
    text, found = str(text), None
    starts = [0] + [m.end() for m in re.finditer("\n", text)]
    for n, line in read_unfenced_lines(text):
        if line is None:
            return None
        found = found or MARKER_RE.search(text, starts[n - 1], starts[n - 1] + len(line))
    return found


def check_rule_tags(charter, value):
    """`(defects, notes)` for one role's raw `rules` value against `parse_charter`'s structure.

    An entry that is not a lowercase tag (optionally ending in `?`) or repeats a tag is a defect on
    either shape. On a tagged charter a bare tag its practices lack is a defect and an optional one a
    note; on a legacy charter every well-formed entry is admitted and resolves to nothing.
    """
    defects, notes, seen = [], [], set()
    for e in [x.strip() for x in value.split(",") if x.strip()]:
        if not RULE_KEY_RE.match(e):
            defects.append("rules entry '%s' is not a lowercase tag, optionally ending in ?" % e)
            continue
        tag = e.rstrip("?")
        if tag in seen:
            defects.append("rules tag '%s' is named twice" % tag)
            continue
        seen.add(tag)
        if charter["shape"] != "tagged" or tag in charter["rules"]:
            continue
        if e == tag:
            defects.append("rules tag '%s' names no practice of the governing doc" % tag)
        else:
            notes.append("rules tag '%s' names no practice of the governing doc, so this role "
                         "carries no such rule here" % e)
    return defects, notes


#: Each `(kit, root, tag)` the resolver was asked this process, mapped to `(path, line, end line, text)`, or to the
#: line saying why it answers no section, so a tag two roles name costs one run.
_SLICE_ROWS = {}


def parse_role_slices(value):
    """The entries of a role's raw `slices` value, comma-separated, in order; `[]` for None."""
    return [e.strip() for e in (value or "").split(",") if e.strip()]


def read_slice_rows(root, tags, kit):
    """`{tag: (path, line, end line, text)}` of `tags`, or `{tag: <why it has none>}`, each the one `section` row of
    that tag the playbook kit at `kit` prints for `gov_tag.py show <tag> --json` run in `root`, once per process, so
    the tag index is the one cutter of a section (TOOL-dFurnishedOrders-29 S15). The first run goes alone, since it
    may build the index the rest read; the rest run side by side, each a read of about three seconds."""
    import concurrent.futures
    base = (str(kit), pathlib.Path(root).absolute().as_posix())

    def run_show(tag):
        text, why = run_slot_reader([pathlib.Path(kit) / "gov_tag.py", "show", tag, "--json"], root, 600)
        try:
            places = [(str(h["path"]), int(h["line"]), int(h["end_line"]), str(h["text"]))
                      for h in json.loads(text) if (h["tag"], h["kind"]) == (tag, "section")]
        except (ValueError, KeyError, TypeError):
            return why or "gov_tag.py show printed no row"
        if len(places) != 1:
            return "it resolves to %d places" % len(places) if places else "it resolves to no section"
        return places[0]

    want = [t for t in dict.fromkeys(tags) if base + (t,) not in _SLICE_ROWS]
    if want:
        _SLICE_ROWS[base + (want[0],)] = run_show(want[0])
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            for tag, row in zip(want[1:], pool.map(run_show, want[1:])):
                _SLICE_ROWS[base + (tag,)] = row
    return {t: _SLICE_ROWS[base + (t,)] for t in tags}


def check_slices(root, entries, kit_dir=None):
    """`(slices, defects, notes)` of the `slices` entries `entries` of one role (TOOL-dFurnishedOrders-8 S2, S6),
    each slice `(tag, path, lo, hi, text)` in declaration order: the `##` section the tag resolves to, `lo` and `hi`
    its row's first and last line in the tag index, `read_slice_rows`', and `text` that row's text after the heading,
    its blank edges and the document's own envelope lines left out. An entry that is no
    `doc.<name>#<seg>` tag, is named twice, or resolves to no one section is one defect. Two cases are no defect
    and one note each, the slice's `path` None and its `text` why: no playbook kit holds `gov_tag.py`, found from
    `kit_dir`, this file's directory unless given; and the document registry names the tag's document at a path
    this tree does not hold, a kit not installed here."""
    root = pathlib.Path(root)
    kit_dir = kit_dir or pathlib.Path(__file__).absolute().parent
    slices, defects, notes, seen, good = [], [], [], set(), []
    for tag in entries:
        if not SLICE_TAG_RE.match(tag):
            defects.append("slices entry '%s' is not a doc.<name>#<seg> tag" % tag)
        elif tag in seen:
            defects.append("slices entry '%s' is named twice" % tag)
        else:
            good.append(tag)
        seen.add(tag)
    if not good:
        return slices, defects, notes
    try:
        kit = resolve_kit_dir("playbook", "gov_tag.py", kit_dir)
    except LookupError:
        return [(tag, None, 0, 0, NO_RESOLVER) for tag in good], defects, [NO_RESOLVER_NOTE]
    try:
        registry = load_document_registry(kit_dir)
    except (LookupError, RolesError):   # none, or one the envelope read names: the resolver alone answers
        registry = []
    conf = root / ".memory-tree.conf"
    memory_root = (read_conf_key(conf, "MEMORY_ROOT") if conf.is_file() else None) or ""
    absent = {}
    for row in registry:
        path = str(row.get("path", "")).replace("{memory_root}", memory_root)
        if "*" not in path and not (root / path).is_file():
            absent[row.get("tag")] = path
    held = [tag for tag in good if SLICE_TAG_RE.match(tag).group("doc") not in absent]
    places = read_slice_rows(root, held, kit)
    for tag in good:
        if tag not in places:
            path = absent[SLICE_TAG_RE.match(tag).group("doc")]
            slices.append((tag, None, 0, 0, "no %s" % path))
            note = "%s is not installed here; each slice of it renders as its tag alone" % path
            notes += [note] if note not in notes else []
            continue
        if isinstance(places[tag], str):
            defects.append("slices entry '%s' does not resolve: %s" % (tag, places[tag]))
            continue
        path, lo, hi, text = places[tag]
        head, _, text = text.replace("\r\n", "\n").partition("\n")
        if not head.startswith("## "):
            defects.append("slices entry '%s' resolves to %s:%d, which opens no ## section" % (tag, path, lo))
            continue
        cut = {n for n, *_ in read_envelopes(text)}
        text = "\n".join(ln for n, ln in enumerate(text.split("\n"), 1) if n not in cut).strip("\n")
        slices.append((tag, path, lo, hi, text))
    return slices, defects, notes


def resolve_role_slices(root, roles, kit_dir, notes=None):
    """`{slot: slices}` of each role of `roles`, `resolve_slices`' for its front matter, a refusal naming the role
    file; every role's tags are asked in one `read_slice_rows` pass first."""
    entries = {slot: parse_role_slices(r["keys"].get("slices")) for slot, r in roles.items()}
    check_slices(root, sorted({e for held in entries.values() for e in held}), kit_dir)
    return {slot: resolve_slices(root, held, kit_dir, notes, roles[slot]["path"].as_posix())
            for slot, held in entries.items()}


def resolve_slices(root, entries, kit_dir=None, notes=None, where="slices"):
    """`check_slices`' slices for a render: RolesError, one `<where>: R3 — <defect>` line each, where any entry is
    a defect; each note appended to `notes`, when a list is given, unless it holds it already."""
    slices, defects, found = check_slices(root, entries, kit_dir)
    if defects:
        raise RolesError("\n".join("%s: R3 — %s" % (where, d) for d in defects))
    if notes is not None:
        notes.extend(n for n in found if n not in notes)
    return slices


def read_slice_mode(root):
    """`instructions.slices` in the repository at `root`, its catalogue default where unset; with no policy kit,
    which `read_policy_setting` notes, the first of SLICE_MODES (TOOL-dFurnishedOrders-8 S4)."""
    return read_policy_setting("instructions.slices", root, with_default=True) or SLICE_MODES[0]


def render_slices_block(slices, mode):
    """The `### Method slices` block of `check_slices`' `slices`, or `""` with none (TOOL-dFurnishedOrders-8 S3).
    Under `handed` each is a `#### <tag> — <path>:<lo>-<hi>` heading and its text, a heading line of it demoted
    two levels and a fenced line untouched; under `pointer` each is one line naming its tag, path and lines. A
    slice with no path is one line saying what is not installed, in either mode."""
    out, listed = "", False
    for tag, path, lo, hi, text in slices:
        line = path is None or mode == "pointer"
        if path is None:
            chunk = "- `%s` — not installed: %s" % (tag, text)
        elif mode == "pointer":
            chunk = "- `%s` — `%s` lines %d-%d" % (tag, path, lo, hi)
        else:
            lines = text.split("\n")
            for n, ln in read_unfenced_lines(text):
                if ln is not None:
                    lines[n - 1] = re.sub(r"^#{1,4}(?= )", lambda m: "##" + m.group(0), ln)
            chunk = "#### %s — %s:%d-%d\n\n%s" % (tag, path, lo, hi, "\n".join(lines))
        out += ("\n" if listed and line else "\n\n") + chunk
        listed = line
    return "### Method slices" + out if out else ""


def render_charter_blocks(charter, where, value, notes=None, slices=(), mode=SLICE_MODES[0]):
    """The charter text a role agent carries: `### Charter rules` holding the practice lines the
    `rules` value cites, in charter order, when it cites any, then each carried section under a
    `### ` heading, then `render_slices_block`'s of the role's resolved `slices` under `mode`, joined by
    one blank line and ending in one newline; `""` on a legacy charter.

    A defect raises RolesError, one `<where>: R4 — <defect>` line each; a note is appended to
    `notes` as `<where>: <note>` when a list is given.
    """
    defects, found = check_rule_tags(charter, value)
    if defects:
        raise RolesError("\n".join("%s: R4 — %s" % (where, d) for d in defects))
    if notes is not None:
        notes.extend("%s: %s" % (where, n) for n in found)
    if charter["shape"] != "tagged":
        return ""
    cited = {x.strip().rstrip("?") for x in value.split(",")}
    lines = [line for tag, line in charter["rules"].items() if tag in cited]
    blocks = ["### Charter rules\n\n" + "\n".join(lines)] if lines else []
    blocks += ["### %s\n\n%s" % (head, body) for head, body in charter["carried"]]
    blocks += [b for b in (render_slices_block(slices, mode),) if b]
    return "\n\n".join(blocks) + "\n"


def derive_field_tag(key):
    """A native read key's tag: `task:title` is `field.task.title`."""
    return "field." + key.replace(":", ".", 1)


def parse_read_key(entry):
    """`(native key, optional)` of one `reads` entry in either spelling: one trailing `?` is the
    optional flag, `field.<family>.<name>` folds to `<family>:<name>`, and any other entry is returned
    unchanged, so a key outside the vocabulary stays outside it (TOOL-dBoundRoles-14 S4)."""
    entry = entry.strip()
    optional = entry.endswith("?")
    key = entry[:-1] if optional else entry
    parts = key.split(".")
    if len(parts) == 3 and parts[0] == "field" and all(parts):
        key = "%s:%s" % (parts[1], parts[2])
    return key, optional


def derive_stage_field_tag(key):
    """A harness stage key's tag: each capital lower-cased with a hyphen before it, `specWriter` to
    `field.stage.spec-writer`. R9's STAGE_KEY_RE admits no digit and no hyphen, so the fold is
    injective (TOOL-dBoundRoles-14 §8 F2)."""
    return "field.stage." + re.sub(r"[A-Z]", lambda m: "-" + m.group(0).lower(), key)


def parse_front_matter(path, text):
    """`(keys, body)` of a role file: the keys RAW, the body with its blank edges trimmed."""
    text = text.replace("\r\n", "\n")
    m = FRONT_MATTER_RE.match(text)
    if not m:
        raise RolesError("%s: R2 — no front matter; a role file opens with a '---' block at line 1" % path)
    keys = {}
    for i, line in enumerate(m.group(1).split("\n"), 2):
        if not line.strip():
            continue
        if line[:1].isspace():
            raise RolesError("%s:%d: R2 — front-matter key is indented; keys live at column 0" % (path, i))
        if ":" not in line:
            raise RolesError("%s:%d: R2 — front-matter line is not 'key: value'" % (path, i))
        k, _, v = line.partition(":")
        k = k.strip()
        if k not in FRONT_MATTER_KEYS:
            raise RolesError("%s:%d: R2 — unknown front-matter key '%s'" % (path, i, k))
        if k in keys:
            raise RolesError("%s:%d: R2 — front-matter key '%s' is repeated" % (path, i, k))
        keys[k] = v.strip()
    return keys, text[m.end():].strip("\n")


def load_roles(kit_dir):
    """Every `agents/*.agent.md`, parsed, keyed by slot: `{slot: {"path", "keys", "body"}}`."""
    roles = {}
    for p in sorted((pathlib.Path(kit_dir) / "agents").glob("*.agent.md")):
        keys, body = parse_front_matter(p.as_posix(), load_text(p))
        roles[p.name[:-len(".agent.md")]] = {"path": p, "keys": keys, "body": body}
    return roles


def load_workflow_table(kit_dir):
    """`workflows.toml` beside the kit, parsed: the one read `load_workflows` and `load_workflow_kinds`
    take. An unreadable file, or one that is not TOML, raises RolesError naming it, R6."""
    path = pathlib.Path(kit_dir) / "workflows.toml"
    try:
        with open(path, "rb") as fh:
            return tomllib.load(fh)
    except OSError as e:
        raise RolesError("%s: R6 — cannot be read — %s" % (path.as_posix(), e.strerror))
    except tomllib.TOMLDecodeError as e:
        raise RolesError("%s: R6 — not valid TOML — %s" % (path.as_posix(), e))


def load_workflows(kit_dir):
    """`workflows.toml`'s `[[workflow]]` entries, as a list in file order, each entry's `stages` its
    `[[workflow.stages]]` rows as a list of row dicts in file order (TOOL-dBoundRoles-22 S2). The rows
    are not validated here: R9 grades them, and `derive_stage_rows` is the one read of them."""
    entries = load_workflow_table(kit_dir).get("workflow", [])
    if not isinstance(entries, list) or not all(isinstance(e, dict) for e in entries):
        raise RolesError("%s: R6 — 'workflow' is not an array of tables"
                         % (pathlib.Path(kit_dir) / "workflows.toml").as_posix())
    return entries


#: The five workflow kinds (TOOL-dBoundRoles-16 S1), each named by one `[[kind]]` row of `workflows.toml`
#: holding its defaults. The set is closed here because `twin` and `experiment` carry fields of their own,
#: `of` and the `[workflow.experiment]` table, which R9 grades by the kind's name.
WORKFLOW_KINDS = ("single", "per-unit", "panel", "twin", "experiment")


def load_workflow_kinds(kit_dir):
    """`{kind: row}` of `workflows.toml`'s `[[kind]]` rows, in file order (TOOL-dBoundRoles-16 S1): the
    named defaults `derive_stage_rows` applies. A `kind` that is no array of tables, a row whose `kind`
    is not a string, or a kind two rows name raises RolesError naming the file, R9, since each makes the
    map ambiguous. The values are not graded here: R9 grades them."""
    where = (pathlib.Path(kit_dir) / "workflows.toml").as_posix()
    rows = load_workflow_table(kit_dir).get("kind", [])
    if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
        raise RolesError("%s: R9 — 'kind' is not an array of [[kind]] tables" % where)
    out = {}
    for i, row in enumerate(rows, 1):
        name = row.get("kind")
        if not isinstance(name, str):
            raise RolesError("%s: R9 — [[kind]] row %d's kind %r is not a string" % (where, i, name))
        if name in out:
            raise RolesError("%s: R9 — [[kind]] row %d repeats the kind '%s'" % (where, i, name))
        out[name] = row
    return out


def derive_stage_rows(entry, kinds):
    """One workflow entry's stage rows with its kind's defaults applied (TOOL-dBoundRoles-16 S1), the
    one place a default is applied: each a copy of its row carrying `kind`, the row's own else its
    entry's; `fan` and `cap`, the row's own else its kind row's, and for an `experiment` kind the
    entry's `[workflow.experiment]` table's `fan` for both; and `merge` and `twin`, the entry's own else
    its kind row's. `kinds` is `load_workflow_kinds`' map; `{}` applies no default. A value none of them
    gives stays absent, for R9 to name, and a row that is not a table is skipped, as R9 names it."""
    rows = entry.get("stages") if isinstance(entry, dict) else None
    out = []
    for row in rows if isinstance(rows, list) else ():
        if not isinstance(row, dict):
            continue
        got, kind = dict(row), row.get("kind", entry.get("kind"))
        held = kinds.get(kind, {}) if isinstance(kind, str) else {}
        if kind == "experiment":
            table = entry.get("experiment")
            fan = table.get("fan") if isinstance(table, dict) else None
            held = dict(held, **({"fan": fan, "cap": fan} if fan is not None else {}))
        if kind is not None:
            got["kind"] = kind
        for field in ("fan", "cap"):
            if field not in got and field in held:
                got[field] = held[field]
        for field in ("merge", "twin"):
            value = entry.get(field, held.get(field))
            if field not in got and value is not None:
                got[field] = value
        out.append(got)
    return out


def derive_stage_map(entry):
    """The ordered `{stage key: role}` map of one workflow entry's stage rows (TOOL-dBoundRoles-22 S2),
    read from `derive_stage_rows`, which no key or role defaults: the one map every reader of an
    entry's stages takes. `{}` where the entry holds no rows, and a row that is not a table, or whose
    `key` or `role` is not a string, is skipped, since R9 names it. A key repeated in its entry keeps
    its first row's role."""
    out = {}
    for row in derive_stage_rows(entry, {}):
        if isinstance(row.get("key"), str) and isinstance(row.get("role"), str):
            out.setdefault(row["key"], row["role"])
    return out


def parse_role_shapes(value):
    """The kinds a role's `shapes` value declares (TOOL-dBoundRoles-16 S5), comma-separated, in order."""
    return [s.strip() for s in (value or "").split(",") if s.strip()]


def read_agent_limit(root):
    """The repository's agent limit (TOOL-dBoundRoles-22 S5): the resolved value of
    `runtime.agents-in-flight` in the repository at `root`, whatever its source, through
    `read_policy_setting` with its catalogue default, or None where no policy kit answers. A refusal of
    the reader raises its RolesError."""
    value = read_policy_setting("runtime.agents-in-flight", root, with_default=True)
    return None if value is None else int(value)


def load_loop_lib(kit_dir):
    """`(kit, loop_lib)`: the loop kit's directory, found by `resolve_kit_dir` from `kit_dir`, and its reader module,
    imported in this process. LookupError or ImportError where the kit does not resolve."""
    import sys
    kit = str(resolve_kit_dir("loop", "loop_lib.py", kit_dir))
    if kit not in sys.path:
        sys.path.insert(0, kit)
    import loop_lib  # the loop kit's reader, found above
    return kit, loop_lib


def read_workflow_order(kit_dir):
    """`{workflow name: order}` from the loop definition (TOOL-dDeclaredLoop-1): each workflow's build
    order, 0 for an any-time one, which this kit's table no longer carries, by `load_loop_lib`'s reader. No
    loop kit, or a definition its reader refuses, raises RolesError naming it."""
    try:
        kit, loop_lib = load_loop_lib(kit_dir)
    except (LookupError, ImportError) as exc:
        raise RolesError("no loop kit places the workflows: %s" % exc)
    try:
        return loop_lib.read_workflow_order(kit)
    except loop_lib.LoopError as exc:
        raise RolesError("the loop definition does not read: %s" % exc)


def extract_workflow_harnesses(workflows):
    """The `harness` value of each `[[workflow]]` entry whose `driver` is `workflow`, in table order."""
    return [w.get("harness") for w in workflows if w.get("driver") == "workflow"]


def load_gate_leg_names(tool_root):
    """The leg names of `<tool root>/gate-legs.json`, or None when it is absent, unreadable, not
    JSON, or not a list of objects each carrying a string `name`."""
    try:
        with open(pathlib.Path(tool_root) / GATE_MANIFEST, encoding="utf-8") as fh:
            legs = json.load(fh)
    except (OSError, ValueError):
        return None
    if not isinstance(legs, list) or not all(isinstance(g, dict) and isinstance(g.get("name"), str) for g in legs):
        return None
    return {g["name"] for g in legs}


def check_gate_names(names, legs, where):
    """`(defects, notes)` of one role's granted leg names `names` against `legs`, the tool root's gate
    manifest's names or None where it does not read (TOOL-dBoundRoles-21 S6), `where` the prefix each
    line opens with, `<file>: <rule> — <key>`. A name ending in `?` is optional (TOOL-aOrientedCast-13):
    a leg the manifest lacks is a note rather than a defect, and a `?` alone names no leg. Both grant
    homes, the house file's `[gates]` row and a role's `gates` field, are graded here."""
    defects, notes = [], []
    for n in names:
        leg = n[:-1] if n.endswith("?") else n
        if not leg:
            defects.append("%s — %r names no leg" % (where, n))
        elif legs is not None and leg not in legs:
            if leg == n:
                defects.append("%s — %r names no leg of %s" % (where, n, GATE_MANIFEST))
            else:
                notes.append("holds no leg '%s', which %s marks optional, so it is granted no such leg here"
                             % (leg, where))
    return defects, notes


def load_policy(kit_dir, roles, workflows, notes=None):
    """The parsed `house/policy.toml`, validated against the roles and the workflow table.

    Every defect is collected, then raised once as a RolesError with one line per defect, each
    naming the file, the dotted key and the rule (R12). An absent file is an empty fallback
    (TOOL-dBoundRoles-21 S7): the returned policy holds no `effort` table, so each level falls to the
    policy keys and the role's declared `effort`. An unreadable or unparsable file refuses.

    `gates` in the returned policy is the MERGED grant (TOOL-dBoundRoles-21 S6, §8 F10): each role
    slot maps to the legs of its `gates` field, else to the house file's `[gates]` row only where the
    role sets no field, so every reader takes this one map. `[gates]` (TOOL-aOrientedCast-11) maps a
    role slot whose `agent` is true to the gate legs it may run, by name; both homes are graded by
    `check_gate_names` against the tool root's gate manifest, only when that manifest reads; when it
    does not, one line is appended to `notes` (when given) instead of a defect. A name ending in `?`
    is OPTIONAL (TOOL-aOrientedCast-13): a leg the manifest lacks is a note rather than a defect, and
    the returned grant carries every name with its `?` taken off. `declared` maps each role slot to
    its front matter's `effort`, the last step of the effort order.

    `[effort.profiles.<name>]` (TOOL-aProfiledEffort-1) is a level table for one model family: a
    `match` list of words and the keys of `[effort]` itself, graded by the same helper. A word two
    profiles hold is a defect on the later one. Which words are model families is not checked, so
    two profiles holding different words of one id load, and `resolve_profile` refuses that id.

    Every level of either table is held to `EFFORT_FLOOR` (TOOL-dBoundRoles-23 S5): a house level below it is
    an R12 defect naming the floor and the policy key the owner writes instead, `check_effort_floor`'s line.
    """
    path = pathlib.Path(kit_dir) / "house" / "policy.toml"
    where = path.as_posix()
    present = True
    try:
        with open(path, "rb") as fh:
            data = tomllib.load(fh)
    except FileNotFoundError:   # the empty fallback: no house level, no house grant
        data, present = {}, False
    except OSError as e:
        raise RolesError("%s: R12 — the policy file cannot be read — %s" % (where, e.strerror))
    except tomllib.TOMLDecodeError as e:
        raise RolesError("%s: R12 — the policy file is not valid TOML — %s" % (where, e))
    bad = []

    def check_level(key, value):
        if value not in EFFORT_LEVELS:
            bad.append("%s: R12 — %s — %r is not a level; the levels are %s"
                       % (where, key, value, ", ".join(EFFORT_LEVELS)))
            return
        # TOOL-dBoundRoles-23 S5: the house file is a fallback held to the floor, a profile's levels included
        try:
            check_effort_floor(value, "the house file's " + key)
        except RolesError as e:
            bad.append("%s: R12 — %s — %s" % (where, key, e))

    by_name = {w.get("name"): w for w in workflows}

    def check_effort_table(at, table, own):
        """The checks of one level table, `[effort]` or a profile, whose dotted key is `at` and
        which holds the key `own` beside POLICY_EFFORT_KEYS."""
        for k in table:
            if k not in POLICY_EFFORT_KEYS + (own,):
                bad.append("%s: R12 — %s.%s — unknown key; %s holds %s"
                           % (where, at, k, at, ", ".join(POLICY_EFFORT_KEYS + (own,))))
        if "default" not in table:
            bad.append("%s: R12 — %s.default — is absent" % (where, at))
        else:
            check_level(at + ".default", table["default"])
        role_levels = table.get("roles", {})
        if not isinstance(role_levels, dict):
            role_levels = {}
            bad.append("%s: R12 — %s.roles — is not a table" % (where, at))
        for slot, level in role_levels.items():
            key = "%s.roles.%s" % (at, slot)
            check_level(key, level)
            if slot not in roles:
                bad.append("%s: R12 — %s — names no role file" % (where, key))
            elif roles[slot]["keys"].get("agent", "true") == "false":
                bad.append("%s: R12 — %s — names an agent: false role, so no agent type carries it"
                           % (where, key))
        stage_levels = table.get("stages", {})
        if not isinstance(stage_levels, dict):
            stage_levels = {}
            bad.append("%s: R12 — %s.stages — is not a table" % (where, at))
        for name, levels in stage_levels.items():
            key = "%s.stages.%s" % (at, name)
            if not isinstance(levels, dict):
                bad.append("%s: R12 — %s — is not a table" % (where, key))
                continue
            if name not in by_name:
                bad.append("%s: R12 — %s — names no workflow" % (where, key))
                continue
            held = derive_stage_map(by_name[name])
            if not held:
                bad.append("%s: R12 — %s — the workflow %s has no stage rows" % (where, key, name))
                continue
            for stage, level in levels.items():
                check_level("%s.%s" % (key, stage), level)
                if stage not in held:
                    bad.append("%s: R12 — %s.%s — is not a stage key of %s, whose keys are %s"
                               % (where, key, stage, name, ", ".join(sorted(held))))

    for k in data:
        if k not in POLICY_TABLES:
            bad.append("%s: R12 — %s — unknown top-level key; the tables are %s"
                       % (where, k, " and ".join(POLICY_TABLES)))
    effort = data.get("effort", {})
    if not isinstance(effort, dict):
        effort = {}
        bad.append("%s: R12 — effort — is not a table" % where)
    if present:
        check_effort_table("effort", effort, "profiles")
    profiles = effort.get("profiles", {})
    if not isinstance(profiles, dict):
        profiles = {}
        bad.append("%s: R12 — effort.profiles — is not a table" % where)
    matched = {}
    for name, profile in profiles.items():
        at = "effort.profiles." + name
        if not isinstance(profile, dict):
            bad.append("%s: R12 — %s — is not a table" % (where, at))
            continue
        check_effort_table(at, profile, "match")
        words = profile.get("match")
        if "match" not in profile:
            bad.append("%s: R12 — %s.match — is absent" % (where, at))
        elif not isinstance(words, list) or not all(isinstance(w, str) for w in words):
            bad.append("%s: R12 — %s.match — is not a list of strings" % (where, at))
        elif not words:
            bad.append("%s: R12 — %s.match — is empty, so the profile matches no model" % (where, at))
        else:
            for word in words:
                if not MODEL_SEGMENT_RE.fullmatch(word):
                    bad.append("%s: R12 — %s.match — %r is not one word; an entry is one run of "
                               "lower-case letters and digits" % (where, at, word))
                elif matched.setdefault(word, name) != name:
                    bad.append("%s: R12 — %s.match — %r is also in effort.profiles.%s.match, so two "
                               "profiles match one model" % (where, at, word, matched[word]))
    gates = data.get("gates", {})
    if not isinstance(gates, dict):
        gates = {}
        bad.append("%s: R12 — gates — is not a table" % where)
    manifest = (pathlib.Path(kit_dir).parent / GATE_MANIFEST).as_posix()
    # each role's `gates` field, comma-separated as `[gates]` spells a row's names (TOOL-dBoundRoles-21 S6)
    fields = {slot: [n.strip() for n in r["keys"]["gates"].split(",") if n.strip()]
              for slot, r in roles.items() if "gates" in r["keys"]}
    legs = load_gate_leg_names(pathlib.Path(kit_dir).parent) if gates or fields else None
    graded = []   # `(where, names)` of every grant, the house rows first, then the fields
    for slot, names in gates.items():
        key = "gates." + slot
        if slot not in roles:
            bad.append("%s: R12 — %s — names no role file" % (where, key))
        elif roles[slot]["keys"].get("agent", "true") == "false":
            bad.append("%s: R12 — %s — names an agent: false role, so no agent type carries it"
                       % (where, key))
        if not isinstance(names, list) or not all(isinstance(n, str) for n in names):
            bad.append("%s: R12 — %s — is not a list of strings" % (where, key))
            continue
        graded.append(("%s: R12 — %s" % (where, key), names))
    for slot, names in fields.items():
        at = "%s: R2 — gates" % roles[slot]["path"].as_posix()
        if roles[slot]["keys"].get("agent", "true") == "false":
            bad.append("%s — is set on an agent: false role, so no agent type carries it" % at)
        graded.append((at, names))
    for at, names in graded:
        defects, said = check_gate_names(names, legs, at)
        bad.extend(defects)
        if notes is not None:
            notes.extend("%s %s" % (manifest, n) for n in said)
    if (gates or fields) and legs is None and notes is not None:
        notes.append("%s cannot be read, so the leg names under [gates] in %s and in the roles' gates "
                     "fields are not checked" % (manifest, where))
    if bad:
        raise RolesError("\n".join(bad))
    data["gates"] = {slot: [n[:-1] if n.endswith("?") else n for n in names]
                     for slot, names in {**gates, **fields}.items()}
    data["declared"] = {slot: r["keys"].get("effort") for slot, r in roles.items()}
    return data


def load_stand_in_waivers(root, memory_root, roles):
    """`(rows, defects)` of `<MEMORY_ROOT>/project/role-stand-in-waiver.txt` (TOOL-aOrientedCast-19).

    `rows` maps `(build, role)` to `{"line", "date", "who", "role", "build", "reason"}` for each
    valid row; `defects` holds one `<registry>:<line>: R15 — <what>` line per invalid row, naming
    the first field that fails. A row is five TAB-separated fields split at the first four TABs,
    `<date>`, `owner <who>`, `<role>`, `<build>`, `<reason>`; blank lines and `#` lines are ignored. A
    second row for a `(build, role)` already held is a defect, and the first stays valid. An absent
    registry yields neither; nothing here raises on a row. `roles` is `load_roles`'s shape.
    """
    rel = (pathlib.Path(memory_root) / "project" / STAND_IN_WAIVER).as_posix()
    path = pathlib.Path(root) / rel
    rows, defects = {}, []
    if not path.is_file():
        return rows, defects
    try:
        text = load_text(path)
    except (RolesError, UnicodeDecodeError) as e:
        return rows, ["%s: R15 — the registry cannot be read as UTF-8 — %s" % (rel, e)]
    for n, line in enumerate(text.split("\n"), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        fields = line.split("\t", 4)
        what = None
        if len(fields) < 5:
            what = "is %d TAB-separated field(s), and a row is five: date, owner, role, build, reason" % len(fields)
        else:
            date, who, role, build, reason = fields
            try:
                dated = WAIVER_DATE_RE.match(date) and datetime.date.fromisoformat(date)
            except ValueError:
                dated = None
            agent = roles.get(role, {}).get("keys", {}).get("agent", "true")
            if not dated:
                what = "date '%s' is not a YYYY-MM-DD calendar date" % date
            elif not WAIVER_OWNER_RE.match(who):
                what = "attribution '%s' is not 'owner <who>', so the row is not the owner's" % who
            elif role not in roles:
                what = "role '%s' names no role file" % role
            elif agent == "false":
                what = "role '%s' is an agent: false role, which is never spawned, so nothing stands in for it" % role
            elif not SLUG_RE.match(build):
                what = "build '%s' is not a slug of letters" % build
            elif not reason.strip():
                what = "the reason is empty; a waiver says why the role cannot be spawned"
            elif (build, role) in rows:
                what = "repeats the row for role %s in build %s at line %d" % (role, build, rows[(build, role)]["line"])
            else:
                rows[(build, role)] = {"line": n, "date": date, "who": who[len("owner "):], "role": role,
                                       "build": build, "reason": reason.strip()}
        if what:
            defects.append("%s:%d: R15 — %s" % (rel, n, what))
    return rows, defects


def scan_stand_in_declarations(root, memory_root):
    """`(declarations, defects)`: every `<MEMORY_ROOT>/builds/*/prompts/*-stand-in.md`, sorted, read
    through its `gov:handoff` marker as `{"path", "role", "build", "unit"}`, `path` root-relative
    (TOOL-aOrientedCast-19). A tailed file with no marker line is one `<path>: R15 — ` defect: its
    name declares a stand-in and it names no role. A handoff without the tail is never read."""
    root = pathlib.Path(root)
    found, defects = [], []
    for p in sorted((root / memory_root / "builds").glob("*/prompts/*%s.md" % STAND_IN_TAIL)):
        rel = p.relative_to(root).as_posix()
        try:
            m = extract_unfenced_marker(load_text(p))
        except (RolesError, UnicodeDecodeError) as e:
            defects.append("%s: R15 — the stand-in declaration cannot be read as UTF-8 — %s" % (rel, e))
            continue
        if not m:
            defects.append("%s: R15 — named as a stand-in declaration and carries no gov:handoff "
                           "marker line, so it names no role" % rel)
            continue
        found.append({"path": rel, "role": m.group("role"), "build": m.group("build"), "unit": m.group("unit")})
    return found, defects


def derive_answers_value(path, task_sha):
    """`<path> task-sha=<task_sha>`, the one value a return's `**Answers:**` line and a harness return's
    `answers` field carry: `path` the work order's repo-relative path, forward-slashed (TOOL-dBoundRoles-17 S4)."""
    return "%s task-sha=%s" % (pathlib.PurePath(str(path).replace("\\", "/")).as_posix(), task_sha)


def extract_return_object(text, template):
    """`(object, why)` of a direct reply read against `template`, `parse_return_template`'s triples
    (TOOL-dBoundRoles-5 S1): the reply's last fenced `json` block, which must parse as a JSON object;
    else the whole reply where it parses as one JSON object; else, for a template with no required `list` field,
    the `key: value` lines outside every fence naming the template's fields, the block shape the
    orientation return takes, the first line naming a field winning and an `int` field's digits read as
    an integer. `(None, why)` where none of the three holds, `why` saying which.

    Of those lines a `text` field holds its opening line and every line after it, up to the next line outside
    a fence that names a field of the template (TOOL-dUncutBrief-2 S1): a blank line, a fenced block and a word
    and a colon naming no field are kept as written, and `RETURN_EDGE_RE` cuts the blank lines at the value's two
    ends. Every other kind is one line, and so is `answers`, which its callers type `text` and
    `ANSWERS_VALUE_RE` holds to one line. The `## Establishes` and `## Upstream` headings end the field before them,
    and their sections, each up to the next field or `## ` line, are read by `read_return_section` and left to it. A non-blank line belonging to no field, one before the first field, one
    after a one-line field, or one naming a field already found and what follows it, is left out, and beside an
    object read from lines the second item names those lines by number, empty where there is none (S2).

    WHAT THIS DOES NOT CHECK: whether a joined line was meant for the field it follows, a sign-off after the
    last field included; that a line opening with a field's name and a colon was meant to open that field; and
    prose outside a JSON return's block, which is dropped unnamed."""
    text = str(text or "").replace("\r\n", "\n")
    blocks = RETURN_JSON_FENCE_RE.findall(text)
    if blocks:
        try:
            obj = json.loads(blocks[-1][1])
        except (ValueError, RecursionError):
            obj = None
        return (obj, "") if isinstance(obj, dict) else (None, "the reply's last `json` block is no JSON object")
    try:
        obj = json.loads(text.strip())
    except (ValueError, RecursionError):
        obj = None
    if isinstance(obj, dict):
        return obj, ""
    if any(kind == "list" and not optional for _name, kind, optional in template):
        return None, ("the reply holds no `json` block and is no JSON object, and a template with a "
                      "required `list` field is read from JSON alone")
    kinds = {name: kind for name, kind, _optional in template}
    unfenced = {n for n, line in read_unfenced_lines(text) if line is not None}
    found, held, left = {}, None, []   # `held` names the `text` field still open, `left` the lines of no field
    heads, section = {"## " + ESTABLISHES_HEAD, "## " + UPSTREAM_HEAD}, False   # `section`: inside one of the two
    for n, line in enumerate(text.split("\n"), 1):
        m = RETURN_LINE_RE.match(line.strip()) if n in unfenced else None
        name = m.group(1) if m and m.group(1) in kinds else None
        section = line.rstrip() in heads or section and not name and not line.startswith("## ")
        if section:
            held = None
        elif name and name not in found:
            value = m.group(2)
            found[name] = int(value) if kinds[name] == "int" and re.fullmatch(r"-?[0-9]+", value) else value
            held = name if kinds[name] == "text" and name != "answers" else None
        elif held and not name:
            found[held] += "\n" + line
        else:
            held = None
            left += [n] if line.strip() else []
    if found:
        return ({name: RETURN_EDGE_RE.sub("", value) if isinstance(value, str) else value
                 for name, value in found.items()},
                "line(s) %s of the reply belong to no field" % ", ".join(map(str, left)) if left else "")
    return None, ("the reply holds no `json` block, is no JSON object, and names none of the template's "
                  "fields on a `key: value` line")


def check_return_value(name, kind, value, root):
    """The defect lines of one return field's value by the value rules of TOOL-dBoundRoles-5 §4: `text`
    a non-empty string; `sha` 7 to 40 hex digits naming a commit `git cat-file -e <sha>^{commit}`
    resolves in `root`; `path` a repo-relative string with no `..` segment naming a file under `root`;
    `list` a JSON array; `int` a JSON integer; a closed set one of its values."""
    shown = json.dumps(value, ensure_ascii=False)
    shown = shown if len(shown) <= 80 else shown[:77] + "..."
    if isinstance(kind, tuple):
        if isinstance(value, str) and value in kind:
            return []
        return ["%s — %s is outside its set %s" % (name, shown, "|".join(kind))]
    if kind == "list":
        ok = isinstance(value, list)
    elif kind == "int":
        ok = isinstance(value, int) and not isinstance(value, bool)
    else:
        ok = isinstance(value, str) and bool(value.strip())
    if not ok:
        return ["%s — %s is not %s" % (name, shown, "a non-empty string" if kind == "text"
                                        else "a string, as %s is" % RETURN_TYPE_WORDS[kind]
                                        if kind in ("sha", "path") else RETURN_TYPE_WORDS[kind])]
    if kind == "sha":
        if not RETURN_SHA_RE.match(value):
            return ["%s — %s is not a sha of 7 to 40 hex digits" % (name, shown)]
        if run_slot_reader(["cat-file", "-e", value + "^{commit}"], root, CODE_BOUND_S, program="git")[1]:
            return ["%s — %s names no commit in %s" % (name, shown, pathlib.Path(root).as_posix())]
    if kind == "path":
        rel = value.replace("\\", "/")
        if rel.startswith("/") or re.match(r"^[A-Za-z]:", rel) or ".." in rel.split("/"):
            return ["%s — %s is not a repo-relative path free of `..` segments" % (name, shown)]
        if not (pathlib.Path(root) / rel).is_file():
            return ["%s — %s names no file under %s" % (name, shown, pathlib.Path(root).as_posix())]
    return []


def check_return(role, text, root=None, work_order=None):
    """The defect lines of a direct return checked against its role's typed `return` template, shared
    interface I16 (TOOL-dBoundRoles-5 S1); an empty list is a valid return. `role` is a slot of
    `load_roles`, its template read by `parse_return_template`, and the return object is
    `extract_return_object`'s. Each line names a field, or `return object`, and the rule: no return
    object; a required field absent; a field the template does not name; a value `check_return_value`
    refuses, a `sha` naming no commit in `root` and a `path` naming no file under it included; an
    `answers` value off `ANSWERS_VALUE_RE`; and, with `work_order` a `(path, task_sha)` pair, an
    `answers` other than `derive_answers_value`'s for it, `answers` then read and admitted beside the template's
    fields, from `key: value` lines as from JSON (TOOL-dUncutBrief-2 S4). `root` defaults to the toplevel of
    the working directory. RolesError on a slot the catalogue lacks, or a role file or template that does not
    parse.

    THE ROWS (TOOL-dFurnishedOrders-19 S2, S5). The template is `load_return_template`'s, so every return declares
    `establishes`, `read_establishes`' of the reply, each row graded by `check_establishes_rows`. Where the work
    order hands rows, `read_upstream_rows`', the return answers them in `upstream`, `read_upstream_answers`' of the
    reply, graded by `check_upstream_answers`, one defect naming the class and the row, on every edge alike. A
    return with no JSON holds both as its `## Establishes` and `## Upstream` sections. Where the work order frames a
    batch, `read_batch_units`', the return's `tasks` is graded over its units the same way, a missing `tasks` as one
    that drops them all; an arm's return owes none (TOOL-dFurnishedOrders-29 S13).

    With `work_order` given, a `list` field longer than the bound the work order's return contract states
    for it, `read_return_bounds`' read of that file under `root`, is a defect naming the field and the
    bound (TOOL-dBoundRoles-23 S3).

    A return whose `outcome` is an arm's of `load_return_arms`, `refused`, `probe` or `contradicted`, is read against that arm
    rather than the role's template, the role's own `answers` field kept beside it: each arm field is graded by
    `check_return_arm`, the refusal's and its `optional` ones by `check_refusal_arm`, the repair's keys and found line
    by `check_repair_fields`, an empty field and a value
    outside its set, an `actor` off the five forms or a `kind` off `kinds`, each a line naming the field, and a
    field neither names is a defect as above (TOOL-dBoundRoles-26 S2, TOOL-dFurnishedOrders-15 S2). An arm's return
    answers the rows it was handed as any other does (TOOL-dFurnishedOrders-24 S2); it need carry no `establishes`,
    and one it does carry is graded as above.

    WHAT THIS DOES NOT CHECK: that an `answers` is present where the work order is given, the field's
    presence being TOOL-dBoundRoles-17's; what a `text` value says; nor which commit a `sha` names; nor a
    bound where the work order file does not read or its `### return` block states none; nor a line of a
    `key: value` return belonging to no field, which `extract_return_object` names and
    `handoff.read_framing` alone refuses."""
    roles = load_roles(pathlib.Path(__file__).absolute().parent)
    if role not in roles:
        raise RolesError("no role '%s' in the catalogue; its slots are %s" % (role, ", ".join(roles)))
    template = parse_return_template(roles[role]["keys"].get("return"))
    if root is None:
        root = run_slot_reader(["rev-parse", "--show-toplevel"], ".", CODE_BOUND_S, program="git")[0].strip() or "."
    obj, why = extract_return_object(text, template + ([("answers", "text", True)] if work_order is not None else []))
    # TOOL-dBoundRoles-26 S2, TOOL-dFurnishedOrders-15 S2: a return whose `outcome` is an arm's is read against the
    # arm, not the role's template: its fields read again under the arm's names, the role's own `answers` kept
    # beside them, and each arm field graded by the arm's own check alone
    defects, graded, armed = [], [], False
    fields = load_return_fields()
    for arm, table in load_return_arms().items():
        if obj is not None and obj.get("outcome") != table["outcome"]:
            continue
        shape = [("outcome", (table["outcome"],), False)] + [(f, "text", False) for f in table["fields"]] \
            + table["optional"] + [t for t in template if t[0] == "answers"]
        read, _why = extract_return_object(text, shape + ([] if any(t[0] == "answers" for t in shape)
                                                          else [("answers", "text", True)]))
        if isinstance(read, dict) and read.get("outcome") == table["outcome"]:
            template, obj, armed = shape + [(n, k, True) for n, k, _o in fields], read, True
            defects = check_refusal_arm(obj, table) if arm == "refusal" else check_return_arm(obj, arm, table)
            if arm == "repair" and not defects:   # TOOL-dFurnishedOrders-7 S2: its fields are a repair row's
                defects = check_repair_fields(obj)
            graded = table["fields"] + [t[0] for t in table["optional"]]
            break
    if obj is None:
        return ["return object — %s" % why]
    # TOOL-dFurnishedOrders-19 S2 S5: the rows the return establishes, and its answers to the rows it was handed, each
    # its JSON field or its section, joined to the object read above, whose own template decides how a reply is read
    template = template if armed else template + fields
    rows = read_upstream_rows(work_order, root) if work_order is not None else []
    said = {ESTABLISHES_FIELD: read_establishes(text)}
    if rows:
        said[UPSTREAM_FIELD] = read_upstream_answers(text)
    obj = dict(obj, **{name: got for name, got in said.items() if got is not None})
    kinds = {name: kind for name, kind, _optional in template}
    for name, kind, optional in template:
        if name in graded:
            continue
        if name in obj:
            defects += check_return_value(name, kind, obj[name], root)
        elif not optional:
            defects.append("%s — a required field is absent" % name)
    admitted = "answers" in kinds or work_order is not None
    for name in obj:
        if name not in kinds and not (name == "answers" and admitted) and not (name == UPSTREAM_FIELD and rows):
            defects.append("%s — a field the template does not name; its fields are %s" % (name, ", ".join(kinds)))
    if "answers" in obj and admitted:
        said = obj["answers"]
        if not isinstance(said, str) or not ANSWERS_VALUE_RE.fullmatch(said):
            defects.append("answers — %s is not `<work order path> task-sha=<12 hex>`"
                           % json.dumps(said, ensure_ascii=False)[:80])
        elif work_order is not None and said != derive_answers_value(*work_order):
            defects.append("answers — %s is not %s, the work order this agent was handed"
                           % (json.dumps(said, ensure_ascii=False), derive_answers_value(*work_order)))
    bounds = read_return_bounds(root, work_order) if work_order is not None else {}
    for name, kind, _optional in template:
        value = obj.get(name)
        if kind == "list" and name in bounds and isinstance(value, list) and len(value) > bounds[name]:
            defects.append("%s — %d entries, past the bound of %d the work order's return contract states, `%s`"
                           % (name, len(value), bounds[name], RETURN_BOUND_LINE % (name, bounds[name])))
    if isinstance(obj.get(ESTABLISHES_FIELD), list):
        defects += check_establishes_rows(obj[ESTABLISHES_FIELD])
    if rows:
        defects += check_upstream_answers(role, rows, obj.get(UPSTREAM_FIELD, []))
    units = [] if armed or work_order is None else read_batch_units(read_work_order_text(root, work_order) or "")
    if units and isinstance(obj.get(TASKS_FIELD, []), list):   # any other value is a `check_return_value` defect
        defects += check_upstream_answers(role, units, obj.get(TASKS_FIELD, []), TASKS_FIELD)
    return defects


def read_batch_units(text):
    """The unit ids of the batch the prompt writer's task `text` frames (TOOL-dFurnishedOrders-2 S4), in order: one per
    `### input:work-order:<unit id>` head outside every fence; `[]` for a task framing one unit."""
    head = "### %s:" % WORK_ORDER_KEY
    return [line.rstrip()[len(head):] for _n, line in read_unfenced_lines(text) if line and line.startswith(head)]


def read_return_section(text, heading):
    """The bullets under the first `## <heading>` line of a return, in order, each less its `- ` marker and stripped,
    up to the next `## ` line; None where the return holds no such heading. The loop kit's reader of the same two
    sections reads them the same way, a line in a fence included, so one return has one reading."""
    lines = [ln.rstrip() for ln in str(text or "").replace("\r\n", "\n").split("\n")]
    if "## " + heading not in lines:
        return None
    body = lines[lines.index("## " + heading) + 1:]
    end = next((n for n, ln in enumerate(body) if ln.startswith("## ")), len(body))
    return [ln[2:].strip() for ln in body[:end] if ln.startswith("- ")]


def read_establishes(text):
    """The rows a return establishes (TOOL-dFurnishedOrders-19 S2): the `establishes` value of its JSON object, as it
    stands, else the rows of its `## Establishes` section; None where it holds neither."""
    obj, _why = extract_return_object(text, [])
    if obj is not None and ESTABLISHES_FIELD in obj:
        return obj[ESTABLISHES_FIELD]
    return read_return_section(text, ESTABLISHES_HEAD)


def read_upstream_answers(text):
    """The answers a return gives the rows it was handed (TOOL-dFurnishedOrders-19 §4 "A markdown return"): the
    `upstream` value of its JSON object, as it stands, else one `{id, answer, reason}` per `- <row id> · <answer> ·
    <reason>` line of its `## Upstream` section, a part a line lacks empty; None where it holds neither."""
    obj, _why = extract_return_object(text, [])
    if obj is not None and UPSTREAM_FIELD in obj:
        return obj[UPSTREAM_FIELD]
    lines = read_return_section(text, UPSTREAM_HEAD)
    return None if lines is None else [
        dict(zip(("id", "answer", "reason"), [p.strip() for p in ln.split(ROW_SEP, 2)] + ["", ""])) for ln in lines]


def check_establishes_rows(rows):
    """The defect lines of a return's `establishes` rows (TOOL-dFurnishedOrders-19 S2): one per row off `ROW_PATTERN`,
    naming the kind where the kind is none of `ESTABLISH_KINDS`, one per `repair` row whose text `parse_repair_line`
    refuses, naming the row id and the field (TOOL-dFurnishedOrders-7 S2), and one per row id an earlier row took."""
    defects, seen = [], set()
    for row in rows:
        shown = json.dumps(row, ensure_ascii=False)[:80]
        parts = row.split(ROW_SEP, 2) if isinstance(row, str) else []
        if len(parts) == 3 and parts[1] not in ESTABLISH_KINDS:
            defects.append("%s — the kind %s of the row %s is none of %s"
                           % (ESTABLISHES_FIELD, parts[1], shown, ", ".join(ESTABLISH_KINDS)))
        elif not isinstance(row, str) or not re.fullmatch(ROW_PATTERN, row):
            defects.append("%s — %s is no row `<row id> · <kind> · <text>`, the id matching %s"
                           % (ESTABLISHES_FIELD, shown, ROW_ID_PATTERN))
        elif parts[1] == "repair":
            try:
                parse_repair_line(parts[2])
            except RolesError as e:
                defects.append("%s — the repair row %s: %s" % (ESTABLISHES_FIELD, parts[0], e))
        if len(parts) == 3 and parts[0] in seen:
            defects.append("%s — the row id %s is given twice" % (ESTABLISHES_FIELD, parts[0]))
        seen.update(parts[:1])
    return defects


def check_upstream_answers(role, rows, answers, field=UPSTREAM_FIELD):
    """The defect lines of a return's `upstream` value against the ids `rows` its work order handed
    (TOOL-dFurnishedOrders-19 S5): `[]` where the `upstream` property of the shared member of
    `render_return_schema`'s schema for them admits it, else `upstream · <class> · <id>` per failure in the loop kit's five classes, `dropped` a handed id with
    no answer, `doubled` one answered twice, `invented` an answered id that was not handed, `bad-answer` an answer off
    `UPSTREAM_ANSWERS` and `no-reason` an empty reason; and the evaluator's own lines where no class names one.

    With `field` `TASKS_FIELD`, a batch's `tasks` against its units `rows`, joined on `unit` (TOOL-dFurnishedOrders-29
    S13): `tasks · <class> · <unit>` in the first three classes, else the evaluator's own lines, which name a framing
    field an entry lacks or leaves empty."""
    batch = field == TASKS_FIELD
    shared = render_return_schema(role, () if batch else rows, units=rows if batch else ())["allOf"][0]
    failures = check_return_schema(shared["properties"][field], answers)
    if not failures:
        return []
    given, key = {}, "unit" if batch else "id"
    for a in answers if isinstance(answers, list) else []:
        if isinstance(a, dict) and isinstance(a.get(key), str):
            given.setdefault(a[key], []).append(a)
    named = [("dropped", r) for r in rows if r not in given] \
        + [("doubled", r) for r in rows if len(given.get(r, ())) > 1] + [("invented", r) for r in given if r not in rows]
    for r in () if batch else rows:
        if len(given.get(r, ())) == 1:
            named += [("bad-answer", r)] if given[r][0].get("answer") not in UPSTREAM_ANSWERS else \
                [("no-reason", r)] if not given[r][0].get("reason") else []
    return [ROW_SEP.join((field, cls, r)) for cls, r in named] \
        or ["%s — %s" % (field, line) for line in failures]


def render_return_schema(role, rows, kit_dir=None, units=()):
    """The JSON Schema of one work order's return (TOOL-dFurnishedOrders-19 S4), `{"allOf": [<shared>], "anyOf":
    [<template>, <arm>...]}`, one branch per outcome (TOOL-dFurnishedOrders-24 S1). The template's branch requires each
    field of the role's own template that is not optional, each typed by `RETURN_TYPE_SCHEMAS`, a closed set an `enum`;
    each arm of `load_return_arms` takes one, its `outcome` a `const` and each of its fields a non-empty string.

    The shared member holds what every outcome carries, `load_return_fields`' fields, `establishes` an array of
    `ROW_PATTERN` strings; and, with `rows`, the ids the order hands, an `upstream` array answering each once: the ids
    are the one `enum`, the array is as long as they are at most, and it contains each. With `units`, the batch a
    prompt writer's order frames, `tasks` is shaped over them the same way, each entry holding `job` and `nostop` and
    no empty framing field, and required on the role's own branch alone, so a refusal owes none
    (TOOL-dFurnishedOrders-29 S13). `role` is a slot of the catalogue at `kit_dir`, this file's folder when None. It
    emits only `SCHEMA_KEYWORDS`.

    WHAT IT DOES NOT STATE: an arm field's value set, an `actor` or a `kind`, which `check_return_arm` alone grades,
    nor a field no branch names, which is `check_return`'s to refuse."""
    roles = load_roles(kit_dir or pathlib.Path(__file__).absolute().parent)
    if role not in roles:
        raise RolesError("no role '%s' in the catalogue; its slots are %s" % (role, ", ".join(roles)))
    shared, own = ({"type": "object", "required": [], "properties": {}} for _ in range(2))
    everywhere = [name for name, _kind, _optional in load_return_fields()]
    for name, kind, optional in load_return_template(roles[role]["keys"].get("return")):
        part = shared if name in everywhere else own
        part["properties"][name] = {"enum": list(kind)} if isinstance(kind, tuple) else dict(RETURN_TYPE_SCHEMAS[kind])
        part["required"] += [] if optional else [name]
    shared["properties"][ESTABLISHES_FIELD]["items"] = {"type": "string", "pattern": ROW_PATTERN}
    if rows:
        shared["required"].append(UPSTREAM_FIELD)
        shared["properties"][UPSTREAM_FIELD] = {
            "type": "array", "maxItems": len(rows),
            "items": {"type": "object", "required": ["id", "answer", "reason"], "additionalProperties": False,
                      "properties": {"id": {"enum": list(rows)}, "answer": {"enum": list(UPSTREAM_ANSWERS)},
                                     "reason": {"type": "string", "minLength": 1}}},
            "allOf": [{"contains": {"properties": {"id": {"const": r}}}} for r in rows]}
    if units:
        own["required"].append(TASKS_FIELD)
        shared["properties"][TASKS_FIELD] = {
            "type": "array", "maxItems": len(units),
            "items": {"type": "object", "required": ["unit", "job", "nostop"],
                      "properties": {"unit": {"enum": list(units)}, **{
                          name: {"type": "string", "pattern": r"\S"} for name, _head in FRAMING_FIELDS}}},
            "allOf": [{"contains": {"properties": {"unit": {"const": u}}}} for u in units]}
    arms = [{"type": "object", "required": ["outcome"] + table["fields"],
             "properties": {"outcome": {"const": table["outcome"]},
                            **{f: {"type": "string", "minLength": 1} for f in table["fields"]}}}
            for table in load_return_arms().values()]
    return {"allOf": [shared], "anyOf": [own] + arms}


def check_return_schema(schema, obj):
    """The failures of `obj` against the JSON Schema `schema`, one line each naming the place and the keyword; `[]`
    where it holds (TOOL-dFurnishedOrders-19 S5). The keywords are `SCHEMA_KEYWORDS`, and `schema` holding any other,
    at any depth, or a `type` outside `SCHEMA_TYPES`, is a RolesError naming it, so a keyword the renderer gains is
    evaluated here or refused, never passed over. A keyword reads only a value of its own type, as the draft has it.

    `anyOf` holds where one branch does. Where none does it is one failure, naming the object's own `outcome` and the
    outcomes the branches name (TOOL-dFurnishedOrders-37 S11): which field a branch missed is `check_return`'s to say.
    WHAT IT DOES NOT CHECK: `additionalProperties` as a schema, which is refused; only false forbids."""
    def scan_keywords(part):
        for key, value in part.items():
            if key not in SCHEMA_KEYWORDS:
                raise RolesError("schema keyword %s is none of %s" % (key, " ".join(SCHEMA_KEYWORDS)))
            if key == "type" and (not isinstance(value, str) or value not in SCHEMA_TYPES) \
                    or key == "additionalProperties" and not isinstance(value, bool):
                raise RolesError("schema keyword %s reads %s, which this evaluator does not know"
                                 % (key, json.dumps(value)))
        for sub in [*part.get("properties", {}).values(), *part.get("allOf", []), *part.get("anyOf", []),
                    *(part[k] for k in ("items", "contains") if k in part)]:
            scan_keywords(sub)

    def scan_failures(part, value, at):
        shown = json.dumps(value, ensure_ascii=False)[:80]
        kind = SCHEMA_TYPES.get(part.get("type"), object)
        if not isinstance(value, kind) or kind is int and isinstance(value, bool):
            return ["%s: type — %s is not %s" % (at, shown, part["type"])]
        out = []
        if "enum" in part and value not in part["enum"]:
            out.append("%s: enum — %s is none of %s" % (at, shown, ", ".join(map(str, part["enum"]))))
        if "const" in part and value != part["const"]:
            out.append("%s: const — %s is not %s" % (at, shown, part["const"]))
        if isinstance(value, str):
            # python's `$` also matches before a final line break, where the draft's does not
            if "pattern" in part and not re.search(re.sub(r"\$\Z", r"\\Z", part["pattern"]), value):
                out.append("%s: pattern — %s does not match %s" % (at, shown, part["pattern"]))
            if len(value) < part.get("minLength", 0):
                out.append("%s: minLength — %s is shorter than %d" % (at, shown, part["minLength"]))
        if isinstance(value, dict):
            known = part.get("properties", {})
            out += ["%s: required — %s is absent" % (at, k) for k in part.get("required", []) if k not in value]
            out += ["%s: additionalProperties — %s is not named" % (at, k) for k in value
                    if part.get("additionalProperties") is False and k not in known]
            for k in known:
                out += scan_failures(known[k], value[k], "%s.%s" % (at, k)) if k in value else []
        if isinstance(value, list):
            if len(value) > part.get("maxItems", len(value)):
                out.append("%s: maxItems — %d entries, past %d" % (at, len(value), part["maxItems"]))
            for n, item in enumerate(value if "items" in part else []):
                out += scan_failures(part["items"], item, "%s[%d]" % (at, n))
            if "contains" in part and all(scan_failures(part["contains"], item, at) for item in value):
                out.append("%s: contains — no entry matches %s" % (at, json.dumps(part["contains"], ensure_ascii=False)))
        for sub in part.get("allOf", []):
            out += scan_failures(sub, value, at)
        if "anyOf" in part and all(scan_failures(sub, value, at) for sub in part["anyOf"]):
            said = value.get("outcome") if isinstance(value, dict) else None
            words = [sub.get("properties", {}).get("outcome", {}) for sub in part["anyOf"]]
            words = [w["enum"] if "enum" in w else [w["const"]] if "const" in w else [] for w in words]
            out.append("%s: anyOf — no branch admits the outcome %s, only %s"
                       % (at, json.dumps(said, ensure_ascii=False)[:80], ", ".join(str(w) for own in words for w in own)))
        return out

    scan_keywords(schema)
    return scan_failures(schema, obj, "return")


def read_work_order_text(root, work_order):
    """The text of the work order `work_order`, a `(path, task_sha)` pair, read under `root`, CRLF folded; None where
    the path is not repo-relative and free of `..` segments, or its file does not read as UTF-8. WHAT IT DOES NOT
    CHECK: that the file's task-sha is the pair's."""
    rel = str(work_order[0] or "").replace("\\", "/")
    if not rel or rel.startswith("/") or re.match(r"^[A-Za-z]:", rel) or ".." in rel.split("/"):
        return None
    try:
        return (pathlib.Path(root) / rel).read_bytes().decode("utf-8").replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError):
        return None


def read_return_bounds(root, work_order):
    """`{field: bound}` of the `RETURN_BOUND_RE` lines of the last `### return` block of the work order
    `work_order`, `read_work_order_text`'s (TOOL-dBoundRoles-23 S3): the lines `read_unfenced_lines` yields from
    that heading to the next heading, so a line inside handed content is none. `{}` where the file does not read."""
    bounds, inside = {}, False
    for _n, line in read_unfenced_lines(read_work_order_text(root, work_order) or ""):
        if line is None:
            continue
        if line.startswith("#"):
            inside = line.rstrip() == "### return"
            bounds = {} if inside else bounds
            continue
        m = RETURN_BOUND_RE.match(line.rstrip()) if inside else None
        if m:
            bounds[m.group("field")] = int(m.group("bound"))
    return bounds


def read_answered_work_order(root, said):
    """`(rel, text, marker, why)` of the work order a return's `answers` value `said` names, read under `root`
    (TOOL-dBoundRoles-12 S3, and TOOL-dBoundRoles-26 S4's producer route): `rel` its repo-relative path, `text`
    its text with CRLF folded, `marker` its first `MARKER_RE` line outside a fence. Where one fails, `why` is the
    `answers — ` line naming it and the items not reached are None: a value off `ANSWERS_VALUE_RE`, a path that
    is not repo-relative and free of `..` segments, a file that does not read as UTF-8, and no marker line;
    `why` is '' for a work order that reads with its marker."""
    m = ANSWERS_VALUE_RE.fullmatch(said) if isinstance(said, str) else None
    if not m:
        return None, None, None, ("answers — %s is not `<work order path> task-sha=<12 hex>`"
                                  % json.dumps(said, ensure_ascii=False)[:80])
    rel = m.group("path")
    if rel.startswith("/") or re.match(r"^[A-Za-z]:", rel) or ".." in rel.split("/"):
        return rel, None, None, "answers — %s is not a repo-relative path free of `..` segments" % rel
    try:
        text = (pathlib.Path(root) / rel).read_bytes().decode("utf-8").replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError) as e:
        return rel, None, None, ("answers — the work order %s cannot be read under %s: %s"
                                 % (rel, pathlib.Path(root).as_posix(), getattr(e, "strerror", None) or e))
    marker = next((mk for _n, line in read_unfenced_lines(text) if line is not None
                   for mk in [MARKER_RE.fullmatch(line)] if mk), None)
    if marker is None:
        return rel, text, None, ("answers — %s carries no gov:handoff marker line outside a fence, so it is no "
                                 "rendered work order and names no role" % rel)
    return rel, text, marker, ""


#: A work order's upstream rows block, and one of its rows, `<upstream item>#<row id> · <kind> · <text>`, the loop
#: kit's `upstream.py rows` line (TOOL-dDeclaredLoop-29), which prints no `- ` marker; a row written with one reads the
#: same. `extract_row_ids` reads the ids and `extract_upstream_item` the first row's item.
UPSTREAM_ROWS_KEY = "upstream:rows"
UPSTREAM_ROW_RE = re.compile(r"^(?:- )?(?P<id>(?P<item>[^\s#]+)#[^\s#]+) · ")


#: The register a `### problems` row names as its item, so its id reads `problem#<problem id>` (TOOL-dFurnishedOrders-20).
PROBLEM_ITEM = "problem"


def extract_block_lines(text, key):
    """The lines of the work order `text`'s `### <key>` block, handed content inside the block's fence included,
    between that heading outside a fence and the next heading outside one; `[]` with no such block."""
    lines = str(text or "").split("\n")
    heads = [n for n, line in read_unfenced_lines(text or "") if line is not None and line.startswith("#")]
    start = next((n for n in heads if lines[n - 1].rstrip() == "### " + key), None)
    if start is None:
        return []
    return lines[start:next((n for n in heads if n > start), len(lines) + 1) - 1]


def extract_row_ids(lines):
    """The id, `<upstream item>#<row id>`, of each `UPSTREAM_ROW_RE` row among `lines`, in order, each once."""
    return list(dict.fromkeys(m.group("id") for m in map(UPSTREAM_ROW_RE.match, lines) if m))


def read_upstream_rows(work_order, root="."):
    """The ids of the rows the work order `work_order`, a `(path, task_sha)` pair read under `root`, hands in its
    `### upstream:rows` block, in order (TOOL-dFurnishedOrders-19 S3), then the `problem#<id>` ids of its `### problems`
    block (TOOL-dFurnishedOrders-20 S6), each id once; `[]` where it hands none or does not read."""
    text = read_work_order_text(root, work_order)
    problems = [i for i in extract_row_ids(extract_block_lines(text, "problems")) if i.startswith(PROBLEM_ITEM + "#")]
    return list(dict.fromkeys(extract_row_ids(extract_block_lines(text, UPSTREAM_ROWS_KEY)) + problems))


def extract_upstream_item(text):
    """The upstream item of the first row of the work order `text`'s `### upstream:rows` block, in the rows' own
    order (TOOL-dBoundRoles-26 §4, the producer route); None where the work order holds no such block or the block
    no row naming an item."""
    items = (r.partition("#")[0] for r in extract_row_ids(extract_block_lines(text, UPSTREAM_ROWS_KEY)))
    return next((item for item in items if ITEM_VALUE_RE.match(item)), None)


#: The policy key bounding how often an item goes back to the agent that returned it (TOOL-dBoundRoles-5 S3).
RETRIES_KEY = "roles.retries"
#: The policy keys `handoff.py render` hands to a role whose text cites one, backticked, each under its own
#: `### <key>` heading with the value the policy kit answers (TOOL-dFreeFlow-13 S1). The catalogue checker's
#: R17 grades this tuple both ways against the catalogue and the roles' citations.
HANDED_POLICY_KEYS = ("build.divergence",)


def scan_cited_keys(text, keys):
    """The members of `keys`, in the order given, whose backticked spelling `text` holds: the one test of which policy
    keys a role's text cites, used by the handoff render over `HANDED_POLICY_KEYS` and by the catalogue checker's R17
    over the catalogue's keys (TOOL-dGradedGrowth-2 S1). It pairs no backticks, so a code span wrapped over two
    lines hides no key after it; a bare key exactly between two spans, no space on either side, reads as cited."""
    return [key for key in keys if "`%s`" % key in text]


def resolve_refusal_route(refusal, role, build, repo, budget_spent=False):
    """The route of the refused return object `refusal` by its `actor`, `REFUSAL_ROUTES`' one reader
    (TOOL-dBoundRoles-26 S3): `{"actor", "route", "reoffer", "draw", "fields"}`, `fields` the route line's
    trailing fields in order. `role` and `build` are the answered work order's marker's, `-` with none; `repo`
    the repository whose policy keys are read. `self` is `retry`, re-offered `bounded`, its field the
    `roles.retries` bound and the role; `producer` is `route-back` to the item of the first upstream row of the
    work order the return's `answers` names, `extract_upstream_item`'s, and with no such item `driver`, its
    field saying why; `owner` is `owner`, its field `resolve_owner_question(kind="refusal")`'s answer with the
    owner away and `budget_spent` handed on, and `choose-ending` names `OWNER_ENDINGS` in rank; `build:<slug>`
    is `ask build:<slug>`. Every route but `retry` re-offers `never`. Each closes with `build <build>` and the
    draw TOOL-dDeclaredLoop-30 takes. RolesError naming the actor where it is none of the arm's forms, and the
    owner reader's own refusal."""
    arm = load_refusal_arm()
    actor = refusal.get("actor")
    kind = derive_form_kind(actor, arm["actors"]) if isinstance(actor, str) else None
    if kind is None:
        raise RolesError("actor — %s is none of %s" % (json.dumps(actor, ensure_ascii=False)[:80],
                                                       ", ".join(arm["actors"])))
    route, reoffer, draw = REFUSAL_ROUTES[kind]
    fields = []
    if kind == "self":
        retries = read_policy_setting(RETRIES_KEY, repo, with_default=True)
        fields.append("retries %s · role %s" % ("unread" if retries is None else retries, role))
    elif kind == "producer":
        said = refusal.get("answers")
        _rel, text, _marker, why = read_answered_work_order(repo, said) if said is not None else (
            None, None, None, "the return names no work order it answers")
        item = extract_upstream_item(text) if text is not None else None
        if item:
            fields.append("item %s" % item)
        else:
            route, reoffer, draw = REFUSAL_ROUTES["driver"]
            fields.append("item none — %s, so the driver performs the remedy" % (
                why.split("answers — ", 1)[-1] or "the work order %s holds no %s row" % (_rel, UPSTREAM_ROWS_KEY)))
    elif kind == "owner":
        answer = resolve_owner_question("refusal", False, repo, budget_spent)
        fields.append("answer %s" % answer + (" · endings %s" % " > ".join(OWNER_ENDINGS)
                                              if answer == "choose-ending" else ""))
    elif kind == "build":
        route = "%s %s" % (route, actor)
    fields += ["build %s" % build, "draw %s" % draw]
    return {"actor": actor, "route": route, "reoffer": reoffer, "draw": draw, "fields": fields}


#: The policy key routing a handed fact a role found false, and each value's actor (TOOL-dFurnishedOrders-7 S4), a
#: kind of `REFUSAL_ROUTES`; `build` is the producer's own. The one route table stays that one.
CONTRADICTION_KEY = "roles.on-contradiction"
CONTRADICTION_ACTORS = {"repair-and-record": "build", "return": "producer", "ask": "owner"}


def derive_repair_producer(key, root, memory_root, build):
    """The build whose record holds the fact of `key` (TOOL-dFurnishedOrders-7 S5): the `<slug>` of a `blob:` or
    `record:` key whose path lies under `<memory_root>/builds/<slug>/`, else `build`, the work order's own, whose
    executor cut and handed it. RolesError naming the segment where it is no slug, or names no build of the repository
    at `root`, one with no README (TOOL-dFurnishedOrders-29 S28), since an agent wrote the key and the slug becomes a
    path."""
    form, _, rest = key.partition(":")
    under = memory_root.strip("/") + "/builds/"
    path = rest.rsplit("@", 1)[0]
    if form not in ("blob", "record") or not path.startswith(under) or "/" not in path[len(under):]:
        return build
    slug = path[len(under):].split("/", 1)[0]
    if not SLUG_RE.match(slug):
        raise RolesError("handed — %s names the build %s, which is no slug" % (key, json.dumps(slug)))
    if not (pathlib.Path(root) / under / slug / "README.md").is_file():
        raise RolesError("handed — %s names the build %s, which has no %s%s/README.md" % (key, slug, under, slug))
    return slug


def derive_repair_route(repair, value, producer, repo):
    """`resolve_refusal_route`'s dict for a repair under the `roles.on-contradiction` value `value`
    (TOOL-dFurnishedOrders-7 S4): the value names an actor, and the outcome table answers. `repair` carries the
    return's `answers` where it holds one, through which the `producer` route finds its item, and `producer` is
    `derive_repair_producer`'s build. RolesError naming a value outside the three."""
    kind = CONTRADICTION_ACTORS.get(value)
    if kind is None:
        raise RolesError("%s — reads %r, none of %s" % (CONTRADICTION_KEY, value, ", ".join(CONTRADICTION_ACTORS)))
    said = {"actor": "build:" + producer if kind == "build" else kind}
    if repair.get("answers") is not None:
        said["answers"] = repair["answers"]
    return resolve_refusal_route(said, "-", producer, repo)


def render_slot(point, state, body=""):
    """One slot block of a work order (TOOL-dFurnishedOrders-4 S1): `### <point>`, a blank line and the state line
    `slot <point> · <state>`; `filled` then carries a blank line and `body`, and `not-installed` and `not-seeded`
    (TOOL-dFurnishedOrders-11 S6) their reason on the state line, `slot <point> · not-installed: <body>`. The
    state line is always there, so a slot nobody
    filled is read as one. A point outside `ORDER_SLOTS`, a state outside `SLOT_STATES`, or `filled` with an
    empty body raises RolesError naming both values."""
    if point not in ORDER_SLOTS or state not in SLOT_STATES or (state == "filled" and not body.strip()):
        raise RolesError("the slot %r in the state %r does not render: a slot is one of %s, its state one of %s, and "
                         "a filled slot carries a body" % (point, state, ", ".join(ORDER_SLOTS), ", ".join(SLOT_STATES)))
    line = "### %s\n\nslot %s · %s" % (point, point, state)
    if state in ("not-installed", "not-seeded"):
        return "%s: %s" % (line, body)
    return "%s\n\n%s" % (line, body) if state == "filled" else line


def render_script_path(root, script):
    """`script`'s path as a command run from `root` spells it (TOOL-dFurnishedOrders-73 S7): relative to `root` where it
    sits inside it, absolute otherwise, with `/` separators and quoted for a POSIX shell where it needs it."""
    root = pathlib.Path(root)
    return shlex.quote((script.relative_to(root) if root in script.parents else script).as_posix())


def derive_slot_cut(rows, cap, rest, tail=()):
    """`rows`, one text per row, which may span several lines, as one text of at most `cap` UTF-8 bytes
    (TOOL-dFurnishedOrders-11 S5): whole rows kept in order, then, where any is left out, the line `… <n> row(s) past <cap> B: <rest>`, `rest` saying where the
    remaining rows are read, then the lines of `tail`, which are never cut. RolesError where the cut line and `tail`
    alone pass `cap`, so no caller's text passes it without a word."""
    rows, tail = list(rows), list(tail)

    def measure(lines):
        return len("\n".join(lines).encode("utf-8"))

    def render_end(kept):
        return ["… %d row(s) past %d B: %s" % (len(rows) - kept, cap, rest)] + tail
    if measure(rows + tail) <= cap:
        return "\n".join(rows + tail)
    kept, used = 0, 0
    while kept + 1 < len(rows):
        used += len(rows[kept].encode("utf-8")) + 1
        if used + measure(render_end(kept + 1)) > cap:
            break
        kept += 1
    lines = rows[:kept] + render_end(kept)
    if measure(lines) > cap:
        raise RolesError("a slot capped at %d B cannot hold its own cut line: %r" % (cap, render_end(kept)[0]))
    return "\n".join(lines)


# The bounded runner and the tree kill it calls (TOOL-dFurnishedOrders-39 S3), INLINED byte-identically from
# the canonical copies named on their marker lines and gated by the resolve-python self-test's parity table.
# >>> run_tree_kill_py -- canonical copy: run_tree_kill.py in the gov lib dir (byte-identical; gated)
def run_tree_kill(proc):
    """Kill a timed-out child and what it started, then reap it: `taskkill /T` on Windows, the child's
    own process group on POSIX. Each step is best-effort, because the child may already be gone."""
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=30)
        else:
            os.killpg(proc.pid, signal.SIGKILL)
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        proc.kill()
    except OSError:
        pass
    try:
        proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        pass
# <<< run_tree_kill_py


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


def run_slot_reader(argv, root, bound, refusal=None, program=None, stdin=None, env=None, answers=False):
    """`(text, why)` of one slot's reader, `argv` a script and its arguments, run by `program`, this python for None, at
    `root` with every `GIT_` variable left out, stdin holding the text `stdin` or closed for None, and UTF-8 forced on
    its output: `text` its stdout, `why` None on exit 0, else its last stderr line, else `<script> exited <n>`
    (TOOL-dFurnishedOrders-29 S24); `<script> passed its <bound> s bound` for a run cut off, and `<script> did not run:
    <the error>` for one that did not start. `env` is a mapping laid over the child's environment, and `answers` makes an
    exit 0 with nothing on stdout and a line on stderr a failed run, `why` that line (TOOL-dFurnishedOrders-37 S12). It
    never raises for the reader, so a slot always renders a state, but where `refusal` is given: an exit 1 then raises
    RolesError, `<refusal>: <the reader's last line>`, its stdout read where stderr is empty.

    It is the one runner of the kit's reads (TOOL-dFurnishedOrders-37 S26). A call it does not make reads which
    non-zero exit came back, stderr beside stdout or a blob's bytes, or is an act; it calls `run_bounded` itself, as
    this does, or passes a `timeout` of its own. A descendant that holds the reader's output never holds the call
    (TOOL-dFurnishedOrders-39 S3)."""
    import sys
    env = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "PYTHONIOENCODING": "utf-8", **(env or {})}
    name = pathlib.Path(argv[0]).name
    try:
        status, out, err = run_bounded([program or sys.executable, *map(str, argv)], str(root), bound, env=env, stdin=stdin)
    except OSError as exc:
        return "", "%s did not run: %s" % (name, str(exc).split("\n")[0])
    if status == "TIMEOUT":
        return "", "%s passed its %s s bound" % (name, bound)
    said = [ln for ln in err.splitlines() if ln.strip()]
    if status == 0:
        return out, said[-1].strip() if answers and said and not out.strip() else None
    silent = ["%s exited %d" % (name, status)]
    if refusal is not None and status == 1:
        said = said or [ln for ln in out.splitlines() if ln.strip()] or silent
        raise RolesError("%s: %s" % (refusal, said[-1].strip()))
    return out, (said or silent)[-1].strip()


def read_slot_setting(key, root, fallback, notes):
    """The policy key `key` for a slot (TOOL-dFurnishedOrders-11 S7), the catalogue answering its default; `fallback`,
    with a line in `notes`, only where no policy kit was found. A reader that refuses raises, as for every key."""
    value = read_policy_setting(key, root, with_default=True)
    if value is not None:
        return value
    if notes is not None:
        notes.append("%s unread: no policy kit; the slot takes %s" % (key, fallback))
    return fallback


def render_memory_slot(reads):
    """The `### memory` slot (TOOL-dFurnishedOrders-11 S1): the `reads:` list of `reads`, the lines `--read`'s budget
    check priced; `searched-empty` where the work order names no key, and `not-installed` where no `record_find.py`
    resolves in the memory-tree kit. Nothing is priced here: `memory.item-budget` is that check's."""
    if reads:
        return render_slot("memory", "filled", "reads:\n" + "\n".join("- " + ln for ln in reads))
    try:
        resolve_kit_dir("memory-tree", "record_find.py", pathlib.Path(__file__).absolute().parent)
    except LookupError:
        return render_slot("memory", "not-installed",
                           "record show is not installed (no record_find.py in the memory-tree kit)")
    return render_slot("memory", "searched-empty")


def render_code_notes_slot(rows, rest):
    """The `### code-notes` slot (TOOL-dFurnishedOrders-11 S2): `rows`, one text per note, which may span several
    lines, cut at CODE_NOTES_BYTES with `rest` naming where the others are read; `searched-empty` for no row, and
    `not-installed` for None, `rest` then why its source did not answer (TOOL-dFurnishedOrders-29 S24), empty where it has none."""
    if rows is None:
        return render_slot("code-notes", "not-installed", rest or "no code-notes source; the tag's bundle fills this slot")
    return render_slot("code-notes", "filled" if rows else "searched-empty", derive_slot_cut(rows, CODE_NOTES_BYTES, rest))


def render_slot_names(lead, names, room):
    """`<lead>: <name>, <name>`, whole names kept while the line stays within `room` bytes, the first always, then
    ` and <n> more`, so a tail line of a capped slot is itself bounded."""
    kept = list(names)
    while True:
        more = len(names) - len(kept)
        line = "%s: %s%s" % (lead, ", ".join(kept), " and %d more" % more if more else "")
        if len(kept) < 2 or len(line.encode("utf-8")) <= room:
            return line
        kept.pop()


def render_legacy_slot(root, seed, notes=None):
    """The `### legacy` slot (TOOL-dFurnishedOrders-11 S3): what each check tolerates under the item's write set, one
    line per path, `<path> · <population> <count> · …`, within `retrofit.slot-bytes`. `seed` is the list of the write
    set's paths, a directory holding what lies under it, or one str, why there is none.

    The memory-tree kit's `legacy_ledger.py` answers by subprocess, never loaded: `registrations --json` once, then
    `read <population>` for each seeded one, LEDGER_READERS at a time. The states: `not-installed` for no such file,
    no registered population, no seed, or no row while a read did not exit 0, naming that read; `not-seeded` naming the
    populations with no armed ledger, where no row is held; `searched-empty` where every population is seeded, was
    read and holds no row there; else `filled`, its last lines naming each population not seeded or not read whole.
    WHAT THIS DOES NOT CHECK: a row whose key names its path in a field other than `path`, or its first."""
    from concurrent.futures import ThreadPoolExecutor
    try:
        script = resolve_kit_dir("memory-tree", "legacy_ledger.py", pathlib.Path(__file__).absolute().parent) \
            / "legacy_ledger.py"
    except LookupError:
        return render_slot("legacy", "not-installed", "no legacy_ledger.py in the memory-tree kit")
    if isinstance(seed, str) or not seed:   # no path is no write set, never a set that holds no row
        return render_slot("legacy", "not-installed", seed or "the write set names no path")
    text, why = run_slot_reader([script, "registrations", "--json"], root, LEDGER_BOUND_S)
    try:
        regs = [] if why else [(r["population"], r["home"], list(r["fields"]), r["seeded"]) for r in json.loads(text)]
    except (ValueError, KeyError, TypeError):
        regs, why = [], "legacy_ledger.py registrations printed no list of registrations"
    if not regs:
        return render_slot("legacy", "not-installed", why or "no population is registered")
    under = [p.rstrip("/") for p in seed]
    seeded = [r for r in regs if r[3]]
    with ThreadPoolExecutor(LEDGER_READERS) as pool:
        answers = list(pool.map(lambda r: run_slot_reader([script, "read", r[0]], root, LEDGER_BOUND_S), seeded))
    held, homes, unread = {}, [], []
    for (population, home, fields, _seeded), (text, why) in zip(seeded, answers):
        if why:   # a finding exits 1 with the rows that did parse, so they still count
            unread.append((population, why))
        at = fields.index("path") if "path" in fields else 0
        for cells in (ln.split("\t") for ln in text.split("\n") if ln):
            if len(cells) < len(fields) + 3 or not cells[len(fields)].isdigit():
                # no row: key fields, count, sha, disposition. A finding's line exits 1; on exit 0 it is named here
                if not unread or unread[-1][0] != population:
                    unread.append((population, "it printed a line that is no row"))
                continue
            if any(cells[at] == p or cells[at].startswith(p + "/") for p in under):
                counts = held.setdefault(cells[at], {})
                counts[population] = counts.get(population, 0) + int(cells[len(fields)])
                homes += [home] if home not in homes else []
    unseeded = [r[0] for r in regs if not r[3]]
    if not held:
        if unread:
            return render_slot("legacy", "not-installed", "%s did not read: %s" % unread[0])
        return render_slot("legacy", "not-seeded" if unseeded else "searched-empty", ",".join(unseeded))
    cap = read_slot_setting("retrofit.slot-bytes", root, 1024, notes)
    rows = [" · ".join([path] + ["%s %d" % c for c in held[path].items()]) for path in sorted(held)]
    rest = "the rest in %s" % (homes[0] if len(homes) == 1 else "each population's ledger, `python %s read "
                               "<population>`" % render_script_path(root, script))
    tail = [render_slot_names(lead, names, cap // 4) for lead, names in
            (("not seeded", unseeded), ("not read whole", [u[0] for u in unread])) if names]
    return render_slot("legacy", "filled", derive_slot_cut(rows, cap, rest, tail))


def derive_role_set(value, roles, notes=None):
    """The slots a role-set policy value names, a frozenset (TOOL-dFurnishedOrders-12 S1): a ROLE_SETS row for
    `structural-roles` and `working-roles`, each role whose `acts-as` is `item` for `every-role`, none for `owner-only`.
    `roles` is the catalogue in the shape `load_roles` returns, the composition's in a render. RolesError naming any
    other value. A slot of the row `roles` does not hold is left out with one line in `notes`, once a render
    (TOOL-dFurnishedOrders-29 S25), so one role an adopter excluded refuses no order; `check_roles.py` reds on it
    where `instructions.exclude` does not name it, so a renamed role never drops out of its set without a word."""
    if value == "owner-only":
        return frozenset()
    if value == "every-role":
        return frozenset(slot for slot, r in roles.items() if r["keys"].get("acts-as") == "item")
    if value not in ROLE_SETS:
        raise RolesError("the role set %r is none of %s, every-role, owner-only" % (value, ", ".join(ROLE_SETS)))
    absent = [slot for slot in ROLE_SETS[value] if slot not in roles]
    line = "the role set %s names %s, which the composed roles do not hold, so the set goes without it" % (value, ", ".join(absent))
    if absent and notes is not None and line not in notes:
        notes.append(line)
    return frozenset(ROLE_SETS[value]).difference(absent)


def derive_map_unfolds(value, declared, root):
    """The namespaces the map slot spells out node by node (TOOL-dFurnishedOrders-12 S3), as `memory.map-unfold`'s
    `value` says: `declared`, the item's own list, for `item-declared`; none for `none`; for `all` each `ns` the
    playbook kit's `gov_tag.py namespaces --json` prints, run at `root` under MAP_BOUND_S, in the registry's order
    (TOOL-dFurnishedOrders-29 S11), or None, unarmed, where no such kit resolves, or one str, why that verb did not
    answer. RolesError for any other value."""
    if value == "item-declared":
        return list(declared or ())
    if value == "none":
        return []
    if value != "all":
        raise RolesError("memory.map-unfold reads %r, none of item-declared, none, all" % (value,))
    try:
        script = resolve_kit_dir("playbook", "gov_tag.py", pathlib.Path(__file__).absolute().parent) / "gov_tag.py"
    except LookupError:
        return None
    text, why = run_slot_reader([script, "namespaces", "--json"], root, MAP_BOUND_S)
    try:
        return why or [row["ns"] for row in json.loads(text)]
    except (ValueError, KeyError, TypeError):
        return "gov_tag.py namespaces printed no list of namespaces"


def render_map_slot(root, role, declaration, roles, notes=None):
    """`(block, fences)` of the `### map` slot of `role`'s work order (TOOL-dFurnishedOrders-12 S2 S4 S5), or None where
    it carries none: a role outside `derive_role_set` of `memory.project-map`, and under `structural-roles` an item
    whose `declaration` reads any `map` but `base`. `declaration` is None for a work order that names no item, and
    `roles` is the render's composed catalogue.

    The memory-tree kit's `gov_map.py` prints the body: level 0, then level 1 of each unfold in order, in one handed
    fence, so no line of the map is read as a heading or an anchor of the order. `fences` is what the render's extents
    read, None with no handed content. An exit of 1 is that renderer's refusal and raises RolesError naming
    `memory.map-budget`, which only it applies. No renderer, any other failure or an empty output reads
    `not-installed`, naming the unfolds the role would get; so does an unfold list nobody could read, naming why."""
    asked = read_slot_setting("memory.project-map", root, "structural-roles", notes)
    here = pathlib.Path(__file__).absolute().parent
    if role not in derive_role_set(asked, roles, notes):
        return None
    if asked == "structural-roles" and declaration is not None and declaration.get("map") != "base":
        return None
    unfolds = derive_map_unfolds(read_slot_setting("memory.map-unfold", root, "item-declared", notes),
                                 (declaration or {}).get("unfolds"), root)
    if isinstance(unfolds, str):
        return render_slot("map", "not-installed", "memory.map-unfold = all: %s" % unfolds), None
    listed = "unarmed" if unfolds is None else ", ".join(unfolds) or "none"
    try:
        script = resolve_kit_dir("memory-tree", "gov_map.py", here) / "gov_map.py"
    except LookupError:
        return render_slot("map", "not-installed",
                           "dTotalRecall's renderer has not landed (unfolds: %s)" % listed), None
    if unfolds is None and notes is not None:
        notes.append("memory.map-unfold = all is unarmed: no namespace registry resolves, so the map unfolds nothing")
    parts = []
    # ponytail: one run per namespace, in turn; run them side by side if `all` over a grown registry is slow
    for more in [[]] + [[ns] for ns in unfolds or ()]:
        said = " ".join(["gov_map.py"] + more)
        text, why = run_slot_reader([script, *more], root, MAP_BOUND_S,
                                    "memory.map-budget — %s refused, so no work order is cut without its map" % said)
        if why or not text.strip():
            return render_slot("map", "not-installed", "%s: %s (unfolds: %s)" % (
                said, why or "it printed nothing", listed)), None
        parts.append(text.strip("\n"))
    fence = render_handed_fence("\n\n".join(parts))
    return render_slot("map", "filled", fence), [(0, fence)]


def read_tracked_paths(root, paths):
    """The files HEAD tracks among `paths` of the repository at `root`, a directory standing for each file under it, in
    the tree's order; one str, why, where git does not answer within CODE_BOUND_S (TOOL-dFurnishedOrders-29 S24)."""
    text, why = run_slot_reader(["ls-tree", "-r", "-z", "--name-only", "--full-tree", "HEAD", "--", *paths], root,
                                CODE_BOUND_S, program="git")
    return "git %s" % why if why else [f for f in text.split("\0") if f]


def render_code_slot(root, role, read_seed, roles, notes=None):
    """The `### code` slot of `role`'s work order (TOOL-dFurnishedOrders-17), or None for a role outside
    `derive_role_set` of `memory.code-roles` over `roles`, the render's composed catalogue.
    `read_seed` is called only for a role inside it, and answers the paths the
    item seeds, or one str, why there are none, which the slot then reads `not-installed` with.

    The playbook kit's `code_record.py neighbourhood` prints the rows around the definitions of the seed's files HEAD
    tracks; a seed path HEAD does not hold yet has no definition, and a seed of nothing else reads `searched-empty`, as
    does a seed the reader prints no row for. Rows are handed in CODE_RELATIONS' order, whole, within `memory.code-budget`,
    a `<n>k` of n times 1,024 bytes, the cut line giving the command, run from `root`, that lists the rest,
    its paths quoted and those it leaves out counted after it. A line outside CODE_ROW_RE, a body line among them, is
    never handed, and the last line counts them. No reader reads `not-installed`, its places looked
    in `notes`; so do a git or a reader that did not answer, each naming why, and one that printed no row of the
    grammar. WHAT THIS DOES NOT
    CHECK: that a row in the grammar is true."""
    asked = read_slot_setting("memory.code-roles", root, "every-role", notes)
    here = pathlib.Path(__file__).absolute().parent
    if role not in derive_role_set(asked, roles, notes):
        return None
    seed = read_seed()
    if isinstance(seed, str):
        return render_slot("code", "not-installed", seed)
    try:
        script = resolve_kit_dir("playbook", "code_record.py", here) / "code_record.py"
    except LookupError as exc:
        if notes is not None:
            notes.append("the code slot is not filled: %s" % exc)
        return render_slot("code", "not-installed", "no code_record.py answers (dTotalRecall's code record)")
    held = read_tracked_paths(root, seed)
    if held == []:
        return render_slot("code", "searched-empty")
    text, why = ("", held) if isinstance(held, str) else \
        run_slot_reader([script, "neighbourhood", *held], root, CODE_BOUND_S)
    if why:
        return render_slot("code", "not-installed", why)
    lines = [ln for ln in text.splitlines() if ln.strip()]
    if not lines:
        return render_slot("code", "searched-empty")
    rows = [ln for ln in lines if CODE_ROW_RE.match(ln)]
    if not rows:
        return render_slot("code", "not-installed", "code_record.py printed %d line(s), none a row of its grammar" % len(lines))
    rows.sort(key=lambda ln: CODE_RELATIONS.index(ln.split(" · ")[-1].split(" ")[0]))
    cap = int(read_slot_setting("memory.code-budget", root, "16k", notes).rstrip("k")) * 1024
    shown = [shlex.quote(f) for f in held]
    while len(shown) > 1 and len(" ".join(shown).encode("utf-8")) > cap // 4:   # so the cut line is itself bounded
        shown.pop()
    rest = "python %s neighbourhood %s" % (render_script_path(root, script), " ".join(shown))
    if len(shown) < len(held):
        rest += " (and %d more seed path(s))" % (len(held) - len(shown))
    dropped = len(lines) - len(rows)
    tail = ["%d row(s) not handed: outside the row grammar, a range and a name" % dropped] if dropped else []
    return render_slot("code", "filled", derive_slot_cut(rows, cap, rest, tail))


def read_bug_class_names(spec_text):
    """The class names a spec's `### Bug classes` sub-head lists, in order, each once (TOOL-dFurnishedOrders-4 S4):
    the backticked name opening each bullet, up to the next heading of its level or above, read outside fences.
    [] with no such sub-head. A bullet that opens with no backticked name raises RolesError quoting it, so a
    misspelled bullet is never a class dropped without a word."""
    names, inside = [], False
    for _n, line in read_unfenced_lines(spec_text):
        if line is None:
            break
        if re.match(r"#{1,3} ", line):
            inside = line.rstrip() == BUG_CLASS_HEAD
        elif inside and line.startswith("- "):
            m = BUG_CLASS_RE.match(line)
            if m is None:
                raise RolesError("%s — the bullet %r opens with no backticked class name; write - `<name>` — <why this "
                                 "unit can hit it>, or drop the sub-head where the unit names none" % (BUG_CLASS_HEAD, line))
            names.append(m.group(1))
    return list(dict.fromkeys(names))


def read_scout_bug_class_names(root, slug, unit):
    """`(record, names)`: the bug classes the newest `seams` record serving `unit` of build `slug` names, and that
    record, None where there is no class (TOOL-dIndexedDesign-14 S11), read by the memory-tree kit's
    `gen_build_index.py --reuse-scouts <slug> --bug-classes <unit>`. LookupError where no such kit resolves, and
    RolesError where the reader did not answer, so a failed read is never an empty slot."""
    script = resolve_kit_dir("memory-tree", "gen_build_index.py", pathlib.Path(__file__).absolute().parent) / "gen_build_index.py"
    text, why = run_slot_reader([script, "--reuse-scouts", slug, "--bug-classes", unit], root, LEDGER_BOUND_S)
    if why:
        raise RolesError("the bug classes the reuse scout named for %s could not be read — %s" % (unit, why))
    rows = [ln.split("\t") for ln in text.splitlines() if ln.strip()]
    return (rows[0][1] if rows else None), [name for name, _record in rows]


def derive_frame(blocks):
    """The blocks of a work order's `reads` fill in frame order (TOOL-dBoundRoles-23 S1, shared interface I15):
    each block a tuple whose first item is its slot and second its text, any further items carried along,
    sorted by the slot's place in `FRAME_SLOTS`, a stable sort, so two blocks of one slot keep the order
    they were added in. RolesError naming every block, by its first line, whose slot is none or outside
    `FRAME_SLOTS`, so no block is placed silently."""
    bad = [b for b in blocks if b[0] not in FRAME_SLOTS]
    if bad:
        raise RolesError("\n".join("the frame block %s carries the slot %r, which is not one of %s"
                                   % (str(b[1]).split("\n", 1)[0], b[0], ", ".join(FRAME_SLOTS)) for b in bad))
    return sorted(blocks, key=lambda b: FRAME_SLOTS.index(b[0]))


def scan_work_orders(root, memory_root, slots):
    """`(found, counts)` of rule R16 over the two populations of TOOL-dBoundRoles-17 §4, every record read
    and none written. A HANDOFF is a file `<MEMORY_ROOT>/builds/<slug>/prompts/<date>-prompt-<id>-<n>-<tail>
    [-<suffix>].md` whose `<tail>` is one of `slots` without `gov-`, the name `derive_prompt_name` writes; it
    offends with no marker line, or a marker carrying no `item=`. A RETURN is a record under
    `<MEMORY_ROOT>/builds/<slug>/build/` whose first `**Serves:**` kind is `research` and whose text, its
    own `**Answers:**` lines set aside, names exactly one handoff's file name, in whatever path cites it;
    it offends with no `ANSWERS_RE` line, or one whose path is not that handoff's or whose `task-sha` is
    not that handoff's marker's. `found` is `[(repo-relative path, what)]`, sorted, one per offence; an
    unreadable record is one. `counts` holds `handoffs` and `returns`. WHAT IT DOES NOT CHECK: a handoff
    under another name, a return of another kind or naming its work order by no file name, a return
    naming two work orders, nor whether a marker's `item=` names an item the loop defines."""
    root = pathlib.Path(root)
    tails = sorted((s[4:] if s.startswith("gov-") else s for s in slots), key=len, reverse=True)
    if not tails:
        return [], {"handoffs": 0, "returns": 0}
    name_re = re.compile(r"^\d{4}-\d{2}-\d{2}-prompt-\S+?-[0-9]+-(?:%s)(?:-[a-z0-9-]+)?\.md$"
                         % "|".join(re.escape(t) for t in tails))
    builds = root / memory_root / "builds"
    found, handoffs = [], {}
    for p in sorted(builds.glob("*/prompts/*.md")):
        if not name_re.match(p.name):
            continue
        rel = p.relative_to(root).as_posix()
        try:
            m = extract_unfenced_marker(load_text(p))
        except (RolesError, UnicodeDecodeError) as e:
            found.append((rel, "the work order cannot be read as UTF-8 — %s" % e))
            handoffs[p.name] = (rel, None)
            continue
        handoffs[p.name] = (rel, m)
        if not m:
            found.append((rel, "the work order carries no gov:handoff marker line; render it with handoff.py "
                               "render, whose marker names the item it was cut for"))
        elif m.group("item") is None:
            found.append((rel, "the work order's marker carries no item= field; render it with handoff.py "
                               "render, which writes item=<tag> or item=-"))
    names_re = re.compile(r"\d{4}-\d{2}-\d{2}-prompt-[A-Za-z0-9-]+\.md")
    serves_re = re.compile(r"^\*\*Serves:\*\*[ \t]+(\S+)", re.M)
    n_returns = 0
    for p in sorted(builds.glob("*/build/*.md")):
        rel = p.relative_to(root).as_posix()
        try:
            text = load_text(p)
        except (RolesError, UnicodeDecodeError) as e:
            found.append((rel, "the record cannot be read as UTF-8 — %s" % e))
            continue
        kind = serves_re.search(text)
        if not kind or kind.group(1) != "research":
            continue
        lines = text.split("\n")
        rest = "\n".join(ln for ln in lines if not ln.startswith(ANSWERS_KEY))
        named = sorted({n for n in names_re.findall(rest) if n in handoffs})
        if len(named) != 1:
            continue
        n_returns += 1
        want, marker = handoffs[named[0]]
        said = [a for a in (ANSWERS_RE.fullmatch(ln) for ln in lines) if a]
        if not said:
            found.append((rel, "the return names the work order %s and carries no '%s %s' line"
                          % (want, ANSWERS_KEY, derive_answers_value(want, "<12hex>"))))
        for a in said:
            if a.group("path") != want:
                found.append((rel, "the %s line names %s, and the work order its text names is %s"
                              % (ANSWERS_KEY, a.group("path"), want)))
            elif marker is None:
                found.append((rel, "the %s line's task-sha %s cannot be compared: %s carries no readable "
                                   "gov:handoff marker" % (ANSWERS_KEY, a.group("task_sha"), want)))
            elif a.group("task_sha") != marker.group("task_sha"):
                found.append((rel, "the %s line's task-sha %s is not %s, the task-sha of %s's marker"
                              % (ANSWERS_KEY, a.group("task_sha"), marker.group("task_sha"), want)))
    return sorted(found), {"handoffs": len(handoffs), "returns": n_returns}


def read_work_order_legacy(root, memory_root):
    """`(rows, why)` of the work-order legacy home `<MEMORY_ROOT>/project/work-order-legacy.txt`: `rows` the
    set of repo-relative paths it lists, one per line, `#` lines and blank ones skipped, each read as an
    exact path and never a pattern; None with `why` where the home is absent, does not read, or holds a
    failed seed's `# unarmed · ` line among its first two, so R16 grades nothing and says why."""
    home = pathlib.Path(root) / memory_root / "project" / WORK_ORDER_LEGACY
    try:
        text = home.read_bytes().decode("utf-8").replace("\r\n", "\n")
    except FileNotFoundError:
        return None, "no %s/project/%s" % (memory_root, WORK_ORDER_LEGACY)
    except (OSError, UnicodeDecodeError) as e:
        return None, "%s/project/%s does not read — %s" % (memory_root, WORK_ORDER_LEGACY, e)
    lines = text.split("\n")
    if any(ln.startswith(LEGACY_UNARMED_LEAD) for ln in lines[:2]):
        return None, "%s/project/%s is unarmed: %s" % (memory_root, WORK_ORDER_LEGACY,
                                                        next(ln for ln in lines[:2] if ln.startswith(LEGACY_UNARMED_LEAD)))
    return {ln.strip() for ln in lines if ln.strip() and not ln.startswith("#")}, ""


def resolve_profile(policy, model):
    """The name of the one `[effort.profiles.<name>]` table whose `match` holds a word of the model
    id, or None when none does or no model is named (TOOL-aProfiledEffort-1); None is also the answer
    for an id that holds no word, given before any profile is read (TOOL-aProfiledEffort-4). The
    words are the id's runs of letters and digits after lower-casing, so an entry matches a whole
    word and never a substring. Two profiles matching one model raise a RolesError: no profile wins by file order."""
    words = set(MODEL_SEGMENT_RE.findall((model or "").lower()))
    if not words:
        return None
    hits = [name for name, profile in policy.get("effort", {}).get("profiles", {}).items()
            if words.intersection(profile["match"])]
    if len(hits) > 1:
        raise RolesError("R12 — the model %r — matches %s, so no one profile's levels are its own"
                         % (model, " and ".join("effort.profiles.%s.match" % n for n in hits)))
    return hits[0] if hits else None


def resolve_house_table(policy, model):
    """The house file's level table `model` takes, the profile `resolve_profile` names or else
    `[effort]`; None where the house file is absent, its empty fallback."""
    if "effort" not in policy:
        return None
    name = resolve_profile(policy, model)
    return policy["effort"]["profiles"][name] if name else policy["effort"]


def resolve_effort(policy, slot, model, root):
    """A role's level for its agent type, the first of (TOOL-dBoundRoles-21 S2, §4 "The order"): the
    policy key `roles.effort.<slot>`, then `roles.effort.default`, both read in the repository at
    `root`; then the house file's level table `model` takes, its `roles` entry, else its `default`;
    then the role's declared `effort`. RolesError where none of them gives a level, and where the level it
    takes is below `EFFORT_FLOOR` from a source `check_effort_floor` refuses (TOOL-dBoundRoles-23 S5)."""
    source = "roles.effort." + slot
    level = read_policy_setting(source, root)
    if level is None:
        source = "roles.effort.default"
        level = read_policy_setting(source, root)
    if level is None:
        table = resolve_house_table(policy, model)
        if table is not None:
            tail = "roles." + slot if slot in table.get("roles", {}) else "default"
            level, source = table.get("roles", {}).get(slot, table["default"]), derive_house_source(policy, model, tail)
    if level is None:
        level, source = policy.get("declared", {}).get(slot), "the role %s's declared effort" % slot
    if not level:
        raise RolesError("%s — no policy key, no house file and no declared effort give the role a level"
                         % slot)
    check_effort_floor(level, source, root)
    return level


def derive_house_source(policy, model, tail):
    """The source `check_effort_floor` names for a house-file level: `the house file's <table>.<tail>`, the
    table `effort.profiles.<name>` where `resolve_profile` names one for `model`, else `effort`."""
    name = resolve_profile(policy, model)
    return "the house file's %s.%s" % ("effort.profiles." + name if name else "effort", tail)


def resolve_stage_efforts(policy, workflow, model, root):
    """`{stage key: level}` for every stage row of a workflow entry, in row order, each the first of
    (TOOL-dBoundRoles-21 S2; TOOL-dBoundRoles-22 S3, §4 "The effort"): the policy keys
    `roles.effort.<workflow>.<stage>`, `roles.effort.<role>` and `roles.effort.default`, read in the
    repository at `root`; then the house file's level table `model` takes, where present, its
    `stages.<workflow>` entry, else its `roles` entry, else its `default`; then the row's own `effort`;
    then the role's declared `effort`, through `resolve_effort`. The rows are `derive_stage_rows`',
    the one read of them (TOOL-dBoundRoles-16 S8), so a row a kind defaults is resolved. Each level taken is
    held to `EFFORT_FLOOR` by its source, `check_effort_floor`'s RolesError naming it (TOOL-dBoundRoles-23 S5).

    Step 1a, between the stage key and the role key (TOOL-dIndexedDesign-3 S4): in a workflow of
    `DESIGN_REVIEW_WORKFLOWS`, a stage key of the first of them reads the policy key `review.design.effort`,
    read once per call. RolesError naming that key and the levels where its value is none of them. The review's
    keys are this kit's own `workflows.toml`'s, so a repository row of that name adds none."""
    name, out = workflow.get("name"), {}
    table = held = None   # the house table, resolved at the first stage no key gives a level
    review, reviewed = None, {}
    if name in DESIGN_REVIEW_WORKFLOWS:
        review = read_policy_setting("review.design.effort", root)
        if review is not None:
            if review not in EFFORT_LEVELS:
                raise RolesError("review.design.effort in %s — reads %r, none of the levels %s"
                                 % (EFFORT_POLICY_FILE, review, " ".join(EFFORT_LEVELS)))
            own = workflow if name == DESIGN_REVIEW_WORKFLOWS[0] else next(
                (w for w in load_workflows(pathlib.Path(__file__).absolute().parent)
                 if w.get("name") == DESIGN_REVIEW_WORKFLOWS[0]), {})
            reviewed = derive_stage_map(own)
    rows = {}
    for row in derive_stage_rows(workflow, {}):
        if isinstance(row.get("key"), str):
            rows.setdefault(row["key"], row)
    for key, slot in derive_stage_map(workflow).items():
        source = f"roles.effort.{name}.{key}"
        level = read_policy_setting(source, root)
        if level is None and key in reviewed:
            level, source = review, "review.design.effort"
        if level is None:
            for source in (f"roles.effort.{slot}", "roles.effort.default"):
                level = read_policy_setting(source, root)
                if level is not None:
                    break
        if level is None:
            if not held:
                table, held = resolve_house_table(policy, model), True
            if table is not None:
                staged = table.get("stages", {}).get(name, {}).get(key)
                tail = ("stages.%s.%s" % (name, key) if staged else
                        "roles." + slot if slot in table.get("roles", {}) else "default")
                level = staged or table.get("roles", {}).get(slot, table["default"])
                source = derive_house_source(policy, model, tail)
        if level is None:
            level, source = rows[key].get("effort"), "the stage row %s.%s's own effort" % (name, key)
        if level is None:
            out[key] = resolve_effort(policy, slot, model, root)
            continue
        check_effort_floor(level, source, root)
        out[key] = level
    return out


#: Each harness adapter's equivalent of a role's declared `model` (TOOL-dBoundRoles-21 S5): `claude-code`,
#: the one adapter, takes the declared value as written.
HARNESS_MODEL_EQUIVALENT = {"claude-code": lambda declared: declared}


def resolve_role_model(slot, harness, root, kit_dir=None):
    """The model the role `slot` runs on `harness` (TOOL-dBoundRoles-21 S5): the policy key
    `roles.model.<slot>.<harness>` read in the repository at `root`, else the harness adapter's
    equivalent of the role's declared `model`, read from the role file in `kit_dir`, this file's own
    directory unless given, None where the role declares none. An unknown harness is a RolesError,
    never a guess."""
    if harness not in HARNESS_MODEL_EQUIVALENT:
        raise RolesError("the harness '%s' has no model adapter; the adapters are %s"
                         % (harness, ", ".join(sorted(HARNESS_MODEL_EQUIVALENT))))
    value = read_policy_setting(f"roles.model.{slot}.{harness}", root)
    if value is not None:
        return value
    return resolve_model_equivalent(slot, harness, kit_dir)


def read_role_keys(slot, kit_dir=None):
    """The front-matter keys of the role `slot`'s file in `kit_dir`, this file's own directory unless given;
    RolesError, R8, where the role has no file."""
    kit = pathlib.Path(kit_dir) if kit_dir is not None else pathlib.Path(__file__).absolute().parent
    path = kit / "agents" / (slot + ".agent.md")
    if not path.is_file():
        raise RolesError("%s: R8 — no role file for the role %s" % (path.as_posix(), slot))
    return parse_front_matter(path.as_posix(), load_text(path))[0]


def resolve_model_equivalent(slot, harness, kit_dir=None):
    """The harness adapter's equivalent of the role `slot`'s declared `model` (TOOL-dWellOiledMachine-54 S6), no
    policy read: RolesError for a harness with no adapter or a role with no file, None where it declares none."""
    if harness not in HARNESS_MODEL_EQUIVALENT:
        raise RolesError("the harness '%s' has no model adapter; the adapters are %s"
                         % (harness, ", ".join(sorted(HARNESS_MODEL_EQUIVALENT))))
    return HARNESS_MODEL_EQUIVALENT[harness](read_role_keys(slot, kit_dir).get("model"))


#: A role's `hardware` value (TOOL-dWellOiledMachine-54 S5): `cpus=<n>, memory-gb=<n>`, each a positive integer.
HARDWARE_RE = re.compile(r"cpus=([1-9][0-9]*), memory-gb=([1-9][0-9]*)")


def parse_role_hardware(slot, kit_dir=None):
    """`{"cpus": n, "memory-gb": n}` the role `slot` declares in its optional `hardware` key, {} where it declares
    none (S5); RolesError naming the value where it is not `cpus=<n>, memory-gb=<n>`, each a positive integer."""
    value = (read_role_keys(slot, kit_dir).get("hardware") or "").strip()
    if not value:
        return {}
    m = HARDWARE_RE.fullmatch(value)
    if not m:
        raise RolesError("the role %s declares hardware %r, not `cpus=<n>, memory-gb=<n>` with each a positive "
                         "integer" % (slot, value))
    return {"cpus": int(m[1]), "memory-gb": int(m[2])}


#: The credential classes a role reads a stored secret for (TOOL-dWellOiledMachine-56 S3); `oauth-shared`, the
#: harness's own login, one per node, has none.
SECRET_CLASSES = ("setup-token", "api-key")
#: A harness name as `roles.harness.<role>`'s catalogue row admits one, so a name never walks out of `harnesses/`.
HARNESS_NAME_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*")


def resolve_role_harness(slot, root):
    """The harnesses the role `slot` runs on, in the order written (TOOL-dWellOiledMachine-56 S1): the policy key
    `roles.harness.<slot>` read in the repository at `root`, else `runtime.act-harness` with its catalogue
    default. RolesError where no policy kit answers, or naming the key and a harness with no adapter table
    under the runtime kit's `harnesses/`."""
    key = f"roles.harness.{slot}"
    value = read_policy_setting(key, root)
    if value is None:
        key = "runtime.act-harness"
        value = read_policy_setting(key, root, with_default=True)
    if value is None:
        raise RolesError("%s — no policy kit answers, so the role %s resolves no harness" % (key, slot))
    names = [value] if isinstance(value, str) else list(value)
    try:
        runtime = resolve_kit_dir("runtime", "harness.py", pathlib.Path(__file__).absolute().parent)
    except LookupError as exc:
        raise RolesError("%s — no runtime kit holds the harness adapters: %s" % (key, exc))
    for name in names or [""]:
        if not (isinstance(name, str) and HARNESS_NAME_RE.fullmatch(name)
                and (runtime / "harnesses" / (name + ".toml")).is_file()):
            raise RolesError("%s names the harness %r, which has no adapter table under %s/harnesses/"
                             % (key, name, runtime.as_posix()))
    return names


def resolve_role_auth(slot, root):
    """`(classes, own)` for the role `slot` (TOOL-dWellOiledMachine-56 S2): `roles.auth.<slot>` read in the
    repository at `root`, `own` True, else `runtime.act-auth` with its catalogue default, `own` False.
    RolesError where no policy kit answers."""
    value = read_policy_setting(f"roles.auth.{slot}", root)
    if value is not None:
        return list(value), True
    value = read_policy_setting("runtime.act-auth", root, with_default=True)
    if value is None:
        raise RolesError("runtime.act-auth — no policy kit answers, so the role %s resolves no credential" % slot)
    return list(value), False


def derive_credential_target(slot, cls, own):
    """The secret reference the class `cls` reads for the role `slot` (TOOL-dWellOiledMachine-56 S3):
    `act_<cls>_<slot>` where the role sets its own `roles.auth.<slot>`, the shared `act_<cls>` otherwise, each
    with `-` folded to `_`; None for a class with no stored secret, `oauth-shared`."""
    if cls not in SECRET_CLASSES:
        return None
    shared = "act_" + cls.replace("-", "_")
    return shared + "_" + slot.replace("-", "_") if own else shared


def check_credential_role(slot, ref):
    """The refusal line where the secret reference `ref` is not one the role `slot` may read: its own or the
    shared one of a SECRET_CLASSES class, every other reference refused; None where it is."""
    if ref in {derive_credential_target(slot, c, own) for c in SECRET_CLASSES for own in (True, False)}:
        return None
    return "launch — refused · credential-role · %s is not %s's" % (ref, slot)


def read_role_parts(kit_dir, name, memory_root, gates=(), posture=ROLE_POSTURE):
    """`(body, units, fields)`, the three parts `render_role` joins, held apart and each with `{{MEMORY_ROOT}}`
    substituted, and in the body `{{KIT_DIR}}`, the kit's folder relative to its repository, so a reader can tell gov's text from the repository's (TOOL-dGradedGrowth-2 S3): the role's base
    body; `((unit, text), ...)`, the overlay's level-5 units selecting `role.<name>` at HEAD of the repository
    holding `kit_dir` (`read_role_units`); and the closing sections, `render_role_fields`' of its front matter and
    the gate legs `gates` granted it, then `render_trust_block`'s under `posture`, `read_role_posture`'s. Any other render token in the body or a unit is a RolesError."""
    kit = pathlib.Path(kit_dir).absolute()
    path = kit / "agents" / (name + ".agent.md")
    keys, body = parse_front_matter(path.as_posix(), load_text(path))
    for token in TOKEN_RE.findall(body):
        if token not in BODY_TOKENS:
            raise RolesError("%s: R5 — carries the render token %s; only %s render"
                             % (path.as_posix(), token, " and ".join(BODY_TOKENS)))
    root = next((d for d in (kit, *kit.parents) if (d / ".git").exists()), kit)
    units = read_role_units(root, kit, name)
    for unit, text in units:
        for token in TOKEN_RE.findall(text):
            if token != MEMORY_ROOT_TOKEN:
                raise RolesError("%s#%s: R10 — carries the render token %s; only %s renders"
                                 % (OVERLAY_FILE, unit.tag, token, MEMORY_ROOT_TOKEN))
    return (body.replace(MEMORY_ROOT_TOKEN, memory_root).replace(KIT_DIR_TOKEN, derive_rel_path(kit, root)),
            tuple((unit, text.replace(MEMORY_ROOT_TOKEN, memory_root)) for unit, text in units),
            (render_role_fields(keys, gates) + "\n\n" + render_trust_block(keys, *posture)).replace(
                MEMORY_ROOT_TOKEN, memory_root))


def render_role(kit_dir, name, memory_root, gates=(), posture=ROLE_POSTURE):
    """The role's base body, then the repository's own rules for it, the overlay units selecting it, between the
    playbook render's marked pair `<!-- gov:repo -->` and `<!-- /gov:repo -->` (TOOL-dBoundRoles-19 S3), then its
    `## Never`, `## Ceiling` and `## Return` sections (TOOL-dBoundRoles-2 S6) and its `## Trust` block under
    `posture`, `read_role_posture`'s pair (TOOL-dFurnishedOrders-5 S2), so every route closes the role
    alike: the parts `read_role_parts` reads, joined. A house text file under the kit is read by no render: the
    upgrade step `HOUSE_STEP` moves it into the overlay."""
    body, units, fields = read_role_parts(kit_dir, name, memory_root, gates, posture)
    if units:
        import render_playbook  # the playbook kit, on the path `read_role_units` put it on
        body += "\n\n" + "\n".join([render_playbook.REPO_OPEN, "\n\n".join(t for _u, t in units),
                                    render_playbook.REPO_CLOSE])
    return body + "\n\n" + fields + "\n"


def read_role_units(root, kit_dir, slot=None):
    """`((unit, text), ...)`, the overlay's level-5 units that select a `role.` tag, `role.<slot>` alone where
    `slot` is given, each with its rendered text, CRLF folded and its edge newlines cut: a repository's own
    rules for a role (TOOL-dBoundRoles-19 S3, S4). They are read at HEAD of the repository at `root` through
    the playbook kit's `render_playbook.read_repo_units`, which reads `overlay.read_overlay` and keeps the
    units whose `trigger` holds, and rendered by `instruction_units.render_unit`, in overlay order. The rows
    at HEAD are looked at first, so a tree whose overlay holds no such row reads no sibling kit and gets ().
    A refused read or render, or no playbook kit to read the rows a role selects, is a RolesError naming it."""
    import sys
    text = read_head_text(root, "HEAD", OVERLAY_FILE)
    want = (ROLE_TAG + slot) if slot else None

    def test_scope(scope):
        return isinstance(scope, (list, tuple)) and any(
            isinstance(s, str) and (s == want if want else s.startswith(ROLE_TAG)) for s in scope)

    try:
        rows = (tomllib.loads(text).get("unit") if text else None) or []
    except tomllib.TOMLDecodeError:
        rows = None   # the overlay reader below names the fault
    if isinstance(rows, list) and not any(isinstance(r, dict) and r.get("level") == ROLE_UNIT_LEVEL
                                          and test_scope(r.get("scope")) for r in rows):
        return ()
    try:
        kit = str(resolve_kit_dir("playbook", "render_playbook.py", kit_dir))
    except LookupError as exc:
        raise RolesError("%s: holds a level-%d unit selecting a role, and no playbook kit reads it: %s"
                         % (OVERLAY_FILE, ROLE_UNIT_LEVEL, exc)) from None
    if kit not in sys.path:
        sys.path.insert(0, kit)
    import render_playbook  # the playbook kit's renderer, found above
    try:
        units = render_playbook.read_repo_units(pathlib.Path(root))
        import overlay
        reader = overlay.derive_policy_reader(root)
        return tuple((u, overlay.iu.render_unit(u, reader, root).replace("\r\n", "\n").strip("\n"))
                     for u in units if u.level == ROLE_UNIT_LEVEL and test_scope(u.scope))
    except (render_playbook.Refusal, ValueError) as exc:   # the read's refusal, a UnitRowError, OverlayRefused
        raise RolesError("%s: the overlay's role units are refused: %s" % (OVERLAY_FILE, exc)) from None


#: The one line a render prints where no loop kit resolves, so no role's items do (TOOL-dFurnishedOrders-9 S5).
NO_ITEMS_NOTE = "roles: note — items unresolved: no loop kit"
ITEM_MATRIX_BOUND_S = 120


@functools.cache
def read_item_matrix(kit_dir):
    """The object the loop kit's `loop_items.py matrix --json` prints (TOOL-dFurnishedOrders-9 S5), read once per
    process and kit: `roles`, each slot's `{step: [item tags]}`, and `items`, each such item's `inputs` and
    `returns`. The kit is found from `kit_dir` by `resolve_kit_dir` and its verb run as a subprocess, which composes
    the items of the repository that kit sits in. None, with NO_ITEMS_NOTE on stderr, where no loop kit resolves;
    a RolesError carrying `run_slot_reader`'s why where it does not answer within ITEM_MATRIX_BOUND_S, since a render
    that dropped the block there would read as a role that acts in no item."""
    import sys
    try:
        script = resolve_kit_dir("loop", "loop_items.py", kit_dir) / "loop_items.py"
    except LookupError:
        print(NO_ITEMS_NOTE, file=sys.stderr)
        return None
    text, why = run_slot_reader([script, "matrix", "--json"], script.parent, ITEM_MATRIX_BOUND_S,
                                "items unresolved: %s matrix refused" % script.as_posix())
    try:
        matrix = None if why else json.loads(text)
    except ValueError:
        matrix = None
    if not isinstance(matrix, dict):
        raise RolesError("items unresolved: %s matrix did not answer: %s"
                         % (script.as_posix(), why or "it printed no JSON object"))
    return matrix


def render_role_items(kit_dir, slot):
    """The `## Items` block of the role `slot` (TOOL-dFurnishedOrders-9 S5), its own row of `read_item_matrix`: one
    `- <item tag>` line per item it acts in, in step order, with the item's inputs and its return beneath; "" where
    it acts in none or no loop kit resolves."""
    matrix = read_item_matrix(kit_dir) or {"roles": {}}
    tags = [t for cell in matrix["roles"].get(slot, {}).values() for t in cell]
    return "\n## Items\n\n" + "".join("- %s\n  - inputs: %s\n  - return: %s\n" % (
        t, ", ".join(matrix["items"][t]["inputs"] or ()), matrix["items"][t]["returns"]) for t in tags) if tags else ""


def render_static_block(kit_dir, slot, role, memory_root, charter, notes, gates=(), missing=(), rows=None,
                        charter_doc="", slices=(), mode=SLICE_MODES[0], posture=ROLE_POSTURE):
    """The role's static block, the one composition of the bytes an agent file carries after its front
    matter (TOOL-dBoundRoles-15 S1): `render_role`'s output with `gates`, the legs its `## Ceiling`
    names, and `posture`, `read_role_posture`'s pair its `## Trust` block states, then `render_role_items`' `## Items`,
    the items the role acts in (TOOL-dFurnishedOrders-9), then each of `missing`, the `Missing required unit:` lines the load-set check printed for it;
    and `## Charter` with `render_charter_blocks`' blocks for `role`'s `rules` and its resolved `slices`,
    `resolve_slices`' for its front matter, under `mode`, `read_slice_mode`'s. With `rows`, the document
    registry, the charter comes first, in the envelope of the charter's row at `charter_doc`, then the
    role, all in the agent file's own envelope (PLAY-dOrderedCharter-5 S1); with `rows` None the role
    comes first and the charter after it, unenveloped. A charter that yields no block renders no
    `## Charter`. R5 measures these bytes against the role's `budget`, so the charter is inside its
    ceiling."""
    body = render_role(kit_dir, slot, memory_root, gates, posture) + render_role_items(kit_dir, slot)
    if missing:
        body += "\n" + "\n".join(missing) + "\n"
    blocks = render_charter_blocks(charter, role["path"].as_posix(), role["keys"].get("rules", ""), notes,
                                   slices, mode)
    if blocks and rows is None:
        body += "\n## Charter\n\n" + blocks
    elif blocks:
        blocks = "## Charter\n\n" + blocks
        row = read_envelope_row(rows, charter_doc, memory_root)
        if row is not None:
            blocks = render_envelope(charter_doc, row[0], row[1], blocks)
        body = blocks + "\n" + body
    # PLAY-dOrderedCharter-3 S4: the body after the front matter in its envelope, where a registry row names it
    rel = "%s/%s.md" % (AGENTS_REL, slot)
    row = read_envelope_row(rows, rel, memory_root)
    if row is not None:
        body = render_envelope(rel, row[0], row[1], body)
    return body


def derive_section_sha(section):
    """The first 12 lowercase hex digits of the SHA-256 of a section's bytes, CRLF folded to LF: a handoff
    marker's `role-sha` and `task-sha`, and the role index's `role-sha` (TOOL-dBoundRoles-6 S4)."""
    return hashlib.sha256(section.replace("\r\n", "\n").encode("utf-8")).hexdigest()[:12]


def derive_fact_key(form, ref, data, lines=None):
    """A handed fact's key (TOOL-dBoundRoles-13 S1), the one deriver. `form` is `blob`, `record` or `cmd`.
    `blob`: `blob:<ref>@<blob12>:<lo>-<hi>`, `ref` the file's repo-relative path, `data` its bytes or text,
    `lines` the excerpt's `(lo, hi)`, the whole file when None. `record`: `record:<ref>@<sha12>`, `ref` a
    repo-relative path or `card/<session id>`. `blob12` and `sha12` are the first 12 hex digits of the git
    blob id of `data` with CRLF folded to LF, so one fact keys one way on every checkout. `cmd`:
    `cmd:<argv12>:<out12>`, `ref` the argv list and `data` its output, each the first 12 hex digits of the
    SHA-256 of the argv joined by NUL and of the output's UTF-8 bytes."""
    raw = data.encode("utf-8") if isinstance(data, str) else bytes(data)
    if form == "cmd":
        argv = "\0".join(ref).encode("utf-8")
        return "cmd:%s:%s" % (hashlib.sha256(argv).hexdigest()[:12], hashlib.sha256(raw).hexdigest()[:12])
    raw = raw.replace(b"\r\n", b"\n")
    blob = hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()[:12]
    if form == "record":
        return "record:%s@%s" % (ref, blob)
    if form != "blob":
        raise RolesError("derive_fact_key: the form '%s' is none of blob, record, cmd" % form)
    if lines is None:
        lines = (1, raw.count(b"\n") + (0 if raw.endswith(b"\n") or not raw else 1))
    return "blob:%s@%s:%d-%d" % (ref, blob, lines[0], lines[1])


#: A `blob:` key's parts, the excerpt form of `derive_fact_key` (TOOL-dFurnishedOrders-14): the lines are 1-based
#: and inclusive, counted over the LF-folded bytes, so a key and a read of the file count one way on every checkout.
BLOB_KEY_RE = re.compile(r"blob:(?P<path>\S+)@(?P<blob12>[0-9a-f]{12}):(?P<lo>[0-9]+)-(?P<hi>[0-9]+)")


def parse_blob_key(key):
    """`{"key", "path", "blob12", "lo", "hi"}` of a `blob:` fact key, its lines integers, or None for any other."""
    m = BLOB_KEY_RE.fullmatch(key)
    return dict(m.groupdict(), key=key, lo=int(m.group("lo")), hi=int(m.group("hi"))) if m else None


def check_answered_range(handed, path, blob12, lo, hi):
    """The first entry of `handed`, dicts of `parse_blob_key`'s shape, that answers a read of lines `lo` to
    `hi` of `path` at the blob `blob12` (TOOL-dFurnishedOrders-14 S5), else None: the same path, the same blob and the
    whole read inside its lines. A read that only partly overlaps it, or whose file moved, is not answered.
    `answered-calls.js`'s `checkAnsweredRange` is the same matcher, held to this one by one case table."""
    return next((h for h in handed if h["path"] == path and h["blob12"] == blob12
                 and h["lo"] <= lo and hi <= h["hi"]), None)


#: The fields of one answered-call decision, and the shape a session id holds to reach its record file's path, both
#: `answered-calls.js`'s (TOOL-dFurnishedOrders-6 S6).
ANSWERED_CALL_FIELDS = ("utc", "agent_id", "role", "item", "tool", "verdict", "anchor")
ANSWERED_CALL_SESSION_RE = re.compile(r"[A-Za-z0-9_-]{1,64}")


def read_answered_calls(root, session_id):
    """The decisions the hook `answered-calls.js` recorded for `session_id` in the repository at `root`, the one reader
    of `<git common dir>/gov/answered-calls/<session_id>.jsonl` (TOOL-dFurnishedOrders-6 S6): `(records, malformed)`,
    `records` a dict of ANSWERED_CALL_FIELDS per line in order and `malformed` the count of non-blank lines that are no
    such object; or None where the session has no file. RolesError naming the shape for an id that could leave the
    folder, before any path is built, and for a `root` whose git folder git does not name, with why."""
    if not ANSWERED_CALL_SESSION_RE.fullmatch(str(session_id)):
        raise RolesError("the session id %r is not in the shape %s" % (session_id, ANSWERED_CALL_SESSION_RE.pattern))
    text, why = run_slot_reader(["rev-parse", "--path-format=absolute", "--git-common-dir"], root, CODE_BOUND_S,
                                program="git")
    if why:
        raise RolesError("git names no repository at %s, so no answered-call record is read: %s" % (root, why))
    file = pathlib.Path(text.strip()) / "gov" / "answered-calls" / ("%s.jsonl" % session_id)
    if not file.is_file():
        return None
    records, malformed = [], 0
    for line in file.read_text(encoding="utf-8", errors="replace").split("\n"):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except ValueError:
            row = None
        if isinstance(row, dict) and set(row) == set(ANSWERED_CALL_FIELDS):
            records.append(row)
        else:
            malformed += 1
    return records, malformed


def derive_fact_class(key, root):
    """A fact key's class by §4 "The classes" of TOOL-dBoundRoles-13, read off the key and its source's own
    bytes under `root`, never an agent's word: `decided` for `.governance/policy.toml`, the memory root's
    `DECISIONS.md` and a record whose status header tail carries `ratified <date>`; `claimed` for any other
    `record:` key, the card's included, and for a `cmd:` key over a typed `--input` argument; `witnessed`
    for any other `blob:` or `cmd:` key."""
    root = pathlib.Path(root)
    if key.startswith("cmd:"):
        typed = {"cmd:%s" % hashlib.sha256(("--input\0" + n).encode("utf-8")).hexdigest()[:12] for n in ARGUMENT_INPUTS}
        return "claimed" if key.rsplit(":", 1)[0] in typed else "witnessed"
    form, _, rest = key.partition(":")
    path = rest.rsplit("@", 1)[0]
    if form == "record" and path.startswith("card/"):
        return "claimed"
    conf = root / ".memory-tree.conf"
    memory_root = read_conf_key(conf, "MEMORY_ROOT") if conf.is_file() else None
    decided = path == ".governance/policy.toml" or (memory_root and path == "%s/DECISIONS.md" % memory_root)
    if not decided and (root / path).is_file():
        try:
            decided = bool(RATIFIED_RE.search(load_text(root / path)))
        except (RolesError, UnicodeDecodeError):
            decided = False
    return "decided" if decided else "witnessed" if form == "blob" else "claimed"


def render_fact_line(key, root, stale=None, fact_class=None):
    """`<!-- gov:fact key=<key> class=<class> -->`, the class `derive_fact_class`'s, or `fact_class` where the caller
    knows a lower one, with ` stale=<stale>` after
    it where `stale`, a moved source's `<path>@<blob12|absent>` or FACT_UNCHECKED, is given; a key `FACT_RE` cannot
    read back, a path holding whitespace say, raises RolesError naming it."""
    line = "<!-- gov:fact key=%s class=%s%s -->" % (key, fact_class or derive_fact_class(key, root),
                                                    " stale=%s" % stale if stale else "")
    if not FACT_RE.match(line):
        raise RolesError("the fact key %r does not read back through FACT_RE: a path holding whitespace "
                         "cannot be handed as a keyed fact" % key)
    return line


def check_anchors(text, handed):
    """One line per anchor span in text that is malformed or names no key in handed:
    'anchor `<span>` — malformed: <form expected>' or
    'anchor `<span>` — resolves to no fact this work order hands'. [] when every anchor resolves.
    An anchor is an `ANCHOR_RE` span on a line `read_unfenced_lines` yields, so a span inside a fenced block is
    never graded; `handed` is the set of keys the work order hands. Each span is named once, in first-seen order,
    and nothing is written (TOOL-dBoundRoles-24 S2)."""
    forms = {"blob": "blob:<path>@<12 hex>:<lo>-<hi>, lo <= hi, both positive integers",
             "record": "record:<id>@<12 hex>", "cmd": "cmd:<12 hex>:<12 hex>"}
    out, seen = [], set()
    for _n, line in read_unfenced_lines(text):
        for m in ANCHOR_RE.finditer(line or ""):
            span, key = m.group("span"), m.group("key")
            if span in seen:
                continue
            seen.add(span)
            if key and key.startswith("blob:"):
                lo, hi = key.rsplit(":", 1)[1].split("-")
                key = key if int(lo) <= int(hi) else None
            if key is None:
                out.append("anchor `%s` — malformed: %s" % (span, forms[span.split(":", 1)[0]]))
            elif key not in handed:
                out.append("anchor `%s` — resolves to no fact this work order hands" % span)
    return out


def extract_drive_lines(text, role):
    """The charter's drive lines whose role is `role`: each `- <stage> · <role> — ` line of the section the
    drive heading opens, as the playbook render composed it from the selected kits' `[[drive]]` rows
    (PLAY-dOrderedCharter-6), so a subagent holds its role's lines as the main session does."""
    out, inside = [], False
    for line in text.replace("\r\n", "\n").split("\n"):
        if line.startswith("## "):
            inside = line.startswith(DRIVE_HEAD)
        elif inside and DRIVE_LINE_RE.match(line) and DRIVE_LINE_RE.match(line).group(1) == role:
            out.append(line.rstrip())
    return out


def extract_work_order_parts(template):
    """`(role part, task part)` of the work-order template at `template`, split at its own `## Task` line,
    its blank edges trimmed; RolesError where it holds none."""
    text = load_text(template).strip("\n")
    task = WORK_ORDER_TASK_RE.search(text)
    if not task:
        raise RolesError("%s carries no '## Task' line" % pathlib.Path(template).as_posix())
    return text[:task.start()], text[task.start():]


def render_work_order_section(template, section, fills, wraps=None):
    """One part of the work-order template: each paragraph kept, a slot line its fill, a slot filled with
    nothing dropped. A part whose heading line `wraps` keys is ranked (PLAY-dOrderedCharter-5 S2): the fills
    of `WORK_ORDER_LEAD_SLOTS`, each already in its own lower-level envelope, open it, and the rest of its
    body follows inside the envelope `(doc, level, direction)` the key names, every envelope under the
    heading. A slot `fills` lacks raises RolesError naming `template`."""
    paras, lead = [], []
    wrap = (wraps or {}).get(section.strip("\n").split("\n", 1)[0])
    for para in section.strip("\n").split("\n\n"):
        slot = WORK_ORDER_SLOT_RE.fullmatch(para)
        if slot and slot.group(1) not in fills:
            raise RolesError("%s names the slot '%s', which no handoff fills"
                             % (pathlib.Path(template).as_posix(), slot.group(1)))
        (lead if slot and wrap and slot.group(1) in WORK_ORDER_LEAD_SLOTS else paras).append(
            fills[slot.group(1)] if slot else para)
    paras = [p for p in paras if p]
    if wrap:
        rest = [render_envelope(*wrap, "\n\n".join(paras[1:]))] if paras[1:] else []
        paras = paras[:1] + ["\n".join(p.rstrip("\n") for p in lead + rest if p)]
    return "\n\n".join(p for p in paras if p)


def render_role_section(kit_dir, slot, memory_root, charter_text, gates=(), rows=None, posture=ROLE_POSTURE):
    """The `## Role` section a handoff carries and the role index's `role-sha` hashes (TOOL-dBoundRoles-6 S4):
    the work-order template's role part under `kit_dir`, its slot filled with `render_role`'s output for
    `slot`, `gates` and `posture`, its blank edges trimmed, then, where `charter_text` holds drive lines for the role,
    its `### Drive` block; with `rows`, the document registry, the body in the envelope of the agent file's
    row; then two newlines. One composition, so a handoff and its agent type agree exactly when both were
    rendered from one role text and one charter's drive lines."""
    template = pathlib.Path(kit_dir) / WORK_ORDER_REL
    role_part, _task = extract_work_order_parts(template)
    drive = extract_drive_lines(charter_text, slot)
    fill = render_role(kit_dir, slot, memory_root, gates, posture).strip("\n") + (
        "\n\n### Drive\n\n" + "\n".join(drive) if drive else "")
    wraps = None
    agent = "%s/%s.md" % (AGENTS_REL, slot)
    row = read_envelope_row(rows, agent, memory_root)
    if row is not None:
        wraps = {"## Role": (agent, row[0], row[1])}
    return render_work_order_section(template, role_part, {"role": fill}, wraps) + "\n\n"


def read_role_budget(role):
    """The role's `budget`, the byte ceiling of its whole static block (TOOL-dBoundRoles-15 S2), as an
    integer; None where its front matter carries no `budget`. A value that is no decimal integer raises
    RolesError naming the role file and the value, R5."""
    value = role["keys"].get("budget")
    if not value:
        return None
    if not re.fullmatch(r"[0-9]+", value):
        raise RolesError("%s: R5 — budget '%s' is not a decimal byte count" % (role["path"].as_posix(), value))
    return int(value)


#: The two harness kinds (TOOL-dBoundRoles-15 §4): `static`, a backend that loads the role's charter from
#: a file at spawn, and `inline`, one that loads neither file, so only its task can carry the charter.
HARNESS_KINDS = ("static", "inline")
#: The `instructions.task-charter` values, the first the default a read of None takes.
TASK_CHARTER_VALUES = ("when-not-static", "always")
SINGLE_CARRY_LINE = ("instructions.task-charter is always, and %s loads the charter from %s: the charter "
                     "would reach the agent twice; set when-not-static")


def derive_harness_kind(keys, stand_in, charter_doc):
    """`(kind, carrier)` for a render of the role whose front-matter keys are `keys`: the harness kind and
    the file that loads its charter at spawn (TOOL-dBoundRoles-15 §4 "The harness kind"). An `agent`-true
    role spawned by its type is `static`, carried by `.claude/agents/<slot>.md`; a `--stand-in` render and
    any render of an `agent: false` role are the main loop's, `static` too, carried by the charter file,
    `charter_doc`, which Claude Code loads at level 0. Today's one adapter derives no `inline` route: the
    adapter that loads neither file says so in its own row, which this function reads once it exists."""
    if stand_in or keys.get("agent", "true") == "false":
        return "static", charter_doc
    return "static", "%s/%s.md" % (AGENTS_REL, keys.get("name", ""))


def check_single_carry(value, kind, role, carrier):
    """Whether the task carries the role's charter blocks (TOOL-dBoundRoles-15 S5), for the
    `instructions.task-charter` `value` (None reads as `when-not-static`) and the harness `kind`: only an
    `inline` kind does. `always` with a `static` kind raises RolesError naming the key, its value, the role
    and `carrier`, since the charter would then reach the agent twice."""
    value = value or TASK_CHARTER_VALUES[0]
    if value not in TASK_CHARTER_VALUES:
        raise RolesError("instructions.task-charter is %r, not one of %s" % (value, " ".join(TASK_CHARTER_VALUES)))
    if kind not in HARNESS_KINDS:
        raise RolesError("the harness kind %r is not one of %s" % (kind, " ".join(HARNESS_KINDS)))
    if kind == "static" and value == "always":
        raise RolesError(SINGLE_CARRY_LINE % (role, carrier))
    return kind == "inline"


def resolve_harness_path(tool_root, harness):
    """`(path, held)` for a `{prefix}/<home>/<file>` harness; `<tool root>/<home>/<file>, False` unheld."""
    m = HARNESS_RE.match(harness or "")
    if not m:
        raise RolesError("harness '%s' is not a {prefix}/<home>/<file> path" % harness)
    home, anchor = m.group(1), m.group(2)
    try:
        return resolve_kit_dir(home, anchor, tool_root) / anchor, True
    except LookupError:
        return pathlib.Path(tool_root).absolute() / home / anchor, False


def resolve_cited_paths(text, kit_dir, target_root, workflows):
    """`[(cite, rel)]` in first-seen order, one per distinct citation in text that this install
    holds, rel repo-relative. A citation of a `workflow`-driver harness of workflows resolves as
    `resolve_harness_path` does, with `here` at the tool root, so the Skill names a harness where the
    role index lists it (TOOL-dRenderedAnchor-2). Only a `workflow`-driver harness of the workflow table
    resolves through the role index's call: every other citation resolves with `here` at kit_dir, the
    call `derive_kit_paths` makes, so its probes stop at `<tool root>/<home>/` and a receipt row still
    places it (TOOL-dRenderedAnchor-3). A citation nothing holds, or held outside target_root, is
    not listed, and the caller's plain prefix substitution answers it; a path outside target_root
    could not be named repo-relative."""
    kit = pathlib.Path(kit_dir).absolute()
    root = pathlib.Path(target_root).absolute()
    harnesses = {m.groups() for m in (HARNESS_RE.match(h) for h in extract_workflow_harnesses(workflows)
                                      if isinstance(h, str)) if m}
    found, seen = [], set()
    for m in TOOL_ROOT_CITE_RE.finditer(text):
        if m.group(0) in seen:
            continue
        seen.add(m.group(0))
        here = kit.parent if m.groups() in harnesses else kit
        try:
            path = (resolve_kit_dir(m.group(1), m.group(2), here) / m.group(2)).relative_to(root)
        except (LookupError, ValueError):
            continue
        found.append((m.group(0), path.as_posix()))
    return found


# ------------------------------------------------------------------------- the composition (TOOL-dBoundRoles-20)
#: The repository's overlay, whose `[[role]]` and `[[workflow]]` rows the playbook kit's `compose` verb reads at
#: HEAD beside gov's; a repository row's `path` names it, since it has no role file.
OVERLAY_FILE = ".governance/instructions.toml"
#: A repository's own rules for a role (TOOL-dBoundRoles-19 S2): the overlay's units at the playbook kit's
#: ladder level `LEVELS[5]`, `role`, whose `scope` holds the role's tag `role.<slot>`.
ROLE_UNIT_LEVEL, ROLE_TAG = 5, "role."
#: The upgrade step that moves a house text file into the overlay, named by the checker's leftover-file note.
HOUSE_STEP = "roles/house-overlays-to-instructions"
#: The two row schemas beside this file, in the playbook kit's row grammar (S2): the role kind's, which
#: check_roles.py's R2 joins to `role-schema.toml` both ways, and the workflow kind's, which R6 joins to its keys.
ROLE_ROW_SCHEMA, WORKFLOW_ROW_SCHEMA = "role-row-schema.toml", "workflow-schema.toml"
#: A `role-schema.toml` shape read as a row of the composition: these three a `set`, every other a `scalar`.
SET_SHAPES = ("list", "entries", "class")
#: The keys a composed row carries beside its fields: its tag, where it was read, and an edge's own keys.
DERIVED_ROW_KEYS = ("tag", "origin", "source", "edges", "add", "remove")
#: The core layer (TOOL-dBoundRoles-1's `layer.roles`), whose roles' write class `check_core_fields` holds.
CORE_LAYER = "layer.roles"
#: Where a composed role or workflow entry comes from, the first gov's own and never written to a render.
ROW_ORIGINS = ("gov", "repository", "scenario")


def read_head_text(root, rev, rel):
    """The text of `rel` at the revision `rev` of the repository at `root`, through `git show`, its inherited
    `GIT_` variables unset; None where git names no such blob or no repository answers."""
    text, why = run_slot_reader(["show", "%s:%s" % (rev, rel)], root, CODE_BOUND_S, program="git")
    return None if why else text


def read_composition_demand(root, rev, kind):
    """Whether the composition of `kind` at `rev` can differ from gov's own rows (S3, the migration's
    "gov's rows compose to themselves with an empty overlay"): the overlay there holds a `[[<kind>]]` table,
    or the policy file there sets `instructions.exclude`, whose exclusions and the refusals they meet the
    verb alone reads. A file that does not parse demands the verb, which names the fault."""
    for rel, path in ((OVERLAY_FILE, (kind,)), (EFFORT_POLICY_FILE, ("instructions", "exclude"))):
        text = read_head_text(root, rev, rel)
        try:
            doc = tomllib.loads(text) if text else {}
        except tomllib.TOMLDecodeError:
            return True
        value = doc.get(".".join(path))
        for key in path if value is None else ():
            doc = doc.get(key) if isinstance(doc, dict) else None
        if value or (value is None and doc):
            return True
    return False


def read_kind_composition(root, rev, kind, rows, kit_dir):
    """`(exit, payload, lines)` of the playbook kit's `compose --kind <kind>` over `root` at `rev`, `rows` the
    activated rows handed to `--rows -` or None, run through the loop kit's `composition.read_composition_at`,
    the module found from `kit_dir` by `resolve_kit_dir` and imported inside this function, as
    `read_workflow_order` imports `loop_lib` (section 8 F10); exit 2 with one line where the loop kit does not
    resolve or import, or `rev` names no commit."""
    import sys
    try:
        kit = str(resolve_kit_dir("loop", "composition.py", kit_dir))
        if kit not in sys.path:
            sys.path.insert(0, kit)
        import composition  # the loop kit's caller of the compose verb, found above
    except (LookupError, ImportError) as exc:
        return 2, None, ["no loop kit runs the compose verb: %s" % exc]
    try:
        return composition.read_composition_at(root, rev, kind, rows)
    except ValueError as exc:
        return 2, None, [str(exc)]


def derive_repository_slot(tag):
    """The slot or name a composed row's tag names: `role.<slot>` its `<slot>`, and a repository row's
    `<word>.adopter.<name>` its `<name>`, the owner seat's `adopter` dropped."""
    parts = str(tag or "").split(".")
    return ".".join(parts[2:] if len(parts) > 2 and parts[1] == "adopter" else parts[1:])


def derive_row_keys(row, shapes):
    """A composed role row's front-matter keys RAW, as `parse_front_matter` keeps them: a `list` or `class`
    list joined by `, `, an `entries` list by `; `, a boolean `true` or `false`, any other value its text;
    `shapes` is `{key: role-schema.toml shape}`, and `DERIVED_ROW_KEYS` are left out."""
    out = {}
    for key, value in row.items():
        if key in DERIVED_ROW_KEYS:
            continue
        if isinstance(value, list):
            value = ("; " if shapes.get(key) == "entries" else ", ").join(str(v) for v in value)
        elif isinstance(value, bool):
            value = "true" if value else "false"
        out[key] = str(value)
    return out


def build_roles(root, rev="HEAD", kit_dir=None, rows=None, gov=None):
    """`(roles, notes, refusals)` of the role kind composed at `rev` in the repository at `root` (S3): gov's
    roles, `gov` where the caller parsed them else `load_roles(kit_dir)`, and the overlay's `[[role]]` rows,
    `rows` the activated rows of the scenarios a build was placed under (S11, `scenario.read_activated_rows`'
    `kind.role` list) handed after them, composed by the playbook kit's `compose` verb through
    `read_kind_composition`. `roles` is `{slot: role}` in the shape `load_roles` returns, each role carrying
    `origin`, one of ROW_ORIGINS, and `tag`: an excluded gov role is absent, a patched or replaced one keeps
    its file's path and body with the composed keys, and a repository or scenario row's `path` is the overlay
    with `#<tag>` behind it, so a defect names the row, its body empty, its slot `derive_repository_slot`'s. Where the overlay holds no row of the kind, no
    exclusion is set and no rows are handed, gov's roles are returned and no verb runs. The verb answering
    unarmed returns gov's roles with one note naming it; refusing, gov's roles with its lines as `refusals`;
    composing, `check_core_fields`' refusals and one per repository slot a gov role already holds."""
    kit_dir = pathlib.Path(kit_dir or pathlib.Path(__file__).absolute().parent)
    own = load_roles(kit_dir) if gov is None else gov
    own = {slot: dict(r, origin=ROW_ORIGINS[0], tag="role." + slot) for slot, r in own.items()}
    if rows is None and not read_composition_demand(root, rev, "role"):
        return own, [], []
    code, payload, lines = read_kind_composition(root, rev, "role", rows, kit_dir)
    if code == 2:
        return own, ["the role composition is unarmed, so gov's roles are graded alone: %s" % " | ".join(lines)], []
    if code:
        return own, [], lines
    shapes = {r["key"]: r["shape"] for r in load_role_schema()}
    states, composed = payload.get("states") or {}, {r.get("tag"): r for r in payload.get("rows") or ()}
    out, refusals = {}, check_core_fields(payload, own)
    for slot, role in own.items():
        state = states.get(role["tag"], "unchanged")
        if state == "excluded":
            continue
        if state in ("amended", "replaced", "stale") and role["tag"] in composed:
            role = dict(role, keys=derive_row_keys(composed[role["tag"]], shapes))
        out[slot] = role
    handed = {r.get("tag") for r in rows or () if isinstance(r, dict)}
    for tag, row in composed.items():
        if row.get("origin") != ROW_ORIGINS[1] or tag in states:
            continue
        slot = derive_repository_slot(tag)
        if slot in out or slot in own:
            refusals.append("%s · %s · its slot %s is a gov role's · remedy: name the row role.adopter.<another "
                            "name>" % (OVERLAY_FILE, tag, slot))
            continue
        out[slot] = {"path": pathlib.Path(root) / ("%s#%s" % (OVERLAY_FILE, tag)), "body": "",
                     "keys": derive_row_keys(row, shapes), "origin": ROW_ORIGINS[2] if tag in handed else ROW_ORIGINS[1], "tag": tag}
    return out, [], refusals


def build_workflows(root, rev="HEAD", kit_dir=None, rows=None, gov=None):
    """`(workflows, notes, refusals)` of the workflow kind composed at `rev` in the repository at `root` (S3),
    as `build_roles` composes the role kind: gov's `[[workflow]]` entries, `gov` where the caller read them
    else `load_workflows(kit_dir)`, in table order, then each repository and scenario row. A gov entry
    excluded is absent and one patched or replaced is the composed row, keyed as the table keys it; a
    repository or scenario row carries `origin` and `tag` beside its keys, which a gov entry never does,
    so gov's own entries reach every reader byte for byte."""
    kit_dir = pathlib.Path(kit_dir or pathlib.Path(__file__).absolute().parent)
    own = list(load_workflows(kit_dir) if gov is None else gov)
    if rows is None and not read_composition_demand(root, rev, "workflow"):
        return own, [], []
    code, payload, lines = read_kind_composition(root, rev, "workflow", rows, kit_dir)
    if code == 2:
        return own, ["the workflow composition is unarmed, so gov's entries are graded alone: %s"
                     % " | ".join(lines)], []
    if code:
        return own, [], lines
    states, composed = payload.get("states") or {}, {r.get("tag"): r for r in payload.get("rows") or ()}
    out = []
    for entry in own:
        tag = "workflow.%s" % entry.get("name")
        state = states.get(tag, "unchanged")
        if state == "excluded":
            continue
        if state in ("amended", "replaced", "stale") and tag in composed:
            entry = {k: v for k, v in composed[tag].items() if k not in DERIVED_ROW_KEYS}
        out.append(entry)
    handed = {r.get("tag") for r in rows or () if isinstance(r, dict)}
    for tag, row in composed.items():
        if row.get("origin") == ROW_ORIGINS[1] and tag not in states:
            out.append(dict({k: v for k, v in row.items() if k not in DERIVED_ROW_KEYS},
                            origin=ROW_ORIGINS[2] if tag in handed else ROW_ORIGINS[1], tag=tag))
    return out, [], []


def check_core_fields(composition, gov):
    """The refusals the row grammar cannot state (S5, section 4 "Why a core role's write class needs its own
    check"), over the role `composition`, the compose verb's payload, and `gov`, `{slot: role}` of gov's own
    roles: each classified operation on `writes` of a gov role whose `layer` is CORE_LAYER, naming the role,
    the field and the overlay row; and each amends, supersedes or exclusion of a gov role whose `acts-as` is
    `cycle`, naming the role, `acts-as` and the source. Both read the role's own front matter at check
    time, so a `cycle` row a later build registers, the driver's, is fixed whole on arrival."""
    by_tag = {"role." + slot: r for slot, r in gov.items()}
    out = []
    for op in composition.get("operations") or ():
        role = by_tag.get(op.get("tag"))
        if op.get("field") == "writes" and role is not None and role["keys"].get("layer") == CORE_LAYER:
            out.append("%s · %s patches %s · field writes · a core role's write class is fixed, its layer %s · "
                       "remedy: drop the field from the row" % (OVERLAY_FILE, op.get("row"), op.get("tag"), CORE_LAYER))
    for tag, state in sorted((composition.get("states") or {}).items()):
        role = by_tag.get(tag)
        if role is None or role["keys"].get("acts-as") != "cycle" or state in ("unchanged", "orphaned"):
            continue
        how, source = {"excluded": ("excludes", "instructions.exclude"),
                       "replaced": ("supersedes", OVERLAY_FILE)}.get(state, ("amends", OVERLAY_FILE))
        out.append("%s · %s %s · acts-as cycle · a cycle role is fixed whole: no row amends, supersedes or "
                   "excludes it · remedy: drop the row" % (source, how, tag))
    return out


def derive_role_kind(slot, workflows):
    """The shape kind the role `slot` runs in (TOOL-dBoundRoles-16): the kind of the first stage row mapping
    it, its row's own else its entry's, in the entry its `workflow` names first and then in table order; else
    the `kind` of the first entry listing it; None where no entry lists it."""
    listed = [w for w in workflows if isinstance(w.get("roles"), list) and slot in w["roles"]]
    for w in listed:
        for row in derive_stage_rows(w, {}):
            if row.get("role") == slot and isinstance(row.get("kind"), str):
                return row["kind"]
    return next((w["kind"] for w in listed if isinstance(w.get("kind"), str)), None)


def check_actor_patch(item, role, original, workflows=()):
    """The refusals of one actor patch (S6, section 4 "The actor patch"; the main loop's decision of round two,
    its fourth point): `item` the composed item row whose actor a pinned `amends` patched to the repository
    role `role`, gov's row having named the role `original`, both roles as `build_roles` returns them. A
    role-acted item carries no `returns` nor `allowance`, both its role's, so the template is `original`'s
    `return`, every row of which must be a row of `role`'s, the arms both carry included; the ceiling
    is `original`'s `writes`, every class of which must be one of `role`'s; and the shape kind the item runs
    in, `derive_role_kind` of `original` over `workflows`, must be among `role`'s `shapes`. `[]` admits."""
    name, tag = role.get("tag") or role["keys"].get("name"), item.get("tag")
    out = []
    try:
        want = parse_return_template(original["keys"].get("return"))
        have = set(parse_return_template(role["keys"].get("return")))
    except RolesError as exc:
        want, have = [], set()
        out.append("role %s or item %s's original role carries a return that does not parse: %s" % (name, tag, exc))
    lacking = [n for n, t, o in want if (n, t, o) not in have]
    if lacking:
        out.append("role %s lacks item %s's return template, the rows %s of %s's return"
                   % (name, tag, ", ".join(lacking), original["keys"].get("name")))
    held = {c.strip() for c in role["keys"].get("writes", "").split(",") if c.strip()}
    for cls in [c.strip() for c in original["keys"].get("writes", "").split(",") if c.strip()]:
        if cls not in held:
            out.append("role %s's ceiling does not cover %s, the %s class item %s writes"
                       % (name, WRITE_FOLDERS.get(cls, cls), cls, tag))
    kind = derive_role_kind(original["keys"].get("name"), workflows)
    if kind is not None and kind not in parse_role_shapes(role["keys"].get("shapes")):
        out.append("role %s does not declare shape %s, the kind item %s runs in" % (name, kind, tag))
    return out


def check_role_acts(roles, items, workflows):
    """The matrix arm "every core item role acts in at least one core item" over the composition (S7; the main
    loop's decision of round two, its second point): one refusal per role of `roles`, composed, whose `acts-as`
    is `item` that no composed `[[item]]` of `items` names as its `actor` and no composed entry of `workflows`
    lists in its `roles`, gov's and the repository's alike. An actor `role:<slot>` or
    `role:adopter.<name>` reads as the slot `derive_repository_slot` derives."""
    acting = {s for w in workflows if isinstance(w.get("roles"), list) for s in w["roles"]}
    for row in items or ():
        actor = row.get("actor")
        if isinstance(actor, str) and actor.startswith("role:"):
            acting.add(derive_repository_slot("role." + actor[len("role:"):]))
    return ["role %s acts as item and acts in no composed item or workflow entry · remedy: list it in an entry's "
            "roles or name it an item's actor, or take it out with what left it idle" % slot
            for slot, r in roles.items() if r["keys"].get("acts-as") == "item" and slot not in acting]


def check_row_schema(kit_dir, name, keys):
    """S2, the field join (section 8 F9): the defects of the row schema `name` beside `kit_dir` against
    `keys`, `{key: "set" or "scalar"}` the kind's keys as the checker reads them: a `[[field]]` row naming no
    such key, a key no row names, and a row whose `shape` is not the key's. A file that does not read is one
    defect naming it."""
    path = pathlib.Path(kit_dir) / name
    try:
        with open(path, "rb") as fh:
            rows = tomllib.load(fh).get("field") or []
    except (OSError, tomllib.TOMLDecodeError) as exc:
        return ["%s does not read: %s" % (name, exc)]
    fields = {r.get("name"): r.get("shape") for r in rows if isinstance(r, dict)}
    out = ["%s field '%s' names no key the checker reads" % (name, f) for f in fields if f not in keys]
    out += ["%s holds no [[field]] row for the key '%s'" % (name, k) for k in keys if k not in fields]
    out += ["%s field '%s' is shaped %r, and its key reads as a %s" % (name, f, s, keys[f])
            for f, s in fields.items() if f in keys and s != keys[f]]
    return out


# ---- the act verbs and their fixture (TOOL-dWellOiledMachine-56 S4, S7) ---------------------------------
ROLE_ACT_PLANTS = ("harness", "credential-role", "auth")
ROLE_ACT_USAGE = ("usage: python roles_lib.py act <slot> | credential-check <slot> <ref> | "
                  "model <slot> <harness> [--equivalent] | hardware <slot> | "
                  "--fixture --plant %s" % "|".join(ROLE_ACT_PLANTS))


def run_role_act_fixture(plant):
    """One plant over scratch repositories under the host temp directory, each committing a planted
    `.governance/policy.toml` on main: `roles: PASS`, exit 0, or one `roles: FAIL` line per failure, exit 1."""
    import shutil
    import sys
    bad, seen = [], []

    def check(case, ok, got=""):
        seen.append(case)
        print("roles: %s · %s%s" % ("ok" if ok else "FAIL", case, "" if ok else " · %s" % (got,)), flush=True)
        if not ok:
            bad.append(case)

    for k in [k for k in os.environ if k.startswith(("GIT_", "GOV_"))]:
        del os.environ[k]
    top = pathlib.Path(tempfile.mkdtemp(prefix="ra-"))
    here = pathlib.Path(__file__).absolute()

    def seed_repo(name, policy):
        repo = top / name
        (repo / ".governance").mkdir(parents=True)
        (repo / ".governance" / "policy.toml").write_text(policy, encoding="utf-8", newline="\n")
        for args in (("init", "-q", "--template="), ("symbolic-ref", "HEAD", "refs/heads/main"), ("add", "-A"),
                     ("commit", "-q", "--no-verify", "-m", "policy")):
            subprocess.run(["git", "-c", "user.name=fx", "-c", "user.email=fx@example.invalid", *args], cwd=repo,
                           capture_output=True, stdin=subprocess.DEVNULL, timeout=60)
        _POLICY_ANSWERS.clear()
        return repo

    def run_verb(repo, *args):
        p = subprocess.run([sys.executable, str(here), *args], cwd=repo, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=300)
        return p.returncode, p.stdout.strip().splitlines()

    def read_refusal(call):
        try:
            return call()
        except RolesError as exc:
            return str(exc)

    try:
        if plant == "harness":
            repo = seed_repo("h", '[roles.harness]\njudge = ["codex", "claude-code"]\n')
            got = (read_refusal(lambda: resolve_role_harness("judge", repo)),
                   read_refusal(lambda: resolve_role_harness("builder", repo)))
            check("AC1 roles.harness.judge resolves codex then claude-code, and the builder claude-code",
                  got == (["codex", "claude-code"], ["claude-code"]), got)
            rc, lines = run_verb(repo, "act", "judge")
            check("AC1 `act judge` prints its two harness lines in order", rc == 0
                  and [ln for ln in lines if ln.startswith("harness ")] == ["harness codex", "harness claude-code"],
                  (rc, lines))
            repo = seed_repo("n", '[roles.harness]\njudge = ["nohost"]\n')
            got = read_refusal(lambda: resolve_role_harness("judge", repo))
            check("AC1 roles.harness.judge = [\"nohost\"] is a RolesError naming the key and nohost",
                  isinstance(got, str) and "roles.harness.judge" in got and "nohost" in got, got)
        elif plant == "credential-role":
            repo = seed_repo("c", '[roles.auth]\njudge = ["setup-token"]\n')
            judge, builder = resolve_role_auth("judge", repo), resolve_role_auth("builder", repo)
            refs = ([derive_credential_target("judge", c, judge[1]) for c in judge[0]],
                    [derive_credential_target("builder", c, builder[1]) for c in builder[0]])
            check("AC3 the judge's own roles.auth reads act_setup_token_judge, the builder the shared act_setup_token",
                  judge == (["setup-token"], True) and builder == (["setup-token", "oauth-shared"], False)
                  and refs == (["act_setup_token_judge"], ["act_setup_token", None]), (judge, builder, refs))
            rc, lines = run_verb(repo, "act", "judge")
            check("AC3 `act judge` prints `credential setup-token · act_setup_token_judge`",
                  rc == 0 and lines[-1:] == ["credential setup-token · act_setup_token_judge"], (rc, lines))
            got = [check_credential_role("judge", r) for r in ("act_setup_token_judge", "act_setup_token",
                                                               "act_setup_token_builder", "setup-token")]
            check("AC3 the judge may read its own and the shared reference, never the builder's or a bare class name",
                  got == [None, None, "launch — refused · credential-role · act_setup_token_builder is not judge's",
                          "launch — refused · credential-role · setup-token is not judge's"], got)
            rc, lines = run_verb(repo, "credential-check", "judge", "act_setup_token_builder")
            check("AC3 `credential-check judge act_setup_token_builder` exits 2 printing the refusal",
                  rc == 2 and lines == ["launch — refused · credential-role · act_setup_token_builder is not judge's"],
                  (rc, lines))
        else:
            policy = resolve_kit_dir("policy", "policy.py", here.parent) / "policy.py"
            for value, refused in (('["api-key", "setup-token"]', True), ('["setup-token"]', False)):
                repo = seed_repo("a" + str(int(refused)), "[roles.auth]\njudge = %s\n" % value)
                p = subprocess.run([sys.executable, str(policy), "check"], cwd=repo, capture_output=True, text=True,
                                   encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=300)
                out = (p.stdout + p.stderr).strip()
                ok = (p.returncode != 0 and '"api-key" must be last' in out) if refused else p.returncode == 0
                check("AC2 `policy.py check` %s roles.auth.judge = %s" % ("refuses" if refused else "admits", value),
                      ok, (p.returncode, out[-300:]))
    except (OSError, LookupError, RolesError, subprocess.SubprocessError) as exc:
        check("the %s plant ran" % plant, False, "%s: %s" % (type(exc).__name__, exc))
    finally:
        def set_writable(func, path, _exc):   # git writes its objects read-only on Windows
            os.chmod(path, 0o700)
            func(path)
        shutil.rmtree(top, onexc=set_writable)
    print("roles: %s — %d case(s) · %d failed" % ("FAIL" if bad else "PASS", len(seen), len(bad)))
    return 1 if bad else 0


def main(argv):
    """`act <slot>`: one `harness <name>` line per resolved harness, then one `credential <class> · <reference or
    ->` line per class; `credential-check <slot> <ref>`: silent, exit 0, or the refusal, exit 2; each exits 2
    printing a RolesError. `model <slot> <harness>`: the model `resolve_role_model` answers, and with
    `--equivalent` the adapter's equivalent alone, reading no policy; exit 2 where none resolves
    (TOOL-dWellOiledMachine-54 S6). `hardware <slot>`: `cpus=<n>, memory-gb=<n>` or `none` (S5).
    `--fixture --plant <case>`: S7's cases."""
    import sys
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    try:
        if argv[:1] == ["model"] and (len(argv) == 3 or argv[3:] == ["--equivalent"]):
            got = (resolve_model_equivalent(argv[1], argv[2]) if len(argv) == 4
                   else resolve_role_model(argv[1], argv[2], "."))
            if got is None:
                raise RolesError("the role %s declares no model, so %s has none for it" % (argv[1], argv[2]))
            print(got)
            return 0
        if len(argv) == 2 and argv[0] == "hardware":
            need = parse_role_hardware(argv[1])
            print("cpus=%d, memory-gb=%d" % (need["cpus"], need["memory-gb"]) if need else "none")
            return 0
        if len(argv) == 2 and argv[0] == "act":
            for name in resolve_role_harness(argv[1], "."):
                print("harness %s" % name)
            classes, own = resolve_role_auth(argv[1], ".")
            for cls in classes:
                print("credential %s · %s" % (cls, derive_credential_target(argv[1], cls, own) or "-"))
            return 0
        if len(argv) == 3 and argv[0] == "credential-check":
            line = check_credential_role(argv[1], argv[2])
            if line:
                print(line)
                return 2
            return 0
    except RolesError as exc:
        print("roles — refused · %s" % exc)
        return 2
    if len(argv) == 3 and argv[:2] == ["--fixture", "--plant"] and argv[2] in ROLE_ACT_PLANTS:
        return run_role_act_fixture(argv[2])
    print(ROLE_ACT_USAGE, file=sys.stderr)
    return 2


if __name__ == "__main__":
    import sys
    sys.exit(main(sys.argv[1:]))
