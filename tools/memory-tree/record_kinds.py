#!/usr/bin/env python3
"""record_kinds.py — the record-kind registry's reader, gate, view and factory (TOOL-dTotalRecall-1, -18, -16, -25, -40).

    python <prefix>/memory-tree/record_kinds.py --check             # the `record-kinds` leg
    python <prefix>/memory-tree/record_kinds.py --write             # the HYGIENE template's kind region
    python <prefix>/memory-tree/record_kinds.py --template <kind>   # the record skeleton of one kind
    python <prefix>/memory-tree/record_kinds.py new <name> --tag record.<name> --writer <door>
                                                --check <leg> --home <glob>
                                                --layer <tag> --lifecycle <value> --purpose <text>
                                                (--reader <key>... | --readers-none <reason>)
                                                (--field <Key>... | --form fence --validator <module>:<function>
                                                 | --form generated)
    python <prefix>/memory-tree/record_kinds.py --purpose-review [--from <path>] [--write [--ask <id>]]
    python <prefix>/memory-tree/record_kinds.py --print-purpose-pending   # the purpose-pending seed
    python <prefix>/memory-tree/record_kinds.py --seed-legacy       # the record-kinds-legacy seed, both slices
    python <prefix>/memory-tree/record_kinds.py --print-gap-keys    # the gap-key native class's members
    python <prefix>/memory-tree/record_kinds.py --fixture [--plant <case>]
    python <prefix>/memory-tree/record_kinds.py --selftest

ONE DECLARATION PER KIND. `record-kinds.toml` beside this file holds one `[[record-kind]]` row per
record kind, its columns `name`, `tag`, `layer`, `home`, `id-rule`, `schema`, `writer`, `readers`,
`readers-none`, `lifecycle`, `check` and `purpose`; `root`, `sections`, `cardinality`, `unarmed`,
`claims`, `root-until` and `member` are admitted for the units that add them, `root-until` a quoted ISO date on a
`root = true` row alone, from which a record of the kind is graded for its cause (TOOL-dWellOiledMachine-27), and
`member` the predicate a kind whose records carry no Serves line is told by, `{ lines, not }` (TOOL-dIndexedDesign-10). Every row carries `name`, `tag` (`record.<name>`), `layer` (a `layer.<name>` tag, the
layer of the kit whose writer writes the kind), `home`, `schema`, `writer`, `readers`, `lifecycle`
(one of `LIFECYCLES`), `check` and `purpose`. `purpose` is `{ text, source }`, one line of at most
`PURPOSE_BYTES` and its source `<path>:<line>`, a tracked path and a line in it, or `owner`; or
`{ pending = "<id>" }`, which `memory.map-purpose` grades. `home` is one glob or a list of them, each a tracked-path glob,
a ref glob `refs/gov/<glob>` or `refs/tags/gov/<glob>`, or `<git-common-dir>/<glob>`; a `fields` row's is one tracked glob, the
population it grades. A tracked-path glob never names a directory: one ending in `/`, or one with no `**`
segment for which `<glob>/**` lists a tracked file, is red (TOOL-dTotalRecall-42 S4). `unarmed`, on any
`fields` row or a typed kind's `fence` row (TOOL-dIndexedDesign-8 S14), is the non-empty reason its empty home
reads unarmed, naming the writer that will arm it, and is red once the row grades a record. `claims`, on a `CLAIMS_KINDS` row
alone (the `log` row), takes its one value `own-slug`, which check 13 reads, and an absent `claims`
means every anchor claims (TOOL-dUnclaimedCitation-1, -2). A `member`'s `lines` are regexes read by Python's `re`,
each of which matches some line of the record's text, and its `not` globs none of which admits its path, both beside
the row's own `home` (`check_member`); a record of a Serves kind keeps that kind's row, ahead of every `member`. `readers` lists the work-order read keys a handoff fills from a record of the
kind, each a member of the roles kit's `READ_KEYS` that some role's `reads:` names; a kind no role
reads carries `readers = []` and a non-empty `readers-none` reason. `schema` is
`{ form, fields, source, validator }`: `form` one of `fields`, `header`, `rows`, `generated`, `fence`;
`fields` the `**Key:**` lines a record carries; `source`, optional, `<path>:<NAME>[.<key>]...`, its path
spelled through `{prefix}`, the literal another module declares the same fields in, read with `ast` and
never by import, so a sibling kit's table is read without crossing a kit boundary; `validator`, on a
`fence` row alone and required there, `<module>:<function>`, a `<module>.py` of this kit's own directory
and a function at its top level taking a record's text and returning its reds (`resolve_validator`).

THE LEDGER SENTINEL (TOOL-dLinkedLibrary-8 S1). `LEDGER_HOME`, `ledger`, as a row's `home` and `check` both, on
a `rows` row alone, names each `[[ledger]]` registration's own `home` and `leg`, read by `legacy_ledger`'s
`read_registrations`: a registration whose `leg` is no leg of the manifest is red, naming the row and that leg,
and a registered home no tracked file matches prints `<row>: unseeded <home>` and is never red, since the
ledger's own `seed` writes it. The sentinel on any other form, or as one of the two cells alone, is red.

THE VIEW, the HYGIENE template's `gen:record-kinds` region, is one `<n> kinds · <p> purposes pending`
line and one table line per row: `Kind`, `Tag`, `Home`, `Writer`, `Read by`, `Written by`, `Check` and
`Purpose`, the text or `—`, each `|` in a value written `\\|`. `Read by`
is the roles whose `reads:` holds one of the row's `readers` and the loop items whose `inputs` hold a
typed record reference `<layer tag>:record-kind.<name>[@<n>]` (`loop_items.derive_record_ref`); a
prose input joins nothing. `Written by` is the roles whose `writes:` folder in the roles kit's
`WRITE_FOLDERS` covers one of the row's homes, `<slug>` read as `*`, and the items whose `returns`
reads as `record-kind.<name>`. The roles come from `roles_lib.load_roles` and the items from
`loop_lib.read_definition` and `read_item_rows`, both kits found by the inline `resolve_kit_dir`
block (the `requires_if` rows of this kit's `kit.toml`), their modules from this install and their
role files and definition from the tree checked. `--check`, `--write` and `new` each read them
afresh, so the byte compare is with a live re-derivation; an empty role population, a kit that does
not resolve or a definition that does not read is `unarmed` naming it: red under `--check`, `unarmed`
cells under `--write` and `new`.

THE GATE, `--check`, reds: no row; a row missing a required column or carrying an unknown one; a
column outside its grammar; a reader key outside `READ_KEYS` or read by no role; an empty `writer`, or
one naming a program that is no tracked file (`check_writer_programs`, TOOL-dLinkedLibrary-116 S7);
a `check` naming no leg of the tool root's `gate-legs.json`; a `source` whose literal does not hold
the row's `fields` both ways; a member of the typed kind list (`tree_lib.TYPED_RECORD_KINDS`) with no
row, and a factory row (its `source` the factory's `KINDS.<kind>.required`) naming no member. It
grades each `fields` row's population: every tracked record its `home` matches carries each field as
a `**Key:**` line, bare or a `- **Key:**` bullet, in the row's order, except a record the
`record-kinds-legacy` ledger's `kind-schema` slice lists against that row, each such row's section read
through `tree_lib.resolve_kind`, so the rows keyed `journal` stand for the `log` row with their bytes kept.
A typed kind's row grades only the paths its name grammar (`build_records.derive_record_name`) also
matches, and a path a typed grammar matches is graded by that kind's row alone. An untyped row grades a
path its home admits unless `derive_record_kind` names another row, the row of the record's Serves kind
when that row's home admits the path too; such a path is counted `other-kind` (TOOL-dTotalRecall-42 S5).
A kind whose home matches nothing prints `render_unarmed_line`'s `<kind>: unarmed — no record yet`, then
`; <unarmed>` where its row carries the key, and passes, a typed kind with or without the key and an untyped
`fields` row with it; any other empty home reds, read before the Serves kind narrows it. THE FENCE ARM, `check_fence_records`, runs each `fence` row's resolved validator over every
tracked record its home matches, narrowed as a `fields` row's is, each red prefixed `row <kind>: <path>:`
and the row counted `<kind> fence <n> graded`; a validator that does not resolve is one red of the row
and grades nothing. `check_stream_plan` is the `stream-plan` kind's: its one TOML fence of `[[stream]]`
tables, each unit's `order` read by the spec header verb's grammar, and its row's `unarmed` key names its
writer. A graded deviation's `Follow-through: gap <key>` must name a key some tracked gap register
holds, and no register holding a key reds. The HYGIENE template's `gen:record-kinds` region must be
byte for byte what `--write` writes. THE POCKET ARM, `check_pockets`, lists the top-level entries of
the common git dir (the inline `common_git_dir` block), skips git's own (`GIT_OWN`), and matches each
on its first segment against the working tree's `<git-common-dir>/` home globs. An entry none matches is
another branch's where a local branch's committed registry declares a matching home that the registry at
its merge-base with HEAD does not (`read_branch_pockets`, TOOL-dOwnedPocket-1, read only while some entry
is unmatched, and failing closed), and red otherwise. THE HOMELESS ARM,
`check_homeless_records`, reads every tracked file under the memory root outside `builds/`: each is homed
by a row's tracked-path home glob, a `member` row's only where that row's `member` admits the file, declared no record by a glob of the registry's top-level `not-records`
list of `{ glob, why }` (`read_not_record_globs`), or red by path; it prints the population and each
share, and reds an empty population (TOOL-dTotalRecall-53 S23). THE ALIAS JOIN reads the
runlog kit's `SERVES_ALIASES` from its `record.py` by `ast` and reds where it differs from the
`tree_lib.KIND_ALIASES` keys whose target is `log`; where that kit does not resolve it prints
`unarmed` and passes, since this kit does not require it. THE ALIAS CENSUS, `check_alias_compares`,
reads every tracked `*.py`, `*.sh` and `*.js` file under the tool root and lists each line
`derive_alias_hit` reads as spelling a `tree_lib.KIND_ALIASES` key as a comparison: a quoted operand of
`==`, `!=`, `===` or `!==`, a member of the bracket after ` in (` or ` in [`, a whole alternative of a
parenthesized regex alternation, a key quoted on a module constant's assignment, or in a `*.sh` file a
`case` pattern, quoted or bare: a retired kind token compared raw, where `tree_lib.resolve_kind` is the one
reader. A listed line is red unless the census marker on its line, `# census: kept alias-compare <reason>`
(`//` in JavaScript, `id_grammar.read_kept_reason`), keeps it, printed `kept <reason>`. Then the build
folders' Python scripts, each below its binding head, a hit kept only by its file's path-keyed row of
the project registry `census-kept-paths.txt` (`tree_lib.read_kept_rows`, TOOL-dTotalRecall-65 S2), a registry
holding a malformed row, one of an unknown census, a second row for one census and path (TOOL-dTotalRecall-70
S11), or one outside `tree_lib.build_kept_path_re`'s domain, red naming it and read as no row
(TOOL-dTotalRecall-57 S1), a row whose file that walk lists no raw compare in red, drained
(TOOL-dTotalRecall-66 S3), and a line carrying the marker red whatever keeps its file
(`id_grammar.check_marker_domain`, TOOL-dTotalRecall-58 S3); a count line closes each walk. THE PENDING RULE reads `memory.map-purpose`
once through `tree_lib.read_policy_value` and grades each `pending` row by it: under `review` an open
ask, a row of a tracked `<memory root>/builds/*/BACKLOG.md` no `CLOSED` or `WONTDO` row names; under
`ledger` `purpose-pending` and the node a row of that `[[ledger]]` population, a listed node now
carrying a text red; under `derive` `none-found`; under `refuse` no pending at all. No policy kit
reads the default `review` with one line saying so; a refused read exits 2 naming the key. It prints one
count line naming every row, each `fields` kind's graded and legacy counts and an untyped one's
other-kind count, each `unarmed` kind with its reason, the
purpose line, one `view` line per row, each pocket entry with the row it matched or the branch and row
that read it as theirs, and every red with its row.

THE PURPOSE REVIEW, `--purpose-review`, tries each registry row with no `text`, each row of the
chain registry with no `purpose` (`<memory root>/` plus the playbook kit's `tag_index.py`
CHAIN_REGISTRY, read by `ast`; `unarmed chain` where it does not resolve) and each tracked kit descriptor
with no `purpose`, a kit directory's `kit.toml` or a flat entry's own (DEPL-dShippedRelease-21), in order: the
H1 of the node's file after its name and the dash (a chain build's README, or the one beside a kit's
descriptor, whose H1 with no dash only names it; a kind has none), then, for a kind or a kit, the row of a
Markdown table of the tracked `--from` record whose first cell, `-` read as a space and through
`resolve_kind`, names the kind, its last cell the text; a text cut at a word boundary under
`PURPOSE_BYTES`, one only repeating the name tried past. It prints `derived <node> · <text> ·
<source>` or `none <node> · <found>` per node and one `ask <namespace> · …` draft per namespace with a
`none` node, none under `derive`. `--write` inserts one line per node: a registry row's `purpose`
table, a chain row's `purpose` string, a descriptor's after its `id` line, and each `none` registry row's pending, `--ask`'s open ask
under `review`, `purpose-pending` under `ledger`, `none-found` under `derive`, nothing under
`refuse`; a `none` chain row or descriptor is never written. It exits 2 writing nothing on an untracked `--from`, an
`--ask` that is no open ask, or `ledger` with no `[[ledger]]` row registering `purpose-pending`.

Exit 0 green, 1 a red, 2 a refusal: a registry that does not parse, or a verb's malformed arguments.
`new` appends the row and re-renders that region from the registry, so the two move together; it
exits 2 and writes nothing on a duplicate name, a tag that is not `record.<name>`, an empty
writer, no `--home`, a `--form` other than `fields`, its default, `fence` or `generated`, a `fields` row with no
`--field` or with a `--validator`, a `fence` row with a `--field` or with no `--validator` or one that
does not resolve, a check no leg carries, no `--layer` or one that is no
`layer.<name>` tag, no `--lifecycle` or one outside `LIFECYCLES`, no `--reader` and no
`--readers-none`, both, or a reader key the roles do not read, or no `--purpose`, an empty one, one
past `PURPOSE_BYTES` or one holding a newline; its row's purpose `source` is `owner`, and a member of the
typed kind list gets the factory's `KINDS.<name>.required` as its schema `source` and
`<date>-build-<unit id>-<name>-<n>.md` as its `id-rule`. `--print-gap-keys` exits 3 where no
gap register is tracked, the native class's not-armed answer.

WHAT IT DOES NOT CHECK. Whether a row's `writer` writes the kind: the writer-resolves arm resolves a
`generator:<path>` cell to a tracked file and a cell's first word ending `.py`, `.js` or `.sh` to a
tracked file's basename, anywhere in the tree, and still never runs the program; a cell naming no such
program, `hand` among them, it does not resolve at all. A
field's value, only its line. A `gap-key` at an edge site, since no edge type names the class. A
`header`, `rows` or `generated` row's records, which its `check` leg's owner grades. Whether a stream
plan's unit id names a spec, or agrees with the specs' `order` verbs. Whether a
non-`fields` row's tracked home matches a file, or a ref home a ref. Whether a `layer` tag
is a row of the playbook kit's layer register: its shape only. A `WRITE_FOLDERS` value that is no
folder (the product class's conf key) covers no home. A pocket's contents, which it never reads.
The pocket arm reads only local branches' committed registries, so it does not see a row
another branch has not committed, a detached HEAD's rows or a remote-tracking ref's: an entry
another branch's code writes before that branch commits its row reds every branch until it does. It does
not see which code writes an entry, so an entry this branch's code writes and another branch adds a
row for reads as that branch's, and a local branch made only to add a row exempts the entry
everywhere, printed under that branch's name. Whether a derived purpose describes its node: the citation makes it checkable, never checked. An ask
closed only by a spec header's `closes`, read as open. The chain rows, which `--check` never grades.
The alias census does not see a comparison through a variable holding the alias, a regex form other
than a parenthesized alternation, an unquoted shell test, a build folder's shell or JavaScript script,
or any other file outside the tool root; whether a marker's lead opens a comment in its line's language;
or a kept build-folder file that no longer hits, which its row keeps keying. The homeless arm does not
check that a `not-records` glob matches any file, or that its `why` is true.
"""
from __future__ import annotations

import argparse
import ast
import fnmatch
import importlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib

KIT = pathlib.Path(os.path.abspath(__file__)).parent
if str(KIT) not in sys.path:   # the step gate loads this file by path, so its siblings resolve from here
    sys.path.insert(0, str(KIT))

from backlog import check_line_break  # noqa: E402  the kit's one line-break rule (TOOL-dTotalRecall-43 S37)
from coverage_join import resolve_prefix_token  # noqa: E402  the kit's marked copy of the token's one resolution
from tree_lib import RegionError, check_marker_line, scan_pair  # noqa: E402  the kit's region factory (TOOL-dLinkedLibrary-43 S3)
from tree_lib import read_batch_objects  # noqa: E402  the kit's one `git cat-file --batch` parser, kinds reported (TOOL-dOwnedPocket-2)
from tree_lib import GIT_ENV_LEAKS  # noqa: E402  the pathspec modes `run_git` drops (TOOL-dSteadyHold-2 S5)

SAY = "record-kinds"
REGISTRY = "record-kinds.toml"
TEMPLATE = "HYGIENE.template.md"
LEGS = "gate-legs.json"
LEGACY = "record-kinds-legacy"
REGION_OPEN, REGION_CLOSE = "<!-- gen:record-kinds -->", "<!-- /gen:record-kinds -->"
COLUMNS = ("name", "tag", "layer", "home", "id-rule", "schema", "writer", "readers", "readers-none", "lifecycle",
           "check", "purpose")
#: TOOL-dTotalRecall-19's, -9's, -22's and -42's, TOOL-dUnclaimedCitation-1's `claims` and TOOL-dWellOiledMachine-27's
#: `root-until` and TOOL-dIndexedDesign-10's `member`, admitted and graded by their owners; `render_row` writes none
LATER_COLUMNS = ("root", "sections", "cardinality", "unarmed", "claims", "root-until", "member")
MEMBER_KEYS = ("lines", "not")
#: `claims`'s one value (TOOL-dUnclaimedCitation-1 S1): an anchor in a record of the kind claims its id for the
#: record's build folder only where the id carries that folder's slug, or no slug at all
OWN_SLUG = "own-slug"
#: The rows `claims` is admitted on (TOOL-dUnclaimedCitation-2 S1), red on any other and read by check 13 on none:
#: a kind joins only where a foreign-slug anchor in its records is a citation, never its build folder's claim
CLAIMS_KINDS = ("log",)
REQUIRED = ("name", "tag", "layer", "home", "schema", "writer", "readers", "lifecycle", "check", "purpose")
#: TOOL-dTotalRecall-16 S1: a purpose's one line, in UTF-8 bytes (PINNED, the cap that spec sets).
PURPOSE_BYTES = 120
PURPOSE_KEYS = ("text", "source", "pending")
PURPOSE_SOURCE_RE = re.compile(r"(?P<path>[^\s:][^:]*):(?P<line>[1-9][0-9]*)")
#: `memory.map-purpose`'s values, its catalogue default, and the two pending values S6 mints.
MAP_PURPOSE_VALUES = ("review", "ledger", "derive", "refuse")
MAP_PURPOSE_DEFAULT = "review"
PURPOSE_PENDING = "purpose-pending"
NONE_FOUND = "none-found"
REGISTRY_NS, CHAIN_NS, KIT_NS = "record-kind", "chain", "kit"
LIFECYCLES = ("append-only", "current-state", "frozen", "generated", "out")
LAYER_RE = re.compile(r"layer\.[a-z][a-z0-9-]*(?:\.[a-z][a-z0-9-]*)*")
COMMON_DIR_HOME = "<git-common-dir>/"
REF_HOME = "refs/gov/"
#: gov's own tags, the home of the annotated release tag (DEPL-dShippedRelease-3 §8 F8); and the leads of every home
#: no tracked path is under.
TAG_HOME = "refs/tags/gov/"
UNTRACKED_HOMES = (COMMON_DIR_HOME, REF_HOME, TAG_HOME)
#: Git's own entries of a common dir, never a pocket (TOOL-dTotalRecall-18 S6): `fnmatch` patterns over an
#: entry's name. The class is git's own transient and optional entries (TOOL-dTotalRecall-43 S41,
#: TOOL-dTotalRecall-53 S41): its fixed layout; a lock, a merge, rebase, sequencer or bisect in flight and the
#: message files a squash, a tag or a notes merge leaves; rerere's cache, a running gc, the fsmonitor
#: daemon's state, gitk's cache and git-lfs's store.
GIT_OWN = ("HEAD", "ORIG_HEAD", "FETCH_HEAD", "MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD",
           "COMMIT_EDITMSG", "config", "description", "hooks", "index", "info", "logs", "objects",
           "packed-refs", "refs", "worktrees", "modules", "lost-found", "shallow", "gc.log",
           "*.lock", "MERGE_MSG", "MERGE_MODE", "MERGE_RR", "AUTO_MERGE", "REBASE_HEAD", "rebase-merge", "rebase-apply",
           "sequencer", "BISECT_*", "rr-cache", "gc.pid", "lfs", "SQUASH_MSG", "TAG_EDITMSG", "NOTES_MERGE_*",
           "fsmonitor--daemon*", "gitk.cache")
UNARMED = "unarmed"
#: a `rows` row's `home` and `check` both, meaning each `[[ledger]]` registration's own (TOOL-dLinkedLibrary-8 S1)
LEDGER_HOME = "ledger"
FORMS =("fields", "header", "rows", "generated", "fence")
SCHEMA_KEYS = ("form", "fields", "source", "validator")
GRADED_FORMS = ("fields", "fence")   # the forms whose records this check grades one by one
NEW_FORMS = (*GRADED_FORMS, "generated")   # the forms `new` writes (TOOL-dTotalRecall-25 S7, -8 S11)
#: a `fence` row's `schema.validator`: a bare module of this kit's directory and a function at its top level
VALIDATOR_RE = re.compile(r"(?P<module>[A-Za-z_][A-Za-z0-9_]*):(?P<function>[A-Za-z_][A-Za-z0-9_]*)")
#: a record's machine half, the regex the codebase map's `parse_dossier` reads a dossier's with, carried as
#: its own constant since the kits do not import each other
TOML_FENCE_RE = re.compile(r"^```toml[ \t]*\r?$(.*?)^```[ \t]*\r?$", re.MULTILINE | re.DOTALL)
NAME_RE = re.compile(r"[a-z][a-z0-9-]*")
#: the characters `new` refuses in a `--field` key beside a line break (TOOL-dTotalRecall-43 S57)
FIELD_KEY_BANNED = "*:\"'\\"
FACTORY_SOURCE = re.compile(r"(?:^|/)build_records\.py:KINDS\.([^.]+)\.required$")
GAP_KEY_RE = re.compile(r"gap-[a-z]+-\d{2,3}")
FOLLOW_GAP = re.compile(r"^gap (\S+)")
NOT_ARMED = 3
ALIAS_COMPARE_CENSUS = "alias-compare"
#: The fixture's census plants, under the fixture's tool root, each `(path, text)`, its red line named by line:
#: a raw compare (TOOL-dTotalRecall-40), an awk alternation beside a bare `case` pattern (TOOL-dTotalRecall-53
#: S19) and an alias key assigned to a module constant (S39). `{a}` is the alias, spelled at plant time.
ALIAS_COMPARE_PLANT = "planted/compare.py"
ALIAS_PLANTS = {"raw-alias-compare": (ALIAS_COMPARE_PLANT, 'def read(kind):\n    if kind == "{a}":\n        return 1\n'),
                "awk-regex-alias": ("planted/regex.sh", "#!/bin/sh\nawk '/^Serves: *(log|{a}) /' \"$1\"\n"
                                                        "case $2 in\n  {a}) echo kind ;;\nesac\n"),
                "alias-constant": ("planted/constant.py", 'KINDS = {{"{a}": "log"}}\n')}


class RecordKindsError(Exception):
    """A refusal: a registry that does not parse, or a verb's malformed arguments."""


# ------------------------------------------------------------------------------------ the layout
def derive_kit_rel() -> str:
    """This kit's directory relative to the repository holding this file, `/`-joined; the kit name alone
    where no `.git` sits above it."""
    for up in (KIT, *KIT.parents):
        if (up / ".git").exists():
            return KIT.relative_to(up).as_posix()
    return KIT.name


def derive_tool_rel(kit_rel: str) -> str:
    """The tool root `{prefix}` names: the kit directory's parent, "" for a flat install."""
    parent = pathlib.PurePosixPath(kit_rel).parent.as_posix()
    return "" if parent == "." else parent


def run_git(root, *args: str) -> subprocess.CompletedProcess:
    """`git -C <root> <args>`, UTF-8 text, never raising on a non-zero exit. A timeout is exit 124 with the timeout
    named on stderr and no output, any partial answer dropped, so every caller's non-zero path is its timeout path
    (TOOL-dOwnedPocket-2 S2). The four pathspec-mode variables of `tree_lib.GIT_ENV_LEAKS` are dropped, so a
    caller's `GIT_LITERAL_PATHSPECS` never reads `read_tracked`'s `:(glob)` as a literal name that matches nothing
    (TOOL-dSteadyHold-2 S5); every other variable is inherited as before."""
    argv = ["git", "-C", str(root), *args]
    env = {k: v for k, v in os.environ.items() if not (k in GIT_ENV_LEAKS and k.endswith("_PATHSPECS"))}
    try:
        return subprocess.run(argv, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120,
                              env=env)
    except subprocess.TimeoutExpired as e:
        return subprocess.CompletedProcess(argv, 124, "", f"git {' '.join(args)} timed out after {e.timeout} s")


def read_tracked(root, pattern: str) -> list[str]:
    """The tracked paths one `git ls-files` glob matches, `*` never crossing a `/`."""
    p = run_git(root, "ls-files", "-z", "--", f":(glob){pattern}")
    if p.returncode != 0:
        raise RecordKindsError(f"git ls-files refused {pattern!r}: {p.stderr.strip()}")
    return sorted(x for x in p.stdout.split("\0") if x)


