#!/usr/bin/env python3
"""overlay_rows.py — the overlay's row mechanism for every registered kind (PLAY-dOrderedCharter-35).

THE ROWS. A kind the kinds register lists with a `schema` may hold repository rows in the overlay,
`.governance/instructions.toml`, as `[[<kind>]]` tables. `read_overlay_rows` reads them through the overlay's
one reader, `overlay.read_overlay`, and its `tables`, parsing no TOML itself; every row it returns carries
`origin = "repository"`, and a row typing `origin` is refused, as is a table naming no row kind or holding
no array of tables.

THE SCHEMA. `read_kind_schema` finds a kind's schema through `pins.read_row_kinds`, its `schema` path
`{prefix}`-relative, and reads the `[kind]` table's `name` and `owner-seat` and each `[[field]]` row's
`name` and `shape` (`set` or `scalar`). PLAY-dOrderedCharter-36 adds each field's `ref`, `fixed-by` and
`widens` and the `[[fixed-row]]` table, refusing an unknown key, a typed `class`, both class keys on one
field, a field whose `widens` declares no direction and every `fixed-by` source `check_fixed_sources` reds.
`read_schema_file` is its file half, which a kind no overlay row may name reads its own schema through,
with that kind's own field keys: `kit-schema.toml`, whose fields add `type` and `required`
(DEPL-dShippedRelease-10). The `schema` value is the text of the tree under check, an adopter's in an offer,
so `check_schema_path` refuses one that leaves that tree before either reader opens it (DEPL-dShippedRelease-24).
A scalar's `widens` is an order of values or a word of `row_checks.SCALAR_DIRECTIONS`: `rises-only`
(TOOL-dBoundRoles-82) lets a patch raise the field's number and never lower it, and `changes`
(TOOL-dBoundRoles-84) reads every value other than gov's as widening.

THE COMPOSITION. `derive_row_composition` runs `check_row_owners` (a tag holding `adopter` at the kind's
owner seat is the repository's: legal only on an overlay row, and an overlay row needs it), then:
`instructions.exclude`'s tags of the kind are absent (`excluded`); a `supersedes=<tag>@<hash8>` row
answers to gov's tag (`replaced`); an `amends=<tag>@<hash8>` row patches gov's row by `set_row_patch`,
`add` a set union, `remove` a set difference, a scalar a value (`amended`); each pin is walked by
`pins.derive_pin_state` over the rows' canonical forms (`derive_row_canon`): a semantic change behind it
is `stale` and `instructions.stale` acts, `order` and `warn` applying the patch over gov's new row,
`refuse` holding the composition; a renamed target re-points the edge, a split or ended one orphans it
(`orphaned`), the amendment held out and the replacement composing on its own. Rows with no edge join as
the repository's own. After the edge loop `row_checks.check_rows` reads every edge and the composed rows,
and its reds refuse before a `refuse` hold. It returns data and writes nothing.

ONE KIND AT HEAD (TOOL-dDeclaredLoop-24). `derive_kind_composition(root, kind, exclude, records)` is the one
per-kind body: the schema, gov's rows read at HEAD from the kind's namespace `source` through memory-tree's
`tree_lib.read_blobs_at`, the overlay's rows, the tag-valued policy and the leg manifest's names
(`read_leg_names`, TOOL-dBoundRoles-83) where an exclusion is set, and `derive_row_composition` under the
stale mode `order`. It answers None, before any read grades, where the
schema file is absent from `root`, so a target without the kit that ships it composes no row of the kind,
and where HEAD is unborn or holds no blob at the `source`, so a first install, its rows staged and not
committed, composes none either. `render_playbook.read_kind_rows` calls it per kind, over a commit of the
index where one is staged (DEPL-dShippedRelease-29).

THE SOURCE'S FORM (TOOL-dBoundRoles-81). `read_kind_source` reads a `source` holding no `*` or `?` as one
blob and a glob as every blob HEAD holds one segment under its directory that it matches, a glob matching
none unarmed. A namespace row may name `rows`, a `<module>:<function>` reader loaded as the tag index loads
an extractor and called `(kind, path, text)` once per blob for that blob's rows: `role` names the tag
index's `read_roles_rows`, the roles kit's `check_roles.py --print-rows` by subprocess, which turns a role
file's front matter and a `[[workflow]]` entry into rows tagged from their names. A row with no `rows` key
reads its blob's `[[<kind>]]` tables as before. A reader answering None leaves the kind unarmed naming it,
and one refusing a blob refuses the composition naming the blob's path.

    python overlay_rows.py compose --kind <kind> [--rows -]

composes the repository at the working directory and prints one JSON object: `rows`, `states`, `held`,
`stale`, `operations` (the row checks' classified patch operations) and `pins`, each gov row's eight-hex
pin over its canonical form. Exit 0; 1 with each red line of a refusal; 2 naming `unarmed` and the path
where the kind is not registered with a schema, its schema file is absent, HEAD holds no blob at its
`source` or none its glob matches, or its reader answers None, and on a usage error. `--rows -` reads a JSON array of rows on standard input, the rows the
scenarios a build was placed under activate (TOOL-dDeclaredLoop-27): each joins after the overlay's own
rows as the repository's, keeping its `source`, and meets every refusal an overlay row meets; a row that
is no object or types `origin` is refused, exit 1. Any other `--rows` value is a usage error. One more
element form rides the same array (TOOL-dDeclaredLoop-28): an object whose only key is `exclude`, holding
a tag, the exclusion a build applied in its own layer. Its tag joins `instructions.exclude`'s tags before
the composition runs, so it meets every check an `instructions.exclude` entry meets, and those refusals
name `instructions.exclude`.
"""
from __future__ import annotations

