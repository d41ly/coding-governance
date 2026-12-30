#!/usr/bin/env python3
"""instruction_units.py — the instruction ladder, levels 0 to 7, and the one term for a place on it
(PLAY-dOrderedCharter-13); the statement grammar and the render provenance lock (PLAY-dOrderedCharter-12);
the instruction-unit registry, its one reader and documents rendered from units (PLAY-dOrderedCharter-9);
the unit schema, one fact in one unit, status from the change record, and the instruction-file population
the renderer-of-record table and the legacy list grade (PLAY-dOrderedCharter-20); the practice catalogue's
reader and its active set (PLAY-dOrderedCharter-1).

    python instruction_units.py ladder-terms             # the leg: no source names a ladder place by priority or rank
    python instruction_units.py grammar [--doc <path>]   # the leg: unit rows, unit-rendered documents, the lock
    python instruction_units.py lock --check             # the lock against the tree
    python instruction_units.py schema one-fact          # the leg: both verbs, each also run alone
    python instruction_units.py schema                   # every row's fields
    python instruction_units.py one-fact                 # no fact and no term held by two active units
    python instruction_units.py fixture [--plant <case>]  # the plants, each in a throwaway tree
    python instruction_units.py practices --list         # the shipped catalogue's tags, in render order
    python instruction_units.py practices --check [<path>]  # a catalogue, the shipped one by default
    python instruction_units.py practices --check-charter <path>  # a rendered charter: one line per practice
    python instruction_units.py practices --active [<tags>]  # the active set of a comma-joined value; none, the default
    python instruction_units.py envelopes --list [--root <dir>]   # the document registry's rows, resolved
    python instruction_units.py envelopes --check [--root <dir>]  # the leg: every document against its envelope
    python instruction_units.py drive --list [--root <dir>]       # the selected kits' drive rows, each with its kit
    python instruction_units.py drive --check [--root <dir>] [--charter <path>]  # the rows and the charter, both ways
    python instruction_units.py map [--root <dir>]               # the map in the charter's envelope, for the replay
    python instruction_units.py legacy --list            # the legacy list's seed: each file no lock row renders from units
    python instruction_units.py pockets [--root <dir>] (--room <bytes> | --all)  # the card's level-2 units

`LEVELS` is the one place an envelope, a unit row, a card or a map reads a level from: a tuple whose index is
the level, so `len(LEVELS)` is the ladder's height and `LEVELS[n]` a level's name. `PLATFORM` names the
harness's own instructions, which sit above the ladder and hold no level. `parse_level` reads a level and
raises `LevelError` on anything else. The `level` namespace's members are `level.<name>`, one per name, which
`tag_index.extract_level` reads from the tuple's literals.

LADDER-TERMS reds each line of a tracked instruction source, the closed pathspec list `LADDER_SOURCES`, that
names an instruction's place as a priority or a rank with a number, naming the path, the line and the remedy;
a pathspec list matching no tracked file is red, never green.

THE REGISTRY. Each kit's `instructions.toml` holds one `[[unit]]` table per unit. `parse_unit_rows` is
the one reader of a manifest's text, a working-tree file or a blob at any revision: a `Unit` per readable
row and a `UnitRowError` per row it cannot read. `derive_manifest_kind` names the population, `kit` for
`<prefix>/<dir>/instructions.toml` and `overlay` for `.governance/instructions.toml`; `read_units` reads
every kit manifest, `origin` the kit's descriptor `id`; `extract_unit` and `extract_repo` are the tag
index's extractors of the `unit` and `repo` namespaces, `extract_unit` also reading each change record, the
file `CHANGE_RECORD_RE` names, for the `retired` row of a tag it ended. `derive_unit_selection` picks a document's units
by selector, and `render_unit` gives the line each loads as, a derived unit's from its source.
`remove_unit_row` takes one row out of its manifest, matched in the file's own bytes, for the step gate's
`unit` and `unit-usage` plants.

THE STATEMENT GRAMMAR. Every loaded unit is one of `STATEMENT_TYPES`; `check_statement` grades a unit row
against its type and `check_document` a rendered document for the four shapes that load without giving
direction. An `adopter-rule` is an adopter's own rule carried as written, legal on a level-0 `repo` unit,
or a level-5 one under `budget = "block"`, the levels and budgets `ADOPTER_RULE_LEVELS` declares and
`check_unit_row` holds it to. GRAMMAR grades every unit row `read_units` returns, `unarmed`
while the tree holds none, every lock row whose `units` is non-empty through `check_document`, and the
lock; `--doc` grades one document.

THE LOCK, `.governance/instructions.lock`, carries render provenance instead of the loaded text: one
`[[target]]` row per rendered target, `path`, `blob` (the git blob id of the rendered bytes), `units`
(`<tag>@<hash8>` each), `renderer` and `template`. `write_lock_row` is its one writer, the renderer its
caller, and `read_lock` its one reader. LOCK --CHECK reds an absent or empty lock, a row breaking those
fields, an untracked path, a blob the working tree no longer matches, and a rendered charter carrying a
version marker.

THE SCHEMA AND ONE FACT. SCHEMA grades each row's fields, naming the manifest, the tag and the field;
ONE-FACT reds two active units holding one key, a typed unit's type and pinned text or a derived unit's type
and source, and two active definitions of one term. A row carries no status: `derive_status` reads it from
the records naming the tag, and `read_change_records` is every tree read's one source of them.

THE POPULATION. `INSTRUCTION_PATHSPECS` is the instruction files, closed. `check_renderers` holds them against
`renderers.toml` both ways and `check_legacy` against `instructions-legacy.txt`, a ledger population under the
memory root's `project/` folder (TOOL-dWitnessedBar-18); the render gate calls both. A key `<charter>#legacy:<src>`
is a legacy pair's row (TOOL-dLinkedLibrary-23): `adopt instructions` keeps an adopter's own harness file as a
`gov:legacy` pair in the charter's tail, `<!-- gov:legacy src=<src> -->` to `<!-- /gov:legacy src=<src> -->`, and
its row counts the pair's paragraphs, `derive_paragraphs`. `check_legacy_pairs`, which the charter scope's check
runs, reds a pair with no row, a row with no pair, a count the pair does not hold, an unparseable pair naming
its line, and under `refuse` every pair; `check_legacy` grades such a row under `refuse` alone.

THE PRACTICES. `read_practice_catalogue` reads `practices.toml`: its `foundation` tags and its `[[practice]]`
rows, each a tag, a line and a reach table, a row it refuses naming the row. `resolve_active_practices` turns
the value of `charter.practices` into the active rows, in catalogue order, and `read_active_practices` reads
that value at a root first. PRACTICES --CHECK-CHARTER reds a line of a rendered charter's practices region
that is not one practice's one line, so no reach text renders into the charter (PLAY-dOrderedCharter-21).

THE ENVELOPES (PLAY-dOrderedCharter-3). `documents.toml` registers each load-bearing instruction document,
its level and a one-line direction; `read_document_registry` is its one reader. ENVELOPES --CHECK reds a
registered document whose envelope is absent or differs from its row, an unpaired envelope line, a second
document at level 0, and a load-bearing document, `INSTRUCTION_PATHSPECS` and the charter's Protocols paths,
with no row; each entry file is the charter's alias, printed and never counted. `check_hold` states the one
held row as not checked on every run and reds it once its envelope lands, its row moves or a second hold
appears. A row carrying `untracked = true`, the per-worktree card file (PLAY-dOrderedCharter-8), is checked
wherever its file exists on disk, never red for its absence, and red when a file at its path is tracked. It
does not read a source: the parity legs compare each source with its render.

THE MAP (PLAY-dOrderedCharter-2 S3). `render_instruction_map` is the charter's instruction map: one line per
level of `LEVELS` naming the registered documents there and, from `LEVEL_LOADS`, when they load, then, while
a row carries `hold`, one `held —` line saying the held document reads at its row's level, then the
`preset —` line, the policy kit's `preset --diff --line` read through `policy_value.read_preset_diff` within
`MAP_PRESET_SECONDS`, `PRESET_LINE_UNREAD` with its reason on stderr where that read refuses
(KICK-dKeptSession-3 S6). MAP (PLAY-dOrderedCharter-4) prints it inside
the charter row's envelope for the session replay, each level line cut at `MAP_LINE_BYTES`; a map past
`MAP_CAP_BYTES` exits 2 with one `instruction-map:` line, as does a registry it cannot read, never 1.

THE POCKETS (TOOL-dPlacedRequest-9 S3). POCKETS prints the orientation card's `## pockets` section: the
level-2 units the card's slot composes, gov's units and the overlay's at HEAD through `overlay.py`'s
`derive_slot_units` with the selector `reader.card`, each one whole `- <text>` line from `render_unit`, in
the composition's order. `--room <n>` prints at most `<n>` bytes: the heading, the longest run of lines from
the first that fits beside the closing `- … (+<k>) — instruction_units.py pockets --all` line, `<k>` the
units left out, and no closing line when every line fits; a room too small for the heading and the closing
line for every unit prints nothing, exit 0. `--all` prints every line. No unit prints `- none declared`. A
refused read, composition or render exits 1 with one line, a malformed argv 2.

THE DRIVE TABLE (PLAY-dOrderedCharter-6). Each kit's descriptor may carry `[[drive]]` rows, `stage`, `role`,
`command` and `when`, which the renderer composes into the charter's drive section for the kits the target's
deploy answers select. DRIVE --LIST prints them in render order with each one's kit. DRIVE --CHECK reds a row
whose stage names no workflow of the roles kit's list and is not `start`, whose role is no role of those lists
and not `main`, or with an empty field; a role of those lists no row names; a line of the charter's drive
region no row renders and a row's line the region lacks; and a flat registry entry, one whose descriptor's
file name is not `kit.toml`, with no `root_relative` rule in this kit's descriptor landing it beside the engine.
It reads this kit's descriptor beside this module and the registry as the renderer finds it.

Exit 0 green, 1 red, 2 a usage refusal, and for ENVELOPES and DRIVE a registry, population, deploy answer or
held cap it cannot read.
"""
from __future__ import annotations

import datetime
import functools
import hashlib
import os
import json
import pathlib
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import tomllib
from dataclasses import dataclass

sys.dont_write_bytecode = True

KIT_DIR = pathlib.Path(os.path.abspath(__file__)).parent
if str(KIT_DIR) not in sys.path:
    sys.path.insert(0, str(KIT_DIR))

from render_playbook import read_envelopes, render_envelope  # noqa: E402  this kit's copy of the envelope helper
from render_playbook import RegionError, scan_pair  # noqa: E402  this kit's copy of the region factory

SAY = "instruction-units"

LEVELS = ("charter", "card", "loop", "methods", "runbooks", "role", "task", "records")
"""The ladder, R-G's order, the index the level:

| Level | `LEVELS[n]` | What sits there |
|---|---|---|
| 0 | `charter` | the charter |
| 1 | `card` | the build's card |
| 2 | `loop` | the loop and the policy values |
| 3 | `methods` | methods, protocols and templates, as rendered views, and reuse entries |
| 4 | `runbooks` | runbooks, Skills and path rules |
| 5 | `role` | the role's static instructions |
| 6 | `task` | the task |
| 7 | `records` | records and memory, evidence only |
"""

PLATFORM = "platform"
"""The harness's own instructions: above the ladder, holding no level."""

#: `{prefix}` is the tool root, resolved in run_ladder_terms against derive_kit_prefix (PLAY-dOrderedCharter-72)
LADDER_SOURCES = (
    "coding-governance-agents.template.md",
    "{prefix}/playbook/practices.toml",
    ":(glob){prefix}/*.template.md",
    ":(glob){prefix}/*/*.template.md",
    ":(glob){prefix}/roles/agents/*.agent.md",
    ":(glob)skills/*/SKILL.md",
    ":(glob){prefix}/workflows/*.template.js",
)
LADDER_TERM = re.compile(r"\b(priority|rank)[ -]?[0-7]\b", re.IGNORECASE)

STATEMENT_TYPES = ("directive", "constraint", "definition", "pointer", "policy-value", "fact", "adopter-rule")
"""S9's closed set (PLAY-dOrderedCharter-12): every loaded unit is one of these, and no other file types it."""
DIRECTIVE, CONSTRAINT, DEFINITION, POINTER, POLICY_VALUE, FACT, ADOPTER_RULE = STATEMENT_TYPES

MODALS = ("MUST", "NEVER", "ALWAYS")
"""The modal a directive's text opens with."""

# ponytail: a pointer's trigger is its opening word from this closed list; a richer trigger grammar is unit 20's
TRIGGERS = ("When", "Before", "After", "If", "For", "On")
SPAN = re.compile(r"`([^`\n]+)`")
DEFINITION_RE = re.compile(r"^\S[^—]*? — \S")
VALUE_RE = re.compile(r"\d|`[^`\n]+`")
PROVENANCE = re.compile(r"rendered from|\bre-render\b|never edit the rendered", re.IGNORECASE)
LIST_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)]) ")
UNLOADED = ("the marker below", "the marker above", "the comment below", "the comment above")
NUMBERED_HEADING = re.compile(r"^#{1,6} +\d+[.)]? ")
HEADING = re.compile(r"^#{1,6} +(.*?)\s*$")
BOLD_KEY = re.compile(r"^\s*[-*] +\*\*([^*\n]+?)\*\*")

LOCK = ".governance/instructions.lock"
LOCK_FIELDS = ("path", "blob", "units", "renderer", "template")
LOCK_SHAPES = {
    "blob": re.compile(r"[0-9a-f]{40}"),
    "unit": re.compile(r"[a-z0-9][a-z0-9-]*(?:\.[a-z0-9][a-z0-9-]*)+@[0-9a-f]{8}"),
    "renderer": re.compile(r"[a-z0-9][a-z0-9-]*@[0-9]+(?:\.[0-9]+)*"),
    "template": re.compile(r"[^\s@]+@v[0-9]+\.[0-9]+"),
}

MANIFEST = "instructions.toml"
OVERLAY = ".governance/instructions.toml"
UNIT_HEADER = "[[unit]]"
EVERY = "reader.every"
ENFORCED_NONE = "none — "
#: S1's string fields and list fields, in their row spelling; `level`, `enforced-by` and `class` read apart
UNIT_STRINGS = ("tag", "type", "trigger", "budget", "text", "source", "owner", "usage", "help")
UNIT_LISTS = ("scope", "required-by", "edges")
UNIT_KEYS = frozenset((*UNIT_STRINGS, *UNIT_LISTS, "level", "enforced-by", "class", "fixed-by"))
#: the two keys a unit row derives and never carries: status from the change record, origin from the kit
DERIVED_UNIT_KEYS = ("origin", "status")
UNIT_REQUIRED = ("tag", "level", "type")
UNIT_CLASSES = ("fixed", "open")
BUDGET_BYTES = {"line": 200, "block": 600}
#: Each level an `adopter-rule` may sit at -> the budget class it owes there, None for any (TOOL-dBoundRoles-85 S1).
ADOPTER_RULE_LEVELS = {0: None, LEVELS.index("role"): "block"}
TYPED_TYPES = (DIRECTIVE, CONSTRAINT, DEFINITION, POINTER, ADOPTER_RULE)
#: A change record's `Action` values that end a tag; every other leaves it active.
ENDING_ACTIONS = ("remove", "rename", "split")
ACTIVE = "active"
#: A change record's name under `<memory_root>/builds/*/build/`, and its one field shape, the factory's bullet.
CHANGE_RECORD_RE = None   # bound below, once `load_memory_tree_path` is defined (TOOL-dTotalRecall-5 S7)
CHANGE_FIELD_RE = re.compile(r"^- \*\*([A-Z][a-z-]+(?: [a-z]+)?):\*\* (.+)$")

INSTRUCTION_PATHSPECS = (
    "{charter}",
    "CLAUDE.md",
    ".claude/agents/*.md",
    ".claude/rules/*.md",
    ".claude/skills/*/SKILL.md",
    "skills/*/SKILL.md",
    "{memory_root}/guides/*.md",
    "{memory_root}/TEMPLATE-SPEC.md",
    "{memory_root}/HYGIENE.md",
)
"""Every instruction file, closed; `{charter}` the conf's CHARTER and `{memory_root}` its MEMORY_ROOT."""
RENDERERS_TABLE = "renderers.toml"
LEGACY_LIST = "instructions-legacy.txt"
#: a legacy pair's marker leads, each followed by ` src=<path> -->` (TOOL-dLinkedLibrary-23), and its row's key infix
LEGACY_OPEN, LEGACY_CLOSE, LEGACY_KEY = "<!-- gov:legacy", "<!-- /gov:legacy", "#legacy:"
LEGACY_MARK_RE = re.compile(r"<!-- /?gov:legacy src=(\S+) -->")
#: the closed set of commands a `cmd:` source may run (PLAY-dOrderedCharter-70 S1); a target's manifest cannot widen it
REGISTERED_COMMANDS = ("git rev-parse --abbrev-ref HEAD",)
#: seconds a registered command may run before its render is refused
CMD_TIMEOUT_S = 30
#: the renderer whose row alone carries `region`: it writes one region of a file people write (DEPL-dShippedRelease-9)
RUNBOOK_RENDERER = "playbook:runbook"
RENDERERS = ("playbook:charter", "playbook:entry-files", RUNBOOK_RENDERER, "kit-adopter", "hand")


class LockError(ValueError):
    """A lock that cannot be read."""


class LevelError(ValueError):
    """A value that is no level of the ladder."""


def parse_level(value) -> int:
    """`0` to `7`, an integer or a one-digit string, as the level; anything else, a boolean and the platform
    included, raises LevelError naming the value and the range."""
    if isinstance(value, int) and not isinstance(value, bool) and 0 <= value < len(LEVELS):
        return value
    if isinstance(value, str) and len(value) == 1 and "0" <= value <= str(len(LEVELS) - 1):
        return int(value)
    where = " sits above the ladder and" if value == PLATFORM else ""
    raise LevelError(f"level {value!r}{where} is no level: a level is 0 to {len(LEVELS) - 1}")


def run_git(root, *args) -> str:
    done = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    if done.returncode:
        raise LevelError(f"git {' '.join(args[:2])} failed: {done.stderr.decode('utf-8', 'replace').strip()}")
    return done.stdout.decode("utf-8", "replace")


class UnitRowError(ValueError):
    """A unit row the reader cannot read, naming its manifest and its row; `read_units` raises one naming
    every fault of the tree, and a refused render raises one naming the unit and its source."""


@dataclass(frozen=True)
class Unit:
    """One `[[unit]]` row as S1 reads it: `origin` the kit's descriptor `id`, never a row field; `line` its
    header's line and `body` its text from that header to the next table header."""
    tag: str | None
    level: int | None
    type: str | None
    scope: tuple
    trigger: str | None
    budget: str | None
    text: str | None
    source: str | None
    origin: str | None
    owner: str | None
    usage: str | None
    help: str | None
    required_by: tuple
    enforced_by: tuple | str
    klass: str
    edges: tuple
    path: str
    index: int
    line: int
    body: str
    fixed_by: tuple | None = None   # PLAY-dOrderedCharter-32 S5: None where the row declares no `fixed-by`


@functools.lru_cache(maxsize=None)
def derive_kit_prefix() -> str:
    """The parent of this module's own kit directory inside its repository: `tools` in gov, empty at the top."""
    here = pathlib.PurePosixPath(run_git(KIT_DIR, "rev-parse", "--show-prefix").strip().rstrip("/"))
    return here.parent.as_posix().strip(".")


def derive_manifest_kind(path, prefix) -> str | None:
    """S2's one population predicate: `kit` for `<prefix>/<dir>/instructions.toml`, `overlay` for
    `.governance/instructions.toml`, else None."""
    if path == OVERLAY:
        return "overlay"
    head, parts = [s for s in str(prefix).split("/") if s not in ("", ".")], str(path).split("/")
    return "kit" if parts[-1] == MANIFEST and len(parts) == len(head) + 2 and parts[:len(head)] == head else None


def parse_unit_rows(text, path, origin=None) -> tuple[list, list]:
    """S2's text entry, the one parser of a manifest: `(units, faults)` of one manifest's text, a `Unit` per
    readable `[[unit]]` table in row order and a `UnitRowError` per row it cannot read, naming the file and
    the row's index or tag. Field rules beyond a field's TOML type are the schema check's."""
    heads, n, faults = [], 1, []
    for chunk in re.split(r"(?m)^(?=\[)", text):
        if chunk.startswith(UNIT_HEADER):
            heads.append((n, chunk))
        n += chunk.count("\n")

    def add_fault(i, tag, why):
        name = f" ({tag})" if isinstance(tag, str) and tag else ""
        at = f" at line {heads[i - 1][0]}" if 0 < i <= len(heads) else ""
        faults.append(UnitRowError(f"{path}: unit row {i}{name}{at} · {why}"))

    try:
        rows = tomllib.loads(text).get("unit")
    except tomllib.TOMLDecodeError as exc:
        for i in range(1, max(len(heads), 1) + 1):
            add_fault(i, None, f"the manifest is no TOML: {exc}")
        return [], faults
    rows = [] if rows is None else rows
    if not isinstance(rows, list):
        add_fault(1, None, "`unit` is no array of [[unit]] tables")
        return [], faults
    units = []
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            add_fault(i, None, "the row is no table")
            continue
        tag = row.get("tag")
        if len(rows) != len(heads):
            add_fault(i, tag, "the row sits under no [[unit]] header")
            continue
        bad, vals = [], {}
        for key in UNIT_STRINGS:
            vals[key] = row.get(key)
            if vals[key] is not None and not isinstance(vals[key], str):
                bad.append(f"`{key}` is no string")
        for key in UNIT_LISTS:
            v = row.get(key, [])
            vals[key] = tuple(v) if isinstance(v, list) else ()
            if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
                bad.append(f"`{key}` is no list of strings")
        level = row.get("level")
        if level is not None:
            try:
                level = parse_level(level)
            except LevelError as exc:
                bad.append(f"`level` · {exc}")
        enforced = row.get("enforced-by", [])
        if isinstance(enforced, list) and all(isinstance(x, str) for x in enforced):
            enforced = tuple(enforced)
        elif not (isinstance(enforced, str) and enforced.startswith(ENFORCED_NONE)
                  and enforced[len(ENFORCED_NONE):].strip()):
            bad.append("`enforced-by` is no list of descriptions and no `none — <why>`")
        klass = row.get("class", "fixed")
        if not isinstance(klass, str):
            bad.append("`class` is no string")
        fixed_by = row.get("fixed-by")
        if fixed_by is not None and not (isinstance(fixed_by, list) and all(isinstance(x, str) for x in fixed_by)):
            bad.append("`fixed-by` is no list of strings")
        if bad:
            add_fault(i, tag, "; ".join(bad))
            continue
        line, body = heads[i - 1]
        units.append(Unit(tag=vals["tag"], level=level, type=vals["type"], scope=vals["scope"],
                          trigger=vals["trigger"], budget=vals["budget"], text=vals["text"],
                          source=vals["source"], origin=origin, owner=vals["owner"], usage=vals["usage"],
                          help=vals["help"], required_by=vals["required-by"], enforced_by=enforced,
                          klass=klass, edges=vals["edges"], path=path, index=i, line=line, body=body,
                          fixed_by=None if fixed_by is None else tuple(fixed_by)))
    return units, faults


def read_unit_rows(root) -> tuple[list, list]:
    """`(units, faults)` of every `kit` manifest git tracks under `root`, in path then row order, each
    `origin` its kit's descriptor `id`; `read_units` raises what this returns."""
    root, prefix = pathlib.Path(root), derive_kit_prefix()
    paths = sorted(p for p in run_git(root, "ls-files", "-z", "--", f"*{MANIFEST}").split("\0")
                   if p and derive_manifest_kind(p, prefix) == "kit")
    units, faults = [], []
    for rel in paths:
        try:
            kit = tomllib.loads((root / rel).parent.joinpath("kit.toml").read_text(encoding="utf-8")).get("id")
        except (OSError, tomllib.TOMLDecodeError):
            kit = None
        try:
            text = (root / rel).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            faults.append(UnitRowError(f"{rel}: the manifest is unreadable: {exc}"))
            continue
        got, bad = parse_unit_rows(text, rel, kit if isinstance(kit, str) else None)
        units += got
        faults += bad
    return units, faults


def read_units(root) -> list:
    """S2's tree entry: `read_unit_rows`' Units. Raises one UnitRowError naming every fault."""
    units, faults = read_unit_rows(root)
    if faults:
        raise UnitRowError("\n".join(str(f) for f in faults))
    return units


def remove_unit_row(root, unit) -> None:
    """`unit`'s row taken out of its manifest under `root`, matched in the file's own bytes, and staged: the
    row is re-parsed from those bytes, so its body holds the file's line endings, whatever `read_units`'
    universal newlines held (PLAY-dOrderedCharter-76 S4). Raises ValueError naming the tag and the manifest
    where the bytes hold no such row."""
    path = pathlib.Path(root) / unit.path
    text = path.read_bytes().decode("utf-8")
    held = [u for u in parse_unit_rows(text, unit.path)[0] if u.index == unit.index and u.tag == unit.tag]
    if not held:
        raise ValueError(f"{unit.path} holds no row {unit.tag} in its bytes")
    path.write_bytes(text.replace(held[0].body, "", 1).encode("utf-8"))
    run_git(root, "add", "--", unit.path)