def read_memory_root(root) -> str:
    """The conf's MEMORY_ROOT, `memory` where the conf declares none."""
    from design_lib import read_design_conf
    return (read_design_conf(root).get("MEMORY_ROOT") or "memory").strip().strip("/")


def read_git_stdout(repo, *args: str) -> str:
    """`git -C <repo> <args>`'s standard output; RecordKindsError where git refuses."""
    p = run_git(repo, *args)
    if p.returncode != 0:
        raise RecordKindsError(f"git {' '.join(args)} refused in {repo}: {p.stderr.strip()}")
    return p.stdout


git = read_git_stdout  # the name the common_git_dir block below calls

# >>> common_git_dir -- canonical copy: common_dir.py in the gov lib dir (byte-identical; gated)
def common_git_dir(repo: pathlib.Path) -> pathlib.Path:
    """The MAIN repository's git directory, shared by every worktree.

    ``--git-dir`` in a linked worktree is ``.git/worktrees/<name>``, which ``git worktree remove``
    deletes outright -- taking the query log with it. It is also RELATIVE (bare ``.git``) when run
    at the repo root and absolute elsewhere, so the raw value is not a usable path either way.
    """
    raw = git(repo, "rev-parse", "--git-common-dir").strip()
    p = pathlib.Path(raw)
    return p.resolve() if p.is_absolute() else (repo / raw).resolve()
# <<< common_git_dir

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


# ---------------------------------------------------------------------------------- the registry
def read_record_kinds(root, kit_rel: str | None = None) -> list[dict] | None:
    """The registry's rows at `root`, or None where the registry is absent. RecordKindsError where it
    does not parse or `record-kind` is not an array of tables."""
    path = pathlib.Path(root, kit_rel or derive_kit_rel(), REGISTRY)
    if not path.is_file():
        return None
    try:
        text = path.read_bytes().decode("utf-8")
    except UnicodeDecodeError as e:
        raise RecordKindsError(f"{REGISTRY} does not parse: {e}") from None
    return parse_record_kinds(text)


def parse_record_kinds(text: str) -> list[dict]:
    """The registry's rows from its text, the working tree's or a branch's blob (TOOL-dOwnedPocket-1 S3).
    RecordKindsError where it does not parse or `record-kind` is not an array of tables."""
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as e:
        raise RecordKindsError(f"{REGISTRY} does not parse: {e}") from None
    rows = data.get("record-kind", [])
    if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
        raise RecordKindsError(f"{REGISTRY}: `record-kind` is not an array of [[record-kind]] tables")
    return rows


def read_schema_source(root, source: str, tool_rel: str):
    """The literal `<path>:<NAME>[.<key>]...` names, read by `ast` from the module's text and never by
    import: the module-level assignment to NAME, each `.<key>` walked as a string key of a dict display,
    the node it lands on read by `ast.literal_eval`. RecordKindsError naming what did not resolve."""
    path_s, _, dotted = source.partition(":")
    if not path_s or not dotted:
        raise RecordKindsError(f"source {source!r} is not <path>:<NAME>[.<key>]...")
    name, *keys = dotted.split(".")
    path = pathlib.Path(root, resolve_prefix_token(path_s, tool_rel))
    try:
        tree = ast.parse(path.read_bytes().decode("utf-8"))
    except (OSError, UnicodeDecodeError, SyntaxError) as e:
        raise RecordKindsError(f"source {source!r} does not read: {type(e).__name__}: {e}") from None
    node = None
    for stmt in tree.body:
        targets = stmt.targets if isinstance(stmt, ast.Assign) else [stmt.target] if isinstance(stmt, ast.AnnAssign) else []
        if any(isinstance(t, ast.Name) and t.id == name for t in targets):
            node = stmt.value
    if node is None:
        raise RecordKindsError(f"source {source!r}: no module-level assignment to {name}")
    for key in keys:
        if not isinstance(node, ast.Dict):
            raise RecordKindsError(f"source {source!r}: {key!r} walks into a value that is no dict display")
        node = next((v for k, v in zip(node.keys, node.values)
                     if isinstance(k, ast.Constant) and k.value == key), None)
        if node is None:
            raise RecordKindsError(f"source {source!r}: no key {key!r}")
    try:
        value = ast.literal_eval(node)
    except ValueError:
        raise RecordKindsError(f"source {source!r} is no pure literal") from None
    return list(value) if isinstance(value, (list, tuple, dict)) else value


def derive_home_globs(home) -> list[str]:
    """A row's `home` as its list of globs: one string, or each string of a list."""
    if isinstance(home, str):
        return [home] if home.strip() else []
    return [h for h in home if isinstance(h, str)] if isinstance(home, list) else []


def read_own_slug_homes(rows: list[dict]) -> list[str]:
    """The tracked-path home globs of each `CLAIMS_KINDS` row whose `claims` is `OWN_SLUG`, a home of
    `UNTRACKED_HOMES` skipped: the column's one reader, so check 13 never spells its value
    (TOOL-dUnclaimedCitation-1 S1). A row outside `CLAIMS_KINDS` gives no home, so a misdeclared row changes
    nothing in check 13 while `check_row` reds it (TOOL-dUnclaimedCitation-2 S1)."""
    return [g for r in rows if r.get("name") in CLAIMS_KINDS and r.get("claims") == OWN_SLUG
            for g in derive_home_globs(r.get("home")) if not g.startswith(UNTRACKED_HOMES)]


def check_column_docs(doc: str, readme: str) -> list[str]:
    """The reds of the kit's two descriptions of the registry's columns, this module's docstring and the kit
    README (TOOL-dUnclaimedCitation-2 S4): each text split into blank-line paragraphs, whitespace squeezed,
    and the first holding `admitted for` graded. A text with no such paragraph is red, naming it, and so is
    each `LATER_COLUMNS` name not backticked in it, naming the name and the text."""
    reds = []
    for label, text in (("record_kinds.py docstring", doc), ("README.md", readme)):
        para = next((p for p in (" ".join(b.split()) for b in re.split(r"\n[ \t]*\n", text or ""))
                     if "admitted for" in p), None)
        if para is None:
            reds.append(f"{label}: no paragraph holds `admitted for`, so no description of the registry's "
                        f"columns is graded")
            continue
        reds += [f"{label}: the admitted-columns paragraph omits `{c}`, a LATER_COLUMNS name"
                 for c in LATER_COLUMNS if f"`{c}`" not in para]
    return reds


def check_home(home, at: str, form, root) -> list[str]:
    """The reds of one row's `home`: one glob or a non-empty list, each a tracked-path glob, `refs/gov/<glob>`,
    `refs/tags/gov/<glob>` or `<git-common-dir>/<glob>`; a `fields` row's one tracked glob. A tracked-path glob naming a directory
    is red (TOOL-dTotalRecall-42 S4): one ending in `/`, or one with no `**` segment for which `<glob>/**`
    lists a tracked file at `root`, since `:(glob)` reads a directory as no file at all."""
    if not (isinstance(home, str) or (isinstance(home, list) and home and all(isinstance(h, str) for h in home))):
        return [f"{at}: `home` is neither a glob nor a non-empty list of globs"]
    globs = derive_home_globs(home)
    if not globs:
        return [f"{at}: the column `home` is empty: name the glob its records live at"]
    reds = []
    for g in globs:
        lead = next((p for p in UNTRACKED_HOMES if g.startswith(p)), "")
        rest = g[len(lead):]
        if (not rest.strip() or rest.startswith("/") or "\\" in g or ".." in rest.split("/")
                or (not lead and ("<" in g or g.startswith("refs/")))):
            reds.append(f"{at}: home {g!r} is none of a tracked-path glob, `{REF_HOME}<glob>`, `{TAG_HOME}<glob>` or "
                        f"`{COMMON_DIR_HOME}<glob>`")
        elif form == "fields" and (lead or not isinstance(home, str)):
            reds.append(f"{at}: a `fields` row's home {g!r} is not one tracked-path glob, the population it grades")
        elif not lead and (g.endswith("/") or ("**" not in g.split("/") and read_tracked(root, g + "/**"))):
            reds.append(f"{at}: home {g!r} names a directory, which `:(glob)` reads as no file: name the glob of "
                        f"its records")
    return reds


def check_member_cell(member, at: str) -> list[str]:
    """The reds of one row's `member`: `{ lines, not }` and no other key, each a list of non-empty strings, `not`
    absent read as empty; `lines` never empty, since a predicate of no line would admit every file of the home;
    and each of `lines` a regex Python's `re` compiles."""
    if not isinstance(member, dict):
        return [f"{at}: the column `member` is no table: write {{ lines = [<regex>, ...], not = [<glob>, ...] }}"]
    reds = [f"{at}: `member.{k}` is no member key ({', '.join(MEMBER_KEYS)})" for k in member if k not in MEMBER_KEYS]
    for key in MEMBER_KEYS:
        value = member.get(key, [])
        if not (isinstance(value, list) and all(isinstance(v, str) and v for v in value)):
            reds.append(f"{at}: `member.{key}` is not a list of non-empty strings")
        elif key == "lines":
            if not value:
                reds.append(f"{at}: `member.lines` is empty, so every file its `home` admits would be a record of the kind")
            for v in value:
                try:
                    re.compile(v)
                except re.error as e:
                    reds.append(f"{at}: `member.lines` holds {v!r}, no regex Python reads: {e}")
    return reds


def check_iso_date(text: str) -> bool:
    """Whether `text` names a calendar day, `YYYY-MM-DD`."""
    import datetime   # noqa: E402  the one date read, here only
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        return False
    return True


