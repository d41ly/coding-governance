#!/usr/bin/env python3
"""kit_factory.py — the kit kind's factory, its conformance gate and its readers (DEPL-dShippedRelease-10).

    python kit_factory.py --conform                    grade every kit descriptor of the tree: the leg
    python kit_factory.py --list                       every kit, one per line, in install order
    python kit_factory.py --floor                      the interpreter floor this tree declares, by `read_python_floor`
    python kit_factory.py --fixture [--plant <case>]   one planted fault in a throwaway tree, graded
    python kit_factory.py new <name> --layer <tag> --purpose <text>   a kit the gate accepts, and its registry row

THE SCHEMA is `kit-schema.toml` beside this file, read through `overlay_rows.read_schema_file`: one field
per top-level key a descriptor may carry, its `type` and whether every descriptor carries it.

THE GATE grades every descriptor `check_layers.read_descriptors` returns, by arm:
  unknown-key   a top-level key no field names
  required      a key every kit carries, absent, or a `purpose` that is blank, over one line or past the cap
  type          a value that is not its field's type
  records       a member no row of memory-tree's record registry names
  policies      a member no row of the policy catalogue names, and a catalogue key that a file the kit ships quotes whole
                and `policies` leaves out; for a kit marked not installable, a file under its home. A key of one word, such
                as `verdict` or `floor`, is passed over: quoted, it is most often a field's name
  version       `version_from = { none = ... }` on a kit that ships a file
  installable   an `installable = false` kit with no `why_not_installable`, a `[[files]]` row a target would
                receive, or a `[[gate_leg]]` row (DEPL-dShippedRelease-21 S1)
  requires      a `resolve_kit_dir` call naming a sibling kit that `requires`, `requires_if` and
                `resolves` all leave out, from a file no `optional` row's `part` names
  resolves      a `resolves` member no such call reaches
A registry the tree does not hold prints one `not graded here` line naming its arm, so an adopter without
that kit is not red for it. A `resolves` member naming a kit this tree lacks is ungraded the same way, and
red where the deployer's registry is present, since that tree holds every kit. No descriptor at all is a
refusal, never a green. A call that probes for a not-installable kit is no edge: no install holds that kit, so
no `requires` or `resolves` row could name one there.

THE READERS. `read_kit_rows(root, ids)` answers the descriptors in install order, each kit after what it
`requires`, through the `needs_graph_py` block carried inline; `read_python_floor(root)` answers the one
declared interpreter floor as text.

WHAT IT DOES NOT CHECK: a nested key, which the deployer's selfcheck grades in gov; `layer`, absent or not, and
the points, which `check_layers.py` grades; whether a purpose describes its kit; whether a kit lists every record it writes; a policy key a kit reads that no
quoted text of its code holds whole, one built of parts say, or that is one word; and a sibling reached by a path literal or
a computed home rather than by a literal `resolve_kit_dir` call.

Exit 0 green, 1 red, 2 a refusal: no descriptor, one that does not parse, a source that does not read, a
`requires` cycle, or a name the factory will not take.
"""
from __future__ import annotations

import contextlib
import importlib.util
import json
import os
import pathlib
import re
import shutil
import sys
import tempfile
import tomllib

sys.dont_write_bytecode = True

KIT_DIR = pathlib.Path(os.path.abspath(__file__)).parent
if str(KIT_DIR) not in sys.path:
    sys.path.insert(0, str(KIT_DIR))

import check_layers as cl  # noqa: E402
import overlay_rows as rows_lib  # noqa: E402
import row_checks as rc  # noqa: E402
from core import CoreRefused, derive_layout, read_toml_rows  # noqa: E402
from instruction_units import derive_tool_rel  # noqa: E402
from overlay import OverlayRefused  # noqa: E402
from tag_index import SEG_RE  # noqa: E402

SAY = "kit-factory"
KIND = "tool-kit"
SCHEMA = "kit-schema.toml"
#: the arms, in print order
ARMS = ("unknown-key", "required", "type", "records", "policies", "version", "installable", "requires", "resolves")
#: arm: (the home of the kit holding its registry, the registry, its table), each member a row's `name`
REGISTRIES = {"records": ("memory-tree", "record-kinds.toml", "record-kind"),
              "policies": ("policy", "catalogue.toml", "key")}
