#!/usr/bin/env python3
"""plan_streams.py — a build's units grouped into streams several node units can take at once (TOOL-dIndexedDesign-15).

    python <prefix>/memory-tree/plan_streams.py when | context | check <slug>
    python <prefix>/memory-tree/plan_streams.py write <slug> --from <file>
    python <prefix>/memory-tree/plan_streams.py --fixture [--plant <case>]

Exit 0 held · 1 a finding, or `when`'s skip · 2 a refusal: an unknown slug, a policy or spec read that refused, a
build with no unit to plan, or a malformed call. Each verb is described in this kit's README, "The stream planner".
"""
from __future__ import annotations

import itertools
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib

sys.dont_write_bytecode = True
KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
import backlog  # noqa: E402  siblings of this file, reached by the path insert above
import build_records  # noqa: E402
import design_lib  # noqa: E402
import gen_build_index  # noqa: E402
import record_kinds  # noqa: E402
from design_lib import read_design_policy  # noqa: E402
from tree_lib import TERMINAL, _id_alternation, build_spec_path_re  # noqa: E402

# TWO UNITS CAN RUN AT ONCE where a plan puts them in two streams, whatever their orders, or in one stream at one
# order: streams are taken by different node units and no head orders them.
# WHAT THIS MODULE DOES NOT CHECK: a spec git does not track; an edit no spec declares; a root file with no `.` in its
# name, which `design_lib.check_meet_path` reads as no path; a `consumes-from` edge across two streams, which the pick
# waits on; and how many streams a plan holds.

SAY = "plan-streams"
KIND = "stream-plan"          # the record kind, and the build README's opt-in key
EXIT_UNARMED = 3              # a harness case where no review harness is installed beside this kit


class PlanRefusal(ValueError):
    """A read this module cannot answer from, its message naming what refused: exit 2, never a finding."""


# ------------------------------------------------------------------------------------------ the reads
def read_build_home(root, slug) -> tuple:
    """`(conf, memory root)` of the tree at `root`; a DesignRefusal where `slug` names no build folder with a README."""
    conf = gen_build_index.load_conf(str(root))
    m = conf["MEMORY_ROOT"]
    design_lib.check_build_readme(root, slug, m)
    return conf, m


def read_build_units(root, slug, done=False) -> tuple:
    """`(units, unread)`: the unit record of each of the build's tracked specs whose status is not terminal, and of the
    terminal ones too under `done`, ordered by id as the build index orders them, and the path of each spec carrying no
    status header."""
    conf, m = read_build_home(root, slug)
    place, units, unread = build_spec_path_re(m), [], []
    for rel in design_lib.read_tracked_builds(root, m):
        if not (place.match(rel) and rel.startswith(f"{m}/builds/{slug}/") and rel.endswith(".md")):
            continue
        if not pathlib.Path(root, rel).is_file():
            continue   # tracked and deleted in the working tree: no unit to plan
        unit = gen_build_index.parse_spec(str(pathlib.Path(root, rel)), _id_alternation(conf))
        if unit is None:
            unread.append(rel)
        elif done or unit["status"] not in TERMINAL:
            units.append(unit)
    return sorted(units, key=lambda u: gen_build_index._roster_sort_key(u["id"])), unread


def read_foreign_rows(root, slug) -> list:
    """`[(this build's unit, the other build's unit, path, acknowledged, the other build)]`: the overlap record's rows of
    this build, from the join that writes them, never a second parse of the record."""
    _conf, m = read_build_home(root, slug)
    designs = design_lib.read_live_designs(root, design_lib.read_tracked_builds(root, m), m)
    homes = {d.unit: d.build for d in designs}
    rows = design_lib.derive_design_overlaps(root, (), {d.path for d in designs if d.build == slug}, m, designs)
    turned = [(a, b, path, said) if homes[a] == slug else (b, a, path, said) for a, b, path, said in rows]
    return [(mine, other, path, said, homes[other]) for mine, other, path, said in turned]


def read_newest_record(root, slug, kind) -> str | None:
    """The build's `kind` record of the highest `<n>`, repo-relative, or None."""
    _conf, m = read_build_home(root, slug)
    held = [(int(hit[1]), p) for p in pathlib.Path(root, m, "builds", slug, "build").glob(f"*-{kind}-*.md")
            if (hit := re.search(rf"-{kind}-([0-9]+)\.md$", p.name))]
    return max(held)[1].relative_to(root).as_posix() if held else None


