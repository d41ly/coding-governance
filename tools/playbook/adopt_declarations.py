#!/usr/bin/env python3
"""adopt_declarations.py — `core.py adopt declarations` (DEPL-dShippedRelease-28): what an adopter changed in gov's
flow and roles by hand, proposed as the overlay row or the policy value it becomes, each for the owner to rule once.

    python <prefix>/playbook/core.py adopt declarations --build <slug> --unit <id>
    python <prefix>/playbook/core.py adopt declarations --build <slug> --unit <id> --rule <key> accept|decline --reason <text>
                                                        [--field <name>=<value>]...
    python <prefix>/playbook/adopt_declarations.py --fixture --plant <case> [--stub terminal]

THE SCAN. With no `--rule` it reads and writes nothing: `scan_declarations` derives one proposal per customization, keyed
`<source>#<name>`, and prints each one no `ruling` record of any build names, with its source and the row or value it
would write. The sources:

    manifest   the `[gate_runner]` file against the receipt's `gate_runner.emitted`: a leg of the adopter's own is a
               `[[gate-leg]]` row, a gov leg with another `argv` or `ceiling` a patch of the changed field alone
    house      the roles kit's `house/policy.toml`, read as TOML, since the kit's own reader refuses a level below the
               floor: an effort other than gov's reading is a `roles.effort.*` value, a grant the role's `gates` lacks a
               `[[role]]` patch, and a model family's table is printed as kept, no key holding one
    conf       each term of the `*_EXTRA` vocabularies of `.unattended.conf`, never sourced: an `[[item]]` row. The file that
               `DIRECTIVES_EXTRA_TABLE` names is printed as kept, since the driver reads its text from there
    role       a role file at HEAD that no receipt row names: a `[[role]]` row and its `[[workflow]]` rows

An input the tree lacks prints one line and proposes nothing. One that is there and cannot be read prints why, and the
scan exits 1 after the rest is printed.

HELD. A proposal nothing can land yet prints `held:` and why, is refused by `accept` and may be declined: a kind the kinds
register gives no schema (`kind.gate-leg`, until TOOL-dWitnessedBar-28 lands one), a gov row the composition does not
read, and an effort below the floor while `policy-file.guard` is not `owner-only`.

ONE RULING HOLDS FOR ONE VALUE (DEPL-dShippedRelease-78 S77). A `ruling` record's Subject is the key, and behind it `@` and the
hash of what the source said there, where it says more than the key does. So a leg, a role or an effort that changed since is asked
again, once, under the key it had; what gov's own row says is no part of the hash. A record with no hash holds for every value.

THE RULING. `--rule` is the owner's: `core.py` tests the terminal proof before it dispatches, and this module does for a
direct run, before anything is read or written; a session holding the build's lease is refused as well. `decline` writes
one `ruling` record and nothing else. `accept` writes the change first and the ruling last, so an accept that dies
halfway leaves a key no ruling names, and the same accept run again finishes it: an overlay row through
`write_overlay_row`, which grades the would-be overlay, writes, stages and renders it; a value through the loop kit's
`policy_edit.py set`, which prints its proposal, asks for the word `yes` and prints the trailer the commit carries.

A name, a value or a reason of the adopter's is data: `render_toml_text` escapes every character that does not print, in
the file and on the terminal alike, and a key folds one.

Exit 0 done, 1 an input that cannot be read or a write not confirmed, 2 a usage or ruling refusal, else the door's. WHAT
IT DOES NOT CHECK: that a repository role's text says what its row does, since a row holds no body; a customization in a
file the kits do not read; a ruling on a branch this tree does not hold.
"""
from __future__ import annotations

import contextlib
import functools
import hashlib
import io
import json
import math
import os
import pathlib
import re
import subprocess
import sys
import tomllib
from dataclasses import dataclass, replace

sys.dont_write_bytecode = True
KIT_DIR = pathlib.Path(os.path.abspath(__file__)).parent
if str(KIT_DIR) not in sys.path:
    sys.path.insert(0, str(KIT_DIR))
import adopt_instructions as ai  # noqa: E402  the sibling verb: its refusal, flags and ruling writer
import instruction_units as iu  # noqa: E402
import instructions_edit as ie  # noqa: E402  the owner proof, the guarded write and the render
import overlay as ov  # noqa: E402
import overlay_rows as orows  # noqa: E402
import pins  # noqa: E402
from policy_value import PolicyRefused, load_policy_kit, read_policy_value, resolve_kit_dir  # noqa: E402
from tag_index import SEG_RE  # noqa: E402  the tag grammar's one segment rule

Refused = ai.Refused
SAY = ai.SAY
VERB = "declarations"
#: the owner's two words, each with the word of the `ruling` kind's closed set it records (§8 F6)
RULINGS = {"accept": "ratified", "decline": "declined"}
RECEIPT = ".governance/install.json"
CONF = ".unattended.conf"
#: each vocabulary of the run conf and the gov step its terms join (§8 F2)
VOCABULARIES = (("DOD_EXTRA", "step.deploy"), ("HALT_CODES_EXTRA", "step.deploy"), ("HOLD_CODES_EXTRA", "step.deploy"),
                ("PHASES_EXTRA", "step.build"), ("DIRECTIVES_EXTRA", "step.build"))
#: The one extension key of the run conf that is no vocabulary: a file of rows for the terms of another.
DIRECTIVES_TABLE = "DIRECTIVES_EXTRA_TABLE"
LEG_KIND = "gate-leg"
LEG_OWNER = "TOOL-dWitnessedBar-28"   # the unit that lands that kind's schema
OPTIONAL_MARK = "?"   # the mark of a grant whose leg a target may not hold, no part of the leg's name


@dataclass(frozen=True)
class Proposal:
    """One customization: `rows`, `(kind, row)` pairs for the overlay, or `value`, a policy key and its level; `held`
    why nothing can land it yet; `lacks` the fields the owner supplies; `notes` lines for the owner; `said` what the source holds
    under the key, None where the key says it all."""
    key: str
    source: str
    rows: tuple = ()
    value: tuple = ()
    held: str = ""
    lacks: tuple = ()
    notes: tuple = ()
    said: object = None


class Unread(Exception):
    """An input that is there and does not read, its text why."""


# ------------------------------------------------------------------------------------------- text and names
def render_shown(text) -> str:
    """`text` with each character that does not print, a line break and a terminal escape among them, as its escape."""
    return "".join(c if c.isprintable() else f"\\u{ord(c):04x}" if ord(c) < 0x10000 else f"\\U{ord(c):08x}"
                   for c in str(text))


def render_toml_text(value) -> str:
    """`value` as TOML on one line, each character that does not print escaped; ValueError where TOML has no spelling."""
    if isinstance(value, dict):
        return "{ " + ", ".join(f"{render_toml_key(k)} = {render_toml_text(v)}" for k, v in value.items()) + " }"
    if isinstance(value, list):
        return "[" + ", ".join(render_toml_text(v) for v in value) + "]"
    if value is None or (isinstance(value, float) and not math.isfinite(value)):
        raise ValueError(f"TOML spells no {value}")
    if isinstance(value, str) and any(0xD800 <= ord(c) < 0xE000 for c in value):
        raise ValueError("it holds half of a character, which TOML does not spell")
    return render_shown(json.dumps(value, ensure_ascii=False))


def render_toml_key(key) -> str:
    return key if re.fullmatch(r"[A-Za-z0-9_-]+", key) else render_toml_text(key)


def render_kind_row(kind, row) -> str:
    """One `[[<kind>]]` table, one line a key."""
    return f"[[{kind}]]\n" + "".join(f"{render_toml_key(k)} = {render_toml_text(v)}\n" for k, v in row.items())


def derive_hash(text) -> str:
    return hashlib.sha256(str(text).encode("utf-8", "surrogatepass")).hexdigest()[:8]


def derive_key(source, name) -> str:
    """`<source>#<name>` on one line; a name holding a character that does not print, or space at an end, folds and
    takes its hash, so two names never share a key."""
    fine = name == name.strip() and name.isprintable() and name
    return f"{source}#{name}" if fine else (
        f"{source}#{'-'.join(re.sub(r'[^!-~]', ' ', name).split())}~{derive_hash(name)}")


def derive_tag_segment(name) -> str:
    """`name` as one tag segment, its hash where no letter or digit of it is one."""
    seg = re.sub(r"[^a-z0-9]+", "-", str(name).lower()).strip("-")
    return seg or derive_hash(name)


