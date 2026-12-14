#!/usr/bin/env python3
"""decision_rubric.py — the decision log's rubric, two raters' agreement and the move (TOOL-dLinkedLibrary-1).

    python <prefix>/memory-tree/decision_rubric.py rows
    python <prefix>/memory-tree/decision_rubric.py agree <labels-a> <labels-b>
    python <prefix>/memory-tree/decision_rubric.py redraw
    python <prefix>/memory-tree/decision_rubric.py route <labels-a> <labels-b> [--rulings <file>]
    python <prefix>/memory-tree/decision_rubric.py --fixture [--plant <case>]

THE RUBRIC. `CLASSES` names the six classes and each one's home; `RUBRIC` the questions a rater answers per
row. A rater's labels file holds, in a fence, one line per row: `<id>\t<class>\t<home>`.

`rows` prints each live row of the decision log as `<id>\t<text>`, selected by the one row regex,
`row_grammar.derive_row_re`, over the log's unfenced lines: the population check 24's rotation reads.
`agree` prints `kappa <k> over <n> rows · pass` at `PASS_KAPPA` or above and exits 0, else `· revise` and
exits 1, then one line per split row; `derive_kappa` is Cohen's. `redraw` draws one `re-dispatch` row on
the build's rework budget through the loop kit's `budget.py draw`; on `exhausted` it prints `rework budget
spent` and the driver's `--exhausted` verb and exits 3.

THE MOVE. `route`, refused unless `agree` passes, settles each row under `decisions.major`: the raters'
agreed class, an agreed `major` row held for the owner's `ratified` mark under `author-owner-ratifies`, and
a `major` or split row held for the owner's ruling under `owner-only`; a split row is the owner's under
every value. A rulings file's line naming a row's id carries `ratified`, or `ruled <class> <home>`. Each
settled row of a class other than `major` whose home the raters both named (or the owner ruled) leaves the
log byte-identical into `archive/DECISIONS.<date>.md`, the rotation note at the log's head and one pointer
row under `UNIT`; the routing record under the build lists every row, its labels, its settled class or
`awaiting the owner`, its home and its fate.

WHAT IT DOES NOT CHECK: whether a home already holds a moved row's fact, which the raters answer; a
rater's reasoning; a row the labels do not name, which `route` refuses.
Exit: 0 green, 1 `revise` or a refused route (or a fixture case that failed), 2 a usage or read refusal,
3 the rework budget spent.
"""
from __future__ import annotations

import datetime
import pathlib
import re
import subprocess
import sys
import tempfile

KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
import research_returns  # noqa: E402  the conf read and the fixture's files, commits and git runs
import tree_lib  # noqa: E402  the fence reader and the kit's one policy read

SAY = "decision-rubric"
BUILD = "dLinkedLibrary"
UNIT = "TOOL-dLinkedLibrary-1"
PASS_KAPPA = 0.8
AWAIT = "awaiting the owner"
POLICY_KEY = "decisions.major"
POLICY_VALUES = ("author-rubric", "author-owner-ratifies", "owner-only")
CLASSES = {
    "major": "the log",
    "reuse": "a reuse entry beside its dossier",
    "owner-ruling": "the policy value it set, `policy:<key>`",
    "process-rule": "the method or protocol text that states it, a path",
    "waiver": "the gate's row registry, a path",
    "minor": "the build's own records, or a gotcha",
}
RUBRIC = (
    "Answer in this order and take the first question that holds.",
    "Is the row superseded, retired or refuted by a later row or record, so nothing in it still binds? "
    "Then `minor`, home the build record holding it.",
    "Does a gotcha's `decision:` field cite the row? Then `minor`, home that gotcha, which states its rule.",
    "Does it set one or more keys of the policy kit's `catalogue.toml`? Then `owner-ruling`, home `policy:<key>`.",
    "Does it raise, lower or exempt a gate's row, such as a size limit, a ceiling or a pin? Then `waiver`, "
    "home the registry recording that change under the row's id.",
    "Run `git grep -lw <id>` over `memory/guides/`, `memory/HYGIENE.md`, `memory/TEMPLATE-SPEC.md` and every "
    "`tools/*/README.md`. Does a file it lists state the row's rule where it cites the id? Then `process-rule`, "
    "home that path; a rule no such file cites by id goes on to the next question.",
    "Does a reuse entry, a `*.reuse.toml` file, already name the feature or convention it settles? Then "
    "`reuse`, home that entry's path; a convention no entry names goes on to the next question.",
    "Is its subject its own build: one of that build's units, a defect it fixed, a measurement, a finding, "
    "a lesson, or that build's own scope or sequencing? Then `minor`, home the build record holding it.",
    "Does it state a principle, convention or refusal later builds must honour? Then `major`, home `the log`.",
    "Otherwise `minor`, home the build record holding it.",
    "Name a home only where it already holds the row's fact; else leave the home `-`.",
)
RULING_RE = re.compile(r"\bruled (?P<cls>[a-z-]+)(?: (?P<home>\S+))?")