def read_change_fields(text) -> dict:
    """A change record's `- **<Field>:** <value>` bullets, a field given twice its first: the playbook side's read
    of the fields `build_records.py read` prints."""
    fields = {}
    for line in text.splitlines():
        m = CHANGE_FIELD_RE.match(line)
        if m:
            fields.setdefault(m.group(1), m.group(2).strip())
    return fields


def derive_retired_rows(text) -> list:
    """The `retired` row of a change record whose `Action` ends a tag: the record's `Unit`, at its `Unit` line, its
    text the `Successor` line with its bullet cut, where `show` reads the redirect back. A malformed record's
    fault is the status read's to red."""
    fields = read_change_fields(text)
    if fields.get("Action") not in ENDING_ACTIONS or not fields.get("Unit"):
        return []
    n = next(i for i, ln in enumerate(text.splitlines(), 1) if ln.startswith("- **Unit:**"))
    return [(fields["Unit"], "retired", n, n, f"**Successor:** {fields.get('Successor', 'none')}")]


def extract_unit(ctx, path, text=None):
    """The `unit` namespace: each readable row's `tag` of every kit manifest, and each `scope` value as a
    `selector` row; the overlay's rows are the `repo` namespace's. `text` is a blob at any revision, read
    through `parse_unit_rows`; a row's fault is the schema and edge checks' to red, never the index's. A
    change record under the memory root gives its `retired` row, `derive_retired_rows`."""
    record = str(path).startswith(ctx.get("memory_root", "memory") + "/") and CHANGE_RECORD_RE.search(path)
    if text is None:
        return "" if record or derive_manifest_kind(path, derive_kit_prefix()) == "kit" else None
    if record:
        return derive_retired_rows(text)
    lines, rows = text.splitlines(), []
    for u in parse_unit_rows(text, path)[0]:
        span = lines[u.line - 1:u.line - 1 + u.body.count("\n") + 1]
        for val, kind in [(u.tag, "tag")] * bool(u.tag) + [(v, "selector") for v in u.scope if v]:
            n = u.line + next((i for i, ln in enumerate(span) if f'"{val}"' in ln), 0)
            rows.append((val, kind, n, n, lines[n - 1] if lines else ""))
    return rows


def extract_repo(ctx, path, text=None):
    """The `repo` namespace: the units of `.governance/instructions.toml`, the repository's own (S14)."""
    if text is None:
        return "" if derive_manifest_kind(path, derive_kit_prefix()) == "overlay" else None
    return extract_unit(ctx, path, text)


def derive_unit_selection(units, selector) -> list:
    """S4: the units a document holds, those whose `scope` holds `selector` or `reader.every`, ordered by
    level, then manifest path, then row order."""
    wanted = {selector, EVERY}
    return sorted((u for u in units if wanted & set(u.scope)),
                  key=lambda u: (len(LEVELS) if u.level is None else u.level, u.path, u.index))


def render_unit(unit, policy_reader, root=None) -> str:
    """S4: the line a unit loads as: its `text` when typed; a `policy:<key>` source's value lines through
    `policy_reader(key)`, one member per line; a `cmd:<command>` source's one line of output, never typed
    text, the command one of REGISTERED_COMMANDS run in `root` with the caller's git variables aside. A
    refused read refuses the render, a UnitRowError naming the unit, the key and the reader's line."""
    from policy_value import PolicyRefused
    if unit.type not in (POLICY_VALUE, FACT):
        return unit.text or ""
    kind, _, arg = (unit.source or "").partition(":")
    where = f"{unit.path}: unit {unit.tag}"
    if kind == "policy":
        try:
            return "\n".join(policy_reader(arg)[0])
        except PolicyRefused as exc:
            raise UnitRowError(f"{where} · the render is refused: policy {exc.key}: {exc.line}") from None
    if kind == "cmd":
        if arg not in REGISTERED_COMMANDS:
            raise UnitRowError(f"{where} · the render is refused: `{arg}` is no registered command, one of "
                               f"{REGISTERED_COMMANDS}")
        load_memory_tree_path()
        from tree_lib import GIT_ENV_LEAKS
        try:
            done = subprocess.run(shlex.split(arg), capture_output=True, text=True, encoding="utf-8", errors="replace",
                                  stdin=subprocess.DEVNULL, cwd=root, timeout=CMD_TIMEOUT_S,
                                  env={k: v for k, v in os.environ.items() if k not in GIT_ENV_LEAKS})
        except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
            raise UnitRowError(f"{where} · the render is refused: `{arg}` did not run: {exc}") from None
        if done.returncode:
            raise UnitRowError(f"{where} · the render is refused: `{arg}` exited {done.returncode}")
        out = done.stdout.strip()
        if "\n" in out:
            raise UnitRowError(f"{where} · the render is refused: `{arg}` printed more than one line")
        return out
    # ponytail: no probe registry exists, so a `probe:<name>` source refuses; its runner lands with the registry
    raise UnitRowError(f"{where} · the render is refused: source {unit.source!r} names no policy key and "
                       f"no command")


def render_units(units, policy_reader, root=None) -> str:
    """S4: the units' rendered lines joined, one line per unit."""
    return "\n".join(render_unit(u, policy_reader, root) for u in units)


def read_practice_catalogue(path) -> dict:
    """S3: the catalogue at `path`, as TOML reads it: `foundation`, its default tags, and `practice`, its rows
    in render order. Raises one UnitRowError naming each row refused: a tag outside `practice.<seg>`, a tag
    twice, an empty `line`, no reach, a reach key outside the `seg` shape, a `foundation` entry naming no row.
    A line's length is the render's to grade."""
    import tag_index
    try:
        table = tomllib.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:     # ValueError: a TOML or a UTF-8 fault
        raise UnitRowError(f"{path}: the practice catalogue is unreadable: {exc}") from None
    rows, foundation = table.get("practice"), table.get("foundation", [])
    if not rows or not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        raise UnitRowError(f"{path}: the practice catalogue holds no [[practice]] row")
    faults, seen = [], set()
    for i, row in enumerate(rows, 1):
        tag = str(row.get("tag"))
        where = f"{path}: practice row {i} ({tag})"
        name = tag.partition("practice.")[2]
        if not tag.startswith("practice.") or not tag_index.SEG_RE.fullmatch(name):
            faults.append(f"{where} · its tag is outside practice.<name>, a name of [a-z0-9][a-z0-9-]*")
        if tag in seen:
            faults.append(f"{where} · its tag is held by an earlier row")
        seen.add(tag)
        if not str(row.get("line") or "").strip():
            faults.append(f"{where} · its `line` is empty")
        reach = row.get("reach")
        if not reach or not isinstance(reach, dict):
            faults.append(f"{where} · it carries no reach.<step> key")
            continue
        faults += [f"{where} · reach key `{step}` is outside [a-z0-9][a-z0-9-]*" for step in reach
                   if not tag_index.SEG_RE.fullmatch(step)]
    # PLAY-dOrderedCharter-30 S2: `rules`, each read as the tag `<tag>.<rule>`, and `replaces`, the retired
    # tags a row succeeds; an absent field is none.
    replaced = {}
    for i, row in enumerate(rows, 1):
        where = f"{path}: practice row {i} ({row.get('tag')})"
        for field in ("rules", "replaces"):
            if not isinstance(row.get(field, []), list):
                faults.append(f"{where} · `{field}` is no list")
                row[field] = []
        names = [str(r) for r in row.get("rules", [])]
        faults += [f"{where} · rule `{r}` is outside [a-z0-9][a-z0-9-]*" for r in names
                   if not tag_index.SEG_RE.fullmatch(r)]
        faults += [f"{where} · rule `{r}` is named twice" for r in sorted(set(names)) if names.count(r) > 1]
        for old in map(str, row.get("replaces", [])):
            if not old.startswith("practice.") or not tag_index.SEG_RE.fullmatch(old.partition("practice.")[2]):
                faults.append(f"{where} · replaces `{old}`, which is no practice.<name> tag")
            elif old in seen:
                faults.append(f"{where} · replaces `{old}`, which a row holds")
            elif old in replaced:
                faults.append(f"{where} · replaces `{old}`, which {replaced[old]} replaces too")
            else:
                replaced[old] = f"practice row {i} ({row.get('tag')})"
    faults += [f"{path}: `foundation` names {tag}, which no row holds" for tag in foundation if tag not in seen]
    if faults:
        raise UnitRowError("\n".join(faults))
    return {"foundation": foundation, "practice": rows}


def derive_successors(rows) -> dict:
    """PLAY-dOrderedCharter-30 F5: {retired practice tag: the tag of the row whose `replaces` names it}."""
    return {old: r.get("tag") for r in rows for old in (r.get("replaces") or ()) if isinstance(old, str)}


def resolve_active_practices(catalogue, value) -> list:
    """S4: the active rows in catalogue order, `value` the set `charter.practices` holds or None for the
    `foundation` set. An empty set and a tag in no row raise UnitRowError naming it, and its successor where
    a row replaces it."""
    rows = catalogue["practice"]
    if value is None:
        value = catalogue["foundation"]
    elif not value:
        raise UnitRowError("charter.practices is the empty set: name a practice, or leave the key unset")
    unknown = sorted(set(value) - {r["tag"] for r in rows})
    if unknown:
        successors = derive_successors(rows)
        raise UnitRowError(f"charter.practices names {', '.join(unknown)}, which no practice row holds"
                           + "".join(f"; {t} is replaced by {successors[t]}" for t in unknown if t in successors))
    return [r for r in rows if r["tag"] in value]


def read_active_practices(catalogue, root, notes) -> list:
    """The active rows at `root`: `charter.practices` read through the policy reader, a set value resolved
    through the pack table, then `resolve_active_practices`. A derived default, or no policy kit, takes the
    `foundation` set and appends why to `notes`; any other refused read, and a set that does not resolve,
    raise UnitRowError naming the key. The charter render and the load set's reach units both read it."""
    from policy_value import PolicyRefused, read_policy_value
    from render_playbook import POLICY_DERIVED_LINE
    value = None
    try:
        lines, _explain = read_policy_value("charter.practices", root)
    except PolicyRefused as exc:
        if POLICY_DERIVED_LINE in exc.line:
            notes.append("charter.practices — the foundation set: a derived default the policy reader "
                         "leaves to the practice catalogue")
        elif exc.line.startswith("no policy kit found"):
            notes.append("charter.practices — the foundation set: no policy kit in this install, so no "
                         "set can be read")
        else:
            raise UnitRowError(f"charter.practices: {exc.line}") from None
    else:
        try:
            from instructions_edit import resolve_practices  # loads the memory-tree kit, so only a set value does
        except (LookupError, ImportError) as exc:
            raise UnitRowError(f"charter.practices holds a set, and resolving it needs the memory-tree kit, "
                               f"which this install lacks: {exc}") from None
        try:
            value = resolve_practices(lines)
        except ValueError as exc:     # its UnitRowError and the git read's LevelError
            raise UnitRowError(f"charter.practices: {exc}") from None
    return resolve_active_practices(catalogue, value)


#: The charter's practices region, as the roles kit's library spells it; a kit imports no sibling kit.
PRACTICES_OPEN, PRACTICES_CLOSE = "<!-- gov:practices -->", "<!-- /gov:practices -->"
#: The region's own lines besides the practice lines: the one-line fence the template wraps them in.
PRACTICES_FENCE = ("", "<!-- one-line -->", "<!-- /one-line -->")


def check_charter_practices(catalogue, text) -> list:
    """PLAY-dOrderedCharter-21 S4: each line of the practices region of a rendered charter `text` that is
    not one `- [<name>] <line>` a catalogue row spells, its tokens taken as any value, or that repeats a
    practice; a region that is absent or unclosed is one fault. A row the region lacks is no fault."""
    lines = text.replace("\r\n", "\n").split("\n")
    try:   # the factory's pair, whose open line numbers the faults below (TOOL-dLinkedLibrary-43 S3)
        start, close = scan_pair(lines, PRACTICES_OPEN, PRACTICES_CLOSE)
    except RegionError as e:
        return [f"the charter carries no {PRACTICES_OPEN} region closed by {PRACTICES_CLOSE}: rule {e.rule}, {e}"]
    start += 1
    region = lines[start:close]
    spelt = {}
    for row in catalogue["practice"]:
        name = row["tag"].split(".", 1)[1]
        pattern = re.escape(f"- [{name}] {row['line']}")
        spelt[name] = re.compile(re.sub(r"\\\{\\\{[A-Z_]+\\\}\\\}", ".+?", pattern))
    faults, seen = [], set()
    for n, line in enumerate(region, start + 1):
        if line in PRACTICES_FENCE:
            continue
        name = line[3:].partition("]")[0] if line.startswith("- [") else None
        if name not in spelt or not spelt[name].fullmatch(line):
            faults.append(f"line {n} is no practice's one line: {line}")
        elif name in seen:
            faults.append(f"line {n} repeats the practice {name}: {line}")
        seen.add(name)
    return faults


def run_practices(args) -> tuple[list, int]:
    """The `practices` verbs: `--list`, `--check [<path>]`, `--check-charter <path>` and `--active [<tags>]`,
    a comma-joined value, an empty one the empty set."""
    shipped = KIT_DIR / "practices.toml"
    if args == ["--list"]:
        return [r["tag"] for r in read_practice_catalogue(shipped)["practice"]], 0
    if args[:1] == ["--check"] and len(args) <= 2:
        path = args[1] if len(args) == 2 else shipped
        rows = read_practice_catalogue(path)["practice"]
        return [f"{SAY}: practices · {path} · {len(rows)} row(s) · green"], 0
    if args[:1] == ["--check-charter"] and len(args) == 2:
        text = pathlib.Path(args[1]).read_text(encoding="utf-8")
        faults = check_charter_practices(read_practice_catalogue(shipped), text)
        if faults:
            return [f"{SAY}: red · practices · {args[1]} · {f}" for f in faults], 1
        return [f"{SAY}: practices · {args[1]} · one line per practice · green"], 0
    if args[:1] == ["--active"] and len(args) <= 2:
        value = [t for t in args[1].split(",") if t] if len(args) == 2 else None
        return [r["tag"] for r in resolve_active_practices(read_practice_catalogue(shipped), value)], 0
    return [__doc__.split("\n\n")[1]], 2


def run_ladder_terms(root=".") -> tuple[list, int]:
    """S4: every tracked LADDER_SOURCES line naming a ladder place as a priority or a rank, red."""
    from tag_index import resolve_prefix_token
    specs = [resolve_prefix_token(s, derive_kit_prefix()) for s in LADDER_SOURCES]
    paths = [p for p in run_git(root, "ls-files", "-z", "--", *specs).split("\0") if p]
    if not paths:
        return [f"{SAY}: red · ladder-terms · LADDER_SOURCES matches no tracked file"], 1
    reds = []
    for rel in paths:
        text = (pathlib.Path(root) / rel).read_text(encoding="utf-8", errors="replace")
        for n, line in enumerate(text.splitlines(), 1):
            for m in LADDER_TERM.finditer(line):
                reds.append(f"{SAY}: red · {rel} line {n} · '{m.group(0)}' names a ladder place by "
                            f"{m.group(1).lower()} · remedy: name it 'level'")
    tail = f"{SAY}: ladder-terms · {len(paths)} source(s) · {len(reds)} red"
    return reds + [tail], 1 if reds else 0


def check_level_tags(text) -> list:
    """S3: `extract_level` over a module's text names `level.<name>` for each of LEVELS, in order, each a tag."""
    import tag_index
    rows = tag_index.extract_level({}, "instruction_units.py", text)
    tags = [r[0] for r in rows]
    want = [f"level.{name}" for name in LEVELS]
    reds = [f"tag {t} breaks the tag shape" for t in tags
            if not tag_index.TAG_RE.fullmatch(t) or not all(tag_index.SEG_RE.fullmatch(s) for s in t.split("."))]
    if tags != want:
        reds.append(f"extract_level names {tags}, not {want}")
    return reds


RESOLVERS = {}


def load_resolver(root=None):
    """Unit 19's resolver over `root`, the repository holding this module by default: a tag to its
    definition rows, each `{tag, path, line, end_line, kind, text}`. One index view per root."""
    import tag_index as ti
    root = pathlib.Path(root or run_git(KIT_DIR, "rev-parse", "--show-toplevel").strip())
    if root not in RESOLVERS:
        ctx = ti.derive_context(root, KIT_DIR / "namespaces.toml")
        con = ti.load_index(root)
        ti.load_view(con, root, ctx)
        aliases = ti.read_aliases(KIT_DIR / "aliases.toml")
        RESOLVERS[root] = lambda tag: ti.resolve_address(con, tag, "leaf", aliases)
    return RESOLVERS[root]


def check_pointer_target(text, resolve) -> tuple[str, str] | None:
    """A pointer's target, its first code span: a tag resolving to a unit or a slice, or a command.
    `(rule, remedy)` when it is neither, a whole document included; None when it holds."""
    import tag_index
    spans = SPAN.findall(text)
    if not spans:
        return "names no target", "name a unit or slice tag, or a command, in a code span"
    target = spans[0]
    if tag_index.SPAN_RE.fullmatch(target) and "." in target:
        rows = (resolve or load_resolver())(target)
        if not rows:
            return f"`{target}` resolves to no unit or slice", "point at a tag the resolver resolves"
        if all(r["kind"] == "doc" for r in rows):
            return f"`{target}` is a whole document", "point at the unit or the section that answers"
        return None
    if re.search(r"\s", target):
        return None
    return (f"`{target}` is no tag and no command",
            "point at a unit or slice tag, or a command; a file is a whole document")


def check_statement(row, resolve=None) -> list[str]:
    """S2: one unit row, in unit 9's field names, graded against its `type`. Each red names the tag, the
    rule and the remedy. `resolve`, a tag to its rows, is the repository's own resolver when omitted."""
    tag = row.get("tag") or "<no tag>"
    kind, text = row.get("type"), (row.get("text") or "").strip()
    found = []

    def add_red(rule, remedy):
        found.append(f"{SAY}: red · {tag} · {rule} · remedy: {remedy}")

    if kind not in STATEMENT_TYPES:
        add_red(f"type {kind!r} is no statement type", f"type it one of {', '.join(STATEMENT_TYPES)}")
        return found
    if kind in (POLICY_VALUE, FACT):
        source = row.get("source") or ""
        if text:
            add_red(f"a {kind} carries typed text {text!r}", "drop the text: its value comes from its source")
        if kind == POLICY_VALUE and not re.fullmatch(r"policy:\S+", source):
            add_red(f"a {kind} carries source {source!r}", "source it as policy:<key>")
        if kind == FACT and not source:
            add_red(f"a {kind} carries no source", "source it from a policy, probe or command, or delete it")
        if kind == FACT and source.startswith("cmd:") and source[4:] not in REGISTERED_COMMANDS:
            add_red(f"source {source!r} names no registered command",
                    f"source it as cmd:<one of {REGISTERED_COMMANDS}>, or from a policy")
        return found
    if not text:
        add_red(f"a {kind} carries no text", f"type the {kind}'s one line")
    elif kind == DIRECTIVE:
        if not re.match(rf"(?:{'|'.join(MODALS)})\b", text):
            add_red("a directive opens with no modal", f"open it with one of {', '.join(MODALS)}")
        if not row.get("trigger"):
            add_red("a directive carries no trigger", "state its condition in `trigger`")
    elif kind == CONSTRAINT:
        if not VALUE_RE.search(text):
            add_red("a constraint carries no value", "state the value it bounds")
        if not row.get("enforced-by"):
            add_red("a constraint names no enforcer", "name what refuses a bypass in `enforced-by`")
    elif kind == DEFINITION:
        if not DEFINITION_RE.match(text):
            add_red("a definition holds no `<term> — <meaning>`", "write the term, an em dash, and its meaning")
    elif kind == POINTER:
        if text.split(" ", 1)[0].rstrip(",") not in TRIGGERS:
            add_red("a pointer names no trigger", f"open it with one of {', '.join(TRIGGERS)}")
        fault = check_pointer_target(text, resolve)
        if fault:
            add_red(*fault)
    return found


def check_document(text, units=()) -> list[str]:
    """S3: a rendered document's lines graded for R-D's four shapes, outside code fences: a provenance
    paragraph or version marker, a numbered heading, a pointer to text never loaded, and a bold-key bullet
    under `Facts` no `units` entry (`<tag>@<hash8>`) attributes. Each red names the line, shape and remedy."""
    from tag_index import scan_unfenced
    from render_playbook import TEMPLATE_MARKER_RE
    found, para, section = [], [], None
    pins = {u.rsplit("@", 1)[-1] for u in units}

    def check_paragraph():
        if para and PROVENANCE.search(" ".join(ln for _n, ln in para)):
            found.append(f"{SAY}: red · lines {para[0][0]} to {para[-1][0]} · a provenance paragraph · "
                         f"remedy: render provenance lives in {LOCK}, never in loaded text")
        para.clear()

    last = 0
    for n, line in scan_unfenced(text):
        if not line.strip() or n != last + 1 or LIST_ITEM.match(line):
            check_paragraph()
        if line.strip():
            para.append((n, line))
        last = n
        if TEMPLATE_MARKER_RE.search(line):
            found.append(f"{SAY}: red · line {n} · a template version marker · remedy: the lock's `template` "
                         f"carries it")
        heading = HEADING.match(line)
        if heading:
            section = heading.group(1)
            if NUMBERED_HEADING.match(line):
                found.append(f"{SAY}: red · line {n} · the heading `{line.strip()}` names a number · "
                             f"remedy: name the heading, never number it")
        for phrase in UNLOADED:
            if phrase in line.lower():
                found.append(f"{SAY}: red · line {n} · `{phrase}` points at text never loaded · remedy: "
                             f"say the thing itself, or point at a tag")
        bullet = BOLD_KEY.match(line)
        if bullet and section == "Facts" and not (pins and derive_unit_pin(line.strip()) in pins):
            found.append(f"{SAY}: red · line {n} · the fact `**{bullet.group(1)}**` is typed · remedy: "
                         f"render it from a `fact` unit with a `source`")
    check_paragraph()
    return found


def load_memory_tree_path():
    """The memory-tree kit beside this one, put on `sys.path`, since a kit imports no sibling by name."""
    from policy_value import resolve_kit_dir
    mt = str(resolve_kit_dir("memory-tree", "design_lib.py", KIT_DIR))
    if mt not in sys.path:
        sys.path.append(mt)


def load_slug_patterns():
    """`CHANGE_RECORD_RE` and `HOLD_RE`, each slug the memory-tree kit's slug grammar's class
    (TOOL-dTotalRecall-5 S7), bound at first use; importing the grammar resolves no conf."""
    load_memory_tree_path()
    from id_grammar import SlugPattern  # noqa: PLC0415 — the kit beside this one, put on the path above
    return (SlugPattern(lambda g: r"(?:^|/)builds/[^/]+/build/\d{4}-\d{2}-\d{2}-build-[A-Za-z]+-(?:" + g.slug_class
                        + r")-\d+-change-\d+\.md$"),
            SlugPattern(lambda g: r"[A-Z]+-(?:" + g.slug_class + r")-\d+ F\d+"))


CHANGE_RECORD_RE, HOLD_RE = load_slug_patterns()


def derive_unit_pin(text) -> str:
    """Unit 24's `derive_pin_hash` of `text`, read from the memory-tree kit beside this one."""
    load_memory_tree_path()
    import design_lib
    return design_lib.derive_pin_hash(text)


def read_change_records(root) -> list:
    """Every tree read's change records, `build_records.read_changes`' mappings, the ones `derive_status`
    reads, oldest first. Raises one UnitRowError naming each malformed record."""
    load_memory_tree_path()
    import build_records
    records = build_records.read_changes(root)
    bad = [f"{r['path']}: {key} {why}" for r in records for key, why in r["malformed"]]
    if bad:
        raise UnitRowError("\n".join(bad))
    return records


def derive_status(tag, records) -> str:
    """`active`, or `retired:<successors>` from the last record naming `tag`, `retired:none` for a removal;
    each record a mapping of the change record's `Unit`, `Action` and `Successor`."""
    last = next((r for r in reversed(list(records)) if r.get("Unit") == tag), None)
    if last is None or last.get("Action") not in ENDING_ACTIONS:
        return ACTIVE
    heirs = [s.strip() for s in str(last.get("Successor") or "none").split(",") if s.strip()]
    return "retired:" + ",".join(heirs or ["none"])


@functools.lru_cache(maxsize=None)
def read_namespace_words() -> frozenset:
    """The words the registry beside this module registers."""
    import tag_index
    return frozenset(r["ns"] for r in tag_index.read_namespaces(KIT_DIR / "namespaces.toml"))


def check_tag_entry(value) -> str | None:
    """Why `value` is no tag of a registered namespace, or None when it is one."""
    import tag_index
    if not tag_index.TAG_RE.fullmatch(value):
        return "breaks the tag grammar"
    word = value.split(".", 1)[0]
    return None if word in read_namespace_words() else f"opens with `{word}`, which no namespace registers"


