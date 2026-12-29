#!/usr/bin/env python3
"""loop_items.py — the `item` kind: its factory, its check over the composed items, and its plants
(TOOL-dDeclaredLoop-24).

    python loop_items.py check [--selftest]
    python loop_items.py new <name> --step <step> --actor <actor> --witness-by <text> --owner <build>
                         [--input <layer:what>]... [--allowance <text>] [--returns <record>]
    python loop_items.py matrix [--role <slot>] [--json]
    python loop_items.py --fixture --plant <case>

THE KIND. The kinds register's `kind.item` row names this module's `new` as its factory, `item-schema.toml`
beside this file as its row schema and the leg `loop item kind` as its gate. A repository adds an item, or
patches or excludes one of gov's, from its overlay, as it does any registered kind's row; every check here
reads the COMPOSITION of gov's `[[item]]` rows with the repository's at HEAD, never the overlay's text.
The composition is the playbook kit's `overlay_rows.py compose --kind item`, found through `resolve_kit_dir`
and run as a subprocess, so this kit imports no playbook module and takes no edge to that kit.

`check` composes the repository the kit sits in, then grades the definition holding the composed rows as
its `[[item]]` table: `check_program`, `check_witness_classes` and `check_item_declarations` of
`loop_lib.py`; the schema's `[[fixed-row]]` set joined with each step's exit and the floor item
`item.test.verdict`, both ways; the `[[record-version]]` rows against the memory-tree kit's record table, a kind
it does not type against that kit's record-kind registry (TOOL-dIndexedDesign-8 S13);
and each record input of a composed item joined to an item of its needs closure that returns that kind at
that version. The stage kind is composed after the item kind answers, through the same verb, and
`check_program` admits the items of each composed stage; a stage composition answering unarmed admits none
(TOOL-dDeclaredLoop-25). `check_item_roles`, the P28 matrix arm (TOOL-dBoundRoles-1 S7), refuses every
composed item, gov's or the repository's, whose `role:<slot>` actor an expansion row of the playbook kit's
`layers.toml` registers, whose role's `layer` is no core row, or whose role acts as `cycle`; the first two
let by an item whose program, its tag's second segment, a row registering the role lists under `programs`
(DEPL-dShippedRelease-23 S5); it prints
`loop: item roles · <n> role item(s) graded`, or `unarmed` with no register or no role item. The schema
opens a gov item's `actor` on the direction `changes`, so an actor patch passes the row checks, and
`check_actor_patches`, the actor-patch seat, judges each classified operation on `actor`: a value other
than a repository role `role:adopter.<name>` is refused, since an actor patch names a repository role
(TOOL-dBoundRoles-84), and one naming it is the roles kit's to judge, `check_roles.py --check-actor-patch`
run as a subprocess with the composed row and gov's actor before the patch, each refusal it prints one
here (TOOL-dBoundRoles-20 S6). Last, `upstream.py`'s `check_upstream_rows` holds each composed row's `upstream`
field (TOOL-dDeclaredLoop-29). It prints `loop: items composed · <n> row(s) · <m> repository`, one `loop: patch <row> on
<tag> · <field> <op> · <class>` line per classified patch operation, one `loop: record-version <kind> · <n>
· <hash>` line per version row, `loop: record inputs · <n> joined`, `loop: upstream edges · <n> record · <m>
measured`, and each refusal as `loop: refused · ...`. Exit 0 green, 1 a refusal, the composition's included, 2 unarmed: the playbook kit unresolved, the
kind unregistered, its schema absent, or HEAD holding no definition. `check --selftest` runs `check` over
the tree, then every plant through `loop_lib.run_selftest_cases`.

`new` appends one gov `[[item]]` row to the definition beside this file, its routes sending `done` to the
step's exit item, and grades the file as written with the definition's own checks, since the composition
reads HEAD and the row is not committed; a refusal restores the file's bytes and exits 1. A name that is
not one tag segment, the name `adopter`, a tag the definition declares, a step that is no gov step, a flag
owed by the actor's kind and absent, and one a `role:` actor takes from its role each exit 2 before any
write. The register's factory verb runs it: `python <prefix>/playbook/core.py new item <name> ...`.

`--fixture --plant <case>` builds a scratch repository under the host temp directory holding a copy of
the kits the check reaches from this working tree, loop, playbook, memory-tree, policy and roles, at
their places under the tool root, committed, so a plant reads this tree's code and not HEAD's; it writes
the plant, commits it, runs `check` there as a subprocess and relays its output and its exit, 1 where a
step the plant owes beside `check` does not answer as owed. The cases are `PLANTS`. A `JOIN_PLANTS` case
runs `check` once more with the overlay removed and committed, and owes the difference of the two joined
counts, 1, never the count itself, which gov's own rows move (TOOL-dMendedMail-5). A `declaration-` plant
(TOOL-dBoundRoles-91) runs `loop_lib.py declaration` there in place of `check`, one `loop: fixture · declaration`
line per run, and exits 0 where every run answers as owed, whatever the scratch's `check` would answer;
`declaration-join` resolves every composed row instead, and counts the rows resolved beside the rows composed.

`matrix` prints who acts in which item (TOOL-dFurnishedOrders-9): `derive_role_matrix` over the composed items
and the role catalogue composed in the repository the kit sits in, as a table, one row per role and per other
actor kind and one column per step, then one `loop: undeclared` line per item whose role the catalogue does not
hold; with `--json`, that matrix beside `items`, the `inputs` and `returns` of each item a role acts in. With
`--role <slot>` it prints that role's row alone, each item with its inputs and its return. It is computed at each
call and written nowhere. Exit 0; 1 where the definition or a composition refuses; 2 where no role catalogue
reads, one `loop: matrix unarmed` line, or where `<slot>` names no role of it.

`read_composed_items` is the composition's rows as `position.py` and `upstream.py` read them: gov's own
rows where the composition is unarmed, ValueError where it refuses; given a revision, it reads the
composition at that pin through `composition.py`'s `read_composition_at`, as `position.py` does.

`read_item_members` and `write_item_plant` are the step gate's `item` class: every gov item tag of the
definition under a tree, and the first `[[item]]` table taken out of a clone's definition, staged.

WHAT THIS DOES NOT CHECK: that a `fields` hash re-pinned with no `version` bump was meant, since the rule
reads no base; that a record input's text before its kind names a layer the record lives in; a role item's
`returns`, which its role states and the record join does not read; that the records of an untyped kind match
the registry row its pin hashes; and an untyped kind no `[[record-version]]` row pins, which reads 1.
"""
import hashlib
import json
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
from loop_lib import (ACTOR_KINDS, DEFINITION, SEG, STEP_TAGS, LoopError, check_item_declarations, check_loop,  # noqa: E402
                      check_program, check_witness_classes, read_definition, read_item_rows, read_layer_tags,
                      read_memory_tree, read_role_defaults, resolve_item_declaration, resolve_kit_dir,
                      run_selftest_cases)

SAY = "loop"
KIND = "item"
SCHEMA = "item-schema.toml"
FLOOR_ITEM = "item.test.verdict"
ADOPTER = "adopter"
#: A repository role's actor, `role:adopter.<name>`, the one value an actor patch may name (TOOL-dBoundRoles-84).
REPO_ROLE = "role:%s." % ADOPTER
#: A record kind as an input's text after its layer tag, or as a `returns`: its name, and its version or none.
RECORD_REF = re.compile(r"record-kind\.(%s)(?:@([1-9][0-9]*))?" % SEG.pattern)
#: The key order a factory row and a fixture row are written in, the definition's own.
ROW_KEYS = ("tag", "step", "actor", "needs", "inputs", "allowance", "returns", "outcomes", "witness", "owner",
            "routes")
#: The kits a plant's scratch repository copies, each `(home, the file that finds it)`; roles is optional.
SCRATCH_KITS = (("loop", "loop_lib.py"), ("playbook", "overlay_rows.py"), ("memory-tree", "build_records.py"),
                ("policy", "policy.py"), ("roles", "roles_lib.py"))
OVERLAY = ".governance/instructions.toml"
POLICY_FILE = ".governance/policy.toml"
FACTORY_ARGV = ("new", "item", "demo", "--step", "step.test", "--actor", "command:demo", "--input",
                "layer.flow:the demo input", "--allowance", "the demo record", "--returns", "record-kind.demo",
                "--witness-by", "the demo record", "--owner", "dDeclaredLoop")