import fnmatch
import json
import os
import pathlib
import posixpath
import re
import sys
import tomllib
import types

sys.dont_write_bytecode = True

KIT_DIR = pathlib.Path(os.path.abspath(__file__)).parent
if str(KIT_DIR) not in sys.path:
    sys.path.insert(0, str(KIT_DIR))

import instruction_units as iu  # noqa: E402
import overlay as ov  # noqa: E402
import pins  # noqa: E402
import row_checks as rc  # noqa: E402

SAY = "overlay-rows"
ADOPTER = "adopter"
SHAPES = ("set", "scalar")
TOP_KEYS = ("kind", "field", "fixed-row")
KIND_KEYS = ("name", "owner-seat")
FIELD_KEYS = ("name", "shape", "ref", "fixed-by", "widens")
FIXED_ROW_KEYS = ("tag", "fixed-by")
PATCH_KEYS = ("add", "remove")
EDGE_KEYS = ("edges", *PATCH_KEYS)
DERIVED_KEYS = ("origin", "source")
STATES = ("unchanged", "amended", "replaced", "excluded", "stale", "orphaned")
HASH8 = re.compile(r"[0-9a-f]{8}")


def check_reds(reds):
    """Raise one OverlayRefused naming every red, where there is one."""
    if reds:
        raise ov.OverlayRefused(1, "\n".join(reds))


def check_schema_keys(where, table, allowed) -> list:
    """One red per key of `table` outside `allowed`, a typed `class` named as the derived class it is."""
    return [f"{where} · key `class` is derived from `fixed-by` and `widens`, never typed · remedy: drop it"
            if k == "class" else f"{where} · key `{k}` is no schema key here: {', '.join(allowed)}"
            for k in table if k not in allowed]


def check_schema_sources(where, sources, root) -> list:
    """PLAY-dOrderedCharter-36 S2: a `fixed-by` list's reds, `overlay.check_fixed_sources`'s for it."""
    if sources is not None and not isinstance(sources, list):
        return [f"{where} · fixed-by {sources!r} is no list of sources"]
    return [f"{where} · {r.split(' · ', 1)[1]}" for r in ov.check_fixed_sources(sources or [], root)]