def derive_unique_tag(tag, name, seen) -> str:
    """`tag`, or where `seen` holds it, with `name`'s hash behind it; `seen` gains the answer."""
    tag = f"{tag}-{derive_hash(name)}" if tag in seen else tag
    seen.add(tag)
    return tag


# ------------------------------------------------------------------------------------------- what the tree holds
def resolve_tree_dir(root, home, anchor) -> pathlib.Path:
    """The directory of `root` where this install homes the kit `home`; LookupError with no such kit installed."""
    kit = resolve_kit_dir(home, anchor, KIT_DIR)
    return pathlib.Path(root) / iu.run_git(kit, "rev-parse", "--show-prefix").strip()


def derive_tree_rel(root, path) -> str:
    return pathlib.Path(path).relative_to(root).as_posix()


def read_document(root, rel, parse):
    """`parse` of the text at `rel`, None where the tree has no such file; Unread naming it where it does not parse."""
    path = pathlib.Path(root, rel)
    if not path.is_file():
        return None
    try:
        return parse(path.read_bytes().decode("utf-8-sig"))
    except ValueError as e:   # a decode, JSON or TOML fault is each one
        raise Unread(f"{rel} does not read: {render_shown(e)}") from None


def load_roles_kit():
    """The roles kit's `roles_lib`, for its closed sets and its role schema; LookupError with no roles kit."""
    kit = str(resolve_kit_dir("roles", "roles_lib.py", KIT_DIR))
    if kit not in sys.path:
        sys.path.append(kit)
    import roles_lib
    return roles_lib


class Tree:
    """One scan's reads of `root`, each made once: the receipt and gov's rows of a kind."""

    def __init__(self, root):
        self.root = pathlib.Path(root)
        self.registered = {r["tag"].partition(".")[2] for r in pins.read_row_kinds(root) if isinstance(r.get("tag"), str)}
        self.rows = {}

    @functools.cache
    def read_receipt(self):
        """The install receipt, None where the tree has none; Unread where it does not parse, for the sources that ask."""
        return read_document(self.root, RECEIPT, json.loads)

    def read_kind(self, kind) -> tuple:
        """`(gov's rows of `kind` at HEAD, why nothing of the kind can land)`, one of the two empty."""
        if kind not in self.rows:
            if kind not in self.registered:
                self.rows[kind] = ([], f"kind.{kind} registers no schema"
                                   + (f" · {LEG_OWNER} lands it" if kind == LEG_KIND else ""))
            else:
                try:
                    _schema, _source, rows, why = orows.read_kind_source(self.root, kind)
                except ov.OverlayRefused as e:
                    raise Unread(render_shown(e)) from None
                self.rows[kind] = (rows or [], why if rows is None else "")
        return self.rows[kind]

    def derive_pin(self, kind, tag) -> str:
        """`<tag>@<hash8>` of gov's row as the composition pins it, empty where it reads no such row."""
        row = next((r for r in self.read_kind(kind)[0] if r.get("tag") == tag), None)
        if row is None:
            return ""
        schema = orows.read_kind_schema(self.root, kind)
        return f"{tag}@{iu.derive_unit_pin(orows.derive_row_canon(schema, row))}"


# ------------------------------------------------------------------------------------------- the four sources
def derive_leg_proposals(tree) -> tuple:
    """`(proposals, lines)` of the target's leg manifest against the legs gov's receipt says it wrote."""
    receipt = tree.read_receipt()
    runner = receipt.get("gate_runner") if isinstance(receipt, dict) else None
    rel = runner.get("file") if isinstance(runner, dict) else None
    emitted = runner.get("emitted") if isinstance(runner, dict) else None
    if not isinstance(rel, str) or not isinstance(emitted, list):
        return [], [f"manifest · not here: {RECEIPT} records no legs gov wrote"]
    if not pathlib.Path(tree.root, rel).resolve().is_relative_to(tree.root.resolve()):
        raise Unread(f"the leg manifest {render_shown(rel)} is outside this tree")
    legs = read_document(tree.root, rel, json.loads)
    if legs is None:
        return [], [f"manifest · not here: {render_shown(rel)}"]
    if not isinstance(legs, list):
        raise Unread(f"{render_shown(rel)} is no list of legs")
    ours = {e.get("name"): e for e in emitted if isinstance(e, dict)}
    held = tree.read_kind(LEG_KIND)[1]
    out, seen = [], set()
    for leg in legs:
        name = leg.get("name") if isinstance(leg, dict) else None
        if not isinstance(name, str) or not name:
            raise Unread(f"{render_shown(rel)} holds a row that names no leg")
        wrote, key, source = ours.get(name), derive_key("manifest", name), f"{render_shown(rel)}, the leg {render_shown(name)}"
        tag = derive_unique_tag(f"leg.adopter.{derive_tag_segment(name)}", name, seen)
        if wrote is None:
            body = {k: v for k, v in leg.items() if k not in ("tag", "pack", *orows.DERIVED_KEYS) and v is not None}
            out.append(Proposal(key, source, ((LEG_KIND, {"tag": tag, "pack": "adopter", **body}),), held=held, said=body))
            continue
        changed = {k: leg[k] for k in ("argv", "ceiling") if leg.get(k) is not None and leg[k] != wrote.get(k)}
        if not changed:
            continue
        gov = str(leg.get("tag") or "")
        pin = "" if held else tree.derive_pin(LEG_KIND, gov)
        why = held or ("" if pin else f"the composition reads no gov leg {render_shown(gov) or 'with a tag here'}")
        out.append(Proposal(key, source, ((LEG_KIND, {"tag": tag, "edges": f"amends={pin or gov}", **changed}),), held=why, said=changed))
    return out, []


def derive_house_proposals(tree) -> tuple:
    """`(proposals, lines)` of the roles kit's house file: its efforts, its default and its grants."""
    try:
        lib, home = load_roles_kit(), resolve_tree_dir(tree.root, "roles", "roles_lib.py")
    except LookupError:
        return [], ["house · not here: no roles kit"]
    rel = derive_tree_rel(tree.root, home / "house" / "policy.toml")
    doc = read_document(tree.root, rel, tomllib.loads)
    if doc is None:
        return [], [f"house · not here: {rel}"]
    rows, why = tree.read_kind("role")
    if why:
        return [], [f"house · not here: {render_shown(why)}, so no effort of a role is known"]
    roles, lines, out = {r.get("name"): r for r in rows}, [], []
    stages = {(w.get("name"), s.get("key")): s for w in tree.read_kind("workflow")[0]
              for s in w.get("stages") or () if isinstance(s, dict)}

    def read_table(where, node, name) -> dict:
        got = node.get(name, {})
        if not isinstance(got, dict):
            raise Unread(f"{rel}: {where} is no table")
        return got

    def add_effort(name, level, key, gov, more=()):
        """The value `level` at `name` of the house file as the policy key `key`, unless `gov` reads the same."""
        shown = f"{rel}, {render_shown(name)}"
        if level not in lib.EFFORT_LEVELS:
            raise Unread(f"{shown} reads {render_shown(repr(level))}, no level of {', '.join(lib.EFFORT_LEVELS)}")
        ruled = read_policy_leaf(tree.root, key)
        if level == gov:
            return
        if ruled not in (None, level):
            lines.append(f"house · {render_shown(name)} · not asked: your policy already reads {key} = {render_shown(ruled)}")
            return
        low = lib.EFFORT_LEVELS.index(level) < lib.EFFORT_LEVELS.index(lib.EFFORT_FLOOR)
        guard = read_guard(tree.root) if low else lib.EFFORT_GUARD_OWNER
        out.append(Proposal(derive_key("house", name), shown, value=(key, level), said=level,
                            held="" if guard == lib.EFFORT_GUARD_OWNER else f"policy-file.guard is {guard}",
                            notes=(*((f"below-floor · gov's floor is {lib.EFFORT_FLOOR}, and only you may set less",) if low
                                     else ()), *more)))

    effort = read_table("[effort]", doc, "effort")
    mine = read_table("[effort.roles]", effort, "roles")
    if "default" in effort:
        beaten = [s for s, level in mine.items() if level != effort["default"]]
        add_effort("effort.default", effort["default"], derive_effort_key("default"), lib.EFFORT_FLOOR, (
            f"once it is your policy it also beats what the house file gives {', '.join(map(render_shown, beaten))}, "
            f"unless a key of the role's own is set",) if beaten else ())
    for slot, level in mine.items():
        if slot in roles:
            add_effort(f"effort.roles.{slot}", level, derive_effort_key(slot), roles[slot].get("effort"))
        else:
            lines.append(f"house · effort.roles.{render_shown(slot)} · kept in the house file · no role has that name")
    for flow, table in read_table("[effort.stages]", effort, "stages").items():
        for stage, level in read_table(f"[effort.stages.{render_shown(flow)}]", {flow: table}, flow).items():
            row, name = stages.get((flow, stage)), f"effort.stages.{flow}.{stage}"
            if row is None:
                lines.append(f"house · {render_shown(name)} · kept in the house file · no workflow has that stage")
                continue
            gov = row.get("effort") or roles.get(row.get("role"), {}).get("effort")
            add_effort(name, level, derive_effort_key(flow, stage), gov)
    for family in read_table("[effort.profiles]", effort, "profiles"):
        lines.append(f"house · effort.profiles.{render_shown(family)} · kept in the house file · no key")
    for slot, legs in read_table("[gates]", doc, "gates").items():
        if not isinstance(legs, list) or not all(isinstance(g, str) for g in legs):
            raise Unread(f"{rel}: gates.{render_shown(slot)} is no list of legs")
        row = roles.get(slot)
        if row is None:
            lines.append(f"house · gates.{render_shown(slot)} · kept in the house file · no role has that name")
            continue
        granted = {g.rstrip(OPTIONAL_MARK) for g in row.get("gates") or ()}
        lacking = [g for g in dict.fromkeys(legs) if g.rstrip(OPTIONAL_MARK) not in granted]
        if lacking:
            out.append(Proposal(
                derive_key("house", f"gates.{slot}"), f"{rel}, gates.{render_shown(slot)}",
                (("role", {"tag": f"role.adopter.{derive_tag_segment(slot)}-gates",
                           "edges": f"amends={tree.derive_pin('role', row['tag'])}", "add": {"gates": lacking}}),), said=legs,
                held="" if "gates" in row else f"gov's {row['tag']} declares no gates, so the house file grants them and no "
                                               f"patch can"))
    return out, lines