def check_row(row: dict, n: int, legs: set, root, tool_rel: str) -> list[str]:
    """The reds one row earns on its own, each naming the row."""
    name = row.get("name") if isinstance(row.get("name"), str) and row.get("name") else f"#{n}"
    at, reds = f"row {name}", []
    for col in REQUIRED:
        if col not in row:
            reds.append(f"{at}: missing the required column `{col}`")
    for col in row:
        if col not in COLUMNS + LATER_COLUMNS:
            reds.append(f"{at}: `{col}` is no column ({', '.join(COLUMNS)})")
    if "name" in row and not (isinstance(row["name"], str) and NAME_RE.fullmatch(row["name"])):
        reds.append(f"{at}: name {row['name']!r} is not [a-z][a-z0-9-]*")
    if "tag" in row and row["tag"] != f"record.{name}":
        reds.append(f"{at}: tag {row['tag']!r} is not record.{name}")
    if "writer" in row and not (isinstance(row["writer"], str) and row["writer"].strip()):
        reds.append(f"{at}: the column `writer` is empty: name the door, `generator:<path>` or `hand`")
    form = (row.get("schema") or {}).get("form") if isinstance(row.get("schema"), dict) else None
    sentinel = [c for c in ("home", "check") if row.get(c) == LEDGER_HOME]
    if sentinel and (form != "rows" or len(sentinel) != 2):
        reds.append(f"{at}: the sentinel {LEDGER_HOME!r} as {' and '.join(sentinel)} on a {form!r} row: only a "
                    f"`rows` row names it, as its home and its check both")
    # S1: a sentinel row's homes and legs are its registrations', graded by `check_ledger_homes`
    if "check" in row and not sentinel and row["check"] not in legs:
        reds.append(f"{at}: check {row['check']!r} names no leg of {LEGS}")
    for col in ("layer", "lifecycle", "id-rule"):
        if col in row and not isinstance(row[col], str):
            reds.append(f"{at}: `{col}` is not a string")
    if "root" in row and not isinstance(row["root"], bool):   # TOOL-dTotalRecall-19 S3: the door's cause refusal reads it
        reds.append(f"{at}: the column `root` {row['root']!r} is not a boolean: `true` on a root kind, absent elsewhere")
    if "root-until" in row:   # TOOL-dWellOiledMachine-27 S5: the dated drain of an interim root, read by the causes check
        until = row["root-until"]
        if row.get("root") is not True:
            reds.append(f"{at}: the column `root-until` is admitted only on a row whose `root` is true: it dates the "
                        f"end of a kind's standing as a root")
        elif not (isinstance(until, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", until) and check_iso_date(until)):
            reds.append(f"{at}: the column `root-until` {until!r} is not a quoted ISO date, \"YYYY-MM-DD\"")
    if "claims" in row and name not in CLAIMS_KINDS:   # TOOL-dUnclaimedCitation-2 S1: deny by default
        reds.append(f"{at}: the column `claims` is admitted only on the CLAIMS_KINDS rows ({', '.join(CLAIMS_KINDS)}): "
                    f"a foreign-slug anchor is a citation only in a record of those kinds, so check 13 keeps "
                    f"grading every other kind")
    elif "claims" in row and row["claims"] != OWN_SLUG:   # TOOL-dUnclaimedCitation-1 S1: read by check 13
        reds.append(f"{at}: the column `claims` {row['claims']!r} is not {OWN_SLUG!r}, its one value: an anchor in a "
                    f"record of the kind claims its id only where the id carries the build folder's slug")
    if "member" in row:   # TOOL-dIndexedDesign-10 S7: read by `derive_record_kind` and the homeless arm
        reds += check_member_cell(row["member"], at)
    if isinstance(row.get("layer"), str) and not LAYER_RE.fullmatch(row["layer"]):
        reds.append(f"{at}: the column `layer` {row['layer']!r} is no `layer.<name>` tag: name the layer of the "
                    f"kit whose writer writes the kind")
    if isinstance(row.get("lifecycle"), str) and row["lifecycle"] not in LIFECYCLES:
        reds.append(f"{at}: the column `lifecycle` {row['lifecycle']!r} is not one of {', '.join(LIFECYCLES)}")
    if "home" in row and not sentinel:
        reds += check_home(row["home"], at, form, root)
    readers, none_why = row.get("readers"), row.get("readers-none")
    if "readers" in row and not (isinstance(readers, list) and all(isinstance(r, str) and r for r in readers)):
        reds.append(f"{at}: `readers` is not a list of read keys")
    elif "readers" in row and not readers and not (isinstance(none_why, str) and none_why.strip()):
        reds.append(f"{at}: `readers` is empty and `readers-none` gives no reason: name the read keys a handoff "
                    f"fills from the kind, or say why no role reads it")
    elif readers and "readers-none" in row:
        reds.append(f"{at}: `readers` names keys and `readers-none` says no role reads the kind: keep one")
    if "purpose" in row:
        reds += check_purpose_cell(row["purpose"], at, root)
    try:
        read_sections(row)
    except RecordKindsError as e:
        reds.append(f"{at}: {e}")
    schema = row.get("schema")
    if "schema" not in row:
        return reds
    if not isinstance(schema, dict):
        return reds + [f"{at}: `schema` is not a table"]
    reds += [f"{at}: `schema.{k}` is no schema key ({', '.join(SCHEMA_KEYS)})" for k in schema if k not in SCHEMA_KEYS]
    fields = schema.get("fields", [])
    if schema.get("form") not in FORMS:
        reds.append(f"{at}: schema.form {schema.get('form')!r} is not one of {', '.join(FORMS)}")
    if schema.get("form") == "fence":   # S4: a fence row's validator resolves, and no other form names one
        if "validator" not in schema:
            reds.append(f"{at}: a `fence` row names no `schema.validator` <module>:<function>, so no record of it is graded")
        else:
            reds += [f"{at}: {why}" for fn, why in [resolve_validator(schema["validator"])] if fn is None]
    elif "validator" in schema:
        reds.append(f"{at}: `schema.validator` on a {schema.get('form')!r} row: only a `fence` row names a validator")
    if not (isinstance(fields, list) and all(isinstance(f, str) and f for f in fields)):
        return reds + [f"{at}: schema.fields is not a list of field names"]
    if schema.get("form") == "fields":
        if not fields:
            reds.append(f"{at}: a `fields` row declares no field")
        if not (isinstance(row.get("home"), str) and row["home"].strip()):
            reds.append(f"{at}: a `fields` row's `home` is not one tracked glob, so it grades no record")
    source = schema.get("source")
    if source is not None:
        try:
            lit = read_schema_source(root, source, tool_rel)
            if not isinstance(lit, list):
                raise RecordKindsError(f"source {source!r} is no list, tuple or dict")
            lack, extra = [f for f in fields if f not in lit], [f for f in lit if f not in fields]
            if lack or extra:
                reds.append(f"{at}: its fields and its source {source} differ — the row alone holds "
                            f"{', '.join(lack) or 'nothing'}; the source alone holds {', '.join(extra) or 'nothing'}")
        except RecordKindsError as e:
            reds.append(f"{at}: {e}")
    return reds


def check_purpose_cell(purpose, at: str, root) -> list[str]:
    """S1's grammar of one row's `purpose`: `{ text, source }` or `{ pending }`, no other key and never both
    forms; `text` one line of at most `PURPOSE_BYTES`; `source` `owner` or `<path>:<line>`, a tracked path
    and a line inside it."""
    if not isinstance(purpose, dict):
        return [f"{at}: `purpose` is not a table: write {{ text, source }} or {{ pending }}"]
    reds = [f"{at}: `purpose.{k}` is no purpose key ({', '.join(PURPOSE_KEYS)})" for k in purpose if k not in PURPOSE_KEYS]
    if "pending" in purpose and ("text" in purpose or "source" in purpose):
        return reds + [f"{at}: `purpose` holds a text and a pending at once: keep one"]
    if "pending" in purpose:
        if not (isinstance(purpose["pending"], str) and purpose["pending"].strip()):
            reds.append(f"{at}: `purpose.pending` is no id: name the ask, `{PURPOSE_PENDING}` or `{NONE_FOUND}`")
        return reds
    text, source = purpose.get("text"), purpose.get("source")
    if not (isinstance(text, str) and text.strip()):
        reds.append(f"{at}: `purpose.text` is empty or missing: say what the kind is for in one line")
    elif check_line_break("`purpose.text`", text):   # the kit's one line-break rule (S37)
        reds.append(f"{at}: `purpose.text` holds a newline: a purpose is one line")
    elif len(text.encode("utf-8")) > PURPOSE_BYTES:
        reds.append(f"{at}: `purpose.text` is {len(text.encode('utf-8'))} bytes, past PURPOSE_BYTES {PURPOSE_BYTES}")
    m = PURPOSE_SOURCE_RE.fullmatch(source) if isinstance(source, str) else None
    if source == "owner":
        return reds
    if m is None:
        return reds + [f"{at}: `purpose.source` {source!r} is neither `owner` nor `<path>:<line>`"]
    path = pathlib.Path(root, m["path"])
    tracked = run_git(root, "ls-files", "--", f":(literal){m['path']}").stdout.strip()
    if not tracked or not path.is_file():
        return reds + [f"{at}: `purpose.source` {source!r} cites {m['path']}, which is no tracked file"]
    if int(m["line"]) > len(path.read_bytes().decode("utf-8", "replace").rstrip("\n").split("\n")):
        reds.append(f"{at}: `purpose.source` {source!r} cites a line past the end of {m['path']}")
    return reds


def read_leg_names(root, tool_rel: str) -> set | None:
    """Every leg name of the tool root's manifest, None where it is absent or unreadable."""
    try:
        legs = json.loads(pathlib.Path(root, tool_rel, LEGS).read_bytes().decode("utf-8"))
    except (OSError, ValueError):
        return None
    return {leg.get("name") for leg in legs if isinstance(leg, dict)} if isinstance(legs, list) else None


#: TOOL-dTotalRecall-9 S2: the keys of one `sections` entry, and the tag each names
SECTION_KEYS = ("tag", "required", "heading")
SECTION_TAG_RE = re.compile(r"section\.[a-z0-9][a-z0-9-]*")
#: a heading's leading `<n>. `, stripped before its title is matched against a `heading` cell
SECTION_NUMBER_RE = re.compile(r"^\d+\.\s*")


def read_sections(row: dict) -> list[dict]:
    """TOOL-dTotalRecall-9 S2: the row's `sections` cell, `[{tag, required, heading}]`, or [] where the
    row has none, so a kind with no cell maps no heading and requires none. RecordKindsError naming the
    kind where the cell is not a list of such tables: each `tag` a `section.<seg>`, `required` a boolean,
    `heading` a non-empty title, no tag twice."""
    cell = row.get("sections")
    if cell is None:
        return []
    name = row.get("name", "?")
    if not isinstance(cell, list):
        raise RecordKindsError(f"kind {name}: `sections` is not a list of {{ tag, required, heading }} tables")
    seen = set()
    for i, entry in enumerate(cell, 1):
        if not isinstance(entry, dict) or sorted(entry) != sorted(SECTION_KEYS):
            raise RecordKindsError(f"kind {name}: `sections` entry {i} is not a {{ tag, required, heading }} table")
        if not (isinstance(entry["tag"], str) and SECTION_TAG_RE.fullmatch(entry["tag"])):
            raise RecordKindsError(f"kind {name}: `sections` entry {i} tag {entry['tag']!r} is not section.<seg>")
        if not isinstance(entry["required"], bool):
            raise RecordKindsError(f"kind {name}: `sections` entry {i} required {entry['required']!r} is not a boolean")
        if not (isinstance(entry["heading"], str) and entry["heading"].strip()):
            raise RecordKindsError(f"kind {name}: `sections` entry {i} heading is empty")
        if entry["tag"] in seen:
            raise RecordKindsError(f"kind {name}: `sections` names {entry['tag']} twice")
        seen.add(entry["tag"])
    return cell


def read_section_tag(sections: list[dict], heading: str) -> str | None:
    """The tag `sections` maps one heading's title to, its leading `<n>. ` stripped, or `[<tag>] <Title>`
    where `<tag>` is the entry's own (TOOL-dIndexedDesign-9 S13); None where unmapped, a heading tagged
    as another entry's section among them."""
    whole = heading.strip()
    title = SECTION_NUMBER_RE.sub("", whole)
    return next((s["tag"] for s in sections if s["heading"] == title
                 or whole == f"[{s['tag']}] {s['heading']}"), None)


#: the canonical spec sections check 12 does not require of a Tier-1 spec, its tier rule's two exceptions
#: (`check-memory-hygiene.sh`, the `t1mi` arm of the Tier-1 micro-spec sections)
SPEC_OPTIONAL = ("Production-readiness checklist", "Reuse audit")


def check_spec_sections(rows: list[dict]) -> list[str]:
    """S25's parity arm: the reds of the `spec` row's `sections` cell against the canon,
    `gen_build_index.SPEC_TITLE_NUMBERS`: the cell's headings are the canon's titles in number order, and
    each is `required` unless check 12's tier rule makes it optional (`SPEC_OPTIONAL`), and each tag is the
    one `design_lib.SPEC_SECTION_TAGS` gives its heading (TOOL-dIndexedDesign-9 S13), the table every spec
    reader finds a tagged section by. A registry with no `spec` row, or a `spec` row with no cell, maps no
    section and is not graded here."""
    from design_lib import SPEC_SECTION_TAGS
    from gen_build_index import SPEC_TITLE_NUMBERS
    row = next((r for r in rows if r.get("name") == "spec"), None)
    if row is None or row.get("sections") is None:
        return []
    try:
        cell = read_sections(row)
    except RecordKindsError as e:
        return [f"sections parity: {e}"]
    want = [t for t, _n in sorted(SPEC_TITLE_NUMBERS.items(), key=lambda kv: kv[1])]
    have = {s["heading"]: s["required"] for s in cell}
    reds = [f"sections parity: the canon's section {t!r} has no entry in the spec row's `sections`" for t in want
            if t not in have]
    reds += [f"sections parity: the spec row's section {h!r} is no title of SPEC_TITLE_NUMBERS" for h in have
             if h not in SPEC_TITLE_NUMBERS]
    reds += [f"sections parity: section {t!r} is required = {have[t]}, and check 12's tier rule makes it "
             f"{'optional' if t in SPEC_OPTIONAL else 'required'}" for t in want
             if t in have and have[t] != (t not in SPEC_OPTIONAL)]
    reds += [f"sections parity: section {s['heading']!r} is tagged {s['tag']!r}, and design_lib.SPEC_SECTION_TAGS "
             f"tags it {SPEC_SECTION_TAGS.get(s['heading'])!r}" for s in cell
             if s["heading"] in SPEC_TITLE_NUMBERS and s["tag"] != SPEC_SECTION_TAGS.get(s["heading"])]
    order = [s["heading"] for s in cell if s["heading"] in SPEC_TITLE_NUMBERS]
    if not reds and order != want:
        reds.append(f"sections parity: the spec row's `sections` run {order}, out of the canon's number order")
    return reds


def check_sections(row: dict, text: str) -> list[str]:
    """TOOL-dTotalRecall-9 S2: the tags of the row's required sections no `##` heading of `text` maps to,
    in the cell's order; [] for a kind with no cell. RecordKindsError where the cell is malformed."""
    sections = read_sections(row)
    found = set()
    for line in text.replace("\r\n", "\n").split("\n"):
        if line.startswith("## "):
            tag = read_section_tag(sections, line[3:])
            if tag:
                found.add(tag)
    return [s["tag"] for s in sections if s["required"] and s["tag"] not in found]


# -------------------------------------------------------------------------------- the population
def check_member(row: dict, path: str, text: str) -> bool:
    """TOOL-dIndexedDesign-10 S7: whether `row` declares a well-formed `member` and it admits the file `path`
    holding `text`: a tracked-path glob of the row's `home` admits the path, no glob of `not` does, and each
    regex of `lines` matches a line of the text."""
    member = row.get("member")
    if member is None or check_member_cell(member, ""):
        return False
    if not any(check_glob_path(g, path) for g in derive_home_globs(row.get("home"))
               if not g.startswith(UNTRACKED_HOMES)):
        return False
    if any(check_glob_path(g, path) for g in member.get("not", [])):
        return False
    lines = text.split("\n")
    return all(any(re.search(rx, ln) for ln in lines) for rx in member["lines"])


def derive_record_kind(path: str, written_kind: str | None, rows: list[dict], text: str | None = None) -> dict | None:
    """TOOL-dTotalRecall-42 S5: the row of the record's Serves kind, where one of that row's tracked-path
    globs admits `path`; None otherwise. Where the record has no Serves kind and `text` is given, the first
    row whose `member` admits it, `check_member`'s (TOOL-dIndexedDesign-10 S7). `written_kind` is the kind token `tree_lib.read_bindings` classified
    for a `bound` record, read once by the caller, or None for a record not `bound` (TOOL-dTotalRecall-53
    S21); it is read through `resolve_kind`, and no Serves line is parsed here. A glob admits a path segment
    by segment under `fnmatch.fnmatchcase`, the segment counts equal: `:(glob)`'s reading of a glob with no
    `**`."""
    from tree_lib import resolve_kind
    if written_kind is None:
        return None if text is None else next((r for r in rows if check_member(r, path, text)), None)
    kind = resolve_kind(written_kind)
    segs = path.split("/")
    for row in rows:
        if row.get("name") != kind:
            continue
        for g in derive_home_globs(row.get("home")):
            parts = g.split("/")
            if (not g.startswith(UNTRACKED_HOMES) and len(parts) == len(segs)
                    and all(fnmatch.fnmatchcase(s, p) for s, p in zip(segs, parts))):
                return row
    return None


def read_written_kinds(root, paths) -> dict:
    """`{path: kind token or None}`: the Serves kind `tree_lib.read_bindings` classifies for each of `paths`
    that it reads `bound`, in one call, None for every other path (TOOL-dTotalRecall-53 S21), the argument
    `derive_record_kind` takes. A conf that does not read classifies nothing."""
    from build_records import read_design_conf
    from tree_lib import read_bindings
    paths = list(dict.fromkeys(paths))
    try:
        conf = read_design_conf(root)
        conf = dict(conf, MEMORY_ROOT=(conf.get("MEMORY_ROOT") or "memory").strip().strip("/"))
        binds = read_bindings(str(root), paths, conf) if paths else {}
    except (OSError, ValueError, KeyError):
        binds = {}
    return {p: (binds.get(p) or {}).get("kind") if (binds.get(p) or {}).get("state") == "bound" else None
            for p in paths}


def scan_legacy_records(root, rows: list[dict], typed_kinds, other_kind: dict | None = None) -> dict:
    """`{row name: [path...]}`: every tracked record each `fields` row's home matches. A typed kind's row
    keeps only the paths its own name grammar (`build_records.derive_record_name`) also matches, and a
    path some typed grammar matches is kept for that kind's row alone (§8 F8), so a `…-probe-design.md`
    or an `…-acceptance-ledger.md` its glob matches falls to the untyped rows. An untyped row keeps a path
    only where `derive_record_kind` returns that row or None (TOOL-dTotalRecall-42 S5), each path it drops
    listed under the row's name in `other_kind` where the caller passes one. The population S4 grades
    before the legacy ledger takes its rows out, and the `kind-schema` slice `--seed-legacy` prints."""
    from build_records import derive_record_name
    grammars = {k: derive_record_name(k) for k in typed_kinds}
    homes = []   # (row, its tracked paths), each home read once
    for row in rows:
        schema = row.get("schema") if isinstance(row.get("schema"), dict) else {}
        home = row.get("home")
        if schema.get("form") == "fields" and isinstance(home, str) and home.strip():
            homes.append((row, read_tracked(root, home)))
    # the untyped rows' paths, their Serves kinds classified by `read_bindings` in one call (S21)
    written = read_written_kinds(root, [p for row, paths in homes if row.get("name") not in grammars for p in paths
                                        if not any(g.search(p) for g in grammars.values())])
    decided = {}   # path -> its Serves kind's admitting row, one decision per path across the rows
    out = {}
    for row, tracked in homes:
        name, keep, other = row.get("name"), [], []
        for path in tracked:
            typed = [k for k, g in grammars.items() if g.search(path)]
            if name in grammars:
                if name in typed:
                    keep.append(path)
                continue
            if typed:
                continue
            if path not in decided:
                decided[path] = derive_record_kind(path, written.get(path), rows)
            (keep if decided[path] is None or decided[path] is row else other).append(path)
        out[name] = keep
        if other_kind is not None and name not in grammars:
            other_kind[name] = other
    return out


def scan_fence_records(root, rows: list[dict], typed_kinds) -> dict:
    """`{row name: [path...]}`: every tracked record each `fence` row's tracked-path home globs match,
    narrowed as `scan_legacy_records` narrows a `fields` row's: a typed kind's row keeps the paths its name
    grammar also matches, and a path some typed grammar matches is kept for that kind's row alone."""
    from build_records import derive_record_name
    grammars = {k: derive_record_name(k) for k in typed_kinds}
    out = {}
    for row in rows:
        schema = row.get("schema") if isinstance(row.get("schema"), dict) else {}
        if schema.get("form") != "fence":
            continue
        name, keep = row.get("name"), []
        for glob in derive_home_globs(row.get("home")):
            if glob.startswith(UNTRACKED_HOMES):
                continue
            for path in read_tracked(root, glob):
                typed = [k for k, g in grammars.items() if g.search(path)]
                if ((name in typed) if name in grammars else not typed) and path not in keep:
                    keep.append(path)
        out[name] = keep
    return out


def resolve_validator(spelled):
    """S4: `(callable, "")` for a `fence` row's `<module>:<function>`, the module a `<module>.py` in this
    kit's own directory and the function a callable at its top level; `(None, reason)` where it does not
    resolve. Only a bare module name of this directory is imported, so a registry cell names no code
    elsewhere."""
    m = VALIDATOR_RE.fullmatch(spelled) if isinstance(spelled, str) else None
    if m is None:
        return None, (f"validator {spelled!r} is not <module>:<function>, a bare module of the memory-tree kit's "
                      f"directory and a function at its top level")
    module, function = m["module"], m["function"]
    if not (KIT / f"{module}.py").is_file():
        return None, f"validator {spelled}: no {module}.py in the memory-tree kit's directory"
    try:   # this module by its own name, whether it runs as a script or was loaded by path
        mod = sys.modules[__name__] if module == pathlib.Path(__file__).stem else importlib.import_module(module)
    except Exception as e:   # noqa: BLE001 — any import failure is the reason the cell does not resolve
        return None, f"validator {spelled}: {module} does not import: {type(e).__name__}: {e}"
    if pathlib.Path(getattr(mod, "__file__", "") or "").resolve().parent != KIT.resolve():
        return None, f"validator {spelled}: {module} imports from outside the memory-tree kit's directory"
    fn = vars(mod).get(function)
    if not callable(fn):
        return None, f"validator {spelled}: {module} holds no top-level function {function}"
    return fn, ""


def check_fence_records(root, rows: list[dict], typed_kinds) -> tuple[list[str], list[str]]:
    """S4's grading arm: `(reds, unarmed)`. Each `fence` row whose validator resolves runs it over every record
    `scan_fence_records` keeps for it, called `(text, path=<the record's path>, root=<the tree>)` so a
    validator may join the record to its tree (TOOL-dTotalRecall-43 S58), each red it returns prefixed
    `row <kind>: <path>:`; a row whose
    validator does not resolve is `check_row`'s red alone, skipped here. A typed row matching no record is
    `unarmed`, its line `render_unarmed_line`'s; any other empty population reds."""
    reds, unarmed = [], []
    population = scan_fence_records(root, rows, typed_kinds)
    for row in rows:
        name = row.get("name")
        if name not in population:
            continue
        fn, _why = resolve_validator((row.get("schema") or {}).get("validator"))
        if fn is None:
            continue
        paths = population[name]
        if not paths and name in typed_kinds:
            unarmed.append(render_unarmed_line(row))
        elif not paths:
            reds.append(f"row {name}: its home {row.get('home')!r} matches no tracked record")
        for p in paths:
            text = pathlib.Path(root, p).read_bytes().decode("utf-8", "replace")
            try:
                got = fn(text, path=p, root=root)
            except Exception as e:   # noqa: BLE001 — a validator that raises grades nothing, and says so
                got = [f"its validator raised {type(e).__name__}: {e}"]
            reds += [f"row {name}: {p}: {r}" for r in got]
    return reds, unarmed


def render_unarmed_line(row: dict) -> str:
    """TOOL-dTotalRecall-42 S3: a kind's line while its home holds no record, `<name>: unarmed — no
    record yet`, then `; <unarmed>` where the row carries the key, the reason naming its writer."""
    why = row.get(UNARMED)
    return f"{row.get('name')}: {UNARMED} — no record yet" + (f"; {why}" if isinstance(why, str) and why.strip() else "")


def check_stream_plan(text: str, path: str | None = None, root=None) -> list[str]:
    """S3: the reds of one stream-plan record, its one TOML fence of `[[stream]]` tables, each a `name` of
    `build_records.SEG`'s shape and `units`, a non-empty list of `{ id, order }`: a missing or unparseable
    fence, a second fence, a stream with no units or named twice, a unit with no `order`, an `order` that
    is no `int` above zero matched whole by the spec header verb's grammar (`gen_build_index.ORDER_RE`),
    and a unit id named twice (TOOL-dTotalRecall-43 S58 adds the second fence and the stream named twice).
    Given the record's `path` under the tree at `root`, a unit id `id_grammar.grammar_for(root).ID_RE`
    does not match whole, or that the `ids:` of its build's README does not hold, is red too."""
    from build_records import SEG
    from gen_build_index import ORDER_RE
    fences = TOML_FENCE_RE.findall(text)
    m = TOML_FENCE_RE.search(text)
    if m is None:
        return ["no ```toml fence: a stream plan is one TOML fence of [[stream]] tables"]
    if len(fences) > 1:
        return [f"{len(fences)} ```toml fences: a stream plan is ONE TOML fence of [[stream]] tables"]
    try:
        data = tomllib.loads(m.group(1))
    except tomllib.TOMLDecodeError as e:
        return [f"its toml fence does not parse: {e}"]
    streams = data.get("stream")
    if not (isinstance(streams, list) and streams and all(isinstance(s, dict) for s in streams)):
        return ["its toml fence holds no [[stream]] table"]
    reds, seen = [], {}
    for i, stream in enumerate(streams, 1):
        name = stream.get("name")
        at = f"stream {name}" if isinstance(name, str) and name else f"stream #{i}"
        if not (isinstance(name, str) and re.fullmatch(SEG, name)):
            reds.append(f"{at}: name {name!r} is no word of {SEG}")
        units = stream.get("units")
        if not (isinstance(units, list) and units):
            reds.append(f"{at}: no units: a stream lists one {{ id, order }} per unit")
            continue
        for j, unit in enumerate(units, 1):
            uid = unit.get("id") if isinstance(unit, dict) else None
            if not (isinstance(uid, str) and uid.strip()):
                reds.append(f"{at}: unit #{j} names no id")
                continue
            seen.setdefault(uid, []).append(at)
            if "order" not in unit:
                reds.append(f"{at}: unit {uid} carries no order")
                continue
            n = unit["order"]
            hit = ORDER_RE.search(f"· order {n}") if isinstance(n, int) and not isinstance(n, bool) and n > 0 else None
            if not (hit and hit.group(1) == str(n)):
                reds.append(f"{at}: unit {uid}: order {n!r} is no whole number above zero, the grammar a spec "
                            f"header's `· order <n>` is read by")
    reds += [f"unit {uid} is named in {' and '.join(ats)}: a unit sits in one stream"
             for uid, ats in seen.items() if len(ats) > 1]
    names = [s.get("name") for s in streams if isinstance(s.get("name"), str)]
    reds += [f"stream {n} is named {names.count(n)} times: a stream is one [[stream]] table"
             for n in dict.fromkeys(names) if names.count(n) > 1]
    if path is not None and root is not None:
        reds += check_plan_units(list(seen), path, root)
    return reds


def check_plan_units(uids: list[str], path: str, root) -> list[str]:
    """S58: the reds of a stream plan's unit ids against its tree: an id the tree's id grammar
    (`id_grammar.grammar_for(root).ID_RE`) does not match whole, and an id the `ids:` of the plan's build
    README (`<memory root>/builds/<slug>/README.md`, read by `gen_build_index.parse_front_matter`) lacks."""
    from gen_build_index import Problem, parse_front_matter
    from id_grammar import grammar_for
    id_re = grammar_for(root).ID_RE
    reds = [f"unit {u} is no id of this tree's grammar" for u in uids if not id_re.fullmatch(u)]
    segs = path.split("/")
    slug = segs[segs.index("builds") + 1] if "builds" in segs[:-1] else None
    if slug is None:
        return reds + [f"{path} sits in no build folder, so no README's ids: lists its units"]
    readme = pathlib.Path(root, *segs[:segs.index("builds") + 2], "README.md")
    try:
        ids = set(parse_front_matter(str(readme), slug).get("ids", "").split())
    except (Problem, OSError) as e:
        return reds + [f"the build README {readme.name} of {slug} does not read: {str(e).splitlines()[0]}"]
    return reds + [f"unit {u} is not in the ids: of build {slug}'s README" for u in uids if u not in ids]


def read_legacy_keys(root) -> tuple[set, str]:
    """`({(path, row name)}, note)` of the `record-kinds-legacy` ledger's `kind-schema` slice, the rows
    whose `check` field is `kind-schema` (TOOL-dTotalRecall-52); an empty set and a note saying why where
    it is unregistered, keyed by no `check` field, or its home is absent."""
    import legacy_ledger as ll
    try:
        reg = next((r for r in ll.read_registrations(root) if r.population == LEGACY), None)
    except ValueError as e:
        return set(), f"the ledger registrations do not read: {str(e).splitlines()[0]}"
    if reg is None:
        return set(), f"no [[ledger]] table registers {LEGACY}"
    if not pathlib.Path(root, reg.home).is_file():
        return set(), f"{LEGACY}'s home {reg.home} is absent"
    if "check" not in reg.fields:
        return set(), f"{LEGACY} is keyed {','.join(reg.fields)}, no check, so its kind-schema slice does not read"
    rows, _bad = ll.read_ledger(root, reg)
    at = reg.fields.index("check")
    return {(k[0], k[1]) for k in rows if k[at] == "kind-schema"}, ""


def check_owner_fields(kind: str, path: str, text: str) -> list[tuple[str, str]]:
    """S23: `[(field, why)]` of one record of a kind whose `schema.source` names its owner, the factory's
    `KINDS.<kind>.required`, graded by that owner's reader: `deviation_join.read_record` for a deviation,
    `build_records.read_record` for every other typed kind, so the gate never grades the fields with a
    grammar of its own."""
    if kind == "deviation":
        import deviation_join
        return list(deviation_join.read_record(path, text)["malformed"])
    import build_records
    if kind not in build_records.KINDS or "required" not in build_records.KINDS[kind]:
        return []
    return list(build_records.read_record(path, text, kind)[1])


def derive_field_lines(text: str, fields: list[str]) -> tuple[list[str], list[str]]:
    """`(missing, out of order)` of `fields` in one record's text, each a `**Key:**` line, bare or bulleted."""
    at, missing = [], []
    for f in fields:
        m = re.search(r"^[ \t]*(?:- )?\*\*" + re.escape(f) + r":\*\*(?:[ \t]|$)", text, re.M)
        if m:
            at.append((m.start(), f))
        else:
            missing.append(f)
    order = [f for (_, f), (_, g) in zip(at, sorted(at)) if f != g]
    return missing, order


def read_gap_keys(root) -> set | None:
    """The first-cell gap keys of every tracked `<memory root>/builds/*/build/*-gap-register.md`'s table
    rows; None where no register is tracked."""
    regs = read_tracked(root, f"{read_memory_root(root)}/builds/*/build/*-gap-register.md")
    if not regs:
        return None
    keys = set()
    for rel in regs:
        for ln in pathlib.Path(root, rel).read_bytes().decode("utf-8", "replace").splitlines():
            cells = ln.strip().split("|")
            if ln.strip().startswith("|") and len(cells) > 2 and GAP_KEY_RE.fullmatch(cells[1].strip()):
                keys.add(cells[1].strip())
    return keys


def print_gap_keys(root) -> int:
    """`--print-gap-keys`: one key per line, exit 0; exit 3 where no gap register is tracked."""
    keys = read_gap_keys(root)
    if keys is None:
        print(f"# {SAY}: no gap register is tracked, so the gap-key class is not armed here")
        return NOT_ARMED
    for k in sorted(keys):
        print(k)
    return 0


# ------------------------------------------------------------------------------------- the view
def read_view_joins(root, kit_rel: str) -> dict:
    """S2's sources, read afresh from the tree at `root`: `{"unarmed": [why...], "roles": {slot: (reads, writes)},
    "items": [(tag, inputs, returns)], "read_keys", "folders", "record_ref", "memory_root"}`. The roles and loop
    kits' modules are this install's, found by `resolve_kit_dir` from this file; their role files and their
    definition are the tree's, found from the kit directory under `root`. A kit that does not resolve, an empty
    role population or a definition that does not read is one `unarmed` reason naming it."""
    out = {"unarmed": [], "roles": {}, "items": [], "read_keys": frozenset(), "folders": {}, "record_ref": None,
           "memory_root": "memory"}
    here = pathlib.Path(root, kit_rel)
    try:
        out["memory_root"] = read_memory_root(root)
    except (OSError, ValueError):
        pass
    try:
        code = resolve_kit_dir("roles", "roles_lib.py", KIT)
        if str(code) not in sys.path:
            sys.path.append(str(code))
        import roles_lib
        out["read_keys"], out["folders"] = roles_lib.READ_KEYS, dict(roles_lib.WRITE_FOLDERS)
        tree = resolve_kit_dir("roles", "roles_lib.py", here)
        roles = roles_lib.load_roles(tree)
        if not roles:
            out["unarmed"].append(f"the roles kit at {tree.as_posix()} holds no role under agents/, so no role reads "
                                  f"or writes a kind")
        for slot, role in roles.items():
            keys = role.get("keys") or {}
            reads = {roles_lib.parse_read_key(k)[0] for k in str(keys.get("reads") or "").split(",") if k.strip()}
            out["roles"][slot] = (reads, str(keys.get("writes") or "").strip())
    except LookupError as e:
        out["unarmed"].append(f"the roles kit does not resolve: {e}")
    except Exception as e:   # noqa: BLE001 — `RolesError`, the roles kit's one refusal, is a bare Exception
        out["unarmed"].append(f"the roles kit's role files do not read: {type(e).__name__}: {e}")
    try:
        code = resolve_kit_dir("loop", "loop_lib.py", KIT)
        if str(code) not in sys.path:
            sys.path.append(str(code))
        import loop_items
        import loop_lib
        out["record_ref"] = loop_items.derive_record_ref
        data, where = loop_lib.read_definition(resolve_kit_dir("loop", "loop_lib.py", here))
        for r in loop_lib.read_item_rows(data, where):
            inputs = r.get("inputs") if isinstance(r.get("inputs"), list) else []
            returns = r.get("returns")
            out["items"].append((str(r.get("tag") or "?"), [i for i in inputs if isinstance(i, str)],
                                 [x for x in (returns if isinstance(returns, list) else [returns]) if isinstance(x, str)]))
    except LookupError as e:
        out["unarmed"].append(f"the loop kit does not resolve: {e}")
    except (ImportError, OSError, ValueError) as e:   # LoopError is a ValueError naming the file and the row
        out["unarmed"].append(f"the loop kit's definition does not read: {type(e).__name__}: {e}")
    return out


def derive_read_by(row: dict, joins: dict) -> list[str]:
    """The roles whose `reads:` holds one of the row's `readers`, then the items whose `inputs` hold a typed
    record reference to the row's kind; never an input's prose."""
    keys = set(row.get("readers") or []) if isinstance(row.get("readers"), list) else set()
    roles = [slot for slot, (reads, _w) in sorted(joins["roles"].items()) if reads & keys]
    want = f"record-kind.{row.get('name')}"
    ref = joins["record_ref"]
    items = [tag for tag, inputs, _r in joins["items"]
             if ref and any((got := ref(i.partition(":")[2])) and got[0] == want for i in inputs)]
    return roles + items


def derive_folder_glob(folder: str, memory_root: str) -> str | None:
    """A `WRITE_FOLDERS` value as a home-glob prefix, `<slug>` read as `*`; None for a value that is no folder."""
    if not folder.endswith("/"):
        return None
    return folder.replace("{{MEMORY_ROOT}}", memory_root).replace("<slug>", "*")


def derive_written_by(row: dict, joins: dict) -> list[str]:
    """The roles whose `writes:` folder covers one of the row's homes, then the items whose `returns` reads as
    the row's kind."""
    homes = derive_home_globs(row.get("home"))
    roles = []
    for slot, (_reads, writes) in sorted(joins["roles"].items()):
        prefix = derive_folder_glob(joins["folders"].get(writes, ""), joins["memory_root"])
        if prefix and any(h.startswith(prefix) for h in homes):
            roles.append(slot)
    want, ref = f"record-kind.{row.get('name')}", joins["record_ref"]
    items = [tag for tag, _i, returns in joins["items"]
             if ref and any((got := ref(x)) and got[0] == want for x in returns)]
    return roles + items


def render_kind_region(rows: list[dict], joins: dict) -> str:
    """The `gen:record-kinds` region, its markers included: one table line per row, its `Read by` and
    `Written by` cells derived from `joins` (`unarmed` where they are), each `|` in a value written `\\|`."""
    def render_cell(v):
        if isinstance(v, list):
            return ", ".join(render_cell(x) for x in v) if v else "—"
        return ("`" + v.replace("|", "\\|") + "`") if isinstance(v, str) and v else "—"
    def render_join(names):
        return UNARMED if joins["unarmed"] else render_cell(names)
    def render_purpose(purpose):   # the text as prose, its `|` escaped; `—` for a pending or no purpose
        text = purpose.get("text") if isinstance(purpose, dict) else None
        return text.replace("|", "\\|") if isinstance(text, str) and text else "—"
    pending = sum(1 for r in rows if isinstance(r.get("purpose"), dict) and "pending" in r["purpose"])
    lines = [REGION_OPEN, "", f"{len(rows)} kinds · {pending} purposes pending", "",
             "| Kind | Tag | Home | Writer | Read by | Written by | Check | Purpose |",
             "|---|---|---|---|---|---|---|---|"]
    lines += [f"| {render_cell(r.get('name'))} | {render_cell(r.get('tag'))} | {render_cell(r.get('home'))} | "
              f"{render_cell(r.get('writer'))} | {render_join(derive_read_by(r, joins))} | "
              f"{render_join(derive_written_by(r, joins))} | {render_cell(r.get('check'))} | "
              f"{render_purpose(r.get('purpose'))} |" for r in rows]
    return "\n".join(lines + ["", REGION_CLOSE])


def derive_region_span(text: str) -> tuple[int, int] | None:
    """The span of the region, open marker line through close marker, or None where either marker line
    is missing; a malformed pair is `scan_pair`'s RegionError, naming the rule."""
    lines = text.split("\n")
    if not all(any(check_marker_line(line, m) for line in lines) for m in (REGION_OPEN, REGION_CLOSE)):
        return None
    o, c = scan_pair(lines, REGION_OPEN, REGION_CLOSE)
    return sum(len(line) + 1 for line in lines[:o]), sum(len(line) + 1 for line in lines[:c]) + len(REGION_CLOSE)


def write_kind_region(root, kit_rel: str | None = None) -> int:
    """`--write`: the template's region replaced by its render; exit 2 where the markers are missing."""
    kit_rel = kit_rel or derive_kit_rel()
    rows = read_record_kinds(root, kit_rel) or []
    path = pathlib.Path(root, kit_rel, TEMPLATE)
    text = path.read_bytes().decode("utf-8")
    try:
        span, why = derive_region_span(text), "holds no"
    except RegionError as e:
        span, why = None, f"holds a malformed (rule {e.rule}: {e})"
    if span is None:
        print(f"{SAY}: refused · {TEMPLATE} {why} {REGION_OPEN} … {REGION_CLOSE} region")
        return 2
    joins = read_view_joins(root, kit_rel)
    for why in joins["unarmed"]:
        print(f"{SAY}: {UNARMED} — {why}; the view's read-by and written-by cells say so")
    new = text[:span[0]] + render_kind_region(rows, joins) + text[span[1]:]
    if new != text:
        path.write_bytes(new.encode("utf-8"))
    print(f"{SAY}: wrote the region of {TEMPLATE}, {len(rows)} rows" if new != text else f"{SAY}: region current")
    return 0


# -------------------------------------------------------------------------------------- the gate
def check_readers(rows: list[dict], joins: dict) -> list[str]:
    """S1's reader grammar: each key of a row's `readers` a member of `READ_KEYS` some role's `reads:` names."""
    read = set().union(*(reads for reads, _w in joins["roles"].values())) if joins["roles"] else set()
    reds = []
    for row in rows:
        for key in row.get("readers") or [] if isinstance(row.get("readers"), list) else []:
            if key not in joins["read_keys"]:
                reds.append(f"row {row.get('name')}: reader {key!r} is no read key of the roles kit's READ_KEYS")
            elif key not in read:
                reds.append(f"row {row.get('name')}: reader {key!r} is a read key no role's `reads:` names")
    return reds


def check_writer_programs(rows: list[dict], root, tool_rel: str) -> list[str]:
    """TOOL-dLinkedLibrary-116 S7, the writer-resolves arm: a red per row whose `writer` names a program not in
    the tree. `hand` is skipped; a `generator:<path>` cell's path, `{prefix}` resolved, must be a tracked file;
    any other cell's first word, where it ends `.py`, `.js` or `.sh`, must be the basename of a tracked file
    anywhere, since the cell names a program and not a path. The program is resolved, never run."""
    p = run_git(root, "ls-files", "-z")
    if p.returncode != 0:
        return [f"writer: {UNARMED} — git ls-files refused: {p.stderr.strip()}"]
    tracked = {x for x in p.stdout.split("\0") if x}
    names = {x.rsplit("/", 1)[-1] for x in tracked}
    reds = []
    for row in rows:
        cell = row.get("writer")
        if not isinstance(cell, str) or not cell.strip() or cell.strip() == "hand":
            continue
        if cell.startswith("generator:"):
            path = resolve_prefix_token(cell[len("generator:"):].strip(), tool_rel)
            if path not in tracked:
                reds.append(f"row {row.get('name')}: its writer {cell!r} names {path}, which is no tracked file")
            continue
        program = cell.split()[0]
        if program.endswith((".py", ".js", ".sh")) and program.rsplit("/", 1)[-1] not in names:
            reds.append(f"row {row.get('name')}: its writer program {program} is the basename of no tracked file")
    return reds


def derive_pocket_segments(rows: list[dict]) -> list[tuple]:
    """`(row name, first segment)` for every `<git-common-dir>/` home glob of `rows`, the segment an `fnmatch`
    pattern over a common dir's top-level entry (TOOL-dOwnedPocket-1 S3)."""
    return [(r.get("name"), g[len(COMMON_DIR_HOME):].split("/")[0]) for r in rows
            for g in derive_home_globs(r.get("home")) if g.startswith(COMMON_DIR_HOME)]


def read_branch_pockets(root, kit_rel: str, entries: list[str]) -> tuple[dict, list[str]]:
    """TOOL-dOwnedPocket-1's rule D: `({entry: sorted '<branch> row <row>' pairs}, lines)` for the `entries` no
    working-tree row matches. Every local branch's committed registry is read in one batch; a branch none of whose
    segments matches an entry is dropped, and each other's ADDED segments are those its registry declares and the
    registry at its merge-base with HEAD does not: every one where that registry is absent or the two share no
    history (`git merge-base` exits 1), none where it is not a blob, is not UTF-8 or does not parse, or where
    `git merge-base` exits otherwise; only a registry the merge-base does not hold counts as absent
    (TOOL-dOwnedPocket-2 S1). An entry an added segment matches is that branch's. `lines` is
    `branches · <r> read · <k> merge-base(s)`, or `branches unread: <why>` with no pair where git refuses or cannot
    start the branch listing or a batch read, times out on the listing, or where the registry's path holds a line
    break: fail closed, so the arm reds as before."""
    reg_rel = f"{kit_rel}/{REGISTRY}"
    if "\n" in reg_rel or "\r" in reg_rel:   # a batch name holding a line break is the caller's to keep out
        return {}, [f"pocket · branches unread: the registry's path {reg_rel!r} holds a line break"]

    def derive_blob_segments(kind, body):   # an absent registry declares nothing; an unreadable one None
        if kind is None:
            return []
        if kind != "blob":
            return None
        try:
            return derive_pocket_segments(parse_record_kinds(body.decode("utf-8")))
        except (UnicodeDecodeError, RecordKindsError):
            return None
    try:
        p = run_git(root, "for-each-ref", "--format=%(refname)", "refs/heads")
        if p.returncode != 0:
            return {}, [f"pocket · branches unread: git for-each-ref refused: {p.stderr.strip()}"]
        refs = [ln for ln in p.stdout.splitlines() if ln.strip()]
        tips = {name: (kind, body) for name, kind, body in read_batch_objects(root, [f"{ref}:{reg_rel}" for ref in refs])}
        declared = {ref: derive_blob_segments(*tips[f"{ref}:{reg_rel}"]) or [] for ref in refs}
        bases, merge_bases = {}, 0
        for ref in refs:   # one `git merge-base` per branch whose segments match an entry
            if not any(fnmatch.fnmatchcase(e, seg) for _n, seg in declared[ref] for e in entries):
                continue
            mb = run_git(root, "merge-base", "HEAD", ref)
            merge_bases += 1
            if mb.returncode in (0, 1):   # 1: no shared history, so nothing is subtracted
                bases[ref] = mb.stdout.strip() if mb.returncode == 0 else None
        base_blobs = {name: (kind, body) for name, kind, body in
                      read_batch_objects(root, dict.fromkeys(f"{sha}:{reg_rel}" for sha in bases.values() if sha))}
    except OSError as e:
        return {}, [f"pocket · branches unread: {e}"]
    pairs: dict = {}
    for ref, sha in bases.items():
        base = derive_blob_segments(*base_blobs[f"{sha}:{reg_rel}"]) if sha else []
        if base is None:   # a merge-base registry that is not a blob, is not UTF-8 or does not parse adds nothing
            continue
        added = {seg for _n, seg in declared[ref]} - {seg for _n, seg in base}
        for name, seg in declared[ref]:
            for e in entries:
                if seg in added and fnmatch.fnmatchcase(e, seg):
                    pairs.setdefault(e, set()).add(f"{ref.removeprefix('refs/heads/')} row {name}")
    return ({e: sorted(v) for e, v in pairs.items()},
            [f"pocket · branches · {len(refs)} read · {merge_bases} merge-base(s)"])


def check_pockets(root, rows: list[dict], kit_rel: str) -> tuple[list[str], list[str]]:
    """S6's pocket arm: `(lines, reds)` over the top-level entries of the common git dir, git's own
    (`GIT_OWN`) skipped, each other entry matched against every working-tree row's `<git-common-dir>/` home glob
    on its first segment. An entry no such row matches is another branch's where a local branch's committed
    registry at `kit_rel` adds a matching home since its merge-base with HEAD (`read_branch_pockets`, read only
    when some entry is unmatched, TOOL-dOwnedPocket-1); any other is a red naming it and the remedy. It lists,
    never reads."""
    try:
        common = common_git_dir(pathlib.Path(root))
        entries = sorted(p.name for p in common.iterdir())
    except (RecordKindsError, OSError) as e:
        return [], [f"pocket: {UNARMED} — the common git dir does not list: {e}"]
    segments = derive_pocket_segments(rows)
    hits, own = {}, 0
    for entry in entries:
        if any(fnmatch.fnmatchcase(entry, pat) for pat in GIT_OWN):
            own += 1
            continue
        hits[entry] = sorted({str(n) for n, seg in segments if fnmatch.fnmatchcase(entry, seg)})
    unmatched = [e for e, hit in hits.items() if not hit]
    foreign, branch_lines = read_branch_pockets(root, kit_rel, unmatched) if unmatched else ({}, [])
    lines, reds = [], []
    for entry, hit in hits.items():
        if hit:
            lines.append(f"pocket · {entry} · {', '.join(hit)}")
        elif entry in foreign:
            lines.append(f"pocket · {entry} · another branch's · {', '.join(foreign[entry])}")
        else:
            lines.append(f"pocket · {entry} · no row")
            reds.append(f"pocket {entry}: no row's `{COMMON_DIR_HOME}` home matches this entry of {common.as_posix()}, "
                        f"and no local branch adds one since its merge-base with HEAD; register its family as a "
                        f"witness row, commit the row on the branch whose code writes it, or move it out of the common dir")
    lines += branch_lines
    lines.append(f"pocket · {len(entries)} entries of {common.as_posix()} · {own} git's own · "
                 f"{len(hits) - len(unmatched)} matched · {len(foreign)} another branch's · {len(reds)} unmatched")
    return lines, reds


HOMELESS = "homeless records"


def check_glob_path(glob: str, path: str) -> bool:
    """Whether one tracked-path glob admits `path` as `:(glob)` reads it: segment by segment under
    `fnmatch.fnmatchcase`, a `**` segment standing for any number of segments, so `*` never crosses a `/`."""
    parts, segs = glob.split("/"), path.split("/")
    if "**" not in parts:
        return len(parts) == len(segs) and all(fnmatch.fnmatchcase(s, p) for s, p in zip(segs, parts))
    k = parts.index("**")
    head, tail = parts[:k], parts[k + 1:]
    if len(segs) < len(head) + len(tail) + (0 if tail else 1):
        return False
    if not all(fnmatch.fnmatchcase(s, p) for s, p in zip(segs, head)):
        return False
    return not tail or check_glob_path("/".join(tail), "/".join(segs[len(segs) - len(tail):]))


NOT_RECORDS = "not-records"


def read_not_record_globs(root, kit_rel: str | None = None) -> tuple[list[str], list[str]]:
    """`(globs, reds)`: the registry's top-level `not-records` list (TOOL-dTotalRecall-53 S23, §8 F4), each
    entry `{ glob, why }`, a tracked-path glob of files under the memory root that are no record, and why. An
    entry that is no table with a non-empty string `glob` and `why` is one red naming its place; an absent
    list reads as none. RecordKindsError where the registry does not parse."""
    path = pathlib.Path(root, kit_rel or derive_kit_rel(), REGISTRY)
    if not path.is_file():
        return [], []
    try:
        entries = tomllib.loads(path.read_bytes().decode("utf-8")).get(NOT_RECORDS, [])
    except (UnicodeDecodeError, tomllib.TOMLDecodeError) as e:
        raise RecordKindsError(f"{REGISTRY} does not parse: {e}") from None
    if not isinstance(entries, list):
        return [], [f"{NOT_RECORDS}: is no list of {{ glob, why }} tables"]
    globs, reds = [], []
    for n, e in enumerate(entries, 1):
        if not (isinstance(e, dict) and all(isinstance(e.get(k), str) and e[k].strip() for k in ("glob", "why"))):
            reds.append(f"{NOT_RECORDS} entry {n}: is no {{ glob, why }} table with both values non-empty strings")
            continue
        globs.append(e["glob"])
    return globs, reds


def check_homeless_records(root, rows: list[dict], kit_rel: str | None = None) -> tuple[list[str], list[str]]:
    """S1 (gap-mem-16), the arm `homeless records`, widened by TOOL-dTotalRecall-53 S23: `(lines, reds)` over
    every tracked file under the memory root and outside its `builds/`, bound or not. Each is homed when a
    row's tracked-path home glob admits it, a `member` row's only where that `member` admits the file too, its
    text read from the tree (TOOL-dIndexedDesign-10 S7); is no record when a glob of the registry's `not-records` list
    (`read_not_record_globs`) admits it, or is red, named by path. It prints the population and each share,
    and reds an empty population, where it selects nothing."""
    mr = read_memory_root(root)
    globs = [g for r in rows if "member" not in r for g in derive_home_globs(r.get("home"))
             if not g.startswith(UNTRACKED_HOMES)]
    members = [r for r in rows if "member" in r]

    def check_member_home(path):
        """Whether a `member` row admits the tracked file at `path`; False where the tree holds no such file."""
        try:
            text = pathlib.Path(root, path).read_bytes().decode("utf-8", "replace") if members else ""
        except OSError:
            return False
        return any(check_member(r, path, text) for r in members)
    not_records, reds = read_not_record_globs(root, kit_rel)
    reds = [f"{HOMELESS}: {r}" for r in reds]
    population = [p for p in read_tracked(root, f"{mr}/**") if not p.startswith(f"{mr}/builds/")]
    homed = other = homeless = 0
    for path in population:
        if any(check_glob_path(g, path) for g in globs) or check_member_home(path):
            homed += 1
        elif any(check_glob_path(g, path) for g in not_records):
            other += 1
        else:
            homeless += 1
            reds.append(f"{HOMELESS}: {path} is under {mr}/ outside builds/ and neither a row's home nor a "
                        f"`{NOT_RECORDS}` glob admits it: give its kind a row whose `home` glob matches it, or "
                        f"declare it in the registry's `{NOT_RECORDS}` list with why it is no record")
    if not population:
        reds.append(f"{HOMELESS}: the arm selects nothing: no tracked file under {mr}/ outside builds/, so it "
                    f"grades nothing")
    return [f"{HOMELESS} · {len(population)} file(s) under {mr}/ outside builds/ · {homed} homed · {other} not "
            f"records · {homeless} homeless"], reds


def check_serves_aliases(root, kit_rel: str, tool_rel: str) -> tuple[str, list[str]]:
    """S13's join: `(line, reds)`, the runlog kit's `SERVES_ALIASES`, read from its `record.py` by `ast`, held
    to the `tree_lib.KIND_ALIASES` keys whose target is `log`; `unarmed` and no red where that kit is absent."""
    from tree_lib import KIND_ALIASES
    want = sorted(a for a, t in KIND_ALIASES.items() if t == "log")
    try:
        kit = resolve_kit_dir("runlog", "record.py", pathlib.Path(root, kit_rel))
    except LookupError:
        return f"alias · {UNARMED} — no runlog kit in this tree, so its SERVES_ALIASES is joined to nothing", []
    rel = pathlib.Path(os.path.relpath(kit / "record.py", pathlib.Path(root).absolute())).as_posix()  # gov:one-root — the kit was resolved from this root
    try:
        got = read_schema_source(root, f"{rel}:SERVES_ALIASES", tool_rel)
    except RecordKindsError as e:
        return f"alias · {rel} · red", [f"alias SERVES_ALIASES: {e}"]
    if not isinstance(got, list) or sorted(got) != want:
        return (f"alias · {rel} · red", [f"alias SERVES_ALIASES: {rel} holds {got!r}, and tree_lib's KIND_ALIASES "
                                         f"names {want!r} for `log`: the alias's two homes drift"])
    return f"alias · {rel} · SERVES_ALIASES {', '.join(got)} · held to KIND_ALIASES", []


def read_code_paths(root, tool_rel: str) -> list[str]:
    """Every tracked `*.py`, `*.sh` and `*.js` file under the tool root, sorted: the code census's one walk,
    read by the alias census here and the writer census of `record_causes.py` (TOOL-dTotalRecall-36 S7)."""
    return sorted({p for ext in ("py", "sh", "js")
                   for p in read_tracked(root, f"{tool_rel}/**/*.{ext}" if tool_rel else f"**/*.{ext}")})


def derive_alias_hit(ln: str, shell: bool, constant: bool = True) -> bool:
    """Whether one code line spells a `tree_lib.KIND_ALIASES` key as a comparison (TOOL-dTotalRecall-40 S2,
    widened by TOOL-dTotalRecall-53 S19 S39): a quoted literal that is an operand of `==`, `!=`, `===` or
    `!==`, or a member of the bracket after ` in (` or ` in [`; a whole alternative of a parenthesized
    alternation of two or more, the regex form an `awk` or `grep` pattern spells; where `constant`, a key
    quoted on the line of an assignment to a module constant, `NAME = ...`, the tool root's alias tables;
    and in a `*.sh` file a `case` pattern's alternative, quoted or bare."""
    from tree_lib import KIND_ALIASES
    aliases = sorted(KIND_ALIASES)
    quoted = r"""(?P<q>["'])(?:%s)(?P=q)""" % "|".join(re.escape(a) for a in aliases)
    if re.search(rf"(?:==|!=)=?\s*{quoted}", ln) or re.search(rf"{quoted}\s*(?:==|!=)", ln):
        return True
    if any(re.search(quoted, g) for g in re.findall(r" in [(\[]([^)\]]*)", ln)):
        return True
    for group in re.findall(r"\(([^()\n]*\|[^()\n]*)\)", ln):   # a regex alternation: each alternative whole
        if any(alt.strip().removeprefix("?:").strip() in aliases for alt in group.split("|")):
            return True
    if constant and re.match(rf"[A-Z_][A-Z0-9_]* = .*{quoted}", ln):
        return True
    m = re.match(r"^\s*\(?([^()]*)\)", ln) if shell else None
    return bool(m and any(re.fullmatch(quoted, alt.strip()) or alt.strip() in aliases for alt in m[1].split("|")))


def check_alias_compares(root, tool_rel: str) -> tuple[list[str], list[str]]:
    """TOOL-dTotalRecall-40 S2's alias census: `(lines, reds)` over every tracked `*.py`, `*.sh` and `*.js`
    file under the tool root, each line `derive_alias_hit` reads as a comparison of a retired kind token. A
    hit is red unless the census marker on its line, `# census: kept alias-compare <reason>` (`//` in
    JavaScript, `id_grammar.read_kept_reason`, TOOL-dTotalRecall-53 S34), keeps it, printed `kept <reason>`.
    Then the build folders' Python scripts, `<memory root>/builds/*/build/*.py`, each read below its
    `BIND_HEAD_LINES` binding head (TOOL-dTotalRecall-53 S22) by every form but the module constant, a hit
    kept only where `tree_lib.read_kept_path` answers for its file's row of `root`'s
    `census-kept-paths.txt`, census `check_alias_compares` (TOOL-dTotalRecall-56 S1, TOOL-dTotalRecall-65 S2). A
    registry holding a malformed row, one of an unknown census, a second row for one census and path
    (TOOL-dTotalRecall-70 S11), or one outside `tree_lib.build_kept_path_re`'s domain, is one red naming it,
    and the walk reads every hit unkept (TOOL-dTotalRecall-57 S1 S3). A row whose file the walk lists no hit in,
    its compare gone or the file not walked, is one red, drained (TOOL-dTotalRecall-66 S3). Each line of those scripts, head included,
    carrying this census's marker is red, whatever row keeps the file and outside that walk's count line
    (TOOL-dTotalRecall-58 S3). A count line closes each walk. It reads, never writes."""
    from id_grammar import check_marker_domain, read_kept_reason
    from tree_lib import BIND_HEAD_LINES, CENSUS_KEPT_REGISTRY, read_kept_path, read_kept_rows
    paths = read_code_paths(root, tool_rel)
    lines, reds, n_kept = [], [], 0
    for path in paths:
        text = pathlib.Path(root, path).read_bytes().decode("utf-8", "replace")
        for n, ln in enumerate(text.splitlines(), 1):
            if not derive_alias_hit(ln, path.endswith(".sh")):
                continue
            reason = read_kept_reason(ln, ALIAS_COMPARE_CENSUS)
            if reason:
                n_kept += 1
                lines.append(f"alias-compare · {path}:{n} · kept {reason}")
                continue
            lines.append(f"alias-compare · {path}:{n} · red")
            reds.append(f"alias-compare {path}:{n}: compares a retired kind token raw, {ln.strip()[:120]!r}; read "
                        f"the kind through tree_lib.resolve_kind, or mark the line "
                        f"`# census: kept {ALIAS_COMPARE_CENSUS} <reason>`")
    lines.append(f"alias-compare · {len(paths)} code files under {tool_rel or '.'} · {n_kept + len(reds)} hits · "
                 f"{n_kept} kept · {len(reds)} red")
    try:   # TOOL-dTotalRecall-57 S1: a row naming an editable file is red, and the walk reads every hit unkept
        kept, admitted = read_kept_rows("check_alias_compares", root), True
    except ValueError as exc:
        reds.append(f"alias-compare {exc}")
        kept, admitted = {}, False
    folder = f"{read_memory_root(root)}/builds/*/build"
    scripts, b_kept, b_red, hits = read_tracked(root, f"{folder}/*.py"), 0, 0, set()
    for path in scripts:
        text = pathlib.Path(root, path).read_bytes().decode("utf-8", "replace")
        for n, finding in check_marker_domain(path, text, ALIAS_COMPARE_CENSUS):
            lines.append(f"{ALIAS_COMPARE_CENSUS} · {path}:{n} · red · marker in a build folder")
            reds.append(finding)
        for n, ln in enumerate(text.splitlines()[BIND_HEAD_LINES:], BIND_HEAD_LINES + 1):
            if not derive_alias_hit(ln, False, constant=False):   # a script's word list is no alias table
                continue
            hits.add(path)
            row = read_kept_path("check_alias_compares", path, root) if admitted else None
            reason = row["reason"] if row else None
            if reason:
                b_kept += 1
                lines.append(f"alias-compare · {path}:{n} · kept {reason}")
                continue
            b_red += 1
            lines.append(f"alias-compare · {path}:{n} · red")
            reds.append(f"alias-compare {path}:{n}: compares a retired kind token raw, {ln.strip()[:120]!r}; ask "
                        f"its owner to read the kind through tree_lib.resolve_kind, or key the file in "
                        f"{CENSUS_KEPT_REGISTRY} with its reason")
    for path in kept:   # TOOL-dTotalRecall-66 S3: a row cannot outlive its hit
        if path not in hits:
            why = "holds no raw compare" if path in scripts else "is no file the build-folder walk reads"
            lines.append(f"alias-compare · kept row · {path} · red · drained")
            reds.append(f"alias-compare {CENSUS_KEPT_REGISTRY} {path}: {why}, so the row keeps nothing; drain the row")
    lines.append(f"alias-compare · {len(scripts)} script(s) under {folder} · {b_kept + b_red} hits · {b_kept} kept · "
                 f"{b_red} red")
    return lines, reds


def check_ledger_homes(root, rows: list[dict], legs: set) -> tuple[list[str], list[str]]:
    """`(lines, reds)` of each `rows` row whose home and check are `LEDGER_HOME` (TOOL-dLinkedLibrary-8 S1): each
    `[[ledger]]` registration `legacy_ledger.read_registrations` reads, its `leg` a leg of `legs` or red naming the
    row and the leg, its `home` tracked or one `<row>: unseeded <home>` line, never red. A registration file that
    does not read is red, naming why."""
    named = [r.get("name") for r in rows if r.get("home") == LEDGER_HOME and r.get("check") == LEDGER_HOME
             and isinstance(r.get("schema"), dict) and r["schema"].get("form") == "rows"]
    if not named:
        return [], []
    import legacy_ledger  # noqa: E402  the ledger factory beside this file, its registrations' one reader
    try:
        regs = legacy_ledger.read_registrations(root)
    except ValueError as e:
        return [], [f"row {n}: the [[ledger]] registrations do not read: {str(e).splitlines()[0]}" for n in named]
    lines, reds = [], []
    for name in named:
        for reg in regs:
            if reg.leg not in legs:
                reds.append(f"row {name}: the [[ledger]] {reg.population} of {reg.source} names the leg {reg.leg!r}, "
                            f"no leg of {LEGS}")
            if not read_tracked(root, reg.home):
                lines.append(f"{name}: unseeded {reg.home}")
    return lines, reds


def check_record_kinds(root, typed_kinds=None, kit_rel: str | None = None) -> tuple[list[str], int]:
    """S3, S4, S6 and the gap-key join over the tree at `root`: `(lines, exit)`. `typed_kinds` stands in
    for `tree_lib.TYPED_RECORD_KINDS` (the fixture's list)."""
    if typed_kinds is None:
        from tree_lib import TYPED_RECORD_KINDS as typed_kinds
    kit_rel = kit_rel or derive_kit_rel()
    tool_rel = derive_tool_rel(kit_rel)
    try:
        rows = read_record_kinds(root, kit_rel)
    except RecordKindsError as e:
        return [f"{SAY}: refused · {e}"], 2
    if not rows:
        return [f"{SAY}: unarmed — the registry {kit_rel}/{REGISTRY} holds no row", f"{SAY}: red"], 1
    try:
        value, value_note = read_map_purpose(root)
    except RecordKindsError as e:
        return [f"{SAY}: refused · {e}"], 2
    legs = read_leg_names(root, tool_rel)
    reds = [] if legs is not None else [f"{tool_rel}/{LEGS} is absent or unreadable, so no `check` resolves"]
    legs = legs or set()
    names = [r.get("name") for r in rows]
    for n, row in enumerate(rows, 1):
        reds += check_row(row, n, legs, root, tool_rel)
    reds += check_writer_programs(rows, root, tool_rel)
    reds += [f"row {k}: declared twice" for k in sorted({x for x in names if isinstance(x, str) and names.count(x) > 1})]
    ledger_lines, ledger_reds = check_ledger_homes(root, rows, legs)
    reds += ledger_reds
    by_name = {r.get("name"): r for r in rows}
    for k in typed_kinds:
        src = (by_name.get(k, {}).get("schema") or {}).get("source", "") if isinstance(by_name.get(k, {}).get("schema"), dict) else ""
        if k not in by_name:
            reds.append(f"typed kind {k}: the factory's kind list names it and no row declares it")
        elif not FACTORY_SOURCE.search(src or ""):
            reds.append(f"row {k}: a typed kind's row reads its fields from the factory's KINDS.{k}.required")
    for row in rows:
        schema = row.get("schema") if isinstance(row.get("schema"), dict) else {}
        m = FACTORY_SOURCE.search(str(schema.get("source") or ""))
        if m and (m[1] not in typed_kinds or m[1] != row.get("name")):
            reds.append(f"row {row.get('name')}: a factory row naming {m[1]}, which is no member of the factory's "
                        f"kind list under this name")
    joins = read_view_joins(root, kit_rel)
    reds += [f"{UNARMED} — {why}, so the view's read-by and written-by cells are no derivation" for why in joins["unarmed"]]
    if not joins["unarmed"]:
        reds += check_readers(rows, joins)
    from tree_lib import resolve_kind
    legacy, note = read_legacy_keys(root)
    legacy = {(p, resolve_kind(s)) for p, s in legacy}   # S7: a row keyed `journal` stands for `log`, bytes kept
    other_kind = {}
    population = scan_legacy_records(root, rows, typed_kinds, other_kind)
    fenced = scan_fence_records(root, rows, typed_kinds)
    counts, unarmed, graded_paths = [], [], {}
    for row in rows:
        name, schema = row.get("name"), row.get("schema") if isinstance(row.get("schema"), dict) else {}
        waits = False   # an untyped `fields` row whose key passes its empty home (TOOL-dIndexedDesign-8 S14)
        if UNARMED in row:   # TOOL-dTotalRecall-42 S2: a `fields` row's or a typed `fence` row's reason, while it grades nothing
            why, held = row[UNARMED], population.get(name) or fenced.get(name) or []
            if not (isinstance(why, str) and why.strip()):
                reds.append(f"row {name}: `{UNARMED}` is no non-empty string: name the writer that will arm the kind")
            elif schema.get("form") not in GRADED_FORMS:
                reds.append(f"row {name}: `{UNARMED}` on a {schema.get('form')!r} row: only a `fields` or `fence` "
                            f"row carries the key")
            elif name not in typed_kinds and schema.get("form") != "fields":
                reds.append(f"row {name}: `{UNARMED}` on an untyped `fence` row: only a `fields` row's or a typed kind's "
                            f"empty home reads unarmed")
            elif held:
                reds.append(f"row {name}: `{UNARMED}` beside {len(held)} graded record(s): the kind is armed, so "
                            f"delete the key")
            else:
                waits = True
        if name in fenced:   # S4: graded by `check_fence_records` below, 0 where its validator does not resolve
            counts.append(f"{name} fence {len(fenced[name]) if resolve_validator(schema.get('validator'))[0] else 0} graded")
            continue
        if name not in population:
            counts.append(f"{name} {schema.get('form', '?')}")
            continue
        paths = population[name]
        if not paths and (waits or name in typed_kinds):
            unarmed.append(render_unarmed_line(row))
        elif not paths and not other_kind.get(name):   # the home's paths before the Serves kind narrows them
            reds.append(f"row {name}: its home {row.get('home')!r} matches no tracked record")
        old = [p for p in paths if (p, name) in legacy]
        new = [p for p in paths if (p, name) not in legacy]
        graded_paths[name] = new
        tail = f" {len(other_kind[name])} other-kind" if name in other_kind else ""
        counts.append(f"{name} {len(new)} graded {len(old)} legacy{tail}")
        owner = FACTORY_SOURCE.search(str(schema.get("source") or ""))
        for p in new:
            text = pathlib.Path(root, p).read_bytes().decode("utf-8", "replace")
            if owner and owner[1] == name:   # S23: the owner's reader grades its kind, never this gate's grammar
                reds += [f"row {name}: {p} carries no **{f}:** line" if why == "is missing" else f"row {name}: {p}: {f} {why}"
                         for f, why in check_owner_fields(name, p, text)]
                continue
            missing, order = derive_field_lines(text, schema.get("fields", []))
            reds += [f"row {name}: {p} carries no **{f}:** line" for f in missing]
            if order:
                reds.append(f"row {name}: {p} carries {', '.join(order)} out of the row's order")
    fence_reds, fence_unarmed = check_fence_records(root, rows, typed_kinds)
    reds += fence_reds
    unarmed += fence_unarmed
    keys = read_gap_keys(root)
    if not keys:
        reds.append("unarmed — no tracked gap register holds a gap key, so no Follow-through gap resolves")
    else:
        for p in graded_paths.get("deviation", []):
            text = pathlib.Path(root, p).read_bytes().decode("utf-8", "replace")
            m = re.search(r"^[ \t]*(?:- )?\*\*Follow-through:\*\*[ \t]*(.*)$", text, re.M)
            g = FOLLOW_GAP.match(m[1].strip()) if m else None
            if g and GAP_KEY_RE.fullmatch(g[1]) and g[1] not in keys:
                reds.append(f"row deviation: {p} follows through to {g[1]}, which no gap register holds")
    tpath = pathlib.Path(root, kit_rel, TEMPLATE)
    text = tpath.read_bytes().decode("utf-8") if tpath.is_file() else ""
    try:
        span, why = derive_region_span(text), "holds no such region"
    except RegionError as e:
        span, why = None, f"holds a malformed region, rule {e.rule}: {e}"
    if span is None:
        reds.append(f"region gen:record-kinds: {kit_rel}/{TEMPLATE} {why}")
    else:
        have, want = text[span[0]:span[1]].split("\n"), render_kind_region(rows, joins).split("\n")
        if have != want:
            i = next((i for i, (a, b) in enumerate(zip(have, want)) if a != b), min(len(have), len(want)))
            first = have[i] if i < len(have) else "(the region ends)"
            reds.append(f"region gen:record-kinds: line {i + 1} of the region, {first!r}, is not what --write "
                        f"writes from the registry and a fresh read of the roles and items; run --write")
    pocket_lines, pocket_reds = check_pockets(root, rows, kit_rel)
    reds += pocket_reds
    try:
        homeless_lines, homeless_reds = check_homeless_records(root, rows, kit_rel)
    except RecordKindsError as e:
        return [f"{SAY}: refused · {e}"], 2
    reds += homeless_reds
    reds += check_spec_sections(rows)
    alias_line, alias_reds = check_serves_aliases(root, kit_rel, tool_rel)
    reds += alias_reds
    compare_lines, compare_reds = check_alias_compares(root, tool_rel)
    reds += compare_reds
    try:
        purpose_line, purpose_reds = check_purpose(root, rows, value)
    except RecordKindsError as e:
        return [f"{SAY}: refused · {e}"], 2
    reds += purpose_reds
    lines = [f"{SAY}: {len(rows)} rows · " + " · ".join(counts)]
    lines += [f"{SAY}: {ln}" for ln in ([value_note] if value_note else []) + [purpose_line]]
    lines += [f"{SAY}: {u}" for u in unarmed + ledger_lines]
    if note:
        lines.append(f"{SAY}: legacy · {note}")
    def render_view_names(names):
        return UNARMED if joins["unarmed"] else ", ".join(names) or "—"
    lines += [f"{SAY}: view · {r.get('name')} · read by {render_view_names(derive_read_by(r, joins))} · written by "
              f"{render_view_names(derive_written_by(r, joins))}" for r in rows]
    lines += [f"{SAY}: {ln}" for ln in pocket_lines + homeless_lines + [alias_line] + compare_lines]
    lines += [f"{SAY}: RED {r}" for r in reds]
    lines.append(f"{SAY}: {'red' if reds else 'green'}")
    return lines, 1 if reds else 0


# ---------------------------------------------------------------------------------- the factory
def render_row(row: dict) -> str:
    """One `[[record-kind]]` table in the registry's column order, `readers-none` and `purpose` only where the
    row sets them, `purpose` the last line."""
    out = ["[[record-kind]]"]
    for col in COLUMNS:
        if col in ("readers-none", "purpose") and col not in row:
            continue
        v = row[col]
        if col == "purpose":
            out.append(render_purpose_line(v))
        elif col == "schema":
            parts = [f"form = {json.dumps(v['form'])}"] + ([f"source = {json.dumps(v['source'])}"] if v.get("source") else [])
            parts.append("fields = [" + ", ".join(json.dumps(f) for f in v["fields"]) + "]")
            parts += [f"validator = {json.dumps(v['validator'])}"] if v.get("validator") else []
            out.append("schema = { " + ", ".join(parts) + " }")
        else:
            out.append(f"{col} = {json.dumps(v)}")
    return "\n".join(out) + "\n"


def add_record_kind(root, a, kit_rel: str | None = None) -> int:
    """`new`: one conforming `fields`, `fence` or `generated` row appended to the registry and the HYGIENE
    template's view re-rendered from it, so the gate reads the two in step; or exit 2 naming each refusal and
    writing nothing. A `fence` row takes `--validator` and no `--field`, a `fields` row the reverse, a
    `generated` row neither; a member of
    `tree_lib.TYPED_RECORD_KINDS` gets the factory's `KINDS.<name>.required` as its `source` and the typed
    name as its `id-rule` (TOOL-dTotalRecall-25 S7)."""
    from tree_lib import TYPED_RECORD_KINDS
    kit_rel = kit_rel or derive_kit_rel()
    rows = read_record_kinds(root, kit_rel) or []
    legs = read_leg_names(root, derive_tool_rel(kit_rel)) or set()
    bad = []
    if not NAME_RE.fullmatch(a.name or ""):
        bad.append(f"name {a.name!r} is not [a-z][a-z0-9-]*")
    if any(r.get("name") == a.name for r in rows):
        bad.append(f"kind {a.name!r} is declared already")
    if a.tag != f"record.{a.name}":
        bad.append(f"--tag {a.tag!r} is not record.{a.name}")
    if not (a.writer or "").strip():
        bad.append("--writer is required and non-empty: name the door, `generator:<path>` or `hand`")
    if not (a.home or "").strip():
        bad.append("--home is required: a row's home is the population its check grades")
    form = a.form or "fields"
    if form not in NEW_FORMS:
        bad.append(f"--form {form!r} is not one of {', '.join(NEW_FORMS)}, the forms `new` writes")
    elif form == "fence":
        if a.field:
            bad.append("--field is refused on a `fence` row: a fence is no field, its validator grades the record")
        if not a.validator:
            bad.append("--validator <module>:<function> is required on a `fence` row, the check its records take")
        else:
            bad += [f"--{why}" for fn, why in [resolve_validator(a.validator)] if fn is None]
    elif form == "generated":   # its generator's own check grades it, so no field and no validator (TOOL-dTotalRecall-8)
        bad += [f"--{flag} is refused on a `generated` row: its writer's own check grades the record"
                for flag, given in (("field", a.field), ("validator", a.validator)) if given]
    else:
        if a.validator:
            bad.append("--validator is refused on a `fields` row: only a `fence` row names a validator")
        if not a.field or not all(f.strip() for f in a.field):
            bad.append("--field is required, one per **Key:** line the kind carries")
        # S57: a key is the bold span of a `**Key:**` line, so it holds no `*`, `:`, quote, backslash or line break
        bad += [f"--field {f!r} holds {c!r}: a key is the text of one **Key:** line" for f in a.field or []
                for c in [next((c for c in f if c in FIELD_KEY_BANNED), None)
                          or ("a line break" if check_line_break("--field", f) else None)] if c]
    if a.check not in legs:
        bad.append(f"--check {a.check!r} names no leg of {LEGS}")
    if not LAYER_RE.fullmatch(a.layer or ""):
        bad.append((f"--layer {a.layer!r} is no" if a.layer else "--layer is required, a")
                   + " `layer.<name>` tag: the layer of the kit whose writer writes the kind")
    if a.lifecycle not in LIFECYCLES:
        bad.append(f"--lifecycle {a.lifecycle!r} is not one of {', '.join(LIFECYCLES)}" if a.lifecycle
                   else f"--lifecycle is required, one of {', '.join(LIFECYCLES)}")
    readers, none_why = list(a.reader or []), (a.readers_none or "").strip()
    if bool(readers) == bool(none_why):
        bad.append("--reader <key>, repeated, or --readers-none <reason> is required, and only one of them: "
                   "the read keys a handoff fills from the kind, or why no role reads it")
    elif readers:
        joins = read_view_joins(root, kit_rel)
        if joins["unarmed"]:
            bad += [f"--reader cannot be graded: {UNARMED} — {why}" for why in joins["unarmed"]]
        else:
            row_probe = {"name": a.name, "readers": readers}
            bad += [r.split(": ", 1)[1].replace("reader ", "--reader ", 1) for r in check_readers([row_probe], joins)]
    purpose = a.purpose or ""
    if not purpose.strip():
        bad.append("--purpose <text> is required: one line saying what the kind is for")
    elif check_line_break("--purpose", purpose):
        bad.append("--purpose holds a newline: a purpose is one line")
    elif len(purpose.encode("utf-8")) > PURPOSE_BYTES:
        bad.append(f"--purpose is {len(purpose.encode('utf-8'))} bytes, past PURPOSE_BYTES {PURPOSE_BYTES}")
    if bad:
        for b in bad + ["nothing written"]:
            print(f"{SAY}: refused · {b}")
        return 2
    typed = a.name in TYPED_RECORD_KINDS   # the two cells `check_record_kinds` and `read_bindings` hold it to
    schema = {"form": form, "fields": list(a.field) if form == "fields" else []}
    if typed:
        schema["source"] = f"{{prefix}}/{pathlib.PurePosixPath(kit_rel).name}/build_records.py:KINDS.{a.name}.required"
    if form == "fence":
        schema["validator"] = a.validator
    row = {"name": a.name, "tag": a.tag, "layer": a.layer, "home": a.home,
           "id-rule": f"<date>-build-<unit id>-{a.name}-<n>.md" if typed else "",
           "schema": schema, "writer": a.writer, "readers": readers,
           "lifecycle": a.lifecycle, "check": a.check}
    if none_why:
        row["readers-none"] = none_why
    row["purpose"] = {"text": purpose, "source": "owner"}
    path = pathlib.Path(root, kit_rel, REGISTRY)
    text = path.read_bytes().decode("utf-8") if path.is_file() else ""
    path.write_bytes((text.rstrip("\n") + "\n\n" + render_row(row) if text.strip() else render_row(row)).encode("utf-8"))
    print(f"{SAY}: new · declared {a.name} in {kit_rel}/{REGISTRY}")
    if not pathlib.Path(root, kit_rel, TEMPLATE).is_file():   # an install that renders no template here
        print(f"{SAY}: new · no {TEMPLATE} beside the registry, so no view to re-render")
        return 0
    return write_kind_region(root, kit_rel)   # the view is the registry's render, so it moves with the row


def render_template(rows: list[dict], kind: str) -> str | None:
    """S5: the skeleton one `fields` row defines, the layout `build_records.write_record` writes; None for
    a kind with no `fields` row."""
    row = next((r for r in rows if r.get("name") == kind), None)
    schema = (row or {}).get("schema") if isinstance((row or {}).get("schema"), dict) else {}
    if not row or schema.get("form") != "fields":
        return None
    factory = FACTORY_SOURCE.search(str(schema.get("source") or ""))
    out = [f"# <unit id> {kind} <n> — <title>" if factory else "# <title>", "", f"**Serves:** {kind} <unit id>", ""]  # census: kept cause-writer template: the head it prints for a hand-written record of a kind
    out += [f"- **{f}:** " for f in schema.get("fields", []) if f != "Serves"]
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------------- the purpose
def render_purpose_line(purpose: dict) -> str:
    """One `purpose = { … }` line, each value through `json.dumps` as `render_row` writes every value."""
    if "pending" in purpose:
        return f"purpose = {{ pending = {json.dumps(purpose['pending'])} }}"
    return f"purpose = {{ text = {json.dumps(purpose['text'])}, source = {json.dumps(purpose['source'])} }}"


def read_map_purpose(root) -> tuple[str, str]:
    """S3: `(value, note)` of `memory.map-purpose` at `root`'s landed revision, read once through
    `tree_lib.read_policy_value`. Where no policy kit resolves, the catalogue default `review` and a note
    saying so (§8 F8); RecordKindsError naming the key where the reader refuses."""
    from tree_lib import read_policy_value
    try:
        value = read_policy_value("memory.map-purpose", root)
    except LookupError as e:
        return MAP_PURPOSE_DEFAULT, (f"purpose · no policy kit resolves, so memory.map-purpose reads its "
                                     f"catalogue default {MAP_PURPOSE_DEFAULT}: {e}")
    except ValueError as e:
        raise RecordKindsError(str(e)) from None
    if value not in MAP_PURPOSE_VALUES:
        raise RecordKindsError(f"memory.map-purpose read {value!r}, outside {' | '.join(MAP_PURPOSE_VALUES)}")
    return value, ""


def read_open_asks(root) -> set:
    """The open asks at `root`: every ask row of a tracked `<memory root>/builds/*/BACKLOG.md`, read by
    `backlog.parse_file` under the conf's FAMILIES, less each id a status row of `backlog.TERMINAL` names.
    An ask closed only by a spec header's `closes` reads as open."""
    import backlog
    from design_lib import read_design_conf
    fams = [p.split(":", 1)[1] for p in (read_design_conf(root).get("FAMILIES") or "").split() if ":" in p]
    try:
        grammar = backlog.build_grammar(fams)
    except backlog.Problem as e:
        raise RecordKindsError(f"the conf's FAMILIES do not compile: {e}") from None
    asks, closed = set(), set()
    for rel in read_tracked(root, f"{read_memory_root(root)}/builds/*/BACKLOG.md"):
        parsed = backlog.parse_file(rel, pathlib.Path(root, rel).read_bytes().decode("utf-8", "replace"), grammar)
        asks |= {a.id for a in parsed.asks}
        closed |= {r.target for r in parsed.rows if r.verb in backlog.TERMINAL}
    return asks - closed


def read_purpose_ledger(root) -> tuple[set | None, str]:
    """`(nodes, why)`: the node keys the `purpose-pending` ledger lists, an empty set where its home is
    absent; None and why where no `[[ledger]]` table registers the population or the registrations do not
    read (§8 F7)."""
    import legacy_ledger as ll
    try:
        reg = next((r for r in ll.read_registrations(root) if r.population == PURPOSE_PENDING), None)
    except ValueError as e:
        return None, f"the ledger registrations do not read: {str(e).splitlines()[0]}"
    if reg is None:
        return None, f"no [[ledger]] table registers {PURPOSE_PENDING}"
    if not pathlib.Path(root, reg.home).is_file():
        return set(), f"{PURPOSE_PENDING}'s home {reg.home} is absent"
    rows, _bad = ll.read_ledger(root, reg)
    return {k[0] for k in rows}, ""


def check_purpose(root, rows: list[dict], value: str) -> tuple[str, list[str]]:
    """S3's pending rule: `(line, reds)`, each `pending` row graded by `memory.map-purpose`'s `value`, §4 "The
    values": under `review` an open ask's id; under `ledger` `purpose-pending` and the row's node on that
    ledger, a listed node now carrying a text red; under `derive` `none-found`; under `refuse` none."""
    def read_cell(r, key):
        p = r.get("purpose")
        return p.get(key) if isinstance(p, dict) and isinstance(p.get(key), str) else None
    pending = [(r.get("name"), read_cell(r, "pending")) for r in rows if read_cell(r, "pending") is not None]
    texts = {r.get("name") for r in rows if read_cell(r, "text")}
    reds = []
    if value == "refuse":
        reds += [f"row {n}: memory.map-purpose is refuse and its purpose is pending on {p}: give it a text"
                 for n, p in pending]
    elif value == "derive":
        reds += [f"row {n}: its purpose is pending on {p}; under derive the one pending is {NONE_FOUND}"
                 for n, p in pending if p != NONE_FOUND]
    elif value == "review" and pending:
        open_asks = read_open_asks(root)
        reds += [f"row {n}: its purpose is pending on {p}, which is no open ask of a tracked BACKLOG.md"
                 for n, p in pending if p not in open_asks]
    elif value == "ledger":
        listed, why = read_purpose_ledger(root)
        for n, p in pending:
            if p != PURPOSE_PENDING:
                reds.append(f"row {n}: its purpose is pending on {p}; under ledger the one pending is {PURPOSE_PENDING}")
            elif not listed or f"{REGISTRY_NS}:{n}" not in listed:
                reds.append(f"row {n}: its purpose is pending on {PURPOSE_PENDING} and no row of that ledger lists "
                            f"{REGISTRY_NS}:{n}{f' ({why})' if why else ''}")
        reds += [f"ledger {PURPOSE_PENDING}: its row {node} names a kind that now carries a text: drain the row"
                 for node in sorted(listed or ()) if node.startswith(f"{REGISTRY_NS}:")
                 and node[len(REGISTRY_NS) + 1:] in texts]
    return f"purpose · memory.map-purpose {value} · {len(texts)} texts · {len(pending)} pending", reds


def read_chain_rows(root, kit_rel: str) -> tuple[list[dict] | None, str, str]:
    """S4: `(rows, path, why)` of the chain registry, `<memory root>/` plus the path the playbook kit's
    `tag_index.py` holds in CHAIN_REGISTRY, read by `ast` through `read_schema_source` and never by import;
    an absent file holds no row. `rows` None and `why` said where the kit or the literal does not resolve."""
    try:
        kit = resolve_kit_dir("playbook", "tag_index.py", pathlib.Path(root, kit_rel))
    except LookupError as e:
        return None, "", f"no playbook kit in this tree: {e}"
    rel = pathlib.Path(os.path.relpath(kit / "tag_index.py", pathlib.Path(root).absolute())).as_posix()  # gov:one-root — the kit was resolved from this root
    try:
        held = read_schema_source(root, f"{rel}:CHAIN_REGISTRY", "")
    except RecordKindsError as e:
        return None, "", str(e)
    if not isinstance(held, str) or not held.strip():
        return None, "", f"{rel}'s CHAIN_REGISTRY is no path"
    chain_rel = f"{read_memory_root(root)}/{held.strip().strip('/')}"
    path = pathlib.Path(root, chain_rel)
    if not path.is_file():
        return [], chain_rel, ""
    try:
        data = tomllib.loads(path.read_bytes().decode("utf-8"))
    except (UnicodeDecodeError, tomllib.TOMLDecodeError) as e:
        raise RecordKindsError(f"the chain registry {chain_rel} does not parse: {e}") from None
    builds = data.get("build") or []
    return [r for r in builds if isinstance(r, dict) and isinstance(r.get("slug"), str) and r["slug"]], chain_rel, ""


def derive_purpose_cut(text: str) -> str:
    """A found text as a purpose: its whitespace folded, cut at the last word boundary before
    `PURPOSE_BYTES`, its trailing punctuation dropped and an unclosed code span cut before its tick."""
    text = " ".join(text.split())
    if len(text.encode("utf-8")) > PURPOSE_BYTES:
        head = text.encode("utf-8")[:PURPOSE_BYTES + 1].decode("utf-8", "ignore")
        text = head[:head.rfind(" ")] if " " in head else ""
    text = text.rstrip(" ,;:—–-")
    if text.count("`") % 2:
        text = text[:text.rfind("`")].rstrip(" ,;:—–-")
    return text


def check_repeats_name(text: str, name: str) -> bool:
    """Whether `text` only repeats `name`, `-` read as a space, case, ticks and punctuation aside."""
    def derive_words(s):
        return re.sub(r"[`*_.,;:'\"()]", "", s).replace("-", " ").lower().split()
    return derive_words(text) == derive_words(name)


def derive_purpose(name: str, candidates) -> tuple[tuple[str, str] | None, str]:
    """§4's derivation order: `((text, source), "")` from the first of `candidates`, each `(text or None,
    source, what was found)` in order, whose text survives `derive_purpose_cut` and does not only repeat
    `name`; else `(None, what was found)`, each candidate's finding joined."""
    found = []
    for text, source, what in candidates:
        cut = derive_purpose_cut(text) if text is not None else ""
        if text is None:
            found.append(what)
        elif not cut or check_repeats_name(cut, name):
            found.append(f"{what} only repeats its name")
        else:
            return (cut, source), ""
    return None, "; ".join(found)


def read_readme_h1(root, rel: str, slug: str | None) -> tuple[str | None, str, str]:
    """§4 step 1 for a chain build or a kit: `(text, "<path>:<line>", what)` of the first `# ` line outside a
    fence of its tracked README, after its slug and the dash; `(None, "", what)` where there is none. `slug`
    None is a kit's, whose H1 may open with another name than its id: the text is what follows the ` — `, and
    an H1 with none holds no text."""
    from tree_lib import unfenced_lines
    path = pathlib.Path(root, rel)
    if not run_git(root, "ls-files", "--", f":(literal){rel}").stdout.strip() or not path.is_file():
        return None, "", f"no tracked README at {rel}"
    for n, line in unfenced_lines(path.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")):
        if line is not None and line.startswith("# "):
            text = line[2:].strip()
            if slug is None:
                text = text.partition(" — ")[2]
            elif text.startswith(slug):
                text = text[len(slug):].lstrip(" —–-:")
            return text, f"{rel}:{n}", f"the H1 at {rel}:{n}"
    return None, "", f"no H1 outside a fence in {rel}"


def read_from_table(root, from_rel: str) -> dict:
    """§4 step 2's source: `{kind key: (last cell, "<path>:<line>")}` of every Markdown table row outside a
    fence of the `--from` record, its first cell, `-` read as a space and through `tree_lib.resolve_kind`,
    the key; the first row naming a kind wins."""
    from tree_lib import resolve_kind, unfenced_lines
    out = {}
    text = pathlib.Path(root, from_rel).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
    for n, line in unfenced_lines(text):
        if line is None or not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
        if len(cells) < 2 or all(re.fullmatch(r":?-+:?", c) for c in cells):
            continue
        out.setdefault(" ".join(resolve_kind(cells[0].replace("-", " ").strip()).split()),
                       (cells[-1].replace("\\|", "|"), f"{from_rel}:{n}"))
    return out


def scan_purpose_nodes(root, rows: list[dict], chain_rows, from_rel: str | None) -> list[dict]:
    """The review's three populations, each node tried in §4's derivation order: the registry's rows with no
    `text`, the chain registry's rows with no `purpose`, and the tracked kit descriptors with none
    (DEPL-dShippedRelease-21 S4). -> `[{"node", "ns", "name", "derived": (text, source) or None, "found"}]`,
    the registry's first and a descriptor's node with its `path`."""
    table = read_from_table(root, from_rel) if from_rel else {}
    nodes = []

    def derive_from_cell(name):
        """The `--from` row naming a kind or a kit, as a candidate of `derive_purpose`."""
        hit = table.get(" ".join(name.replace("-", " ").split()))
        return (hit[0], hit[1], f"the --from row at {hit[1]}") if hit else (
            None, "", "no row of the --from table names it" if from_rel else "no --from record given")
    for r in rows:
        p = r.get("purpose")
        if isinstance(p, dict) and isinstance(p.get("text"), str) and p["text"].strip():
            continue
        name = str(r.get("name"))
        cands = [(None, "", "no H1: a record kind lives in the shared registry"), derive_from_cell(name)]
        derived, found = derive_purpose(name, cands)
        nodes.append({"node": f"{REGISTRY_NS}:{name}", "ns": REGISTRY_NS, "name": name, "derived": derived,
                      "found": found})
    memory_root = read_memory_root(root)
    for r in chain_rows or []:
        if isinstance(r.get("purpose"), str) and r["purpose"].strip():
            continue
        slug = r["slug"]
        derived, found = derive_purpose(slug, [read_readme_h1(root, f"{memory_root}/builds/{slug}/README.md", slug)])
        nodes.append({"node": f"{CHAIN_NS}:{slug}", "ns": CHAIN_NS, "name": slug, "derived": derived, "found": found})
    tool_rel = derive_tool_rel(derive_kit_rel())
    base = f"{tool_rel}/" if tool_rel else ""
    for rel in read_tracked(root, f"{base}*/kit.toml") + read_tracked(root, f"{base}*/entries/*.kit.toml"):
        try:
            desc = tomllib.loads(pathlib.Path(root, rel).read_bytes().decode("utf-8"))
        except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as e:
            raise RecordKindsError(f"the descriptor {rel} does not read: {e}") from None
        if isinstance(desc.get("purpose"), str) and desc["purpose"].strip():
            continue
        name = str(desc.get("id") or rel)
        readme = pathlib.PurePosixPath(rel).with_name("README.md").as_posix()
        derived, found = derive_purpose(name, [read_readme_h1(root, readme, None), derive_from_cell(name)])
        nodes.append({"node": f"{KIT_NS}:{name}", "ns": KIT_NS, "name": name, "derived": derived, "found": found,
                      "path": rel})
    return nodes


def render_ask_draft(ns: str, nodes: list[dict]) -> str:
    """One namespace's ask draft, every `none` node of it listed with what was found."""
    return f"ask {ns} · " + "; ".join(f"{n['node']} ({n['found']})" for n in nodes)


def write_purpose_line(text: str, table: str, key: str, value: str, line: str) -> str:
    """`text` with `line` as the `purpose` of the `[[<table>]]` row whose `<key>` is `value`: that row's own
    `purpose =` line replaced, else one line inserted after its last key line, so every comment and every
    other row keeps its bytes. RecordKindsError where no such row is found."""
    lines = text.split("\n")
    starts = [i for i, ln in enumerate(lines) if ln.strip() == f"[[{table}]]"]
    want = f"{key} = {json.dumps(value)}"
    for k, s in enumerate(starts):
        body = range(s + 1, starts[k + 1] if k + 1 < len(starts) else len(lines))
        if not any(lines[i].strip() == want for i in body):
            continue
        eol = "\r" if lines[s].endswith("\r") else ""
        at = next((i for i in body if re.match(r"purpose\s*=", lines[i])), None)
        if at is not None:
            lines[at] = line + eol
        else:
            lines.insert(max(i for i in body if re.match(r"[A-Za-z0-9_-]+\s*=", lines[i])) + 1, line + eol)
        return "\n".join(lines)
    raise RecordKindsError(f"no [[{table}]] row holds {want}, so its purpose has no line to take")


def write_descriptor_purpose(text: str, purpose: str) -> str:
    """A kit descriptor's `text` with one `purpose =` line after its top-level `id` line, in that line's own
    ending, or in place of a blank `purpose` there. RecordKindsError where no `id` line opens the file's top
    table, or where the write does not read back."""
    lines = text.split("\n")
    top = next((i for i, ln in enumerate(lines) if ln.startswith("[")), len(lines))
    at = next((i for i in range(top) if re.match(r"id\s*=", lines[i])), None)
    if at is None:
        raise RecordKindsError("a descriptor has no top-level `id` line, so its purpose has no line to follow")
    old = next((i for i in range(top) if re.match(r"purpose\s*=", lines[i])), None)
    line = f"purpose = {json.dumps(purpose, ensure_ascii=False)}" + ("\r" if lines[at].endswith("\r") else "")
    lines[slice(at + 1, at + 1) if old is None else slice(old, old + 1)] = [line]
    out = "\n".join(lines)
    try:
        got = tomllib.loads(out).get("purpose")
    except tomllib.TOMLDecodeError as e:
        raise RecordKindsError(f"the purpose write would leave a descriptor that does not parse: {e}") from None
    if got != purpose:
        raise RecordKindsError("a descriptor's purpose did not read back as written; nothing written")
    return out


def read_owned_paths(root) -> dict:
    """S47: `{path: owner}` of every file a kit renders, read from each tracked `kit.toml` under the tool root:
    a `[[generated]]` row's `path`, `{memory_root}` filled from the conf, and a `[[files]]` row's `to` where
    its `role` is `rendered`; `owner` names the kit and the row. A descriptor that does not parse owns nothing."""
    tool_rel = derive_tool_rel(derive_kit_rel())
    memory_root = read_memory_root(root)
    out = {}
    for desc in read_tracked(root, f"{tool_rel}/*/kit.toml" if tool_rel else "*/kit.toml"):
        try:
            data = tomllib.loads(pathlib.Path(root, desc).read_bytes().decode("utf-8"))
        except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError):
            continue
        kit = pathlib.PurePosixPath(desc).parent.name
        for row in data.get("generated") or []:
            if isinstance(row, dict) and isinstance(row.get("path"), str):
                out.setdefault(row["path"].replace("{memory_root}", memory_root).strip("/"), f"{kit}'s [[generated]] row")
        for row in data.get("files") or []:
            if isinstance(row, dict) and row.get("role") == "rendered" and isinstance(row.get("to"), str):
                out.setdefault(row["to"].strip("/"), f"{kit}'s rendered [[files]] row")
    return out


def check_owned_path(rel: str, owned: dict) -> str | None:
    """The owner of `rel` in `read_owned_paths`' map, a path or a directory holding it; None where none owns it."""
    rel = (rel or "").replace("\\", "/").strip("/")
    return next((o for p, o in owned.items() if rel and (rel == p or rel.startswith(p + "/"))), None)


def write_purposes(root, kit_rel: str, nodes: list[dict], value: str, ask: str | None, chain_rel: str) -> int:
    """S5 and S6: each derived purpose written into its node's own field, the registry row's `purpose` table
    and the chain row's `purpose` string, and each `none` registry row's pending by `value`: `--ask`'s id
    under `review`, `purpose-pending` under `ledger`, `none-found` under `derive`, nothing under `refuse`; and
    each kit's into its descriptor. A `none` chain row or descriptor is never written. Exit 2 writing nothing on an `--ask` that is no open ask, an `--ask`
    under another value, or `ledger` with no registration of its population."""
    none_rows = [n for n in nodes if n["derived"] is None and n["ns"] == REGISTRY_NS]
    pending, refusal = None, ""
    if ask and value != "review":
        refusal = f"--ask {ask} files an owner ask, which memory.map-purpose {value} does not take"
    elif ask and ask not in read_open_asks(root):
        refusal = f"--ask {ask} is no open ask of a tracked BACKLOG.md"
    elif value == "review":
        pending = ask
    elif value == "ledger":
        listed, why = read_purpose_ledger(root)
        refusal = f"{why}: register {PURPOSE_PENDING} before a ledger write" if listed is None else ""
        pending = PURPOSE_PENDING
    elif value == "derive":
        pending = NONE_FOUND
    if refusal:
        print(f"{SAY}: refused · {refusal}; nothing written")
        return 2
    reg_path, chain_path = pathlib.Path(root, kit_rel, REGISTRY), pathlib.Path(root, chain_rel or ".")
    reg_text = reg_path.read_bytes().decode("utf-8")
    chain_text = chain_path.read_bytes().decode("utf-8") if chain_rel and chain_path.is_file() else ""
    reg_want, chain_want = {}, {}
    for n in nodes:
        if n["derived"] and n["ns"] == REGISTRY_NS:
            reg_want[n["name"]] = {"text": n["derived"][0], "source": n["derived"][1]}
        elif n["derived"] and n["ns"] == CHAIN_NS:
            chain_want[n["name"]] = n["derived"][0]
    kit_texts = {n["path"]: write_descriptor_purpose(pathlib.Path(root, n["path"]).read_bytes().decode("utf-8"),
                                                     n["derived"][0]) for n in nodes if n["derived"] and n["ns"] == KIT_NS}
    for n in none_rows if pending else []:
        reg_want[n["name"]] = {"pending": pending}
    for name, purpose in reg_want.items():
        reg_text = write_purpose_line(reg_text, "record-kind", "name", name, render_purpose_line(purpose))
    for slug, text in chain_want.items():
        chain_text = write_purpose_line(chain_text, "build", "slug", slug, f"purpose = {json.dumps(text)}")
    try:
        got = {r.get("name"): r.get("purpose") for r in tomllib.loads(reg_text).get("record-kind", [])}
        got_chain = {r.get("slug"): r.get("purpose") for r in tomllib.loads(chain_text).get("build", [])}
    except tomllib.TOMLDecodeError as e:
        raise RecordKindsError(f"the purpose write would leave a file that does not parse: {e}") from None
    if any(got.get(k) != v for k, v in reg_want.items()) or any(got_chain.get(k) != v for k, v in chain_want.items()):
        raise RecordKindsError("the purpose write did not read back as written; nothing written")
    # S47: a file a kit's `[[generated]]` or `rendered` row owns is re-rendered over any write, so nothing is
    # written there: its members' purposes go to an ask draft naming each, and every other file is written.
    owned = read_owned_paths(root)
    for rel, want, ns in ((f"{kit_rel}/{REGISTRY}", reg_want, REGISTRY_NS), (chain_rel, chain_want, CHAIN_NS)):
        owner = check_owned_path(rel, owned) if want else None
        if owner:
            print(f"{SAY}: refused · {rel} is owned by {owner}, so its next render reverts a purpose written there; "
                  f"nothing written to it")
            print(f"ask {ns} · " + "; ".join(f"{ns}:{name} (its purpose sits in {rel}, which {owner} renders)"
                                            for name in want))
            want.clear()
    if reg_want:
        reg_path.write_bytes(reg_text.encode("utf-8"))
        print(f"{SAY}: purpose · writes {kit_rel}/{REGISTRY}")
    if chain_want:
        chain_path.write_bytes(chain_text.encode("utf-8"))
        print(f"{SAY}: purpose · writes {chain_rel}")
    for rel, text in kit_texts.items():
        pathlib.Path(root, rel).write_bytes(text.encode("utf-8"))
        print(f"{SAY}: purpose · writes {rel}")
    print(f"{SAY}: purpose · wrote {len(reg_want)} registry rows, {sum(1 for v in reg_want.values() if 'pending' in v)} "
          f"of them pending, {len(chain_want)} chain rows and {len(kit_texts)} kit descriptors")
    if reg_want and pathlib.Path(root, kit_rel, TEMPLATE).is_file():
        return write_kind_region(root, kit_rel)   # the view renders the column, so it moves with the rows
    return 0


def run_purpose_review(root, from_rel: str | None, write: bool, ask: str | None, kit_rel: str | None = None) -> int:
    """`--purpose-review [--from <path>] [--write [--ask <id>]]`: one `derived <node> · <text> · <source>` or
    `none <node> · <what was found>` line per node of S4's populations, one `ask <namespace> · …` draft per
    namespace holding a `none` node (none under `derive`), then the write where `--write` asks for it."""
    kit_rel = kit_rel or derive_kit_rel()
    rows = read_record_kinds(root, kit_rel)
    if rows is None:
        print(f"{SAY}: refused · no registry {kit_rel}/{REGISTRY} to review")
        return 2
    if from_rel is not None:
        from_rel = from_rel.replace("\\", "/")
        if not run_git(root, "ls-files", "--", f":(literal){from_rel}").stdout.strip():
            print(f"{SAY}: refused · --from {from_rel} is no tracked file")
            return 2
    value, note = read_map_purpose(root)
    print(f"{SAY}: purpose · memory.map-purpose {value}" + (f" · {note}" if note else ""))
    chain_rows, chain_rel, why = read_chain_rows(root, kit_rel)
    if chain_rows is None:
        print(f"unarmed chain · {why}")
    nodes = scan_purpose_nodes(root, rows, chain_rows, from_rel)
    for n in nodes:
        print(f"derived {n['node']} · {n['derived'][0]} · {n['derived'][1]}" if n["derived"]
              else f"none {n['node']} · {n['found']}")
    for ns in (REGISTRY_NS, CHAIN_NS, KIT_NS):
        none = [n for n in nodes if n["ns"] == ns and n["derived"] is None]
        if none and value != "derive":
            print(render_ask_draft(ns, none))
    return write_purposes(root, kit_rel, nodes, value, ask, chain_rel) if write else 0


def print_purpose_pending(root, kit_rel: str | None = None) -> int:
    """`--print-purpose-pending`: the `purpose-pending` population for `legacy_ledger.py seed`, `<node> TAB 1`
    per registry row pending on it and per chain row with no purpose."""
    kit_rel = kit_rel or derive_kit_rel()
    for r in read_record_kinds(root, kit_rel) or []:
        p = r.get("purpose")
        if isinstance(p, dict) and p.get("pending") == PURPOSE_PENDING:
            print(f"{REGISTRY_NS}:{r.get('name')}\t1")
    chain_rows, _rel, why = read_chain_rows(root, kit_rel)
    if chain_rows is None:
        print(f"{SAY}: unarmed chain · {why}", file=sys.stderr)
    for r in chain_rows or []:
        if not (isinstance(r.get("purpose"), str) and r["purpose"].strip()):
            print(f"{CHAIN_NS}:{r['slug']}\t1")
    return 0


# ------------------------------------------------------------------------------- the step gate
def read_kind_schema_members(root) -> set:
    """The `record-kind-schema` class: `<kind>.<field>` per field of every row; an empty set where the
    registry is absent (the step gate's reader contract)."""
    rows = read_record_kinds(root) or []
    return {f"{r.get('name')}.{f}" for r in rows if isinstance(r.get("schema"), dict)
            for f in r["schema"].get("fields", []) if isinstance(f, str)}


def write_kind_schema_plant(clone) -> str:
    """The class's plant: the first `fields` row of the clone's registry short of its last field, staged."""
    kit_rel = derive_kit_rel()
    rel = f"{kit_rel}/{REGISTRY}"
    rows = read_record_kinds(clone, kit_rel) or []
    row = next((r for r in rows if isinstance(r.get("schema"), dict) and r["schema"].get("form") == "fields"
                and r["schema"].get("fields")), None)
    if row is None:
        raise RecordKindsError("the record-kind-schema plant found no `fields` row with a field")
    field = row["schema"]["fields"][-1]
    path = pathlib.Path(clone, rel)
    text = path.read_bytes().decode("utf-8")
    start = text.find(f"name = {json.dumps(row['name'])}\n")
    end = text.find("[[record-kind]]", start)
    end = len(text) if end < 0 else end
    chunk = re.sub(r",?\s*" + re.escape(json.dumps(field)) + r"(?=\s*\])", "", text[start:end], count=1)
    path.write_bytes((text[:start] + chunk + text[end:]).encode("utf-8"))
    run_git(clone, "add", "--", rel)
    return f"record-kind-schema:{row['name']}.{field}"


# ---------------------------------------------------------------------------------- the fixture
FIXTURE_TYPED = ("deviation", "stream-plan")
FIXTURE_BUILD = "bFix"
PLANTS = ("writer-missing", "check-unknown", "source-drift", "factory-kind-unrowed", "field-missing",
          "field-missing-legacy", "region-edited", "gap-unresolved", "lifecycle-missing", "role-reads-moved",
          "item-inputs", "roles-unresolved", "pocket-stray", "pocket-registered", "new-row", "pipe-cell",
          "alias-drift", "new-purpose", "review", "review-write", "purpose-missing", "purpose-long",
          "pending-closed", "value-refuse", "value-derive", "value-ledger", "value-ledger-unregistered",
          "value-refused", "stream-unordered", "stream-empty", "stream-order-text", "stream-unit-twice",
          "stream-fence-missing", "stream-validator-missing", "raw-alias-compare", "alias-compare-kept",
          "unarmed-reason", "unarmed-with-record", "unarmed-untyped", "unarmed-untyped-empty", "home-slash", "home-directory", "shared-home",
          "homeless-record", "homeless-member-home", "owner-graded", "bad-field-key", "stream-name-twice", "stream-foreign-unit",
          "stream-two-fences", "unarmed-on-disallowed-form", "awk-regex-alias", "alias-constant", "homeless-empty",
          "unkept-build-alias", "marker-in-kept-script", "alias-row-drained", "alias-row-outside-domain",
          "form-generated", "claims-unknown", "claims-on-spec", "writer-gone", "pocket-foreign", "pocket-owned",
          "pocket-lingering", "pocket-base-absent", "pocket-base-not-utf8", "pocket-base-not-blob",
          "pocket-base-not-toml", "pocket-orphan", "pocket-refs-unstartable", "pocket-base-refused",
          "pocket-base-timeout")
#: TOOL-dOwnedPocket-2 S3: each merge-base plant's registry at branch b's fork point, `(path suffix, bytes)`: the
#: bytes appended to the green registry's, or the whole file at the suffix under the registry's path, which
#: makes that path a directory; None removes the registry
FIXTURE_BASE_BREAKS = {"pocket-base-absent": ("", None), "pocket-base-not-utf8": ("", b"\n# \xff\n"),
                       "pocket-base-not-blob": ("/held.txt", b"a file where the registry was\n"),
                       "pocket-base-not-toml": ("", b"\n[[record-kind\n")}
#: TOOL-dOwnedPocket-2 S5: each fault plant's `(argv head, fault)`, the fault planted beneath `run_git` on the
#: pocket arm's own git call while the fixture's check runs (`build_git_fault`)
FIXTURE_GIT_FAULTS = {"pocket-refs-unstartable": (("for-each-ref", "--format=%(refname)", "refs/heads"), "unstartable"),
                      "pocket-base-refused": (("merge-base", "HEAD"), "refused"),
                      "pocket-base-timeout": (("merge-base", "HEAD"), "timeout")}
#: TOOL-dOwnedPocket-1 S4: each pocket plant's entries of the fixture's common dir, the branch plants' among
#: them, each made after the plant's last commit
FIXTURE_POCKETS = {"pocket-stray": ("stray",), "pocket-registered": ("stray",), "pocket-foreign": ("foreign",),
                   "pocket-owned": ("foreign", "owned"), "pocket-lingering": ("gone",),
                   **{p: ("foreign",) for p in (*FIXTURE_BASE_BREAKS, "pocket-orphan", *FIXTURE_GIT_FAULTS)}}
#: TOOL-dTotalRecall-56 S1: `unkept-build-alias`'s build-folder script, its raw compare below the binding head and
#: no row for its path, since its fixture holds no `census-kept-paths.txt`
FIXTURE_BUILD_ALIAS = f"memory/builds/{FIXTURE_BUILD}/build/2026-01-07-build-TOOL-{FIXTURE_BUILD}-1-probe.py"
#: TOOL-dTotalRecall-65 S2: `marker-in-kept-script`'s build-folder script, which its fixture's registry keeps by row
FIXTURE_KEPT_SCRIPT = f"memory/builds/{FIXTURE_BUILD}/build/2026-01-08-build-TOOL-{FIXTURE_BUILD}-1-kept.py"
#: TOOL-dTotalRecall-66 S6: `alias-row-outside-domain`'s row, a file under the fixture's tool root, as
#: `alias-row-drained`'s (S4) is FIXTURE_KEPT_SCRIPT with its raw compare cut
FIXTURE_EDITABLE_ROW = "planted/editable.py"
#: TOOL-dTotalRecall-53 S23: the fixture's `not-records` glob, its project registry's files, which
#: `homeless-empty` takes out of git's index, so the homeless arm's population is empty
FIXTURE_NOT_RECORDS = "memory/project/**"
#: TOOL-dTotalRecall-42's fixture: the `unarmed` plants' key, each its row, the directory homes the deviation
#: row takes, and the record serving `log` that `shared-home` plants under the research row's home;
#: `unarmed-on-disallowed-form` sets the key on the typed `stream-plan` row turned `header` (TOOL-dTotalRecall-53 S14);
#: `unarmed-untyped-empty` adds an untyped `sketch` row whose home matches no record, and sets the key there
#: (TOOL-dIndexedDesign-8 S14), its check run once more with the key taken out
FIXTURE_UNARMED = "the fixture's planner arms it"
FIXTURE_UNARMED_ROWS = {"unarmed-reason": "stream-plan", "unarmed-with-record": "stream-plan", "unarmed-untyped": "research",
                        "unarmed-on-disallowed-form": "stream-plan", "unarmed-untyped-empty": "sketch"}
FIXTURE_DIRECTORY_HOMES = {"home-slash": "memory/builds/*/build/", "home-directory": "memory/builds/*/build"}
FIXTURE_SHARED = f"memory/builds/{FIXTURE_BUILD}/build/2026-01-06-build-TOOL-{FIXTURE_BUILD}-1-shared-notes.md"
#: TOOL-dTotalRecall-25's fixture: the well-formed plan of two streams, and each stream plant's edit of its fence
FIXTURE_PLAN = f"memory/builds/{FIXTURE_BUILD}/build/2026-01-05-build-TOOL-{FIXTURE_BUILD}-1-stream-plan-1.md"
FIXTURE_FENCE = ('```toml\n[[stream]]\nname = "tooling"\n'
                 f'units = [{{ id = "TOOL-{FIXTURE_BUILD}-1", order = 1 }}, {{ id = "TOOL-{FIXTURE_BUILD}-2", order = 2 }}]\n\n'
                 f'[[stream]]\nname = "memory"\nunits = [{{ id = "TOOL-{FIXTURE_BUILD}-3", order = 1 }}]\n```\n')
FIXTURE_STREAM_EDITS = {"stream-unordered": (f'{{ id = "TOOL-{FIXTURE_BUILD}-2", order = 2 }}', f'{{ id = "TOOL-{FIXTURE_BUILD}-2" }}'),
                        "stream-empty": (f'[{{ id = "TOOL-{FIXTURE_BUILD}-3", order = 1 }}]', "[]"),
                        "stream-order-text": ("order = 2 }", 'order = "2" }'),
                        "stream-unit-twice": (f'"TOOL-{FIXTURE_BUILD}-3"', f'"TOOL-{FIXTURE_BUILD}-2"'),
                        "stream-fence-missing": (FIXTURE_FENCE, ""),
                        # TOOL-dTotalRecall-43 S58's three
                        "stream-name-twice": ('name = "memory"', 'name = "tooling"'),
                        "stream-foreign-unit": (f'"TOOL-{FIXTURE_BUILD}-3"', f'"TOOL-{FIXTURE_BUILD}-9"'),
                        "stream-two-fences": (FIXTURE_FENCE, FIXTURE_FENCE + "\n" + FIXTURE_FENCE)}
#: TOOL-dTotalRecall-43's fixture: the deviation values its owner's reader admits (S23), the homeless record
#: S1 plants outside builds/, and the `--field` key S57 refuses
FIXTURE_DEVIATION_VALUES = {"Departs from": f"TOOL-{FIXTURE_BUILD}-1@rev-1", "Hand-off": "spec-to-code",
                            "Cause": "builder discovery", "Risk": "additive"}
FIXTURE_HOMELESS = "memory/notes/2026-01-01-note.md"
FIXTURE_BAD_FIELD = 'a"b'
#: TOOL-dTotalRecall-16's fixture: its open and closed asks, the plants whose registry holds the review's three
#: purposeless rows, each plant's `memory.map-purpose` value, the `--from` record and the review's two chain builds.
#: DEPL-dShippedRelease-21's three purposeless kits: one its README's H1 says, one whose H1 only names it and the
#: `--from` record says, and a flat entry nothing says.
FIXTURE_OPEN_ASK, FIXTURE_CLOSED_ASK = f"TOOL-{FIXTURE_BUILD}-101", f"TOOL-{FIXTURE_BUILD}-102"
REVIEW_PLANTS = ("review", "review-write", "value-derive", "value-ledger", "value-ledger-unregistered")
FIXTURE_VALUES = {"value-refuse": "refuse", "value-derive": "derive", "value-ledger": "ledger",
                  "value-ledger-unregistered": "ledger", "value-refused": "unbounded"}
FIXTURE_FROM = f"memory/builds/{FIXTURE_BUILD}/build/2026-01-04-build-TOOL-{FIXTURE_BUILD}-1-kinds.md"
FIXTURE_CHAIN = ("bOne", "bTwo")
FIXTURE_KITS = {"fx-dash": "# fx-dash — what the fixture's first kit is for\n", "fx-bare": "# fx-bare kit\n", "fx-flat": None}
#: The fixture's roles, `slot: (reads, writes)`, and its loop items, `(tag, input)`: the first input a typed
#: record reference, the second the prose a kind's name must never be matched in (S2, §8 F5).
FIXTURE_ROLES = {"gov-builder": ("input:spec", "product"), "gov-diff-reviewer": ("input:diff", "none"),
                 "gov-spec-writer": ("input:spec", "spec")}
FIXTURE_ITEMS = (("item.build.typed", "layer.memory:record-kind.log@1"),
                 ("item.build.prose", "layer.memory:plan record"))
FIXTURE_NEW = ["new", "widget", "--tag", "record.widget", "--writer", "hand", "--check", "memory hygiene", "--field",
               "Serves", "--home", "memory/builds/*/build/*.md", "--layer", "layer.memory", "--lifecycle",
               "append-only", "--purpose", "a planted kind", "--reader", "input:spec"]


def write_kept_fixture(root, *rows) -> None:
    """Write a fixture's CENSUS_KEPT_REGISTRY under `root`'s memory root through the factory's `write_rows`, each
    of `rows` a plain keep's `(census, path, reason)` (TOOL-dTotalRecall-68 S6), or a pinned writer's with its
    `records` glob and disposition after them (TOOL-dTotalRecall-66 S36): the writer both censuses' plants call."""
    import legacy_ledger as ll
    from tree_lib import CENSUS_KEPT_REGISTRY, KEPT_FIELDS
    reg = ll.Registration(population="census-kept-paths", seed=(), key="key", fields=KEPT_FIELDS, drain="key",
                          direction="shrink-only", home=f"{read_memory_root(root)}/project/{CENSUS_KEPT_REGISTRY}",
                          leg="record causes")
    pathlib.Path(root, reg.home).parent.mkdir(parents=True, exist_ok=True)
    full = [row if len(row) > 3 else (*row, "-", "seeded") for row in rows]
    ll.write_rows(root, reg, {row[:4]: (1, (ll.NULL_SHA, row[4])) for row in full})


def write_fixture_commit(tmp, message: str) -> None:
    """Commit every change of the fixture at `tmp` on its checked-out branch: `git add -A`, then a commit under the
    fixture's identity, no signing, its empty hooks dir and `--no-verify`; RecordKindsError naming the git verb
    that refused. The green commit and every later fixture commit run it (TOOL-dOwnedPocket-1 S4)."""
    hooks = pathlib.Path(tmp, ".nohooks")
    hooks.mkdir(exist_ok=True)
    for verb, args in (("add", ("add", "-A", "--", ".")),
                       ("commit", ("-c", "user.name=record-kinds", "-c", "user.email=record-kinds@fixture.invalid", "-c",
                                   "commit.gpgsign=false", "-c", f"core.hooksPath={hooks.as_posix()}", "commit", "-q",
                                   "--no-verify", "-m", message))):
        p = run_git(tmp, *args)
        if p.returncode != 0:
            raise RecordKindsError(f"the fixture's git {verb} refused: {p.stderr.strip()}")


def build_git_fault(real_run, argv_head, fault: str):
    """A stand-in for `subprocess.run` (TOOL-dOwnedPocket-2 S5): a call whose argv opens `git -C <root>` followed
    by `argv_head` meets `fault`, `unstartable` raising OSError, `refused` returning exit 128 with a planted
    stderr and `timeout` raising `subprocess.TimeoutExpired`; every other call goes to `real_run`."""
    head = list(argv_head)

    def run_faulted(argv, *args, **kwargs):
        argv = list(argv)
        if argv[:2] != ["git", "-C"] or argv[3:3 + len(head)] != head:
            return real_run(argv, *args, **kwargs)
        if fault == "unstartable":
            raise OSError(f"planted: {' '.join(head)} could not start")
        if fault == "timeout":
            raise subprocess.TimeoutExpired(argv, kwargs.get("timeout"))
        return subprocess.CompletedProcess(argv, 128, "", "fatal: planted refusal")
    return run_faulted


def build_fixture(tmp, plant: str | None = None):
    """A throwaway repository at `tmp` laid out as this kit's own tree: a five-row registry, a two-leg
    manifest, a govkit registry holding the legacy ledger's table, its home, a gap register and records,
    one a `…-deviation-notes.md` holding no deviation field, one a stream plan of two streams, its `fence`
    row typed beside `deviation`, a roles kit of three role files, a loop kit
    whose definition holds the items `item-inputs` plants, a runlog kit's alias literal, a BACKLOG.md of
    one open and one closed ask, a two-row chain registry and the playbook kit's literal naming it, the
    purpose review's `--from` record, `plant` applied, committed on `main` (the policy reader's landed
    branch), and its view rendered from the registry and a read of those kits before the commit.
    -> the typed kind list its check reads."""
    from build_records import KINDS
    tmp = pathlib.Path(tmp)
    kit_rel = derive_kit_rel()
    tool_rel = derive_tool_rel(kit_rel)
    prefix = "{prefix}"
    dev = list(KINDS["deviation"]["required"])
    build = f"memory/builds/{FIXTURE_BUILD}/build"
    unit = f"TOOL-{FIXTURE_BUILD}-1"

    def write_fixture_file(rel, text):   # `text` a str, or bytes written as they are
        p = tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))

    def derive_sibling_rel(kit, name):   # spelled in parts: the install-prefix ban reads a kit path
        return "/".join(x for x in (tool_rel, kit, name) if x)

    write_fixture_file(".memory-tree.conf", 'MEMORY_ROOT="memory"\nFAMILIES="tooling:TOOL"\n')
    write_fixture_file(f"{tool_rel}/{LEGS}" if tool_rel else LEGS, json.dumps([{"name": "memory hygiene"}, {"name": SAY}], indent=2) + "\n")
    write_fixture_file(f"{kit_rel}/build_records.py", "LEVELS = ('a', 'b')\nKINDS = {\n    'deviation': {\n        'required': ("
        + ", ".join(json.dumps(f) for f in dev + (["Extra"] if plant == "source-drift" else [])) + "),\n"
        "        'closed': (('Risk', LEVELS),),\n    },\n    'stream-plan': {'required': (), 'closed': ()},\n}\n")
    rows = [
        {"name": "spec", "tag": "record.spec", "layer": "layer.memory", "home": "memory/builds/*/spec/*.md",
         "id-rule": "<date>-spec-<unit id>.md", "schema": {"form": "header", "fields": []}, "writer": "hand",
         "readers": ["input:spec"], "lifecycle": "current-state", "check": "memory hygiene"},
        {"name": "log", "tag": "record.log", "layer": "layer.memory", "home": "memory/builds/*/prompts/*.md",
         "id-rule": "", "schema": {"form": "fields", "fields": ["Serves"]}, "writer": "hand", "readers": [],
         "readers-none": "no fixture role reads a brief", "lifecycle": "append-only", "check": "memory hygiene"},
        {"name": "research", "tag": "record.research", "layer": "layer.memory", "home": "memory/builds/*/build/*.md",
         "id-rule": "", "schema": {"form": "fields", "fields": ["Serves"]},
         "writer": {"pipe-cell": "a | b", "writer-gone": "gone_writer.py"}.get(plant, "hand"), "readers": ["input:diff"],
         "lifecycle": "append-only",
         "check": "no such leg" if plant == "check-unknown" else "memory hygiene"},
        {"name": "deviation", "tag": "record.deviation", "layer": "layer.memory",
         "home": "memory/builds/*/build/*-build-*-deviation-*.md", "id-rule": "<date>-build-<unit id>-deviation-<n>.md",
         "schema": {"form": "fields", "source": f"{prefix}/{kit_rel[len(tool_rel) + 1:] if tool_rel else kit_rel}"
                    f"/build_records.py:KINDS.deviation.required", "fields": dev},
         "writer": "hand", "readers": [], "readers-none": "a departure is read by the deviation join, no role",
         "lifecycle": "frozen", "check": "memory hygiene"},
    ]
    rows.insert(-1, {   # before the deviation row, which the plants above name as the last
        "name": "stream-plan", "tag": "record.stream-plan", "layer": "layer.memory",
        "home": "memory/builds/*/build/*-stream-plan-*.md", "id-rule": "<date>-build-<unit id>-stream-plan-<n>.md",
        "schema": {"form": "fence", "source": rows[-1]["schema"]["source"].replace(".deviation.", ".stream-plan."),
                   "fields": [], "validator": "record_kinds:" + ("no_such_check" if plant == "stream-validator-missing"
                                                                 else check_stream_plan.__name__)},
        "writer": "hand", "readers": [], "readers-none": "no fixture role reads a plan", "lifecycle": "current-state",
        "check": SAY})
    for row in rows:
        row["purpose"] = {"text": f"the fixture's {row['name']} record", "source": "owner"}
    if plant == "unarmed-on-disallowed-form":   # S14: the typed stream-plan row on the header form, keyed
        next(r for r in rows if r["name"] == "stream-plan")["schema"]["form"] = "header"
    if plant in FIXTURE_DIRECTORY_HOMES:
        rows[-1]["home"] = FIXTURE_DIRECTORY_HOMES[plant]
    elif plant == "shared-home":   # the log row takes the research row's home
        rows[1]["home"] = rows[2]["home"]
    if plant == "purpose-missing":
        del rows[-1]["purpose"]
    elif plant == "purpose-long":   # one byte past the cap
        rows[-1]["purpose"] = {"text": "x" * (PURPOSE_BYTES + 1), "source": "owner"}
    elif plant == "pending-closed":
        rows[-1]["purpose"] = {"pending": FIXTURE_CLOSED_ASK}
    elif plant == "value-refuse":   # an open ask's pending, which refuse admits no more than any other
        rows[1]["purpose"] = {"pending": FIXTURE_OPEN_ASK}
    if plant in REVIEW_PLANTS:   # S4's population: alpha the --from table names, beta named nowhere, gamma's
        for name in ("alpha", "beta", "gamma"):   # cell only repeating its name
            rows.append({"name": name, "tag": f"record.{name}", "layer": "layer.memory",
                         "home": "memory/builds/*/spec/*.md", "id-rule": "", "schema": {"form": "header", "fields": []},
                         "writer": "hand", "readers": [], "readers-none": "a fixture kind no role reads",
                         "lifecycle": "current-state", "check": "memory hygiene"})
    # a pocket's family as a witness row: `stray` registered here, `foreign` and `gone` committed below
    pocket_rows = {n: {"name": n, "tag": f"record.{n}", "layer": "layer.memory", "home": [f"{COMMON_DIR_HOME}{n}/*"],
                       "id-rule": "", "schema": {"form": "rows", "fields": []}, "writer": "hand", "readers": [],
                       "readers-none": "a cache no role reads", "lifecycle": "out", "check": SAY,
                       "purpose": {"text": "the fixture's pocket", "source": "owner"}} for n in ("stray", "foreign", "gone")}
    if plant == "pocket-registered":
        rows.append(pocket_rows["stray"])
    if plant == "unarmed-untyped-empty":
        rows.append({**rows[2], "name": "sketch", "tag": "record.sketch", "home": "memory/builds/*/build/*-sketch-*.md"})
    if plant == "homeless-member-home":   # a kind whose home admits every Markdown file, told by its `member` alone
        rows.append({**rows[0], "name": "wide", "tag": "record.wide", "home": "**/*.md", "readers": [],
                     "readers-none": "a fixture kind no role reads", "purpose": {"text": "a wide kind", "source": "owner"}})
    registry = (f'{NOT_RECORDS} = [{{ glob = "{FIXTURE_NOT_RECORDS}", why = "the fixture\'s project registry" }}]\n\n'
                + "\n".join(render_row(r) for r in rows))
    if plant == "writer-missing":   # the deviation row, the last, loses its writer
        head, _, tail = registry.partition('name = "deviation"\n')
        registry = head + 'name = "deviation"\n' + tail.replace('writer = "hand"\n', "", 1)
    if plant == "lifecycle-missing":   # the deviation row loses its lifecycle, now a required column
        registry = registry.replace('lifecycle = "frozen"\n', "", 1)
    if plant in FIXTURE_UNARMED_ROWS:   # `render_row` writes no `unarmed`, so the key is set as a row gains it, by hand
        at = f'name = "{FIXTURE_UNARMED_ROWS[plant]}"\n'
        registry = registry.replace(at, f"{at}{UNARMED} = {json.dumps(FIXTURE_UNARMED)}\n", 1)
    if plant == "claims-unknown":   # TOOL-dUnclaimedCitation-1: `claims` holding a value that is not OWN_SLUG
        at = 'name = "log"\n'
        registry = registry.replace(at, f'{at}claims = "all"\n', 1)
    if plant == "homeless-member-home":   # TOOL-dIndexedDesign-10 S7: `render_row` writes no `member`, and this row is the last
        registry += "member = { lines = ['^step_selector\\s*=', '^```toml'], not = [] }\n"
    if plant == "claims-on-spec":   # TOOL-dUnclaimedCitation-2 S1: `claims` on a row outside CLAIMS_KINDS
        at = 'name = "spec"\n'
        registry = registry.replace(at, f'{at}claims = "{OWN_SLUG}"\n', 1)
    write_fixture_file(f"{kit_rel}/{REGISTRY}", registry)
    if plant != "roles-unresolved":
        write_fixture_file(derive_sibling_rel("roles", "roles_lib.py"), "# the fixture's roles kit: its role files\n")
        for slot, (reads, writes) in FIXTURE_ROLES.items():
            write_fixture_file(derive_sibling_rel("roles", f"agents/{slot}.agent.md"),
                               f"---\nname: {slot}\nreads: {reads}\nwrites: {writes}\n---\n\nThe fixture role.\n")
    items = "".join(f'[[item]]\ntag = "{tag}"\ninputs = ["{text}"]\nreturns = "a fixture return"\n\n'
                    for tag, text in FIXTURE_ITEMS) if plant == "item-inputs" else ""
    write_fixture_file(derive_sibling_rel("loop", "loop_lib.py"), "# the fixture's loop kit: its definition\n")
    write_fixture_file(derive_sibling_rel("loop", "loop.toml"), "# the fixture's definition\n\n" + items)
    write_fixture_file(derive_sibling_rel("runlog", "record.py"), 'SERVES_KIND = "log"\nSERVES_ALIASES = '
                       + ("()" if plant == "alias-drift" else '("journal",)') +   # S39: the alias's own table, kept
                       f"  # census: kept {ALIAS_COMPARE_CENSUS} the alias's own table\n")
    sibling = "/".join(("govkit", "registry.toml"))   # spelled in parts: the install-prefix ban reads a kit path
    write_fixture_file(f"{tool_rel}/{sibling}" if tool_rel else sibling,
        f'[[ledger]]\npopulation = "{LEGACY}"\nleg = "{SAY}"\nseed = ["python", "{prefix}/{kit_rel[len(tool_rel) + 1:] if tool_rel else kit_rel}/record_kinds.py", "--seed-legacy"]\n'
        'key = "record"\nfields = ["path", "section", "check"]\nverbatim = ["section"]\ndrain = "key"\n'
        'direction = "shrink-only"\n'
        f'home = "memory/project/{LEGACY}.txt"\n' + (   # value-ledger registers the population, its seed this file
            f'\n[[ledger]]\npopulation = "{PURPOSE_PENDING}"\nleg = "{SAY}"\nseed = ["python", '
            f'{json.dumps((KIT / "record_kinds.py").as_posix())}, "--print-purpose-pending"]\nkey = "key"\n'
            f'fields = ["node"]\ndrain = "key"\ndirection = "shrink-only"\nhome = "memory/project/{PURPOSE_PENDING}.txt"\n'
            if plant == "value-ledger" else ""))
    write_fixture_file(f"memory/builds/{FIXTURE_BUILD}/BACKLOG.md", f"# {FIXTURE_BUILD} — asks\n\n## Asks\n\n"
                       f"- {FIXTURE_OPEN_ASK} · filed 2026-01-01 · the fixture's open purpose ask\n"
                       f"- {FIXTURE_CLOSED_ASK} · filed 2026-01-01 · the fixture's closed ask\n\n## Dispositions\n\n"
                       f"- CLOSED · {FIXTURE_CLOSED_ASK} · by {unit} · answered\n")
    write_fixture_file(derive_sibling_rel("playbook", "tag_index.py"), 'CHAIN_REGISTRY = "project/chain.toml"\n')
    write_fixture_file("memory/project/chain.toml", "# the fixture's chain registry\n\n"
                       + "\n".join(f'[[build]]\nslug = "{s}"\n' for s in FIXTURE_CHAIN))
    write_fixture_file(f"memory/builds/{FIXTURE_CHAIN[0]}/README.md",
                       f"# {FIXTURE_CHAIN[0]} — the fixture's first chain build\n\nIts README.\n")
    write_fixture_file(FIXTURE_FROM, f"**Serves:** research {unit}\n\n| Kind | Owner | What names it |\n|---|---|---|\n"  # census: kept cause-writer fixture: a record head its fixture plants
                       f"| alpha | {FIXTURE_BUILD} | the fixture's first kind, which the review derives |\n"
                       f"| gamma | {FIXTURE_BUILD} | gamma |\n| fx-bare | {FIXTURE_BUILD} | what the fixture's second kit is for |\n")
    for name, h1 in FIXTURE_KITS.items() if plant in REVIEW_PLANTS else ():
        home = derive_sibling_rel(name, "kit.toml") if h1 else derive_sibling_rel("deployer", f"entries/{name}.kit.toml")
        write_fixture_file(home, f'# a fixture kit\nid = "{name}"\nscope = "repo"\n')
        if h1:
            write_fixture_file(derive_sibling_rel(name, "README.md"), h1)
    if plant in FIXTURE_VALUES:
        write_fixture_file(".governance/policy.toml", f'[memory]\nmap-purpose = "{FIXTURE_VALUES[plant]}"\n')
    old = f"{build}/2026-01-01-build-{unit}-deviation-1.md"
    new = f"{build}/2026-01-02-build-{unit}-deviation-2.md"
    legacy_rows = [(old, "deviation")] + ([(new, "deviation")] if plant == "field-missing-legacy" else [])
    write_fixture_file(f"memory/project/{LEGACY}.txt", f"# ledger · {LEGACY} · key record path,section,check · direction shrink-only · drain key\n"
        + "".join(f"{p}\t{s}\tkind-schema\t1\t{'0' * 40}\tseeded\n" for p, s in legacy_rows))
    write_fixture_file(old, f"# {unit} deviation 1 — an old form\n\n**Serves:** deviation {unit}\n\n- **Reason:** kept as it was\n")  # census: kept cause-writer fixture: a record head its fixture plants
    follow = "gap gap-mem-99" if plant == "gap-unresolved" else "gap gap-mem-01"
    values = {f: "the fixture" for f in dev}
    values.update(FIXTURE_DEVIATION_VALUES)   # S23: the owner's reader grades these, its closed sets included
    values["Caused-by"] = unit
    if plant == "owner-graded":   # a value only the owner's closed set refuses
        values["Risk"] = "unbounded"
    values["Follow-through"] = follow
    body = [f"# {unit} deviation 2 — the fixture", "", f"**Serves:** deviation {unit}", ""]
    body += [f"- **{f}:** {values[f]}" for f in dev if not (f == "Caused-by" and plant in ("field-missing", "field-missing-legacy"))]
    write_fixture_file(new, "\n".join(body) + "\n")
    # The deviation home's glob matches it and the deviation grammar does not (§8 F8): the research row
    # grades it, so its missing deviation fields red nothing.
    write_fixture_file(f"{build}/2026-01-03-build-{unit}-deviation-notes.md", f"**Serves:** research {unit}\n\nnotes, no field\n")  # census: kept cause-writer fixture: a record head its fixture plants
    write_fixture_file(f"{build}/2026-01-01-build-{unit}-gap-register.md", f"**Serves:** research {unit}\n\n| Key | Gap |\n|---|---|\n"  # census: kept cause-writer fixture: a record head its fixture plants
        "| gap-mem-01 | the fixture's one gap |\n")
    write_fixture_file(f"memory/builds/{FIXTURE_BUILD}/prompts/2026-01-01-prompt-{unit}-brief.md",
                       f"**Serves:** log {unit}\n\nthe fixture's brief\n")  # census: kept cause-writer fixture: a record head its fixture plants
    if plant == "shared-home":
        write_fixture_file(FIXTURE_SHARED, f"**Serves:** log {unit}\n\na log record under the research row's home\n")  # census: kept cause-writer fixture: a record head its fixture plants
    if plant in ("homeless-record", "homeless-member-home"):   # S1: a bound record outside builds/ that no row's home admits
        write_fixture_file(FIXTURE_HOMELESS, f"# a note\n**Serves:** research {unit}\n\na record with no home\n")  # census: kept cause-writer fixture: a record head its fixture plants
    write_fixture_file(f"memory/builds/{FIXTURE_BUILD}/README.md",   # S58: the ids a stream plan's units join
                       f"---\nslug: {FIXTURE_BUILD}\nopened: 2026-01-01\nids: "
                       + " ".join(f"TOOL-{FIXTURE_BUILD}-{n}" for n in (1, 2, 3)) + f"\n---\n\n# {FIXTURE_BUILD}\n")
    if plant in ALIAS_PLANTS or plant == "alias-compare-kept":   # the census's plants, each token read off the
        from tree_lib import KIND_ALIASES                          # alias table, so no hit here
        planted, text = ALIAS_PLANTS.get(plant, ALIAS_PLANTS["raw-alias-compare"])
        text = text.format(a=sorted(KIND_ALIASES)[0])
        if plant == "alias-compare-kept":   # S34: the same compare, kept by the census marker on its line
            text = text.replace(":\n        return", f":  # census: kept {ALIAS_COMPARE_CENSUS} homonym: a planted "
                                                    f"mode\n        return", 1)
        write_fixture_file(f"{tool_rel}/{planted}" if tool_rel else planted, text)
    if plant == "unkept-build-alias":   # S1: the raw compare in a build folder's script, past its binding head
        from tree_lib import BIND_HEAD_LINES, KIND_ALIASES
        write_fixture_file(FIXTURE_BUILD_ALIAS, "# a build folder's probe\n" * BIND_HEAD_LINES
                           + ALIAS_PLANTS["raw-alias-compare"][1].format(a=sorted(KIND_ALIASES)[0]))
    if plant == "marker-in-kept-script":   # TOOL-dTotalRecall-58 S3: the same, marked, at a path kept by row
        from tree_lib import BIND_HEAD_LINES, KIND_ALIASES
        text = ALIAS_PLANTS["raw-alias-compare"][1].format(a=sorted(KIND_ALIASES)[0])
        write_kept_fixture(tmp, ("check_alias_compares", FIXTURE_KEPT_SCRIPT, "outside the write set"))
        write_fixture_file(FIXTURE_KEPT_SCRIPT, "# a kept script\n" * BIND_HEAD_LINES
                           + text.replace(":\n        return", f":  # census: kept {ALIAS_COMPARE_CENSUS} x\n        return", 1))
    if plant == "alias-row-drained":   # TOOL-dTotalRecall-66 S4: the kept script, its raw compare cut
        write_kept_fixture(tmp, ("check_alias_compares", FIXTURE_KEPT_SCRIPT, "outside the write set"))
        write_fixture_file(FIXTURE_KEPT_SCRIPT, "# a kept script, its compare cut\n")
    if plant == "alias-row-outside-domain":   # TOOL-dTotalRecall-66 S6: a row naming an editable file
        row = f"{tool_rel}/{FIXTURE_EDITABLE_ROW}" if tool_rel else FIXTURE_EDITABLE_ROW
        write_kept_fixture(tmp, ("check_alias_compares", row, "outside the write set"))
    fence =FIXTURE_FENCE.replace(*FIXTURE_STREAM_EDITS[plant], 1) if plant in FIXTURE_STREAM_EDITS else FIXTURE_FENCE
    if plant != "unarmed-reason":   # its stream-plan row carries the key and its home no plan
        write_fixture_file(FIXTURE_PLAN, f"**Serves:** stream-plan {unit} TOOL-{FIXTURE_BUILD}-2 TOOL-{FIXTURE_BUILD}-3\n\n"  # census: kept cause-writer fixture: a record head its fixture plants
                           f"# {unit} stream-plan 1 — the fixture's plan\n\n{fence}")
    region = render_kind_region(tomllib.loads(registry)["record-kind"], read_view_joins(tmp, kit_rel))
    if plant == "region-edited":
        region = region.replace("| Kind |", "| Kinds |", 1)
    write_fixture_file(f"{kit_rel}/{TEMPLATE}", "# fixture hygiene\n\n## Record kinds — the registry's view\n\n" + region + "\n")
    if plant == "role-reads-moved":   # a role's reads move after its view was rendered
        write_fixture_file(derive_sibling_rel("roles", "agents/gov-builder.agent.md"),
                           "---\nname: gov-builder\nreads: input:spec, input:diff\nwrites: product\n---\n\nThe fixture role.\n")
    p = run_git(tmp, "init", "-q", "-b", "main")   # main: the policy reader's landed branch
    if p.returncode != 0:
        raise RecordKindsError(f"the fixture's git init refused: {p.stderr.strip()}")
    write_fixture_commit(tmp, f"record-kinds fixture: {plant or 'green'}")
    if plant in ("pocket-foreign", "pocket-owned", "pocket-lingering", "pocket-orphan", *FIXTURE_BASE_BREAKS,
                 *FIXTURE_GIT_FAULTS):   # TOOL-dOwnedPocket-1 S4: a second branch, b
        reg_rel = f"{kit_rel}/{REGISTRY}"
        foreign = registry + "\n" + render_row(pocket_rows["foreign"])
        # each step: the branch to check out first (None stays), the file and text it writes (None removes it), the
        # commit's words. pocket-lingering's main adds `gone`, b forks there and commits one unrelated file, and main
        # removes `gone`, its registry the green bytes again. A merge-base plant's main puts the registry in its
        # FIXTURE_BASE_BREAKS state, b forks there and adds `foreign`, and main writes the green bytes back
        # (TOOL-dOwnedPocket-2 S3). pocket-orphan's b shares no history with main (S4); every other plant's b adds
        # `foreign`, the fault plants' as pocket-foreign's
        if plant == "pocket-lingering":
            steps = [(None, reg_rel, registry + "\n" + render_row(pocket_rows["gone"]), "main adds row gone"),
                     (["-b", "b"], "unrelated.txt", "b's own file\n", "b commits one unrelated file"),
                     (["main"], reg_rel, registry, "main removes row gone")]
        elif plant in FIXTURE_BASE_BREAKS:
            suffix, tail = FIXTURE_BASE_BREAKS[plant]
            steps = [(None, reg_rel + suffix, None if tail is None else (b"" if suffix else registry.encode("utf-8")) + tail,
                      "main breaks the registry"),
                     (["-b", "b"], reg_rel, foreign, "b adds row foreign"),
                     (["main"], reg_rel, registry, "main writes the green registry back")]
        else:
            steps = [(["--orphan", "b"] if plant == "pocket-orphan" else ["-b", "b"], reg_rel, foreign, "b adds row foreign")]
        for to, rel, text, what in steps + [(["main"], None, None, None)]:   # main checked out last
            if to:
                p = run_git(tmp, "-c", f"core.hooksPath={(tmp / '.nohooks').as_posix()}", "checkout", "-q", *to)
                if p.returncode != 0:
                    raise RecordKindsError(f"the fixture's git checkout refused: {p.stderr.strip()}")
            if rel:
                if rel.startswith(reg_rel):   # the registry's path rewritten whole: a file or directory there goes first
                    at = tmp / reg_rel
                    if at.is_dir():
                        remove_tree(at)
                    else:
                        at.unlink(missing_ok=True)
                if text is not None:
                    write_fixture_file(rel, text)
                write_fixture_commit(tmp, f"record-kinds fixture: {plant} · {what}")
    for entry in FIXTURE_POCKETS.get(plant, ()):   # a pocket in the common dir, the worktree's own here
        common_git_dir(tmp).joinpath(entry).mkdir()
    if plant == "homeless-empty":   # S23: no tracked file under the memory root outside builds/, the files kept
        p = run_git(tmp, "rm", "-q", "-r", "--cached", "--", "memory/project")
        if p.returncode != 0:
            raise RecordKindsError(f"the fixture's git rm refused: {p.stderr.strip()}")
    return FIXTURE_TYPED + (("exception",) if plant == "factory-kind-unrowed" else ())


