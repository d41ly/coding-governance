#!/usr/bin/env python3
"""The replay scorer factory: one deterministic scorer re-deriving every figure from committed raw outputs.

Stdlib only. Every population arrives as an argument; nothing here names a path outside this kit but
the self-test's proof, which reads aScoutedSeam's committed records where the tree holds them.

    python3 replay_scorer.py --instance scouted-seam --cases <src> --results <src> --grade <arm>
    python3 replay_scorer.py --instance scouted-seam --cases <src> --results <src> --compare <arm> <arm> [...]
    python3 replay_scorer.py --instance scouted-seam --cases <src> --results <src> --judged <arm|a+b> [...]
    python3 replay_scorer.py --instance review-replay --known <src> --candidate <src> [--window N]
    python3 replay_scorer.py --experiment <src> [--repo <clone>]
    python3 replay_scorer.py --design-recall --key <known-set file> --seed <mode> <record-run-1> [<record-run-2> ...]
    python3 replay_scorer.py --instance code-replay --corpus [--repo <repo>]
    python3 replay_scorer.py --instance code-replay --fixture --plant <counts|slot|verdict|unpaired|corpus>
    python3 replay_scorer.py --selftest

A `<src>` resolves in one order: an existing working-tree path; else a 40-hex blob id; else
`<rev>:<path>`, when the part before the first `:` is longer than one character, so `C:/x` is never a
rev. A git object is read by ONE `git cat-file blob` with argv, never a shell; a source opening `-` is
refused, and so is an object git cannot read, never read as an empty arm. Leading `//` lines are
skipped, as aScoutedSeam's `read_json` skips the `**Serves:**` head its records carry.

PAIRING. `derive_paired_cases` is the ONE place variants are paired with cases: the ids every variant
answered, in case order, and each variant's unanswered ids. It refuses an answer naming a case outside
the population, a variant that answered nothing, and an empty pairing, so a partial population is a
refusal and never a smaller score. Each figure line names its population first, `paired <n> of <N> ·
<variant> unanswered <ids>`, then the scores. Output follows the case file's order and the argument
order of the variants, never a set's, so two runs over the same bytes print the same bytes.

THE INSTANCES. `review-replay` is `review_replay.py`'s scoring core, moved here; that file keeps its
CLI, its printer and its corpus listing as the instance's adapter. A spec ref there is read by
`extract_tag_ref`: its first lower-case `[tag]`, else its spec section, keyed by the section's tag so one
section is one key on every tier (TOOL-dIndexedDesign-9 S7): a number maps through the headings of the
subject spec at its pinned blob, which `read_subject_ordinals` reads. Its known-set file, read by
`parse_known_set`, is one `| tag | address | grade | escaped |` row per known defect under a
`**Population:**` line its counts must reproduce; `read_matched_list` reads an adjudicator's
`| candidate | tag |` pairs, and `measure_known_set` counts each tag once, refusing a pair whose
candidate ref cites no `[tag]` of its row. `scouted-seam` is aScoutedSeam's
grader (`check_hit`, `check_case` and the `grade`, `compare` and `judged` readings), ported from the
grader blob a03896116e3c5cbf853affda241c22d8408cb945 at b0fe68f30; a result row without a `seams` list,
or a judged cell without `primary` and `covered`, is a refusal naming the arm and the case. `map-replay`
(TOOL-dTotalRecall-17) scores a project map's losing test, runs of past audits with the map and without, as
`--experiment` alone: its known sets are each audit's `### <item>.` headings' findings, read by
`extract_item_findings` against the confirmed appendix rows, and its transcripts are read through the runlog
kit, found by the inline `resolve_kit_dir` under a `requires_if` row and imported at use; where none resolves
it refuses `unarmed`. `derive_map_verdict` reads the three terms, recall, searches and bytes, the recall rise
against `measure_rise_noise`'s two standard errors plus RECALL_MARGIN; one run count per audit and arm is declared
and held (TOOL-dTotalRecall-123). `code-replay` (TOOL-dLinkedLibrary-16) scores the per-item `code` slot's
losing test, a unit's builds replayed with the slot handed and without, as `--experiment` alone: P is the
`code_file` rows of the playbook-render kit's code record at the build commit's parent, outside `memory/`, not
`.md` and not skipped; the seed is the spec's Files touched read by `check-spec-tokens.py` beside this kit's
tool root, kept in P; the slot is `code_record.py neighbourhood <seed>`'s rows, cut at SLOT_CAP bytes by
`render_code_slot`; and `derive_code_verdict` wins only where the slot names more of the files the
`without` arm read than the seed does. Its corpus is `derive_code_corpus`'s, and its plants run in a
scratch repository. Both kits are reached in process under `requires_if` rows; where one does not resolve it
refuses `unarmed`.

THE EXPERIMENT SHAPE. `check_experiment` reads one committed JSON manifest (`--experiment <src>`) and
runs every rule of aScoutedSeam's method before the first figure line, a broken one exiting 2 by name:
each case's `case_evidence` hook returns something; a `review-replay` manifest's `candidates` is a list
of `{case, report, matched}`, one review run of one subject record each, naming its `arm` unless one is
declared; a `heldOut` file has exactly one commit in a
history that is not shallow, working-tree bytes hashing to that commit's blob, and no id a tuning case carries; an arm with a `base` varies exactly one declared setting from it; every arm's
parsed replies print against its `dispatched` count; a committed label key rotates; and the arms'
`union` is read per set and pooled. What none of them checks: a variable nobody declared, that no
prompt author read the held-out file, that one judge read each case, and that evidence is right.

THE DESIGN GRADE (TOOL-dFairHearing-18). `--design-recall` grades a whole-design walk's recall on a seeded key,
as `review.design-audit.seed` says: each record is one run's review record, read by its `## Walk table — run <r>
of <runs>` heading, its `walk-seed` line and its confirmed appendix rows, each ref keyed by `extract_tag_ref`; each
plant is one known-set row of the key, matched on the same file and the same key at window 0. A plant counts once
per run. Every run must find two thirds of the plants and, with two runs or more, the union five sixths; under
`--seed none` nothing is graded and no key is read. Refused: a key whose SHA-256 over its bytes is not every
record's pin, records disagreeing on `runs`, a run missing or repeated, a record seeded another way, a plant
whose `escaped` disagrees with the seed, and a confirmed row with no file and key.

THE CONFORMANCE ARM. `scan_pairing_sites` names every comprehension, in a tracked `*.py` at and below
this kit's own directory (this file and any path under `memory/` excepted, so a repository-root install
never reaches a record folder's bench), whose filter is `all()` over a second population with
an `in` test from the outer case to the inner variant, or an `is not None` test naming both. What it
does not see: a JavaScript harness, and a pairing written as a `for` loop building a common list.

Exit: 0 scored run · 1 red self-test, a design-recall run under its bar, or a code-replay plant reading otherwise · 2 any
refusal, argument error, or plant with no kit to read.
"""

import argparse
import ast
import contextlib
import hashlib
import importlib.util
import io
import json
import math
import os
import pathlib
import re
import statistics
import subprocess
import sys
import tempfile

# ---- the review-replay instance's constants, moved from review_replay.py with its core.
APPENDIX_HEADING = "## Appendix — every finding"
SERVES_PREFIX = "**Serves:** diff-review"  # census: kept cause-writer reader-prefix: the diff-review binding prefix it reads
SPEC_SERVES_PREFIX = "**Serves:** spec-audit"  # census: kept cause-writer reader-prefix: the spec-audit binding prefix it reads
SECTION_REF = re.compile(r"(?:§|\bsection\s+)\s*(\d+)|\[(section\.[a-z0-9][a-z0-9-]*)\]", re.IGNORECASE)
ITEM_SECTION = re.compile(r"\b(S|AC|F)(\d+)\b")
#: The spec format's section for each item kind, by the section's tag, whatever number a tier gives it.
ITEM_SECTIONS = {"S": "section.scope", "AC": "section.acceptance", "F": "section.open-questions"}
#: The spec format's ten titles and their tags in Tier-2 order (TOOL-dIndexedDesign-9 S7): this kit's own copy of
#: the memory-tree kit's table, which that kit's marker-contract harness compares with it, since no kit imports a
#: sibling. A numeric ref maps through its subject's headings, and through this order where no subject is read.
SPEC_TITLES = (("Goal", "section.goal"), ("Scope (IN)", "section.scope"), ("Non-goals (OUT)", "section.non-goals"),
               ("Design", "section.design"), ("Production-readiness checklist", "section.readiness"),
               ("Acceptance criteria", "section.acceptance"), ("Gates", "section.gates"),
               ("Open questions", "section.open-questions"), ("Revision log", "section.revision-log"),
               ("Reuse audit", "section.reuse-audit"))
CANON_ORDINALS = {n: tag for n, (_title, tag) in enumerate(SPEC_TITLES, 1)}
SPEC_ORDINAL = re.compile(r"## (\d+)[.] (.*?)[ \t]*\r?$")
SUBJECT_PIN = re.compile(r"([^\s`@,()]+)@([0-9a-fA-F]{7,40})\b")
CELL_SPLIT = re.compile(r"(?<!\\)\|")
#: A cell of the line under a table's head, whole: a dash or more, with a colon at either end where the column is aligned.
SEPARATOR_CELL = re.compile(r":?-+:?")
BACKTICKED = re.compile(r"`([^`]+)`")
LINE_REF = re.compile(r"([^\s:]*[./][^\s:]*):(\d+)")
#: An end of a range that names a commit: a shorter run of hex names none, so it ends no range.
HEX_END = r"[0-9a-fA-F]{7,40}"
RANGE = re.compile(r"\b(%s)\.\.\.?(%s)\b" % (HEX_END, HEX_END))
#: Two words joined by two or three dots, whole, each of the characters a ref's name holds: the ends of a range, whatever they say.
JOINED = re.compile(r"(?<![\w/~^@.-])([\w@][\w/~^@-]*(?:\.[\w/~^@-]+)*)\.\.\.?([\w@][\w/~^@-]*(?:\.[\w/~^@-]+)*)")
STATED = re.compile(r"\bconfirmed\W{0,6}(\d+)", re.IGNORECASE)
#: The count as the harness states it: the `review-shape` line the synthesis copies above the appendix.
SHAPE_STATED = re.compile(r"^\W*review-shape\b.*?\bconfirmed=(\d+)", re.IGNORECASE | re.MULTILINE)
#: That line as the synthesis stage renders it, at column one and by `tier2-review.js#renderShapeLine`'s own field order, with the count
#: it states there: its digits, or the `-` of a count the run has not produced.
SHAPE_SYNTH = re.compile(r"review-shape kind=(?:\S+ )+?at=synth (?:\S+ )*?confirmed=([0-9]+|-)(?= |$)")
ITEM_ID = re.compile(r"[A-Za-z]{0,3}\d+(?:-\d+)?")
SEVERITY = re.compile(r"\**(?:blocker|high|medium|low)\**", re.IGNORECASE)
RAW_IDS = re.compile(r"\d+(?:\s*,\s*\d+)*")
#: The `[tag]` a design-record audit addresses a finding by, read as tier2-review.js's deriveAddressKey reads it.
TAG_REF = re.compile(r"\[[a-z][a-z0-9-]*\]")
#: A known-set file's head (TOOL-dFairHearing-1 S1), and a matched list's (S3).
POPULATION = re.compile(r"^\*\*Population:\*\* (\d+) · reviewed (\d+) · escaped (\d+) · high (\d+)\s*$", re.MULTILINE)
ADJUDICATOR = re.compile(r"^\*\*Adjudicator:\*\* (\S.*?)\s*$", re.MULTILINE)
KNOWN_GRADES = ("high", "medium", "ungraded")
#: A whole-design record's walk-table heading and seed pin, as tier2-review.js's renderWalkTable writes them (TOOL-dFairHearing-18).
WALK_HEADING = re.compile(r"^## Walk table — run (\d+) of (\d+), sliced by \S+[ \t]*$", re.MULTILINE)
WALK_SEED = re.compile(r"^walk-seed mode=(\S+) key-sha256=(\S+)[ \t]*$", re.MULTILINE)
#: `review.design-audit.seed`'s values, the graded ones first.
DESIGN_SEEDS = ("reverted-escapes", "synthetic", "none")

# ---- the scouted-seam instance's constant, ported from the grader blob.
CODE_TOKEN = re.compile(r"-{0,2}[A-Za-z_][\w-]*")

HEX40 = re.compile(r"[0-9a-fA-F]{40}")
KIT_DIR = pathlib.Path(__file__).resolve().parent
#: The instances the factory exists for; `check_instances` reds when the table lacks one. `map-replay` joined
#: with TOOL-dTotalRecall-17 S1, `code-replay` with TOOL-dLinkedLibrary-16 S1 and `bug-class-intent` with
#: TOOL-dIndexedDesign-14 S4.
INSTANCE_KEYS = ("review-replay", "scouted-seam", "map-replay", "code-replay", "bug-class-intent")
#: The arm count `run_selftest` must reach, as review_replay.py declares its own. Raised 18 -> 21 by
#: TOOL-dFairHearing-27 S19: its three arms, tag-item, experiment-freeze-spelling and pairing-walk. Raised 21 -> 24
#: by TOOL-dFairHearing-32 S9: replay-subject, experiment-references and held-out-pathspec. Raised 24 -> 25 by
#: TOOL-dFairHearing-37 S5: held-out-tracked. Raised 25 -> 26 by TOOL-dFairHearing-46 S5: stated-shape. Raised 26 -> 29
#: by TOOL-dFairHearing-48 S3, S5: appendix-pipe, appendix-break and proof-pinned. Raised 29 -> 32 by
#: TOOL-dTotalRecall-17 section 7: map-known, map-verdict and map-transcript. Raised 32 -> 33 by TOOL-dTotalRecall-122
#: S4: map-experiment. Raised 33 -> 34 by TOOL-dTotalRecall-123 S3: map-noise. Raised 34 -> 39 by
#: TOOL-dLinkedLibrary-16 S8: code-counts, code-slot, code-verdict, code-unpaired and code-corpus. Raised 39 -> 43 by
#: blind-input, blind-controls and blind-trees of TOOL-dIndexedDesign-5 and blind-keys of TOOL-dIndexedDesign-31. Raised
#: 43 -> 46 by TOOL-dIndexedDesign-14: class-refuses, class-verdict and class-blind.
ARMS_DECLARED = 46


class Refusal(Exception):
    """A population the factory will not score: an unreadable source, a malformed row, a partial pairing."""


def read_raw_output(src, repo="."):
    """The text of a committed raw output: a working-tree path, a 40-hex blob, or `<rev>:<path>`."""
    if not src or src.startswith("-"):
        raise Refusal(f"source {src!r}: a source opening `-` or empty is refused")
    path = pathlib.Path(src)
    if path.is_file():
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            raise Refusal(f"source {src}: unreadable ({exc})") from None
    elif HEX40.fullmatch(src) or len(src.partition(":")[0]) > 1 and ":" in src:
        try:
            proc = subprocess.run(["git", "-C", str(repo), "cat-file", "blob", src], capture_output=True, check=False)
        except OSError as exc:
            raise Refusal(f"object {src}: git could not run ({exc})") from None
        if proc.returncode:
            why = proc.stderr.decode("utf-8", "replace").strip().splitlines()
            raise Refusal(f"object {src}: git cannot read it ({why[0] if why else 'exit ' + str(proc.returncode)})")
        try:
            text = proc.stdout.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise Refusal(f"object {src}: not UTF-8 ({exc})") from None
    else:
        raise Refusal(f"source {src}: no such file, and not a blob id or <rev>:<path>")
    lines = text.splitlines(keepends=True)
    skip = 0
    while skip < len(lines) and lines[skip].startswith("//"):
        skip += 1
    return "".join(lines[skip:])


def derive_paired_cases(case_ids, answers):
    """`(paired, unanswered)`: the ids every variant answered in case order, and each variant's misses.

    `answers` maps each variant, in argument order, to the case ids it answered. Refused: no variant,
    an answer outside the population, a variant that answered nothing, and an empty pairing.
    """
    if not answers:
        raise Refusal("no variant to pair")
    population = set(case_ids)
    unanswered, missed = {}, set()
    for variant, ids in answers.items():
        ids = list(ids)
        foreign = [i for i in ids if i not in population]
        if foreign:
            raise Refusal(f"{variant} answers {', '.join(map(str, foreign))}, outside the population of {len(case_ids)} case(s)")
        if not ids:
            raise Refusal(f"{variant} answered no case of {len(case_ids)}")
        answered = set(ids)
        unanswered[variant] = [c for c in case_ids if c not in answered]
        missed.update(unanswered[variant])
    paired = [c for c in case_ids if c not in missed]
    if not paired:
        raise Refusal(f"empty pairing: no case of {len(case_ids)} is answered by every one of {', '.join(answers)}")
    return paired, unanswered


def render_population(paired, total, unanswered, variant):
    """The head every figure line opens with: the paired population, then this variant's misses."""
    return f"paired {len(paired)} of {total} · {variant} unanswered {', '.join(map(str, unanswered[variant])) or 'none'}"


# ---- the review-replay instance: review_replay.py's scoring core.

def extract_line_ref(text):
    """`(path, line)` from a ref like `a/b.py:12`, `b.py:12-20` or `C:\\x\\b.py:12`, else None."""
    if text is None:
        return None
    s = text.strip().strip("`").replace("\\", "/")
    # A drive prefix keeps its absolute suffix, which check_same_file's endswith rule then matches.
    s = re.sub(r"^[A-Za-z]:/", "/", s)
    while s.startswith("./"):
        s = s[2:]
    m = LINE_REF.match(s)
    return (m.group(1), int(m.group(2))) if m else None


def derive_ref_parts(text):
    """`(path, where)` of a spec ref `<file>:<where>`, the path folded: `\\` to `/`, a drive to `/`, `./` dropped."""
    if text is None:
        return None
    s = text.strip().strip("`").replace("\\", "/")
    s = re.sub(r"^[A-Za-z]:/", "/", s)
    while s.startswith("./"):
        s = s[2:]
    path, sep, where = s.partition(":")
    return (path, where) if sep and path else None


def extract_spec_ordinals(text):
    """`{ordinal: section tag}` of a spec's numbered headings outside a fence, the first of a number binding."""
    tags, out, fence = dict(SPEC_TITLES), {}, ""
    for line in text.split("\n"):
        mark = line.lstrip()[:3]
        if fence:
            fence = "" if mark == fence else fence
        elif mark in ("```", "~~~"):
            fence = mark
        elif (m := SPEC_ORDINAL.match(line)) and m.group(2) in tags:
            out.setdefault(int(m.group(1)), tags[m.group(2)])
    return out


def read_subject_ordinals(pins, repo="."):
    """`{path: {ordinal: tag}}` of the subject specs `pins` names, each `(path, hex)` read by one `git cat-file
    blob`; a blob git cannot read, or that is not UTF-8, leaves its path out, so its numbers read by the canon."""
    out = {}
    for path, blob in dict.fromkeys(pins):
        try:
            proc = subprocess.run(["git", "-C", str(repo), "cat-file", "blob", blob], capture_output=True, check=False)
            if proc.returncode == 0:
                out[path] = extract_spec_ordinals(proc.stdout.decode("utf-8"))
        except (OSError, UnicodeDecodeError):
            continue
    return out


def resolve_ordinals(path, subjects):
    """The ordinals of the subject spec `path` names in `subjects`, or None where none was read."""
    return next((o for p, o in (subjects or {}).items() if check_same_file(p, path)), None)


def extract_section_ref(text, subjects=None):
    """`(path, section tag)` from a spec ref like `x.md:§2 S5`, `C:/r/x.md:section 4`, `x.md:[section.scope] S5`
    or `x.md:AC2`, else None. A number maps through `subjects`, `read_subject_ordinals`' map, and through the
    Tier-2 canon where the subject was not read; one no heading carries keys as itself, `§<n>`."""
    parts = derive_ref_parts(text)
    if parts is None:
        return None
    path, where = parts
    m = SECTION_REF.search(where)
    if m:
        if m.group(2):
            return path, m.group(2).lower()
        ordinals = resolve_ordinals(path, subjects)
        return path, (CANON_ORDINALS if ordinals is None else ordinals).get(int(m.group(1)), f"§{int(m.group(1))}")
    m = ITEM_SECTION.search(where)
    return (path, ITEM_SECTIONS[m.group(1)]) if m else None


def check_canon_read(text, subjects=None):
    """True where `text` is a spec ref whose key came from a number read by the canon, its subject unread."""
    parts = derive_ref_parts(text)
    if parts is None or TAG_REF.search(parts[1]):
        return False
    m = SECTION_REF.search(parts[1])
    return bool(m and m.group(1)) and resolve_ordinals(parts[0], subjects) is None


def extract_tag_ref(text, subjects=None):
    """`(path, key)` from a spec ref: `key` is the first `[tag]` in `<where>`, else the section's tag.

    The section is `extract_section_ref`'s, a `section.<seg>` tag, which `TAG_REF` does not match, its
    tag holding a dot; None when the address names neither. Every key is a string, compared by equality.
    """
    parts = derive_ref_parts(text)
    if parts is None:
        return None
    m = TAG_REF.search(parts[1])
    return (parts[0], m.group(0)) if m else extract_section_ref(text, subjects)


def read_record_kind(text):
    """`spec-audit` or `diff-review` from the first non-blank line's `**Serves:**` binding, else None."""
    first = next((line.strip() for line in text.splitlines() if line.strip()), "")
    for prefix in (SPEC_SERVES_PREFIX, SERVES_PREFIX):
        if first.startswith(prefix):
            return prefix.split()[-1]
    return None


def extract_opening_lines(text, stop):
    """The lines after the first non-blank one, the binding line, and ahead of the first that starts with `stop`, or to the
    end where none does."""
    lines = text.replace("\r\n", "\n").split("\n")
    start = next((i for i, line in enumerate(lines) if line.strip()), len(lines)) + 1
    return lines[start:next((i for i, line in enumerate(lines) if i >= start and line.startswith(stop)), len(lines))]


def extract_subject_pins(text):
    """Every `(path, hex)` pin AFTER the binding line and before the first `## `, one line or one per bullet."""
    return [pin for line in extract_opening_lines(text, "## ") for pin in SUBJECT_PIN.findall(line)]


def extract_range(text):
    """`(base, head)` from the first hex..hex or hex...hex token; a symbolic end matches nothing."""
    m = RANGE.search(text)
    return (m.group(1).lower(), m.group(2).lower()) if m else None


def test_symbolic_range(line):
    """Whether `line` states a range with one end that names a commit and one that is no hex at all, such as `HEAD` or a branch, on
    either side of the dots. No reader can compare it, since such a name moves. A short run of hex is a cut end and no name."""
    return any(re.fullmatch(HEX_END, end) and not re.fullmatch("[0-9a-fA-F]+", name)
               for ends in JOINED.findall(line) for end, name in (ends, ends[::-1]))


def read_report_range(text):
    """The range a review report says it read, a lower-case `(base, head)`, or `none`, or `ambiguous` where it states two, or
    `symbolic` where it states none and `test_symbolic_range` finds one that names an end, such as `HEAD` (DEPL-dShippedRelease-112).

    Read from the opening alone, the lines between the binding line and the first `## Verdict:`, so a range the body quotes
    is never the report's, and by the `RANGE` token whatever the label beside it (DEPL-dShippedRelease-109). One range
    written in two lengths is one, answered by its longest ends. Each end is compared on its own, so two spellings that
    each cut another end are one range too, answered whole though neither wrote it whole (DEPL-dShippedRelease-132).
    Two ranges stay `ambiguous`, one that shares an end with the other included, and none of them is picked.
    """
    opening = extract_opening_lines(text, "## Verdict:")
    pairs = {(base.lower(), head.lower()) for line in opening for base, head in RANGE.findall(line)}
    if not pairs:
        return "symbolic" if any(test_symbolic_range(line) for line in opening) else "none"
    whole = tuple(max(ends, key=len) for ends in zip(*pairs))
    return whole if all(end.startswith(cut) for pair in pairs for end, cut in zip(whole, pair)) else "ambiguous"


def extract_stated_count(text):
    """The `review-shape` line's count, else the first number after the word `confirmed`, from before any appendix."""
    head = text.split(APPENDIX_HEADING, 1)[0]
    m = SHAPE_STATED.search(head) or STATED.search(head)
    return int(m.group(1)) if m else None


def read_shape_confirmed(text):
    """How many confirmed findings a report's own `review-shape … at=synth …` line states, an integer, or `-` where that line has no
    count; None where the report holds no such line (DEPL-dShippedRelease-117).

    The synthesis copies the line whole and alone, right above the appendix. So only a `SHAPE_SYNTH` line is read, the last one above
    the appendix's heading: one of an earlier stage, or one that a finding quotes in its prose, states no count of this report.
    WHAT IT DOES NOT CHECK: that a line which is respelled, or stands under that heading, was meant as this one. It reads as none.
    """
    stated = None
    for line in text.replace("\r\n", "\n").split("\n"):
        if line.strip() == APPENDIX_HEADING:
            break
        found = SHAPE_SYNTH.match(line)
        stated = found.group(1) if found else stated
    return stated if stated in (None, "-") else int(stated)


def read_appendix_table(text):
    """EVERY row of the appendix as a dict keyed by header name, whatever its verdict, and an error or None.

    The one read of that table: `parse_appendix_rows` filters it, and `review_replay.py --facts` prints it.
    The error opens on its kind, `no-appendix` or `malformed`: no heading or no table under it, or a
    missing column, no separator line under the header (DEPL-dShippedRelease-143), a row whose cell count differs
    from the header's and a row below the end of the table (DEPL-dShippedRelease-137). The line under the header
    is no row and is left out, so it has to be that separator: a finding there would be left out in its place.
    The table ends at its first line that opens on no bar, and from there to the end of the report a line that
    opens or closes on a bar is a row that has no place. No count is asked for here.
    Cell encoding inverted: `\\|` is a literal bar, and a cell reading `-` is an absent value.
    Rows split on a newline ONLY: `splitlines` also breaks on U+2028, `\\x85` and others a cell may
    carry, and one cut row ends the table.
    WHAT IT DOES NOT CHECK: that the separator is as wide as the header, which loses no row. A last row that lost BOTH its
    edge bars, which reads as a sentence that holds bars and is left out. A row that left nothing behind.
    """
    lines = text.replace("\r\n", "\n").split("\n")
    starts = [i for i, line in enumerate(lines) if line.strip() == APPENDIX_HEADING]
    if not starts:
        return None, "no-appendix: no `" + APPENDIX_HEADING + "` heading"
    table, ended, stray = [], False, None
    for at, line in enumerate(lines[starts[0] + 1:], starts[0] + 2):
        parts = CELL_SPLIT.split(line.strip())
        if not ended and line.strip().startswith("|"):
            table.append([c.strip().replace("\\|", "|") for c in parts[1:-1]])
        elif table:
            ended = True
            if stray is None and len(parts) > 1 and "" in (parts[0], parts[-1]):
                stray = at
    if len(table) < 2 and stray is None:
        return None, "no-appendix: the heading carries no table"
    header = table[0]
    for col in ("id", "lens", "ref", "verdict"):
        if col not in header:
            return None, f"malformed: the appendix has no `{col}` column"
    # A header alone, cut off from its rows, has no such line to test: its first row below is the error.
    if len(table) > 1 and not (table[1] and all(SEPARATOR_CELL.fullmatch(cell) for cell in table[1])):
        return None, "malformed: the appendix has no separator line"
    for cells in table[2:]:
        if len(cells) != len(header):
            row = dict(zip(header, cells)).get("id", "?")
            return None, f"malformed: row {row} holds {len(cells)} cells against {len(header)} columns"
    if stray is not None:
        return None, f"malformed: line {stray} is a row below the end of the table"
    return [{h: (None if c == "-" else c) for h, c in zip(header, cells)} for cells in table[2:]], None