def derive_conf_proposals(tree, build) -> tuple:
    """`(proposals, lines)` of the run conf's extension vocabularies, one item a term, `build` its owner."""
    iu.load_memory_tree_path()
    from tree_lib import parse_conf_line
    text = read_document(tree.root, CONF, str)
    if text is None:
        return [], [f"conf · not here: {CONF}"]
    names, held, lines = {**dict(VOCABULARIES), DIRECTIVES_TABLE: ""}, {}, []
    for line in text.splitlines():
        key, value = parse_conf_line(line) or ("", "")
        if key.rstrip("+") not in names:
            continue
        raw = line.partition("=")[2].strip()
        if key.endswith("+") or re.search(r"[$`\\]", value) or (raw[:1] in ("'", '"') and raw.find(raw[0], 1) < 0):
            raise Unread(f"{CONF}: {key.rstrip('+')} is no plain value on one line, and this scan runs no shell")
        held[key] = value.split()
    if held.pop(DIRECTIVES_TABLE, ()):
        lines = [f"conf · {DIRECTIVES_TABLE} · kept in {CONF} · it holds the text of the DIRECTIVES_EXTRA terms, and no row of the overlay does"]
    exits = {}
    if any(held.values()):
        definition = resolve_kit_dir("loop", "loop.toml", KIT_DIR) / "loop.toml"
        exits = {s["tag"]: s["exit"] for s in tomllib.loads(definition.read_text(encoding="utf-8"))["step"]}
    why, out, seen = tree.read_kind("item")[1] if exits else "", [], set()
    for vocabulary, step in VOCABULARIES:
        for term in dict.fromkeys(held.get(vocabulary, ())):
            name = derive_tag_segment(term.partition(":")[0])
            tag = derive_unique_tag(f"item.{step.partition('.')[2]}.adopter.{name}", f"{vocabulary} {term}", seen)
            out.append(Proposal(
                derive_key("conf", f"{vocabulary}.{term}"), f"{CONF}, {vocabulary}, the term {render_shown(term)}",
                (("item", {"tag": tag, "step": step, "actor": "owner", "needs": [],
                           "inputs": [f"layer.flow:{vocabulary} of {CONF}"], "allowance": "none",
                           "returns": "the build's run record", "outcomes": ["done"],
                           "witness": {"class": "history", "by": f"{term}, a term of {vocabulary}, in the run record"},
                           "owner": build, "routes": {"done": exits[step]}}),), held=why))
    return out, lines


def derive_role_proposals(tree) -> tuple:
    """`(proposals, lines)` of the role files at HEAD that no receipt row names, each with its own workflow entries."""
    try:
        lib = load_roles_kit()
        order = resolve_kit_dir("loop", "loop.toml", KIT_DIR) / "loop.toml"
    except LookupError:
        return [], ["role · not here: no roles kit"]
    receipt = tree.read_receipt()
    if not isinstance(receipt, dict):
        return [], [f"role · not here: no {RECEIPT} says which role files gov wrote"]
    if receipt.get("mode") == "source":
        return [], ["role · not here: this is gov's own tree, so every role file in it is gov's"]
    rows, why = tree.read_kind("role")
    if why:
        return [], [f"role · not here: {render_shown(why)}"]
    ours = {r.get("path") for r in receipt.get("files") or () if isinstance(r, dict)}
    placed = {w.get("name") for w in tomllib.loads(order.read_text(encoding="utf-8")).get("workflow") or ()}
    needed = [r["key"] for r in lib.load_role_schema() if r["required"] != "optional" and not r["empty"]]
    agent_only = {r["key"] for r in lib.load_role_schema() if r["required"] == "agent"}
    entries, held = tree.read_kind("workflow")
    out, lines = [], []
    for row in (r for r in rows if r["source"] not in ours):
        slot, path = row["name"], render_shown(row["source"])
        if not SEG_RE.fullmatch(slot):
            out.append(Proposal(derive_key("role", slot), path, held="its name is no word of a tag: a to z, 0 to 9 and `-`"))
            continue
        body = {k: v for k, v in row.items() if k not in ("tag", *orows.DERIVED_KEYS)}
        flows = [w for w in entries if slot in (w.get("roles") or ())]
        own = [w for w in flows if w.get("name") not in placed]
        lacks = tuple(k for k in needed if not body.get(k) and not (k in agent_only and body.get("agent") == "false"))
        notes = [f"in the commit that lands it, take {path} out of the kit's folder: the kit reads one role of a name, and "
                 f"a row holds no text, so keep the file's body where you want it"]
        notes += [f"take the entry {render_shown(w['name'])} out of the kit's workflow table in that commit too" for w in own]
        notes += [f"the entry {render_shown(w['name'])} is gov's own: name {slot} in it by an `amends` row of yours"
                  for w in flows if w not in own]
        notes += [] if flows else ["no workflow entry names it, and the roles check reds a role no entry names"]
        pairs = [("role", {"tag": f"role.adopter.{slot}", **body})]
        pairs += [("workflow", {"tag": f"workflow.adopter.{w['name']}",
                                **{k: v for k, v in w.items() if k not in ("tag", *orows.DERIVED_KEYS)}}) for w in own]
        out.append(Proposal(derive_key("role", slot), path, tuple(pairs), held=held if own else "", lacks=lacks, said=[row for _kind, row in pairs],
                            notes=tuple(notes)))
    return out, lines


def read_guard(root) -> str:
    """`policy-file.guard` as your landed policy sets it, or its default."""
    try:
        return read_policy_value("policy-file.guard", root)[0][0]
    except PolicyRefused as e:
        raise Unread(f"policy-file.guard: {render_shown(e.line)}") from None


def derive_effort_key(*names) -> str:
    """The policy key `roles.effort.<names>`, a name that is no bare word quoted as the policy kit quotes one."""
    load_policy_kit()
    import policy
    return policy.render_dotted(("roles", "effort", *names))


def read_policy_leaf(root, key):
    """The value the policy file of the working tree sets at `key`, None where it sets none."""
    load_policy_kit()
    import policy
    got = read_document(root, policy.POLICY_REL, policy.parse_policy)
    return (got or {}).get(policy.parse_key(key))


def derive_subject(proposal) -> str:
    """The Subject a ruling of `proposal` records: its key, and behind it the hash of what its source said."""
    if proposal.said is None:
        return proposal.key
    return f"{proposal.key}@{derive_hash(json.dumps(proposal.said, sort_keys=True, ensure_ascii=False, default=str))}"


def derive_ruled(ruled, proposal):
    """The `(record stem, ruling)` that holds for `proposal` as it stands, else None: the one of its value, or one over its key alone."""
    return ruled.get(derive_subject(proposal)) or ruled.get(proposal.key)


