#!/usr/bin/env python3
"""shape_run.py — the parser of the `review-shape` line and the conformance of the shape-run kind
(TOOL-dTotalRecall-11).

    python <prefix>/memory-tree/shape_run.py --parse-line <line>   # its fields, one `key=value` each
    python <prefix>/memory-tree/shape_run.py --parse-file <path>   # every non-empty line of a file
    python <prefix>/memory-tree/shape_run.py --check               # each shape-run record against its line
    python <prefix>/memory-tree/shape_run.py --fixture --plant <case>   # the check over one planted record

THE GRAMMAR. Every review exit prints one byte-stable `review-shape` line, rendered by the review
harness's `renderShapeLine`, and `SHAPE_RE` is that line's one grammar: the kind, round, intensity and
stage, the nine counts, `agents` and `out-tokens`, with `coverage=` optional (only a run given that
argument writes it) and `merged=` optional (lines before TOOL-dFairHearing-5 lack it) and the four `review.cost` fields `trigger=`, `shape=`, `efforts=` and `role-sha=` optional together
at the end (lines before TOOL-dDeclaredLoop-20 lack them). A count the stage has not produced is `-` and
stays `-`, never `0`. `SHAPE_FIELDS` is the table the regex is compiled from, and the refusal reads the
same table left to right, so a refused line names the first field whose sub-pattern does not match. The
closed words are the record factory's `SHAPE_LINE_KINDS`, `SHAPE_INTENSITIES` and `SHAPE_STAGES`, so a line's
`kind` is a review's and never `act`, the act form's (TOOL-dWellOiledMachine-962 S4).

`--parse-line` prints the fields in line order as `key=value`, a group name for a key (`out_tokens`,
`role_sha`), an absent optional field omitted, exit 0; or `shape-run: refused · <field>`, exit 2.
`--parse-file` parses every non-empty line, prints one `shape-run: refused · <field> · line <k>` per
refused line and `shape-run: <n> parsed · <m> refused`, exit 0, or 2 where `<m>` is not 0.

THE CHECK. `check_shape_runs` reads every tracked file the factory's name grammar reads as a `shape-run`
record, through `build_records.read_record` under the kind's entry and `check_shape_run_fields`, its form's
rules. A review form's `Caused-by` names one tracked `<memory root>/builds/*/reviews/<stem>.md`, whose line
must parse to the same value for every field either side carries; an act form (`Kind` `act`, one non-review
act's row, TOOL-dWellOiledMachine-962) has no review line, so its form's rules are its whole grade. A malformed
record, a `Caused-by` naming no review or two, a review whose line is refused,
and a field whose two values differ are each one red line naming the record: exit 1. No record at all is
`shape-run: unarmed — 0 shape-run record(s), <reason>`, exit 0, announced and never a green, its reason
the `shape-run` row's `unarmed` key in the record-kind registry, read through
`record_kinds.read_record_kinds`, the reason's one home (TOOL-dTotalRecall-53 S37). Exit 2 where the
tracked population cannot be read.

`--fixture --plant <case>` runs the check over one `PLANTS` case in a scratch repository, prints its lines and
`shape-run: fixture <case> · exit <n>`, and exits with that code; `SKIP` on a host with no git
(TOOL-dTotalRecall-121 S7).

WHAT IT DOES NOT CHECK: that a review exit has a shape-run record (no writer calls the door yet), that the
review record is the one its harness wrote, or a prose-wrapped line, which the strict grammar refuses; that an
act form's `Act` names an act that ran, or what its `Shape-match`, `Variant`, `Effort` and `Efforts` say.
"""
from __future__ import annotations

import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
import build_records  # noqa: E402  the record factory: the kind's entry, its reader and its closed words
from design_lib import DesignRefusal, read_tracked_builds  # noqa: E402  the tracked population

