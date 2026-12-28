#!/usr/bin/env python3
"""Replay benchmark: score a review report for RECALL against a past round's confirmed findings.

Stdlib only. Every population arrives as an argument; nothing here names a path outside this kit.

    python3 review_replay.py --known <record> --candidate <report> [--window N]
    python3 review_replay.py --known-set <src> --candidate <src> [--matched <src>]
    python3 review_replay.py --corpus <dir> [<dir> ...] [--repo <clone>]
    python3 review_replay.py --facts <path|->
    python3 review_replay.py --selftest

THE KNOWN SET is a past diff-review record's confirmed findings, in one of TWO units, and the
`replay: known` line prints which. A record carrying the appendix the harness now writes
(`## Appendix — every finding`) is read from that appendix, one known entry per RAW confirmed
finding: the appendix has a row per raw finding, so a defect two lenses confirmed counts twice. Any
other record is read from its legacy item table, one entry per ADJUDICATED ITEM, because a legacy
record lists items naming the raw ids they merged and the raw locations never reached it. Recall
from the two eras is therefore in different units. Either way the record's own stated confirmed
count must be REPRODUCED from what was extracted, or the record is refused — a parser that returns
some of a population must not read as success.

THE CANDIDATE is the appendix of a report written by the harness. Columns are found by header
name, only `confirmed` rows count, and their number must equal the report's stated confirmed count.
A confirmed row whose ref names no file and line is UNSCORABLE and counted; when confirmed rows
exist and none is scorable, the report is refused rather than scored as a recall of zero.
A table row ends at a newline only, never at another character `str.splitlines` breaks on.

THE SCORE matches a known item when any candidate is in the same file within `--window` lines
(default 10). Two paths name one file when equal, or when one ends with `/` plus the other — that
admits the basename-only refs older records carry, at a known ceiling: two files sharing a
basename can match. Upgrade, if a scored run ever shows the collision: require the longer path on
both sides.

When the known set came from an appendix, a `per-lens known:` line follows the candidate-side
`per-lens:` line, giving each known-side lens its confirmed count and how many a candidate matched.

SPEC MODE. A known record whose first non-blank line is the `Serves: spec-audit` binding is read
from its appendix ONLY: with none it is refused `no-appendix`, never scored as zero, and there is no
legacy fallback, because no spec-audit record carries the legacy table's raw-id column. A spec ref is
`<file>:<where>`, split at the first `:` after the path (a drive prefix handled as above). Its KEY
is the first lower-case `[tag]` anywhere in `<where>`, as a design-record audit addresses a finding;
failing one, the SECTION, keyed by its `section.<seg>` tag: the first `[section.<seg>]`, `§<n>` or
`section <n>`, case ignored, else the first `S<n>`, `AC<n>` or `F<n>`, read as the Scope, Acceptance
criteria or Open questions section. A number names another section on another tier, so it maps through
the subject spec's own headings at the blob the known record pins, one `git cat-file` per subject, and
through the Tier-2 canon only where that blob is unreadable or no pin names the file, which the
candidate line then says (TOOL-dIndexedDesign-9 S7). An address naming none is UNSCORABLE. A match is the same file and the same key, by equality: the window is forced to
0, `--window` is ignored, and the candidate line prints `address section`. The known line names the kind and the
subject pins — every `<path>@<hex>` after the binding line and before the first `## ` heading — or
`subjects none-stated`; no range is read or required. A candidate opening with the OTHER kind's
binding is refused `kind-mismatch`, naming both; an unbound one is read in the known record's mode.
Spec records are not listed by `--corpus`.

KNOWN-SET MODE (TOOL-dFairHearing-1). `--known-set` names a known-set file in place of a past record:
one `| tag | address | grade | escaped |` row per known defect, its counts held to its `**Population:**`
line by `parse_known_set`. Every confirmed candidate row `extract_tag_ref` keys at a row's record and
tag prints as an `address-match` line, for the adjudicator to confirm or refuse. With `--matched`, an
adjudicated `| candidate | tag |` list under an `**Adjudicator:**` line, each pair is held to a
confirmed candidate whose ref cites the row's `[tag]` somewhere, a pair failing it exits 2 by name,
each tag counts once, and `reviewed k/n`, `escaped k/n` and `high k/n` print from those pairs alone.

WHAT THE SCORE DOES NOT MEAN. Recall is against what ONE past review proved real, not against every
defect in the range. A candidate-only finding may be a real defect the past review missed, so it is
listed and never counted as a false positive: there is no precision figure here. The tool decides
nothing — a scored run exits 0 at any recall.

THE FACTS (DEPL-dShippedRelease-116). `--facts` scores nothing: it prints what a report states as one line of
JSON, for a kit that imports no sibling and so reads this process. `table` is what its appendix is, `ok`,
`no-appendix` or `malformed`; `rows` holds EVERY row by its column names, a refuted one too, and is empty
beside the other two; `why` says what is wrong, empty beside `ok`. A null cell is the appendix's `-`.
So a row it cannot place is never left out: one of too few or too many cells, and one below a line that ended the
table, each make the whole table `malformed` (DEPL-dShippedRelease-137). So does a table with no separator line under
its head: the line there is no row, and a finding in its place would be left out (DEPL-dShippedRelease-143).
`range` is the range its opening states, by `read_report_range` (DEPL-dShippedRelease-109): `[base, head]` in
lower case and as long as the report spells them, `none`, `ambiguous` where it states two, a short spelling of one
range beside its whole one being no second (DEPL-dShippedRelease-132), or `symbolic` where it states none and
one end of what it does state is a name such as `HEAD` (DEPL-dShippedRelease-112).
`kind` is what its first line binds it as, by `read_record_kind`: `diff-review`, `spec-audit`, or null.
`shape` is how many findings its `review-shape … at=synth …` line says are confirmed, by `read_shape_confirmed`
(DEPL-dShippedRelease-117): an integer, `-` where that line has no count, or null where there is no such line. The
report is a path, or `-` for its bytes on stdin, read as UTF-8 either way, and the line is ASCII, so no
console code page touches either end. It exits 0 on any report it could read, since each state is an answer.
It holds no count against the one the report states: that is the replay's refusal, in `parse_appendix_rows`, and
of `shape` beside `rows` the caller's.
Nor does it know which range the report should state: that is the caller's.

THE SCORING CORE lives in `replay_scorer.py`, the replay scorer factory, as its `review-replay`
instance; this file is that instance's adapter: the CLI, the printer, the corpus listing and the
arms below, which run first under `--selftest`, then the factory's own runner. Both must reach their
declared totals.

Exit: 0 scored run, listed corpus or printed facts · 1 red self-test · 2 any refusal or argument error.
"""

