#!/usr/bin/env python3
"""row_checks.py — the row checks over every registered kind (PLAY-dOrderedCharter-36).

`derive_row_composition` in `overlay_rows.py` calls `check_rows(schema, entries, rows, exclude, policy)`
after its edge loop, and a red refuses the composition. The schema is `read_kind_schema`'s, whose `decl`
carries each field's `ref`, `fixed-by` and `widens`, and whose `fixed-rows` maps a fixed row's tag to its
`fixed-by` sources, each source resolved by `overlay.check_fixed_sources` when the schema was read.

THE FIXED SET. A field is open when it declares `widens`, fixed otherwise: its `fixed-by` resolves, or it
declares neither and reads fixed by its undeclared class. An `amends` naming a fixed field as written,
whether or not gov's row ships it, an `amends` or `supersedes` of a fixed row, a `supersedes` changing or
dropping a fixed field, and an `instructions.exclude` entry naming a fixed row each refuse, naming the
row, the field where one applies and the sources; a refusal the classifier reads widening says so.

THE EXCLUSION WALK. An excluded tag another active row holds in a field whose `ref` role is `needs`,
`actor` or `grants` refuses, naming that row and the field; one a tag-valued policy key's members name
refuses, naming the key. `instructions.exclude` is never its own requirer. A ref field's member is read
as the tag it names by `derive_ref_tag` (TOOL-dBoundRoles-83): `role:<slot>` as `role.<slot>`, and a
leg's name, a trailing `?` aside, as its tag in the `legs` map `{name: tag}` the caller read from the
leg manifest; the refusal adds the member as spelled where it differs from the tag. A tag-valued policy
key's members are tags already and are compared as written.

THE CLASSIFIER. `derive_patch_class` reads one operation against gov's value from the field's declared
direction alone: `add` or `remove` on a set (the one equal to `widens` widens), a new value on a scalar
whose `widens` is an order, a later value widening. A value outside the order refuses; gov's own value
outside it ranks below every listed one. A scalar whose `widens` is a word of `SCALAR_DIRECTIONS` reads
by that word instead (TOOL-dBoundRoles-82): `rises-only` reads both values through `derive_number`, a
greater number widening and a lesser one or a value that is no number refusing, so the field may rise and
never fall; gov's own value that is no number ranks below every number. `changes` (TOOL-dBoundRoles-84,
the word TOOL-dWitnessedBar-28 S4 specs) reads every value other than gov's as widening, so the row checks
admit the patch and leave its judgement to the kind's own check. `derive_widenings` lists the operations
that widen.

THE FIELD CHECK (DEPL-dShippedRelease-10). `check_row_fields` grades rows against a schema whose fields
carry `type` and `required`, over any `[[field]]` file `overlay_rows.read_schema_file` reads: a key no field
names, an absent field `required = "every"`, and a value that is none of its field's types. A `type` is one
word of `FIELD_TYPES` or a list of them, since a descriptor's `toolchain` is a list in one kit and a table in
another. It grades the row's top level alone.
"""
from __future__ import annotations

import json
import os
import pathlib
import re
import sys

KIT_DIR = pathlib.Path(os.path.abspath(__file__)).parent
if str(KIT_DIR) not in sys.path:
    sys.path.insert(0, str(KIT_DIR))

import overlay as ov  # noqa: E402

SAY = "row-checks"
REF_ROLES = ("needs", "actor", "grants")
SCALAR_DIRECTIONS = ("rises-only", "changes")
POLICY_SELF = "instructions.exclude"
#: the words a field's `type` admits, each with its test; an empty list is both a `list` and `rows`
FIELD_TYPES = {
    "text": lambda v: isinstance(v, str),
    "bool": lambda v: isinstance(v, bool),
    "table": lambda v: isinstance(v, dict),
    "list": lambda v: isinstance(v, list) and not any(isinstance(x, dict) for x in v),
    "rows": lambda v: isinstance(v, list) and all(isinstance(x, dict) for x in v),
}
REQUIRED_WORDS = ("every", "optional")
#: one tag segment, the tag grammar's `seg`, spelled here since this module imports no `tag_index`
SEG_RE = re.compile(r"[a-z0-9][a-z0-9-]*")


def derive_set_value(value) -> list:
    """A field's members as a list: none for an absent field, one for a bare value."""
    if value is None:
        return []
    return list(value) if isinstance(value, list) else [value]