SAY = "shape-run"
KIND = "shape-run"
LINE_HEAD = "review-shape"
UNARMED = f"{SAY}: unarmed — 0 shape-run record(s), "
_N = r"(?:\d+|-)"
#: The line's fields in line order: (the name the line spells, its sub-pattern, the optional run it belongs
#: to or None). A run's fields are present together or absent together.
SHAPE_FIELDS = (
    ("kind", "|".join(build_records.SHAPE_LINE_KINDS), None),
    ("round", r"\d+", None),
    ("intensity", "|".join(build_records.SHAPE_INTENSITIES), None),
    ("coverage", "with|only|skip", "coverage"),    # TOOL-dIndexedDesign-16 S8, the review harness's argument
    ("at", "|".join(build_records.SHAPE_STAGES), None),
    ("raw", _N, None), ("confirmed", _N, None), ("refuted", _N, None),
    ("merged", _N, "merged"),
    ("unverified", _N, None), ("blocker", _N, None), ("high", _N, None), ("medium", _N, None), ("low", _N, None),
    ("agents", r"\d+", None),
    ("out-tokens", r"\d+|unknown", None),
    ("trigger", r"\S+", "cost"), ("shape", r"\S+", "cost"), ("efforts", r"\S+", "cost"), ("role-sha", r"\S+", "cost"),
)


def derive_shape_pattern(fields=SHAPE_FIELDS):
    """The regex source of `fields`: `^review-shape`, each field ` <name>=(?P<group>…)`, each optional run
    wrapped in one `(?:…)?`, then `$`. A group is the name with `-` read as `_`."""
    out, run, held = [rf"^{LINE_HEAD}"], None, []
    for name, pattern, optional in list(fields) + [(None, None, None)]:
        if optional != run and held:
            out.append(f"(?:{''.join(held)})?")
            held = []
        run = optional
        if name is None:
            break
        part = f" {name}=(?P<{name.replace('-', '_')}>{pattern})"
        (held if optional else out).append(part)
    return "".join(out) + "$"


SHAPE_RE = re.compile(derive_shape_pattern())


def derive_record_field(name):
    """The record's field name of the line's `name`: its first letter upper-cased (`out-tokens` reads
    `Out-tokens`)."""
    return name[:1].upper() + name[1:]


def derive_refused_field(line):
    """The first field of `line`, left to right, that its sub-pattern does not match; `review-shape` where the
    line does not open with it, None where every field matches."""
    tokens = line.split(" ")
    if tokens[0] != LINE_HEAD:
        return LINE_HEAD
    i = 1
    runs = []
    for name, pattern, optional in SHAPE_FIELDS:
        if runs and runs[-1][0] == optional and optional is not None:
            runs[-1][1].append((name, pattern))
        else:
            runs.append((optional, [(name, pattern)]))
    for optional, fields in runs:
        if optional is not None and (i >= len(tokens) or tokens[i].partition("=")[0] != fields[0][0]):
            continue
        for name, pattern in fields:
            key, eq, value = tokens[i].partition("=") if i < len(tokens) else ("", "", "")
            if key != name or not eq or not re.fullmatch(pattern, value):
                return name
            i += 1
    if i < len(tokens):
        return tokens[i].partition("=")[0] or LINE_HEAD
    return None


def parse_shape_line(line):
    """`{group: value}` of one `review-shape` line in line order, an absent optional field omitted; or
    ValueError whose text is the first field that does not match. A trailing line ending is not part of
    the line."""
    line = line.rstrip("\r\n")
    m = SHAPE_RE.fullmatch(line)
    if not m:
        raise ValueError(derive_refused_field(line) or LINE_HEAD)
    return {g: m.group(g) for g in (name.replace("-", "_") for name, _p, _o in SHAPE_FIELDS)
            if m.group(g) is not None}


def read_shape_line(text):
    """The one column-0 `review-shape` line of a record's text, or ValueError naming none, or every such line
    with its line number where there are two or more."""
    hits = [(n, ln) for n, ln in enumerate(text.replace("\r\n", "\n").split("\n"), 1)
            if ln.startswith(LINE_HEAD + " ")]
    if not hits:
        raise ValueError(f"no column-0 {LINE_HEAD} line")
    if len(hits) > 1:
        raise ValueError(f"{len(hits)} {LINE_HEAD} lines, at lines {', '.join(str(n) for n, _l in hits)}")
    return hits[0][1]