PLANTS = {
    "factory": "core.py new item demo appends item.test.demo, check reads it, and the same new again exits 2",
    "repo-cycle": "two repository items of the test step, each needing the other",
    "repo-unresolved-need": "a repository item needing an item no row declares",
    "repo-input-unproduced": "a repository item reading record-kind.acceptance@1 with no needed item returning it",
    "repo-input-produced": "the same item needing item.build.acceptance",
    "repo-input-produced-gov-row": "that item, beside a gov item reading the same input from the same producer",
    "version-unbumped": "the acceptance kind's required fields changed in the record table at version 1",
    "version-bumped": "the same change, the version 2 and the hash re-pinned",
    "version-stale-input": "that bump, beside the produced item's input still at @1",
    "untyped-version": "the row of the untyped registered kind feature-design at a stale hash",
    "untyped-unregistered": "a row for record-kind.no-such-kind, in neither the record table nor the registry",
    "patch-witness": "an amends of item.test.select's witness",
    "patch-outcomes": "an amends adding an outcome to item.test.select",
    "patch-actor-repo": "an amends of item.test.select's actor to the repository role role:adopter.triager, "
                        "which the overlay does not hold, so the roles kit's actor-patch check refuses it",
    "patch-actor-gov": "an amends of item.test.select's actor to the gov role role:gov-builder",
    "patch-allowance": "an amends of item.test.select's allowance",
    "supersede-floor": "a supersedes of the floor item item.test.verdict",
    "supersede-exit": "a supersedes of the exit item item.build.exit",
    "exclude-needed": "item.test.select excluded, which item.test.verdict needs",
    "exclude-breakpoint": "item.test.flakes excluded, which no item needs and review.breakpoints names",
    "patch-remove-need": "an amends removing item.test.select's need of item.test.merge",
    "patch-add-need": "an amends adding a need of item.build.exit to item.test.merge",
    "patch-routes": "an amends writing item.test.select's routes whole",
    "amended-cycle": "an amends adding item.test.verdict to item.test.merge's needs, the overlay text holding no cycle",
    "exit-unfixed": "the schema holding no [[fixed-row]] for item.build.exit",
    "schema-absent": "the schema file removed",
    "definition-uncommitted": "the definition's removal committed and the definition staged again, as a first install leaves it",
    "role-layer": "gov items acting as role:gov-deployer and role:gov-prompt-writer, and the repository item "
                  "item.build.adopter.ship acting as role:gov-deployer",
    "role-core": "the same three items, each acting as role:gov-builder",
    "role-program": "the gov item item.kits.fixture, at no step, acting as role:gov-deployer, whose registering row "
                    "lists the program kits",
    "role-program-core": "the same role on the gov item item.build.fixture, a core step's",
    "role-program-other": "item.kits.fixture acting as role:gov-maintainer, a role no row listing kits registers",
    "ghost-actor": "the repository item item.build.adopter.ghost acting as role:gov-ghost, which the role catalogue "
                   "does not hold, so the matrix lists it undeclared and its declaration line reads pending",
    "declaration-repo": "the declaration of the repository item item.build.adopter.ship, acting as role:gov-builder",
    "declaration-inputs": "the declaration of item.test.select under an amends adding one input",
    "declaration-actor": "the declaration of item.build.unit-pass, its actor patched to role:adopter.triager beside "
                         "that role's row, then of an item acting as role:adopter.gov-builder, which is refused",
    "declaration-join": "those overlays at once, a declaration resolved for every composed item",
    "declaration-refused": "the declaration of an item while item.test.select, which item.test.verdict needs, is excluded",
    "declaration-role-refused": "the declaration of gov's item.test.select, a repository role tagged at a gov role's slot",
    "declaration-root": "the declaration of a repository item from the loop kit's directory, with --root and without, "
                        "and with --root in no git work tree",
    "declaration-unarmed": "the declaration of gov's item.test.select and of a repository item, the schema removed",
}
#: Each selftest case: the case, its owed exit, and the opening and needle of the line it owes.
CASES = (("check", 0, "loop: items composed", "row(s)"),
         ("factory", 0, "loop: fixture · new again", "item.test.demo"),
         ("repo-cycle", 1, "loop: refused", "cycle"),
         ("repo-unresolved-need", 1, "loop: refused", "item.test.adopter.nosuch"),
         ("repo-input-unproduced", 1, "loop: refused", "layer.memory:record-kind.acceptance@1"),
         ("repo-input-produced", 0, "loop: fixture · join", "· 1 planted"),
         ("repo-input-produced-gov-row", 0, "loop: fixture · join", "· 1 planted"),
         ("version-unbumped", 1, "loop: refused", "record-kind.acceptance"),
         ("version-bumped", 0, "loop: record-version record-kind.acceptance", "· 2 ·"),
         ("version-stale-input", 1, "loop: refused", "layer.memory:record-kind.acceptance@1"),
         ("untyped-version", 1, "loop: refused", "record-kind.feature-design"),
         ("untyped-unregistered", 1, "loop: refused", "record-kind.no-such-kind"),
         ("patch-witness", 1, "loop: refused", "principle=principle.p2"),
         ("patch-outcomes", 1, "loop: refused", "principle=principle.p24"),
         ("patch-actor-repo", 1, "loop: refused", "the composition holds no role for role:adopter.triager"),
         ("patch-actor-gov", 1, "loop: refused", "names a repository role"),
         ("patch-allowance", 1, "loop: refused", "field allowance · fixed by its undeclared class"),
         ("supersede-floor", 1, "loop: refused", "the fixed row item.test.verdict"),
         ("supersede-exit", 1, "loop: refused", "the fixed row item.build.exit"),
         ("exclude-needed", 1, "loop: refused", "item.test.verdict still holds"),
         ("exclude-breakpoint", 1, "loop: refused", "review.breakpoints"),
         ("patch-remove-need", 0, "loop: patch", "needs remove · widens"),
         ("patch-add-need", 0, "loop: patch", "needs add · narrows"),
         ("patch-routes", 0, "loop: patch", "routes add · widens"),
         ("amended-cycle", 1, "loop: refused", "cycle"),
         ("exit-unfixed", 1, "loop: refused", "item.build.exit"),
         ("schema-absent", 2, "loop: fixture · compose", "unarmed"),
         ("definition-uncommitted", 2, "loop: fixture · render after the commit", "gov:item"),
         ("role-layer", 1, "loop: refused", "layer.distribution"),
         ("role-core", 0, "loop: item roles", "role item(s) graded"),
         ("role-program", 0, "loop: item roles", "role item(s) graded"),
         ("role-program-core", 1, "loop: refused", "item.build.fixture names role.gov-deployer, whose layer "
                                                   "layer.distribution"),
         ("role-program-other", 1, "loop: refused", "item.kits.fixture names role.gov-maintainer, which "
                                                    "layer.observability"),
         ("ghost-actor", 0, "loop: fixture · matrix", "item.build.adopter.ghost · role:gov-ghost"),
         ("declaration-repo", 0, "loop: fixture · declaration · exit 0",
          "item.build.adopter.ship · role:gov-builder · allowance product from role:gov-builder · outcomes done"),
         ("declaration-inputs", 0, "loop: fixture · declaration · exit 0", "layer.flow:the fixture's added input"),
         ("declaration-actor", 0, "loop: fixture · declaration · exit 1", "role.gov-builder holds"),
         ("declaration-join", 0, "loop: fixture · declaration · exit 0", "declaration(s) resolved"),
         ("declaration-refused", 0, "loop: fixture · declaration · exit 1", "the item composition does not read"),
         ("declaration-role-refused", 0, "loop: fixture · declaration · exit 1", "the role composition does not read"),
         ("declaration-root", 0, "loop: fixture · declaration · exit 1", "sits in no git work tree"),
         ("declaration-unarmed", 0, "loop: fixture · declaration · exit 1", "no [[item]] row declares"))
#: The cases owing what their one repository row adds to `check`'s joined count, read with the row and without it,
#: so no gov row that joins moves their verdict (TOOL-dMendedMail-5).
JOIN_PLANTS = ("repo-input-produced", "repo-input-produced-gov-row")
#: The render probe a plant runs in its scratch: the item rows `read_kind_rows` composes, or the `gov:item`
#: lines of `render_delta_report`, argv[1] the scratch's playbook kit.
RENDER_PROBE = """import pathlib, sys
sys.path.insert(0, sys.argv[1])
import render_playbook as rp
if sys.argv[2] == "rows":
    print(len([k for k, *_rest in rp.read_kind_rows(pathlib.Path.cwd(), set(), []) if k == "item"]))
else:
    try:
        lines = rp.render_delta_report(pathlib.Path.cwd())
    except rp.Refusal as exc:
        print("refused: %s" % exc)
        sys.exit(1)
    print(sum(1 for ln in lines if "[gov:item " in ln))
"""
#: What the `declaration-` plants of TOOL-dBoundRoles-91 write: the repository item, the item whose actor the
#: composed catalogue holds under gov's tag, the input an amends adds, and the repository role an actor patch names.
SHIP_ITEM, CLASH_ITEM = "item.build.%s.ship" % ADOPTER, "item.build.%s.clash" % ADOPTER
#: The `ghost-actor` plant's item and the actor no role catalogue holds (TOOL-dFurnishedOrders-9).
GHOST_ITEM, GHOST_ACTOR = "item.build.%s.ghost" % ADOPTER, "role:gov-ghost"
ADDED_INPUT = "layer.flow:the fixture's added input"
TRIAGER = {"tag": "role.%s.triager" % ADOPTER, "name": "triager", "description": "Triages a request.",
           "tools": ["Read"], "model": "inherit", "workflow": "triage", "layer": "layer.roles", "acts-as": "item",
           "shapes": ["single"], "reads": ["field.input.spec"], "writes": ["none"], "verifies": ["none"],
           "subject-reads": ["none"], "rules": ["verify"], "mandatory": "no", "output": "a triage line in its return", "agent": "true", "effort": "medium",
           "budget": "4000", "return": "outcome:done|returned, why:text?",
           "never": ["edits a file \u2014 unenforced \u2014 the role writes nothing"]}