def derive_ref_tag(value, legs):
    """TOOL-dBoundRoles-83 S1: one member of a ref field read as the tag it names. A string
    `<seg>:<rest>`, `<seg>` one tag segment and `<rest>` holding no space, reads `<seg>.<rest>`; a string
    whose text before an optional trailing `?` is a key of `legs` (`{leg name: tag}`) reads that leg's
    tag; any other value reads as itself. It reads the member and never writes it."""
    if not isinstance(value, str):
        return value
    head, colon, rest = value.partition(":")
    if colon and SEG_RE.fullmatch(head) and rest and " " not in rest:
        return f"{head}.{rest}"
    name = value[:-1] if value.endswith("?") else value
    return (legs or {}).get(name, value)


def derive_entry_ops(schema, row, etype, gov_row) -> tuple:
    """`(named, ops)` of one edge's row as written: the fields it names, and each `(field, op, value)` it
    writes over gov's row, `op` `add`, `remove` or `set`. An `amends` names its `add` and `remove` tables'
    fields and its field keys; a `supersedes` names each field whose value differs from gov's. A set field
    written whole is its gained members' `add` and its lost members' `remove`."""
    fields, named, ops = schema["fields"], [], []
    if etype == "amends":
        for op in ("add", "remove"):
            for f, vals in (row.get(op) or {}).items():
                named.append(f)
                ops.append((f, op, derive_set_value(vals)))
        keys = [k for k in row if k in fields and k != "tag"]
    else:
        keys = [k for k in fields if k != "tag" and json.dumps(row.get(k), sort_keys=True) != json.dumps(
            gov_row.get(k), sort_keys=True)]
    for f in keys:
        named.append(f)
        if fields[f] == "set":
            new, old = derive_set_value(row.get(f)), derive_set_value(gov_row.get(f))
            ops += [(f, "add", [v for v in new if v not in old]), (f, "remove", [v for v in old if v not in new])]
        else:
            ops.append((f, "set", row.get(f)))
    return named, ops


def derive_number(value):
    """TOOL-dBoundRoles-82: `value` as an integer where it is one that is no boolean, or a string of ASCII
    decimal digits; None for any other value, which is no number."""
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, str) and value.isascii() and value.isdecimal():
        return int(value)
    return None


def derive_patch_class(decl, op, gov_value, value):
    """S5: `widens`, `narrows`, or None where the operation changes nothing: a set `op` moving no member
    gov's value lacks (`add`) or holds (`remove`), a scalar equal to gov's. ValueError for a scalar value
    outside the field's order; gov's value outside it ranks below every listed value (section 8 F8). A
    `rises-only` scalar (TOOL-dBoundRoles-82) compares `derive_number`'s reads: greater widens, equal is no
    operation, and a lesser value or one that is no number raises ValueError; gov's value that is no number
    ranks below every number. A `changes` scalar (TOOL-dBoundRoles-84) reads every value other than gov's
    as widening."""
    order = decl["widens"]
    if op in ("add", "remove"):
        held = derive_set_value(gov_value)
        if not [v for v in value if (v in held) == (op == "remove")]:
            return None
        return "widens" if op == order else "narrows"
    if value == gov_value:
        return None
    if order == "changes":
        return "widens"
    if order == "rises-only":
        new, old = derive_number(value), derive_number(gov_value)
        if new is None:
            raise ValueError(f"value {value!r} is no number, which a rises-only field holds")
        if old is not None and new == old:
            return None
        if old is not None and new < old:
            raise ValueError(f"value {value!r} is below gov's {gov_value!r}: a rises-only field is never lowered")
        return "widens"
    if value not in order:
        raise ValueError(f"value {value!r} is outside its order {', '.join(map(str, order))}")
    if gov_value not in order:
        return "widens"
    return "widens" if order.index(value) > order.index(gov_value) else "narrows"