def read_field_decl(where, shape, field, root, field_keys=FIELD_KEYS) -> tuple:
    """PLAY-dOrderedCharter-36 S1, S2, S5: `(decl, reds)`, the field's `ref`, `fixed-by` and `widens`. A
    `ref` outside the three roles, both class keys, a set's `widens` not `add` or `remove`, a scalar's
    neither an order of two or more distinct values nor a word of `row_checks.SCALAR_DIRECTIONS`
    (`rises-only`, TOOL-dBoundRoles-82; `changes`, TOOL-dBoundRoles-84), and every `fixed-by` red refuse,
    naming `where`. A key `field_keys` adds to FIELD_KEYS, `type` or `required`, joins the declaration, its
    value one `row_checks.check_field_grammar` admits (DEPL-dShippedRelease-10)."""
    ref, by, widens = field.get("ref"), field.get("fixed-by"), field.get("widens")
    reds = check_schema_keys(where, field, field_keys)
    more = {k: field.get(k) for k in field_keys if k not in FIELD_KEYS}
    reds += [f"{where} · {why}" for why in rc.check_field_grammar(more)]
    if ref is not None and ref not in rc.REF_ROLES:
        reds.append(f"{where} · ref {ref!r} is none of {', '.join(rc.REF_ROLES)}")
    if by is not None and widens is not None:
        reds.append(f"{where} · declares both `fixed-by` and `widens`, two answers to its class · remedy: keep one")
    elif widens is not None and shape == "set" and widens not in PATCH_KEYS:
        reds.append(f"{where} · widens {widens!r} declares no direction: a set widens by add or remove")
    elif widens is not None and shape == "scalar" and widens not in rc.SCALAR_DIRECTIONS and (
            not isinstance(widens, list) or len(widens) < 2 or len({json.dumps(v) for v in widens}) != len(widens)):
        reds.append(f"{where} · widens {widens!r} declares no direction: a scalar widens along an order of at "
                    f"least two distinct values, or by one of {', '.join(rc.SCALAR_DIRECTIONS)}")
    elif by is not None:
        reds += check_schema_sources(where, by, root)
    return {"ref": ref, "fixed-by": by, "widens": widens, **more}, reds


def read_kind_schema(root, kind) -> dict:
    """S10: `{name, owner-seat, fields: {name: shape}, decl, fixed-rows, path}` of `kind`'s row schema,
    found through the kinds register under `root`, `decl` `{field: {ref, fixed-by, widens}}` and
    `fixed-rows` `{tag: [source]}` (PLAY-dOrderedCharter-36); one OverlayRefused naming the schema file and
    each fault."""
    from tag_index import resolve_prefix_token
    row = next((r for r in pins.read_row_kinds(root) if r.get("tag") == f"kind.{kind}"), None)
    if row is None:
        check_reds([f"{SAY}: red · kind {kind} · the kinds register lists no such kind with a `schema`"])
    return read_schema_file(root, resolve_prefix_token(row["schema"], iu.derive_kit_prefix()), kind, FIELD_KEYS)


def check_schema_path(root, rel, kind):
    """One OverlayRefused naming `rel` where it leaves the tree at `root`: an absolute path, a `..` that climbs out, or a
    link out of it. The text alone is graded first, so a network path is never opened, and a `\\` reads as a
    separator on every host."""
    flat = posixpath.normpath(rel.replace("\\", "/"))
    if flat.split("/")[0] == ".." or pathlib.PureWindowsPath(flat).anchor or \
            not (pathlib.Path(root) / rel).resolve().is_relative_to(pathlib.Path(root).resolve()):
        check_reds([f"{SAY}: red · kind {kind} · schema {rel!r} leaves the repository, so it is not read · remedy: "
                    f"name a file of this repository"])


def read_schema_file(root, rel, kind, field_keys, seat_owed=True) -> dict:
    """The file half of `read_kind_schema` (DEPL-dShippedRelease-10 S1): the schema of `kind` at `rel` under
    `root`, each `[[field]]` row's keys bound by `field_keys`, refused as that reader refuses. `seat_owed`
    False is a kind no overlay row may name, whose `[kind]` table owes no `owner-seat`."""
    check_schema_path(root, rel, kind)
    path = pathlib.Path(root) / rel
    try:
        doc = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        check_reds([f"{SAY}: red · {rel} · the schema of {kind} is unreadable: {exc}"])
    head, fields, decl, fixed_rows = doc.get("kind"), {}, {}, {}
    reds = check_schema_keys(f"{SAY}: red · {rel}", doc, TOP_KEYS)
    reds += check_schema_keys(f"{SAY}: red · {rel} · [kind]", head, KIND_KEYS) if isinstance(head, dict) else []
    seat = head.get("owner-seat") if isinstance(head, dict) else None
    if not isinstance(head, dict):
        reds.append(f"{SAY}: red · {rel} · [kind] · the table is missing")
    elif head.get("name") != kind:
        reds.append(f"{SAY}: red · {rel} · [kind] name · {head.get('name')!r} is not the kind {kind}")
    seats = seat if isinstance(seat, list) and seat else [seat]
    if isinstance(head, dict) and (seat_owed or seat is not None) and any(type(s) is not int or s < 1 for s in seats):
        reds.append(f"{SAY}: red · {rel} · [kind] owner-seat · {seat!r} is no positive integer nor a non-empty "
                    f"list of them")
    rows = doc.get("field") or []
    for i, f in enumerate(rows if isinstance(rows, list) else [rows], 1):
        name = f.get("name") if isinstance(f, dict) else None
        shape = f.get("shape") if isinstance(f, dict) else None
        if not isinstance(name, str) or not name:
            reds.append(f"{SAY}: red · {rel} · [[field]] row {i} · names no field")
        elif name in fields:
            reds.append(f"{SAY}: red · {rel} · field {name} · is declared twice")
        elif shape not in SHAPES:
            reds.append(f"{SAY}: red · {rel} · field {name} · shape {shape!r} is neither set nor scalar")
        else:
            fields[name] = shape
            decl[name], more = read_field_decl(f"{SAY}: red · {rel} · field {name}", shape, f, root, field_keys)
            reds += more
    pinned = doc.get("fixed-row") or []
    for i, r in enumerate(pinned if isinstance(pinned, list) else [pinned], 1):
        tag = r.get("tag") if isinstance(r, dict) else None
        where = f"{SAY}: red · {rel} · [[fixed-row]] {tag or i}"
        if not isinstance(tag, str) or not tag:
            reds.append(f"{where} · names no row tag")
        elif tag in fixed_rows:
            reds.append(f"{where} · is declared twice")
        else:
            reds += check_schema_keys(where, r, FIXED_ROW_KEYS)
            more = check_schema_sources(where, r.get("fixed-by"), root)
            reds += more
            fixed_rows[tag] = [] if more else list(r["fixed-by"])
    check_reds(reds)
    return {"name": kind, "owner-seat": seat, "fields": fields, "decl": decl, "fixed-rows": fixed_rows, "path": rel}