def read_shape_record(rel, text):
    """One shape-run record read by the factory's `read_record` under the kind's entry, as `read_records`
    takes it: `path`, `build`, `n`, `malformed` and `fields`."""
    fields, bad, name = build_records.read_record(rel, text, KIND, check_fields=build_records.check_shape_run_fields)
    return {"path": rel, "build": name.group("build") if name else None, "n": name.group("n") if name else None,
            "malformed": bad, "fields": fields}


def read_unarmed_reason(root) -> str:
    """The `shape-run` row's `unarmed` key, read through `record_kinds.read_record_kinds` at `root`
    (TOOL-dTotalRecall-53 S37): the unarmed line's reason, spelled in the registry alone. A registry that is
    absent or refused, or a row carrying no key, is said as such."""
    import record_kinds  # noqa: E402  the registry's one reader
    try:
        rows = record_kinds.read_record_kinds(root) or []
    except record_kinds.RecordKindsError as exc:
        return f"the registry's reason does not read: {exc}"
    row = next((r for r in rows if r.get("name") == KIND), None)
    reason = (row or {}).get(record_kinds.UNARMED)
    if isinstance(reason, str) and reason.strip():
        return reason.strip()
    return f"the registry's {KIND} row carries no {record_kinds.UNARMED} reason"


def check_shape_runs(root):
    """S5: every tracked shape-run record graded by its form, and each review form against the line of the review
    record its `Caused-by` names.
    -> `(lines, exit)`: 0 green or unarmed, 1 a red, 2 an unreadable population."""
    root = pathlib.Path(root)
    conf = build_records.read_design_conf(root)
    memory_root = (conf.get("MEMORY_ROOT") or "memory").strip().strip("/")
    try:
        records = build_records.read_records(root, conf, KIND, read_shape_record)
        tracked = read_tracked_builds(root, memory_root)
    except DesignRefusal as exc:
        return [f"{SAY}: refused · {exc}"], 2
    if not records:
        return [UNARMED + read_unarmed_reason(root)], 0
    review = re.compile(re.escape(memory_root) + r"/builds/[^/]+/reviews/(?P<stem>[^/]+)\.md")
    by_stem = {}
    for rel in tracked:
        m = review.fullmatch(rel)
        if m:
            by_stem.setdefault(m.group("stem"), []).append(rel)
    reds = []
    for rec in records:
        rel, fields = rec["path"], rec["fields"]
        reds += [f"{rel} · {key} {why}" for key, why in rec["malformed"]]
        if fields.get("Kind") == "act":   # TOOL-dWellOiledMachine-962 S4: an act form has no review line to equal
            continue
        stem = fields.get("Caused-by", "").strip("`")
        hits = [p for p in by_stem.get(stem, []) if pathlib.Path(root, p).is_file()]
        if len(hits) != 1:
            reds.append(f"{rel} · Caused-by {stem or '(absent)'} names "
                        + (f"{len(hits)} tracked review records, {', '.join(hits)}" if hits
                           else f"no tracked {memory_root}/builds/*/reviews/{stem or '<stem>'}.md"))
            continue
        try:
            line = parse_shape_line(read_shape_line(pathlib.Path(root, hits[0]).read_bytes().decode("utf-8", "replace")))
        except ValueError as exc:
            reds.append(f"{rel} · its review {hits[0]} gives no parsed line: {exc}")
            continue
        for name, _p, _o in SHAPE_FIELDS:
            field, said = derive_record_field(name), line.get(name.replace("-", "_"))
            have = fields.get(field)
            if have != said:
                reds.append(f"{rel} · {field} · record {have if have is not None else 'absent'} · line "
                            f"{said if said is not None else 'absent'}")
    lines = [f"{SAY}: {len(records)} shape-run record(s) graded"] + [f"{SAY}: RED {r}" for r in reds]
    lines.append(f"{SAY}: {'red' if reds else 'green'}")
    return lines, 1 if reds else 0


# ---------------------------------------------------------------------------------- the fixture
#: one case per red branch of `check_shape_runs`, and `equal`, the green one (TOOL-dTotalRecall-121 S7); the act
#: form's door written and kept `exists`, its form graded, and the door's refusals (TOOL-dWellOiledMachine-962 S5)
PLANTS = ("equal", "malformed", "cause-none", "cause-two", "review-no-line", "review-refused-line", "field-differs",
          "field-absent", "act-equal", "act-shape-absent", "act-door-refused")