def check_declared_class(row) -> tuple[str, str] | None:
    """PLAY-dOrderedCharter-32 S5: `(why, remedy)` where a row declares a class other than `open`, the one
    value a row may type, since `fixed` is derived; None where it declares `open` or nothing."""
    if "class" not in row or row["class"] == "open":
        return None
    if row["class"] == "fixed":
        return "`fixed` is typed, and a fixed class is derived", "delete it: an undeclared class reads fixed"
    return f"{row['class']!r} is no class", f"declare `open` or nothing; the classes are {', '.join(UNIT_CLASSES)}"


def check_unit_row(unit, row, ns="unit") -> list[str]:
    """S1: one row's fields, `row` the table as TOML reads it; each red names the manifest, the tag and the
    field. A row with no `budget` is held to `line`, the smaller; `ns` is its manifest's namespace."""
    found = []

    def add_red(field, why, remedy):
        found.append(f"{SAY}: red · {unit.path} · {unit.tag or f'row {unit.index}'} · `{field}` {why} · remedy: {remedy}")

    for key in UNIT_REQUIRED:
        if row.get(key) is None:
            add_red(key, "is missing", f"give the row its `{key}`")
    for key in sorted(set(row) - UNIT_KEYS):
        add_red(key, "is no field of a unit row", "delete it: status derives from the change record, origin "
                                                  "from the kit" if key in DERIVED_UNIT_KEYS else "delete it")
    if unit.tag is not None:
        import tag_index
        if not unit.tag.startswith(f"{ns}.") or not tag_index.TAG_RE.fullmatch(unit.tag):
            add_red("tag", f"{unit.tag!r} is no tag of the `{ns}` namespace", f"spell it {ns}.<name>")
    if unit.type is not None and unit.type not in STATEMENT_TYPES:
        add_red("type", f"{unit.type!r} is no statement type", f"type it one of {', '.join(STATEMENT_TYPES)}")
    if unit.type == ADOPTER_RULE:
        owed = ADOPTER_RULE_LEVELS.get(unit.level, "-")
        held = " or ".join(str(n) for n in ADOPTER_RULE_LEVELS)
        if ns != "repo" or owed == "-":
            add_red("type", f"{unit.type!r} types a `repo` unit at level {held}; this is a `{ns}` unit at level "
                            f"{unit.level}",
                    f"type it one of {', '.join(t for t in STATEMENT_TYPES if t != ADOPTER_RULE)}")
        elif owed and unit.budget != owed:
            add_red("budget", f"an {unit.type} at level {unit.level} owes budget {owed!r}, not "
                              f"{unit.budget or 'line'!r}", f"give it budget = {owed!r}")
    if unit.budget is not None and unit.budget not in BUDGET_BYTES:
        add_red("budget", f"{unit.budget!r} is no budget class", f"use one of {', '.join(BUDGET_BYTES)}")
    limit = BUDGET_BYTES.get(unit.budget or "line")
    if limit is not None and len((unit.text or "").encode("utf-8")) > limit:
        add_red("text", f"is over its budget's {limit} bytes", "shorten it, or point at what holds the rest")
    if unit.type in TYPED_TYPES and not unit.text:
        add_red("text", f"a {unit.type} carries no text", f"type the {unit.type}'s line")
    if unit.type in (POLICY_VALUE, FACT) and not unit.source:
        add_red("source", f"a {unit.type} carries no source", "source it from a policy key or a command")
    fault = check_declared_class(row)
    if fault:
        add_red("class", *fault)
    for key, values in (("scope", unit.scope), ("required-by", unit.required_by)):
        for value in values:
            fault = check_tag_entry(value)
            if fault:
                add_red(key, f"entry {value!r} {fault}", "name a tag of a registered namespace")
    if isinstance(unit.enforced_by, tuple) and not all(d.strip() for d in unit.enforced_by):
        add_red("enforced-by", "holds an empty description", f"describe the enforcer, or write `{ENFORCED_NONE}<why>`")
    return found


def run_schema(root=".") -> tuple[list, int]:
    """S1 over every row `read_units` reads, `unarmed` with none; a row the reader cannot read reds as its
    fault names it."""
    root = pathlib.Path(root)
    units, faults = read_unit_rows(root)
    reds = [f"{SAY}: red · {f}" for f in faults]
    tables = {}
    for u in units:
        if u.path not in tables:
            tables[u.path] = tomllib.loads((root / u.path).read_text(encoding="utf-8"))["unit"]
        reds += check_unit_row(u, tables[u.path][u.index - 1])
    if not units and not reds:
        return [f"{SAY}: schema · unarmed: the tree holds no unit row (PLAY-dOrderedCharter-40 writes the first)"], 0
    return reds + [f"{SAY}: schema · {len(units)} row(s) · {len(reds)} red"], 1 if reds else 0


def check_one_fact(units, records) -> list[str]:
    """S2: two active units holding one key, and two active definitions of one term, each red."""
    held = {}
    for u in units:
        if derive_status(u.tag, records) != ACTIVE:
            continue
        if u.type in TYPED_TYPES and u.text:
            held.setdefault(("the fact", u.type, derive_unit_pin(u.text)), []).append(u)
        elif u.type in (POLICY_VALUE, FACT) and u.source:
            held.setdefault(("the fact", u.type, u.source), []).append(u)
        if u.type == DEFINITION and u.text:
            held.setdefault(("the term", DEFINITION, u.text.split(" — ", 1)[0].strip()), []).append(u)
    return [f"{SAY}: red · {what} {key!r} ({kind}) is held by {', '.join(f'{u.tag} in {u.path}' for u in us)} · "
            f"remedy: keep one unit and point at it"
            for (what, kind, key), us in held.items() if len(us) > 1]


def run_one_fact(root=".") -> tuple[list, int]:
    """S2 over the tree: every row `read_units` reads, statuses from `read_change_records`."""
    root = pathlib.Path(root)
    units, records = read_units(root), read_change_records(root)
    if not units:
        return [f"{SAY}: one-fact · unarmed: the tree holds no unit row"], 0
    reds = check_one_fact(units, records)
    return reds + [f"{SAY}: one-fact · {len(units)} row(s) · {len(reds)} red"], 1 if reds else 0


def derive_kit_file(root, name) -> pathlib.Path:
    """`name` of this kit in the tree under check, the tree's own table rather than this module's."""
    return pathlib.Path(root) / derive_kit_prefix() / KIT_DIR.name / name


def derive_instruction_tokens(root) -> dict:
    """The two tokens of `INSTRUCTION_PATHSPECS` and `renderers.toml`, read from the tree's conf."""
    from render_playbook import derive_memory_root, read_conf
    root = pathlib.Path(root)
    return {"charter": read_conf(root, ".memory-tree.conf", "CHARTER") or "AGENTS.md",
            "memory_root": derive_memory_root(root, {})}


def derive_instruction_files(root) -> list:
    """S4: the tracked files `INSTRUCTION_PATHSPECS` names, sorted."""
    tokens = derive_instruction_tokens(root)
    specs = [":(glob)" + p.format(**tokens) for p in INSTRUCTION_PATHSPECS]
    return sorted(p for p in run_git(root, "ls-files", "-z", "--", *specs).split("\0") if p)


def read_renderers(root) -> list[dict]:
    """`renderers.toml`'s `[[target]]` rows, `paths` with their tokens filled, `renderer`, and `region`, "" on a row
    whose renderer writes the whole file; raises UnitRowError on one it cannot read."""
    path = derive_kit_file(root, RENDERERS_TABLE)
    try:
        rows = tomllib.loads(path.read_text(encoding="utf-8")).get("target") or []
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise UnitRowError(f"{path.as_posix()} is unreadable: {exc}") from None
    tokens = derive_instruction_tokens(root)
    for i, row in enumerate(rows, 1):
        paths, renderer = row.get("paths"), row.get("renderer")
        if not isinstance(paths, list) or not paths or not isinstance(renderer, str):
            raise UnitRowError(f"{path.as_posix()}: target row {i} carries no `paths` list and `renderer`")
        if not isinstance(row.get("region", ""), str):
            raise UnitRowError(f"{path.as_posix()}: target row {i} carries a `region` that is no text")
    return [{"paths": [p.format(**tokens) for p in r["paths"]], "renderer": r["renderer"], "region": r.get("region", "")}
            for r in rows]


def check_path_match(path, pattern) -> bool:
    """A table glob against a tracked path, `*` holding within one segment as the pathspec's does, `**/` any
    number of whole segments, as `PurePosixPath.full_match` reads them. Translated here because `full_match`
    is 3.13's and the interpreter floor is older."""
    rx = (re.escape(pattern).replace(r"\*\*/", "(?:[^/]*/)*").replace(r"\*\*", ".*")
          .replace(r"\*", "[^/]*").replace(r"\?", "[^/]"))
    return re.fullmatch(rx, pathlib.PurePosixPath(path).as_posix()) is not None


def check_renderers(root) -> list[str]:
    """S4, both ways: each instruction file claimed by exactly one row, each row's path claiming a file, and
    each renderer one the table knows. An empty population is red, never green. A `writes` path of this kit's
    `kit.toml` `[[regenerate]]` rows that `INSTRUCTION_PATHSPECS` names and no `playbook:` row claims is red,
    so an instruction file's writer is never declared twice with no join (PLAY-dOrderedCharter-49 S64). A row carrying
    `region` claims no whole file and leaves both compares: the runbook scope grades its path, and only its renderer
    may carry the key, so no other row leaves a compare by it (DEPL-dShippedRelease-9 S2)."""
    say = "render-playbook: red · renderers"
    rows, files = read_renderers(root), derive_instruction_files(root)
    reds = [] if files else [f"{say} · INSTRUCTION_PATHSPECS matches no tracked file"]
    for row in rows:
        if row["renderer"] not in RENDERERS:
            reds.append(f"{say} · {row['renderer']!r} is no renderer · remedy: use one of {', '.join(RENDERERS)}")
        if bool(row["region"]) != (row["renderer"] == RUNBOOK_RENDERER):
            reds.append(f"{say} · a row of {row['renderer']} carries the region {row['region']!r} · remedy: `region` belongs "
                        f"to {RUNBOOK_RENDERER} alone, which owes one")
    rows = [r for r in rows if r["renderer"] != RUNBOOK_RENDERER]
    for row in rows:
        for pattern in row["paths"]:
            if not any(check_path_match(f, pattern) for f in files):
                reds.append(f"{say} · {pattern} claims no instruction file · remedy: drop the path from "
                            f"{RENDERERS_TABLE}")
    for path in files:
        owners = [r["renderer"] for r in rows if any(check_path_match(path, p) for p in r["paths"])]
        if not owners:
            reds.append(f"{say} · {path} has no renderer of record · remedy: claim it in {RENDERERS_TABLE}")
        elif len(owners) > 1:
            reds.append(f"{say} · {path} has {len(owners)} renderers of record, {', '.join(owners)} · remedy: leave "
                        f"it on one row of {RENDERERS_TABLE}")
    descriptor = derive_kit_file(root, "kit.toml")
    try:
        regen = tomllib.loads(descriptor.read_text(encoding="utf-8")).get("regenerate") or []
    except FileNotFoundError:
        regen = []
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise UnitRowError(f"{descriptor.as_posix()} is unreadable: {exc}") from None
    tokens = derive_instruction_tokens(root)
    specs = [p.format(**tokens) for p in INSTRUCTION_PATHSPECS]
    for path in [w for b in regen for w in b.get("writes") or ()]:
        if any(check_path_match(path, s) for s in specs) and not any(
                r["renderer"].startswith("playbook:") and any(check_path_match(path, p) for p in r["paths"])
                for r in rows):
            reds.append(f"{say} · {path} is written by kit.toml's [[regenerate]] and claimed by no playbook: row · "
                        f"remedy: claim it on a playbook: row of {RENDERERS_TABLE}, or drop it from the writes")
    return reds


def derive_legacy_path(root) -> pathlib.Path:
    """The legacy list's home, `instructions-legacy.txt` under the tree's `<MEMORY_ROOT>/project/`, outside
    this kit (TOOL-dWitnessedBar-18 §8 F7)."""
    return pathlib.Path(root) / derive_instruction_tokens(root)["memory_root"].strip("/") / "project" / LEGACY_LIST


def read_legacy(root) -> list:
    """`instructions-legacy.txt`'s paths, the `instructions-legacy` population's keys, read through
    `positional.read_list` and its `[[ledger]]` registration (TOOL-dWitnessedBar-18 S5); absent, none. A list
    the factory refuses raises the tag index's TagError, naming the population."""
    import positional
    return positional.read_list(root, derive_legacy_path(root)) or []


def run_legacy_list(root) -> tuple[list, int]:
    """`legacy --list`, the population's seed: each instruction file whose lock row lists no units, the
    population `check_legacy` grades, as its path then the count (TOOL-dWitnessedBar-18 S4)."""
    rendered = {r.get("path") for r in read_lock(root) if r.get("units")}
    return [f"{f}\t1" for f in sorted(set(derive_instruction_files(root)) - rendered)], 0


def check_legacy(root, value) -> list[str]:
    """S8 under `instructions.legacy`: an instruction file neither rendered from units nor listed is red under
    either value and a listed path no instruction file holds is stale; `shrink-only` reds a listed file now
    rendered from units as stale, and `refuse` reds every listed file. A legacy pair's row, its key holding
    `LEGACY_KEY`, is no instruction file: `refuse` reds it, and `check_legacy_pairs` grades it otherwise."""
    say = "render-playbook: red · legacy"
    listed, files = read_legacy(root), set(derive_instruction_files(root))
    rendered = {r.get("path") for r in read_lock(root) if r.get("units")}
    reds = [f"{say} · {f} is neither rendered from units nor on {LEGACY_LIST} · remedy: render it from units"
            for f in sorted(files - rendered - set(listed))]
    for path in listed:
        if LEGACY_KEY in path:
            if value == "refuse":
                reds.append(f"{say} · {path} is listed and instructions.legacy is refuse · remedy: rule each "
                            f"paragraph with `core.py adopt instructions --rule`")
        elif path not in files:
            reds.append(f"{say} · {path} is stale: it is no instruction file · remedy: drop it from {LEGACY_LIST}")
        elif value == "refuse":
            reds.append(f"{say} · {path} is listed and instructions.legacy is refuse · remedy: render it from units")
        elif path in rendered:
            reds.append(f"{say} · {path} is stale: its lock row lists units · remedy: drop it from {LEGACY_LIST}")
    return reds


def read_legacy_counts(root) -> dict:
    """`{key: count}` of the legacy list's rows, read after `read_legacy` has graded the list; absent, none."""
    if not read_legacy(root):
        return {}
    import positional
    LL, reg, _population = positional.read_list_registration(root, derive_legacy_path(root))
    rows, _bad = LL.read_ledger(root, reg)
    return {"\t".join(key): held[0] for key, held in rows.items()}


def derive_paragraphs(body) -> list[tuple[int, int, str]]:
    """`[(first line, end line, text)]` of `body`'s paragraphs: each a run of lines between blank lines, a
    fenced block kept whole, the indexes into `body.split("\\n")` and `text` its lines, CR stripped."""
    lines, out, start, fence = body.split("\n"), [], None, None
    for i, line in enumerate(lines + [""]):
        bare = line.rstrip("\r")
        if fence is None and not bare.strip():
            if start is not None:
                out.append((start, i, "\n".join(ln.rstrip("\r") for ln in lines[start:i])))
            start = None
            continue
        start = i if start is None else start
        lead = bare.lstrip()[:3]
        if lead in ("```", "~~~"):
            fence = None if fence == lead else (fence or lead)
    if start is not None:   # a fence never closed runs to the end
        out.append((start, len(lines), "\n".join(ln.rstrip("\r") for ln in lines[start:])))
    return out


# the memory-tree kit's pin normaliser, carried inline under the `pin_hash_py` parity row of
# `<prefix>/lib/resolve-python.test.sh`, since no kit imports a sibling (TOOL-dLinkedLibrary-52 S17)
# >>> pin_hash_py
def derive_pin_hash(text):
    """THE ONE PIN NORMALISER (PLAY-dOrderedCharter-24 S7): the first eight hex digits of the SHA-256 of
    the UTF-8 text with each whitespace run folded to one space and the ends stripped. Every pin calls it."""
    body = re.sub(r"\s+", " ", text).strip()
    return hashlib.sha256(body.encode("utf-8")).hexdigest()[:8]
# <<< pin_hash_py


def derive_paragraph_key(src, text) -> str:
    """`<src>#p<sha8>`, `derive_pin_hash` of `text`, so the key survives a re-wrap and two identical paragraphs
    share it; `derive_paragraph_keys` tells the two apart."""
    return f"{src}#p{derive_pin_hash(text)}"


def derive_paragraph_keys(src, texts, ruled) -> list[str]:
    """One key per paragraph of `texts`, in document order (TOOL-dLinkedLibrary-52 S16): the unruled
    occurrences of one `<src>#p<sha8>` take the ordinals no key of `ruled` holds, ascending, ordinal 1 spelled
    bare and any other `.<n>`, so a ruled key is never dealt again in either ruling order."""
    held, out = {}, []
    for key in ruled:
        m = re.fullmatch(r"(.+#p[0-9a-f]{8})(?:\.([0-9]+))?", key)
        if m:
            held.setdefault(m.group(1), set()).add(int(m.group(2) or 1))
    dealt = {}
    for text in texts:
        stem = derive_paragraph_key(src, text)
        n = dealt.get(stem, 0) + 1
        while n in held.get(stem, ()):
            n += 1
        dealt[stem] = n
        out.append(stem if n == 1 else f"{stem}.{n}")
    return out


def read_legacy_pairs(text) -> tuple[dict, list[str]]:
    """`({src: (open line, close line, body)}, reds)` of the charter `text`'s legacy pairs, the lines 0-based;
    a pair `scan_regions` refuses, a marker line `LEGACY_MARK_RE` does not read, a close naming another `src`
    or a `src` held twice is a red naming its line, and no pair is read."""
    from render_playbook import RegionError, scan_regions
    say = "render-playbook: red · legacy pair"
    try:
        spans = scan_regions(text, LEGACY_OPEN, LEGACY_CLOSE, labelled=True)
    except RegionError as e:
        return {}, [f"{say} · unparseable: {e} · remedy: repair the charter's gov:legacy markers"]
    lines, pairs, reds = text.split("\n"), {}, []
    for o, c in spans:
        opened, closed = (LEGACY_MARK_RE.fullmatch(lines[n].rstrip("\r")) for n in (o, c))
        if not opened or not closed or opened.group(1) != closed.group(1) or opened.group(1) in pairs:
            bad = o if not opened or opened.group(1) in pairs else c
            reds.append(f"{say} · unparseable: line {bad + 1}: {lines[bad].rstrip()!r} is no "
                        f"`{LEGACY_OPEN} src=<path> -->` pair of its own · remedy: repair the marker")
            continue
        pairs[opened.group(1)] = (o, c, "\n".join(lines[o + 1:c]))
    return ({} if reds else pairs), reds


def check_legacy_pairs(root) -> list[str]:
    """S5's join (TOOL-dLinkedLibrary-23): each legacy pair of the charter beside its row of the legacy list, a
    pair with no row, a row with no pair and a paragraph count unequal to the row's red, each naming the key;
    an unparseable pair red naming its line; and under `instructions.legacy = refuse` every pair red, so none
    lands unruled. A charter with no pair beside a list with no pair row reads nothing more, the policy
    included. A list the ledger factory refuses raises the tag index's TagError."""
    from policy_value import PolicyRefused, read_policy_value
    say = "render-playbook: red · legacy pair"
    charter = derive_instruction_tokens(root)["charter"]
    path = pathlib.Path(root) / charter
    text = path.read_bytes().decode("utf-8") if path.is_file() else ""
    rows = {k: n for k, n in read_legacy_counts(root).items() if LEGACY_KEY in k}
    if not rows and LEGACY_OPEN not in text:
        return []
    pairs, reds = read_legacy_pairs(text)
    if reds:   # an unparseable pair: which rows it holds is a guess, so the join stops at the line
        return reds
    try:
        value = read_policy_value("instructions.legacy", root)[0][0]
    except PolicyRefused as e:
        return [f"{say} · instructions.legacy · {e.line} · remedy: repair the committed policy file"]
    for src, (_o, _c, body) in pairs.items():
        key, n = f"{charter}{LEGACY_KEY}{src}", len(derive_paragraphs(body))
        if key not in rows:
            reds.append(f"{say} · {key} has no row on {LEGACY_LIST} · remedy: re-run `core.py adopt instructions`, "
                        f"which writes it")
        elif rows[key] != n:
            reds.append(f"{say} · {key} holds {n} paragraph(s) and its row counts {rows[key]} · remedy: rule a "
                        f"paragraph through `core.py adopt instructions --rule`, never edit the block")
        if value == "refuse":
            reds.append(f"{say} · {key} holds {n} unruled paragraph(s) and instructions.legacy is refuse · "
                        f"remedy: rule each with `core.py adopt instructions --rule`")
    held = {f"{charter}{LEGACY_KEY}{src}" for src in pairs}
    reds += [f"{say} · {key} is a row with no pair in {charter} · remedy: drop the row" for key in sorted(rows)
             if key not in held]
    return reds


def read_lock(root=".") -> list[dict]:
    """S4's one reader: the lock's `[[target]]` rows, `[]` for an absent lock. Raises LockError on a lock
    that does not parse and on a `target` entry that is no table, naming the entry."""
    path = pathlib.Path(root) / LOCK
    if not path.is_file():
        return []
    try:
        rows = tomllib.loads(path.read_text(encoding="utf-8")).get("target") or []
    except tomllib.TOMLDecodeError as exc:
        raise LockError(f"{LOCK} does not parse: {exc}") from None
    if not isinstance(rows, list):
        raise LockError(f"{LOCK}: `target` is {rows!r}, no array of [[target]] tables")
    for i, r in enumerate(rows, 1):
        if not isinstance(r, dict):
            raise LockError(f"{LOCK}: target entry {i}, {r!r}, is no table")
    return rows


def write_lock_row(root, path, renderer, template, units=()) -> dict:
    """S4's one writer: `path`'s row, `blob` the git blob id of the bytes on disk and `units` each
    `(tag, text)` pinned `<tag>@<hash8>`, written beside the other rows, sorted by path, the lock whole."""
    row = {"path": path, "blob": run_git(root, "hash-object", "--", path).strip(),
           "units": [f"{tag}@{derive_unit_pin(text)}" for tag, text in units],
           "renderer": renderer, "template": template}
    rows = sorted([r for r in read_lock(root) if r.get("path") != path] + [row], key=lambda r: r["path"])
    out = ["# instructions.lock — render provenance, one row per rendered target. Written by the renderer\n"
           "# through instruction_units.write_lock_row; never by hand.\n"]
    for r in rows:
        out.append("\n[[target]]\n" + "".join(
            f"{k} = {json.dumps(r.get(k), ensure_ascii=False)}\n" for k in LOCK_FIELDS))
    lock = pathlib.Path(root) / LOCK
    lock.parent.mkdir(parents=True, exist_ok=True)
    lock.write_text("".join(out), encoding="utf-8", newline="\n")
    return row


def check_lock(root=".") -> tuple[list, int]:
    """S6: red a lock that is absent or empty, a row breaking S4's fields, a path git does not track, a
    `blob` differing from the working tree's bytes, and a rendered charter carrying a version marker."""
    from render_playbook import TEMPLATE_MARKER_RE
    root = pathlib.Path(root)
    rows = read_lock(root)
    if not rows:
        return [f"{SAY}: red · {LOCK} holds no row · remedy: render the charter, which writes it"], 1
    tracked = set(run_git(root, "ls-files", "-z").split("\0"))
    found = []
    for r in rows:
        path = r.get("path")
        bad = [k for k in LOCK_FIELDS if k not in r] + [k for k in r if k not in LOCK_FIELDS]
        bad += [k for k in ("blob", "renderer", "template") if not isinstance(r.get(k), str)
                or (r[k] or k != "template") and not LOCK_SHAPES[k].fullmatch(r[k])]
        units = r.get("units")
        if not isinstance(units, list) or not all(isinstance(u, str) and LOCK_SHAPES["unit"].fullmatch(u)
                                                  for u in units):
            bad.append("units")
        if not isinstance(path, str) or bad:
            found.append(f"{SAY}: red · {path!r} · the row breaks {', '.join(sorted(set(bad))) or 'path'} · "
                         f"remedy: re-render; the renderer writes the lock")
            continue
        if path not in tracked:
            found.append(f"{SAY}: red · {path} · the target is not tracked · remedy: commit it or drop its row")
            continue
        if run_git(root, "hash-object", "--", path).strip() != r["blob"]:
            found.append(f"{SAY}: red · {path} · differs from the bytes the renderer wrote · remedy: "
                         f"re-render, after a merge outside the lander too, since the lock merges ours; "
                         f"never edit the rendered text")
        if r["template"] and TEMPLATE_MARKER_RE.search((root / path).read_text(encoding="utf-8")):
            found.append(f"{SAY}: red · {path} · the rendered charter carries a version marker · remedy: "
                         f"the lock's `template` carries it; re-render")
    return found + [f"{SAY}: lock · {len(rows)} row(s) · {len(found)} red"], 1 if found else 0


