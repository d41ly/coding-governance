#!/usr/bin/env python3
"""model.py — one unattended run's sources joined into one account of it. gov:kit runlog@1.30

A run's evidence is spread across its run-state file, three journals, git, its build folder and, where
local, its session extracts. `build_run_model` joins them into ONE model of ONE run: a timeline, a
decision ledger, a conformance block, an anomaly set, the owner's turns by position, what it cost, and
a coverage block saying how much of each answer the sources support. Every later surface renders from
this model rather than re-deriving it, and `derive_run_starts` is the one owner of which commit
started which run. The rules, each with the measurement behind it, are the unit's spec
(TOOL-dLoggedFlight-8) and the kit README's model section; this docstring does not restate them.

EVERY SOURCE READER RETURNS WHAT IT READ AND A COVERAGE STATE, and the join never fails on a missing
source: it marks the state and continues, because most runs predate the journals and must still model
from their run-state files and git. A run log is evidence, never an input, so nothing here decides a
run's fate and no verb reads what this prints.

GIT COST IS CONSTANT. Every git process goes through `run_git`, and a model costs the same number of
them whatever the run's commit or record count: one log for the run starts, one ref listing, one log
over the run-state paths, one over the own-commit range, one `rev-list` of the start's descendants
for the push join and the merged flag, and one `cat-file --batch` for every blob. The self-test
counts them independently of `GIT_CALLS`.

ONE WINDOW BOUNDS EVERY TIMED SET. Once the window is known, every set the model derives from a timed
source goes through `check_in_window` and nothing wider, so no answer is windowed where one beside it
is not. The spec's S2 names the sets, and the two reads it leaves to the era.

WHAT THIS DOES NOT DO. It judges no decision's quality and renders nothing for a tracked file. Every
answer that is inferred rather than read is named in the model's `method` field, so a reader knows
which is which. It reads every path it is handed or resolves from git and the memory-tree conf; it
names nothing outside this kit by literal.
"""
from __future__ import annotations

import calendar
import json
import os
import pathlib
import re
import subprocess
import sys
import time
from collections import Counter
from dataclasses import asdict, dataclass, field

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import extract as ex  # noqa: E402
import runlog_lib as rl  # noqa: E402

MODEL_SCHEMA = 1
# A decision row's head unit id, its slug the slug grammar's class (TOOL-dTotalRecall-5 S7).
UNIT_HEAD_RE = rl.derive_slug_pattern(lambda c: r"[A-Z]+-(?:" + c + r")-[0-9]+")
# The CLOSED lists. The self-test drives a fixture for every member and holds every fixture's answer
# to membership, in both directions, so a member with no fixture and an answer outside the list both
# red.
ANOMALY_KINDS = ("nonterminal-merged", "no-progress", "out-of-band-edit", "refusal-loop", "killed-verb",
                 "push-outside-lander", "red-behind-zero", "destructive-git", "converged-on-blocked",
                 "idle-gap", "multi-run-session", "stalled")
# WHAT EACH KIND IS DECIDED FROM (R2-M2 of the closing review, round 2), one entry per member above,
# naming the SOURCES its trigger reads. A kind whose sources the model did not read cannot fire at
# all, so its absence from the anomaly set is an UNKNOWN and never a clean zero: `destructive-git`
# and `red-behind-zero` are built from `tools`, which is empty unless a transcript is local, and a
# run whose transcripts are not local committed `anomalies 0` with neither kind ever looked for. The
# record renders the judged count of this table beside them. The names are `SOURCE_NAMES` plus
# `idle`, which names the idle JUDGEMENT rather than a source — the same vocabulary the record's
# `count_sources` declares in, so one reader answers for both. `check_anomaly_sources` grades it.
ANOMALY_SOURCES = {
    "nonterminal-merged": ("git",),
    "no-progress": ("git",),
    "out-of-band-edit": ("driver",),
    "refusal-loop": ("driver",),
    "killed-verb": ("driver",),
    "push-outside-lander": ("pushes",),
    "red-behind-zero": ("transcripts", "gates"),
    "destructive-git": ("transcripts",),
    "converged-on-blocked": ("run-state",),
    "idle-gap": ("idle",),
    "multi-run-session": ("driver",),
    "stalled": ("driver", "git"),
}
# `refused-landing` first because it is decided from the journal, which the drift signal's table of
# tracked bytes cannot see; the other four ARE that table, cited in the spec and not restated there.
MERGED_SUBCLASSES = ("refused-landing", "retired-unit", "surfaced-park", "no-rows", "other")
CONFORMANCE_ITEMS = ("brief-before-build", "phases-walked", "green-at-close", "keepalive-reaped",
                     "review-exited")
CONFORMANCE_STATES = ("MET", "UNMET", "UNJUDGEABLE")
# `stale` is the transcripts' alone (TOOL-dLoggedFlight-16 S3): a session read from a store extract
# made before the window's end. The record's `COUNTED_STATES` does not hold it, so it withholds.
COVERAGE_STATES = ("present", "absent", "partial", "dead", "not-local", "stale")
OWNER_POSITIONS = ("launch", "pre-run", "in-window", "post-close")
SOURCE_NAMES = ("run-state", "driver", "gates", "pushes", "git", "transcripts", "build-folder")
LEDGER_SOURCES = ("decision", "abort", "override", "waiver", "handoff", "rescope-retire",
                  "rescope-supersede", "rescope-defer", "review", "trailer", "spec-mark", "decision-log",
                  "ledger")
# THE DRIVER'S OWN SETS, COPIED, because a kit reads no sibling kit at run time. A replicated policy
# value is held to the file that owns it: the withheld self-test extracts these from the driver's
# source where that file is present, compares both directions, and announces its skip where it is not.
PARK_KINDS = ("decision", "abort", "override", "waiver", "proposal", "rescope", "dispatch", "review",
              "brief", "hold", "resume", "handoff", "refusal", "fix-pass", "fix-of")
# `fix-of` joined in TOOL-dWitnessedBar-21: `--dispatch --fix-of`'s history row, the red a fix pass is
# declared against; not owed, so it joins `--status`'s noted count.
# `fix-pass` joined in TOOL-dDeclaredLoop-32: `--fix-pass`'s history row, one fix pass against a unit's
# acceptance; not owed, so it joins `--status`'s noted count.
# `refusal` joined in TOOL-dDeclaredLoop-14: `--refused`'s history row, read by the loop kit's engine.
# `handoff` joined both in TOOL-dUnstuckLanding-13: its row is the landing recipe the owner is shown,
# so it is owed, and it sits in LEDGER_SOURCES after `waiver` so the owed kinds still lead that tuple.
PARK_KINDS_OWED = ("decision", "abort", "override", "waiver", "handoff")
# `defer` joined in TOOL-dUnstuckLanding-18: a unit set aside against an open ask lands the build
# without it, so the owner is owed the row, and `rescope-defer` sits with the other owed acts.
PARK_ACTS_OWED = ("retire", "supersede", "defer")
PHASES_TERMINAL = ("LANDED", "ABORTED")
# The phases at and past the close. An item whose evidence exists only once a run has closed is
# UNJUDGEABLE before it, rather than UNMET for a run that has not got there yet.
PHASES_CLOSED = ("LANDING",) + PHASES_TERMINAL
REVIEW_EXITS = ("CONVERGED", "NON-CONVERGENT", "CEILING")
# The verbs whose END carries a unit, which is what attribution reads. Every other verb leaves the unit
# where it was, so a heartbeat `--status` between a `--brief` and an event does not reset it.
UNIT_VERBS = ("--brief", "--dispatch", "--rescope", "--review")
# The verbs whose call never makes its tree the run's (spec S3, H2 of the closing review, round 1).
# `--status` and `--resume` only read the record, so the owner or any session runs them from any tree;
# `--landed` runs after the close in the primary tree, which every run lands from. Keyed on every tree
# any call ran in, one owner's `--status` there made every other run's bar and push the run's.
# `--audit`, main's stall probe and the call the keepalive tick runs, reads the record as `--status`
# does, so it claims no tree either (the second origin/main reconcile, 2026-09-16).
TREE_BLIND_VERBS = ("--status", "--resume", "--landed", "--audit")
# The verbs that only READ the run's record, so a call of one is a VISIT and not an act of the run
# (R2-M1 of the closing review, round 2). NAMING A SESSION AND CLAIMING A TREE ARE DIFFERENT
# QUESTIONS, which is why this is a second constant and not a use of the one above, a PROPER subset
# of which it is: `--resume` continues the run and `--landed` lands it, so both are the run's own
# acts whatever session made them, while neither makes the tree it ran in the run's.
READ_ONLY_VERBS = ("--status", "--audit")
IDLE_GAP_S = 900
# B1 (closing review, round 1): a stretch with an owner turn inside it, or within this many seconds of
# either end, is kept out of the idle gaps and counted. Dropping the turn from the gap sequence is not
# enough alone: the owner's reply lands seconds after the turn, so a gap that ends on the reply still
# places the turn to within that latency. One idle threshold, because a stretch that close is the
# owner's own episode rather than the run's idleness.
IDLE_OWNER_GUARD_S = IDLE_GAP_S
# F1, RESOLVED (agent, 2026-09-13, delegated): six heartbeats with no head or phase change, one hour
# at the declared ten-minute cadence. Both numbers are printed in the anomaly's evidence.
HEARTBEAT_CADENCE_S = 600
STALL_HEARTBEATS = 6
# The calls that count as a heartbeat: `--status`, and `--audit`, the stall probe the keepalive tick
# runs since the second origin/main reconcile.
HEARTBEAT_VERBS = ("--status", "--audit")
REFUSAL_LOOP_MIN = 3
# L5 (closing review, round 1): a commit subject names every id of a contiguous range it spells
# `<id>..<m>`, as the memory-tree index generator expands one in a Serves line. A range of more ids
# than this is no build's unit set, and anyone committing types a subject, so a longer one names its
# first id alone rather than make the model's cost grow with what was typed.
UNIT_RANGE_MAX = 1000
JOURNALS = ("driver", "gates", "pushes")
MODELS_DIR = "models"
DECISION_LOG = "DECISIONS.md"
# The spellings that make a decision-log row the owner's (spec S4), and the near-miss the report-only
# arm prints beside them. A row is the owner's when ANY spelling hits; each is counted separately.
OWNER_SPELLINGS = (("(owner)", re.compile(r"\(owner\)")), ("(owner,", re.compile(r"\(owner,")),
                   ("(owner:", re.compile(r"\(owner:")),
                   ("owner ruling", re.compile(r"owner ruling", re.I)),
                   ("owner call", re.compile(r"owner call", re.I)))
OWNER_NEAR_MISS = re.compile(r"\(owner[A-Za-z]")
# What makes an acceptance line not met. Heuristic, and named so in `method`.
LEDGER_UNMET_RE = re.compile(r"\b(owed|not met|unmet)\b", re.I)
AC_LINE_RE = re.compile(r"- (AC[0-9]+) — ")

ISO_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
ROW_RE = re.compile(r"([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z) ([a-z][a-z-]*) · item (.*)")
FACT_RE = re.compile(r"([a-z][a-z0-9-]*): ?(.*)")
ARCHIVE_RE = re.compile(r"RUN\.([A-Z]+)\.([0-9a-f]{8})\.md")
UNIT_RANGE_TAIL_RE = re.compile(r"\.\.([0-9]+)\b")
MARK_RE = re.compile(r"RESOLVED \((owner|agent), ([0-9]{4}-[0-9]{2}-[0-9]{2})(, delegated)?\)")
VERDICT_RE = re.compile(r"## Verdict: *(.*)")
SHA_RE = re.compile(r"[0-9a-f]{40}")

# Every inferred answer, named. A reader of the model learns here which answers are read and which
# are the join's own inference, so a heuristic never passes for a measurement.
METHOD = {
    "run-starts": "read: the commits that added each run-state path, with renames off; a run whose start "
                  "added the live record and an archive together is marked joint_add",
    "journal-local": "inferred: a journal the window starts after, holding none of the run's lines, is "
                     "not-local when this node's driver journal holds none of the run's own segment",
    "journal-join": "read: a record-creating preflight START joins the first start commit at or "
                    "after its END, the latest such START winning a commit",
    "own-commits": "inferred: an era commit inside the window descending from the start commit whose "
                   "subject names a unit id of the build",
    "build-commit": "heuristic: a unit's first own non-merge commit touching a path outside the memory "
                    "root, so a spec commit that re-renders a generated index is not a build",
    "push-join": "inferred: a push from a tree the run holds inside the window, or one inside it "
                 "pushing the default branch to a sha carrying the run's last own commit made at or "
                 "before the push's START",
    "gate-join": "read where a joined push pinned gate_run, inferred from a tree the run holds otherwise",
    "trees": "inferred: a tree is held from the run's first call there that claims it, a preflight or "
             f"any verb but {', '.join(TREE_BLIND_VERBS)} read before the close, to another run's first "
             "claim there after the run's last",
    "window-end": "inferred for a non-terminal run: one second past its last journal line, record "
                  "commit, own commit, or line of a tree it holds; a read-only visit another "
                  "session made is none of those",
    "close-head": "inferred: the first parent of the commit recording the LANDING write, else HEAD",
    "attribution": "inferred: a call inside the window takes the most recent END of its session, of "
                   "any run, and is unattributed when that END is another run's",
    "decision-log-owner": "heuristic: (owner followed by ), , or :, or owner ruling or owner call in "
                          "any case",
    "ledger-unmet": "heuristic: an acceptance line saying owed, not met or unmet",
    "stall-heads": "inferred: the run's own and record commits stand in for its worktree head",
    "idle": "inferred: a stretch of IDLE_GAP_S or more between two events that no event of any source "
            "covers, a tool call covering its span and an owner turn covering nothing; judged only "
            "where the transcripts read present, and kept out within IDLE_OWNER_GUARD_S of an owner "
            "turn",
    "sessions": "read from the START lines of the run's in-window calls, the verbs of "
                f"{', '.join(READ_ONLY_VERBS)} excepted, which read the record and name no session of "
                "the run; heuristic when discovered by slug in the store, where a session is kept only "
                "when it reaches the window; each read from its local transcript before its store "
                "extract",
}