def check_rows(schema, entries, rows, exclude, policy, legs=None) -> tuple:
    """S3 to S7 over one kind's composition. `entries` holds `(overlay row, edge type, gov's row, applied)`
    per pinned edge whose target gov ships; `rows` the composed rows; `exclude` the excluded tags; `policy`
    `{tag-valued key: [member]}`; `legs` `{leg name: tag}`, which `derive_ref_tag` folds a ref member by
    (TOOL-dBoundRoles-83), none folding no leg name. -> `(reds, checks)`, `checks` `{"operations": [...],
    "counts": {...}, "patches": [(overlay row, edge type, gov's row)]}`, a patch an entry that applied, unclassified,
    for a reader that asks the classifier itself (DEPL-dShippedRelease-29)."""
    decl, fixed_rows, reds, operations = schema["decl"], schema["fixed-rows"], [], []
    for row, etype, gov_row, applied in entries:
        otag, gtag = row.get("tag"), gov_row["tag"]
        named, ops = derive_entry_ops(schema, row, etype, gov_row)
        widened = []
        for f, op, value in ops:
            if decl.get(f, {}).get("widens") is None or (not applied and gtag not in fixed_rows):
                continue
            try:
                klass = derive_patch_class(decl[f], op, gov_row.get(f), value)
            except ValueError as exc:
                reds.append(f"{SAY}: red · widens · {otag} {etype} {gtag} · field {f} · {exc}")
                continue
            if klass is None:
                continue
            widened += [f] if klass == "widens" else []
            if applied:
                operations.append({"row": otag, "tag": gtag, "field": f, "op": op, "value": value,
                                   "gov": gov_row.get(f), "class": klass})
        if gtag in fixed_rows:
            wide = f" · a widening of {', '.join(sorted(set(widened)))}" if widened else ""
            reds.append(f"{SAY}: red · fixed · {otag} {etype} the fixed row {gtag}{wide} · fixed by "
                        f"{', '.join(fixed_rows[gtag])} · remedy: drop the row; gov's fixed rows take no change")
            continue
        for f in dict.fromkeys(named):
            if f in decl and decl[f].get("widens") is None:
                reds.append(f"{SAY}: red · fixed · {otag} {etype} {gtag} · field {f} · fixed by "
                            f"{', '.join(decl[f].get('fixed-by') or [ov.UNDECLARED])} · remedy: drop the field "
                            f"from the row")
    reds += [f"{SAY}: red · fixed · instructions.exclude lists the fixed row {tag} · fixed by "
             f"{', '.join(fixed_rows[tag])} · remedy: drop it from the set" for tag in sorted(exclude) if tag in fixed_rows]
    refs = {f: d["ref"] for f, d in decl.items() if d.get("ref") in REF_ROLES}
    for tag in sorted(exclude):
        for row in rows:
            reds += [f"{SAY}: red · exclude · instructions.exclude lists {tag}, which {row.get('tag')} still "
                     f"holds in its {refs[f]} field `{f}`" + (f" as `{m}`" if m != tag else "")
                     + f" · remedy: take {m} from that field, or drop the exclusion"
                     for f in refs for m in derive_set_value(row.get(f)) if derive_ref_tag(m, legs) == tag]
        reds += [f"{SAY}: red · exclude · instructions.exclude lists {tag}, which the policy key {key} names · "
                 f"remedy: take {tag} from {key}, or drop the exclusion"
                 for key, members in sorted(policy.items()) if key != POLICY_SELF and tag in members]
    counts = {"fixed": len(entries) + len(exclude), "classify": sum(1 for e in entries if e[3]),
              "exclude": len(rows) if exclude else 0, "policy": len(policy) if exclude else 0}
    return reds, {"operations": operations, "counts": counts,
                  "patches": [(row, etype, gov_row) for row, etype, gov_row, applied in entries if applied]}


def check_field_grammar(more) -> list:
    """The faults of a field's `type` and `required`, `more` holding whichever of the two its kind's schema
    admits: a `type` that is neither a word of FIELD_TYPES nor a non-empty list of them, and a `required`
    outside REQUIRED_WORDS."""
    out = []
    if "type" in more:
        words = derive_set_value(more["type"])
        if not words or any(w not in FIELD_TYPES for w in words):
            out.append(f"type {more['type']!r} is none of {', '.join(FIELD_TYPES)}, nor a list of them")
    if "required" in more and more["required"] not in REQUIRED_WORDS:
        out.append(f"required {more['required']!r} is none of {', '.join(REQUIRED_WORDS)}")
    return out


def check_row_fields(rows, schema, where) -> list:
    """DEPL-dShippedRelease-10 S1: `(arm, name, red)` per fault of `rows`, `{name: row}`, against `schema`,
    `read_schema_file`'s, whose `decl` carries each field's `type` and `required`. The arms are
    `unknown-key`, `required` and `type`; each red opens with `where` and the row's name."""
    decl, out = schema["decl"], []
    for name, row in rows.items():
        at = f"{where} {name}"
        out += [("unknown-key", name, f"{at} · key `{k}` is no field of {schema['path']} · remedy: declare it "
                                      f"there with its reader, or drop it") for k in row if k not in decl]
        for field, d in decl.items():
            if field not in row:
                if d.get("required") == "every":
                    out.append(("required", name, f"{at} · key `{field}` is absent, and every row carries it"))
            elif not any(FIELD_TYPES[w](row[field]) for w in derive_set_value(d.get("type"))):
                out.append(("type", name, f"{at} · key `{field}` is {type(row[field]).__name__} "
                                          f"{str(row[field])[:60]!r}, not {' or '.join(derive_set_value(d.get('type')))}"))
    return out


def derive_widenings(checks) -> list:
    """S6: every operation in `checks` whose class is `widens`, each with its row, field, operation and gov's value."""
    return [op for op in checks["operations"] if op["class"] == "widens"]