#: a quoted text shaped as a policy key of two words or more
QUOTED_KEY_RE = re.compile(r"""(["'])([a-z][a-z0-9-]*(?:\.[a-z0-9-]+)+)\1""")
#: a file that plants keys and reads none for its kit: a suite, a fixture module or a file under `fixtures/`
SUITE_FILE_RE = re.compile(r"(?:^|/)(?:[^/]*\.test\.[a-z]+|selftest[^/]*\.py|test_[^/]*\.py|[^/]*_fixture\.py|fixtures/.*)$")
#: the deployer's registry, tree-relative: a tree holding it holds every kit, and the factory adds its row there
REGISTRY = derive_tool_rel("govkit", "registry.toml")


class KitRefused(Exception):
    """What this module will not answer: exit 2, naming it."""


# >>> remove_tree_py — canonical copy: owned_scratch.py in gov's lib dir (byte-identical; gated)
# A TREE REMOVAL THAT NEVER SWALLOWS A READ-ONLY FILE (TOOL-dQuietDisk-9 S1). git writes its objects
# read-only, and on Windows an unlink of one raises, so `rmtree(..., ignore_errors=True)` left every
# fixture repository's objects in the temp folder. The hook clears the bit on the failing path and
# retries it once; a removal that still fails raises nothing and answers False, as `ignore_errors` did.
def remove_tree(path) -> bool:
    """`path` removed, read-only files included; True when it is gone. Never raises."""
    def set_writable(func, failed, _exc):
        try:
            os.chmod(failed, 0o700)
            func(failed)
        except OSError:
            pass
    try:
        shutil.rmtree(path, onexc=set_writable)
    except OSError:
        pass
    return not os.path.lexists(path)


@contextlib.contextmanager
def build_scratch_dir(prefix=None):
    """A fresh `tempfile.mkdtemp` directory for the `with` block, removed by `remove_tree` on exit."""
    made = tempfile.mkdtemp(prefix=prefix)
    try:
        yield made
    finally:
        remove_tree(made)
# <<< remove_tree_py


# >>> needs_graph_py -- canonical copy: needs_graph.py in the gov lib dir (byte-identical; gated)
class NeedsCycle(ValueError):
    """No order exists. `stuck` holds the nodes left unplaced, sorted: every node on a cycle and every
    node that needs one, so `scan_cycles` is what names the cycles themselves."""

    def __init__(self, stuck):
        super().__init__("a needs cycle among %s" % ", ".join(stuck))
        self.stuck = stuck


def derive_needs_order(nodes, needs):
    """`nodes` in an order where each follows every node `needs[node]` names: Kahn, each ready tier
    sorted, so the order is sorted order wherever no edge applies. A need outside `nodes` constrains
    nothing, and a node needing itself is a cycle. NeedsCycle where no order exists."""
    want = set(nodes)
    deps = {n: {d for d in needs.get(n, ()) if d in want} for n in nodes}
    out, placed = [], set()
    while len(out) < len(nodes):
        ready = sorted(n for n in nodes if n not in placed and deps[n] <= placed)
        if not ready:
            raise NeedsCycle(sorted(n for n in nodes if n not in placed))
        out.extend(ready)
        placed.update(ready)
    return out


def scan_cycles(edges, live=None):
    """Every cycle of `edges`, `{node: the nodes it points at}`, each reported ONCE and rotated to its
    smallest member, in sorted order; a node pointing at itself is a cycle of one. `live`, a predicate
    over a node, leaves out each node it answers False for, as a start and as a step; None keeps all.
    Once and rotated, because a cycle found from each of its members is one finding."""
    keep = live if live is not None else (lambda node: True)
    found = {}
    for start in [a for a in sorted(edges) if keep(a)]:
        stack = [(start, (start,))]
        while stack:
            node, path = stack.pop()
            for nxt in sorted(edges.get(node, ())):
                if not keep(nxt):
                    continue
                if nxt == start:
                    low = path.index(min(path))
                    key = path[low:] + path[:low]
                    found.setdefault(key, key)
                elif nxt not in path:
                    stack.append((nxt, path + (nxt,)))
    return [found[k] for k in sorted(found)]
# <<< needs_graph_py