def parse_appendix_rows(text):
    """The CONFIRMED rows of `read_appendix_table`, and an error or None: its own, or a confirmed-row count that
    is not stated or differs from the stated one."""
    rows, err = read_appendix_table(text)
    if err:
        return None, err
    confirmed = [r for r in rows if r.get("verdict") == "confirmed"]
    stated = extract_stated_count(text)
    if stated is None:
        return None, "no-count: no stated confirmed count"
    if len(confirmed) != stated:
        return None, f"liveness: {len(confirmed)} confirmed appendix row(s) against a stated confirmed count of {stated}"
    return confirmed, None


def parse_record_findings(text, mode="diff-review", subjects=None):
    """A past record's known set: `({items, range, stated, unit, subjects}, None)` or `(None, error)`.

    Each item is `{id, path, line}`, path and line None when the item is UNSCORABLE; in `spec-audit`
    mode `line` holds the `[tag]` or the SECTION's tag, a number read through `subjects`. `unit` names what
    one item is: `raw-finding` from an appendix, `adjudicated-item` from a legacy table. An appendix item
    also carries its `lens`.
    """
    spec = mode == "spec-audit"
    read_ref = (lambda ref: extract_tag_ref(ref, subjects)) if spec else extract_line_ref
    rng = None if spec else extract_range(text)
    # Spec mode has no legacy fallback: a missing appendix is refused by parse_appendix_rows.
    if spec or APPENDIX_HEADING in text:
        unit = "raw-finding"
        rows, err = parse_appendix_rows(text)
        if err:
            return None, err
        stated = len(rows)
        items = []
        for r in rows:
            loc = read_ref(r.get("ref"))
            items.append({"id": r.get("id") or "?", "lens": r.get("lens") or "-", "ref": r.get("ref"),
                          "path": loc and loc[0], "line": loc and loc[1]})
    else:
        unit = "adjudicated-item"
        stated = extract_stated_count(text)
        if stated is None:
            return None, "no-count: no stated confirmed count"
        items, raw = [], set()
        for line in text.splitlines():
            if not line.strip().startswith("|"):
                continue
            cells = [c.strip() for c in CELL_SPLIT.split(line.strip())[1:-1]]
            if (len(cells) < 3 or not ITEM_ID.fullmatch(cells[0]) or not SEVERITY.fullmatch(cells[1])
                    or not RAW_IDS.fullmatch(cells[-1])):
                continue
            raw.update(int(n) for n in re.findall(r"\d+", cells[-1]))
            loc = next((ref for ref in map(extract_line_ref, BACKTICKED.findall(line)) if ref), None)
            items.append({"id": cells[0], "path": loc and loc[0], "line": loc and loc[1]})
        if len(raw) != stated:
            return None, f"liveness: the item rows' raw ids union to {len(raw)} against a stated confirmed count of {stated}"
    where = "section" if spec else "line"
    if not any(i["path"] for i in items):
        return None, f"no-scorable: {len(items)} item(s), none with a file-and-{where} location"
    if rng is None and not spec:
        return None, "no-range: no hex..hex range token"
    return {"items": items, "range": rng, "stated": stated, "unit": unit,
            "subjects": extract_subject_pins(text) if spec else None}, None


def parse_candidates(text, mode="diff-review", subjects=None):
    """A report's confirmed appendix rows as candidates `{lens, ref, path, line}`: `(list, None)` or `(None, error)`.
    In `spec-audit` mode a section number is read through `subjects`, as the known side's is.

    The ONE row-to-candidate mapping, called by `main` and the self-test alike. Refused when confirmed
    rows exist and none names a file and line (a section, in `spec-audit` mode): a ref shape the
    parser cannot read would otherwise score every candidate as a miss and print a recall of zero at
    exit 0. Refused `kind-mismatch` when the report opens with the OTHER kind's binding.
    """
    kind = read_record_kind(text)
    if kind and kind != mode:
        return None, f"kind-mismatch: the known record is {mode} and the candidate opens with the {kind} binding"
    rows, err = parse_appendix_rows(text)
    if err:
        return None, err
    spec = mode == "spec-audit"
    read_ref = (lambda ref: extract_tag_ref(ref, subjects)) if spec else extract_line_ref
    candidates = []
    for r in rows:
        loc = read_ref(r.get("ref"))
        candidates.append({"lens": r.get("lens"), "ref": r.get("ref") or "-", "path": loc and loc[0], "line": loc and loc[1]})
    if candidates and not any(c["path"] for c in candidates):
        return None, f"no-scorable: {len(candidates)} confirmed row(s), none with a file-and-{'section' if spec else 'line'} ref"
    return candidates, None


def check_same_file(a, b):
    """Equal, or one ends with `/` plus the other (the basename ceiling in review_replay.py's docstring)."""
    return a == b or a.endswith("/" + b) or b.endswith("/" + a)


def measure_recall(items, candidates, window):
    """Match every scorable known item against the candidates; returns the score as a dict.

    At window 0 a match is EQUALITY, never a subtraction, so a `[tag]` key is compared and never
    subtracted from a section.
    """
    scorable = [it for it in items if it["path"]]
    pairs = [(i, j) for i, it in enumerate(scorable) for j, c in enumerate(candidates)
             if c["path"] and check_same_file(it["path"], c["path"])
             and (it["line"] == c["line"] if window == 0 else abs(it["line"] - c["line"]) <= window)]
    first_hit = {}
    for i, j in pairs:
        first_hit.setdefault(i, j)
    hit_candidates = {j for _, j in pairs}
    lenses = {}
    for j, c in enumerate(candidates):
        tally = lenses.setdefault(c["lens"] or "-", [0, 0])
        tally[0] += 1
        tally[1] += j in hit_candidates
    return {
        "matched": [(scorable[i], candidates[j]) for i, j in sorted(first_hit.items())],
        "missed": [it for i, it in enumerate(scorable) if i not in first_hit],
        "unscorable": [it for it in items if not it["path"]],
        "candidate_only": [c for j, c in enumerate(candidates) if j not in hit_candidates],
        "lenses": lenses,
        "scorable": len(scorable),
    }


def measure_replay(known_text, cand_text, window, repo=None):
    """Two texts to a score: `({mode, known, candidates, window, score, canon}, None)` or `(None, (side, error))`.

    The ONE known-to-score path, called by `main` and the self-test alike. The mode is the known
    record's binding, `diff-review` when it states none; `spec-audit` forces the window to 0, so a
    match is the same file and the same section whatever `--window` said. `side` is `known` or
    `candidate`. With `repo`, a spec audit's section numbers map through its subject specs' headings, each
    at the blob the known record pins; `canon` lists the refs whose subject was not read, their numbers
    then the Tier-2 canon's.
    """
    mode = read_record_kind(known_text) or "diff-review"
    subjects = read_subject_ordinals(extract_subject_pins(known_text), repo) if mode == "spec-audit" and repo else None
    known, err = parse_record_findings(known_text, mode, subjects)
    if err:
        return None, ("known", err)
    candidates, err = parse_candidates(cand_text, mode, subjects)
    if err:
        return None, ("candidate", err)
    if mode == "spec-audit":
        window = 0
    refs = [i["ref"] for i in (*known["items"], *candidates)] if mode == "spec-audit" else []
    return {"mode": mode, "known": known, "candidates": candidates, "window": window,
            "canon": list(dict.fromkeys(r for r in refs if check_canon_read(r, subjects))),
            "score": measure_recall(known["items"], candidates, window)}, None


# ---- the review-replay instance's known set and adjudicated matches (TOOL-dFairHearing-1 S2, S3).

def read_table(text, header):
    """The cell lists of the rows of the first markdown table whose header row is `header`, else None.

    Cells split as the appendix's are, `\\|` a literal bar; a separator row is skipped and the table
    ends at its first non-table line.
    """
    rows, inside = [], False
    for line in text.replace("\r\n", "\n").split("\n"):
        s = line.strip()
        cells = [c.strip().replace("\\|", "|") for c in CELL_SPLIT.split(s)[1:-1]] if s.startswith("|") else None
        if not inside:
            inside = cells == list(header)
        elif cells is None:
            break
        elif not all(set(c) <= set("-: ") for c in cells):
            rows.append(cells)
    return rows if inside else None


def parse_known_set(text):
    """A known-set file: `{rows, reviewed, escaped, high}`, each row `{id, tag, address, path, line, record, grade, escaped}`.

    Refused: no `**Population:**` line, no `| tag | address | grade | escaped |` table, a row count or
    a partition count (escaped `no`, escaped `yes`, `high` among the reviewed) differing from that
    line, a repeated tag, a grade or flag outside its set, and an address `extract_tag_ref` cannot read
    as `<record path>:[<tag>]`. `path` and `line` are the address's record and tag and `record` the
    record it names, so `derive_replay_evidence` reads a row as any review-replay case.
    """
    m = POPULATION.search(text)
    if not m:
        raise Refusal("known set: no `**Population:** <n> · reviewed <n> · escaped <n> · high <n>` line")
    total, reviewed, escaped, high = map(int, m.groups())
    table = read_table(text, ("tag", "address", "grade", "escaped"))
    if table is None:
        raise Refusal("known set: no `| tag | address | grade | escaped |` table")
    rows, seen = [], set()
    for cells in table:
        if len(cells) != 4:
            raise Refusal(f"known set: row {cells!r} has {len(cells)} cells, not 4")
        tag, address, grade, flag = cells
        if tag in seen:
            raise Refusal(f"known set: tag {tag} is repeated")
        seen.add(tag)
        if grade not in KNOWN_GRADES or flag not in ("yes", "no"):
            raise Refusal(f"known set: row {tag} reads grade {grade!r} and escaped {flag!r}; "
                          f"a grade is one of {', '.join(KNOWN_GRADES)} and escaped is yes or no")
        ref = extract_tag_ref(address)
        if ref is None or not TAG_REF.fullmatch(ref[1]):
            raise Refusal(f"known set: row {tag}'s address {address!r} is not `<record path>:[<tag>]`")
        rows.append({"id": tag, "tag": tag, "address": address, "path": ref[0], "line": ref[1], "record": ref[0],
                     "grade": grade, "escaped": flag == "yes"})
    counts = {"rows": (len(rows), total), "reviewed": (sum(not r["escaped"] for r in rows), reviewed),
              "escaped": (sum(r["escaped"] for r in rows), escaped),
              "high": (sum(r["grade"] == "high" and not r["escaped"] for r in rows), high)}
    off = [f"{k} {got} against the population line's {want}" for k, (got, want) in counts.items() if got != want]
    if off:
        raise Refusal("known set: " + "; ".join(off))
    return {"rows": rows, "reviewed": reviewed, "escaped": escaped, "high": high}


def read_matched_list(text):
    """An adjudicated matched list: `(adjudicator, [(candidate id, tag), ...])` in file order.

    Refused: no `**Adjudicator:**` line, no `| candidate | tag |` table, and a row other than one
    candidate id and one tag.
    """
    m = ADJUDICATOR.search(text)
    if not m:
        raise Refusal("matched list: no `**Adjudicator:** <who>` line")
    table = read_table(text, ("candidate", "tag"))
    if table is None:
        raise Refusal("matched list: no `| candidate | tag |` table")
    bad = next((c for c in table if len(c) != 2 or not all(c)), None)
    if bad is not None:
        raise Refusal(f"matched list: row {bad!r} is not one candidate id and one tag")
    return m.group(1), [(c[0], c[1]) for c in table]


def measure_known_set(known, cand_text, pairs=None):
    """A known set against a candidate report: `{address}`, and with adjudicated `pairs` also `{matched, figures}`.

    `address` is each `(row, candidate)` whose confirmed ref `extract_tag_ref` keys at the row's record
    and tag: the adjudicator's candidates, never a score. A pair counts only when its candidate is a
    confirmed appendix row whose ref cites the row's `[tag]` anywhere at the row's record, else the
    pair is refused by name; a tag counts once however many pairs name it. `figures` is
    `(name, k, n)` for reviewed, escaped and high-among-reviewed.
    """
    rows, err = parse_appendix_rows(cand_text)
    if err:
        raise Refusal(f"candidate: {err}")
    keys = [(c, extract_tag_ref(c.get("ref"))) for c in rows]
    address = [(r, c) for r in known["rows"] for c, k in keys
               if k is not None and check_same_file(k[0], r["path"]) and k[1] == r["line"]]
    if pairs is None:
        return {"address": address}
    by_tag, by_id = {r["tag"]: r for r in known["rows"]}, {c.get("id"): c for c in rows}
    matched = {}
    for cid, tag in pairs:
        row, cand = by_tag.get(tag), by_id.get(cid)
        if row is None:
            raise Refusal(f"pair {cid} {tag}: {tag} is no row of the known set")
        if cand is None:
            raise Refusal(f"pair {cid} {tag}: {cid} is no confirmed appendix row of the candidate")
        parts = derive_ref_parts(cand.get("ref"))
        if not parts or not check_same_file(parts[0], row["path"]) or row["line"] not in TAG_REF.findall(parts[1]):
            raise Refusal(f"pair {cid} {tag}: the candidate's ref {cand.get('ref')!r} cites no {row['line']} of {row['path']}")
        matched.setdefault(tag, []).append(cid)
    hit = [r for r in known["rows"] if r["tag"] in matched]
    return {"address": address, "matched": matched, "figures": [
        ("reviewed", sum(not r["escaped"] for r in hit), known["reviewed"]),
        ("escaped", sum(r["escaped"] for r in hit), known["escaped"]),
        ("high", sum(r["grade"] == "high" and not r["escaped"] for r in hit), known["high"])]}


def measure_design_recall(records, plants, seed, key_sha):
    """A whole-design walk's recall on a seeded key (TOOL-dFairHearing-18 S7): `(lines, ok)`, or Refusal.

    `records` is `[(src, text)]`, one review record per run; `plants` the known-set rows `parse_known_set`
    reads off the key; `key_sha` the SHA-256 over the key's bytes, which every record's `walk-seed` pins.
    Each run's confirmed appendix rows are candidates through `parse_candidates`, scored by `measure_recall`
    at window 0, so a plant counts once per run. `ok` is false when a run finds under two thirds of the
    plants or, with two runs or more, the union under five sixths: the audit's bar of eight of twelve a run
    and ten of twelve together, as fractions so a key of another size grades alike (spec section 8 F5).
    """
    if seed not in DESIGN_SEEDS[:2]:
        raise Refusal(f"--seed {seed!r}: recall is graded under {' or '.join(DESIGN_SEEDS[:2])} alone")
    escaped = seed == "reverted-escapes"
    off = next((p for p in plants if p["escaped"] != escaped), None)
    if off is not None:
        raise Refusal(f"plant {off['tag']}: escaped {'yes' if off['escaped'] else 'no'}, and every plant under --seed {seed} "
                      f"reads escaped {'yes' if escaped else 'no'}")
    if not plants:
        raise Refusal("the key holds no plant, so no recall can be graded")
    runs, total = {}, None
    for src, text in records:
        head, pin = WALK_HEADING.search(text), WALK_SEED.search(text)
        if not head or not pin:
            raise Refusal(f"record {src}: no `## Walk table — run <r> of <runs>` heading or no `walk-seed` line")
        r, n = int(head.group(1)), int(head.group(2))
        if total is not None and n != total:
            raise Refusal(f"record {src}: run {r} of {n}, where an earlier record reads of {total}: the records disagree on runs")
        total = n
        if pin.group(1) != seed:
            raise Refusal(f"record {src}: walk-seed mode={pin.group(1)}, not --seed {seed}")
        if pin.group(2) != key_sha:
            raise Refusal(f"record {src}: walk-seed pins key-sha256={pin.group(2)}, and the key's SHA-256 over its bytes is "
                          f"{key_sha}: the key moved since the walk")
        if not 1 <= r <= n:
            raise Refusal(f"record {src}: run {r} of {n} is outside 1 to {n}")
        if r in runs:
            raise Refusal(f"run {r} is repeated: {runs[r][0]} and {src}")
        cands, err = parse_candidates(text, "spec-audit")
        if err:
            raise Refusal(f"record {src}: {err}")
        loose = next((c for c in cands if not c["path"]), None)
        if loose is not None:
            raise Refusal(f"record {src}: unscorable — the confirmed ref {loose['ref']!r} names no file and key")
        runs[r] = (src, cands)
    if total is None:
        raise Refusal("no record: hand one review record per run")
    missing = [r for r in range(1, total + 1) if r not in runs]
    if missing:
        raise Refusal(f"run(s) {', '.join(map(str, missing))} of {total} missing: hand one record per run")
    n, ok, union = len(plants), True, set()
    lines = [f"design-recall · seed {seed} · key-sha256 {key_sha} · {n} plant(s) · {total} run(s)"]

    def render_row(name, hit, bar):
        missed = [p["tag"] for p in plants if p["tag"] not in hit]
        return f"{name}: {len(hit)} of {n} · missed {', '.join(missed) or 'none'} · bar {bar}"
    for r in sorted(runs):
        hit = {it["tag"] for it, _ in measure_recall(plants, runs[r][1], 0)["matched"]}
        union |= hit
        under = len(hit) * 3 < 2 * n
        ok = ok and not under
        lines.append(render_row(f"run {r}", hit, "2/3 " + ("UNDER" if under else "met")))
    under = total >= 2 and len(union) * 6 < 5 * n
    lines.append(render_row("union", union, ("5/6 " + ("UNDER" if under else "met")) if total >= 2 else "not applied to one run"))
    return lines, ok and not under


# ---- the scouted-seam instance: aScoutedSeam's grader, ported from blob a0389611 at b0fe68f30.

def derive_path_key(p):
    return (p or "").replace(chr(92), "/").strip().lstrip("./").lower()


def extract_code_tokens(symbol):
    return [t.lower() for t in CODE_TOKEN.findall(symbol or "")
            if len(t) >= 3 and (re.search(r"[A-Z_-]", t) or (symbol or "").strip() == t)]


def check_path_match(a, b):
    a, b = derive_path_key(a), derive_path_key(b)
    return bool(a and b) and (a.endswith(b) or b.endswith(a))


def check_hit(gt, seam):
    if not check_path_match(gt["path"], seam.get("path")):
        return False
    toks = extract_code_tokens(gt.get("symbol"))
    lead = CODE_TOKEN.match((gt.get("symbol") or "").strip())
    if not toks or not lead or lead.group(0).lower() not in toks:
        return True
    text = ((seam.get("symbol") or "") + " " + (seam.get("how") or "")).lower()
    return any(t in text for t in toks)


def check_case(case, res, k=None):
    """One case's verdict: items hit, the primary's rank and binding, SOLVED, and decoy MUSTs.

    A decoy matches on its path AND its symbol, because one file can hold the right seam and the
    wrong one: `resolveEntryImage` and `imageField` share a file in adopter ic (grader blob a0389611).
    """
    seams = (res or {}).get("seams") or []
    rows = []
    for g in case.get("ground_truth") or []:
        best = next(((s.get("rank", si + 1), s.get("binding")) for si, s in enumerate(seams)
                     if check_hit(g, s)), None)
        rows.append({"rank": best[0] if best else None, "binding": best[1] if best else None})
    decoys = case.get("decoys") or []
    false_must = [s for s in seams if s.get("binding") == "MUST" and any(check_hit(d, s) for d in decoys)]
    solved = (bool(rows) and rows[0]["rank"] is not None and rows[0]["binding"] in ("MUST", "SHOULD")
              and (k is None or rows[0]["rank"] <= k))
    return {"id": case["id"], "point": case.get("point"), "n_gt": len(rows),
            "hit": sum(1 for r in rows if r["rank"] is not None), "solved": solved,
            "primary_rank": rows[0]["rank"] if rows else None, "n_seams": len(seams),
            "n_must": sum(1 for s in seams if s.get("binding") == "MUST"), "false_must": len(false_must)}


def read_case_list(src, repo="."):
    """A cases file through `read_raw_output`: a non-empty JSON list of cases, each carrying an `id`."""
    try:
        cases = json.loads(read_raw_output(src, repo))
    except ValueError as exc:
        raise Refusal(f"source {src}: not JSON ({exc})") from None
    if not isinstance(cases, list) or not cases or not all(isinstance(c, dict) and "id" in c for c in cases):
        raise Refusal(f"source {src}: not a non-empty list of cases each carrying an `id`")
    return cases


def read_scouted_population(cases_src, results_src, repo="."):
    """`(corpus, results)` from the cases file and the results file, each through `read_raw_output`."""
    corpus = read_case_list(cases_src, repo)
    try:
        results = json.loads(read_raw_output(results_src, repo))
    except ValueError as exc:
        raise Refusal(f"source {results_src}: not JSON ({exc})") from None
    if not isinstance(results, dict):
        raise Refusal(f"source {results_src}: not an object of arms")
    return corpus, results


def read_arm_rows(results, arm):
    """One arm's rows by case id; refused when the results carry no such arm."""
    rows = results.get(arm)
    if arm == "judge" or not isinstance(rows, dict):
        raise Refusal(f"no arm {arm!r} in the results")
    return rows


def read_seam_row(arm, cid, row):
    """A result row, refused naming the arm and the case when it carries no `seams` list."""
    if not isinstance(row, dict) or not isinstance(row.get("seams"), list):
        raise Refusal(f"arm {arm} case {cid}: the result row carries no `seams` list")
    return row


def read_judge_cell(arm, cid, cell):
    """A judged cell, refused naming the arm and the case when it lacks `primary` or `covered`."""
    if not isinstance(cell, dict) or "primary" not in cell or "covered" not in cell:
        raise Refusal(f"judged arm {arm} case {cid}: the cell carries no `primary` and `covered`")
    return cell


def measure_scouted_grade(corpus, results, arm, k=None):
    """`grade`: per-case rows and the arm's total, over the cases it answered."""
    ids = [c["id"] for c in corpus]
    by_id = {c["id"]: c for c in corpus}
    rows = read_arm_rows(results, arm)
    paired, unanswered = derive_paired_cases(ids, {arm: list(rows)})
    graded = [check_case(by_id[cid], read_seam_row(arm, cid, rows[cid]), k) for cid in paired]
    lines = [f"{g['id']:<34} {g['point']:<9} gt {g['hit']}/{g['n_gt']} solved={str(g['solved'])[0]} "
             f"prim={g['primary_rank']} seams={g['n_seams']} must={g['n_must']} decoyMUST={g['false_must']}" for g in graded]
    pos = [g for g in graded if g["n_gt"]]
    lines.append(f"{render_population(paired, len(ids), unanswered, arm)} · positives {len(pos)} solved "
                 f"{sum(g['solved'] for g in pos)} · items {sum(g['hit'] for g in pos)}/{sum(g['n_gt'] for g in pos)} · "
                 f"controls {len(graded) - len(pos)} decoy MUSTs {sum(g['false_must'] for g in graded)} · "
                 f"graded {len(graded)} of {len(corpus)}")
    return lines


def measure_scouted_compare(corpus, results, arms):
    """`compare`: the arms side by side over the cases every one of them answered."""
    ids = [c["id"] for c in corpus]
    by_id = {c["id"]: c for c in corpus}
    arm_rows = {a: read_arm_rows(results, a) for a in arms}
    paired, unanswered = derive_paired_cases(ids, {a: list(rows) for a, rows in arm_rows.items()})
    tot = {a: [0, 0, 0, 0, 0, 0] for a in arm_rows}
    lines = []
    for cid in paired:
        cells = []
        for a, rows in arm_rows.items():
            g = check_case(by_id[cid], read_seam_row(a, cid, rows[cid]))
            for i, v in enumerate((g["solved"], g["hit"], g["n_gt"], g["n_seams"], g["n_must"], g["false_must"])):
                tot[a][i] += v
            prim = "-" if g["primary_rank"] is None else g["primary_rank"]
            cells.append(f"{prim:>3} {g['hit']}/{g['n_gt']} m{g['n_must']}")
        lines.append(f"{cid:<34}" + "".join(f"{x:>16}" for x in cells))
    pos = sum(1 for cid in paired if by_id[cid].get("ground_truth"))
    lines.append(f"common {len(paired)} ({pos} positive)")
    for a, t in tot.items():
        lines.append(f"{render_population(paired, len(ids), unanswered, a)} · solved {t[0]}/{pos} · items {t[1]}/{t[2]} · "
                     f"seams {t[3]} · MUST {t[4]} · decoy MUST {t[5]}")
    return lines


def measure_scouted_judged(corpus, results, arms):
    """`judged`: the judge's semantic reading over the cases it read for every arm; `a+b` is a union."""
    ids = [c["id"] for c in corpus]
    by_id = {c["id"]: c for c in corpus}
    judge = results.get("judge")
    if not isinstance(judge, dict):
        raise Refusal("the results carry no `judge` verdicts")
    answers = {}
    for a in arms:
        parts = a.split("+")
        absent = [p for p in parts if not isinstance(judge.get(p), dict)]
        if absent:
            raise Refusal(f"no judged arm {', '.join(absent)} in the results")
        # A union answers a case when every part was judged on it: a pairing, so it goes through the one pairer.
        answers[a] = derive_paired_cases(ids, {p: list(judge[p]) for p in parts})[0]
    paired, unanswered = derive_paired_cases(ids, answers)

    def derive_judged_cell(arm, cid):
        vs = [read_judge_cell(p, cid, judge[p][cid]) for p in arm.split("+")]
        return {"primary": any(v.get("primary") for v in vs),
                "covered": set().union(*[set(v.get("covered") or []) for v in vs]),
                "wrong": sum(len(v.get("wrong") or []) for v in vs),
                "extra": sum(v.get("valid_extra") or 0 for v in vs),
                "score": max(v.get("score") or 0 for v in vs)}

    pos = [cid for cid in paired if by_id[cid].get("ground_truth")]
    lines = [f"judged common {len(paired)} ({len(pos)} positive)"]
    for a in arms:
        cs = [derive_judged_cell(a, cid) for cid in pos]
        ctl = [derive_judged_cell(a, cid) for cid in paired if not by_id[cid].get("ground_truth")]
        mean = f"{statistics.mean(x['score'] for x in cs):.2f}" if cs else "-"
        lines.append(f"{render_population(paired, len(ids), unanswered, a)} · primary {sum(x['primary'] for x in cs)}/{len(pos)} · "
                     f"items {sum(len(x['covered']) for x in cs)}/{sum(len(by_id[cid]['ground_truth']) for cid in pos)} · "
                     f"wrong MUST {sum(x['wrong'] for x in cs + ctl)} · valid extra {sum(x['extra'] for x in cs)} · "
                     f"mean score {mean}")
    return lines


# ---- the experiment shape (TOOL-dFairHearing-14): the method's rules, enforced where committed outputs show them.
ARM_KEYS = {"name", "base", "settings", "dispatched"}
#: The union's sets, as the manifest spells them and as the figure line prints them.
UNION_SETS = {"tuning": "tuning", "heldOut": "held-out"}


def derive_scouted_evidence(case):
    """A scouted-seam case's objective evidence: its `sha`, then each ground-truth item's `path` and `why`; empty when any is missing."""
    items = case.get("ground_truth") or []
    if not case.get("sha") or not isinstance(items, list):
        return []
    if not all(isinstance(g, dict) and g.get("path") and g.get("why") for g in items):
        return []
    return [str(case["sha"])] + [f"{g['path']}: {g['why']}" for g in items]


#: Every key of a scouted-seam case a scout may see (TOOL-dIndexedDesign-31 S1); `slug` alone may be absent.
SCOUTED_SEAM_INPUT_KEYS = ("prompt", "repo", "sha_before", "slug")