def run_grammar(root=".", doc=None) -> tuple[list, int]:
    """S7: `--doc` grades one document through S3; bare, every unit row `read_units` returns through
    `check_statement`, `unarmed` with none, the lock's rows whose `units` is non-empty through S3, and
    the lock through S6."""
    root = pathlib.Path(root)
    if doc is not None:
        found = check_document((root / doc).read_text(encoding="utf-8"))
        return found + [f"{SAY}: grammar · {doc} · {len(found)} red"], 1 if found else 0
    try:
        units, reds = read_units(root), []
    except UnitRowError as exc:
        units, reds = [], [f"{SAY}: red · {ln}" for ln in str(exc).splitlines()]
    for u in units:
        reds += check_statement({"tag": u.tag, "type": u.type, "text": u.text, "source": u.source,
                                 "trigger": u.trigger, "enforced-by": u.enforced_by},
                                lambda tag: load_resolver(root)(tag))
    if not units and not reds:
        lines = [f"{SAY}: grammar · units · unarmed: the tree holds no unit row (PLAY-dOrderedCharter-40 "
                 f"writes the first)"]
    else:
        lines = [f"{SAY}: grammar · units · {len(units)} row(s) · {len(reds)} red"] + reds
    found = []
    graded = [r for r in read_lock(root) if r.get("units")]
    for r in graded:
        found += check_document((root / r["path"]).read_text(encoding="utf-8"), r["units"])
    lines += found + [f"{SAY}: grammar · {len(graded)} unit-rendered document(s) · {len(found)} red"]
    lock_lines, rc = check_lock(root)
    return lines + lock_lines, 1 if reds or found or rc else 0


#: PLAY-dOrderedCharter-3: the document registry, its row fields, and the hold's one shape `<unit id> F<n>`
DOCUMENTS = "documents.toml"
DOCUMENT_REQUIRED = ("tag", "path", "level", "direction", "source")
#: PLAY-dOrderedCharter-8 S9: `untracked`, a boolean, absent read as false, marks a per-worktree file no clone tracks
DOCUMENT_FLAGS = ("untracked",)
DOCUMENT_KEYS = frozenset((*DOCUMENT_REQUIRED, "h1", "hold", *DOCUMENT_FLAGS))
# HOLD_RE is bound above, with CHANGE_RECORD_RE, by load_slug_patterns (TOOL-dTotalRecall-5 S7)
PROTOCOLS_HEAD = "## Protocols"


class DocumentRefused(ValueError):
    """A registry, a population or a held row's cap the envelope gate cannot read: exit 2, never a verdict."""


def read_document_registry(root) -> list[dict]:
    """S1: the registry's `[[document]]` rows, each with `resolved`, its path with `{prefix}` and `{memory_root}`
    filled. Raises DocumentRefused on an absent or unparsable registry, no row, or a row off its shape: a
    field missing, unknown or mistyped, a level off the ladder, a direction holding `]`, a path with two `*`
    segments, a `hold` off `HOLD_RE`, a `hold` on a row whose path holds a `*`, or an `untracked` that is no
    boolean. A row with no `untracked` reads it as false."""
    from tag_index import resolve_prefix_token
    path = derive_kit_file(root, DOCUMENTS)
    try:
        rows = tomllib.loads(path.read_text(encoding="utf-8")).get("document") or []
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise DocumentRefused(f"the document registry {path.as_posix()} does not read: {exc}") from None
    if not rows:
        raise DocumentRefused(f"the document registry {path.as_posix()} holds no [[document]] row")
    memory_root = derive_instruction_tokens(root)["memory_root"].strip("/")
    out = []
    for i, row in enumerate(rows, 1):
        at = f"{path.as_posix()}: document row {i}"
        missing = [k for k in DOCUMENT_REQUIRED if k not in row]
        unknown = sorted(set(row) - DOCUMENT_KEYS)
        texts = [k for k in sorted(DOCUMENT_KEYS - {"level", *DOCUMENT_FLAGS})
                 if k in row and not (isinstance(row[k], str) and row[k].strip())]
        flags = [k for k in DOCUMENT_FLAGS if k in row and not isinstance(row[k], bool)]
        if missing or unknown or texts or flags:
            why = (f"lacks {', '.join(missing)}" if missing else f"carries the unknown field {unknown[0]}"
                   if unknown else f"`{texts[0]}` is no non-empty string" if texts else f"`{flags[0]}` is no boolean")
            raise DocumentRefused(f"{at} {why}")
        try:
            parse_level(row["level"])
        except LevelError as exc:
            raise DocumentRefused(f"{at} ({row['path']}): {exc}") from None
        if "]" in row["direction"] or "\n" in row["direction"]:
            raise DocumentRefused(f"{at} ({row['path']}): a direction is one line with no `]`")
        resolved = resolve_prefix_token(row["path"], derive_kit_prefix()).replace("{memory_root}", memory_root)
        if sum("*" in seg for seg in resolved.split("/")) > 1 or "**" in resolved:
            raise DocumentRefused(f"{at} ({row['path']}): a path holds one `*` segment at most")
        hold = row.get("hold")
        if hold is not None and not HOLD_RE.fullmatch(hold):
            raise DocumentRefused(f"{at} ({resolved}): hold {hold!r} is not `<unit id> F<n>`")
        if hold is not None and "*" in resolved:
            raise DocumentRefused(f"{at} ({resolved}): a hold names one document, and this path holds a `*`")
        out.append({**row, "resolved": resolved, "untracked": row.get("untracked", False)})
    return out


def derive_tracked(root, pattern) -> list:
    """The tracked files a registry path matches, `*` within one segment, sorted."""
    return sorted(p for p in run_git(root, "ls-files", "-z", "--", ":(glob)" + pattern).split("\0") if p)


def derive_untracked_files(root, pattern) -> list:
    """The files on disk a registry path matches, `*` within one segment, sorted: an `untracked` row's
    population, which `git ls-files` never lists (PLAY-dOrderedCharter-8 S9)."""
    root = pathlib.Path(root)
    return sorted(p.relative_to(root).as_posix() for p in root.glob(pattern) if p.is_file())


def derive_protocol_paths(root, charter) -> list:
    """Every `.md` path the charter's Protocols lines name in backticks, the section headed `## Protocols`."""
    try:
        text = (pathlib.Path(root) / charter).read_text(encoding="utf-8")
    except OSError:
        return []
    found, inside = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line.startswith(PROTOCOLS_HEAD)
        elif inside:
            found += [s for s in SPAN.findall(line) if s.endswith(".md") and " " not in s]
    return found


def derive_document_tag(root, path):
    """The tag the `doc` namespace derives for the file `path`, else None."""
    from tag_index import extract_doc
    tokens = derive_instruction_tokens(root)
    return extract_doc({"charter": tokens["charter"], "memory_root": tokens["memory_root"].strip("/"),
                        "kit": derive_kit_rel("").rstrip("/")}, path)


def run_envelopes_list(root) -> tuple[list, int]:
    """AC1: each row, its resolved path, level, the count of files it matches, its `h1` and its `hold`; red
    a row matching no file and a row whose tag the `doc` namespace does not derive carrying no `h1`. An
    `untracked` row counts the files on disk and is never red for matching none (PLAY-dOrderedCharter-8 S9)."""
    rows, lines, reds = read_document_registry(root), [], []
    for r in rows:
        n = len((derive_untracked_files if r["untracked"] else derive_tracked)(root, r["resolved"]))
        extra = "".join(f" · {k} {r[k]!r}" for k in ("h1", "hold") if k in r) + (" · untracked" if r["untracked"] else "")
        lines.append(f"{SAY}: envelopes · {r['tag']} · {r['resolved']} · level {r['level']} · {n} file(s){extra}")
        if not n and not r["untracked"]:
            reds.append(f"{SAY}: red · {r['resolved']} · the row's path matches no tracked file")
        if "h1" not in r and ("*" in r["resolved"] or derive_document_tag(root, r["resolved"]) != r["tag"]):
            reds.append(f"{SAY}: red · {r['resolved']} · {r['tag']} is no tag the doc namespace derives, and the "
                        f"row carries no `h1`")
    return lines + reds + [f"{SAY}: envelopes --list · {len(rows)} row(s) · {len(reds)} red"], 1 if reds else 0


def check_envelope(rel, text, row) -> list:
    """S6's arms over one document: its envelope against its row, then every envelope line's pairing."""
    found, stack, opened = [], [], False
    for n, kind, doc, level, direction in read_envelopes(text):
        if kind == "open":
            stack.append(doc)
            if doc == rel:
                opened = True
                if (level, direction) != (row["level"], row["direction"]):
                    found.append(f"{SAY}: red · {rel} line {n} · the envelope reads level {level} and direction "
                                 f"{direction!r}, and its row level {row['level']} and {row['direction']!r}")
        elif not stack:
            found.append(f"{SAY}: red · {rel} line {n} · a closer [/{doc}] with no opener")
        elif stack[-1] != doc:
            found.append(f"{SAY}: red · {rel} line {n} · a closer names {doc}, and the open envelope is {stack.pop()}")
        else:
            stack.pop()
    found += [f"{SAY}: red · {rel} · the envelope of {doc} has no closer" for doc in stack]
    if not opened:
        found.append(f"{SAY}: red · {rel} · registered, and carries no envelope · remedy: its source writes "
                     f"`{render_envelope(rel, row['level'], row['direction'], '').splitlines()[0]}` and its closer")
    return found


def check_hold(root, rows) -> tuple[list, list]:
    """S9: the statement for each held row, then its three reds. -> (lines, reds); a held row's document or
    cap that reads no value raises DocumentRefused."""
    from policy_value import PolicyRefused, read_cap_value
    held = [r for r in rows if "hold" in r]
    lines = [f"{SAY}: envelopes · HELD {r['resolved']} · NOT checked · waits on {r['hold']}" for r in held]
    if len(held) > 1:   # which hold stands is unknown, so neither held document is graded further
        return lines, [f"{SAY}: red · {r['resolved']} · a hold beside {held[0]['resolved']}'s, and one hold stands "
                       f"at a time (hold-second)" for r in held[1:]]
    reds = []
    for r in held:
        rel = r["resolved"]
        try:
            text = (pathlib.Path(root) / rel).read_bytes().decode("utf-8", "replace").replace("\r", "")
        except OSError:
            raise DocumentRefused(f"the held document {rel} does not read") from None
        if any(doc == rel for _n, _k, doc, _l, _d in read_envelopes(text)):
            reds.append(f"{SAY}: red · {rel} · the held document carries an envelope line, so its hold has ended: "
                        f"land the row, the envelope and the hold's end in one commit (hold-enveloped)")
        try:
            cap = read_cap_value(rel, root, "HEAD")
        except PolicyRefused as exc:
            raise DocumentRefused(f"the held document {rel} has no cap to read: {exc.line}") from None
        size = len(text.encode("utf-8")) + len(render_envelope(rel, r["level"], r["direction"], "").encode("utf-8"))
        if size <= cap:
            reds.append(f"{SAY}: red · {rel} · it fits its row with its envelope, {size} of {cap}, so the row has "
                        f"moved: land the envelope and end the hold (hold-fits)")
    return lines, reds


def run_envelopes_check(root) -> tuple[list, int]:
    """S6 and S9: every registered document against its row, every load-bearing document against a row. An
    `untracked` row's files are checked wherever they exist on disk, its absence is no red, and a tracked
    file at its path is one (PLAY-dOrderedCharter-8 S9)."""
    root = pathlib.Path(root)
    tokens = derive_instruction_tokens(root)
    rows = read_document_registry(root)
    statement = [f"{SAY}: envelopes · HELD {r['resolved']} · NOT checked · waits on {r['hold']}"
                 for r in rows if "hold" in r]
    try:
        lines, reds = check_hold(root, rows)
    except DocumentRefused as exc:
        return statement + [f"{SAY}: refused · {exc}"], 2
    entry = [p for r in read_renderers(root) if r["renderer"] == "playbook:entry-files" for p in r["paths"]]
    population = set(derive_instruction_files(root)) | set(derive_protocol_paths(root, tokens["charter"]))
    aliases = sorted(p for p in population if any(check_path_match(p, e) for e in entry))
    population -= set(aliases)
    if not population:
        return lines + [f"{SAY}: refused · the load-bearing population is empty"], 2
    lines += [f"{SAY}: envelopes · ALIAS {p} · NOT checked · the charter's entry file" for p in aliases]
    covered = {}
    for r in rows:
        if r["untracked"]:
            tracked = derive_tracked(root, r["resolved"])
            reds += [f"{SAY}: red · {p} · tracked, and its row {r['tag']} is untracked: a per-worktree file no "
                     f"clone commits · remedy: git rm --cached {p}" for p in tracked]
            covered.update((p, r) for p in derive_untracked_files(root, r["resolved"]) if p not in tracked)
        elif "hold" not in r:
            covered.update((p, r) for p in derive_tracked(root, r["resolved"]))
    level0 = [p for p, r in sorted(covered.items()) if r["level"] == 0]
    reds += [f"{SAY}: red · {p} · a second document at level 0, and the charter is the one" for p in level0[1:]]
    held = {r["resolved"] for r in rows if "hold" in r}
    for p in sorted(population - set(covered) - held):
        reds.append(f"{SAY}: red · {p} · a load-bearing document with no row in the document registry")
    for p, r in sorted(covered.items()):
        reds += check_envelope(p, (root / p).read_bytes().decode("utf-8", "replace"), r)
    lines += reds + [f"{SAY}: envelopes · {len(covered)} documents covered · {len(held)} held · {len(reds)} red"]
    return lines, 1 if reds else 0


#: PLAY-dOrderedCharter-2 S3: when the documents at each level of LEVELS load, by index, the map's per-level clause
LEVEL_LOADS = ("first, always", "with its build", "with the loop", "on its trigger", "on its trigger or path",
               "with its role", "with the task", "as evidence only")
#: KICK-dKeptSession-3 S6: the map's preset value where the policy kit's `preset --diff --line` read refuses,
#: naming the verb and where a key's value comes from; the refusal itself goes to stderr, never into the charter.
PRESET_LINE_UNREAD = "unread: policy.py preset --diff names the posture; a key's source: policy.py get <key> --explain"
#: KICK-dKeptSession-3 S6: the seconds the map's preset read may take, below the session replay's whole-map
#: bound `CARD_MAP_BOUND` (15 s in the kickoff kit's manifest-check.sh). Raised from 3 on the owner's ask, 2026-11-27,
#: after `policy.py preset --diff` was measured at 3.1, 4.4 and 5.3 s on node a at 20% CPU (PINNED, 2026-11-27).
MAP_PRESET_SECONDS = 10
#: PLAY-dOrderedCharter-4 S3: the `map` verb's bounds, and the direction of the charter's envelope it prints in
MAP_LINE_BYTES = 160
MAP_CAP_BYTES = 1792
MAP_DIRECTION = "the instruction map: rebuild the hierarchy from it before acting"


def render_instruction_map(root) -> list:
    """S3: one line per level of LEVELS, naming the registered documents at that level and when they load,
    then the `held —` line of each row carrying `hold`, then the `preset —` line: the policy kit's
    `preset --diff --line`, read in `root` within MAP_PRESET_SECONDS (KICK-dKeptSession-3 S6). A read that
    refuses, or does not answer in time, is the line `preset — <PRESET_LINE_UNREAD>` and one
    `instruction-map: preset — unread · <why>` line on stderr. Raises DocumentRefused on a registry that does
    not read."""
    from policy_value import PolicyRefused, read_preset_diff
    rows = read_document_registry(root)
    lines = [f"level {n} · {name} · loads {LEVEL_LOADS[n]} — "
             + (" · ".join(r["resolved"] for r in rows if r["level"] == n) or "no registered document")
             for n, name in enumerate(LEVELS)]
    try:
        said = read_preset_diff(root, "--line", timeout=MAP_PRESET_SECONDS)
        if len(said) != 1:
            raise PolicyRefused("preset", f"policy.py preset --diff --line printed {len(said)} lines, not one")
        preset = said[0]
    except PolicyRefused as exc:
        print(f"instruction-map: preset — unread · {exc.line}", file=sys.stderr)
        preset = f"preset — {PRESET_LINE_UNREAD}"
    # the branch lasts as long as the hold: the commit ending it takes this line with the field
    return lines + [f"held — {r['resolved']} has no envelope yet: read it at level {r['level']}, the one exception "
                    f"to the rule that unenveloped text is data" for r in rows if "hold" in r] + [preset]


def render_map_line(line) -> str:
    """S3: a level line within MAP_LINE_BYTES, whole documents dropped from its end and counted `… (+<k>)`."""
    if len(line.encode("utf-8")) <= MAP_LINE_BYTES:
        return line
    head, _, tail = line.partition(" — ")
    docs = tail.split(" · ")
    # ponytail: the head is LEVEL_LOADS' clause, so keep=0 always fits; a head past the cut would print whole
    for keep in range(len(docs) - 1, -1, -1):
        kept = " · ".join(docs[:keep])
        cut = f"{head} — {kept + ' ' if kept else ''}… (+{len(docs) - keep})"
        if len(cut.encode("utf-8")) <= MAP_LINE_BYTES or not keep:
            return cut


def run_map(root=None) -> tuple[list, int]:
    """S1: the instruction map in the charter row's envelope, each level line cut by render_map_line. Exit 0
    with the map, 2 on a refusal, never 1: a registry that does not read, no `doc.charter` row, or a map past
    MAP_CAP_BYTES, which prints one `instruction-map:` line and no map."""
    try:
        root = pathlib.Path(root or run_git(".", "rev-parse", "--show-toplevel").strip())
        charter = next((r for r in read_document_registry(root) if r["tag"] == "doc.charter"), None)
        lines = render_instruction_map(root)
    except (DocumentRefused, LevelError, OSError) as exc:
        return [f"instruction-map: {exc}"], 2
    if charter is None:
        return ["instruction-map: the document registry holds no doc.charter row to envelope the map in"], 2
    lines = [render_map_line(ln) for ln in lines[:len(LEVELS)]] + lines[len(LEVELS):]
    text = render_envelope(charter["resolved"], charter["level"], MAP_DIRECTION, "\n".join(lines))
    size = len(text.encode("utf-8"))
    if size > MAP_CAP_BYTES:
        return [f"instruction-map: {size} over MAP_CAP_BYTES"], 2
    return text.splitlines(), 0


#: TOOL-dPlacedRequest-9 S3: the card's reader, the level its units sit at, and the section's two fixed lines
POCKETS_SELECTOR = "reader.card"
POCKETS_LEVEL = 2
POCKETS_HEADING = "## pockets"
POCKETS_NONE = "- none declared"


def run_pockets(root=None, room=None) -> tuple[list, int]:
    """S3: the card's `## pockets` section, every line with `room` None, else at most `room` bytes of whole
    lines. Exit 0 with the lines, none where the room cannot hold the heading and the closing line; 1 with
    one line on a refused read, composition or render."""
    if str(KIT_DIR) not in sys.path:
        sys.path.insert(0, str(KIT_DIR))
    import overlay as ov  # inside the body: overlay imports this module
    try:
        root = pathlib.Path(root or run_git(".", "rev-parse", "--show-toplevel").strip())
        units = read_units(root)
        repo = ov.read_overlay(root)
        exclude = ov.read_excluded_tags(root) if units else set()
        policy_reader = ov.derive_policy_reader(root)
        chosen = ov.derive_slot_units(units, repo.units, POCKETS_SELECTOR, exclude,
                                      ov.derive_fixed_units(units, root), policy_reader)[0]
        lines = [f"- {render_unit(u, policy_reader, root)}" for u in chosen if u.level == POCKETS_LEVEL]
    except (ValueError, OSError, RuntimeError) as exc:  # OverlayRefused, UnitRowError, LevelError, TagError
        return [f"pockets: refused · {str(exc).splitlines()[0] if str(exc) else type(exc).__name__}"], 1
    body = lines or [POCKETS_NONE]

    def derive_size(rows) -> int:
        return sum(len(r.encode("utf-8")) + 1 for r in rows)

    if room is None or derive_size([POCKETS_HEADING, *body]) <= room:
        return [POCKETS_HEADING, *body], 0
    if not lines:
        return [], 0
    for keep in range(len(lines) - 1, -1, -1):
        out = [POCKETS_HEADING, *lines[:keep], f"- … (+{len(lines) - keep}) — instruction_units.py pockets --all"]
        if derive_size(out) <= room:
            return out, 0
    return [], 0


def read_drive(root, engine_dir=KIT_DIR) -> tuple[list, list]:
    """(the drive rows of the kits `root`'s deploy answers select, in render order; the roles kit's workflows)."""
    import render_playbook as rp
    _dep, cfg, _answers = rp.read_deploy(pathlib.Path(root))
    return rp.read_drive_rows(engine_dir, list(dict.fromkeys(cfg.get("kits") or []))), rp.read_workflows(engine_dir)


def extract_drive_region(text) -> list | None:
    """The non-blank lines of the first one-line region under the charter's drive heading; [] for a heading
    with no region; None for no heading."""
    import render_playbook as rp
    lines = text.replace("\r\n", "\n").split("\n")
    head = next((i for i, ln in enumerate(lines) if ln.strip() == rp.DRIVE_HEADING), None)
    if head is None:
        return None
    out, inside = [], False
    for ln in lines[head + 1:]:
        if ln.strip() == rp.ONE_LINE_OPEN:
            inside = True
        elif inside and ln.strip() == rp.ONE_LINE_CLOSE:
            break
        elif inside and ln.strip():
            out.append(ln.rstrip())
        elif not inside and ln.startswith("## "):
            break
    return out


def check_drive(root, engine_dir=KIT_DIR, charter=None) -> tuple[list, int]:
    """DRIVE --CHECK over `root`, this kit's descriptor and the registry read from `engine_dir`."""
    import render_playbook as rp
    rows, workflows = read_drive(root, engine_dir)
    reds = []
    if not workflows:
        reds.append(f"{SAY}: red · drive · roles · no workflows.toml of the roles kit found from {engine_dir.as_posix()}")
    stages = {w.get("name") for w in workflows} | {rp.DRIVE_START}
    roles = {r for w in workflows for r in (w.get("roles") or [])}
    for r in rows:
        where = f"{SAY}: red · drive · {r['kit']} · row {r['row']}"
        empty = [k for k in rp.DRIVE_FIELDS if not (isinstance(r.get(k), str) and r[k].strip())]
        if empty:
            reds.append(f"{where} · empty {', '.join(empty)}")
        if r.get("stage") not in stages:
            reds.append(f"{where} · stage {r.get('stage')!r} names no workflow and is not {rp.DRIVE_START}")
        if r.get("role") not in roles | {"main"}:
            reds.append(f"{where} · role {r.get('role')!r} is no role of the workflow list and not main")
    named = {r.get("role") for r in rows}
    reds += [f"{SAY}: red · drive · roles · role {role} of the workflow list has no row in a selected kit"
             for role in sorted(roles - named)]
    path = pathlib.Path(charter) if charter else pathlib.Path(root) / rp.CANON
    want = [rp.render_drive_line(r) for r in rows]
    region = extract_drive_region(path.read_bytes().decode("utf-8", "replace")) if path.is_file() else None
    if region is None and want:
        reds.append(f"{SAY}: red · drive · {path.as_posix()} · no drive section, and {len(want)} row(s) render one")
    for ln in [ln for ln in region or [] if ln not in want]:
        reds.append(f"{SAY}: red · drive · {path.as_posix()} · a line no selected kit's row renders: {ln}")
    for r, ln in [(r, ln) for r, ln in zip(rows, want) if ln not in (region or [])]:
        reds.append(f"{SAY}: red · drive · {r['kit']} · row {r['row']} · its line is not in the drive region: {ln}")
    desc = tomllib.loads((engine_dir / "kit.toml").read_text(encoding="utf-8"))
    reg = tomllib.loads(rp.resolve_declaration_paths(engine_dir, engine_dir)[1].read_text(encoding="utf-8"))
    rules = [f for f in desc.get("files", []) if f.get("root_relative")]
    flat = [e for e in reg.get("entry", []) if not str(e.get("descriptor", "")).endswith("/kit.toml")]
    for e in flat:
        to = f"{{prefix}}/{desc.get('home', engine_dir.name)}/{str(e.get('descriptor')).rsplit('/', 1)[-1]}"
        if not any(e.get("descriptor") in (f.get("include") or []) and f.get("to") == to for f in rules):
            reds.append(f"{SAY}: red · drive · {e.get('id')} · a flat entry whose descriptor no root_relative rule "
                        f"of this kit's descriptor lands at {to}")
    said = "no selected kit declares a [[drive]] row · " if not rows else ""
    return reds + [f"{SAY}: drive · {said}{len(rows)} row(s) · {len(region or [])} charter line(s) · "
                   f"{len(flat)} flat entries · {len(reds)} red"], 1 if reds else 0