# ------------------------------------------------------------------------------------------- readers
def read_layout(root=None):
    """(the tree's root, this kit's directory in it, its tool root), the last two relative and posix."""
    try:
        return derive_layout(root)
    except CoreRefused as exc:
        raise KitRefused(str(exc)) from None


def read_kit_schema():
    """The descriptor schema, this kit's own; KitRefused naming each fault of the file."""
    top, kit_rel, _tool = read_layout()
    try:
        return rows_lib.read_schema_file(top, f"{kit_rel}/{SCHEMA}", KIND, (*rows_lib.FIELD_KEYS, "type", "required"),
                                         seat_owed=False)
    except OverlayRefused as exc:
        raise KitRefused(f"the schema does not read: {exc}") from None


def read_kits(root, tool_root):
    """`check_layers.read_descriptors` over the tree at `root`; KitRefused where it finds none or one does not parse."""
    root = pathlib.Path(root)
    try:
        kits = cl.read_descriptors(root, tool_root, cl.derive_tracked(root))
    except cl.Unreadable as exc:
        raise KitRefused(str(exc)) from None
    if not kits:
        raise KitRefused(f"no kit descriptor under {tool_root}/, so nothing was graded")
    return kits


def read_kit_rows(root, ids=None):
    """S6: the descriptor rows of the tree at `root`, `check_layers.read_descriptors`' dicts, each with its parsed
    descriptor under `desc`, in install order: each kit after every kit its `requires` names, alphabetical where no
    edge applies. `ids` keeps those kits alone. KitRefused naming an id no descriptor holds, or each cycle of
    `requires`."""
    kits = {k["id"]: k for k in read_kits(root, read_layout(root)[2])}
    wanted = sorted(kits if ids is None else set(ids))
    lost = [i for i in wanted if i not in kits]
    if lost:
        raise KitRefused(f"no descriptor holds the kit id(s) {', '.join(lost)}")
    needs = {i: list(kits[i]["desc"].get("requires") or []) for i in wanted}
    try:
        return [kits[i] for i in derive_needs_order(wanted, needs)]
    except NeedsCycle:
        loops = "; ".join(" -> ".join((*c, c[0])) for c in scan_cycles(needs, live=needs.__contains__))
        raise KitRefused(f"`requires` holds a cycle, so no install order exists: {loops}") from None


def read_python_floor(root):
    """S6: the `<major>.<minor>` text of the interpreter floor the tree at `root` declares once, through the lib
    directory's own `read_floor`. KitRefused where that directory, or the declaration, is absent or malformed."""
    try:
        source = cl.resolve_kit_dir("lib", "python_floor.py", KIT_DIR) / "python_floor.py"
        spec = importlib.util.spec_from_file_location("kit_factory_floor", source)
        floor = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(floor)
        return "%d.%d" % floor.read_floor(root)
    except (LookupError, OSError, ValueError) as exc:
        raise KitRefused(f"the interpreter floor does not read: {exc}") from None


# ---------------------------------------------------------------------------------------------- gate
def check_purpose_text(text) -> str:
    """What is wrong with `text` as a kit's purpose, "" where nothing is: blank, over one line, or past the
    `PURPOSE_BYTES` memory-tree's purpose review cuts a derived one at."""
    from record_kinds import PURPOSE_BYTES, check_line_break  # memory-tree's, on the path through check_layers
    if not text.strip():
        return "it is blank"
    size = len(text.encode("utf-8"))
    return check_line_break("it", text) or (f"it is {size} bytes, past PURPOSE_BYTES {PURPOSE_BYTES}"
                                            if size > PURPOSE_BYTES else "")


def check_not_installable(kits):
    """The `installable` arm (DEPL-dShippedRelease-21 S1): -> reds, one per fault of a kit marked
    `installable = false`: no reason, a `[[files]]` row of any role but `project-owned`, a `[[gate_leg]]` row."""
    reds = []
    for k in kits:
        desc = k["desc"]
        if desc.get("installable") is not False:
            continue
        lands = [r for r in desc.get("files") or [] if isinstance(r, dict) and r.get("role", "engine") != "project-owned"]
        legs = [r for r in desc.get("gate_leg") or [] if isinstance(r, dict)]
        faults = [] if str(desc.get("why_not_installable") or "").strip() else ["`why_not_installable` says nothing"]
        faults += [f"a [[files]] row {r.get('include')!r} lands in a target with the role `{r.get('role', 'engine')}`"
                   for r in lands]
        faults += [f"it declares the gate leg {r.get('name')!r}, which only an install receives" for r in legs]
        reds += [("installable", k["id"], f"kit {k['id']} ({k['path']}) · installable is false and {f}") for f in faults]
    return reds