def derive_scouted_seam_input(case):
    """What a scouted-seam case hands a scout: the keys SCOUTED_SEAM_INPUT_KEYS names, in its order, and nothing
    else, so a key added to a case file is withheld until that tuple names it. A required key refuses where it is
    absent or holds anything but a string with a character other than white space (TOOL-dIndexedDesign-46 S16)."""
    bad = next((k for k in SCOUTED_SEAM_INPUT_KEYS if k != "slug" and not (isinstance(case.get(k), str) and case[k].strip())), None)
    if bad is not None:
        raise Refusal(f"case {case['id']}: " + (f"no `{bad}`" if bad not in case else f"`{bad}` holds {case[bad]!r}, no non-empty string")
                      + ", a key every scouted-seam scout is handed")
    return {k: case[k] for k in SCOUTED_SEAM_INPUT_KEYS if k in case}


def derive_replay_evidence(case):
    """A review-replay case's evidence, read in unit 23 S4's terms (TOOL-dFairHearing-32 S11); empty when it has none.

    A RUN-CASE, one review run of one subject record, carries `subject`: its report's `Reviewed:` pins as
    `<path>@<blob>`, else a diff review's `<base>..<head>` range, and that list is its evidence. A KNOWN-SET
    row, the half of the case it is scored against, is its address and the record it came from (spec 1
    S2). `measure_replay_experiment` asks this hook of every known row, then of every run-case.
    """
    if "subject" in case:
        return list(case["subject"])
    return [f"{case['path']}:{case['line']}", case["record"]] if case.get("path") and case.get("record") else []


def check_case_evidence(instance, cases):
    """Refused naming the first case whose instance's `case_evidence` hook returns nothing."""
    hook = INSTANCES[instance]["case_evidence"]
    bare = next((c["id"] for c in cases if not hook(c)), None)
    if bare is not None:
        raise Refusal(f"case {bare}: `case_evidence` returns nothing for it under {instance}, so it carries no objective evidence to grade")