GIT_CALLS = [0]


@dataclass
class RunModel:
    """One run, joined. Every field is JSON-shaped, so `asdict` is the model's serialisation."""
    slug: str
    run: int
    runs: int
    runkey: str
    record: str
    start_commit: str
    era: dict
    window: dict
    # The window a fresh clone derives from GIT alone, the call the schema leg makes (spec S1 of
    # TOOL-dLoggedFlight-24). The committed record renders its bounds from this field and never from
    # `window` above, which is journal-bound and closes at a time no public source shows. It bounds
    # nothing: `window` above still bounds every timed set.
    record_window: dict
    phase: str
    terminal: bool
    facts: dict
    repairs: list
    worktrees: list
    sessions: list
    own_commits: list
    last_own: str | None
    merged: bool | None
    close: dict
    timeline: list
    tools: list
    record_rows: list
    record_commits: list
    shared_sessions: list
    units: list
    ledger: dict
    conformance: list
    anomalies: list
    owner_positions: dict
    usage: dict
    attribution: dict
    coverage: dict
    # The line numbers, per producer file, of every journal line this model attributed to the run. The
    # committed record hashes those lines (TOOL-dLoggedFlight-9 S5), so this model is the ONE owner of
    # which lines are the run's, and the record never re-joins them.
    journal_lines: dict = field(default_factory=dict)
    method: dict = field(default_factory=lambda: dict(METHOD))
    cost: dict = field(default_factory=dict)
    schema: int = MODEL_SCHEMA


# ---------------------------------------------------------------------------------- small readers

def derive_iso(t) -> str | None:
    return None if t is None else time.strftime(ISO_FORMAT, time.gmtime(float(t)))


def parse_iso(text) -> float | None:
    try:
        return float(calendar.timegm(time.strptime(text, ISO_FORMAT)))
    except (TypeError, ValueError):
        return None


def parse_float(value) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


# >>> path_key_py -- canonical copy: path_key.py in the gov lib dir (byte-identical; gated)
def derive_path_key(path, msys=True) -> str:
    """A path in one spelling, so two copies of one path compare equal (TOOL-dTotalRecall-53 S24 S33). Forward
    slashes, no trailing slash, the MSYS `/c/` form folded to `c:/` and the drive letter lowercased on every
    platform, as a transcript written on Windows reads the same anywhere; and on Windows, whose paths are
    case-blind, the whole path lowercased, not the drive letter alone. Without `msys` a `/c/` stays what it says, a
    folder of one letter at the root, for a caller whose paths are all of this platform (DEPL-dShippedRelease-144)."""
    s = str(path or "").replace("\\", "/").rstrip("/")
    m = re.match(r"/([A-Za-z])(/|$)", s) if msys else None
    if m:
        s = f"{m.group(1)}:{s[2:]}"
    if re.match(r"[A-Za-z]:", s):
        s = s[0].lower() + s[1:]
    return s.lower() if os.name == "nt" else s
# <<< path_key_py


def run_git(root, args, stdin=None) -> bytes:
    """ONE git process, counted. Raises ValueError naming the call when git refuses it."""
    GIT_CALLS[0] += 1
    try:
        proc = subprocess.run(["git", "-C", str(root), "-c", "core.quotepath=off", *args], input=stdin,
                              capture_output=True)
    except OSError as exc:
        raise ValueError(f"runlog: git could not be run: {exc}") from exc
    if proc.returncode != 0:
        why = proc.stderr.decode("utf-8", "replace").strip().splitlines()
        raise ValueError(f"runlog: git {args[0]} refused ({why[0] if why else proc.returncode})")
    return proc.stdout


def resolve_repo_root(start=None) -> pathlib.Path:
    """The work-tree top of the repository holding `start`. One git call."""
    out = run_git(start or ".", ["rev-parse", "--show-toplevel"]).decode("utf-8", "replace").strip()
    if not out:
        raise ValueError("runlog: not inside a git work tree")
    return pathlib.Path(out)


# ---------------------------------------------------------------------------------- the run starts

def derive_run_starts(root, memory_root=None, slugs=None, tracked=None) -> dict:
    """`{slug: [run, ...]}`, oldest first, keyed on the commit that STARTED each run.

    ONE git call for one build or the whole population: the commits that ADDED a run-state path, renames
    off. A rotation is a `git mv -f` plus a fresh `RUN.md` in the successor's preflight commit, so with
    renames off that commit ADDS the archive and only modifies `RUN.md`: each rotation commit is its
    successor's start, an archive takes the entry immediately before the commit that added it, and the
    live `RUN.md` takes the last. A path's own creation commit cannot tell an archive from its successor.
    A run's `k` is its 1-up position, and `runkey` the first 8 hex of its start.

    `tracked`, a set of repo-relative paths, answers which run-state files exist instead of the working
    tree, so a caller grading the INDEX (the schema leg, TOOL-dLoggedFlight-10) gets the index's runs.

    A commit that ADDS a build's live `RUN.md` and one of its archives together leaves every run it
    holds on one start, since no earlier entry under the path names the archive's. A squashed history
    leaves that shape, and so does a memory root or build folder moved in one commit, which with
    renames off adds every record it moves. Nothing here follows a path back past it: each run whose
    start is such a commit carries `joint_add`, and the schema leg names the shape when it refuses
    the shared start (L3 of the closing review, round 1).
    """
    root = pathlib.Path(root)
    mr = memory_root if memory_root is not None else rl.resolve_memory_root(root)

    def check_present(rel) -> bool:
        return rel in tracked if tracked is not None else (root / rel).is_file()

    names = ["*"] if slugs is None else list(slugs)
    if not names:
        return {}
    specs = []
    for s in names:
        specs += [f"{mr}/builds/{s}/RUN.md", f"{mr}/builds/{s}/RUN.*.md"]
    raw = run_git(root, ["log", "--no-renames", "--diff-filter=A", "--name-only",
                         "--format=%x1e%H %ct", "--", *specs]).decode("utf-8", "replace")
    prefix = f"{mr}/builds/"
    entries: dict = {}
    joint: dict = {}
    for chunk in raw.split("\x1e")[1:]:
        lines = [ln.strip() for ln in chunk.split("\n")]
        head = lines[0].split()
        if len(head) != 2 or SHA_RE.fullmatch(head[0]) is None:
            continue
        sha, ct = head[0], int(head[1])
        added: dict = {}
        # Within one commit the live path sorts before an archive, so a squashed history that adds
        # both at once still gives the archive the earlier of the two entries.
        for path in sorted((p for p in lines[1:] if p.startswith(prefix)),
                           key=lambda p: (not p.endswith("/RUN.md"), p)):
            slug, _, name = path[len(prefix):].partition("/")
            if "/" in name or not (name == "RUN.md" or ARCHIVE_RE.fullmatch(name)):
                continue
            entries.setdefault(slug, []).append({"sha": sha, "t": ct, "path": path, "name": name})
            added.setdefault(slug, set()).add(name == "RUN.md")
        for slug, kinds in added.items():
            if kinds == {True, False}:
                joint.setdefault(slug, set()).add(sha)
    out = {}
    for slug, found in entries.items():
        found.reverse()
        runs = []
        for j, entry in enumerate(found):
            if entry["name"] != "RUN.md" and check_present(entry["path"]):
                start = found[j - 1] if j > 0 else entry
                runs.append({"record": entry["path"], "start": start["sha"], "t": start["t"]})
        live = f"{prefix}{slug}/RUN.md"
        if check_present(live):
            runs.append({"record": live, "start": found[-1]["sha"], "t": found[-1]["t"]})
        for k, run in enumerate(runs, 1):
            run.update(k=k, runkey=run["start"][:8], joint_add=run["start"] in joint.get(slug, ()))
        if runs:
            out[slug] = runs
    return out


def derive_run_eras(runs) -> list:
    """Run k's era: the commits from its start up to the next start of the same build, or to HEAD for
    the last run. Half-open in commit time, `[t0, t1)`, with `t1` None for the last."""
    eras = []
    for i, run in enumerate(runs):
        nxt = runs[i + 1] if i + 1 < len(runs) else None
        eras.append({"k": run["k"], "start": run["start"], "t0": run["t"],
                     "next": nxt["start"] if nxt else None, "t1": nxt["t"] if nxt else None})
    return eras


def check_in_era(t, era) -> bool:
    return t >= era["t0"] and (era["t1"] is None or t < era["t1"])


# The one timeline engine (TOOL-dWellOiledMachine-34 S4), carried from the runtime kit's trace.py because
# this kit is copy-installed and imports no sibling kit; `build_run_model`'s two sorts call it with `all`.
# >>> timeline_py — canonical copy: trace.py in the runtime kit (byte-identical; gated)
def derive_timeline(events, rows):
    """`(kept, hidden)`: `events` ordered by `(t, source, kind)`, a stable sort, so events equal on
    all three keep the order they came in. `rows` is `all`, keeping every one, or a number, keeping
    the newest `rows`; `hidden` counts the earlier ones it cut, 0 under `all`."""
    ordered = sorted(events, key=lambda e: (e["t"], e["source"], e["kind"]))
    if rows == "all" or len(ordered) <= int(rows):
        return ordered, 0
    cut = len(ordered) - int(rows)
    return ordered[cut:], cut
# <<< timeline_py


def check_in_window(t, window) -> bool:
    """Whether time `t` falls inside the run's half-open window `[start, end)`. THE ONE predicate
    every timed set the model derives is bounded by once the window is known, the sets spec S2 names.
    One predicate, so no answer is windowed where another beside it is not. The closing review's
    round 1 found three that were: attribution counted every call of every session (M1), own commits
    were bounded by the era (M4), and the timeline listed commits past the end (M5)."""
    return (isinstance(t, (int, float)) and not isinstance(t, bool)
            and window["start"] <= t < window["end"])


def check_in_history(graph, tip, sha) -> bool:
    """Whether `sha` is `tip` or an ancestor of it, walked over `graph`, `{commit: [parents]}` of the
    run's start commit's descendants. Every commit on a path from a descendant of the start to `tip` is
    itself one, so the walk never leaves `graph` for an ancestor it could reach."""
    if not tip or not sha:
        return False
    if tip == sha:
        return True
    seen, stack = {tip}, [tip]
    while stack:
        for parent in graph.get(stack.pop(), ()):
            if parent == sha:
                return True
            if parent not in seen and parent in graph:
                seen.add(parent)
                stack.append(parent)
    return False


def derive_record_commits(history, era, live_path) -> list:
    """The run's own writes to its live run-state path, oldest first: the era's non-merge commits that
    added or modified it. Bounded to the era because rotation keeps the path, so the path's history
    also holds every predecessor's writes, its terminal one included. The model and the schema leg
    (TOOL-dLoggedFlight-10) both read this, so the two cannot bound a run's writes differently."""
    return sorted((c for c in history if check_in_era(c["t"], era) and len(c["parents"]) <= 1
                   and any(p == live_path and s in "AM" for s, p in c["files"])), key=lambda c: c["t"])


def derive_window(start, start_from, phases_at, terminal, term_end=None, last_event=None) -> dict:
    """A run's half-open window (spec S2 of TOOL-dLoggedFlight-8), from what the caller read.

    `phases_at` is `[(record commit, phase)]`, oldest first, over `derive_record_commits`. The window
    closes at the END that moved the phase into a terminal one, else, for a terminal run, at its first
    terminal write, else one second after the later of `last_event` and the last record commit, the
    resolution of a commit time, so the run's last event is inside its own window. `last_event` is
    the latest event of every other source the caller owns for the run: the model passes its journal
    lines, its own commits and the lines of the trees it holds (M5 of the closing review, round 1).
    The schema leg passes none, so its non-terminal end is the record commits' alone and is at or
    before the model's; spec S6 of TOOL-dLoggedFlight-10 says why none of its refusals reads it.
    """
    term_write = next((c for c, ph in phases_at if ph in PHASES_TERMINAL), None)
    if term_end is not None:
        end, end_from = term_end, "terminal-end"
    elif terminal and term_write is not None:
        end, end_from = float(term_write["t"]), "terminal-write"
    else:
        last_rec = phases_at[-1][0]["t"] if phases_at else None
        latest = max((v for v in (last_event, last_rec) if v is not None), default=start)
        end, end_from = float(latest) + 1.0, "last-activity"
    return {"start": start, "end": end, "start_from": start_from, "end_from": end_from}


def check_tree_claim(inv) -> bool:
    """Whether a driver call makes the tree it ran in its run's (spec S3): a call that starts one,
    `OPENING_VERBS`, always does, and any other call does unless its verb is in `TREE_BLIND_VERBS` or its
    START read a phase at or past the close, since a call made once the run has closed is the landing's, in
    the shared tree."""
    if not inv.get("wt") or inv.get("verb") in TREE_BLIND_VERBS:
        return False
    return inv.get("verb") in ex.OPENING_VERBS or (inv.get("phase_from") or "") not in PHASES_CLOSED