FIXTURE_UNIT = "TOOL-bFix-1"
FIXTURE_STEM = f"2026-01-01-review-{FIXTURE_UNIT}"
FIXTURE_LINE = (f"{LINE_HEAD} kind=diff-review round=1 intensity=full at=synth raw=3 confirmed=2 refuted=1 merged=0 "
                "unverified=0 blocker=0 high=1 medium=1 low=0 agents=5 out-tokens=100")
FIXTURE_ACT = "act-0a1b2c3d4e5f"
#: an act form's caller fields, every required one
FIXTURE_ACT_FIELDS = (("Workflow", "closing-review"), ("Shape", "3f2a9c01b4de"), ("Shape-match", "yes"),
                      ("Agents", "7"), ("Out-tokens", "48210"))
#: each act plant's door calls, the `--field`s of each: `act-equal` twice the same, `act-door-refused` with no
#: `Shape`, a `Rerun` outside its grammar and a review form's `Round`
ACT_DOOR_CALLS = {
    "act-equal": [FIXTURE_ACT_FIELDS] * 2,
    "act-door-refused": [tuple(f for f in FIXTURE_ACT_FIELDS if f[0] != "Shape"),
                         FIXTURE_ACT_FIELDS + (("Rerun", "two"),), FIXTURE_ACT_FIELDS + (("Round", "1"),)],
}


def write_act_door(root, fields):
    """`gov_record.py new shape-run --act FIXTURE_ACT` with `fields` run from `root`: the lines it printed."""
    flags = [x for k, v in fields for x in ("--field", f"{k}={v}")]
    p = subprocess.run([sys.executable, str(KIT / "gov_record.py"), "new", KIND, "--act", FIXTURE_ACT, "--build", "bFix",
                        "--unit", FIXTURE_UNIT, *flags], cwd=str(root), capture_output=True, text=True,
                       encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=600)
    return (p.stdout + p.stderr).strip().split("\n")


def build_fixture(root, plant):
    """`plant` in a scratch repository at `root`: two build folders and a review record holding FIXTURE_LINE, then
    the shape-run record `write_record` writes from that line's parsed fields and the plant's one edit, all
    staged; an act plant instead seeds the record registry and the spec defining FIXTURE_UNIT, then writes its
    act form by `write_record` or runs its `ACT_DOOR_CALLS`. The door's lines, empty where none ran."""
    root = pathlib.Path(root)
    subprocess.run(["git", "init", "-q", "--template=", str(root)], capture_output=True, check=True)
    (root / ".memory-tree.conf").write_bytes(b'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n')
    review = root / "memory/builds/bFix/reviews" / f"{FIXTURE_STEM}.md"
    other = root / "memory/builds/bOther/reviews" / (f"{FIXTURE_STEM}.md" if plant == "cause-two"
                                                     else "2026-01-01-review-TOOL-bOther-1.md")
    line = {"review-no-line": "", "review-refused-line": FIXTURE_LINE.replace(" round=", " rounds=")}.get(plant, FIXTURE_LINE)
    for path, held in ((review, line), (other, FIXTURE_LINE)):
        path.parent.mkdir(parents=True)
        path.write_bytes(f"# a review\n\n{held}\n".encode("utf-8"))
    if plant.startswith("act-"):
        import record_kinds  # noqa: E402  the registry the door reads its row from
        registry = root / record_kinds.derive_kit_rel() / record_kinds.REGISTRY
        registry.parent.mkdir(parents=True)
        registry.write_bytes((KIT / record_kinds.REGISTRY).read_bytes())
        (root / ".unattended.conf").write_bytes(b"")   # the door's authority reads the build lease through it
        spec = root / "memory/builds/bFix/spec" / f"2026-01-01-spec-{FIXTURE_UNIT}.md"
        spec.parent.mkdir(parents=True)
        spec.write_bytes(f"# {FIXTURE_UNIT} — the anchor unit\n\n**Status:** INPROGRESS · rev-1 · 2026-01-01 · node d · "
                         "Tier-2 · base 0123abcd\n".encode("utf-8"))
        if plant == "act-shape-absent":
            build_records.write_record(root, "bFix", FIXTURE_UNIT, KIND, FIXTURE_ACT,
                                       [("Kind", "act")] + [f for f in FIXTURE_ACT_FIELDS if f[0] != "Shape"]
                                       + [("Act", FIXTURE_ACT), ("Caused-by", FIXTURE_UNIT)])
        subprocess.run(["git", "-C", str(root), "add", "-A"], capture_output=True, check=True)
        return [ln for fields in ACT_DOOR_CALLS.get(plant, ()) for ln in write_act_door(root, fields)]
    parsed = parse_shape_line(FIXTURE_LINE)
    fields = [(derive_record_field(n), parsed[n.replace("-", "_")]) for n, _p, _o in SHAPE_FIELDS
              if n.replace("-", "_") in parsed] + [("Caused-by", FIXTURE_STEM)]
    rel = build_records.write_record(root, "bFix", FIXTURE_UNIT, KIND, FIXTURE_STEM, fields)
    old, new = {"malformed": ("- **Round:** 1\n", "- **Round:** 1\n" * 2),
                "cause-none": (f"- **Caused-by:** {FIXTURE_STEM}\n", f"- **Caused-by:** {FIXTURE_STEM}9\n"),
                "field-differs": ("- **Raw:** 3\n", "- **Raw:** 4\n"),
                "field-absent": ("- **Merged:** 0\n", "")}.get(plant, ("", ""))
    record = root / rel
    record.write_bytes(record.read_bytes().replace(old.encode("utf-8"), new.encode("utf-8"), 1 if old else 0))
    subprocess.run(["git", "-C", str(root), "add", "-A"], capture_output=True, check=True)
    return []