def read_key_rulings(root) -> dict:
    """`{subject: (record stem, ruling)}` over every build's `ruling` records, the first of a subject kept: an install and a later
    update rule under different builds."""
    iu.load_memory_tree_path()
    import adopt_program
    import build_records
    grammar, builds, out = build_records.derive_record_name("ruling"), set(), {}
    folder = f"{adopt_program.read_memory_root(root)}/builds/"
    for rel in iu.run_git(root, "ls-files", "-z", "--", folder).split("\0"):
        builds |= {m.group("build")} if (m := grammar.search(rel)) else set()
    for build in sorted(builds):
        for record in adopt_program.read_build_records(root, build, "ruling"):
            fields = record["fields"]
            out.setdefault(fields.get("Subject"), (record["stem"], fields.get("Ruling")))
    return out


def scan_declarations(root, build="") -> tuple:
    """S2: `(proposals, lines, unread)` over every source, each proposal ruled or not: `lines` one per input the tree
    lacks or part it keeps, `unread` one per input that is there and does not read. It writes nothing."""
    proposals, lines, unread, seen, tree = [], [], [], {}, Tree(root)
    for derive in (derive_leg_proposals, derive_house_proposals, lambda t: derive_conf_proposals(t, build),
                   derive_role_proposals):
        try:
            got, said = derive(tree)
        except Unread as e:
            unread.append(str(e))
            continue
        lines += said
        for p in got:
            seen[p.key] = seen.get(p.key, 0) + 1
            p = replace(p, key=f"{p.key}~{seen[p.key]}") if seen[p.key] > 1 else p
            try:
                for kind, row in p.rows:
                    render_kind_row(kind, row)
            except ValueError as e:
                p = replace(p, rows=(), held=f"no row of the overlay can hold it: {e}")
            proposals.append(p)
    return proposals, lines, unread


# ------------------------------------------------------------------------------------------- the writes
def read_index_entry(root) -> str:
    """The index's own line for the overlay, empty where it holds none."""
    return iu.run_git(root, "ls-files", "-s", "--", iu.OVERLAY).strip()


def set_index_entry(root, entry) -> None:
    """The overlay's index line put back as `read_index_entry` read it."""
    if entry:
        mode, sha = entry.split()[:2]
        iu.run_git(root, "update-index", "--add", "--cacheinfo", f"{mode},{sha},{iu.OVERLAY}")
    else:
        iu.run_git(root, "update-index", "--force-remove", "--", iu.OVERLAY)


def check_row_held(tables, kind, row) -> bool:
    """Whether the overlay's `tables` hold `row` already, its `owner` apart, which names the build that asked; Refused
    where they hold another row of its tag."""
    def derive_body(r):
        return {k: v for k, v in r.items() if k != "owner"}
    held = [r for r in tables.get(kind) or () if isinstance(r, dict) and r.get("tag") == row["tag"]]
    if held and derive_body(held[0]) != derive_body(row):
        raise Refused(2, f"{SAY}: refused · {iu.OVERLAY} holds another {row['tag']} already · remedy: rename or drop that row")
    return bool(held)


def derive_overlay_text(text, rows) -> str:
    """The overlay's `text` with each `(kind, row)` it lacks added at its end, read back equal before it is answered."""
    tables = tomllib.loads(text)
    fresh = [(kind, row) for kind, row in rows if not check_row_held(tables, kind, row)]
    if not fresh:
        return text
    lead = text.rstrip("\r\n") + "\n\n" if text.strip() else ""
    out = lead + "\n".join(render_kind_row(kind, row) for kind, row in fresh)
    got = tomllib.loads(out)
    if any(row not in got[kind] for kind, row in fresh):
        raise Refused(2, f"{SAY}: refused · a row does not read back from TOML as it was given · nothing written")
    return out.replace("\r\n", "\n").replace("\n", "\r\n") if "\r\n" in text else out


def check_composition(root, text, rows) -> None:
    """S4: the would-be overlay `text` graded by the one composition of each kind `rows` name, so whatever refuses a landed
    row refuses here, and so does a patch the composition would hold out."""
    excluded, records = ov.read_excluded_tags(root), iu.read_change_records(root)
    for kind in dict.fromkeys(kind for kind, _row in rows):
        got = orows.derive_kind_composition(root, kind, excluded, records, candidate=text)
        if got is None:
            raise Refused(2, f"{SAY}: refused · kind.{kind} composes nothing in this tree · nothing written")
        out = [ln.strip() for ln in got[2] if any(f"<- {row['tag']} " in ln + " " for k, row in rows if k == kind)]
        if out:
            raise Refused(2, *[f"  {render_shown(ln)}" for ln in out], f"{SAY}: refused · the composition holds the row out · "
                                                                      f"nothing written")


def write_overlay_rows(root, rows, record) -> str:
    """The rows `(kind, row)` in the overlay together, graded, written, staged and rendered, then `record()`, whose path is
    answered. A refusal of any step puts the overlay, its index line and the render back. `record` runs last, so where it
    names a row, that row stands."""
    root = pathlib.Path(root)
    path = root / iu.OVERLAY
    text = path.read_bytes().decode("utf-8") if path.is_file() else ""
    out = derive_overlay_text(text, rows)
    check_composition(root, out, rows)
    entry = read_index_entry(root)

    def write_rest():
        iu.run_git(root, "add", "--", iu.OVERLAY)
        lines, rc = ie.run_render(root, path)
        if rc:
            raise Refused(1, *[f"  {render_shown(ln)}" for ln in lines], f"{SAY}: refused · the render of the overlay exited "
                                                                        f"{rc} · nothing written")
        return record()

    try:
        return ie.write_guarded(path, out, write_rest)
    except BaseException:
        set_index_entry(root, entry)
        ie.run_render(root, path if path.is_file() else None)
        raise


def write_overlay_row(root, kind, row, record) -> str:
    """One `[[<kind>]]` row through `write_overlay_rows`, the door of a caller holding one row."""
    return write_overlay_rows(root, ((kind, row),), record)


def run_policy_door(root, key, level, build, unit) -> None:
    """`policy_edit.py set` on this process's own terminal: it prints the change, asks for the word, and writes the value
    with its change record; Refused with its exit."""
    try:
        door = resolve_kit_dir("loop", "policy_edit.py", KIT_DIR) / "policy_edit.py"
    except LookupError as e:
        raise Refused(2, f"{SAY}: refused · {key} is written by the loop kit's policy_edit.py: {e}") from None
    sys.stdout.flush()
    p = subprocess.run([sys.executable, str(door), "set", key, level, "--build", build, "--unit", unit], cwd=str(root))
    if p.returncode:
        raise Refused(p.returncode, f"{SAY}: refused · the policy door exited {p.returncode}, so {key} is not ruled")


def write_ruled_proposal(root, build, unit, proposal, subject, ruling, reason) -> str:
    """S4: `accept` lands the proposal's change and then its ruling over `subject`, `decline` the ruling alone; -> the record's path."""
    def write_record():
        return ai.write_ruling(root, build, unit, subject, None, RULINGS[ruling], None, reason)
    if ruling == "decline":
        return write_record()
    if proposal.rows:
        return write_overlay_rows(root, proposal.rows, write_record)
    run_policy_door(root, *proposal.value, build, unit)
    return write_record()


# ------------------------------------------------------------------------------------------- the verb
def check_written(root, proposal) -> bool:
    """Whether the tree holds the proposal's change with no ruling yet: an accept that did not finish, or a hand edit."""
    if proposal.value:
        return read_policy_leaf(root, proposal.value[0]) == proposal.value[1]
    tables = read_document(root, iu.OVERLAY, tomllib.loads) or {}
    try:
        return bool(proposal.rows) and all(check_row_held(tables, kind, row) for kind, row in proposal.rows)
    except Refused:
        return False