def parse_stream_plan(text) -> list:
    """`[(stream name, [(unit id, order), ...]), ...]` of the first TOML fence of `text`, a malformed entry left out:
    `check_stream_plan` names each of those, so this reads what the arms can grade and never raises."""
    hit = record_kinds.TOML_FENCE_RE.search(text)
    try:
        streams = tomllib.loads(hit.group(1)).get("stream") if hit else None
    except tomllib.TOMLDecodeError:
        streams = None
    out = []
    for stream in streams if isinstance(streams, list) else ():
        units = stream.get("units") if isinstance(stream, dict) else None
        out.append((str(stream.get("name")) if isinstance(stream, dict) else "", [
            (u["id"], u["order"]) for u in (units if isinstance(units, list) else ())
            if isinstance(u, dict) and isinstance(u.get("id"), str) and type(u.get("order")) is int]))
    return out


def render_plan_lines(plan) -> list:
    """The TOML lines of a plan, one `[[stream]]` table per stream and one line per unit."""
    out = []
    for name, units in plan:
        out += [*([""] if out else []), "[[stream]]", f"name = {json.dumps(name)}", "units = [",
                *(f"  {{ id = {json.dumps(uid)}, order = {order} }}," for uid, order in units), "]"]
    return out


# ------------------------------------------------------------------------------------------- the arms
def check_stream_pairing(plan, units, pairs) -> tuple:
    """`(findings, notes)` of `plan`, `parse_stream_plan`'s answer, over the build's `units` and its overlap rows
    `pairs`. A finding is a unit planned other than once or not of the build (`coverage`), two units of one stream
    planned against their declared orders (`order`), two units that can run at once whose write sets meet (`pairing`),
    or one of unknown write set beside a unit it can run at once with (`unknown`). A unit of `units` whose status is
    terminal is done: the plan may name it or not, and it runs at once with nothing. A note is one line per overlap row,
    which this build's plan cannot sequence and `design.overlap` has already disposed."""
    known, done = {u["id"]: u for u in units}, {u["id"] for u in units if u["status"] in TERMINAL}
    entries = [(at, name, uid, order) for at, (name, held) in enumerate(plan) for uid, order in held]
    homes = {}
    for _at, name, uid, _order in entries:
        homes.setdefault(uid, []).append(name)
    findings = [f"coverage — {uid} ({', '.join(names)}) · is no unit of the build left to plan"
                for uid, names in homes.items() if uid not in known]
    findings += [f"coverage — {uid} ({', '.join(names)}) · is planned {len(names)} times, and a unit is planned once"
                 for uid, names in homes.items() if uid in known and len(names) > 1]
    findings += [f"coverage — {uid} · is in no stream" for uid in known if uid not in homes and uid not in done]
    alone = {}
    for a, b in itertools.combinations([e for e in entries if e[2] in known and e[2] not in done], 2):
        (at_a, name_a, uid_a, order_a), (at_b, name_b, uid_b, order_b) = a, b
        if uid_a == uid_b:
            continue
        one, two = known[uid_a], known[uid_b]
        if at_a == at_b and None not in (one["order"], two["order"]):
            if (one["order"] < two["order"] and order_a >= order_b) or (one["order"] > two["order"] and order_a <= order_b):
                findings.append(f"order — {uid_a} · {uid_b} ({name_a}) · declared at orders {one['order']} and "
                                f"{two['order']}, planned at {order_a} and {order_b}")
        if at_a == at_b and order_a != order_b:
            continue   # one stream, two orders: its units run in turn
        for (uid, name, unit), (other, far) in (((uid_a, name_a, one), (uid_b, name_b)),
                                                ((uid_b, name_b, two), (uid_a, name_a))):
            if unit["writes"] is None:
                alone.setdefault(uid, f"unknown — {uid} ({name}) · {other} ({far}) · the first has no Files touched "
                                      f"sub-head, and the two can run at once")
        meet = design_lib.derive_write_meet(one["writes"], two["writes"])
        if meet:
            findings.append(f"pairing — {uid_a} ({name_a}) · {uid_b} ({name_b}) · {max(meet, key=len)}")
    findings += alone.values()
    notes = [f"foreign overlap — {mine} ({', '.join(homes.get(mine, ['unplanned']))}) · {other} · {path} · "
             f"{'' if said else 'un'}acknowledged" for mine, other, path, said, _build in pairs]
    return findings, notes


