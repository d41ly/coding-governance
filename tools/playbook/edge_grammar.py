"""edge_grammar — the edge-type registry's reader, the one edge parser, and the edge check over every site
(PLAY-dOrderedCharter-24, PLAY-dOrderedCharter-28).

    python edge_grammar.py --list
    python edge_grammar.py --parse <file>
    python edge_grammar.py --check [--base <rev>]
    python edge_grammar.py --cardinality [--registry]
    python edge_grammar.py --native-classes
    python edge_grammar.py --fixture --plant <case>

THE REGISTRY is `edges.toml` beside this file: one `[[edge]]` row per type of one closed set, with
`type`, `inverse`, `from`, `to`, `pin` (`none`, `tag` or `clause`), `status` (`declared` or `derived`)
and `declared-at`, and an optional `writer`, the one site that writes the type, so an edge of it read at
any other site is red. An inverse is derived from its row, never declared at a site. Its `[[trailer]]`
rows map each commit trailer key to the type it declares, so a key is registered once.

NATIVE IDS. `namespaces.toml`'s `[[native]]` rows register each native-id class: `class`, `owner`,
`pattern` (`<module>:<name>`, the memory-tree regex or grammar accessor that compiles it, never a second
regex) and `resolver` (`<module>:--<flag>`, a script whose lines are the members, or `<module>:<function>`).
A row's `from` and `to` may name a class beside the namespace words. `--native-classes`, read-only, prints
each row `read_native_classes` reads and compiles as `native<TAB><class><TAB><pattern><TAB><resolver><TAB><owner>`,
exit 0, or refuses exit 2 as every edge check does: the memory-tree kit's causes check reads the classes a
`Caused-by` may name through it (TOOL-dWellOiledMachine-27 S5).

THE GRAMMAR. At a Markdown site an edge is one line at column 0, `**Edges:** type=target[,target]`, one
line per type, outside code fences. A target holds no space, comma or bracket and is one address form:
`tag` (`TAG_RE`), `pinned-tag` (`<tag>@<hash8>`), `section` (`<tag>#<seg>`), `id` (a native id),
`id#tag` (`<id>#<seg>(.<seg>)*`) or `pinned-id` (`<id>@<hash8>`). A pinned tag is legal only on a row
whose `pin` is `tag` (`amends`, `supersedes`), a pinned id only on one whose `pin` is `clause`
(`carries-clause`, `caused-by`, `implements`); a final eight-hex run behind `:`, `/` or `=` is red, since a pin is written
`@<hash8>`.

THE SITES, one adapter each: a record's header (`check_header_edges` over memory-tree's one header
reader, `tree_lib.read_header_edges`: `**Serves:**` through `tree_lib.read_bindings`, and `Caused-by` and
`Made-by`, an untyped record's column-0 `**Caused-by:**` line, a typed record's `- **Caused-by:**` field,
a key given twice refused), a record's section (`**Edges:**`), an instruction unit's row (`edges`,
`scope`, `required-by`, `enforced-by`, read through the registry's `parse_unit_rows`), a leg row of the leg manifest
(`gate-legs.json`: its `tests` and `enforces` lists, sourced at its `tag`, TOOL-dWitnessedBar-22), code (a note's `refs=`, from the
`refs` field of the rows the memory-tree kit's `annotations.py index` prints, run as a process, its one parser of a note line,
TOOL-dLinkedLibrary-4 S10), four sites each read as JSON from a kit verb run as a process at the repository
root, never imported (TOOL-dLinkedLibrary-17): `annotation` (`annotations.py spans`: a note's span as
`part-of` to its tags, with its `end_line`, and a `gov:feature` anchor as `implements`), `class`
(`gotchas.py --front-matter`: a bug class's `from:` as one `found-by` edge to its review record stems),
`dossier` (codebase-map's `gen_map.py --dossiers`: each claimed key and attributed path as `part-of` its
feature; none where no codebase-map kit resolves) and `decision` (`row_grammar.py --decisions --json`: a
log row as `decides`), a verb exiting other than 0 or 1 an EdgeError, a commit's trailers
(the `[[trailer]]` table; a `serves` value is edges only when every target passes the grammar, and a
prose or `none` value is counted unread, never an edge and never a refusal), a work order's `gov:handoff` marker (`unit=` and `build=`) and a spec's
`**Carries:**` line (through `design_lib.parse_binding_lines`, its one parser).

RESOLUTION. A tag or section resolves through the tag index's `resolve_address`; a pinned tag when some
committed revision of its unit's text hashes to its pin (`derive_pin_hash`); a native id when its class's
resolver prints it; a pinned clause id when the clause's text in some committed revision of the design
view hashes to its pin (`derive_clause_hash`), the baseline's included.

CARDINALITY (TOOL-dTotalRecall-22). Every declared row carries `cardinality = { per-source, per-target }`,
each a positive integer or `many`. `--cardinality` counts every edge `read_tree_edges` reads with no base,
plus the build README relations `gen_build_index.py --print-relations` prints, each target's pin cut, per
source and per target through `design_lib.check_edge_bounds`, the one counter the as-built view's head rule
uses too; `--registry` also compares the kind registry's `cardinality` cells with the cells the bounds
derive. Its lines open `cardinality:`; it exits 1 on a violation, 0 with the counts read, 2 on an
unreadable registry or a failed `--print-relations`.

Every other line opens `edges:`. Exit 0 green, 1 red or a malformed edge line, 2 an unreadable registry.
What it does not check: an edge's source against its row's `from`, since no source namespace (record,
commit, act) is registered (an `id#tag` target resolves through memory-tree's `record_find.read_section`,
the reader `record show` runs, TOOL-dTotalRecall-9 S5);
an id whose class is not registered, `unarmed`, as is a tag whose registered namespace defines none; a `serves` target no spec defines, which check 21
reds, so `--check` counts it as unresolved and adds no second verdict; and two leg-row marks, each
`unarmed` and counted on an `edges: leg rows` line: a `tests` target whose namespace no registry row
holds, until its build registers it, and an `enforces` target of the rule-member form
`practice.<practice>.<rule>`, which the tag index holds no row for and `core meta-check` grades.
"""
import argparse
import importlib
import json
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import tomllib

KIT_DIR = pathlib.Path(os.path.abspath(__file__)).parent
if str(KIT_DIR) not in sys.path:
    sys.path.insert(0, str(KIT_DIR))

import tag_index as ti  # noqa: E402
import contextlib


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


EDGE_HEAD = "**Edges:**"
GRAMMAR = "`**Edges:** type=target[,target]`, one line per type"
EDGE_FIELDS = ("type", "inverse", "from", "to", "pin", "status", "declared-at")
NATIVE_FIELDS = ("class", "owner", "pattern", "resolver")
TYPE_RE = re.compile(r"[a-z][a-z0-9-]*")
_ID = r"[A-Za-z0-9][A-Za-z0-9_-]*"
_HASH8 = r"@[0-9a-f]{8}"
PIN_SEP = re.compile(r"[:/=][0-9a-f]{8}$")
# One pattern per address form, tried in order; group 1 is the tag whose first segment is its namespace.
FORMS = (
    ("tag", re.compile(rf"({ti.TAG_RE.pattern})")),
    ("pinned-tag", re.compile(rf"({ti.TAG_RE.pattern}){_HASH8}")),
    ("section", re.compile(rf"({ti.TAG_RE.pattern})#{ti.SEG}")),
    ("id", re.compile(_ID)),
    ("id#tag", re.compile(rf"{_ID}#{ti.SEG}(?:\.{ti.SEG})*")),
    ("pinned-id", re.compile(rf"{_ID}{_HASH8}")),
)
#: the pin word each pinned form needs on its row
PIN_OF = {"pinned-tag": "tag", "pinned-id": "clause"}
UNIT_FIELDS = (("scope", "instructs", False), ("required-by", "instructs", True), ("enforced-by", "enforces", True))
#: the leg manifest's file name, and the row keys its site reads as edges of the type each names
LEG_MANIFEST = "gate-legs.json"
LEG_EDGE_KEYS = ("tests", "enforces")
#: each leg-row mark's `edges: leg rows` wording, keyed by the edge type it marks
LEG_UNARMED = {"tests": "tests target(s) unarmed until their namespace is registered",
               "enforces": "enforces target(s) unarmed, practice rules core meta-check grades"}
#: TOOL-dTotalRecall-22 S1: the two ends a declared row's `cardinality` bounds, each a positive integer or `many`
CARDINALITY_ENDS = ("per-source", "per-target")
BOUND_RE = re.compile(r"[1-9][0-9]*")


class EdgeError(RuntimeError):
    """An unreadable or malformed registry: the CLI exits 2, since nothing was graded."""


class EdgeRefusal(ValueError):
    """One refusal naming every malformed edge line of a text."""


def read_toml_rows(path, table, label) -> list:
    path = pathlib.Path(path)
    try:
        return tomllib.loads(path.read_text(encoding="utf-8")).get(table) or []
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise EdgeError(f"the {label} {path.as_posix()} is unreadable: {exc}") from None


def parse_bound(value):
    """One end of a `cardinality`: an int for a positive integer (a TOML integer or its decimal string),
    `"many"` for `many`, None for anything else."""
    if value == "many":
        return "many"
    if isinstance(value, int) and not isinstance(value, bool):
        return value if value > 0 else None
    return int(value) if isinstance(value, str) and BOUND_RE.fullmatch(value) else None


def read_edge_types(path=None) -> dict:
    """`{type: row}` of the registry's `[[edge]]` rows, each carrying every field of EDGE_FIELDS, or
    EdgeError: a missing field, a `pin` or `status` outside its words, a type or inverse named twice, a
    declared row with no `cardinality` of exactly CARDINALITY_ENDS, each a positive integer or `many`, and
    a derived row carrying one (TOOL-dTotalRecall-22 S1)."""
    path = pathlib.Path(path or KIT_DIR / "edges.toml")
    types, words = {}, set()
    for i, row in enumerate(read_toml_rows(path, "edge", "edge registry"), 1):
        missing = [f for f in EDGE_FIELDS if not row.get(f)]
        if missing:
            raise EdgeError(f"{path.as_posix()}: edge row {i} lacks {', '.join(missing)}")
        if row["pin"] not in ("none", "tag", "clause") or row["status"] not in ("declared", "derived"):
            raise EdgeError(f"{path.as_posix()}: edge '{row['type']}' has pin '{row['pin']}' and status "
                            f"'{row['status']}': pin is none, tag or clause, status declared or derived")
        card = row.get("cardinality")
        if row["status"] == "derived" and card is not None:
            raise EdgeError(f"{path.as_posix()}: edge '{row['type']}' (row {i}) is derived and carries cardinality: "
                            "a derived type is never declared, so nothing counts it")
        if row["status"] == "declared" and not (
                isinstance(card, dict) and sorted(card) == sorted(CARDINALITY_ENDS)
                and all(parse_bound(card[end]) is not None for end in CARDINALITY_ENDS)):
            raise EdgeError(f"{path.as_posix()}: edge '{row['type']}' (row {i}) "
                            + ("lacks cardinality" if card is None else f"has cardinality {card!r}")
                            + ": a declared row carries cardinality = { per-source, per-target }, each a positive "
                              "integer or \"many\"")
        for word in (row["type"], row["inverse"]):
            if word in words:
                raise EdgeError(f"{path.as_posix()}: '{word}' is named twice as a type or an inverse")
            words.add(word)
        types[row["type"]] = row
    if not types:
        raise EdgeError(f"{path.as_posix()}: holds no [[edge]] row, which is never an empty set")
    return types