def derive_completed(proposal, given) -> Proposal:
    """`proposal` with each `--field` the owner gave set on its role row, a list split as a role file splits it; Refused for
    a field it does not lack and for one it still lacks."""
    lib = load_roles_kit() if proposal.lacks or given else None
    shapes = {r["key"]: r["shape"] for r in lib.load_role_schema()} if lib else {}
    fields = {}
    for text in given:
        name, sep, value = text.partition("=")
        if not sep or name not in proposal.lacks or not value.strip() or not value.isprintable():
            raise Refused(2, f"{SAY}: refused · --field {render_shown(text)} · it takes <name>=<value>, the name one of "
                             f"{', '.join(proposal.lacks) or 'none, since this proposal lacks nothing'}")
        value, shape = value.strip(), shapes.get(name)
        fields[name] = ([v.strip() for v in value.split(";" if shape == "entries" else ",") if v.strip()]
                        if shape in ("list", "entries") else [value] if shape == "class" else value)
    left = [name for name in proposal.lacks if name not in fields]
    if left:
        raise Refused(2, f"{SAY}: refused · {proposal.key} lacks {', '.join(left)} · remedy: give each as --field "
                         f"<name>=<value>")
    if not fields:
        return proposal
    (kind, row), *rest = proposal.rows
    return replace(proposal, rows=((kind, {**row, **fields}), *rest), lacks=())


def render_proposal(root, proposal) -> list:
    """A proposal's lines: its key and source, what it would write, then what holds it and what the owner does."""
    out = [f"{SAY}: proposal {proposal.key} · from {proposal.source}"]
    out += [f"  {line}" for kind, row in proposal.rows for line in render_kind_row(kind, row).splitlines()]
    out += [f"  {proposal.value[0]} = {render_toml_text(proposal.value[1])}"] if proposal.value else []
    out += [f"  held: {render_shown(proposal.held)}"] if proposal.held else []
    out += [f"  lacks: {', '.join(proposal.lacks)} · give each to accept as --field <name>=<value>"] if proposal.lacks else []
    out += [f"  {note}" for note in proposal.notes]
    out += ["  written already, with no ruling: accept it to finish"] if check_written(root, proposal) else []
    return out


def run_scan(root, build, unit) -> int:
    """No `--rule`: every proposal not ruled yet, or that there is none and what was read."""
    proposals, lines, unread = scan_declarations(root, build)
    ruled = read_key_rulings(root)
    for line in lines:
        print(f"{SAY}: {line}")
    left = [p for p in proposals if not derive_ruled(ruled, p)]
    for p in left:
        print("\n".join(render_proposal(root, p)))
    for line in unread:
        print(f"{SAY}: not read · {line}")
    if left:
        print(f"{SAY}: declarations — {len(left)} proposed, each for you to rule once")
        print(f"{SAY}: rule with: python {iu.derive_kit_rel('core.py')} adopt {VERB} --build {build} --unit {unit} --rule "
              f"'<key>' accept|decline --reason <text>")
    else:
        print(f"{SAY}: declarations — none proposed{' by what does read' if unread else ''} · looked at the leg manifest, the house "
              f"file, {CONF} and the role files" + (f" · {len(proposals)} ruled already" if proposals else ""))
    return 1 if unread else 0


def set_ruling(root, build, unit, key, ruling, reason, given) -> int:
    """S3: one key ruled once, on the owner's proof, which the caller tested."""
    if ruling not in RULINGS:
        raise Refused(2, f"{SAY}: refused · --rule <key> {'|'.join(RULINGS)}, not {render_shown(ruling)}")
    if not reason.strip() or not reason.isprintable():
        raise Refused(2, f"{SAY}: refused · --reason <text> is required, on one line: a ruling says why")
    import adopt_program
    try:
        adopt_program.check_lease(root, build)
    except ValueError as e:
        raise Refused(2, f"{SAY}: refused · {e}") from None
    proposals, _lines, unread = scan_declarations(root, build)
    proposal = next((p for p in proposals if p.key == key), None)
    if proposal is None:
        raise Refused(2, *[f"{SAY}: not read · {line}" for line in unread],
                      f"{SAY}: refused · nothing here is proposed as {render_shown(key)} · remedy: `adopt {VERB}` lists the keys")
    subject, first = derive_subject(proposal), derive_ruled(read_key_rulings(root), proposal)
    if first:
        raise Refused(2, f"{SAY}: refused · {key} is ruled already, {first[1]} by {first[0]}, and a key takes one ruling while its value stands")
    if ruling == "accept" and proposal.held:
        raise Refused(2, f"{SAY}: refused · {key} is held: {render_shown(proposal.held)} · nothing written")
    if ruling == "decline" and check_written(root, proposal):
        raise Refused(2, f"{SAY}: refused · {key} is written already with no ruling · remedy: accept it to finish, or take the "
                         f"change out and decline it")
    if ruling == "accept":
        proposal = derive_completed(proposal, given)
    before = ie.read_dirty(root)
    record = write_ruled_proposal(root, build, unit, proposal, subject, ruling, reason.strip())
    for rel in sorted({p[3:] for p in ie.read_dirty(root) - before} | {record}):
        print(f"{SAY}: wrote {render_shown(rel)}")
    for note in proposal.notes if ruling == "accept" else ():
        print(f"{SAY}: yours · {note}")
    print(f"{SAY}: ruled {key} {ruling} · commit what it wrote together")
    return 0


def run_verb(argv, root) -> int:
    """`declarations --build <slug> --unit <id> [--rule <key> accept|decline --reason <text> [--field ...]]`."""
    build, unit = (ai.read_flag(argv, f) for f in ("--build", "--unit"))
    if not build or not unit:
        raise Refused(2, f"{SAY}: refused · adopt {VERB} needs --build and --unit")
    rule = ai.read_flag(argv, "--rule", 2)
    if rule is None:
        return run_scan(root, build[0], unit[0])
    if ie.check_terminal_proof() is None:
        raise Refused(2, f"{SAY}: refused · a ruling is the owner's, and this caller holds no owner proof (standard error is no "
                         f"interactive terminal) · nothing written · {ie.TERMINAL_ROUTE}")
    given = [argv[i + 1] for i, word in enumerate(argv[:-1]) if word == "--field"]
    return set_ruling(root, build[0], unit[0], *rule, (ai.read_flag(argv, "--reason") or [""])[0], given)


def main(argv) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    if argv[:2] == ["--fixture", "--plant"] and len(argv) in (3, 5) and argv[3:] in ([], ["--stub", "terminal"]):
        return run_fixture(argv[2], bool(argv[3:]))
    if not argv or argv[0] != VERB:
        print(__doc__.split("\n\n")[1])
        return 2
    try:
        return run_verb(argv[1:], pathlib.Path(iu.run_git(pathlib.Path.cwd(), "rev-parse", "--show-toplevel").strip()))
    except Refused as e:
        print("\n".join(e.lines))
        return e.code
    except (Unread, iu.LevelError, PolicyRefused, LookupError, RuntimeError, ValueError, OSError) as e:
        print(f"{SAY}: refused · {render_shown(e)}")
        return 2


# ------------------------------------------------------------------------------------------- the plants
FX_POLICY = ai.FX_POLICY
FX_MANIFEST = "ci/legs.json"
#: the legs of a receipt gov wrote, and gov's rows of them as TOOL-dWitnessedBar-28 will have the composition read them
FX_LEGS = ({"tag": "leg.fx.plain", "name": "plain-leg", "argv": ["python", "plain.py"], "ceiling": 60},
           {"tag": "leg.fx.ceiling", "name": "ceiling-leg", "argv": ["python", "slow.py"], "ceiling": 60})
#: text of an adopter's that TOML and a terminal each read as more than text
FX_HOSTILE = 'say "hi"\n[[unit]]\ntag = "unit.forged"\n\x1b[2J\x7f'
FX_HAND = {"name": "hand-leg", "argv": ["python", "mine.py", FX_HOSTILE], "guard": ["src/"]}
FX_LEG_SCHEMA = (f'[kind]\nname = "{LEG_KIND}"\nowner-seat = 1\n'
                 + "".join(f'\n[[field]]\nname = "{name}"\n{rest}\n' for name, rest in (
                     ("name", 'shape = "scalar"'), ("pack", 'shape = "scalar"'),
                     ("argv", 'shape = "scalar"\nwidens = "changes"'), ("guard", 'shape = "set"\nwidens = "remove"'),
                     ("ceiling", 'shape = "scalar"\nwidens = "rises-only"'))))
FX_TERMS = 'DOD_EXTRA="demo-shown:machine"\nHALT_CODES_EXTRA="demo-shown farm-down"  # two\nPHASES_EXTRA=""\n'
FX_ROLE = "house-triager"
FX_LACKS = ("mandatory", "output")
FX_REASON = "it is ours"


def derive_house_text(default="medium", builder="high", more="") -> str:
    return (f'[effort]\ndefault = "{default}"\n\n[effort.roles]\ngov-builder = "{builder}"\ngov-reviewer = "medium"\n\n'
            f'[effort.stages.spec-review]\nsynthesis = "medium"\n\n[effort.profiles.fable]\nmatch = ["fable"]\n{more}')