def check_plan_text(root, slug, text, units) -> tuple:
    """`(findings, notes)` of a stream plan's text at a path of the build's `build/` folder: the kind's own shape
    check, then the arms."""
    _conf, m = read_build_home(root, slug)
    shape = record_kinds.check_stream_plan(text, f"{m}/builds/{slug}/build/{KIND}.md", root)
    findings, notes = check_stream_pairing(parse_stream_plan(text), units, read_foreign_rows(root, slug))
    return [f"shape — {red}" for red in shape] + findings, notes


# ------------------------------------------------------------------------------------------- the verbs
def run_when(root, slug) -> tuple:
    """`(lines, exit)`: whether the planning workflow runs for the build, and why."""
    _conf, m = read_build_home(root, slug)
    value = read_design_policy("design.streams-when", root)
    if value == "always":
        return [f"run — design.streams-when is {value}"], 0
    if value == "off":
        return [f"skip — design.streams-when is {value}"], 1
    asked = gen_build_index.parse_front_matter(str(pathlib.Path(root, m, "builds", slug, "README.md")), slug).get(KIND)
    if asked:
        return [f"run — design.streams-when is {value}, and the build README carries {KIND}: {asked}"], 0
    return [f"skip — design.streams-when is {value}, and the build README carries no {KIND}: date"], 1


def run_context(root, slug) -> tuple:
    """`(lines, exit)`: what the planner groups by."""
    units, unread = read_build_units(root, slug)
    out = [read_newest_record(root, slug, "overlap") or "overlap record: none yet"]
    for u in units:
        writes = "unknown" if u["writes"] is None else " ".join(u["writes"]) or "none"
        out.append(f"unit {u['id']} · order {'none' if u['order'] is None else u['order']} · writes {writes}")
    out += [f"unread {rel} · no status header, so no unit is read from it" for rel in unread]
    out += [f"meets {a['id']} · {b['id']} · {max(meet, key=len)}" for a, b in itertools.combinations(units, 2)
            if (meet := design_lib.derive_write_meet(a["writes"], b["writes"]))]
    held = {}   # the other build -> whether each of its overlaps is acknowledged
    for *_row, said, build in read_foreign_rows(root, slug):
        held.setdefault(build, []).append(said)
    out += [f"foreign {build} · {len(said)} overlap(s) · {said.count(False)} unacknowledged" for build, said in held.items()]
    return out, 0


def run_write(root, slug, source) -> tuple:
    """`(lines, exit)`: the plan in the TOML file `source` graded, and written as the next record where nothing is
    found. The record is composed from the parsed plan, never from the file's own text."""
    if not backlog.check_build_slug(slug):   # before any read, since this verb writes into the build's folder
        raise PlanRefusal(f"{slug!r} is no build slug")
    units, _unread = read_build_units(root, slug)
    if not units:
        raise PlanRefusal(f"{slug} holds no unit outside {' and '.join(TERMINAL)}, so there is nothing to plan")
    text = pathlib.Path(source).read_bytes().decode("utf-8").replace("\r\n", "\n")
    findings, notes = check_plan_text(root, slug, f"```toml\n{text}\n```\n", units)
    if findings:
        return findings + notes, 1
    plan = parse_stream_plan(f"```toml\n{text}\n```\n")
    ids = " ".join(sorted((uid for _name, held in plan for uid, _order in held), key=gen_build_index._roster_sort_key))
    first = min(units, key=lambda u: (u["order"] is None, u["order"] or 0))["id"]

    def place(body):
        """The binding line `write_record` gave the first unit alone, serving every planned unit."""
        return body.replace(f" {KIND} {first}\n", f" {KIND} {ids}\n", 1)

    def check(rel, body):
        reds = record_kinds.check_stream_plan(body, rel, root)
        if reds:
            raise PlanRefusal("; ".join(reds))
    rel = build_records.write_record(root, slug, first, KIND, f"the streams of {slug}", [],
                                     lines=["```toml", *render_plan_lines(plan), "```"], place=place, check=check)
    return notes + [rel], 0