def derive_tree_holds(own_calls, other_calls) -> dict:
    """`{tree: (from, until)}`: each tree the run's own calls claimed, held from its first claim there
    to the first claim there by any other run's call after its own last one, `until` None while none
    has come. A worktree outlives its run and is reused, so a tree the run once held is not the run's
    for ever; and a tree it claims only mid-window was someone else's before that claim."""
    own, other = {}, {}
    for calls, into in ((own_calls, own), (other_calls, other)):
        for i in calls:
            if i.get("t") is not None and check_tree_claim(i):
                into.setdefault(derive_path_key(i["wt"]), []).append(i["t"])
    holds = {}
    for tree, ts in own.items():
        after = [t for t in other.get(tree, ()) if t > max(ts)]
        holds[tree] = (min(ts), min(after) if after else None)
    return holds


def check_in_hold(holds, wt, t) -> bool:
    """Whether a line made in tree `wt` at `t` falls inside the run's hold on that tree."""
    hold = holds.get(derive_path_key(wt)) if wt else None
    return hold is not None and t is not None and hold[0] <= t and (hold[1] is None or t < hold[1])


def check_run_call(inv, own_sids) -> bool:
    """Whether a call of the run's journal segment is an ACT of the run rather than a read-only VISIT
    another session made (R2-M1 of the closing review, round 2).

    Any verb outside `READ_ONLY_VERBS` is an act. A read is the run's own when its START named one of
    `own_sids`, the sessions the run's acts named, or named no session at all. That last clause is
    load-bearing: on the shipped default `RUNLOG_SESSION_VARS` is blank, so the keepalive tick's
    `--audit` records no session, and a rule that dropped every read would put a stalled run's
    heartbeats outside its own window and leave `stalled` unable to fire.
    """
    if inv["verb"] not in READ_ONLY_VERBS:
        return True
    return not inv["sids"] or bool(set(inv["sids"]) & set(own_sids))


# ---------------------------------------------------------------------------------- the run-state file

def read_run_state(text, path="") -> tuple:
    """`(record, state)`: the facts, the parked rows with their line numbers, and the labelled repairs.

    Rows are park()'s grammar, `<ts> <kind> · item <item>[ · step <step>] · reason <reason>`, read with
    the item ending at the FIRST ` · reason `, as the driver's own readers take it. A row of a kind the
    driver does not declare is counted, never guessed at.
    """
    if text is None:
        return {"path": path, "facts": {}, "rows": [], "repairs": [], "unknown_kinds": {}}, "absent"
    facts, rows, repairs, unknown = {}, [], [], {}
    section = None
    for lineno, line in enumerate(text.split("\n"), 1):
        line = line.rstrip("\r")
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        m = ROW_RE.fullmatch(line)
        if m:
            kind = m.group(2)
            if kind not in PARK_KINDS:
                unknown[kind] = unknown.get(kind, 0) + 1
                continue
            rest = m.group(3)
            j = rest.find(" · reason ")
            item, reason = (rest, "") if j < 0 else (rest[:j], rest[j + len(" · reason "):])
            step = None
            k = item.find(" · step ")
            if k >= 0:
                item, step = item[:k], item[k + len(" · step "):]
            rows.append({"t": parse_iso(m.group(1)), "kind": kind, "item": item, "step": step,
                         "reason": reason, "line": lineno})
            continue
        if section == "Run facts" and line and not line[0].isspace():
            f = FACT_RE.fullmatch(line)
            if f:
                facts.setdefault(f.group(1), f.group(2).strip())
                if f.group(1).endswith("-source"):
                    repairs.append(f.group(1))
    return {"path": path, "facts": facts, "rows": rows, "repairs": repairs,
            "unknown_kinds": unknown}, "present"


def derive_phase(text) -> str:
    for line in (text or "").split("\n"):
        if line.startswith("phase: "):
            return line[len("phase: "):].strip()
    return ""


def derive_fact(text, key) -> str:
    head = f"{key}: "
    for line in (text or "").split("\n"):
        if line.startswith(head):
            return line[len(head):].strip()
    return ""


def derive_review_exit(reason) -> str | None:
    parts = [p.strip() for p in reason.split(" · ")]
    for token in REVIEW_EXITS:
        if token in parts:
            return token
    return None


def derive_review_verdict(reason) -> str | None:
    m = re.match(r"verdict (.*?)(?: · |$)", reason)
    return m.group(1) if m else None


# ---------------------------------------------------------------------------------- git

def read_git_range(root, revs, paths=()) -> list:
    """Commits as dicts, newest first: sha, parents, time, subject, `Decided:` trailers, body and files.

    ONE git call. The trailers are git's own parse (`%(trailers:key=Decided,valueonly)`), so a line
    reads as a trailer exactly when git reads it as one; the body is kept so a caller can count the
    `Decided:` lines git did NOT parse. Merges carry no file list, which is git's default.
    """
    fmt = "%x1e%H%x1f%P%x1f%ct%x1f%s%x1f%(trailers:key=Decided,valueonly,separator=%x1d)%x1f%B%x1f"
    args = ["log", "--no-renames", "--name-status", f"--format={fmt}", *revs]
    if paths:
        args += ["--", *paths]
    raw = run_git(root, args).decode("utf-8", "replace")
    out = []
    for chunk in raw.split("\x1e")[1:]:
        parts = chunk.split("\x1f")
        if len(parts) < 7 or SHA_RE.fullmatch(parts[0]) is None:
            continue
        files = []
        for line in parts[6].split("\n"):
            bits = line.strip().split("\t")
            if len(bits) >= 2 and bits[0]:
                files.append((bits[0][0], bits[-1]))
        decided = [v.strip() for v in parts[4].split("\x1d") if v.strip()]
        out.append({"sha": parts[0], "parents": parts[1].split(), "t": int(parts[2]),
                    "subject": parts[3], "decided": decided, "body": parts[5], "files": files})
    return out


# The remote ladder (TOOL-dLadderedRemote-2), INLINED byte-identically from the canonical copy
# named on its marker line and gated by the resolve-python self-test.
# >>> remote_ladder_py -- canonical copy: resolve_remote.py in the gov lib dir (byte-identical; gated)
def read_landing(root, rev):
    """-> (branch, refusal): the branch .governance/landing-branch names at <rev>, a commit or a ref. Both
    are empty where <rev> holds no file. A failed read is a refusal, never "no file", and no refusal prints
    the content. Bytes are read: text mode would accept a leading space or a lone CR.
    """
    import subprocess

    def read(*args):
        try:
            p = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
        except OSError:
            return None
        return p.stdout if p.returncode == 0 else None

    at = ".governance/landing-branch at " + rev
    unread = at + " cannot be read in this clone. Fetch that commit first."
    # --full-tree: without it the path is taken from <root>, and a subdirectory reads "no file".
    row = read("ls-tree", "--full-tree", rev, "--", ".governance/landing-branch")
    if row is None:
        return "", unread
    if not row:
        return "", ""
    data = b""
    if row.startswith(b"100"):
        data = read("cat-file", "blob", row.split()[2].decode("ascii"))
        if data is None:
            return "", unread
    try:
        name = data.rstrip(b"\r\n").decode("utf-8")
        # The comparison matters: check-ref-format expands @{-1} to another branch and exits 0.
        said = read("check-ref-format", "--branch", name) if name else None
    except ValueError:  # no UTF-8, or a NUL no argument can carry
        said = None
    if said is None or said.rstrip(b"\r\n") != name.encode("utf-8"):
        return "", (at + " does not hold one line naming one branch. A person corrects it on the remote, "
                    "then this clone fetches.")
    return name, ""


def resolve_remote(root):
    """-> (remote, branch, observed, refusal) for the repository at <root>. Fetches nothing.

    remote    GOV_REMOTE, else branch.<current>.remote unless it is ".", else the ONLY remote.
              Several remotes and none chosen, or a chosen name that is not a remote here, is a
              REFUSAL naming GOV_REMOTE. No remote at all is remote "" and NO refusal: the caller
              keeps its own no-remote fallback.
    observed  the branch refs/remotes/<remote>/HEAD names, or "", then the branch .governance/landing-branch
              names there: one hop, read at the tracking ref. A caller whose GOV_DEFAULT_BRANCH only
              CROSS-CHECKS the observation reads this one.
    branch    GOV_DEFAULT_BRANCH, else observed, else "".
    A refusal empties the other three, so no caller can pick a remote the ladder refused.
    """
    import os
    import subprocess

    def read(*args):
        try:
            p = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
        except OSError:
            return ""
        return p.stdout.strip() if p.returncode == 0 else ""

    names = read("remote").split()
    listed = " ".join(names) or "none"
    # FULL refs, never `--short`: a tag or branch sharing the name makes the short form ambiguous
    # (`heads/x`, `remotes/r/x`), and the prefix is stripped exactly instead.
    cur = read("symbolic-ref", "--quiet", "HEAD")
    cur = cur[len("refs/heads/"):] if cur.startswith("refs/heads/") else ""
    remote, how = os.environ.get("GOV_REMOTE") or "", "GOV_REMOTE"
    if not remote and cur:
        remote, how = read("config", "branch." + cur + ".remote"), "branch." + cur + ".remote"
        if remote == ".":
            remote = ""
    if not remote and len(names) == 1:
        remote = names[0]
    if not remote and len(names) > 1:
        where = "branch " + cur if cur else "a detached HEAD"
        return "", "", "", ("cannot choose a remote: GOV_REMOTE is unset, %s has no configured remote, "
                            "and this repository has %d remotes (%s). Name it: export GOV_REMOTE=<remote>."
                            % (where, len(names), listed))
    if remote and remote not in names:
        return "", "", "", ("%s names %s, which is no remote of this repository (%s). Name one that is: "
                            "export GOV_REMOTE=<remote>." % (how, remote, listed))
    observed = ""
    if remote:
        pre = "refs/remotes/" + remote + "/"
        head = read("symbolic-ref", "--quiet", pre + "HEAD")
        if head.startswith(pre) and len(head) > len(pre):
            observed = head[len(pre):]
            landing, why = read_landing(root, head)
            # A default branch this clone never fetched declares nothing here, and its readers say the ref is missing.
            if why and read("rev-parse", "--verify", "--quiet", head + "^{commit}"):
                return "", "", "", why
            if landing and not read("rev-parse", "--verify", "--quiet", pre + landing + "^{commit}"):
                return "", "", "", (".governance/landing-branch at %s names %s, and this clone holds no %s. Fetch it: "
                                    "git fetch %s +refs/heads/%s:%s."
                                    % (head, landing, pre + landing, remote, landing, pre + landing))
            observed = landing or observed
    return remote, os.environ.get("GOV_DEFAULT_BRANCH") or observed, observed, ""
# <<< remote_ladder_py


def read_refs(root) -> dict:
    """Every branch and remote-tracking ref with its sha, the checked-out branch, and the tracking ref of
    the branch the ladder observes on its remote. ONE ref listing through `run_git`; a detached
    HEAD costs one more. The inlined ladder spawns up to eight git processes of its own, which
    `GIT_CALLS` does NOT count, so the model's git-call figure understates this read by that many
    (TOOL-dLadderedRemote-5). The key keeps its name `origin_head`, which `resolve_default_ref` and the model's readers
    spell, though it now names whichever remote the ladder resolved (TOOL-dLadderedRemote-2). A
    ladder refusal or no remote leaves it None, so the reader falls back to a local main or master
    exactly as a clone without that symref always did; but a landing declaration the ladder refuses
    raises ValueError, since that fallback would name the branch builds do not land on
    (TOOL-aNamedLanding-1)."""
    # `for-each-ref` spells a hex byte `%1f`, not `log`'s `%x1f`; the log spelling passes through as
    # text and every line then fails to split, which reads as a clone with no refs at all.
    raw = run_git(root, ["for-each-ref", "--format=%(HEAD)%1f%(refname)%1f%(objectname)",
                         "refs/heads", "refs/remotes"]).decode("utf-8", "replace")
    remote, _branch, observed, refusal = resolve_remote(root)
    if refusal.startswith(".governance/landing-branch at "):
        raise ValueError(f"runlog: {refusal}")
    refs, head = {}, None
    for line in raw.split("\n"):
        bits = line.split("\x1f")
        if len(bits) != 3:
            continue
        mark, name, sha = bits
        refs[name] = sha
        if mark.strip() == "*":
            head = sha
    if raw.strip() and not refs:
        raise ValueError("runlog: for-each-ref printed lines this reader could not split, so every ref "
                         "would read as absent")
    if head is None:
        head = run_git(root, ["rev-parse", "--verify", "-q", "HEAD"]).decode().strip() or None
    return {"refs": refs, "head": head, "origin_head": f"refs/remotes/{remote}/{observed}" if observed else None}


def resolve_default_ref(refs, default_ref=None) -> tuple:
    """`(refname, branch name)` of the default branch: a given ref, else the remote's branch that
    `read_refs` resolved, else a local main, else a local master. `(None, None)` when none resolves."""
    table = refs["refs"]
    for cand in (default_ref, refs.get("origin_head"), "refs/heads/main", "refs/heads/master"):
        if cand and cand in table:
            name = re.sub(r"^refs/(heads|remotes/[^/]+)/", "", cand)
            return cand, name
    return None, None