def check_named_rows(root, kit_rel, kits, arm):
    """The `records` or `policies` arm: -> (reds, its `not graded here` line or None)."""
    home, name, table = REGISTRIES[arm]
    try:
        path = cl.resolve_kit_dir(home, name, pathlib.Path(root, kit_rel)) / name
        held = {r.get("name") for r in read_toml_rows(path, table) or []}
    except LookupError:
        return [], f"{SAY}: not graded here · arm {arm} · this tree holds no {name}"
    except CoreRefused as exc:
        raise KitRefused(str(exc)) from None
    return [(arm, k["id"], f"kit {k['id']} ({k['path']}) · {arm} names {m!r}, which no row of {name} holds")
            for k in kits for m in rc.derive_set_value(k["desc"].get(arm)) if m not in held], None


def check_read_policies(root, kit_rel, kits):
    """The `policies` arm the other way: -> reds, one per catalogue key that code of a kit quotes and its `policies` leaves out,
    at the first line that does. A kit marked `installable = false` ships nothing, so each tracked file under its home is its
    code. Nothing where this tree holds no catalogue, which `check_named_rows` says."""
    home, name, table = REGISTRIES["policies"]
    try:
        path = cl.resolve_kit_dir(home, name, pathlib.Path(root, kit_rel)) / name
        held = {r.get("name") for r in read_toml_rows(path, table) or []}
    except LookupError:
        return []
    except CoreRefused as exc:
        raise KitRefused(str(exc)) from None
    tracked, reds = cl.derive_tracked(pathlib.Path(root)), []
    for k in kits:
        whole = k["desc"].get("installable") is False and k["home"]
        said = set(rc.derive_set_value(k["desc"].get("policies")))
        for f in [p for p in tracked if p.startswith(k["home"] + "/")] if whole else k["files"]:
            path = pathlib.Path(root, f)
            if SUITE_FILE_RE.search(f) or not (f.endswith((".py", ".sh", ".js")) or cl.check_shell_file(path)):
                continue
            try:
                lines = path.read_text(encoding="utf-8").split("\n")
            except (OSError, UnicodeDecodeError) as exc:
                raise KitRefused(f"{f} does not read ({type(exc).__name__}: {exc})") from None
            for n, line in enumerate(lines, 1):
                for key in (m[2] for m in QUOTED_KEY_RE.finditer(line) if not line.lstrip().startswith(("#", "//"))):
                    if key in held and key not in said:   # one red per key, at its first line
                        said.add(key)
                        reds.append(("policies", k["id"], f"kit {k['id']} ({k['path']}) · {f} line {n} quotes the policy key {key}, "
                                                          f"which `policies` leaves out · remedy: list it there"))
    return reds


def check_sibling_edges(root, kits):
    """The `requires` and `resolves` arms, both ways over one edge list: -> (reds, notes). An edge to a kit marked
    `installable = false` is passed over: no install holds it, so neither row could name it there."""
    unread, reds, seen, said = [], [], {}, set()
    edges = cl.derive_resolver_edges(pathlib.Path(root), kits, unread)
    if unread:
        raise KitRefused("; ".join(f"{f} does not read ({why})" for f, why in unread))
    by_id = {k["id"]: k for k in kits}
    for f, line, src, target in edges:
        k = by_id[src]
        if by_id[target]["desc"].get("installable") is False:
            continue
        if f in k["parts"] or (k["home"] and f[len(k["home"]) + 1:] in k["parts"]):
            continue
        seen.setdefault(src, set()).add(target)
        named = {*rc.derive_set_value(k["desc"].get("requires")), *(e.get("kit") for e in k["requires_if"]),
                 *rc.derive_set_value(k["desc"].get("resolves"))}
        if target not in named and (src, target) not in said:  # one red per pair, at its first call
            said.add((src, target))
            reds.append(("requires", src, f"kit {src} ({k['path']}) · {f} line {line} probes for the kit {target}, which "
                                          f"requires, requires_if and resolves leave out, and no optional row names the "
                                          f"file as part · remedy: list {target} in `resolves`, or in `requires` "
                                          f"where a miss refuses"))
    whole = pathlib.Path(root, REGISTRY).is_file()
    absent = set()
    for k in kits:
        for m in rc.derive_set_value(k["desc"].get("resolves")):
            if m not in by_id and not whole:
                absent.add(str(m))
            elif m not in seen.get(k["id"], ()):
                reds.append(("resolves", k["id"], f"kit {k['id']} ({k['path']}) · resolves names {m}, which no file it "
                                                  f"ships probes for · remedy: drop the row"))
    return reds, [f"{SAY}: not graded here · arm resolves · this tree holds no {', '.join(sorted(absent))}"] if absent else []