def run_check(root, slug) -> tuple:
    """`(lines, exit)`: the build's newest stream-plan record graded over the specs and the overlap rows as they stand, a
    unit that closed since it was planned read as done, so a build's progress reds no plan."""
    rel = read_newest_record(root, slug, KIND)
    if rel is None:
        return [f"coverage — {slug} holds no {KIND} record"], 1
    findings, notes = check_plan_text(root, slug, pathlib.Path(root, rel).read_bytes().decode("utf-8"),
                                      read_build_units(root, slug, done=True)[0])
    return findings + notes + [f"{SAY}: {rel} · {len(findings)} finding(s)"], 1 if findings else 0


def run_verb(root, argv) -> tuple:
    """`(lines, exit)` of one verb's argv at `root`; a refusal is exit 2, never a finding or a skip."""
    try:
        if len(argv) == 2 and argv[0] in ("when", "context", "check"):
            return {"when": run_when, "context": run_context, "check": run_check}[argv[0]](root, argv[1])
        if len(argv) == 4 and argv[0] == "write" and argv[2] == "--from":
            return run_write(root, argv[1], argv[3])
    except (ValueError, OSError, gen_build_index.Problem) as exc:   # PlanRefusal, DesignRefusal, a policy refusal
        return [f"{SAY}: REFUSING — {exc}"], 2
    return [f"{SAY}: REFUSING — usage: when <slug> | context <slug> | write <slug> --from <file> | check <slug>"], 2


# ------------------------------------------------------------------------------------------ the fixture
FX_BUILD, FX_OTHER, FX_DAY = "tPlan", "tOther", "2026-11-02"
FX_ONE, FX_TWO, FX_THREE, FX_FOUR = (f"TOOL-{FX_BUILD}-{n}" for n in (1, 2, 3, 4))
FX_FAR = f"TOOL-{FX_OTHER}-1"
FX_SHARED, FX_LAST, FX_ROOT = "kits/a/one.py", "kits/b/four.py", ".memory-tree.conf"
#: each fixture unit's declared order and write set: units one and three share a file, unit four one with the other build
FX_UNITS = {FX_ONE: (1, [FX_SHARED]), FX_TWO: (1, ["kits/a/two.py"]), FX_THREE: (2, [FX_SHARED]), FX_FOUR: (2, [FX_LAST])}
FX_PLAN = [("left", [(FX_ONE, 1), (FX_THREE, 2)]), ("right", [(FX_TWO, 1), (FX_FOUR, 2)])]
#: a planted plan, and the words its one finding must hold; a case with no plan of its own runs `FX_PLAN`
FX_PLANS = {
    "pair-same-order": ([("left", [(FX_ONE, 1), (FX_TWO, 1), (FX_THREE, 2)]), ("right", [(FX_FOUR, 1)])],
                        f"pairing — {FX_ONE} (left) · {FX_TWO} (left) · {FX_SHARED}"),
    "pair-cross-stream": ([("left", [(FX_ONE, 1), (FX_TWO, 2)]), ("right", [(FX_THREE, 2), (FX_FOUR, 2)])],
                          f"pairing — {FX_ONE} (left) · {FX_THREE} (right) · {FX_SHARED}"),
    "pair-root-file": (FX_PLAN, f"pairing — {FX_ONE} (left) · {FX_TWO} (right) · {FX_ROOT}"),
    "order-reversed": ([("left", [(FX_ONE, 2), (FX_THREE, 1)]), FX_PLAN[1]], "order — "),
    "unit-missing": ([FX_PLAN[0], ("right", [(FX_TWO, 1)])], f"coverage — {FX_FOUR} · is in no stream"),
    "unit-twice": ([("left", [*FX_PLAN[0][1], (FX_FOUR, 3)]), FX_PLAN[1]], f"coverage — {FX_FOUR} (left, right)"),
    "unit-foreign": ([FX_PLAN[0], ("right", [*FX_PLAN[1][1], (FX_FAR, 3)])], f"coverage — {FX_FAR} (right)"),
    "unknown-writes": (FX_PLAN, f"unknown — {FX_TWO} (right) · "),
}
#: the run-decision cases: the policy value committed, whether the README asks, and what `when` answers
FX_WHEN = {"when-off": ("off", True, "skip — ", 1), "when-always": ("always", False, "run — ", 0),
           "when-opt-in-asked": (None, True, "run — ", 0), "when-opt-in-silent": (None, False, "skip — ", 1)}