def run_fixture(plant):
    """`--fixture --plant <case>`: the door's lines where the plant ran it, `check_shape_runs` over the plant, its
    lines and the fixture line."""
    if plant not in PLANTS:
        return [f"{SAY}: refused · no plant {plant!r}: the plants are {', '.join(PLANTS)}"], 2
    if shutil.which("git") is None:
        return [f"{SAY}: SKIP — no git on this host, so the {plant} plant is UNEXERCISED here"], 0
    from deviation_join import remove_tree, set_fixture_env   # noqa: E402  the kit's fixture helpers
    top = tempfile.mkdtemp(prefix="sr-")
    try:
        with set_fixture_env():
            said = build_fixture(top, plant)
            lines, rc = check_shape_runs(top)
    finally:
        remove_tree(top)
    return said + lines + [f"{SAY}: fixture {plant} · exit {rc}"], rc


def main(argv):
    if len(argv) == 3 and argv[:2] == ["--fixture", "--plant"]:
        lines, rc = run_fixture(argv[2])
        print("\n".join(lines))
        return rc
    if len(argv) == 2 and argv[0] == "--parse-line":
        try:
            fields = parse_shape_line(argv[1])
        except ValueError as exc:
            print(f"{SAY}: refused · {exc}")
            return 2
        for key, value in fields.items():
            print(f"{key}={value}")
        return 0
    if len(argv) == 2 and argv[0] == "--parse-file":
        try:
            text = pathlib.Path(argv[1]).read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            print(f"{SAY}: refused · {argv[1]} did not read: {exc}")
            return 2
        parsed = refused = 0
        for n, ln in enumerate(text.replace("\r\n", "\n").split("\n"), 1):
            if not ln.strip():
                continue
            try:
                parse_shape_line(ln)
                parsed += 1
            except ValueError as exc:
                refused += 1
                print(f"{SAY}: refused · {exc} · line {n}")
        print(f"{SAY}: {parsed} parsed · {refused} refused")
        return 2 if refused else 0
    if argv == ["--check"]:
        p = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, encoding="utf-8")
        if p.returncode != 0:
            print(f"{SAY}: refused · the working directory is in no git repository")
            return 2
        lines, rc = check_shape_runs(p.stdout.strip())
        for ln in lines:
            print(ln)
        return rc
    print(__doc__.split("\n\n")[1], file=sys.stderr)
    return 2


if __name__ == "__main__":
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv[1:]))