#: The join probe `declaration-join` runs in its scratch, argv[1] the scratch's loop kit: the tag of each composed
#: row `derive_composed_declaration`, the verb's own resolution, gives a non-empty outcome set.
DECLARATION_PROBE = """import pathlib, sys
sys.path.insert(0, sys.argv[1])
import loop_lib
from loop_items import read_composed_items
kit, root = pathlib.Path(sys.argv[1]), pathlib.Path.cwd()
data, where = loop_lib.read_definition(kit)
members = loop_lib.check_loop(data, where)["dispositions"]
roles, _why = loop_lib.read_role_defaults(kit, root)
for row in read_composed_items(root):
    got = loop_lib.derive_composed_declaration(row, roles, members, where)
    if got["outcomes"]:
        print(got["tag"])
"""


def derive_definition_rel():
    """The definition's path in the tree this kit sits in, tree-relative: the same at every clone of it."""
    root = next((d for d in (KIT, *KIT.parents) if (d / ".git").exists()), KIT.parent)
    return (KIT.relative_to(root) / DEFINITION).as_posix()


def derive_record_hash(row):
    """The first eight hex of the SHA-256 of one record table row's `required` and `closed`, canonical JSON."""
    body = {"required": row.get("required", ()), "closed": row.get("closed", ())}
    return hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
                          .encode("utf-8")).hexdigest()[:8]


def derive_record_ref(text):
    """`(record-kind.<name>, version or None)` where `text` names a record kind whole, else None."""
    m = RECORD_REF.fullmatch(text.strip()) if isinstance(text, str) else None
    return ("record-kind.%s" % m.group(1), int(m.group(2)) if m.group(2) else None) if m else None


def render_toml_value(value):
    """`value` as TOML: an inline table, an array, or a JSON-spelled string, number or boolean."""
    if isinstance(value, dict):
        return "{ %s }" % ", ".join("%s = %s" % (k if re.fullmatch(r"[A-Za-z0-9_-]+", k) else json.dumps(k),
                                                 render_toml_value(v)) for k, v in value.items())
    if isinstance(value, list):
        return "[%s]" % ", ".join(render_toml_value(v) for v in value)
    return json.dumps(value, ensure_ascii=False)


def render_item_row(row):
    """One `[[item]]` table, its keys in `ROW_KEYS` order first, then any other."""
    keys = [k for k in ROW_KEYS if k in row] + [k for k in row if k not in ROW_KEYS]
    return "[[item]]\n" + "".join("%s = %s\n" % (k, render_toml_value(row[k])) for k in keys)


# ------------------------------------------------------------------------------------------ the check
def read_composition(root, kind=KIND, rows=None):
    """`(exit, payload, lines)` of the playbook kit's `overlay_rows.py compose --kind <kind>` over `root`,
    `kind` the item kind where none is given, `rows`, where given, the activated rows handed on standard
    input through `--rows -` (TOOL-dDeclaredLoop-27), run
    with the memory-tree kit's git leaks unset, so an inherited `GIT_DIR` never retargets the read: exit 0
    with the JSON payload, 1 with the refusal's lines, 2 with the unarmed lines."""
    try:
        script = resolve_kit_dir("playbook", "overlay_rows.py", KIT) / "overlay_rows.py"
    except LookupError as e:
        return 2, None, [str(e)]
    try:
        from loop_witness import read_clean_env
        env = read_clean_env(PYTHONIOENCODING="utf-8")
    except (LookupError, ImportError) as e:
        return 2, None, [str(e)]
    try:
        tail = [] if rows is None else ["--rows", "-"]
        p = subprocess.run([sys.executable, str(script), "compose", "--kind", kind, *tail], cwd=str(root),
                           input=None if rows is None else json.dumps(rows), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=300, env=env)
    except subprocess.TimeoutExpired:
        return 2, None, ["%s compose did not return within 300 s" % script.as_posix()]
    lines = [ln for ln in (p.stdout + p.stderr).splitlines() if ln.strip()]
    if p.returncode == 0:
        try:
            return 0, json.loads(p.stdout), []
        except ValueError as e:
            return 1, None, ["the composition printed no JSON: %s" % e]
    return (p.returncode if p.returncode in (1, 2) else 1), None, lines or ["compose exited %d" % p.returncode]


def read_composed_items(root, rev=None, rows=None):
    """The composed `[[item]]` rows of `root` (TOOL-dDeclaredLoop-29 S4): the composition's rows where
    `read_composition` answers 0, gov's own rows of the definition beside this file where it answers 2,
    unarmed; ValueError `the item composition does not read: <first line>` where it answers 1, and
    LoopError where gov's definition does not read. With `rev`, the triple is `composition.py`'s
    `read_composition_at(root, rev)`, the composition at that pin (TOOL-dDeclaredLoop-26). `rows`, the
    item rows a build's scenarios activate, join the composition (TOOL-dDeclaredLoop-27)."""
    data, where = read_definition(KIT)
    if rev is None:
        rc, payload, lines = read_composition(root, rows=rows)
    else:
        from composition import read_composition_at   # it imports this module, so here and not at the top
        rc, payload, lines = read_composition_at(root, rev, rows=rows)
    if rc == 1:
        raise ValueError("the item composition does not read: %s" % (lines[0] if lines else "exit 1"))
    return payload["rows"] if rc == 0 else read_item_rows(data, where)


def check_record_versions(data, rows):
    """`(lines, refusals, versions)`: one `loop: record-version` line per `[[record-version]]` row of `data`,
    a refusal per row naming no kind of either table, given twice, with no integer version from 1, or whose
    `fields` differs from its kind's hash while its version stays, and one per typed kind an item of `rows`
    returns or reads that no row pins; `versions` `{kind: version}`. The hash is over the kind's row of the
    memory-tree kit's record table, or, for a kind untyped there, over its registry row's schema fields and an
    empty `closed` (TOOL-dIndexedDesign-8 S13)."""
    home = read_memory_tree("build_records.py")
    from build_records import KINDS
    from record_kinds import RecordKindsError, read_record_kinds
    try:
        untyped = {r.get("name"): {"required": (r.get("schema") or {}).get("fields", [])}
                   for r in read_record_kinds(home, ".") or [] if r.get("name") and r["name"] not in KINDS}
    except RecordKindsError as e:
        return [], ["the record-kind registry does not read, so no record-version row is graded: %s" % e], {}
    table = data.get("record-version", [])
    if not isinstance(table, list) or not all(isinstance(r, dict) for r in table):
        return [], ["'record-version' is not an array of tables"], {}
    lines, refusals, versions = [], [], {}
    for n, row in enumerate(table, 1):
        kind, version, pinned = row.get("kind"), row.get("version"), row.get("fields")
        name = kind[len("record-kind."):] if isinstance(kind, str) and kind.startswith("record-kind.") else None
        if name not in KINDS and name not in untyped:
            refusals.append("record-version row %d (%s) names no record kind, neither a key of the record table, %s, "
                            "nor a row of the record-kind registry" % (n, kind, " ".join(sorted(KINDS))))
            continue
        if kind in versions:
            refusals.append("record-version row %d (%s) pins a kind an earlier row pins" % (n, kind))
            continue
        if not isinstance(version, int) or isinstance(version, bool) or version < 1:
            refusals.append("record-version %s version %r is no integer from 1" % (kind, version))
            continue
        now = derive_record_hash(KINDS[name] if name in KINDS else untyped[name])
        versions[kind] = version
        lines.append("%s: record-version %s · %d · %s" % (SAY, kind, version, now))
        if pinned != now:
            refusals.append("record-version %s fields %s is not %s, the hash of its row in the record table or the registry, "
                            "while its version stays %d: its meaning changed with no bump · remedy: bump the version and "
                            "re-pin fields" % (kind, pinned, now, version))
    for row in rows:
        refs = [("returns", row.get("returns"))] + [("input", t.partition(":")[2]) for t in row.get("inputs") or []
                                                     if isinstance(t, str)]
        for field, text in refs:
            ref = derive_record_ref(text)
            if ref and ref[0][len("record-kind."):] in KINDS and ref[0] not in versions:
                refusals.append("the item %s %s names %s, a typed record kind no [[record-version]] row pins" % (
                    row.get("tag"), field, ref[0]))
    return lines, refusals, versions


def check_item_roles(items, roles, layers):
    """The refusals of the P28 matrix arm (TOOL-dBoundRoles-1 S7): every item of the composition `items`
    whose actor is `role:<slot>`, gov's rows and the repository's alike, is refused where an expansion row
    of `layers`, the register's `[[layer]]` rows, holds the slot in its `roles`; where the catalogue
    `roles` holds the slot at a `layer` that is no core row; and where it holds the slot acting as
    `cycle`. An item whose program, the second segment of its tag, a row registering the slot lists under
    `programs` meets neither of the first two (DEPL-dShippedRelease-23 S5): the role acts on its own expansion's
    items, and a core item, or a repository's under a core step, still refuses it. A slot neither the register
    nor the catalogue knows is no refusal: the declaration check
    prints it `pending`. `roles` None, the roles kit unresolved, grades the register half alone."""
    kinds = {r.get("tag"): r.get("kind") for r in layers}
    registered, programs = {}, {}
    for r in layers:
        if r.get("kind") == "expansion" and isinstance(r.get("roles"), list):
            for slot in r["roles"]:
                registered.setdefault(slot, []).append(r.get("tag"))
                programs.setdefault(slot, set()).update(r["programs"] if isinstance(r.get("programs"), list) else ())
    refusals = []
    for row in items:
        actor = row.get("actor")
        if not (isinstance(actor, str) and actor.startswith("role:")):
            continue
        slot, tag = actor[len("role:"):], row.get("tag")
        admitted = str(tag).partition(".")[2].partition(".")[0] in programs.get(slot, ())
        if slot in registered and not admitted:
            refusals.append("item %s names role.%s, which %s %s as an expansion role"
                            % (tag, slot, " and ".join(registered[slot]),
                               "registers" if len(registered[slot]) == 1 else "register"))
        keys = (roles or {}).get(slot, {}).get("keys", {})
        layer = keys.get("layer")
        if slot in (roles or {}) and kinds.get(layer) != "core" and not admitted:
            refusals.append("item %s names role.%s, whose layer %s is not core" % (tag, slot, layer or "(none)"))
        if keys.get("acts-as") == "cycle":
            refusals.append("item %s names role.%s, a cycle role, which acts in no item" % (tag, slot))
    return refusals