PLANTS = (*FX_PLANS, "foreign-row", *FX_WHEN, "write", "recheck", "closed-unit", "absent-unit", "parallel-step", "harness-skip",
          "harness-run")
#: node over a rendered harness as the runtime evaluates it, an `agent` stub recording each spawn
FX_STUB = r"""
const got = JSON.parse(require('fs').readFileSync(0, 'utf8'))
const src = require('fs').readFileSync(got.script, 'utf8').replace(/^\s*export\s+const\s+meta\s*=/m, 'const meta =')
const Fn = Object.getPrototypeOf(async function () {}).constructor
const spawns = []
const agent = async (prompt, opts) => { spawns.push(Object.assign({ prompt: prompt }, opts)); return got.answer }
new Fn('agent', 'phase', 'log', 'args', src)(agent, () => {}, () => {}, got.args)
  .then((out) => ({ out: out }), (e) => ({ threw: e.message }))
  .then((end) => process.stdout.write(JSON.stringify(Object.assign({ spawns: spawns }, end))))
"""


def render_fixture_spec(uid, order, writes) -> tuple:
    """`(path, text)` of one fixture spec: the agreement fixture's conforming spec with an `order` verb, its Files
    touched sub-head dropped where `writes` is None."""
    rel, text = design_lib.build_agreement_spec(uid, 2, writes or [])
    text = text.replace("· streams tooling\n", f"· streams tooling · order {order}\n")
    return rel, text if writes is not None else text.replace("### Files touched (estimate)", "### Notes")


def write_fixture(top, plant) -> pathlib.Path:
    """The plant's repository under `top`: the build `tPlan` of four specs, the live build `tOther` whose one spec
    meets the fourth, and a committed policy file where the case sets the key."""
    from research_returns import write_commit, write_files, run_git   # noqa: E402  the kit's fixture writers
    root = pathlib.Path(top, "repo")
    value, asked, *_want = FX_WHEN.get(plant, (None, False))
    files = {".memory-tree.conf": 'MEMORY_ROOT=memory\nDISCIPLINES="tooling"\nFAMILIES="tooling:TOOL"\n'}
    for slug, ids in ((FX_BUILD, list(FX_UNITS)), (FX_OTHER, [FX_FAR])):
        key = f"{KIND}: {FX_DAY}\n" if asked and slug == FX_BUILD else ""
        files[f"memory/builds/{slug}/README.md"] = f"---\nslug: {slug}\nopened: {FX_DAY}\nids: {' '.join(ids)}\n{key}---\n\n# {slug}\n"
    for uid, (order, writes) in {**FX_UNITS, FX_FAR: (1, [FX_LAST])}.items():
        if uid == FX_TWO and plant in ("pair-same-order", "unknown-writes"):
            writes = None if plant == "unknown-writes" else [*writes, FX_SHARED]
        if uid in (FX_ONE, FX_TWO) and plant == "pair-root-file":
            writes = [*writes, FX_ROOT]
        rel, text = render_fixture_spec(uid, order, writes)
        files[rel] = text
    if value:
        files[".governance/policy.toml"] = f'design.streams-when = "{value}"\n'
    write_files(root, files)
    for args in (("init", "-q", "--template="), ("symbolic-ref", "HEAD", "refs/heads/main")):
        p = run_git(root, *args)
        if p.returncode:
            raise ValueError(f"the fixture's git {args[0]} refused: {p.stderr.strip()}")
    write_commit(root, "plan-streams fixture")
    return root


def check_plan_plant(top, root, plant) -> tuple:
    """A planted plan through `write`: refused with exactly its own finding and no record, or, with nothing planted,
    written with exit 0."""
    plan, want = FX_PLANS.get(plant, (FX_PLAN, None))
    (top / "plan.toml").write_text("\n".join(render_plan_lines(plan)) + "\n", encoding="utf-8", newline="\n")
    lines, rc = run_verb(root, ["write", FX_BUILD, "--from", str(top / "plan.toml")])
    held = read_newest_record(root, FX_BUILD, KIND)
    if want is None:
        return lines, rc == 0 and held is not None and lines[-1] == held
    arms = [ln for ln in lines if not ln.startswith(("foreign overlap — ", "shape — "))]
    return lines, rc == 1 and held is None and len(arms) == 1 and arms[0].startswith(want)