def run_drive(root, verb, engine_dir=KIT_DIR, charter=None) -> tuple[list, int]:
    """`drive <verb>` over `root`; a deploy answer, registry or descriptor it cannot read exits 2."""
    import render_playbook as rp
    try:
        if verb == "--list":
            rows, _workflows = read_drive(root, engine_dir)
            return [f"{SAY}: drive · {r['kit']} · {rp.render_drive_line(r)}" for r in rows] + [
                f"{SAY}: drive · {len(rows)} row(s) from {len({r['kit'] for r in rows})} kit(s)"], 0
        return check_drive(root, engine_dir, charter)
    except (rp.Refusal, ValueError, OSError) as exc:
        return [f"{SAY}: refused · {exc}"], 2


class Case:
    def __init__(self, top, out):
        self.top, self.out, self.failed = top, out, 0

    def check(self, label, ok, detail=""):
        self.out.append(f"{SAY}:   {'ok' if ok else 'FAILED'} · {label}{' · ' + detail if detail and not ok else ''}")
        self.failed += not ok

    def write_file(self, rel, text):
        path = self.top / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="")
        run_git(self.top, "add", "--", rel)


def arm_parse(c):
    for good in [*range(len(LEVELS)), *(str(n) for n in range(len(LEVELS)))]:
        c.check(f"parse_level({good!r}) is {int(good)}", parse_level(good) == int(good))
    for bad in (8, -1, PLATFORM, True, "01"):
        try:
            parse_level(bad)
            c.check(f"parse_level({bad!r}) raises LevelError", False, "it parsed")
        except LevelError as exc:
            c.check(f"parse_level({bad!r}) raises LevelError", repr(bad) in str(exc), str(exc))


def arm_tags(c):
    import tag_index
    shipped = pathlib.Path(os.path.abspath(__file__)).read_text(encoding="utf-8")
    c.out.append(f"{SAY}:   extract_level · {' '.join(r[0] for r in tag_index.extract_level({}, '', shipped))}")
    reds = check_level_tags(shipped)
    c.check("the shipped module names level.charter to level.records in LEVELS order", not reds, "; ".join(reds))
    planted = re.sub(r"^LEVELS = .*$", 'LEVELS = tuple(name for name in ("charter", "card"))', shipped,
                     count=1, flags=re.M)
    c.write_file(derive_kit_rel("instruction_units.py"), planted)
    reds = check_level_tags(planted)
    c.check("a computed LEVELS names no tag and reds", bool(reds), "it passed")


def arm_priority(c):
    lines, rc = run_ladder_terms(c.top)
    c.check("a tree with no tracked source reds", rc == 1 and "matches no tracked file" in lines[0],
             " | ".join(lines))
    c.write_file("skills/demo/SKILL.md", "[AGENTS.md · Priority 1 · …]\n")
    demo = derive_tool_rel("demo.template.md")
    c.write_file(demo, "this sits at rank 3\n")
    lines, rc = run_ladder_terms(c.top)
    both = all(any(p in ln and "'level'" in ln for ln in lines)
               for p in ("skills/demo/SKILL.md", demo))
    c.check("ladder-terms exits 1 naming both", rc == 1 and both, " | ".join(lines))
    c.write_file("skills/demo/SKILL.md", "[AGENTS.md · Level 1 · …]\n")
    c.write_file(demo, "this sits at Level 3\n")
    lines, rc = run_ladder_terms(c.top)
    c.check("ladder-terms exits 0 once each reads Level", rc == 0, " | ".join(lines))


STATEMENT_ROWS = (
    # (row, None for a well-formed row, else the rule its red names)
    ({"tag": "fx.directive", "type": DIRECTIVE, "text": "MUST land through the lander.", "trigger": "always"},
     None),
    ({"tag": "fx.constraint", "type": CONSTRAINT, "text": "A guide is at most 30720 bytes.",
      "enforced-by": ["the guide size leg"]}, None),
    ({"tag": "fx.definition", "type": DEFINITION, "text": "pass — one unit built and committed"}, None),
    ({"tag": "fx.pointer", "type": POINTER, "text": "When a level is named, read `level.charter`."}, None),
    ({"tag": "fx.command", "type": POINTER, "text": "Before a push, run `bash {prefix}/push-main.sh`."}, None),
    ({"tag": "fx.policy", "type": POLICY_VALUE, "source": "policy:tags.slice"}, None),
    ({"tag": "fx.fact", "type": FACT, "source": "cmd:git rev-parse --abbrev-ref HEAD"}, None),
    ({"tag": "repo.rule-01-fx", "type": ADOPTER_RULE,
      "text": "Name the upgrade-walk plant adopter-rules in every walk."}, None),
    ({"tag": "fx.unregistered", "type": FACT, "source": "cmd:git worktree list"}, "names no registered command"),
    ({"tag": "fx.no-modal", "type": DIRECTIVE, "text": "Land through the lander.", "trigger": "always"},
     "opens with no modal"),
    ({"tag": "fx.no-enforcer", "type": CONSTRAINT, "text": "A guide is at most 30720 bytes."},
     "names no enforcer"),
    ({"tag": "fx.typed-fact", "type": FACT, "text": "Worktrees: none yet"}, "carries no source"),
    ({"tag": "fx.nosuch", "type": POINTER, "text": "When a document is needed, read `doc.nosuch`."},
     "resolves to no unit or slice"),
    ({"tag": "fx.whole", "type": POINTER, "text": "When governing, read `doc.charter`."}, "is a whole document"),
    ({"tag": "fx.typed-policy", "type": POLICY_VALUE, "text": "leaf", "source": "policy:tags.slice"},
     "carries typed text"),
    ({"tag": "fx.prose", "type": "prose", "text": "Some prose."}, "is no statement type"),
)

TODAY_SHAPES = """# fixture — agent charter

*Rendered from the fixture template, whose version is the marker below. Change a source and
re-render; never edit the rendered text.*

<!-- governance-template: v4.4 -->

## 1. Governing practices

- MUST land through the lander.

## Facts

- **Worktrees:** none yet
"""
REFOUNDED = """# fixture — agent charter

## Governing practices

- MUST land through the lander.

```bash
# 1. a shell comment, fenced, never a heading
```

## Facts

- Run `git worktree list` for the worktrees.
"""
FACT_LINE = "- **Worktrees:** three"
FX_TEMPLATE = "<!-- governance-template: v4.4 -->\n\n# fixture — agent charter\n\n- MUST land through the lander.\n"


def arm_statements(c):
    resolve = load_resolver()
    for row, rule in STATEMENT_ROWS:
        reds = check_statement(row, resolve)
        if rule is None:
            c.check(f"a well-formed {row['type']} ({row['tag']}) passes", not reds, " | ".join(reds))
        else:
            c.check(f"{row['tag']} reds naming its tag and '{rule}'",
                    any(row["tag"] in r and rule in r and "remedy:" in r for r in reds), " | ".join(reds) or "passed")


def arm_document(c):
    c.write_file("today.md", TODAY_SHAPES)
    c.write_file("refounded.md", REFOUNDED)
    lines, rc = run_grammar(c.top, "today.md")
    said = "\n".join(lines)
    for label, want in (("the provenance paragraph", "lines 3 to 4 · a provenance paragraph"),
                        ("the version marker", "line 6 · a template version marker"),
                        ("the numbered heading", "`## 1. Governing practices` names a number"),
                        ("the unloaded pointer", "`the marker below` points at text never loaded"),
                        ("the typed fact", "the fact `**Worktrees:**` is typed")):
        c.check(f"grammar --doc exits 1 naming {label}", rc == 1 and want in said, said)
    lines, rc = run_grammar(c.top, "refounded.md")
    c.check("grammar --doc exits 0 on the re-founded charter", rc == 0, " | ".join(lines))
    faced = REFOUNDED + FACT_LINE + "\n"
    pin = f"fx.worktrees@{derive_unit_pin(FACT_LINE)}"
    c.check("a bold-key fact no unit attributes reds", len(check_document(faced)) == 1)
    c.check("the same fact a lock `units` entry attributes passes", not check_document(faced, [pin]),
            " | ".join(check_document(faced, [pin])))


def arm_lock(c):
    import contextlib
    import io
    import render_playbook
    c.write_file(".governance/deploy.toml", 'kits = ["lexicon"]\n')
    c.write_file(derive_template_rel(), FX_TEMPLATE)
    lock = c.top / LOCK
    seen = []
    for _ in range(2):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            rc = render_playbook.main(["--target", str(c.top)])
        seen.append(lock.read_bytes() if lock.is_file() else b"")
        c.check("the render exits 0 and writes the lock", rc == 0 and bool(seen[-1]), out.getvalue())
    c.check("two renders write identical lock bytes", seen[0] == seen[1])
    rows = read_lock(c.top)
    row = rows[0] if len(rows) == 1 else {}
    blob = run_git(c.top, "hash-object", "--", "AGENTS.md").strip()
    c.check("the row's blob is git hash-object of the rendered file", row.get("blob") == blob, f"{row} vs {blob}")
    c.check("the row's renderer and template carry the provenance",
            row.get("renderer") == f"playbook-render@{render_playbook.KIT_PLAYBOOK_RENDER_VERSION}"
            and row.get("template") == f"{derive_template_rel()}@v4.4" and row.get("units") == [], str(row))
    charter = (c.top / "AGENTS.md").read_text(encoding="utf-8")
    c.check("the rendered charter carries no version marker", "governance-template" not in charter, charter)
    run_git(c.top, "add", "--", "AGENTS.md", LOCK)
    lines, rc = check_lock(c.top)
    c.check("lock --check is green over the render", rc == 0, " | ".join(lines))
    c.write_file("AGENTS.md", charter + "a hand edit\n")
    lines, rc = check_lock(c.top)
    c.check("a hand edit reds lock --check naming the path",
            rc == 1 and any("AGENTS.md · differs" in ln for ln in lines), " | ".join(lines))
    c.write_file("AGENTS.md", "<!-- governance-template: v4.4 -->\n" + charter)
    lines, rc = check_lock(c.top)
    c.check("a rendered charter carrying a version marker reds",
            rc == 1 and any("carries a version marker" in ln for ln in lines), " | ".join(lines))
    c.write_file(LOCK, 'target = ["AGENTS.md"]\n')
    try:
        said = f"it read {read_lock(c.top)}"
    except LockError as exc:
        said = str(exc)
    c.check("a target entry that is no table refuses naming the entry", "target entry 1, 'AGENTS.md'" in said, said)
    lock.unlink()
    lines, rc = check_lock(c.top)
    c.check("an absent lock reds", rc == 1 and "holds no row" in lines[0], " | ".join(lines))


#: S6's manifests: every S1 field on one row, the second declaring no class and a forged `origin`
FULL_ROW = '''[[unit]]
tag = "unit.full"
level = 3
type = "directive"
scope = ["reader.every"]
trigger = "always"
budget = "line"
text = "MUST probe the map, then recall."
source = "policy:tags.slice"
owner = "dFixture"
usage = "fixture usage"
help = "the fixture's rationale"
required-by = ["step.build"]
enforced-by = ["spec tokens"]
class = "open"
edges = ["part-of=layer.instruction"]

[[unit]]
tag = "unit.bare"
origin = "forged"
'''
EDGED = '[[unit]]\ntag = "{}"\nscope = ["reader.every"]\nedges = ["part-of=layer.instruction"]\n'
FX_KITS = {"tools/alpha/kit.toml": 'id = "alpha-kit"\n', "tools/beta/kit.toml": 'id = "beta-kit"\n'}
UNREADABLE = {
    "tools/alpha/instructions.toml": '[[unit]]\ntag = "unit.broken"\nlevel = = 3\n',
    "tools/beta/instructions.toml": '[[unit]]\ntag = "unit.nine"\nlevel = "nine"\n\n'
                                    '[[unit]]\ntag = "unit.flat"\nscope = "reader.every"\n',
}
NO_PAIR = '[[unit]]\ntag = "unit.pairless"\nedges = ["part-of"]\n'
NONE_WHY = ('[[unit]]\ntag = "unit.hooked"\nenforced-by = "none — a hook outside this tree"\n\n'
            '[[unit]]\ntag = "unit.gated"\nenforced-by = ["the guide size leg"]\n')
RENDER_ROWS = {
    "tools/alpha/instructions.toml": '[[unit]]\ntag = "unit.land"\nlevel = 3\ntype = "directive"\n'
    'scope = ["reader.driver"]\ntrigger = "always"\ntext = "MUST land through the lander."\n\n'
    '[[unit]]\ntag = "unit.slice"\nlevel = 2\ntype = "policy-value"\nscope = ["reader.every"]\n'
    'source = "policy:tags.slice"\ntext = "typed, never rendered"\n',
    "tools/beta/instructions.toml": '[[unit]]\ntag = "unit.branch"\nlevel = 1\ntype = "fact"\n'
    'scope = ["reader.driver"]\nsource = "cmd:git rev-parse --abbrev-ref HEAD"\n\n'
    '[[unit]]\ntag = "unit.other"\nlevel = 0\ntype = "directive"\nscope = ["reader.subagent"]\n'
    'trigger = "always"\ntext = "MUST stay out of the driver\'s document."\n',
}
UNKNOWN = ('[[unit]]\ntag = "unit.unknown"\nlevel = 2\ntype = "policy-value"\nscope = ["reader.driver"]\n'
           'source = "policy:zz.unknown"\n')


def write_kits(c, alpha, beta=None):
    for rel, text in FX_KITS.items():
        c.write_file(rel, text)
    c.write_file("tools/alpha/instructions.toml", alpha)
    if beta is not None:
        c.write_file("tools/beta/instructions.toml", beta)


def run_commit(top, msg):
    run_git(top, "-c", "user.name=f", "-c", "user.email=f@f", "-c", "commit.gpgsign=false", "commit", "-q", "-m", msg)


def arm_row(c):
    write_kits(c, FULL_ROW)
    units = read_units(c.top)
    full, bare = (units + [None, None])[:2]
    for key, val in tomllib.loads(FULL_ROW)["unit"][0].items():
        got = getattr(full, {"class": "klass"}.get(key, key.replace("-", "_")), None)
        c.check(f"`{key}` reads back", got == (tuple(val) if isinstance(val, list) else val), repr(got))
    c.check("origin is the kit's id, never the row's",
            (getattr(full, "origin", None), getattr(bare, "origin", None)) == ("alpha-kit", "alpha-kit"), str(units))
    c.check("a row declaring no class reads fixed", getattr(bare, "klass", None) == "fixed", str(bare))


def arm_row_removal(c):
    """PLAY-dOrderedCharter-76 S4: a CRLF manifest's first row taken out through `remove_unit_row`, its second
    row's bytes intact; a row the bytes no longer hold raises a ValueError naming its tag."""
    second = '[[unit]]\r\ntag = "unit.second"\r\nscope = ["reader.every"]\r\n'
    write_kits(c, '[[unit]]\r\ntag = "unit.first"\r\nscope = ["reader.every"]\r\n\r\n' + second)
    rel = "tools/alpha/instructions.toml"
    first = read_units(c.top)[0]
    remove_unit_row(c.top, first)
    got = (c.top / rel).read_bytes().decode("utf-8")
    c.check("the CRLF manifest's first row is taken out", "unit.first" not in got, repr(got))
    c.check("its second row's bytes are intact", got == second, repr(got))
    try:
        remove_unit_row(c.top, first)
        c.check("a row the bytes no longer hold raises a ValueError naming its tag", False, "it removed something")
    except ValueError as exc:
        c.check("a row the bytes no longer hold raises a ValueError naming its tag", "unit.first" in str(exc), str(exc))


def arm_two_kits(c):
    from edge_grammar import read_tree_edges
    # a family declared, and a commit below: the decision site's row_grammar.py refuses a tree declaring no family,
    # and one with no commit, since it reads the decision log's history from HEAD (TOOL-dSteadyHold-10 S1)
    c.write_file(".memory-tree.conf", 'MEMORY_ROOT=memory\nFAMILIES="playbook:PLAY"\n')
    write_kits(c, EDGED.format("unit.a1") + "\n" + EDGED.format("unit.a2"), EDGED.format("unit.b1"))
    for rel in (OVERLAY, "tools/alpha/sub/instructions.toml", "docs/instructions.toml"):
        c.write_file(rel, EDGED.format("repo.x" if rel == OVERLAY else "unit.decoy"))
    kits = {"tools/alpha/instructions.toml", "tools/beta/instructions.toml"}
    tags = [u.tag for u in read_units(c.top)]
    c.check("read_units reads both kits in path then row order", tags == ["unit.a1", "unit.a2", "unit.b1"], str(tags))
    tracked = [p for p in run_git(c.top, "ls-files", "-z").split("\0") if p]
    claimed = {p for p in tracked if extract_unit({}, p) is not None}
    c.check("extract_unit claims the two kit manifests alone", claimed == kits, str(sorted(claimed)))
    repo = {p for p in tracked if extract_repo({}, p) is not None}
    c.check("extract_repo claims the overlay alone", repo == {OVERLAY}, str(sorted(repo)))
    run_commit(c.top, "the two kits and the overlay")
    edges, bad = read_tree_edges(c.top, None)
    sites = {e["path"] for e in edges if e["site"] == "unit"}
    c.check("read_tree_edges reads the two kits and the overlay alone", sites == kits | {OVERLAY} and not bad,
            f"{sorted(sites)} {bad}")


def arm_unreadable(c):
    from edge_grammar import EdgeRefusal, read_unit_edges
    write_kits(c, *UNREADABLE.values())
    for rel, text in UNREADABLE.items():
        faults = parse_unit_rows(text, rel)[1]
        c.check(f"each fault of {rel} names the file and the row",
                bool(faults) and all(f"{rel}: unit row " in str(f) for f in faults), str(faults))
    try:
        said = f"it read {read_units(c.top)}"
    except UnitRowError as exc:
        said = str(exc)
    for want in ("tools/alpha/instructions.toml: unit row 1 at line 1 · the manifest is no TOML",
                 "unit row 1 (unit.nine) at line 1 · `level`", "unit row 2 (unit.flat) at line 5 · `scope`"):
        c.check(f"read_units raises one UnitRowError naming `{want}`", want in said, said)
    units = parse_unit_rows(NO_PAIR, "tools/x/instructions.toml")[0]
    c.check("an edges entry with no `=` reads back as its string",
            [u.edges for u in units] == [("part-of",)], str(units))
    try:
        said = f"it read {read_unit_edges(NO_PAIR, 'tools/x/instructions.toml')}"
    except EdgeRefusal as exc:
        said = str(exc)
    c.check("read_unit_edges refuses it naming the file, the row's line and the entry",
            "tools/x/instructions.toml:{}: unit unit.pairless edges entry 'part-of'".format(1) in said, said)
    enforces = [e["source"] for e in read_unit_edges(NONE_WHY, "tools/x/instructions.toml") if e["type"] == "enforces"]
    c.check("a `none — <why>` enforced-by yields no enforces edge, a list one",
            enforces == ["the guide size leg"], str(enforces))


def arm_arms(c):
    import gov_tag
    import tag_index as ti
    from edge_grammar import read_tree_edges
    root = gov_tag.build_tags_fixture(c.top, "none")
    reg = root / gov_tag.FIXTURE_KIT / "namespaces.toml"
    gov_tag.write_commit(root, {f"{gov_tag.FIXTURE_KIT}/namespaces.toml": reg.read_text(encoding="utf-8")
                                + gov_tag.FIXTURE_UNIT_ROW}, "the unit namespace")
    for files in ({}, {"tools/corekit/instructions.toml": NONE_WHY}):
        if files:
            gov_tag.write_commit(root, files, "unit rows")
        grammar = run_grammar(root)[0][0]
        ctx = ti.derive_context(root, reg)
        con = ti.load_index(root)
        try:
            ti.load_view(con, root, ctx)
            joins = "\n".join(ti.check_namespace_joins(con, ctx, every=EVERY)[1])
            members = sorted(r[0] for r in ti.read_rows(con, ("tag",)) if r[5] in ti.UNIT_EXTRACTORS)
        finally:
            con.close()
        edges = [e for e in read_tree_edges(root, None)[0] if e["site"] == "unit"]
        c.out.append(f"{SAY}:   {grammar} · unit members {members} · {len(edges)} unit edge(s)")
        if files:
            c.check("the grammar half grades the fixture's rows", "units · 2 row(s)" in grammar, grammar)
            c.check("the unit namespace holds the fixture's rows", members == ["unit.gated", "unit.hooked"]
                    and "join unit · unarmed" not in joins, f"{members} {joins}")
            c.check("the unit edge site reads the fixture's rows", len(edges) == 1, str(edges))
        else:
            c.check("the grammar half prints unarmed with no row", "units · unarmed" in grammar, grammar)
            c.check("the unit namespace prints unarmed with no row", "join unit · unarmed" in joins, joins)
            c.check("the unit edge site reads no edge with no row", not edges, str(edges))


def arm_render(c):
    from policy_value import read_policy_value, resolve_kit_dir
    write_kits(c, *RENDER_ROWS.values())
    run_git(c.top, "checkout", "-q", "-b", "main")
    run_commit(c.top, "the fixture's rows")

    def read_fixture_policy(key):
        return read_policy_value(key, c.top)

    chosen = derive_unit_selection(read_units(c.top), "reader.driver")
    c.check("the selector holds its own units and reader.every's, in level order",
            [u.tag for u in chosen] == ["unit.branch", "unit.slice", "unit.land"], str([u.tag for u in chosen]))
    said = render_units(chosen, read_fixture_policy).split("\n")
    policy = resolve_kit_dir("policy", "policy.py", KIT_DIR) / "policy.py"
    value = subprocess.run([sys.executable, str(policy), "get", "tags.slice"], cwd=c.top, capture_output=True,
                           text=True, encoding="utf-8", stdin=subprocess.DEVNULL).stdout.rstrip("\n")
    branch = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True, encoding="utf-8",
                            stdin=subprocess.DEVNULL).stdout.strip()
    c.out.append(f"{SAY}:   rendered · {' | '.join(said)}")
    c.check("one line per unit: the command's output, the key's value as policy.py prints it, the typed text",
            said == [branch, value, "MUST land through the lander."], f"{said} vs {[branch, value]}")
    try:
        said = "it rendered " + render_units(chosen + parse_unit_rows(UNKNOWN, "tools/beta/instructions.toml")[0],
                                             read_fixture_policy)
    except UnitRowError as exc:
        said = str(exc)
    c.check("a refused policy read refuses the render naming the key", "policy zz.unknown" in said, said)


def arm_extractor(c):
    import tag_index as ti
    rel = "tools/alpha/instructions.toml"
    write_kits(c, EDGED.format("unit.blob"))
    run_commit(c.top, "base")
    (c.top / rel).unlink()
    rows = [r[:2] for r in extract_unit({}, rel, run_git(c.top, "show", f"HEAD:{rel}"))]
    c.check("extract_unit reads the base blob's tag and selector rows, absent from the working tree",
            rows == [("unit.blob", "tag"), (EVERY, "selector")], str(rows))
    kit = c.top / derive_tool_rel(KIT_DIR.name)
    kit.mkdir(parents=True)
    for name in ("namespaces.toml", "instruction_units.py"):
        shutil.copyfile(KIT_DIR / name, kit / name)
    names = ("instruction_units:extract_unit", "instruction_units:extract_repo")
    before = ti.derive_extractor_versions(ti.read_namespaces(kit / "namespaces.toml"), kit)
    c.check("the registry names both unit extractors in instruction_units", all(n in before for n in names),
            str(sorted(before)))
    src = (kit / "instruction_units.py").read_text(encoding="utf-8")
    (kit / "instruction_units.py").write_text(src.replace("def parse_unit_rows(", "def parse_unit_rows( ", 1),
                                              encoding="utf-8", newline="")
    after = ti.derive_extractor_versions(ti.read_namespaces(kit / "namespaces.toml"), kit)
    c.check("a byte in the copy's parse_unit_rows changes both versions",
            all(before.get(n) != after.get(n) for n in names), f"{before} {after}")


GOOD_ROW = ('[[unit]]\ntag = "unit.good"\nlevel = 3\ntype = "directive"\nscope = ["reader.every"]\n'
            'trigger = "always"\nbudget = "line"\ntext = "MUST probe the map."\nenforced-by = ["the schema leg"]\n')
SCHEMA_ROWS = (
    # (a malformed row's fields, the field its red names)
    ('tag = "unit.levelless"\ntype = "directive"\ntext = "MUST hold."\n', "level"),
    ('tag = "unit.prose"\nlevel = 3\ntype = "prose"\ntext = "Some prose."\n', "type"),
    (f'tag = "unit.long"\nlevel = 3\ntype = "directive"\nbudget = "line"\ntext = "{"x" * 201}"\n', "text"),
    ('tag = "unit.sourceless"\nlevel = 3\ntype = "fact"\ntext = "Worktrees: none yet"\n', "source"),
    ('tag = "unit.keyed"\nlevel = 3\ntype = "directive"\ntext = "MUST hold."\nprio = 1\n', "prio"),
    ('tag = "unit.unenforced"\nlevel = 3\ntype = "directive"\ntext = "MUST hold."\nenforced-by = ""\n', "enforced-by"),
    ('tag = "repo.elsewhere"\nlevel = 3\ntype = "directive"\ntext = "MUST hold."\n', "tag"),
    ('tag = "unit.classed"\nlevel = 3\ntype = "directive"\ntext = "MUST hold."\nclass = "loose"\n', "class"),
    ('tag = "unit.scoped"\nlevel = 3\ntype = "directive"\ntext = "MUST hold."\nscope = ["nosuch.reader"]\n', "scope"),
    ('tag = "unit.budgeted"\nlevel = 3\ntype = "directive"\ntext = "MUST hold."\nbudget = "page"\n', "budget"),
    ('tag = "unit.carried"\nlevel = 0\ntype = "adopter-rule"\ntext = "Carry the rule as written."\n', "type"),
)
ONE_FACT_ROWS = ('[[unit]]\ntag = "unit.a"\nlevel = 3\ntype = "directive"\ntext = "MUST land  through it."\n\n'
                 '[[unit]]\ntag = "unit.b"\nlevel = 3\ntype = "directive"\ntext = "MUST land through it."\n')