import argparse
import contextlib
import io
import json
import pathlib
import re
import subprocess
import sys
import types

sys.dont_write_bytecode = True   # `--facts` runs in a tree about to land, which a cache folder would leave unclean
import replay_scorer  # noqa: E402
from replay_scorer import (  # noqa: E402 -- the review-replay instance's scoring core, which lives in the factory
    SERVES_PREFIX, SPEC_SERVES_PREFIX, check_same_file, extract_line_ref, extract_range, extract_section_ref,
    extract_stated_count, extract_subject_pins, extract_tag_ref, measure_recall, measure_replay, parse_appendix_rows,
    parse_candidates, parse_record_findings, read_appendix_table, read_record_kind, read_report_range,
    read_shape_confirmed)

ROUND_LINE = re.compile(r"\bRound:\W{0,4}(\d+)")
ROUND_FILE = re.compile(r"round(\d+)\.md$", re.IGNORECASE)
#: The arm count `--selftest` must reach. An arm stranded past an early exit is the one defect a
#: per-arm verdict cannot see, so the runner compares what ran against this.
#: Raised by one by TOOL-dIndexedDesign-9 S7: section-ordinals. JOINED at dShippedRelease's merge of main, 34 and 1.
#: Raised by one by DEPL-dShippedRelease-132: facts-range-fold.
#: Raised by two by DEPL-dShippedRelease-137: facts-row-unplaced and replay-row-unplaced.
#: Raised by one by DEPL-dShippedRelease-143: separator-absent.
ARMS_DECLARED = 39


def print_score(known_path, known, candidate_path, candidates, window, score, mode="diff-review", canon=()):
    if mode == "spec-audit":
        pins = ", ".join(f"{p}@{h}" for p, h in known["subjects"]) or "none-stated"
        where, reach = f"kind spec-audit · unit {known['unit']} · subjects {pins}", "address section"
        if canon:
            reach += f" · {len(canon)} section number(s) read by the Tier-2 canon, no subject blob read: {', '.join(canon)}"
    else:
        base, head = known["range"]
        where, reach = f"unit {known['unit']} · range {base}..{head}", f"window {window}"

    def render_place(it):
        """An item's place, spelled as an address: a spec item's section tag in brackets."""
        return f"{it['path']}:[{it['line']}]" if str(it["line"]).startswith("section.") else f"{it['path']}:{it['line']}"

    print(f"replay: known {known_path} · {where} · items {len(known['items'])} · "
          f"scorable {score['scorable']} · unscorable {len(score['unscorable'])}")
    print(f"replay: candidate {candidate_path} · confirmed {len(candidates)} · "
          f"unscorable {sum(1 for c in candidates if not c['path'])} · {reach}")
    for it, c in score["matched"]:
        print(f"MATCHED         {render_place(it)}  <-  {c['ref']}  [{c['lens']}]")
    for it in score["missed"]:
        print(f"MISSED          {render_place(it)}  {it['id']}")
    for it in score["unscorable"]:
        print(f"UNSCORABLE      {it['id']}")
    for c in score["candidate_only"]:
        print(f"CANDIDATE-ONLY  {c['ref']}  [{c['lens']}]")
    print("per-lens: " + " · ".join(f"{lens} confirmed {t[0]} matched {t[1]}" for lens, t in sorted(score["lenses"].items())))
    if known["unit"] == "raw-finding":
        known_lenses = {}
        for it in known["items"]:
            known_lenses.setdefault(it["lens"], [0, 0])[0] += 1
        for it, _ in score["matched"]:
            known_lenses[it["lens"]][1] += 1
        print("per-lens known: " + " · ".join(f"{lens} confirmed {t[0]} matched {t[1]}" for lens, t in sorted(known_lenses.items())))
    k, m = len(score["matched"]), score["scorable"]
    print(f"replay: recall {k}/{m} = {k / m:.2f}")


def print_known_set_score(known_src, cand_src, matched_src, repo):
    """Known-set mode: the address matches, then with a matched list the three counts; 2 on any refusal."""
    try:
        known = replay_scorer.parse_known_set(replay_scorer.read_raw_output(known_src, repo))
        replay_scorer.check_case_evidence("review-replay", known["rows"])
        who, pairs = replay_scorer.read_matched_list(replay_scorer.read_raw_output(matched_src, repo)) if matched_src else (None, None)
        score = replay_scorer.measure_known_set(known, replay_scorer.read_raw_output(cand_src, repo), pairs)
    except replay_scorer.Refusal as exc:
        print(f"replay: REFUSED — {exc}", file=sys.stderr)
        return 2
    print(f"replay: known-set {known_src} · rows {len(known['rows'])} · reviewed {known['reviewed']} · "
          f"escaped {known['escaped']} · high {known['high']}")
    print(f"replay: candidate {cand_src} · address matches {len(score['address'])}")
    for row, c in score["address"]:
        print(f"address-match   {row['tag']} {row['path']}:{row['line']}  <-  {c['id']} {c['ref']}")
    if pairs is None:
        return 0
    print(f"replay: matched {matched_src} · adjudicator {who} · pairs {len(pairs)} · tags {len(score['matched'])}")
    for tag, ids in score["matched"].items():
        print(f"MATCHED         {tag}  <-  {', '.join(ids)}")
    for name, k, n in score["figures"]:
        print(f"{name} {k}/{n}")
    return 0


def resolve_commits(shas, repo):
    """The subset of `shas` naming a commit in `repo` — ONE `git cat-file --batch-check` for all.

    A spawn per record costs minutes over a few hundred records on a slow-spawn host. stderr is
    not captured, so a `GIT_TRACE` shows the one process.
    """
    shas = list(dict.fromkeys(shas))
    if not shas:
        return set()
    proc = subprocess.run(["git", "-C", repo, "cat-file", "--batch-check"], input="".join(s + "\n" for s in shas),
                          stdout=subprocess.PIPE, encoding="utf-8", check=False)
    out = proc.stdout.splitlines()
    if proc.returncode or len(out) != len(shas):
        # A dead probe, not a corpus of unresolvable ranges: refuse rather than list nothing.
        raise OSError(f"git cat-file --batch-check in {repo} exited {proc.returncode} with {len(out)} of {len(shas)} lines")
    return {s for s, line in zip(shas, out) if line.split()[1:2] == ["commit"]}