def read_blobs(root, requests, decode=True) -> dict:
    """`{request: text or None}` for `<rev>:<path>` requests, or any object name, through ONE
    `cat-file --batch`. `decode=False` returns each blob's BYTES, for a caller grading bytes."""
    wanted = sorted(set(requests))
    if not wanted:
        return {}
    raw = run_git(root, ["cat-file", "--batch"], stdin=("\n".join(wanted) + "\n").encode("utf-8"))
    out, pos = {}, 0
    for req in wanted:
        nl = raw.find(b"\n", pos)
        if nl < 0:
            break
        header = raw[pos:nl].decode("utf-8", "replace").split()
        pos = nl + 1
        if len(header) == 3 and header[1] == "blob":
            size = int(header[2])
            body = raw[pos:pos + size]
            out[req] = body.decode("utf-8", "replace") if decode else body
            pos += size + 1
        elif len(header) == 3:
            pos += int(header[2]) + 1
            out[req] = None
        else:
            out[req] = None
    return out


# ---------------------------------------------------------------------------------- the journals

def read_journals(journal_root) -> dict:
    """Each producer file as a `Journal`, with its EPOCH: the time of its first good line."""
    out = {}
    for name in JOURNALS:
        if journal_root is None:
            j = rl.Journal(path="", state="absent")
        else:
            j = rl.read_journal(pathlib.Path(journal_root) / rl.PRODUCER_FILES[name])
        epoch = parse_float(j.lines[0].fields.get("t")) if j.lines else None
        out[name] = {"journal": j, "epoch": epoch}
    return out


def derive_invocation(inv) -> dict:
    s = inv.start.fields if inv.start else {}
    e = inv.end.fields if inv.end else {}
    t0 = parse_float(s.get("t"))
    t1 = parse_float(e.get("t"))
    checks = [c for c in (e.get("checks") or "").split(",") if c]
    sids = sorted({v for k, v in s.items() if k.startswith("sess.") and ex.SID_RE.fullmatch(v or "")})
    return {"t": t0 if t0 is not None else t1, "end": t1, "state": inv.state,
            "verb": s.get("verb") or e.get("verb") or "", "slug": s.get("slug") or e.get("slug") or "",
            "rc": e.get("rc"), "exit": e.get("exit"), "checks": checks,
            "phase_from": s.get("phase_from"), "phase_to": e.get("phase_to"),
            "unit": e.get("unit") or None, "oob": s.get("oob") == "1", "wt": s.get("wt"),
            "sids": sids,
            "lines": [ln.lineno for ln in (inv.start, inv.end) if ln is not None and ln.lineno]}


def check_record_creating(inv) -> bool:
    """A successful preflight, or an `--open-build` that ends in one, that CREATED a record: its START saw no
    phase or a terminal one (a fresh build, or a rotation), and its END says it chose exit 0. A re-preflight
    of a live record resumes it and starts nothing."""
    return (inv["verb"] in ex.OPENING_VERBS and inv["state"] == "ended" and inv["rc"] == "0"
            and inv["exit"] == "clean" and (inv["phase_from"] or "") in ("",) + PHASES_TERMINAL)


def derive_journal_join(invs, runs) -> tuple:
    """`(joined, unjoined)`: which record-creating START belongs to which run, by a NAMED key.

    A START belongs to the start commit its own call made — the first start commit of its slug at or
    after its END — and when several STARTs name one commit, the latest wins, since the earlier ones'
    commits never reached this clone. `joined` maps a run's k to its START; `unjoined` lists the STARTs
    that start no run.
    """
    creating = [inv for inv in invs if check_record_creating(inv)]
    claims: dict = {}
    unjoined = []
    for inv in creating:
        target = None
        for run in runs:
            if run["t"] >= int(inv["end"]):
                target = run["k"]
                break
        if target is None:
            unjoined.append(inv)
            continue
        prev = claims.get(target)
        if prev is not None:
            unjoined.append(prev)
        claims[target] = inv
    return claims, sorted(unjoined, key=lambda i: i["t"])


# ---------------------------------------------------------------------------------- sessions

def check_extract_covers(data, window) -> bool:
    """Whether a store extract covers the run's window (TOOL-dLoggedFlight-16 S2): its `extracted_at`
    is an integer epoch second at or after `window["end"]`. An extract without the field, or with any
    other value in it, a string, a float or a bool, never covers, so every extract written before the
    field existed reads short until it is extracted again."""
    at = data.get("extracted_at") if isinstance(data, dict) else None
    return isinstance(at, int) and not isinstance(at, bool) and at >= window["end"]


def resolve_run_sessions(sids, slug, window, store=None, projects=None) -> tuple:
    """`(extracts, state, note)`: each session's structural extract. A session's LIVE transcript is its
    source wherever `resolve_session_tree` finds one on this machine, extracted in memory; a store
    extract stands in only where none is local (TOOL-dLoggedFlight-14 S1). The store extract is a cache
    of the transcript, and read first it hides every owner turn and call made after it was cut, from the
    counts and from the idle guard alike. With no session named by the journal, the store's extracts
    attributed to the slug name the sessions, heuristically, and each takes the same order.

    A DISCOVERED session is read only when it reaches the window, decided before anything is extracted
    (S4). With its transcript local it is dropped unread when every file of its tree was last modified
    before the window's start, and once extracted it is kept only when an event lies inside the window;
    a tree with a file that cannot be stat'ed is extracted, the safe direction. With no transcript local
    its store extract is kept only when it holds an event inside the window. The sessions kept are the
    sessions read, for the freshness test below and for every count the model derives. A session the
    journal NAMES is never dropped, since the journal says it is the run's.

    Every session read from a STORE extract, named or discovered, is held to `window` through
    `check_extract_covers`; one extracted in memory here covers by construction, since it was extracted
    during this read. One short session makes the state `stale`, which outranks `partial`: a stale
    extract is indistinguishable from a complete one unless it says so, and a missing session is
    already named by the note. The note counts the short sessions and names none of them."""
    extracts, notes, short = {}, [], set()
    store_dir = pathlib.Path(store) if store else None

    def resolve_local_tree(sid):
        """`sid`'s session tree where its main transcript is on this machine and opens for reading, else
        None, so an unreadable transcript falls back to the store the way a missing one does."""
        if projects is None:
            return None
        try:
            tree = ex.resolve_session_tree(sid, projects)
        except ValueError:
            return None
        if tree.main is None:
            return None
        try:
            with open(tree.main, "rb"):
                pass
        except OSError:
            return None
        return tree

    def read_store_extract(path):
        try:
            data = json.loads(path.read_bytes())
        except (OSError, ValueError):
            return None
        return data if isinstance(data, dict) else None

    def measure_tree_touched(tree):
        """The latest modification time among the tree's files, or None when one cannot be stat'ed."""
        latest = None
        for path in (tree.main, *tree.agents, *tree.workflow_agents, *tree.workflows):
            try:
                mtime = path.stat().st_mtime
            except OSError:
                return None
            latest = mtime if latest is None else max(latest, mtime)
        return latest

    def check_reaches_window(data):
        events = data.get("events")
        return isinstance(events, list) and any(isinstance(ev, dict) and check_in_window(ev.get("t"), window)
                                                for ev in events)

    discovered = False
    if store_dir is not None and not sids:
        sess_dir = store_dir / ex.SESSIONS_DIR
        for p in sorted(sess_dir.glob("*.json")) if sess_dir.is_dir() else []:
            data = read_store_extract(p)
            if (data is None or slug not in (data.get("slugs") or [])
                    or not ex.SID_RE.fullmatch(str(data.get("sid", "")))):
                continue
            sid, stored = data["sid"], True
            tree = resolve_local_tree(sid)
            if tree is not None:
                touched = measure_tree_touched(tree)
                if touched is not None and touched < window["start"]:
                    continue
                data, stored = ex.extract_session(tree, "heuristic", [slug]), False
            if not check_reaches_window(data):
                continue
            extracts[sid] = data
            discovered = True
            if stored and not check_extract_covers(data, window):
                short.add(sid)
    for sid in sids:
        data, stored = None, False
        tree = resolve_local_tree(sid)
        if tree is not None:
            data = ex.extract_session(tree, "driver", [slug])
        elif store_dir is not None:
            p = store_dir / ex.SESSIONS_DIR / f"{sid}.json"
            if p.is_file():
                data = read_store_extract(p)
                stored = data is not None
        if data is not None:
            extracts[sid] = data
            if stored and not check_extract_covers(data, window):
                short.add(sid)
    named = len(sids)
    found = sum(1 for s in sids if s in extracts)
    if discovered:
        state = "present"
        notes.append("sessions discovered by slug in the store, heuristically")
    elif named and found == named:
        state = "present"
    elif found:
        state = "partial"
        notes.append(f"{named - found} of {named} sessions have no local transcript")
    else:
        state = "not-local"
        notes.append("the run's journal names no session" if not named
                     else "no named session has a transcript or an extract on this machine")
    if short:
        state = "stale"
        notes.append(f"{len(short)} of {len(extracts)} sessions read have a store extract made before the "
                     "window's end")
    return extracts, state, "; ".join(notes)


# ---------------------------------------------------------------------------------- the blocks

def measure_coverage(journals, own_driver_lines, window, lines, activity, transcripts, record_state="present",
                     build_state="present") -> dict:
    """Each source's state from `COVERAGE_STATES`, with each journal's epoch.

    A journal is `absent` when its file is, or when the window closes at or before its epoch; `partial`
    when the window holds the epoch; and, when the window opens at or after it, `present` if it holds
    lines for the run or nothing the run's own rows prove required one, else `dead`. `activity` names,
    per journal, the run's own proof that its producer should have written.

    Both of those last two say a writer was live for the run on THIS node, and only the run's own
    driver lines place it here: journals never leave their clone, and no other producer's line names
    a run. `own_driver_lines` counts them over the run's whole journal segment, from its start to the
    next run's, inside its window or after it, and counts only its ACTS — a read-only visit is not
    one of the run's own lines, whoever made it, or one `--status` on the viewing node would place
    another node's run here (R2-L1). With none, a journal the window opens after, holding
    none of the run's lines, reads `not-local`: a run made on another node had read `dead` there (L2
    of the closing review, round 1). The count is the run's own and not any line naming its build,
    since an earlier run of the build made here would otherwise place a later one made elsewhere. A
    writer broken for the whole of a run made here reads the same, since nothing tells the two apart.
    """
    start, end = window["start"], window["end"]
    out = {"run-state": {"state": record_state}, "git": {"state": "present"},
           "build-folder": {"state": build_state}}
    for name in JOURNALS:
        info = journals[name]
        j, epoch = info["journal"], info["epoch"]
        n = lines.get(name, 0)
        row = {"epoch": epoch, "lines": n, "bad": j.bad}
        if j.state in ("absent", "empty", "unreadable") or epoch is None:
            row["state"] = "absent"
            if j.state == "unreadable":
                row["note"] = j.note
        elif end <= epoch:
            row["state"] = "absent"
        elif start < epoch:
            row["state"] = "partial"
        elif n:
            row["state"] = "present"
        elif not own_driver_lines:
            row["state"] = "not-local"
            row["note"] = ("the driver journal here holds none of the run's own lines, so nothing places the "
                           "run on this node")
        elif activity.get(name):
            row["state"] = "dead"
            row["proof"] = activity[name]
        else:
            row["state"] = "present"
        out[name] = row
    out["transcripts"] = dict(transcripts)
    return out


def build_owner_positions(turns, start, close) -> dict:
    """Each owner turn classed by the run's boundaries: `launch` for a session's first turn when it
    precedes the start, `pre-run` for any other turn before it, `in-window` from the start to the close,
    and `post-close` from the close on. `turns` is `[(t, session)]`; `start` is the preflight START or,
    for a run with none, its start commit; `close` is the `--close` END, else the terminal END, else
    the window end."""
    first: dict = {}
    for t, sid in sorted(turns, key=lambda x: x[0]):
        first.setdefault(sid, t)
    counts = {p: 0 for p in OWNER_POSITIONS}
    classed = []
    for t, sid in sorted(turns, key=lambda x: x[0]):
        if t < start:
            pos = "launch" if first.get(sid) == t else "pre-run"
        elif t < close:
            pos = "in-window"
        else:
            pos = "post-close"
        counts[pos] += 1
        classed.append({"t": t, "position": pos})
    return {"counts": counts, "turns": classed}


def derive_idle_gaps(spans, owner_ts, start, end) -> tuple:
    """`(gaps, near_owner)`: the idle stretches of the half-open window `[start, end)` (spec S6).

    `spans` are `(t, t_end)` pairs, one per event of every source the run holds EXCEPT an owner turn,
    with `t_end` None for a point. A tool call is its whole span, so a long bar, or a stretch of
    workflow calls, covers what it ran through. Each span is clipped to the window and the covered
    stretches merged; a hole of `IDLE_GAP_S` or more BETWEEN two of them is a gap, and a hole reaching
    a window edge is not. A gap with an owner turn inside it, or within `IDLE_OWNER_GUARD_S` of either
    end, is not returned but counted in `near_owner`: its endpoints would place that turn, and the
    committed record keeps owner turns to counts with no clock time.
    """
    covered = []
    for t, t_end in spans:
        if not isinstance(t, (int, float)) or isinstance(t, bool):
            continue
        b = t_end if isinstance(t_end, (int, float)) and not isinstance(t_end, bool) and t_end > t else t
        if b < start or t >= end:
            continue
        covered.append((max(t, start), min(b, end)))
    owners = [o for o in owner_ts if isinstance(o, (int, float)) and not isinstance(o, bool)]
    gaps, near_owner, reach = [], 0, None
    for a, b in sorted(covered):
        if reach is not None and a - reach >= IDLE_GAP_S:
            if any(reach - IDLE_OWNER_GUARD_S <= o <= a + IDLE_OWNER_GUARD_S for o in owners):
                near_owner += 1
            else:
                gaps.append((reach, a))
        reach = b if reach is None else max(reach, b)
    return gaps, near_owner