def read_log_lines(root, conf) -> list:
    """The decision log's lines, each with its own line ending, split on `\\n` alone."""
    raw = pathlib.Path(root, conf["MEMORY_ROOT"], "DECISIONS.md").read_bytes().decode("utf-8")
    return re.findall(r"[^\n]*\n|[^\n]+$", raw)


def read_log_rows(root, conf) -> list:
    """`(id, text, index)` of each live row of the decision log: `text` after the id, `index` its line's."""
    from row_grammar import derive_row_re   # noqa: E402  the one row regex, at the call
    rowre = derive_row_re(conf)
    lines = read_log_lines(root, conf)
    out = []
    for n, line in tree_lib.unfenced_lines("".join(lines).replace("\r\n", "\n")):
        mo = rowre.match(line) if line is not None else None
        if mo:
            out.append((mo.group(1), line[mo.end():].lstrip("*`").strip(), n - 1))
    return out


def run_rows(root) -> tuple:
    """`rows`: `(lines, exit)`."""
    try:
        return [f"{rid}\t{text}" for rid, text, _i in read_log_rows(root, research_returns.read_conf(root))], 0
    except (OSError, UnicodeDecodeError) as exc:
        return [f"{SAY}: refused · {exc}"], 2


def read_label_rows(path) -> dict:
    """`{id: (class, home)}` of a labels file's fenced lines; ValueError on a line of another shape, an unknown
    class or an id given twice."""
    text = pathlib.Path(path).read_text(encoding="utf-8").replace("\r\n", "\n")
    out, fence = {}, False
    for line in text.split("\n"):
        if line.startswith("```"):
            fence = not fence
            continue
        if not fence or not line.strip():
            continue
        cells = line.split("\t")
        if len(cells) != 3 or cells[1] not in CLASSES:
            raise ValueError(f"{path}: {line!r} is no `<id>\\t<class>\\t<home>` line of a known class")
        if cells[0] in out:
            raise ValueError(f"{path}: {cells[0]} is labelled twice")
        out[cells[0]] = (cells[1], cells[2].strip())
    return out


def derive_kappa(rows_a, rows_b) -> float:
    """Cohen's kappa over two raters' `{id: class}`; ValueError where the id sets differ or are empty."""
    if not rows_a or set(rows_a) != set(rows_b):
        raise ValueError("the two label sets cover different rows, or none")
    n = len(rows_a)
    p_o = sum(rows_a[i] == rows_b[i] for i in rows_a) / n
    p_e = sum((list(rows_a.values()).count(c) / n) * (list(rows_b.values()).count(c) / n) for c in CLASSES)
    return 1.0 if p_e == 1 else (p_o - p_e) / (1 - p_e)


def run_agree(path_a, path_b) -> tuple:
    """`agree`: `(lines, exit)`, the kappa line then one line per split row."""
    try:
        a, b = read_label_rows(path_a), read_label_rows(path_b)
        k = derive_kappa({i: c for i, (c, _h) in a.items()}, {i: c for i, (c, _h) in b.items()})
    except (ValueError, OSError) as exc:
        return [f"{SAY}: refused · {exc}"], 2
    verdict = "pass" if k >= PASS_KAPPA else "revise"
    split = [f"split {i} · a {a[i][0]} · b {b[i][0]}" for i in a if a[i][0] != b[i][0]]
    return [f"kappa {k:.3f} over {len(a)} rows · {verdict}", *split], 0 if verdict == "pass" else 1