def derive_role_text(slot) -> str:
    """The reviewer's own role file under another name and workflow, two of the keys it owes taken out."""
    kit = resolve_kit_dir("roles", "roles_lib.py", KIT_DIR)
    text = (kit / "agents" / "gov-reviewer.agent.md").read_text(encoding="utf-8")
    text = re.sub(r"(?m)^(name|workflow): .*$", lambda m: f"{m[1]}: {slot if m[1] == 'name' else 'triage'}", text)
    return re.sub(rf"(?m)^({'|'.join(FX_LACKS)}): .*\n", "", text)


def build_fixture_tree(top, house=None, conf=None, legs=(), role=False, leg_kind=True) -> pathlib.Path:
    """`adopt_instructions.write_fixture_tree`'s adopter with the kinds register, the schemas and gov's own rows of the
    kinds this verb proposes copied out of the kits here, `house`, `conf`, the manifest `legs` and a role file beside
    them, all committed and landed. `leg_kind` False is this tree as it stands: no schema for a leg. A tree with neither a
    house file nor a role file registers neither kind of the roles kit, whose rows each cost a process to read."""
    import gov_tag
    import tag_index
    root = ai.write_fixture_tree(top, {}, FX_POLICY)
    roles, loop = (resolve_kit_dir(*at, KIT_DIR) for at in (("roles", "roles_lib.py"), ("loop", "loop.toml")))
    held, files = (("role", "workflow", "item") if house is not None or role else ("item",)), {}
    for kit, names in ((roles, ("role-row-schema.toml", "workflow-schema.toml", "workflows.toml", "agents/gov-builder.agent.md",
                                "agents/gov-reviewer.agent.md")), (loop, ("loop.toml", "item-schema.toml")),
                       (KIT_DIR, ("principles.toml",))):
        files |= {iu.derive_tool_rel(kit.name, *name.split("/")): (kit / name).read_text(encoding="utf-8") for name in names}
    kinds = [k for k in tomllib.loads((KIT_DIR / "kinds.toml").read_text(encoding="utf-8"))["kind"]
             if k["tag"].partition(".")[2] in (*held, LEG_KIND)]
    spaces = [n for n in tomllib.loads((KIT_DIR / "namespaces.toml").read_text(encoding="utf-8"))["namespace"]
              if n["ns"] in held]
    if leg_kind:
        next(k for k in kinds if k["tag"] == f"kind.{LEG_KIND}")["schema"] = "{prefix}/fx/leg-schema.toml"
        spaces.append({"ns": LEG_KIND, "owner": "fixture", "layer": "layer.flow", "source": "{prefix}/fx/legs.toml"})
        files |= {iu.derive_tool_rel("fx", "leg-schema.toml"): FX_LEG_SCHEMA,
                  iu.derive_tool_rel("fx", "legs.toml"): "\n".join(render_kind_row(LEG_KIND, r) for r in FX_LEGS)}
    names = iu.derive_kit_rel("namespaces.toml")
    files |= {iu.derive_kit_rel("kinds.toml"): "\n".join(render_kind_row("kind", k) for k in kinds),
              names: (root / names).read_text(encoding="utf-8") + "\n" + "\n".join(render_kind_row("namespace", n) for n in spaces)}
    receipt = {"files": [{"path": rel} for rel in files]}
    if legs:
        files[FX_MANIFEST] = json.dumps(list(legs), indent=2)
        receipt["gate_runner"] = {"file": FX_MANIFEST, "emitted": [{k: v for k, v in r.items() if k != "tag"} for r in FX_LEGS]}
    files[RECEIPT] = json.dumps(receipt)
    home = iu.derive_tool_rel(roles.name)
    if house is not None:
        files[f"{home}/house/policy.toml"] = house
    if conf is not None:
        files[CONF] = (root / CONF).read_text(encoding="utf-8") + conf
    if role:
        files[f"{home}/agents/{FX_ROLE}.agent.md"] = derive_role_text(FX_ROLE)
        files[f"{home}/workflows.toml"] += ('\n[[workflow]]\nname = "triage"\ndriver = "agent"\nharness = "none"\n'
                                            f'roles = ["{FX_ROLE}"]\nkind = "single"\nchecklist = "none"\norientation = "none"\n'
                                            'enforced-by = "none — ours"\ntrigger = "when a report comes in"\n')
    gov_tag.write_commit(root, files, "the install, and what the adopter changed")
    ai.write_remote_main(root)
    return root


@contextlib.contextmanager
def set_authority(made_by):
    """The build lease read as `made_by` for the block, its own reader being the memory-tree kit's and dear to start."""
    iu.load_memory_tree_path()
    import build_records
    real = build_records.read_mint_authority
    build_records.read_mint_authority = lambda root, build: ([], made_by)
    try:
        yield
    finally:
        build_records.read_mint_authority = real


class Bench:
    """One plant's tree and its checks: a run of the verb through `core.run_adopt`, and what it left on disk."""

    def __init__(self, root, owner, check):
        self.root, self.owner, self.check = root, owner, check

    def run_core(self, *argv, terminal=False, build=ai.FX_BUILD) -> tuple:
        """`(exit, output)` of `core.py adopt declarations`, each program it starts run in this process, so the standard error a
        case stages is the one its owner proof reads, and a case pays no start; the word is typed for it."""
        import core
        real, out, cwd = subprocess.run, io.StringIO(), os.getcwd()

        def run_here(cmd, *a, **kw):
            name = pathlib.PurePath(str(cmd[1])).name if isinstance(cmd, list) and len(cmd) > 1 else ""
            if name == pathlib.Path(__file__).name:
                return subprocess.CompletedProcess(cmd, main(cmd[2:]))
            if name == "policy_edit.py" and cmd[2] == "set":
                sys.path.append(str(pathlib.Path(cmd[1]).parent))
                import policy_edit
                return subprocess.CompletedProcess(cmd, policy_edit.main(cmd[2:]))
            if name == "gov_record.py":
                import gov_record
                with contextlib.redirect_stdout(io.StringIO()) as wrote:
                    code = gov_record.main(cmd[2:])
                return subprocess.CompletedProcess(cmd, code, wrote.getvalue(), "")
            return real(cmd, *a, **kw)
        try:
            os.chdir(self.root)
            subprocess.run, sys.stdin = run_here, io.StringIO("yes\n")
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(ie.Terminal() if terminal else io.StringIO()):
                lines, rc = core.run_adopt([VERB, "--build", build, "--unit", ai.FX_UNIT, *argv])
        finally:
            subprocess.run, sys.stdin = real, sys.__stdin__
            os.chdir(cwd)
        return rc, out.getvalue() + "\n".join(lines)

    def run_rule(self, key, ruling, *more, **kw) -> tuple:
        return self.run_core("--rule", key, ruling, "--reason", FX_REASON, *more, terminal=self.owner, **kw)

    def run_accept(self, key, *more) -> bool:
        """`accept` of `key`: with the owner's terminal staged it is ruled, and True; with none it is refused with nothing
        on disk, and False, so a plant run with no `--stub` reads the refusal alone."""
        before = self.read_state()
        rc, said = self.run_rule(key, "accept", *more)
        if self.owner:
            self.check(f"{key} accepted", rc == 0 and f"ruled {key} accept" in said, said)
            self.check(f"{key} is one ruling, ratified", self.read_ruling(key) == ("ratified", FX_REASON), str(self.read_ruling(key)))
            return True
        self.check(f"{key} with no terminal is refused, exit 2, nothing written", rc == 2 and "holds no owner proof" in said
                   and self.read_state() == before, said)
        return False

    def run_refused(self, key, ruling, needle, *more) -> None:
        """A ruling refused with exit 2 and `needle` in its last line, no byte of the tree or the index moved."""
        before = self.read_state()
        rc, said = self.run_rule(key, ruling, *more)
        last = said.strip().splitlines()[-1] if said.strip() else ""
        self.check(f"{key} {ruling} refused: {needle}", rc == 2 and needle in last, said)
        self.check(f"{key} {ruling} refused wrote nothing", self.read_state() == before)

    def read_state(self) -> str:
        return iu.run_git(self.root, "status", "--porcelain", "-uall") + iu.run_git(self.root, "diff", "HEAD")

    def read_ruling(self, key):
        import adopt_program
        got = [r["fields"] for r in adopt_program.read_build_records(self.root, ai.FX_BUILD, "ruling")
               if re.fullmatch(re.escape(key) + "(@[0-9a-f]{8})?", r["fields"].get("Subject", ""))]
        return (got[0]["Ruling"], got[0]["Reason"]) if len(got) == 1 else got

    def read_overlay(self, kind) -> list:
        path = self.root / iu.OVERLAY
        return tomllib.loads(path.read_text(encoding="utf-8")).get(kind, []) if path.is_file() else []

    def read_keys(self, **kw) -> list:
        return re.findall(r"(?m)^adopt: proposal (.+?) · from ", self.run_core(**kw)[1])