def run_fixture(plant: str | None) -> tuple[list[str], int]:
    """`--fixture [--plant <case>]`: the fixture built under the system temp directory, `--check` run there;
    `new-row` and `new-purpose` run `new` with every flag first, and `pipe-cell` prints the region line of the
    piped row. `review` prints the purpose review alone; `review-write` writes it under the closed ask, then
    the open one, and prints each reviewed node's purpose; the `value-*` writes print theirs, and
    `value-ledger` runs the population's seed before the check. `form-generated` runs `new` three times, the
    two refusals then the row it appends. `marker-in-kept-script` grades its own check,
    PASS and exit 0 where that exits 1 with one red, naming the kept script's marked line."""
    if plant is not None and plant not in PLANTS:
        return [f"{SAY}: refused · no plant {plant!r}: the plants are {', '.join(PLANTS)}"], 2
    from contextlib import ExitStack
    from deviation_join import set_fixture_env   # noqa: E402  the kit's fixture helper
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="rk-"))
    # TOOL-dTotalRecall-88 S9: a fixture reads nothing of the caller's git environment, config or remote
    with set_fixture_env(), ExitStack() as done:
        done.callback(remove_tree, tmp)
        typed = build_fixture(tmp, plant)
        head = [f"{SAY}: fixture {plant or 'green'}"]
        if plant in ("new-row", "new-purpose"):
            rc = main(FIXTURE_NEW, root=tmp)
            if rc:
                return head + [f"{SAY}: fixture {plant} · new exited {rc}"], rc
        if plant == "new-purpose":
            row = next((r for r in read_record_kinds(tmp) or [] if r.get("name") == "widget"), {})
            head.append(f"{SAY}: fixture new-purpose · widget · source {(row.get('purpose') or {}).get('source')}")
        if plant == "bad-field-key":   # S57: `new` with a key holding a quote, refused with the registry kept
            reg = pathlib.Path(tmp, derive_kit_rel(), REGISTRY)
            before = reg.read_bytes()
            argv = [FIXTURE_BAD_FIELD if i and FIXTURE_NEW[i - 1] == "--field" else a for i, a in enumerate(FIXTURE_NEW)]
            head, rc = run_captured(argv, tmp, head)
            return head + [f"{SAY}: fixture bad-field-key · new exit {rc} · registry "
                           f"{'unchanged' if reg.read_bytes() == before else 'changed'}"], rc
        if plant == "form-generated":   # TOOL-dTotalRecall-8 S11: a field and an unknown form refused, then the row
            reg = pathlib.Path(tmp, derive_kit_rel(), REGISTRY)
            before = reg.read_bytes()
            bare = [a for i, a in enumerate(FIXTURE_NEW) if not (a == "--field" or FIXTURE_NEW[i - 1] == "--field")]
            for why, argv in (("field", bare + ["--form", "generated", "--field", "X"]), ("bogus", bare + ["--form", "bogus"])):
                _out, rc = run_captured(argv, tmp, [])
                head.append(f"{SAY}: fixture form-generated · {why} · exit {rc} · registry "
                            f"{'unchanged' if reg.read_bytes() == before else 'changed'}")
            head, rc = run_captured(bare + ["--form", "generated"], tmp, head)
            if rc:
                return head, rc
            row = next((r for r in read_record_kinds(tmp) or [] if r.get("name") == "widget"), {})
            head.append(f"{SAY}: fixture form-generated · widget · {json.dumps(row.get('schema'))}")
        review = ["--purpose-review", "--from", FIXTURE_FROM]
        if plant == "review":
            return run_captured(review, tmp, head)
        if plant == "review-write":   # the closed ask first, refused with the bytes kept, then the open one
            reg = pathlib.Path(tmp, derive_kit_rel(), REGISTRY)
            before = reg.read_bytes()
            _out, rc = run_captured(review + ["--write", "--ask", FIXTURE_CLOSED_ASK], tmp, [])
            head.append(f"{SAY}: fixture review-write · closed ask · exit {rc} · registry "
                        f"{'unchanged' if reg.read_bytes() == before else 'changed'}")
            head, rc = run_captured(review + ["--write", "--ask", FIXTURE_OPEN_ASK], tmp, head)
            if rc:
                return head, rc
            head += [f"{SAY}: fixture review-write · {REGISTRY_NS}:{r.get('name')} · {json.dumps(r.get('purpose'))}"
                     for r in read_record_kinds(tmp) or [] if r.get("name") in ("alpha", "beta", "gamma")]
            head += [f"{SAY}: fixture review-write · {CHAIN_NS}:{r['slug']} · {json.dumps(r.get('purpose'))}"
                     for r in (read_chain_rows(tmp, derive_kit_rel())[0] or [])]
            head += [f"{SAY}: fixture review-write · {KIT_NS} · {rel} · {json.dumps(tomllib.loads(text).get('purpose'))} · "
                     f"line {next((i for i, ln in enumerate(text.splitlines(), 1) if ln.startswith('purpose')), 0)}"
                     for rel in read_tracked(tmp, "**/*kit.toml")
                     for text in [pathlib.Path(tmp, rel).read_text(encoding="utf-8")]]
        if plant in ("value-derive", "value-ledger", "value-ledger-unregistered"):
            head, rc = run_captured(review + ["--write"], tmp, head)
            if rc:
                return head, rc
            head += [f"{SAY}: fixture {plant} · {REGISTRY_NS}:{r.get('name')} · {json.dumps(r.get('purpose'))}"
                     for r in read_record_kinds(tmp) or [] if r.get("name") in ("alpha", "beta", "gamma")]
        if plant == "value-ledger":   # the registration's seed, `--print-purpose-pending`, run as `seed` runs it
            import legacy_ledger as ll
            reg = next(r for r in ll.read_registrations(tmp) if r.population == PURPOSE_PENDING)
            line, _ok = ll.seed_population(tmp, reg, "0" * 40)
            head.append(f"{SAY}: fixture value-ledger · seed · {line}")
        real_run = subprocess.run   # TOOL-dOwnedPocket-2 S5: a fault plant's git fault, around the check alone
        if plant in FIXTURE_GIT_FAULTS:
            subprocess.run = build_git_fault(real_run, *FIXTURE_GIT_FAULTS[plant])
        try:
            lines, rc = check_record_kinds(tmp, typed)
        finally:
            subprocess.run = real_run
        if plant == "pipe-cell":
            text = pathlib.Path(tmp, derive_kit_rel(), TEMPLATE).read_bytes().decode("utf-8")
            head += [f"{SAY}: fixture pipe-cell · region · {ln}" for ln in text.split("\n") if ln.startswith("| `research` |")]
        if plant == "unarmed-untyped-empty":   # TOOL-dIndexedDesign-8 AC8: the same row with its key taken out reds its home
            reg = pathlib.Path(tmp, derive_kit_rel(), REGISTRY)
            reg.write_bytes(reg.read_bytes().replace(f"{UNARMED} = {json.dumps(FIXTURE_UNARMED)}\n".encode("utf-8"), b"", 1))
            red = [ln for ln in check_record_kinds(tmp, typed)[0] if " RED " in ln]
            lines = lines + [f"{SAY}: fixture {plant} · key out · {len(red)} red · {' '.join(red).replace(' RED ', ' ')}"]
        if plant == "marker-in-kept-script":   # TOOL-dTotalRecall-58 AC3
            from tree_lib import BIND_HEAD_LINES
            at = f"{FIXTURE_KEPT_SCRIPT}:{BIND_HEAD_LINES + 2}"
            red = [ln for ln in lines if ln.startswith(f"{SAY}: RED ")]
            ok = rc == 1 and len(red) == 1 and red[0].startswith(f"{SAY}: RED {ALIAS_COMPARE_CENSUS} {at}: carries ")
            lines = lines + [f"{SAY}: fixture {plant} · {'PASS' if ok else 'FAIL'} · check exit {rc} · a census marker "
                             "in a build folder's script is red by line, its keep row standing"]
            rc = 0 if ok else 1
        return head + lines, rc