def resolve_budget_tool() -> pathlib.Path:
    """The loop kit's `budget.py`, found beside this kit; LookupError where none resolves."""
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    return resolve_kit_dir("loop", "budget.py", KIT) / "budget.py"


def run_redraw(root, tool=None) -> tuple:
    """S6 `redraw`: one `re-dispatch` draw for `UNIT`; exit 3 and the driver's verb once the budget is spent."""
    try:
        tool = tool or resolve_budget_tool()
    except LookupError as exc:
        return [f"{SAY}: refused · {exc}"], 2
    p = subprocess.run([sys.executable, str(tool), "draw", "--build", BUILD, "--cause", "re-dispatch", "--item", UNIT],
                       cwd=str(root), capture_output=True, text=True, encoding="utf-8", errors="replace",
                       stdin=subprocess.DEVNULL)
    said = (p.stdout + p.stderr).strip().splitlines()
    if p.returncode == 3:
        return said + [f"{SAY}: rework budget spent — no row moves; run: unattended.sh --exhausted {BUILD}"], 3
    return said, p.returncode


def read_major_policy(root) -> str:
    """S7: `decisions.major` at `root`'s landed revision; its default, said on stderr, where no policy kit
    resolves. A refusal or a value outside the key's set is ValueError."""
    try:
        value = tree_lib.read_policy_value("decisions.major", root)
    except LookupError as exc:
        print(f"{SAY}: {POLICY_KEY}: no policy kit resolves, so its catalogue default {POLICY_VALUES[0]} holds: "
              f"{exc}", file=sys.stderr)
        return POLICY_VALUES[0]
    if value not in POLICY_VALUES:
        raise ValueError(f"{POLICY_KEY} reads {value!r}, outside {' | '.join(POLICY_VALUES)}")
    return value


def read_rulings(path, ids) -> dict:
    """`{id: ("ratified", None) | (class, home)}` from each line of the rulings file naming a row id."""
    out = {}
    if not path:
        return out
    for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        for rid in ids:
            if not re.search(r"(?<![\w-])" + re.escape(rid) + r"(?![\w-])", line):
                continue
            mo = RULING_RE.search(line)
            if mo and mo["cls"] in CLASSES:
                out[rid] = (mo["cls"], mo["home"])
            elif re.search(r"\bratified\b", line):
                out[rid] = ("ratified", None)
    return out


def derive_settled(a, b, ruling, value) -> tuple:
    """`(class or AWAIT, home or None)` of one row: labels `a` and `b`, the owner's `ruling`, the policy."""
    if ruling and ruling[0] != "ratified":
        return ruling
    if a[0] != b[0]:
        return AWAIT, None
    home = a[1] if a[1] == b[1] and a[1] not in ("", "-") else None
    if a[0] == "major" and value != "author-rubric" and not ruling:
        return AWAIT, None
    return a[0], home


def derive_settled_rows(rows_a, rows_b, split_major=True) -> dict:
    """`{id: (settled, major)}` over two raters' `{id: (class, home)}`, each row settled by `derive_settled` with
    no ruling under `author-rubric`: the class both gave, `major` only where both said major, or `split` where
    they differ, read major only under `split_major` (TOOL-dLinkedLibrary-52 S3, the one settler)."""
    out = {}
    for i, a in rows_a.items():
        cls, _home = derive_settled(a, rows_b[i], None, POLICY_VALUES[0])
        out[i] = ("split", split_major) if cls == AWAIT else (cls, cls == "major")
    return out