def build_run_usage(extracts, window) -> dict:
    """Token totals inside the window, split three ways, through the extractor's own `build_usage`."""
    events = [ev for data in extracts.values() for ev in data.get("events", [])
              if ev.get("kind") == "usage" and check_in_window(ev.get("t"), window)]
    return ex.build_usage(events)


def derive_attribution(invs, extracts, window, run=None) -> dict:
    """Which unit and phase each tool call inside the window ran under, within ONE session (spec S8).

    `invs` are every invocation the driver journal holds, of any build, and `run` this run's ACTS
    inside its window, all of `invs` when None. An END from a session that only READ the record is not
    among them (R2-M1), so a visiting session's `--status` attributes nothing to the run it looked at.
    A call takes the unit of the most recent unit-bearing END of its own session and
    the phase of the most recent END's `phase_to`; a START with no END contributes its `phase_from`
    and no unit, and a verb carrying no unit leaves the unit where it was. The ENDs are every run's,
    so a later END supersedes whoever made it: a call whose most recent END or START is another run's
    is that run's work and unattributed, and a unit another run's END set is never this run's (M1 of
    the closing review, round 1). A call before its session's first END is unattributed. Only calls
    inside the window count, so `calls` is the model's `tools`. Returns counts by unit and phase and
    the attributed share of calls and wall time.
    """
    mine = {id(i) for i in (invs if run is None else run)}
    points: dict = {}
    for inv in invs:
        own = id(inv) in mine
        for sid in inv["sids"]:
            if inv["state"] == "ended" and inv["end"] is not None:
                unit = inv["unit"] if inv["verb"] in UNIT_VERBS and inv["unit"] else None
                points.setdefault(sid, []).append((inv["end"], "end", inv["phase_to"] or "", unit, own))
            elif inv["state"] == "killed-or-running" and inv["t"] is not None:
                points.setdefault(sid, []).append((inv["t"], "start", inv["phase_from"] or "", None, own))
    for sid in points:
        points[sid].sort(key=lambda p: p[0])
    by_unit, by_phase = Counter(), Counter()
    calls = attributed = unit_calls = 0
    wall = attributed_wall = 0.0
    for sid, data in extracts.items():
        pts = points.get(sid, [])
        for ev in data.get("events", []):
            if ev.get("kind") != "tool" or not check_in_window(ev.get("t"), window):
                continue
            t = ev["t"]
            dur = ev.get("dur") or 0.0
            calls += 1
            wall += dur
            seen_end = False
            last = unit_pt = None
            for pt in pts:
                if pt[0] > t:
                    break
                if pt[1] == "end":
                    seen_end = True
                last = pt
                if pt[3]:
                    unit_pt = pt
            if not seen_end or not last[4]:
                continue
            phase = last[2]
            unit = unit_pt[3] if unit_pt is not None and unit_pt[4] else None
            attributed += 1
            attributed_wall += dur
            by_phase[phase or ""] += 1
            if unit:
                unit_calls += 1
                by_unit[unit] += 1
    return {"calls": calls, "attributed": attributed, "unit_calls": unit_calls,
            "unattributed": calls - attributed, "by_unit": dict(sorted(by_unit.items())),
            "by_phase": dict(sorted(by_phase.items())), "wall_s": round(wall, 3),
            "attributed_wall_s": round(attributed_wall, 3),
            "share_calls": round(attributed / calls, 4) if calls else None,
            "share_wall": round(attributed_wall / wall, 4) if wall else None}


def scan_owner_spellings(text) -> dict:
    """Hits per owner spelling and the `(owner<letter>` near-misses, over a decision log's text. The
    report-only arm prints this over the tracked log; `scan_decisions` classifies rows with it."""
    counts = {name: len(rx.findall(text)) for name, rx in OWNER_SPELLINGS}
    counts["near-miss"] = len(OWNER_NEAR_MISS.findall(text))
    return counts


def check_owner_row(row) -> bool:
    return any(rx.search(row) for _, rx in OWNER_SPELLINGS)


def scan_decisions(ctx) -> dict:
    """The decision ledger (spec S4): every entry names its source and a file and line or a sha.

    `ctx` carries the run's `record` (from `read_run_state`), its `own_commits`, the spec `marks`
    already split into before and inside, the decision-log `rows` its commits added, the `reviews`
    and the unmet acceptance `ledgers`. Parked rows enter only when their kind is owed, or when they
    are a `rescope` whose act is; every other row is counted as excluded, by kind.
    """
    entries, excluded = [], Counter()
    record = ctx.get("record") or {"rows": [], "path": ""}
    for row in record["rows"]:
        kind = row["kind"]
        ref = f"{record['path']}:{row['line']}"
        if kind in PARK_KINDS_OWED:
            entries.append({"source": kind, "ref": ref, "t": row["t"], "item": row["item"]})
            continue
        if kind == "rescope":
            act = (row["item"].split() or [""])[0]
            if act in PARK_ACTS_OWED:
                entries.append({"source": f"rescope-{act}", "ref": ref, "t": row["t"],
                                "item": row["item"]})
                continue
            excluded[f"rescope {act or '(none)'}"] += 1
            continue
        excluded[kind] += 1
    for rv in ctx.get("reviews", []):
        entries.append({"source": "review", "ref": f"{rv['path']}:{rv['line']}" if rv["line"]
                        else rv["path"], "verdict": rv["verdict"]})
    near_miss = 0
    for c in ctx.get("own_commits", []):
        for value in c.get("decided", []):
            entries.append({"source": "trailer", "ref": c["sha"], "t": c["t"], "value": value})
        body_lines = sum(1 for ln in c.get("body", "").split("\n") if ln.startswith("Decided:"))
        near_miss += max(0, body_lines - len(c.get("decided", [])))
    for mark in ctx.get("marks", []):
        entries.append({"source": "spec-mark", "ref": mark["ref"], "resolver": mark["resolver"],
                        "when": mark["when"]})
    for row in ctx.get("decision_rows", []):
        entries.append({"source": "decision-log", "ref": row["sha"], "owner": row["owner"],
                        "id": row["id"]})
    for ln in ctx.get("ledgers", []):
        entries.append({"source": "ledger", "ref": ln["ref"], "ac": ln["ac"]})
    counts = {s: 0 for s in LEDGER_SOURCES}
    for e in entries:
        counts[e["source"]] += 1
    marks = Counter(f"{m['resolver']}-{m['when']}" for m in ctx.get("marks", []))
    return {"entries": entries, "counts": counts, "near_miss": near_miss,
            "excluded": dict(sorted(excluded.items())), "marks": dict(sorted(marks.items())),
            "owner_rows": sum(1 for r in ctx.get("decision_rows", []) if r["owner"])}


def check_conformance(model) -> list:
    """The conformance block (spec S5): each item MET, UNMET or UNJUDGEABLE, each naming its evidence."""
    out = []
    phase = model.get("phase") or ""
    closed = phase in PHASES_CLOSED
    # brief-before-build, per unit the run built.
    built = [u for u in model.get("units", []) if u.get("build_commit")]
    for u in built:
        bt = u["build_t"]
        briefs = [t for t in u.get("briefs", []) if t is not None and t < bt]
        dispatches = [t for t in u.get("dispatches", []) if t is not None and t < bt]
        state = "MET" if briefs and dispatches else "UNMET"
        ev = (f"build commit {u['build_commit'][:8]} at {derive_iso(bt)}; brief rows "
              f"{[derive_iso(t) for t in u.get('briefs', [])] or 'none'}; dispatch rows "
              f"{[derive_iso(t) for t in u.get('dispatches', [])] or 'none'}")
        out.append({"item": "brief-before-build", "unit": u["id"], "state": state, "evidence": ev})
    if not built:
        out.append({"item": "brief-before-build", "unit": None, "state": "UNJUDGEABLE",
                    "evidence": "no unit has a build commit in this run"})
    # phases-walked. A terminal run's closing write lies at or past its window's end, so it is not a
    # timeline event (spec S2); its phase counts here at that end instead.
    end = (model.get("window") or {}).get("end")
    closing = [(end, phase)] if model.get("terminal") and phase and end is not None else []
    seq = sorted([(e["t"], e["phase"]) for e in model.get("timeline", []) if e["kind"] == "phase"]
                 + [(e["end"], e["phase_to"]) for e in model.get("timeline", [])
                    if e["kind"] == "verb" and e.get("phase_to") and e.get("end") is not None] + closing)
    phases = [p for _, p in seq]
    if "ABORTED" in phases or phase == "ABORTED":
        out.append({"item": "phases-walked", "state": "MET", "evidence": "the run aborted"})
    else:
        idx = next((i for i, p in enumerate(phases) if p in ("LANDING", "LANDED")), None)
        if idx is None:
            out.append({"item": "phases-walked", "state": "UNJUDGEABLE",
                        "evidence": f"the run has not reached LANDING; phases seen {sorted(set(phases))}"})
        elif "BUILDING" in phases[:idx]:
            out.append({"item": "phases-walked", "state": "MET",
                        "evidence": f"BUILDING before {phases[idx]} at {derive_iso(seq[idx][0])}"})
        else:
            out.append({"item": "phases-walked", "state": "UNMET",
                        "evidence": f"{phases[idx]} at {derive_iso(seq[idx][0])} with no BUILDING "
                                    "before it"})
    # green-at-close
    close = model.get("close") or {}
    gates = [e for e in model.get("timeline", []) if e["kind"] == "gate"]
    if close.get("t") is None:
        out.append({"item": "green-at-close", "state": "UNJUDGEABLE",
                    "evidence": "no successful --close END in the run's journal"})
    elif not gates:
        out.append({"item": "green-at-close", "state": "UNJUDGEABLE",
                    "evidence": f"no gate line in the window; --close ended {derive_iso(close['t'])}"})
    else:
        hit = [g for g in gates if g.get("verdict") == "GREEN" and g.get("head") == close.get("head")
               and g["t"] < close["t"]]
        if hit:
            out.append({"item": "green-at-close", "state": "MET",
                        "evidence": f"GREEN at {(close.get('head') or '')[:8]} at {derive_iso(hit[-1]['t'])}, "
                                    f"before --close ended {derive_iso(close['t'])}"})
        else:
            out.append({"item": "green-at-close", "state": "UNMET",
                        "evidence": f"{len(gates)} gate line(s) in the window, none GREEN at "
                                    f"{(close.get('head') or 'an unknown head')[:8]} before --close "
                                    f"ended {derive_iso(close['t'])}"})
    # keepalive-reaped
    value = (model.get("facts") or {}).get("keepalive-reaped", "")
    if re.match(r"(yes|true)\b", value):
        out.append({"item": "keepalive-reaped", "state": "MET", "evidence": f"keepalive-reaped: {value}"})
    elif closed:
        out.append({"item": "keepalive-reaped", "state": "UNMET",
                    "evidence": f"phase {phase} and the fact reads {value or 'absent'}"})
    else:
        out.append({"item": "keepalive-reaped", "state": "UNJUDGEABLE",
                    "evidence": f"phase {phase or 'none'}: the run has not reached LANDING"})
    # review-exited
    last: dict = {}
    for row in (model.get("record_rows") or []):
        if row["kind"] == "review":
            last[row["item"]] = row
    if not last:
        out.append({"item": "review-exited", "state": "UNJUDGEABLE", "evidence": "no review rows"})
    else:
        open_ = sorted(s for s, row in last.items() if derive_review_exit(row["reason"]) is None)
        if not open_:
            out.append({"item": "review-exited", "state": "MET",
                        "evidence": f"{len(last)} subject(s), each last row carrying an exit"})
        elif closed:
            out.append({"item": "review-exited", "state": "UNMET",
                        "evidence": f"{len(open_)} of {len(last)} subject(s) with no exit on their "
                                    f"last row, at lines {[last[s]['line'] for s in open_]}"})
        else:
            out.append({"item": "review-exited", "state": "UNJUDGEABLE",
                        "evidence": f"{len(open_)} subject(s) still open and the run has not reached "
                                    "LANDING"})
    return out


def derive_merged_subclass(model) -> tuple:
    """The sub-class of a `nonterminal-merged` run and the evidence for it. A refused `--landed` in the
    window comes first, because the table of tracked bytes cannot see refusals; otherwise the record's
    own last parked row, by the drift signal's table."""
    for e in model.get("timeline", []):
        if (e["kind"] == "verb" and e["verb"] == "--landed" and e.get("rc") not in (None, "0")
                and e.get("exit") == "clean" and check_in_window(e["t"], model["window"])):
            return "refused-landing", f"--landed refused at {derive_iso(e['t'])} on checks {e['checks']}"
    rows = model.get("record_rows") or []
    if not rows:
        return "no-rows", "no parked row at all"
    last = rows[-1]
    act = (last["item"].split() or [""])[0]
    if last["kind"] == "rescope" and act in PARK_ACTS_OWED:
        return "retired-unit", f"last row is a rescope {act} at line {last['line']}"
    if last["kind"] in PARK_KINDS_OWED:
        return "surfaced-park", f"last row is a {last['kind']} at line {last['line']}"
    return "other", f"last row is a {last['kind']} at line {last['line']}"