def read_overlay_rows(root, candidate=None) -> dict:
    """S1: `{kind: [row]}` of the overlay's row tables at HEAD, or of `candidate`'s text in its place
    (DEPL-dShippedRelease-28), each row's `origin` the repository."""
    kinds = {r["tag"].partition(".")[2] for r in pins.read_row_kinds(root) if isinstance(r.get("tag"), str)}
    out, reds = {}, []
    for name, value in ov.read_overlay(root, candidate).tables.items():
        if name not in kinds:
            reds.append(f"{SAY}: red · {iu.OVERLAY} · [[{name}]] · names no kind the kinds register lists with "
                        f"a `schema` · remedy: register the kind's schema, or drop the table")
        elif not isinstance(value, list) or not all(isinstance(r, dict) for r in value):
            reds.append(f"{SAY}: red · {iu.OVERLAY} · {name} · is no array of [[{name}]] tables")
        else:
            for i, row in enumerate(value, 1):
                if "origin" in row:
                    reds.append(f"{SAY}: red · {iu.OVERLAY} · [[{name}]] row {i} ({row.get('tag')}) · types "
                                f"`origin`, which is derived from the file it is read from · remedy: drop the key")
                out.setdefault(name, []).append({**row, "origin": ov.ORIGIN, "source": iu.OVERLAY})
    check_reds(reds)
    return out


def check_row_owners(schema, rows) -> list:
    """S2, the `owned` clause over the rows the composer holds: `adopter` at one of the schema's owner seats
    on an overlay row and at none of them on any other, the seat an integer or a list of them
    (TOOL-dDeclaredLoop-25). -> one red per row, naming `owned`, the tag and its file."""
    seat, reds = schema["owner-seat"], []
    seats = seat if isinstance(seat, list) else [seat]
    for row in rows:
        tag = str(row.get("tag") or "")
        parts = tag.split(".")
        held = any(len(parts) > s and parts[s] == ADOPTER for s in seats)
        mine = row.get("origin") == ov.ORIGIN
        if mine and not held:
            where = " or ".join(str(s) for s in seats)
            reds.append(f"{SAY}: red · owned · {tag} · {row.get('source')} · a repository row's tag holds no "
                        f"`{ADOPTER}` at segment {where} · remedy: tag it {parts[0]}.{ADOPTER}.<name>")
        elif not mine and held:
            reds.append(f"{SAY}: red · owned · {tag} · {row.get('source')} · gov's pack ships a tag holding the "
                        f"repository's `{ADOPTER}` seat")
    return reds