def render_routing_record(date, rows, labels_a, labels_b, settled, moved, archive) -> str:
    """The routing record: its head, then one table row per log row and its fate."""
    lines = ["**Serves:** log " + UNIT,
             "**Caused-by:** " + UNIT, "",
             f"# {UNIT} — the decision log's routing, {date}", "",
             f"{len(rows)} rows routed (DERIVED), {len(moved)} moved byte-identical to `{archive}`.", "",
             "| # | Row | Rater A | Rater B | Settled | Home | Fate |", "|---|---|---|---|---|---|---|"]
    # ponytail: the ordinal leads because a pipe-table row's first cell DEFINES its id (id_grammar's anchors),
    # and this record cites rows other builds own
    for n, (rid, _text, _i) in enumerate(rows, 1):
        cls, home = settled[rid]
        fate = "moved" if rid in moved else "stays"
        lines.append(f"| {n} | {rid} | {' '.join(labels_a[rid])} | {' '.join(labels_b[rid])} | {cls} | {home or '—'} | {fate} |")
    return "\n".join(lines) + "\n"


def render_pointer_row(n, archive, record) -> str:
    """The pointer row the log gains, ending in its `decides=` segment."""
    return (f"- **{UNIT}** — the log keeps major decisions only: {n} rows (DERIVED) rotated to {archive}, homed per "
            f"TOOL-dHomedResolver-4; each row's home in builds/{BUILD}/build/{record} · "
            f"decides=record-kind.decision")


def write_rotation(root, conf, rows, moved, date, record) -> str:
    """The moved rows cut from the log into its archive byte-identical, the rotation note at the log's head and
    the pointer row after the last row of its family; -> the archive's path under the memory root."""
    m = pathlib.Path(root, conf["MEMORY_ROOT"])
    archive = f"archive/DECISIONS.{date}.md"
    if m.joinpath(archive).exists():
        raise ValueError(f"{archive} exists; rotate on another day")
    log = m / "DECISIONS.md"
    lines = read_log_lines(root, conf)
    eol = "\r\n" if any(ln.endswith("\r\n") for ln in lines) else "\n"
    cut = {i for rid, _text, i in rows if rid in moved}
    rows_out = [lines[i] if lines[i].endswith("\n") else lines[i] + eol for i in sorted(cut)]
    head = (f"# decisions — archive {date}{eol}{eol}> Rotated from `DECISIONS.md` by {UNIT}'s routing; each row's "
            f"home in `builds/{BUILD}/build/{record}`.{eol}{eol}")
    m.joinpath("archive").mkdir(parents=True, exist_ok=True)
    m.joinpath(archive).write_bytes((head + "".join(rows_out)).encode("utf-8"))
    kept = [ln for i, ln in enumerate(lines) if i not in cut]
    if kept and not kept[-1].endswith("\n"):
        kept[-1] += eol
    family = UNIT.split("-", 1)[0] + "-"
    stay = {i for rid, _text, i in rows if i not in cut and rid.startswith(family)}
    last = max((n for n, i in enumerate(i for i in range(len(lines)) if i not in cut) if i in stay),
               default=len(kept) - 1)
    kept.insert(last + 1, render_pointer_row(len(rows_out), archive, record) + eol)
    note = (f"> **Rotated {date}** — {len(rows_out)} rows (DERIVED) moved byte-identical to [`{archive}`]({archive}) by "
            f"{UNIT}'s routing; each row's home in `builds/{BUILD}/build/{record}`. Nothing deleted.{eol}>{eol}")
    at = 2 if len(kept) > 1 and not kept[1].strip() else 1
    kept.insert(at, note)
    log.write_bytes("".join(kept).encode("utf-8"))
    return archive