def scan_anomalies(model) -> list:
    """The anomaly set (spec S6): each kind of `ANOMALY_KINDS` with its trigger's evidence, and `t`, the
    time of the event that triggered it: the last own commit for `nonterminal-merged`, and None for
    `no-progress` and `multi-run-session`, which are decided over the run as a whole."""
    out = []
    w = model["window"]
    tl = model.get("timeline", [])
    terminal = model.get("terminal")
    own = model.get("own_commits") or []
    if not terminal and own and model.get("merged"):
        sub, why = derive_merged_subclass(model)
        out.append({"kind": "nonterminal-merged", "subclass": sub, "t": float(own[-1]["t"]),
                    "evidence": f"phase {model['phase']}; last own commit {model['last_own'][:8]} is on "
                                f"the default branch; {why}"})
    if not terminal and not own:
        out.append({"kind": "no-progress", "t": None,
                    "evidence": f"no own commit after start {model['start_commit'][:8]}; window ends "
                                f"{derive_iso(w['end'])}"})
    verbs = [e for e in tl if e["kind"] == "verb"]
    for e in verbs:
        if e.get("oob"):
            out.append({"kind": "out-of-band-edit", "t": e["t"],
                        "evidence": f"{e['verb']} START at {derive_iso(e['t'])} carried oob=1"})
    loops, first = Counter(), {}
    for e in verbs:
        if e.get("rc") not in (None, "0") and e.get("exit") == "clean":
            for c in e["checks"]:
                loops[(e["verb"], c)] += 1
                first.setdefault((e["verb"], c), e["t"])
    for (verb, check), n in sorted(loops.items()):
        if n >= REFUSAL_LOOP_MIN:
            out.append({"kind": "refusal-loop", "t": first[(verb, check)],
                        "evidence": f"{verb} refused {n} times on check {check}"})
    for e in verbs:
        if e["state"] == "killed-or-running":
            out.append({"kind": "killed-verb", "t": e["t"],
                        "evidence": f"{e['verb']} START at {derive_iso(e['t'])} has no END"})
        elif e.get("exit") == "unclean":
            out.append({"kind": "killed-verb", "t": e["end"],
                        "evidence": f"{e['verb']} END at {derive_iso(e['end'])} reads exit=unclean"})
    default_name = model.get("coverage", {}).get("default_branch")
    for e in tl:
        if e["kind"] == "push" and e.get("lander") == "0" and default_name and any(
                (r.split() + ["", "", ""])[2] == f"refs/heads/{default_name}" for r in e.get("refs", [])):
            out.append({"kind": "push-outside-lander", "t": e["t"],
                        "evidence": f"a push at {derive_iso(e['t'])} to refs/heads/{default_name} with "
                                    "lander=0"})
    gates = [e for e in tl if e["kind"] == "gate"]
    for call in model.get("tools", []):
        if call.get("cls") == "bar" and call.get("bg") and call.get("rc") == 0 and call.get("end"):
            red = [g for g in gates if g.get("verdict") == "RED" and call["t"] <= g["t"] <= call["end"]]
            if red:
                out.append({"kind": "red-behind-zero", "t": call["t"],
                            "evidence": f"a background bar at {derive_iso(call['t'])} notified rc 0 "
                                        f"and its gate line at {derive_iso(red[0]['t'])} reads RED"})
        if "destructive" in (call.get("flags") or []):
            out.append({"kind": "destructive-git", "t": call["t"],
                        "evidence": f"a {call.get('cls')} call at {derive_iso(call['t'])} flagged "
                                    "destructive"})
    for row in model.get("record_rows") or []:
        if (row["kind"] == "review" and derive_review_verdict(row["reason"]) == "BLOCKED"
                and derive_review_exit(row["reason"]) == "CONVERGED"):
            out.append({"kind": "converged-on-blocked", "t": row["t"],
                        "evidence": f"review of {row['item']} at line {row['line']}: BLOCKED and "
                                    "CONVERGED"})
    for e in tl:
        if e["kind"] == "idle":
            out.append({"kind": "idle-gap", "t": e["t"], "evidence": f"{int(e['dur'])} s with no event of "
                                                        f"any source from {derive_iso(e['t'])}"})
    for other in model.get("shared_sessions", []):
        out.append({"kind": "multi-run-session", "t": None,
                    "evidence": f"a session of this run also started {other['starts']} verb(s) of "
                                f"{other['slug']}"})
    heads = sorted([c["t"] for c in own] + [c["t"] for c in model.get("record_commits", [])])
    for streak in scan_heartbeat_streaks(verbs, heads):
        if len(streak) >= STALL_HEARTBEATS:
            out.append({"kind": "stalled", "t": streak[0]["t"],
                        "evidence": f"{len(streak)} heartbeat calls in a row from "
                                    f"{derive_iso(streak[0]['t'])} to {derive_iso(streak[-1]['end'])} "
                                    f"with phase {streak[0]['phase_to']} and no commit; the rule is "
                                    f"{STALL_HEARTBEATS} heartbeats, one hour at the declared "
                                    f"{HEARTBEAT_CADENCE_S} s cadence"})
    return out


def check_anomaly_sources() -> list:
    """Every refusal `ANOMALY_SOURCES` earns, one line each, empty for a clean declaration.

    Graded in BOTH directions: a kind of `ANOMALY_KINDS` with no entry, an entry naming no kind, an
    empty source set, and a source that is neither one of `SOURCE_NAMES` nor `idle`. So a kind added
    to the closed list reds until its sources are declared, and an entry a retired kind left behind
    reds too — the shape `check_count_sources` uses for the record's count slots, one level up.

    WHAT THIS DOES NOT CHECK: that a declared source is the one the kind is really decided from.
    Nothing here reads `scan_anomalies`, so a kind declared `driver` whose trigger reads the
    transcripts passes this and is caught, if at all, by an arm that renders a model with one source
    read and the rest not.
    """
    legal = frozenset(SOURCE_NAMES) | {"idle"}
    out = [f"anomaly_sources: the kind {kind!r} declares no source"
           for kind in ANOMALY_KINDS if kind not in ANOMALY_SOURCES]
    for kind, sources in sorted(ANOMALY_SOURCES.items()):
        if kind not in ANOMALY_KINDS:
            out.append(f"anomaly_sources: {kind!r} is no member of ANOMALY_KINDS")
        if not sources:
            out.append(f"anomaly_sources: {kind!r} declares an empty source set")
        out += [f"anomaly_sources: {kind!r} names the source {src!r}, which is neither one of the "
                "model's sources nor `idle`" for src in sources if src not in legal]
    return out


def scan_heartbeat_streaks(verbs, heads) -> list:
    """Maximal runs of consecutive ended heartbeat calls (`HEARTBEAT_VERBS`) sharing one `phase_to` with no commit of the
    run between their first START and their last END. Any other verb breaks a run."""
    streaks, cur = [], []
    for e in verbs:
        beat = e["verb"] in HEARTBEAT_VERBS and e["state"] == "ended" and e.get("end") is not None
        if not beat:
            streaks.append(cur)
            cur = []
            continue
        if cur and (e["phase_to"] != cur[0]["phase_to"]
                    or any(cur[0]["t"] <= h <= e["end"] for h in heads)):
            streaks.append(cur)
            cur = []
        cur.append(e)
    streaks.append(cur)
    return [s for s in streaks if s]


# ---------------------------------------------------------------------------------- the join

def scan_spec_marks(section_text) -> list:
    squeezed = " ".join((section_text or "").split())
    return [(m.group(1), m.group(2), bool(m.group(3))) for m in MARK_RE.finditer(squeezed)]


#: The Open questions heading of either spec heading form, its title and tag this kit's own spelling of the
#: memory-tree kit's section table: the ordinal differs by tier, so its value is never read
#: (TOOL-dIndexedDesign-9 S6). That kit's marker-contract case table holds the two to one rule.
OPEN_QUESTIONS_HEAD = re.compile(r"## (?:[0-9]+[.]|\[section[.]open-questions\]) Open questions[ \t]*\r?$")


def extract_open_questions(text) -> str:
    """The body of a spec's Open questions section, which is where the fork marks live: the first heading of
    that name binds, and a heading inside a fence is none."""
    out, inside, fence = [], False, ""
    for line in (text or "").split("\n"):
        mark = line.lstrip()[:3]
        if fence:
            fence = "" if mark == fence else fence
        elif mark in ("```", "~~~"):
            fence = mark
        elif line.startswith("## "):
            if inside:
                break
            inside = bool(OPEN_QUESTIONS_HEAD.match(line))
            continue
        if inside:
            out.append(line)
    return "\n".join(out)


def build_unit_id_re(slug) -> re.Pattern:
    """A unit id of ONE build, as a word: `<FAMILY>-<slug>-<n>`. It finds a range's first id alone, so
    a commit subject is read through `scan_unit_ids` and never through this directly."""
    return re.compile(r"\b[A-Z]+-" + re.escape(slug) + r"-[0-9]+\b")


def scan_unit_ids(id_re, text) -> list:
    """Every unit id of the build that `text` names, in order: each id `id_re` finds, and for a
    contiguous range spelled `<id>..<m>` each id after it up to `<m>`, as the memory-tree index
    generator expands a Serves range. The ONE reader of a commit subject's ids, so no use of it credits
    a whole-set commit to its first unit alone (L5 of the closing review, round 1). A range ending
    below its start, or naming more than `UNIT_RANGE_MAX` ids, names its first id alone. A list that
    continues an id with bare numbers, `-1..4, 6`, reads its first range alone, as that grammar does."""
    text = text or ""
    out = []
    for m in id_re.finditer(text):
        out.append(m.group(0))
        tail = UNIT_RANGE_TAIL_RE.match(text, m.end())
        if tail:
            stem, _, lo = m.group(0).rpartition("-")
            hi = int(tail.group(1))
            if int(lo) < hi <= int(lo) + UNIT_RANGE_MAX - 1:
                out += [f"{stem}-{n}" for n in range(int(lo) + 1, hi + 1)]
    return out


def derive_spec_unit(text, id_re) -> dict | None:
    """The unit a spec's text defines: the first of the build's ids on its `# ` title line, with the
    status and order its status header carries. None when the text defines no unit. `read_units` reads
    the working tree through this and the schema leg (TOOL-dLoggedFlight-10) reads staged bytes through
    it, so the two cannot disagree about which unit a spec defines."""
    first = (text or "").split("\n", 1)[0]
    m = id_re.search(first)
    if not first.startswith("# ") or not m:
        return None
    status = order = None
    for line in text.split("\n")[:12]:
        if line.startswith("**Status:**"):
            status = line[len("**Status:**"):].split("·")[0].strip()
            om = re.search(r"·\s*order\s+([0-9]+)", line)
            order = int(om.group(1)) if om else None
    return {"id": m.group(0), "status": status, "order": order}


def read_units(root, build, id_re) -> list:
    """The build's units from its specs' status headers: id, status, order and path. A build with no
    specs has an empty unit table."""
    units = []
    spec_dir = root / build / "spec"
    for p in sorted(spec_dir.glob("*.md")) if spec_dir.is_dir() else []:
        try:
            text = p.read_bytes().decode("utf-8", "replace")
        except OSError:
            continue
        unit = derive_spec_unit(text, id_re)
        if unit is not None:
            units.append(dict(unit, spec=p.relative_to(root).as_posix()))
    return units


def read_ledger_lines(root, paths) -> list:
    """Acceptance lines not met, from the ledger files the run's commits touched."""
    out = []
    for rel in sorted(set(paths)):
        p = root / rel
        try:
            lines = p.read_bytes().decode("utf-8", "replace").split("\n")
        except OSError:
            continue
        i = 0
        while i < len(lines):
            m = AC_LINE_RE.match(lines[i])
            if not m:
                i += 1
                continue
            text, j = lines[i], i + 1
            while j < len(lines) and lines[j].startswith("  ") and not AC_LINE_RE.match(lines[j]):
                text += " " + lines[j].strip()
                j += 1
            if LEDGER_UNMET_RE.search(text):
                out.append({"ref": f"{rel}:{i + 1}", "ac": m.group(1)})
            i = j
    return out


def read_review_records(root, paths) -> list:
    out = []
    for rel in sorted(set(paths)):
        try:
            lines = (root / rel).read_bytes().decode("utf-8", "replace").split("\n")
        except OSError:
            continue
        verdict, line = None, None
        for n, text in enumerate(lines, 1):
            m = VERDICT_RE.match(text.rstrip("\r"))
            if m:
                verdict, line = m.group(1).strip(), n
                break
        out.append({"path": rel, "line": line, "verdict": verdict})
    return out