def check_held_out_frozen(path, tuning_ids, repo="."):
    """`(line, cases)`: the freeze line and the held-out cases.

    The path is normalised once, to its repo-relative POSIX form through `git ls-files --full-name`, before
    any `<rev>:<path>` read, and any git call exiting non-zero refuses naming the call and its stderr, its
    stdout never compared (TOOL-dFairHearing-27 S7).
    Refused: a path opening `-` or outside the repository; one whose literal `git ls-files` lists other than
    exactly its own path, which a directory, a glob and an untracked path all do (TOOL-dFairHearing-32 S31);
    one not a working-tree file; a shallow history,
    whose boundary commit lists every file; a history of other than exactly one commit, read by ONE
    `git log --format=%H` with argv; working-tree bytes whose `git hash-object` (the checkout's filters
    applied, so a CRLF checkout of an LF blob agrees) differ from the freeze's blob; and an id that is
    also a tuning case's. "Never read to change a prompt" is printed as recorded: no committed output shows it.
    """
    if not path or not isinstance(path, str) or path.startswith("-"):
        raise Refusal(f"heldOut {path!r}: a path opening `-` or empty is refused")
    try:
        top = subprocess.run(["git", "-C", str(repo), "rev-parse", "--show-toplevel"], capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
    except OSError as exc:
        raise Refusal(f"heldOut {path}: git could not run ({exc})") from None
    if top.returncode:
        raise Refusal(f"heldOut {path}: {repo} is not a git checkout, so no freeze can be read")
    root = pathlib.Path(top.stdout.strip()).resolve()
    try:
        rel = pathlib.Path(path).resolve().relative_to(root).as_posix()
    except ValueError:
        raise Refusal(f"heldOut {path}: outside the repository {root.as_posix()}") from None

    def read_git(*argv):
        """One git call's stdout; a non-zero exit refuses naming the call and its stderr, its stdout never read."""
        proc = subprocess.run(["git", "-C", str(root), *argv], capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
        if proc.returncode:
            raise Refusal(f"heldOut {path}: `git {' '.join(argv)}` exited {proc.returncode}: {proc.stderr.strip() or 'no stderr'}")
        return proc.stdout.strip()

    # TOOL-dFairHearing-27 S7: the path is normalised ONCE, through git, before any `<rev>:<path>` read, so a
    # backslashed or an absolute spelling reads the same blob as the repo-relative POSIX one.
    # TOOL-dFairHearing-32 S31: exactly ONE line, and it is the path's own: a directory lists every file under
    # it and a glob what it matches, so a first line taken would check a file other than the one named.
    # `--literal-pathspecs` is git's own option, so it stands before the verb, where git reads it.
    listed = read_git("--literal-pathspecs", "ls-files", "--full-name", "--", str(pathlib.Path(path).resolve())).splitlines()
    if listed != [rel]:
        raise Refusal(f"heldOut {path}: `git ls-files` lists {len(listed)} line(s) for it, not the one line {rel}, "
                      "so it names no single tracked file to read a freeze from")
    if not pathlib.Path(path).is_file():
        raise Refusal(f"heldOut {path}: not a working-tree file")
    shallow = read_git("rev-parse", "--is-shallow-repository")
    if shallow != "false":
        raise Refusal(f"heldOut {rel}: `git rev-parse --is-shallow-repository` printed {shallow!r}, not 'false': "
                      "a shallow history cannot show a freeze, since its boundary commit lists every file")
    shas = read_git("log", "--format=%H", "--", rel).split()
    if not shas:
        raise Refusal(f"heldOut {rel}: no commit in its history, so it was never frozen")
    if len(shas) > 1:
        raise Refusal(f"heldOut {rel}: {len(shas)} commits, frozen at {shas[-1]} and changed after it at {', '.join(reversed(shas[:-1]))}")
    work, blob = read_git("hash-object", "--", rel), read_git("rev-parse", f"{shas[0]}:{rel}")
    if not work or work != blob:
        raise Refusal(f"heldOut {rel}: the working tree hashes to {work or 'nothing'}, not the freeze's blob {blob or 'nothing'} at {shas[0]}")
    cases = read_case_list(path, repo)
    tuning = set(tuning_ids)
    shared = [c["id"] for c in cases if c["id"] in tuning]
    if shared:
        raise Refusal(f"heldOut {rel}: case id(s) {', '.join(map(str, shared))} are tuning cases too")
    return f"held-out: frozen at {shas[0]} · {len(cases)} case(s) · never read to change a prompt — recorded, not checked", cases


def check_one_variable(arms):
    """One line per arm: `base`, or the ONE settings key it varies from its base, compared as JSON values.
    Every `base` is a declared arm here: `check_experiment` refused a dangling one and a cycle first."""
    by_name = {a["name"]: a for a in arms}
    lines = []
    for a in arms:
        base = a.get("base")
        if base is None:
            lines.append(f"arm {a['name']}: base")
            continue
        mine, theirs = a["settings"], by_name[base]["settings"]
        varied = [k for k in sorted(set(mine) | set(theirs)) if k not in mine or k not in theirs
                  or json.dumps(mine[k], sort_keys=True) != json.dumps(theirs[k], sort_keys=True)]
        if not varied:
            raise Refusal(f"arm {a['name']}: its settings equal its base {base}'s, so it varies no variable")
        if len(varied) > 1:
            raise Refusal(f"arm {a['name']}: varies {', '.join(varied)} from {base}; one variable per arm")
        lines.append(f"arm {a['name']}: varies {varied[0]} from {base}")
    return lines


def measure_parsed(arms, parsed):
    """One `parsed <arm>: <n> of <dispatched>` line per arm; refused when `dispatched` is undeclared or below `n`."""
    lines = []
    for a in arms:
        sent = a.get("dispatched")
        if isinstance(sent, bool) or not isinstance(sent, int) or sent < 0:
            raise Refusal(f"arm {a['name']}: `dispatched` is {sent!r}, not a count, so its parsed replies have nothing to be counted against")
        n = len(parsed[a["name"]])
        if n > sent:
            raise Refusal(f"arm {a['name']}: {n} parsed against {sent} dispatched")
        lines.append(f"parsed {a['name']}: {n} of {sent}")
    return lines


def check_judge_rotation(judge, repo="."):
    """The judge line. A committed key `{<case>: {<label>: <arm>}}` gives each judged arm one label per case,
    and with two or more arms over two or more cases no arm holds one label on every case. No key:
    recorded, not checked."""
    src = (judge or {}).get("key")
    if src is None:
        return "labels rotated — recorded, not checked: no committed key"
    try:
        key = json.loads(read_raw_output(src, repo))
    except ValueError as exc:
        raise Refusal(f"judge key {src}: not JSON ({exc})") from None
    if not isinstance(key, dict) or not key or not all(
            isinstance(v, dict) and v and all(isinstance(arm, str) for arm in v.values()) for v in key.values()):
        raise Refusal(f"judge key {src}: not a non-empty object of {{<case>: {{<label>: <arm>}}}}")
    arms = list(dict.fromkeys(arm for labels in key.values() for arm in labels.values()))
    for case, labels in key.items():
        held = list(labels.values())
        unlabelled = [a for a in arms if a not in held]
        doubled = [a for a in arms if held.count(a) > 1]
        if unlabelled or doubled:
            raise Refusal(f"judge key case {case}: arm(s) {', '.join(unlabelled + doubled)} hold "
                          f"{'no label' if unlabelled else 'more than one label'}; each judged arm takes one")
    if len(arms) < 2 or len(key) < 2:
        return f"labels rotated — recorded, not checked: {len(arms)} arm(s) over {len(key)} case(s) leave nothing to rotate"
    for arm in arms:
        worn = {next(label for label, a in labels.items() if a == arm) for labels in key.values()}
        if len(worn) == 1:
            raise Refusal(f"judge key {src}: arm {arm} holds label {worn.pop()} on every one of {len(key)} case(s), so its label is not rotated")
    return f"labels rotated — checked: {len(arms)} arm(s) over {len(key)} case(s) in {src}"


def measure_union(sets, verdicts):
    """aScoutedSeam's system reading per set, then pooled: a positive case one of the set's arms was judged on
    is covered when any of them covered its primary; a case none was judged on is outside the population."""
    lines, hit, total = [], 0, 0
    for name, cases, arms in sets:
        cells = {a: verdicts[a] for a in arms}
        ids = [c["id"] for c in cases if c.get("ground_truth") and any(cells[a].get(c["id"]) for a in arms)]
        covered = sum(1 for cid in ids if any(read_judge_cell(a, cid, cells[a][cid]).get("primary")
                                              for a in arms if cells[a].get(cid)))
        lines.append(f"system {name} {covered}/{len(ids)} · {' + '.join(arms)}")
        hit, total = hit + covered, total + len(ids)
    if len(sets) > 1:
        lines.append(f"system pooled {hit}/{total} · {' + '.join(name for name, _, _ in sets)}")
    return lines


def measure_scouted_experiment(manifest, arms, repo="."):
    """The scouted-seam experiment's lines: the four rule lines, then the paired figures and the union."""
    corpus, results = read_scouted_population(manifest["cases"], manifest["results"], repo)
    sets, head = [("tuning", corpus)], []
    if "heldOut" in manifest:
        line, held = check_held_out_frozen(manifest["heldOut"], [c["id"] for c in corpus], repo)
        head.append(line)
        sets.append(("held-out", held))
    for _, cases in sets:
        check_case_evidence("scouted-seam", cases)
    head += check_one_variable(arms)
    population = [c["id"] for _, cases in sets for c in cases]
    parsed = {}
    for a in arms:
        rows = results.get(a["name"]) if a["name"] != "judge" else None
        rows = rows if isinstance(rows, dict) else {}
        parsed[a["name"]] = {cid: rows[cid] for cid in population
                             if isinstance(rows.get(cid), dict) and isinstance(rows[cid].get("seams"), list)}
    head += measure_parsed(arms, parsed)
    judge = manifest.get("judge")
    if judge is not None and (not isinstance(judge, dict) or set(judge) - {"verdicts", "key"} or not isinstance(judge.get("verdicts"), str)):
        raise Refusal(f"judge {judge!r}: not an object naming `verdicts` and optionally `key`")
    head.append(check_judge_rotation(judge, repo))
    figures = []
    # Figures pair the PARSED rows only, so an unparsed reply is counted above and never scored here.
    for name, cases in sets:
        ids = {c["id"] for c in cases}
        answered = {a: {cid: row for cid, row in rows.items() if cid in ids} for a, rows in parsed.items()}
        answered = {a: rows for a, rows in answered.items() if rows}
        if answered:
            figures.append(f"figures {name}")
            figures += measure_scouted_compare(cases, answered, list(answered))
    union = manifest.get("union")
    if union is not None:
        want = [k for k in UNION_SETS if k == "tuning" or "heldOut" in manifest]
        if (not isinstance(union, dict) or sorted(union) != sorted(want)
                or not all(isinstance(v, list) and v and all(isinstance(a, str) for a in v) for v in union.values())):
            raise Refusal(f"union {union!r}: not an object naming a non-empty arm list for each of {', '.join(want)}")
        if judge is None:
            raise Refusal("union: declared with no `judge.verdicts` to read coverage from")
        verdicts = results.get(judge["verdicts"])
        if not isinstance(verdicts, dict):
            raise Refusal(f"judge.verdicts {judge['verdicts']!r}: no such verdicts object in the results")
        absent = [a for v in union.values() for a in v if not isinstance(verdicts.get(a), dict)]
        if absent:
            raise Refusal(f"union: no judged arm {', '.join(absent)} in {judge['verdicts']}")
        figures += measure_union([(UNION_SETS[k], cases, union[k]) for k, (_, cases) in zip(want, sets)], verdicts)
    return head + figures


# ---- the bug-class-intent instance (TOOL-dIndexedDesign-14 S4): classes named by intent, against the anchor's top five.
#: The most classes one answer names, and the least precision that arms, in percent: the clause's own two figures. The
#: live cap on a scout's return is the memory-tree kit's own constant, which this kit does not read.
BUG_CLASS_CAP = 5
BUG_CLASS_PRECISION = 20
CLASS_INPUT_KEYS = ("spec", "index")


def derive_class_evidence(case):
    """A bug-class case's evidence: its review, then the classes that review's confirmed findings carry, none on a control."""
    held = case.get("confirmed")
    return [case["review"], *held] if case.get("review") and isinstance(held, list) else []


def derive_class_input(case):
    """What a bug-class case hands a scout: its `input` alone, refused unless its keys are CLASS_INPUT_KEYS'."""
    held = case.get("input")
    if not isinstance(held, dict) or sorted(held) != sorted(CLASS_INPUT_KEYS):
        raise Refusal(f"case {case['id']}: its `input` is not an object of {' and '.join(CLASS_INPUT_KEYS)} alone")
    return dict(held)


def read_class_answer(arm, case, row):
    """The class names of one answer, each once, in its order; refused naming the arm and the case where it holds no
    `classes` list of named objects, more than BUG_CLASS_CAP of them, or a name the case's `classes`, its index, lacks."""
    where, rows = f"arm {arm} case {case['id']}", row.get("classes")
    if not isinstance(rows, list) or not all(isinstance(c, dict) and isinstance(c.get("name"), str) for c in rows):
        raise Refusal(f"{where}: the answer carries no `classes` list of objects each holding a `name`")
    if len(rows) > BUG_CLASS_CAP:
        raise Refusal(f"{where}: the answer names {len(rows)} classes, past BUG_CLASS_CAP {BUG_CLASS_CAP}")
    unknown = [c["name"] for c in rows if c["name"] not in case["classes"]]
    if unknown:
        raise Refusal(f"{where}: the answer names {', '.join(unknown)}, absent from the case's index")
    return list(dict.fromkeys(c["name"] for c in rows))


def measure_class_picks(cases, picks):
    """`(hits, named, figure)` of the classes `picks` names per case id, over `cases`; no class named reads 0%."""
    named = sum(len(picks[c["id"]]) for c in cases)
    hits = sum(len(set(picks[c["id"]]) & set(c["confirmed"])) for c in cases)
    return hits, named, f"hits {hits} · named {named} · precision {round(100 * hits / named, 1) if named else 0:g}%"


def measure_class_verdict(mine, anchor, parsed):
    """`armed`, or `unarmed — <the first test it failed>`: `parsed <n> of <d>`, `parsed` being that pair, where a dispatched
    case did not parse (TOOL-dIndexedDesign-38 S23); then `hits` or `precision`, of two `(hits, named)` pairs: more hits
    than the anchor's, a higher precision, and one of at least BUG_CLASS_PRECISION percent. Compared as integers, so a
    precision that prints rounded up to the floor still fails it."""
    (hits, named), (their_hits, their_named) = mine, anchor
    if parsed[0] != parsed[1]:
        return f"unarmed — parsed {parsed[0]} of {parsed[1]}"
    if hits <= their_hits:
        return "unarmed — hits"
    if hits * their_named <= their_hits * named or 100 * hits < BUG_CLASS_PRECISION * named:
        return "unarmed — precision"
    return "armed"


def measure_class_experiment(manifest, arms, repo="."):
    """The bug-class-intent experiment's lines, a scout naming classes from a unit's spec against the five the path
    anchors rank first, over closed code reviews: the rule lines, one `unparsed` line per answer `read_class_answer` refuses,
    which leaves its case unparsed and never refuses the run, each arm's figures and the anchor's over the cases every
    arm answered, one verdict per arm, and the instance's, `armed` only where every arm is. WHAT IT DOES NOT CHECK: that
    a review found every class its diff holds."""
    cases, results = read_scouted_population(manifest["cases"], manifest["results"], repo)
    check_case_evidence("bug-class-intent", cases)
    shapeless = next((c["id"] for c in cases if not all(isinstance(c.get(k), list) for k in ("classes", "anchor"))), None)
    if shapeless is not None:
        raise Refusal(f"case {shapeless}: no `classes` and `anchor` lists, so its answers have no index and no baseline")
    lines, by_id = check_one_variable(arms), {c["id"]: c for c in cases}
    replies = {a["name"]: rows if isinstance(rows := results.get(a["name"]), dict) else {} for a in arms}
    picks, torn = {arm: {} for arm in replies}, []
    for arm, cid, row in ((arm, cid, row) for arm, rows in replies.items() for cid, row in rows.items()):
        if cid in by_id and isinstance(row, dict):
            try:
                picks[arm][cid] = read_class_answer(arm, by_id[cid], row)
            except Refusal as exc:
                torn.append(f"unparsed {exc}")
    lines += measure_parsed(arms, picks) + torn
    try:
        ids, unanswered = derive_paired_cases([c["id"] for c in cases], picks)
    except Refusal as exc:   # an arm with no answer left, or no case every arm answered: each such arm is unarmed below
        ids, unanswered = [], {arm: [c["id"] for c in cases if c["id"] not in rows] for arm, rows in picks.items()}
        lines.append(f"unpaired {exc}")
    paired, sent = [by_id[cid] for cid in ids], {a["name"]: a["dispatched"] for a in arms}
    their_hits, their_named, anchor = measure_class_picks(paired, {c["id"]: c["anchor"] for c in paired})
    verdicts = {}
    for arm in picks:
        hits, named, figure = measure_class_picks(paired, picks[arm])
        lines.append(f"{render_population(ids, len(cases), unanswered, arm)} · {figure}")
        verdicts[arm] = measure_class_verdict((hits, named), (their_hits, their_named), (len(picks[arm]), sent[arm]))
    lines.append(f"paired {len(ids)} of {len(cases)} · anchor · {anchor}")
    lines += [f"verdict {arm}: {verdict}" for arm, verdict in verdicts.items()]
    return lines + [f"verdict bug-class-intent: {'armed' if set(verdicts.values()) == {'armed'} else 'unarmed'}"]


#: A review-replay `candidates` entry's keys (TOOL-dFairHearing-23 S4); `arm` may be left out by a one-arm manifest.
CANDIDATE_KEYS = {"case", "report", "matched", "arm"}


def read_replay_cases(candidates, arms):
    """`{<arm>: [entry, ...]}` from a review-replay `candidates` list, each entry one review run of one subject record.

    Refused: not a list; an entry not an object, with a key outside CANDIDATE_KEYS, an empty `case` or
    `report`, or a `matched` neither a source nor null; and an entry naming no declared arm, which an
    entry may leave out only when the manifest declares one arm.
    """
    if not isinstance(candidates, list):
        raise Refusal(f"candidates {candidates!r}: not a list of {{case, report, matched}}, one per review run")
    names = [a["name"] for a in arms]
    runs = {n: [] for n in names}
    for i, c in enumerate(candidates):
        if not isinstance(c, dict) or set(c) - CANDIDATE_KEYS:
            raise Refusal(f"candidates[{i}]: not an object of {', '.join(sorted(CANDIDATE_KEYS))}"
                          + (f"; unknown key(s) {', '.join(sorted(set(c) - CANDIDATE_KEYS))}" if isinstance(c, dict) else ""))
        if not all(isinstance(c.get(k), str) and c[k] for k in ("case", "report")) or "matched" not in c \
                or not (c["matched"] is None or (isinstance(c["matched"], str) and c["matched"])):
            raise Refusal(f"candidates[{i}]: `case` and `report` are non-empty sources and `matched` a source or null, "
                          f"not {json.dumps({k: c.get(k) for k in ('case', 'report', 'matched')})}")
        arm = c.get("arm", names[0] if len(names) == 1 else None)
        if arm not in runs:
            raise Refusal(f"candidates[{i}] (case {c['case']}): arm {arm!r} is not a declared arm"
                          + ("" if "arm" in c else "; with more than one arm declared each entry names its `arm`"))
        runs[arm].append(c)
    return runs


def read_run_reports(instance, runs, arms, repo="."):
    """`{<arm>: [(entry, report text), ...]}`, each run-case's subject, pinned in its own report, checked by
    `instance`'s `case_evidence` hook before any run is scored (TOOL-dFairHearing-32 S11): its `Reviewed:`
    pins as `<path>@<blob>`, else a diff review's `<base>..<head>` range."""
    reports = {a["name"]: [(c, read_raw_output(c["report"], repo)) for c in runs[a["name"]]] for a in arms}
    run_cases = []
    for pairs in reports.values():
        for c, text in pairs:
            rng = extract_range(text)
            run_cases.append({"id": c["case"], "subject": [f"{p}@{b}" for p, b in extract_subject_pins(text)]
                              or ([f"{rng[0]}..{rng[1]}"] if rng else [])})
    check_case_evidence(instance, run_cases)
    return reports


def measure_replay_experiment(manifest, arms, repo="."):
    """The review-replay experiment's lines (TOOL-dFairHearing-23 S4). A case is one review run of one subject
    record; `dispatched` counts an arm's dispatched runs, and `parsed` the runs whose report holds an appendix
    with at least one row `parse_candidates` reads. A parsed run with a `matched` list is scored against a
    known set; against a review record, by `measure_replay`. An agent death is read from the report's
    RUN INTEGRITY and skeptic counts, never from here."""
    runs = read_replay_cases(manifest["candidates"], arms)
    known_text = read_raw_output(manifest["known"], repo)
    known_set = parse_known_set(known_text) if POPULATION.search(known_text) else None
    if known_set is not None:
        check_case_evidence("review-replay", known_set["rows"])
    else:
        mode = read_record_kind(known_text) or "diff-review"
        known, err = parse_record_findings(known_text, mode)
        if err:
            raise Refusal(f"known {manifest['known']}: {err}")
        check_case_evidence("review-replay", [{**it, "record": manifest["known"]} for it in known["items"] if it["path"]])
    reports = read_run_reports("review-replay", runs, arms, repo)
    head = check_one_variable(arms)
    parsed, figures = {}, []
    for a in arms:
        parsed[a["name"]] = []
        for c, text in reports[a["name"]]:
            cands, err = parse_candidates(text, read_record_kind(text) or "diff-review")
            if err or not cands:
                continue
            parsed[a["name"]].append(c)
            if known_set is not None and c["matched"] is not None:
                score = measure_known_set(known_set, text, read_matched_list(read_raw_output(c["matched"], repo))[1])
                figures.append(f"known-set {a['name']} {c['case']}: " + " · ".join(f"{n} {k}/{t}" for n, k, t in score["figures"]))
            elif known_set is None:
                replay, refusal = measure_replay(known_text, text, 10, repo)
                if refusal:
                    raise Refusal(f"candidates case {c['case']}: {refusal[0]} {refusal[1]}")
                s = replay["score"]
                figures.append(f"recall {a['name']} {c['case']}: {len(s['matched'])} of {s['scorable']} scorable · "
                               f"unscorable {len(s['unscorable'])} · candidate-only {len(s['candidate_only'])}")
    head += measure_parsed(arms, parsed)
    head.append(check_judge_rotation(None))
    return head + figures


# ---- the map-replay instance (TOOL-dTotalRecall-17): a project map's losing test, its runs scored with the map and without.

# >>> resolve_kit_dir — canonical copy: resolve_kit_dir.py in gov's lib dir (byte-identical; gated)
def resolve_kit_dir(home, anchor, here):
    """The directory holding <anchor> of the kit gov homes at <tool root>/<home>, in THIS install.

    1. receipt — a `.governance/install.json` row whose `path` exists inside this tree and whose
       `source` ends in <home>/<anchor>, or a `rendered` row whose `source`, its template, sits
       directly under <home>/ and whose `path` names a file <anchor>. The only record of a RENAMED
       kit dir: no probe finds a memory-recall kit an adopter homed at `scripts/recall/`.
    2. probe — <here>/<home>/<anchor>, then <here>/../<home>/<anchor>.
    3. refuse — LookupError naming the three places looked; never a guessed prefix.
    A receipt row whose path escapes the tree or does not exist is skipped, never followed.
    """
    import json
    import pathlib
    here = pathlib.Path(here).absolute()  # never resolve(): a junction must not move it
    root = next((d for d in (here, *here.parents) if (d / ".git").exists()), here)
    receipt = root / ".governance" / "install.json"
    try:
        rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        rows = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("path"):
            continue
        src = str(row.get("source") or "").split("/")
        made = row.get("role") == "rendered" and str(row["path"]).split("/")[-1] == anchor
        if src[-2:] != [home, anchor] and not (made and src[-2:-1] == [home]):
            continue
        hit = (root / str(row["path"])).absolute()
        if hit.is_file() and root in hit.parents and ".." not in hit.parts:
            return hit.parent
    probes = (here / home, here.parent / home)
    for cand in probes:
        if (cand / anchor).is_file():
            return cand
    raise LookupError("no %s kit holding %s in this install: looked in %s, %s and %s" % (
        home, anchor, receipt.as_posix(), probes[0].as_posix(), probes[1].as_posix()))
# <<< resolve_kit_dir


#: An audit's item heading, `### <item>. <title> (finding|findings|id|ids <n>[, <n>]...)`, its LAST parenthesis read.
ITEM_HEADING = re.compile(r"^###[ \t]+([A-Za-z]{0,3}\d+)\.[ \t].*\((?:findings?|ids?)[ \t]+(\d+(?:[ \t]*,[ \t]*\d+)*)\)[ \t]*$", re.MULTILINE)
#: An existence search: one of these tool calls, or a shell segment running one of these programs or `git` one of these.
SEARCH_TOOLS = frozenset({"Grep", "Glob"})
SEARCH_PROGRAMS = frozenset({"grep", "rg", "find", "ls"})
GIT_SEARCHES = frozenset({"grep", "ls-files"})
#: TOOL-dTotalRecall-121 S10: what a lens may run before its first act and still be reading. A shell call is a
#: read when every segment's program is one of these and nothing in it redirects to a file.
READ_PROGRAMS = SEARCH_PROGRAMS | {"cat", "head", "tail", "sed", "wc", "cd", "echo"}
GIT_READS = GIT_SEARCHES | {"diff", "show", "log", "blame", "status", "cat-file", "rev-parse"}
NON_ACTING_TOOLS = frozenset({"ToolSearch"})
#: TOOL-dTotalRecall-122 S10: what makes an admitted program write, beside `sed`'s in-place option.
GIT_WRITE_OPTION = re.compile(r"--output(?:=.*)?", re.S)     # never `-o`: `git grep -o` and `git ls-files -o` read
FIND_WRITE_OPTIONS = frozenset({"-delete", "-fprint", "-fprint0", "-fprintf", "-fls", "-exec", "-execdir", "-ok", "-okdir"})
SAFE_REDIRECT = re.compile(r"[0-9]*>&[0-9-]|[0-9&*]*>>?[ \t]*(?:/dev/null|\$null)(?![\w./-])")   # `2>&1` and the null device
QUOTED_SPAN = re.compile(r"'[^']*'|\"(?:\\.|[^\"\\])*\"|\\.", re.S)   # what a shell takes whole, so its `>` is text
#: TOOL-dTotalRecall-125 S1: the git options a read may carry before its subcommand. Any other, and any env
#: assignment ahead of a read program, makes the segment the act: deny by default.
GIT_GLOBAL_READS = frozenset({"-C", "--no-pager"})
#: The options that make an admitted program run another, each `(name, the shortest spelling its parser takes)`:
#: `git grep` reads any unambiguous prefix of a long option, and `rg`, `diff`, `log` and `show` read none.
RUN_OPTIONS = {("rg", ""): (("--pre", "--pre"), ("--hostname-bin", "--hostname-bin")),
               ("git", "grep"): (("--open-files-in-pager", "--op"), ("--textconv", "--textc")),
               **{("git", sub): (("--ext-diff", "--ext-diff"), ("--textconv", "--textconv")) for sub in ("diff", "log", "show")}}
GIT_GREP_PAGER = re.compile(r"-[^-efmABC]*O.*", re.S)   # `-O`, alone or behind short options that take no argument
#: The map's losing terms (the project map's `[test]`): the recall rise must reach `measure_rise_noise` plus
#: RECALL_MARGIN, the median search fall SEARCH_FLOOR, and the median bytes rise stay within the map's own bytes.
RECALL_MARGIN = 5
#: TOOL-dTotalRecall-123 S1: how many standard errors of the recall rise `measure_rise_noise` answers.
NOISE_FACTOR = 2
SEARCH_FLOOR = 1


def extract_item_findings(text):
    """`{item: [finding id, ...]}` from every `### <item>. ... (finding|findings|id|ids <n>[, <n>]...)` heading, in file order."""
    found = {}
    for m in ITEM_HEADING.finditer(text.replace("\r\n", "\n")):
        found.setdefault(m.group(1), []).extend(n.strip() for n in m.group(2).split(","))
    return found


def read_map_known(known, repo="."):
    """`(lines, sets)`: each audit's `known <case>: <items> item(s) over <findings> finding(s)` line, and per case
    `{mode, record, items: {item: [finding id]}, findings: [confirmed appendix row]}`.

    The known set is DERIVED, never typed: the manifest names item ids, each item's findings are the ids its
    heading names, and each finding is the record's confirmed appendix row, read by `parse_record_findings` in
    the record's own mode. Refused: `known` not a non-empty list of `{case, record, items}`; a case named twice;
    an empty or repeated item list; a record `parse_record_findings` refuses; a heading naming a finding id no
    confirmed appendix row holds; and an item no heading names.
    """
    if not isinstance(known, list) or not known:
        raise Refusal("known: not a non-empty list of {case, record, items}, one per audit")
    lines, sets = [], {}
    for i, k in enumerate(known):
        if not isinstance(k, dict) or set(k) != {"case", "record", "items"}:
            raise Refusal(f"known[{i}]: not an object of exactly case, record and items")
        case, items = k["case"], k["items"]
        if not isinstance(case, str) or not case or case in sets:
            raise Refusal(f"known[{i}]: case {case!r} is empty, not a string, or named twice")
        if (not isinstance(items, list) or not items or not all(isinstance(x, str) and x for x in items)
                or len(set(items)) != len(items)):
            raise Refusal(f"known {case}: `items` is not a non-empty list of distinct item ids, so its known set is empty or typed twice")
        if not isinstance(k["record"], str):
            raise Refusal(f"known {case}: `record` is not a source")
        text = read_raw_output(k["record"], repo)
        mode = read_record_kind(text) or "diff-review"
        parsed, err = parse_record_findings(text, mode)
        if err:
            raise Refusal(f"known {case} {k['record']}: {err}")
        rows = {r["id"]: r for r in parsed["items"]}
        headings = extract_item_findings(text)
        for item, ids in headings.items():
            stray = [n for n in ids if n not in rows]
            if stray:
                raise Refusal(f"known {case}: heading {item} names finding id(s) {', '.join(stray)}, which no confirmed "
                              f"appendix row of {k['record']} holds")
        unheaded = [x for x in items if x not in headings]
        if unheaded:
            raise Refusal(f"known {case}: item(s) {', '.join(unheaded)} have no `### <item>.` heading naming findings in {k['record']}")
        wanted = {x: headings[x] for x in items}
        findings = list(dict.fromkeys(n for ids in wanted.values() for n in ids))
        sets[case] = {"mode": mode, "record": k["record"], "items": wanted, "findings": [rows[n] for n in findings]}
        lines.append(f"known {case}: {len(wanted)} item(s) over {len(findings)} finding(s)")
    return lines, sets


def resolve_runlog_extract():
    """The runlog kit's `extract` module, found through the inline `resolve_kit_dir` and imported at use, as the
    loop kit's placement reaches runlog. Refused `unarmed` where no runlog kit resolves, so an unread
    transcript is never read as a zero."""
    try:
        runlog = resolve_kit_dir("runlog", "extract.py", pathlib.Path(__file__).absolute().parent)
    except LookupError as exc:
        raise Refusal(f"unarmed: {exc}") from None
    if str(runlog) not in sys.path:
        sys.path.insert(0, str(runlog))
    import extract  # noqa: E402  the runlog kit's, on the path just added
    return extract


def read_transcript_calls(path):
    """One lens transcript as `(kind, id, name, value)` events in file order: `use` per tool call, its value the
    call's input, and `result` per tool result, its value the result's UTF-8 bytes. Read by runlog's
    `read_records` over a one-file `SessionTree`, `main` the transcript; a torn line, an unreadable file or a
    transcript holding no record is refused naming the path, never read as a zero."""
    ex = resolve_runlog_extract()
    path = pathlib.Path(path)
    coverage = {}
    records = [rec for _src, _file, _line, rec in ex.read_records(ex.SessionTree(sid=path.stem, main=path), coverage)]
    # TOOL-dTotalRecall-43 S53: runlog's one tool-result byte counter, shared with the memory measure
    events = [(kind, tid, name, value if kind == "result" or isinstance(value, dict) else {})
              for kind, tid, name, value in ex.read_result_bytes(records)]
    records = len(records)
    if coverage.get("unreadable") or coverage.get("torn"):
        raise Refusal(f"transcript {path.as_posix()}: {coverage.get('unreadable', 0)} unreadable file(s) and "
                      f"{coverage.get('torn', 0)} torn line(s) in its coverage")
    if not records:
        raise Refusal(f"transcript {path.as_posix()}: no record, so the lens left nothing to count")
    return events


def derive_segment_program(ex, words):
    """`(program, subcommand, lead)` of one shell segment, past env assignments and wrappers: the program's
    lower-cased base name, and for `git` its first word that is no option; an empty string for each the segment
    lacks. `lead` is the env assignments passed and, for `git`, each option word ahead of the subcommand, without
    the argument GIT_OPTS_WITH_ARG gives an option (TOOL-dTotalRecall-125 S1)."""
    k, lead = 0, []
    while k < len(words) and (ex.ENV_ASSIGN_RE.fullmatch(words[k]) or words[k] in ex.WRAPPERS or words[k] == "timeout"
                              or (k and words[k - 1] == "timeout" and words[k][:1].isdigit())):
        if ex.ENV_ASSIGN_RE.fullmatch(words[k]):
            lead.append(words[k])
        k += 1
    if k >= len(words):
        return "", "", lead
    program = words[k].replace("\\", "/").rsplit("/", 1)[-1].lower().removesuffix(".exe")
    if program not in ex.GIT_NAMES:
        return program, "", lead
    j = k + 1
    while j < len(words) and words[j].startswith("-"):
        lead.append(words[j])
        j += 2 if words[j] in ex.GIT_OPTS_WITH_ARG else 1
    return program, words[j] if j < len(words) else "", lead


def measure_call_searches(ex, name, tool_input):
    """The existence searches one tool call makes: 1 for a `Grep` or `Glob`; for a shell call, each segment
    `extract_segments` reads whose program, past env assignments and wrappers, is a search program or `git`
    running a search subcommand; else 0."""
    if name in SEARCH_TOOLS:
        return 1
    command = tool_input.get("command") if name in ex.SHELL_TOOLS else None
    if not isinstance(command, str):
        return 0
    count = 0
    for words, _sep in ex.extract_segments(command):
        program, sub, _lead = derive_segment_program(ex, words)
        count += program in SEARCH_PROGRAMS or sub in GIT_SEARCHES
    return count


def check_git_option(word, options):
    """True where `word` spells one of `options` as its parser reads it, from the shortest spelling up to the whole
    name, with an optional `=value`."""
    head = word.split("=", 1)[0]
    return any(len(head) >= len(least) and name.startswith(head) for name, least in options)


def check_read_call(ex, name, tool_input):
    """True for a call a lens makes before its first act (TOOL-dTotalRecall-121 S10): a runlog `read` tool, a
    search tool, a NON_ACTING_TOOLS member, or a shell call that redirects to no file but the null device, runs
    a READ_PROGRAMS program or a GIT_READS subcommand in every segment, and hands `sed` no in-place option, a git
    read no GIT_WRITE_OPTION and `find` no FIND_WRITE_OPTIONS member (TOOL-dTotalRecall-122 S10), with no env
    assignment ahead of its program, no git option but GIT_GLOBAL_READS ahead of a git subcommand, and no
    RUN_OPTIONS member or `git grep` GIT_GREP_PAGER cluster handed to the program (TOOL-dTotalRecall-125 S1). Any
    other call is the act. The redirect is read off the command, its heredoc bodies, SAFE_REDIRECT and quoted
    spans out, so one glued behind its word is seen and a quoted `>` is not. Not read: a `>` in an unquoted
    comment or an unquoted comparison, read as a redirect; a quoted null device, read as a file; a quote a
    comment leaves open, and PowerShell's own quoting, whose spans may pair wrongly; `sed`'s `w` and `e`
    commands; `rg --search-zip`, whose decompressors are fixed programs that read; a run option written after
    `--`, which is read as a path and refused all the same; and a call nested in `bash -c`. GIT_GLOBAL_READS is
    the whole of what may precede a git subcommand."""
    if name in NON_ACTING_TOOLS or name in SEARCH_TOOLS or ex.TOOL_CLASSES.get(name) == "read":
        return True
    command = tool_input.get("command") if name in ex.SHELL_TOOLS else None
    if not isinstance(command, str):
        return False
    bare = SAFE_REDIRECT.sub(" ", ex._remove_heredocs(command))
    if ">" in QUOTED_SPAN.sub("q", bare):                      # a redirect to a file, wherever it stands in its word
        return False
    segments = [words for words, _sep in ex.extract_segments(bare) if words]
    for words in segments:
        program, sub, lead = derive_segment_program(ex, words)
        if program not in READ_PROGRAMS and sub not in GIT_READS:
            return False
        if any(not w.startswith("-") or w not in GIT_GLOBAL_READS for w in lead):
            return False
        if any(check_git_option(w, RUN_OPTIONS.get((program, sub), ())) for w in words):
            return False
        if (program, sub) == ("git", "grep") and any(GIT_GREP_PAGER.fullmatch(w) for w in words):
            return False
        if program == "sed" and any(re.match(r"-[A-Za-z]*i|--in-place", w) for w in words):
            return False
        if sub in GIT_READS and any(GIT_WRITE_OPTION.fullmatch(w) for w in words):
            return False
        if program == "find" and FIND_WRITE_OPTIONS.intersection(words):
            return False
    return bool(segments)


def measure_existence_searches(path):
    """The existence searches one lens transcript makes, summed over its tool calls by `measure_call_searches`."""
    ex = resolve_runlog_extract()
    return sum(measure_call_searches(ex, name, value) for kind, _id, name, value in read_transcript_calls(path) if kind == "use")


def measure_bytes_before_act(path):
    """The tool-result bytes one lens transcript received before its first ACT, the first tool call
    `check_read_call` answers False for (TOOL-dTotalRecall-121 S10). With no act, every result counts. Bytes
    handed in the prompt are never counted, and what `check_read_call` does not read is said there."""
    ex = resolve_runlog_extract()
    total = 0
    for kind, _id, name, value in read_transcript_calls(path):
        if kind == "result":
            total += value
        elif not check_read_call(ex, name, value):
            break
    return total


def measure_rise_noise(runs):
    """NOISE_FACTOR standard errors of the recall rise, `runs` one list of known items found per arm and audit."""
    return NOISE_FACTOR * math.sqrt(sum(statistics.variance(counts) / len(counts) for counts in runs))


def derive_map_verdict(figures):
    """`("win", [])`, or `("lose", [term, ...])` naming each losing term in `recall`, `searches`, `bytes` order,
    or `("unarmed", ["bytes"])` in place of a win no run measured (TOOL-dTotalRecall-121 S10).

    `figures` holds `recall` (the with-map arm's known items found less the without arm's), `noise`
    (`measure_rise_noise` over every arm and audit), `searches` (the without arm's median existence searches less the with arm's), `bytes` (the with
    arm's median bytes before the first act less the without arm's), `map` (the map's own bytes) and `armed`
    (False where every run of both arms read zero bytes before its first act). A term loses strictly past its boundary: recall below noise plus RECALL_MARGIN, searches below SEARCH_FLOOR, bytes
    above the map's."""
    lost = [term for term, held in (("recall", figures["recall"] < figures["noise"] + RECALL_MARGIN),
                                    ("searches", figures["searches"] < SEARCH_FLOOR),
                                    ("bytes", figures["bytes"] > figures["map"])) if held]
    if lost:
        return "lose", lost
    return ("win", []) if figures["armed"] else ("unarmed", ["bytes"])


def measure_map_experiment(manifest, arms, repo="."):
    """The map-replay experiment's lines (TOOL-dTotalRecall-17): the factory's head, each audit's `known` line,
    each run's recall, each term's figures, then `verdict win`, `verdict lose <terms>` or `verdict unarmed bytes`,
    the bytes line `term bytes: unarmed` where every lens run of both arms read zero before its first act.

    Two arms, one declaring `settings.map` true and one false. Each `candidates` entry is one harness run of
    one audit's `case`, its `transcripts` `{<lens>: <path>}` naming every scored lens; the scored candidates
    are its report's confirmed rows from those lenses, matched by `measure_recall` at window 0 on a spec
    audit and 10 on a diff review, and a diff review's every reporting lens is scored, so one with no
    transcript is refused. A known item is found when any finding its heading names is matched. Refused, never
    a zero: a report `parse_candidates` cannot read, a transcript unread, two arms with different `dispatched`
    counts, a count the audits do not divide into two runs or more, an audit and arm whose parsed runs are not
    exactly that count, an empty map, and no runlog kit (`unarmed`).
    """
    known_lines, sets = read_map_known(manifest["known"], repo)
    check_case_evidence("map-replay", [{**row, "record": s["record"]} for s in sets.values() for row in s["findings"] if row["path"]])
    candidates = manifest["candidates"]
    if not isinstance(candidates, list):
        raise Refusal(f"candidates {candidates!r}: not a list of {{case, arm, report, matched, transcripts}}, one per harness run")
    plain, scored = [], []
    for i, c in enumerate(candidates):
        lenses = c.get("transcripts") if isinstance(c, dict) else None
        if not isinstance(lenses, dict) or not lenses or not all(isinstance(k, str) and k and isinstance(v, str) and v
                                                                  for k, v in lenses.items()):
            raise Refusal(f"candidates[{i}]: `transcripts` is not a non-empty {{<lens>: <path>}}, one per scored lens")
        plain.append({k: v for k, v in c.items() if k != "transcripts"})
        scored.append(lenses)
    runs = read_replay_cases(plain, arms)
    for entry, lenses in zip(plain, scored):
        if entry["case"] not in sets:
            raise Refusal(f"candidates case {entry['case']}: no `known` audit names that case")
        entry["transcripts"] = lenses
    flags = {a["name"]: a["settings"].get("map") for a in arms}
    if len(arms) != 2 or not any(v is True for v in flags.values()) or not any(v is False for v in flags.values()):
        raise Refusal(f"arms: {json.dumps(flags)} — the map experiment takes two arms, `settings.map` false in one and true in the other")
    with_map = next(n for n, v in flags.items() if v is True)
    without = next(n for n, v in flags.items() if v is False)
    map_bytes = len(read_raw_output(manifest["map"], repo).encode("utf-8")) if isinstance(manifest["map"], str) else 0
    if not map_bytes:
        raise Refusal(f"map {manifest['map']!r}: not a source of a non-empty map, so it has no bytes to allow")
    reports = read_run_reports("map-replay", runs, arms, repo)
    head = check_one_variable(arms)
    parsed, recalls, found = {}, [], {}
    searches, before = {with_map: [], without: []}, {with_map: [], without: []}
    for a in arms:
        name = a["name"]
        parsed[name] = []
        for c, text in reports[name]:
            audit = sets[c["case"]]
            cands, err = parse_candidates(text, audit["mode"])
            if err:
                raise Refusal(f"candidates case {c['case']} arm {name}: {err}")
            parsed[name].append(c)
            if audit["mode"] == "diff-review":
                bare = sorted({x["lens"] or "-" for x in cands} - set(c["transcripts"]))
                if bare:
                    raise Refusal(f"candidates case {c['case']} arm {name}: scored lens(es) {', '.join(bare)} have no transcript")
            mine = [x for x in cands if x["lens"] in c["transcripts"]]
            score = measure_recall(audit["findings"], mine, 0 if audit["mode"] == "spec-audit" else 10)
            hit = {item["id"] for item, _ in score["matched"]}
            n = sum(1 for ids in audit["items"].values() if hit.intersection(ids))
            found.setdefault((name, c["case"]), []).append(n)
            recalls.append(f"recall {name} {c['case']}: {n} of {len(audit['items'])} known item(s) · "
                           f"{len(mine)} scored candidate(s) from {', '.join(sorted(c['transcripts']))}")
            for lens in sorted(c["transcripts"]):
                transcript = pathlib.Path(repo, c["transcripts"][lens])
                searches[name].append(measure_existence_searches(transcript))
                before[name].append(measure_bytes_before_act(transcript))
    head += measure_parsed(arms, parsed)
    sent = {a["dispatched"] for a in arms}
    want, rest = divmod(min(sent), len(sets))
    if len(sent) > 1 or rest or want < 2:
        raise Refusal(f"arms: dispatched {', '.join(map(str, sorted(sent)))} over {len(sets)} audit(s): both arms take one "
                      "count, the audits times one run count of at least two")
    for case in sets:
        for name in (without, with_map):
            n = len(found.get((name, case), []))
            if n != want:
                raise Refusal(f"arm {name} case {case}: {n} parsed run(s), not the {want} the manifest declares")
    head.append(check_judge_rotation(None))
    mean = {name: sum(statistics.mean(found[(name, case)]) for case in sets) for name in (without, with_map)}
    figures = {"recall": mean[with_map] - mean[without],
               "noise": measure_rise_noise(found.values()),
               "searches": statistics.median(searches[without]) - statistics.median(searches[with_map]),
               "bytes": statistics.median(before[with_map]) - statistics.median(before[without]), "map": map_bytes,
               "armed": any(n for reads in before.values() for n in reads)}
    verdict, lost = derive_map_verdict(figures)
    terms = [f"term recall: known items found {with_map} {mean[with_map]:g} · {without} {mean[without]:g} · rise {figures['recall']:g} · "
             f"noise {figures['noise']:g} at {want} run(s) per arm · loses below {figures['noise'] + RECALL_MARGIN:g}",
             f"term searches: median existence searches {with_map} {statistics.median(searches[with_map]):g} over {len(searches[with_map])} lens run(s) · "
             f"{without} {statistics.median(searches[without]):g} over {len(searches[without])} · fall {figures['searches']:g} · loses below {SEARCH_FLOOR}",
             f"term bytes: median bytes before the first act {with_map} {statistics.median(before[with_map]):g} · "
             f"{without} {statistics.median(before[without]):g} · rise {figures['bytes']:g} · map {map_bytes} byte(s) · loses above {map_bytes}"
             if figures["armed"] else "term bytes: unarmed · every lens run read 0 before its first act"]
    return head + known_lines + recalls + terms + [f"verdict {verdict}" + (f" {', '.join(lost)}" if lost else "")]


# ---- the code-replay instance (TOOL-dLinkedLibrary-16): the per-item `code` slot's losing test, a unit's builds
# replayed with the slot handed and without, the slot's recall of the files the without arm read against its seed's.

#: The research's unit and its build commit, the corpus's first row (PINNED, TOOL-dLinkedLibrary-16 S2).
RESEARCH_UNIT = ("TOOL-dRedressedBar-24", "73b80ed31")
#: The slot's byte cap, NP-8's answer (PINNED, TOOL-dLinkedLibrary-16 S3): the render adds no row past it.
SLOT_CAP = 16384
#: The corpus rule (TOOL-dLinkedLibrary-16 S2): the derived units beside the research's, each build commit
#: changing at least CORPUS_FILES files of P in at least CORPUS_KITS kits.
CORPUS_SIZE = 2
CORPUS_FILES = 5
CORPUS_KITS = 2
#: A `code_record.py neighbourhood` row's file: a definition row opens with its path, a colon and its line range,
#: a sibling row with its path alone, and either is followed by the ` · ` separator.
SLOT_ROW = re.compile(r"^(.+?)(?::\d+-\d+)? · ")
#: A closed Tier-2 spec's status header, as `git grep -E` reads it.
CLOSED_TIER2 = r"^\*\*Status:\*\* CLOSED .*· Tier-2( ·|$)"
#: A code-replay manifest's `units` entry and `candidates` entry, each key required.
UNIT_KEYS = frozenset({"case", "unit", "commit", "spec", "brief", "slot", "last"})
RUN_KEYS = frozenset({"case", "arm", "clone", "head", "status", "transcript"})
CODE_PLANTS = ("counts", "slot", "verdict", "unpaired", "corpus")


def read_git_stdout(repo, *argv):
    """One git command's stdout in `repo`, argv only; refused naming the command where git exits non-zero."""
    try:
        proc = subprocess.run(["git", "-C", str(repo), *argv], capture_output=True, text=True, encoding="utf-8",
                              errors="replace", check=False)
    except OSError as exc:
        raise Refusal(f"`git {argv[0]}` could not run ({exc})") from None
    if proc.returncode:
        raise Refusal(f"`git {' '.join(argv[:3])}` exited {proc.returncode}: {proc.stderr.strip()[:300] or 'no stderr'}")
    return proc.stdout


def check_committed_source(src, repo="."):
    """Refused unless `src` reads what a commit holds: a working-tree path whose bytes are HEAD's blob of it, a
    `<rev>:<path>` whose rev is a commit, or a blob id HEAD's tree holds."""
    if src.startswith("-"):
        raise Refusal(f"cases {src!r}: a source opening `-` is refused")
    path = pathlib.Path(src)
    if path.is_file():
        root = pathlib.Path(read_git_stdout(repo, "rev-parse", "--show-toplevel").strip()).resolve()
        try:
            rel = path.resolve().relative_to(root).as_posix()
        except ValueError:
            raise Refusal(f"cases {src}: outside the repository {root.as_posix()}") from None
        held = read_git_stdout(root, "--literal-pathspecs", "ls-tree", "HEAD", "--", rel).split()
        if len(held) < 3 or held[2] != read_git_stdout(root, "hash-object", "--", rel).strip():
            raise Refusal(f"cases {src}: untracked, or modified since HEAD; commit the file, since the cases are fixed before the run")
    elif HEX40.fullmatch(src):
        if f" blob {src.lower()}\t" not in read_git_stdout(repo, "ls-tree", "-r", "--full-tree", "HEAD"):
            raise Refusal(f"cases {src}: no file of HEAD's tree holds this blob")
    else:
        read_git_stdout(repo, "rev-parse", "--verify", "--quiet", src.partition(":")[0] + "^{commit}")


def derive_tree_paths(case, trees):
    """The paths `house_index.py --bench` laid out for `case` under `trees`, absolute: `tree`, `index` and, where the
    case carries a `core_point_sha`, `core_tree`, its folder's one other tree. Refused naming the path that is absent."""
    if not all(isinstance(case.get(k), str) and case[k] for k in ("short", "repo")):
        raise Refusal(f"case {case['id']}: no `short` and `repo`, so --trees names no folder of it")
    base = pathlib.Path(trees).resolve() / case["short"]
    out = {"tree": base / case["repo"], "index": base / "house-index.md"}
    if case.get("core_point_sha"):
        other = [d for d in sorted(base.iterdir()) if d.is_dir() and d.name != case["repo"]] if base.is_dir() else []
        if len(other) != 1:
            raise Refusal(f"case {case['id']}: {base.as_posix()} holds {len(other)} other tree(s), not the one its `core_point_sha` names")
        out["core_tree"] = other[0]
    for key, path in out.items():
        if not (path.is_file() if key == "index" else path.is_dir()):
            raise Refusal(f"case {case['id']}: no `{key}` at {path.as_posix()}")
    return {key: path.as_posix() for key, path in out.items()}


def print_blind_cases(instance, src, trees=None, repo="."):
    """`--blind`'s one line, printed only once every case has passed every rule."""
    if instance not in INSTANCES:
        raise Refusal(f"instance {instance!r}: not one of {', '.join(INSTANCES)}")
    hook = INSTANCES[instance].get("case_input")
    if hook is None:
        raise Refusal(f"{instance} is not dispatchable: it declares no `case_input` hook, so nothing says what an agent may see of a case")
    check_committed_source(src, repo)
    cases = read_case_list(src, repo)
    if not any(c.get("control") is True for c in cases) and not all(c.get("held_out") is True for c in cases):
        raise Refusal(f"cases {src}: the corpus must carry controls, and no case of {len(cases)} has `control` true")
    print(json.dumps([{"id": c["id"], "input": dict(hook(c), **(derive_tree_paths(c, trees) if trees else {}))} for c in cases]))


def resolve_code_record():
    """The playbook-render kit's `code_record` module, found through the inline `resolve_kit_dir` and imported at
    use, as `resolve_runlog_extract` reaches runlog. Refused `unarmed` where no such kit resolves or loads."""
    try:
        kit = resolve_kit_dir("playbook", "code_record.py", pathlib.Path(__file__).absolute().parent)
    except LookupError as exc:
        raise Refusal(f"unarmed: {exc}") from None
    if str(kit) not in sys.path:
        sys.path.insert(0, str(kit))
    try:
        import code_record  # noqa: E402  the playbook-render kit's, on the path just added
    except ImportError as exc:
        raise Refusal(f"unarmed: {kit.as_posix()}/code_record.py does not load ({exc})") from None
    return code_record


def resolve_commit_trailers():
    """The memory-tree kit's `commit_trailers` module, the one trailer reader, found and imported as
    `resolve_code_record` reaches its own. Refused `unarmed` where no such kit resolves or loads."""
    try:
        kit = resolve_kit_dir("memory-tree", "commit_trailers.py", pathlib.Path(__file__).absolute().parent)
    except LookupError as exc:
        raise Refusal(f"unarmed: {exc}") from None
    if str(kit) not in sys.path:
        sys.path.insert(0, str(kit))
    try:
        import commit_trailers  # noqa: E402  the memory-tree kit's, on the path just added
    except ImportError as exc:
        raise Refusal(f"unarmed: {kit.as_posix()}/commit_trailers.py does not load ({exc})") from None
    return commit_trailers


def derive_code_population(repo, rev):
    """`{path: kit}` of P at `rev` (TOOL-dLinkedLibrary-16 section 4 "The counts"): the `code_file` rows of
    `derive_code_record(repo, rev)` outside `memory/`, not ending `.md` and not skipped, each with its kit, ""
    for none. Refused: a degraded record, and any refusal the record raises."""
    cr = resolve_code_record()
    try:
        rec = cr.derive_code_record(pathlib.Path(repo).absolute(), rev)
        if rec.degraded:
            raise Refusal(f"code record at {rev}: degraded ({rec.degraded}), so P is unread")
        return {p: kit for p, _blob, _lang, kit, _test, skipped in rec.code_file
                if not skipped and p.split("/")[0] != MEMORY_ROOT and not p.endswith(".md")}
    except (cr.CodeRecordError, cr.PolicyRefused, cr.ti.TagError, OSError) as exc:
        raise Refusal(f"code record at {rev}: {exc}") from None


def read_code_seed(repo, rev, spec, population):
    """A unit's seed (TOOL-dLinkedLibrary-16 S3): the paths of `population` its spec at `rev` declares under
    `### Files touched`, in the spec's order, read by `extract_files_touched` of the `check-spec-tokens.py` in
    this kit's tool root, loaded by path. `[]` for a spec with no such sub-head or none of P, which each
    caller refuses or skips. Refused: no such checker, and a checker that does not load."""
    path = KIT_DIR.parent / "check-spec-tokens.py"
    if not path.is_file():
        raise Refusal(f"seed of {spec}: no {path.as_posix()}, whose extract_files_touched reads it")
    try:
        loader = importlib.util.spec_from_file_location("check_spec_tokens", path)
        tokens = importlib.util.module_from_spec(loader)
        loader.loader.exec_module(tokens)
        read = tokens.extract_files_touched(read_raw_output(f"{rev}:{spec}", repo), set(population))
    except (ImportError, OSError, SyntaxError) as exc:
        raise Refusal(f"seed of {spec}: {path.as_posix()} does not read it ({exc})") from None
    return [p for p in (read[0] if read else []) if p in population]


def render_code_slot(clone, seed, cap=SLOT_CAP):
    """`(rows, last)` (TOOL-dLinkedLibrary-16 S3): the rows `code_record.py neighbourhood <seed>` prints with `clone`
    as its working directory, in its order, adding none past `cap` bytes; `last` is the file of the last row
    kept where the cap cut the render, else None. The verb writes only the node index under the clone's git
    directory, so it runs before the clean check. Refused: an empty seed, a seed path opening `-`, which the
    verb's parser would read as an option, no playbook-render kit, and any exit but 0, named."""
    if not seed:
        raise Refusal("slot: an empty seed renders nothing")
    if any(p.startswith("-") for p in seed):
        raise Refusal(f"slot: seed path(s) {', '.join(p for p in seed if p.startswith('-'))} open `-`, read as an option")
    try:
        kit = resolve_kit_dir("playbook", "code_record.py", KIT_DIR)
    except LookupError as exc:
        raise Refusal(f"unarmed: {exc}") from None
    try:
        proc = subprocess.run([sys.executable, str(kit / "code_record.py"), "neighbourhood", *seed], cwd=str(clone),
                              capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
    except OSError as exc:
        raise Refusal(f"slot in {clone}: code_record.py neighbourhood could not run ({exc})") from None
    if proc.returncode:
        raise Refusal(f"slot in {clone}: code_record.py neighbourhood exited {proc.returncode}: "
                      f"{(proc.stderr or proc.stdout).strip()[:300]}")
    rows, size = [], 0
    for row in proc.stdout.splitlines():
        size += len(row.encode("utf-8")) + 1
        if size > cap:   # ponytail: a first row past the cap keeps nothing and names no file
            return rows, SLOT_ROW.match(rows[-1]).group(1) if rows else None
        rows.append(row)
    return rows, None


def measure_read_files(path, population):
    """The paths of `population` one builder transcript read (TOOL-dLinkedLibrary-16 S5): each `Read` call's
    `file_path`, and each path word runlog's `derive_read_paths` reads off a shell command, the one definition of
    a shell read the read hook's notes take too (TOOL-dLinkedLibrary-52 S51). A word names a path of P when it
    equals it or ends `/<path>`, so a clone's absolute path reads as its tracked path; each path counts once. A
    `sed -i` operand counts too, since an in-place edit reads its file first. Not read: a path a `Grep` or `Glob`
    printed, and a read nested in `bash -c`."""
    ex = resolve_runlog_extract()
    words = set()
    for kind, _id, name, value in read_transcript_calls(path):
        if kind != "use":
            continue
        if name == "Read":
            words.add(value.get("file_path"))
        elif name in ex.SHELL_TOOLS and isinstance(value.get("command"), str):
            words.update(ex.derive_read_paths(value["command"]))
    names = {w.replace("\\", "/") for w in words if isinstance(w, str)}
    # ponytail: P times the words read, a few hundred by a few hundred per run
    return {p for p in population if any(n == p or n.endswith("/" + p) for n in names)}


def derive_code_corpus(repo=".", research=RESEARCH_UNIT):
    """`[{unit, commit, parent, spec, brief, files, kits, seed, line}]` (TOOL-dLinkedLibrary-16 S2): `research` first,
    then the CORPUS_SIZE most recent CLOSED Tier-2 units at HEAD whose build commit changes at least
    CORPUS_FILES files of P at its parent in at least CORPUS_KITS kits, each with its spec and a brief at that
    parent and a seed holding a path of P. A unit's build commit is its one non-merge commit carrying its
    `Pass:` trailer that changes a path outside `memory/` not ending `.md`; a unit with none or several is no
    candidate. A brief is `<date>-prompt-<unit>-brief.md` or `-build-brief.md` under its build's `prompts/`.
    Refused: a research unit with no CLOSED Tier-2 spec, spec or brief at its parent, or seed in P."""
    specs = {}
    for line in read_git_stdout(repo, "grep", "-l", "-E", CLOSED_TIER2, "HEAD", "--",
                                f"{MEMORY_ROOT}/builds/*/spec/*.md").splitlines():
        spec = line.partition(":")[2]
        specs[spec.rsplit("/", 1)[-1].partition("-spec-")[2].removesuffix(".md")] = spec
    try:
        commits = resolve_commit_trailers().read_commits(
            repo, ("--no-merges", "--grep=^Pass: ", "HEAD"), ("Pass",), files=True,
            run=lambda top, argv: read_git_stdout(top, *argv).encode("utf-8"))
    except ValueError as exc:
        raise Refusal(f"corpus: {exc}") from None
    builds = {}
    for commit in commits:
        changed = [f for f in commit["paths"] if f.split("/")[0] != MEMORY_ROOT and not f.endswith(".md")]
        if changed:
            for unit in commit["trailers"]["Pass"]:
                builds.setdefault(unit, []).append((commit["sha"], changed))

    def read_entry(unit, sha, changed):
        """The unit's corpus entry at `sha`'s parent, or None where it has no spec, brief or seed there."""
        spec = specs[unit]
        parent = read_git_stdout(repo, "rev-parse", "--verify", f"{sha}^").strip()
        prompts = f"{spec.rsplit('/spec/', 1)[0]}/prompts/"
        listing = read_git_stdout(repo, "ls-tree", "-r", "--name-only", parent, "--", spec, prompts).splitlines()
        briefs = sorted(p for p in listing if p.endswith((f"-prompt-{unit}-brief.md", f"-prompt-{unit}-build-brief.md")))
        if spec not in listing or not briefs:
            return None
        population = derive_code_population(repo, parent)
        seed = read_code_seed(repo, parent, spec, population)
        hits = [f for f in changed if f in population]
        kits = {population[f] for f in hits} - {""}
        return seed and {"unit": unit, "commit": sha, "parent": parent, "spec": spec, "brief": briefs[-1], "files": len(hits),
                         "kits": len(kits), "seed": seed,
                         "line": f"{unit} {sha[:9]} · spec {spec} · brief {briefs[-1]} · {len(hits)} file(s) of P "
                                 f"in {len(kits)} kit(s) · seed {len(seed)}"}

    unit, commit = research
    if unit not in specs:
        raise Refusal(f"corpus: the research unit {unit} has no CLOSED Tier-2 spec at HEAD")
    sha = read_git_stdout(repo, "rev-parse", "--verify", f"{commit}^{{commit}}").strip()
    changed = read_git_stdout(repo, "diff-tree", "-r", "--no-renames", "--no-commit-id", "--name-only", sha).splitlines()
    first = read_entry(unit, sha, [f for f in changed if f.split("/")[0] != MEMORY_ROOT and not f.endswith(".md")])
    if not first:
        raise Refusal(f"corpus: the research unit {unit} has no spec, brief or seed of P at {commit}'s parent")
    chosen, seen = [first], {}
    for unit, rows in builds.items():
        seen[unit] = rows[0][0] if len(rows) == 1 else None
    for unit, sha in seen.items():   # the log's order, newest build commit first
        if len(chosen) > CORPUS_SIZE:
            break
        if sha is None or unit not in specs or unit == research[0]:
            continue
        changed = builds[unit][0][1]
        if len(changed) < CORPUS_FILES:
            continue
        entry = read_entry(unit, sha, changed)
        if entry and entry["files"] >= CORPUS_FILES and entry["kits"] >= CORPUS_KITS:
            chosen.append(entry)
    return chosen


def derive_code_verdict(manifest, arms=None, repo="."):
    """The code-replay experiment's lines (TOOL-dLinkedLibrary-16 S6): the arms, the parsed counts and the
    pairing, one line per run (`read_files`, `lookups`) and per unit, both recalls, each arm's median counts,
    reported and deciding nothing, then `verdict win` or `verdict lose`.

    `units` is one `{case, unit, commit, spec, brief, slot, last}` per corpus unit, `slot` the rows
    `render_code_slot` kept and `last` its cut or null; `candidates` one `{case, arm, clone, head, status,
    transcript}` per run, `status` the clone's status before its call. Two arms, `settings.code` false in one and
    true in the other. Per unit, R is the union of the `without` arm's `read_files`; the slot's recall is the
    files of R its rows name and the seed's those it holds, each summed over the units and divided by R's summed
    size, so the slot wins only where it names more. The `with` arm's reads decide nothing. Refused, never a
    score: a case one arm answered and the other did not, named by `derive_paired_cases`'s unanswered ids; a
    status not empty; a transcript that is not a file, named; a seed with no path of P; a slot past SLOT_CAP;
    and an empty R."""
    arms = manifest["arms"] if arms is None else arms
    units, candidates = manifest.get("units"), manifest.get("candidates")
    if not isinstance(units, list) or not units or not all(
            isinstance(u, dict) and set(u) == UNIT_KEYS and isinstance(u["slot"], list)
            and all(isinstance(r, str) and SLOT_ROW.match(r) for r in u["slot"])
            and all(isinstance(u[k], str) and u[k] for k in UNIT_KEYS - {"slot", "last"})
            and (u["last"] is None or isinstance(u["last"], str)) for u in units):
        raise Refusal(f"units: not a non-empty list of {{{', '.join(sorted(UNIT_KEYS))}}}, `slot` the rendered rows "
                      "and `last` a file or null")
    cases = [u["case"] for u in units]
    if len(set(cases)) != len(cases):
        raise Refusal(f"units: a case named twice in {', '.join(cases)}")
    check_case_evidence("code-replay", [{"id": u["case"], "subject": [u["commit"], u["spec"]]} for u in units])
    flags = {a["name"]: a["settings"].get("code") for a in arms}
    if len(arms) != 2 or not any(v is True for v in flags.values()) or not any(v is False for v in flags.values()):
        raise Refusal(f"arms: {json.dumps(flags)} — the code experiment takes two arms, `settings.code` false in one and true in the other")
    without = next(n for n, v in flags.items() if v is False)
    runs = {a["name"]: [] for a in arms}
    if not isinstance(candidates, list):
        raise Refusal(f"candidates {candidates!r}: not a list of {{{', '.join(sorted(RUN_KEYS))}}}, one per run")
    for i, c in enumerate(candidates):
        if not isinstance(c, dict) or set(c) != RUN_KEYS or not all(isinstance(c[k], str) for k in RUN_KEYS):
            raise Refusal(f"candidates[{i}]: not an object of exactly {', '.join(sorted(RUN_KEYS))}, each a string")
        if c["arm"] not in runs:
            raise Refusal(f"candidates[{i}] (case {c['case']}): arm {c['arm']!r} is not a declared arm")
        if c["status"]:
            raise Refusal(f"candidates[{i}] (case {c['case']}, clone {c['clone']}): its status before the call is "
                          f"{c['status']!r}, not empty, so the run is not scored")
        runs[c["arm"]].append(c)
    paired, unanswered = derive_paired_cases(cases, {a: [c["case"] for c in rs] for a, rs in runs.items()})
    gaps = [f"case {case} unanswered by {a}" for a, ids in unanswered.items() for case in ids]
    if gaps:
        raise Refusal(f"unpaired: {'; '.join(gaps)}, so a partial population is never scored")
    for c in candidates:
        if not pathlib.Path(repo, c["transcript"]).is_file():
            raise Refusal(f"transcript {c['transcript']}: no such file (case {c['case']}, arm {c['arm']}, clone {c['clone']})")
    head = (check_one_variable(arms) + measure_parsed(arms, runs)
            + [render_population(paired, len(cases), unanswered, a["name"]) for a in arms])
    lines, slot_hits, seed_hits, total = [], 0, 0, 0
    counts = {a: ([], []) for a in runs}
    for u in units:
        if len("\n".join(u["slot"]).encode("utf-8")) > SLOT_CAP:
            raise Refusal(f"unit {u['unit']}: its slot holds more than {SLOT_CAP} bytes, past the cap it is cut at")
        parent = read_git_stdout(repo, "rev-parse", "--verify", f"{u['commit']}^").strip()
        population = derive_code_population(repo, parent)
        seed = set(read_code_seed(repo, parent, u["spec"], population))
        if not seed:
            raise Refusal(f"unit {u['unit']}: its seed, {u['spec']}'s Files touched, holds no path of P at {parent[:9]}")
        named = {SLOT_ROW.match(r).group(1) for r in u["slot"]}
        reached = set()
        for a, rs in runs.items():
            for c in rs:
                if c["case"] != u["case"]:
                    continue
                transcript = pathlib.Path(repo, c["transcript"])
                files, n = measure_read_files(transcript, population), measure_existence_searches(transcript)
                counts[a][0].append(len(files))
                counts[a][1].append(n)
                lines.append(f"run {u['case']} {a} {c['clone']} at {c['head'][:9]}: read_files {len(files)} · lookups {n}")
                if a == without:
                    reached |= files
        if not reached:
            raise Refusal(f"unit {u['unit']}: R is empty, the {without} arm read no file of P, so no recall is defined")
        slot_hits, seed_hits, total = slot_hits + len(reached & named), seed_hits + len(reached & seed), total + len(reached)
        lines.append(f"unit {u['case']} {u['unit']} {u['commit']}: P {len(population)} · seed {len(seed)} · slot "
                     f"{len(named)} file(s)" + (f", cut after {u['last']}" if u["last"] else "") + f" · R {len(reached)} · "
                     f"slot names {len(reached & named)} · seed names {len(reached & seed)}")
    figures = [f"recall slot: {slot_hits} of {total}", f"recall seed: {seed_hits} of {total}"]
    figures += [f"median {a}: read_files {statistics.median(reads):g} · lookups {statistics.median(looks):g} over "
                f"{len(reads)} run(s), reported and deciding nothing" for a, (reads, looks) in counts.items()]
    return head + lines + figures + [f"verdict {'win' if slot_hits > seed_hits else 'lose'}"]


def render_transcript(calls):
    """One transcript's text: each `(id, (tool, input), result)` as the assistant line carrying the call, then
    the user line carrying its result."""
    return "".join(json.dumps({"type": kind, "message": {"content": [body]}}) + "\n" for tid, (name, given), result in calls
                   for kind, body in (("assistant", {"type": "tool_use", "id": tid, "name": name, "input": given}),
                                      ("user", {"type": "tool_result", "tool_use_id": tid, "content": result})))


def check_code_plant(case):
    """`(lines, why)` of one code-replay plant (TOOL-dLinkedLibrary-16 S8, section 6's criteria), over a scratch
    repository under the temp folder: a base commit of two kits, a test and six specs with their briefs, the slot
    rendered there, then one `Pass:`-trailered build commit per spec, and canned builder transcripts under a
    private projects root. `why` is None where the plant reads as its criterion says, the text of what it read
    otherwise, and `("skip", reason)` where no runlog or playbook-render kit resolves.

    counts (AC1) · slot (AC2) · verdict (AC3) · unpaired (AC4) · corpus (AC5's rule, its research unit planted)."""
    if case not in CODE_PLANTS:
        raise Refusal(f"plant {case!r}: not one of {', '.join(CODE_PLANTS)}")
    try:
        resolve_runlog_extract()
        resolve_code_record()
    except Refusal as exc:
        return [], ("skip", f"no runlog or playbook-render kit resolves beside this kit: {exc}")
    core, use, seed = "tools/ka/core.py", "tools/kb/use.py", ["tools/ka/core.py"]
    files = {"tools/ka/kit.toml": 'id = "ka"\n', core: "def f():\n    return 1\n", "tools/ka/helper.py": "def h():\n    return 2\n",
             "tools/ka/a1.py": "A1 = 1\n", "tools/ka/a2.py": "A2 = 2\n", "tools/kb/kit.toml": 'id = "kb"\n',
             use: "from core import f\n\n\ndef g():\n    return f()\n", "tools/kb/more.py": "M = 1\n",
             "tests/test_core.py": "from core import f\n\n\ndef test_f():\n    f()\n"}
    for n in range(1, 7):
        files[f"{MEMORY_ROOT}/builds/bx/spec/2026-01-01-spec-TOOL-bX-{n}.md"] = (
            f"**Status:** CLOSED · rev-1 · 2026-01-01 · node a · {'Tier-1' if n == 6 else 'Tier-2'} · base 0 · order {n}\n\n"
            f"### Files touched (estimate)\n\n- `{core}`\n")
        files[f"{MEMORY_ROOT}/builds/bx/prompts/2026-01-01-prompt-TOOL-bX-{n}-build-brief.md"] = "the brief\n"
    spec = f"{MEMORY_ROOT}/builds/bx/spec/2026-01-01-spec-TOOL-bX-1.md"
    both = [core, "tools/ka/helper.py", "tools/ka/a1.py", use, "tools/kb/more.py"]
    builds = [[core], both, both, [core, "tools/ka/helper.py", use, "tools/kb/more.py", "tools/kb/new.py", f"{MEMORY_ROOT}/n.txt"],
              ["tools/ka/kit.toml", core, "tools/ka/helper.py", "tools/ka/a1.py", "tools/ka/a2.py"], both]
    with tempfile.TemporaryDirectory(prefix="k16") as tmp:
        repo, projects = pathlib.Path(tmp, "r"), pathlib.Path(tmp, "projects", "k16")
        projects.mkdir(parents=True)
        subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], capture_output=True, check=True)
        subprocess.run(["git", "-C", str(repo), "config", "core.autocrlf", "false"], capture_output=True, check=True)

        def write_commit(changes, n, unit=None):
            for rel, text in changes.items():
                pathlib.Path(repo, rel).parent.mkdir(parents=True, exist_ok=True)
                pathlib.Path(repo, rel).write_text(text, encoding="utf-8", newline="\n")
            stamp = f"2026-01-01T00:00:{n:02d}+00:00"
            env = {**os.environ, "GIT_AUTHOR_DATE": stamp, "GIT_COMMITTER_DATE": stamp}
            for argv in (["add", "-A"], ["-c", "user.name=p", "-c", "user.email=p@p", "commit", "-qm",
                                         f"commit {n}" + (f"\n\nPass: {unit}\n" if unit else "")]):
                subprocess.run(["git", "-C", str(repo), *argv], capture_output=True, check=True, env=env)
            return read_git_stdout(repo, "rev-parse", "HEAD").strip()

        def write_transcript(name, reads, extra=()):
            path = projects / f"{name}.jsonl"
            path.write_text(render_transcript([(f"t{i}", ("Read", {"file_path": f"{repo.as_posix()}/{p}"}), "x")
                                               for i, p in enumerate(reads)] + list(extra)), encoding="utf-8")
            return path.as_posix()

        def read_refusal(fn):
            try:
                fn()
            except Refusal as exc:
                return str(exc)
            return None

        base = write_commit(files, 0)
        rows, last = render_code_slot(repo, seed)
        cut = render_code_slot(repo, seed, sum(len(r.encode("utf-8")) + 1 for r in rows[:2])) if case == "slot" else None
        made = [write_commit({p: (pathlib.Path(repo, p).read_text(encoding="utf-8") if pathlib.Path(repo, p).exists() else "")
                              + "# edit\n" for p in paths}, n, f"TOOL-bX-{n}") for n, paths in enumerate(builds, 1)]

        def build_manifest(reads, slot, cut_at=None, cases=("u1",), skip=()):
            return {"instance": "code-replay",
                    "units": [{"case": c, "unit": "TOOL-bX-1", "commit": made[0], "spec": spec, "slot": slot, "last": cut_at,
                               "brief": f"{MEMORY_ROOT}/builds/bx/prompts/2026-01-01-prompt-TOOL-bX-1-build-brief.md"} for c in cases],
                    "candidates": [{"case": c, "arm": arm, "clone": f"k{c[1:]}{'w' if arm == 'with' else 'o'}{n}", "head": base,
                                    "status": "", "transcript": write_transcript(f"{c}-{arm}-{n}", reads[arm])}
                                   for c in cases for arm in ("without", "with") for n in (1, 2) if (c, arm) not in skip],
                    "arms": [{"name": "without", "settings": {"code": False}, "dispatched": 2 * len(cases)},
                             {"name": "with", "base": "without", "settings": {"code": True}, "dispatched": 2 * len(cases)}]}

        if case == "counts":
            path = write_transcript("counts", [core, use, spec], [
                ("s1", ("Bash", {"command": "sed -n 1,5p tools/ka/helper.py | head"}), "x"),
                ("g1", ("Grep", {"pattern": "f"}), "x"), ("g2", ("Grep", {"pattern": "g"}), "x")])
            got = measure_read_files(path, derive_code_population(repo, base))
            n = measure_existence_searches(path)
            return ([f"counts: read_files {len(got)} ({', '.join(sorted(got))}) · lookups {n}"],
                    None if (len(got), n) == (3, 2) else f"read {len(got)} file(s) and {n} lookup(s), not 3 and 2")
        if case == "slot":
            want = [(core, "def"), (use, "caller f"), ("tests/test_core.py", "test f"),
                    *((f"tools/ka/{p}", "sibling") for p in ("a1.py", "a2.py", "helper.py", "kit.toml"))]
            got = [(SLOT_ROW.match(r).group(1), r.split(" · ")[-1]) for r in rows]
            lines = [f"slot: {r}" for r in rows] + [f"slot cut: {r}" for r in cut[0]] + [f"slot cut after: {cut[1]}"]
            if got != want or last is not None or any("return" in r for r in rows):
                return lines, f"the render read {got!r}, cut after {last!r}, not {want!r} whole and bodiless"
            if cut != (rows[:2], use):
                return lines, f"the cap past two rows read {cut!r}, not the def and caller rows cut after {use}"
            said = check_experiment(build_manifest({"without": [core, use], "with": [core]}, cut[0], cut[1]), str(repo))
            lines += said
            return lines, None if any(f", cut after {use} ·" in s for s in said) else "the verdict's unit line names no cut"
        if case == "verdict":
            lines = []
            for reads, want in (({"without": [core, use], "with": [core]}, "win"), ({"without": [core], "with": [core]}, "lose"),
                                ({"without": [core], "with": [core, use]}, "lose")):
                said = check_experiment(build_manifest(reads, rows), str(repo))
                lines += said
                recalls = [s.partition(": ")[2] for s in said if s.startswith("recall ")]
                if said[-1] != f"verdict {want}":
                    return lines, f"reads {reads} read {said[-1]!r}, not verdict {want}"
                if want == "lose" and len(set(recalls)) != 1:
                    return lines, f"reads {reads} read recalls {recalls!r}, not two equal ones"
            return lines, None
        if case == "unpaired":
            reads = {"without": [core, use], "with": [core]}
            said = read_refusal(lambda: check_experiment(build_manifest(reads, rows, cases=("u1", "u2"), skip={("u2", "with")}), str(repo)))
            lines = [f"unpaired: refused — {said}"]
            if not said or "case u2 unanswered by with" not in said:
                return lines, f"a case the with arm never answered read {said!r}"
            manifest = build_manifest(reads, rows)
            gone = (projects / "none.jsonl").as_posix()
            manifest["candidates"][1]["transcript"] = gone
            said = read_refusal(lambda: check_experiment(manifest, str(repo)))
            lines.append(f"missing transcript: refused — {said}")
            return lines, None if said and gone in said else f"a transcript path that does not exist read {said!r}"
        got = derive_code_corpus(repo, ("TOOL-bX-1", made[0][:9]))
        names = [e["unit"] for e in got]
        return ([e["line"] for e in got], None if names == ["TOOL-bX-1", "TOOL-bX-3", "TOOL-bX-2"] and got[0]["commit"] == made[0]
                else f"the corpus read {names!r}, not TOOL-bX-1 at {made[0][:9]}, then TOOL-bX-3 and TOOL-bX-2")


def check_experiment(manifest, repo="."):
    """An experiment's lines, every rule before the first figure; a broken rule is a Refusal naming the rule, the arm or case, and the value."""
    why = check_instances()
    if why:
        raise Refusal(why)
    if not isinstance(manifest, dict):
        raise Refusal("manifest: not a JSON object")
    instance = manifest.get("instance")
    if instance not in INSTANCES:
        raise Refusal(f"manifest instance {instance!r}: not one of {', '.join(INSTANCES)}")
    required, optional = INSTANCES[instance]["manifest"]
    unknown, missing = sorted(set(manifest) - required - optional), sorted(required - set(manifest))
    if unknown or missing:
        raise Refusal(f"manifest: {'unknown key(s) ' + ', '.join(unknown) if unknown else ''}"
                      f"{'; ' if unknown and missing else ''}{'missing key(s) ' + ', '.join(missing) if missing else ''}")
    arms = manifest["arms"]
    if not isinstance(arms, list) or not arms:
        raise Refusal("manifest arms: no arm declared")
    seen = set()
    for a in arms:
        if not isinstance(a, dict) or not isinstance(a.get("name"), str) or not a["name"]:
            raise Refusal(f"arm {a!r}: not an object with a `name`")
        if set(a) - ARM_KEYS:
            raise Refusal(f"arm {a['name']}: unknown key(s) {', '.join(sorted(set(a) - ARM_KEYS))}")
        if not isinstance(a.get("settings"), dict):
            raise Refusal(f"arm {a['name']}: no `settings` object, so the variable it varies is undeclared")
        if a["name"] in seen:
            raise Refusal(f"arm {a['name']}: declared twice")
        seen.add(a["name"])
    # TOOL-dFairHearing-32 S12: the manifest's references. Every `base` names another declared arm and the
    # base graph has no cycle; every `union` member is a declared arm. The union's shape is its reader's.
    bases = {a["name"]: a.get("base") for a in arms}
    for name, base in bases.items():
        if base is not None and (not isinstance(base, str) or base not in seen or base == name):
            raise Refusal(f"arm {name}: base {base!r} is not another declared arm")
    for name in bases:
        chain = [name]
        while bases[chain[-1]] is not None:
            if bases[chain[-1]] in chain:
                raise Refusal(f"arm {name}: its base chain {' -> '.join(chain + [bases[chain[-1]]])} is a cycle, so no arm is its root")
            chain.append(bases[chain[-1]])
    union = manifest.get("union")
    stray = [m for v in (union.values() if isinstance(union, dict) else ()) if isinstance(v, list)
             for m in v if isinstance(m, str) and m not in seen]
    if stray:
        raise Refusal(f"union: arm(s) {', '.join(stray)} named but not declared, so they add no coverage")
    return INSTANCES[instance]["experiment"](manifest, arms, repo)


#: Each instance: its readers, its measures, its `case_evidence` hook, its `case_input` hook where its cases are
#: dispatched to agents, and its experiment manifest's
#: keys, required then optional; any other key is refused, so a misspelt rule is never skipped.
INSTANCES = {
    "review-replay": {"readers": (read_raw_output, parse_record_findings, parse_candidates, parse_known_set, read_matched_list),
                      "measure": measure_replay,
                      "case_evidence": derive_replay_evidence, "experiment": measure_replay_experiment,
                      "manifest": ({"instance", "known", "candidates", "arms"}, set())},
    "scouted-seam": {"readers": (read_raw_output, read_scouted_population, read_seam_row, read_judge_cell),
                     "measure": {"grade": measure_scouted_grade, "compare": measure_scouted_compare,
                                 "judged": measure_scouted_judged},
                     "case_evidence": derive_scouted_evidence, "case_input": derive_scouted_seam_input,
                     "experiment": measure_scouted_experiment,
                     "manifest": ({"instance", "cases", "results", "arms"}, {"heldOut", "judge", "union"})},
    "map-replay": {"readers": (read_raw_output, read_map_known, parse_record_findings, parse_candidates, read_transcript_calls),
                   "measure": derive_map_verdict,
                   "case_evidence": derive_replay_evidence, "experiment": measure_map_experiment,
                   "manifest": ({"instance", "known", "candidates", "arms", "map"}, set())},
    "code-replay": {"readers": (read_raw_output, read_code_seed, read_transcript_calls),
                    "measure": derive_code_verdict,
                    "case_evidence": derive_replay_evidence, "experiment": derive_code_verdict,
                    "manifest": ({"instance", "units", "candidates", "arms"}, set())},
    "bug-class-intent": {"readers": (read_raw_output, read_scouted_population, read_class_answer),
                         "measure": measure_class_verdict,
                         "case_evidence": derive_class_evidence, "case_input": derive_class_input,
                         "experiment": measure_class_experiment,
                         "manifest": ({"instance", "cases", "results", "arms"}, set())},
}


def check_instances():
    """None when the table holds every instance the factory exists for, each with its `case_evidence` hook, else a refusal naming the gap."""
    missing = [k for k in INSTANCE_KEYS if k not in INSTANCES]
    if missing:
        return f"INSTANCES lacks {', '.join(missing)}: the factory needs every one of {', '.join(INSTANCE_KEYS)}"
    hookless = [k for k, v in INSTANCES.items() if not callable(v.get("case_evidence"))]
    return f"INSTANCES entry {', '.join(hookless)} declares no `case_evidence` hook, so its cases' evidence is unread" if hookless else None


# ---- the conformance arm: no second scorer pairs variants with cases outside this factory.
ALL_CALL = re.compile(rb"\ball\s*\(")
COMPREHENSIONS = (ast.ListComp, ast.SetComp, ast.GeneratorExp, ast.DictComp)


#: The memory tree's root directory, whose record folders hold committed bench code, never a second scorer.
MEMORY_ROOT = "memory"


def scan_pairing_sites(root):
    """`<path>:<line>` of each pairing comprehension in the tracked `*.py` at and below `root`, this file excepted.

    A pairing comprehension filters on `all()` over a generator ranging over a second population whose
    element is `<outer case> in <inner variant>`, or an `is not None` test naming both. A file that does
    not parse is named too: it is unread. A path under `MEMORY_ROOT/` is excluded by rule
    (TOOL-dFairHearing-23 S25): at a repository-root install `root` is the repository, whose record
    folders keep benches the factory replaced. Refused, never `[]`, when the `git ls-files` read fails or
    lists no `*.py` (TOOL-dFairHearing-27 S30): a walk over nothing names no site and proves nothing.
    """
    root = pathlib.Path(root)
    try:
        proc = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--", "*.py"], capture_output=True, check=False)
    except OSError as exc:
        raise Refusal(f"scan_pairing_sites {root.as_posix()}: `git ls-files` could not run ({exc})") from None
    if proc.returncode:
        raise Refusal(f"scan_pairing_sites {root.as_posix()}: `git ls-files` exited {proc.returncode}: "
                      f"{proc.stderr.decode('utf-8', 'replace').strip() or 'no stderr'}")
    files = [f for f in proc.stdout.decode("utf-8").split("\0") if f]
    if not files:
        raise Refusal(f"scan_pairing_sites {root.as_posix()}: `git ls-files` lists no *.py, so the walk graded nothing")

    def extract_names(node):
        return {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}

    sites = []
    for rel in sorted(files):
        if pathlib.PurePosixPath(rel).name == pathlib.Path(__file__).name or rel.split("/")[0] == MEMORY_ROOT:
            continue
        data = (root / rel).read_bytes()
        if not ALL_CALL.search(data):
            continue
        try:
            tree = ast.parse(data)
        except SyntaxError as exc:
            sites.append(f"{rel}:{exc.lineno or 0} unparseable")
            continue
        for node in ast.walk(tree):
            if not isinstance(node, COMPREHENSIONS):
                continue
            outer = set().union(*(extract_names(g.target) for g in node.generators))
            outer_iters = {ast.dump(g.iter) for g in node.generators}
            for cond in (c for g in node.generators for c in g.ifs):
                for call in ast.walk(cond):
                    if not (isinstance(call, ast.Call) and isinstance(call.func, ast.Name) and call.func.id == "all"
                            and len(call.args) == 1 and isinstance(call.args[0], ast.GeneratorExp)):
                        continue
                    gen = call.args[0]
                    if any(ast.dump(g.iter) in outer_iters for g in gen.generators):
                        continue
                    inner = set().union(*(extract_names(g.target) for g in gen.generators))
                    test = gen.elt
                    if not (isinstance(test, ast.Compare) and len(test.ops) == 1):
                        continue
                    left, right = extract_names(test.left), extract_names(test.comparators[0])
                    member = isinstance(test.ops[0], ast.In) and left & outer and right & inner
                    present = (isinstance(test.ops[0], ast.IsNot) and isinstance(test.comparators[0], ast.Constant)
                               and test.comparators[0].value is None and left & outer and left & inner)
                    if member or present:
                        sites.append(f"{rel}:{node.lineno}")
    return list(dict.fromkeys(sites))


# ---- self-test. The proof reads aScoutedSeam's committed blobs; the rest are inline fixtures.
PROOF_COMMIT = "b0fe68f30"
PROOF_DIR = "memory/builds/aScoutedSeam/build"
GRADER_BLOB = "a03896116e3c5cbf853affda241c22d8408cb945"
PLANTED = 'def pair(cases, arms):\n    return [c for c in cases if all(c["id"] in rows for rows in arms.values())]\n'
FIXTURE_CASES = [{"id": "a", "point": "p", "ground_truth": [{"path": "x.py", "symbol": "f"}]},
                 {"id": "b", "point": "p", "ground_truth": []}, {"id": "c", "point": "p", "ground_truth": []}]
FIXTURE_RESULTS = {v: {"a": {"seams": [{"path": "x.py", "symbol": "f", "binding": "MUST"}]}, "b": {"seams": []}}
                   for v in ("v1", "v2", "v3", "v4")}
EXPERIMENT_CASES = [{"id": "a", "point": "p", "sha": "a" * 40, "ground_truth": [{"path": "x.py", "symbol": "f", "why": "the seam"}]},
                    {"id": "b", "point": "p", "sha": "b" * 40, "ground_truth": [{"path": "y.py", "symbol": "g", "why": "the seam"}]},
                    {"id": "c", "point": "p", "sha": "c" * 40, "ground_truth": []}]
EXPERIMENT_HELD = [{"id": "h", "point": "p", "sha": "d" * 40, "ground_truth": [{"path": "w.py", "symbol": "k", "why": "the seam"}]}]
EXPERIMENT_SEAMS = {cid: {"seams": [{"path": p, "symbol": s, "binding": "MUST"}]} for cid, p, s in
                    (("a", "x.py", "f"), ("b", "y.py", "g"), ("c", "z.py", "h"), ("h", "w.py", "k"))}
# m1b's reply on `c` did not parse; m1b@medium was judged on `b` alone, so the union reads `a` from m1b only.
EXPERIMENT_RESULTS = {"m1b": {**EXPERIMENT_SEAMS, "c": {"error": "no reply"}}, "m1b@medium": EXPERIMENT_SEAMS,
                      "judge2": {"m1b": {"a": {"primary": True, "covered": [0]}, "b": {"primary": False, "covered": []},
                                         "h": {"primary": True, "covered": [0]}},
                                 "m1b@medium": {"b": {"primary": True, "covered": [0]}}}}
EXPERIMENT_KEY = {"a": {"ARM-A": "m1b", "ARM-B": "m1b@medium"}, "b": {"ARM-A": "m1b@medium", "ARM-B": "m1b"},
                  "c": {"ARM-A": "m1b", "ARM-B": "m1b@medium"}}
#: The method's own experiment: the cases and results at this commit, and the held-out file frozen at b6c828a92.
UNION_PROOF_COMMIT = "5f8ef021d"
PROOF_CASES = "-aScoutedSeam-1-3-cases.json"
PROOF_RESULTS = "-aScoutedSeam-1-5-results.json"
HELD_OUT_FILE = "-aScoutedSeam-1-13-held-out-cases.json"  # each a record's name ending under PROOF_DIR


def derive_proof_path(top, commit, ending):
    """The one record `commit` holds under `PROOF_DIR` whose name ends `ending`, repo-relative; refused
    unless exactly one does. Read from the commit, so nothing in today's tree moves the answer."""
    proc = subprocess.run(["git", "-C", str(top), "ls-tree", "--name-only", commit, PROOF_DIR + "/"],
                          capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
    if proc.returncode:
        raise Refusal(f"proof: `git ls-tree {commit}` exited {proc.returncode}: {proc.stderr.strip() or 'no stderr'}")
    found = [p for p in proc.stdout.splitlines() if p.endswith(ending)]
    if len(found) != 1:
        raise Refusal(f"proof: {len(found)} record(s) under {PROOF_DIR} at {commit} end {ending}, not one")
    return found[0]


def read_proof_tree():
    """The checkout holding aScoutedSeam's records, or None: the proof's population exists only there."""
    try:
        proc = subprocess.run(["git", "-C", str(KIT_DIR), "rev-parse", "--show-toplevel"], capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
    except OSError:
        return None
    top = pathlib.Path(proc.stdout.strip()) if proc.returncode == 0 else None
    return top if top and (top / "memory" / "builds" / "aScoutedSeam").is_dir() else None


def run_selftest():
    top = read_proof_tree()
    no_tree = ("skip", "no aScoutedSeam records in this tree")

    def check_refused(fn, *needles):
        try:
            fn()
        except Refusal as exc:
            return None if all(n in str(exc) for n in needles) else f"refused without naming {needles}: {exc}"
        return f"not refused; wanted a refusal naming {needles}"

    def check_paired_refuses():
        return (check_refused(lambda: derive_paired_cases(["a", "b"], {"x": ["a"], "y": ["b"]}), "empty pairing", "x", "y")
                or check_refused(lambda: derive_paired_cases(["a", "b"], {"x": ["a", "z"]}), "x", "z", "outside")
                or check_refused(lambda: derive_paired_cases(["a", "b"], {"x": ["a"], "y": []}), "y", "no case")
                or (None if derive_paired_cases(["c", "a", "b"], {"y": ["b", "a"], "x": ["a", "b", "c"]})
                    == (["a", "b"], {"y": ["c"], "x": []}) else "the pairing left case order or argument order"))

    def check_row_refuses():
        rows = {"v": {"a": {"seams": []}, "b": {"why": "no seams"}}}
        return check_refused(lambda: measure_scouted_grade(FIXTURE_CASES, rows, "v"), "arm v", "case b", "seams")

    def check_tag_section():
        want = [("x.md:[supervise] Relaunch, [spawn] first bullet", ("x.md", "[supervise]")), ("x.md:§2 [act]", ("x.md", "[act]")),
                ("x.md:§2 S5", ("x.md", "section.scope")), ("x.md:[section.gates] leg", ("x.md", "section.gates")),
                ("x.md:status header", None)]
        bad = next((f"{ref!r} read as {extract_tag_ref(ref)!r}, not {w!r}" for ref, w in want if extract_tag_ref(ref) != w), None)
        if bad:
            return bad
        known = [{"id": "1", "path": "x.md", "line": "[supervise]"}]
        cands = [{"lens": "l", "ref": "x.md:[supervise]", "path": "x.md", "line": "[supervise]"},
                 {"lens": "l", "ref": "x.md:[spawn]", "path": "x.md", "line": "[spawn]"}]
        score = measure_recall(known, cands, 0)
        return None if [c["ref"] for _, c in score["matched"]] == ["x.md:[supervise]"] else f"window 0 over tags: {score!r}"

    def check_instances_arm():
        if check_instances() is not None:
            return f"refused with both entries present: {check_instances()}"
        held = INSTANCES.pop("scouted-seam")
        try:
            why = check_instances()
        finally:
            INSTANCES["scouted-seam"] = held
        return None if why and "scouted-seam" in why else f"the review-replay entry alone passed: {why!r}"

    def check_scouted_proof():
        if top is None:
            return no_tree
        corpus, results = read_scouted_population(f"{PROOF_COMMIT}:{derive_proof_path(top, PROOF_COMMIT, PROOF_CASES)}",
                                                  f"{PROOF_COMMIT}:{derive_proof_path(top, PROOF_COMMIT, PROOF_RESULTS)}", top)
        grade = measure_scouted_grade(corpus, results, "m1b")[-1]
        compare = "\n".join(measure_scouted_compare(corpus, results, ["m1b", "m1b@medium"]))
        judged = "\n".join(measure_scouted_judged(corpus, results, ["m1cA@medium"]))
        want = [(grade, "paired 19 of 30 · m1b unanswered "), (grade, "· positives 15 solved 10 · items 17/40 ·"),
                (grade, "· graded 19 of 30"), (compare, "\ncommon 19 (15 positive)\n"),
                (compare, "· m1b unanswered "), (compare, "solved 10/15 · items 17/40 · seams 175 · MUST 97 ·"),
                (compare, "· m1b@medium unanswered none · solved 9/15 · items 17/40 · seams 164 · MUST 114 ·"),
                (judged, "judged common 30 (24 positive)\n"), (judged, "primary 17/24 · items 39/59 ·")]
        return next((f"{w!r} not in {text!r}" for text, w in want if w not in text), None)

    def derive_git_tree(root, files):
        """`files` ({relative path: text}) written under `root` and staged in a fresh repository there, the
        tracked population `scan_pairing_sites` walks (TOOL-dFairHearing-27 S30)."""
        for rel, text in files.items():
            pathlib.Path(root, rel).parent.mkdir(parents=True, exist_ok=True)
            pathlib.Path(root, rel).write_text(text, encoding="utf-8")
        for argv in (["init", "-q", "-b", "main"], ["add", "-A"]):
            subprocess.run(["git", "-C", str(root), *argv], capture_output=True, check=True)
        return pathlib.Path(root)

    def check_conformance():
        live = scan_pairing_sites(KIT_DIR)
        if live:
            return f"a pairing outside the factory: {', '.join(live)}"
        with tempfile.TemporaryDirectory() as tmp:
            kit = derive_git_tree(pathlib.Path(tmp, "kit"), {
                "sub/planted.py": PLANTED, "replay_scorer.py": PLANTED,
                "replay_scorer_twin.py": KIT_DIR.joinpath("replay_scorer.py").read_text(encoding="utf-8")})
            planted = scan_pairing_sites(kit)
            if planted != ["sub/planted.py:2"]:
                return f"the planted module, and only it, should be named: {planted!r}"
            if top is None:
                return no_tree
            grader = scan_pairing_sites(derive_git_tree(pathlib.Path(tmp, "grader"), {"bench.py": read_raw_output(GRADER_BLOB, top)}))
        return None if grader == ["bench.py:384", "bench.py:647"] else f"the grader blob read as {grader!r}"

    def check_pairing_walk_arm():
        """TOOL-dFairHearing-27 AC25: the pairing module under a copy's factory directory is named and under its
        memory/ is not; a walk whose `git ls-files` fails, or that lists no `*.py`, refuses by name, never `[]`."""
        with tempfile.TemporaryDirectory() as tmp:
            factory = f"{KIT_DIR.name}/planted.py"
            copy = derive_git_tree(pathlib.Path(tmp, "copy"), {factory: PLANTED, f"{MEMORY_ROOT}/b/planted.py": PLANTED})
            named = scan_pairing_sites(copy)
            if named != [f"{factory}:2"]:
                return f"the copy's pairing sites read {named!r}, not the factory module alone"
            pathlib.Path(tmp, "bare").mkdir()
            empty = derive_git_tree(pathlib.Path(tmp, "empty"), {"x.txt": "no python here\n"})
            return (check_refused(lambda: scan_pairing_sites(pathlib.Path(tmp, "bare")), "scan_pairing_sites", "`git ls-files` exited")
                    or check_refused(lambda: scan_pairing_sites(empty), "scan_pairing_sites", "lists no *.py"))

    def check_deterministic():
        with tempfile.TemporaryDirectory() as tmp:
            cases, res = pathlib.Path(tmp, "cases.json"), pathlib.Path(tmp, "results.json")
            cases.write_text("// a head line the reader skips\n" + json.dumps(FIXTURE_CASES), encoding="utf-8")
            res.write_text(json.dumps(FIXTURE_RESULTS), encoding="utf-8")
            argv = [sys.executable, str(KIT_DIR / "replay_scorer.py"), "--instance", "scouted-seam", "--cases", str(cases),
                    "--results", str(res), "--compare", "v3", "v1", "v4", "v2"]
            outs = [subprocess.run(argv, capture_output=True, check=False, env={**os.environ, "PYTHONHASHSEED": seed}) for seed in ("1", "2")]
        if any(o.returncode for o in outs) or outs[0].stdout != outs[1].stdout:
            return f"two runs differ: {[(o.returncode, o.stdout, o.stderr) for o in outs]!r}"
        heads = [line.split(" · ")[1] for line in outs[0].stdout.decode("utf-8").splitlines() if line.startswith("paired ")]
        return None if heads == [f"{v} unanswered c" for v in ("v3", "v1", "v4", "v2")] else f"variant lines out of argument order: {heads!r}"

    # ---- the experiment shape's arms: a valid fixture manifest, then one planted break per rule.
    def derive_fixture_manifest(tmp, **over):
        """A valid two-arm experiment over fixture files written into `tmp`; `over` replaces top-level keys."""
        cases, res = pathlib.Path(tmp, "cases.json"), pathlib.Path(tmp, "results.json")
        cases.write_text(json.dumps(EXPERIMENT_CASES), encoding="utf-8")
        res.write_text(json.dumps(EXPERIMENT_RESULTS), encoding="utf-8")
        manifest = {"instance": "scouted-seam", "cases": str(cases), "results": str(res),
                    "arms": [{"name": "m1b", "base": None, "settings": {"model": "m1b", "effort": "high"}, "dispatched": 3},
                             {"name": "m1b@medium", "base": "m1b", "settings": {"model": "m1b", "effort": "medium"}, "dispatched": 4}],
                    "judge": {"verdicts": "judge2", "key": None}, "union": {"tuning": ["m1b", "m1b@medium"]}}
        return json.loads(json.dumps({**manifest, **over}))

    def derive_frozen_repo(tmp):
        """A fixture repository at `tmp` whose held-out file has ONE commit: its path, that commit, and a git runner."""
        def run_git(*argv):
            return subprocess.run(["git", "-C", tmp, "-c", "user.name=selftest", "-c", "user.email=selftest@invalid",
                                   "-c", "commit.gpgsign=false", *argv], capture_output=True, text=True, encoding="utf-8", errors="replace", check=True).stdout.strip()
        run_git("init", "-q", "-b", "main")
        held = pathlib.Path(tmp, "held.json")
        held.write_text(json.dumps(EXPERIMENT_HELD), encoding="utf-8")
        run_git("add", "held.json")
        run_git("commit", "-q", "--no-verify", "-m", "freeze the held-out set")
        return held, run_git("rev-parse", "HEAD"), run_git

    def check_evidence_arm():
        with tempfile.TemporaryDirectory() as tmp:
            manifest = derive_fixture_manifest(tmp)
            check_experiment(manifest)
            bare = json.loads(json.dumps(EXPERIMENT_CASES))
            bare[1]["sha"] = ""
            pathlib.Path(tmp, "bare.json").write_text(json.dumps(bare), encoding="utf-8")
            why = check_refused(lambda: check_experiment({**manifest, "cases": str(pathlib.Path(tmp, "bare.json"))}), "case b", "case_evidence")
            if why:
                return why
            hook = INSTANCES["scouted-seam"].pop("case_evidence")
            try:
                return check_refused(lambda: check_experiment(manifest), "scouted-seam", "case_evidence")
            finally:
                INSTANCES["scouted-seam"]["case_evidence"] = hook

    def check_freeze_arm():
        with tempfile.TemporaryDirectory() as tmp:
            held, freeze, run_git = derive_frozen_repo(tmp)
            manifest = derive_fixture_manifest(tmp, heldOut=str(held), union={"tuning": ["m1b"], "heldOut": ["m1b"]})
            first = check_experiment(manifest, tmp)[0]
            if not first.startswith(f"held-out: frozen at {freeze} · 1 case(s) · never read to change a prompt — recorded, not checked"):
                return f"the first line reads {first!r}"
            # TOOL-dFairHearing-21 AC1: one byte appended and left uncommitted moves the bytes scored off the freeze.
            raw = held.read_bytes()
            held.write_bytes(raw + b" ")
            why = check_refused(lambda: check_experiment(manifest, tmp), "held.json", run_git("hash-object", "--", "held.json"),
                                run_git("rev-parse", f"{freeze}:held.json"))
            held.write_bytes(raw)
            # TOOL-dFairHearing-21 AC2: a depth-1 clone's boundary commit is the only one its log lists.
            shallow = pathlib.Path(tmp, "shallow")
            run_git("clone", "-q", "--depth", "1", pathlib.Path(tmp).as_uri(), str(shallow))
            why = why or check_refused(lambda: check_experiment({**manifest, "heldOut": str(shallow / "held.json")}, str(shallow)),
                                       "held.json", "shallow")
            if why:
                return why
            shared = pathlib.Path(tmp, "shared.json")
            shared.write_text(json.dumps(EXPERIMENT_CASES + EXPERIMENT_HELD), encoding="utf-8")
            why = (check_refused(lambda: check_experiment({**manifest, "cases": str(shared)}, tmp), "heldOut", "h", "tuning")
                   or check_refused(lambda: check_experiment({**manifest, "heldOut": "-held.json"}, tmp), "heldOut", "`-`")
                   or check_refused(lambda: check_experiment({**manifest, "heldOut": str(pathlib.Path(tmp).parent / "held.json")}, tmp), "outside"))
            if why:
                return why
            held.write_text(json.dumps(EXPERIMENT_HELD, indent=1), encoding="utf-8")
            run_git("commit", "-q", "--no-verify", "-am", "tune after the freeze")
            second = run_git("rev-parse", "HEAD")
            return check_refused(lambda: check_experiment(manifest, tmp), "2 commits", f"frozen at {freeze}", second)

    def check_freeze_spelling_arm():
        """TOOL-dFairHearing-27 AC5: the held-out path spelled absolute with forward slashes and in the platform's
        own separators (backslashes on Windows; the same spelling elsewhere) prints the one freeze line."""
        with tempfile.TemporaryDirectory() as tmp:
            held, freeze, _ = derive_frozen_repo(tmp)
            for spelling in (held.resolve().as_posix(), str(held.resolve())):
                manifest = derive_fixture_manifest(tmp, heldOut=spelling, union={"tuning": ["m1b"], "heldOut": ["m1b"]})
                first = check_experiment(manifest, tmp)[0]
                if not first.startswith(f"held-out: frozen at {freeze} · "):
                    return f"the held-out path spelled {spelling!r} reads {first!r}"
        return None

    def check_tag_item_arm():
        """TOOL-dFairHearing-27 AC4: a ref naming an S, AC or F item and no tag keys on the section the item maps to,
        as `extract_section_ref` reads it; prose alone is None."""
        want = [("x.md:AC3", ("x.md", "section.acceptance")), ("x.md:S5 scope", ("x.md", "section.scope")),
                ("x.md:F2", ("x.md", "section.open-questions")), ("x.md:prose", None)]
        return next((f"{ref!r} read as {extract_tag_ref(ref)!r}, not {w!r}" for ref, w in want
                     if extract_tag_ref(ref) != w or extract_section_ref(ref) != w), None)

    def check_variable_arm():
        with tempfile.TemporaryDirectory() as tmp:
            lines = check_experiment(derive_fixture_manifest(tmp))
            if not {"arm m1b: base", "arm m1b@medium: varies effort from m1b"} <= set(lines):
                return f"the arm lines read {[line for line in lines if line.startswith('arm ')]!r}"
            two, none = derive_fixture_manifest(tmp), derive_fixture_manifest(tmp)
            two["arms"][1]["settings"]["model"] = "m1c"
            none["arms"][1]["settings"]["effort"] = "high"
            return (check_refused(lambda: check_experiment(two), "arm m1b@medium", "effort, model")
                    or check_refused(lambda: check_experiment(none), "arm m1b@medium", "varies no variable"))

    def check_parsed_arm():
        with tempfile.TemporaryDirectory() as tmp:
            lines = check_experiment(derive_fixture_manifest(tmp))
            counts = [i for i, line in enumerate(lines) if line.startswith("parsed ")]
            figure = next((i for i, line in enumerate(lines) if line.startswith(("figures ", "system "))), None)
            if [lines[i] for i in counts] != ["parsed m1b: 2 of 3", "parsed m1b@medium: 3 of 4"] or figure is None or max(counts) > figure:
                return f"the parsed counts do not all precede the first figure: {lines!r}"
            if "paired 2 of 3 · m1b unanswered c" not in "\n".join(lines):
                return f"the unparsed reply was scored: {lines!r}"
            undeclared, over = derive_fixture_manifest(tmp), derive_fixture_manifest(tmp)
            del undeclared["arms"][1]["dispatched"]
            over["arms"][0]["dispatched"] = 1
            return (check_refused(lambda: check_experiment(undeclared), "arm m1b@medium", "dispatched")
                    or check_refused(lambda: check_experiment(over), "arm m1b", "2 parsed against 1 dispatched"))

    def check_judge_arm():
        with tempfile.TemporaryDirectory() as tmp:
            key = pathlib.Path(tmp, "key.json")
            key.write_text(json.dumps(EXPERIMENT_KEY), encoding="utf-8")
            manifest = derive_fixture_manifest(tmp, judge={"verdicts": "judge2", "key": str(key)})
            lines = check_experiment(manifest)
            if not any(line.startswith("labels rotated — checked: 2 arm(s) over 3 case(s)") for line in lines):
                return f"a rotating key did not read checked: {lines!r}"
            if "labels rotated — recorded, not checked: no committed key" not in check_experiment(derive_fixture_manifest(tmp)):
                return "a null key did not print as recorded"
            key.write_text(json.dumps({c: {"ARM-A": "m1b", "ARM-B": "m1b@medium"} for c in EXPERIMENT_KEY}), encoding="utf-8")
            return check_refused(lambda: check_experiment(manifest), "arm m1b", "ARM-A", "every one of 3")

    def check_union_arm():
        with tempfile.TemporaryDirectory() as tmp:
            held, _, _ = derive_frozen_repo(tmp)
            manifest = derive_fixture_manifest(tmp, heldOut=str(held), union={"tuning": ["m1b", "m1b@medium"], "heldOut": ["m1b"]})
            text = "\n".join(check_experiment(manifest, tmp))
            want = ["system tuning 2/2 · m1b + m1b@medium", "system held-out 1/1 · m1b", "system pooled 3/3 · tuning + held-out"]
            bad = next((f"{w!r} not in {text!r}" for w in want if w not in text), None)
            if bad:
                return bad
            why = check_refused(lambda: check_experiment({**manifest, "union": {"tuning": ["m1b"]}}, tmp), "union", "heldOut")
            if why:
                return why
        if top is None:
            return no_tree
        proof = {"instance": "scouted-seam", "cases": f"{UNION_PROOF_COMMIT}:{derive_proof_path(top, UNION_PROOF_COMMIT, PROOF_CASES)}",
                 "results": f"{UNION_PROOF_COMMIT}:{derive_proof_path(top, UNION_PROOF_COMMIT, PROOF_RESULTS)}",
                 "heldOut": str(top / derive_proof_path(top, UNION_PROOF_COMMIT, HELD_OUT_FILE)),
                 "arms": [{"name": a, "base": None, "settings": {"prompt": a}, "dispatched": n}
                          for a, n in (("m1cA@medium", 30), ("t1r@medium", 35), ("m1c@medium", 12))],
                 "judge": {"verdicts": "judge2", "key": None},
                 "union": {"tuning": ["m1cA@medium", "t1r@medium"], "heldOut": ["m1c@medium", "t1r@medium"]}}
        text = "\n".join(check_experiment(proof, top))
        want = ["system tuning 21/23 ·", "system held-out 12/12 ·", "system pooled 33/35 ·"]
        return next((f"{w!r} not in {text!r}" for w in want if w not in text), None)

    def check_known_set_arm():
        """TOOL-dFairHearing-1 AC1, AC2: a known set whole, one row cut, one tag repeated, and a pair crossing sections."""
        rows = ["| a | x.md:[supervise] | high | no |", "| b | x.md:[act] | medium | no |", "| c | x.md:[spawn] | ungraded | yes |"]
        head = "**Serves:** research X-1\n\n**Population:** {n} · reviewed 2 · escaped 1 · high 1\n\n| tag | address | grade | escaped |\n|---|---|---|---|\n"  # census: kept cause-writer fixture: a record head its fixture plants
        whole = head.format(n=3) + "\n".join(rows) + "\n"
        known = parse_known_set(whole)
        if [(r["tag"], r["line"], r["escaped"]) for r in known["rows"]] != [("a", "[supervise]", False), ("b", "[act]", False), ("c", "[spawn]", True)]:
            return f"the whole set read as {known!r}"
        if derive_replay_evidence(known["rows"][0]) != ["x.md:[supervise]", "x.md"]:
            return f"a row's evidence reads {derive_replay_evidence(known['rows'][0])!r}"
        cand = APPENDIX_HEADING.join(["Review shape: raw 2, confirmed 2, refuted 0.\n\n", "\n\n| id | lens | ref | verdict |\n|---|---|---|---|\n"
                                      "| 1 | l | x.md:[act] lifetime, [supervise] relaunch | confirmed |\n| 2 | l | x.md:[act] | confirmed |\n"])
        score = measure_known_set(known, cand, [("1", "a"), ("1", "b"), ("2", "b")])
        if score["figures"] != [("reviewed", 2, 2), ("escaped", 0, 1), ("high", 1, 1)] or score["matched"] != {"a": ["1"], "b": ["1", "2"]}:
            return f"a doubly matched tag or a later tag did not score once: {score!r}"
        if [(r["tag"], c["id"]) for r, c in score["address"]] != [("b", "1"), ("b", "2")]:
            return f"the address matches read {[(r['tag'], c['id']) for r, c in score['address']]!r}"
        return (check_refused(lambda: parse_known_set(head.format(n=3) + "\n".join(rows[:2]) + "\n"), "rows 2", "3")
                or check_refused(lambda: parse_known_set(whole.replace("| b |", "| a |")), "tag a", "repeated")
                or check_refused(lambda: measure_known_set(known, cand, [("2", "a")]), "pair 2 a", "[supervise]"))

    def check_replay_manifest_arm():
        """TOOL-dFairHearing-23 AC2: four review runs, each with a report and a matched list, parse 4 of 4; one
        report's appendix cut parses 3 of 4; an unknown key still refuses by name."""
        head = "**Serves:** research X-1\n\n**Population:** 2 · reviewed 2 · escaped 0 · high 1\n\n| tag | address | grade | escaped |\n|---|---|---|---|\n"  # census: kept cause-writer fixture: a record head its fixture plants
        report = (f"**Serves:** spec-audit X-1\n\nReviewed: x.md@{'a' * 40}\n\nReview shape: raw 1, confirmed 1, refuted 0.\n\n" + APPENDIX_HEADING +  # census: kept cause-writer fixture: a record head its fixture plants
                  "\n\n| id | lens | ref | verdict |\n|---|---|---|---|\n| 1 | l | x.md:[act] lifetime | confirmed |\n")
        with tempfile.TemporaryDirectory() as tmp:
            pathlib.Path(tmp, "known.md").write_text(head + "| a | x.md:[supervise] | high | no |\n| b | x.md:[act] | medium | no |\n", encoding="utf-8")
            pathlib.Path(tmp, "m.md").write_text("**Adjudicator:** selftest\n\n| candidate | tag |\n|---|---|\n| 1 | b |\n", encoding="utf-8")
            for r in range(4):
                pathlib.Path(tmp, f"r{r}.md").write_text(report, encoding="utf-8")
            manifest = {"instance": "review-replay", "known": str(pathlib.Path(tmp, "known.md")),
                        "candidates": [{"case": f"run {r}", "report": str(pathlib.Path(tmp, f"r{r}.md")), "matched": str(pathlib.Path(tmp, "m.md"))}
                                       for r in range(4)],
                        "arms": [{"name": "a", "base": None, "settings": {}, "dispatched": 4}]}
            lines = check_experiment(manifest)
            if "parsed a: 4 of 4" not in lines or "known-set a run 0: reviewed 1/2 · escaped 0/0 · high 0/1" not in lines:
                return f"four whole runs read {lines!r}"
            pathlib.Path(tmp, "r3.md").write_text(report.split(APPENDIX_HEADING)[0], encoding="utf-8")
            lines = check_experiment(manifest)
            if "parsed a: 3 of 4" not in lines:
                return f"a run whose appendix is cut read {lines!r}"
            return (check_refused(lambda: check_experiment({**manifest, "cases": "x"}), "unknown key(s) cases")
                    or check_refused(lambda: check_experiment({**manifest, "candidates": {"a": str(pathlib.Path(tmp, "r0.md"))}}), "not a list"))

    def check_replay_subject_arm():
        """TOOL-dFairHearing-32 AC6: a run-case's subject is its report's `Reviewed:` pin or its range. A report
        whose subject blob is blanked refuses naming its case and `case_evidence`, and a known row with no
        source record refuses naming the row."""
        head = "**Serves:** research X-1\n\n**Population:** 1 · reviewed 1 · escaped 0 · high 0\n\n| tag | address | grade | escaped |\n|---|---|---|---|\n"  # census: kept cause-writer fixture: a record head its fixture plants
        rows = APPENDIX_HEADING + "\n\n| id | lens | ref | verdict |\n|---|---|---|---|\n| 1 | l | x.md:[act] lifetime | confirmed |\n"
        with tempfile.TemporaryDirectory() as tmp:
            known = pathlib.Path(tmp, "known.md")
            known.write_text(head + "| a | x.md:[act] | medium | no |\n", encoding="utf-8")
            for name, pin in (("spec", f"Reviewed: x.md@{'a' * 40}"), ("diff", f"Range: {'b' * 40}...{'c' * 40} (round 1)"),
                              ("bare", "Reviewed: x.md@")):
                pathlib.Path(tmp, f"{name}.md").write_text(f"**Serves:** spec-audit X-1\n\n{pin}\n\n"  # census: kept cause-writer fixture: a record head its fixture plants
                                                           f"Review shape: raw 1, confirmed 1, refuted 0.\n\n{rows}", encoding="utf-8")

            def derive_run_entry(n):
                return {"case": f"run {n}", "report": str(pathlib.Path(tmp, f"{n}.md")), "matched": None}
            manifest = {"instance": "review-replay", "known": str(known), "candidates": [derive_run_entry("spec"), derive_run_entry("diff")],
                        "arms": [{"name": "a", "base": None, "settings": {}, "dispatched": 3}]}
            lines = check_experiment(manifest)
            if "parsed a: 2 of 3" not in lines:
                return f"a pinned spec run and a ranged diff run read {lines!r}"
            why = check_refused(lambda: check_experiment({**manifest, "candidates": manifest["candidates"] + [derive_run_entry("bare")]}),
                                "case run bare", "case_evidence")
            known.write_text(head + "| a | :[act] | medium | no |\n", encoding="utf-8")
            return why or check_refused(lambda: check_experiment(manifest), "row a")

    def check_references_arm():
        """TOOL-dFairHearing-32 AC7: a duplicate arm, a dangling base, a two-arm base cycle and a union member no
        arm declares each refuse naming the arm, never a KeyError."""
        with tempfile.TemporaryDirectory() as tmp:
            dup, dangling, cycle, union = (derive_fixture_manifest(tmp) for _ in range(4))
            dup["arms"].append(dict(dup["arms"][1]))
            dangling["arms"][1]["base"] = "m1c"
            cycle["arms"][0]["base"] = "m1b@medium"
            union["union"] = {"tuning": ["m1b", "m1b@hgih"]}
            return (check_refused(lambda: check_experiment(dup), "arm m1b@medium", "declared twice")
                    or check_refused(lambda: check_experiment(dangling), "arm m1b@medium", "'m1c'", "not another declared arm")
                    or check_refused(lambda: check_experiment(cycle), "arm m1b", "cycle")
                    or check_refused(lambda: check_experiment(union), "m1b@hgih", "not declared"))

    def check_held_out_pathspec_arm():
        """TOOL-dFairHearing-32 AC19: `heldOut` naming a directory, or a path holding `*`, refuses naming the path
        and its literal `git ls-files` line count; a first line taken would check another file."""
        with tempfile.TemporaryDirectory() as tmp:
            _, _, run_git = derive_frozen_repo(tmp)
            sub = pathlib.Path(tmp, "d")
            sub.mkdir()
            for n in ("x.json", "y.json"):
                (sub / n).write_text("[]", encoding="utf-8")
            run_git("add", "d")
            run_git("commit", "-q", "--no-verify", "-m", "two files under d")
            union = {"tuning": ["m1b"], "heldOut": ["m1b"]}
            star = str(pathlib.Path(tmp, "*.json"))
            return (check_refused(lambda: check_experiment(derive_fixture_manifest(tmp, heldOut=str(sub), union=union), tmp),
                                  str(sub), "2 line(s)")
                    or check_refused(lambda: check_experiment(derive_fixture_manifest(tmp, heldOut=star, union=union), tmp),
                                     star, "0 line(s)"))

    def check_held_out_tracked_arm():
        """TOOL-dFairHearing-37 AC5: the valid-path control `held-out-pathspec` lacks: `heldOut` naming one tracked
        file reaches the freeze comparison. RED against `--literal-pathspecs` spelled after `ls-files`, which git
        refuses with exit 129, so every path refuses."""
        with tempfile.TemporaryDirectory() as tmp:
            held, freeze, _ = derive_frozen_repo(tmp)
            manifest = derive_fixture_manifest(tmp, heldOut=str(held), union={"tuning": ["m1b"], "heldOut": ["m1b"]})
            first = check_experiment(manifest, tmp)[0]
            return None if first.startswith(f"held-out: frozen at {freeze} · ") else f"one tracked file reads {first!r}"

    def check_conformance_root_arm():
        """TOOL-dFairHearing-23 AC16: at the repository root and at this kit, no pairing site is under memory/."""
        if top is None:
            return no_tree
        named = [s for root in (top, KIT_DIR) for s in scan_pairing_sites(root) if s.startswith(MEMORY_ROOT + "/")]
        return None if not named else f"a record folder's site was named: {', '.join(named)}"

    def check_tag_drive_arm():
        """TOOL-dFairHearing-18 AC7: the first of two tags, and a drive-lettered path folded as the section reader folds it."""
        want = [(r"C:\x.md:[a] then [b]", ("/x.md", "[a]")), ("x.md:[walk-table] plan.input", ("x.md", "[walk-table]"))]
        return next((f"{ref!r} read as {extract_tag_ref(ref)!r}, not {w!r}" for ref, w in want if extract_tag_ref(ref) != w), None)

    def build_design_fixture(tmp, run2_hits_c=False, plant_c_escaped="yes"):
        """A key of three escaped plants and two run records pinning its SHA-256: the key path and the two record paths."""
        key = pathlib.Path(tmp, "key.md")
        reviewed = 1 if plant_c_escaped == "no" else 0
        key.write_bytes((f"**Serves:** research X-1\n\n**Population:** 3 · reviewed {reviewed} · escaped {3 - reviewed} · high 0\n\n"  # census: kept cause-writer fixture: a record head its fixture plants
                         "| tag | address | grade | escaped |\n|---|---|---|---|\n| a | d.md:[plan] | high | yes |\n"
                         f"| b | d.md:[act] | medium | yes |\n| c | d.md:[spawn] | ungraded | {plant_c_escaped} |\n").encode("utf-8"))
        sha = hashlib.sha256(key.read_bytes()).hexdigest()
        paths = []
        for r in (1, 2):
            refs = ["d.md:[plan] input", "d.md:[act] lifetime"] + (["d.md:[spawn] relaunch"] if r == 2 and run2_hits_c else [])
            rows = "".join(f"| {i} | walk-{i} | {ref} | high | confirmed |\n" for i, ref in enumerate(refs, 1))
            path = pathlib.Path(tmp, f"run{r}.md")
            path.write_text(f"**Serves:** spec-audit PLAY-dXFix-1\n\n## Verdict: CLEAN WITH FIXES\n\nReview shape: confirmed {len(refs)}.\n\n"  # census: kept cause-writer fixture: a record head its fixture plants
                            f"## Walk table — run {r} of 2, sliced by {('scenario', 'step')[r - 1]}\n"
                            f"walk-seed mode=reverted-escapes key-sha256={sha}\n\n| Item | Scenario | Actor | Needs | Witness | Route | Verdict |\n"
                            f"|---|---|---|---|---|---|---|\n| `plan` | S1 | = | = | = | = | holds |\n\n{APPENDIX_HEADING}\n\n"
                            f"| id | lens | ref | severity | verdict |\n|---|---|---|---|---|\n{rows}", encoding="utf-8")
            paths.append(str(path))
        return str(key), paths

    def run_entry(argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                rc = main(argv)
            except SystemExit as exc:
                rc = exc.code
        return rc, out.getvalue(), err.getvalue()

    def check_design_recall_arm():
        """TOOL-dFairHearing-18 AC8, AC9: a plant both runs miss reds the union; a moved key, a missing run, a plant off its seed refuse."""
        with tempfile.TemporaryDirectory() as tmp:
            key, recs = build_design_fixture(tmp)
            argv = ["--design-recall", "--key", key, "--seed", "reverted-escapes"]
            rc, out, _ = run_entry(argv + recs)
            if rc != 1 or not all(w in out for w in ("run 1: 2 of 3 · missed c", "run 2: 2 of 3 · missed c", "union: 2 of 3 · missed c")):
                return f"the planted miss read {rc}: {out!r}"
            key, recs = build_design_fixture(tmp, run2_hits_c=True)
            rc, out, _ = run_entry(argv + recs)
            if rc != 0 or "union: 3 of 3 · missed none" not in out:
                return f"run 2's hit on the third plant read {rc}: {out!r}"
            raw = pathlib.Path(key).read_bytes()
            pathlib.Path(key).write_bytes(raw.replace(b"research X-1", b"research X-2"))
            rc, _, err = run_entry(argv + recs)
            if rc != 2 or "SHA-256" not in err:
                return f"a moved key read {rc}: {err!r}"
            key, recs = build_design_fixture(tmp)
            rc, _, err = run_entry(argv + recs[:1])
            if rc != 2 or "run(s) 2 of 2 missing" not in err:
                return f"a partial population read {rc}: {err!r}"
            key, recs = build_design_fixture(tmp, plant_c_escaped="no")
            rc, _, err = run_entry(argv + recs)
            if rc != 2 or "plant c" not in err:
                return f"a plant off its seed read {rc}: {err!r}"
            rc, out, _ = run_entry(["--design-recall", "--key", str(pathlib.Path(tmp, "absent.md")), "--seed", "none"] + recs)
            return None if rc == 0 and "not graded" in out else f"--seed none read {rc}: {out!r}"

    def check_stated_shape_arm():
        """TOOL-dFairHearing-46 AC5: the count is the `review-shape` line's, so prose reading `3 confirmed, 0 blocker`
        above it reads 3 and never 0; a line disagreeing with the rows still refuses; with no line, `STATED` still reads."""
        prose = "By raw confirmed finding the tally is the same: 3 confirmed, 0 blocker, 0 high, 1 medium, 2 low.\n\n"
        line = "review-shape kind=diff-review round=1 intensity=full at=synth raw=3 confirmed={n} refuted=0\n\n"
        table = (APPENDIX_HEADING + "\n\n| id | lens | ref | verdict |\n|---|---|---|---|\n"
                 + "".join(f"| {i} | l | a.py:{i} | confirmed |\n" for i in (1, 2, 3)))
        rows, err = parse_appendix_rows(prose + line.format(n=3) + table)
        if err or len(rows) != 3:
            return f"a report whose prose leads read {err or rows!r}"
        _, err = parse_appendix_rows(prose + line.format(n=2) + table)
        if not (err or "").endswith("stated confirmed count of 2"):
            return f"a shape line disagreeing with its rows read {err!r}"
        want = [("confirmed 2\n", 2), ("Review shape: raw 1, confirmed 1, refuted 0.\n", 1), ("no count here\n", None)]
        return next((f"{t!r} read {extract_stated_count(t)!r}, not {w!r}" for t, w in want if extract_stated_count(t) != w), None)

    appendix_head = ("Review shape: raw 2, confirmed 2, refuted 0.\n\n" + APPENDIX_HEADING +
                     "\n\n| id | lens | ref | verdict | disposition |\n|---|---|---|---|---|\n")
    appendix_row = "| 1 | l | a.py:1 | confirmed | none |\n"

    def check_appendix_pipe_arm():
        """FH48 AC3: a raw `|` in a cell is one cell too many, refused by name; the same bar escaped still parses."""
        _, err = parse_appendix_rows(appendix_head + appendix_row + "| 2 | l | a.py:2 | confirmed | none — a | b |\n")
        if err != "malformed: row 2 holds 6 cells against 5 columns":
            return f"a raw pipe read {err!r}"
        rows, err = parse_appendix_rows(appendix_head + appendix_row + "| 2 | l | a.py:2 | confirmed | none — a \\| b |\n")
        return None if not err and rows[1]["disposition"] == "none — a | b" else f"an escaped pipe read {err or rows!r}"

    def check_appendix_break_arm():
        """FH48 AC3: a line break in a cell cuts its row one cell short, in the last row and in a middle one."""
        cut = "| 2 | l | a.py:2 | confirmed | none — a\nb |\n"
        want = "malformed: row 2 holds 4 cells against 5 columns"
        return next((f"a break read {err!r}" for err in (parse_appendix_rows(appendix_head + rows)[1]
                                                          for rows in (appendix_row + cut, cut + appendix_row)) if err != want), None)

    def check_proof_pinned_arm():
        """FH48 AC5: a proof name resolves in its commit: neither a stray file nor a later commit moves
        the answer, two matches at a commit refuse, and a commit git cannot read refuses by name."""
        name, stray = f"{PROOF_DIR}/a-x-cases.json", f"{PROOF_DIR}/stray-x-cases.json"
        commit = ["-c", "user.name=p", "-c", "user.email=p@p", "commit", "-qm", "proof"]
        with tempfile.TemporaryDirectory() as tmp:
            root = derive_git_tree(pathlib.Path(tmp, "r"), {name: "{}\n"})
            subprocess.run(["git", "-C", str(root), *commit], capture_output=True, check=True)
            sha = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True,
                                 encoding="utf-8", errors="replace", check=True).stdout.strip()
            pathlib.Path(root, stray).write_text("{}\n", encoding="utf-8")
            if derive_proof_path(root, sha, "-x-cases.json") != name:
                return "an untracked stray moved a pinned read"
            for argv in (["add", "-A"], commit):
                subprocess.run(["git", "-C", str(root), *argv], capture_output=True, check=True)
            if derive_proof_path(root, sha, "-x-cases.json") != name:
                return "a later commit moved a pinned read"
            return (check_refused(lambda: derive_proof_path(root, "HEAD", "-x-cases.json"), "2 record(s)", "not one")
                    or check_refused(lambda: derive_proof_path(root, "0" * 40, "-x-cases.json"), "git ls-tree"))

    def check_map_known_arm():
        """TOOL-dTotalRecall-17 AC1: an audit's known set is its headings' findings. A known item no heading names
        refuses naming it, and so does a heading naming a finding id no confirmed row holds; with both gone the
        `known` line counts the headings' items and the findings `parse_record_findings` reads."""
        rows = (APPENDIX_HEADING + "\n\n| id | lens | ref | verdict |\n|---|---|---|---|\n"
                + "".join(f"| {i} | l | a.py:{i} | confirmed |\n" for i in (1, 2, 3)))
        audit = (f"**Serves:** diff-review X-1\n\nRange: {'a' * 40}..{'b' * 40}\n\n### H1. one (finding 1)\n\n"  # census: kept cause-writer fixture: a record head its fixture plants
                 "### M1. two (h) (findings 2, 3)\n\n{extra}Review shape: raw 3, confirmed 3, refuted 0.\n\n" + rows)
        if extract_item_findings(audit.format(extra="")) != {"H1": ["1"], "M1": ["2", "3"]}:
            return f"the headings read {extract_item_findings(audit.format(extra=''))!r}"
        with tempfile.TemporaryDirectory() as tmp:
            record = pathlib.Path(tmp, "audit.md")
            record.write_text(audit.format(extra=""), encoding="utf-8")
            manifest = {"instance": "map-replay", "known": [{"case": "r1", "record": str(record), "items": ["H1", "M1", "M9"]}],
                        "candidates": [], "map": str(record),
                        "arms": [{"name": "without", "settings": {"map": False}, "dispatched": 0},
                                 {"name": "with", "base": "without", "settings": {"map": True}, "dispatched": 0}]}
            why = check_refused(lambda: check_experiment(manifest), "M9", "no `### <item>.` heading")
            if why:
                return why
            manifest["known"][0]["items"] = ["H1", "M1"]
            record.write_text(audit.format(extra="### L1. three (finding 7)\n\n"), encoding="utf-8")
            why = check_refused(lambda: check_experiment(manifest), "heading L1", "7")
            if why:
                return why
            record.write_text(audit.format(extra=""), encoding="utf-8")
            lines, _ = read_map_known(manifest["known"])
        return None if lines == ["known r1: 2 item(s) over 3 finding(s)"] else f"the known set read {lines!r}"

    def check_map_verdict_arm():
        """TOOL-dTotalRecall-17 AC2: each planted set fails one term and loses on it alone; the set on every
        boundary wins, and reads unarmed where no run measured the bytes (TOOL-dTotalRecall-121 AC10). Each
        planted value is PINNED here. The first experiment's six count lists, without and then with, audits r1 to r3,
        are PINNED from its verdict record, `2026-11-23-build-TOOL-dTotalRecall-17-map-replay-verdict.md`, and read
        the noise 15.46 that spec 123 AC3 pins (TOOL-dTotalRecall-125 S10)."""
        noise = measure_rise_noise([[18, 29], [3, 8], [7, 7], [28, 20], [10, 5], [5, 3]])
        if round(noise, 2) != 15.46:
            return f"the first experiment's counts read noise {noise!r}, not 15.46"
        edge = {"recall": 5, "noise": 0, "searches": 1, "bytes": 100, "map": 100, "armed": True}
        planted = [("recall", {**edge, "recall": 4}), ("recall", {**edge, "noise": 1}),
                   ("searches", {**edge, "searches": 0.5}), ("bytes", {**edge, "bytes": 101})]
        bad = next((f"a set failing {term} alone read {derive_map_verdict(f)!r}" for term, f in planted
                    if derive_map_verdict(f) != ("lose", [term])), None)
        unarmed = derive_map_verdict({**edge, "armed": False})
        if not bad and unarmed != ("unarmed", ["bytes"]):
            bad = f"the boundary set with no run measured read {unarmed!r}"
        lost = derive_map_verdict({**edge, "recall": 4, "armed": False})
        if not bad and lost != ("lose", ["recall"]):
            bad = f"a set failing recall alone with no run measured read {lost!r}"
        return bad or (None if derive_map_verdict(edge) == ("win", []) else f"the boundary set read {derive_map_verdict(edge)!r}")

    def render_map_report(ids):
        head = f"**Serves:** diff-review X-1\n\nRange: {'a' * 40}..{'b' * 40}\n\n"  # census: kept cause-writer fixture: a record head its fixture plants
        return (head + "".join(f"### H{i}. item {i} (finding {i})\n\n" for i in ids)
                + f"Review shape: raw {len(ids)}, confirmed {len(ids)}, refuted 0.\n\n" + APPENDIX_HEADING
                + "\n\n| id | lens | ref | verdict |\n|---|---|---|---|\n"
                + "".join(f"| {i} | l | a.py:{i * 100} | confirmed |\n" for i in ids))

    def build_map_manifest(tmp, items, counts, calls, cases=("r1",)):
        """One map-replay manifest over one audit of `items` per name in `cases`, each over the one record, its sources
        under `tmp`: per case and arm, one run confirming the first n items for each n of `counts[arm]`, its one lens
        transcript `calls[arm]`, `dispatched` the run count times the cases (TOOL-dTotalRecall-125 S7)."""
        def write_source(name, text):
            path = pathlib.Path(tmp, name)
            path.write_text(text, encoding="utf-8", newline="\n")
            return str(path)
        record = write_source("known.md", render_map_report(items))
        return {"instance": "map-replay", "map": record,
                "known": [{"case": case, "record": record, "items": [f"H{i}" for i in items]} for case in cases],
                "candidates": [{"case": case, "arm": arm, "matched": None,
                                "report": write_source(f"{arm}-{case}-{run}.md", render_map_report(items[:n])),
                                "transcripts": {"l": write_source(f"{arm}-{case}-{run}.jsonl", render_transcript(calls[arm]))}}
                               for case in cases for arm, ns in counts.items() for run, n in enumerate(ns, 1)],
                "arms": [{"name": "without", "settings": {"map": False}, "dispatched": len(counts["without"]) * len(cases)},
                         {"name": "with", "base": "without", "settings": {"map": True},
                          "dispatched": len(counts["with"]) * len(cases)}]}

    def check_map_experiment_arm():
        """TOOL-dTotalRecall-122 S4: `check_experiment` over a known set of six items (PINNED), the with-map runs
        confirming all six and the without runs one, each without run's one search past its act, so recall and
        searches pass. With every run's act first the byte term and the verdict read `unarmed`; with a ten-byte
        `Read` (PINNED) ahead of each act the figures line and `verdict win`."""
        try:
            resolve_runlog_extract()
        except Refusal as exc:
            return ("skip", f"no runlog kit resolves beside this kit, so no transcript can be read: {exc}")
        items = [1, 2, 3, 4, 5, 6]
        size = len(render_map_report(items).encode("utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            want = (([], ["term bytes: unarmed · every lens run read 0 before its first act", "verdict unarmed bytes"]),
                    ([("t1", ("Read", {"file_path": "a.py"}), "r" * 10)], [
                        "term bytes: median bytes before the first act with 10 · without 10 · rise 0 · "
                        f"map {size} byte(s) · loses above {size}", "verdict win"]))
            for first, lines in want:
                act = [*first, ("t2", ("Edit", {"file_path": "a.py"}), "ok")]
                got = check_experiment(build_map_manifest(tmp, items, {"without": [1, 1], "with": [6, 6]}, {
                    "without": [*act, ("t3", ("Grep", {"pattern": "x"}), "a.py:1:x\n")], "with": act}))
                if got[-2:] != lines:
                    return f"with {len(first)} read(s) ahead of each act the last lines read {got[-2:]!r}, not {lines!r}"
        return None

    def check_map_noise_arm():
        """TOOL-dTotalRecall-123 AC1, AC2: over one audit of seven items (PINNED), both arms alike, counts 2 and 6,
        then 2, 6, 1 and 7, read the two whole `term recall` lines below, so more runs lower the line; with one run
        of the four dropped the refusal names 3 and 4, and with two declared counts it names both; a count of 5 over two
        audits and a one-run set are each refused naming the count (PINNED, TOOL-dTotalRecall-125 S7)."""
        try:
            resolve_runlog_extract()
        except Refusal as exc:
            return ("skip", f"no runlog kit resolves beside this kit, so no transcript can be read: {exc}")
        items = [1, 2, 3, 4, 5, 6, 7]
        act = [("t1", ("Edit", {"file_path": "a.py"}), "ok")]
        with tempfile.TemporaryDirectory() as tmp:
            for counts, tail in (([2, 6], "noise 5.65685 at 2 run(s) per arm · loses below 10.6569"),
                                 ([2, 6, 1, 7], "noise 4.16333 at 4 run(s) per arm · loses below 9.16333")):
                manifest = build_map_manifest(tmp, items, {"without": counts, "with": counts}, {"without": act, "with": act})
                want = f"term recall: known items found with 4 · without 4 · rise 0 · {tail}"
                got = [line for line in check_experiment(manifest) if line.startswith("term recall")]
                if got != [want]:
                    return f"counts {counts} read {got!r}, not {[want]!r}"
            whole = manifest["candidates"]
            manifest["candidates"] = whole[:-1]
            why = check_refused(lambda: check_experiment(manifest), "3 parsed run(s)", "not the 4")
            if why:
                return why
            manifest["candidates"] = whole
            manifest["arms"][0]["dispatched"] = 5
            why = check_refused(lambda: check_experiment(manifest), "dispatched 4, 5")
            if why:
                return why
            # TOOL-dTotalRecall-125 S7: a count the audits do not divide, and a one-run set, each refused by its count
            manifest = build_map_manifest(tmp, items, {"without": [2, 6], "with": [2, 6]}, {"without": act, "with": act},
                                          cases=("r1", "r2"))
            for arm in manifest["arms"]:
                arm["dispatched"] = 5
            why = check_refused(lambda: check_experiment(manifest), "dispatched 5", "over 2 audit(s)")
            if why:
                return why
            manifest = build_map_manifest(tmp, items, {"without": [2], "with": [2]}, {"without": act, "with": act})
            return check_refused(lambda: check_experiment(manifest), "dispatched 1", "over 1 audit(s)")

    def check_map_transcript_arm():
        """TOOL-dTotalRecall-17 AC3, TOOL-dTotalRecall-121 AC10: a 500-byte `git diff` (PINNED), a `sed -n` pipe, a
        `ToolSearch`, a `Grep`, a piped shell `git grep`, a 900-byte `Read` (PINNED), a `grep` for a quoted `>` and a
        heredoc holding one (TOOL-dTotalRecall-122 S10), then a `sed -i` count 3 searches, and every result before the
        `sed -i`; a file redirect, glued or not, is the act and one to `/dev/null` is not; a read program's or a git
        read's writing option is the act, and so is an option that runs a program, an env assignment ahead of a read
        and a git option outside GIT_GLOBAL_READS ahead of its subcommand, while seven reads beside them each read
        their own 30 bytes (PINNED, TOOL-dTotalRecall-125 S1); a torn line refuses."""
        try:
            resolve_runlog_extract()
        except Refusal as exc:
            return ("skip", f"no runlog kit resolves beside this kit, so no transcript can be read: {exc}")
        calls = [("t6", ("Bash", {"command": "git diff a..b 2>&1"}), "d" * 500),
                 ("t7", ("Bash", {"command": "sed -n 1,5p a.py 2>/dev/null | head"}), "h" * 20),
                 ("t8", ("ToolSearch", {"query": "select:Read"}), "q" * 30),
                 ("t1", ("Grep", {"pattern": "x"}), "a.py:1:x\n"),
                 ("t2", ("Bash", {"command": "git grep -n x -- '*.py' | wc -l"}), [{"type": "text", "text": "3\n"}]),
                 ("t9", ("Bash", {"command": 'grep -n "a > b" f'}), "g" * 40),
                 ("t10", ("Bash", {"command": "cat <<'EOF'\na > b\nEOF"}), "c" * 60),
                 ("t3", ("Read", {"file_path": "a.py"}), "r" * 900), ("t4", ("Bash", {"command": "sed -i s/a/b/ a.py"}), "e" * 50),
                 ("t5", ("Read", {"file_path": "b.py"}), "s" * 70)]
        text = render_transcript(calls)
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp, "lens.jsonl")
            for command in ("git diff a..b --output=x.txt", "git diff --output x a b", "find . -delete", "find . -fprint x",
                            "find . -fprint0 x", "find . -fprintf x %p", "find . -fls x", "find . -exec rm {} ;",
                            "find . -execdir rm {} ;", "find . -ok rm {} ;", "find . -okdir rm {} ;",
                            # TOOL-dTotalRecall-125 S1: an option that runs a program, and what precedes a subcommand
                            "rg --pre rm x .", "rg --pre=rm x", "rg --hostname-bin=rm x", "git grep -Orm x",
                            "git grep -nOrm x", "git grep --open-files-in-pager=rm x", "git grep --op=rm x",
                            "git grep --textc x", "git -c core.pager=rm log", "git --config-env=core.fsmonitor=X status",
                            "GIT_PAGER=rm git log", "env GIT_EXTERNAL_DIFF=rm git diff", "RIPGREP_CONFIG_PATH=x rg y",
                            "git diff --ext-diff", "git log -p --textconv", "git show --ext-diff x"):
                path.write_text(render_transcript([("t1", ("Bash", {"command": command}), "w" * 30), *calls]), encoding="utf-8")
                got = measure_bytes_before_act(path)
                if got != 0:
                    return f"the writing {command!r} read {got!r} bytes before the act, not 0"
            for command in ("git -C sub log -1", "git --no-pager log -1", "git grep -eOops x", "git grep -o x",
                            "git grep --or -e a -e b", "git grep --no-textconv x", "rg --pre-glob '*.gz' x"):
                path.write_text(render_transcript([("t1", ("Bash", {"command": command}), "w" * 30),
                                                   ("t2", ("Edit", {"file_path": "a.py"}), "ok")]), encoding="utf-8")
                got = measure_bytes_before_act(path)
                if got != 30:
                    return f"the read {command!r} read {got!r} bytes before the act, not its own 30"
            path.write_text(text, encoding="utf-8")
            got = (measure_existence_searches(path), measure_bytes_before_act(path))
            if got != (3, 500 + 20 + 30 + 9 + 2 + 40 + 60 + 900):
                return f"the transcript read {got!r} searches and bytes, not (3, 1561)"
            for redirect in (" > b.py", ">b.py"):
                path.write_text(text.replace("sed -n 1,5p a.py 2>/dev/null", "sed -n 1,5p a.py" + redirect), encoding="utf-8")
                got = measure_bytes_before_act(path)
                if got != 500:
                    return f"a shell read redirected by {redirect!r} read {got!r} bytes before the act, not 500"
            path.write_text(text + "{torn\n", encoding="utf-8")
            return check_refused(lambda: measure_bytes_before_act(path), "torn line")

    def build_blind_repo(tmp, cases):
        """A scratch repository under `tmp` whose HEAD holds `cases.json`, and that file's path."""
        root = derive_git_tree(pathlib.Path(tmp, "repo"), {"cases.json": json.dumps(cases)})
        subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t.test", "commit", "-q", "--no-verify", "-m", "cases"],
                       capture_output=True, check=True)
        return root, str(root / "cases.json")

    def read_blind(*args, **kwargs):
        """The list `print_blind_cases` prints for these arguments."""
        with contextlib.redirect_stdout(io.StringIO()) as out:
            print_blind_cases(*args, **kwargs)
        return json.loads(out.getvalue())

    blind = [{"id": "a", "short": "c01", "repo": "gov", "prompt": "p", "sha_before": "b" * 40, "ground_truth": [{"path": "x.py"}]},
             {"id": "b", "short": "c02", "repo": "gov", "prompt": "q", "sha_before": "b" * 40, "ground_truth": [], "control": True,
              "core_point_sha": "a" * 40}]

    def check_blind_input_arm():
        """No withheld key prints, an instance with no hook refuses, and so does a source modified since HEAD."""
        with tempfile.TemporaryDirectory() as tmp:
            root, src = build_blind_repo(tmp, blind)
            got = read_blind("scouted-seam", src, repo=root)
            leaked = sorted({k for c in got for k in c["input"]} & {"ground_truth", "control"})
            if [sorted(c) for c in got] != [["id", "input"]] * 2 or [c["id"] for c in got] != ["a", "b"] or leaked:
                return f"--blind printed {got!r}, a withheld key among {leaked}"
            why = check_refused(lambda: read_blind("review-replay", src, repo=root), "review-replay", "not dispatchable")
            if why:
                return why
            pathlib.Path(src).write_text(json.dumps(blind[1:]), encoding="utf-8")
            return check_refused(lambda: read_blind("scouted-seam", src, repo=root), "modified since HEAD")

    def check_blind_keys_arm():
        """TOOL-dIndexedDesign-31: a planted key no tuple names never prints, though the deny-list it replaced prints it,
        and a case whose required key is absent, or holds no non-empty string, refuses naming both."""
        planted = {"hint", "probe_evidence"}
        cases = [dict(c, slug="s", hint="x.py", probe_evidence="x.py ranked first") for c in blind]
        with tempfile.TemporaryDirectory() as tmp:
            root, src = build_blind_repo(tmp, cases)
            got = [list(c["input"]) for c in read_blind("scouted-seam", src, repo=root)]
            if got != [list(SCOUTED_SEAM_INPUT_KEYS)] * 2:
                return f"--blind printed the keys {got!r}, not the tuple's alone"
            entry = INSTANCES["scouted-seam"]
            held = entry["case_input"]
            entry["case_input"] = lambda case: {k: v for k, v in case.items() if k not in ("ground_truth", "control")}
            try:
                loose = read_blind("scouted-seam", src, repo=root)
            finally:
                entry["case_input"] = held
            if not all(planted <= set(c["input"]) for c in loose):
                return f"the deny-list printed no planted key, so the fixture proves nothing: {loose!r}"
        for key, first in (("sha_before", {k: v for k, v in blind[0].items() if k != "sha_before"}),
                           ("prompt", dict(blind[0], prompt="")), ("repo", dict(blind[0], repo=None))):
            with tempfile.TemporaryDirectory() as tmp:
                root, src = build_blind_repo(tmp, [first, blind[1]])
                why = check_refused(lambda: read_blind("scouted-seam", src, repo=root), "case a", f"`{key}`")
            if why:
                return why
        return None

    def check_blind_controls_arm():
        """A case set with no control refuses, and one held out on every case prints."""
        with tempfile.TemporaryDirectory() as tmp:
            root, src = build_blind_repo(tmp, blind[:1])
            why = check_refused(lambda: read_blind("scouted-seam", src, repo=root), "must carry controls")
        if why:
            return why
        with tempfile.TemporaryDirectory() as tmp:
            root, src = build_blind_repo(tmp, [dict(blind[0], held_out=True)])
            return None if len(read_blind("scouted-seam", src, repo=root)) == 1 else "the held-out set did not print"

    def check_blind_trees_arm():
        """Each input gains the paths of its trees and its index, and an absent index refuses naming its path."""
        with tempfile.TemporaryDirectory() as tmp:
            root, src = build_blind_repo(tmp, blind)
            trees = pathlib.Path(tmp, "trees")
            for rel in ("c01/gov", "c02/gov", "c02/core"):
                (trees / rel).mkdir(parents=True)
            for short in ("c01", "c02"):
                (trees / short / "house-index.md").write_text("# House index\n", encoding="utf-8")
            got = [c["input"] for c in read_blind("scouted-seam", src, trees, root)]
            at = trees.resolve().as_posix()
            if (got[0]["tree"], got[0]["index"], got[1].get("core_tree"), "core_tree" in got[0]) != (
                    f"{at}/c01/gov", f"{at}/c01/house-index.md", f"{at}/c02/core", False):
                return f"--trees gave {got!r}"
            (trees / "c01" / "house-index.md").unlink()
            return check_refused(lambda: read_blind("scouted-seam", src, trees, root), "case a", f"{at}/c01/house-index.md")

    def build_class_case(cid, confirmed, anchor):
        """One bug-class case over an index of twenty classes, `c0` to `c19`."""
        return {"id": cid, "review": cid + ".md", "before": "b" * 40, "confirmed": confirmed, "anchor": anchor,
                "control": not confirmed, "classes": [f"c{n}" for n in range(20)],
                "input": {"spec": [cid], "index": "the index"}}

    def measure_class_fixture(cases, answers):
        """The experiment's lines over `answers`, `{arm: {case id: [class name, ...]}}`, each arm a rerun of the first."""
        with tempfile.TemporaryDirectory() as tmp:
            for name, held in (("cases", cases), ("results", {arm: {cid: {"classes": [{"name": n, "why": "w"} for n in names]}
                                                                    for cid, names in rows.items()} for arm, rows in answers.items()})):
                pathlib.Path(tmp, name + ".json").write_text(json.dumps(held), encoding="utf-8")
            arms = [{"name": arm, "base": None if k == 1 else next(iter(answers)), "dispatched": len(cases),
                     "settings": {"variant": "intent", "effort": "medium", "rerun": k}} for k, arm in enumerate(answers, 1)]
            return check_experiment({"instance": "bug-class-intent", "cases": str(pathlib.Path(tmp, "cases.json")),
                                     "results": str(pathlib.Path(tmp, "results.json")), "arms": arms})

    # The anchor names thirteen classes over the three cases and hits two of them, a precision of 15.4%.
    class_cases = [build_class_case("a", ["c0", "c1"], ["c0", "c5", "c6", "c7", "c8"]),
                   build_class_case("b", ["c2", "c3"], ["c2", "c5", "c6", "c7", "c8"]), build_class_case("c", [], ["c5", "c6", "c7"])]
    arm_one = "intent@medium#1"

    def check_class_refuses_arm():
        """TOOL-dIndexedDesign-14 AC3: six classes, a class the index lacks, and an answer of another shape each refuse by arm and
        case. TOOL-dIndexedDesign-38 AC17: such an answer leaves its case unparsed and the run standing, and an arm that parsed ten
        of its cases, each with a hit and nothing else, reads unarmed. RED with the parsed test dropped from the verdict."""
        good = {"a": ["c0", "c1"], "b": ["c2", "c3"], "c": []}
        for cid, names, why in (("b", [f"c{n}" for n in range(6)], "the answer names 6 classes, past BUG_CLASS_CAP 5"),
                                ("a", ["c99"], "the answer names c99, absent from the case's index")):
            got = measure_class_fixture(class_cases, {arm_one: dict(good, **{cid: names})})
            if got[1:3] != [f"parsed {arm_one}: 2 of 3", f"unparsed arm {arm_one} case {cid}: {why}"] or (
                    got[-2:] != [f"verdict {arm_one}: unarmed — parsed 2 of 3", "verdict bug-class-intent: unarmed"]):
                return f"an answer refused for case {cid} printed {got!r}"
        many = [build_class_case(f"k{n}", ["c0"], ["c0" if n == 0 else "c9", "c5"]) for n in range(47)]
        got = measure_class_fixture(many, {arm_one: {f"k{n}": ["c0"] for n in range(10)}})
        if got[-2] != f"verdict {arm_one}: unarmed — parsed 10 of 47":
            return f"ten parsed cases of forty-seven printed {got!r}"
        got = measure_class_fixture(class_cases, {arm_one: {"a": ["c99"]}})
        if got[-2] != f"verdict {arm_one}: unarmed — parsed 0 of 3":
            return f"an arm with no answer left printed {got!r}"
        return check_refused(lambda: read_class_answer(arm_one, class_cases[0], {"seams": []}), "case a", "no `classes` list")

    def check_class_verdict_arm():
        """TOOL-dIndexedDesign-14 AC3: an arm is armed on more hits, a higher precision and the floor together, and the instance
        only where every rerun is. RED with the precision floor dropped, under which the 19% arm reads armed."""
        win = {"a": ["c0", "c1", "c9", "c10", "c11"], "b": ["c2", "c3", "c9", "c10", "c11"], "c": []}
        tie = {"a": ["c0"], "b": ["c2"], "c": []}
        got = measure_class_fixture(class_cases, {arm_one: win})
        want = ["arm intent@medium#1: base", "parsed intent@medium#1: 3 of 3",
                "paired 3 of 3 · intent@medium#1 unanswered none · hits 4 · named 10 · precision 40%",
                "paired 3 of 3 · anchor · hits 2 · named 13 · precision 15.4%",
                "verdict intent@medium#1: armed", "verdict bug-class-intent: armed"]
        if got != want:
            return f"the winning arm printed {got!r}"
        got = measure_class_fixture(class_cases, {arm_one: win, "intent@medium#2": tie})[-3:]
        if got != ["verdict intent@medium#1: armed", "verdict intent@medium#2: unarmed — hits", "verdict bug-class-intent: unarmed"]:
            return f"equal hits in one rerun printed {got!r}"
        # Four hits in twenty-one names, 19%, against an anchor of one in twenty-five: only the floor stands between it and armed.
        five = [build_class_case(cid, ["c0"], ["c0" if cid == "a" else "c9", "c5", "c6", "c7", "c8"]) for cid in "abcde"]
        low = {cid: ["c0", "c1", "c2", "c3"] + (["c4"] if cid == "a" else []) for cid in "abcd"}
        got = measure_class_fixture(five, {arm_one: dict(low, e=["c1", "c2", "c3", "c4"])})
        if got[2].rpartition(" · ")[2] != "precision 19%" or got[-2] != "verdict intent@medium#1: unarmed — precision":
            return f"a precision of 19% printed {got!r}"
        return None

    def check_class_blind_arm():
        """TOOL-dIndexedDesign-14 AC4: `--blind` prints a case's `spec` and `index` alone, and an `input` of other keys refuses."""
        with tempfile.TemporaryDirectory() as tmp:
            root, src = build_blind_repo(tmp, class_cases)
            got = read_blind("bug-class-intent", src, repo=root)
            if got != [{"id": c["id"], "input": c["input"]} for c in class_cases]:
                return f"--blind printed {got!r}"
        leaky = [dict(class_cases[0], input=dict(class_cases[0]["input"], confirmed=["c0"])), class_cases[2]]
        with tempfile.TemporaryDirectory() as tmp:
            root, src = build_blind_repo(tmp, leaky)
            return check_refused(lambda: read_blind("bug-class-intent", src, repo=root), "case a", "`input`")

    arms = [("paired-refuses", check_paired_refuses), ("row-refuses", check_row_refuses), ("tag-section", check_tag_section),
            ("instances", check_instances_arm), ("scouted-proof", check_scouted_proof), ("conformance", check_conformance),
            ("deterministic", check_deterministic), ("experiment-evidence", check_evidence_arm),
            ("experiment-freeze", check_freeze_arm), ("experiment-variable", check_variable_arm),
            ("experiment-parsed", check_parsed_arm), ("experiment-judge", check_judge_arm), ("experiment-union", check_union_arm),
            ("known-set", check_known_set_arm), ("tag-drive", check_tag_drive_arm), ("design-recall", check_design_recall_arm),
            ("replay-manifest", check_replay_manifest_arm), ("conformance-root", check_conformance_root_arm),
            ("tag-item", check_tag_item_arm), ("experiment-freeze-spelling", check_freeze_spelling_arm),
            ("pairing-walk", check_pairing_walk_arm), ("replay-subject", check_replay_subject_arm),
            ("experiment-references", check_references_arm), ("held-out-pathspec", check_held_out_pathspec_arm),
            ("held-out-tracked", check_held_out_tracked_arm), ("stated-shape", check_stated_shape_arm),
            ("appendix-pipe", check_appendix_pipe_arm), ("appendix-break", check_appendix_break_arm),
            ("proof-pinned", check_proof_pinned_arm), ("map-known", check_map_known_arm), ("map-verdict", check_map_verdict_arm),
            ("map-experiment", check_map_experiment_arm), ("map-noise", check_map_noise_arm),
            ("map-transcript", check_map_transcript_arm), ("blind-input", check_blind_input_arm),
            ("blind-keys", check_blind_keys_arm), ("blind-controls", check_blind_controls_arm), ("blind-trees", check_blind_trees_arm),
            ("class-refuses", check_class_refuses_arm), ("class-verdict", check_class_verdict_arm), ("class-blind", check_class_blind_arm),
            *((f"code-{plant}", lambda plant=plant: check_code_plant(plant)[1]) for plant in CODE_PLANTS)]
    passed = skipped = ran = 0
    for name, arm in arms:
        ran += 1
        try:
            why = arm()
        except Exception as exc:  # an arm that crashes is a red arm, never a dead runner
            why = f"raised {exc!r}"
        if isinstance(why, tuple):
            print(f"SKIP {name}: {why[1]}")
            skipped += 1
            continue
        print(f"ok {name}" if why is None else f"FAIL {name}: {why}")
        passed += why is None
    print(f"replay_scorer selftest: {passed}/{ARMS_DECLARED} arms" + (f" · {skipped} skipped" if skipped else ""))
    if ran != ARMS_DECLARED:
        print(f"FAIL replay_scorer selftest: {ran} arm(s) ran against {ARMS_DECLARED} declared")
    return 0 if passed + skipped == ran == ARMS_DECLARED else 1


def main(argv):
    ap = argparse.ArgumentParser(prog="replay_scorer.py", description="Score committed replay outputs through one instance.")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--instance", metavar="KEY")
    ap.add_argument("--cases", metavar="SRC")
    ap.add_argument("--results", metavar="SRC")
    verbs = ap.add_mutually_exclusive_group()
    verbs.add_argument("--grade", metavar="ARM")
    verbs.add_argument("--compare", nargs="+", metavar="ARM")
    verbs.add_argument("--judged", nargs="+", metavar="ARM")
    ap.add_argument("--known", metavar="SRC")
    ap.add_argument("--candidate", metavar="SRC")
    ap.add_argument("--window", type=int, default=10)
    ap.add_argument("--experiment", metavar="SRC")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--blind", nargs=2, metavar=("INSTANCE", "SRC"))
    ap.add_argument("--trees", metavar="DIR")
    ap.add_argument("--design-recall", action="store_true")
    ap.add_argument("--key", metavar="FILE")
    ap.add_argument("--seed", metavar="MODE")
    ap.add_argument("--corpus", action="store_true")
    ap.add_argument("--fixture", action="store_true")
    ap.add_argument("--plant", choices=CODE_PLANTS)
    ap.add_argument("records", nargs="*", metavar="RECORD")
    args = ap.parse_args(argv)
    if args.selftest:
        return run_selftest()
    if args.trees and not args.blind:
        ap.error("--trees is --blind's")
    if args.blind:
        try:
            print_blind_cases(*args.blind, args.trees, args.repo)
        except Refusal as exc:
            print(f"replay_scorer: REFUSED — {exc}", file=sys.stderr)
            return 2
        return 0
    if (args.corpus or args.fixture or args.plant) and args.instance != "code-replay":
        ap.error("--corpus, --fixture and --plant are the code-replay instance's")
    if args.instance == "code-replay" and not args.experiment:
        if args.corpus == bool(args.fixture or args.plant) or bool(args.fixture) != bool(args.plant):
            ap.error("code-replay is scored as --experiment <src>; it takes --corpus, or --fixture --plant <case>")
        try:
            if args.corpus:
                print("\n".join(e["line"] for e in derive_code_corpus(args.repo)))
                return 0
            lines, why = check_code_plant(args.plant)
        except Refusal as exc:
            print(f"replay_scorer: REFUSED — {exc}", file=sys.stderr)
            return 2
        print("\n".join(lines))
        if isinstance(why, tuple):
            print(f"replay_scorer: SKIP {args.plant} — {why[1]}", file=sys.stderr)
            return 2
        if why:
            print(f"replay_scorer: FAIL {args.plant} — {why}", file=sys.stderr)
            return 1
        return 0
    if args.records and not args.design_recall:
        ap.error("a positional record is read by --design-recall alone")
    if args.design_recall:
        if args.seed not in DESIGN_SEEDS:
            ap.error(f"--design-recall needs --seed, one of {', '.join(DESIGN_SEEDS)}, not {args.seed!r}")
        if args.seed == "none":
            print("design-recall: recall is not graded under review.design-audit.seed none, and no key was read")
            return 0
        if not (args.key and args.records):
            ap.error("--design-recall needs --key <known-set file> and one review record per run")
        try:
            key = pathlib.Path(args.key)
            if not key.is_file():
                raise Refusal(f"key {args.key}: no such file; its SHA-256 is taken over the file's bytes")
            raw = key.read_bytes()
            try:
                known = parse_known_set(raw.decode("utf-8"))
            except UnicodeDecodeError as exc:
                raise Refusal(f"key {args.key}: not UTF-8 ({exc})") from None
            records = [(src, read_raw_output(src, args.repo)) for src in args.records]
            lines, ok = measure_design_recall(records, known["rows"], args.seed, hashlib.sha256(raw).hexdigest())
        except Refusal as exc:
            print(f"replay_scorer: REFUSED — {exc}", file=sys.stderr)
            return 2
        print("\n".join(lines))
        return 0 if ok else 1
    if args.experiment:
        # Every line is derived before the first prints, so a refusal leaves no figure on stdout.
        try:
            try:
                manifest = json.loads(read_raw_output(args.experiment, args.repo))
            except ValueError as exc:
                raise Refusal(f"manifest {args.experiment}: not JSON ({exc})") from None
            lines = check_experiment(manifest, args.repo)
        except Refusal as exc:
            print(f"replay_scorer: REFUSED — {exc}", file=sys.stderr)
            return 2
        print("\n".join(lines))
        return 0
    instance = INSTANCES.get(args.instance)
    if instance is None:
        ap.error(f"--instance must name one of {', '.join(INSTANCES)}, not {args.instance!r}")
    if args.instance in ("map-replay", "bug-class-intent"):
        ap.error(f"{args.instance} is scored as --experiment <src> alone, over a manifest whose instance is {args.instance}")
    try:
        if args.instance == "scouted-seam":
            verb = next((v for v in ("grade", "compare", "judged") if getattr(args, v)), None)
            if not (args.cases and args.results and verb):
                ap.error("scouted-seam needs --cases, --results and one of --grade, --compare or --judged")
            corpus, results = read_scouted_population(args.cases, args.results, args.repo)
            print("\n".join(instance["measure"][verb](corpus, results, getattr(args, verb))))
            return 0
        if not (args.known and args.candidate):
            ap.error("review-replay needs --known and --candidate")
        if args.window < 0:
            ap.error("--window must be 0 or more")
        known_text = read_raw_output(args.known, args.repo)
        cand_text = read_raw_output(args.candidate, args.repo)
    except Refusal as exc:
        print(f"replay_scorer: REFUSED — {exc}", file=sys.stderr)
        return 2
    replay, refusal = instance["measure"](known_text, cand_text, args.window, args.repo)
    if refusal:
        side, err = refusal
        print(f"replay_scorer: REFUSED {side} {args.known if side == 'known' else args.candidate} — {err}", file=sys.stderr)
        return 2
    # The printer stays in the instance's adapter (it imports this module), so it is imported here, at use.
    from review_replay import print_score
    print_score(args.known, replay["known"], args.candidate, replay["candidates"], replay["window"], replay["score"], replay["mode"],
                replay["canon"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