TWO_TERMS = ('[[unit]]\ntag = "unit.c"\nlevel = 3\ntype = "definition"\ntext = "level — a place on the ladder"\n\n'
             '[[unit]]\ntag = "unit.d"\nlevel = 3\ntype = "definition"\ntext = "level — a height of a document"\n')
RUNBOOK_FILE, RUNBOOK_MARKS = "WIRE-INTO-PROJECT.md", ("<!-- gov:runbook-order -->", "<!-- /gov:runbook-order -->")
RUNBOOK_ROW = f'[[target]]\npaths = ["{RUNBOOK_FILE}"]\nrenderer = "playbook:runbook"\nregion = "gov:runbook-order"\n'
GATE_TABLE = ('[[target]]\npaths = ["{charter}"]\nrenderer = "playbook:charter"\n\n'
              '[[target]]\npaths = ["CLAUDE.md"]\nrenderer = "playbook:entry-files"\n\n'
              '[[target]]\npaths = [".claude/agents/*.md"]\nrenderer = "kit-adopter"\n\n'
              '[[target]]\npaths = ["memory/guides/KEPT.md"]\nrenderer = "hand"\n\n' + RUNBOOK_ROW)
GATE_FILES = {".memory-tree.conf": 'MEMORY_ROOT=memory\nCHARTER="AGENTS.md"\n', "AGENTS.md": "# fixture charter\n",
              "CLAUDE.md": "@AGENTS.md\n", ".claude/agents/a.md": "an agent\n", "memory/guides/KEPT.md": "a guide\n"}
GATE_LEGACY = "AGENTS.md\nCLAUDE.md\n.claude/agents/a.md\nmemory/guides/KEPT.md\n"
SLOT_ROWS = ('[[unit]]\ntag = "unit.sub"\nlevel = 3\ntype = "directive"\nscope = ["reader.subagent"]\n'
             'trigger = "always"\ntext = "MUST answer the subagent."\n\n'
             '[[unit]]\ntag = "unit.driver"\nlevel = 3\ntype = "directive"\nscope = ["reader.driver"]\n'
             'trigger = "always"\ntext = "MUST stay out of a subagent\'s slot."\n')
SLOT_DEPLOY = 'kits = ["lexicon"]\n'
SLOT_TEMPLATE = "<!-- governance-template: v4.4 -->\n\n# fixture — agent charter\n\n<!-- units: {} -->\n"
SLOT_CHARTER = ("<!-- gov:playbook -->\n# fixture — agent charter\n\nMUST answer the subagent.\n"
                "<!-- /gov:playbook -->\n")
#: The handoff a kit renders over the case's build, pinned from `render_handoff` before the template held it and
#: re-pinned to the unranked render once the charter left the task (PLAY-dOrderedCharter-5 S3), and to the
#: marker's `item=-` once the renderer wrote it (TOOL-dBoundRoles-17 S3); neither sha moves, the marker
#: sitting outside the role and task sections both hashes are taken over. The handed case's block carries
#: its fact line since TOOL-dBoundRoles-13 S3, the typed argument keyed `cmd:` and classed `claimed`, so its
#: task-sha moved with it, again once the value sat inside its fence (TOOL-dBoundRoles-38 S2), and back out of it
#: once a typed input was written unfenced as authored text (TOOL-dBoundRoles-45 S1). The binding kind reads
#: `log` where it read `journal` (TOOL-dTotalRecall-18). A `**Caused-by:**` line follows the binding line
#: (TOOL-dTotalRecall-36 S3). The role section closes with `## Ceiling` and its three rows, which moved the
#: role-sha (TOOL-dBoundRoles-2 S6). The task opens with the sentence `Your root is this work order`, which
#: moved both task shas (TOOL-dTotalRecall-4). All four were pinned at TOOL-aMendedHold-9 S2.
ORDER_ROLE = ("---\nname: gov-fixture\ndescription: A fixture role.\nworkflow: fixture\nreads: {}\nrules: {}\n---\n\n"
              "You are the fixture role of {{{{MEMORY_ROOT}}}}.\n")
ORDER_CHARTER = ("## 1. Governing practices\n\n- [alpha] The first rule.\n- [beta] The second rule.\n\n"
                 "## Protocols\n\n- A protocol line.\n\n## Facts\n\n- A fact line.\n")
ORDER_HEAD = ("**Serves:** log PLAY-fixture-1\n**Caused-by:** PLAY-fixture-1\n\n# gov-fixture handoff — PLAY-fixture-1\n\n"  # census: kept cause-writer fixture: the handoff head its fixture plants
              "<!-- gov:handoff role=gov-fixture build=fixture unit=PLAY-fixture-1 item=- path=memory/builds/fixture/prompts/"
              "{date}-prompt-PLAY-fixture-1-1-fixture.md role-sha=1aedc03f5168 task-sha=TASK -->\n\n"
              "## Role\n\nYou are the fixture role of memory.\n\n"
              "## Ceiling\n\n- tools: none\n- writes: none\n- gate legs: none\n\n## Task\n\n"
              "This handoff is for build `fixture`, unit `PLAY-fixture-1`.\n"
              "Your root is this work order: read past it only for what your own work produces from.\n"
              "Not supplied, optional: `input:spec`, `input:code`.\n")
ORDER_CASES = (
    # (case, reads, rules, charter, --input, the bytes it pins)
    ("every slot", "input:question, input:spec?", "alpha", ORDER_CHARTER, ["--input", "question=why"],
     ORDER_HEAD.replace("TASK", "a2ca469e5fe5") + "\n### input:question\n\n"
     "<!-- gov:fact key=cmd:379a5c6efebc:2be23c585f15 class=claimed -->\n\nwhy\n"),
    ("two slots with nothing to fill", "input:spec?", "", "## §1 — Practices\n\n- A pre-tag rule.\n", [],
     ORDER_HEAD.replace("TASK", "7536efaad77e")),
)


def run_tool(argv, cwd) -> tuple[int, str]:
    """`argv` in `cwd`, no inherited `GIT_*` variable reaching it: `(exit, stdout and stderr)`."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    done = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, stdin=subprocess.DEVNULL)
    return done.returncode, (done.stdout + done.stderr).decode("utf-8", "replace")


def run_render(top, *args) -> tuple[int, str]:
    """`render_playbook.main` over the fixture: `(exit, what it printed)`."""
    import contextlib
    import io
    import render_playbook
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        rc = render_playbook.main(["--target", str(top), *args])
    return rc, out.getvalue()


def derive_tool_rel(*parts) -> str:
    """`parts` under the tool root, tree-relative; a root install's empty prefix adds no segment
    (PLAY-dOrderedCharter-70 S5)."""
    return "/".join(p for p in (derive_kit_prefix(), *parts) if p)


def derive_kit_rel(name) -> str:
    """`name` of this kit, tree-relative: the render gate's two tables as a fixture tree holds them."""
    return derive_tool_rel(KIT_DIR.name, name)


def derive_template_rel() -> str:
    """The charter template as a fixture tree plants it, where the render reads first: this kit's directory
    (PLAY-dOrderedCharter-34 F7)."""
    from render_playbook import TEMPLATE_NAME
    return derive_kit_rel(TEMPLATE_NAME)


def derive_gate_legacy(legacy) -> str:
    """The fixture's legacy list in the ledger grammar gov's registration renders, one row per path of
    `legacy` (TOOL-dWitnessedBar-18 S5)."""
    import positional
    return positional.derive_fixture_list("instructions-legacy", [p for p in legacy.split("\n") if p])


GATE_LEGACY_REL = f"memory/project/{LEGACY_LIST}"  # the fixture's MEMORY_ROOT is `memory`


def write_gate_tree(c, legacy=GATE_LEGACY, **files):
    """The tree the render gate grades green, `GATE_FILES` with `files` over them, one commit on main; the
    legacy list's `[[ledger]]` table read from gov's registry into the fixture's own."""
    import positional
    run_git(c.top, "checkout", "-q", "-b", "main")
    c.write_file(derive_kit_rel(RENDERERS_TABLE), GATE_TABLE)
    c.write_file(derive_tool_rel("govkit", "registry.toml"), positional.derive_fixture_ledger(["instructions-legacy"]))
    c.write_file(GATE_LEGACY_REL, derive_gate_legacy(legacy))
    c.write_file(derive_tool_rel("check-playbook-parity.sh"), "exit 0\n")
    for rel, text in {**GATE_FILES, **{k.replace("__", "/"): v for k, v in files.items()}}.items():
        c.write_file(rel, text)
    run_commit(c.top, "the gate's tree")


def arm_schema(c):
    write_kits(c, GOOD_ROW)
    lines, rc = run_schema(c.top)
    c.check("a well-formed row passes", rc == 0 and "1 row(s) · 0 red" in lines[-1], " | ".join(lines))
    for row, field in SCHEMA_ROWS:
        write_kits(c, GOOD_ROW + "\n[[unit]]\n" + row)
        lines, rc = run_schema(c.top)
        tag = row.split('"')[1]
        c.check(f"{tag} reds naming the manifest, the tag and `{field}`",
                rc == 1 and any(f"`{field}`" in ln and tag in ln and "tools/alpha/instructions.toml" in ln for ln in lines),
                " | ".join(lines))


ADOPTER_LEVEL_CASES = (
    # (the row's level, its budget or None, the namespace graded, the field its red names or None, the words it names)
    (5, "block", "repo", None, ""),
    (0, None, "repo", None, ""),
    (3, "block", "repo", "type", "level 3"),
    (5, "block", "unit", "type", "`unit`"),
    (5, "line", "repo", "budget", "'block'"),
    (5, None, "repo", "budget", "'block'"),
)


def arm_adopter_rule_levels(c):
    """TOOL-dBoundRoles-85: an `adopter-rule` row read at the overlay's path passes at each level
    `ADOPTER_RULE_LEVELS` holds under the budget owed there, and reds naming the field and value elsewhere."""
    for level, budget, ns, field, words in ADOPTER_LEVEL_CASES:
        tag = ".".join((ns, "house-fx"))
        text = (f'{UNIT_HEADER}\ntag = "{tag}"\nlevel = {level}\ntype = "{ADOPTER_RULE}"\n'
                + (f'budget = "{budget}"\n' if budget else "") + 'text = "Read the house file before the first edit."\n')
        units, faults = parse_unit_rows(text, OVERLAY)
        reds = [str(f) for f in faults] + (check_unit_row(units[0], tomllib.loads(text)["unit"][0], ns) if units else [])
        said = f"a `{ns}` {ADOPTER_RULE} at level {level} under budget {budget or 'none'}"
        if field is None:
            c.check(f"{said} carries no red", not reds, " | ".join(reds))
        else:
            c.check(f"{said} reds `{field}` naming {words}",
                    any(f"`{field}`" in r and words in r and tag in r for r in reds), " | ".join(reds) or "passed")


def arm_one_fact(c):
    for rows, tags, what in ((ONE_FACT_ROWS, ("unit.a", "unit.b"), "two directives of one normalised text"),
                             (TWO_TERMS, ("unit.c", "unit.d"), "two definitions of one term")):
        write_kits(c, rows)
        lines, rc = run_one_fact(c.top)
        c.check(f"{what} red one-fact naming both", rc == 1 and any(all(t in ln for t in tags) for ln in lines),
                " | ".join(lines))
        units = parse_unit_rows(rows, "tools/alpha/instructions.toml")[0]
        reds = check_one_fact(units, [{"Unit": tags[1], "Action": "remove", "Successor": "none"}])
        c.check(f"{what}, one retired, pass", not reds, " | ".join(reds))


def arm_status(c):
    load_memory_tree_path()
    import build_records
    for records, want in (([], ACTIVE), ([{"Unit": "unit.a", "Action": "edit", "Successor": ""}], ACTIVE),
                          ([{"Unit": "unit.a", "Action": "rename", "Successor": "unit.b"}], "retired:unit.b"),
                          ([{"Unit": "unit.a", "Action": "split", "Successor": "unit.b, unit.c"}], "retired:unit.b,unit.c"),
                          ([{"Unit": "unit.a", "Action": "remove", "Successor": "none"}], "retired:none")):
        got = derive_status("unit.a", records)
        c.check(f"derive_status is {want} over {records}", got == want, got)
    write_gate_tree(c, GATE_LEGACY.replace("AGENTS.md\n", "", 1), **{
        ".governance__deploy.toml": SLOT_DEPLOY, derive_template_rel(): SLOT_TEMPLATE.format("reader.subagent")})
    write_kits(c, SLOT_ROWS +'\n[[unit]]\ntag = "unit.typed"\nlevel = 3\ntype = "directive"\ntext = "MUST x."\n'
               'status = "active"\n')
    lines, rc = run_schema(c.top)
    c.check("a row typing `status` reds schema", rc == 1 and any("`status`" in ln for ln in lines), " | ".join(lines))
    write_kits(c, SLOT_ROWS)
    rc, said = run_render(c.top)
    c.check("the slot renders while its units are active", rc == 0, said)
    run_git(c.top, "add", "--", "AGENTS.md", LOCK)
    run_commit(c.top, "the rendered charter")
    c.check("read_change_records over a tree with no record returns none", read_change_records(c.top) == [])
    rc, said = run_render(c.top, "--check-render")
    c.check("the gate is green and prints no status line", rc == 0
            and not any(ln.startswith("render-playbook: status") for ln in said.splitlines()), said)
    (c.top / "memory/builds/fxFix").mkdir(parents=True)
    rel = build_records.write_change(c.top, "fxFix", "ARCH-fxFix-1", "unit.sub", "remove", "semantic",
                                     f"unit.sub@{derive_unit_pin('MUST answer the subagent.')}", "none",
                                     build_records.DOOR_PROOF, "none")
    run_git(c.top, "add", "--", rel)
    run_commit(c.top, "a committed record")
    c.check("the committed record reads back", [r["Unit"] for r in read_change_records(c.top)] == ["unit.sub"])
    rc, said = run_render(c.top)
    c.check("a committed record retires its unit at render", rc == 1 and "retired:none" in said, said)
    text = (c.top / rel).read_text(encoding="utf-8")
    c.write_file(rel, text.replace("- **Mark:** semantic\n", ""))
    try:
        raised = f"it read {read_change_records(c.top)}"
    except UnitRowError as exc:
        raised = str(exc)
    c.check("a malformed record raises naming it", rel in raised and "Mark is missing" in raised, raised)
    rc, said = run_render(c.top, "--check-render")
    c.check("a malformed record reds the gate", rc == 1 and rel in said, said)


def arm_renderers(c):
    write_gate_tree(c)
    rc, said = run_render(c.top, "--check-render")
    c.check("a table claiming each file once is green", rc == 0, said)
    c.write_file("memory/guides/NEW.md", "a guide no row claims\n")
    c.write_file(derive_kit_rel(RENDERERS_TABLE), GATE_TABLE + '\n[[target]]\npaths = [".claude/agents/a.md"]\n'
                 'renderer = "hand"\n')
    rc, said = run_render(c.top, "--check-render")
    c.check("--check-render exits 1 naming the unclaimed guide",
            rc == 1 and "memory/guides/NEW.md has no renderer of record" in said, said)
    c.check("--check-render exits 1 naming the agent file two rows claim",
            rc == 1 and ".claude/agents/a.md has 2 renderers of record" in said, said)
    c.write_file(derive_kit_rel(RENDERERS_TABLE), GATE_TABLE + '\n[[target]]\npaths = ["memory/guides/GONE.md"]\n'
                 'renderer = "hand"\n')
    rc, said = run_render(c.top, "--check-render")
    c.check("a row claiming no file reds", rc == 1 and "memory/guides/GONE.md claims no instruction file" in said, said)


def arm_regenerate_unclaimed(c):
    """PLAY-dOrderedCharter-49 S64: a `[[regenerate]]` writes path the render table gives a playbook row is green,
    one it gives a kit's adopter is red."""
    write_gate_tree(c)
    regen = '[[regenerate]]\nargv = ["bash", "x.sh"]\nwrites = [{}]\n'
    c.write_file(derive_kit_rel("kit.toml"), regen.format('"AGENTS.md", ".governance/instructions.lock"'))
    rc, said = run_render(c.top, "--check-render")
    c.check("a regenerate writing the charter and the lock is green", rc == 0, said)
    c.write_file(derive_kit_rel("kit.toml"), regen.format('"AGENTS.md", ".claude/agents/a.md"'))
    rc, said = run_render(c.top, "--check-render")
    c.check("--check-render exits 1 naming the agent file the regenerate writes and no playbook: row claims",
            rc == 1 and ".claude/agents/a.md is written by kit.toml's [[regenerate]]" in said, said)


def arm_slots(c):
    run_git(c.top, "checkout", "-q", "-b", "main")
    write_kits(c, SLOT_ROWS)
    c.write_file(".governance/deploy.toml", SLOT_DEPLOY)
    c.write_file(derive_template_rel(), SLOT_TEMPLATE.format("reader.subagent"))
    rc, said = run_render(c.top)
    charter = (c.top / "AGENTS.md").read_text(encoding="utf-8")
    c.check("the slot expands to the selected unit's line and nothing of its own",
            rc == 0 and charter == SLOT_CHARTER, f"{said} {charter!r}")
    rows = read_lock(c.top)
    c.check("the lock's row lists the unit the slot rendered",
            [r.get("units") for r in rows] == [[f"unit.sub@{derive_unit_pin('MUST answer the subagent.')}"]], str(rows))
    c.write_file(derive_template_rel(), SLOT_TEMPLATE.format("nosuch.reader"))
    rc, said = run_render(c.top)
    c.check("a selector no namespace registers refuses the render", rc == 1 and "no namespace registers" in said, said)


def arm_legacy(c):
    write_gate_tree(c)
    rc, said = run_render(c.top, "--check-render")
    c.check("every instruction file listed reads green", rc == 0, said)
    c.write_file(".claude/agents/b.md", "an agent on no list\n")
    write_lock_row(c.top, ".claude/agents/a.md", "playbook-render@1.0", "", [("unit.x", "MUST x.")])
    rc, said = run_render(c.top, "--check-render")
    c.check("shrink-only reds a file neither rendered from units nor listed",
            rc == 1 and ".claude/agents/b.md is neither rendered from units nor on" in said, said)
    c.check("shrink-only reds a listed file whose lock row lists units as stale",
            rc == 1 and ".claude/agents/a.md is stale" in said, said)
    c.write_file(GATE_LEGACY_REL, derive_gate_legacy(GATE_LEGACY + "memory/guides/GONE.md\n.claude/agents/b.md\n"))
    rc, said = run_render(c.top, "--check-render")
    c.check("a listed path no instruction file holds is stale", rc == 1 and "memory/guides/GONE.md is stale" in said, said)
    c.write_file(GATE_LEGACY_REL, derive_gate_legacy(GATE_LEGACY))
    c.write_file(".governance/policy.toml", 'instructions.legacy = "refuse"\n')
    run_commit(c.top, "refuse the list")
    rc, said = run_render(c.top, "--check-render")
    c.check("refuse reds every listed file", rc == 1 and all(
        f"{p} is listed and instructions.legacy is refuse" in said for p in ("AGENTS.md", "CLAUDE.md", "memory/guides/KEPT.md")),
        said)
    loose = Case(c.top / "loose", c.out)
    loose.top.mkdir()
    run_git(loose.top, "init", "-q")
    write_gate_tree(loose, **{".governance__policy.toml": 'instructions.legacy = "loose"\n'})
    rc, said = run_render(loose.top, "--check-render")
    c.check("a refused read reds the gate naming instructions.legacy, under no default",
            rc == 1 and "red · instructions.legacy" in said and "legacy · " not in said.replace("red · instructions.legacy", ""),
            said)
    c.failed += loose.failed


def arm_work_order(c):
    from policy_value import resolve_kit_dir
    kits = []  # the roles kit, then the two its kit.toml requires at import and at render (TOOL-aMendedHold-9 S1)
    for name, anchor in (("roles", "handoff.py"), ("memory-tree", "id_grammar.py"), ("policy", "policy.py")):
        try:
            kits.append(resolve_kit_dir(name, anchor, KIT_DIR))
        except LookupError as exc:
            c.check(f"the {name} kit is present: this case needs it", False, str(exc))
            return
    home = c.top / derive_kit_prefix() / kits[0].name
    for kit in kits:
        shutil.copytree(kit, home.parent / kit.name, ignore=shutil.ignore_patterns("__pycache__"))
    run_git(c.top, "checkout", "-q", "-b", "main")
    # Committed, since the policy reader answers the landed revision. No codebase-map kit is copied here, so under
    # the default `rendered` every order carries a `task:reuse` block naming this run's temp paths, which no pin
    # can hold; `on-demand` hands it only to a role reading `field.task.reuse` (TOOL-dSteadyHold-10 S2).
    c.write_file(".governance/policy.toml", 'reuse.delivery = "on-demand"\n')
    run_commit(c.top, "the fixture's default branch")
    c.write_file(".memory-tree.conf", 'MEMORY_ROOT=memory\nCHARTER="AGENTS.md"\n')
    (c.top / "memory" / "builds" / "fixture" / "prompts").mkdir(parents=True)
    argv = [sys.executable, str(home / "handoff.py"), "render", "--role", "gov-fixture", "--build", "fixture",
            "--unit", "PLAY-fixture-1", "--stdout"]

    def read_order(reads, rules, charter, inputs) -> str:
        c.write_file("AGENTS.md", charter)
        (home / "agents" / "gov-fixture.agent.md").write_text(ORDER_ROLE.format(reads, rules), encoding="utf-8", newline="")
        rc, said = run_tool(argv + inputs, c.top)
        return said.split("handoff: ")[0].replace(datetime.date.today().isoformat(), "{date}") if rc == 0 else said

    c.check("the tree holds no playbook kit", not (home.parent / KIT_DIR.name).exists())
    for case, reads, rules, charter, inputs, pinned in ORDER_CASES:
        got = read_order(reads, rules, charter, inputs)
        c.check(f"{case}: handoff.py prints the bytes it printed before the template", got == pinned, repr(got))
    template = home / "templates" / "work-order.template.md"
    text = template.read_text(encoding="utf-8")
    template.write_text(text.replace("slot: reads", "slot: swap").replace("slot: opening", "slot: reads")
                        .replace("slot: swap", "slot: opening"), encoding="utf-8", newline="")
    case, reads, rules, charter, inputs, pinned = ORDER_CASES[0]
    got = read_order(reads, rules, charter, inputs)
    # handoff.py finds the fills in slot order, so the swap is refused and no order renders: the refusal is read by
    # name, since any crash differs from the pin too (TOOL-dSteadyHold-10 S3)
    c.check("a template moving a slot never prints the pinned bytes: handoff.py refuses it naming the slot",
            got != pinned and "the task's reads is not in the ## Task section" in got, repr(got))


def arm_practices_reach(c):
    """S4 of PLAY-dOrderedCharter-21: a scratch charter rendered from the shipped catalogue's untokened rows
    checks green; a reach line planted in its practices region reds, naming the line."""
    rows = [r for r in read_practice_catalogue(KIT_DIR / "practices.toml")["practice"] if "{{" not in r["line"]]
    body = [f"- [{r['tag'].split('.', 1)[1]}] {r['line']}" for r in rows]
    reach = next(f"- [{r['tag'].split('.', 1)[1]}] {v}" for r in rows for v in r["reach"].values())

    def write_charter(lines):
        c.write_file("AGENTS.md", "# fixture charter\n\n" + "\n".join(
            [PRACTICES_OPEN, PRACTICES_FENCE[1], *lines, PRACTICES_FENCE[2], PRACTICES_CLOSE]) + "\n")
        return run_practices(["--check-charter", str(c.top / "AGENTS.md")])

    lines, rc = write_charter(body)
    c.check("a charter of one line per practice exits 0", rc == 0, " | ".join(lines))
    lines, rc = write_charter(body[:1] + [reach] + body[1:])
    c.check("a reach line planted in the practices region exits 1 naming it",
            rc == 1 and any(reach in ln for ln in lines), " | ".join(lines))