def scan_corpus(dirs, repo):
    """Every diff-review record under `dirs`: `(listed, refused, scanned)`."""
    pending, refused, scanned = [], {}, 0
    for path in sorted(p for d in dirs for p in pathlib.Path(d).rglob("*.md")):
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            # Not classifiable, so outside `scanned` — but named, never skipped in silence.
            print(f"replay: unreadable, not scanned: {path.as_posix()} ({exc})", file=sys.stderr)
            continue
        if read_record_kind(text) != "diff-review":
            continue
        scanned += 1
        known, err = parse_record_findings(text)
        if err:
            reason = err.split(":", 1)[0]
            refused[reason] = refused.get(reason, 0) + 1
            continue
        m = ROUND_LINE.search(text) or ROUND_FILE.search(path.name)
        pending.append((path.as_posix(), m.group(1) if m else "?", known))
    resolved = resolve_commits([s for _, _, k in pending for s in k["range"]], repo)
    listed = []
    for path, rnd, known in pending:
        if set(known["range"]) <= resolved:
            listed.append((path, rnd, known))
        else:
            refused["unresolved-range"] = refused.get("unresolved-range", 0) + 1
    return listed, refused, scanned


def print_corpus(listed, refused, scanned):
    for path, rnd, known in listed:
        base, head = known["range"]
        print(f"{path} · round {rnd} · {base}..{head} · scorable {sum(1 for i in known['items'] if i['path'])}")
    tail = "".join(f" · refused {reason} {n}" for reason, n in sorted(refused.items()))
    print(f"corpus: scanned {scanned} · listed {len(listed)}{tail}")


def print_report_facts(src):
    """`--facts`: the one line of JSON over the report at the path `src`, or `-` for stdin -> 0, or 2 where it does not read."""
    try:
        raw = sys.stdin.buffer.read() if src == "-" else pathlib.Path(src).read_bytes()
        text = raw.decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"replay: REFUSED — {exc}", file=sys.stderr)
        return 2
    rows, err = read_appendix_table(text)
    print(json.dumps({"table": err.split(":", 1)[0] if err else "ok", "why": err or "", "rows": rows or [],
                      "range": read_report_range(text), "kind": read_record_kind(text), "shape": read_shape_confirmed(text)}))
    return 0


# ---- self-test fixtures: inline, no file or git access. No path here leaves a fixture namespace.
LEGACY = ("**Serves:** diff-review X-1\n"  # census: kept cause-writer reader-prefix: a legacy fixture's binding, no record written
          """
**Range reviewed: `1234567...89abcde`** · Raw 5, confirmed {stated}, refuted 2

| # | Sev | Where | What | Raw ids |
|---|---|---|---|---|
| F1 | **BLOCKER** | `src/a.sh:10` | the claim, quoting `spec/s.md:4` | 1, 2 |
| M1 | medium | `mod/b.py:40` | the claim | 3 |
| B1 | BLOCKER | 8 | §2 S6, §6 AC6 | the claim |
{extra}""")

APPENDIX = """Review shape: raw 3, confirmed {stated}, refuted 1. Range `1234567..89abcde`.

## Appendix — every finding

| verdict | ref | reason | id | lens |
|---|---|---|---|---|
{rows}

## After
"""

CANDIDATE_ROWS = ("| confirmed | src/a.sh:14 | real \\| reached | 1 | correctness |\n"
                  "| refuted | mod/b.py:40 | not reachable | 2 | security |\n"
                  "| confirmed | mod/c.py:7 | real | 3 | security |")

SPEC_RECORD = """{binding}

# x — spec audit, round 1

{pins}

Review shape: raw 4, confirmed {stated}, refuted 1.

## Verdict: CLEAN WITH FIXES

## Appendix — every finding

| id | lens | ref | verdict |
|---|---|---|---|
{rows}
"""

# The head of reviews/2026-10-05-review-TOOL-aEvidencedLens-1-spec-audit-round1.md in the
# aEvidencedLens build, copied: the binding line first, then one pin per bullet under the round line.
ROUND1_PINS = "**Round: 1.** Range reviewed: the eleven subjects below, each pinned at the blob it was read at, plus the tree they cite.\n\n" + "\n".join(
    f"- `memory/builds/aEvidencedLens/spec/2026-10-05-spec-TOOL-aEvidencedLens-{n}.md@{blob}`" for n, blob in (
        (1, "de140c3ea4acd5571eb7ee42f9cf4ebbb669e34c"), (2, "1ea5a3a513b452f2072c8ab8825d2ba371e8c87e"),
        (3, "075af74ddcb7603efee1e08d2eb2cbb5955616f9"), (4, "099033058fe14bfe3407d038ddd4efaf0af34895"),
        (6, "3f4fafd20ffdec3b119b9f4ab319f51e654717e0"), (10, "88b6a0f1477ab70a89d33b09b05cf89c824a9b66"),
        (5, "6d1c0773338495d741eccfa96cb18b2573507948"), (7, "7d4dce07d8899d54bfff2a1e1515aa297b090950"),
        (9, "9e4e4704eaa6dd5ea1795bcce1019ac1ea03e28a"), (8, "629cc42227ce6bb803160f25f74a9ce1fc3db2c4"),
        (11, "69275b8ac283e870a83a368db20a8222fa0263fc")))
ROUND1_BINDING = "**Serves:** spec-audit " + " ".join(f"TOOL-aEvidencedLens-{n}" for n in range(1, 12))  # census: kept cause-writer reader-prefix: the spec mode binding of its round-1 fixture