def read_trailer_keys(types, path=None) -> dict:
    """`{trailer key: type}` of the registry's typed `[[trailer]]` rows, or EdgeError: a key any two rows
    name, or a type the closed set does not hold. A row with no `type` registers a key that carries a
    value and no edge (TOOL-dDeclaredLoop-23 S2): it is passed over, so the commit adapter never sees it."""
    path = pathlib.Path(path or KIT_DIR / "edges.toml")
    keys, seen = {}, set()
    for i, row in enumerate(read_toml_rows(path, "trailer", "edge registry"), 1):
        key, kind = row.get("key"), row.get("type")
        if not key or key in seen or ("type" in row and kind not in types):
            raise EdgeError(f"{path.as_posix()}: trailer row {i} needs a key named once and a type of the set")
        seen.add(key)
        if "type" in row:
            keys[key] = kind
    return keys


def read_native_classes(path, root) -> dict:
    """`{class: row}` of the namespace registry's `[[native]]` rows, each with its compiled pattern under
    `re`, or EdgeError: a missing field, a class named twice, a pattern that names nothing."""
    path = pathlib.Path(path)
    ti.load_memory_tree()   # puts memory-tree on sys.path, where every pattern's module lives
    classes = {}
    for i, row in enumerate(read_toml_rows(path, "native", "namespace registry"), 1):
        missing = [f for f in NATIVE_FIELDS if not row.get(f)]
        if missing or row.get("class") in classes:
            raise EdgeError(f"{path.as_posix()}: native row {i} " + (f"lacks {', '.join(missing)}" if missing
                            else f"names the class '{row['class']}' twice"))
        mod, _, name = row["pattern"].partition(":")
        try:
            pat = getattr(importlib.import_module(mod), name)
        except (ImportError, AttributeError) as exc:
            raise EdgeError(f"{path.as_posix()}: native '{row['class']}' pattern {row['pattern']}: {exc}") from None
        if callable(pat):   # ponytail: a grammar accessor, `grammar_for(root).ID`; a third shape names its own read
            pat = pat(root).ID
        classes[row["class"]] = {**row, "re": re.compile(pat)}
    return classes


def derive_native_class(target, classes):
    """The class whose pattern matches `target`'s id, its pin and section cut off; None for none."""
    base = re.split(r"[@#]", target, maxsplit=1)[0]
    return next((c for c, row in classes.items() if row["re"].fullmatch(base)), None)