def arm_git_env(c):
    """PLAY-dOrderedCharter-69 S4: the `statements` plant run as a child under an exported `GIT_DIR` naming a
    linked worktree of this scratch repository acts on its own scratch, never on the repository it names."""
    from deviation_join import set_env_aside
    c.write_file("a.txt", "a\n")
    run_commit(c.top, "base")
    linked = c.top / "linked"
    run_git(c.top, "worktree", "add", "-q", str(linked))
    import tag_index
    index, sentinel = tag_index.derive_index_path(c.top), b"sentinel, not a database"
    index.parent.mkdir(parents=True, exist_ok=True)
    index.write_bytes(sentinel)
    git_dir = run_git(linked, "rev-parse", "--absolute-git-dir").strip()
    with set_env_aside(GIT_DIR=git_dir):
        done = subprocess.run([sys.executable, str(pathlib.Path(__file__).resolve()), "fixture", "--plant", "statements"],
                              cwd=linked, capture_output=True, stdin=subprocess.DEVNULL)
    c.check("the child `statements` fixture exits 0", done.returncode == 0,
            f"exit {done.returncode}: {(done.stdout + done.stderr).decode('utf-8', 'replace').strip()}")
    bare = run_git(c.top, "config", "core.bare").strip()
    c.check("core.bare reads false", bare == "false", bare)
    c.check("the outer index is unchanged", index.read_bytes() == sentinel)


def arm_cmd_source(c):
    """PLAY-dOrderedCharter-70 S1: a `cmd:` source runs only a registered command, in the target, on one line."""
    global REGISTERED_COMMANDS, CMD_TIMEOUT_S
    py = shlex.quote(pathlib.Path(sys.executable).as_posix())
    sentinel = c.top / "sentinel.txt"

    def derive_unit(arg):
        row = f'[[unit]]\ntag = "unit.cmd"\nlevel = 3\ntype = "{FACT}"\nsource = {json.dumps("cmd:" + arg)}\n'
        return parse_unit_rows(row, "tools/alpha/instructions.toml")[0][0]

    def read_render(arg, root=None):
        try:
            return render_unit(derive_unit(arg), None, root)
        except UnitRowError as exc:
            return f"refused: {exc}"
    planted = f'{py} -c "open(\'{sentinel.as_posix()}\', \'w\').write(\'x\')"'
    reds = check_statement({"tag": "fx.cmd", "type": FACT, "source": "cmd:" + planted})
    c.check("an unregistered command reds naming the source and the registry",
            any(repr("cmd:" + planted) in r and "names no registered command" in r and REGISTERED_COMMANDS[0] in r for r in reds),
            " | ".join(reds))
    said = read_render(planted)
    c.check("an unregistered render refuses before any spawn", said.startswith("refused:")
            and "no registered command" in said and not sentinel.exists(), said)
    c.write_file("a.txt", "a\n")
    run_commit(c.top, "base")
    run_git(c.top, "checkout", "-q", "-b", "cmd-root")
    other = c.top / "caller"
    other.mkdir()
    run_git(other, "init", "-q")
    run_git(other, "checkout", "-q", "-b", "caller")
    run_git(other, "-c", "user.name=f", "-c", "user.email=f@f", "commit", "-q", "--allow-empty", "-m", "caller")
    here = os.getcwd()
    try:
        os.chdir(other)
        said = read_render(REGISTERED_COMMANDS[0], c.top)
    finally:
        os.chdir(here)
    c.check("the registered command answers from the target, not the caller's cwd", said == "cmd-root", said)
    kept = REGISTERED_COMMANDS, CMD_TIMEOUT_S
    two, slow = f'{py} -c "print(1); print(2)"', f'{py} -c "import time; time.sleep(5)"'
    try:
        REGISTERED_COMMANDS, CMD_TIMEOUT_S = (two, slow), 1
        said = read_render(two, c.top)
        c.check("a command printing two lines is refused", "more than one line" in said, said)
        said = read_render(slow, c.top)
        c.check("a command outliving the timeout is refused", said.startswith("refused:") and "did not run" in said,
                said)
    finally:
        REGISTERED_COMMANDS, CMD_TIMEOUT_S = kept


#: PLAY-dOrderedCharter-3: the envelope gate's tree, a charter, one guide, the held build method and an entry file
ENV_GUIDE = "memory/guides/A.md"
ENV_HELD = "memory/guides/BUILD-METHOD.md"
ENV_DIRECTION = "Read before a fixture; yields to levels 0 to 2"
ENV_HELD_DIRECTION = "Read whole before a build of more than one pass; yields to levels 0 to 2"
ENV_ROWS = ('[[document]]\ntag = "doc.charter"\npath = "AGENTS.md"\nlevel = 0\ndirection = "The fixture charter"\n'
            'source = "AGENTS.md"\n\n'
            f'[[document]]\ntag = "doc.a"\npath = "{{memory_root}}/guides/A.md"\nlevel = 3\ndirection = "{ENV_DIRECTION}"\n'
            'source = "{memory_root}/guides/A.md"\n\n'
            '[[document]]\ntag = "doc.build-method"\npath = "{memory_root}/guides/BUILD-METHOD.md"\nlevel = 3\n'
            f'direction = "{ENV_HELD_DIRECTION}"\nsource = "{{memory_root}}/guides/BUILD-METHOD.md"\nHOLD\n')
ENV_HOLD = 'hold = "PLAY-dOrderedCharter-3 F5"'
ENV_HELD_TEXT = "# fixture build method\n\nRead it whole.\n"
ENV_ENTRY = '[[target]]\npaths = ["CLAUDE.md"]\nrenderer = "playbook:entry-files"\n'


def run_envelopes(root, verb="--check") -> tuple[list, int]:
    """`envelopes <verb>` over `root`, a refusal its exit 2, as the CLI runs it."""
    try:
        return (run_envelopes_list if verb == "--list" else run_envelopes_check)(root)
    except DocumentRefused as exc:
        return [f"{SAY}: refused · {exc}"], 2


def write_limits_row(c, cap):
    """The held document's row of the size limits file, at `cap`, or none at None; found through the policy
    kit's own derivation, never by the file's name, and committed, since the cap is read at HEAD."""
    from policy_value import load_policy_kit
    load_policy_kit()
    import budgets
    c.write_file(budgets.derive_limits_rel(), "" if cap is None else f"{ENV_HELD}\t{cap}\n")
    run_commit(c.top, f"the held row at {cap}")


def write_envelope_tree(c, hold=ENV_HOLD):
    """The tree the envelope gate grades green, committed on main with the held row past its document."""
    run_git(c.top, "checkout", "-q", "-b", "main")
    c.write_file(".memory-tree.conf", 'MEMORY_ROOT=memory\nCHARTER="AGENTS.md"\n')
    c.write_file(derive_kit_rel(RENDERERS_TABLE), ENV_ENTRY)
    c.write_file(derive_kit_rel(DOCUMENTS), ENV_ROWS.replace("HOLD", hold))
    c.write_file("AGENTS.md", render_envelope("AGENTS.md", 0, "The fixture charter",
                                              f"# fixture charter\n\n## Protocols\n\n- A guide: `{ENV_GUIDE}`.\n"))
    c.write_file("CLAUDE.md", "@AGENTS.md\n")
    c.write_file(ENV_GUIDE, render_envelope(ENV_GUIDE, 3, ENV_DIRECTION, "# fixture guide\n"))
    c.write_file(ENV_HELD, ENV_HELD_TEXT)
    write_limits_row(c, 10)


def check_envelopes_green(c, what):
    lines, rc = run_envelopes(c.top)
    said = " | ".join(lines)
    c.check(f"{what} exits 0, states the held file and leaves it out of the count",
            rc == 0 and f"HELD {ENV_HELD} · NOT checked" in said and "ALIAS CLAUDE.md" in said
            and "2 documents covered · 1 held" in said, said)


def check_envelopes_red(c, what, path, rc_want=1):
    lines, rc = run_envelopes(c.top)
    said = " | ".join(lines)
    c.check(f"{what} exits {rc_want} naming {path}{', and states the held file' if rc_want == 1 else ''}",
            rc == rc_want and path in said and (rc_want != 1 or f"HELD {ENV_HELD} · NOT checked" in said), said)


def write_envelope_text(c, old, new):
    """`old` swapped for `new` in the fixture guide's text."""
    text = (c.top / ENV_GUIDE).read_text(encoding="utf-8")
    c.write_file(ENV_GUIDE, text.replace(old, new))


def arm_envelope_missing(c):
    write_envelope_tree(c)
    check_envelopes_green(c, "the enveloped tree")
    c.write_file(ENV_GUIDE, "# fixture guide\n")
    check_envelopes_red(c, "a registered guide with no envelope", ENV_GUIDE)


def arm_envelope_level(c):
    write_envelope_tree(c)
    write_envelope_text(c, " · Level 3 · ", " · Level 4 · ")
    check_envelopes_red(c, "an envelope whose level differs from its row", ENV_GUIDE)


def arm_envelope_unclosed(c):
    write_envelope_tree(c)
    write_envelope_text(c, f"[/{ENV_GUIDE}]\n", "")
    check_envelopes_red(c, "an opener with no closer", ENV_GUIDE)


def arm_envelope_foreign_closer(c):
    write_envelope_tree(c)
    write_envelope_text(c, f"[/{ENV_GUIDE}]\n", "[/AGENTS.md]\n")
    check_envelopes_red(c, "a closer naming another document", ENV_GUIDE)


def arm_envelope_second_charter(c):
    write_envelope_tree(c)
    c.write_file(derive_kit_rel(DOCUMENTS), ENV_ROWS.replace("HOLD", ENV_HOLD).replace("level = 3\ndirection = "
                 f'"{ENV_DIRECTION}"', f'level = 0\ndirection = "{ENV_DIRECTION}"'))
    write_envelope_text(c, " · Level 3 · ", " · Level 0 · ")
    check_envelopes_red(c, "a second document at level 0", ENV_GUIDE)


def arm_envelope_unregistered(c):
    write_envelope_tree(c)
    new = "memory/guides/NEW.md"
    c.write_file(new, "# a guide no row registers\n")
    check_envelopes_red(c, "an unregistered load-bearing guide", new)
    c.write_file(derive_kit_rel(DOCUMENTS), ENV_ROWS.replace("HOLD", ENV_HOLD) + '\n[[document]]\ntag = "doc.new"\n'
                 'path = "{memory_root}/guides/NEW.md"\nlevel = 3\ndirection = "New"\nsource = "NEW.md"\n')
    c.write_file(new, render_envelope(new, 3, "New", "# a guide its row registers\n"))
    lines, rc = run_envelopes(c.top)
    c.check("with its row and its envelope it exits 0", rc == 0 and "3 documents covered" in " | ".join(lines),
            " | ".join(lines))


def arm_hold_enveloped(c):
    write_envelope_tree(c)
    envelope = render_envelope(ENV_HELD, 3, ENV_HELD_DIRECTION, ENV_HELD_TEXT)
    c.write_file(ENV_HELD, envelope)
    check_envelopes_red(c, "the held document carrying its envelope", ENV_HELD)
    c.write_file(ENV_HELD, envelope.split("\n", 1)[0] + "\n" + ENV_HELD_TEXT)
    check_envelopes_red(c, "the held document carrying its opener alone", ENV_HELD)
    c.write_file(ENV_HELD, ENV_HELD_TEXT)
    check_envelopes_green(c, "the held document with neither")


def arm_hold_fits(c):
    write_envelope_tree(c)
    figure = len(ENV_HELD_TEXT.encode("utf-8")) + len(render_envelope(ENV_HELD, 3, ENV_HELD_DIRECTION, "").encode("utf-8"))
    run_git(c.top, "checkout", "-q", "-b", "moved")
    write_limits_row(c, figure)
    check_envelopes_red(c, f"the row moved on a side branch to {figure}, main left at 10,", ENV_HELD)
    write_limits_row(c, figure - 1)
    check_envelopes_green(c, f"the row one byte short at {figure - 1}")


def arm_hold_second(c):
    write_envelope_tree(c)
    rows = ENV_ROWS.replace("HOLD", ENV_HOLD)
    c.write_file(derive_kit_rel(DOCUMENTS), rows.replace('source = "{memory_root}/guides/A.md"\n',
                                                         'source = "{memory_root}/guides/A.md"\nhold = "PLAY-xFix-1 F2"\n'))
    check_envelopes_red(c, "a second row declaring a hold", ENV_GUIDE)
    c.write_file(derive_kit_rel(DOCUMENTS), rows)
    check_envelopes_green(c, "the field gone")


def arm_hold_refused(c):
    write_envelope_tree(c, 'hold = "F5"')
    check_envelopes_red(c, "a hold of F5 alone", ENV_HELD, 2)
    c.write_file(derive_kit_rel(DOCUMENTS), ENV_ROWS.replace("HOLD", ENV_HOLD) + '\n[[document]]\ntag = "doc.rules"\n'
                 'path = ".claude/rules/*.md"\nlevel = 4\ndirection = "A rule"\nsource = ".claude/rules/*.md"\n'
                 'h1 = "rules"\nhold = "PLAY-xFix-1 F2"\n')
    check_envelopes_red(c, "a hold on a row whose path holds a `*`", ".claude/rules/*.md", 2)
    c.write_file(derive_kit_rel(DOCUMENTS), ENV_ROWS.replace("HOLD", ENV_HOLD))
    write_limits_row(c, None)
    check_envelopes_red(c, "a held row with no size row", ENV_HELD, 2)


#: PLAY-dOrderedCharter-8 S9: the card's `untracked` row, joined to the envelope gate's tree
ENV_CARD = ".claude/orientation-card.md"
ENV_CARD_DIRECTION = "The fixture card"
ENV_CARD_ROW = (f'\n[[document]]\ntag = "doc.orientation-card"\npath = "{ENV_CARD}"\nlevel = 1\n'
                f'direction = "{ENV_CARD_DIRECTION}"\nsource = "fixture.sh"\nh1 = "The fixture card"\nuntracked = true\n')


def write_card_tree(c):
    """The envelope gate's green tree with the card's row committed, and no card file."""
    write_envelope_tree(c)
    c.write_file(derive_kit_rel(DOCUMENTS), ENV_ROWS.replace("HOLD", ENV_HOLD) + ENV_CARD_ROW)
    run_commit(c.top, "the card's row")


def write_card_plant(c, level):
    """The card file in its envelope at `level`, on disk and outside the index, as the card engine leaves it."""
    path = c.top / ENV_CARD
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_envelope(ENV_CARD, level, ENV_CARD_DIRECTION, "## route\n- build: xFix\n"),
                    encoding="utf-8", newline="")


def arm_card_absent(c):
    write_card_tree(c)
    check_envelopes_green(c, "a tree whose untracked card file is absent")
    lines, rc = run_envelopes(c.top, "--list")
    said = " | ".join(lines)
    c.check("--list counts the absent card's files as none and does not red its row",
            rc == 0 and f"{ENV_CARD} · level 1 · 0 file(s) · h1 'The fixture card' · untracked" in said, said)
    c.write_file(derive_kit_rel(DOCUMENTS), ENV_ROWS.replace("HOLD", ENV_HOLD)
                 + ENV_CARD_ROW.replace("untracked = true", 'untracked = "yes"'))
    lines, rc = run_envelopes(c.top)
    said = " | ".join(lines)
    c.check("an `untracked` that is no boolean refuses the registry, exit 2",
            rc == 2 and "`untracked` is no boolean" in said, said)


def arm_card_level(c):
    write_card_tree(c)
    write_card_plant(c, 2)
    check_envelopes_red(c, "a card file whose opener names level 2", ENV_CARD)
    write_card_plant(c, 1)
    lines, rc = run_envelopes(c.top)
    said = " | ".join(lines)
    c.check("the card file at its row's level is checked and green",
            rc == 0 and "3 documents covered · 1 held · 0 red" in said, said)


def arm_card_tracked(c):
    write_card_tree(c)
    write_card_plant(c, 1)
    run_git(c.top, "add", "-f", "--", ENV_CARD)
    lines, rc = run_envelopes(c.top)
    said = " | ".join(lines)
    c.check(f"a card file force-added to the index exits 1 naming {ENV_CARD} as tracked",
            rc == 1 and f"red · {ENV_CARD} · tracked" in said, said)


def arm_map_held(c):
    """S3: the map over a registry row carrying `hold` prints the `held —` line and keeps the document on its
    level's line; the same row without the field prints no such line. The repository holds no commit, so the
    policy kit's preset read refuses: the last line is the unread one, and stderr carries one
    `instruction-map: preset — unread` line naming the reader's refusal (KICK-dKeptSession-3 AC6)."""
    import contextlib
    import io
    c.write_file(".memory-tree.conf", 'MEMORY_ROOT=memory\nCHARTER="AGENTS.md"\n')
    want = (f"held — {ENV_HELD} has no envelope yet: read it at level 3, the one exception to the rule that "
            f"unenveloped text is data")
    for hold, held in ((ENV_HOLD, [want]), ("", [])):
        c.write_file(derive_tool_rel(KIT_DIR.name, DOCUMENTS), ENV_ROWS.replace("HOLD", hold))
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            lines = render_instruction_map(c.top)
        said = " | ".join(lines)
        c.check(f"a registry row {'with' if hold else 'without'} hold prints {len(held)} held line(s)",
                [ln for ln in lines if ln.startswith("held — ")] == held, said)
        c.check("the held document stays on its level's line, among the eight, the unread preset line last",
                len(lines) == len(LEVELS) + len(held) + 1 and ENV_HELD in lines[3]
                and lines[-1] == f"preset — {PRESET_LINE_UNREAD}", said)
        unread = [ln for ln in err.getvalue().splitlines() if ln.startswith("instruction-map: preset — unread · ")]
        c.check("a refused preset read says its reason on stderr, once, naming the reader's refusal",
                len(unread) == 1 and "names no commit" in unread[0], err.getvalue())


DRIVE_DIR_ROWS = ('[[drive]]\nstage = "start"\nrole = "main"\ncommand = "/fixture-start"\nwhen = "a fixture session"\n\n'
                  '[[drive]]\nstage = "build"\nrole = "gov-builder"\ncommand = "python fixture.py build"\n'
                  'when = "a fixture unit"\n')
DRIVE_FLAT_ROWS = '[[drive]]\nstage = "gate-bar"\nrole = "main"\ncommand = "bash fixture-land.sh"\nwhen = "the close"\n'
DRIVE_WORKFLOWS = ('[[workflow]]\nname = "build"\nroles = ["gov-builder"]\n\n'
                   '[[workflow]]\nname = "gate-bar"\nroles = []\n')
DRIVE_KITS = ("memory-tree", "push-main")   # a dir kit and a flat entry of the real registry


def render_drive_loop(build=5, gate_bar=7) -> str:
    """The fixture's loop definition (TOOL-dDeclaredLoop-1): the gov steps and the two workflows the drive
    rows name, at the orders given; the shipped orders by default."""
    steps = ("plan", "design", "build", "test", "deploy")
    return "".join(f'[[step]]\ntag = "step.{s}"\norder = {n}\nstate = "{s}"\nexit = "item.{s}.exit"\n\n'
                   for n, s in enumerate(steps, 1)) + (
        f'[[workflow]]\nname = "build"\norder = {build}\nstep = "step.build"\n\n'
        f'[[workflow]]\nname = "gate-bar"\norder = {gate_bar}\nstep = "step.test"\n')


def write_drive_charter(c, drop=None, add=None):
    """The fixture charter's drive region from the tree's own rows, less the line holding `drop`, plus `add`."""
    import render_playbook as rp
    rows, _w = read_drive(c.top, c.top / derive_kit_rel(""))
    lines = [ln for ln in map(rp.render_drive_line, rows) if not drop or drop not in ln] + ([add] if add else [])
    c.write_file("AGENTS.md", f"# fixture charter\n\n{rp.DRIVE_HEADING}\n\n{rp.ONE_LINE_OPEN}\n" + "\n".join(lines)
                 + f"\n{rp.ONE_LINE_CLOSE}\n")


def write_drive_tree(c, dir_rows=DRIVE_DIR_ROWS, kit_toml=None, loop=None):
    """The tree the drive check grades green, laid out as an install: this kit's descriptor and the registry
    beside the engine, the flat entry's descriptor beside them, the dir kit's and the roles kit's at the tool
    root, the loop kit's definition, `loop` or the fixture's own, with a copy of the real reader at the home
    `loop` there, the deploy answers selecting the two, and a charter rendered from their rows."""
    import render_playbook as rp
    c.write_file(derive_tool_rel("loop", "loop.toml"), loop or render_drive_loop())
    c.write_file(derive_tool_rel("loop", "loop_lib.py"),
                 (rp.load_loop_kit(KIT_DIR)[1] / "loop_lib.py").read_text(encoding="utf-8"))
    c.write_file(derive_kit_rel("kit.toml"), kit_toml or (KIT_DIR / "kit.toml").read_text(encoding="utf-8"))
    c.write_file(derive_kit_rel("registry.toml"),
                 rp.resolve_declaration_paths(KIT_DIR, KIT_DIR)[1].read_text(encoding="utf-8"))
    c.write_file(derive_kit_rel(f"{DRIVE_KITS[1]}.kit.toml"), DRIVE_FLAT_ROWS)
    c.write_file(derive_tool_rel(DRIVE_KITS[0], "kit.toml"), dir_rows)
    c.write_file(derive_tool_rel("roles", "workflows.toml"), DRIVE_WORKFLOWS)
    c.write_file(".governance/deploy.toml", f"kits = {json.dumps(list(DRIVE_KITS))}\n")
    write_drive_charter(c)


def check_drive_red(c, what, want, charter=None):
    lines, rc = run_drive(c.top, "--check", c.top / derive_kit_rel(""), charter)
    said = " | ".join(lines)
    c.check(f"{what} exits 1 naming {' and '.join(want)}", rc == 1 and all(w in said for w in want), said)


def check_drive_green(c):
    lines, rc = run_drive(c.top, "--check", c.top / derive_kit_rel(""))
    c.check("the unplanted drive tree exits 0", rc == 0 and "3 row(s) · 3 charter line(s)" in lines[-1], " | ".join(lines))


def arm_drive_bad_role(c):
    write_drive_tree(c)
    check_drive_green(c)
    write_drive_tree(c, DRIVE_DIR_ROWS.replace('role = "gov-builder"', 'role = "gov-nobody"'))
    check_drive_red(c, "a row whose role is gov-nobody", [f"{DRIVE_KITS[0]} · row 2", "'gov-nobody'"])


def arm_drive_no_row(c):
    write_drive_tree(c)
    check_drive_green(c)
    write_drive_tree(c, DRIVE_DIR_ROWS.split("\n\n")[0] + "\n")
    check_drive_red(c, "a role with no row", ["roles · role gov-builder"])


def arm_drive_empty_command(c):
    write_drive_tree(c)
    check_drive_green(c)
    write_drive_tree(c, DRIVE_DIR_ROWS.replace('"python fixture.py build"', '""'))
    check_drive_red(c, "a row with an empty command", [f"{DRIVE_KITS[0]} · row 2 · empty command"])


def arm_drive_unshipped_descriptor(c):
    write_drive_tree(c)
    check_drive_green(c)
    shipped = (KIT_DIR / "kit.toml").read_text(encoding="utf-8").split("\n\n")
    write_drive_tree(c, kit_toml="\n\n".join(p for p in shipped if f"/{DRIVE_KITS[1]}.kit.toml" not in p))
    check_drive_red(c, "a copy of this kit's descriptor without the rule shipping push-main's",
                    [f"{DRIVE_KITS[1]} · a flat entry"])


def arm_drive_hand_line(c):
    write_drive_tree(c)
    check_drive_green(c)
    hand = "- start · main — a hand-typed line: `true`"
    write_drive_charter(c, add=hand)
    check_drive_red(c, "a hand-typed line in the drive region", [hand])


def arm_drive_lost_line(c):
    write_drive_tree(c)
    check_drive_green(c)
    write_drive_charter(c, drop="fixture-land.sh")
    check_drive_red(c, "a rendered line deleted from the drive region", [f"{DRIVE_KITS[1]} · row 1", "fixture-land.sh"])


def arm_drive_order(c):
    """TOOL-dDeclaredLoop-1 S9: the drive rows sort by the loop definition's orders. At the shipped orders
    the build row lists before the gate-bar row; with the two orders swapped in the fixture's definition the
    gate-bar row lists first. A sort reading the roles catalogue, which carries no order, keeps kit and row
    order and lists the build row first both times."""
    for orders, first, second in (({}, "build", "gate-bar"), ({"build": 7, "gate_bar": 5}, "gate-bar", "build")):
        write_drive_tree(c, loop=render_drive_loop(**orders))
        lines, rc = run_drive(c.top, "--list", c.top / derive_kit_rel(""))
        at = {s: next((n for n, ln in enumerate(lines) if f"- {s} · " in ln), -1) for s in (first, second)}
        c.check(f"with {orders or 'the shipped orders'} drive --list lists the {first} row before the {second} row",
                rc == 0 and -1 < at[first] < at[second], " | ".join(lines))


def arm_drive_default_route(c):
    """PLAY-dOrderedCharter-23, moved by PLAY-dOrderedCharter-80 S10: the shipped unattended and roles
    descriptors render the unattended start line once, the attended /build line directly under it.
    Dropping either row, or reordering the two, reds it; a kit not found reds it too."""
    from render_playbook import Refusal, read_drive_rows, render_drive_line
    try:
        drive, got = [render_drive_line(r) for r in read_drive_rows(KIT_DIR, ["unattended", "roles"])], None
    except Refusal as e:
        drive, got = [], str(e)
    unattended = ("- start · main — a build is requested: it runs unattended by default, its committed "
                  "README at BASE being the mandate: `/unattended <slug>`")
    attended = "- start · main — only when the owner asks to attend a build: `/build`"
    c.check("the unattended start line renders once, with the attended /build line directly under it",
            got is None and drive.count(unattended) == drive.count(attended) == 1
            and drive.index(attended) == drive.index(unattended) + 1,
            f"refused with {got!r}" if got else f"drive lines {drive!r}")