def check_kits(root):
    """S3: -> (lines, exit) of every arm over the tree at `root`."""
    _top, kit_rel, tool_root = read_layout(root)
    kits = sorted(read_kits(root, tool_root), key=lambda k: k["path"])
    named = {f"{k['id']} ({k['path']})": k for k in kits}
    reds = [(arm, named[at]["id"], red) for arm, at, red in
            rc.check_row_fields({at: k["desc"] for at, k in named.items()}, read_kit_schema(), "kit")]
    reds += [("required", k["id"], f"kit {at} · key `purpose` does not read: {why}") for at, k in named.items()
             if isinstance(k["desc"].get("purpose"), str) and (why := check_purpose_text(k["desc"]["purpose"]))]
    notes = []
    for arm in REGISTRIES:
        more, note = check_named_rows(root, kit_rel, kits, arm)
        reds, notes = reds + more, notes + ([note] if note else [])
    reds += check_read_policies(root, kit_rel, kits)
    reds += [("version", k["id"], f"kit {k['id']} ({k['path']}) · version_from declares none and the kit ships "
                                  f"{len(k['files'])} file(s), {k['files'][0]} first · remedy: give it a version constant")
             for k in kits if k["files"] and "none" in rc.derive_set_value(list(k["desc"].get("version_from") or {}))]
    reds += check_not_installable(kits)
    more, note = check_sibling_edges(root, kits)
    reds, notes = reds + more, notes + note
    lines = []
    for k in kits:
        n = sum(1 for _arm, kid, _red in reds if kid == k["id"])
        lines.append(f"{SAY}: kit {k['id']} · {k['path']} · {f'{n} red' if n else 'ok'}")
    lines += [f"{SAY}: red · {arm} · {red}" for arm, _kid, red in reds] + notes
    lines += [f"{SAY}: arm {arm} · {sum(1 for r in reds if r[0] == arm)} red" for arm in ARMS]
    lines.append(f"{SAY}: conform · {'red' if reds else 'green'} · {len(kits)} descriptor(s) graded, {len(reds)} red")
    return lines, 1 if reds else 0


# ------------------------------------------------------------------------------------------- factory
KIT_TOML = '''# kit.toml — the {name} kit, declared as data. Read by the deployer; the keys are kit-schema.toml's.

id = "{name}"
purpose = {purpose}
home = "{name}"
scope = "repo"
layer = "{layer}"
version_from = {{ file = "{module}", pattern = "^{constant} = " }}
requires = []
records = []
policies = []

[[files]]
include = "**"
role = "engine"

[adopt]
argv = []
mutates_index = false
why_no_adopter = "installation is a copy: nothing is configured and nothing is rendered"

[check]
none = "the kit renders nothing, so there is no installed output to compare"
'''
README = '''<!-- gov:kit {name}@1.0 -->
# {name} — {line}

What this kit does, in one paragraph.
'''
MODULE = '''#!/usr/bin/env python3
"""{module} — what this module does, in one line."""

{constant} = "1.0"  # gov:kit {name}@1.0
'''