def derive_row_canon(schema, row) -> str:
    """The row's canonical form: JSON, keys sorted, set fields sorted, strings folded by the pin
    normaliser's whitespace rule, the edge and patch keys and the derived ones left out."""
    def derive_folded_value(value, shape):
        if isinstance(value, str):
            return pins.derive_folded_text(value)
        if isinstance(value, list):
            got = [derive_folded_value(v, None) for v in value]
            return sorted(got, key=json.dumps) if shape == "set" else got
        if isinstance(value, dict):
            return {k: derive_folded_value(v, None) for k, v in value.items()}
        return value
    fields = schema["fields"]
    body = {k: derive_folded_value(v, fields.get(k)) for k, v in row.items() if k not in EDGE_KEYS + DERIVED_KEYS}
    return json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def set_row_patch(schema, gov_row, patch) -> tuple:
    """S3: `(row, why)`: gov's row with `patch`'s `add` unioned, `remove` taken away and scalars set, every
    other field gov's; `why` names a patched field gov's row lacks, the patch then held and `row` gov's."""
    lacking = [f for k in PATCH_KEYS for f in (patch.get(k) or {}) if f not in gov_row]
    lacking += [k for k in patch if k in schema["fields"] and k != "tag" and k not in gov_row]
    if lacking:
        return gov_row, f"gov's row {gov_row['tag']} ships no `{'`, `'.join(lacking)}`"
    out = dict(gov_row)
    for f, vals in (patch.get("add") or {}).items():
        out[f] = list(out[f]) + [v for v in vals if v not in out[f]]
    for f, vals in (patch.get("remove") or {}).items():
        out[f] = [v for v in out[f] if v not in vals]
    out.update({k: v for k, v in patch.items() if k in schema["fields"]})
    return out, None