def derive_role_matrix(items, roles):
    """`{"steps", "roles", "kinds", "undeclared"}`, who acts in which item (TOOL-dFurnishedOrders-9 S1), of the
    composed `[[item]]` rows `items` and the role catalogue `roles`, `read_role_defaults`': `steps` the step
    segment of each tag, in the order the rows open them; `roles` each slot's `{step: [item tags]}`, empty for
    a role acting in no item; `kinds` the same per other actor kind; `undeclared` one `{"item", "actor"}` per
    item whose actor names no slot of the catalogue, or no actor kind. Each item lands in exactly one place. An
    actor `role:adopter.<name>` is the slot `<name>`, as `loop_lib.derive_composed_declaration` reads it, and is
    undeclared where that slot is another tag's."""
    held, kinds = {slot: {} for slot in roles}, {k: {} for k in ACTOR_KINDS if k != "role"}
    steps, undeclared = [], []
    for row in items:
        tag, actor = row["tag"], str(row.get("actor"))
        step, (kind, _, name) = tag.split(".")[1], actor.partition(":")
        if step not in steps:
            steps.append(step)
        cells = kinds.get(kind)
        if kind == "role":
            slot = derive_actor_slot(actor)
            if slot in roles and (slot == name or roles[slot].get("tag") == "role." + name):
                cells = held[slot]
        if cells is None:
            undeclared.append({"item": tag, "actor": actor})
        else:
            cells.setdefault(step, []).append(tag)
    return {"steps": steps, "roles": held, "kinds": kinds, "undeclared": undeclared}


def derive_actor_slot(actor):
    """The catalogue slot a `role:` actor names, a repository role's `adopter.` taken off."""
    return actor[len(REPO_ROLE if actor.startswith(REPO_ROLE) else "role:"):]


def run_matrix(argv):
    """The `matrix` verb: -> its exit."""
    import argparse
    ap = argparse.ArgumentParser(prog="loop_items.py matrix")
    ap.add_argument("--role")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    root = next((d for d in (KIT, *KIT.parents) if (d / ".git").exists()), KIT)
    try:
        roles, why = read_role_defaults(KIT, root)
        rows = read_composed_items(root)
    except (LoopError, ValueError) as e:
        print("%s: refused · %s" % (SAY, e))
        return 1
    if roles is None:
        print("%s: matrix unarmed · %s" % (SAY, why))
        return 2
    matrix = derive_role_matrix(rows, roles)
    if a.role is not None:
        if a.role not in roles:
            print("%s: refused · matrix --role %s · no role of the catalogue: %s" % (SAY, a.role, " ".join(sorted(roles))))
            return 2
        matrix = {"steps": matrix["steps"], "roles": {a.role: matrix["roles"][a.role]}}
    acting = {t for cells in matrix["roles"].values() for tags in cells.values() for t in tags}
    items = {}
    for row in rows:
        if row["tag"] in acting:
            got = resolve_item_declaration(dict(row, actor="role:" + derive_actor_slot(row["actor"])), roles)
            items[row["tag"]] = {"inputs": got["inputs"], "returns": got["returns"]}
    if a.json:
        print(json.dumps(dict(matrix, items=items), ensure_ascii=False))
        return 0
    if a.role is not None:
        for tag, item in items.items():
            print("- %s\n  - inputs: %s\n  - return: %s" % (tag, ", ".join(item["inputs"] or ()), item["returns"]))
        if not items:
            print("%s: matrix · role %s acts in no item" % (SAY, a.role))
        return 0
    print("| actor | %s |" % " | ".join(matrix["steps"]))
    print("|---%s|" % ("|---" * len(matrix["steps"])))
    for actor, cells in (*(("role:" + s, c) for s, c in matrix["roles"].items()), *matrix["kinds"].items()):
        print("| %s | %s |" % (actor, " | ".join(
            ", ".join(t.split(".", 2)[2] for t in cells.get(step, ())) or "-" for step in matrix["steps"])))
    for row in matrix["undeclared"]:
        print("%s: undeclared · %s · %s" % (SAY, row["item"], row["actor"]))
    return 0


def run_actor_patch_check(item, original, root):
    """The roles kit's actor-patch check over one composed item row (TOOL-dBoundRoles-20 S6, its section 8
    F3 and F7): `check_roles.py --check-actor-patch <file>`, found through `resolve_kit_dir` and run as a
    subprocess, never an import, `<file>` a scratch JSON file holding `{"item": item, "original": original}`,
    gov's actor before the patch, removed after the run. -> its refusal lines, `[]` where it exits 0; one line
    naming the cause where the roles kit does not resolve or the check does not answer."""
    try:
        script = resolve_kit_dir("roles", "check_roles.py", KIT) / "check_roles.py"
    except LookupError as e:
        return ["no roles kit answers the actor-patch check: %s" % e]
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".json", prefix="actor-", delete=False) as fh:
        json.dump({"item": item, "original": original}, fh, ensure_ascii=False)
    try:
        from loop_witness import read_clean_env   # read inside the function, as `read_composition` reads it
        p = subprocess.run([sys.executable, "-B", str(script), "--root", str(root or KIT), "--check-actor-patch",
                            fh.name], capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=300, env=read_clean_env(PYTHONIOENCODING="utf-8"))
    except subprocess.TimeoutExpired:
        return ["check_roles.py --check-actor-patch did not return within 300 s"]
    finally:
        pathlib.Path(fh.name).unlink(missing_ok=True)
    if p.returncode == 0:
        return []
    return [ln for ln in (p.stdout + p.stderr).splitlines() if ln.strip()] or [
        "check_roles.py --check-actor-patch exited %d" % p.returncode]


def check_actor_patches(operations, rows=(), root=None):
    """The actor-patch seat (TOOL-dBoundRoles-84): one refusal per classified operation of the composition's
    `operations` on the field `actor`, an `amends` and a `supersedes` alike, whose value is not `REPO_ROLE`'s
    `role:adopter.<name>`, since an actor patch names a repository role. A value naming one is judged by the
    roles kit's actor-patch check, `run_actor_patch_check` over the composed row of `rows` the operation
    patched and gov's actor before it, run in the repository at `root` (TOOL-dBoundRoles-20 S6): each of its
    refusal lines is one refusal. Each names the item, the value and the overlay row."""
    out, held = [], {r.get("tag"): r for r in rows or ()}
    for op in operations or ():
        if op.get("field") != "actor":
            continue
        where = "item %s · actor patched to %r by %s" % (op.get("tag"), op.get("value"), op.get("row"))
        if isinstance(op.get("value"), str) and op["value"].startswith(REPO_ROLE):
            item = held.get(op.get("tag")) or {"tag": op.get("tag"), "actor": op["value"]}
            out += ["%s · %s" % (where, line) for line in run_actor_patch_check(item, op.get("gov"), root)]
        else:
            out.append(where + " · an actor patch names a repository role, %s<name>" % REPO_ROLE)
    return out


def read_layer_rows(kit_dir):
    """The `[[layer]]` rows of the playbook kit's `layers.toml`, with their `kind`, `roles` and `programs`, from the
    file `read_layer_tags` resolves: LookupError where it does not resolve, LoopError where it does not read."""
    path = resolve_kit_dir("playbook", "layers.toml", kit_dir) / "layers.toml"
    try:
        with open(path, "rb") as fh:
            rows = tomllib.load(fh).get("layer", [])
    except OSError as e:
        raise LoopError(path.as_posix(), "cannot be read: %s" % e.strerror)
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as e:
        raise LoopError(path.as_posix(), "not valid TOML: %s" % e)
    return [r for r in rows if isinstance(r, dict)] if isinstance(rows, list) else []