def check_foreign_plant(top, root) -> tuple:
    """The other build's overlap counted by `context`, printed by `write` and by `check`, and red in none."""
    row = f"{FX_FOUR} · {FX_FAR} · {FX_LAST} · unacknowledged"
    seen, rc = run_verb(root, ["context", FX_BUILD])
    lines, ok = check_plan_plant(top, root, None)
    again, rc2 = run_verb(root, ["check", FX_BUILD])
    note = "foreign overlap — " + row.replace(" · ", " (right) · ", 1)
    return seen + lines + again, (rc == 0 and f"foreign {FX_OTHER} · 1 overlap(s) · 1 unacknowledged" in seen and seen[0] == "overlap record: none yet"
                                  and ok and note in lines and rc2 == 0 and note in again)


def check_write_plant(top, root, plant) -> tuple:
    """Two plans written as two records, each serving every unit; then, under `recheck`, a spec revised to meet a unit
    of the other stream, which reds the newest one; under `closed-unit` the same spec revised so and closed, which reds
    nothing; and under `absent-unit` that spec gone, which reds the plan naming its unit."""
    out, ok = [], True
    for n in (1, 2):
        lines, held = check_plan_plant(top, root, None)
        text = pathlib.Path(root, lines[-1]).read_text(encoding="utf-8") if held else ""
        ok = (ok and lines[-1].endswith(f"-build-{FX_ONE}-{KIND}-{n}.md") and text.startswith("# ")
              and f":** {KIND} {' '.join(FX_UNITS)}\n" in text and text.count("```toml") == 1
              and not record_kinds.check_stream_plan(text, lines[-1], root))
        out += lines
    rel, text = render_fixture_spec(FX_FOUR, 2, [FX_LAST, FX_SHARED])
    if plant in ("recheck", "closed-unit"):
        shut = re.sub(r"^\*\*Status:\*\* [A-Z]+ ", "**Status:** CLOSED ", text, count=1, flags=re.M)
        pathlib.Path(root, rel).write_text(shut if plant == "closed-unit" else text, encoding="utf-8", newline="\n")
    if plant == "absent-unit":
        pathlib.Path(root, rel).unlink()
    lines, rc = run_verb(root, ["check", FX_BUILD])
    want = {"recheck": f"pairing — {FX_THREE} (left) · {FX_FOUR} (right) · {FX_SHARED}",
            "absent-unit": f"coverage — {FX_FOUR} (right) · is no unit of the build left to plan"}.get(plant)
    return out + lines, ok and ((rc == 1 and want in lines) if want else rc == 0)


def check_parallel_plant() -> tuple:
    """The build-order region's three verdicts over the shared rule, a step meeting on a root file alone among them,
    and the pairs the rule returns."""
    one, two = {"id": "a", "writes": ["tools/", "kits/a/"]}, {"id": "b", "writes": ["prose", FX_SHARED]}
    root = [{"id": "e", "writes": [FX_SHARED, FX_ROOT]}, {"id": "f", "writes": [FX_ROOT, FX_LAST]}]
    steps = [("no", [one, two]), ("yes", [one, {"id": "c", "writes": ["tools/", FX_LAST]}]),
             ("unknown", [one, {"id": "d", "writes": None}]), ("no", root)]
    said = [(want, gen_build_index.derive_parallel_step(step)) for want, step in steps]
    meets = [design_lib.derive_write_meet(a["writes"], b["writes"]) for a, b in ((one, two), root)]
    return ([f"parallel {said} · meets {meets}"],
            all(want == got for want, got in said) and meets == [("kits/a/", FX_SHARED), (FX_ROOT, FX_ROOT)])