def run_selftest():
    legacy3 = LEGACY.format(stated=3, extra="")
    cand_rows, _ = parse_appendix_rows(APPENDIX.format(stated=2, rows=CANDIDATE_ROWS))
    candidates = parse_candidates(APPENDIX.format(stated=2, rows=CANDIDATE_ROWS))[0] or []
    known3, _ = parse_record_findings(legacy3)
    score = measure_recall(known3["items"], candidates, 10) if known3 else None
    printed = io.StringIO()
    if score:
        with contextlib.redirect_stdout(printed):
            print_score("k.md", known3, "c.md", candidates, 10, score)
    edge = [{"id": "E", "path": "src/e.py", "line": 20}]

    def render_score(known, cands):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            print_score("k.md", known, "c.md", cands, 10, measure_recall(known["items"], cands, 10))
        return out.getvalue()

    twin = APPENDIX.format(stated=2, rows="| confirmed | src/a.sh:12 | x | 1 | correctness |\n| confirmed | src/a.sh:12 | y | 2 | seams |")
    drive_cands = APPENDIX.format(stated=2, rows="| confirmed | C:/projects/x/src/a.sh:12 | x | 1 | l |\n| confirmed | D:\\w\\mod\\c.py:7 | y | 2 | l |")
    none_scorable = APPENDIX.format(stated=2, rows="| confirmed | - | x | 1 | l |\n| confirmed | x.js:undefined | y | 2 | l |")
    one_scorable = APPENDIX.format(stated=2, rows="| confirmed | src/a.sh:1 | x | 1 | l |\n| confirmed | x.js:undefined | y | 2 | l |")
    # chr(), never a typed escape: the character itself is the fixture. CRLF pins the normalisation.
    split_cell = APPENDIX.format(stated=2, rows="| confirmed | src/a.sh:1 | a" + chr(0x2028) + "b | 1 | l |\r\n| confirmed | mod/c.py:7 | y | 2 | l |")

    def render_replay(known_text, cand_text):
        """`measure_replay` at `--window 10` with no repository, then its printed score: `(replay, refusal, output)`."""
        replay, refusal = measure_replay(known_text, cand_text, 10)
        out = io.StringIO()
        if replay:
            with contextlib.redirect_stdout(out):
                print_score("k.md", replay["known"], "c.md", replay["candidates"], replay["window"], replay["score"], replay["mode"],
                            replay["canon"])
        return replay, refusal, out.getvalue()

    def build_spec_record(rows, stated, pins="", binding=SPEC_SERVES_PREFIX + " X-1"):
        return SPEC_RECORD.format(binding=binding, pins=pins, stated=stated, rows=rows)

    spec_known = build_spec_record("| 1 | coherence | x.md:§2 S1 | confirmed |", 1)
    spec_rows2 = "| 1 | coherence | x.md:section 2, S4 | confirmed |\n| 2 | reuse | x.md:§3 | confirmed |"
    spec_cand = build_spec_record(spec_rows2, 2)
    # The same rows with no binding line: the diff fixture's shape, which carries none.
    unbound_cand = APPENDIX.format(stated=2, rows="| confirmed | x.md:section 2, S4 | a | 1 | coherence |\n| confirmed | x.md:§3 | b | 2 | reuse |")
    scope, accept = "section.scope", "section.acceptance"
    section_refs = [("x.md:§2 S5", ("x.md", scope)), ("x.md:section 2, S5", ("x.md", scope)), ("x.md:S5", ("x.md", scope)),
                    ("x.md:AC3", ("x.md", accept)), ("x.md:F1", ("x.md", "section.open-questions")),
                    ("C:/r/x.md:§4 Design", ("/r/x.md", "section.design")), ("x.md:[section.scope] S5", ("x.md", scope)),
                    ("x.md:§12", ("x.md", "§12")), ("x.md:status header", None)]
    # A Tier-1 subject numbers its Acceptance criteria 5, where the canon's section 5 is the readiness checklist;
    # the fenced heading above it is no heading.
    tier1 = {"x.md": replay_scorer.extract_spec_ordinals(
        "# X-1\n\n```\n## 5. Gates\n```\n\n## 2. Scope (IN)\n\n## 5. Acceptance criteria\r\n\n## 6. Gates\n")}
    tier1_refs = [("x.md:AC2", ("x.md", accept)), ("x.md:section 5", ("x.md", accept)), ("x.md:§5 AC2", ("x.md", accept)),
                  ("d/x.md:§6", ("d/x.md", "section.gates")), ("x.md:[section.scope] S5", ("x.md", scope)),
                  ("y.md:§5", ("y.md", "section.readiness"))]
    lens_known = build_spec_record("| 1 | coherence | x.md:§2 S1 | confirmed |\n| 2 | coherence | x.md:AC1 | confirmed |\n"
                                   "| 3 | reuse | x.md:§4 | confirmed |", 3)

    def run_facts(raw, *more):
        """`--facts -` over the bytes `raw`: `(exit, the line parsed or None, the line)`, its stderr dropped."""
        out, held = io.StringIO(), sys.stdin
        sys.stdin = types.SimpleNamespace(buffer=io.BytesIO(raw))
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
                rc = main(["--facts", "-", *more])
        except SystemExit as exc:
            rc = exc.code
        finally:
            sys.stdin = held
        return rc, json.loads(out.getvalue()) if out.getvalue() else None, out.getvalue()

    def render_report(under, stated, rows):
        """The report `APPENDIX` with `under` in the place of the line under its table's head."""
        return APPENDIX.replace("|---|---|---|---|---|\n", under).format(stated=stated, rows=rows)

    # Its stated count disagrees with its rows, which `--facts` leaves to the replay.
    facts_text = APPENDIX.format(stated=9, rows=CANDIDATE_ROWS.replace("not reachable", "not reach" + chr(0xe9) + " \\| -"))
    # Reports whose table holds a row nobody can place, beside why. Each states the one confirmed row above its damage, so a
    # reader that drops the rest finds as many as the report says: no count refuses any of them.
    row, other, last = CANDIDATE_ROWS.split("\n")
    below, short = "malformed: line %d is a row below the end of the table", "malformed: row 3 holds 4 cells against 5 columns"
    unplaced = {what: (APPENDIX.format(stated=1, rows=rows), why) for what, rows, why in (
        ("a blank line between two rows", f"{row}\n\n{other}\n{last}", below % 9),
        ("a line of prose between two rows", f"{row}\ncut here\n{last}", below % 9),
        ("a second table under a heading", f"{row}\n\n## More\n\n{last}", below % 11),
        ("a row with no bar ahead of it", f"{row}\n{last[2:]}", below % 8),
        ("a blank line, then a row with no bar behind it", f"{row}\n\n{last[:-2]}", below % 9),
        ("a row of too few cells", f"{row}\n{last.rpartition(' | ')[0]} |", short),
        ("that row and a blank line", f"{row}\n{last.rpartition(' | ')[0]} |\n\n{other}", short))}
    unplaced["a blank line under its head"] = (APPENDIX.format(stated=0, rows=row).replace("|\n|--", "|\n\n|--"), below % 7)
    # Tables with no separator line under the head, or with something else there. Each states the confirmed rows a reader finds
    # that leaves the line under the head out, so no count refuses any of them.
    split, unruled = "|---|---|---|---|---|\n", "malformed: the appendix has no separator line"
    unlined = {what: render_report(line, stated, rows) for what, line, stated, rows in (
        ("a head and two confirmed rows", "", 1, f"{row}\n{last}"), ("a head and one row", "", 0, row),
        ("a row above the separator", f"{row}\n{split}", 1, last), ("a bar alone under the head", "|\n", 2, f"{row}\n{last}"),
        ("a row cut after its first cell", "| confirmed\n", 1, last),
        ("a row with an absent value in all cells but one", "| - | - | - | 4 | - |\n", 1, last),
        ("a row whose cells open on a dash", "| - a | - b | - c | - 4 | - d |\n", 1, last))}
    aligned = render_report("| :--- | :-: | --: | - |---|\n", 9, CANDIDATE_ROWS)
    # Bars below a table that are no row: an escaped one, and one inside a sentence.
    noted = facts_text + "\nIt reads `a | b`, and ends on \\|\n"

    def run_range(*opening, body=""):
        """The `range` that `--facts` prints for a report whose opening holds the lines `opening`, and its body `body`."""
        text = "\n".join([SERVES_PREFIX + " X-1", "", *opening, "", "## Verdict: CLEAN", "", body, "## Appendix"])
        rc, facts, _line = run_facts(text.encode("utf-8"))
        return facts["range"] if rc == 0 else rc

    base, head, foreign = "1234567890" * 4, "abcdef0123" * 4, "9" * 40
    whole = f"{base}...{head}"
    # Each label and tail is one the harness's synthesis wrote: its prompt orders the line and spells no label.
    spellings = {
        f"**Reviewed range:** `{whole}`. **ROUND 1.**": [base, head], f"Range reviewed: {whole}": [base, head],
        f"Range: {base}..{head}": [base, head], f"Reviewed range: `{whole.upper()}` · ROUND 1": [base, head],
        f"Reviewed range: `{base[:8]}...{head[:8]}` · ROUND 1": [base[:8], head[:8]],
        f"Range `{base[:8]}..{head[:7]}`, whole `{whole}`": [base, head]}
    # A quoted command or an earlier round beside the range line: each spelling of the one range folds, and a second range never does.
    ranged, brief = f"**Reviewed range:** `{whole}`. **ROUND 1.**", "Lens brief: `gotchas.py --for-diff %s..%s`."
    folds = {(brief % (base[:8], head[:8]), ranged): [base, head], (ranged, brief % (base[:8].upper(), head[:8].upper())): [base, head],
             (brief % (base, head[:8]), f"Range: {base[:8]}...{head}"): [base, head],
             (brief % (foreign[:8], base[:8]), ranged): "ambiguous", (brief % (base[:8], foreign[:8]), ranged): "ambiguous",
             (brief % (foreign[:8], head[:8]), ranged): "ambiguous", (brief % (foreign, base), ranged): "ambiguous",
             (brief % (base[:8], head[:8]), ranged, f"Round 1 read {foreign[:8]}...{base[:8]}."): "ambiguous"}
    # An end that is a name, on either side; beside a range that both ends name, the range is what is stated.
    symbolic = {f"**Reviewed range:** `{base}...HEAD`. **ROUND 1.**": "symbolic", f"Range reviewed: {base[:8]}..HEAD~2": "symbolic",
                f"Range: origin/main...{head}": "symbolic", f"Range: v1.2.0..{head}": "symbolic", f"Range: {base}...feature-1.": "symbolic",
                f"Range: {base}...HEAD, HEAD being {head[:8]}": "symbolic", f"Range: {base}...HEAD, that is {whole}": [base, head],
                "Range: main...HEAD": "none"}
    # The line of a real spec audit's report, over a table of as many confirmed rows beside its refuted ones.
    shape_line = ("review-shape kind=spec-audit round=1 intensity=full at=synth raw=73 confirmed=69 refuted=4 unverified=0 blocker=1 high=16 "
                  "medium=45 low=7 agents=11 out-tokens=590431")
    shape_rows = "\n".join(f"| {n} | reuse | x.md:§3 | {'confirmed' if n <= 69 else 'refuted'} |" for n in range(1, 74))

    def run_shape(above, below=""):
        """`(shape, confirmed rows)` that `--facts` prints for a report with the lines `above` over its appendix's heading, `below` under it."""
        text = build_spec_record(shape_rows, 69).replace("## Appendix", above + "\n\n## Appendix") + "\n\n" + below
        _rc, facts, _line = run_facts(text.encode("utf-8"))
        return facts["shape"], sum(1 for row in facts["rows"] if row["verdict"] == "confirmed")

    earlier, quoted = shape_line.replace("at=synth raw=73 confirmed=69", "at=verify raw=73 confirmed=7"), shape_line.replace("=69", "=5")
    shapes = {
        "the real line": ((shape_line,), 69), "with its cost fields": ((shape_line + " trigger=owed shape=- efforts=- role-sha=-",), 69),
        "no count": ((shape_line.replace("confirmed=69", "confirmed=-"),), "-"), "no line": (("",), None),
        "an earlier stage's line": ((earlier,), None), "that one below the real line": ((shape_line + "\n" + earlier,), 69),
        "one quoted in a sentence, in a cell and in a code span": ((f"it prints {quoted}\n| {quoted} |\n`{quoted}`",), None),
        "one quoted whole above the real line": ((quoted + "\n\n" + shape_line,), 69), "one under the table": (("", quoted), None),
        "a word for a count": ((shape_line.replace("=69", "=69x"),), None)}
    arms = [
        ("known-legacy-parse", lambda: None if known3 and [i["id"] for i in known3["items"]] == ["F1", "M1"]
            and known3["items"][0]["path"] == "src/a.sh" else f"got {known3!r}"),
        ("known-liveness-refuses", lambda: (lambda r: None if r[0] is None and r[1] and "3" in r[1] and "4" in r[1]
            else f"not refused with both numbers: {r!r}")(parse_record_findings(LEGACY.format(stated=4, extra="")))),
        ("known-non-item-row", lambda: None if known3 and "B1" not in [i["id"] for i in known3["items"]]
            else "the prose-tailed row was read as an item"),
        ("known-unscorable", lambda: (lambda r: None if r[0] and len(r[0]["items"]) == 3
            and measure_recall(r[0]["items"], [], 10)["scorable"] == 2
            and len(measure_recall(r[0]["items"], [], 10)["unscorable"]) == 1 else f"got {r!r}")(
            parse_record_findings(LEGACY.format(stated=4, extra="| L1 | low | prose, no location | 4 |")))),
        ("known-range", lambda: None if extract_range("a 1234567..89abcde b") == ("1234567", "89abcde")
            and extract_range("x 1234567...89abcdef y") == ("1234567", "89abcdef")
            and extract_range("abc1234..HEAD") is None
            and (parse_record_findings(legacy3.replace("1234567...89abcde", "1234567..HEAD"))[1] or "").startswith("no-range")
            else "a range form was misread"),
        ("appendix-by-header", lambda: None if cand_rows and cand_rows[0]["ref"] == "src/a.sh:14"
            and cand_rows[0]["lens"] == "correctness" and cand_rows[1]["id"] == "3" else f"got {cand_rows!r}"),
        ("appendix-cell-encoding", lambda: (lambda r: None if cand_rows and cand_rows[0]["reason"] == "real | reached"
            and r[0] and r[0]["items"][1]["path"] is None else f"escaped bar split, or `-` read as a ref: {r!r}")(
            parse_record_findings(APPENDIX.format(stated=2, rows="| confirmed | src/a.sh:1 | x | 1 | l |\n| confirmed | - | y | 2 | l |")))),
        ("appendix-liveness-refuses", lambda: (lambda r: None if r[0] is None and (r[1] or "").startswith("liveness")
            else f"not refused: {r!r}")(parse_appendix_rows(APPENDIX.format(stated=3, rows=CANDIDATE_ROWS)))),
        ("appendix-absent-refuses", lambda: (lambda r: None if r[0] is None and (r[1] or "").startswith("no-appendix")
            else f"not refused: {r!r}")(parse_appendix_rows(legacy3))),
        ("score-miss", lambda: None if score and len(score["matched"]) == 1 and score["scorable"] == 2
            and "replay: recall 1/2 = 0.50" in printed.getvalue() and "MISSED          mod/b.py:40  M1" in printed.getvalue()
            else f"got {printed.getvalue()!r}"),
        ("score-refuted-ignored", lambda: None if score and [it["id"] for it in score["missed"]] == ["M1"]
            else "a refuted row at a known location matched it"),
        ("window-edge", lambda: None if measure_recall(edge, [{"lens": "l", "ref": "r", "path": "src/e.py", "line": 30}], 10)["matched"]
            and not measure_recall(edge, [{"lens": "l", "ref": "r", "path": "src/e.py", "line": 31}], 10)["matched"]
            else "the window edge is off by one"),
        ("path-suffix", lambda: None if check_same_file("pkg/sub/kit.toml", "kit.toml") and check_same_file("kit.toml", "pkg/sub/kit.toml")
            and not check_same_file("a/kit.toml", "b/kit.toml") and not check_same_file("pkg/akit.toml", "kit.toml")
            else "the path-suffix rule is wrong"),
        ("candidate-only", lambda: None if score and [c["ref"] for c in score["candidate_only"]] == ["mod/c.py:7"]
            and "CANDIDATE-ONLY  mod/c.py:7  [security]" in printed.getvalue() else f"got {score!r}"),
        ("known-unit-raw", lambda: (lambda r: None if r[0] and r[0]["unit"] == "raw-finding" and len(r[0]["items"]) == 2
            and {(i["path"], i["line"]) for i in r[0]["items"]} == {("src/a.sh", 12)}
            and "· unit raw-finding ·" in render_score(r[0], []) and "· unit adjudicated-item ·" in printed.getvalue()
            else f"two raw rows at one location are not two raw-finding entries, or the header hides the unit: {r!r}")(
            parse_record_findings(twin))),
        ("drive-ref-candidate", lambda: (lambda c: None if c and [x["path"] for x in c] == ["/projects/x/src/a.sh", "/w/mod/c.py"]
            and known3 and [it["id"] for it, _ in measure_recall(known3["items"], c, 10)["matched"]] == ["F1"]
            else f"a drive-lettered candidate ref did not score: {c!r}")(parse_candidates(drive_cands)[0])),
        ("drive-ref-known", lambda: (lambda r: None if r[0] and r[0]["items"][0]["path"] == "/projects/x/mod/b.py"
            and measure_recall(r[0]["items"], [{"lens": "l", "ref": "r", "path": "mod/b.py", "line": 40}], 10)["matched"]
            else f"a drive-lettered known ref did not score: {r!r}")(
            parse_record_findings(APPENDIX.format(stated=1, rows="| confirmed | C:/projects/x/mod/b.py:41 | x | 1 | l |")))),
        ("candidate-unscorable-refuses", lambda: (lambda r, mixed: None if r[0] is None and (r[1] or "").startswith("no-scorable")
            and mixed[0] and "· unscorable 1 ·" in render_score(known3, mixed[0]).split("\n")[1]
            else f"got {r!r} and {mixed!r}")(parse_candidates(none_scorable), parse_candidates(one_scorable))),
        ("appendix-u2028-row", lambda: (lambda r: None if r[0] and [x["id"] for x in r[0]] == ["1", "2"] and chr(0x2028) in r[0][0]["reason"]
            else f"a U+2028 in a cell cut the table: {r!r}")(parse_appendix_rows(split_cell))),
        # The legacy fixture under a spec binding: diff mode scores it (known3), so a fallback would too.
        ("no-appendix", lambda: (lambda r: None if r[0] is None and r[1][0] == "known" and r[1][1].startswith("no-appendix")
            else f"a spec record with no appendix was not refused no-appendix: {r[:2]!r}")(
            render_replay(legacy3.replace(SERVES_PREFIX, SPEC_SERVES_PREFIX), spec_cand))),
        ("section-ref", lambda: next((f"{ref!r} read as {extract_section_ref(ref)!r}, not {want!r}"
            for ref, want in section_refs if extract_section_ref(ref) != want), None)),
        # TOOL-dIndexedDesign-9 AC7: a number reads through the subject's own headings, and through the canon only
        # where no subject of that path was read, which `check_canon_read` reports for the candidate line.
        ("section-ordinals", lambda: next((f"{ref!r} read as {extract_section_ref(ref, tier1)!r}, not {want!r}"
            for ref, want in tier1_refs if extract_section_ref(ref, tier1) != want), None)
            or (None if [r for r, _ in tier1_refs if replay_scorer.check_canon_read(r, tier1)] == ["y.md:§5"]
                and "read by the Tier-2 canon, no subject blob read: x.md:§2 S1, x.md:section 2, S4, x.md:§3"
                in render_replay(spec_known, spec_cand)[2] else "the refs read by the canon are misnamed")),
        ("window-0", lambda: (lambda r: None if r[0] and r[0]["window"] == 0
            and [c["ref"] for _, c in r[0]["score"]["matched"]] == ["x.md:section 2, S4"]
            and [c["ref"] for c in r[0]["score"]["candidate_only"]] == ["x.md:§3"]
            and "· address section" in r[2] and "MATCHED         x.md:[section.scope]  <-  x.md:section 2, S4" in r[2]
            else f"a §3 candidate matched a §2 item under --window 10, or the line kept its window: {r!r}")(
            render_replay(spec_known, spec_cand))),
        ("kind-mismatch", lambda: (lambda spec_diff, diff_spec, unbound: None
            if all(r[0] is None and r[1][0] == "candidate" and r[1][1].startswith("kind-mismatch")
                   and "spec-audit" in r[1][1] and "diff-review" in r[1][1] for r in (spec_diff, diff_spec))
            and unbound[0] and unbound[0]["mode"] == "spec-audit" and len(unbound[0]["score"]["matched"]) == 1
            else f"got {spec_diff[:2]!r} / {diff_spec[:2]!r} / {unbound[:2]!r}")(
            render_replay(spec_known, SERVES_PREFIX + " X-1\n\n" + unbound_cand),
            render_replay(legacy3, spec_cand), render_replay(spec_known, unbound_cand))),
        ("subject-pins", lambda: (lambda one, bullets, none: None
            if "· kind spec-audit · unit raw-finding · subjects a.md@abc1234, b.md@def5678 ·" in one[2]
            and bullets[0] and len(bullets[0]["known"]["subjects"]) == 11
            and "TOOL-aEvidencedLens-11.md@69275b8ac283e870a83a368db20a8222fa0263fc ·" in bullets[2]
            and "· subjects none-stated ·" in none[2] and "replay: recall 1/1 = 1.00" in none[2] and "range" not in none[2]
            else f"got {one[2]!r} / {bullets[:2]!r} / {none[2]!r}")(
            render_replay(build_spec_record("| 1 | coherence | x.md:§2 S1 | confirmed |", 1, "a.md@abc1234, b.md@def5678",
                                            SPEC_SERVES_PREFIX + " x"), spec_cand),
            render_replay(build_spec_record("| 1 | coherence | x.md:§2 S1 | confirmed |", 1, ROUND1_PINS, ROUND1_BINDING), spec_cand),
            # A pin-shaped token ON the binding line must not be read: the binding line is never the pin line.
            render_replay(build_spec_record("| 1 | coherence | x.md:§2 S1 | confirmed |", 1, "", SPEC_SERVES_PREFIX + " z.md@1234567"),
                          spec_cand))),
        ("per-lens-known", lambda: (lambda spec, raw: None
            if "\nper-lens known: coherence confirmed 2 matched 1 · reuse confirmed 1 matched 0\n" in spec[2]
            and "\nper-lens: coherence confirmed 1 matched 1 · reuse confirmed 1 matched 0\n" in spec[2]
            and "\nper-lens known: correctness confirmed 1 matched 0 · seams confirmed 1 matched 0\n" in raw
            and "\nper-lens: correctness confirmed 1 matched 1 · security confirmed 1 matched 0\n" in printed.getvalue()
            and "per-lens known:" not in printed.getvalue()
            else f"got {spec[2]!r} / {raw!r} / {printed.getvalue()!r}")(
            render_replay(lens_known, spec_cand), render_score(parse_record_findings(twin)[0], []))),
        ("facts-states", lambda: (lambda whole, bare, torn: None
            if whole[0] == bare[0] == torn[0] == 0 and [f[1]["table"] for f in (whole, bare, torn)] == ["ok", "no-appendix", "malformed"]
            and [r["verdict"] for r in whole[1]["rows"]] == ["confirmed", "refuted", "confirmed"] and whole[1]["why"] == ""
            and bare[1]["rows"] == torn[1]["rows"] == [] and "`verdict`" in torn[1]["why"]
            else f"got {whole!r} / {bare!r} / {torn!r}")(
            *(run_facts(text.encode("utf-8")) for text in (facts_text, legacy3, facts_text.replace("| verdict |", "| grade |"))))),
        # DEPL-dShippedRelease-137 AC1 and AC3: no such report is read as the rows above its damage, by the facts or by the score.
        ("facts-row-unplaced", lambda: next((f"{what} read as {got!r}" for what, (text, why) in unplaced.items()
            for got in (run_facts(text.encode("utf-8")),)
            if got[0] or [got[1][key] for key in ("table", "why", "rows")] != ["malformed", why, []]), None)
            or (lambda got: None if got[1]["table"] == "ok" and len(got[1]["rows"]) == 3 else f"a bar in prose read as {got!r}")(
                run_facts(noted.encode("utf-8")))),
        ("replay-row-unplaced", lambda: next((f"{what} replayed as {got!r}" for what, (text, why) in unplaced.items()
            for got in ((render_replay(text, facts_text)[1], render_replay(legacy3, text)[1]),)
            if got != (("known", why), ("candidate", why))), None)),
        # DEPL-dShippedRelease-143 AC1 and AC3: the line under the head is left out only where it is a separator, however aligned.
        ("separator-absent", lambda: next((f"{what} read as {got!r}, replayed as {scored!r}" for what, text in unlined.items()
            for got, scored in ((run_facts(text.encode("utf-8")), (render_replay(text, facts_text)[1], render_replay(legacy3, text)[1])),)
            if got[0] or [got[1][key] for key in ("table", "why", "rows")] != ["malformed", unruled, []]
            or scored != (("known", unruled), ("candidate", unruled))), None)
            or (lambda got: None if got[1]["table"] == "ok" and len(got[1]["rows"]) == 3 else f"an aligned table read as {got!r}")(
                run_facts(aligned.encode("utf-8")))),
        ("facts-bytes", lambda: (lambda lf, crlf: None
            if lf[2] == crlf[2] and lf[2].isascii() and lf[1]["rows"][1]["reason"] == "not reach" + chr(0xe9) + " | -"
            and lf[1]["rows"] == read_appendix_table(facts_text)[0] else f"got {lf!r} / {crlf!r}")(
            run_facts(facts_text.encode("utf-8")), run_facts(facts_text.replace("\n", "\r\n").encode("utf-8")))),
        ("facts-refusals", lambda: (lambda undecoded, mixed: None if undecoded == mixed == (2, None, "")
            else f"got {undecoded!r} / {mixed!r}")(run_facts(b"\xff"), run_facts(b"", "--known", "k.md"))),
        ("facts-range-spellings", lambda: next((f"{said!r} read as {got!r}, not {want!r}" for said, want in spellings.items()
            for got in (run_range(said),) if got != want), None)),
        ("facts-range-opening", lambda: (lambda got: None if got == [[base, head], "ambiguous", "ambiguous", "none"]
            else f"got {got!r}")([
            run_range(f"Range: {whole}", body=f"it quotes {foreign}...{head}"),
            run_range(f"Range: {whole}", f"after {foreign}...{base}"), run_range(f"Range: {whole}, not {foreign}...{head}"),
            run_range("no range here", body=whole)])),
        ("facts-range-fold", lambda: next((f"{said!r} read as {got!r}, not {want!r}" for said, want in folds.items()
            for got in (run_range(*said),) if got != want), None)),
        ("facts-range-symbolic", lambda: next((f"{said!r} read as {got!r}, not {want!r}" for said, want in symbolic.items()
            for got in (run_range(said),) if got != want), None)),
        ("facts-range-short", lambda: (lambda got: None if got == ["none"] * 5 else f"got {got!r}")([run_range(f"Range: {said}")
            for said in (f"{base}...{head[:6]}", f"{base[:6]}...{head}", f"`{base}..{head[:6]}`. **ROUND 1.**", f"{base[:6]}...HEAD",
                         f"{base}...")])),
        ("facts-kind", lambda: (lambda got: None if got == ["diff-review", "spec-audit", None, None, "diff-review"] else f"got {got!r}")([
            run_facts(text.encode("utf-8"))[1]["kind"] for text in (
                legacy3, spec_cand, unbound_cand, "# A title\n\n" + legacy3, "\r\n" + legacy3.replace("\n", "\r\n"))])),
        ("facts-shape", lambda: next((f"{what} read as {got!r}, not {want!r}" for what, (lines, want) in shapes.items()
            for got in (run_shape(*lines),) if got != (want, 69)), None)),
    ]
    passed = ran = 0
    for name, arm in arms:
        ran += 1
        try:
            why = arm()
        except Exception as exc:  # an arm that crashes is a red arm, never a dead runner
            why = f"raised {exc!r}"
        print(f"ok {name}" if why is None else f"FAIL {name}: {why}")
        passed += why is None
    print(f"selftest: {passed}/{ARMS_DECLARED} arms")
    if ran != ARMS_DECLARED:
        print(f"FAIL selftest: {ran} arm(s) ran against {ARMS_DECLARED} declared")
    own = 0 if passed == ran == ARMS_DECLARED else 1
    # The factory's own runner, against its own declared total: its proof reads git, which these arms never do.
    factory = replay_scorer.run_selftest()
    return own or factory