def run_captured(argv: list[str], root, head: list[str]) -> tuple[list[str], int]:
    """`(head + the lines main printed, its exit)` of one verb run at the fixture's `root`."""
    import contextlib
    import io
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = main(argv, root=root)
    return head + out.getvalue().splitlines(), rc


def remove_tree(path) -> None:
    """`path` removed, a read-only file (git's objects on Windows) made writable first."""
    def remove_read_only(func, p, _exc):
        os.chmod(p, 0o700)
        func(p)
    if sys.version_info >= (3, 12):
        shutil.rmtree(path, onexc=remove_read_only)
    else:
        shutil.rmtree(path, onerror=remove_read_only)


def run_selftest() -> int:
    """Every plant red naming its subject, the green fixture and the green plants green with what each shows,
    `new`'s round trip and its refusals, and `--write` restoring an edited region. A `PLANTS` member in none
    of the tables it runs is a failure naming it (TOOL-dTotalRecall-121 S6)."""
    from tree_lib import BIND_HEAD_LINES   # unkept-build-alias's compare sits two lines past the binding head
    want = {"writer-missing": ("row deviation", "`writer`"), "check-unknown": ("row research", "no such leg"),
            "source-drift": ("row deviation", "Extra"), "factory-kind-unrowed": ("typed kind exception",),
            "field-missing": ("deviation-2.md", "**Caused-by:**"), "region-edited": ("region gen:record-kinds",),
            "gap-unresolved": ("gap-mem-99",), "lifecycle-missing": ("row deviation", "`lifecycle`"),
            "role-reads-moved": ("region gen:record-kinds",), "roles-unresolved": (UNARMED, "roles kit"),
            "pocket-stray": ("pocket stray",), "pocket-owned": ("pocket owned",), "pocket-lingering": ("pocket gone",),
            **{p: ("pocket foreign",) for p in ("pocket-base-not-utf8", "pocket-base-not-blob", "pocket-base-not-toml",
                                                "pocket-refs-unstartable", "pocket-base-refused", "pocket-base-timeout")},
            "alias-drift": ("SERVES_ALIASES",),
            "purpose-missing": ("row deviation", "`purpose`"), "purpose-long": ("row deviation", "past PURPOSE_BYTES"),
            "pending-closed": ("row deviation", FIXTURE_CLOSED_ASK), "value-refuse": ("row log", "refuse"),
            "stream-unordered": (FIXTURE_PLAN, "stream tooling", f"unit TOOL-{FIXTURE_BUILD}-2", "no order"),
            "stream-empty": (FIXTURE_PLAN, "stream memory", "no units"),
            "stream-order-text": (FIXTURE_PLAN, f"unit TOOL-{FIXTURE_BUILD}-2", "order '2'"),
            "stream-unit-twice": (FIXTURE_PLAN, f"unit TOOL-{FIXTURE_BUILD}-2 is named in"),
            "stream-fence-missing": (FIXTURE_PLAN, "fence"),
            "stream-validator-missing": ("row stream-plan", "record_kinds:no_such_check"),
            "raw-alias-compare": ("alias-compare", f"{ALIAS_COMPARE_PLANT}:2"),
            "awk-regex-alias": ("alias-compare", f"{ALIAS_PLANTS['awk-regex-alias'][0]}:2"),
            "alias-constant": ("alias-compare", f"{ALIAS_PLANTS['alias-constant'][0]}:1"),
            "unkept-build-alias": ("alias-compare", f"{FIXTURE_BUILD_ALIAS}:{BIND_HEAD_LINES + 2}"),
            "alias-row-drained": ("alias-compare", f"{FIXTURE_KEPT_SCRIPT}: holds no raw compare"),
            "alias-row-outside-domain": ("alias-compare", f"{FIXTURE_EDITABLE_ROW}: is no file under"),
            "unarmed-on-disallowed-form": ("row stream-plan", f"`{UNARMED}` on a 'header' row"),
            "homeless-empty": (HOMELESS, "the arm selects nothing"),
            "unarmed-with-record": ("row stream-plan", f"`{UNARMED}`"), "unarmed-untyped": ("row research", f"`{UNARMED}`"),
            "home-slash": ("row deviation", "names a directory"), "home-directory": ("row deviation", "names a directory"),
            "homeless-record": (HOMELESS, FIXTURE_HOMELESS), "homeless-member-home": (HOMELESS, FIXTURE_HOMELESS),
            "owner-graded": ("row deviation", "Risk", "unbounded"),
            "stream-name-twice": (FIXTURE_PLAN, "stream tooling is named 2 times"),
            "stream-foreign-unit": (FIXTURE_PLAN, f"unit TOOL-{FIXTURE_BUILD}-9 is not in the ids:"),
            "stream-two-fences": (FIXTURE_PLAN, "2 ```toml fences"), "claims-unknown": ("row log", "`claims` 'all'"),
            "claims-on-spec": ("row spec", "`claims`", "admitted only"),
            "writer-gone": ("row research", "gone_writer.py")}
    refusals = {"value-ledger-unregistered": PURPOSE_PENDING, "value-refused": "memory.map-purpose",
                "bad-field-key": "registry unchanged"}

    def test_pipe_cell(lines):
        row = next((ln.split(" · region · ", 1)[1] for ln in lines if " · region · " in ln), "")
        return "a \\| b" in row and len(re.split(r"(?<!\\)\|", row)) == 10   # eight cells between nine pipes

    def test_review(lines):   # AC3: the order, a source on every derived line, one draft per namespace
        asks = [ln for ln in lines if ln.startswith("ask ")]
        return (any(ln.startswith(f"derived {REGISTRY_NS}:alpha · ") and f" · {FIXTURE_FROM}:" in ln for ln in lines)
                and any(ln.startswith(f"derived {CHAIN_NS}:bOne · ") and ln.endswith("/bOne/README.md:1") for ln in lines)
                and all(any(ln.startswith(f"none {n} · ") for ln in lines)
                        for n in (f"{REGISTRY_NS}:beta", f"{REGISTRY_NS}:gamma", f"{CHAIN_NS}:bTwo", f"{KIT_NS}:fx-flat"))
                and any(ln.startswith(f"derived {KIT_NS}:fx-dash · what the") and ln.endswith("/README.md:1") for ln in lines)
                and any(ln.startswith(f"derived {KIT_NS}:fx-bare · what the") and f" · {FIXTURE_FROM}:" in ln for ln in lines)
                and any(ln.startswith(f"ask {KIT_NS} · ") and "fx-flat" in ln for ln in asks)
                and len(asks) == 3 and any(ln.startswith(f"ask {REGISTRY_NS} · ") and "beta" in ln and "gamma" in ln
                                           for ln in asks))

    def test_review_write(lines):   # AC4
        return all(any(s in ln for ln in lines) for s in (
            "closed ask · exit 2 · registry unchanged", f'{REGISTRY_NS}:alpha · {{"text": ',
            f'{REGISTRY_NS}:beta · {{"pending": "{FIXTURE_OPEN_ASK}"}}', f'{REGISTRY_NS}:gamma · {{"pending": "{FIXTURE_OPEN_ASK}"}}',
            f"{CHAIN_NS}:bOne · \"the fixture's first chain build\"", f"{CHAIN_NS}:bTwo · null",
            "/fx-dash/kit.toml · \"what the fixture's first kit is for\" · line 3",
            "/fx-bare/kit.toml · \"what the fixture's second kit is for\" · line 3", "/fx-flat.kit.toml · null · line 0"))

    def test_value_pending(pending, draft):   # AC6: the write's pending, and whether a draft printed
        return lambda ls: (all(any(f'{REGISTRY_NS}:{n} · {{"pending": "{pending}"}}' in ln for ln in ls)
                               for n in ("beta", "gamma")) and draft == any(ln.startswith("ask ") for ln in ls))

    def test_no_branch_read(lines):   # TOOL-dOwnedPocket-2 S6: no branch exempts, and none is read
        return (any("· 0 another branch's ·" in ln for ln in lines)
                and not any(" pocket · branches" in ln for ln in lines))

    foreign = f"{SAY}: pocket · foreign · another branch's · b row foreign"
    shows = {"item-inputs": lambda ls: any(ln.startswith(f"{SAY}: view · log · read by") and "item.build.typed" in ln
                                           for ln in ls) and not any(" view · " in ln and "item.build.prose" in ln
                                                                      for ln in ls),
             "pocket-registered": lambda ls: f"{SAY}: pocket · stray · stray" in ls and test_no_branch_read(ls),
             "pocket-foreign": lambda ls: foreign in ls,
             "pocket-base-absent": lambda ls: foreign in ls, "pocket-orphan": lambda ls: foreign in ls,
             "pocket-refs-unstartable": lambda ls: any(ln.startswith(f"{SAY}: pocket · branches unread: ") for ln in ls),
             "pocket-owned": lambda ls: foreign in ls and any("1 another branch's · 1 unmatched" in ln for ln in ls),
             "alias-compare-kept": lambda ls: any(ln.startswith(f"{SAY}: alias-compare · ") and ":2 · kept homonym: " in ln
                                                  for ln in ls),
             "marker-in-kept-script": lambda ls: any(" · red · marker in a build folder" in ln for ln in ls),
             # the widget row shares the research row's home, whose three records serve research (S5)
             "new-row": lambda ls: any(" rows · " in ln and "widget 0 graded 0 legacy 3 other-kind" in ln for ln in ls),
             "unarmed-reason": lambda ls: f"{SAY}: stream-plan: {UNARMED} — no record yet; {FIXTURE_UNARMED}" in ls,
             "unarmed-untyped-empty": lambda ls: (f"{SAY}: sketch: {UNARMED} — no record yet; {FIXTURE_UNARMED}" in ls and any(
                 " · key out · 1 red · " in ln and "row sketch: its home" in ln and "matches no tracked record" in ln for ln in ls)),
             "shared-home": lambda ls: any(" rows · " in ln and "log 1 graded 0 legacy 3 other-kind" in ln
                                           and "research 3 graded 0 legacy 1 other-kind" in ln for ln in ls),
             "pipe-cell": test_pipe_cell,
             "new-purpose": lambda ls: f"{SAY}: fixture new-purpose · widget · source owner" in ls,
             "form-generated": lambda ls: all(f"{SAY}: fixture form-generated · {s}" in ls for s in (
                 "field · exit 2 · registry unchanged", "bogus · exit 2 · registry unchanged",
                 'widget · {"form": "generated", "fields": []}')),
             "review": test_review, "review-write": test_review_write,
             "value-derive": test_value_pending(NONE_FOUND, False),
             "value-ledger": lambda ls: (test_value_pending(PURPOSE_PENDING, True)(ls)
                                         and any(f"seed · armed {PURPOSE_PENDING} 3" in ln for ln in ls))}
    table = tuple(dict.fromkeys(("field-missing-legacy", *shows, *want, *refusals)))   # a plant in two tables runs once
    fails = [f"{p}: a PLANTS member in no table the selftest runs" for p in PLANTS if p not in table]
    for plant in (None, *table):
        lines, rc = run_fixture(plant)
        out = "\n".join(lines)
        reds = [ln for ln in lines if " RED " in ln]
        if plant in want and not (rc == 1 and any(all(s in ln for s in want[plant]) for ln in reds)):
            fails.append(f"{plant}: want exit 1 naming {', '.join(want[plant])}, got {rc}: {out[-400:]}")
        elif plant in refusals and not (rc == 2 and any(refusals[plant] in ln for ln in lines)):
            fails.append(f"{plant}: want exit 2 naming {refusals[plant]}, got {rc}: {out[-400:]}")
        elif plant not in want and plant not in refusals and rc != 0:
            fails.append(f"{plant or 'green'}: want exit 0, got {rc}: {out[-400:]}")
        else:   # the exit check passed: what the plant shows, a red plant's included (TOOL-dOwnedPocket-2 S6)
            if plant is None and not (any(" rows · " in ln and "stream-plan fence 1 graded" in ln for ln in lines)
                                      and test_no_branch_read(lines)):
                fails.append(f"green: the well-formed plan was not graded, or a branch was read or exempts: {out[-400:]}")
            if plant in shows and not shows[plant](lines):
                fails.append(f"{plant}: exit {rc} and not what it shows: {out[-400:]}")
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="rk-"))
    try:
        typed = build_fixture(tmp)
        reg = pathlib.Path(tmp, derive_kit_rel(), REGISTRY)
        before = reg.read_bytes()
        for drop in (("--writer", "hand"), ("--layer", "layer.memory"), ("--lifecycle", "append-only"),
                     ("--reader", "input:spec"), ("--purpose", "a planted kind")):
            argv = [a for i, a in enumerate(FIXTURE_NEW) if not (a == drop[0] or (i and FIXTURE_NEW[i - 1] == drop[0]))]
            rc = main(argv, root=tmp)
            if rc != 2 or reg.read_bytes() != before:
                fails.append(f"new without {drop[0]}: want exit 2 and nothing written, got {rc}")
        for bad in ("", "x" * (PURPOSE_BYTES + 1), "two\nlines"):
            argv = [bad if i and FIXTURE_NEW[i - 1] == "--purpose" else a for i, a in enumerate(FIXTURE_NEW)]
            rc = main(argv, root=tmp)
            if rc != 2 or reg.read_bytes() != before:
                fails.append(f"new with --purpose {bad[:12]!r}: want exit 2 and nothing written, got {rc}")
        rc = main(FIXTURE_NEW[:-2] + ["--reader", "task:goal"], root=tmp)
        if rc != 2 or reg.read_bytes() != before:
            fails.append(f"new with a reader no role reads: want exit 2 and nothing written, got {rc}")
        unfielded = [a for i, a in enumerate(FIXTURE_NEW) if not (a == "--field" or FIXTURE_NEW[i - 1] == "--field")]
        for why, argv in (("an unresolvable --validator", unfielded + ["--form", "fence", "--validator", "record_kinds:no_such_check"]),
                          ("a --field", FIXTURE_NEW + ["--form", "fence", "--validator", f"record_kinds:{check_stream_plan.__name__}"])):
            rc = main(argv, root=tmp)   # S7: each `fence` refusal exits 2 and writes nothing
            if rc != 2 or reg.read_bytes() != before:
                fails.append(f"new --form fence with {why}: want exit 2 and nothing written, got {rc}")
        tpl = pathlib.Path(tmp, derive_kit_rel(), TEMPLATE)
        tpl.write_bytes(tpl.read_bytes().replace(b"| Kind |", b"| Kinds |", 1))
        rc_w = main(["--write"], root=tmp)
        if rc_w or check_record_kinds(tmp, typed)[1]:
            fails.append("--write did not restore an edited region")
    finally:
        remove_tree(tmp)
    # TOOL-dUnclaimedCitation-2 S4, the column parity arm: both descriptions name every LATER_COLUMNS name, and
    # `claims` unbackticked in one text at a time is one red naming `claims` and that text
    readme = (KIT / "README.md").read_text(encoding="utf-8")
    got = check_column_docs(__doc__, readme)
    if got:
        fails.append(f"column docs: want no red, got {got}")
    for label, doc, text in (("record_kinds.py docstring", __doc__.replace("`claims`", "claims"), readme),
                             ("README.md", __doc__, readme.replace("`claims`", "claims"))):
        got = check_column_docs(doc, text)
        if not (len(got) == 1 and got[0].startswith(f"{label}: ") and "`claims`" in got[0]):
            fails.append(f"column docs without `claims` in the {label}: want one red naming it, got {got}")
    # TOOL-dIndexedDesign-10 S7: what a `member` admits, each term alone turning the answer, and its malformed shapes
    wide = {"name": "wide", "home": "notes/**/*.md", "member": {"lines": ["^a\\s*=", "^b"], "not": ["**/*.template.md"]}}
    log = {"name": "log", "home": "notes/*.md"}
    for path, kind, text, want_row in (("notes/x.md", None, "a =\nb", "wide"), ("x.md", None, "a =\nb", None),
                                       ("notes/x.template.md", None, "a =\nb", None), ("notes/x.md", None, "a =", None),
                                       ("notes/x.md", None, None, None), ("notes/x.md", "log", "a =\nb", "log")):
        got = (derive_record_kind(path, kind, [wide, log], text) or {}).get("name")
        if got != want_row:
            fails.append(f"member over {path} of kind {kind} holding {text!r}: want {want_row}, got {got}")
    for member in ("x", {"lines": []}, {"lines": ["("]}, {"lines": ["a"], "not": "b"}, {"lines": ["a"], "nor": []}):
        if len(check_member_cell(member, "row wide")) != 1 or check_member({**wide, "member": member}, "notes/x.md", "a =\nb"):
            fails.append(f"member {member!r}: want one red and no file admitted")
    for f in fails:
        print(f"{SAY}: selftest FAIL · {f}")
    print(f"{SAY}: selftest {'FAIL' if fails else 'PASS'} · {len(PLANTS)} plants, the green fixture, new, --write")
    return 1 if fails else 0