def run_harness_stub(script, args, answer) -> dict:
    """`{"spawns", "out" or "threw"}` of the rendered harness `script` run by node under an `agent` stub that answers
    every spawn with `answer`."""
    node = shutil.which("node")
    if not node:
        raise ValueError("no node on PATH, so the rendered harness was not run")
    status, out, err = design_lib.run_bounded([node, "-e", FX_STUB], None, 120,
                                              stdin=json.dumps({"script": str(script), "args": args, "answer": answer}))
    if status:
        raise ValueError(f"node over {pathlib.Path(script).name} exited {status}: {err.strip()[-300:]}")
    return json.loads(out)


def check_harness_plant(plant) -> tuple:
    """The planning workflow under the stub: a skip spawns nothing, and a run spawns the one planner, typed and at the
    effort it was handed, its prompt naming the context verb; a call with no `roles` throws before any spawn."""
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    script = resolve_kit_dir("workflows", "plan-streams.js", KIT) / "plan-streams.js"
    call = {"repo": "/repo", "slug": FX_BUILD, "roles": {"planner": "gov-planner"}, "efforts": {"planner": "high"}}
    if plant == "harness-skip":
        got = run_harness_stub(script, {**call, "when": "skip — nothing asks"}, None)
        return [json.dumps(got, ensure_ascii=False)], got == {"spawns": [], "out": {"skipped": "skip — nothing asks"}}
    call["when"] = "run — the owner asked"
    got = run_harness_stub(script, call, {"outcome": "grouped", "record": "memory/plan.md", "reason": "grouped"})
    red = run_harness_stub(script, call, {"outcome": "probe", "reason": "pairing — a\npairing — b"})
    bare = run_harness_stub(script, {k: v for k, v in call.items() if k != "roles"}, None)
    spawn = got["spawns"][0] if len(got["spawns"]) == 1 else {}
    ok = (spawn.get("label") == f"{FX_BUILD} · streams · planner" and spawn.get("agentType") == "gov-planner"
          and spawn.get("effort") == "high" and "plan_streams.py context" in spawn.get("prompt", "")
          and got.get("out") == {"record": "memory/plan.md"} and red.get("out") == {"findings": ["pairing — a", "pairing — b"]}
          and bare["spawns"] == [] and "`roles`" in bare.get("threw", ""))
    return [json.dumps(x, ensure_ascii=False) for x in (got, red, bare)], ok


def run_fixture(plant) -> tuple:
    """`--fixture [--plant <case>]`: the case's repository under the system temp directory, its case run, then one
    `PASS`, `FAIL` or `unarmed` line. -> `(lines, exit)`."""
    label = plant or "none"
    if plant is not None and plant not in PLANTS:
        return [f"{SAY}: refused · no plant {plant!r}: the plants are {', '.join(PLANTS)}"], 2
    from deviation_join import remove_tree, set_fixture_env   # noqa: E402  the kit's fixture helpers
    top = pathlib.Path(tempfile.mkdtemp(prefix="ps-"))
    try:
        with set_fixture_env():
            if (plant or "").startswith("harness-"):
                lines, ok = check_harness_plant(plant)
            elif plant == "parallel-step":
                lines, ok = check_parallel_plant()
            else:
                root = write_fixture(top, plant)
                if plant in FX_WHEN:
                    lines, rc = run_verb(root, ["when", FX_BUILD])
                    ok = rc == FX_WHEN[plant][3] and lines[0].startswith(FX_WHEN[plant][2])
                elif plant == "foreign-row":
                    lines, ok = check_foreign_plant(top, root)
                elif plant in ("write", "recheck", "closed-unit", "absent-unit"):
                    lines, ok = check_write_plant(top, root, plant)
                else:
                    lines, ok = check_plan_plant(top, root, plant)
    except LookupError as exc:
        return [f"{SAY}: fixture {label} · unarmed: {exc}"], EXIT_UNARMED
    except (ValueError, OSError, subprocess.SubprocessError, gen_build_index.Problem) as exc:
        return [f"{SAY}: fixture {label} could not be built: {exc}"], 2
    finally:
        remove_tree(top)
    return lines + [f"{SAY}: fixture {label} · {'PASS' if ok else 'FAIL'}"], 0 if ok else 1


def main(argv) -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    if argv[:1] == ["--fixture"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--plant")):
        lines, rc = run_fixture(argv[2] if len(argv) == 3 else None)
    else:
        lines, rc = run_verb(design_lib.read_repo_root(), argv)
    for line in lines:
        print(line)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