def build_run_model(root, slug, run=None, journal_root=None, store=None, projects=None,
                    default_ref=None) -> RunModel:
    """Join every source of ONE run of `slug` into a `RunModel`. `run` is the 1-up run number and
    defaults to the last. `journal_root`, `store` and `projects` default to nothing, so a caller that
    wants the machine's own journals and extracts resolves and passes them; a missing one is a coverage
    state, never an error. Raises ValueError when the build has no committed run-state file or the run
    number names no run."""
    wall0 = time.perf_counter()
    calls0 = GIT_CALLS[0]
    root = pathlib.Path(root)
    mr = rl.resolve_memory_root(root)
    build = f"{mr}/builds/{slug}"
    id_re = build_unit_id_re(slug)
    slug_re = re.compile(r"\b" + re.escape(slug) + r"\b")

    runs = derive_run_starts(root, mr, [slug]).get(slug, [])                          # git 1
    if not runs:
        raise ValueError(f"runlog: {slug} has no run-state file that was ever committed, so no run "
                         "has a start commit")
    k = len(runs) if run is None else int(run)
    if not 1 <= k <= len(runs):
        raise ValueError(f"runlog: {slug} has {len(runs)} run(s); there is no run {k}")
    pick = runs[k - 1]
    era = derive_run_eras(runs)[k - 1]
    try:
        text = (root / pick["record"]).read_bytes().decode("utf-8", "replace")
    except OSError:
        text = None
    record, record_state = read_run_state(text, pick["record"])
    facts = record["facts"]
    phase = derive_phase(text)
    terminal = phase in PHASES_TERMINAL

    refs = read_refs(root)                                                              # git 2
    default_refname, default_name = resolve_default_ref(refs, default_ref)
    tips = []
    branch_ref = facts.get("branch-ref") or ""
    if branch_ref in refs["refs"]:
        tips.append(branch_ref)
    if default_refname and default_refname not in tips:
        tips.append(default_refname)
    if refs["head"] and not tips:
        tips.append(refs["head"])

    # The run-state history, over HEAD and the run's own branch where it resolves.
    hist_tips = [t for t in ([refs["head"]] if refs["head"] else []) + tips]
    history = read_git_range(root, list(dict.fromkeys(hist_tips)),                      # git 3
                             paths=[f"{build}/RUN.md", f"{build}/RUN.*.md"])
    live_path = f"{build}/RUN.md"
    record_commits = derive_record_commits(history, era, live_path)
    # The own-commit range: descendants of the start commit, on the run's branch and the default one.
    span = read_git_range(root, ["--ancestry-path", f"^{pick['start']}", *tips]) if tips else []  # git 4
    era_commits = sorted((c for c in span if check_in_era(c["t"], era)), key=lambda c: c["t"])
    # The era's candidates only: the window, once known, bounds them (spec S3, rev-8). A non-terminal
    # end is taken past every one of them, and a terminal one drops those made after the run.
    own_era = [c for c in era_commits if scan_unit_ids(id_re, c["subject"])]
    # The start's descendants with their parents, ONE listing the push join and the merged flag both
    # walk, so each push is tested against the own commit it followed rather than the last one.
    graph: dict = {}
    if own_era:
        raw = run_git(root, ["rev-list", "--parents", "--ancestry-path", f"^{pick['start']}",   # git 5
                             "--branches", "--remotes"]).decode("utf-8", "replace")
        for line in raw.split("\n"):
            bits = line.split()
            if bits:
                graph[bits[0]] = bits[1:]

    # Every blob, through ONE cat-file. The decision log is read for every era candidate, since the
    # window that bounds them needs this read first; the rows are taken from the bounded ones.
    units = read_units(root, build, id_re)
    requests = [f"{c['sha']}:{live_path}" for c in record_commits]
    # THE SPEC-MARK SPLIT'S CANDIDATE REVS (R2-L2 of the closing review, round 2): each unit's spec at
    # the run's `start^` baseline and at EVERY record commit of the era, so the split can be taken at
    # the last one inside the window. The window is not known here — it is derived from the phases
    # these very blobs carry — and S12 allows ONE `cat-file --batch`, so the candidates are REQUESTED
    # and the choice made below. This buys blobs, never a git process; §4 carries the measurement.
    for u in units:
        requests.append(f"{pick['start']}^:{u['spec']}")
        requests += [f"{c['sha']}:{u['spec']}" for c in record_commits]
    log_path = f"{mr}/{DECISION_LOG}"
    for c in own_era:
        if len(c["parents"]) == 1 and any(p == log_path for _, p in c["files"]):
            requests += [f"{c['sha']}^:{log_path}", f"{c['sha']}:{log_path}"]
    blobs = read_blobs(root, requests) if requests else {}                              # git 6

    # ---- journals
    journals = read_journals(journal_root)
    dj = journals["driver"]["journal"]
    all_invs = [derive_invocation(inv) for inv in rl.build_invocations(dj.lines)]
    invs = sorted((i for i in all_invs if i["slug"] == slug and i["t"] is not None), key=lambda i: i["t"])
    joined, unjoined = derive_journal_join(invs, runs)
    seg_starts = []
    for r in runs:
        st = joined.get(r["k"])
        seg_starts.append(st["t"] if st else float(r["t"]))
    seg_start = seg_starts[k - 1]
    seg_end = seg_starts[k] if k < len(runs) else None
    for u in unjoined:
        if u["t"] > seg_start and (seg_end is None or u["t"] < seg_end):
            seg_end = u["t"]
            break
    seg = [i for i in invs if i["t"] >= seg_start and (seg_end is None or i["t"] < seg_end)]
    # The sessions the run's own ACTS named, over its whole segment (R2-M1). Derived here, before the
    # window, because the non-terminal end reads it and the window is what that end decides. A
    # read-only visit by another session names none of them, so it is not one of the run's calls.
    own_sids = {s for i in seg if i["verb"] not in READ_ONLY_VERBS for s in i["sids"]}
    # ---- the trees the run holds (spec S3, rev-7). H2 of the closing review, round 1: the key was
    # every tree any of the run's calls ran in, so a `--landed` or an owner's `--status` in the primary
    # tree made every other run's bar and push there this run's for its whole window.
    seg_ids = {id(i) for i in seg}
    holds = derive_tree_holds(seg, [i for i in all_invs if id(i) not in seg_ids])
    worktrees = sorted(holds)

    # ---- the window (spec S2)
    start_st = joined.get(k)
    w_start = start_st["t"] if start_st else float(pick["t"])
    w_from = "driver" if start_st else "git"
    # The terminal END is the verb that MOVED the phase into a terminal one: its START read a phase
    # that was not terminal. A `--status` after landing reads LANDED on both lines and ends nothing.
    term_inv = next((i for i in seg if i["state"] == "ended" and i["end"] is not None
                     and (i["phase_to"] or "") in PHASES_TERMINAL
                     and (i["phase_from"] or "") not in PHASES_TERMINAL), None)
    term_end = term_inv["end"] if term_inv else None
    phases_at = [(c, derive_phase(blobs.get(f"{c['sha']}:{live_path}"))) for c in record_commits]
    pushes = journals["pushes"]["journal"]
    push_invs = rl.build_invocations(pushes.lines)

    def check_tree_line(wt, t) -> bool:
        return (t is not None and t >= w_start and (seg_end is None or t < seg_end)
                and check_in_hold(holds, wt, t))

    # M5 of the closing review, round 1: a non-terminal end reads every source the run owns. It read
    # the driver and the record commits alone, so this run's later commits and both of its bars fell
    # outside its own window. No transcript event and no push joined only by what it pushed moves it,
    # and neither does a merge naming only the slug (spec S2).
    tree_ts = []
    for line in journals["gates"]["journal"].lines + [ln for ln in pushes.lines if ln.fields.get("ev") == "once"]:
        t = parse_float(line.fields.get("t"))
        if check_tree_line(line.fields.get("wt"), t):
            tree_ts.append(t)
    for inv in push_invs:
        s = inv.start.fields if inv.start else {}
        t = parse_float(s.get("t"))
        if check_tree_line(s.get("wt"), t):
            tree_ts += [v for v in (t, parse_float((inv.end.fields if inv.end else {}).get("t"))) if v is not None]
    # R2-M1: a read-only visit is not one of the run's events either, so it never moves a non-terminal
    # end past itself. Rev-7 took every call of the segment, and since such a visit always lands
    # inside the window it moves, one `--status` days later stretched a stalled run's whole window to
    # it — and then named its session, which is the same defect's other half.
    last_event = max([i["end"] or i["t"] for i in seg if check_run_call(i, own_sids)]
                     + [float(c["t"]) for c in own_era] + tree_ts, default=None)
    window = derive_window(w_start, w_from, phases_at, terminal, term_end, last_event)
    w_end = window["end"]
    # THE GIT-ONLY WINDOW (spec S1 of TOOL-dLoggedFlight-24): the start commit's own time, and no
    # `term_end` or `last_event`, both of which are journal-bound. This is the call `check_run_states`
    # makes over the same `derive_record_commits` (record.py, TOOL-dLoggedFlight-10 S6), so the
    # committed record's bounds and the window the schema leg grades are ONE derivation rather than
    # two, and the record carries no bound that only this node's journals show. It reads no source
    # the model has not already read and makes no git call of its own.
    record_window = derive_window(float(pick["t"]), "git", phases_at, terminal)
    # The phase of the move that CLOSED the window: the terminal END's where one closed it, else the
    # first terminal write's. That move lies AT the end, which the half-open window never holds, so a
    # proof that IS that move is read here and not among the window's moves (spec S7). M2 of the
    # closing review, round 1: the pushes proof, a LANDED move, was looked for inside the window of a
    # landed run, which ends at exactly that move, so `pushes` could never read `dead`.
    end_phase = None
    if window["end_from"] == "terminal-end":
        end_phase = term_inv["phase_to"]
    elif window["end_from"] == "terminal-write":
        end_phase = next((ph for _c, ph in phases_at if ph in PHASES_TERMINAL), None)

    # ---- the window bounds every timed set from here on (spec S2, rev-8), through `check_in_window`
    # and nothing wider. M4 of the closing review, round 1: own commits were bounded by the era, open
    # to HEAD for a build's last run, so a later commit naming a unit id became the last own commit,
    # unjoined the landing push and made `verify` report a journal that had not changed.
    own = [c for c in own_era if check_in_window(float(c["t"]), window)]
    own_shas = {c["sha"] for c in own}
    last_own = own[-1]["sha"] if own else None
    merged = None
    if last_own:
        tip_sha = refs["refs"].get(default_refname) if default_refname else None
        merged = check_in_history(graph, tip_sha, last_own)
    log_commits = [c for c in own if len(c["parents"]) == 1 and any(p == log_path for _, p in c["files"])]
    # The run's verbs inside its window. Its later ones, an owner's `--status` once it has landed say,
    # are not its events, and a session that only looked at it afterwards is not one of its sessions.
    seg_in = [i for i in seg if check_in_window(i["t"], window)]
    # The run's SESSIONS: those its in-window acts named (R2-M1). A `--status` or an `--audit` is a
    # read, and the session that made one is not thereby the run's — its owner turns, usage and tool
    # calls are another session's work, and the in-window owner count is a committed fact.
    sids = sorted({s for i in seg_in if i["verb"] not in READ_ONLY_VERBS for s in i["sids"]})
    # The in-window calls that are attribution points: an END from a session that made only reads is
    # not one of the run's (R2-M1, S8).
    seg_own = [i for i in seg_in if check_run_call(i, own_sids)]

    # ---- timeline
    timeline = []
    prev = None
    for c, ph in phases_at:
        if ph and ph != prev and check_in_window(float(c["t"]), window):
            timeline.append({"t": float(c["t"]), "source": "run-state", "kind": "phase", "phase": ph,
                             "witness": derive_fact(blobs.get(f"{c['sha']}:{live_path}"), "witness"),
                             "sha": c["sha"]})
        prev = ph or prev
    for i in seg_in:
        timeline.append({"t": i["t"], "source": "driver", "kind": "verb", "verb": i["verb"],
                         "end": i["end"], "state": i["state"], "rc": i["rc"], "exit": i["exit"],
                         "checks": i["checks"], "phase_from": i["phase_from"],
                         "phase_to": i["phase_to"], "unit": i["unit"], "oob": i["oob"]})
    for c in era_commits:
        is_merge = len(c["parents"]) > 1
        if check_in_window(float(c["t"]), window) and (
                c["sha"] in own_shas or (is_merge and slug_re.search(c["subject"]))):
            timeline.append({"t": float(c["t"]), "source": "git", "kind": "merge" if is_merge else "commit",
                             "sha": c["sha"], "units": sorted(set(scan_unit_ids(id_re, c["subject"]))),
                             "own": c["sha"] in own_shas})
    pinned = set()
    push_nums, gate_nums = set(), set()
    for inv in push_invs:
        s = inv.start.fields if inv.start else {}
        e = inv.end.fields if inv.end else {}
        t = parse_float(s.get("t"))
        if not check_in_window(t, window):
            continue
        refs_pushed = [v for key, v in s.items() if key.startswith("ref.")]
        via = None
        # The run as it stood when the push began: the last own commit at or before its START.
        own_at = next((c["sha"] for c in reversed(own) if c["t"] <= t), None)
        if check_in_hold(holds, s.get("wt"), t):
            via = "worktree"
        elif own_at and default_name:
            for r in refs_pushed:
                bits = r.split()
                if (len(bits) == 4 and bits[2] == f"refs/heads/{default_name}"
                        and check_in_history(graph, bits[1], own_at)):
                    via = "pushed-sha"
        if via is None:
            continue
        push_nums.update(ln.lineno for ln in (inv.start, inv.end) if ln is not None and ln.lineno)
        if e.get("gate_run"):
            pinned.add(e["gate_run"])
        timeline.append({"t": t, "source": "pushes", "kind": "push", "via": via,
                         "lander": s.get("lander"), "refs": refs_pushed, "end": parse_float(e.get("t")),
                         "decision": e.get("decision"), "rc": e.get("rc"), "exit": e.get("exit"),
                         "gate_run": e.get("gate_run")})
    for line in pushes.lines:
        f = line.fields
        t = parse_float(f.get("t"))
        if f.get("ev") == "once" and check_in_window(t, window) and check_in_hold(holds, f.get("wt"), t):
            push_nums.add(line.lineno)
            timeline.append({"t": t, "source": "pushes", "kind": "push-refused",
                             "decision": f.get("decision"), "lander": f.get("lander")})
    for line in journals["gates"]["journal"].lines:
        f = line.fields
        t = parse_float(f.get("t"))
        if not check_in_window(t, window):
            continue
        via = None
        if f.get("run") and f["run"] in pinned:
            via = "gate_run"
        elif check_in_hold(holds, f.get("wt"), t):
            via = "worktree"
        if via:
            gate_nums.add(line.lineno)
            timeline.append({"t": t, "source": "gates", "kind": "gate", "via": via, "run": f.get("run"),
                             "verdict": f.get("verdict"), "head": f.get("head"), "rc": f.get("rc"),
                             "failed": f.get("failed")})
    for row in record["rows"]:
        if row["kind"] in ("dispatch", "brief") and check_in_window(row["t"], window):
            unit = (id_re.findall(row["item"]) or [None])[-1]
            timeline.append({"t": row["t"], "source": "run-state", "kind": row["kind"], "unit": unit,
                             "line": row["line"]})

    # ---- sessions, from the extractor where local
    extracts, tr_state, tr_note = resolve_run_sessions(sids, slug, window, store, projects)
    tools, turns = [], []
    for sid, data in sorted(extracts.items()):
        events = data.get("events", [])
        ends = {ev.get("call"): ev for ev in events if ev.get("kind") == "tool_end"}
        for ev in events:
            kind, t = ev.get("kind"), ev.get("t")
            if kind == "owner":
                turns.append((t, sid))
            if kind in ("owner", "compact", "limit") and check_in_window(t, window):
                timeline.append({"t": t, "source": "transcripts", "kind": kind,
                                 **({"via": ev.get("via")} if kind == "owner" else {})})
            # A workflow run with its label: the extractor keeps a label only token-shaped and clean
            # under the redaction table, and the committed record admits it only in its own class.
            if kind == "workflow" and check_in_window(t, window):
                timeline.append({"t": t, "source": "transcripts", "kind": "workflow",
                                 "label": ev.get("label")})
            if kind == "tool" and check_in_window(t, window):
                note = ends.get(ev.get("call")) if ev.get("bg") else None
                tools.append({"t": t, "end": ev.get("end"), "cls": ev.get("cls"), "bg": ev.get("bg"),
                              "rc": note.get("rc") if note else ev.get("rc"),
                              "flags": ev.get("flags") or []})
    timeline = derive_timeline(timeline, "all")[0]
    # ---- idle gaps (spec S6, rev-6), over EVERY source with a tool call covering its span, and never
    # with an owner turn as an event. Rev-5 read the timeline alone, which holds no tool call, so every
    # busy stretch read idle (H1), and an in-window owner turn became a gap's start or end, which the
    # record renders (B1). Judged only where every named session's transcript is local, since only
    # then is every call seen and every owner turn the guard needs known.
    idle = {"judged": tr_state == "present", "gaps": None, "near_owner": None}
    if idle["judged"]:
        spans = [(e["t"], e.get("end") if e["kind"] in ("verb", "push") else None)
                 for e in timeline if e["kind"] != "owner"]
        spans += [(ev.get("t"), ev.get("end") if ev.get("kind") == "tool" else None)
                  for data in extracts.values() for ev in data.get("events", []) if ev.get("kind") != "owner"]
        gaps, near = derive_idle_gaps(spans, [t for t, _sid in turns], w_start, w_end)
        for a, b in gaps:
            timeline.append({"t": a, "source": "model", "kind": "idle", "dur": b - a})
        idle.update(gaps=len(gaps), near_owner=near)
    else:
        idle["note"] = ("idleness is judged only where every named session's transcript is local, and "
                        f"the transcripts read {tr_state}")
    timeline = derive_timeline(timeline, "all")[0]

    # ---- the close, and the head it ran at. A close is an END reading rc=0 AND exit=clean (spec S5).
    # M3 of the closing review, round 1: an unclean END's rc is whatever `$?` its EXIT trap saw, often
    # 0, so a `--close` killed mid-bar read as the close, judged `green-at-close` against an earlier
    # GREEN, and split in-window owner turns from post-close ones at a close that never happened.
    closes = [i for i in seg_in if i["verb"] == "--close" and i["state"] == "ended" and i["rc"] == "0"
              and i["exit"] == "clean"]
    close = {"t": None, "head": None}
    if closes:
        close["t"] = closes[-1]["end"]
        landing = next((c for c, ph in phases_at if ph in PHASES_CLOSED), None)
        close["head"] = (landing["parents"][0] if landing and landing["parents"] else refs["head"])

    # ---- units
    rows = record["rows"]
    for u in units:
        uid = u["id"]
        u["briefs"] = [r["t"] for r in rows if r["kind"] == "brief" and r["item"].strip() == uid]
        u["dispatches"] = [r["t"] for r in rows if r["kind"] == "dispatch" and uid in r["item"].split()]
        bc = next((c for c in own if len(c["parents"]) == 1 and uid in scan_unit_ids(id_re, c["subject"])
                   and any(not p.startswith(mr + "/") for _, p in c["files"])), None)
        u["build_commit"] = bc["sha"] if bc else None
        u["build_t"] = float(bc["t"]) if bc else None

    # ---- ledger inputs
    # THE SPEC-MARK SPLIT'S REV (spec S4, R2-L2): the last record commit at or before the window's
    # end, else the `start^` baseline, which then makes the two reads equal and the inside count nil.
    # Rev-8 read each spec at the ERA's end — HEAD for a build's last run — so a RESOLVED mark added
    # to one of its specs after the run counted as decided inside it, in a committed fact. Its reason
    # for leaving it, that bounding the split would change S12's calls, does not hold: a spec blob
    # requested at each record commit rides the one `cat-file --batch` like every other request.
    split_rev = next((c["sha"] for c in reversed(record_commits) if float(c["t"]) <= window["end"]),
                     f"{pick['start']}^")
    marks = []
    for u in units:
        before = Counter(scan_spec_marks(extract_open_questions(blobs.get(f"{pick['start']}^:{u['spec']}"))))
        at_end = Counter(scan_spec_marks(extract_open_questions(blobs.get(f"{split_rev}:{u['spec']}"))))
        for mark, n in sorted(at_end.items()):
            kept = min(n, before.get(mark, 0))
            for when, count in (("before", kept), ("inside", n - kept)):
                for _ in range(count):
                    marks.append({"resolver": mark[0], "when": when, "ref": u["spec"]})
    decision_rows = []
    for c in log_commits:
        old = Counter(ln for ln in (blobs.get(f"{c['sha']}^:{log_path}") or "").split("\n")
                      if ln.startswith("- "))
        new = Counter(ln for ln in (blobs.get(f"{c['sha']}:{log_path}") or "").split("\n")
                      if ln.startswith("- "))
        for ln, n in (new - old).items():
            for _ in range(n):
                head = ln[2:].split(" ", 1)[0]
                decision_rows.append({"sha": c["sha"], "owner": check_owner_row(ln),
                                      "id": head if UNIT_HEAD_RE.fullmatch(head) else None})
    ledger_paths = {p for c in own for s, p in c["files"]
                    if s in "AM" and p.startswith(f"{build}/build/") and "acceptance-ledger" in p}
    review_paths = {p for c in era_commits for s, p in c["files"]
                    if s == "A" and p.startswith(f"{build}/reviews/") and p.endswith(".md")}
    ledger = scan_decisions({"record": record, "own_commits": own, "marks": marks,
                             "decision_rows": decision_rows, "reviews": read_review_records(root, review_paths),
                             "ledgers": read_ledger_lines(root, ledger_paths)})

    # ---- other slugs' starts sharing a session with this run, inside its window
    shared = Counter()
    for i in all_invs:
        if (i["slug"] and i["slug"] != slug and set(i["sids"]) & set(sids)
                and check_in_window(i["t"], window)):
            shared[i["slug"]] += 1
    shared_sessions = [{"slug": s, "starts": n} for s, n in sorted(shared.items())]

    # ---- coverage
    lines = {"driver": sum((i["state"] != "orphan-end") + (i["end"] is not None) for i in seg_in),
             "gates": sum(1 for e in timeline if e["kind"] == "gate"),
             "pushes": sum(1 for e in timeline if e["kind"] in ("push", "push-refused"))}
    moves = [e for e in timeline if e["kind"] == "phase" and check_in_window(e["t"], window)]
    moves += [{"phase": e["phase_to"]} for e in timeline
              if e["kind"] == "verb" and e.get("phase_to") and check_in_window(e.get("end"), window)]
    in_rows = [r for r in rows if check_in_window(r["t"], window)]
    activity = {"driver": f"{len(in_rows)} parked row(s) in the window" if in_rows else None,
                "gates": ("a LANDING write in the window, which --close makes only after its bar"
                          if any(m["phase"] in PHASES_CLOSED for m in moves) else None),
                "pushes": ("the move into LANDED that closed the window, which --landed makes only after "
                           "the push" if end_phase == "LANDED" else None)}
    transcripts = {"state": tr_state, "sessions": len(sids), "extracts": len(extracts)}
    if tr_note:
        transcripts["note"] = tr_note
    # L2 (closing review, round 1): the run's own driver lines over its whole segment place it on this
    # node; none, and a journal holding none of its lines is not-local rather than dead.
    # R2-L1 (round 2): a read-only VISIT is not one of the run's own lines. Counted, one `--status`
    # made on the viewing node after another node's run landed put two lines in the segment, and the
    # run's journals read `dead` there — the L2 symptom itself, reintroduced by one read.
    own_driver = sum(len(i["lines"]) for i in seg if i["verb"] not in READ_ONLY_VERBS)
    coverage = measure_coverage(journals, own_driver, window, lines, activity, transcripts, record_state,
                                "present" if (root / build).is_dir() else "absent")
    attribution = derive_attribution(all_invs, extracts, window, run=seg_own)
    coverage["attribution"] = {k2: attribution[k2] for k2 in ("calls", "attributed", "share_calls",
                                                               "wall_s", "attributed_wall_s",
                                                               "share_wall")}
    coverage["idle"] = idle
    coverage["unjoined_starts"] = [{"t": u["t"], "slug": u["slug"]} for u in unjoined]
    coverage["default_branch"] = default_name
    coverage["journal_starts"] = {"joined": len(joined), "record-creating": len(joined) + len(unjoined)}

    start_t = w_start
    close_t = close["t"] if close["t"] is not None else (term_end if term_end is not None else w_end)
    owner_positions = build_owner_positions(turns, start_t, close_t)
    usage = build_run_usage(extracts, window)

    model = RunModel(
        slug=slug, run=k, runs=len(runs), runkey=pick["runkey"], record=pick["record"],
        start_commit=pick["start"], era=era, window=window, record_window=record_window, phase=phase,
        terminal=terminal,
        facts=facts, repairs=record["repairs"], worktrees=worktrees, sessions=sids,
        own_commits=[{"sha": c["sha"], "t": c["t"], "units": sorted(set(scan_unit_ids(id_re, c["subject"]))),
                      "merge": len(c["parents"]) > 1, "subject": c["subject"]} for c in own],
        last_own=last_own, merged=merged, close=close, timeline=timeline, tools=tools,
        record_rows=rows, record_commits=[{"sha": c["sha"], "t": c["t"]} for c in record_commits],
        shared_sessions=shared_sessions, units=units, ledger=ledger, conformance=[], anomalies=[],
        owner_positions=owner_positions, usage=usage, attribution=attribution, coverage=coverage,
        journal_lines={"driver": sorted({n for i in seg_in for n in i["lines"]}),
                       "gates": sorted(gate_nums), "pushes": sorted(push_nums)})
    view = asdict(model)
    model.conformance = check_conformance(view)
    model.anomalies = scan_anomalies(view)
    model.cost = {"git_calls": GIT_CALLS[0] - calls0, "wall_s": round(time.perf_counter() - wall0, 3)}
    return model