def run_route(root, path_a, path_b, rulings=None, date=None) -> tuple:
    """S8 `route`: `(lines, exit)`, the routing record written, and each movable row rotated."""
    lines, rc = run_agree(path_a, path_b)
    if rc:
        return lines + [f"{SAY}: route refused · agree does not pass, so no row moves"], rc
    try:
        conf = research_returns.read_conf(root)
        rows = read_log_rows(root, conf)
        a, b = read_label_rows(path_a), read_label_rows(path_b)
        if {r[0] for r in rows} != set(a):
            raise ValueError("the labels do not cover the log's live rows; run `rows` and label again")
        value = read_major_policy(root)
        ruled = read_rulings(rulings, set(a))
    except (ValueError, OSError) as exc:
        return lines + [f"{SAY}: refused · {exc}"], 2
    settled = {rid: derive_settled(a[rid], b[rid], ruled.get(rid), value) for rid, _text, _i in rows}
    moved = {rid for rid, (cls, home) in settled.items() if cls not in ("major", AWAIT) and home}
    date = date or datetime.date.today().isoformat()
    record = f"{date}-build-{UNIT}-decision-routing.md"
    try:
        archive = write_rotation(root, conf, rows, moved, date, record) if moved else "no archive"
    except ValueError as exc:
        return lines + [f"{SAY}: refused · {exc}"], 2
    path = pathlib.Path(root, conf["MEMORY_ROOT"], "builds", BUILD, "build", record)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(render_routing_record(date, rows, a, b, settled, moved, archive).encode("utf-8"))
    held = sum(1 for cls, _h in settled.values() if cls == AWAIT)
    return lines + [f"{SAY}: routed {len(rows)} rows · {len(moved)} moved · {held} {AWAIT} · "
                    f"{path.relative_to(root).as_posix()}"], 0


# ------------------------------------------------------------------------------------------ the fixture
PLANTS = ("kappa", "kappa-perfect", "revise", "exhausted", "route", "ratifies", "owner-only")
POLICY_PLANTS = {"route": None, "ratifies": "author-owner-ratifies", "owner-only": "owner-only"}
FX_ROWS = tuple(f"TOOL-tFix-{n}" for n in range(1, 11))
# the route plant's two raters (AC8, §8 F7): six major, two waiver with one home, one minor with two homes,
# and one split, minor from a and waiver from b: kappa (0.9 - 0.44) / (1 - 0.44) = 0.821, so `agree` passes
FX_WAIVER = ("waiver", "memory/project/w.txt")
FX_LABELS = {"a": [("major", "the-log")] * 6 + [FX_WAIVER] * 2 + [("minor", "gotchas/a.md"), ("minor", "-")],
             "b": [("major", "the-log")] * 6 + [FX_WAIVER] * 2 + [("minor", "gotchas/b.md"), FX_WAIVER]}
# AC5's four rows, `major minor minor waiver` against `major minor waiver waiver`: kappa 0.636, revise
FX_REVISE = {"a": [("major", "-"), ("minor", "-"), ("minor", "-"), ("waiver", "-")],
             "b": [("major", "-"), ("minor", "-"), ("waiver", "-"), ("waiver", "-")]}
BUDGET_STUB = '''import pathlib, sys
pathlib.Path("draws.txt").open("a", encoding="utf-8").write(" ".join(sys.argv[1:]) + "\\n")
if pathlib.Path("spent").exists():
    print("loop: budget · exhausted · dLinkedLibrary · 4/4 · flow.on-exhausted")
    sys.exit(3)
print("loop: budget · drawn · draw · re-dispatch · TOOL-dLinkedLibrary-1 · 1/4")
'''


def render_labels(classes) -> str:
    """A labels record: a head and one fenced `<id>\t<class>\t<home>` line per row."""
    body = "".join(f"{rid}\t{c}\t{h}\n" for rid, (c, h) in zip(FX_ROWS, classes))
    return f"# labels\n\n```\n{body}```\n"


def render_fixture_log(eol="\n") -> str:
    """The planted log: a head, one rotation note, ten rows under TOOL and a fenced row-shaped line."""
    rows = "".join(f"- **{rid}** — fixture decision {n} · with `code`{eol}" for n, rid in enumerate(FX_ROWS, 1))
    return (f"# decisions — index{eol}{eol}> **Rotated 2026-08-10** — 1 row moved.{eol}>{eol}> One line per "
            f"decision.{eol}{eol}## TOOL{eol}{eol}{rows}{eol}```{eol}- TOOL-tFix-99 — fenced, no row{eol}```{eol}")