def arm_all_inputs(b):
    """AC1 and the leg half of AC2, a planted schema standing for the one TOOL-dWitnessedBar-28 lands: each input proposes,
    twice the same keys, and a hand-added leg and a ceiling each land as a row of their own, hostile text kept as text."""
    rc, said = b.run_core()
    keys = b.read_keys()
    b.check("one proposal per customization", rc == 0 and keys == [
        "manifest#ceiling-leg", "manifest#hand-leg", "house#effort.roles.gov-builder", "house#gates.gov-builder",
        "house#gates.gov-reviewer", "conf#DOD_EXTRA.demo-shown:machine", "conf#HALT_CODES_EXTRA.demo-shown",
        "conf#HALT_CODES_EXTRA.farm-down", f"role#{FX_ROLE}"], said)
    b.check("a second run prints the same, byte for byte", b.run_core()[1] == said)
    b.check("nothing of the adopter's reaches the terminal as a control character", "\x1b" not in said and "\x7f" not in said)
    b.check("a model family's table is named as kept", "house · effort.profiles.fable · kept in the house file · no key" in said, said)
    b.check("a role with no gates of its own holds its grant", "gov's role.gov-reviewer declares no gates" in said, said)
    if not b.run_accept("manifest#hand-leg"):
        return
    b.run_accept("manifest#ceiling-leg")
    hand, patch = b.read_overlay(LEG_KIND)
    b.check("the hand-added leg is the adopter's row, its text whole", hand == {"tag": "leg.adopter.hand-leg", "pack": "adopter",
                                                                             **FX_HAND}, str(hand))
    pin = iu.derive_unit_pin(orows.derive_row_canon(orows.read_kind_schema(b.root, LEG_KIND), {**FX_LEGS[1]}))
    b.check("the ceiling is a patch of gov's leg at its pin, the ceiling alone",
            patch == {"tag": "leg.adopter.ceiling-leg", "edges": f"amends=leg.fx.ceiling@{pin}", "ceiling": 900}, str(patch))
    b.check("no table came out of the hostile text", b.read_overlay("unit") == [])
    b.run_accept("house#gates.gov-builder")
    b.check("a grant is a patch of gov's role", b.read_overlay("role")[0]["add"] == {"gates": ["the house leg"]}, str(b.read_overlay("role")))
    b.run_refused("house#gates.gov-reviewer", "accept", "is held: gov's role.gov-reviewer declares no gates")
    b.check("the ruled keys are gone from the next scan", not {"manifest#hand-leg", "manifest#ceiling-leg",
                                                              "house#gates.gov-builder"} & set(b.read_keys()))


def arm_leg_kind(b):
    """AC2, this tree as it stands: both legs print held, an accept writes nothing, and each is asked again."""
    rc, said = b.run_core()
    held = f"  held: kind.{LEG_KIND} registers no schema · {LEG_OWNER} lands it"
    b.check("both print held", rc == 0 and said.splitlines().count(held) == 2, said)
    if not b.owner:
        return
    for key in ("manifest#hand-leg", "manifest#ceiling-leg"):
        b.run_refused(key, "accept", f"{key} is held: kind.{LEG_KIND} registers no schema")
    b.check("both are asked again", b.read_keys() == ["manifest#ceiling-leg", "manifest#hand-leg"])


def arm_house_default(b):
    """AC3: the default and a role above gov's reading are policy values, written through the policy door."""
    rc, said = b.run_core()
    b.check("the default is a proposal", rc == 0 and '  roles.effort.default = "high"' in said.splitlines(), said)
    b.check("so is the role's own", '  roles.effort.gov-builder = "xhigh"' in said.splitlines(), said)
    b.check("and no other", len(b.read_keys()) == 2, said)
    b.check("what the default beats is said", "it also beats what the house file gives gov-builder, gov-reviewer" in said, said)
    if not b.run_accept("house#effort.default"):
        return
    b.run_accept("house#effort.roles.gov-builder")
    got = tomllib.loads((b.root / ".governance/policy.toml").read_text(encoding="utf-8"))
    b.check("both are in the policy file", got.get("roles", {}).get("effort") == {"default": "high", "gov-builder": "xhigh"}, str(got))
    house = f"{iu.derive_tool_rel(resolve_kit_dir('roles', 'roles_lib.py', KIT_DIR).name)}/house/policy.toml"
    ai.write_fixture_commit(b.root, {house: derive_house_text()}, "the house file as gov ships it")
    rc, said = b.run_core()
    b.check("gov's own reading proposes nothing", rc == 0 and "declarations — none proposed" in said, said)


def arm_value_changed(b):
    """DEPL-dShippedRelease-78 AC63: a default the owner declined is asked again once the house file says another, and not while it
    says the same, whatever else in it moved; and a ruling that names no value holds for each."""
    key = "house#effort.default"
    if not b.owner:
        b.run_accept(key)
        return
    rc, said = b.run_rule(key, "decline")
    b.check("the default is declined at the value it had", rc == 0 and key not in b.read_keys(), said)
    ai.write_fixture_commit(b.root, {}, "the ruling")
    house = f"{iu.derive_tool_rel(resolve_kit_dir('roles', 'roles_lib.py', KIT_DIR).name)}/house/policy.toml"
    ai.write_fixture_commit(b.root, {house: derive_house_text("high", more="\n# a note\n")}, "another line of it")
    b.check("the same value is not asked again", key not in b.read_keys())
    ai.write_fixture_commit(b.root, {house: derive_house_text("xhigh")}, "another default")
    b.check("a changed one is, once", b.read_keys().count(key) == 1)
    rc, said = b.run_rule(key, "decline")
    b.check("and takes a ruling of its own", rc == 0 and key not in b.read_keys(), said)
    b.run_refused(key, "decline", f"{key} is ruled already, declined by ")
    by_key = next(p for p in scan_declarations(b.root)[0] if p.key == key)
    b.check("a ruling with no hash holds for every value", derive_ruled({key: ("r", "declined")}, by_key) == ("r", "declined"))


def arm_house_low(b):
    """AC4: a default below the floor is marked, the owner's under `owner-only`, and held under another guard."""
    rc, said = b.run_core()
    b.check("it is marked", rc == 0 and "  below-floor · gov's floor is medium" in said, said)
    if not b.run_accept("house#effort.default"):
        return
    b.check("and written", read_policy_leaf(b.root, "roles.effort.default") == "low")
    iu.run_git(b.root, "reset", "-q", "--hard")
    ai.write_fixture_commit(b.root, {".governance/policy.toml": FX_POLICY + 'policy-file.guard = "agents-with-reason"\n'}, "a wider guard")
    ai.write_remote_main(b.root)
    b.check("under another guard it is held", "  held: policy-file.guard is agents-with-reason" in b.run_core()[1])
    b.run_refused("house#effort.default", "accept", "house#effort.default is held: policy-file.guard is agents-with-reason")