def main(argv):
    ap = argparse.ArgumentParser(prog="review_replay.py", description="Score a review report for recall against a past round.")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--known", metavar="RECORD")
    ap.add_argument("--candidate", metavar="REPORT")
    ap.add_argument("--corpus", nargs="+", metavar="DIR")
    ap.add_argument("--facts", metavar="REPORT", help="print the appendix's state, every row of it, the range the opening states, the kind the first line binds and the count the shape line states as one JSON line; - reads stdin")
    ap.add_argument("--known-set", metavar="SRC")
    ap.add_argument("--matched", metavar="SRC")
    ap.add_argument("--window", type=int, default=10)
    ap.add_argument("--repo", default=".")
    args = ap.parse_args(argv)
    if args.selftest:
        return run_selftest()
    if args.facts is not None:
        if args.known or args.candidate or args.corpus or args.known_set or args.matched:
            ap.error("--facts reads one report and takes no other verb")
        return print_report_facts(args.facts)
    if args.window < 0:
        ap.error("--window must be 0 or more")
    if args.corpus:
        missing = [d for d in args.corpus if not pathlib.Path(d).is_dir()]
        if missing:
            ap.error("not a directory: " + ", ".join(missing))
        try:
            listed, refused, scanned = scan_corpus(args.corpus, args.repo)
        except OSError as exc:
            print(f"replay: REFUSED — {exc}", file=sys.stderr)
            return 2
        if scanned == 0:
            # A scan that saw nothing must not read as a corpus with nothing replayable.
            print("replay: REFUSED — no diff-review record under " + ", ".join(args.corpus), file=sys.stderr)
            return 2
        print_corpus(listed, refused, scanned)
        return 0
    if args.known_set:
        if not args.candidate or args.known:
            ap.error("--known-set takes --candidate and optionally --matched, never --known")
        return print_known_set_score(args.known_set, args.candidate, args.matched, args.repo)
    if args.matched:
        ap.error("--matched scores against a --known-set")
    if not (args.known and args.candidate):
        ap.error("give --known and --candidate, --known-set and --candidate, or --corpus, or --facts, or --selftest")
    try:
        known_text = pathlib.Path(args.known).read_text(encoding="utf-8")
        cand_text = pathlib.Path(args.candidate).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"replay: REFUSED — {exc}", file=sys.stderr)
        return 2
    replay, refusal = measure_replay(known_text, cand_text, args.window, args.repo)
    if refusal:
        side, err = refusal
        print(f"replay: REFUSED {side} {args.known if side == 'known' else args.candidate} — {err}", file=sys.stderr)
        return 2
    print_score(args.known, replay["known"], args.candidate, replay["candidates"], replay["window"], replay["score"], replay["mode"],
                replay["canon"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