# ------------------------------------------------------------------------------------- the CLI
def read_root() -> pathlib.Path:
    """The repository the working directory sits in."""
    p = run_git(os.getcwd(), "rev-parse", "--show-toplevel")
    if p.returncode != 0:
        raise RecordKindsError("the working directory is in no git repository")
    return pathlib.Path(p.stdout.strip())


def main(argv: list[str], root=None) -> int:
    try:
        root = root or read_root()
        if argv[:1] == ["new"]:
            ap = argparse.ArgumentParser(prog="record_kinds.py new", description="declare one conforming record kind")
            ap.add_argument("name")
            ap.add_argument("--tag")
            ap.add_argument("--writer")
            ap.add_argument("--check")
            ap.add_argument("--field", action="append")
            ap.add_argument("--home")
            ap.add_argument("--layer")
            ap.add_argument("--lifecycle")
            ap.add_argument("--reader", action="append")
            ap.add_argument("--readers-none", dest="readers_none")
            ap.add_argument("--purpose")
            ap.add_argument("--form")
            ap.add_argument("--validator")
            try:
                a = ap.parse_args(argv[1:])
            except SystemExit as e:
                return int(e.code or 0)
            return add_record_kind(root, a)
        if argv[:1] == ["--purpose-review"]:
            ap = argparse.ArgumentParser(prog="record_kinds.py --purpose-review",
                                         description="review the purposes S4's populations and the kit descriptors lack")
            ap.add_argument("--from", dest="from_rel")
            ap.add_argument("--write", action="store_true")
            ap.add_argument("--ask")
            try:
                a = ap.parse_args(argv[1:])
            except SystemExit as e:
                return int(e.code or 0)
            if a.ask and not a.write:
                print(f"{SAY}: refused · --ask names the pending a write records: give --write")
                return 2
            return run_purpose_review(root, a.from_rel, a.write, a.ask)
        if argv == ["--print-purpose-pending"]:
            return print_purpose_pending(root)
        if argv == ["--check"]:
            lines, rc = check_record_kinds(root)
        elif argv == ["--write"]:
            return write_kind_region(root)
        elif len(argv) == 2 and argv[0] == "--template":
            text = render_template(read_record_kinds(root) or [], argv[1])
            if text is None:
                print(f"{SAY}: refused · {argv[1]!r} has no `fields` row, so no template")
                return 2
            sys.stdout.write(text)
            return 0
        elif argv == ["--seed-legacy"]:   # both slices, keyed by path, section and check (TOOL-dTotalRecall-52)
            from tree_lib import TYPED_RECORD_KINDS
            import record_causes   # the causes slice's one derivation
            pop = scan_legacy_records(root, read_record_kinds(root) or [], TYPED_RECORD_KINDS)
            for name, paths in pop.items():
                for p in paths:
                    print(f"{p}\t{name}\tkind-schema\t1")
            try:
                rows = record_causes.derive_population_rows(root)
            except ValueError as e:
                print(f"{SAY}: refused · {e}")
                return 2
            for p, s in rows:
                print(f"{p}\t{s}\tcauses\t1")
            return 0
        elif argv == ["--print-gap-keys"]:
            return print_gap_keys(root)
        elif argv[:1] == ["--fixture"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--plant")):
            lines, rc = run_fixture(argv[2] if len(argv) == 3 else None)
        elif argv == ["--selftest"]:
            return run_selftest()
        else:
            print(__doc__.split("\n\n")[1], file=sys.stderr)
            return 2
    except RecordKindsError as e:
        print(f"{SAY}: refused · {e}")
        return 2
    print("\n".join(lines))
    return rc


if __name__ == "__main__":
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    raise SystemExit(main(sys.argv[1:]))