def arm_conf_vocab(b):
    """AC5 and AC6 over the run conf: a term is an item with a computed witness or a drop, ruled once whatever the build."""
    rc, said = b.run_core()
    keys = b.read_keys()
    b.check("each term proposes", rc == 0 and keys == ["conf#DOD_EXTRA.demo-shown:machine", "conf#HALT_CODES_EXTRA.demo-shown",
                                                      "conf#HALT_CODES_EXTRA.farm-down"], said)
    b.check("each witness is history", said.count('  witness = { class = "history"') == 3, said)
    b.check("two terms of one name are two tags", len(set(re.findall(r"(?m)^  tag = (.+)$", said))) == 3, said)
    if not b.owner:
        b.run_accept(keys[0])
        return
    rc, said = b.run_rule(keys[2], "decline")
    b.check("a decline is one ruling, declined, and no row", rc == 0 and b.read_ruling(keys[2]) == ("declined", FX_REASON)
            and not (b.root / iu.OVERLAY).exists(), said)
    b.run_refused(keys[2], "accept", f"{keys[2]} is ruled already, declined by ")
    with set_authority("owner"):
        b.run_accept(keys[0])
    rows = b.read_overlay("item")
    b.check("the term is an item of its step, routed to its exit", [r["tag"] for r in rows] == ["item.deploy.adopter.demo-shown"]
            and rows[0]["routes"] == {"done": "item.deploy.close"}, str(rows))
    ai.write_fixture_commit(b.root, {}, "the rulings")
    b.check("another build is asked neither again", b.read_keys(build="dUpdate") == [keys[1]])
    ai.write_fixture_commit(b.root, {CONF: f'RUN_CLAIMS="on"\n{DIRECTIVES_TABLE}="docs/rows.md"\n'}, "a file of directive rows")
    rc, said = b.run_core()
    b.check("DEPL-dShippedRelease-78 S77: the file of the directives' rows is an input, named as kept", rc == 0 and f"adopt: conf · {DIRECTIVES_TABLE} · kept in "
            f"{CONF} · it holds the text of the DIRECTIVES_EXTRA terms, and no row of the overlay does" in said.splitlines() and not b.read_keys(), said)
    ai.write_fixture_commit(b.root, {CONF: 'RUN_CLAIMS="on"\nDOD_EXTRA="$(date) one"\n'}, "a conf only a shell reads")
    rc, said = b.run_core()
    b.check("a value only a shell reads is said, exit 1", rc == 1 and "not read · .unattended.conf: DOD_EXTRA is no plain value" in said, said)


def arm_role_file(b):
    """AC5 over a role file: its row, its workflow's, and each field it lacks, given by the owner at the accept."""
    rc, said = b.run_core()
    key = f"role#{FX_ROLE}"
    b.check("the role and its workflow are one proposal", rc == 0 and b.read_keys() == [key]
            and f'  tag = "role.adopter.{FX_ROLE}"' in said and '  tag = "workflow.adopter.triage"' in said, said)
    b.check("each field it lacks is named", f"  lacks: {', '.join(FX_LACKS)} · give each to accept" in said, said)
    if not b.owner:
        b.run_accept(key)
        return
    b.run_refused(key, "accept", f"{key} lacks {', '.join(FX_LACKS)}")
    b.run_refused(key, "accept", "the name one of mandatory, output", "--field", "writes=all")
    b.run_accept(key, "--field", "mandatory=no", "--field", "output=its answer")
    role, flow = b.read_overlay("role")[0], b.read_overlay("workflow")[0]
    b.check("both rows stand, whole", role["mandatory"] == "no" and role["writes"] == ["none"] and flow["roles"] == [FX_ROLE], str((role, flow)))


#: An owner's accept in a process of its own that dies at one of its steps, no handler of it run.
FX_DIES = """import os, pathlib, sys
sys.path.insert(0, %r)
import adopt_declarations as ad
module, name = %r
setattr({"ai": ad.ai, "ie": ad.ie}[module], name, lambda *a, **kw: os._exit(9))
with ad.set_authority("owner"):
    ad.set_ruling(pathlib.Path(%r), %r, %r, %r, "accept", "r", [])
"""


def arm_dies(b):
    """An accept that dies between the overlay and the render, and between the render and the ruling, leaves a key nothing
    ruled; the next accept finishes it, and the row stands once. A refused ruling and a held lease leave no byte."""
    key = "conf#DOD_EXTRA.demo-shown:machine"
    for step in (("ie", "run_render"), ("ai", "write_ruling")):
        code = FX_DIES % (str(KIT_DIR), step, str(b.root), ai.FX_BUILD, ai.FX_UNIT, key)
        p = subprocess.run([sys.executable, "-c", code], cwd=str(b.root), capture_output=True, encoding="utf-8")
        b.check(f"killed at {step[1]}: the row stands and no ruling names it", p.returncode == 9 and len(b.read_overlay("item")) == 1
                and b.read_ruling(key) == [], p.stdout + p.stderr)
        b.check("the scan says so", "  written already, with no ruling: accept it to finish" in b.run_core()[1])
    if not b.owner:
        b.run_accept(key)
        return
    b.run_refused(key, "decline", f"{key} is written already with no ruling")
    b.run_accept(key)
    b.check("the row stands once", len(b.read_overlay("item")) == 1, str(b.read_overlay("item")))
    iu.run_git(b.root, "add", "-A")
    iu.run_commit(b.root, "the accept, finished")
    rc, said = iu.run_render(b.root, "--check-render", "--scope", "charter")
    b.check("the render reads the row that landed", rc == 0, said)
    other = "conf#HALT_CODES_EXTRA.farm-down"
    with set_authority(f"lease-{ai.FX_BUILD}"):
        b.run_refused(other, "accept", f"the build lease of {ai.FX_BUILD} is held by this session")
    write = ai.write_ruling
    try:
        ai.write_ruling = lambda *a: (_ for _ in ()).throw(Refused(2, "the door says no"))
        b.run_refused(other, "accept", "the door says no")
    finally:
        ai.write_ruling = write


def arm_clean(b):
    """An adopter with no overlay and none of the inputs ends clean, by the command an update's order spells."""
    rc, said = b.run_core()
    b.check("exit 0, none proposed", rc == 0 and said.splitlines()[-1].startswith("adopt: declarations — none proposed · looked at "), said)
    b.check("each input it lacks is named", all(f"adopt: {name} · not here: " in said for name in ("manifest", "house", "role")), said)
    argv = ("--rule", "house#effort.default", "accept", "--reason", FX_REASON)
    rc, said = b.run_core(*argv)
    b.check("a ruling with no terminal is refused by the core, exit 2", rc == 2 and "holds no owner proof" in said, said)
    p = subprocess.run([sys.executable, __file__, VERB, *ai.FX_UNIT_ARGS, *argv], cwd=str(b.root), capture_output=True,
                       encoding="utf-8", stdin=subprocess.DEVNULL)
    b.check("and by this module, started past the core", p.returncode == 2 and "holds no owner proof" in p.stdout, p.stdout + p.stderr)
    b.check("nothing written", b.read_state() == "")


#: each plant, what `build_fixture_tree` plants for it, and its arm
FX_CHANGED = (FX_LEGS[0], {**FX_LEGS[1], "ceiling": 900}, FX_HAND)
FX_GRANTS = '\n[gates]\ngov-builder = ["lexicon naming predicates", "the house leg"]\ngov-reviewer = ["the house leg"]\n'
PLANTS = {
    "all-inputs": (arm_all_inputs, {"legs": FX_CHANGED, "house": derive_house_text(builder="xhigh", more=FX_GRANTS),
                                    "conf": FX_TERMS, "role": True}),
    "leg-kind-unregistered": (arm_leg_kind, {"legs": FX_CHANGED, "leg_kind": False}),
    "house-default": (arm_house_default, {"house": derive_house_text("high", "xhigh")}),
    "house-low": (arm_house_low, {"house": derive_house_text("low")}),
    "value-changed": (arm_value_changed, {"house": derive_house_text("high")}),
    "conf-vocab": (arm_conf_vocab, {"conf": FX_TERMS}),
    "role-file": (arm_role_file, {"role": True}),
    "dies": (arm_dies, {"conf": FX_TERMS}),
    "clean": (arm_clean, {"conf": ""}),
}


def run_fixture(plant, owner) -> int:
    """One plant over a scratch adopter under the temp folder, with `owner` the owner's terminal staged: each expectation
    `held` or `MISSED`; exit 0 held, 1 missed, 2 not built."""
    if plant not in PLANTS:
        print(f"{SAY}: no plant {plant!r}; the plants are {', '.join(PLANTS)}")
        return 2
    from check_layers import build_scratch_dir
    bad = []

    def check(case, held, said=""):
        print(f"{SAY}: fixture · {plant} · {case} · {'held' if held else 'MISSED'}")
        if not held:
            bad.append(f"{case}: {render_shown(said[-1500:])}")

    arm, planted = PLANTS[plant]
    # one plant's decline reads the lease for real; the others need no answer but `owner`
    lease = contextlib.nullcontext() if plant == "conf-vocab" else set_authority("owner")
    with build_scratch_dir(prefix="ad-") as top, lease:
        try:
            arm(Bench(build_fixture_tree(top, **planted), owner, check))
        except (Refused, Unread, iu.LevelError, OSError, ValueError, LookupError) as e:
            print(f"{SAY}: fixture · {plant} · not built: {type(e).__name__} {render_shown(e)}")
            return 2
    for why in bad:
        print(f"{SAY}: fixture · {plant} · MISSED {why}")
    print(f"{SAY}: fixture · {plant} · {'MISSED' if bad else 'held'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