def write_tool_kit(root, name, layer, purpose):
    """S4: write `<tool root>/<name>/`, its descriptor, its README and its version module, and the `[[entry]]`
    row of the deployer's registry where the tree holds one: -> the lines. KitRefused, nothing written, on a
    name that is no tag segment or is taken, on a layer no row of the layer register holds, on a purpose
    `check_purpose_text` faults, and on a descriptor the gate would red."""
    root, kit_rel, tool_root = read_layout(root)
    if not SEG_RE.fullmatch(name):
        raise KitRefused(f"{name!r} is outside {SEG_RE.pattern}")
    if why := check_purpose_text(purpose):
        raise KitRefused(f"--purpose says in one line what the kit is for, and {why}")
    home, registry = root / tool_root / name, root / REGISTRY
    try:
        held = read_toml_rows(registry, "entry")
        ids = {r.get("id") for r in [*(held or []), *(read_toml_rows(registry, "retired") or [])]}
        layers = {r.get("tag") for r in read_toml_rows(root / kit_rel / "layers.toml", "layer") or []}
    except CoreRefused as exc:
        raise KitRefused(str(exc)) from None
    ids |= {k["id"] for k in cl.read_descriptors(root, tool_root, cl.derive_tracked(root))}
    if home.exists() or name in ids:
        raise KitRefused(f"{name} is taken: a directory, a descriptor id or a registry row holds it already")
    if layer not in layers:
        raise KitRefused(f"{layer!r} is no layer of layers.toml: {', '.join(sorted(t for t in layers if t))}")
    under = name.replace("-", "_")
    fill = {"name": name, "layer": layer, "purpose": json.dumps(purpose, ensure_ascii=False), "line": purpose,
            "module": f"{under}.py", "constant": f"KIT_{under.upper()}_VERSION"}
    text = {rel: body.format(**fill) for rel, body in
            {"kit.toml": KIT_TOML, "README.md": README, fill["module"]: MODULE}.items()}
    reds = rc.check_row_fields({name: tomllib.loads(text["kit.toml"])}, read_kit_schema(), "kit")
    if reds:
        raise KitRefused("; ".join(red for _arm, _at, red in reds))
    new = None
    if held is not None:
        old = registry.read_bytes().decode("utf-8")
        eol = "\r\n" if "\r\n" in old else "\n"
        row = f'[[entry]]\nid = "{name}"\ndescriptor = "{{prefix}}/{name}/kit.toml"\n\n'.replace("\n", eol)
        last = max((m.end() for m in re.finditer(r"^\[\[entry\]\]", old, re.M)), default=len(old))
        after = re.compile(r"^(?:\[|#)", re.M).search(old, last)
        at = after.start() if after else len(old)
        gap = "" if not old[:at] or old[:at].endswith(eol * 2) else eol if old[:at].endswith(eol) else eol * 2
        new = old[:at] + gap + row + old[at:]
        tomllib.loads(new)
    home.mkdir(parents=True)
    for rel, body in text.items():
        (home / rel).write_bytes(body.encode("utf-8"))
    lines = [f"{SAY}: new · wrote {tool_root}/{name}/{rel}" for rel in text]
    if new is None:
        return lines + [f"{SAY}: new · this tree holds no deployer registry, so no [[entry]] row was written"]
    registry.write_bytes(new.encode("utf-8"))
    return lines + [f"{SAY}: new · added the [[entry]] row to {registry.relative_to(root).as_posix()}"]


# ------------------------------------------------------------------------------------------- fixture
#: every planted case and what it stages; the rows of `adopt-playbook.sh` hold the exit and the words each owes
PLANTS = {
    "unknown-key": "a top-level key no field names",
    "missing-required": "a key every kit carries, absent",
    "no-purpose": "a kit that says nothing of what it is for",
    "blank-purpose": "a purpose holding no word",
    "wrong-type": "a text where the field is a list",
    "no-descriptors": "an empty population",
    "unresolved-record": "a record kind no row names",
    "unresolved-policy": "a policy key no row names",
    "undeclared-policy": "a policy key the kit's code quotes, and `policies` leaves out",
    "declared-policy": "the same key, listed, beside a quoted key of one word",
    "undeclared-policy-lib": "that key in the code of a kit marked not installable",
    "no-registries": "both unresolvable members in a tree holding neither registry",
    "none-version": "`none` on a kit shipping one file",
    "none-no-files": "`none` on a kit shipping nothing",
    "lib-kept": "a kit marked not installable, with its reason and no file a target receives",
    "lib-landable": "that kit with an `engine` file row",
    "lib-no-reason": "that kit with no `why_not_installable`",
    "lib-gate-leg": "that kit with a `[[gate_leg]]` row",
    "undeclared-edge": "a sibling probed for and named nowhere",
    "resolved-edge": "the same probe, named in `resolves`",
    "stale-resolves": "a `resolves` member no call reaches",
    "requires-cycle": "two kits requiring each other, listed in order",
    "malformed-floor": "a floor declaration holding one number",
    "new-kit": "the factory's kit, graded",
    "new-taken": "the factory run twice on one name",
    "new-layer": "the factory given a layer no row holds",
    "new-name": "the factory given a name that is no tag segment",
    "new-purpose": "the factory given a blank purpose",
}