def check_kappa_plant(top, plant) -> tuple:
    """AC5: four rows labelled `major minor minor waiver` and `major minor waiver waiver` read kappa 0.636 and
    revise, naming the third row; two equal sets read kappa 1.000 and pass."""
    a = FX_REVISE["a"]
    b = a if plant == "kappa-perfect" else FX_REVISE["b"]
    research_returns.write_files(top, {"a.md": render_labels(a), "b.md": render_labels(b)})
    lines, rc = run_agree(top / "a.md", top / "b.md")
    if plant == "kappa-perfect":
        return lines, rc == 0 and lines == ["kappa 1.000 over 4 rows · pass"]
    return lines, rc == 1 and lines == ["kappa 0.636 over 4 rows · revise", "split TOOL-tFix-3 · a minor · b waiver"]


def check_redraw_plant(top, plant) -> tuple:
    """AC6: a redraw with draws left records one `re-dispatch` draw for `UNIT`; spent, it prints the spent line
    naming `--exhausted dLinkedLibrary`, exits 3, and `route` over the revised labels still refuses."""
    research_returns.write_files(top, {"budget.py": BUDGET_STUB, "a.md": render_labels(FX_REVISE["a"]),
                                       "b.md": render_labels(FX_REVISE["b"])})
    if plant == "exhausted":
        research_returns.write_files(top, {"spent": ""})
    lines, rc = run_redraw(top, top / "budget.py")
    draws = top.joinpath("draws.txt").read_text(encoding="utf-8").splitlines()
    ok = draws == [f"draw --build {BUILD} --cause re-dispatch --item {UNIT}"]
    if plant == "revise":
        return lines, ok and rc == 0
    more, route_rc = run_route(top, top / "a.md", top / "b.md")
    ok &= (rc == 3 and "rework budget spent" in lines[-1] and f"--exhausted {BUILD}" in lines[-1]
           and route_rc == 1 and "route refused" in more[-1])
    return lines + more, ok


def check_route_plant(root, plant) -> tuple:
    """AC7, AC8: under the route plant `agree` passes at 0.821, the two waiver rows leave byte-identical, eight
    rows stay, the split one `awaiting the owner`, and the pointer row lands inside 300 characters with its
    `decides=` target; under ratifies and owner-only an agreed major row waits for the owner's mark, then
    settles."""
    from row_grammar import DECIDES_SEGMENT_RE   # noqa: E402
    log = root / "memory/DECISIONS.md"
    before = log.read_bytes()
    lab_a, lab_b = FX_LABELS["a"], FX_LABELS["b"]
    if plant != "route":   # every row agreed, so `agree` passes and only the major rows are in question
        lab_a = lab_b = [("major", "the-log")] * 2 + [("minor", "-")] * (len(FX_ROWS) - 2)
    research_returns.write_files(root, {"a.md": render_labels(lab_a), "b.md": render_labels(lab_b)})
    lines, rc = run_route(root, root / "a.md", root / "b.md", date="2026-12-05")
    rec = root / f"memory/builds/{BUILD}/build/2026-12-05-build-{UNIT}-decision-routing.md"
    table = [ln for ln in rec.read_text(encoding="utf-8").splitlines() if re.match(r"\| \d+ \| TOOL-", ln)]   # an ordinal leads each row
    if plant != "route":
        held = [ln for ln in table if f"| {AWAIT} |" in ln]
        ok = rc == 0 and len(held) == 2 and log.read_bytes() == before
        research_returns.write_files(root, {"rulings.md": f"| TOOL-tFix-1 | ratified |\n| TOOL-tFix-2 | ratified |\n"})
        more, rc2 = run_route(root, root / "a.md", root / "b.md", root / "rulings.md", date="2026-12-05")
        table2 = [ln for ln in rec.read_text(encoding="utf-8").splitlines() if re.match(r"\| \d+ \| TOOL-", ln)]   # an ordinal leads each row
        ok &= rc2 == 0 and sum("| major |" in ln for ln in table2) == 2 and AWAIT not in "".join(table2)
        return lines + table + more + table2, ok
    archive = (root / "memory/archive/DECISIONS.2026-12-05.md").read_bytes()
    moved = [ln for ln in before.splitlines(keepends=True) if b"**TOOL-tFix-7**" in ln or b"**TOOL-tFix-8**" in ln]
    after = log.read_bytes().decode("utf-8")
    pointer = [ln for ln in after.splitlines() if ln.startswith(f"- **{UNIT}**")]
    seg = DECIDES_SEGMENT_RE.search(pointer[0]) if pointer else None
    kept = [rid for rid in FX_ROWS if f"**{rid}**" in after]
    ok = (rc == 0 and lines[0] == "kappa 0.821 over 10 rows · pass" and len(table) == 10
          and archive.endswith(b"".join(moved)) and len(moved) == 2
          and kept == [r for r in FX_ROWS if r not in ("TOOL-tFix-7", "TOOL-tFix-8")] and len(pointer) == 1
          and len(pointer[0]) <= 300 and seg is not None and seg["targets"] == "record-kind.decision"
          and "> **Rotated 2026-12-05**" in after.split("## TOOL")[0] and "TOOL-tFix-99" in after
          and sum("| moved |" in ln for ln in table) == 2 and f"| {AWAIT} |" in table[9]
          and table[8].endswith("| minor | — | stays |") and all("| major |" in ln for ln in table[:6]))
    return lines + table + [f"pointer · {len(pointer[0]) if pointer else 0} chars"], ok