def check_item_composition(data, where, rows, fixed, layers, roles, versions, stages=(), layer_rows=None,
                           operations=None, root=None):
    """`(lines, refusals)` of the composed `rows` held as `data`'s `[[item]]` table: `check_program`, which
    admits the items of the composed repository `stages`, `check_witness_classes` and
    `check_item_declarations`; `fixed`, the schema's `[[fixed-row]]` tags, joined
    both ways with each step's exit and the floor item; then each record input joined to an item of its
    needs closure returning that kind at that version, `versions` the pinned ones and 1 for any other.
    With `layer_rows`, the register's rows, `check_item_roles` grades every row's role actor
    (TOOL-dBoundRoles-1 S7). `operations`, the composition's classified patch operations, adds the
    actor-patch seat's refusals, `check_actor_patches` (TOOL-dBoundRoles-84), the roles kit's check run in
    the repository at `root` for each patch naming a repository role (TOOL-dBoundRoles-20)."""
    held = dict(data, item=rows)
    refusals = []
    try:
        check_program(held, where, layers, stages)
        check_witness_classes(held, where)
    except LoopError as e:
        refusals.append(str(e))
    refusals += check_item_declarations(rows, roles[0], roles[1])[1]
    if layer_rows is not None:
        refusals += check_item_roles(rows, roles[0], layer_rows)
    schema = (pathlib.Path(derive_definition_rel()).parent / SCHEMA).as_posix()
    declared = {r.get("tag"): r for r in rows}
    for step in data.get("step", []):
        if step.get("exit") not in fixed:
            refusals.append("the step %s exit %s holds no [[fixed-row]] in %s" % (step.get("tag"), step.get("exit"),
                                                                                 schema))
    if FLOOR_ITEM not in fixed:
        refusals.append("the floor item %s holds no [[fixed-row]] in %s" % (FLOOR_ITEM, schema))
    refusals += ["the [[fixed-row]] %s of %s names no declared item" % (t, schema) for t in sorted(fixed)
                 if t not in declared]

    def derive_version(ref):
        return ref[1] or versions.get(ref[0], 1)

    joined = 0
    for row in rows:
        for text in row.get("inputs") or []:
            ref = derive_record_ref(text.partition(":")[2]) if isinstance(text, str) else None
            if ref is None:
                continue
            want, seen, todo = derive_version(ref), set(), [row.get("tag")]
            while todo:
                for entry in (declared.get(todo.pop()) or {}).get("needs") or []:
                    for t in entry if isinstance(entry, list) else [entry]:
                        if t not in seen:
                            seen.add(t)
                            todo.append(t)
            made = [t for t in sorted(seen) if (got := derive_record_ref((declared.get(t) or {}).get("returns")))
                    and got[0] == ref[0] and derive_version(got) == want]
            if made:
                joined += 1
            else:
                refusals.append("the item %s input %r reads %s@%d, which no item in its needs closure returns at "
                                "that version" % (row.get("tag"), text, ref[0], want))
    refusals += check_actor_patches(operations, rows, root)
    return ["%s: record inputs · %d joined" % (SAY, joined)], refusals


def run_check():
    """The `check` verb over the tree this kit sits in: -> its exit."""
    root = next((d for d in (KIT, *KIT.parents) if (d / ".git").exists()), KIT)
    try:
        data, where = read_definition(KIT)
        check_loop(data, where)
    except LoopError as e:
        print("%s: refused · %s" % (SAY, e))
        return 1
    code, payload, said = read_composition(root)
    if code == 2:
        print("%s: items unarmed · %s" % (SAY, said[0]))
        for line in said[1:]:
            print("%s: items unarmed · %s" % (SAY, line))
        return 2
    if code:
        for line in said:
            print("%s: refused · %s" % (SAY, line))
        return 1
    rows = [{k: v for k, v in r.items() if k not in ("origin", "source")} for r in payload["rows"]]
    print("%s: items composed · %d row(s) · %d repository" % (
        SAY, len(rows), sum(1 for r in payload["rows"] if r.get("origin") == "repository")))
    for op in payload["operations"]:
        print("%s: patch %s on %s · %s %s · %s" % (SAY, op["row"], op["tag"], op["field"], op["op"], op["class"]))
    code, staged, said = read_composition(root, "stage")
    if code == 1:
        for line in said:
            print("%s: refused · %s" % (SAY, line))
        return 1
    stages = [r.get("tag") for r in staged["rows"]] if code == 0 else []
    try:
        layers = read_layer_tags(KIT)
    except LookupError:
        layers = None
    try:
        with open(KIT / SCHEMA, "rb") as fh:
            fixed = {r.get("tag") for r in tomllib.load(fh).get("fixed-row", []) if isinstance(r, dict)}
        version_lines, refusals, versions = check_record_versions(data, rows)
    except (OSError, tomllib.TOMLDecodeError, LookupError, ImportError) as e:
        print("%s: items unarmed · %s" % (SAY, e))
        return 2
    try:
        layer_rows = read_layer_rows(KIT)
    except LookupError:
        layer_rows = None
    except LoopError as e:
        print("%s: refused · %s" % (SAY, e))
        return 1
    acting = sum(1 for r in rows if isinstance(r.get("actor"), str) and r["actor"].startswith("role:"))
    join_lines, more = check_item_composition(data, where, rows, fixed, layers, read_role_defaults(KIT), versions,
                                              stages, layer_rows, operations=payload["operations"], root=root)
    join_lines.append("%s: item roles · %s" % (SAY, "unarmed · no layer register resolves" if layer_rows is None
                                               else "unarmed · no item names a role" if not acting
                                               else "%d role item(s) graded" % acting))
    from upstream import check_upstream_rows   # it imports this module, so here and not at the top
    upstream_lines, upstream_refusals = check_upstream_rows(rows, root)
    for line in version_lines + join_lines + upstream_lines:
        print(line)
    for r in more + refusals + upstream_refusals:
        print("%s: refused · %s" % (SAY, r))
    return 1 if more or refusals or upstream_refusals else 0


# ---------------------------------------------------------------------------------------- the factory
def write_item_row(row):
    """Append `row` to the definition beside this file and grade the file as written: -> the refusals, the
    file's bytes restored where there is one."""
    path = KIT / DEFINITION
    before = path.read_bytes()
    nl = b"\r\n" if b"\r\n" in before else b"\n"
    lead = b"" if before.endswith(b"\n") else nl
    path.write_bytes(before + lead + ("\n" + render_item_row(row)).encode("utf-8").replace(b"\n", nl))
    try:
        data, where = read_definition(KIT)
        check_loop(data, where)
        try:
            layers = read_layer_tags(KIT)
        except LookupError:
            layers = None
        check_program(data, where, layers)
        check_witness_classes(data, where)
        roles, why = read_role_defaults(KIT)
        refusals = check_item_declarations(read_item_rows(data, where), roles, why)[1]
    except LoopError as e:
        refusals = [str(e)]
    if refusals:
        path.write_bytes(before)
    return refusals


def derive_new_item_row(tag, step, actor, witness_by, owner, routes, inputs=None, allowance=None, returns=None):
    """The one row shape both factories write, this module's `new` and the stage factory's exit item
    (TOOL-dDeclaredLoop-25): no needs, `routes` the outcomes and their targets, a `history` witness, and
    `inputs`, `allowance` and `returns` for every actor but a `role:` one, which takes them from its role.
    ValueError naming the flags where a non-role actor lacks one or a role actor is given one."""
    role = actor.startswith("role:")
    given = [f for f, v in (("--input", inputs), ("--allowance", allowance), ("--returns", returns)) if v]
    if role and given:
        raise ValueError("a %s actor takes %s from its role" % (actor, " and ".join(given)))
    if not role and len(given) < 3:
        raise ValueError("a %s actor owes %s" % (actor, " and ".join(
            f for f in ("--input", "--allowance", "--returns") if f not in given)))
    row = {"tag": tag, "step": step, "actor": actor, "needs": []}
    if not role:
        row.update(inputs=list(inputs), allowance=allowance, returns=returns)
    row.update(outcomes=list(routes), witness={"class": "history", "by": witness_by}, owner=owner,
               routes=dict(routes))
    return row


def run_new(argv):
    """The `new` verb: -> its exit."""
    import argparse
    ap = argparse.ArgumentParser(prog="loop_items.py new")
    ap.add_argument("name")
    for flag in ("--step", "--actor", "--witness-by", "--owner"):
        ap.add_argument(flag, required=True)
    ap.add_argument("--input", action="append")
    ap.add_argument("--allowance")
    ap.add_argument("--returns")
    a = ap.parse_args(argv)
    try:
        data, where = read_definition(KIT)
        check_loop(data, where)
    except LoopError as e:
        print("%s: refused · %s" % (SAY, e))
        return 1
    steps = {s["tag"]: s for s in data["step"]}
    tag = "item.%s.%s" % (a.step.rpartition(".")[2], a.name)
    why = ("the name %r is not one tag segment of the shape %s" % (a.name, SEG.pattern)
           if not SEG.fullmatch(a.name) else "the name %s is the repository's seat, never a gov item's" % ADOPTER
           if a.name == ADOPTER else "the step %s is no gov step: %s" % (a.step, " ".join(STEP_TAGS))
           if a.step not in steps else "the definition declares %s already" % tag
           if tag in {r.get("tag") for r in read_item_rows(data, where)} else None)
    try:
        row = None if why else derive_new_item_row(tag, a.step, a.actor, a.witness_by, a.owner,
                                                   {"done": steps[a.step]["exit"]}, a.input, a.allowance, a.returns)
    except ValueError as e:
        why = str(e)
    if why:
        print("%s: refused · new %s · %s" % (SAY, tag, why))
        return 2
    refusals = write_item_row(row)
    for r in refusals:
        print("%s: refused · new %s · %s" % (SAY, tag, r))
    if refusals:
        print("%s: new · %s refused, the definition's bytes restored" % (SAY, tag))
        return 1
    print("%s: new · appended %s to %s" % (SAY, tag, (KIT / DEFINITION).as_posix()))
    return 0