def derive_row_composition(kind, schema, gov_rows, overlay_rows, exclude, stale_mode, records, policy,
                           legs=None) -> tuple:
    """`(rows, states, held, stale, orders, checks)` of `kind`: the composed rows, `{gov tag: state}` from
    STATES, the held patches' lines, the stale edges' lines, `[{kind, path, body}]` per order, and
    `row_checks.check_rows`'s `checks` over the edges and the composed rows, `policy` the tag-valued policy
    keys' members its caller read once (PLAY-dOrderedCharter-36) and `legs` the leg names `read_leg_names`
    read, handed to the exclusion walk (TOOL-dBoundRoles-83). One OverlayRefused names every refusal,
    every red of the row checks, and every stale edge under `refuse`."""
    if stale_mode not in pins.STALE_MODES:
        check_reds([f"{SAY}: red · instructions.stale {stale_mode!r} is none of {', '.join(pins.STALE_MODES)}"])
    fields, gov = schema["fields"], {r["tag"]: r for r in gov_rows}
    reds = check_row_owners(schema, list(gov_rows) + list(overlay_rows))
    words = {t.partition(".")[0] for t in gov} | {schema["name"]}
    reds += [f"{SAY}: red · instructions.exclude lists {t}, which no {kind} row of gov's holds · remedy: drop it "
             f"from the set" for t in sorted(exclude) if t.partition(".")[0] in words and t not in gov]
    current = {t: types.SimpleNamespace(text=derive_row_canon(schema, r)) for t, r in gov.items()}
    edges, own = [], []
    for row in overlay_rows:
        tag, where = row.get("tag"), f"{SAY}: red · {iu.OVERLAY} · {row.get('tag')}"
        for key, value in row.items():
            if key in ("tag", "edges") + DERIVED_KEYS or fields.get(key):
                continue
            if key not in PATCH_KEYS:
                reds.append(f"{where} · key `{key}` is no field the {kind} schema declares")
            elif not isinstance(value, dict):
                reds.append(f"{where} · `{key}` is no table of set fields")
            else:
                reds += [f"{where} · `{key}` names `{f}`, which is no set field of the {kind} schema"
                         for f in value if fields.get(f) != "set"]
        etype, _, target = str(row.get("edges") or "").partition("=")
        if not row.get("edges") or etype not in ov.EDGE_TYPES:
            if "@" in target:
                reds.append(f"{where} · edge `{row['edges']}` · a pin is legal on amends and supersedes alone")
            own.append(row)
            continue
        gtag, at, pin = target.partition("@")
        known = {iu.derive_unit_pin(current[gtag].text)} if gtag in current else set()
        known |= {p.partition("@")[2] for r in records for p in (r.get("Before") or "", *(r.get("After") or "").split(","))
                  if p.partition("@")[0] == gtag}
        if not at:
            reds.append(f"{where} · edge `{row['edges']}` · names no pin: the form is <tag>@<hash8>")
        elif not HASH8.fullmatch(pin):
            reds.append(f"{where} · edge `{row['edges']}` · `{pin}` is no eight-hex pin")
        elif pin not in known:
            reds.append(f"{where} · edge `{row['edges']}` · the pin matches no revision of gov's row {gtag}")
        elif gtag in exclude:
            reds.append(f"{where} · edge `{row['edges']}` · instructions.exclude lists its target")
        else:
            edges.append((row, etype, gtag, pin))
    check_reds(reds)
    rows = {t: r for t, r in gov.items() if t not in exclude}
    states = {t: "excluded" if t in exclude else "unchanged" for t in gov}
    held, stale, orders, replaced, entries = [], [], [], set(), []
    for row, etype, gtag, pin in edges:
        state, detail, walked = pins.derive_pin_state(gtag, pin, records, current)
        line = f"  {state:<10} [{kind}] {gtag}@{pin} <- {row['tag']}"
        if state == "orphaned":
            states[gtag] = "orphaned"
            if etype == "supersedes":
                own.append({k: v for k, v in row.items() if k != "edges"})
            held.append(f"{line} · successor {detail} · " + ("held out" if etype == "amends" else "composes alone"))
            orders.append({"kind": kind, "path": f"{iu.OVERLAY}#{row['tag']}",
                           "body": f"# {row['tag']}'s {etype} edge on {gtag} is orphaned\n\n{held[-1].strip()}\n\n"
                                   f"Re-point it at a successor, or drop the row, with instructions.edit.\n"})
            continue
        last = (walked[-1].get("After") or "").partition("@")[0] if walked else gtag
        target, why = last if last in gov else gtag, None
        if target not in rows:
            held.append(f"{line} · held: gov ships no row {target} to apply it to")
            continue
        if state == "stale":
            names = ", ".join(r.get("id", "?") for r in detail) or "no record reaches the pin"
            stale.append(f"{line} · semantic since {pin} · {names}")
            if stale_mode == "refuse":
                entries.append((row, etype, gov[target], False))
                continue
        if etype == "supersedes":
            if target in replaced:
                check_reds([f"{SAY}: red · {iu.OVERLAY} · {row['tag']} · a second row supersedes {target}"])
            replaced.add(target)
            rows[target] = {**{k: v for k, v in row.items() if k != "edges"}, "tag": target}
        else:
            rows[target], why = set_row_patch(schema, rows[target], row)
            if why:
                held.append(f"{line} · held, gov's row composes as shipped: {why}")
        entries.append((row, etype, gov[target], not why))
        states[target] = "stale" if state == "stale" else "replaced" if etype == "supersedes" else "amended"
        if state == "stale" and stale_mode == "order":
            orders.append({"kind": kind, "path": f"{iu.OVERLAY}#{row['tag']}",
                           "body": f"# {row['tag']}'s {etype} edge on {gtag} is stale\n\n{stale[-1].strip()}\n\n"
                                   + (f"The patch is held: {why}.\n\n" if why else "The patch is applied over gov's "
                                      "new row.\n\n") + "Re-pin it with instructions.edit once it reads right.\n"})
    composed = list(rows.values()) + own
    reds, checks = rc.check_rows(schema, entries, composed, exclude, policy, legs=legs)
    check_reds(reds)
    if stale_mode == "refuse" and stale:
        check_reds([f"{SAY}: red · instructions.stale = refuse · the update is held until instructions.edit re-pins:",
                *stale])
    return composed, states, held, stale, orders, checks