def run_fixture(plant) -> tuple:
    """`--fixture [--plant <case>]`: the case's tree under the system temp directory, its case run, then one
    `PASS` or `FAIL` line. -> `(lines, exit)`."""
    if plant is not None and plant not in PLANTS:
        return [f"{SAY}: refused · no plant {plant!r}: the plants are {', '.join(PLANTS)}"], 2
    label = plant or "none"
    from deviation_join import remove_tree, set_fixture_env   # noqa: E402  the kit's fixture helpers
    top = pathlib.Path(tempfile.mkdtemp(prefix="dr-"))
    try:
        with set_fixture_env():
            if plant in ("kappa", "kappa-perfect"):
                lines, ok = check_kappa_plant(top, plant)
            elif plant in ("revise", "exhausted"):
                lines, ok = check_redraw_plant(top, plant)
            else:
                root = top / "repo"
                policy = POLICY_PLANTS.get(plant)
                research_returns.write_files(root, {
                    ".memory-tree.conf": 'MEMORY_ROOT=memory\nDISCIPLINES="tooling"\nFAMILIES="tooling:TOOL"\n',
                    "memory/DECISIONS.md": render_fixture_log("\r\n" if plant == "route" else "\n"),
                    ".governance/policy.toml": f'[decisions]\nmajor = "{policy}"\n' if policy else "# no key set\n"})
                if plant is None:
                    lines, rc = run_rows(root)
                    ok = rc == 0 and [ln.split("\t")[0] for ln in lines] == list(FX_ROWS)
                else:
                    for args in (("init", "-q", "--template="), ("symbolic-ref", "HEAD", "refs/heads/main")):
                        research_returns.run_git(root, *args)
                    research_returns.write_commit(root, "decision-rubric fixture")
                    lines, ok = check_route_plant(root, plant)
    except (ValueError, OSError) as exc:
        return [f"{SAY}: fixture {label} could not be built: {exc}"], 2
    finally:
        remove_tree(top)
    return lines + [f"{SAY}: fixture {label} · {'PASS' if ok else 'FAIL'}"], 0 if ok else 1


def main(argv) -> int:
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    root = pathlib.Path(research_returns.run_git(".", "rev-parse", "--show-toplevel").stdout.strip() or ".")
    if argv == ["rows"]:
        lines, rc = run_rows(root)
    elif len(argv) == 3 and argv[0] == "agree":
        lines, rc = run_agree(argv[1], argv[2])
    elif argv == ["redraw"]:
        lines, rc = run_redraw(root)
    elif argv[:1] == ["route"] and len(argv) in (3, 5) and argv[3:4] in ([], ["--rulings"]):
        lines, rc = run_route(root, argv[1], argv[2], argv[4] if len(argv) == 5 else None)
    elif argv == ["--fixture"]:
        lines, rc = run_fixture(None)
    elif len(argv) == 3 and argv[:2] == ["--fixture", "--plant"]:
        lines, rc = run_fixture(argv[2])
    else:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    for line in lines:
        print(line)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