def render_model_json(model) -> str:
    return json.dumps(asdict(model), indent=1, sort_keys=True, ensure_ascii=True)


def write_model_copy(model, store) -> pathlib.Path:
    """The model's local copy, beside the extracts: `<store>/models/<slug>-<runkey>.json`, contained."""
    store = pathlib.Path(store)
    target = store / MODELS_DIR / f"{model.slug}-{model.runkey}.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    if not ex._check_inside(target, store.resolve()):
        raise ValueError(f"runlog: the model copy would land outside its store: {target}")
    tmp = target.with_name(f".{target.name}.{os.getpid()}.tmp")
    tmp.write_bytes((render_model_json(model) + "\n").encode("ascii"))
    os.replace(tmp, target)
    return target


def render_model_summary(model) -> str:
    """A few lines a person reads; `--json` prints the whole model."""
    cov = model.coverage
    lines = [f"runlog: model {model.slug} run {model.run} of {model.runs} · start {model.runkey} · "
             f"phase {model.phase or 'none'} · window {derive_iso(model.window['start'])} to "
             f"{derive_iso(model.window['end'])} ({model.window['end_from']})",
             "runlog: coverage " + " ".join(f"{s}={cov[s]['state']}" for s in SOURCE_NAMES),
             f"runlog: timeline {len(model.timeline)} · own commits {len(model.own_commits)} · ledger "
             + " ".join(f"{s}={n}" for s, n in model.ledger["counts"].items() if n),
             "runlog: conformance " + " ".join(f"{c['item']}={c['state']}" for c in model.conformance),
             "runlog: anomalies " + (" ".join(sorted(a["kind"] for a in model.anomalies)) or "none")]
    return "\n".join(lines)