def read_native_members(row, root, conf) -> dict | None:
    """`{member: the row it prints}` of one class, from its resolver, or None where the class is not armed
    here (no id grammar installed, or the DESIGN_* keys blank)."""
    tree_lib, _ = ti.load_memory_tree()
    mod, _, name = row["resolver"].partition(":")
    if name.startswith("--"):
        script = pathlib.Path(tree_lib.__file__).parent / f"{mod}.py"
        p = subprocess.run([sys.executable, str(script), name], cwd=str(root), capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        if p.returncode == 3:
            return None
        if p.returncode:
            raise EdgeError(f"native '{row['class']}': {row['resolver']} exited {p.returncode}: {p.stdout[-300:]}")
        return {ln: f"{row['class']} {ln} (owner {row['owner']})" for ln in p.stdout.splitlines()
                if ln and not ln.startswith("#")}
    # ponytail: the one function resolver is read_design_view, which takes the conf's DESIGN_VIEW; a third
    # class whose resolver takes another argument names its call here
    view = (conf.get("DESIGN_VIEW") or "").strip()
    if not view:
        return None
    fn = getattr(importlib.import_module(mod), name)
    return {cid: f"{row['class']} {cid} · {build} · {text}" for build, cid, text, _h, _s in fn(view, str(root))}


def parse_edge_target(text):
    """`(form, ns)` of one target, `ns` the namespace of a tag form and None for an id form; or None
    when the target matches no address form."""
    for form, pat in FORMS:
        m = pat.fullmatch(text)
        if m:
            return form, (m.group(1).split(".")[0] if m.groups() else None)
    return None


def derive_target_fault(t):
    """Why one target fails the grammar, or None when it is well formed."""
    if not t:
        return "holds an empty target, a comma with no target beside it"
    if re.search(r"\s", t):
        return f"holds the target '{t}', and a target holds no space"
    if re.search(r"[][(){}<>]", t):
        return f"holds the target '{t}', and a target holds no bracket"
    if parse_edge_target(t) is not None:
        return None
    if PIN_SEP.search(t):
        return f"holds the target '{t}', and a pin is written `@<hash8>`"
    if "@" in t:
        return f"holds the target '{t}', whose pin hash is not eight hex digits"
    if "#" in t:
        return f"holds the target '{t}', a malformed section target: a section is written `<doc>#<seg>`"
    return f"holds the target '{t}', which matches no address form ({', '.join(f for f, _ in FORMS)})"


def parse_edge_lines(text, path) -> list[dict]:
    """Every edge line of `text`, `{path, line, type, targets, site}` each, in line order.

    Walks `tree_lib.unfenced_lines`, so a fenced line is never an edge. Every line opening with
    `**Edges:**` at column 0 that fails the grammar is collected, and one EdgeRefusal (a ValueError)
    names each `path:line`, the line and the grammar; a text ending inside an open fence is refused
    naming the fence's line."""
    tree_lib, _ = ti.load_memory_tree()
    edges, bad = [], []
    for n, line in tree_lib.unfenced_lines(text):
        if line is None:
            bad.append(f"{path}:{n}: a fence opens here and never closes, so every line after it would go unread")
            continue
        if not line.lstrip().startswith(EDGE_HEAD):
            continue
        shown = line.rstrip()
        if not line.startswith(EDGE_HEAD):   # an indented edge line is malformed, never passed over unread
            bad.append(f"{path}:{n}: `{shown}` is indented, and an edge line sits at column 0; the grammar is {GRAMMAR}")
            continue
        pair = shown[len(EDGE_HEAD):]
        kind, eq, rest = pair[1:].partition("=")
        targets = rest.split(",")
        why = None
        if not pair.startswith(" ") or not eq:
            why = "holds no `type=` pair"
        elif "=" in rest and not any(PIN_SEP.search(t) for t in targets):
            why = "carries a second `type=` pair, and a line holds one type"
        elif not TYPE_RE.fullmatch(kind):
            why = f"names the type '{kind}', which is no type word [a-z][a-z0-9-]*"
        else:
            why = next(filter(None, map(derive_target_fault, targets)), None)
        if why:
            bad.append(f"{path}:{n}: `{shown}` {why}; the grammar is {GRAMMAR}")
            continue
        edges.append({"path": path, "line": n, "type": kind, "targets": targets, "site": "section"})
    if bad:
        raise EdgeRefusal(f"edges: {path}: {len(bad)} edge line(s) refused:\n" + "\n".join(f"  {b}" for b in bad))
    return edges


# ------------------------------------------------------------------------------------------ the adapters

def read_section_edges(text, path) -> list[dict]:
    """A record section's `**Edges:**` lines, through the one parser."""
    return parse_edge_lines(text, path)


def check_header_edges(text, path, binding=None) -> list[dict]:
    """A record header's edges, read by memory-tree's one reader and graded by the one target grammar
    (TOOL-dTotalRecall-39 S1): `tree_lib.read_header_edges`, looked up on the module `load_memory_tree`
    returns at each call, so a wrap of that reader is the one this site reaches. `binding` is
    `tree_lib.read_bindings`' row for `path`, None for a text it did not read. The reader's ValueError on a
    key given twice is one EdgeRefusal, its message on the second line, the line the walk collects."""
    tree_lib, _ = ti.load_memory_tree()
    try:
        edges = tree_lib.read_header_edges(text, path, binding)
    except ValueError as exc:
        raise EdgeRefusal(f"edges: {path}: 1 header line(s) refused:\n  {exc}") from None
    return check_site_targets(edges, path)


def check_site_targets(edges, path) -> list[dict]:
    """`edges` whose every target is well formed, or one EdgeRefusal naming each that is not: a site
    read by its own adapter answers to the one target grammar too."""
    bad = [f"{e['path']}:{e['line']}: {e['type']} {why}" for e in edges
           for why in filter(None, map(derive_target_fault, e["targets"]))]
    if bad:
        raise EdgeRefusal(f"edges: {path}: {len(bad)} target(s) refused:\n" + "\n".join(f"  {b}" for b in bad))
    return edges


def read_carries_edges(text, path) -> list[dict]:
    """A spec's `**Carries:**` lines as `carries-clause` edges, read by `design_lib.parse_binding_lines`
    (its `CARRY`), the pin carried; a `node:` carry is no clause and no edge. Refuses as that reader does."""
    ti.load_memory_tree()
    import design_lib
    return [{"path": path, "line": b["line"], "type": "carries-clause", "site": "spec",
             "targets": [f"{b['clause']}@{b['hash']}" if b["hash"] else b["clause"]]}
            for b in design_lib.parse_binding_lines(text, path) if b["kind"] == "carries" and b["clause"]]


def read_unit_edges(text, path) -> list[dict]:
    """An instruction unit file's `[[unit]]` rows, read through the registry's `parse_unit_rows`: each row's
    `edges` list in the edge grammar, its `scope` as `instructs` targets, its `required-by` as the sources
    that instruct it and a list `enforced-by` as the sources that enforce it, the string `none — <why>`
    none. A row the reader cannot read and a malformed entry are each an EdgeRefusal line naming it."""
    from instruction_units import parse_unit_rows
    units, faults = parse_unit_rows(text, path)
    edges, bad = [], [str(f) for f in faults]
    for u in units:
        tag = u.tag or ""
        at = {"path": path, "line": u.line, "site": "unit"}
        for entry in u.edges:
            kind, _, rest = entry.partition("=")
            why = None if TYPE_RE.fullmatch(kind) and rest else "holds no `type=` pair"
            why = why or next(filter(None, map(derive_target_fault, rest.split(","))), None)
            if why:
                bad.append(f"{path}:{u.line}: unit {tag} edges entry '{entry}' {why}")
            else:
                edges.append({**at, "type": kind, "targets": rest.split(","), "source": tag})
        for field, kind, inbound in UNIT_FIELDS:
            vals = getattr(u, field.replace("-", "_"))
            for v in vals if isinstance(vals, tuple) else ():
                edges.append({**at, "type": kind, "targets": [tag] if inbound else [v],
                              "source": v if inbound else tag})
    if bad:
        raise EdgeRefusal(f"edges: {path}: {len(bad)} unit edge(s) refused:\n" + "\n".join(f"  {b}" for b in bad))
    return edges


def read_leg_edges(text, path) -> list[dict]:
    """The leg manifest's rows (TOOL-dWitnessedBar-22): per row, each of `tests` and `enforces` it carries
    non-empty as one edge sourced at the row's `tag` (never its `name`), at the line of the first
    `"tag": "<the tag>"` in `text`. A text that does not parse as JSON, a key that is not a list of
    strings, a row carrying either key with no `tag` and a malformed target are each a line of one
    EdgeRefusal. Reads no registry: `check_edges` marks the targets it leaves `unarmed`."""
    import json
    try:
        rows = json.loads(text)
    except ValueError as exc:
        raise EdgeRefusal(f"edges: {path}: 1 leg row(s) refused:\n  {path}:{getattr(exc, 'lineno', 1)}: "
                          f"does not parse as JSON: {getattr(exc, 'msg', exc)}") from None
    if not isinstance(rows, list):
        raise EdgeRefusal(f"edges: {path}: 1 leg row(s) refused:\n  {path}:1: holds a JSON {type(rows).__name__}, "
                          "not the list of leg rows")
    edges, bad = [], []
    for i, row in enumerate(rows, 1):
        keys = [k for k in LEG_EDGE_KEYS if isinstance(row, dict) and k in row]
        if not keys:
            continue
        tag, at = row.get("tag"), f"leg row {i} ({row.get('name', '?')})"
        m = re.search(rf'"tag"[ \t]*:[ \t]*{re.escape(json.dumps(tag))}', text) if isinstance(tag, str) and tag else None
        if m is None:
            bad.append(f"{path}:1: {at} carries {' and '.join(keys)} and no `tag` to source its edges at")
            continue
        n = text.count("\n", 0, m.start()) + 1
        for k in keys:
            vals = row[k]
            if not isinstance(vals, list) or not all(isinstance(v, str) for v in vals):
                bad.append(f"{path}:{n}: {at} {k} is {vals!r}, not a list of strings")
            elif vals:
                edges.append({"path": path, "line": n, "type": k, "targets": list(vals), "site": "leg", "source": tag})
    try:
        check_site_targets(edges, path)
    except EdgeRefusal as exc:
        bad += [ln.strip() for ln in str(exc).splitlines()[1:]]
    if bad:
        raise EdgeRefusal(f"edges: {path}: {len(bad)} leg row(s) refused:\n" + "\n".join(f"  {b}" for b in bad))
    return edges


def read_change_edges(text, path) -> list[dict]:
    """A change record's `Promoted-from` field as a `promoted-from` edge at `instructions.edit`, the site its
    row names as its one writer."""
    from instruction_units import read_change_fields
    fields = read_change_fields(text)
    if "Promoted-from" not in fields:
        return []
    n = next(i for i, ln in enumerate(text.splitlines(), 1) if ln.startswith("- **Promoted-from:**"))
    return check_site_targets([{"path": path, "line": n, "type": "promoted-from", "site": "instructions.edit",
                                "targets": [fields["Promoted-from"]], "source": fields.get("Unit", "")}], path)


def read_index_rows(root) -> list[dict]:
    """The rows the memory-tree kit's `annotations.py index` prints over the repository at `root`, run as a
    process found through the inline resolver and never imported, so its `parse_note_line` stays the one
    parser of a note line (TOOL-dLinkedLibrary-4 S10). EdgeError naming the kit where it does not resolve
    or the verb prints no row list."""
    from policy_value import resolve_kit_dir
    try:
        kit = resolve_kit_dir("memory-tree", "annotations.py", KIT_DIR)
    except LookupError as exc:
        raise EdgeError(f"a code note's refs= are read through the memory-tree kit's annotations.py: {exc}") from None
    p = subprocess.run([sys.executable, str(kit / "annotations.py"), "index"], cwd=str(root), capture_output=True,
                       stdin=subprocess.DEVNULL)
    try:
        rows = json.loads(p.stdout.decode("utf-8")) if p.returncode == 0 else None
    except ValueError:
        rows = None
    if not isinstance(rows, list):
        said = p.stderr.decode("utf-8", "replace").strip().splitlines()
        raise EdgeError(f"the memory-tree kit's annotations.py index exited {p.returncode}: "
                        f"{said[-1] if said else 'no row list printed'}")
    return rows


def read_verb_rows(root, kit, argv, env=None) -> list:
    """The JSON one kit verb prints, run as a process at `root` from `kit` and never imported: a list where
    its stdout opens one, else one object per line (TOOL-dLinkedLibrary-17). Read at exit 0 or 1; any other
    exit is an EdgeError naming the verb, and stdout at 0 or 1 that does not parse an EdgeRefusal naming it."""
    verb = " ".join(argv)
    p = subprocess.run([sys.executable, str(pathlib.Path(kit) / argv[0]), *argv[1:]], cwd=str(root),
                       capture_output=True, stdin=subprocess.DEVNULL, env=env)
    out = p.stdout.decode("utf-8", "replace")
    said = (p.stderr.decode("utf-8", "replace").strip() or out.strip()).splitlines()
    if p.returncode not in (0, 1):
        raise EdgeError(f"{verb} exited {p.returncode}: {said[-1] if said else 'no message'}")
    try:
        rows = json.loads(out) if out.lstrip().startswith("[") else [json.loads(ln) for ln in out.splitlines() if ln.strip()]
    except ValueError:
        rows = None
    if not isinstance(rows, list):
        raise EdgeRefusal(f"edges: {verb}: 1 verb output refused:\n  {verb} exited {p.returncode} and printed no JSON rows: "
                          f"{said[0] if said else 'nothing'}")
    return rows


def resolve_memory_tree_kit(anchor, site) -> pathlib.Path:
    """The memory-tree kit's directory holding `anchor`, found through the inline resolver; EdgeError naming
    the `site` that reads it where it does not resolve."""
    from policy_value import resolve_kit_dir
    try:
        return resolve_kit_dir("memory-tree", anchor, KIT_DIR)
    except LookupError as exc:
        raise EdgeError(f"the {site} site reads the memory-tree kit's {anchor}: {exc}") from None


def read_annotation_edges(root) -> list[dict]:
    """S1, the `annotation` site, over the rows memory-tree's `annotations.py spans` prints: each note with a
    span one `part-of` edge to its tags at the span's `line`, with its `end_line`; each `gov:feature`
    anchor one `implements` edge to its tag at its line, sourced at the definition it heads, else its path.
    A note with no span yields none, the span arm's red."""
    rows = read_verb_rows(root, resolve_memory_tree_kit("annotations.py", "annotation"), ["annotations.py", "spans"])
    edges = []
    for r in rows:
        if r["word"] == "note" and r["span"]:
            edges.append({"path": r["path"], "line": r["span"][0], "end_line": r["span"][1], "type": "part-of",
                          "targets": list(r["tags"]), "site": "annotation"})
        elif r["word"] == "feature":
            edges.append({"path": r["path"], "line": r["line"], "type": "implements", "targets": list(r["tags"]),
                          "site": "annotation", "source": r["key"] or r["path"]})
    return check_site_targets(edges, "annotations.py spans")


def read_class_edges(root) -> list[dict]:
    """S2, the `class` site, over the objects memory-tree's `gotchas.py --front-matter` prints: a class whose
    `from:` names review items one `found-by` edge at its `from:` line, sourced at `class.<name>`, its
    targets each distinct review record stem of its items in order, the finding id never a target; a
    `from:` reading `none — <reason>`, or none, yields none."""
    rows = read_verb_rows(root, resolve_memory_tree_kit("gotchas.py", "class"), ["gotchas.py", "--front-matter"])
    edges = []
    for r in rows:
        said = (r["from"] or "").strip()
        if not said or said.startswith("none"):
            continue
        stems = list(dict.fromkeys(s.strip().partition("#")[0] for s in said.split(",")))
        edges.append({"path": r["path"], "line": r["line"], "type": "found-by", "targets": stems, "site": "class",
                      "source": f"class.{r['name']}"})
    return check_site_targets(edges, "gotchas.py --front-matter")


def read_dossier_edges(root) -> list[dict]:
    """S3, the `dossier` site, over the objects codebase-map's `gen_map.py --dossiers` prints with
    `CODEBASE_MAP_ROOT` at `root`: each claimed key one `part-of` edge to `feature.<feature>` at the
    dossier's path, line 1, sourced at the key, and each attributed path one at that path, line 1. Its
    `decisions` yield none, since `decided-by` is a derived inverse. No codebase-map kit reads no dossier."""
    from policy_value import resolve_kit_dir
    try:
        kit = resolve_kit_dir("codebase-map", "gen_map.py", KIT_DIR)
    except LookupError:
        return []
    rows = read_verb_rows(root, kit, ["gen_map.py", "--dossiers"], env={**os.environ, "CODEBASE_MAP_ROOT": str(root)})
    edges = []
    for d in rows:
        at = {"type": "part-of", "targets": [f"feature.{d['feature']}"], "site": "dossier", "line": 1}
        edges += [{**at, "path": d["path"], "source": key} for keys in d["claims"].values() for key in keys]
        edges += [{**at, "path": path} for path in d["paths"]]
    return check_site_targets(edges, "gen_map.py --dossiers")


def read_decision_edges(root) -> list[dict]:
    """S3, the `decision` site, over the list memory-tree's `row_grammar.py --decisions --json` prints: each
    `log` row one `decides` edge at its path and line, sourced at its id, its targets its `decides` list.
    A refused target is that verb's red, never an edge; a `trailer` row is `read_trailer_edges`' own."""
    rows = read_verb_rows(root, resolve_memory_tree_kit("row_grammar.py", "decision"),
                          ["row_grammar.py", "--decisions", "--json"])
    return check_site_targets([{"path": r["path"], "line": r["line"], "type": "decides", "targets": list(r["decides"]),
                                "site": "decision", "source": r["id"]}
                               for r in rows if r.get("source") == "log" and r["decides"]],
                              "row_grammar.py --decisions --json")


#: TOOL-dLinkedLibrary-17: the four sites read over a kit verb, each `(root) -> edges`
VERB_SITES = (read_annotation_edges, read_class_edges, read_dossier_edges, read_decision_edges)


def read_note_refs(rows, path) -> list[dict]:
    """Each note's `refs=` at `path`, from the `refs` field of the index `rows`, its targets in the
    edge-target form graded by `derive_target_fault`, as the derived `cites` edges a note's references
    are. A row carrying a `rule` or a malformed target is an EdgeRefusal naming its line."""
    edges, bad = [], []
    for r in rows:
        if r["path"] != path or r["word"] != "note":
            continue
        if r["rule"]:
            bad.append(f"{path}:{r['line']}: {r['rule']}")
            continue
        why = next(filter(None, map(derive_target_fault, r["refs"])), None)
        if why:
            bad.append(f"{path}:{r['line']}: refs segment {why}")
        elif r["refs"]:
            edges.append({"path": path, "line": r["line"], "type": "cites", "targets": r["refs"], "site": "note"})
    if bad:
        raise EdgeRefusal(f"edges: {path}: {len(bad)} note line(s) refused:\n" + "\n".join(f"  {b}" for b in bad))
    return edges


def resolve_site_root(path, root=None) -> tuple:
    """`(repository top, path relative to it)` of a code site: `root` and `path` as given where a root is
    given, else the repository holding the file. EdgeError where none holds it, or where the file's own
    spelling sits outside it, as through a junction, since a note is read from the index of tracked files."""
    if root is not None:
        return pathlib.Path(root), pathlib.PurePath(path).as_posix()
    p = pathlib.Path(path).absolute()
    out = subprocess.run(["git", "-C", str(p.parent), "rev-parse", "--show-toplevel"], capture_output=True,
                         text=True, encoding="utf-8", errors="replace")
    if out.returncode != 0:
        raise EdgeError(f"{path} sits in no repository, and a code note is read from the index of tracked files")
    top = pathlib.Path(out.stdout.strip())
    rel = ti.derive_rel_path(p, top)
    if os.path.isabs(rel) or rel.split("/")[0] == "..":
        raise EdgeError(f"{rel} sits outside the repository {top.as_posix()}, and a code note is read from the index "
                        "of tracked files")
    return top, rel


def read_handoff_edges(text, path) -> list[dict]:
    """A work order's `gov:handoff` marker, read by the roles kit's `MARKER_RE`: its `unit=`, where it
    names one, and its `build=` as `serves` targets. Only the lines the roles kit's `read_unfenced_lines`
    yields are read, so a marker quoted inside a fence, handed content included, is no edge (TOOL-dBoundRoles-38 S4)."""
    lib = ti.load_roles_lib()
    edges = []
    for n, line in lib.read_unfenced_lines(text):
        m = lib.MARKER_RE.fullmatch(line) if line is not None else None
        if not m:
            continue
        targets = [t for t in (m.group("unit"), m.group("build")) if t != "-"]
        edges.append({"path": path, "line": n, "type": "serves", "targets": targets, "site": "work-order"})
    return check_site_targets(edges, path)


def read_trailer_edges(root, base, keys) -> tuple[list[dict], int]:
    """Every registered trailer of the commits in `base..HEAD`, one `git log`: `(edges, unread)`.
    `Decided:` is a `decides` edge to its commit, every other key its value's whitespace- or comma-split
    targets; a `serves` value whose every comma-split target `derive_target_fault` passes is edges, and `none`
    or a prose value, whose words hold a space, is counted in `unread`, never an edge or a refusal (PLAY-dOrderedCharter-49 S26)."""
    out = ti.read_git(root, "log", "--format=%H%x1f%(trailers:only,unfold)%x1e", f"{base}..HEAD")
    edges, unread = [], 0
    for chunk in out.split("\x1e"):
        sha, _, block = chunk.strip("\n").partition("\x1f")
        for n, line in enumerate(block.splitlines(), 1):
            key, sep, value = line.partition(": ")
            if not sep or key not in keys:
                continue
            at = {"path": f"commit {sha[:12]}", "line": n, "type": keys[key], "site": "commit", "key": key}
            targets = [t for t in re.split(r"[\s,]+", value.strip()) if t]
            if keys[key] == "decides":
                edges.append({**at, "targets": [sha], "source": value.strip()})
            elif keys[key] == "serves" and (value.strip() == "none" or any(map(derive_target_fault, (
                    t.strip() for t in value.strip().split(","))))):  # comma-split: prose holds a space
                unread += 1
            elif value.strip() != "none":
                edges.append({**at, "targets": targets})
    return check_site_targets(edges, f"{base}..HEAD"), unread


# ------------------------------------------------------------------------------------------ the checks

def check_edges(edges, types, namespaces, classes=None) -> list[str]:
    """The closed set's reds over parsed edges, one line each; `namespaces` the registry's rows, `classes`
    its native classes. An id target matching no class, where the row's `to` names a word no row
    registers yet, is noted `unarmed` on its edge rather than red; so, at the leg-row site, are a
    `tests` target whose namespace no row registers and an `enforces` target of the rule-member form
    `practice.<practice>.<rule>`, which `core meta-check` grades (TOOL-dWitnessedBar-22)."""
    classes = classes or {}
    registered = {r["ns"]: r["role"] for r in namespaces}
    inverses = {r["inverse"]: t for t, r in types.items()}
    reds = []
    for e in edges:
        at, kind = f"{e['path']}:{e['line']}", e["type"]
        row = types.get(kind)
        if row is None:
            reds.append(f"edges: {at} · {kind} · " + (
                f"is the inverse of {inverses[kind]}, derived from its row and never declared" if kind in inverses
                else "is no type of edges.toml's closed set"))
            continue
        if row["status"] == "derived" and e.get("site") != "note":
            reds.append(f"edges: {at} · {kind} · is derived ({row['declared-at']}), never declared")
            continue
        if row.get("writer") and e.get("site") != row["writer"]:
            reds.append(f"edges: {at} · {kind} · is written by {row['writer']} alone, its one writer "
                        f"({row['declared-at']}), never at a {e.get('site', 'section')} site")
            continue
        to = row["to"]
        for t in e["targets"]:
            form, ns = parse_edge_target(t)
            if form in PIN_OF and row["pin"] != PIN_OF[form]:
                reds.append(f"edges: {at} · {kind}={t} · pins a target, and {kind}'s row says pin = \"{row['pin']}\""
                            + (": a pin on a type whose row admits none" if row["pin"] == "none"
                               else f"; a {form} is legal only where pin = \"{PIN_OF[form]}\""))
            if ns is None:
                cls = derive_native_class(t, classes)
                ok = "any" in to or cls in to
                if not ok and cls is None and any(w not in registered and w not in classes for w in to
                                                  if w not in ("any", "selects")):
                    e.setdefault("unarmed", []).append(t)
                    ok = True
            else:
                ok = ns in registered and ("any" in to or ns in to or ("selects" in to and registered[ns] == "selects"))
                if e.get("site") == "leg" and form == "tag" and (
                        kind == "tests" and ns not in registered
                        or kind == "enforces" and ns == "practice" and t.count(".") == 2):
                    if t not in e.setdefault("unarmed", []):
                        e["unarmed"].append(t)
                    ok = True
            if not ok:
                reds.append(f"edges: {at} · {kind}={t} · is outside {kind}'s to [{', '.join(to)}]"
                            + ("" if ns is None or ns in registered else f"; namespace '{ns}' is not registered"))
    return reds


def derive_leg_unarmed(edges) -> list[str]:
    """One `edges: leg rows` line per leg-row mark `check_edges` left on `edges`, counted by the type it
    marks, for each kind whose count is not zero."""
    counts = dict.fromkeys(LEG_UNARMED, 0)
    for e in edges:
        if e.get("site") == "leg" and e["type"] in counts:
            counts[e["type"]] += len(e.get("unarmed", ()))
    return [f"edges: leg rows · {n} {LEG_UNARMED[k]}" for k, n in counts.items() if n]


def read_text_history(root, path, extract, digest) -> dict:
    """`{key: {hash}}` over every committed revision of `path` at `root`, one `git log` and one
    `tree_lib.read_blobs_at`: `extract(text)` yields `(key, body)` per revision, `digest(body)` its hash."""
    tree_lib, _ = ti.load_memory_tree()
    revs = ti.read_git(root, "log", "--format=%H", "--", path).split()
    out: dict = {}
    for text in tree_lib.read_blobs_at(str(root), [(r, path) for r in revs]).values():
        for key, body in extract(text) if text is not None else ():
            out.setdefault(key, set()).add(digest(body))
    return out


def derive_unit_texts(text):
    """`(tag, body)` of each readable `[[unit]]` row of a unit file, through the registry's
    `parse_unit_rows`: its header line to the next table's."""
    from instruction_units import parse_unit_rows
    for u in parse_unit_rows(text, "")[0]:
        if u.tag:
            yield u.tag, u.body


def derive_view_texts(text):
    """`(clause id, text)` of each row of one revision of the design view, through `design_lib.VIEW_ROW`."""
    import design_lib
    for ln in text.split("\n"):
        m = design_lib.VIEW_ROW.match(ln.rstrip("\r"))
        if m:
            yield m.group(2), m.group(3)


def build_resolve_context(root, ns_path) -> dict:
    """What `resolve_edge` reads, each part loaded on first use: the repository, its conf, the native
    classes and their members, the tag index and the design view's clause revisions."""
    ti.load_memory_tree()
    import design_lib
    root = pathlib.Path(root)
    return {"root": root, "ns_path": pathlib.Path(ns_path), "conf": design_lib.read_design_conf(root),
            "classes": read_native_classes(ns_path, root), "members": {}, "con": None, "armed": None,
            "history": {}}


def read_tag_rows(rc, address):
    """The index rows of one tag address. The namespace state is derived whenever the context holds none,
    on the connection opened here or on one the caller supplied with its view loaded (TOOL-aMendedHold-8)."""
    if rc["armed"] is None:
        ctx = ti.derive_context(rc["root"], rc["ns_path"])
        if rc["con"] is None:
            rc["con"] = ti.load_index(rc["root"])
            ti.load_view(rc["con"], rc["root"], ctx)
        rc["armed"] = ti.derive_namespace_state(rc["con"], ctx)
    return ti.resolve_address(rc["con"], address, "leaf")


def resolve_edge(target, rc) -> tuple[str, str]:
    """`(state, row or reason)` of one target: `resolved` with its target's row, `red` with why,
    `unresolved` for an id its class does not hold, `unarmed` for a form, class or namespace not armed here,
    a registered namespace no tag of the tree is defined in among them (TOOL-dTotalRecall-114 S27)."""
    import design_lib
    form, ns = parse_edge_target(target)
    base, _, pin = target.partition("@")
    if form == "id#tag":   # TOOL-dTotalRecall-9 S5: the one section reader `record show` runs
        ti.load_memory_tree()  # puts memory-tree, the finder's kit, on the path
        import record_find
        try:
            sec = record_find.read_section(rc["root"], target)
        except record_find.FindError as exc:
            return "red", str(exc)
        first = sec["text"].splitlines()[0] if sec["text"] else ""
        return "resolved", f"{target} · {sec['path']}:{sec['line']}-{sec['end_line']} · {first}"
    if ns is not None:
        rows = read_tag_rows(rc, base)
        if not rows and rc["armed"].get(ns) == 0:
            return "unarmed", f"the namespace {ns} defines no tag in this tree"
        if not rows:
            return "red", "resolves to no row of the tag index"
        r = rows[0]
        if form == "pinned-tag":
            key = ("unit", r["path"])
            if key not in rc["history"]:
                rc["history"][key] = read_text_history(rc["root"], r["path"], derive_unit_texts, design_lib.derive_pin_hash)
            hashes = rc["history"][key].get(base, set())
            if pin not in hashes:
                return "red", (f"pins {pin}, which matches no text in its unit's history "
                               f"({len(hashes)} revision hash(es) of {base} in {r['path']})")
        return "resolved", f"{r['tag']} · {r['path']}:{r['line']}-{r['end_line']} · {r['text'].splitlines()[0] if r['text'] else ''}"
    cls = derive_native_class(base, rc["classes"])
    if cls is None:
        return "unarmed", "no registered native class holds it"
    if cls not in rc["members"]:
        rc["members"][cls] = read_native_members(rc["classes"][cls], rc["root"], rc["conf"])
    members = rc["members"][cls]
    if members is None:
        return "unarmed", f"the class {cls} is not armed here"
    if base not in members:
        return "unresolved", f"the class {cls} holds no {base}"
    if form == "pinned-id":
        view = rc["conf"].get("DESIGN_VIEW", "").strip()
        if ("view", view) not in rc["history"]:
            rc["history"][("view", view)] = read_text_history(rc["root"], view, derive_view_texts,
                                                              design_lib.derive_clause_hash)
        hashes = rc["history"][("view", view)].get(base, set())
        if pin not in hashes:
            return "red", (f"pins {base}@{pin}, which matches no revision of its clause "
                           f"({len(hashes)} revision hash(es) of {base} in {view})")
    return "resolved", members[base]


def run_resolve(edges, rc, lenient=("serves",)) -> tuple[list, dict]:
    """Resolve every target of every edge: `(reds, counts)`, each red one line naming its site and line.
    An unresolved target is red, but on a type of `lenient`, where it is counted: a `serves` target no
    spec defines is check 21's verdict, never a second one here."""
    reds, counts = [], {"resolved": 0, "unresolved": 0, "unarmed": 0}
    for e in edges:
        for t in e["targets"]:
            if t in e.get("unarmed", ()):
                counts["unarmed"] += 1
                continue
            state, why = resolve_edge(t, rc)
            line = f"edges: {e['path']}:{e['line']} · {e['type']}={t} · {why}"
            if state == "unresolved" and e["type"] not in lenient:
                state = "red"
            if state == "red":
                reds.append(line)
            else:
                counts[state] += 1
                if state == "resolved" and rc.get("verbose"):
                    print(f"edges: resolved · {e['path']}:{e['line']} · {e['type']}={t} · {why}")
    return reds, counts


def read_tree_edges(root, base) -> tuple[list, list]:
    """Every edge of the tree at `root`: `(edges, refusals)`, the refusals one line per malformed line.
    Markdown under MEMORY_ROOT is read for headers, sections, carries, markers and a change record's field;
    every unit manifest
    `derive_manifest_kind` names for units; the leg manifest `derive_tool_rel` names for its rows; every
    non-Markdown file naming a note for its refs; each `VERB_SITES` reader, a note's span and anchor, a
    bug class's `from:`, a dossier's claims and paths and a decision row (TOOL-dLinkedLibrary-17); and the
    trailers of `base..HEAD`."""
    from instruction_units import CHANGE_RECORD_RE, derive_kit_prefix, derive_manifest_kind, derive_tool_rel
    tree_lib, _ = ti.load_memory_tree()
    import design_lib
    conf = design_lib.read_design_conf(root)
    m = conf.get("MEMORY_ROOT", "memory").strip().strip("/") or "memory"
    tracked = ti.read_git(root, "ls-files", "-z").split("\0")
    bindings = tree_lib.read_bindings(str(root), tracked, conf)
    spec_re = design_lib.build_spec_file_re(m)
    index = read_index_rows(root)
    notes = {r["path"] for r in index if r["word"] == "note"}
    prefix, legs = derive_kit_prefix(), derive_tool_rel(LEG_MANIFEST)
    edges, bad = [], []
    for rel in tracked:
        md = rel.endswith(".md") and rel.startswith(m + "/")
        unit = derive_manifest_kind(rel, prefix) is not None
        if not (md or unit or rel == legs or rel in notes):
            continue
        try:
            text = (root / rel).read_bytes().decode("utf-8").replace("\r\n", "\n")
        except (OSError, UnicodeDecodeError):
            continue
        try:
            if md:
                edges += check_header_edges(text, rel, bindings.get(rel))
                if EDGE_HEAD in text:   # a text holding no edge head hides no edge line, fenced or not
                    edges += read_section_edges(text, rel)
                if spec_re.fullmatch(rel):
                    edges += read_carries_edges(text, rel)
                if "gov:handoff" in text:
                    edges += read_handoff_edges(text, rel)
                if CHANGE_RECORD_RE.search(rel):
                    edges += read_change_edges(text, rel)
            elif unit:
                edges += read_unit_edges(text, rel)
            elif rel == legs:
                edges += read_leg_edges(text, rel)
            else:
                edges += read_note_refs(index, rel)
        except (EdgeRefusal, design_lib.DesignRefusal) as exc:
            bad += [ln.strip() for ln in str(exc).splitlines()[1:]]
    for site in VERB_SITES:
        try:
            edges += site(root)
        except EdgeRefusal as exc:
            bad += [ln.strip() for ln in str(exc).splitlines()[1:]]
    if base:
        edges += read_trailer_edges(root, base, read_trailer_keys(read_edge_types()))[0]
    return edges, bad


def run_check(root, base) -> int:
    """`--check`: every edge of the tree parsed, graded against the closed set and resolved; one line
    per red, one summary by type and by site."""
    root = pathlib.Path(root)
    why = ""
    if base is None:
        ti.load_memory_tree()
        from coverage_join import resolve_compare_base
        base, why = resolve_compare_base(root)
    if not base:
        print(f"edges: trailers · no base ({why}), so no commit trailer is read")
    types = read_edge_types()
    ns_path = KIT_DIR / "namespaces.toml"
    rc = build_resolve_context(root, ns_path)
    edges, reds = read_tree_edges(root, None)
    reds = [f"edges: refused · {r}" for r in reds]
    unread = 0
    if base:
        try:
            trailer_edges, unread = read_trailer_edges(root, base, read_trailer_keys(types))
            edges += trailer_edges
        except EdgeRefusal as exc:
            reds += [f"edges: refused · {ln.strip()}" for ln in str(exc).splitlines()[1:]]
    reds += check_edges(edges, types, ti.read_namespaces(ns_path), rc["classes"])
    try:
        r_reds, counts = run_resolve(edges, rc)
    finally:
        if rc["con"] is not None:
            rc["con"].close()
    reds += r_reds
    for r in reds:
        print(r)
    by_type, by_site = {}, {}
    for e in edges:
        by_type[e["type"]] = by_type.get(e["type"], 0) + 1
        by_site[e["site"]] = by_site.get(e["site"], 0) + 1
    print("edges: by type · " + ", ".join(f"{k} {v}" for k, v in sorted(by_type.items())))
    print("edges: by site · " + ", ".join(f"{k} {v}" for k, v in sorted(by_site.items())))
    trailers = {}
    for e in edges:
        if e["site"] == "commit":
            trailers[e["key"]] = trailers.get(e["key"], 0) + 1
    print(f"edges: trailers · {base[:12] if base else 'none'}..HEAD · "
          + (", ".join(f"{k}: {v}" for k, v in sorted(trailers.items())) or "none read")
          + f" · {unread} serves value(s) unread, prose or none")
    for line in derive_leg_unarmed(edges):
        print(line)
    print(f"edges: targets ·{counts['resolved']} resolved, {counts['unresolved']} serves unresolved "
          f"(check 21's verdict), {counts['unarmed']} unarmed")
    print(f"edges: {'RED' if reds else 'green'} · {len(edges)} edge(s), {len(reds)} red")
    return 1 if reds else 0


# ------------------------------------------------------------------------------------------ cardinality

def derive_edge_bounds(types) -> dict:
    """`{type: (per_source, per_target)}` of every declared row, each end an int or `"many"`, the bounds
    `design_lib.check_edge_bounds` counts against (TOOL-dTotalRecall-22 S5)."""
    return {t: tuple(parse_bound(r["cardinality"][end]) for end in CARDINALITY_ENDS)
            for t, r in types.items() if r["status"] == "declared"}


def derive_cardinality_cell(row, types) -> dict:
    """The `cardinality` cell a kind registry row mirrors (TOOL-dTotalRecall-22 §4 "The mirror"): each
    bounded type, one end not `many`, whose name equals a member of the row's `schema.fields` lower-cased,
    with its `edges.toml` bounds as strings; `{}` when its fields name none."""
    schema = row.get("schema") if isinstance(row.get("schema"), dict) else {}
    fields = {f.lower() for f in schema.get("fields") or () if isinstance(f, str)}
    return {t: {end: str(b) for end, b in zip(CARDINALITY_ENDS, bounds)}
            for t, bounds in derive_edge_bounds(types).items() if bounds != ("many", "many") and t in fields}


def check_cardinality_mirror(rows, types) -> list[str]:
    """The kind registry's `cardinality` cells against the cells `derive_cardinality_cell` derives from
    `edges.toml`, one red line each, naming the row, the type and both values: a cell that differs, a cell
    missing, and a cell on a row whose fields name no bounded type (TOOL-dTotalRecall-22 S2)."""
    reds = []
    for n, row in enumerate(rows, 1):
        name = row.get("name") or f"#{n}"
        want, have = derive_cardinality_cell(row, types), row.get("cardinality")
        at = f"cardinality: registry · {name} ·"
        if not want and have is not None:
            reds.append(f"{at} carries a cardinality cell, and its schema.fields name no bounded type of edges.toml")
            continue
        if want and not isinstance(have, dict):
            reds.append(f"{at} carries no cardinality cell, and edges.toml derives "
                        + ", ".join(f"{t} per-source \"{c['per-source']}\" per-target \"{c['per-target']}\""
                                    for t, c in want.items()))
            continue
        for t in sorted({*want, *(have or {})}):
            if t not in want:
                reds.append(f"{at} {t} is in its cell, and its schema.fields name no bounded {t}")
            elif not isinstance(have.get(t), dict):
                reds.append(f"{at} {t} is missing from its cell, which edges.toml bounds")
            else:
                for end in CARDINALITY_ENDS:
                    got = have[t].get(end)
                    if str(got) != want[t][end]:
                        reds.append(f"{at} {t} {end} is \"{got}\" here, \"{want[t][end]}\" in edges.toml")
    return reds


def read_relation_edges(root) -> list[dict]:
    """The build README relations (TOOL-dTotalRecall-6 S8), one edge per `<source slug> TAB <type> TAB
    <target> TAB <state>[ TAB <detail>]` line of memory-tree's `gen_build_index.py --print-relations` run
    at `root`, its source the slug and its site the build's `README.md`; EdgeError on a non-zero exit."""
    tree_lib, _ = ti.load_memory_tree()
    import design_lib
    m = design_lib.read_design_conf(root).get("MEMORY_ROOT", "memory").strip().strip("/") or "memory"
    script = pathlib.Path(tree_lib.__file__).parent / "gen_build_index.py"
    p = subprocess.run([sys.executable, str(script), "--print-relations"], cwd=str(root), capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    if p.returncode:
        raise EdgeError(f"gen_build_index.py --print-relations exited {p.returncode}: {(p.stderr or p.stdout)[-300:]}")
    edges = []
    for ln in p.stdout.splitlines():
        cells = ln.split("\t")
        if len(cells) >= 4:
            edges.append({"path": f"{m}/builds/{cells[0]}/README.md", "line": None, "type": cells[1],
                          "targets": [cells[2]], "site": "readme", "source": cells[0]})
    return edges


def check_edge_cardinality(root, registry=False) -> tuple[int, list[str]]:
    """`--cardinality [--registry]` (TOOL-dTotalRecall-22 S5): `(rc, lines)`. Every edge `read_tree_edges`
    reads at `root` with no base, and the README relations, each target's pin cut, counted per source and
    per target by `design_lib.check_edge_bounds` against `edges.toml`'s bounds; a source is the edge's
    file, a README edge's its slug. With `registry`, `check_cardinality_mirror` over the kind registry
    too. 1 with one line per violation, 0 with the counts read; EdgeError on an absent registry under
    `registry` or a failed `--print-relations`.
    What it does not check: two sources inside one file (unit rows, leg rows) count as one source, which
    no bounded type reaches; a line `read_tree_edges` refuses counts no edge and is not graded, the edges
    leg's red, but is printed with its record, `cardinality: refused · <refusal>` (TOOL-dTotalRecall-53 S12)."""
    tree_lib, _ = ti.load_memory_tree()
    import design_lib
    root = pathlib.Path(root)
    types = read_edge_types()
    bounds = derive_edge_bounds(types)
    edges, refused = read_tree_edges(root, None)
    edges += read_relation_edges(root)
    counted = [(e["type"], e["source"] if e["site"] == "readme" else e["path"], t.partition("@")[0],
                e["path"] if e["line"] is None else f"{e['path']}:{e['line']}")
               for e in edges if e["type"] in bounds for t in e["targets"]]
    violations = [f"cardinality: {v.type} per-{v.end} {v.bound} exceeded at {v.node} by "
                  + ", ".join(m[3] for m in v.members) for v in design_lib.check_edge_bounds(counted, bounds)]
    mirror, lines = [], list(violations)
    if registry:
        import record_kinds   # memory-tree's, on sys.path since load_memory_tree
        try:
            rows = record_kinds.read_record_kinds(root)
        except record_kinds.RecordKindsError as exc:
            raise EdgeError(f"--registry: {exc}") from None
        if rows is None:
            raise EdgeError(f"--registry: the kind registry is absent at {root.as_posix()}")
        mirror = check_cardinality_mirror(rows, types)
        cells = [r for r in rows if derive_cardinality_cell(r, types)]
        differ = {ln.split(" · ")[1] for ln in mirror}
        lines += mirror + [f"cardinality: registry · {len(cells)} kind(s) mirror a bounded type; {len(differ)} differ"]
    reds = len(violations) + len(mirror)
    lines += [f"cardinality: refused · {r}" for r in refused]   # S12: each refusal named with its record
    lines.append(f"cardinality: read {len(counted)} edges of {len({c[0] for c in counted})} types, {len(refused)} "
                 f"line(s) refused and not counted; {reds} violations")
    return (1 if reds else 0), lines


def check_native_classes(root, ns_path, slugs) -> tuple[list, list]:
    """The native classes for `gov_tag.py check`'s summary: `(reds, lines)`, one line per class naming its
    owner and its population; a class that resolves nothing is red, one not armed here says so. A class
    whose owner is none of the chain registry's `slugs` prints unarmed and runs no resolver
    (PLAY-dOrderedCharter-78 S4)."""
    ti.load_memory_tree()
    import design_lib
    conf = design_lib.read_design_conf(root)
    reds, lines = [], []
    try:
        classes = read_native_classes(ns_path, root)
    except EdgeError as exc:
        return [f"tags: native · {exc}"], []
    for cls, row in classes.items():
        if row["owner"] not in slugs:
            lines.append(f"tags: native · {cls} (owner {row['owner']}) · unarmed: no build of the chain registry")
            continue
        try:
            members = read_native_members(row, root, conf)
        except (EdgeError, design_lib.DesignRefusal) as exc:
            reds.append(f"tags: native · {cls} (owner {row['owner']}) · {exc}")
            continue
        if members is None:
            lines.append(f"tags: native · {cls} (owner {row['owner']}) · unarmed here")
        elif not members:
            reds.append(f"tags: native · {cls} (owner {row['owner']}) · resolves nothing through {row['resolver']}")
        else:
            lines.append(f"tags: native · {cls} (owner {row['owner']}) · {len(members)} members")
    return reds, lines


def derive_inverse_edges(edges, types=None) -> list[tuple]:
    """`(target, inverse, source)` for every target of every declared edge, `source` its `path:line`;
    derived from the registry row alone, never read from a site."""
    types = types if types is not None else read_edge_types()
    return [(t, types[e["type"]]["inverse"], f"{e['path']}:{e['line']}")
            for e in edges if e["type"] in types for t in e["targets"]]


def read_site_edges(path, text, root=None) -> list[dict]:
    """One file's edges by its kind: a leg manifest's rows, a code file's note refs from the index of the
    repository holding it (`root`, where given, with `path` relative to it), a Markdown file's header,
    sections and carries lines."""
    if pathlib.PurePath(str(path)).name == LEG_MANIFEST:
        return read_leg_edges(text, path)
    if not str(path).endswith(".md"):
        top, rel = resolve_site_root(path, root)
        return read_note_refs(read_index_rows(top), rel)
    return check_header_edges(text, path) + read_section_edges(text, path) + read_carries_edges(text, path)


def run_parse(path, text, ns_path=None, rc=None, root=None) -> int:
    """Parse, print each edge, then grade, and with `rc` resolve; 0 green, 1 red or refused."""
    ti.load_memory_tree()
    import design_lib
    ns_path = ns_path or KIT_DIR / "namespaces.toml"
    try:
        edges = read_site_edges(path, text, root)
    except (EdgeRefusal, design_lib.DesignRefusal) as exc:
        print(exc if isinstance(exc, EdgeRefusal) else f"edges: {exc}")
        return 1
    types = read_edge_types()
    for e in edges:
        print(f"edges: {e['path']}:{e['line']} · {e['type']} · {', '.join(e['targets'])}")
    classes = rc["classes"] if rc else read_native_classes(ns_path, resolve_repo_root())
    reds = check_edges(edges, types, ti.read_namespaces(ns_path), classes)
    if rc and not reds:
        rc["verbose"] = True
        reds, _counts = run_resolve(edges, rc, lenient=())
    for r in reds + derive_leg_unarmed(edges):
        print(r)
    if not reds:
        for target, inverse, source in derive_inverse_edges(edges, types):
            print(f"edges: inverse · {target} {inverse} {source}")
    print(f"edges: {len(edges)} edge(s), {len(reds)} red" if reds else f"edges: green · {len(edges)} edge(s)")
    return 1 if reds else 0


def resolve_repo_root() -> pathlib.Path:
    return pathlib.Path(ti.read_git(KIT_DIR, "rev-parse", "--show-toplevel").strip())


#: §4's plants: each the site's text, and the role of the `feature` row its fixture registry adds, None for no row
PLANTS = {
    "good-block": ("# Fixture\n\n## A heading\n\n**Edges:** implements=feature.x\n**Edges:** tests=kit.y,kit.z\n",
                   "describes"),
    "fenced-edge": ("# Fixture\n\n```text\n**Edges:** implements=feature.x\n```\n", None),
    "space-target": ("**Edges:** tests=kit.y kit.z\n**Edges:** tests=kit.y\n**Edges:** tests=kit.y, kit.z\n", None),
    "comma-in-pair": ("**Edges:** tests,implements=kit.y\n**Edges:** tests=kit.y\n**Edges:** tests=kit.y,,kit.z\n",
                      None),
    "bracket-target": ("**Edges:** tests=[kit.y]\n**Edges:** tests=kit.y\n**Edges:** tests=kit.y,kit.z]\n", None),
    "two-types-one-line": ("**Edges:** tests=kit.y tests=kit.z\n**Edges:** tests=kit.y\n"
                           "**Edges:** implements=kit.y · tests=kit.z\n", None),
    "no-equals": ("**Edges:** tests kit.y\n**Edges:** tests=kit.y\n**Edges:** tests\n", None),
    "unregistered-type": ("**Edges:** frobs=kit.x\n", None),
    "declared-inverse": ("**Edges:** implemented-by=kit.x\n", None),
    "declared-cites": ("**Edges:** cites=kit.x\n", None),
    "outside-to": ("**Edges:** layer=kit.x\n", None),
    "pin-on-none": ("**Edges:** part-of=kit.x@1a2b3c4d\n", None),
    "selector-registered": ("**Edges:** instructs=feature.x\n", "selects"),
    "selector-describes": ("**Edges:** instructs=feature.x\n", "describes"),
    # PLAY-dOrderedCharter-28 §4: the pin reds the parser and the closed set answer, and the malformed sites
    "promoted-elsewhere": ("# Fixture\n\n## [lesson] A record section\n\n**Edges:** promoted-from=unit.x\n", None),
    "pin-no-at": ("**Edges:** amends=practice.land:1a2b3c4d\n", None),
    "pin-bad-hash": ("**Edges:** amends=practice.land@1a2b3c\n", None),
    "pin-other-type": ("**Edges:** part-of=kit.x@1a2b3c4d\n", None),
    "bad-section": ("# Fixture\n\n## [x] A section\n\n**Edges:** implements=doc.build-method#\n", None),
    "bad-block": ("# Fixture\n\n## [x] A section\n\n**Edges:** tests=kit.y implements=kit.z\n", None),
    "bad-note-refs": ("# gov:note layer.memory — x → layer.memory refs=a b\n", None),
    # TOOL-dIndexedDesign-12 S8: a spec header's `implements` takes a pinned clause, a feature and a unit id; `tests` no pin
    "spec-implements-clause": ("# TOOL-dFix-3 — the fixture unit\n\n**Edges:** implements=cl-dFix-0001@1a2b3c4d\n"
                               "**Edges:** implements=feature.record-door,TOOL-dFix-2\n"
                               "**Edges:** tests=cl-dFix-0001@1a2b3c4d\n", None),
    # TOOL-dWitnessedBar-22 AC4: a leg row's `tests` target in a namespace the shipped registry does not hold
    "leg-unregistered": ('[{"name": "x y", "tag": "leg.x.y", "argv": ["true"], "tests": ["nowhere.x"]}]\n', None),
}
#: the parse plants whose site is not `site.md`, each its file name
PLANT_SITES = {"bad-note-refs": "site.py", "leg-unregistered": LEG_MANIFEST}
#: TOOL-dWitnessedBar-22's leg manifest for a resolve plant: one row, `TESTS` and `ENFORCES` its lists,
#: its `"tag"` on line 4; braces doubled for the `str.format` every resolve plant's text passes through
LEG_PLANT = ('[\n  {{\n    "name": "x y",\n    "tag": "leg.x.y",\n    "argv": ["true"],\n'
             '    "tests": TESTS,\n    "enforces": ENFORCES\n  }}\n]\n')
#: §4's plants that resolve, each its site's name and text over the fixture repository; `{unit}` is the
#: first revision's unit pin and `{clause}` the clause's baseline pin
RESOLVE_PLANTS = {
    "resolve-tag": ("site.md", "**Edges:** layer=layer.memory\n"),
    "resolve-pinned-tag": ("site.md", "**Edges:** amends=unit.x@{unit}\n"),
    "pin-no-text": ("site.md", "**Edges:** amends=unit.x@00000000\n"),
    "resolve-section": ("site.md", "**Edges:** part-of=doc.build-method#m5-recall-and-reuse\n"),
    "resolve-family": ("site.md", "**Edges:** serves=PLAY-dOrderedCharter-28\n"),
    "resolve-clause": ("site.md", "**Edges:** carries-clause=cl-dAlpha-0001\n"),
    "resolve-pinned-clause": ("spec.md", "# PLAY-dOrderedCharter-28 — x\n\n**Carries:** cl-dAlpha-0001@{clause} whole\n"),
    "clause-no-rev": ("spec.md", "# PLAY-dOrderedCharter-28 — x\n\n**Carries:** cl-dAlpha-0001@00000000 whole\n"),
    # TOOL-dWitnessedBar-22 AC3 and AC7: a leg row's two edges resolved, and a rule-member `enforces` target marked
    "leg-resolved": (LEG_MANIFEST, LEG_PLANT.replace("TESTS", '["layer.memory"]')
                     .replace("ENFORCES", '["practice.land"]')),
    "leg-rule-member": (LEG_MANIFEST, LEG_PLANT.replace("TESTS", "[]")
                        .replace("ENFORCES", '["practice.land", "practice.land.paths"]')),
    # TOOL-dTotalRecall-114 S27: a `tests` target in a registered namespace that defines no tag
    "leg-unarmed": (LEG_MANIFEST, LEG_PLANT.replace("TESTS", '["feature.x"]').replace("ENFORCES", "[]")),
}
#: PLAY-dOrderedCharter-49 S26: the commit plant's trailer values, each `(Pass: value, edges it yields)`; a prose
#: value and `none` are counted unread, an id is one edge
TRAILER_PLANT = (("the whole build", 0), ("none", 0), ("PLAY-dOrderedCharter-28", 1))
FIXTURE_VIEW = "| Build | Clause | Text | Since |\n|---|---|---|---|\n| dAlpha | `cl-dAlpha-0001` | {text} | {since} |\n"
FIXTURE_UNIT = '[[unit]]\ntag = "unit.x"\nhelp = "{help}"\n'


def build_edges_fixture(top, plant) -> tuple[pathlib.Path, pathlib.Path]:
    """`(site, registry)` under `top`: the plant's site text, and the shipped namespace registry with a
    `feature` row added where the plant names its role. The edge registry is the shipped file, unread
    and unwritten here. A code site is put under git, a repository initialised at `top` and the site
    added, since a note is read from the index of tracked files (TOOL-dLinkedLibrary-4 S10)."""
    from gov_tag import derive_fixture_row
    text, role = PLANTS[plant]
    top = pathlib.Path(top)
    site, reg = top / PLANT_SITES.get(plant, "site.md"), top / "namespaces.toml"
    site.write_text(text, encoding="utf-8", newline="")
    if site.suffix != ".md" and site.name != LEG_MANIFEST:
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        for argv in (("init", "-q"), ("add", site.name)):
            made = subprocess.run(["git", "-C", str(top), *argv], capture_output=True, text=True, encoding="utf-8",
                                  errors="replace", env=env)
            if made.returncode != 0:
                raise EdgeError(f"the code site's repository could not be made: git {' '.join(argv)}: {made.stderr.strip()}")
    extra = derive_fixture_row("feature", "fixture_tags:extract_declared", role) if role else ""
    reg.write_text((KIT_DIR / "namespaces.toml").read_text(encoding="utf-8") + extra, encoding="utf-8", newline="")
    return site, reg


def build_resolve_fixture(top, plant) -> tuple[pathlib.Path, pathlib.Path, pathlib.Path]:
    """`(root, site, registry)`: gov_tag's fixture repository, then a spec defining PLAY-dOrderedCharter-28,
    a guide, the unit `unit.x` and a one-clause design view, each committed, and a second commit moving the
    unit's text and the clause's under a deviation; the registry carries the unit row and the shipped native
    rows. The plant's site sits beside the repository, its pins the first revision's hashes."""
    import gov_tag
    ti.load_memory_tree()
    import design_lib
    top = pathlib.Path(top)
    root = gov_tag.build_tags_fixture(top, "none")
    shipped = (KIT_DIR / "namespaces.toml").read_text(encoding="utf-8")
    empty = gov_tag.derive_fixture_row("feature", "fixture_tags:extract_declared") if plant == "leg-unarmed" else ""
    reg = gov_tag.FIXTURE_REGISTRY + gov_tag.FIXTURE_UNIT_ROW + empty + "\n" + shipped[shipped.index("\n[[native]]") + 1:]
    unit1, clause1 = FIXTURE_UNIT.format(help="the first text"), "the alpha clause `x`"
    gov_tag.write_commit(root, {
        ".memory-tree.conf": 'MEMORY_ROOT=memory\nCHARTER="AGENTS.md"\nFAMILIES="playbook:PLAY"\n'
                             'DESIGN_VIEW="memory/view.md"\n',
        f"{gov_tag.FIXTURE_KIT}/namespaces.toml": reg,
        "memory/builds/dOrderedCharter/spec/2026-10-23-spec-PLAY-dOrderedCharter-28.md":
            "# PLAY-dOrderedCharter-28 — the fixture unit\n\n**Status:** OPEN · rev-1 · 2026-10-23\n",
        "memory/guides/BUILD-METHOD.md": gov_tag.GUIDE.replace("# Alpha", "# Build method"),
        "tools/kitx/instructions.toml": unit1,
        "memory/view.md": FIXTURE_VIEW.format(text=clause1, since="baseline"),
    }, "edges base")
    gov_tag.write_commit(root, {
        "tools/kitx/instructions.toml": FIXTURE_UNIT.format(help="the second text"),
        "memory/view.md": FIXTURE_VIEW.format(text="the alpha clause `x`, moved", since="deviation `dev-1`"),
    }, "edges deviation")
    name, text = RESOLVE_PLANTS[plant]
    site = top / name
    site.write_text(text.format(unit=design_lib.derive_pin_hash(unit1), clause=design_lib.derive_clause_hash(clause1)),
                    encoding="utf-8", newline="")
    return root, site, root / gov_tag.FIXTURE_KIT / "namespaces.toml"


def run_trailer_plant(top) -> int:
    """`prose-pass`: gov_tag's fixture repository, then one commit per `TRAILER_PLANT` value under a `Pass:`
    trailer; `read_trailer_edges` over them must read the id alone as an edge and count the other two
    unread, refusing nothing."""
    import gov_tag
    root = gov_tag.build_tags_fixture(pathlib.Path(top), "none")
    base = ti.read_git(root, "rev-parse", "HEAD").strip()
    for n, (value, _want) in enumerate(TRAILER_PLANT):
        gov_tag.write_commit(root, {f"memory/guides/T{n}.md": "# T\n"}, f"plant {n}\n\nPass: {value}")
    try:
        edges, unread = read_trailer_edges(root, base, read_trailer_keys(read_edge_types()))
    except EdgeRefusal as exc:
        print(f"edges: plant prose-pass · REFUSED, a prose value refused the read: {exc}")
        return 1
    targets = sorted(t for e in edges for t in e["targets"])
    ok = targets == ["PLAY-dOrderedCharter-28"] and unread == 2
    print(f"edges: plant prose-pass · edges {targets} · {unread} unread · {'as expected' if ok else 'NOT as expected'}")
    return 0 if ok else 1


#: TOOL-dTotalRecall-22 §7: the cardinality plants, and the record each branch of the merge plant adds, its
#: section's edge line on line 5
CARDINALITY_PLANTS = ("cardinality-missing", "cardinality-mirror", "cardinality-branch", "cardinality-merge",
                      "cardinality-refused")
CARDINALITY_RECORD = "# A record\n\n## [x] A section\n\n**Edges:** supersedes=PLAY-xDec-1\n"
#: TOOL-dTotalRecall-53 AC12: the refused plant's typed record, two bulleted `- **Caused-by:**` fields
CARDINALITY_REFUSED = "memory/builds/xAlpha/build/2026-11-22-build-PLAY-xAlpha-1-deviation-1.md"
CARDINALITY_REFUSED_TEXT = ("# PLAY-xAlpha-1 deviation 1 — a cause given twice\n\n**Serves:** deviation PLAY-xAlpha-1\n\n"
                            + "- **Caused-by:** PLAY-xAlpha-1\n" * 2)
#: the README each branch's build carries, since the README relations' reader refuses a build folder without one
CARDINALITY_README = ("---\nslug: {slug}\nopened: 2026-11-22\nids: PLAY-{slug}-1\nstatus: OPEN\n---\n\n# {slug}\n\n"
                      "<!-- gen:build-index -->\n<!-- /gen:build-index -->\n")


def run_cardinality_plant(top, plant) -> int:
    """One cardinality plant. `cardinality-missing`: a scratch copy of `edges.toml` with the key cut from
    the `part-of` row, read by `read_edge_types`, which must refuse naming it (2). `cardinality-mirror`:
    memory-tree's kind registry with the `deviation` row's `caused-by` per-source set to `many` in memory,
    which `check_cardinality_mirror` must red (1). `cardinality-branch` and `cardinality-merge`: gov_tag's
    fixture repository, one branch adding a record whose section supersedes PLAY-xDec-1, and for the merge a
    second branch adding another, merged clean; `check_edge_cardinality` at the tip (0 alone, 1 merged).
    `cardinality-refused` (TOOL-dTotalRecall-53 AC12): the branch plant beside a typed record carrying two
    bulleted `- **Caused-by:**` fields, which must print one refused line naming it, read no edge of it and
    finish: 0 with a PASS line, else 1."""
    top = pathlib.Path(top)
    if plant == "cardinality-missing":
        src = (KIT_DIR / "edges.toml").read_text(encoding="utf-8")
        cut = re.sub(r'(type = "part-of"\n(?:(?!\[\[).*\n)*?)cardinality = .*\n', r"\1", src, count=1)
        if cut == src:
            print("edges: plant cardinality-missing · NOT planted, the part-of row carries no cardinality line")
            return 1
        (top / "edges.toml").write_text(cut, encoding="utf-8", newline="")
        try:
            read_edge_types(top / "edges.toml")
        except EdgeError as exc:
            print(f"edges: plant cardinality-missing · refused · {exc}")
            return 2
        print("edges: plant cardinality-missing · NOT refused, a declared row read with no bound")
        return 1
    tree_lib, _ = ti.load_memory_tree()
    if plant == "cardinality-mirror":
        import record_kinds
        rows = record_kinds.read_record_kinds(pathlib.Path(tree_lib.__file__).parent, ".") or []
        row = next((r for r in rows if r.get("name") == "deviation"), {})
        cell = (row.get("cardinality") or {}).get("caused-by")
        if not isinstance(cell, dict):
            print("edges: plant cardinality-mirror · NOT planted, the deviation row carries no caused-by cell")
            return 2
        cell["per-source"] = "many"
        reds = check_cardinality_mirror(rows, read_edge_types())
        for r in reds:
            print(r)
        print(f"edges: plant cardinality-mirror · {len(reds)} red")
        return 1 if reds else 0
    import gov_tag
    from deviation_join import set_env_aside
    with set_env_aside(tree_lib.GIT_ENV_LEAKS):
        root = gov_tag.build_tags_fixture(top, "none")
        # a family and the stale-header waiver, empty: the README relations' reader refuses a tree without either
        gov_tag.write_commit(root, {".memory-tree.conf": 'MEMORY_ROOT=memory\nCHARTER="AGENTS.md"\nFAMILIES="playbook:PLAY"\n',
                                    "memory/project/stale-header-waiver.txt": "# empty\n"}, "cardinality base")
        for slug in ("xAlpha", "xBeta") if plant == "cardinality-merge" else ("xAlpha",):
            gov_tag.run_git(root, "checkout", "-q", "-b", slug.lower(), "main")
            files = {f"memory/builds/{slug}/README.md": CARDINALITY_README.format(slug=slug),
                     f"memory/builds/{slug}/build/2026-11-22-build-PLAY-{slug}-1-note.md": CARDINALITY_RECORD}
            if plant == "cardinality-refused":
                files[CARDINALITY_REFUSED] = CARDINALITY_REFUSED_TEXT
            gov_tag.write_commit(root, files, f"record {slug}")
        if plant == "cardinality-merge":
            gov_tag.run_git(root, "merge", "-q", "--no-edit", "xalpha")   # TagError on a conflict
            parents = gov_tag.run_git(root, "rev-list", "--parents", "-n", "1", "HEAD").split()
            print(f"edges: plant cardinality-merge · git merge was clean, HEAD a merge of {len(parents) - 1} parents")
        rc, lines = check_edge_cardinality(root)
        if plant == "cardinality-refused":   # S12: the refusal printed against its record, no edge of it counted
            edges, _refused = read_tree_edges(pathlib.Path(root), None)
            named = [ln for ln in lines if ln.startswith("cardinality: refused · ") and CARDINALITY_REFUSED in ln]
            mine = [e for e in edges if e["path"] == CARDINALITY_REFUSED]
            ok = rc == 0 and len(named) == 1 and not mine and lines[-1].startswith("cardinality: read ")
            lines.append(f"edges: plant cardinality-refused · {'PASS' if ok else 'FAIL'} · {len(named)} refused "
                         f"line(s) name {CARDINALITY_REFUSED}, {len(mine)} edge(s) of it read")
            rc = 0 if ok else 1
    for ln in lines:
        print(ln)
    return rc


#: every plant `--plant` admits, the argument parser's one list, which adopt-playbook.sh joins to its rows
#: (TOOL-dTotalRecall-121 S11)
FIXTURE_PLANTS = tuple(sorted({*PLANTS, *RESOLVE_PLANTS, *CARDINALITY_PLANTS, "prose-pass"}))


def run_fixture(plant) -> int:
    """One plant: a parse-and-grade plant over a scratch site, a resolve plant over a scratch repository, the
    trailer plant over one, or a cardinality plant; `edges.toml` must come out unchanged."""
    shipped = (KIT_DIR / "edges.toml").read_bytes()
    top = tempfile.mkdtemp(prefix="edges-")
    try:
        if plant in CARDINALITY_PLANTS:
            rc_ = run_cardinality_plant(top, plant)
        elif plant == "prose-pass":
            ti.load_memory_tree()
            from deviation_join import set_env_aside
            from tree_lib import GIT_ENV_LEAKS
            with set_env_aside(GIT_ENV_LEAKS):
                rc_ = run_trailer_plant(top)
        elif plant in RESOLVE_PLANTS:
            ti.load_memory_tree()  # PLAY-dOrderedCharter-69 S3: the caller's git variables aside for the plant
            from deviation_join import set_env_aside
            from tree_lib import GIT_ENV_LEAKS
            with set_env_aside(GIT_ENV_LEAKS):
                root, site, reg = build_resolve_fixture(top, plant)
                rc = build_resolve_context(root, reg)
                try:
                    rc_ = run_parse(site.name, site.read_text(encoding="utf-8"), reg, rc)
                finally:
                    if rc["con"] is not None:
                        rc["con"].close()
        else:
            site, reg = build_edges_fixture(top, plant)
            rc_ = run_parse(site.name, site.read_text(encoding="utf-8"), reg, root=top)
    finally:
        remove_tree(top)
    same = (KIT_DIR / "edges.toml").read_bytes() == shipped
    print("edges: edges.toml unchanged" if same else "edges: edges.toml CHANGED by the fixture")
    return rc_ if same else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="edge_grammar.py", description="the edge registry, the edge parser and the edge check")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--parse", metavar="FILE")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--base", metavar="REV")
    ap.add_argument("--fixture", action="store_true")
    ap.add_argument("--plant", choices=FIXTURE_PLANTS)
    ap.add_argument("--cardinality", action="store_true")
    ap.add_argument("--registry", action="store_true")
    ap.add_argument("--native-classes", action="store_true")
    a = ap.parse_args(argv)
    try:
        if a.native_classes:   # TOOL-dWellOiledMachine-27 S5: the rows, read and compiled, for a reader in another kit
            for c, row in read_native_classes(KIT_DIR / "namespaces.toml", resolve_repo_root()).items():
                print(f"native\t{c}\t{row['pattern']}\t{row['resolver']}\t{row['owner']}")
            return 0
        if a.cardinality:
            rc, lines = check_edge_cardinality(resolve_repo_root(), registry=a.registry)
            for ln in lines:
                print(ln)
            return rc
        if a.list:
            types = read_edge_types()
            for t, r in types.items():
                print(f"edges: {t} · inverse {r['inverse']} · from {', '.join(r['from'])} · to {', '.join(r['to'])}"
                      f" · pin {r['pin']} · {r['status']}" + (f" · writer {r['writer']}" if r.get("writer") else ""))
            derived = sum(r["status"] == "derived" for r in types.values())
            print(f"edges: {len(types)} types, {len(types) - derived} declared, {derived} derived")
            for key, kind in read_trailer_keys(types).items():
                print(f"edges: trailer {key}: · {kind}")
            return 0
        if a.parse:
            p = pathlib.Path(a.parse)
            try:
                text = p.read_bytes().decode("utf-8").replace("\r\n", "\n")
            except (OSError, UnicodeDecodeError) as exc:
                print(f"edges: refused · {a.parse} cannot be read: {exc}", file=sys.stderr)
                return 2
            return run_parse(a.parse, text)
        if a.check:
            return run_check(resolve_repo_root(), a.base)
        if a.fixture and a.plant:
            return run_fixture(a.plant)
        ap.error("--list, --parse <file>, --check [--base <rev>], --cardinality [--registry], --native-classes, or "
                 "--fixture --plant <case>")
    except (EdgeError, ti.TagError) as exc:
        print(f"edges: refused · {exc}", file=sys.stderr)
        return 2
    return 2


if __name__ == "__main__":
    sys.exit(main())