# ------------------------------------------------------------------------------- the step gate's class
def read_item_members(root):
    """The step gate's `item` class: every gov `[[item]]` tag of the definition under `root`, graded by
    nothing, so a plant that breaks a need still reads; an empty set where the tree holds no definition."""
    path = pathlib.Path(root) / derive_definition_rel()
    if not path.is_file():
        return set()
    data, where = read_definition(path.parent)
    return {r["tag"] for r in read_item_rows(data, where) if isinstance(r.get("tag"), str)}


def write_item_plant(clone):
    """The step gate's `item` plant: the first `[[item]]` table taken out of the clone's definition, staged.
    -> its member id."""
    rel = derive_definition_rel()
    path = pathlib.Path(clone) / rel
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^\[\[item\]\]\n.*?(?=^\[\[|\Z)", text, re.M | re.S)
    if m is None:
        raise ValueError("the item plant found no [[item]] table in %s" % rel)
    tag = tomllib.loads(m.group(0))["item"][0]["tag"]
    path.write_text(text[:m.start()] + text[m.end():], encoding="utf-8", newline="")
    subprocess.run(["git", "-C", str(clone), "add", "--", rel], check=True, capture_output=True)
    return "item:%s" % tag


# ------------------------------------------------------------------------------------------ the plants
def build_scratch_tree():
    """`(top, base sha, gov pins)`: a scratch repository holding each kit of `SCRATCH_KITS` this tree
    resolves, at its place under the tool root, committed, and the pin of each gov item at that commit.
    LookupError where a kit but roles does not resolve; the directory is removed on any failure."""
    from loop_witness import remove_tree, run_fixture_git, write_fixture_files
    top = pathlib.Path(tempfile.mkdtemp(prefix="li-"))
    try:
        tool_rel = pathlib.Path(derive_definition_rel()).parent.parent
        for home, anchor in SCRATCH_KITS:
            try:
                src = resolve_kit_dir(home, anchor, KIT)
            except LookupError:
                if home == "roles":
                    continue
                raise
            shutil.copytree(src, top / tool_rel / src.name, ignore=shutil.ignore_patterns("__pycache__"))
        write_fixture_files(top, {".memory-tree.conf": "MEMORY_ROOT=memory\n"})
        run_fixture_git(top, "init", "-q", "--template=")
        run_fixture_git(top, "add", "-A")
        run_fixture_git(top, "commit", "-qm", "the scratch kits")
        code, payload, said = run_scratch_check(top, compose=True)
        if code != 0:
            raise LookupError("the scratch's compose exited %d: %s" % (code, " | ".join(said)[:300]))
        return top, run_fixture_git(top, "rev-parse", "HEAD"), payload["pins"]
    except BaseException:
        remove_tree(top)
        raise


def run_scratch_check(top, compose=False):
    """The scratch's own `check`, or with `compose` its `overlay_rows.py compose --kind item`, run in `top`
    with the memory-tree kit's git leaks unset: `(exit, the JSON payload or None, its lines)`."""
    from loop_witness import read_clean_env
    tool = top / pathlib.Path(derive_definition_rel()).parent
    argv = ([str(tool.parent / resolve_kit_dir("playbook", "overlay_rows.py", KIT).name / "overlay_rows.py"),
             "compose", "--kind", KIND] if compose else [str(tool / pathlib.Path(__file__).name), "check"])
    p = subprocess.run([sys.executable, *argv], cwd=str(top), capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env=read_clean_env(PYTHONIOENCODING="utf-8"), timeout=300)
    lines = [ln for ln in (p.stdout + p.stderr).splitlines() if ln.strip()]
    payload = json.loads(p.stdout) if compose and p.returncode == 0 else None
    return p.returncode, payload, lines


def run_render_probe(top, mode):
    """`(exit, last line)` of `RENDER_PROBE` in `top`, `mode` `rows` or `delta`."""
    from loop_witness import read_clean_env
    kit = top / pathlib.Path(derive_definition_rel()).parent.parent / resolve_kit_dir(
        "playbook", "overlay_rows.py", KIT).name
    p = subprocess.run([sys.executable, "-c", RENDER_PROBE, str(kit), mode], cwd=str(top), capture_output=True,
                       text=True, encoding="utf-8", errors="replace", env=read_clean_env(PYTHONIOENCODING="utf-8"),
                       timeout=300)
    lines = [ln for ln in (p.stdout + p.stderr).splitlines() if ln.strip()]
    return p.returncode, lines[-1] if lines else "no output"


def run_factory(top, argv=FACTORY_ARGV):
    """`(exit, last line)` of the register's factory verb in the scratch `top`, `core.py <argv>`, the item
    kind's `new item demo ...` where no argv is given."""
    from loop_witness import read_clean_env
    core = top / pathlib.Path(derive_definition_rel()).parent.parent / resolve_kit_dir(
        "playbook", "core.py", KIT).name / "core.py"
    p = subprocess.run([sys.executable, str(core), *argv], cwd=str(top), capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=read_clean_env(PYTHONIOENCODING="utf-8"), timeout=300)
    said = [ln for ln in (p.stdout + p.stderr).splitlines() if ln.strip()]
    return p.returncode, said[-1] if said else "no output"


def derive_repo_item(name, needs=(), inputs=("layer.flow:the fixture's input",)):
    """A repository item of the test step, whole, tagged at the adopter seat."""
    return {"tag": "item.test.%s.%s" % (ADOPTER, name), "step": "step.test", "actor": "command:fixture",
            "needs": list(needs), "inputs": list(inputs), "allowance": "the fixture's record",
            "returns": "record-kind.fixture", "outcomes": ["done"],
            "witness": {"class": "history", "by": "the fixture's record"}, "owner": "dDeclaredLoop",
            "routes": {"done": "item.test.exit"}}


def derive_role_item(tag, actor):
    """An item of the build step acting as the role `actor`, carrying no `inputs`, `allowance` or `returns` of
    its own, so its role's apply (TOOL-dBoundRoles-1 §4 "The item arm")."""
    return {"tag": tag, "step": "step.build", "actor": actor, "needs": [], "outcomes": ["done"],
            "witness": {"class": "history", "by": "the fixture's record"}, "owner": "dDeclaredLoop",
            "routes": {"done": "item.build.exit"}}


def run_scratch_declaration(top, argv, cwd=None, root=None):
    """`(exit, stdout, stderr)` of the scratch's own loop kit, with the memory-tree kit's git leaks unset: `loop_lib.py
    declaration --item <tag> --json --root <root>` where `argv` is a tag, else `DECLARATION_PROBE`. It runs in `cwd`;
    it and `root` are `top` where absent, and an empty `root` leaves the option out (TOOL-dBoundRoles-93)."""
    from loop_witness import read_clean_env
    kit = top / pathlib.Path(derive_definition_rel()).parent
    argv = (["-c", DECLARATION_PROBE, str(kit)] if argv is None else
            [str(kit / "loop_lib.py"), "declaration", "--item", argv, "--json",
             *(["--root", str(top if root is None else root)] if root != "" else [])])
    p = subprocess.run([sys.executable, "-B", *argv], cwd=str(cwd or top), capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=read_clean_env(PYTHONIOENCODING="utf-8"),
                       timeout=300)
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def run_declaration_plant(top, case):
    """The runs of one `declaration-` plant over the scratch `top` (TOOL-dBoundRoles-91 S6), each printing its
    `loop: fixture · declaration · exit <n> · <what it read>` line: -> what did not answer as owed."""
    bad, gov = [], {r["tag"]: r for r in tomllib.loads((top / derive_definition_rel()).read_text(
        encoding="utf-8"))["item"]}

    def check_declared(tag, owed, *needles, **run):
        rc, out, err = run_scratch_declaration(top, tag, **run)
        got = json.loads(out) if rc == 0 else {}
        source = got.get("source") or {}
        line = err.split("\n")[0] if rc else "%s · %s · allowance %s from %s · outcomes %s · inputs %s from %s · " \
            "returns %s from %s" % (got.get("tag"), got.get("actor"), got.get("allowance"), source.get("allowance"),
                                    " ".join(got.get("outcomes") or ()), " | ".join(got.get("inputs") or ()),
                                    source.get("inputs"), got.get("returns"), source.get("returns"))
        print("%s: fixture · declaration · exit %d · %s" % (SAY, rc, line))
        if rc != owed or (rc and out) or not all(n in line for n in needles):
            bad.append("the declaration of %s exited %d, owed %d, no JSON beside a refusal and a line naming %s" % (
                tag, rc, owed, " and ".join(map(repr, needles))))

    shipped = SHIP_ITEM + " · role:gov-builder · allowance product from role:gov-builder · outcomes done ·"
    if case == "declaration-repo":
        check_declared(SHIP_ITEM, 0, shipped)
    elif case == "declaration-inputs":
        check_declared("item.test.select", 0, ADDED_INPUT, *gov["item.test.select"]["inputs"])
    elif case == "declaration-actor":
        slot = TRIAGER["name"]
        check_declared("item.build.unit-pass", 0, " · %s%s · allowance %s from role:%s · " % (
            REPO_ROLE, slot, TRIAGER["writes"][0], slot), "inputs %s from role:%s" % (TRIAGER["reads"][0], slot),
            "returns %s from role:%s" % (TRIAGER["return"], slot))
        check_declared(CLASH_ITEM, 1, REPO_ROLE + "gov-builder", "role.gov-builder holds")
    elif case == "declaration-refused":
        check_declared("item.test.verdict", 1, "the item composition does not read")
    elif case == "declaration-role-refused":
        check_declared("item.test.select", 1, "the role composition does not read")
    elif case == "declaration-root":
        kit = top / pathlib.Path(derive_definition_rel()).parent
        check_declared(SHIP_ITEM, 0, shipped, cwd=kit, root=kit)
        check_declared(SHIP_ITEM, 0, shipped, cwd=kit, root="")
        with tempfile.TemporaryDirectory(prefix="li-") as bare:
            check_declared(SHIP_ITEM, 1, "sits in no git work tree", root=bare)
    elif case == "declaration-unarmed":
        check_declared("item.test.select", 0, "item.test.select · %s · " % gov["item.test.select"]["actor"],
                       *gov["item.test.select"]["inputs"])
        check_declared(SHIP_ITEM, 1, "no [[item]] row declares %s" % SHIP_ITEM)
    else:
        rc, out, err = run_scratch_declaration(top, None)
        code, payload, said = run_scratch_check(top, compose=True)
        composed, resolved = sorted(r["tag"] for r in payload["rows"]) if code == 0 else [], sorted(out.split())
        print("%s: fixture · declaration · exit %d · %d row(s) composed · %d declaration(s) resolved%s" % (
            SAY, rc, len(composed), len(resolved), " · %s" % err.split("\n")[-1] if rc else ""))
        if rc or code or resolved != composed or SHIP_ITEM not in composed:
            bad.append("the join exited %d over a composition exiting %d %s, and resolved no declaration for: %s" % (
                rc, code, " | ".join(said if code else ())[:200], " ".join(sorted(set(composed) - set(resolved))) or "none named"))
    return bad


def write_fixture_plant(top, case, pins, bad):
    """Write `case`'s plant in the scratch `top` and commit it, `pins` gov's item pins at the base; a step
    the plant owes beside `check` and does not answer as owed appends to `bad`."""
    from loop_witness import run_fixture_git, write_fixture_files
    defn, schema = derive_definition_rel(), (pathlib.Path(derive_definition_rel()).parent / SCHEMA).as_posix()
    gov = {r["tag"]: r for r in tomllib.loads((top / defn).read_text(encoding="utf-8"))["item"]}

    def render_patch_row(name, edge, target, **fields):
        return render_item_row({"tag": "item.test.%s.%s" % (ADOPTER, name),
                                "edges": "%s=%s@%s" % (edge, target, pins[target]), **fields})

    def write_record_bump(text):
        read_memory_tree("build_records.py")
        from build_records import KINDS
        req = KINDS["acceptance"]["required"]
        spelled = '"required": (%s)' % ", ".join(json.dumps(f) for f in req)
        rel = top / pathlib.Path(defn).parent.parent / read_memory_tree("build_records.py").name
        table = (rel / "build_records.py").read_text(encoding="utf-8")
        if table.count(spelled) != 1:
            raise ValueError("the record table spells the acceptance kind's fields other than %s" % spelled)
        (rel / "build_records.py").write_text(table.replace(spelled, spelled[:-1] + ', "Note")'), encoding="utf-8",
                                              newline="")
        if text is None:
            return
        now = derive_record_hash(dict(KINDS["acceptance"], required=(*req, "Note")))
        body = (top / defn).read_text(encoding="utf-8")
        old = re.search(r'kind = "record-kind\.acceptance"\nversion = 1\nfields = "[0-9a-f]{8}"\n', body)
        if old is None:
            raise ValueError("the definition holds no version-1 row for record-kind.acceptance")
        (top / defn).write_text(body.replace(old.group(0), 'kind = "record-kind.acceptance"\nversion = 2\n'
                                             'fields = "%s"\n' % now), encoding="utf-8", newline="")

    def add_definition_rows(rows):
        body = (top / defn).read_text(encoding="utf-8")
        (top / defn).write_text(body.rstrip("\n") + "\n\n" + "\n".join(render_item_row(r) for r in rows),
                                encoding="utf-8", newline="")

    reader = "layer.memory:record-kind.acceptance@1"
    produced = derive_repo_item("reader", ["item.build.acceptance"], [reader])
    overlay = {
        "repo-cycle": [derive_repo_item("cycle-a", ["item.test.adopter.cycle-b"]),
                       derive_repo_item("cycle-b", ["item.test.adopter.cycle-a"])],
        "repo-unresolved-need": [derive_repo_item("needy", ["item.test.adopter.nosuch"])],
        "ghost-actor": [derive_role_item(GHOST_ITEM, GHOST_ACTOR)],
        "repo-input-unproduced": [derive_repo_item("reader", [], [reader])],
        "repo-input-produced": [produced],
        "repo-input-produced-gov-row": [produced],
        "version-stale-input": [produced],
    }.get(case)
    text = "\n".join(render_item_row(r) for r in overlay) if overlay else {
        "patch-witness": render_patch_row("select-seen", "amends", "item.test.select",
                               witness={"class": "history", "by": "a patched witness"}),
        "patch-outcomes": render_patch_row("select-skips", "amends", "item.test.select", add={"outcomes": ["skipped"]}),
        "patch-actor-repo": render_patch_row("select-triaged", "amends", "item.test.select",
                                             actor="%s%s" % (REPO_ROLE, "triager")),
        "patch-actor-gov": render_patch_row("select-built", "amends", "item.test.select", actor="role:gov-builder"),
        "patch-allowance": render_patch_row("select-allowed", "amends", "item.test.select",
                                            allowance="a patched allowance"),
        "supersede-floor": render_patch_row("verdict-own", "supersedes", FLOOR_ITEM,
                                 **{k: v for k, v in gov.get(FLOOR_ITEM, {}).items() if k != "tag"}),
        "supersede-exit": render_patch_row("build-exit-own", "supersedes", "item.build.exit",
                                **{k: v for k, v in gov.get("item.build.exit", {}).items() if k != "tag"}),
        "patch-remove-need": render_patch_row("select-free", "amends", "item.test.select", remove={"needs": ["item.test.merge"]}),
        "patch-add-need": render_patch_row("merge-waits", "amends", "item.test.merge", add={"needs": ["item.build.exit"]}),
        "patch-routes": render_patch_row("select-routed", "amends", "item.test.select", routes={"selected": "item.test.merge"}),
        "amended-cycle": render_patch_row("merge-after-verdict", "amends", "item.test.merge", add={"needs": [FLOOR_ITEM]}),
    }.get(case)
    declared = {
        "declaration-repo": ("ship",), "declaration-unarmed": ("ship",), "declaration-root": ("ship",),
        "declaration-role-refused": ("slot",), "declaration-inputs": ("inputs",),
        "declaration-actor": ("ship", "actor", "clash"), "declaration-join": ("ship", "inputs", "actor")}.get(case, ())
    parts = {
        "ship": lambda: render_item_row(derive_role_item(SHIP_ITEM, "role:gov-builder")),
        "clash": lambda: render_item_row(derive_role_item(CLASH_ITEM, REPO_ROLE + "gov-builder")),
        "slot": lambda: render_item_row(dict(TRIAGER, tag="role.%s.gov-builder" % ADOPTER)).replace("[[item]]", "[[role]]", 1),
        "inputs": lambda: render_patch_row("select-fed", "amends", "item.test.select", add={"inputs": [ADDED_INPUT]}),
        "actor": lambda: render_item_row({
            "tag": "item.build.%s.pass-triaged" % ADOPTER, "actor": REPO_ROLE + TRIAGER["name"],
            "edges": "amends=item.build.unit-pass@%s" % pins["item.build.unit-pass"]})
        + "\n" + render_item_row(TRIAGER).replace("[[item]]", "[[role]]", 1)}
    text = text or "\n".join(parts[name]() for name in declared)
    if text:
        write_fixture_files(top, {OVERLAY: text})
    if case in ("exclude-needed", "declaration-refused"):
        write_fixture_files(top, {POLICY_FILE: '[instructions]\nexclude = ["item.test.select"]\n'})
    elif case == "exclude-breakpoint":
        write_fixture_files(top, {POLICY_FILE: '[instructions]\nexclude = ["item.test.flakes"]\n\n'
                                               '[review]\nbreakpoints = ["item.test.flakes"]\n'})
    elif case in ("version-unbumped", "version-bumped", "version-stale-input"):
        write_record_bump(None if case == "version-unbumped" else "re-pin")
    elif case in ("untyped-version", "untyped-unregistered"):
        body = (top / defn).read_text(encoding="utf-8")
        row = 'kind = "record-kind.%s"\nversion = 1\nfields = "%s"\n'
        if case == "untyped-version":
            body, held = re.subn(r'kind = "record-kind\.feature-design"\nversion = 1\nfields = "[0-9a-f]{8}"\n',
                                 row % ("feature-design", "0" * 8), body)
            if held != 1:
                raise ValueError("the definition holds %d version-1 rows for record-kind.feature-design, not one" % held)
        else:
            body = body.rstrip("\n") + "\n\n[[record-version]]\n" + row % ("no-such-kind", "0" * 8)
        (top / defn).write_text(body, encoding="utf-8", newline="")
    elif case == "exit-unfixed":
        body = (top / schema).read_text(encoding="utf-8")
        block = '[[fixed-row]]\ntag = "item.build.exit"\nfixed-by = ["principle=principle.p20"]\n'
        if block not in body:
            raise ValueError("the schema holds no [[fixed-row]] block for item.build.exit as %r" % block)
        (top / schema).write_text(body.replace(block, ""), encoding="utf-8", newline="")
    elif case in ("schema-absent", "declaration-unarmed"):
        (top / schema).unlink()
    elif case in ("role-layer", "role-core"):
        # TOOL-dBoundRoles-1 AC6: two gov items in the scratch definition and one repository item in its overlay.
        actors = (("role:gov-deployer", "role:gov-prompt-writer", "role:gov-deployer") if case == "role-layer"
                  else ("role:gov-builder",) * 3)
        add_definition_rows([derive_role_item("item.build.fx-deploy", actors[0]),
                             derive_role_item("item.build.fx-prompt", actors[1])])
        write_fixture_files(top, {OVERLAY: render_item_row(derive_role_item("item.build.%s.ship" % ADOPTER,
                                                                            actors[2]))})
    elif case in ("role-program", "role-program-core", "role-program-other"):
        # DEPL-dShippedRelease-23 AC3: one gov item of the expansion's own program, or of a core step
        row = derive_role_item("item.build.fixture" if case == "role-program-core" else "item.kits.fixture",
                               "role:gov-maintainer" if case == "role-program-other" else "role:gov-deployer")
        add_definition_rows([row if case == "role-program-core" else dict(row, step="none", routes={"done": "end"})])
    elif case == "repo-input-produced-gov-row":
        add_definition_rows([dict(produced, tag="item.test.fx-reader")])
    elif case == "factory":
        rc, line = run_factory(top)
        print("%s: fixture · new · exit %d · %s" % (SAY, rc, line))
        if rc != 0:
            bad.append("core.py new item demo exited %d, not 0: %s" % (rc, line))
    run_fixture_git(top, "add", "-A")
    run_fixture_git(top, "commit", "-q", "--allow-empty", "-m", "plant %s" % case)
    if case == "definition-uncommitted":
        run_fixture_git(top, "rm", "-q", "--cached", "--", defn)
        run_fixture_git(top, "commit", "-qm", "the definition's removal")
        run_fixture_git(top, "add", "--", defn)


def run_fixture(case, base):
    """One plant over the scratch `base`, `(top, sha, pins)`, reset to its commit first: -> the exit."""
    from loop_witness import run_fixture_git
    top, sha, pins = base
    run_fixture_git(top, "reset", "-q", "--hard", sha)
    run_fixture_git(top, "clean", "-qfdx")
    print("%s: fixture · plant %s · %s" % (SAY, case, PLANTS[case]))
    bad = []
    try:
        write_fixture_plant(top, case, pins, bad)
    except (subprocess.CalledProcessError, OSError, ValueError, LookupError, KeyError) as exc:
        print("%s: fixture · FAIL · the plant %s could not be built: %s %s" % (
            SAY, case, exc, (getattr(exc, "stderr", "") or "").strip()[:300]))
        return 1
    if case.startswith("declaration-"):
        bad += run_declaration_plant(top, case)
        for why in bad:
            print("%s: fixture · FAIL · %s" % (SAY, why))
        return 1 if bad else 0
    code, _payload, said = run_scratch_check(top)
    for line in said:
        print(line)

    def check_owed_step(step, got, owed, needle, line):
        print("%s: fixture · %s · exit %d · %s" % (SAY, step, got, line))
        if got != owed or needle not in line:
            bad.append("%s exited %d, owed %d and a line naming %r" % (step, got, owed, needle))

    def read_joined(lines):
        found = [m for ln in lines if (m := re.fullmatch(r"%s: record inputs · (\d+) joined" % SAY, ln))]
        return int(found[0].group(1)) if len(found) == 1 else None

    defn = derive_definition_rel()
    if case == "ghost-actor":
        # TOOL-dFurnishedOrders-9 AC3: the matrix lists the item undeclared and in no role's row, every item once,
        # and the declaration check prints it pending and refuses nothing
        rc, payload, said = run_scratch_check(top, compose=True)
        rows, roles = payload["rows"] if rc == 0 else [], read_role_defaults(KIT)[0] or {}
        got = derive_role_matrix(rows, roles)
        for row in got["undeclared"]:
            print("%s: fixture · matrix · undeclared · %s · %s" % (SAY, row["item"], row["actor"]))
        placed = [t for cells in (*got["roles"].values(), *got["kinds"].values()) for tags in cells.values() for t in tags]
        if got["undeclared"] != [{"item": GHOST_ITEM, "actor": GHOST_ACTOR}] or GHOST_ITEM in placed or sorted(
                placed + [r["item"] for r in got["undeclared"]]) != sorted(r["tag"] for r in rows):
            bad.append("the matrix placed %d of %d item(s) and listed undeclared %s" % (
                len(placed), len(rows), got["undeclared"]))
        lines, refusals = check_item_declarations(rows, roles, "")
        line = next((ln for ln in lines if " %s " % GHOST_ITEM in ln), "no line")
        print("%s: fixture · declaration · %s" % (SAY, line))
        if refusals or "pending" not in line or GHOST_ACTOR[len("role:"):] not in line:
            bad.append("the declaration check owed one pending line naming gov-ghost and no refusal: %s" % refusals)
    if case in JOIN_PLANTS:
        (top / OVERLAY).unlink()
        run_fixture_git(top, "add", "-A")
        run_fixture_git(top, "commit", "-qm", "plant %s, its repository row removed" % case)
        rc, _p, bare = run_scratch_check(top)
        held, left = read_joined(said), read_joined(bare)
        # A figure no line gives is a miss, never a 0: two unread counts would differ by nothing.
        planted = None if None in (held, left) else held - left
        print("%s: fixture · join · %s joined with the plant · %s without its repository row · %s planted" % (
            SAY, *("unread" if n is None else n for n in (held, left, planted))))
        if code or rc or planted != 1:
            bad.append("the check with the repository row exited %d and joined %s, and without it exited %d and "
                       "joined %s, owed exit 0 twice and one more join with the row" % (code, held, rc, left))
    elif case == "factory":
        rc, line = run_factory(top)
        check_owed_step("new again", rc, 2, "item.test.demo", line)
    elif case in ("schema-absent", "definition-uncommitted"):
        rc, _p, said = run_scratch_check(top, compose=True)
        path = (pathlib.Path(defn).parent / SCHEMA).as_posix() if case == "schema-absent" else defn
        check_owed_step("compose", rc, 2, path, said[0] if said else "no output")
        if not (said and "unarmed" in said[0]):
            bad.append("compose printed no unarmed line: %s" % said[:2])
        rc, line = run_render_probe(top, "rows")
        check_owed_step("render", rc, 0, "0", line)
        if line != "0":
            bad.append("the render composed %s item line(s), owed none" % line)
        if case == "definition-uncommitted":
            count = str(len(gov_rows := tomllib.loads((top / defn).read_text(encoding="utf-8"))["item"]))
            # The report reads the index, which is all an update or an install leaves (DEPL-dShippedRelease-29 S9).
            rc, line = run_render_probe(top, "delta")
            check_owed_step("render before the commit", rc, 0, count, line)
            if line != count:
                bad.append("the report before the commit printed %s gov:item line(s), owed the %s it stages" % (line, count))
            run_fixture_git(top, "commit", "-qm", "the staged definition")
            rc, line = run_render_probe(top, "delta")
            check_owed_step("render after the commit", rc, 0, count, "%s gov:item line(s), %d [[item]] table(s)" % (
                line, len(gov_rows)))
            if line != count:
                bad.append("the render after the commit printed %s gov:item line(s), owed %s" % (line, count))
    for why in bad:
        print("%s: fixture · FAIL · %s" % (SAY, why))
    return 1 if bad else code


def run_selftest():
    """`check` over the tree, then every plant over one scratch base: -> 0 when every case holds."""
    from loop_witness import remove_tree
    try:
        base = build_scratch_tree()
    except (LookupError, OSError, ValueError, subprocess.CalledProcessError) as exc:
        print("%s: item kind selftest · UNARMED · the scratch could not be built: %s" % (SAY, exc))
        return 2
    try:
        cases = [(case, ["check"] if case == "check" else ["--fixture", "--plant", case], owed, opening, needle)
                 for case, owed, opening, needle in CASES]
        return run_selftest_cases(lambda argv: run_check() if argv == ["check"] else run_fixture(argv[2], base),
                                  cases, "%s: item kind selftest" % SAY)
    finally:
        remove_tree(base[0])


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if argv == ["check"]:
        return run_check()
    if argv == ["check", "--selftest"]:
        return run_selftest()
    if argv[:1] == ["new"]:
        return run_new(argv[1:])
    if argv[:1] == ["matrix"]:
        return run_matrix(argv[1:])
    if len(argv) == 3 and argv[:2] == ["--fixture", "--plant"] and argv[2] in PLANTS:
        from loop_witness import remove_tree
        try:
            base = build_scratch_tree()
        except (LookupError, OSError, ValueError, subprocess.CalledProcessError) as exc:
            print("%s: fixture · UNARMED · the scratch could not be built: %s" % (SAY, exc))
            return 2
        try:
            return run_fixture(argv[2], base)
        finally:
            remove_tree(base[0])
    print("usage: python loop_items.py check [--selftest] | new <name> --step <step> --actor <actor> --witness-by "
          "<text> --owner <build> [--input <layer:what>]... [--allowance <text>] [--returns <record>] | "
          "matrix [--role <slot>] [--json] | --fixture --plant <%s>" % "|".join(PLANTS), file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