def build_kit_text(name, extra="", version='{ file = "part.py", pattern = "^V = " }'):
    """One fixture descriptor's text: a directory kit shipping `part.py`, `extra` its further top-level keys."""
    return (f'id = "{name}"\npurpose = "a fixture kit"\nhome = "{name}"\nscope = "repo"\nlayer = "layer.core"\nversion_from = {version}\n{extra}'
            '\n[[files]]\ninclude = ["**"]\nrole = "engine"\n\n[adopt]\nargv = []\n\n[check]\nnone = "fixture"\n')


def build_lib_text(plant):
    """The fixture's descriptor of a kit marked not installable, one of the `lib-` plants staged in it."""
    why = "" if plant == "lib-no-reason" else 'why_not_installable = "its primitives ship as inline copies"\n'
    role = "engine" if plant == "lib-landable" else "project-owned"
    leg = '\n[[gate_leg]]\nname = "fixture leg"\n' if plant == "lib-gate-leg" else ""
    return (f'id = "lib"\npurpose = "a fixture kit"\nhome = "lib"\nscope = "repo"\ninstallable = false\n{why}'
            f'version_from = {{ none = "it ships no byte" }}\n\n[[files]]\ninclude = "**"\nrole = "{role}"\n\n'
            f'[adopt]\nargv = []\n\n[check]\nnone = "fixture"\n{leg}')


def build_kit_fixture(top, plant):
    """Write a two-kit tree at this install's layout under `top`, `plant` staged on the kit `beta`, or on a third
    descriptor in the lib directory for a `lib-` plant, which `beta` then probes for undeclared."""
    _root, kit_rel, tool = read_layout(top)
    alpha = 'requires = ["beta"]\n' if plant == "requires-cycle" else 'records = ["note"]\npolicies = ["a.b"]\n'
    extra = {"unknown-key": 'gaurd = "x"\n', "wrong-type": 'requires = "alpha"\n', "undeclared-edge": "",
             "resolved-edge": 'resolves = ["alpha"]\n', "stale-resolves": 'resolves = ["alpha"]\n',
             "unresolved-record": 'records = ["no-such-record"]\n', "unresolved-policy": 'policies = ["no.such.key"]\n', "undeclared-policy": 'requires = ["alpha"]\n',
             "declared-policy": 'requires = ["alpha"]\npolicies = ["a.b"]\n',
             "no-registries": 'records = ["no-such-record"]\npolicies = ["no.such.key"]\n'}.get(plant, 'requires = ["alpha"]\n')
    beta = build_kit_text("beta", extra, *(['{ none = "x" }'] if plant in ("none-version", "none-no-files") else []))
    if plant == "missing-required":
        beta = beta.replace('scope = "repo"\n', "")
    if plant in ("no-purpose", "blank-purpose"):
        beta = beta.replace('purpose = "a fixture kit"\n', "" if plant == "no-purpose" else 'purpose = " "\n')
    if plant == "none-no-files":
        beta = beta.replace('role = "engine"', 'role = "project-owned"')
    part = "V = '1.0'\n"
    probe = "\n\ndef read_late(here):\n    return resolve_kit_dir('alpha', 'part.py', here)\n"
    policy = "\n\ndef read_late(root):\n    return read_policy_value(root, 'a.b'), {'word': 1}\n"
    files = {
        f"{tool}/alpha/kit.toml": build_kit_text("alpha", alpha),
        f"{tool}/alpha/part.py": part,
        f"{tool}/beta/kit.toml": beta,
        f"{tool}/beta/part.py": part + (probe if plant in ("undeclared-edge", "resolved-edge") else
                                        policy if plant in ("undeclared-policy", "declared-policy") else ""),
        f"{kit_rel}/layers.toml": '[[layer]]\ntag = "layer.core"\nkind = "core"\n',
        REGISTRY: ('[[entry]]\nid = "alpha"\ndescriptor = "{prefix}/alpha/kit.toml"\n\n'
                   '# the exemptions\n[[exempt]]\npath = "x"\nwhy = "y"\n'),
        derive_tool_rel(*REGISTRIES["records"][:2]): '[[record-kind]]\nname = "note"\n',
        derive_tool_rel(*REGISTRIES["policies"][:2]): '[[key]]\nname = "a.b"\n\n[[key]]\nname = "word"\n',
        derive_tool_rel("lib", "python-floor.txt"): "3\n" if plant == "malformed-floor" else "3.15\n",
    }
    if plant and plant.startswith("lib-"):
        files[derive_tool_rel("lib", "kit.toml")] = build_lib_text(plant)
        files[f"{tool}/beta/part.py"] = part + probe.replace("'alpha', 'part.py'", "'lib', 'python-floor.txt'")
    if plant == "undeclared-policy-lib":
        files[derive_tool_rel("lib", "kit.toml")] = build_lib_text("lib-kept")
        files[derive_tool_rel("lib", "reader.py")] = policy
    gone = {"no-registries": ("record-kinds.toml", "catalogue.toml"), "no-descriptors": ("kit.toml",)}.get(plant, ())
    for rel, text in files.items():
        if rel.rsplit("/", 1)[-1] in gone:
            continue
        p = pathlib.Path(top, rel)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))