def read_source_paths(root, source_rel) -> list:
    """TOOL-dBoundRoles-81 S3: the tree paths a namespace `source` names at HEAD under `root`: itself, or,
    where it carries `*` or `?`, every path HEAD holds that its last segment matches one segment deep under
    its directory, as `tag_index.extract_role` matches a role file, sorted; empty where the glob matches none."""
    if not any(c in source_rel for c in "*?"):
        return [source_rel]
    folder, _, glob = source_rel.rpartition("/")
    listed = iu.run_git(root, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", folder or ".").split("\0")
    names = [(p, p[len(folder) + 1:] if folder else p) for p in listed if p]
    return sorted(p for p, name in names if "/" not in name and fnmatch.fnmatchcase(name, glob)
                  and (not folder or p.startswith(folder + "/")))


def read_kind_source(root, kind) -> tuple:
    """`(schema path, source path, gov rows, why)` of the registered `kind` under `root`, both paths
    tree-relative: gov's rows read at HEAD from the namespace row's `source`, each carrying `origin`; None
    for the rows, `why` naming the cause, where the schema file is absent from `root`, HEAD is unborn or
    holds no blob at the `source`, or the row's reader answers None. A namespace row naming no `source`
    reads no gov row. TOOL-dBoundRoles-81: a `source` carrying `*` or `?` names every blob
    `read_source_paths` finds, a glob matching none unarmed; a row naming `rows`, a `<module>:<function>`
    loaded as `tag_index.load_extractors` loads an extractor, has it called `(kind, path, text)` once per
    blob for that blob's rows, its TagError refusing; a row read through a reader or a glob carries
    `source` its blob's path, a plain TOML source's row the namespace row's `source` as it is spelled.
    OverlayRefused where the kind is not registered, its schema path leaves `root`, or a reader does not load
    or refuses a blob."""
    from tag_index import TagError, load_extractors, resolve_prefix_token
    row = next((r for r in pins.read_row_kinds(root) if r.get("tag") == f"kind.{kind}"), None)
    if row is None:
        check_reds([f"{SAY}: red · kind {kind} · the kinds register lists no such kind with a `schema`"])
    prefix = iu.derive_kit_prefix()
    schema_rel = resolve_prefix_token(row["schema"], prefix)
    registry = iu.derive_kit_file(root, "namespaces.toml")
    names = tomllib.loads(registry.read_text(encoding="utf-8"))
    ns = next((r for r in names.get("namespace") or [] if r.get("ns") == kind), {})
    source, reader = ns.get("source"), ns.get("rows")
    source_rel = resolve_prefix_token(source, prefix) if source else ""
    check_schema_path(root, schema_rel, kind)
    if not (pathlib.Path(root) / schema_rel).is_file():
        return schema_rel, source_rel, None, f"{schema_rel}, its schema, is absent"
    if not source:
        return schema_rel, source_rel, [], None
    absent = f"HEAD holds no {source_rel}, its namespace source"
    if not ov.check_born(root):
        return schema_rel, source_rel, None, absent
    paths = read_source_paths(root, source_rel)
    iu.load_memory_tree_path()
    from tree_lib import read_blobs_at
    texts = read_blobs_at(root, [("HEAD", p) for p in paths])
    if not paths or any(texts[("HEAD", p)] is None for p in paths):
        return schema_rel, source_rel, None, absent
    if reader is None and paths == [source_rel]:
        text = texts[("HEAD", source_rel)]
        return schema_rel, source_rel, [{**r, "origin": kind, "source": source}
                                        for r in tomllib.loads(text).get(kind, [])], None
    try:
        read = load_extractors([{"extractor": reader}], registry.parent)[reader] if reader else None
        rows = []
        for p in paths:
            got = read(kind, p, texts[("HEAD", p)]) if read else tomllib.loads(texts[("HEAD", p)]).get(kind, [])
            if got is None:
                return schema_rel, source_rel, None, f"its namespace reader {reader} cannot read {p}"
            rows += [{**r, "origin": kind, "source": p} for r in got]
    except TagError as exc:
        check_reds([f"{SAY}: red · kind {kind} · namespace reader {reader} · {exc}"])
    return schema_rel, source_rel, rows, None


def read_leg_names(root) -> dict:
    """TOOL-dBoundRoles-83 S3: `{name: tag}` of every row of the leg manifest, `{prefix}/gate-legs.json`,
    at HEAD under `root` carrying a string `name` and a string `tag`, read as `read_kind_source` reads a
    source; empty where HEAD is unborn, holds no manifest, or holds one that does not parse as a list."""
    from tag_index import resolve_prefix_token
    if not ov.check_born(root):
        return {}
    rel = resolve_prefix_token("{prefix}/gate-legs.json", iu.derive_kit_prefix())
    iu.load_memory_tree_path()
    from tree_lib import read_blobs_at
    text = read_blobs_at(root, [("HEAD", rel)])[("HEAD", rel)]
    try:
        doc = json.loads(text) if text is not None else []
    except ValueError:
        return {}
    return {r["name"]: r["tag"] for r in (doc if isinstance(doc, list) else [])
            if isinstance(r, dict) and isinstance(r.get("name"), str) and isinstance(r.get("tag"), str)}


def derive_kind_composition(root, kind, exclude, records, extra=None, candidate=None):
    """What `derive_row_composition` returns for `kind` composed at HEAD under `root`, or None where the
    kind's schema file is absent from `root`, or HEAD is unborn or holds no blob at its namespace `source`
    (TOOL-dDeclaredLoop-24 S3, section 8 F9), or its namespace reader answers None (TOOL-dBoundRoles-81). The overlay and the exclusions are read at HEAD as well.
    `extra`, rows a placed scenario activates, joins after the overlay's own rows and meets every refusal
    an overlay row meets (TOOL-dDeclaredLoop-27 S6). `candidate`, the text a write is about to leave as the
    overlay, is composed in place of the overlay at HEAD (DEPL-dShippedRelease-28)."""
    from policy_value import read_tag_policy
    _schema_rel, _source_rel, gov, _why = read_kind_source(root, kind)
    if gov is None:
        return None
    schema = read_kind_schema(root, kind)
    policy = read_tag_policy(root, "HEAD") if exclude else {}
    legs = read_leg_names(root) if exclude else {}
    return derive_row_composition(kind, schema, gov, read_overlay_rows(root, candidate).get(kind, []) + list(extra or []),
                                  exclude, "order", records, policy, legs=legs)


def read_extra_rows(text) -> tuple:
    """TOOL-dDeclaredLoop-27 S6: `(rows, excluded tags)` of the JSON array `--rows -` reads on standard input,
    each row's `origin` the repository's and its `source` kept, and the tag of each `{"exclude": <tag>}`
    element apart (TOOL-dDeclaredLoop-28 S6); one OverlayRefused naming a row that is no object or types
    `origin`, or an `exclude` element whose value is no string."""
    try:
        rows = json.loads(text)
    except ValueError as exc:
        check_reds([f"{SAY}: red · --rows · standard input holds no JSON array: {exc}"])
    if not isinstance(rows, list):
        check_reds([f"{SAY}: red · --rows · standard input holds no JSON array of rows"])
    reds = [f"{SAY}: red · --rows · row {i} is no object" for i, r in enumerate(rows, 1) if not isinstance(r, dict)]
    reds += [f"{SAY}: red · --rows · row {i} ({r.get('tag')}) · types `origin`, which is derived · remedy: drop "
             f"the key" for i, r in enumerate(rows, 1) if isinstance(r, dict) and "origin" in r]
    excluded = [r for r in rows if isinstance(r, dict) and list(r) == ["exclude"]]
    reds += [f"{SAY}: red · --rows · exclude {r['exclude']!r} is no tag" for r in excluded
             if not isinstance(r["exclude"], str) or not r["exclude"]]
    check_reds(reds)
    return [{**r, "origin": ov.ORIGIN} for r in rows if list(r) != ["exclude"]], {r["exclude"] for r in excluded}


def run_compose(argv) -> int:
    """The `compose --kind <kind> [--rows -]` verb over the repository at the working directory: -> its exit."""
    from policy_value import PolicyRefused
    if len(argv) not in (3, 5) or argv[:2] != ["compose", "--kind"] or not argv[2] or argv[3:] not in ([], ["--rows", "-"]):
        print(f"{SAY}: usage: python overlay_rows.py compose --kind <kind> [--rows -]", file=sys.stderr)
        return 2
    root, kind = pathlib.Path.cwd(), argv[2]
    try:
        extra, excluded = read_extra_rows(sys.stdin.read()) if argv[3:] else (None, set())
        if not any(r.get("tag") == f"kind.{kind}" for r in pins.read_row_kinds(root)):
            print(f"{SAY}: unarmed · kind {kind} · {iu.derive_kit_file(root, 'kinds.toml').relative_to(root).as_posix()} "
                  f"lists no such kind with a `schema`")
            return 2
        _schema_rel, _source_rel, gov, why = read_kind_source(root, kind)
        if gov is None:
            print(f"{SAY}: unarmed · kind {kind} · {why}")
            return 2
        got = derive_kind_composition(root, kind, ov.read_excluded_tags(root) | excluded, iu.read_change_records(root),
                                      extra)
        schema = read_kind_schema(root, kind)
    except PolicyRefused as exc:
        print(f"{SAY}: red · the composition is refused: policy {exc.key}: {exc.line}")
        return 1
    except (ValueError, OSError) as exc:   # OverlayRefused, UnitRowError, LevelError, a TOML fault
        for line in str(exc).splitlines():
            print(line)
        return 1
    rows, states, held, stale, _orders, checks = got
    print(json.dumps({"rows": rows, "states": states, "held": held, "stale": stale,
                      "operations": checks["operations"],
                      "pins": {r["tag"]: iu.derive_unit_pin(derive_row_canon(schema, r)) for r in gov}},
                     ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(run_compose(sys.argv[1:]))