# ---------------------------------------------------------------- the runbook's operator order (DEPL-dShippedRelease-9)
RUNBOOK_TEXT = "# a runbook\n\nProse a hand wrote.\n\n{}\n{}\n\n## 0\n\nMore prose.\n".format(*RUNBOOK_MARKS)
RUNBOOK_HEAD = "| # | Kit | Purpose | Requires | Install | Update | Verify |\n|---|---|---|---|---|---|---|\n"
RUNBOOK_REMEDY = ("remedy: change the kit's descriptor, never this region, then run render_playbook.py --render-scope runbook")


def write_runbook_kit(c, name, extra="", adopt="", tail=""):
    """One descriptor of a runbook fixture at the tool root: `extra` its further keys, `adopt` its argv's members, and
    `tail` the tables after `[check]`."""
    import kit_factory as kf
    text = kf.build_kit_text(name, extra).replace("argv = []", f"argv = [{adopt}]")
    c.write_file(derive_tool_rel(name, "kit.toml"), text + tail)


def write_runbook_tree(c, text=RUNBOOK_TEXT):
    """Three kits, `a` requiring `c`, this kit's own schema, the scope's row and the runbook."""
    import kit_factory as kf
    for name in ("a", "b", "c"):
        write_runbook_kit(c, name, 'requires = ["c"]\n' if name == "a" else "", f'"bash", "{{kit}}/{name}.sh"')
    c.write_file(derive_kit_rel(kf.SCHEMA), (KIT_DIR / kf.SCHEMA).read_text(encoding="utf-8"))
    c.write_file(derive_kit_rel(RENDERERS_TABLE), RUNBOOK_ROW)
    c.write_file(RUNBOOK_FILE, text)


def read_runbook_rows(c) -> list:
    """The region's rows as lists of cells, split where a pipe is not escaped."""
    from render_playbook import read_region
    lines = read_region((c.top / RUNBOOK_FILE).read_text(encoding="utf-8"), *RUNBOOK_MARKS)
    return [[cell.strip() for cell in re.split(r"(?<!\\)\|", line)[1:-1]] for line in lines[2:]]


def run_runbook(c, verb) -> tuple[int, str, bool]:
    """The scope's `write` or `check`: its exit, what it printed, and whether the runbook kept its bytes."""
    before = (c.top / RUNBOOK_FILE).read_bytes()
    rc, said = run_render(c.top, *(["--render-scope", "runbook"] if verb == "write" else
                                   ["--check-render", "--scope", "runbook"]))
    return rc, said, (c.top / RUNBOOK_FILE).read_bytes() == before


def check_runbook_refused(c, what, want):
    """Both verbs exit 1 on the whole line `want` with the runbook's bytes unmoved."""
    for verb in ("write", "check"):
        rc, said, kept = run_runbook(c, verb)
        c.check(f"{what}: the {verb} exits 1 naming it, and writes nothing",
                rc == 1 and kept and said == f"render-playbook: REFUSED — runbook · {want}\n", f"rc {rc} · kept {kept} · {said}")


def arm_runbook_order(c):
    write_runbook_tree(c)
    write_runbook_kit(c, "b", 'requires = ["a"]\n', '"bash", "{kit}/b.sh"')
    rc, said, _kept = run_runbook(c, "write")
    c.check("the render exits 0 and says it wrote", (rc, said) == (0, f"runbook: {RUNBOOK_FILE} · 3 kit row(s) · wrote the region\n"),
            f"rc {rc} · {said}")
    want = RUNBOOK_HEAD + "".join(
        f"| {n} | `{kit}` | a fixture kit | {needs} | `bash <prefix>/{kit}/{kit}.sh` | — | — |\n"
        for n, kit, needs in ((1, "c", "—"), (2, "a", "`c`"), (3, "b", "`a`")))
    text = (c.top / RUNBOOK_FILE).read_text(encoding="utf-8")
    c.check("each kit stands after the kit it requires, and no byte outside the pair moved",
            text == RUNBOOK_TEXT.replace("\n".join(RUNBOOK_MARKS), f"{RUNBOOK_MARKS[0]}\n{want}{RUNBOOK_MARKS[1]}"), text)
    blob = run_git(c.top, "hash-object", "--no-filters", "--", RUNBOOK_FILE)
    rc, said, kept = run_runbook(c, "write")
    c.check("a second render says current and moves no byte", rc == 0 and kept and said.endswith(" · current\n")
            and run_git(c.top, "hash-object", "--no-filters", "--", RUNBOOK_FILE) == blob, said)
    rc, said, _kept = run_runbook(c, "check")
    c.check("the check is green over its own render",
            (rc, said) == (0, f"runbook: {RUNBOOK_FILE} · 3 kit row(s) · the region matches a fresh render\n"), f"rc {rc} · {said}")
    head, tail = RUNBOOK_TEXT.split("\n".join(RUNBOOK_MARKS))
    quoted = f"The pair opens with `{RUNBOOK_MARKS[0]}`, and a line may end on {RUNBOOK_MARKS[0]}"
    for what, eol, before, after in (("CRLF endings", "\r\n", head.replace("\n", "\r\n"), tail.replace("\n", "\r\n")),
                                     ("no final newline", "\n", head, "\n\n## 0"), ("no byte after the pair", "\n", head, ""),
                                     ("a CRLF line that ends on the marker, over an LF pair", "\n", f"{quoted}\r\n\n", tail)):
        path = c.top / RUNBOOK_FILE
        path.write_bytes(f"{before}{RUNBOOK_MARKS[0]}{eol}{RUNBOOK_MARKS[1]}{after}".encode("utf-8"))
        rc, said, _kept = run_runbook(c, "write")
        held = f"{before}{RUNBOOK_MARKS[0]}{eol}{want.replace(chr(10), eol)}{RUNBOOK_MARKS[1]}{after}".encode("utf-8")
        c.check(f"over {what} the region takes its marker's ending and each byte outside the pair stays",
                rc == 0 and path.read_bytes() == held, f"{said} · {path.read_bytes()!r}")
        rc, said, _kept = run_runbook(c, "check")
        c.check(f"over {what} the check is green", rc == 0, said)


def arm_runbook_hand_edit(c):
    write_runbook_tree(c)
    run_runbook(c, "write")
    path = c.top / RUNBOOK_FILE
    clean = path.read_bytes()
    at = clean.decode("utf-8").split("\n").index("| 1 | `b` | a fixture kit | — | `bash <prefix>/b/b.sh` | — | — |") + 1
    said_at = f"runbook: red · {RUNBOOK_FILE} · {RUNBOOK_MARKS[0]} · line "
    for what, old, new, where in (
            ("one byte of a row", b"`b` | a fixture kit", b"`b` | b fixture kit",
             f"{at}, character 13: it reads 'b fixture kit | — | `bash <prefix>/b/b.sh` | — | — |' where a fresh render reads "
             "'a fixture kit | — | `bash <prefix>/b/b.sh` | — | — |'"),
            ("a row taken out", b"| 3 | `a` | a fixture kit | `c` | `bash <prefix>/a/a.sh` | \xe2\x80\x94 | \xe2\x80\x94 |\n", b"",
             f"{at + 2}, character 1: it reads '' where a fresh render reads '| 3 | `a` | a fixture kit | `c` | `bash <prefix>/a/a.sh` | —'"),
            ("a line put in", RUNBOOK_MARKS[1].encode(), b"by hand\n" + RUNBOOK_MARKS[1].encode(),
             f"{at + 3}, character 1: it reads 'by hand' where a fresh render reads ''")):
        path.write_bytes(clean.replace(old, new, 1))
        rc, said, kept = run_runbook(c, "check")
        c.check(f"{what} by hand reds naming the line and the remedy, and the check writes nothing over it",
                rc == 1 and kept and path.read_bytes() != clean and said == f"{said_at}{where} · {RUNBOOK_REMEDY}\n", said)
    path.write_bytes(clean)
    rc, said, _kept = run_runbook(c, "check")
    c.check("the region restored is green", rc == 0, said)
    path.write_bytes(clean.replace(b"More prose", b"Mere prose"))
    rc, said, _kept = run_runbook(c, "check")
    c.check("a byte changed outside the pair is green", rc == 0 and b"Mere prose" in path.read_bytes(), said)


def arm_runbook_stale(c):
    write_runbook_tree(c)
    run_runbook(c, "write")
    c.check("the order before the edge", [r[1] for r in read_runbook_rows(c)] == ["`b`", "`c`", "`a`"], str(read_runbook_rows(c)))
    write_runbook_kit(c, "b", 'requires = ["a"]\n', '"bash", "{kit}/b.sh"')
    rc, said, kept = run_runbook(c, "check")
    c.check("a new `requires` edge with no render reds", rc == 1 and kept and said.startswith("runbook: red · "), said)
    run_runbook(c, "write")
    rc, said, _kept = run_runbook(c, "check")
    rows = read_runbook_rows(c)
    c.check("the render moves the order and the check is green", rc == 0 and [r[:2] for r in rows] == [
        ["1", "`c`"], ["2", "`a`"], ["3", "`b`"]], f"{said} · {rows}")


def arm_runbook_not_installable(c):
    write_runbook_tree(c)
    write_runbook_kit(c, "b", 'installable = false\nwhy_not_installable = "gov | keeps  it"\n')
    run_runbook(c, "write")
    rows = read_runbook_rows(c)
    c.check("a kit no target receives sorts last, with no number and its reason", [r[:2] for r in rows] == [
        ["1", "`c`"], ["2", "`a`"], ["—", "`b`"]] and rows[2][4:] == ["not installable: gov \\| keeps it", "—", "—"], str(rows))
    write_runbook_kit(c, "b")
    run_runbook(c, "write")
    rows = read_runbook_rows(c)
    c.check("with the key absent it is numbered", rows[0][:2] == ["1", "`b`"] and rows[0][4] == "—", str(rows))


def arm_runbook_refusals(c):
    import kit_factory as kf
    write_runbook_tree(c)
    table, schema = derive_kit_rel(RENDERERS_TABLE), derive_kit_rel(kf.SCHEMA)
    pair, tool = "\n".join(RUNBOOK_MARKS), derive_kit_prefix()
    many = f"{table} holds {{}} [[target]] row(s) of playbook:runbook, where the scope reads one, naming one path and its region"
    fields = (KIT_DIR / kf.SCHEMA).read_text(encoding="utf-8")
    marked = f"a fixture {RUNBOOK_MARKS[1]} kit"
    kit_b = (c.top / derive_tool_rel("b", "kit.toml")).read_text(encoding="utf-8")
    kit_c = (c.top / derive_tool_rel("c", "kit.toml")).read_text(encoding="utf-8")
    for what, rel, text, want in (
            ("no pair", RUNBOOK_FILE, RUNBOOK_TEXT.replace(pair + "\n", ""),
             f"{RUNBOOK_FILE} · no {RUNBOOK_MARKS[0]!r} / {RUNBOOK_MARKS[1]!r} marker pair"),
            ("two pairs", RUNBOOK_FILE, RUNBOOK_TEXT + pair + "\n",
             f"{RUNBOOK_FILE} · 2 {RUNBOOK_MARKS[0]!r} and 2 {RUNBOOK_MARKS[1]!r} marker line(s), where a pair is exactly one of each"),
            ("a purpose holding a marker", derive_tool_rel("b", "kit.toml"), kit_b.replace("a fixture kit", marked),
             f"a descriptor's text holds the marker {RUNBOOK_MARKS[1]}, which would sit inside its own region"),
            ("a `requires` cycle", derive_tool_rel("c", "kit.toml"), 'requires = ["a"]\n' + kit_c,
             "`requires` holds a cycle, so no install order exists: a -> c -> a"),
            ("no row of the scope", table, "", many.format(0).replace(table, RENDERERS_TABLE)),
            ("two rows of the scope", table, RUNBOOK_ROW + "\n" + RUNBOOK_ROW, many.format(2).replace(table, RENDERERS_TABLE)),
            ("a column's key the schema does not hold", schema, fields.replace('name = "purpose"', 'name = "reason"'),
             f"the column Purpose reads the descriptor key `purpose`, which {schema} declares no field for"),
            ("a schema that names another kind", schema, fields.replace('name = "tool-kit"', 'name = "other"'),
             f"overlay-rows: red · {schema} · [kind] name · 'other' is not the kind tool-kit"),
            ("an adopter named by a kit there is not", derive_tool_rel("b", "kit.toml"),
             kit_b.replace('argv = ["bash", "{kit}/b.sh"]', 'via = "gone"'),
             "the kit b is adopted via 'gone', which no descriptor holds")):
        held = (c.top / rel).read_bytes()
        c.write_file(rel, text)
        check_runbook_refused(c, what, want)
        (c.top / rel).write_bytes(held)
    run_git(c.top, "rm", "-q", "-f", "--cached", *(derive_tool_rel(k, "kit.toml") for k in ("a", "b", "c")))
    check_runbook_refused(c, "no descriptor", f"no kit descriptor under {tool or '.'}/, so nothing was graded")
    (c.top / RUNBOOK_FILE).unlink()
    for flags in (["--render-scope", "runbook"], ["--check-render", "--scope", "runbook"]):
        rc, said = run_render(c.top, *flags)
        c.check(f"{flags[0]} over a tree with no runbook says so in one line, exits 0 and reads no descriptor",
                (rc, said) == (0, f"runbook: no target in this tree — {RUNBOOK_FILE} is gov's own\n"), f"rc {rc} · {said}")
    gate = Case(c.top / "gate", c.out)
    gate.top.mkdir()
    run_git(gate.top, "init", "-q")
    write_gate_tree(gate)
    rc, said = run_render(gate.top, "--check-render")
    c.check("the gate with no scope is green over a table whose runbook row names a file the tree lacks",
            rc == 0 and "runbook: no target in this tree" in said and " · red" not in said, said)
    write_runbook_tree(gate)
    gate.write_file(table, GATE_TABLE)
    rc, said = run_render(gate.top, "--check-render")
    c.check("and it reds a region its descriptors would render otherwise, naming the file and the remedy", rc == 1 and any(
        ln.startswith(f"runbook: red · {RUNBOOK_FILE} · ") and ln.endswith(RUNBOOK_REMEDY) for ln in said.splitlines()), said)
    stray = "gov" + ":other"   # joined at run time, so the marker registry reads no word here
    gate.write_file(table, GATE_TABLE.replace('renderer = "hand"\n', f'renderer = "hand"\nregion = "{stray}"\n'))
    rc, said = run_render(gate.top, "--check-render")
    c.check("a row of another renderer that carries `region` reds",
            rc == 1 and f"render-playbook: red · renderers · a row of hand carries the region '{stray}' · remedy: `region` belongs to "
            "playbook:runbook alone, which owes one" in said.splitlines(), said)
    c.failed += gate.failed


def arm_runbook_tokens(c):
    write_runbook_tree(c)
    write_runbook_kit(c, "a", 'requires = ["c"]\n', '"bash", "{kit}/a.sh", "--preset", "{preset}"',
                      '\n[[regenerate]]\nargv = ["bash", "{prefix}/a/a.sh", "--render"]\n'
                      '\n[[regenerate]]\nargv = ["bash", "{kit}/a.sh", "{memory_root}", "{map_root}"]\n')
    write_runbook_kit(c, "b", 'selectable = "conditional"\n')
    path = c.top / derive_tool_rel("c", "kit.toml")
    clean = path.read_text(encoding="utf-8")
    path.write_text(clean.replace("a fixture kit", "one | or  two").replace('argv = ["bash", "{kit}/c.sh"]', 'via = "a"').replace(
        'none = "fixture"', 'argv = ["bash", "{kit}/c.sh", "--check"]'), encoding="utf-8", newline="")
    rc, said, _kept = run_runbook(c, "write")
    rows = {r[1]: r for r in read_runbook_rows(c)} if rc == 0 else {}
    c.check("each token renders in angle brackets, `{kit}` by the kit's folder, a kit's two renders joined",
            rows.get("`a`", [])[4:] == ["`bash <prefix>/a/a.sh --preset <preset>`",
                                        "`bash <prefix>/a/a.sh --render` ; `bash <prefix>/a/a.sh <memory_root> <map_root>`", "—"],
            f"{said} · {rows}")
    c.check("a pipe in a purpose stays in one cell, an adopter named by `via` is that kit's, and a check renders",
            rows.get("`c`") == ["2", "`c`", "one \\| or two", "—", "`bash <prefix>/a/a.sh --preset <preset>`", "—",
                                "`bash <prefix>/c/c.sh --check`"], str(rows))
    c.check("a kit the default set leaves out is numbered, and reads conditional", rows.get("`b`") == [
        "1", "`b`", "a fixture kit", "—", "conditional", "—", "—"], str(rows))
    text = (c.top / RUNBOOK_FILE).read_text(encoding="utf-8")
    prefix = derive_kit_prefix()
    c.check("no brace and no literal prefix reaches the runbook", not re.search(r"[{}]", text) and not (
        prefix and f" {prefix}/" in text), text)
    path.write_text(clean.replace("{kit}/c.sh", "{kit}/c.sh {nosuch}"), encoding="utf-8", newline="")
    check_runbook_refused(c, "a token the render does not know", "the kit c declares an argv holding {nosuch}, which the operator "
                          "order does not render: it renders {prefix}, {memory_root}, {map_root}, {preset}, {kit}")


def arm_runbook_lock(c):
    write_runbook_tree(c)
    c.write_file("AGENTS.md", "# fixture charter\n")
    write_lock_row(c.top, "AGENTS.md", "playbook-render@1.0", "")
    run_git(c.top, "add", "--", LOCK)
    lock = (c.top / LOCK).read_bytes()
    rc, said, kept = run_runbook(c, "write")
    path = c.top / RUNBOOK_FILE
    path.write_bytes(path.read_bytes().replace(b"More prose", b"Mere prose"))
    lines, lock_rc = check_lock(c.top)
    c.check("the region's write leaves the lock's bytes alone, the charter's row its only one",
            rc == 0 and not kept and (c.top / LOCK).read_bytes() == lock and [r["path"] for r in read_lock(c.top)] == ["AGENTS.md"], said)
    c.check("lock --check is green over a byte changed outside the pair", lock_rc == 0, " | ".join(lines))


PLANTS = {"parse": arm_parse, "tags": arm_tags, "priority": arm_priority, "statements": arm_statements,
          "document": arm_document, "lock": arm_lock, "row": arm_row, "row-removal": arm_row_removal,
          "two-kits": arm_two_kits,
          "unreadable": arm_unreadable, "arms": arm_arms, "render": arm_render, "extractor": arm_extractor,
          "schema": arm_schema, "adopter-rule-levels": arm_adopter_rule_levels, "one-fact": arm_one_fact, "status": arm_status, "renderers": arm_renderers,
          "regenerate-unclaimed": arm_regenerate_unclaimed,
          "work-order": arm_work_order, "slots": arm_slots, "legacy": arm_legacy,
          "git-env": arm_git_env, "cmd-source": arm_cmd_source, "envelope-missing": arm_envelope_missing,
          "envelope-level": arm_envelope_level, "envelope-unclosed": arm_envelope_unclosed,
          "envelope-foreign-closer": arm_envelope_foreign_closer, "envelope-second-charter": arm_envelope_second_charter,
          "envelope-unregistered": arm_envelope_unregistered, "hold-enveloped": arm_hold_enveloped,
          "hold-fits": arm_hold_fits, "hold-second": arm_hold_second, "hold-refused": arm_hold_refused,
          "drive-bad-role": arm_drive_bad_role, "drive-no-row": arm_drive_no_row,
          "drive-empty-command": arm_drive_empty_command, "drive-unshipped-descriptor": arm_drive_unshipped_descriptor,
          "drive-hand-line": arm_drive_hand_line, "drive-lost-line": arm_drive_lost_line,
          "drive-order": arm_drive_order,
          "drive-default-route": arm_drive_default_route, "map-held": arm_map_held,
          "practices-reach": arm_practices_reach, "card-absent": arm_card_absent, "card-level": arm_card_level,
          "card-tracked": arm_card_tracked, "runbook-order": arm_runbook_order,
          "runbook-hand-edit": arm_runbook_hand_edit, "runbook-stale": arm_runbook_stale,
          "runbook-not-installable": arm_runbook_not_installable, "runbook-refusals": arm_runbook_refusals,
          "runbook-tokens": arm_runbook_tokens, "runbook-lock": arm_runbook_lock}


def run_fixture(plant=None) -> tuple[list, int]:
    """Each plant in a throwaway repository, the caller's git variables aside (PLAY-dOrderedCharter-69 S1)."""
    load_memory_tree_path()
    from deviation_join import remove_tree, set_env_aside
    from tree_lib import GIT_ENV_LEAKS
    out, failed = [], 0
    for name in [plant] if plant else list(PLANTS):
        top = pathlib.Path(tempfile.mkdtemp(prefix="ladder-fx-"))
        try:
            with set_env_aside(GIT_ENV_LEAKS):
                run_git(top, "init", "-q")
                case = Case(top, out)
                out.append(f"{SAY}: fixture · plant {name}")
                PLANTS[name](case)
                failed += case.failed
        finally:
            remove_tree(top)   # not ignore_errors: git's objects are read-only on Windows
    out.append(f"{SAY}: fixture · {'FAILED' if failed else 'green'} · {failed} expectation(s) failed")
    return out, 1 if failed else 0


def main(argv) -> int:
    try:
        root = pathlib.Path(run_git(KIT_DIR, "rev-parse", "--show-toplevel").strip()) if argv[:1] in (
            ["grammar"], ["lock"], ["schema"], ["one-fact"]) else None
        if argv == ["ladder-terms"]:
            lines, rc = run_ladder_terms()
        elif argv == ["schema"]:
            lines, rc = run_schema(root)
        elif argv == ["one-fact"]:
            lines, rc = run_one_fact(root)
        elif argv == ["schema", "one-fact"]:     # the leg: one argv, both verbs, every row's fields first
            lines, rc = run_schema(root)
            if rc == 0:
                more, rc = run_one_fact(root)
                lines += more
        elif argv == ["grammar"] or (len(argv) == 3 and argv[:2] == ["grammar", "--doc"]):
            lines, rc = run_grammar(root, argv[2] if len(argv) == 3 else None)
        elif argv == ["lock", "--check"]:
            lines, rc = check_lock(root)
        elif argv[:1] == ["practices"]:
            lines, rc = run_practices(argv[1:])
        elif argv[:2] in (["envelopes", "--list"], ["envelopes", "--check"]) and len(argv) in (2, 4) and (
                len(argv) == 2 or argv[2] == "--root"):
            top = pathlib.Path(argv[3]) if len(argv) == 4 else pathlib.Path(
                run_git(KIT_DIR, "rev-parse", "--show-toplevel").strip())
            lines, rc = run_envelopes(top, argv[1])
        elif argv[:2] in (["drive", "--list"], ["drive", "--check"]) and len(argv) % 2 == 0 and all(
                k in ("--root", "--charter") for k in argv[2::2]) and (argv[1] == "--check" or "--charter" not in argv):
            opts = dict(zip(argv[2::2], argv[3::2]))
            top = pathlib.Path(opts.get("--root") or run_git(KIT_DIR, "rev-parse", "--show-toplevel").strip())
            lines, rc = run_drive(top, argv[1], charter=opts.get("--charter"))
        elif argv == ["legacy", "--list"]:
            lines, rc = run_legacy_list(pathlib.Path(run_git(KIT_DIR, "rev-parse", "--show-toplevel").strip()))
        elif argv[:1] == ["map"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--root")):
            lines, rc = run_map(argv[2] if len(argv) == 3 else None)
        elif argv[:1] == ["pockets"]:
            rest = argv[1:]
            top = rest[1] if rest[:1] == ["--root"] and len(rest) > 1 else None
            mode = rest[2:] if top is not None else rest
            if mode == ["--all"]:
                lines, rc = run_pockets(top)
            elif len(mode) == 2 and mode[0] == "--room" and mode[1].isascii() and mode[1].isdigit():
                lines, rc = run_pockets(top, int(mode[1]))
            else:
                lines, rc = [__doc__.split("\n\n")[1]], 2
        elif argv[:1] == ["fixture"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--plant")):
            plant = argv[2] if len(argv) == 3 else None
            if plant is not None and plant not in PLANTS:
                lines, rc = [f"{SAY}: no plant {plant!r}; the plants are {', '.join(PLANTS)}"], 2
            else:
                lines, rc = run_fixture(plant)
        else:
            lines, rc = [__doc__.split("\n\n")[1]], 2
    except (LevelError, LockError, UnitRowError, OSError, RuntimeError) as exc:  # RuntimeError: the tag index's TagError
        lines, rc = [f"{SAY}: red · {exc}"], 1
    for line in lines:
        sys.stdout.buffer.write((line + "\n").encode("utf-8"))
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