def run_plant(top, plant):
    """The verb `plant` is about, over the fixture at `top`: -> (lines, exit), a refusal its exit 2."""
    lines = []
    try:
        build_kit_fixture(top, plant)
        if plant == "malformed-floor":
            return [f"{SAY}: floor {read_python_floor(top)}"], 0
        if plant == "requires-cycle":
            return render_list(top), 0
        if plant and plant.startswith("new-"):
            name = "Bad_Name" if plant == "new-name" else "fixture-kit"
            for _run in range(2 if plant == "new-taken" else 1):
                lines += write_tool_kit(top, name, "layer.nosuch" if plant == "new-layer" else "layer.core",
                                        " " if plant == "new-purpose" else "a fixture of the factory")
        more, code = check_kits(top)
        return lines + more, code
    except KitRefused as exc:
        return lines + [f"{SAY}: refused · {exc}"], 2


def run_fixture(plant):
    """`--fixture [--plant <case>]`: that case's lines and its own exit; with no plant, the control."""
    with build_scratch_dir(prefix="kit-factory-") as made:
        lines, code = run_plant(pathlib.Path(made), plant)
    return [f"{SAY}: fixture · {plant or 'none'} · {PLANTS.get(plant, 'the control')}", *lines], code


# ---------------------------------------------------------------------------------------------- verbs
def render_list(root):
    """`--list`: `<id> TAB <descriptor>` per kit, in install order."""
    return [f"{k['id']}\t{k['path']}" for k in read_kit_rows(root)]


def main(argv):
    try:
        if argv == ["--conform"]:
            lines, code = check_kits(read_layout()[0])
        elif argv == ["--list"]:
            lines, code = render_list(read_layout()[0]), 0
        elif argv == ["--floor"]:
            lines, code = [read_python_floor(read_layout()[0])], 0
        elif argv == ["--fixture"] or (argv[:2] == ["--fixture", "--plant"] and len(argv) == 3 and argv[2] in PLANTS):
            lines, code = run_fixture(argv[2] if len(argv) == 3 else None)
        elif len(argv) == 6 and argv[0] == "new" and sorted(argv[2:5:2]) == ["--layer", "--purpose"]:
            flags = dict(zip(argv[2::2], argv[3::2]))
            lines, code = write_tool_kit(read_layout()[0], argv[1], flags["--layer"], flags["--purpose"]), 0
        else:
            lines, code = [f"usage: {pathlib.Path(__file__).name} --conform | --list | --floor | --fixture [--plant <case>] | "
                           f"new <name> --layer <tag> --purpose <text>", f"{SAY}: the plants are {', '.join(PLANTS)}"], 2
    except (KitRefused, cl.Unreadable) as exc:
        lines, code = [f"{SAY}: refused · {exc}"], 2
    for line in lines:
        sys.stdout.buffer.write((line + "\n").encode("utf-8"))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
