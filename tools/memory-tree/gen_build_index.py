#!/usr/bin/env python3
"""gen_build_index.py — the generated build index for a flat memory tree (memory-tree kit 1.5).

    python <prefix>/memory-tree/gen_build_index.py --check         # drift gate (writes nothing)
    python <prefix>/memory-tree/gen_build_index.py --check --with-verdicts  # checks 29 and 30's verdicts first
    python <prefix>/memory-tree/gen_build_index.py --write         # (re)render every artifact
    python <prefix>/memory-tree/gen_build_index.py --write --blobs  # the same, naming each path written and its blob
    python <prefix>/memory-tree/gen_build_index.py --check-coverage [--staged]  # a chain spec INPROGRESS on red coverage
    python <prefix>/memory-tree/gen_build_index.py --design-exit <slug> [--unit <id>]  # coverage at a Design exit
    python <prefix>/memory-tree/gen_build_index.py --check-asbuilt [--staged]   # the as-built view's verdicts
    python <prefix>/memory-tree/gen_build_index.py --check-format  # the slot contract + heading canon
    python <prefix>/memory-tree/gen_build_index.py --survey        # the canon over every README, never fails
    python <prefix>/memory-tree/gen_build_index.py --doctor <slug> # every failing rule for one build folder
    python <prefix>/memory-tree/gen_build_index.py --latest-records <slug>  # the newest bound record of each base kind
    python <prefix>/memory-tree/gen_build_index.py --units         # every build's units, status and order, read-only
    python <prefix>/memory-tree/gen_build_index.py --reuse-scouts [<slug>] --check [--staged]  # the scouts' returns, graded
    python <prefix>/memory-tree/gen_build_index.py --inventory <slug>  # a revised plan's verdicts joined to its built units
    python <prefix>/memory-tree/gen_build_index.py --new-spec <ID> --tier <1|2>  # forwarded to `gov_record.py new spec`
    python <prefix>/memory-tree/gen_build_index.py --bind-readme <slug>  # the registry row of a README already written
    python <prefix>/memory-tree/gen_build_index.py --print-relations  # every README relation edge and its state
    python <prefix>/memory-tree/gen_build_index.py --print-front-matter-findings  # each README key the schema refuses
    python <prefix>/memory-tree/gen_build_index.py --selftest      # fixtures, in a temp dir

WHAT --check-format DOES NOT CHECK. It grades POSITION for every tracked build README and SHAPE — the
closed heading canon — only for the ones the declared registry BINDS. It never grades what a slot
SAYS, whether the description is the one first authored, or how large any slot is. Size is a separate
declared budget; the description's immutability is a DOCUMENTED check in HYGIENE.md and deliberately
not a gated one, because 26 of 61 description blocks already carry more than one commit and a
history-based predicate would have no green starting state to land on.

It replaces the retired directory-listing generator. A listing carried paths, which git already
prints better; this carries STATUS, which git does not — and a build's status is a PURE FUNCTION of
its units' statuses, so nothing here is authored and nothing rots.

EIGHT SOURCES, NOTHING ELSE
  * each build's README front matter (slug node opened streams roster [status])
  * every `**Status:**` header under that build's spec/, at any depth
  * for the ROSTER, and for the date of a build's last record, every tracked file under the memory
    root EXCEPT this field's own outputs — the build's own README and the generated index and shards.
    `ids` is therefore an OUTPUT, not a source: `--write` overwrites whatever was authored there. The
    last-record date reads only the leading date of each record FILENAME, never a file's mtime, and
    LIVE.md renders it only under a set LIVE_DORMANT_DAYS (TOOL-aMendedFleet-12).
  * under `BACKLOG_MODE=builds` ONLY, every tracked `builds/<slug>/BACKLOG.md`, read through
    `backlog.py`'s grammar and folded into the family views. Under `shards` that source does not
    exist and not one branch below it is reached, which is what keeps this change dark.
  * under `LIVE_LANDED_UNCLOSED=1` ONLY, the drift-audit kit's `non_terminal_specs_cited_by_product_source`
    join, called in-process through that kit's own signal and restated nowhere here, which greps
    tracked product source; LIVE.md renders its rows as a per-build `Landed-unclosed` count
    (TOOL-aMendedFleet-13). Blank or absent, the drift kit is never imported; set with no drift kit,
    the column reads `not-installed: drift-audit`, a declared slot (PLAY-dOrderedCharter-17 S4).
  * under a set `SPEC_CARRIES_CUTOFF` ONLY, the carries join's coverage, `derive_carries_coverage` of
    the spec-tokens checker in this kit directory's parent, loaded by path and restated nowhere here,
    handed this module's parse of the conf (TOOL-dTrueNorth-16 S14); each chain build's README renders
    it as the `build-coverage` region, and `--check-coverage` refuses a chain build's INPROGRESS spec
    while it is red (TOOL-dTrueNorth-3). That join reads git history, the one exception to the line
    below. Blank or absent, the checker is never loaded; set over a blank design, a refusal (S7).
  * under all four DESIGN_* keys ONLY, the key rule `design_lib.read_design_keys` states, the as-built
    view's inputs, read by the sibling `asbuilt_view.py` BEFORE every other artifact renders, so the
    coverage regions read the view just written and one `--write` is a fixed point (TOOL-dTrueNorth-16
    S20): the design record's `[chain]` at the baseline commit, a second exception to the line below,
    and every deviation record. `--write` writes DESIGN_VIEW, `--check` compares its bytes, and
    `--check-asbuilt` prints its verdicts (TOOL-dTrueNorth-6, S17). All four blank, one `as-built
    view: off` line is printed and nothing is read; a partial set is a refusal naming each blank key.
  * for a README relation's target outside this tree ONLY, this clone's copies of the target build's
    card and lease refs, read to tell a pending target from a withdrawn one and never rendered
    (TOOL-dTotalRecall-6); today's tree names no such target, so none is read.
No git history and no mtimes. A source the renderer does not read cannot make the render drift; a
source the renderer WRITES must not also be read, or a wrong value defends itself forever.

ONE SOURCE OF TRUTH PER BUILD
  * any spec carries a parseable header -> the status is DERIVED, and an authored `status:` is an
    ERROR (two answers to one question is the drift this file exists to remove), save the scaffolds'
    `status: OPEN`, which `--write` removes from the README instead (TOOL-dSteadyHold-3);
  * no spec carries one -> `status:` is REQUIRED, and its absence is a named error.
Three builds in the originating corpus are grandfathered recordings with no status header at all;
every plausible default for them was wrong, so the fallback is explicit and gated instead.

THE THREE BLIND SPOTS THIS CLOSES (each armed in --selftest)
  1. a README with no marker PAIR used to leave the universe silently -> named error;
  2. an orphaned generated file was permanent and invisible -> reported, and removed by --write,
     BOUNDED to a `ledger/<YYYY-MM>.md` name; anything else in ledger/ is reported and left alone,
     because a generator that deletes inside the memory tree on its own authority is a data-loss path;
  3. an absent README killed both modes with a traceback -> named error, never a stack.
"""
from __future__ import annotations

import ast
import contextlib
import datetime
import fnmatch
import hashlib
import importlib.util
import io
import itertools
import json
import os
import pathlib
import posixpath
import re
import shlex
import shutil
import subprocess
import sys
import tempfile

MARK_OPEN = "<!-- gen:build-index -->"
MARK_CLOSE = "<!-- /gen:build-index -->"

# The AUTHORED plan region. This generator NEVER writes between these two markers. The RULE still
# holds; the reason it was first given has EXPIRED, and the pair is recorded here so the next reader
# does not delete a live rule along with its dead justification. It WAS that check_authorization
# byte-compared this slice across a run's pinned BASE. TOOL-aBoundedVerdict-11 moved that comparison
# to the generated unit-ID set, so no byte-compare reaches here any more. What still reads the pair
# is the unattended driver's roster_ids, which answers which units are PLANNED but unspecced — a
# question the generated region cannot answer, because it is rendered from the specs that exist. A
# renderer writing here would therefore corrupt a plan rather than invalidate an authorization. It is
# listed so the slot walk can FIND it, not so anything can render into it.
PLAN_OPEN = "<!-- roster:units -->"
PLAN_CLOSE = "<!-- /roster:units -->"

# Every generated region, in CANONICAL SLOT ORDER. `--write` creates a missing pair at its position
# here; `--check` never demands one (TOOL-aRuledFrontispiece-1 S1c), `build-coverage` excepted. The
# order is a property of this list rather than of whoever edited a README last.
#
# The renderer is looked up by name at call time rather than stored, so this stays a plain data
# declaration and a region cannot be half-registered.
# TOOL-aBoundedVerdict-11 S1 — the units table's own pair, NESTED inside `build-index` rather than a
# fifth GEN_REGIONS entry. It is deliberately not in GEN_REGIONS: that tuple drives region CREATION
# and the canonical order check, and registering this one there would place the units table outside
# the region every existing reader brackets. Consumers address it with `region()` like any other pair.
UNITS_OPEN = "<!-- gen:build-units -->"
UNITS_CLOSE = "<!-- /gen:build-units -->"

# TOOL-dTrueNorth-3 S1 — `build-coverage` sits DIRECTLY AFTER `build-index`, beside the unit ids its
# units table carries, which moved every later entry one index down: each renderer finds its own pair
# BY NAME, never by tuple index. It is the one region whose creation is CONDITIONAL — `--write` adds it
# only to a chain build's README while `SPEC_CARRIES_CUTOFF` is set, and `--check` demands it there
# (section 8 F2), so the S1c rule below holds for every other region and not for this one.
GEN_REGIONS = (
    ("build-index", MARK_OPEN, MARK_CLOSE),
    ("build-coverage", "<!-- gen:build-coverage -->", "<!-- /gen:build-coverage -->"),
    ("build-order", "<!-- gen:build-order -->", "<!-- /gen:build-order -->"),
    ("build-edges", "<!-- gen:build-edges -->", "<!-- /gen:build-edges -->"),
    # TOOL-dTotalRecall-4 S5 — the routing region: each record of the build by purpose, bounded.
    ("build-routes", "<!-- gen:build-routes -->", "<!-- /gen:build-routes -->"),
)
# The key that arms the coverage region and `--check-coverage`, and the checker whose join it reads,
# which sits in this kit directory's PARENT and is loaded by path only while the key is set.
CARRIES_KEY = "SPEC_CARRIES_CUTOFF"
CARRIES_CHECKER = "check-spec-tokens.py"
# TOOL-dFramedEntrypoint-5 — `build-docs` was the LAST entry and is gone. Removing the last entry
# shifts no surviving index, which is why no sibling region moved; the selftest arms that addressed
# it BY TUPLE INDEX did have to move, and a grep for the marker name could not have found them.
# The orphaned marker pair is removed from every tracked build README in the SAME commit: a region
# whose registration is gone but whose pair remains becomes authored content sitting after the first
# generated marker, which is trigger 1 of the slot contract, measured at 750 violation lines.
DEAD_REGIONS = (("build-docs", "<!-- gen:build-docs -->", "<!-- /gen:build-docs -->"),)

# TOOL-dFramedEntrypoint-1 — the CLOSED heading canon for a build README's authored half. The slot
# contract above constrains only WHERE authored content sits; this constrains WHAT it is. Position
# stays the mechanism: no slot gets a marker pair of its own, which is what TOOL-aRuledFrontispiece-1
# refused and what that refusal's surviving reason (two more lines per README to solve a problem
# position already solves) still forbids. Its OTHER refusal — heading-detection, because
# check_authorization byte-compared a marker-delimited region — expired at TOOL-aBoundedVerdict-11,
# and reading the two as one refusal is how a live rule gets deleted with its dead neighbour.
#
# `(heading, empty_ok, bullets)`. The FIRST entry is also the build's GOAL BOUND, the sentence M3's
# rescope rule may not amend: folded into the description rather than given a slot of its own,
# because two slots that must agree are one fact in two places.
SLOT_CANON = (
    ("## The problem this build exists to solve", False, False),
    ("## Expected improvements", False, True),
    ("## Detriments if this is not built", False, True),
    ("## Build-level rules", True, False),
    ("## Parked decisions", True, False),
)
# The registry declaring which build READMEs the canon BINDS. Unit 3 writes the file; this reader
# ships here so the predicate is complete before its population exists, and returns the EMPTY SET
# when the file is absent — which unit 3 then replaces with a refusal. Until then an empty
# population is legal and is ANNOUNCED on every run, because a rule binding nothing that reports
# `clean` is the vacuous-selector class this repo names.
CONTRACT_REGISTRY = "project/readme-contract.txt"
# Its ledger key since TOOL-dWitnessedBar-16 S7: a row is `<path> TAB <binding>`, the binding one of these.
CONTRACT_FIELDS = ("path", "binding")
CONTRACT_BINDINGS = ("bound", "exempt")

# The stamped header names THIS install's prefix, derived from the module's own location rather
# than spelled. It is written INTO the adopter's generated artifacts and committed there, so a
# hardcoded prefix does not merely mislead — it lands a dead path in their tree, and the byte-compare
# that guards these files happily agrees with it. `kit_rel()` falls back to the bare kit name when the
# module sits outside the resolved root (a test fixture, an odd checkout); the header is a pointer,
# never a gate input.
# TOOL-aRepatriatedFork-9 -- `kit_rel`, the status vocabulary, the conf parser and the fence reader
# live in `tree_lib.py`, the one module every engine in this kit imports, and since TOOL-dTrueNorth-29
# S2 the record-binding reader and the status-header grammar with them. They are re-imported here so
# every caller that reaches them as `gen_build_index.<name>` keeps working, and so this module no
# longer imports a sibling ENGINE: an adopter's own `corpus_ids.py` stops being able to kill it.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tree_lib import (  # noqa: E402  the kit's shared helpers
    BIND_HEAD_LINES, BIND_RE, CR, GIT_ENV_LEAKS, HDR_RE, PINNED_RECORD_KINDS, RECORD_KIND_TOKENS, RECORD_KINDS,
    SPEC_RECORDS_CLOSE,
    SPEC_RECORDS_OPEN, STATUS_TOKENS, TERMINAL, TYPED_RECORD_KINDS, UNBOUND_RE, RegionError, resolve_kind, set_region,
    _expand_ids, _id_alternation, build_id_token_re, build_spec_path_re, check_marker_line,
    derive_constant_charges, kit_rel,
    parse_conf, parse_spec_h1, read_adding_commits, read_bindings, read_blobs_at, read_id_pins, read_policy_value,
    read_reuse_scouts, read_text, record_paths, unfenced, unfenced_lines,
    add_leg_counts, check_reuse_scout, read_rows_at, read_scout_classes, render_leg_line,
    build_roster_re, derive_roster_params, extract_roster_ids, extract_roster_row, scan_bash,
)
import atexit
import time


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

# >>> owned_work_py — canonical copy: owned_scratch.py in gov's lib dir (byte-identical; gated)
# THE OWNED ROOT A PROCESS SITS IN: the nearest of `path` and its parents named `gate-work.*` and
# holding an `owner` file, a bar's `$WORK` or a suite's own root (TOOL-dQuietDisk-9 S2).
def resolve_owned_work(path):
    """The owned `gate-work.*` directory at or above `path`, a pathlib.Path, or None."""
    here = pathlib.Path(path).absolute()
    for d in (here, *here.parents):
        if d.name.startswith("gate-work.") and (d / "owner").is_file():
            return d
    return None
# <<< owned_work_py

# >>> owned_tempdir_py — canonical copy: owned_scratch.py in gov's lib dir (byte-identical; gated)
# A PYTHON SUITE'S OWNED ROOT (TOOL-dQuietDisk-9 S2, S9). Nested in an owned root, a bar's or another
# suite's, it takes that temp dir and makes nothing. Otherwise it sweeps each dead `py:` owner's root
# of this repository, or of a common dir that names no directory, makes `gate-work.*` with an owner
# line and `tmp`, points `tempfile` and the `TMPDIR`, `TEMP` and `TMP` its children read there, and
# removes the whole root at exit. A kill leaves the root with its owner, for the next suite to sweep.
def read_pid_alive(pid) -> bool:
    """False only when `pid` is provably gone; any error reads as alive, so a sweep can only keep."""
    if os.name == "nt":
        # Never `os.kill` here: signal 0 on Windows is CTRL_C_EVENT, sent to the pid's console group.
        try:
            import ctypes
            k32 = ctypes.WinDLL("kernel32", use_last_error=True)
            k32.OpenProcess.restype = ctypes.c_void_p
            handle = k32.OpenProcess(0x1000, False, int(pid))  # PROCESS_QUERY_LIMITED_INFORMATION
            if not handle:
                return ctypes.get_last_error() != 87  # ERROR_INVALID_PARAMETER: no such process
            try:
                code = ctypes.c_ulong()
                if not k32.GetExitCodeProcess(ctypes.c_void_p(handle), ctypes.byref(code)):
                    return True
                return code.value == 259  # STILL_ACTIVE
            finally:
                k32.CloseHandle(ctypes.c_void_p(handle))
        except (OSError, AttributeError, ValueError):
            return True
    try:
        os.kill(int(pid), 0)
    except ProcessLookupError:
        return False
    except (OSError, ValueError):
        return True
    return True


def scan_dead_scratch(ambient, common) -> list:
    """Removes each `gate-work.*` directly under `ambient` whose owner names a dead `py:` pid and
    `common`, or an absolute common dir that names no directory; an empty `common` removes nothing.
    Returns the roots removed, and says one stderr line per root it sweeps."""
    removed = []
    if not common:
        return removed
    try:
        names = sorted(os.listdir(ambient))
    except OSError:
        return removed
    for name in names:
        root = os.path.join(ambient, name)
        if not name.startswith("gate-work.") or not os.path.isdir(root):
            continue
        try:
            with open(os.path.join(root, "owner"), encoding="utf-8") as fh:
                fields = fh.readline().rstrip("\r\n").split("\t")
        except (OSError, UnicodeDecodeError):
            continue
        pid = fields[0][3:] if fields[0].startswith("py:") else ""
        if len(fields) < 2 or not (pid.isascii() and pid.isdigit()):
            continue
        if fields[1] != common and (not os.path.isabs(fields[1]) or os.path.isdir(fields[1])):
            continue
        if read_pid_alive(int(pid)):
            continue
        print(f"owned-scratch: sweeping the scratch of a dead suite (pid {pid}): {root}", file=sys.stderr)
        if remove_tree(root):
            removed.append(root)
    return removed


def init_owned_tempdir() -> str:
    """The temp dir this process's scratch lands in, owned and removed at exit; see the block's head."""
    ambient = tempfile.gettempdir()
    if resolve_owned_work(ambient) is not None:
        tempfile.tempdir = ambient
        return ambient
    try:
        got = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
                             capture_output=True, text=True, encoding="utf-8", errors="replace",
                             check=False, stdin=subprocess.DEVNULL)
        common = got.stdout.strip() if got.returncode == 0 else ""
    except OSError:
        common = ""
    scan_dead_scratch(ambient, common)
    root = tempfile.mkdtemp(prefix="gate-work.", dir=ambient)
    atexit.register(remove_tree, root)
    staged = os.path.join(root, f"owner.{os.getpid()}.tmp")
    with open(staged, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(f"py:{os.getpid()}\t{common}\t{int(time.time())}\n")
    os.replace(staged, os.path.join(root, "owner"))
    tmp = os.path.join(root, "tmp")
    os.mkdir(tmp)
    tempfile.tempdir = tmp
    for name in ("TMPDIR", "TEMP", "TMP"):
        os.environ[name] = tmp
    return tmp
# <<< owned_tempdir_py


#: TOOL-dTotalRecall-23 S6: `{reader: counts}` summed over every leg read of this run, `read_bindings`',
#: `rosters`' and `collect`'s spec heads, printed one line per reader on stderr by `print_leg_lines` at a
#: `--check` or a `--print-bindings` exit.
LEG_COUNTS: dict = {}


GEN_HEADER = (
    f"<!-- generated by {kit_rel()}/gen_build_index.py --write — do not hand-edit -->"
)

# Precedence for the derived status, most-live first. A build is as live as its liveliest unit.
PRECEDENCE = ("INPROGRESS", "BLOCKED", "OPEN", "SPECCED", "DEFERRED")

H1_RE = re.compile(r"^#\s+(?P<id>[A-Za-z0-9][A-Za-z0-9-]*)\s+—\s+(?P<title>.+?)\s*$")
# The build-order verb, appended after `base` in a spec's status header. Units sharing a value are
# one step, whose Parallel cell `derive_parallel_step` derives, as `render_order` reads
# (KICK-dKeptSession-63 S24); the owner resolved against a second `group` verb, which would have
# needed its own contradiction refusals to render an identical region.
# TOOL-dFramedEntrypoint-4 S2 — ANCHORED on both sides. The shipped form ended `(?![0-9])`, which
# rejects a longer number and nothing else: `order 0x2` matched `0` and rendered as step 0, and
# `order 2x` matched `2` and rendered as step 2 — both probed on the shipped regex before this change.
# A malformed value must be a REFUSAL rather than a plausible step, so the trailing context is now a
# field separator or end-of-header, and `parse_spec` raises on a value that looks like the verb but
# does not conform. That refusal is what makes the verb safe to require later; a silent misread is
# the shape TOOL-aRuledFrontispiece-2's §4 specified and never shipped.
ORDER_RE = re.compile(r"·\s*order\s+(\d+)\s*(?=·|$)")
ORDER_LOOSE_RE = re.compile(r"·\s*order\s+(\S+)")
SHARD_RE = re.compile(r"^\d{4}-\d{2}\.md$")
# TOOL-dTotalRecall-4 S1 — THE ONE DECLARATION of a build README's front matter: each key with its
# role, its value type and whether it is required. A pure literal, because the record-kind registry's
# `build-readme` row lists it by `ast` as its `schema.source`. `authored` keys are typed by an author;
# `derived` ones `derive_front_matter` answers, typed only on the legacy population; `status` is
# authored until a spec carries a status header (`derive_status`). The types are graded by
# `check_front_matter_value`, the tree-free ones in the parser and the tree-bound ones in `collect`.
FRONT_MATTER_KEYS = {
    # key:            (role,                   type,        required)
    "slug":           ("authored",             "slug",      True),
    "opened":         ("authored",             "date",      True),
    "ids":            ("authored",             "ids",       True),
    "parents":        ("authored",             "slugs",     False),   # alias of depends-on (unit 6)
    "depends-on":     ("authored",             "slugs",     False),
    "patches":        ("authored",             "ids",       False),
    "amends":         ("authored",             "ids",       False),
    "supersedes":     ("authored",             "slugs",     False),
    "implements":     ("authored",             "tags",      False),
    "may":            ("authored",             "ids",       False),
    "spec-audit":     ("authored",             "date",      False),
    "stream-plan":    ("authored",             "date",      False),   # TOOL-dIndexedDesign-15 S4
    "improve":        ("authored",             "date",      False),
    "authorized-by":  ("authored",             "word",      False),
    "asks":           ("authored",             "id-ranges", False),
    "slug-grammar":   ("authored",             "grammar",   False),
    "playbook":       ("authored",             "path",      False),
    "pieces":         ("authored",             "count",     False),
    "status":         ("authored-until-spec",  "status",    False),
    "node":           ("derived",              "word",      False),
    "roster":         ("derived",              "families",  False),
    "streams":        ("derived",              "streams",   False),
    "caused-by":      ("authored",             "word",      False),   # TOOL-dWellOiledMachine-27 S5, F4
}
REQUIRED_KEYS = tuple(k for k, (role, _type, required) in FRONT_MATTER_KEYS.items()
                      if role == "authored" and required)
#: The keys `derive_front_matter` answers, in the declaration's order.
DERIVED_KEYS = tuple(k for k, (role, _type, _required) in FRONT_MATTER_KEYS.items() if role == "derived")
#: The types `check_front_matter_value` grades only with a tree in hand (`conf` and the slug grammar).
TREE_BOUND_TYPES = ("ids", "id-ranges", "slugs", "families", "streams")


class Problem(Exception):
    """A named, user-facing failure. Never a traceback: blind spot 3."""


class StaleHeader(Problem):
    """A build README header that is PRESENT and does not conform — NOT one that is absent.

    TOOL-dRetiredFork-3, absorbed from adopter nc `nc carve-out 9/20`. Those two states were one
    `Problem` here, so a CORRUPTED header read as a MISSING one and the index regenerated around it.
    They are different animals: an absent header is a build nobody wrote front matter for, and a
    corrupt one is front matter that rotted after someone did.

    It subclasses `Problem` rather than `Exception` directly, so an unhandled one still reports as a
    named failure instead of a traceback — this file's blind-spot-3 rule. `collect()` catches it
    specifically, BEFORE the generic handler, and decides tolerance there.
    """

    def __init__(self, path: str, region: str, detail: str) -> None:
        super().__init__(f"{path}: header present but unparseable — {detail}")
        self.path = path
        self.region = region
        self.detail = detail


# --------------------------------------------------------------------------------------- plumbing
#: `tree_lib.GIT_ENV_LEAKS`, the kit's one list of what a git reader must not inherit: the comment
#: above it there names its two halves and where each is taken from.
_GIT_ENV_LEAKS = GIT_ENV_LEAKS


def _build_git_env() -> dict[str, str]:
    """The parent environment with git's exported repository pointers and the four pathspec modes
    removed, the two halves of `GIT_ENV_LEAKS`.

    Git exports `GIT_DIR` whenever the repository is reached through a `.git` FILE rather than a
    `.git` directory — every linked worktree — so a generator started from a hook inherits a pointer
    to a DIFFERENT tree than the one it was asked about, and reads it silently. There is no error;
    the answer is just about the wrong repository.

    Named `_build_git_env` and not nc's `_clean_git_env`: gov's lexicon table declares no `clean`
    verb, and `build` is declared as "create a new value and return it", which is exactly this.
    """
    return {k: v for k, v in os.environ.items() if k not in _GIT_ENV_LEAKS}


def run(*argv: str, cwd: str | None = None) -> str:
    # `env=` HERE, at the one choke point every git call in this file goes through, rather than at
    # seven call sites that would each have to remember.
    return subprocess.run(
        argv, cwd=cwd, capture_output=True, text=True, encoding="utf-8", check=True, env=_build_git_env()
    ).stdout


def read_text_or_none(path: str) -> tuple[str | None, str]:
    """(text, "") or (None, why). The ONE reader for scanners that walk ARBITRARY tracked files.

    TOOL-dScrubbedConduit-1 S1. Three scanners — spec_ids, read_bindings and rosters — read whatever
    `git ls-files` hands them, and each had invented its own guard: two caught `OSError`, one caught
    `Problem`. None of the three catches `UnicodeDecodeError`, which is what `read_text` actually
    raises on a tracked binary, so a single PNG under a build's `reviews/` took the whole generator
    down with a traceback. An adopter hit exactly that: a UI review screenshot is a legitimate record.

    `except Problem` at the third site was DEAD CODE — `read_text` raises `OSError` or
    `UnicodeDecodeError` and never `Problem`. And the obvious repair, `(Problem, UnicodeDecodeError)`,
    still dies with `FileNotFoundError` on a tracked-but-missing file, which the two sibling sites
    already survived. Hence one helper with one named tuple, rather than three near-misses.

    Deliberately NOT a blanket `except Exception`: a caller that cannot read a file must be able to
    tell "not text" and "not there" from "the reader is broken".
    """
    try:
        return read_text(path), ""
    except (OSError, UnicodeDecodeError) as exc:
        return None, f"unreadable: {exc}"


def write_text(path: str, text: str) -> None:
    # BYTES, never write_text(): on Windows the text mode would re-expand \n to \r\n and the very
    # next --check would report the file this call just wrote as stale.
    # TOOL-aLightenedLoop-1 S1: bytes already on disk are left alone, so an unchanged artifact keeps
    # its mtime and git's stat cache stays valid for the render key's diff (S2).
    data = text.encode("utf-8")
    if os.path.isfile(path):
        with open(path, "rb") as fh:
            if fh.read() == data:
                return
    os.makedirs(os.path.dirname(path), exist_ok=True) if os.path.dirname(path) else None
    with open(path, "wb") as fh:
        fh.write(data)


# TOOL-dDerivedDocket-6 -- the backlog grammar, the two status-header verbs and the status fold. The
# DEPENDENCY RUNS ONE WAY: this module calls into that one and that one imports nothing from here,
# so the two cannot deadlock at import and `backlog.py` stays usable by a reader that never renders
# an index. The verbs it reads are PERMITTED and never required, so a header carrying neither parses
# byte-identically to how it parsed before this import existed.
import backlog  # noqa: E402  a sibling of this file, reached by the path insert above
# A spec's declared write set and consumed siblings, read by the build-order render (TOOL-dGroundRules-25).
import design_lib  # noqa: E402  a sibling of this file, reached by the path insert above
# The ledger factory this kit carries (TOOL-dWitnessedBar-13): the contract registry and the stale-header
# waiver are its populations, read through `read_rows` and graded against the base by `compare_to_base`.
import legacy_ledger as LL  # noqa: E402  a sibling of this file, reached by the path insert above
# The research-return kind's check, which `cmd_check` prints as its own VERDICT block (TOOL-dLinkedLibrary-13 S4).
import research_returns  # noqa: E402  a sibling of this file, reached by the path insert above
# The library views, rendered and compared beside the as-built view by both verbs (TOOL-dLinkedLibrary-6 S3).
import library_views  # noqa: E402  a sibling of this file, reached by the path insert above
# The reuse entries' check, its own VERDICT block in `cmd_check`, and the decision rubric's fixture
# (TOOL-dLinkedLibrary-1 S2, S12).
import reuse_entries  # noqa: E402  a sibling of this file, reached by the path insert above
import decision_rubric  # noqa: E402  a sibling of this file, reached by the path insert above


def load_conf(root: str) -> dict:
    conf = {"MEMORY_ROOT": "memory", "DISCIPLINES": "", "FAMILIES": ""}
    path = os.path.join(root, ".memory-tree.conf")
    if os.path.isfile(path):
        parse_conf(read_text(path), conf)
    return conf


def read_conf_at_rev(root: str, rev: str) -> dict:
    """The conf AS OF `rev`, through the same parser `load_conf` uses, or a named refusal.

    TOOL-dDerivedDocket-53. A read pinned at a rev used to mix a pinned tree with evaluation-time
    DECLARATIONS: `main()` resolves the working-tree root and calls `load_conf` on it above every
    mode dispatch, so a mode that knows a rev was named is reached with the conf already read from
    whatever the checkout happens to hold. This is the sibling such a mode calls instead, and it
    pins the DECLARATIONS only — a conf VALUE naming a path still points into whatever tree the
    caller then reads (`read_contract_rows` is the instance), which is the caller's to route.

    A SIBLING, NOT A DEFAULTED PARAMETER on `load_conf`. One name with two meanings would make
    every existing caller in the kit a pinned read that happens to be pinned at the working tree,
    and the shell gate that SOURCES the same file would have no way to say which it meant.

    IT NEVER FALLS BACK. Each of the three refusals is a state that would otherwise answer with
    evaluation-time declarations while still LOOKING pinned, which is the whole defect wearing a
    different hat.

    THE THIRD REFUSAL COUNTS DECLARATIONS, AND COUNTS WHAT THE BLOB YIELDED. `parse_conf` cannot
    fail: it keeps whatever `parse_conf_line` returns and silently drops every line that yields
    nothing, so a blob of arbitrary bytes does not raise — it parses to the caller's own defaults
    with nothing merged in, and the grade then rests on those defaults. Counting is not the second
    grammar S1 bans: it reads no line, accepts every spelling that parser accepts, and decides
    nothing the shell gate could disagree with. The count is taken from a parse into an EMPTY dict
    and never from the size of the dict returned below, because the seed would keep that dict
    non-empty however empty the blob was — a reader grading the returned size would never refuse,
    which is this refusal's own defect wearing the mechanism meant to catch it.

    STATED RESIDUAL: a conf that is legally all comments and blank lines refuses here. That is
    deliberate. A file declaring nothing cannot pin anything, and it makes this reader stricter than
    `load_conf`, which treats an absent file as defaults — the two never have to agree, which is why
    that one keeps its bytes.

    The seed below is RESPELLED rather than hoisted out of `load_conf` for that same reason; the two
    literals are held equal by a selftest arm instead of by one constant.
    """
    name = ".memory-tree.conf"
    try:
        sha = run("git", "rev-parse", "--verify", "--quiet", rev + "^{commit}", cwd=root).strip()
    except subprocess.CalledProcessError:
        sha = ""
    if not sha:
        raise Problem(
            f"conf at rev {rev}: that rev resolves to no commit in this repository, so {name} "
            f"could not be looked up at it — and a pinned read never falls back to the working tree")
    try:
        # BYTES, and NOT through `run()`, which is this module's one git choke point — the only
        # site in the file that does not use it. `run()` decodes with the locale encoding and
        # UNIVERSAL-NEWLINES the result, and both of those make this reader disagree with
        # `read_text`, which decodes utf-8 and folds `\r\n` alone. A lone CR is the machine-
        # independent half: universal newlines turns it into a line break, so `A=1<CR>B=2` parses
        # to TWO declarations here and to one in the working tree — and to one in the shell gate
        # that SOURCES the same file, which is the split the one-parser rule exists to close. The
        # locale half hides on a node in UTF-8 mode and appears on one that is not. The env scrub
        # `run()` centralises is passed explicitly here rather than forgotten, which is the thing
        # that choke point is for; what it cannot give is bytes. A blob that is not utf-8 raises
        # here exactly as `read_text` raises for the working-tree read — parity with the reader
        # this one shadows, rather than a fourth state only one of the two knows about.
        blob = subprocess.run(("git", "show", f"{sha}:{name}"), cwd=root, capture_output=True,
                              check=True, env=_build_git_env()).stdout
        text = blob.decode("utf-8").replace("\r\n", "\n")
    except subprocess.CalledProcessError:
        raise Problem(
            f"conf at rev {rev} ({sha[:12]}): the tree at that rev carries no {name} blob, so "
            f"there is nothing there to pin — and a pinned read never falls back to the working "
            f"tree") from None
    declared = parse_conf(text, {})
    count = len(declared)
    if count == 0:
        raise Problem(
            f"conf at rev {rev} ({sha[:12]}): the {name} blob at that rev yields zero "
            f"declarations, so a pinned answer would grade on this reader's own defaults while "
            f"still reading as pinned — and a file declaring nothing pins nothing")
    # S3 — the SOURCE, on every pinned read, on stderr. A pinned read that says nothing about where
    # its declarations came from is indistinguishable from an unpinned one, and stderr is the
    # channel every notice in this module already takes: stdout is a value a program parses.
    print(f"build-index: conf pinned at {rev} ({sha[:12]}) · {name} · {count} declaration(s)",
          file=sys.stderr)
    conf = {"MEMORY_ROOT": "memory", "DISCIPLINES": "", "FAMILIES": ""}
    conf.update(declared)
    return conf


# ----------------------------------------------------------------------------------------- parsing
def parse_front_matter_key(line: str) -> str:
    """The key a front-matter line carries: the text before its first colon, stripped, so `status : OPEN` is the
    key `status`. The one rule `parse_front_matter` and `remove_front_matter_status` both read
    (TOOL-dSteadyHold-11 S6)."""
    return line.partition(":")[0].strip()


def parse_front_matter(path: str, slug: str) -> dict:
    """Front matter opens at LINE 1 and nowhere else.

    `---` is also a markdown horizontal rule, and one already separates the two merged halves of a
    real build README in the originating corpus. A parser that scanned for the first two `---`
    anywhere would swallow that whole half as front matter.
    """
    lines = read_text(path).split("\n")
    # THE ONE ABSENT CASE. Line 1 is not `---`, so no header was ever opened and there is nothing to
    # call stale. Every failure BELOW this point is a header that opened and then did not conform,
    # and those raise StaleHeader — TOOL-dRetiredFork-3, which is the whole distinction.
    if not lines or lines[0].strip() != "---":
        raise Problem(f"{path}: no front matter — line 1 must be '---' (build '{slug}')")

    def _extract_region(upto: int | None = None) -> str:
        """The raw header text, for the report. Bounded so a file with no closing `---` cannot
        hand the operator the entire document as its 'region'."""
        return "\n".join(lines[: (upto if upto is not None else min(len(lines), 40))])

    fm: dict = {}
    at: dict = {}
    end = None
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            end = i
            break
        if not line.strip():
            continue
        if line[:1].isspace():
            raise StaleHeader(
                path, _extract_region(i + 1),
                f"line {i + 1}: front-matter key is indented — keys live at COLUMN 0, and an "
                f"indented key is silently dropped by every simple parser",
            )
        if ":" not in line:
            raise StaleHeader(path, _extract_region(i + 1), f"line {i + 1}: not 'key: value'")
        k = parse_front_matter_key(line)
        # TOOL-dTotalRecall-4 S2 — A KEY THE SCHEMA DOES NOT NAME IS REFUSED, so a misspelled
        # `parent:` is a named error rather than a value nobody reads; graded by the one grader
        # `collect` and the findings mode read too (TOOL-dTotalRecall-43 S20).
        if check_front_matter(k, path, None) == "unknown":
            raise StaleHeader(path, _extract_region(i + 1),
                              f"line {i + 1}: key '{k}' is not a front-matter key; the declared "
                              f"set is {' '.join(FRONT_MATTER_KEYS)}")
        # TOOL-dTotalRecall-43 S40 — a key given twice is refused, never the last value silently winning.
        if k in at:
            raise StaleHeader(path, _extract_region(i + 1),
                              f"line {i + 1}: key '{k}' is given twice, at lines {at[k]} and {i + 1}")
        at[k] = i + 1
        fm[k] = line.partition(":")[2].strip()
    if end is None:
        raise StaleHeader(path, _extract_region(), "front matter opened at line 1 but never closed with '---'")
    missing = [k for k in REQUIRED_KEYS if k not in fm]
    if missing:
        raise StaleHeader(path, _extract_region(end + 1), f"missing required key(s): {', '.join(missing)}")
    if fm["slug"] != slug:
        raise StaleHeader(path, _extract_region(end + 1),
                          f"front matter slug '{fm['slug']}' != folder name '{slug}'")
    # The tree-free types, graded here with no tree; `collect` grades the tree-bound ones.
    for key, value in fm.items():
        refusal = check_front_matter_value(key, value, None, None)
        if refusal:
            raise StaleHeader(path, _extract_region(end + 1), refusal)
    return fm


def check_front_matter(key: str, readme: str, legacy) -> str:
    """The one grader of a front-matter KEY (TOOL-dTotalRecall-43 S20): `unknown` for a key
    `FRONT_MATTER_KEYS` does not name, `derived` for a key of `DERIVED_KEYS` on a README outside the
    legacy population `legacy` (`read_typed_derived_paths`' set), else "". `legacy` None is that
    population unarmed, where every typed derived key is read and none is refused. Called by
    `parse_front_matter`, `collect` and `cmd_print_front_matter_findings`, so the legacy exception
    holds identically in all three."""
    if key not in FRONT_MATTER_KEYS:
        return "unknown"
    if key in DERIVED_KEYS and legacy is not None and readme not in legacy:
        return "derived"
    return ""


def check_front_matter_value(key: str, value: str, conf: dict | None, grammar, root=None) -> str:
    """The refusal of `value` under `key`'s declared type, or "" (TOOL-dTotalRecall-4 S2).

    With `conf` and `grammar` None only the tree-free types are graded; with the conf and
    `read_slug_grammar(root)` the tree-bound ones are too. `root` is the tree the id tokens are
    matched for, `build_id_token_re`'s own argument. A `slug` is the folder name, which the parser
    compares; an empty value is admitted wherever the key is optional or a list.
    """
    _role, kind, _required = FRONT_MATTER_KEYS[key]
    say = f"{key} '{value}' is not a {kind} value"
    if kind == "date":
        try:
            ok = bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value)) and bool(datetime.date.fromisoformat(value))
        except ValueError:
            ok = False
        return "" if ok else f"{say}: an ISO calendar date, YYYY-MM-DD"
    if kind == "tags":
        return "" if not re.search(r"[,\[\](){}]", value) else f"{say}: tokens holding no comma or bracket"
    if kind == "word":
        return "" if re.fullmatch(r"[A-Za-z0-9._-]+", value) else f"{say}: one token of [A-Za-z0-9._-]"
    if kind == "grammar":
        import id_grammar  # noqa: PLC0415 — deferred exactly as read_slug_grammar's is
        try:
            id_grammar.parse_slug_grammar(value, key)
        except id_grammar.ConfError as exc:
            return f"{say}: {exc}"
        return ""
    if kind == "path":
        rel = value.replace("\\", "/")
        ok = bool(rel) and not rel.startswith("/") and ".." not in rel.split("/")
        return "" if ok else f"{say}: a relative path holding no '..' segment"
    if kind == "count":
        ok = value.isascii() and value.isdigit() and int(value) > 0
        return "" if ok else f"{say}: a positive whole number"
    if kind == "status":
        return "" if value in STATUS_TOKENS else f"{say}: one of {' '.join(STATUS_TOKENS)}"
    if kind not in TREE_BOUND_TYPES or conf is None or grammar is None:
        return ""
    if kind in ("ids", "id-ranges"):
        alt = _id_alternation(conf)
        if kind == "ids":
            one = build_id_token_re(alt, root)
            bad = [t for t in value.split() if not one.match(t)]
        else:
            bad = _expand_ids(value, alt, root)[1]
        return "" if not bad else f"{say}: '{bad[0]}' is no id of the declared families"
    if kind == "slugs":
        bad = [t for t in value.split() if not grammar.BUILD_SLUG_RE.match(t)]
        return "" if not bad else f"{say}: '{bad[0]}' is no build slug, `{grammar.BUILD_SLUG_RE.pattern}`"
    enum = (set(conf.get("DISCIPLINES", "").split()) if kind == "streams" else
            {p.split(":", 1)[1] for p in conf.get("FAMILIES", "").split() if ":" in p})
    bad = [m.strip() for m in value.split("+") if enum and m.strip() not in enum]
    name = "DISCIPLINES enum" if kind == "streams" else "FAMILIES set"
    # The words the two enum checks this replaced printed, which the example-family arms read.
    return "" if not bad else f"{key} value '{bad[0]}' is outside the {name}, the {kind} type"


def _parse_order(header: str, path: str):
    """The build-order verb, or None. A value that LOOKS like the verb but does not conform REFUSES.

    Dropping a malformed value silently would be worse than the misread it replaces: the unit would
    simply render as unordered, and an author who typed a bad value would see a plausible build order
    with their unit missing from it.
    """
    # ORDER MATTERS HERE, and the first draft got it wrong: the duplicate check sat BELOW the
    # early return, so a header whose FIRST occurrence was well-formed never reached it. The refusal
    # existed, read correctly, and was unreachable. Caught by running it rather than by reading it.
    if len(ORDER_LOOSE_RE.findall(header)) > 1:
        raise Problem(f"{path}: status header carries the `order` verb more than once, so which step "
                      f"this unit occupies has two answers")
    ok = ORDER_RE.search(header)
    if ok:
        return int(ok.group(1))
    loose = ORDER_LOOSE_RE.search(header)
    if loose:
        raise Problem(f"{path}: status header carries `order {loose.group(1)}`, which is not a "
                      f"positive integer followed by a field separator or the end of the header")
    return None


def _read_backlog_verbs(header: str, path: str, alt: str) -> dict:
    try:
        return backlog.read_header_verbs(header, path, lambda rest: _expand_ids(rest, alt))
    except backlog.Problem as exc:
        raise Problem(str(exc)) from None


def parse_spec(path: str, alt: str = "(?!)") -> dict | None:
    """`parse_spec_text` over the file at `path`. The working-tree binding, and the only one the
    render path uses."""
    return parse_spec_text(read_text(path), path, alt)


def parse_spec_text(text: str, path: str, alt: str = "(?!)") -> dict | None:
    """Return the unit record, or None when the text carries no parseable status header.

    SPLIT FROM `parse_spec` by TOOL-dDerivedDocket-15, because a read pinned at a rev holds the
    spec's BYTES and has no file to hand a reader. One parser with two bindings, so a pinned grade
    and a working-tree grade cannot disagree about what a status header says.

    A grandfathered recording legitimately has none; check 12 already rejects a post-cutoff spec
    that is missing one, so this file never has to defend against a malformed header.

    `alt` is the caller's family alternation, used only to expand the two backlog verbs. It DEFAULTS
    TO A NEVER-MATCHING PATTERN rather than to this repo's families: a caller that did not pass one
    has no id grammar to offer, and admitting every token would be a grammar bound to the wrong tree
    — the shape whose empty classification reads exactly like a clean corpus.
    """
    unit = parse_spec_head(list(unfenced(text))[:5], path, alt)
    if unit is None:
        return None
    # The build-order render's two inputs (TOOL-dGroundRules-25 S37, S38): the Files touched
    # words and each `New arm:` suite path (TOOL-dWellOiledMachine-93 S3), None where the sub-head is
    # absent, an unknown write set (TOOL-dGroundRules-32 S13), and the `consumes-from` targets, read
    # through the one edge read (S17). The `spec-head` leg reader is the one join, so a leg row and this
    # text read one write set.
    head = design_lib.extract_spec_head(text)
    unit["writes"], unit["consumes"] = head["writes"], head["consumes"]
    return unit


def parse_spec_head(lines: list, path: str, alt: str = "(?!)") -> dict | None:
    """The unit record of `parse_spec_text` but its `writes` and `consumes`, from a spec's first five
    unfenced `lines` alone (TOOL-dTotalRecall-23 S4), or None when they carry no parseable status header.
    `collect` reads it over the `spec-head` leg row, `parse_spec_text` over its own text, so a row and a
    text cannot parse a header two ways."""
    body = lines[:5]
    hdr = None
    for line in body:
        m = HDR_RE.match(line)
        if m:
            hdr = m
            break
    if hdr is None:
        return None
    unit_id, title = os.path.basename(path)[:-3], ""
    for line in body:
        m = H1_RE.match(line)
        if m:
            unit_id, title = m.group("id"), m.group("title")
            break
    return {
        "path": path,
        "id": unit_id,
        "title": title,
        "status": hdr.group("token"),
        "rev": hdr.group("rev"),
        "date": hdr.group("date"),
        # PERMITTED, never required (fork 5). HDR_RE has no end anchor, so a header carrying this
        # verb parses identically with or without it and no landed spec goes retroactively red.
        "order": _parse_order(hdr.string, path),
        # The two BACKLOG verbs, on the same terms as `order` and refusing on the same grounds. The
        # reader is `backlog.py`'s, and the range expansion is this module's own `_expand_ids`,
        # passed IN rather than imported there: the id alternation is derived from the caller's conf
        # and that module must not grow a second one. `backlog.Problem` is re-raised as this file's
        # own, because `collect()` is reached by --check and --write through one call site and an
        # unfamiliar exception class there would be a traceback rather than a named failure.
        **_read_backlog_verbs(hdr.string, path, alt),
        # Tier was captured by HDR_RE and discarded here, one line after the match. The roster now
        # renders it, which costs this key and one cell. It is MANDATORY in the header regex, so a
        # unit row always has a value and only the ORDER cell can be empty.
        "tier": hdr.group("tier"),
    }


def read_spec_unit(path: str, alt: str, head: dict) -> dict | None:
    """`parse_spec`'s unit record of the spec at `path` from its `spec-head` leg product `head`
    (TOOL-dTotalRecall-23 S4); an undecodable or unreadable spec is read by `parse_spec` as before."""
    if "head" not in head:
        return parse_spec(path, alt)
    unit = parse_spec_head(head["head"], path, alt)
    if unit is not None:
        unit["writes"], unit["consumes"] = head["writes"], head["consumes"]
    return unit


# ------------------------------------------------------------------------------ record -> spec bindings
def spec_ids(root: str, tracked: list, conf: dict) -> set:
    """The resolution set: ids DEFINED by a spec H1, one per file, at any depth under a build's spec/.

    Deliberately NOT the build README `ids:` roster. That roster is a reservation RANGE generated from
    citations anywhere, and it admits backlog and decision rows as if they were units — measured on
    this corpus, two thirds of its ids had no spec at all. Resolving a record against it would let a
    binding name something no spec ever defined.

    The predicate itself is `tree_lib.parse_spec_h1`, shared with `id_grammar.extract_records`
    so the two readers cannot disagree about which line defines an id (TOOL-aRepatriatedFork-40).
    """
    m = conf["MEMORY_ROOT"]
    fams = [p.split(":", 1)[1] for p in conf.get("FAMILIES", "").split() if ":" in p]
    sel = build_spec_path_re(m)
    out = set()
    for rel in tracked:
        if not sel.match(rel):
            continue
        text, _why = read_text_or_none(os.path.join(root, rel))
        if text is None:
            continue
        hit = parse_spec_h1(rel, text, m, fams)
        if hit:
            out.add(hit[1])
    return out


def read_spec_revs(root: str, tracked: list, conf: dict) -> dict:
    """`{spec id: header revision}`, an integer, over the files `spec_ids` walks (TOOL-dTrueNorth-5 S3).

    Through `parse_spec_text`, the parser the units table renders from, so this read and that table
    cannot disagree about a spec's revision. A file with no parseable status header carries none.
    """
    m = conf["MEMORY_ROOT"]
    alt = _id_alternation(conf)
    sel = build_spec_path_re(m)
    out: dict = {}
    for rel in tracked:
        if not sel.match(rel):
            continue
        text, _why = read_text_or_none(os.path.join(root, rel))
        if text is None:
            continue
        unit = parse_spec_text(text, rel, alt)
        if unit:
            out[unit["id"]] = max(out.get(unit["id"], 0), int(unit["rev"]))
    return out


def read_reviewed_paths(text: str) -> list | None:
    """The paths a record's `Reviewed:` line names, or None when its head holds no such line.

    THE one reader of the line (TOOL-dTrueNorth-13 S4): the first unfenced line opening `Reviewed: `
    before the record's first `## ` heading, in the form the review harness renders,
    `Reviewed: <path>@<blob>, ...`. THE WINDOW IS THE HEAD, NOT A LINE COUNT (TOOL-dTrueNorth-20 S17,
    superseding S4's twelve lines): the harness puts the title and a provenance paragraph first, and a
    tracked record holds the line at 15 or 16, so a count would grade a design-only audit's every id.
    Each comma-separated entry is cut at its last `@`; an entry with
    none is kept whole. Nothing is dropped, an empty entry included: the caller reads each path at
    HEAD, and a path it cannot read there owes every id a pin, so an unparseable entry grades toward
    the pin and never away from it.
    """
    for line in unfenced(text):
        if line.startswith("## "):
            break
        if line.startswith("Reviewed: "):
            return [entry.strip().rpartition("@")[0] or entry.strip()
                    for entry in line[len("Reviewed: "):].split(",")]
    return None


#: THE READER'S ONE SPELLING of the review harness's binding render (TOOL-dTrueNorth-20 S14): a harness
#: defining a function of this name wrote the audit pin, so one lacking it could not have. The literal
#: is pinned from the PRODUCER's side: an arm of the workflows kit's tier2-review suite reads this
#: constant out of this file and asserts the harness defines that function, so a rename reds the
#: producer's own suite before it strands this reader and exempts every unpinned record.
AUDIT_WRITER_MARK = "renderAuditBinding"


def derive_audit_writers(root: str, memory_root: str, rels, resolve=None) -> set | None:
    """The graded `spec-audit` records an OLDER review harness wrote, or None when none can be told.

    TOOL-dTrueNorth-14 S1. A run whose base predates the audit pin keeps running its own harness and
    writes unpinned records dated after SPEC_AUDIT_PIN_CUTOFF; merging main brings in the arm, which
    would then fail bytes nobody can re-run. No filename date tells that record from one the pinning
    harness wrote. The harness AT THE RECORD'S ADDING COMMIT does, because TOOL-dTrueNorth-5 landed
    `AUDIT_WRITER_MARK`'s function and both writers in one commit: a harness lacking it could not have
    pinned.

    The kit is `backlog.resolve_kit_dir`'s, or `resolve`'s, a stand-in a caller injects taking the same
    three arguments, the shape `read_landed_unclosed` takes (TOOL-dTrueNorth-20 S7), so the self-test
    reads its fixture's harness and never the machine's. Its answer, a path or a string in either
    separator, becomes the harness's path relative to the repository the kit sits in, POSIX, before
    any `<sha>:<path>` request (S8): a Windows resolver's absolute backslash path would otherwise read
    as `missing` at every commit. A kit that does not resolve, or sits in no repository, prints one
    `build-index: SKIP audit-writer test` line naming why and returns None, exempting nothing, which
    the Q row's `-` field reads.

    ONE adding-commit reader and ONE blob reader, `tree_lib.read_adding_commits` and
    `tree_lib.read_blobs_at` (S32, S33): one `git log` over the glob pathspec
    `<memory_root>/builds/*/reviews/**`, its argv constant whatever the records (TOOL-dTrueNorth-19 S1),
    a record keeping its OLDEST add, and one `git cat-file --batch` for the harness at each distinct
    adding commit. Either failing raises `Problem` (S2), never an empty set. A record is in the set only
    where that harness is a present text blob lacking the function. DENY BY DEFAULT for the rest (S3):
    a record with no adding commit, staged and not yet committed or outside the pathspec, is graded,
    since the tree's own harness is writing it; so is one whose adding commit holds no harness blob.
    With no record it makes no git call.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        found = (resolve or backlog.resolve_kit_dir)("workflows", "tier2-review.js", here)
    except LookupError as exc:
        print(f"build-index: SKIP audit-writer test — the workflows kit does not resolve, so no graded spec-audit "
              f"record is exempt as an older harness's: {exc}")
        return None
    kit = pathlib.Path(str(found).replace("\\", "/")).absolute()
    home = next((d for d in (kit, *kit.parents) if (d / ".git").exists()), None)
    if home is None:
        print(f"build-index: SKIP audit-writer test — the workflows kit at {kit.as_posix()} sits in no repository, "
              "so no adding commit's harness can be read and no graded spec-audit record is exempt")
        return None
    harness = (kit / "tier2-review.js").relative_to(home).as_posix()
    wanted = set(rels)
    if not wanted:
        return set()
    try:
        added = read_adding_commits(root, f":(glob){memory_root}/builds/*/reviews/**", wanted)
        shas = sorted(set(added.values()))
        blobs = read_blobs_at(root, [(sha, harness) for sha in shas])
    except OSError as exc:
        raise Problem(str(exc)) from None
    older = {sha for sha in shas if blobs.get((sha, harness)) is not None
             and AUDIT_WRITER_MARK not in blobs[(sha, harness)]}
    return {rel for rel, sha in added.items() if sha in older}


def cmd_latest_records(root: str, conf: dict, slug: str) -> int:
    """READ-ONLY (KICK-dKeptSession-13 S3): one `<kind> <path>` line for each base kind the build's bound
    records carry, `RECORD_KIND_TOKENS` less `TYPED_RECORD_KINDS`, each kind read through `resolve_kind` so a
    retired token counts as its alias, the newest of that kind by filename,
    sorted by kind. `read_bindings` runs over the build folder's tracked paths alone, and a typed kind is
    never printed, so a kind `TYPED_RECORD_KINDS` gains never lengthens the card's `records —` line
    (KICK-dKeptSession-44 S22). Exit 0, a build with no bound record printing nothing; 2 on a slug that
    is not one. WHAT THIS DOES NOT CHECK: that a record's content is current; the newest name is the
    newest date."""
    if not re.fullmatch(r"[A-Za-z0-9]+", slug or ""):
        print(f"build-index: --latest-records takes a build slug, [A-Za-z0-9]+, and was given {slug!r}",
              file=sys.stderr)
        return 2
    folder = f"{conf['MEMORY_ROOT']}/builds/{slug}/"
    tracked = [p for p in run("git", "ls-files", "--", folder, cwd=root).split("\n") if p]
    newest: dict = {}
    base = set(RECORD_KIND_TOKENS) - set(TYPED_RECORD_KINDS)
    for rel, rec in read_bindings(root, tracked, conf).items():
        kind = resolve_kind(rec["kind"]) if rec["state"] == "bound" else None
        if kind in base and (kind not in newest or os.path.basename(rel) > os.path.basename(newest[kind])):
            newest[kind] = rel
    for kind in sorted(newest):
        print(f"{kind} {newest[kind]}")
    return 0


def cmd_units(root: str, conf: dict) -> int:
    """READ-ONLY (TOOL-dWellOiledMachine-54 §8 F5): over `collect`, one `<slug> · <unit id> · <status> · <order>`
    line per unit, its derived status and its header `order` (`-` where it carries none), and per build one
    `<slug> · opened · <date>` line, its README's `opened:`, and one `<slug> · stream · <name> · <unit id> ·
    <order>` line per unit of its newest stream-plan record (TOOL-dTotalRecall-25) that `check_stream_plan`
    finds no red in, so the runtime kit's discovery reads every build from one process. A build whose
    README is a filing home is not a build and prints nothing. WHAT THIS DOES NOT CHECK: a plan's units
    against the build's `ids:`, the stream-plan grade's own job."""
    import tomllib  # noqa: PLC0415 — read only where a plan is parsed
    import contextlib  # noqa: PLC0415
    import record_kinds   # the kind grader beside this file; it imports this module, so never at the top
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    with contextlib.redirect_stdout(sys.stderr):   # collect's own notes are no unit line
        builds = collect(root, conf)
    for b in builds:
        slug = b["slug"]
        print(f"{slug} · opened · {b['fm'].get('opened') or '-'}")
        for u in b["units"]:
            print(f"{slug} · {u['id']} · {u.get('status') or '-'} · {u.get('order') or '-'}")
        plans = sorted((p for p in b["docs"] if re.search(r"/build/[^/]*-stream-plan-[0-9]+\.md$", p)),
                       key=os.path.basename)
        text = read_text_or_none(os.path.join(root, plans[-1]))[0] if plans else None
        fence = record_kinds.TOML_FENCE_RE.search(text) if text else None
        if fence is None or record_kinds.check_stream_plan(text):
            continue
        for stream in tomllib.loads(fence.group(1))["stream"]:
            for unit in stream["units"]:
                print(f"{slug} · stream · {stream['name']} · {unit['id']} · {unit['order']}")
    return 0


def cmd_print_bindings(root: str, conf: dict, resolve=None) -> int:
    """READ-ONLY. Classifies and prints; writes nothing, and exits 0, or 2 on a malformed
    `SPEC_AUDIT_PIN_CUTOFF` (TOOL-dTrueNorth-16 S28). Beside its A, U, S, B and N rows it prints a `P`
    row per graded `PINNED_RECORD_KINDS` id owing an `@rev-N` pin or pinning past its header, and one `Q` row,
    `Q<TAB><graded><TAB><cutoff, or off><TAB><exempt, or ->`, the four-field shape TOOL-dTrueNorth-14
    gives it: the graded records, the cutoff and the records an older harness wrote. Where the
    workflows kit does not resolve, a `build-index: SKIP audit-writer test` line naming why prints
    beside the `-` field (TOOL-dTrueNorth-20 S7). `resolve` is `derive_audit_writers`' stand-in.

    A git read the audit pin needs and cannot make raises `Problem`, which `main` exits 2 on.
    It is the retrofit's own checklist AND the predicate the gate reads, so a seed list and a gate
    that disagree is structurally impossible here.
    """
    m = conf["MEMORY_ROOT"]
    # TOOL-dTrueNorth-5 S3 — THE AUDIT PIN'S CUTOFF, read before any row so a malformed value prints
    # one line and no partial population: exit 2, which check 21 reds as a parse that did not complete.
    cutoff = (conf.get("SPEC_AUDIT_PIN_CUTOFF") or "").strip()
    if cutoff:
        try:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", cutoff):
                raise ValueError(cutoff)
            datetime.date.fromisoformat(cutoff)
        except ValueError:
            print(f"build-index: SPEC_AUDIT_PIN_CUTOFF={cutoff!r} is neither blank nor an ISO YYYY-MM-DD "
                  f"date, so no spec-audit record's pin can be graded")
            return 2
    tracked = [p for p in run("git", "ls-files", cwd=root).split("\n") if p]
    # TOOL-dTotalRecall-4 S7 — a design-only build's README `ids:` defines its units beside the spec H1s.
    defined = derive_defined_ids(root, tracked, conf)
    binds = read_bindings(root, tracked, conf, counts=LEG_COUNTS.setdefault("unfenced-head", {}))
    revs = read_spec_revs(root, tracked, conf) if cutoff else {}
    # TOOL-dTrueNorth-13 S4 — WHICH ids of a graded record owe a pin. A graded record is a spec-audit
    # record dated on or after the cutoff, or undated, because unparseable is not old (the rule check
    # 21's population filter states). One with no `Reviewed:` line owes a pin for every id, as before.
    # One with that line owes a pin only for an id the H1 of a spec file it names defines, every path
    # read at HEAD in ONE batch, so a design document audited alone owes none — UNLESS any path it
    # names has no blob at HEAD: a path the grading cannot read cannot show that the record reviewed
    # no spec, so then every id owes a pin, exactly as with no line. `owed` maps a record to the ids
    # owing one; a graded record absent from it owes for every id.
    graded_rels = set()
    for rel, rec in binds.items():
        if cutoff and rec["state"] == "bound" and rec["kind"] in PINNED_RECORD_KINDS:
            dated = re.match(r"(\d{4}-\d{2}-\d{2})-", os.path.basename(rel))
            if not dated or dated.group(1) >= cutoff:
                graded_rels.add(rel)
    named = {}
    for rel in sorted(graded_rels):
        text, _why = read_text_or_none(os.path.join(root, rel))
        paths = read_reviewed_paths(text) if text is not None else None
        if paths is not None:
            named[rel] = paths
    at_head = read_blobs_at_rev(root, "HEAD", sorted({p for ps in named.values() for p in ps}))
    fams = [p.split(":", 1)[1] for p in conf.get("FAMILIES", "").split() if ":" in p]
    owed: dict = {}
    for rel, paths in named.items():
        if any(at_head.get(p) is None for p in paths):
            continue
        owed[rel] = {hit[1] for hit in (parse_spec_h1(p, at_head[p], m, fams) for p in paths) if hit}
    # TOOL-dTrueNorth-14 S2 — a graded record an older harness wrote prints no P row: its run could
    # not have pinned it. It is still counted graded, and the Q row's fourth field counts it again as
    # exempt, or reads `-` where the workflows kit does not resolve and so nothing is exempt.
    writers = derive_audit_writers(root, m, graded_rels, resolve)
    graded = 0
    unbound = 0
    for rel in sorted(binds):
        rec = binds[rel]
        if rec["state"] in ("absent", "malformed"):
            print(f"A\t{rel}\t{rec['why']}")
            continue
        if rec["state"] == "unbound":
            unbound += 1
            # One U row per unbound record, so check 21's pin branch can drop a record its
            # population filter exempts before it counts. N stays the liveness row and the total.
            # TOOL-aRepatriatedFork-32.
            print(f"U\t{rel}")
        # One S row per BOUND record, carrying the resolved SET. A conformant record is not a
        # finding, so the A/B/N rows say nothing about it — and check 21's filename-vs-header
        # branch needs exactly this set to test membership against. Without it that branch would
        # have to parse every record a second time, which is the two-answers class in the one
        # place this build exists to remove it.
        if rec["state"] == "bound":
            print(f"S\t{rel}\t{rec['kind']}\t{' '.join(rec['ids'])}")
        # TOOL-dTrueNorth-5 S3 — the P rows: per id of a graded spec-audit record, an id carrying no
        # `@rev-N` pin, or a pin above its spec's header revision, which would read as audited at every
        # revision to come. Graded: dated on or after the cutoff, or undated, because unparseable is
        # not old (the rule check 21's population filter states). An id no spec defines has no header
        # to compare, and its B row below already names it. An id the record owes no pin for (S4
        # above) prints no unpinned row; a pin it carries anyway is still held to its header. A record
        # an older harness wrote (TOOL-dTrueNorth-14) prints no P row of either kind.
        if rel in graded_rels:
            graded += 1
            for i in ([] if writers and rel in writers else dict.fromkeys(rec["ids"])):
                pin = (rec.get("pins") or {}).get(i)
                if pin is None:
                    if rel not in owed or i in owed[rel]:
                        print(f"P\t{rel}\t{i} carries no @rev-N pin")
                elif i in revs and pin > revs[i]:
                    print(f"P\t{rel}\t{i}@rev-{pin} pins a revision its spec has not reached, "
                          f"header rev-{revs[i]}")
        for tok in rec["bad"]:
            print(f"B\t{rel}\t{tok} is not a family-qualified id or range")
        for i in rec["ids"] + rec["commissions"]:
            if i not in defined:
                print(f"B\t{rel}\t{i} is named but no spec H1 in this tree defines it")
    # The audit pin's LIVENESS row, on every run: how many records the P branch graded and from what
    # cutoff, so a population of zero is announced rather than read as a clean corpus, and how many of
    # them an older harness wrote: `Q<TAB><graded><TAB><cutoff, or off><TAB><exempt, or ->`.
    print(f"Q\t{graded}\t{cutoff or 'off'}\t{'-' if writers is None else len(writers)}")
    print(f"N\t{unbound}")
    return 0


#: The `status:` value both scaffolds write, `render_new_build_readme` and `render_placed_build_readme`,
#: each reading it here, so the value written and the value retired are one spelling (TOOL-dSteadyHold-3). Beside a parseable spec header it is retired, never refused: `derive_status`
#: derives past it and `remove_front_matter_status` takes the line out under `plan`. Any other typed
#: value there is an author's declaration contradicting the specs, and stays a refusal.
SCAFFOLD_STATUS = "OPEN"


def derive_status(units: list, fm: dict, readme: str) -> str:
    parsed = [u for u in units if u]
    if not parsed:
        if "status" not in fm:
            raise Problem(
                f"{readme}: no spec under this build carries a parseable **Status:** header, so the "
                f"build status cannot be derived — declare it explicitly with a 'status:' front-matter key"
            )
        return fm["status"]
    if "status" in fm and fm["status"] != SCAFFOLD_STATUS:
        raise Problem(
            f"{readme}: front matter declares 'status: {fm['status']}' but {len(parsed)} spec(s) "
            f"carry a status header — the build status is DERIVED from them, and two answers to one "
            f"question is exactly the drift this index removes. Delete the 'status:' key."
        )
    seen = {u["status"] for u in parsed}
    for token in PRECEDENCE:
        if token in seen:
            return token
    return "WONTDO" if seen == {"WONTDO"} else "CLOSED"


# ----------------------------------------------------------------------------------- roster scanning
def _roster_sort_key(i: str):
    """Family, then NUMERIC sequence. Lexical order puts `-10` before `-2`, which reads as data loss
    to anyone scanning the rendered list for the newest id."""
    return (i.split("-", 1)[0], int(i.rsplit("-", 1)[1]))


def rosters(root: str, tracked: list, m: str, families: set,
            skip_backlog: bool = False) -> dict:
    """slug -> sorted ids belonging to that build, from the id's own slug component.

    An id spells its build: family-slug-sequence. So a build's roster needs no side table and no
    anchor grammar — only the declared family alternation, which this module already loads. The
    sequence must be all DIGITS: revision-suffixed anchors (`-6q`) are amendments to a decision, not
    ids of their own, and admitting them multiplied one build's roster from 8 to 38.

    THE READ SET EXCLUDES THIS FIELD'S OWN OUTPUTS. A build's README is skipped for its OWN slug, and
    the generated index and shards are skipped entirely, because all three are rendered FROM the
    value being derived. A derivation that reads its own output cannot correct a wrong value — it
    republishes it forever, and every gate agrees, because a fresh render reproduces it exactly. That
    is the defect this change exists to remove, so it must not be reintroduced by the fix.

    Each file's ids are its `roster-ids` leg row where the index holds its unchanged blob
    (TOOL-dLightToll-2 S3), only when `families` gives the pattern the rows are keyed on: a caller with
    other families, or a `root` whose conf gives no pattern, is answered by a scan of each file.
    """
    id_re = build_roster_id_re(families)
    paths = []
    for p in tracked:
        if p == f"{m}/LIVE.md" or p.startswith(f"{m}/ledger/"):
            continue
        # UNDER `builds` THE FAMILY VIEWS JOIN THAT OUTPUT SET, and under `shards` they must not.
        # The family shards are an INPUT in that mode — a roster legitimately names an id that
        # appears in its shard and nowhere else — so an UNCONDITIONAL skip here would move rosters
        # in every shards adopter on upgrade, for a mode they have not adopted. Measured on this
        # corpus when the unconditional form was tried: 31 of 107 rosters changed.
        if skip_backlog and p.startswith(f"{m}/backlog/"):
            continue
        paths.append(p)
    try:
        stored = derive_roster_params(root)[0]
    except (OSError, ValueError):
        stored = None
    if stored == id_re.pattern:
        rows, got = read_rows_at(root, paths, "roster-ids")
        add_leg_counts(LEG_COUNTS.setdefault("roster-ids", {}), got)
    else:
        rows = {p: extract_roster_row(read_text_or_none(os.path.join(root, p))[0], id_re) for p in paths}
    out: dict = {}
    for p in paths:
        # A roster is built from ids in PROSE, so a file that is not text cannot contribute one: its
        # product holds no `ids`, and neither does an unreadable file's.
        for slug, ids in rows[p].get("ids", {}).items():
            if p != f"{m}/builds/{slug}/README.md":
                out.setdefault(slug, set()).update(ids)
    return {s: sorted(v, key=_roster_sort_key) for s, v in out.items()}


def build_roster_id_re(families: set):
    """`tree_lib.build_roster_re` over the declared families, its refusal a Problem with the same words.

    ONE builder for `rosters()`, its leg rows and `check_staged_render()` (TOOL-aTrimmedHook-1), so the
    classifier that decides whether a staged edit can move a roster and the renderer that builds one
    cannot read two grammars.
    """
    import id_grammar  # noqa: PLC0415 — deferred exactly as read_slug_grammar's is
    try:
        return build_roster_re(families)
    except (ValueError, id_grammar.ConfError) as exc:
        raise Problem(str(exc)) from None


def check_index_input(rel: str, m: str, kit: str | None, carries: str | None = None) -> bool:
    """True when the renderer reads `rel` other than through its prose ids, or writes it.

    TOOL-aTrimmedHook-1. The STRUCTURAL half of the staged classifier: a staged edit to any of these
    renders, whatever it says. A build's README and BACKLOG.md; anything under a build's spec, build,
    prompts or reviews folder, whose headers, bindings and FILENAMES are read; LIVE.md, ledger/ and
    backlog/, which are outputs or, under `shards`, inputs; project/, which holds the stale-header
    waiver; the conf; and this kit's own directory, whose grammar files the views read. Every other
    memory file reaches the render only through the ids its prose cites, which the id comparison in
    `check_staged_render()` decides. The selftest's parity arm asserts every artifact `plan()` writes
    is in this set, so an output added later cannot land outside it unnoticed.

    `carries` is the repo-relative path of the carries checker, passed only while `CARRIES_KEY` is
    set (TOOL-dTrueNorth-3 S6): the coverage region renders from that checker's join, so a staged
    change to it moves the region however few ids it cites.
    """
    if rel == ".memory-tree.conf":
        return True
    if carries and rel == carries:
        return True
    if kit and (rel == kit or rel.startswith(kit + "/")):
        return True
    if rel == f"{m}/LIVE.md":
        return True
    if any(rel.startswith(f"{m}/{d}/") for d in ("ledger", "backlog", "project")):
        return True
    pre = f"{m}/builds/"
    if not rel.startswith(pre):
        return False
    parts = rel[len(pre):].split("/")
    if len(parts) == 2:
        return parts[1] in ("README.md", "BACKLOG.md")
    return len(parts) >= 3 and parts[1] in RECORD_KINDS


def build_blob_request(paths: list) -> bytes:
    """The `git cat-file --batch` request for each path's HEAD and index blobs.

    Encoded with `surrogateescape`, the error handler the name-status output was DECODED with, so a
    path holding a byte that is not UTF-8 round-trips instead of raising (TOOL-aTrimmedHook-7).
    """
    return "".join(f"HEAD:{p}\n:{p}\n" for p in paths).encode("utf-8", "surrogateescape")


def resolve_render_inputs(root: str, conf: dict, here: str | None = None) -> tuple:
    """`(kit, carries)`: this kit's directory relative to `root`, None when it sits outside the
    repository, and the carries checker's repo-relative path while `CARRIES_KEY` is set, else None —
    the two `check_index_input` takes, derived once for `check_staged_render` and the staged triggers
    of `--check-coverage` and `--check-asbuilt` (TOOL-dTrueNorth-16 S21)."""
    # `here` is the kit's directory; a caller passes it only to place a fixture's kit under its root.
    here = here or os.path.dirname(os.path.abspath(__file__))
    try:
        kit = os.path.relpath(here, root).replace(os.sep, "/")
    except ValueError:
        # Another Windows drive: the kit is outside this repository, the answer the branch below gives
        # (TOOL-aTrimmedHook-7). It must never become a traceback the leg reports as drift.
        kit = None
    if kit is not None and (kit == ".." or kit.startswith("../") or os.path.isabs(kit)):
        kit = None
    # THE CARRIES CHECKER, in the kit directory's parent, is a render input while its key is set
    # (TOOL-dTrueNorth-3 S6), so it joins the pathspec and the structural set together.
    carries = None
    if kit and (conf.get(CARRIES_KEY) or "").strip():
        carries = "/".join(p for p in (os.path.dirname(kit), CARRIES_CHECKER) if p)
    return kit, carries


def read_staged_paths(root: str) -> list | None:
    """Every path the index stages, a rename split into its two paths, or None when git cannot list
    them, which a caller reads as "run": a wrong hold is the costly direction. It reads the index the
    hook was handed, as `check_staged_render` does (TOOL-aTrimmedHook-4)."""
    env = _build_git_env()
    if os.environ.get("GIT_INDEX_FILE"):
        env["GIT_INDEX_FILE"] = os.environ["GIT_INDEX_FILE"]
    try:
        out = subprocess.run(["git", "diff", "--cached", "--name-only", "--no-renames", "-z"], cwd=root,
                             capture_output=True, check=True, env=env).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    return [rel for rel in out.decode("utf-8", "surrogateescape").split("\0") if rel]


def build_render_pathspec(m: str, kit: str | None, carries: str | None, llu: str) -> list:
    """What the render reads, as a git pathspec: the memory root, the conf, the kit and the carries
    checker. `[]` under `LIVE_LANDED_UNCLOSED`, meaning the whole tree, because the Landed-unclosed
    column then reads tracked product source. One definition for `check_staged_render` and
    `check_staged_write` (TOOL-aTrimmedWait-3 S3)."""
    if llu:
        return []
    return [m + "/", ".memory-tree.conf"] + ([kit + "/"] if kit else []) + ([carries] if carries else [])


def check_staged_write(root: str, conf: dict) -> tuple:
    """`(ok, why)` for `--write-staged`: may the hook's render be staged into the commit at all?

    TOOL-aTrimmedWait-3 S2, before anything renders. The switch, the policy key `memory.staged-render`
    at the landed revision (TOOL-aTrimmedWait-10 S2), where every answer but `on` declines; then the
    index git handed the hook, which must be the repository's own or its `.lock` (a partial commit's
    `next-index` diverges from the real index); then no unstaged change under the render's pathspec,
    so the worktree the renderer reads IS what the commit carries.
    """
    try:
        value = read_policy_value("memory.staged-render", root)
    except LookupError:
        return False, "no policy kit resolves beside this kit, so memory.staged-render reads off"
    except ValueError as exc:
        return False, str(exc)
    if value != "on":
        return False, f"memory.staged-render reads {value}, so the hook does not render"
    env = _build_git_env()
    hook_index = os.environ.get("GIT_INDEX_FILE")
    if hook_index:
        # Asked with no GIT_INDEX_FILE: git answers this question with that very path when it is set, and the
        # kit keeps it where GOV_HOOK_INDEX names it, so the index would be compared with itself
        # (TOOL-aSingleRefusal-5 S1).
        try:
            own = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-path", "index"],
                                 cwd=root, capture_output=True, text=True, encoding="utf-8", check=True,
                                 env={k: v for k, v in env.items() if k != "GIT_INDEX_FILE"}).stdout.strip()
        except (OSError, subprocess.CalledProcessError) as exc:
            return False, f"git could not name this repository's index ({exc})"
        # "The same file", so `realpath` over `abspath`: git prints the long form of a path a Windows
        # %TEMP% spells as a short name (`DAILY-~1`), and abspath alone declined the repository's own index.
        allowed = {os.path.normcase(os.path.realpath(p)) for p in (own, own + ".lock")}
        if os.path.normcase(os.path.realpath(hook_index)) not in allowed:
            return False, (f"the hook's index {hook_index} is neither {own} nor its .lock, "
                           f"so a staged render would not reach the commit as it reaches the index")
        env["GIT_INDEX_FILE"] = hook_index
    kit, carries = resolve_render_inputs(root, conf)
    specs = build_render_pathspec(conf["MEMORY_ROOT"], kit, carries,
                                  (conf.get("LIVE_LANDED_UNCLOSED") or "").strip())
    try:
        out = subprocess.run(["git", "diff", "--name-only", "--no-renames", "-z"] + (["--", *specs] if specs else []),
                             cwd=root, capture_output=True, check=True, env=env).stdout
    except (OSError, subprocess.CalledProcessError) as exc:
        return False, f"git could not list the unstaged render inputs ({exc})"
    unstaged = [p for p in out.decode("utf-8", "surrogateescape").split("\0") if p]
    if unstaged:
        return False, (f"{len(unstaged)} render input(s) carry an unstaged change, so the render would not "
                       f"be what the commit carries: {' '.join(unstaged[:5])}")
    return True, ""


def derive_moved_artifacts(root: str, artifacts: dict) -> list:
    """The repo-relative paths in `artifacts` whose file is missing or whose BYTES differ from the
    rendered text's UTF-8 encoding, the bytes `write_text` writes. Never `read_text`, which folds CRLF:
    a CRLF file equal in text would read unmoved where `--write` rewrites it (TOOL-aTrimmedWait-3 S4)."""
    moved = []
    for rel, text in sorted(artifacts.items()):
        try:
            with open(os.path.join(root, rel), "rb") as fh:
                if fh.read() == text.encode("utf-8"):
                    continue
        except OSError:
            pass
        moved.append(rel)
    return moved


def check_staged_render(root: str, conf: dict, here: str | None = None) -> tuple:
    """`(render, reason)` for `--check --staged`: can anything the INDEX stages move the render?

    TOOL-aTrimmedHook-1. The roster reads ids out of the prose of EVERY tracked memory file, so a path
    list cannot answer this: a staged RUN.md that cites a new id moves a README's `ids:` line. Two git
    spawns decide it. The staged set, with renames split into an add and a delete; then ONE
    `cat-file --batch` for each modified non-structural file's HEAD and index blobs. A render is owed
    when a path is added or deleted (the record set and its filename dates move), when a path is
    structural by `check_index_input()`, or when a file's roster id SET differs between the blobs. A
    roster is a union over files keyed by each id's own slug, so if no file's contribution changes, no
    roster does. Any git or decode failure answers "render": a wrong skip is the costly direction.

    WHAT IT DOES NOT CHECK. The renderer reads the WORKTREE and this reads the index, so an unstaged
    edit can still move a render either way, as it could before. A HEAD already drifted by a
    `--no-verify` commit is invisible to a skip. Both are the push boundary's, where the render is full.
    """
    m = conf["MEMORY_ROOT"]
    kit, carries = resolve_render_inputs(root, conf, here)
    # THE INDEX THE HOOK WAS HANDED (TOOL-aTrimmedHook-4). `_build_git_env()` drops GIT_INDEX_FILE,
    # because an inherited pointer names a different tree, unless GOV_HOOK_INDEX names the same path.
    # Here the staged set IS that index: under `git commit -a`, `commit <paths>` or `commit -i` git
    # hands the hook a temporary one, and the hygiene shell that decides this function runs at all reads
    # it through its own `git diff --cached`. Carrying it keeps the two readers on one index.
    env = _build_git_env()
    if os.environ.get("GIT_INDEX_FILE"):
        env["GIT_INDEX_FILE"] = os.environ["GIT_INDEX_FILE"]
    # UNDER LIVE_LANDED_UNCLOSED THE RENDER READS PRODUCT SOURCE (TOOL-aTrimmedHook-5): LIVE.md's
    # Landed-unclosed column comes from the drift-audit kit's grep over tracked source, its conf and its
    # kit. So with the key on, the staged set is read WHOLE and any path outside this function's own
    # pathspec answers "render". Read as `read_landed_unclosed` reads it, except that a value outside
    # blank and `1` counts as on: a render is the safe answer, and the render refuses that value.
    llu = (conf.get("LIVE_LANDED_UNCLOSED") or "").strip()
    specs = build_render_pathspec(m, kit, carries, llu)
    cmd = ["git", "diff", "--cached", "--name-status", "--no-renames", "-z"]
    if specs:
        cmd += ["--", *specs]
    try:
        out = subprocess.run(cmd, cwd=root, capture_output=True, check=True, env=env).stdout
    except (OSError, subprocess.CalledProcessError) as exc:
        return True, f"git could not list the staged set ({exc})"
    fields = out.decode("utf-8", "surrogateescape").split("\0")
    # TOOL-aLightenedLoop-1 S3 — a modified record under a build's `build/` folder is ADMITTED: it is
    # structural as before, but renders only when its binding head or its cited ids move. Never a
    # deviation record, whose body the as-built view reads, and never a file in a folder a DESIGN_*
    # key names, whose siblings the view, the design record or the nodes deriver read. `first` is the
    # reason today's loop returned first, so a render still owed prints today's reason byte for byte.
    design_dirs = {posixpath.dirname(str(conf.get(k) or "").strip())
                   for k in ("DESIGN_RECORD", "DESIGN_VIEW", "DESIGN_NODES") if str(conf.get(k) or "").strip()}
    pre = f"{m}/builds/"
    modified, admitted, first = [], set(), None
    for k in range(0, len(fields) - 1, 2):
        st, rel = fields[k], fields[k + 1]
        if llu and not (rel.startswith(m + "/") or rel == ".memory-tree.conf"
                        or (kit and rel.startswith(kit + "/"))):
            return True, first or (f"{rel} is staged outside the memory root while LIVE_LANDED_UNCLOSED is on, "
                                   f"and the Landed-unclosed column reads tracked product source")
        if not st.startswith("M"):
            return True, first or f"{rel} is staged as {st}, and an added or deleted path moves the record set"
        if check_index_input(rel, m, kit, carries):
            parts = rel[len(pre):].split("/") if rel.startswith(pre) else []
            if not (len(parts) >= 3 and parts[1] == "build"
                    and not fnmatch.fnmatchcase(parts[-1], "*-deviation-*.md")
                    and posixpath.dirname(rel) not in design_dirs):
                return True, first or f"{rel} is a build-index input or output"
            first = first or f"{rel} is a build-index input or output"
            admitted.add(rel)
        modified.append(rel)
    if not modified:
        return False, "nothing is staged under the memory root, the conf or the kit"
    families = {pair.split(":")[1] for pair in conf["FAMILIES"].split() if ":" in pair}
    id_re = build_roster_id_re(families)
    req = build_blob_request(modified)
    try:
        cat = subprocess.run(["git", "cat-file", "--batch"], cwd=root, input=req,
                             capture_output=True, check=True, env=env).stdout
        blobs, pos = [], 0
        for _n in range(2 * len(modified)):
            nl = cat.index(b"\n", pos)
            head = cat[pos:nl].split()
            pos = nl + 1
            if len(head) != 3 or head[1] != b"blob":
                blobs.append(None)
                continue
            size = int(head[2])
            blobs.append(cat[pos:pos + size])
            pos += size + 1
    except (OSError, subprocess.CalledProcessError, ValueError) as exc:
        return True, first or f"git could not read the staged blobs ({exc})"
    for k, rel in enumerate(modified):
        old, new = blobs[2 * k], blobs[2 * k + 1]
        if old is None or new is None:
            return True, first or f"{rel} has no readable blob at HEAD or in the index"
        try:
            old, new = old.decode("utf-8").replace("\r\n", "\n"), new.decode("utf-8").replace("\r\n", "\n")
            was = {i for i, _s in extract_roster_ids(old, id_re)}
            now = {i for i, _s in extract_roster_ids(new, id_re)}
        except UnicodeDecodeError:
            return True, first or f"{rel} does not decode as text, so the ids it cites cannot be compared"
        if rel in admitted and (was != now or read_record_head(old) != read_record_head(new)):
            return True, first
        if was != now:
            return True, first or (f"{rel} changes the ids it cites ({len(now - was)} added, "
                                   f"{len(was - now)} removed), which moves a roster")
    if admitted:
        return False, (f"{len(modified)} modified file(s), none a build-index input, {len(admitted)} of them "
                       f"build records whose binding head is unchanged, none changing the ids it cites")
    return False, (f"{len(modified)} modified file(s), none a build-index input and none changing "
                   f"the ids it cites")


def read_record_head(text: str) -> list:
    """The head `read_bindings` reads: the first `BIND_HEAD_LINES` unfenced lines of a record, whole,
    so any edit there renders (TOOL-aLightenedLoop-1 S3). Over-sensitive is the safe direction."""
    return list(unfenced(text))[:BIND_HEAD_LINES]


def read_render_state(root: str):
    """TOOL-aLightenedLoop-6 S12 — the render key's four parts, read once: `(head, tracked, differs,
    untracked)`, the HEAD commit's bytes, the tracked paths in `ls-files` order, a dict from each path
    differing from HEAD to its working-tree digest or `absent` in `git diff` order, and the untracked
    unignored paths in order. Paths are the bytes git prints. None when any git call fails."""
    env = _build_git_env()

    def run_git(*argv: str) -> bytes:
        return subprocess.run(["git", *argv], cwd=root, capture_output=True, check=True, env=env).stdout

    try:
        head = run_git("rev-parse", "--verify", "-q", "HEAD").strip()
        tracked = [p for p in run_git("ls-files", "-z").split(b"\0") if p]
        differs = {}
        for rel in run_git("diff", "HEAD", "--name-only", "--no-renames", "-z").split(b"\0"):
            if not rel:
                continue
            path = os.path.join(root, os.fsdecode(rel))
            if os.path.isfile(path):
                with open(path, "rb") as fh:
                    differs[rel] = hashlib.sha256(fh.read()).hexdigest().encode()
            else:
                differs[rel] = b"absent"
        untracked = [p for p in run_git("ls-files", "--others", "--exclude-standard", "-z").split(b"\0") if p]
    except (OSError, subprocess.CalledProcessError):
        return None
    return head, tracked, differs, untracked


def derive_render_key(root: str, state=None) -> str:
    """TOOL-aLightenedLoop-1 S2 — a hex digest of everything the render reads from git and the working
    tree: the HEAD commit (the carries join reads spec history), the tracked set, each path differing
    from HEAD with its working-tree bytes or `absent`, and the untracked unignored set (the nodes
    deriver reads `git status`). `git add` of a modified file moves none of the four. Empty when any
    git call fails, and an empty key is never stamped nor matched. `state` is a `read_render_state`
    answer already read (TOOL-aLightenedLoop-6 S12); None reads one now, and the bytes hashed are the
    same either way.

    WHAT IT DOES NOT COVER: the interpreter and the process environment beyond git's."""
    if state is None:
        state = read_render_state(root)
    if state is None:
        return ""
    head, tracked, differs, untracked = state
    h = hashlib.sha256(b"HEAD " + head + b"\n")
    h.update(b"tracked\0" + b"".join(p + b"\0" for p in tracked) + b"\n")
    for rel, digest in differs.items():
        h.update(b"differs\0" + rel + b"\0" + digest + b"\n")
    h.update(b"untracked\0" + b"".join(p + b"\0" for p in untracked))
    return h.hexdigest()


def check_render_settled(root: str, before, after, written: dict, orphans) -> bool:
    """TOOL-aLightenedLoop-6 S12 — the render stamp's bracket: True when both reads answered, they
    agree on every part once each path the render wrote (`written`, repo-relative path to text) or
    removed (`orphans`) is dropped, every written path still holds exactly the bytes written, and every
    orphan is still absent. So the render's own writes are the only change the bracket explains.

    WHAT IT DOES NOT CHECK: an edit made and reverted inside the window, and an edit to a written path
    after `after` was read, which the stamped key then misses."""
    if before is None or after is None:
        return False
    drop = {os.fsencode(p.replace("\\", "/")) for p in (*written, *orphans)}
    if before[0] != after[0]:
        return False
    for was, now in zip(before[1:], after[1:]):
        if isinstance(was, dict):
            was, now = ({k: v for k, v in s.items() if k not in drop} for s in (was, now))
        else:
            was, now = ([p for p in s if p not in drop] for s in (was, now))
        if was != now:
            return False
    for rel, text in written.items():
        try:
            with open(os.path.join(root, rel), "rb") as fh:
                if fh.read() != text.encode("utf-8"):
                    return False
        except OSError:
            return False
    return not any(os.path.lexists(os.path.join(root, p)) for p in orphans)


def resolve_render_stamp(root: str) -> str:
    """The render stamp's absolute path, `gen-build-index-render-stamp` in this worktree's git
    directory: never tracked and never seen by `git status`, so it is no input of the key. Empty when
    git cannot name it (TOOL-aLightenedLoop-1 S2)."""
    try:
        rel = subprocess.run(["git", "rev-parse", "--git-path", "gen-build-index-render-stamp"], cwd=root,
                             capture_output=True, text=True, encoding="utf-8", check=True, env=_build_git_env()).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""
    return os.path.join(root, rel) if rel else ""


# --------------------------------------------------------------------------------------- collecting
#: Where the tolerated-header rows live. Sibling of the nine registries already under this dir.
STALE_HEADER_WAIVER = "project/stale-header-waiver.txt"


def read_stale_header_waiver(root: str, m: str, tracked: list) -> dict:
    """The tolerated set, read ONCE per collect() and never per file.

    Read at the CALLER and not inside the parser, which is the seam nc's own comment argues for and
    is right about: a parser that knows about tolerance cannot be reused by a caller that wants
    strictness, and this parser has two readers who want different answers.

    A MISSING file refuses. An EMPTY one is the expected state — the mechanism is inert until a
    header actually corrupts — and a row naming a path the tree no longer tracks refuses, because a
    stale exception cannot hide a live hit.
    """
    rel = f"{m}/{STALE_HEADER_WAIVER}"
    full = os.path.join(root, rel)
    if not os.path.exists(full):
        raise Problem(
            f"{rel}: absent. The stale-header waiver registry is REQUIRED even when empty — a file "
            f"nobody created is a decision nobody made, and defaulting it to empty would silently "
            f"disarm the distinction it exists to keep."
        )
    # A LEDGER POPULATION keyed by `path` (TOOL-dWitnessedBar-16 S4), read through the factory; a row's
    # reason is the conversion record's, never the row's. A row the factory refuses tolerates nothing.
    keyed, bad = LL.read_rows(full, 1)
    if bad:
        raise Problem(f"{rel}: {LL.render_malformed(bad[0])}")
    rows = {key[0]: "" for key in keyed}
    stale = sorted(p for p in rows if p not in tracked)
    if stale:
        raise Problem(
            f"{rel}: {len(stale)} row(s) name a path the tree does not track, so the exception "
            f"outlived the header it excused: {', '.join(stale)}"
        )
    return rows


def collect(root: str, conf: dict, backlog_out: dict | None = None) -> list:
    """Every indexed build. `backlog_out`, when passed, is FILLED with this run's backlog reading.

    AN OUT-PARAMETER RATHER THAN A SECOND RETURN VALUE. The render path is the only caller that
    wants the backlog; widening the return to a tuple would move every other call site and every
    selftest arm that indexes this list, for a value none of them reads. The dict it fills carries
    `mode`, `conf`, `corpus`, `fold`, `families`, `excerpt`, `verdicts` and `line`.
    """
    m = conf["MEMORY_ROOT"]
    tracked = [p for p in run("git", "ls-files", "--", m + "/", cwd=root).split("\n") if p]
    bconf = _read_backlog_conf(conf)
    stale_waived = read_stale_header_waiver(root, m, tracked)
    tolerated: list = []
    slugs = sorted({p.split("/")[2] for p in tracked if p.startswith(m + "/builds/") and p.count("/") >= 3})
    families = {pair.split(":")[1] for pair in conf["FAMILIES"].split() if ":" in pair}
    # TOOL-dTotalRecall-4 — the slug grammar the tree-bound types read, and the legacy population
    # whose READMEs may still type the derived keys, each read once for the walk.
    grammar = read_slug_grammar(root)
    # TOOL-dTotalRecall-6 — the relation rows, read once for the walk, and the (type, inverse) pairs in
    # their order, which `render_edges` writes a build's relation lines in.
    relation_rows = read_relation_rows()
    relation_types = list(dict.fromkeys(
        (r["type"], r["inverse"]) for r in (relation_rows["keys"] if relation_rows else {"parents": PARENTS_ROW}).values()))
    legacy, unarmed = read_typed_derived_paths(root)
    if legacy is None:
        print(f"front-matter: legacy population unarmed: {unarmed}", file=sys.stderr)
    # Two granularities, as the hygiene engine's own guard does it. The PRECONDITION asks whether the
    # scan recognised anything at all; the per-build POPULATION asks whether this build did. Without
    # the first, a families list bound to the wrong tree renders every roster empty — and an empty
    # classification is exactly what a clean corpus yields, so the failure would look like success.
    roster_by_slug = rosters(root, tracked, m, families,
                             skip_backlog=bconf.mode == "builds")
    # NO EMPTINESS PRECONDITION HERE, deliberately. The wrong-root class says an unrecognising
    # grammar yields the same empty result a clean corpus does, so a guard is wanted — but every
    # signal available HERE is one this function derives from the same conf, which makes the
    # assertion a tautology (the repo's assertion-between-two-derived-values class). Build count
    # fails on a sparse tree; spec-file existence fails too, because a legacy recording legitimately
    # carries no id. The guard that actually holds is INDEPENDENT and already runs below: every
    # build's authored `roster:` value must be a declared family, so a FAMILIES list bound to the
    # wrong tree reds there, by name, before any roster is rendered.
    builds = []
    spec_index: dict = {}
    # Each build folder's tracked paths, grouped ONCE in `tracked` order (TOOL-aMeasuredDrag-6):
    # the per-build filters below read their own build's list, not the whole tree's.
    in_builds = f"{m}/builds/"
    by_slug: dict = {}
    for p in tracked:
        if p.startswith(in_builds):
            head, sep, _ = p[len(in_builds):].partition("/")
            if sep:
                by_slug.setdefault(head, []).append(p)
    # TOOL-dTotalRecall-23 S4: every spec's head in ONE leg read, its `spec-head` row where the index holds
    # its unchanged blob; the per-build loop below parses each in its own order, refusals included.
    spec_heads, got = read_rows_at(root, [p for ps in by_slug.values() for p in ps if p.endswith(".md")
                                          and p[len(in_builds):].split("/")[1:2] == ["spec"]], "spec-head")
    add_leg_counts(LEG_COUNTS.setdefault("spec-head", {}), got)
    for slug in slugs:
        readme = f"{m}/builds/{slug}/README.md"
        if readme not in tracked:
            # A FILING HOME, under `builds` ONLY. A folder holding one tracked `BACKLOG.md` and
            # nothing else is where a straggler's relocated asks land before any build claims them.
            # It has no front matter because it is not a build, and it must reach neither LIVE.md
            # nor a ledger shard — which is exactly what skipping it here achieves, since both are
            # rendered from this list. The asks in it are still read: the backlog walk below reads
            # every tracked `BACKLOG.md`, not only the ones sitting beside a README.
            #
            # The tolerance is NARROW (one file, that name) and MODE-SCOPED. A shards adopter's
            # README-less build folder is still the silent departure this refusal was written for,
            # and widening it for them would retire a live refusal to buy a mode they never set.
            own = [p for p in tracked if p.startswith(f"{m}/builds/{slug}/")]
            if bconf.mode == "builds" and own == [f"{m}/builds/{slug}/BACKLOG.md"]:
                continue
            raise Problem(
                f"{m}/builds/{slug}/: no tracked README.md — a build with no front matter cannot be "
                f"indexed, and an unindexed build is a silent departure from the universe"
            )
        try:
            fm = parse_front_matter(os.path.join(root, readme), slug)
        except StaleHeader as exc:
            # PRESENT and unparseable. Tolerance is decided HERE, by the caller, from the registry
            # read once above — never inside the parser.
            if readme not in stale_waived:
                raise Problem(
                    f"{exc}\n"
                    f"  the header region follows; repair it, or add a row to "
                    f"{m}/{STALE_HEADER_WAIVER} naming this path and why:\n"
                    f"{exc.region}"
                ) from None
            tolerated.append(readme)
            continue
        # TOOL-dTotalRecall-4 S2 — the tree-bound types, through the parser's own grader, in place of
        # the two enum checks this loop made of `streams` and `roster`.
        for key, value in fm.items():
            refusal = check_front_matter_value(key, value, conf, grammar, root)
            if refusal:
                raise Problem(f"{readme}: {refusal}")
        # S4 — a typed derived key is read on the legacy population and refused on any README after it.
        typed = [k for k in DERIVED_KEYS if k in fm and check_front_matter(k, readme, legacy) == "derived"]
        if typed:
            raise Problem(f"{readme}: '{typed[0]}' is a derived front-matter key, answered by "
                          f"`--print-front-matter {slug}`, and this README is outside the legacy population "
                          f"that may type it; delete the {', '.join(typed)} line(s)")
        specs = sorted(p for p in by_slug.get(slug, []) if p.startswith(f"{m}/builds/{slug}/spec/") and p.endswith(".md"))
        units = [read_spec_unit(os.path.join(root, p), _id_alternation(conf), spec_heads[p]) for p in specs]
        # THE SPEC INDEX THE FOLD READS, built from the parse this loop already performs and keyed
        # by the spec's H1 id. The path stored is the REPO-RELATIVE one, not `parse_spec`'s
        # absolute argument: every verdict message names it, and an absolute Windows path in a
        # verdict is a string no reader can grep for and no other node can resolve.
        for rel, unit in zip(specs, units):
            if unit:
                spec_index[unit["id"]] = backlog.Spec(unit["id"], rel, unit["status"],
                                                      tuple(unit["closes"]),
                                                      tuple(unit["advances"]))
        # BOOTSTRAP, not failure. A build whose ids appear nowhere but its own README is young, not
        # broken, and there is nothing to correct the authored value against — so it stands. The
        # anti-self-reference property still holds where it can bite: the moment any independent
        # source names the id, the derivation takes over and a wrong authored value loses. Global
        # emptiness is the dangerous case, and the precondition above owns it.
        roster = roster_by_slug.get(slug) or [i for i in fm["ids"].split() if i]
        # TOOL-dTotalRecall-6 S3 — the relation keys, typed by the registry's rows; `parents` below is
        # the `after` targets, so a `depends-on:` target reads everywhere a `parents:` one does.
        try:
            relations = parse_relations(fm, relation_rows, root)
        except Problem as exc:
            raise Problem(f"{readme}: {exc}") from None
        # Which record folders this build actually HAS. Authored as prose in 17 READMEs and wrong
        # in 15 of them: the sentence is written when a build opens, predicting the folders it will
        # grow, and nothing revisits it. Seven claim a build/ that was never created.
        kinds = [k for k in RECORD_KINDS
                 if any(t.startswith(f"{m}/builds/{slug}/{k}/") for t in by_slug.get(slug, []))]
        builds.append(
            {
                "slug": slug,
                "readme": readme,
                "fm": fm,
                "roster": roster,
                "kinds": kinds,
                # Every tracked record, for the document-inventory region. The filename grammar is
                # NOT parsed: five files under legacy-files.txt carry grandfathered names, and a
                # renderer that parsed names would have to waive them or render them degraded.
                "docs": sorted(t for t in by_slug.get(slug, [])
                               if any(t.startswith(f"{m}/builds/{slug}/{k}/") for k in RECORD_KINDS)),
                "parents": [e["target"] for e in relations if e["type"] == ORDER_TYPE],
                "relations": relations,
                "relation_types": relation_types,
                "units": [u for u in units if u],
                "status": derive_status(units, fm, readme),
                # TOOL-dSteadyHold-3 S1 — the scaffold's key beside a spec header, which `derive_status`
                # has just derived past rather than refused, so `plan` rewrites the README without it.
                "status_retired": "status" in fm and any(units),
            }
        )
    # TOOL-dTotalRecall-4 S3, S4 — the derived keys, written over each build's `fm` after the walk so
    # every reader below and every renderer reads the derivation; `rosters` is each build's roster,
    # read first, so a parent's is in hand whatever the slug order. A typed value that differs from
    # the derivation as a set says so on one line, and the derivation wins.
    held = {b["slug"]: b["roster"] for b in builds}
    for b in builds:
        derived = derive_front_matter(b, held, conf)
        for key in DERIVED_KEYS:
            typed = b["fm"].get(key)
            if typed is not None and set(typed.split("+")) - {""} != set(derived[key].split("+")) - {""}:
                print(f"front-matter: {b['readme']} types {key} {typed}, derived {derived[key]}",
                      file=sys.stderr)
        b["fm"].update(derived)
    # UNCONDITIONALLY, including at zero — the ratified F2. A clean run that printed nothing here
    # would be indistinguishable from a check that never consulted the registry at all, and a
    # tolerance that grows silently is the failure this whole mechanism exists to prevent.
    print(f"build-index: {len(tolerated)} header(s) tolerated by waiver")
    reading = read_backlog(root, conf, tracked, {b["slug"]: b["status"] for b in builds},
                           spec_index, bconf, tuple(sorted(families)))
    # ON EVERY RUN, INCLUDING THE SHARDS ONE, which says the layout is shards and that no view was
    # rendered. A builds-mode tree whose `BACKLOG.md` files parse to nothing would otherwise print
    # nothing here, and an absent line reads exactly like an empty clean backlog — the reassuring
    # zero a liveness assertion exists to refuse.
    print(reading["line"])
    if backlog_out is not None:
        backlog_out.update(reading)
    return builds


def derive_front_matter(build: dict, rosters: dict, conf: dict) -> dict:
    """`{node, roster, streams}` of one build, each a string (TOOL-dTotalRecall-4 S3, section 8 F8).

    `node` is the slug's first letter. `roster` is the sorted families of the first non-empty of: the
    build's roster ids (`collect`'s, its citations or its `ids:`), the ids its `asks:` names, the
    union of `rosters[p]` for each slug its `parents:` or `depends-on:` names (`collect`'s `parents`,
    the `after` targets, TOOL-dTotalRecall-6 S3), and the conf's first `FAMILIES` pair.
    `streams` is the sorted disciplines `read_discipline_map(conf)` maps those families to. The chain
    reproduces both scaffolds: `--new-build` types its asks' families, `--placed-build` its origin's
    roster for a patch and the first pair for a repeat. A family is read as the declared alternation
    prefixing a token, so no id is split.
    """
    disciplines = read_discipline_map(conf)
    head = re.compile(r"^(" + _id_alternation(conf) + r")-")
    fm = build["fm"]
    chain = (list(build["roster"]), fm.get("asks", "").split(),
             [i for p in build["parents"] for i in rosters.get(p, [])])
    roster: list = []
    for tokens in chain:
        roster = sorted({m.group(1) for m in map(head.match, tokens) if m})
        if roster:
            break
    if not roster and disciplines:
        roster = [next(iter(disciplines))]
    streams = sorted({disciplines[f] for f in roster if f in disciplines})
    return {"node": build["slug"][0], "roster": "+".join(roster), "streams": "+".join(streams)}


def read_derived_front_matter(root: str, conf: dict, slug: str) -> dict:
    """The derived `{node, roster, streams}` of build `slug`, from one `collect` (TOOL-dTotalRecall-4 S3).

    `collect`'s own report lines go to stderr, so a caller's stdout carries only what it prints. A
    slug with no indexed README is a Problem."""
    with contextlib.redirect_stdout(sys.stderr):
        builds = collect(root, conf)
    hit = next((b for b in builds if b["slug"] == slug), None)
    if hit is None:
        raise Problem(f"--print-front-matter: no indexed build README for '{slug}' under "
                      f"{conf['MEMORY_ROOT']}/builds/")
    return {k: hit["fm"][k] for k in DERIVED_KEYS}


#: The legacy population whose READMEs may type a derived key (TOOL-dTotalRecall-4 S4), registered in
#: govkit's registry beside `record-kinds-legacy` and read through this kit's ledger copy.
TYPED_DERIVED = "build-readme-typed-derived"


def read_typed_derived_paths(root: str) -> tuple:
    """`(README paths, note)` of the legacy population; `(None, why)` where the registrations do not
    read, no table registers it, or its home is absent or holds the unarmed line, so S4 is unarmed
    and every typed derived key is read, never refused. As `record_kinds.read_legacy_keys` reads."""
    try:
        reg = next((r for r in LL.read_registrations(root) if r.population == TYPED_DERIVED), None)
    except ValueError as exc:
        return None, f"the ledger registrations do not read: {str(exc).splitlines()[0]}"
    if reg is None:
        return None, f"no [[ledger]] table registers {TYPED_DERIVED}"
    home = pathlib.Path(root, reg.home)
    if not home.is_file():
        return None, f"{TYPED_DERIVED}'s home {reg.home} is absent"
    if LL.read_home_state(home) != "armed":
        return None, f"{TYPED_DERIVED}'s home {reg.home} holds the unarmed line"
    rows, _bad = LL.read_ledger(root, reg)
    return {key[0] for key in rows}, ""


def cmd_print_typed_derived(root: str, conf: dict) -> int:
    """`--print-typed-derived`, the legacy population's seed: `<path> TAB 1` for each tracked build
    README whose front matter, read with `parse_front_matter`, types `node`, `roster` or `streams`.
    A README the parser refuses types nothing it reads, and is skipped."""
    m = conf["MEMORY_ROOT"]
    for rel in sorted(p for p in run("git", "ls-files", "--", f"{m}/builds/", cwd=root).split("\n")
                      if p.endswith("/README.md") and p.count("/") == 3):
        try:
            fm = parse_front_matter(os.path.join(root, rel), rel.split("/")[2])
        except Problem:
            continue
        if any(k in fm for k in DERIVED_KEYS):
            print(f"{rel}\t1")
    return 0


def cmd_print_front_matter_findings(root: str, conf: dict) -> int:
    """`--print-front-matter-findings` (TOOL-dTotalRecall-20 S4), the grade an upgrade step reads before
    unit 4's refusal meets an adopter. Each tracked build README `cmd_print_typed_derived` walks has its
    key lines, line 1's `---` to the next, graded against the declarations the parser and `collect`
    read: `<path>: <key> unknown` for a key `FRONT_MATTER_KEYS` does not name, `parse_front_matter`'s
    refusal; `<path>: <key> derived` for a key of `DERIVED_KEYS` where `read_typed_derived_paths` reads
    the legacy population armed and the README outside it, `collect`'s. Unarmed, `collect`'s unarmed
    line goes to stderr and no `derived` finding prints. Exits 0 having printed.

    WHAT IT DOES NOT CHECK: a value against its type, which `collect` refuses by name, and a README
    whose front matter does not open at line 1 or never closes, which `collect` refuses; it is skipped."""
    m = conf["MEMORY_ROOT"]
    legacy, unarmed = read_typed_derived_paths(root)
    if legacy is None:
        print(f"front-matter: legacy population unarmed: {unarmed}", file=sys.stderr)
    for rel in sorted(p for p in run("git", "ls-files", "--", f"{m}/builds/", cwd=root).split("\n")
                      if p.endswith("/README.md") and p.count("/") == 3):
        text, _why = read_text_or_none(os.path.join(root, rel))
        lines = (text or "").split("\n")
        if lines[0].strip() != "---":
            continue
        end = next((i for i, line in enumerate(lines[1:], start=1) if line.strip() == "---"), None)
        if end is None:
            continue
        for line in lines[1:end]:
            if ":" not in line:
                continue
            key = line.partition(":")[0].strip()
            finding = check_front_matter(key, rel, legacy)
            if finding:
                print(f"{rel}: {key} {finding}")
    return 0


def derive_defined_ids(root: str, tracked: list, conf: dict) -> set:
    """`spec_ids` joined with the `ids:` of every design-only build, one with no tracked file under
    its `spec/` (TOOL-dTotalRecall-4 S7, section 8 F2): such a build's README defines its units. An id
    neither a spec nor such a README defines stays undefined."""
    m = conf["MEMORY_ROOT"]
    sel = build_spec_path_re(m)
    specced = {p.split("/")[2] for p in tracked if sel.match(p)}
    out = spec_ids(root, tracked, conf)
    alt = _id_alternation(conf)
    for rel in tracked:
        parts = rel.split("/")
        if len(parts) != 4 or rel != f"{m}/builds/{parts[2]}/README.md" or parts[2] in specced:
            continue
        try:
            fm = parse_front_matter(os.path.join(root, rel), parts[2])
        except Problem:
            continue
        out.update(_expand_ids(fm.get("ids", ""), alt, root)[0])
    return out


# ----------------------------------------------------------------------- the typed relations
# TOOL-dTotalRecall-6 (gap-mem-07). A build README declares typed relations to other builds, unit ids
# and tags through the keys the playbook kit's `edges.toml` registers as `[[front-matter]]` rows, each
# naming the type of the one closed set it declares and its targets' address form. Every edge is
# inverted into the README of the build owning its target, `depends-on` may form no cycle, and a target
# outside this tree is pending, never red, until its build lands without it or is withdrawn: read from
# this clone's copies of the build's card and lease refs, never the network.

#: The `after` type, the build-to-build order `depends-on:` and its alias `parents:` declare.
ORDER_TYPE = "after"
#: The `parents` row, read where no playbook kit resolves: the one relation before the registry, read as
#: before it, and its type's inverse, which names no rendered line (`render_edges` writes `Child builds`).
PARENTS_ROW = {"key": "parents", "type": ORDER_TYPE, "target": "slug", "inverse": "before"}
#: The README relation keys `FRONT_MATTER_KEYS` admits; where no playbook kit resolves, each but
#: `parents` is refused rather than read untyped.
RELATION_KEYS = ("depends-on", "parents", "patches", "amends", "supersedes", "implements")
#: The address forms a `[[front-matter]]` row's `target` names.
RELATION_FORMS = ("slug", "unit-id", "tag")
#: The four refs a build's card and lease sit at in a clone, in the order a pending target names the
#: first present: the card (TOOL-dPlacedRequest-2), its fetched cache, the build lease
#: (TOOL-dPlacedRequest-1) and its fetched cache.
BUILD_REF_FORMS = ("refs/gov/builds/{slug}/card", "refs/gov/remote/builds/{slug}/card",
                   "refs/gov/leases/{slug}/build", "refs/gov/remote/leases/{slug}/build")
#: A lease tip message's terminal `withdrawn` status line, the key TOOL-dPlacedRequest-1 S5 writes.
WITHDRAWN_STATUS_RE = re.compile(r"(?m)^status:[ \t]*withdrawn[ \t]*\r?$")


def read_relation_rows():
    """`{"keys": {key: row}, "dir": the kit directory}` of the playbook kit's `edges.toml`, found by
    `backlog.resolve_kit_dir` from this file's directory, the route `commit_trailers.read_key_table`
    takes to the same file (TOOL-dTotalRecall-6 S3). `keys` holds the `[[front-matter]]` rows in their
    order, each carrying its type's `inverse` from the `[[edge]]` row. None where no playbook kit
    resolves, or its table holds no `[[front-matter]]` row. A table that does not parse, or a row naming
    no front-matter key, a key twice, a type outside the closed set or a target outside
    `RELATION_FORMS`, is a Problem naming the file."""
    import tomllib  # noqa: PLC0415 — read only where a relation is parsed
    try:
        kit = backlog.resolve_kit_dir("playbook", "edges.toml", pathlib.Path(os.path.abspath(__file__)).parent)
    except LookupError:
        return None
    path = kit / "edges.toml"
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise Problem(f"the relation table {path.as_posix()} does not read: {exc}") from None
    types = {r.get("type"): r for r in data.get("edge") or [] if isinstance(r, dict)}
    keys: dict = {}
    for n, row in enumerate(data.get("front-matter") or [], 1):
        if not (isinstance(row, dict) and row.get("key") in RELATION_KEYS and row["key"] not in keys
                and row.get("type") in types and row.get("target") in RELATION_FORMS):
            raise Problem(f"{path.as_posix()}: [[front-matter]] row {n} needs a relation key named once "
                          f"({' '.join(RELATION_KEYS)}), a type of the [[edge]] rows and a target among "
                          f"{' '.join(RELATION_FORMS)}")
        keys[row["key"]] = dict(row, inverse=types[row["type"]]["inverse"])
    return {"keys": keys, "dir": kit} if keys else None


def load_edge_grammar(kit):
    """The playbook kit's `edge_grammar` module, imported from `kit`, the directory `read_relation_rows`
    found: the one tag parser and tag resolver, never a second reader of the tag index (section 8 F8)."""
    if str(kit) not in sys.path:
        sys.path.append(str(kit))
    import edge_grammar  # noqa: PLC0415 — the playbook kit's, reached by the path append above
    return edge_grammar


def parse_relations(fm: dict, rows, root) -> list:
    """The relation edges one build README's front matter `fm` declares, in key order and each key's
    targets in written order (TOOL-dTotalRecall-6 S3): `{"source", "key", "type", "inverse", "target",
    "form", "owner"}`, `owner` the slug of the build the target belongs to (a slug's own, a unit id's
    slug), None for a tag. `rows` is `read_relation_rows()`. Each target is typed by its row's address
    form: a slug by `read_slug_grammar(root).BUILD_SLUG_RE`, a unit id by the id grammar's
    `parse_id_parts`, a tag by `edge_grammar.parse_edge_target` answering `tag`. A Problem names the key
    and target a form refuses, two keys of one type (`parents` beside `depends-on`), and a relation key
    no row types, which with `rows` None is every relation key but `parents`."""
    keys = rows["keys"] if rows is not None else {PARENTS_ROW["key"]: PARENTS_ROW}
    stray = [k for k in fm if k in RELATION_KEYS and k not in keys]
    if stray:
        raise Problem(f"'{stray[0]}' is a relation key no [[front-matter]] row of a playbook kit's edges.toml "
                      f"resolving here types; install the playbook kit beside this one, or spell the order parents:")
    spelled: dict = {}
    for k in fm:
        if k in keys:
            other = spelled.setdefault(keys[k]["type"], k)
            if other != k:
                raise Problem(f"carries both {other}: and {k}:, two spellings of the one `{keys[k]['type']}` "
                              f"relation; keep one")
    grammar, edge_grammar, out = None, None, []
    for k in fm:
        row = keys.get(k)
        for target in (fm[k].split() if row else ()):
            form, owner = row["target"], None
            if form == "slug":
                grammar = grammar or read_slug_grammar(root)
                ok, owner = bool(grammar.BUILD_SLUG_RE.match(target)), target
            elif form == "unit-id":
                try:
                    owner, ok = backlog.load_id_grammar().parse_id_parts(target, root)[1], True
                except ValueError:
                    ok = False
            else:
                edge_grammar = edge_grammar or load_edge_grammar(rows["dir"])
                ok = (edge_grammar.parse_edge_target(target) or (None,))[0] == "tag"
            if not ok:
                raise Problem(f"{k}: names '{target}', which is no {form} target, the address form "
                              f"edges.toml's [[front-matter]] row types {k} by")
            out.append({"source": fm.get("slug"), "key": k, "type": row["type"], "inverse": row["inverse"],
                        "target": target, "form": form, "owner": owner})
    return out


def derive_relation_inverses(builds: list, edges: list) -> dict:
    """`{slug: {inverse: sorted source slugs}}`: every edge's inverse, named by its type's `inverse`, on
    the build in `builds` that owns its target (TOOL-dTotalRecall-6 S4). A target owned by no build in
    this tree, and a tag, which has no README, yield none."""
    known = {b["slug"] for b in builds}
    out: dict = {}
    for e in edges:
        if e["owner"] in known:
            out.setdefault(e["owner"], {}).setdefault(e["inverse"], set()).add(e["source"])
    return {slug: {inv: sorted(src) for inv, src in got.items()} for slug, got in out.items()}


def check_relation_cycles(builds: list, edges: list) -> None:
    """A Problem naming every `depends-on` cycle among the builds in this tree, each `a -> b -> a` in
    `backlog.scan_cycles`'s rotation to its smallest member (TOOL-dTotalRecall-6 S6); `parents` is the
    same `after` edge. A target outside this tree closes no cycle."""
    known = {b["slug"] for b in builds}
    graph: dict = {}
    for e in edges:
        if e["type"] == ORDER_TYPE and e["source"] in known and e["owner"] in known:
            graph.setdefault(e["source"], set()).add(e["owner"])
    cycles = backlog.scan_cycles(graph)
    if cycles:
        raise Problem("depends-on forms a cycle, so no build of it can land first: "
                      + "; ".join(" -> ".join(c + c[:1]) for c in cycles))


def read_build_refs(root: str, slug: str) -> tuple:
    """`(present, withdrawn)` for build `slug` in the clone at `root` (TOOL-dTotalRecall-6 section 4
    "Target states"): the refs of `BUILD_REF_FORMS` the clone holds, in that order, read with one
    `git for-each-ref`, and the lease copies among them whose tip message carries `status: withdrawn`.
    A ref name is built only from a slug `BUILD_SLUG_RE` admits; any other is a Problem."""
    if not read_slug_grammar(root).BUILD_SLUG_RE.match(slug):
        raise Problem(f"'{slug}' is no build slug, so no card or lease ref is named from it")
    names = [form.format(slug=slug) for form in BUILD_REF_FORMS]
    held = set(run("git", "for-each-ref", "--format=%(refname)", *names, cwd=root).split())
    present = [n for n in names if n in held]
    withdrawn = [n for n in present if "/leases/" in n
                 and WITHDRAWN_STATUS_RE.search(run("git", "log", "-1", "--format=%B", n, "--", cwd=root))]
    return present, withdrawn


def resolve_relation_target(edge: dict, ctx: dict) -> tuple:
    """`(state, detail)` of one edge's target (TOOL-dTotalRecall-6 S5): `resolved` with no detail;
    `pending` naming the first card or lease ref this clone holds, else `found nowhere`; `red` naming
    its cause. `ctx` holds `root`, `conf`, `rows` and `builds`, `{slug: collect's build}`, and caches
    what a later target reads again. A slug resolves where its build's README is tracked, a unit id
    where `derive_defined_ids` holds it; either is red where a lease copy of its build reads withdrawn,
    and a unit id where its build is in this tree at a `TERMINAL` status. A tag resolves where
    `edge_grammar.resolve_edge` answers `resolved`, and is otherwise pending, never red."""
    root, target, owner = ctx["root"], edge["target"], edge["owner"]
    if edge["form"] == "tag":
        if "tags" not in ctx:
            kit = ctx["rows"]["dir"]
            eg = load_edge_grammar(kit)
            ctx["tags"] = (eg, eg.build_resolve_context(root, kit / "namespaces.toml"))
        eg, rc = ctx["tags"]
        return ("resolved", "") if eg.resolve_edge(target, rc)[0] == "resolved" else ("pending", "found nowhere")
    build = ctx["builds"].get(owner)
    if edge["form"] == "slug" and build is not None:
        return "resolved", ""
    if edge["form"] == "unit-id":
        if "defined" not in ctx:
            m = ctx["conf"]["MEMORY_ROOT"]
            tracked = [p for p in run("git", "ls-files", "--", m + "/", cwd=root).split("\n") if p]
            ctx["defined"] = derive_defined_ids(root, tracked, ctx["conf"])
        if target in ctx["defined"]:
            return "resolved", ""
        if build is not None and build["status"] in TERMINAL:
            return "red", f"its build {owner} is {build['status']} and defines no {target}"
    present, withdrawn = read_build_refs(root, owner)
    if withdrawn:
        return "red", f"the build {owner} is withdrawn, its lease {withdrawn[0]} reading status: withdrawn"
    return "pending", present[0] if present else "found nowhere"


def cmd_print_relations(root: str, conf: dict) -> int:
    """`--print-relations` (TOOL-dTotalRecall-6 S8): one line per declared edge of every build, in slug
    order, `<source slug> TAB <type> TAB <target> TAB <state>[ TAB <detail>]`, the detail the ref a
    pending target was found on, `found nowhere`, or a red target's cause. `collect`'s own report lines
    go to stderr, so stdout carries only the edges. Exit 0; a refusal is the caller's Problem."""
    with contextlib.redirect_stdout(sys.stderr):
        builds = collect(root, conf)
    ctx = {"root": root, "conf": conf, "rows": read_relation_rows(), "builds": {b["slug"]: b for b in builds}}
    for b in builds:
        for e in b["relations"]:
            state, detail = resolve_relation_target(e, ctx)
            print("\t".join([e["source"], e["type"], e["target"], state] + ([detail] if detail else [])))
    return 0


# ------------------------------------------------------------------------------- the backlog
# THREE CODES THIS FILE ADDS to the ones `backlog.py` exports. They continue that module's ONE
# sequence past V16 rather than opening a namespace of their own: the docs unit's drift arm reads
# the codes as one list, and a second sequence starting at 1 would collide with it on every number.
# None of the three is a CONTENT verdict — each is a property of the POPULATION this generator
# walks, which is why they are computed here and not in a module that never reads a tree.
GUARD_DATA_LOSS = 17
GUARD_MODE = 18
GUARD_ARCHIVE = 19
GUARD_CODES = (GUARD_DATA_LOSS, GUARD_MODE, GUARD_ARCHIVE)

#: The markers a three-way merge leaves behind. Matched as a PREFIX, because git writes the branch
#: name after the marker and a full-line compare would miss every real one.
CONFLICT_MARKS = ("<<<<<<<", "=======", ">>>>>>>")


def _read_backlog_conf(conf: dict):
    """`backlog.read_conf`, with its refusal re-raised as this file's own named failure.

    The same seam `_read_backlog_verbs` already draws, and for the same reason: `collect()` is
    reached by every mode through one call site, and an unfamiliar exception class there is a
    traceback rather than the named failure this file's blind-spot-3 rule promises.
    """
    try:
        return backlog.read_conf(conf)
    except backlog.Problem as exc:
        raise Problem(str(exc)) from None


def _read_excerpt(conf: dict) -> int:
    try:
        return backlog.read_excerpt_chars(conf)
    except backlog.Problem as exc:
        raise Problem(str(exc)) from None


def scan_mode_guard(tracked: list, specs: dict, m: str) -> list:
    """Under `shards`: the half-migration shape, from both of its sides.

    A tracked `BACKLOG.md` under `shards` is asks nobody reads — the fold is not running. A spec
    header carrying `closes` or `advances` under `shards` is the same half-migration seen from the
    spec side: a verb that links to asks no tree holds. Both are silent without this, because
    neither is malformed; they are simply inert, and an inert record looks exactly like a clean one.
    """
    out = []
    for rel in sorted(p for p in tracked
                      if p.startswith(f"{m}/builds/") and p.endswith("/BACKLOG.md")):
        out.append(backlog.Verdict(
            GUARD_MODE,
            f"{rel}: a tracked BACKLOG.md while {backlog.MODE_KEY} is `shards`, so every ask in it "
            f"is read by nothing and disposed of by nothing — set the key or remove the file",
            (rel,)))
    for spec in sorted(specs.values()):
        if spec.closes or spec.advances:
            named = " ".join(sorted(set(spec.closes) | set(spec.advances)))
            out.append(backlog.Verdict(
                GUARD_MODE,
                f"{spec.path}: the status header links {named} while {backlog.MODE_KEY} is "
                f"`shards`, so the verb names asks no tracked file files",
                (spec.path,)))
    return out


def scan_archive_guard(tracked: list, m: str, families) -> list:
    """Under `builds`: a rotated backlog archive, which the per-build model does not have.

    THE PREDICATE IS THE STEM, NOT THE DIRECTORY. Every archive lives under the same folder and the
    decision log rotates into it too, so a rule matching every name there would red
    `DECISIONS.<date>.md` on every run — the innocent-file class a candidate predicate is supposed
    to be run over the real tree to catch.
    """
    fams = set(families)
    out = []
    for rel in sorted(p for p in tracked if p.startswith(f"{m}/archive/")):
        stem = os.path.basename(rel).split(".")[0]
        if stem in fams:
            out.append(backlog.Verdict(
                GUARD_ARCHIVE,
                f"{rel}: a rotated `{stem}` backlog archive while {backlog.MODE_KEY} is `builds`, "
                f"where an ask is never rotated out of its build — its rows belong in the build "
                f"folders the ids name",
                (rel,)))
    return out


def read_backlog(root: str, conf: dict, tracked: list, statuses: dict, specs: dict,
                 bconf, families: tuple) -> dict:
    """Everything the backlog model contributes to one run, read ONCE, by `collect()`.

    CONTENT NEVER RAISES HERE either. An unreadable `BACKLOG.md` becomes a V2 naming it, on the
    same grounds the parser gives: one bad file in one build must not refuse every artifact this
    generator renders.
    """
    m = conf["MEMORY_ROOT"]
    out = {"mode": bconf.mode, "conf": bconf, "corpus": None, "fold": None, "families": families,
           "excerpt": backlog.EXCERPT_DEFAULT, "verdicts": [], "line": ""}
    if bconf.mode != "builds":
        out["verdicts"] = scan_mode_guard(tracked, specs, m)
        out["line"] = (f"build-index: backlog layout is `shards` — asks live in {m}/backlog/, no "
                       f"family view is rendered and {len(out['verdicts'])} mode verdict(s) stand")
        return out
    out["excerpt"] = _read_excerpt(conf)
    grammar = backlog.build_grammar(families)
    files, verdicts = [], []
    for rel in sorted(p for p in tracked
                      if p.startswith(f"{m}/builds/") and p.endswith("/BACKLOG.md")
                      and p.count("/") == 3):
        text, why = read_text_or_none(os.path.join(root, rel))
        if text is None:
            verdicts.append(backlog.Verdict(2, f"{rel}: {why}", (rel,)))
            continue
        files.append(backlog.parse_file(rel, text, grammar))
    corpus = backlog.build_corpus(files, specs, statuses)
    fold = backlog.derive_statuses(corpus)
    verdicts += backlog.derive_verdicts(corpus, bconf)
    verdicts += scan_archive_guard(tracked, m, families)
    c = fold.counts
    out.update(corpus=corpus, fold=fold, verdicts=verdicts,
               line=(f"build-index: backlog {c['asks']} ask(s) · {c['rows']} row(s) · "
                     f"{c['links']} link(s) in {c['files']} file(s) · {c['live']} live · "
                     f"{len(verdicts)} verdict(s)"))
    return out


def _build_authored_row_re(families) -> "re.Pattern":
    """A list row leading with an id — the one shape the view grammar never emits.

    That is the whole test for authored content, and it is deliberately narrow. Every authored
    backlog shard this corpus has ever held keys its rows on an id after a list marker, and the
    view's own first cell is link-wrapped precisely so this pattern cannot match it. A looser
    predicate would red a view over its own prose.
    """
    alt = "|".join(sorted(re.escape(f) for f in families)) or "(?!)"
    slug = read_slug_grammar(None).slug_class   # the slug grammar's class (TOOL-dTotalRecall-5 S7)
    return re.compile(r"^\s*[-*]\s+[\[`*]*(?:" + alt + r")-(?:" + slug + r")-\d+\b")


def scan_view_guard(root: str, rel: str, family: str, conf: dict, kit: str,
                    families: tuple) -> tuple:
    """Read whatever sits at a view path and answer whether `--write` may render over it.

    THE FILE IS READ WHETHER OR NOT IT IS A VIEW, and the view predicate is never consulted here
    (fork F6). A pre-flip shard left in place, and a view whose conflict somebody resolved by
    taking the authored side, both carry the generator's header on neither line one nor line two —
    so a guard that only read files the predicate recognises would hand `--write` exactly the two
    files it must never overwrite.

    Returns `(offending_lines, conflicted)`. `conflicted` says a conflict region was found whose
    two sides hold only lines the view grammar emits: that is a view merged with a view, the render
    repairs it, and refusing it would point a lander at a straggler recipe where no straggler is.
    """
    path = os.path.join(root, rel)
    if not os.path.isfile(path):
        return [], False
    text, why = read_text_or_none(path)
    if text is None:
        return [f"{rel}: {why}"], False
    grammar_lines = backlog.read_view_grammar_lines(family, conf["MEMORY_ROOT"], kit, GEN_HEADER)
    # THE FAMILIES ARE PASSED IN, ALREADY VALIDATED. Re-splitting them out of the raw conf here
    # would be a second derivation of a value `backlog.build_grammar` has already refused on, and
    # these tokens go into a REGEX — where a quoted value matches nothing and a value carrying a
    # pipe swallows a subtree, both in silence.
    authored = _build_authored_row_re(families)
    lines = text.split("\n")
    offending, conflicted = [], False
    n = 0
    while n < len(lines):
        line = lines[n]
        if line.startswith(CONFLICT_MARKS[0]):
            end = n + 1
            while end < len(lines) and not lines[end].startswith(CONFLICT_MARKS[2]):
                end += 1
            if end >= len(lines):
                offending.append(f"{rel}:{n + 1}: a conflict marker with nothing closing it")
                break
            sides = [x for x in lines[n + 1:end] if not x.startswith(CONFLICT_MARKS[1])]
            bad = [x for x in sides if not backlog.check_view_line(x, grammar_lines)]
            if bad:
                offending.append(f"{rel}:{n + 1}: a conflict region carrying {len(bad)} line(s) "
                                 f"the view grammar never emits, the first being: {bad[0].strip()}")
            else:
                conflicted = True
            n = end + 1
            continue
        if line.startswith(CONFLICT_MARKS[1]) or line.startswith(CONFLICT_MARKS[2]):
            offending.append(f"{rel}:{n + 1}: a conflict marker with no `{CONFLICT_MARKS[0]}` "
                             f"opening it")
        elif authored.match(line):
            offending.append(f"{rel}:{n + 1}: {line.strip()}")
        n += 1
    return offending, conflicted


def render_views(root: str, conf: dict, reading: dict) -> tuple:
    """One view per DECLARED family, and the set of view paths `--write` must not touch.

    EVERY DECLARED FAMILY GETS A FILE, including the ones with no live ask. An absent view and an
    empty family are otherwise the same byte on disk, and a reader who finds no file cannot tell
    "nothing is open" from "the render never ran".
    """
    m = conf["MEMORY_ROOT"]
    kit = kit_rel()
    asks = [a for parsed in reading["corpus"].files for a in parsed.asks]
    views, guarded = {}, {}
    for family in reading["families"]:
        rel = f"{m}/backlog/{family}.md"
        offending, conflicted = scan_view_guard(root, rel, family, conf, kit,
                                                reading["families"])
        if offending:
            guarded[rel] = offending
            continue
        if conflicted:
            print(f"build-index: re-rendered over a view conflict: {rel}")
        views[rel] = backlog.render_family_view(family, asks, reading["fold"], m, kit, GEN_HEADER,
                                                reading["excerpt"])
    return views, guarded


def print_verdicts(verdicts: list, guarded: dict, conf: dict) -> int:
    """The VERDICT list, separate from the DRIFT list and carrying a code on every row.

    SEPARATE BECAUSE THE REMEDIES DIFFER, and one shared header would name the wrong one. Drift is
    repaired by `--write`. A verdict is repaired by editing the record it names. And a GUARDED VIEW
    is repaired by the relocation recipe — never by `--write`, which is the one action that would
    destroy the rows the guard is standing in front of. That remedy line is why this function
    exists: `--check`'s single `--write` remedy is what made the data-loss path reachable.
    """
    if not verdicts and not guarded:
        return 0
    print("build-index VERDICT — records the backlog fold read and disagrees with")
    for v in sorted(verdicts, key=lambda x: (x.code, x.text)):
        print(f"    V{v.code} {v.text}")
    for rel, lines in sorted(guarded.items()):
        print(f"    V{GUARD_DATA_LOSS} {rel} carries content the view grammar never emits, so "
              f"--write leaves this file byte-unchanged and renders every other artifact:")
        for line in lines:
            print("        " + line)
        for line in backlog.render_relocation_recipe(kit_rel(), conf["MEMORY_ROOT"]):
            print("        " + line)
    return 1


def render_asbuilt_view(root: str, conf: dict) -> dict:
    """TOOL-dTrueNorth-6 S5 — the as-built view, rendered by the sibling `asbuilt_view.py` and compared
    with `DESIGN_VIEW`'s file, for `cmd_check` and `cmd_write` to call ONCE after every artifact `plan()`
    returns, so no view finding blocks another artifact's write. `plan()`'s return is left as it is.

    Its states are the key rule's, `design_lib.read_design_keys` (TOOL-dTrueNorth-16 S6), so no
    reader here hand-rolls the keys. Off, all four blank, `{"state": "off", "line"}`: the one off line,
    and nothing is read. Armed, `{"state": "armed", "rel", "text", "records", "findings", "drift"}`: the
    view's path, its render, the count of deviation records it renders from (TOOL-dTrueNorth-20 S4), the
    render's findings — a deviation with no row, two amends of one clause no `**Supersedes:**` orders
    and a `**Supersedes:**` naming a record outside its clause's set (TOOL-dTrueNorth-18), a pipe in an
    `**After:**`, a pinned hash its clause does not carry, a moved `Baseline:` line, a view no
    `merge=ours` attribute guards (TOOL-dTrueNorth-26 S16), which `--write` cannot cure and
    `--check-asbuilt` prints (S17) —
    and the file's drift from the render, a hand edit named at its first differing line and a
    `baseline` row whose text is not the baseline's, which it can and `--check` lists. A partial key
    set, a pin whose design record cannot be read, and a DESIGN_VIEW not named as a dated record, whose
    head has no names to derive (TOOL-dTrueNorth-27 S7), are each a Problem: there is nothing to render.
    """
    import asbuilt_view  # a sibling of this file, loaded only when a verb renders
    try:
        armed, line = asbuilt_view.read_view_state(root, conf)
        if not armed:
            return {"state": "off", "line": line}
        sha, clauses, records, findings = asbuilt_view.read_view_inputs(root, conf)
        rel = str(conf["DESIGN_VIEW"]).strip()
        text, more = asbuilt_view.render_view(sha, clauses, records, rel)
    except asbuilt_view.DesignRefusal as exc:
        raise Problem(f"as-built view — {exc}; nothing was rendered, and DESIGN_VIEW is left as it is") from None
    path = os.path.join(root, rel)
    drift = (asbuilt_view.check_view(read_text(path), text, clauses) if os.path.isfile(path)
             else ["missing — never rendered"])
    return {"state": "armed", "rel": rel, "text": text, "records": len(records), "findings": findings + more,
            "drift": drift}


def print_asbuilt_verdicts(findings: list) -> int:
    """TOOL-dTrueNorth-6 — the `as-built VERDICT` block, separate from the DRIFT list for print_verdicts'
    reason: its remedy is the record or the design record each line names, which `--write` cannot cure."""
    if not findings:
        return 0
    print("as-built VERDICT — the deviation records and the design record the as-built view renders from "
          "disagree; --write cannot cure these, so edit the record each line names")
    for f in findings:
        print(f"    {f}")
    return 1


# ---------------------------------------------------------------------------------------- rendering
def render_region(build: dict) -> str:
    fm = build["fm"]
    out = [
        MARK_OPEN,
        # `unit(s)` and `ids` answer DIFFERENT questions and are deliberately not reconciled: a unit
        # is a spec carrying a status header, a roster member is an id that exists in the record.
        # aUnmannedHelm is 7 and 10 because three of its ids never got a spec. Rendering them as one
        # number would re-create, inverted, the defect this derivation removes.
        f"**Build status:** {build['status']} · {len(build['units'])} unit(s) · node {fm['node']} · "
        f"opened {fm['opened']} · streams {fm['streams']}",
    ]
    # THE FULL ROSTER STAYS, WRAPPED. Replacing it with a count would reverse TOOL-aMouldedFolio-2 S4,
    # which deliberately renders the full roster HERE and only the count in LIVE.md and the ledger —
    # and render_region's own comment above says `unit(s)` and `ids` answer different questions.
    #
    # WRAPPED AT 300, one tier BELOW the 350 this class is capped at. `length()` in the entry-budget
    # awk counts bytes or characters depending on the awk build and the ambient locale, which that
    # check's own comment refuses to pin — and this line carries six two-byte middots. A render
    # sitting exactly at the cap would pass on one node and red on another.
    out += _wrap_ids(build["roster"])
    out.append("")
    # TOOL-aBoundedVerdict-11 S1 — the units table gets its own NESTED marker pair. The unattended
    # driver used to select unit rows out of the enclosing region by ROW SHAPE (`^| \[`), which also
    # matches the records table below, so every review and journal record counted as an unfinished
    # unit and `build-complete` could not pass on any build holding a record. The pair is nested
    # rather than a new GEN_REGIONS entry so the enclosing region's extent is byte-unchanged and the
    # three legs and two dossiers that bracket it keep working; what changes is that the units table
    # now has an ADDRESS a reader can name instead of a shape it has to guess.
    out.append(UNITS_OPEN)
    if build["units"]:
        # TOOL-dFramedEntrypoint-4 S4/S5 — ORDER and TIER join the roster, and the sort key becomes
        # the BUILD order rather than the path. Both values were already parsed and thrown away: tier
        # was a named group of HDR_RE discarded one line after the match, and order reached only the
        # order region. The LINK CELL STAYS FIRST and STATUS STAYS A WHOLE |-DELIMITED CELL, because
        # the unattended driver selects unit rows by `^| \[.*\]\(spec/` and terminal units by
        # `| (CLOSED|WONTDO) |`; inserting columns between them is safe, moving either is not.
        # Only ORDER can be empty — tier is mandatory in the header regex, so a row that exists has one.
        out += ["| Unit | Order | Tier | Status | Rev | Last change |", "|---|---|---|---|---|---|"]
        for u in sorted(build["units"], key=lambda x: (x.get("order") is None, x.get("order") or 0,
                                                       x["id"])):
            rel = u["path"].split(f"/builds/{build['slug']}/", 1)[1]
            label = f"{u['id']} — {u['title']}" if u["title"] else u["id"]
            order = str(u["order"]) if u.get("order") is not None else "—"
            out.append(f"| [{label}]({rel}) | {order} | {u.get('tier', '—')} | {u['status']} | "
                       f"rev-{u['rev']} | {u['date']} |")
    else:
        out.append("*No spec under this build carries a status header; the status above is declared "
                   "in the front matter.*")
    out.append(UNITS_CLOSE)
    # TOOL-dFramedEntrypoint-5 S4b — the derived folder sentence is GONE, and it was the record
    # selector's liveness assertion: nine arms detected a mis-segmented selector by noticing the
    # sentence went missing. What replaces it is an explicit NON-EMPTY assertion over the selector,
    # stated as a rendered fact rather than inferred from a sentence's presence. A build that holds
    # records and shows a zero here is a mis-segmented selector, which is exactly what the sentence
    # used to reveal by vanishing.
    recs = build.get("records") or []
    out += ["", f"Records: {len(recs)} bound to this build, across "
                f"{len(build['kinds'])} record folder(s)."]
    # THE TABLE IS GONE — the owner ruled records belong in the specs they serve, and unit 6 renders
    # them there. THE TWO COVERAGE JOINS STAY, and they are the only spec-to-record coverage signal in
    # this repo: hygiene check 21 grades record-to-spec and does not cover this direction. They are
    # COMPUTED from the build's records and units, never parsed from the table, so the data survived
    # the deletion — but the emitting branch did not, and re-emitting it is the point of S3.
    #
    # UNCONDITIONAL. Each join used to hide behind its own non-empty test, so a build with FULL
    # coverage rendered NOTHING and was indistinguishable from a build whose joins were never
    # computed. That is the absence-reads-as-coverage class, and full coverage is the COMMON case,
    # not the rare one.
    named = {i for r in recs for i in r.get("ids", [])}
    audited = {i for r in recs if r.get("kind") == "spec-audit" for i in r.get("ids", [])}
    own = [u["id"] for u in build["units"]]
    gap = [i for i in own if i not in named]
    agap = [i for i in own if i not in audited]
    # WRAPPED, through the helper written for these two lines (TOOL-dRetiredFork-18). Both are
    # graded by check 7 against the AUTHORED-prose entry cap, and both grow with every unit a build
    # carries, so an unwrapped list makes a build's unit COUNT the bound — 24 units rendered 509 and
    # 531 characters against 350. `_render_wrapped_ids` was written for exactly this and carried
    # selftest arms while nothing called it; arms that grade a helper in isolation cannot see that.
    # The `none` branches stay UNWRAPPED and unchanged: the helper appends its own terminator and
    # would render `Ids no record names.`, a different sentence, for the commonest case of all.
    out += [""] + (_render_wrapped_ids("Ids no record names:", gap) if gap else
                   ["Ids no record names: none — every unit id is named by a record."])
    # This line reports ids no spec-audit record names EVER, so a spec audited at rev-1 and since bumped
    # does not appear in it. The line below it is where "unaudited" is a claim the data supports, and
    # only for the ids a record PINS (TOOL-dTrueNorth-5 S5): an unpinned id is not judged there.
    out += [""] + (_render_wrapped_ids("Ids no `spec-audit` record has ever named:", agap) if agap
                   else ["Ids no `spec-audit` record has ever named: none — every unit id has one."])
    # UNCONDITIONAL, as both joins above are, and the none branch COUNTS the units a pin judged, so a
    # build no pinned record covers reads `0 of <n>` and never as a build whose specs are all audited.
    past = derive_past_pin_ids(build["units"], recs, build.get("root"))
    pinned = {i for r in recs if r.get("kind") == "spec-audit" for i in (r.get("pins") or {})}
    out += [""] + (_render_wrapped_ids("Ids whose spec moved past its audited revision:", past) if past else
                   [f"Ids whose spec moved past its audited revision: none — "
                    f"{sum(1 for i in own if i in pinned)} of {len(own)} unit id(s) carry a pin."])
    out.append(MARK_CLOSE)
    return "\n".join(out)


def derive_past_pin_ids(units: list, records: list, root: str) -> list:
    """`<id>@rev-<N>` for each unit whose header revision exceeds `N`, the highest pin any of the
    build's `spec-audit` records gives it (TOOL-dTrueNorth-5 S5), in unit order.

    The token names the PIN; the current revision is the units table's `rev` column, so it is not
    typed twice. A unit no record pins is not judged and is not returned.

    A unit every one of whose revisions past the pin is an audit's own fold is left out, by the
    predicate the deviation join asks, `design_lib.check_audit_fold` (TOOL-dFoldedAudit-6 S3): each
    such revision holds a §9 entry citing, by file stem, a `spec-audit` record of this build that names
    the unit. It cites only from `reviews/`, the population the join cites from (TOOL-dFoldedAudit-15
    S26), and every record's pins still count. `root` is what a record's path joins to, because it is
    repo-relative and a unit's is absolute.
    """
    top: dict = {}
    audits = []
    for r in records:
        if r.get("kind") != "spec-audit":
            continue
        if "/reviews/" in r["path"]:
            audits.append(r["path"])
        for i, n in (r.get("pins") or {}).items():
            top[i] = max(top.get(i, 0), n)
    return [f"{u['id']}@rev-{top[u['id']]}" for u in units
            if u["id"] in top and int(u["rev"]) > top[u["id"]]
            and not design_lib.check_audit_fold(read_text(u["path"]), u["id"],
                                                 range(top[u["id"]] + 1, int(u["rev"]) + 1), audits,
                                                 lambda p: read_text(os.path.join(root, p)))]


IDS_WRAP = 300


def _render_id_ranges(ids: list) -> str:
    """`FAMILY-slug-2 … FAMILY-slug-15` as `FAMILY-slug-2..15`, contiguous runs only.

    A TABLE cell cannot wrap the way `_render_wrapped_ids` wraps a paragraph, so the bindings row needs
    a shorter spelling rather than more lines. This is `TOOL-dUnstalledConvoy-13`: a record serving
    a build past about eleven units cannot fit the row under the entry cap BY CONSTRUCTION, because
    the row carries the filename, the path AND every id it serves. Measured at 505 characters for a
    fourteen-unit spec audit, against a 350 ceiling.

    The range spelling is not invented here — it is the one the AUTHORING grammar already accepts and
    expands, so a reader of the generated row and a reader of a hand-written `Serves:` line are
    reading the same notation. Only a run of consecutive ordinals sharing a family and slug collapses;
    anything else is emitted verbatim, so a gap can never be swallowed by the abbreviation.
    """
    if not ids:
        return ""
    out, i = [], 0
    while i < len(ids):
        head = ids[i]
        stem, _, num = head.rpartition("-")
        if not num.isdigit():
            out.append(head)
            i += 1
            continue
        j, last = i, int(num)
        while j + 1 < len(ids):
            nstem, _, nnum = ids[j + 1].rpartition("-")
            if nstem != stem or not nnum.isdigit() or int(nnum) != last + 1:
                break
            j += 1
            last = int(nnum)
        out.append(head if j == i else f"{stem}-{int(num)}..{last}")
        i = j + 1
    return " ".join(out)


def _render_wrapped_ids(prefix: str, ids: list, cap: int = IDS_WRAP, sep: str = " ", indent: str = "",
                        end: str = ".") -> list:
    """`<prefix> <id> <id> ….` as one or more lines, none wider than `cap`.

    Consecutive non-blank lines join into ONE markdown paragraph, so the wrap is invisible to a
    reader and the rendered text is unchanged — while every emitted line stays under the per-line
    entry cap check 7 enforces. Hit for real by a thirteen-unit build: the `spec-audit` gap line
    reached 399 characters against a 350 ceiling and the build could not be committed. The remedy
    must never be raising that ceiling, because this population grows with every unit a build
    carries, so a raise buys one build and reds the next. Same renderer-shaped class as
    `TOOL-dUnstalledConvoy-13` and NOT a fix for it: that row is the generated record-BINDINGS row,
    a different line with a different grammar, and it stays open.

    `sep`, `indent` and `end` are TOOL-dTrueNorth-3's, for the coverage region's list bullets: `sep`
    joins two ids and a wrapped line keeps its non-blank half, `indent` opens each continuation line,
    and `end` closes the last. The prefix takes a space before its first id unless it ends in one or
    in an opening parenthesis. The defaults render every present caller's lines byte for byte.
    """
    lines, cur, held = [], prefix, False
    for i in ids:
        if held and len(cur) + len(sep) + len(i) > cap:
            lines.append(cur + sep.rstrip())
            cur, held = indent, False
        if held:
            cur += sep
        elif cur and not cur.endswith((" ", "(")):
            cur += " "
        cur += i
        held = True
    lines.append(cur + end)
    return lines


def _wrap_ids(roster: list) -> list:
    """`ids` as one or more lines, none wider than IDS_WRAP. Empty roster renders no line at all."""
    if not roster:
        return []
    lines, cur = [], "ids"
    for i in roster:
        if len(cur) + 1 + len(i) > IDS_WRAP and cur != "ids":
            lines.append(cur)
            cur = "ids"
        cur += " " + i
    lines.append(cur)
    return lines


def derive_parallel_step(units: list) -> str:
    """`yes` where one step's units may run concurrently by M6's first two clauses, else `no`: a step
    of one unit; two units one of which consumes from the other; or two whose write sets meet by
    `design_lib.derive_write_meet`, the dispatcher's containment rule over the words that name a path, a root
    file included (TOOL-dGroundRules-25 S37, S38; TOOL-dGroundRules-32 S9). `unknown` for a step of two
    or more units one of which has no Files touched sub-head, whose write set nobody declared
    (TOOL-dGroundRules-32 S13). `yes` says only that the estimates are disjoint; `--dispatch` still
    decides."""
    # TOOL-aSurfacedLexicon-17 asked that the Parallel cell stop asserting concurrency from a shared order
    # alone. Answered here (TOOL-dDeclaredLoop-75 S24, observed by TOOL-dDeclaredLoop-66): the cell derives
    # from the step's declared write sets and its consumes-from edges, and says `no` or `unknown` wherever
    # it cannot prove the units disjoint.
    if len(units) < 2:
        return "no"
    if any(u.get("writes", ()) is None for u in units):
        return "unknown"
    for a, b in itertools.combinations(units, 2):
        if b["id"] in a.get("consumes", ()) or a["id"] in b.get("consumes", ()):
            return "no"
        if design_lib.derive_write_meet(a.get("writes"), b.get("writes")):
            return "no"
    return "yes"


def render_order(build: dict) -> str:
    """The BUILD ORDER region. Units sharing an `order` value are a step, and `derive_parallel_step`
    says whether its units may run concurrently; one line under the table says what that cell means
    (TOOL-dTotalRecall-53 S27)."""
    mo, mc = next((o, c) for n, o, c in GEN_REGIONS if n == "build-order")
    out = [mo, ""]
    steps = {}
    for u in build["units"]:
        if u.get("order") is not None:
            steps.setdefault(u["order"], []).append(u)
    if not steps:
        out.append("*No spec under this build declares an `order` verb; the build order is whatever "
                   "its authored plan states.*")
    else:
        out += ["| Step | Units | Parallel |", "|---|---|---|"]
        for n in sorted(steps):
            us = sorted(steps[n], key=lambda x: x["id"])
            ids = ", ".join(f"`{u['id']}`" for u in us)
            out.append(f"| {n} | {ids} | {derive_parallel_step(us)} |")
        # TOOL-dTotalRecall-53 S27: what the Parallel cell means, stated under the table it qualifies
        out += ["", "A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences "
                    "two of them whose write sets intersect at dispatch."]
        # RESIDUAL, stated rather than silently dropped: a unit with no verb is not ordered, and a
        # region that omitted it would read as a complete order while hiding a unit.
        rest = sorted((u["id"] for u in build["units"] if u.get("order") is None))
        if rest:
            out += ["", "Unordered: " + ", ".join(f"`{i}`" for i in rest) + "."]
    out.append(mc)
    return "\n".join(out)


def render_edges(build: dict) -> str:
    """The DEPENDENCY EDGE region. `parents:` is AUTHORED; the child set is DERIVED by inverting it.

    Slugs, never ids (fork 4). `rosters()` keys on an id's own slug component, so a slug joins no
    roster and this region leaves LIVE.md and both ledger shards byte-neutral. A bare id in a leading
    table cell would additionally ANCHOR via the extractor and rewrite the other build's `ids:` line.

    TOOL-dTotalRecall-6 S7 — the relation graph. The two lines stay `after`'s, then one line per other
    type the build declares and per inverse it receives, in the `[[front-matter]]` rows' order
    (`build["relation_types"]`), each list sorted. A slug in this tree is linked, any other is written
    `<slug> (not in this tree)`; a unit id or a tag is backticked, and only in the README whose front
    matter cites it. A pending target's ref is never rendered: the bytes would differ between clones.
    """
    mo, mc = next((o, c) for n, o, c in GEN_REGIONS if n == "build-edges")
    out = [mo, ""]
    known, inverses = build.get("known", ()), build.get("inverses", {})

    def render_target(e):
        if e["form"] != "slug":
            return f"`{e['target']}`"
        s = e["target"]
        return f"[{s}](../{s}/README.md)" if s in known else f"{s} (not in this tree)"

    declared: dict = {}
    for e in build["relations"]:
        declared.setdefault(e["type"], {})[e["target"]] = render_target(e)
    parents = declared.get(ORDER_TYPE, {})
    children = build.get("children", [])
    lines = [f"- **{label} builds:** " + ", ".join(vals[k] for k in sorted(vals))
             for label, vals in (("Parent", parents), ("Child", {s: f"[{s}](../{s}/README.md)" for s in children}))
             if vals]
    for kind, inverse in build["relation_types"]:
        if kind == ORDER_TYPE:
            continue
        if declared.get(kind):
            lines.append(f"- **{kind}:** " + ", ".join(declared[kind][k] for k in sorted(declared[kind])))
        if inverses.get(inverse):
            lines.append(f"- **{inverse}:** " + ", ".join(f"[{s}](../{s}/README.md)" for s in inverses[inverse]))
    out += lines or ["*This build declares no parent and no build declares it as one.*"]
    out.append(mc)
    return "\n".join(out)


#: A routing row names at most this many records, the newest by filename date, then counts the rest:
#: two of the longest record filename and the row's frame stay within the build-README entry cap.
ROUTE_NAMED = 2


def render_routes(build: dict) -> str:
    """The ROUTING region (TOOL-dTotalRecall-4 S5): one table routing a reader to each record of this
    build by purpose. The typed rows are read from `TYPED_RECORD_KINDS`, one per member that has a
    record, and every kind from the bindings `plan()` attached (`build["records"]`), never re-parsed,
    read once through `resolve_kind`, so a `logs` row holds a record bound by the retired token too;
    a row renders only where its purpose has a member, save `card ref`, which names the build's card
    ref and never reads it, so the region's bytes are the same on every node. A purpose with more
    than `ROUTE_NAMED` records names the newest by filename date and counts the rest under its folder.
    """
    mo, mc = next((o, c) for n, o, c in GEN_REGIONS if n == "build-routes")
    pre = build["readme"].rsplit("/", 1)[0] + "/"
    rows = []
    if build.get("run_tracked"):
        rows.append(("run state", "`RUN.md`"))
    if build["units"]:
        rows.append(("the units", "the units table above"))
    # TOOL-dTotalRecall-40 S1: each kind read once through `resolve_kind`, so a retired token routes as its alias.
    in_build = [(r["path"], resolve_kind(r.get("kind"))) for r in build.get("records", [])
                if r["path"].startswith(pre + "build/")]
    purposes = [("briefs", "prompts", [p for p in build["docs"] if p.startswith(pre + "prompts/")]),
                ("reviews", "reviews", [p for p in build["docs"] if p.startswith(pre + "reviews/")])]
    purposes += [(k, "build", [p for p, kind in in_build if kind == k]) for k in TYPED_RECORD_KINDS]
    purposes += [("research", "build", [p for p, kind in in_build if kind == "research"]),
                 ("logs", "build", [p for p, kind in in_build if kind == "log"])]
    for purpose, folder, paths in purposes:
        if not paths:
            continue
        dated = sorted(paths, key=lambda p: ((re.match(r"\d{4}-\d{2}-\d{2}", posixpath.basename(p))
                                              or re.match("", "")).group(0), posixpath.basename(p)),
                       reverse=True)
        names = []
        for p in dated[:ROUTE_NAMED]:
            name = f"`{posixpath.basename(p)}`"
            if folder == "reviews":
                text = (read_text_or_none(os.path.join(build.get("root") or "", p))[0] or "").split("\n")[:12]
                # The verdict's TOKEN, its leading upper-case words: an older record runs prose after it.
                verdict = next((re.match(r"[A-Z]+(?: [A-Z]+)*", ln[len("## Verdict:"):].strip())
                                for ln in text if ln.startswith("## Verdict:")), None)
                name += f" ({verdict.group(0)})" if verdict else ""
            names.append(name)
        more = len(dated) - len(names)
        rows.append((purpose, ", ".join(names) + (f" and {more} more under {folder}/" if more else "")))
    if build.get("backlog_open") is not None:
        rows.append(("open asks", f"`BACKLOG.md`, {build['backlog_open']} open"))
    rows.append(("card ref", f"`refs/gov/builds/{build['slug']}/card`"))
    out = [mo, "", "| Purpose | Read |", "|---|---|"]
    out += [f"| {purpose} | {cell} |" for purpose, cell in rows]
    out.append(mc)
    return "\n".join(out)


def render_coverage(build: dict) -> str:
    """TOOL-dTrueNorth-3 S3 — the COVERAGE region: one line naming the build, its clause, owned-node and
    spec counts and the cutoff, then one bullet per field the clause lists, an empty one reading `none`.

    It computes NOTHING: every field is `derive_carries_coverage`'s, the checker's, attached to the
    build by `plan()` under `coverage`, so this region and `--check-coverage` read one value. The
    uncarried, stale and ambiguous fields carry their count with their ids, a released clause renders
    `<id> <moved|retired|deferred> by <decision>`, and a derived spec its path relative to the build
    folder, in backticks, with its decision. A long list wraps onto two-space continuation lines one
    character inside `IDS_WRAP`, so no line, its closing parenthesis included, passes 300. With the key
    blank the region is one line saying coverage is not read and which key is blank. Armed, its head is
    the policy in force, `design.coverage <value>`, and `uncarried units` names each unit whose spec has a
    finding of its own (TOOL-dIndexedDesign-16 S10); under `off` no join is read and it says so.
    """
    mo, mc = next((o, c) for n, o, c in GEN_REGIONS if n == "build-coverage")
    cov = build.get("coverage") or {"state": "off", "key": CARRIES_KEY}
    out = [mo, ""]
    if cov["state"] == "off":
        out.append(f"*Coverage is not read: {cov['key']} is blank.*")
        out.append(mc)
        return "\n".join(out)
    e = cov["entry"]
    if e is None:
        raise Problem(f"{build['readme']}: renders a coverage region for {build['slug']}, which is no chain "
                      f"build of the design view")
    policy = cov["policy"]["design.coverage"]
    out += [f"design.coverage {policy}", ""]
    if policy == "off":
        out += ["*Coverage is not read: design.coverage is off.*", mc]
        return "\n".join(out)
    base = build["readme"].rsplit("/", 1)[0] + "/"
    by_path = {str(u["path"]).replace("\\", "/"): u["id"] for u in build.get("units") or () if u}
    units = dict.fromkeys(next((i for path, i in by_path.items() if path.endswith("/" + p)), p) for p in e["by_spec"])
    out += [f"Coverage of {build['slug']}'s {len(e['clauses'])} clause(s) and {len(e['nodes'])} owned "
            f"node(s), over {len(e['specs'])} spec(s) at or after {CARRIES_KEY} {cov['cutoff']}:", "",
            f"- carried whole: {len(e['whole'])}"]
    # (bullet, items, counted): a counted field renders `<n> (<ids>)`, any other its items or `none`.
    for head, items, counted in (
            ("- carried in parts:", e["split"], True),
            ("- moved, retired or deferred:", [f"{c} {k} by {d}" for c, k, d in e["released"]], False),
            ("- uncarried:", e["uncarried"], True),
            ("- stale:", e["stale"], True),
            ("- ambiguous:", e["ambiguous"], True),
            ("- owned nodes no spec names:", e["unnamed"], False),
            ("- uncarried units:", list(units), False),
            ("- specs derived from no clause:",
             [f"`{p[len(base):] if p.startswith(base) else p}` ({d})" for p, d in e["derived"]], False),
            ("- clauses the token arm cannot see:", e["blind"], False)):
        out += _render_wrapped_ids(f"{head} {len(items)} (" if counted else head, items or ["none"],
                                   IDS_WRAP - 1, ", ", "  ", ")" if counted else "")
    out.append(mc)
    return "\n".join(out)


REGION_RENDERERS = {
    "build-index": render_region,
    "build-coverage": render_coverage,
    "build-order": render_order,
    "build-edges": render_edges,
    "build-routes": render_routes,
}

# TOOL-dFramedEntrypoint-5 S4c — `strip_records_sentence`, `RECORDS_SENTENCE` and `RECORDS_ANCHOR`
# were RETIRED here. They existed to remove an AUTHORED copy of a sentence this generator also
# rendered, so the tree carried one and not two. This unit stops rendering that sentence, and a
# remover whose subject is no longer generated is not inert: it deletes an author's sentence and
# writes nothing in its place, which is the prose-eating class the module's own `apply_region`
# warning names. Retired in the same commit that removes its subject rather than left to be
# rediscovered by whoever next writes the words "Records live under" in a build README.
def apply_front_matter_ids(readme_text: str, roster: list, readme: str) -> str:
    """Rewrite the front matter's `ids:` line from the roster, in place.

    Bounded exactly like `apply_region`: only the ONE line whose key is `ids` inside the front-matter
    block is touched, and the block ends at the first closing `---`. `parse_front_matter` has already
    proved the block opens at line 1 and closes, so this walk cannot run away; it still refuses
    rather than guessing if the key is absent, because writing a key that was never there would make
    this function a scaffolder, which it is not.
    """
    lines = readme_text.split("\n")
    want = ("ids: " + " ".join(roster)).rstrip()
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            break
        if line.startswith("ids:"):
            lines[i] = want
            return "\n".join(lines)
    raise Problem(f"{readme}: front matter has no 'ids:' line to rewrite")


def remove_front_matter_status(readme_text: str, readme: str) -> str:
    """Take the scaffold's `status:` line out of the front matter, that one line and nothing else
    (TOOL-dSteadyHold-3 S2). `plan` calls it only for a build `collect` flagged `status_retired`.

    Bounded exactly like `apply_front_matter_ids`: the walk starts below line 1's `---` and stops at
    the first closing `---`, so a `status:` line in the prose below the front matter is never read. The
    line is found by `parse_front_matter_key`, the rule that flagged the build, and an absent key is
    refused, since a flagged build with no line to take out means the two readers disagree again.
    """
    lines = readme_text.split("\n")
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            break
        if ":" in line and parse_front_matter_key(line) == "status":
            return "\n".join(lines[:i] + lines[i + 1:])
    raise Problem(f"{readme}: front matter has no 'status:' line to take out")


def apply_region(readme_text: str, region: str, readme: str,
                 mark_open: str = MARK_OPEN, mark_close: str = MARK_CLOSE) -> str:
    """Replace the marked slice EXACTLY. Never a regex substitution over the whole file: this
    generator owns a region inside an AUTHORED file, and getting it wrong eats prose.

    A THIN CALLER of the kit's `set_region` (TOOL-dLinkedLibrary-18 S6): column 0, exact equality
    after ONE trailing CR, a marker-prefixed line refused, exactly one pair, close after open — the
    contract the awk readers in the unattended kit hold. `region` is rendered with its own two marker
    lines, so the body written is the lines between them.

    A document holding each marker once, both whole lines and in order, and a body holding neither, is
    spliced here without a walk over its lines: none of `set_region`'s refusals is possible there, and its
    answer is these bytes. Anything else is `set_region`'s to write or refuse (TOOL-dLightToll-3 S4)."""
    body = "".join(l + "\n" for l in region.split("\n")[1:-1])
    if readme_text.count(mark_open) == 1 == readme_text.count(mark_close) \
            and mark_open not in body and mark_close not in body:
        o, c = f"\n{readme_text}".find(f"\n{mark_open}\n"), readme_text.find(f"\n{mark_close}\n")
        if 0 <= o < c:
            return readme_text[:o + len(mark_open) + 1] + body + readme_text[c + 1:]
    try:
        return set_region(readme_text, mark_open, mark_close, body)
    except RegionError as e:
        # NAMES THE PAIR IT WAS CALLED WITH, not the module constants. "Preserved verbatim per named
        # pair" is impossible for a message built from the constants: it would be both unchanged and
        # wrong about a different region (TOOL-aRuledFrontispiece-1 S3a).
        if e.rule == "absent":
            raise Problem(f"{readme}: no '{mark_open}' / '{mark_close}' marker pair — the generated "
                          f"region has nowhere to go, and a README without one leaves the index silently")
        if e.rule == "order":
            raise Problem(f"{readme}: the '{mark_close}' marker precedes its opening one")
        raise Problem(f"{readme}: expected exactly one well-formed '{mark_open}' marker pair: {e}")


def derive_last_record(build: dict, asks) -> str:
    """TOOL-aMendedFleet-12 S1 — the newest date this build's own tracked records carry.

    Four sources, every one already in hand: the front matter's `opened`, each unit's status-header
    date, the leading date of each tracked record filename, and the `filed` date of each ask homed in
    the build's `BACKLOG.md`. No git history and no clock, so the module docstring's no-history
    contract still holds. A date that is not a real calendar date is a named refusal, not a traceback.
    """
    dates = [build["fm"]["opened"]] + [u["date"] for u in build["units"]]
    dates += [mo.group(0) for mo in (re.match(r"\d{4}-\d{2}-\d{2}", os.path.basename(p))
                                     for p in build["docs"]) if mo]
    dates += [a.filed for a in asks]
    for d in dates:
        try:
            datetime.date.fromisoformat(d)
        except ValueError:
            raise Problem(f"{build['readme']}: '{d}' is a record date of this build and not a real "
                          f"calendar date, so LIVE_DORMANT_DAYS cannot measure from it") from None
    return max(dates)


LANDED_NOT_INSTALLED = "not-installed: drift-audit"


def read_landed_unclosed(root: str, conf: dict, resolve=None) -> dict | None:
    """TOOL-aMendedFleet-13 S1, S4, S5 — drift-audit's own spec-status signal record, or None.

    Blank or absent returns None and never resolves, let alone imports, the drift kit (S6). Set to
    `1`, it calls `signal_spec_status` through the kit's own `Ctx`, `load_conf` and
    `load_project_layer`, base ref `HEAD` because the signal never reads it, so the join is the drift
    kit's and is restated nowhere here. The kit is a declared slot (PLAY-dOrderedCharter-17 S4): one
    that does not resolve returns `{"slot": LANDED_NOT_INSTALLED}`, which the column renders, and
    stderr carries the `slot point.memory.live-column · <state>` line in every case. Every other
    failure is a named Problem before anything is written: an illegal value, a drift-kit refusal
    carried with its own text, and an EMPTY evidence population, whose every zero would be a
    reassuring one.
    """
    raw = (conf.get("LIVE_LANDED_UNCLOSED") or "").strip()
    if raw not in ("", "1"):
        raise Problem(f"LIVE_LANDED_UNCLOSED='{raw}' is not one of its two legal values, "
                      f"blank (off) or 1 (on)")
    if not raw:
        return None
    try:
        kit = (resolve or backlog.resolve_kit_dir)("drift-audit", "drift_report.py",
                                                   os.path.dirname(os.path.abspath(__file__)))
    except LookupError:
        # PLAY-dOrderedCharter-17 S4: a declared slot, never a refusal. The column names the state.
        print(f"build-index: slot point.memory.live-column · {LANDED_NOT_INSTALLED}", file=sys.stderr)
        return {"slot": LANDED_NOT_INSTALLED}
    sys.path.insert(0, str(kit))
    import drift_report  # noqa: PLC0415 — deferred: only a set key may import the sibling kit
    rootp = pathlib.Path(root)
    try:
        ctx = drift_report.Ctx(rootp, drift_report.load_conf(rootp),
                               drift_report.load_project_layer(rootp), "HEAD")
        record = drift_report.signal_spec_status(ctx)
    except drift_report.DriftError as exc:
        raise Problem(f"LIVE_LANDED_UNCLOSED=1: the drift-audit kit refused: {exc}") from None
    if not record.get("evidence_files"):
        raise Problem(f"LIVE_LANDED_UNCLOSED=1: drift-audit's {record.get('signal')} join read an EMPTY "
                      f"evidence population (EVIDENCE_GLOBS resolves to no tracked file), so every "
                      f"Landed-unclosed count would be a reassuring zero")
    print("build-index: slot point.memory.live-column · %s"
          % ("filled" if record.get("detail") else "searched-empty"), file=sys.stderr)
    return record


# TOOL-aMeasuredDrag-3. The coverage, derived once per `--check --with-verdicts` call. `main()` sets a
# dict for that call alone, where check 29's verb and `plan()` read it over one root and one conf (the
# key carries `building`, whose derivation differs), and
# resets it to None after. None reads through, which the selftest needs: its arms re-read one fixture
# root after changing its tree.
_COVERAGE_MEMO = None


def read_carries_coverage(root: str, conf: dict, resolve=None, building: bool = False) -> dict:
    """TOOL-dTrueNorth-3 S2 — the carries join's coverage, the ONE read the coverage region and
    `--check-coverage` share, so the two cannot disagree.

    Blank `CARRIES_KEY` returns `{"state": "off", "key": CARRIES_KEY}` and resolves nothing. Set, it
    reaches the coverage function and returns its `derive(root, conf=conf)` whole, handed this
    module's parse of the conf so the two read one value of each key (TOOL-dTrueNorth-16 S14):
    `{"state": "armed", "cutoff", "policy", "builds", ...}`, `builds` keyed by every chain build of the design
    view. A checker that is not there or does not load, and a refusal it raises, are each a named
    Problem before anything is written, carrying whatever the checker printed on its way to refusing.

    WHY THE JOIN SITS OUTSIDE THIS KIT (S26). The grammar and the population are `design_lib.py`'s,
    inside the kit; the join is gov's own checker, `CARRIES_CHECKER` in this kit directory's parent,
    reached by path ONLY under a set `CARRIES_KEY`, as `read_landed_unclosed` reaches a sibling kit
    only under its key, and never shipped, so an adopter leaving the key blank never needs it.
    `resolve`, the shape `read_landed_unclosed` takes, is a stand-in for that reach: called with the
    checker's path, it returns the coverage function, and the self-test passes a stub, so its coverage
    arms run in an adopter that holds no checker (S16). Unset, the checker loads by path with no
    bytecode cache written.
    """
    if not (conf.get(CARRIES_KEY) or "").strip():
        return {"state": "off", "key": CARRIES_KEY}
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), CARRIES_CHECKER)
    key = (root, path, resolve, building)
    if _COVERAGE_MEMO is not None and key in _COVERAGE_MEMO:
        return _COVERAGE_MEMO[key]
    if resolve is None and not os.path.isfile(path):
        raise Problem(f"{CARRIES_KEY} is set and {CARRIES_CHECKER} is not in this kit directory's parent "
                      f"({path}), so the coverage cannot be read")
    said = io.StringIO()
    cache, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    mod = None
    try:
        with contextlib.redirect_stdout(said):
            if resolve is not None:
                derive = resolve(path)
            else:
                spec = importlib.util.spec_from_file_location("check_spec_tokens", path)
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                derive = mod.derive_carries_coverage
            # TOOL-aLightenedLoop-1 S4: `building` is passed only when asked, so a two-argument
            # stand-in still serves every reader that does not ask.
            value = derive(root, conf=conf, building=True) if building else derive(root, conf=conf)
    except Exception as exc:  # noqa: BLE001 — narrowed below: only the checker's own refusals are Problems
        # The refusal class is the one the checker loaded, read through its own cached load
        # (TOOL-dTrueNorth-31 S11), so a namesake `design_lib` in the slot cannot hide it; an injected
        # `resolve`'s stand-in brings its own module, read from the slot as before.
        if isinstance(exc, (ImportError, SyntaxError)):
            known = True
        elif mod is not None and hasattr(mod, "load_design_lib"):
            known = isinstance(exc, mod.load_design_lib().DesignRefusal)
        else:
            dl = sys.modules.get("design_lib")
            known = bool(dl) and isinstance(exc, dl.DesignRefusal)
        if not known:
            raise
        echo = " ".join(said.getvalue().split())
        raise Problem(f"{CARRIES_KEY} is set and the carries join refused, so the coverage cannot be read: "
                      f"{exc}" + (f" (it printed: {echo})" if echo else "")) from None
    finally:
        sys.dont_write_bytecode = cache
    if value.get("state") != "armed":
        value = {"state": "off", "key": CARRIES_KEY}
    if _COVERAGE_MEMO is not None:
        _COVERAGE_MEMO[key] = value
    return value


def derive_landed_counts(record: dict, builds: list, m: str) -> dict:
    """TOOL-aMendedFleet-13 S2 — the signal's detail rows counted per build, every build keyed.

    A row counts for a non-terminal build only when its (file, id) pair is one of that build's units
    in this generator's TRACKED reading: the signal globs the filesystem, so an untracked spec reaches
    it, and the pair keeps the render a function of the tracked tree. Terminal builds count zero. A
    not-installed slot record keys every build to its state word (PLAY-dOrderedCharter-17 S4).
    """
    if "slot" in record:
        return {b["slug"]: record["slot"] for b in builds}
    counts = {}
    rows = {(r["file"], r["id"]) for r in record.get("detail") or ()}
    for b in builds:
        marker = "/builds/" + b["slug"] + "/"
        own = {(f"{m}{marker}{u['path'].replace(os.sep, '/').split(marker, 1)[1]}", u["id"])
               for u in b["units"]}
        counts[b["slug"]] = 0 if b["status"] in TERMINAL else len(own & rows)
    return counts


LIVE_BLOCKER_HEADING = "## Open BLOCKER asks"


def render_live_blockers(reading: dict) -> list:
    """The `## Open BLOCKER asks` section's lines, or nothing when no OPEN ask carries SEV BLOCKER.

    TOOL-dUnstuckLanding-16 S5. Read from the ask FOLD this generator already computes and never from
    any one writer's ask grammar: a BLOCKER belongs in front of the owner whatever filed it, and the
    alternative — parsing the unattended driver's inherited-red text — would be a contract spelled in
    two kits with no parity gate. One line per ask, linking its home build's BACKLOG and carrying the
    view's excerpt of its text, which is far inside check 7's per-line entry cap. An escalated
    inherited-red ask's text opens on the leg, so the excerpt names it.

    WHAT IT DOES NOT CHECK: why an ask is BLOCKER, or whether it still should be. It lists the fold's
    verdict and nothing more. EMPTY renders NOTHING, not an empty heading, so a tree with no BLOCKER
    ask renders LIVE.md byte-identical to the render before this section existed.
    """
    corpus, fold = reading.get("corpus"), reading.get("fold")
    if corpus is None or fold is None:
        return []
    excerpt = reading.get("excerpt", backlog.EXCERPT_DEFAULT)
    asks = [a for parsed in corpus.files for a in parsed.asks
            if fold.statuses.get(a.id) == "OPEN" and fold.severities.get(a.id) == "BLOCKER"]
    if not asks:
        return []
    asks.sort(key=backlog.build_ask_sort_key)
    out = ["", LIVE_BLOCKER_HEADING, ""]
    for a in asks:
        out.append(f"- [{a.id}](builds/{a.slug}/BACKLOG.md) · {a.slug} · "
                   f"{backlog.render_summary_cell(a.text, excerpt)}")
    return out


LIVE_OVERLAP_HEADING = "## Design overlaps"


def render_live_overlaps(open_pairs: dict, conf: dict | None = None) -> list:
    """The `## Design overlaps` section's lines (TOOL-dIndexedDesign-2 S5), `open_pairs` what
    `design_lib.derive_open_overlaps` answers by build: one line per build holding an unacknowledged unit pair,
    or the one line `none`. Each line is cut in bytes at check 7's entry cap, `ENTRY_CAP_CHARS`, so it holds
    whichever unit that check counts. It reads no policy: the view is the same under every `design.overlap`."""
    cap = int((conf or {}).get("ENTRY_CAP_CHARS") or 300)
    out = ["", LIVE_OVERLAP_HEADING, ""]
    for slug, (pairs, others, paths) in sorted(open_pairs.items()):
        line = (f"- {slug} · {pairs} unacknowledged unit pair(s) · with {design_lib.render_overlap_names(others)} · "
                f"paths: {design_lib.render_overlap_names(paths)}")
        out.append(line.encode("utf-8")[:cap].decode("utf-8", "ignore") if cap else line)
    return out if open_pairs else out + ["none"]


def render_live(builds: list, m: str, conf: dict | None = None, reading: dict | None = None,
                landed: dict | None = None, grammar=None, overlaps: dict | None = None) -> str:
    # `overlaps`, the design index by build, renders its section; None, a caller that read none, renders no section.
    # `grammar`, the slug grammar, labels each build link through `render_label`, so a `shown` date
    # renders beside the slug and never inside an id; None, and under `none`, the bare slug.
    # LIVE_DORMANT_DAYS (TOOL-aMendedFleet-12): blank or absent renders the file this function always
    # rendered, byte for byte; anything else must be a positive whole number of days or it refuses.
    raw = ((conf or {}).get("LIVE_DORMANT_DAYS") or "").strip()
    if raw and (not re.fullmatch(r"[0-9]+", raw) or int(raw) == 0):
        raise Problem(f"LIVE_DORMANT_DAYS='{raw}' is not a positive whole number of days; LIVE.md "
                      f"marks a build dormant by it, so an unusable value must name itself")
    live = [b for b in builds if b["status"] not in TERMINAL]
    out = [
        GEN_HEADER,
        f"# {m}/LIVE.md — builds with at least one non-terminal unit",
        "",
        "Derived, never authored: a build leaves this file when every one of its units reaches a",
        "terminal status. Nothing here is edited by hand.",
        "",
    ]
    head, rule, extra = "| Build | Status | Node | Opened | Streams | Ids (n) |", "|---|---|---|---|---|---|", {}
    if live and raw:
        # The ANCHOR is the newest last-record date across EVERY build, terminal ones included, and
        # never the clock: a clock anchor would stale this file with no commit. ONE table, active rows
        # first, because the kickoff card counts rows under one header (S3).
        corpus = (reading or {}).get("corpus")
        homes = {f.path: f.asks for f in corpus.files} if corpus else {}
        last = {b["slug"]: derive_last_record(b, homes.get(f"{m}/builds/{b['slug']}/BACKLOG.md", ()))
                for b in builds}
        anchor = max(last.values())
        who = min(s for s, d in last.items() if d == anchor)
        day = datetime.date.fromisoformat(anchor)
        for b in live:
            gap = (day - datetime.date.fromisoformat(last[b["slug"]])).days
            extra[b["slug"]] = (last[b["slug"]], "dormant" if gap > int(raw) else "active")
        live = sorted(live, key=lambda b: extra[b["slug"]][1] == "dormant")   # stable: slug order kept
        out += [f"Dormant: no record dated within {raw} days of {anchor}, the newest record date in "
                f"this tree ({who}).", ""]
        head, rule = head + " Last record | Activity |", rule + "---|---|"
    if live and landed is not None:
        # TOOL-aMendedFleet-13 S3: after TOOL-aMendedFleet-12's column pair and its sentence.
        out += ["Landed-unclosed: the build's non-terminal units whose id tracked product source cites, "
                "by drift-audit's non_terminal_specs_cited_by_product_source join. A candidate to "
                "close, not a verdict.", ""]
        head, rule = head + " Landed-unclosed |", rule + "---|"
    if live:
        # A COUNT, not the list. This file is in check 7's entry-budget population and the build
        # README's region is not, so the full roster renders there and a bounded number renders here:
        # a ten-id row measured 316 chars against a 300-char cap, on a file with no slack.
        out += [head, rule]
        for b in live:
            fm = b["fm"]
            tail = " {} | {} |".format(*extra[b["slug"]]) if extra else ""
            tail += f" {landed.get(b['slug'], 0)} |" if landed is not None else ""
            label = grammar.render_label(b["slug"], fm.get("opened")) if grammar else b["slug"]
            out.append(
                f"| [{label}](builds/{b['slug']}/README.md) | {b['status']} | {fm['node']} | "
                f"{fm['opened']} | {fm['streams']} | {len(b['roster'])} |{tail}"
            )
    else:
        out.append("*No live build.*")
    if overlaps is not None:
        out += render_live_overlaps(overlaps, conf)
    out += render_live_blockers(reading or {})
    return "\n".join(out) + "\n"


def render_shards(builds: list, m: str, grammar=None) -> dict:
    months: dict = {}
    for b in builds:
        months.setdefault(b["fm"]["opened"][:7], []).append(b)
    out = {}
    for month, rows in months.items():
        body = [
            GEN_HEADER,
            f"# {m}/ledger/{month}.md — builds opened in {month}",
            "",
            "Frozen once the month passes: its inputs stop changing, so no rotation rule is needed.",
            "",
            # TOOL-aMendedFleet-81: only what a build cannot change after its month, so the sentence
            # above is true. Status, streams and the id count moved a month late; LIVE.md carries them.
            "| Build | Node | Opened |",
            "|---|---|---|",
        ]
        for b in sorted(rows, key=lambda x: x["slug"]):
            fm = b["fm"]
            label = grammar.render_label(b["slug"], fm.get("opened")) if grammar else b["slug"]
            body.append(
                f"| [{label}](../builds/{b['slug']}/README.md) | {fm['node']} | {fm['opened']} |"
            )
        out[f"{m}/ledger/{month}.md"] = "\n".join(body) + "\n"
    return out


def _marker_index(lines: list, mark: str):
    """The index of a marker line, or None. Same COLUMN-0, one-trailing-CR contract as apply_region."""
    for i, l in enumerate(lines):
        if check_marker_line(l, mark):
            return i
    return None


SLOT_LIMITS = "build-readme-slot-limits.txt"
SLOT_HIGHWATER = "build-readme-slot-highwater.txt"

# TOOL-dFramedEntrypoint, round-3 HIGH. Every reader of the two files above resolved them from
# `__file__`, so nothing could point them at a fixture — and that is exactly why the arms covering
# `cmd_bump` twice ended up RESTATING its filter inline instead of calling it: the verb writes into
# the installed kit directory, so an arm that called it would have rewritten this repo's own
# high-water file. One seam fixes the class. Production resolves from `__file__` as before; the
# selftest sets the override, calls the real verb, and asserts on real bytes.
_SLOT_DATA_DIR = None


def resolve_slot_data_dir():
    """Where the two slot declaration files live. Overridable ONLY so an arm can call the verbs."""
    return pathlib.Path(_SLOT_DATA_DIR) if _SLOT_DATA_DIR \
        else pathlib.Path(__file__).resolve().parent


def read_slot_table(path: str) -> dict:
    """`heading -> int | None` from a tab-separated declaration file. None is the UNARMED state.

    A COMMENT IS A LINE WITH NO TAB, never a line starting with `#`. Every canonical slot heading
    starts with `#`, so the obvious comment predicate ate every data row: the table parsed to empty
    and the leg reported five slots UNARMED, which reads exactly like a deliberate configuration.
    Found by running the verb, and it is the reason `check_slot_table` below exists — a data file
    that parses to nothing must be a refusal, not a plausible state.
    """
    out = {}
    for raw in read_text(path).split("\n"):
        if not raw.strip() or "\t" not in raw:
            continue
        head, _tab, val = raw.partition("\t")
        head, val = head.strip(), val.strip()
        if not head:
            continue
        out[head] = int(val) if val.isdigit() else None
    return out


def check_slot_table(limits: dict, where: str) -> None:
    """Both directions over the declared ceilings. Runs whether or not any README is BOUND.

    An earlier cut checked this only while grading a bound file, so with an empty population a
    completely unparsed limits file reported as deliberate UNARMED slots. A declaration's integrity
    cannot depend on whether anything happens to be using it.
    """
    canon = [h for h, _e, _b in SLOT_CANON]
    for h in canon:
        if h not in limits:
            raise Problem(f"{where} has NO ROW for the canonical slot `{h}`; a slot nobody priced is "
                          f"a slot nobody decided about, which is not the same as one deliberately "
                          f"left unarmed")
    for h in limits:
        if h not in canon:
            raise Problem(f"{where} carries a row for `{h}`, which SLOT_CANON does not declare — a "
                          f"ceiling outliving its slot silently widens what it was written to bound")


def measure_slot_sizes(readme_text: str) -> list:
    """`[(heading, bytes)]` over the AUTHORED slice of each canonical slot, in canon order.

    A slot runs from its heading line to the line before the next canonical heading; the LAST slot
    stops at the authored roster pair where one is present and at the first generated marker
    otherwise. Stopping unconditionally at the generated marker would bill the roster table to the
    parked-decisions slot, which unit 1's non-goals forbid touching.

    BYTES, not characters — and the reason is not the one an earlier draft gave. The hygiene entry cap
    is DECLARED in characters; what its own comment refuses to pin is awk's `length()`, which counts
    bytes or characters depending on the build and the locale. This check is Python, where the choice
    is explicit, and it picks bytes so the verdict is node-independent by construction.
    """
    lines = readme_text.split("\n")
    stop = len(lines)
    for _n, mo, _mc in GEN_REGIONS:
        i = _marker_index(lines, mo)
        if i is not None:
            stop = min(stop, i)
    po = _marker_index(lines, PLAN_OPEN)
    if po is not None and po < stop:
        stop = po
    heads = {h: None for h, _e, _b in SLOT_CANON}
    idx = []
    for i in range(0, stop):
        if lines[i] in heads:
            idx.append((i, lines[i]))
    out = []
    for n, (i, h) in enumerate(idx):
        end = idx[n + 1][0] if n + 1 < len(idx) else stop
        out.append((h, len("\n".join(lines[i + 1:end]).strip().encode("utf-8"))))
    return out


# The `readme-slot` cap's mode, asked of the policy kit ONCE per run (TOOL-dGroundRules-9): None
# until the first slot over its ceiling asks.
_SLOT_MODE = None


def read_slot_mode(root: str) -> tuple:
    """`(mode, rule)` of the `readme-slot` cap, a family: its values stay the declared ceilings, and the
    policy kit's `budgets.resolve_caps` answers only whether a breach warns or refuses, the kit found by
    `backlog.resolve_kit_dir` from this kit. Asked once per run and kept. No kit, or any refusal of the
    reader, is `refuse`, as before this unit, and the reason prints once."""
    global _SLOT_MODE
    if _SLOT_MODE is not None:
        return _SLOT_MODE
    why = ""
    try:
        kit = str(backlog.resolve_kit_dir("policy", "budgets.py", pathlib.Path(__file__).resolve().parent))
        if kit not in sys.path:
            sys.path.insert(0, kit)
        import budgets  # the policy kit's caps module, found above
        try:
            answer = budgets.resolve_caps(["readme-slot"], root)["readme-slot"]
            _SLOT_MODE = (answer.mode, answer.rule)
        except budgets.policy.Refusal as exc:
            why = f"the policy reader refused: {exc}"
    except (LookupError, ImportError) as exc:
        why = f"no policy kit answered: {exc}"
    if _SLOT_MODE is None:
        _SLOT_MODE = ("refuse", f"{why}; a slot over its ceiling refuses as before")
        print(f"build-index: {_SLOT_MODE[1]}")
    return _SLOT_MODE


def scan_slot_budget(root: str, conf: dict, rel: str) -> tuple:
    """`(hard, advisory)` for one build README. Hard fails the bar; advisory never does. A slot over
    its declared ceiling is hard under the `readme-slot` cap's `refuse` and a `BUDGET WARN` advisory
    under `warn` (TOOL-dGroundRules-9), `read_slot_mode` deciding. Each advisory is `(line, marker)`,
    the marker the runner's `gate-warn` line its printer prints after it (TOOL-dWitnessedBar-29 S2),
    built by the policy kit's `render_warn_marker`, and empty where no policy kit loads."""
    here = resolve_slot_data_dir()
    limits_p, hw_p = str(here / SLOT_LIMITS), str(here / SLOT_HIGHWATER)
    if not os.path.exists(limits_p):
        raise Problem(f"{SLOT_LIMITS} is absent at {limits_p}; a slot budget with no declared "
                      f"ceilings would grade nothing and report clean")
    limits = read_slot_table(limits_p)
    highs = read_slot_table(hw_p) if os.path.exists(hw_p) else {}
    check_slot_table(limits, SLOT_LIMITS)
    hard, adv = [], []
    for head, size in measure_slot_sizes(read_text(os.path.join(root, rel))):
        cap, hw = limits.get(head), highs.get(head)
        if cap is not None and size > cap:
            mode, rule = read_slot_mode(root)
            if mode == "warn":
                adv.append((f"BUDGET WARN — readme-slot · {rel} `{head}` · {size} bytes over {cap} · {rule}",
                            f"readme-slot · `{head}` {size} bytes over {cap}"))
            else:
                hard.append(f"    {rel} — slot `{head}` is {size} B over its declared ceiling of {cap} B · {rule}")
        elif hw is not None and size > hw:
            read_slot_mode(root)  # loads the policy kit's module once, the marker's factory
            adv.append((f"    {rel} — slot `{head}` is {size} B, past its recorded high-water of "
                        f"{hw} B and under its {cap} B ceiling",
                        f"slot `{head}` {size} B over high-water {hw} B"))
    budgets = sys.modules.get("budgets")
    adv = [(line, budgets.render_warn_marker(rel, detail) if budgets else "") for line, detail in adv]
    return hard, adv


def scan_unarmed_slots() -> list:
    """Canonical slots whose declared ceiling is blank — the ANNOUNCED unarmed state."""
    here = resolve_slot_data_dir()
    p = str(here / SLOT_LIMITS)
    if not os.path.exists(p):
        return []
    limits = read_slot_table(p)
    return [h for h, _e, _b in SLOT_CANON if limits.get(h) is None]


def read_contract_registry(root: str, conf: dict) -> set:
    """The build READMEs the heading canon BINDS. Bound rows only; see `read_contract_rows` for both.

    TOOL-dFramedEntrypoint-3 REPLACED unit 1's behaviour here: an absent registry was the empty set,
    which is a pass, and is now a refusal. Unit 1 shipped the permissive form deliberately so it did
    not depend on a file unit 3 had not written; this is the handover, and it is stated in both specs
    rather than left as two specs disagreeing.
    """
    bound, _exempt = read_contract_rows(root, conf)
    return bound


def read_contract_rows(root: str, conf: dict) -> tuple:
    """`(bound, exempt)`, the paths of each binding, from the declared registry. An absent file REFUSES.

    A LEDGER POPULATION since TOOL-dWitnessedBar-16 S7, keyed by `path` and `binding`, read through
    the factory's `read_rows`; its `exempt-pin:` line retired, the shrink of the exempt rows graded
    against the base instead (`check_contract_registry`). A home whose first line is no ledger header
    REFUSES: the old grammar has no reader here (S12), and the adopter's step converts it.
    """
    rel = os.path.join(conf["MEMORY_ROOT"], CONTRACT_REGISTRY).replace(os.sep, "/")
    full = os.path.join(root, conf["MEMORY_ROOT"], CONTRACT_REGISTRY)
    if not os.path.exists(full):
        raise Problem(f"{rel} is absent; the heading canon and the slot budgets would then bind "
                      f"nothing and report clean, which is coverage of nothing")
    try:
        LL.parse_header(read_text(full).split("\n", 1)[0])
    except ValueError:
        raise Problem(f"{rel}: its first line is no ledger header, so it is not in the ledger grammar "
                      f"this reader reads; run its kit's `[[upgrade]]` step to convert it") from None
    keyed, bad = LL.read_rows(full, len(CONTRACT_FIELDS))
    if bad:
        raise Problem(f"{rel}: {LL.render_malformed(bad[0])}")
    bound, exempt = set(), set()
    for path, binding in keyed:
        if binding not in CONTRACT_BINDINGS:
            raise Problem(f"{rel}: the row for `{path}` binds `{binding}`, which is neither "
                          f"{' nor '.join(CONTRACT_BINDINGS)}")
        (bound if binding == "bound" else exempt).add(path)
    return bound, exempt


def _render_contract_fixture(rows: list, lead: str = "") -> str:
    """A contract registry in the ledger grammar for the self-test: the header the memory-tree
    descriptor's `[[ledger]]` table renders, `lead`'s comment lines, then one row per `(path, binding)`."""
    reg = LL.Registration("readme-contract", (), "site", CONTRACT_FIELDS, "hunk", "declared-set", CONTRACT_REGISTRY, "")
    return (LL.render_header(reg) + "\n" + lead
            + "".join("\t".join([p, b, "1", "abcdef12", "seeded"]) + "\n" for p, b in rows))


def check_contract_registry(root: str, conf: dict, tracked: list) -> None:
    """Both directions, plus the exempt rows' shrink against the base. Every failure names the row or the path."""
    rel = os.path.join(conf["MEMORY_ROOT"], CONTRACT_REGISTRY).replace(os.sep, "/")
    bound, exempt = read_contract_rows(root, conf)
    for both in sorted(bound & exempt):
        raise Problem(f"{rel} declares `{both}` both bound and exempt, so neither row says which it is")
    named, have = bound | set(exempt), set(tracked)
    # FORWARD — a tracked build README nothing names cannot silently escape the contract.
    for miss in sorted(have - named):
        raise Problem(f"{rel} names neither a bound nor an exempt row for `{miss}`, so a new build "
                      f"would escape the contract by existing")
    # REVERSE — a row naming a path that is not a tracked build README widens what it narrowed.
    for dead in sorted(named - have):
        raise Problem(f"{rel} carries a row for `{dead}`, which is not a tracked build README; a "
                      f"stale row silently widens the surface it was written to narrow")
    # THE EXEMPT ROWS ONLY SHRINK (TOOL-dWitnessedBar-16 S7, §8 F4), the retired `exempt-pin:` line's
    # job: an `exempt` row the base's rows did not hold is a new exemption, read through the factory's
    # `compare_to_base` as a shrink-only population's gain. A bound row may be added freely, so a gained
    # `bound` key is no finding. Where the compare answers None (no base, no home at the base, or a
    # legacy base home) the shrink is UNGRADED and says why. WHAT IT DOES NOT CHECK: a path whose row
    # moved from bound to exempt in a commit the base already holds.
    reg = LL.Registration("readme-contract", (), "site", CONTRACT_FIELDS, "hunk", "shrink-only", rel,
                          "build README slot contract")
    findings, why = LL.compare_to_base(root, reg)
    if findings is None:
        print(f"build-index: UNGRADED the exempt rows' shrink against the base — {why}", file=sys.stderr)
        return
    for name, key in findings:
        if name == "gained" and key[1] == "exempt":
            raise Problem(f"{rel}: `{key[0]}` is a new exemption — the base's rows did not hold it "
                          f"exempt, and the exempt rows only shrink; bind it, or conform the README")


def scan_canon(lines: list, first_open: int) -> list:
    """The CLOSED heading canon over the authored half. Trigger 3 (TOOL-dFramedEntrypoint-1 S1).

    The authored half runs from the title to whichever comes first: the authored plan pair's opening
    marker, or the first generated marker. The plan pair belongs to NO slot — terminating at the
    generated marker instead would bill its table to the last slot, which unit 2's budget then
    charges to a block this unit's own non-goals forbid touching.
    """
    stop = first_open
    po = _marker_index(lines, PLAN_OPEN)
    if po is not None and po < stop:
        stop = po
    title = next((i for i, l in enumerate(lines) if l.startswith("# ")), None)
    if title is None:
        return [(1, "no `# ` title line, so the authored half has no start")]
    out, seen = [], []
    for i in range(title + 1, stop):
        l = lines[i]
        if l.startswith("## "):
            seen.append((i, l.rstrip()))
        elif l.strip() and not seen:
            out.append((i + 1, "authored content between the title and the first canonical heading"))
    # DUPLICATES FIRST. With a heading repeated, `got` no longer equals `want`, the sequence branch
    # reports a missing/out-of-order slot and RETURNS — so every body check below is skipped and one
    # appended line disabled the whole canon while the leg still printed clean. Refuse the duplicate
    # by name instead of letting it fall through the equality.
    canon_heads = [h for h, _e, _b in SLOT_CANON]
    for i, h in seen:
        # CANONICAL headings only. Scanning every `## ` heading reported a repeated NON-canonical one
        # as a duplicated canonical slot AND suppressed the accurate `heading outside the canon`
        # message through the early return below — two wrong answers out of one over-wide population.
        if h in canon_heads and [x for _j, x in seen].count(h) > 1:
            out.append((i + 1, f"canonical slot heading appears more than once: {h}"))
    if out and any("more than once" in why for _l, why in out):
        return sorted(set(out))
    want = [h for h, _e, _b in SLOT_CANON]
    got = [h for _i, h in seen]
    if got != want:
        for i, h in seen:
            if h not in want:
                out.append((i + 1, f"heading outside the canon: {h}"))
        for n, h in enumerate(want):
            if h not in got:
                out.append((title + 1, f"canonical slot missing: {h}"))
            elif [g for g in got if g in want].index(h) != n:
                out.append((title + 1, f"canonical slot out of order: {h}"))
        return sorted(set(out))
    # Bodies. A slot runs to the next canonical heading, or to `stop` for the last.
    for n, (idx, head) in enumerate(seen):
        end = seen[n + 1][0] if n + 1 < len(seen) else stop
        body = [l for l in lines[idx + 1:end] if l.strip()]
        _h, empty_ok, bullets = SLOT_CANON[n]
        if not body and not empty_ok:
            out.append((idx + 1, f"canonical slot has an empty body and may not: {head}"))
        if bullets:
            for j in range(idx + 1, end):
                s = lines[j].strip()
                if s and not s.startswith(("- ", "* ")) and not lines[j].startswith("  "):
                    out.append((j + 1, f"slot requires a bullet list: {head}"))
    return sorted(set(out))


def slot_violations(readme_text: str, readme: str, canon: bool = False) -> list:
    """Authored content sitting where the slot contract forbids it (TOOL-aRuledFrontispiece-1 S4).

    THREE triggers since TOOL-dFramedEntrypoint-1, and the third is OPT-IN per file: the canon binds
    only the READMEs the declared registry names, so a caller grading an unbound file passes
    `canon=False` and gets the two position triggers alone.

    **WHAT THIS DOES NOT CHECK.** It grades SHAPE — heading text, heading order, body emptiness, and
    whether a body that must be a list is one. It never grades whether a slot says anything true,
    whether the description is the one first authored, or whether the improvements are improvements.
    The immutability of the description is a DOCUMENTED check in `memory/HYGIENE.md` and deliberately
    not a gated one: 26 of 61 description blocks already carry more than one commit, so a
    history-based predicate has no green starting state. Nor does it grade SIZE — that is
    TOOL-dFramedEntrypoint-2's declared per-slot budget, kept separate so a shape failure and a size
    failure are distinguishable to whoever reads the red.
    """
    lines = readme_text.split("\n")
    spans = []            # (open_index, close_index) of every registered generated region present
    for _name, mo, mc in GEN_REGIONS:
        o, c = _marker_index(lines, mo), _marker_index(lines, mc)
        if o is not None and c is not None and c > o:
            spans.append((o, c))
    if not spans:
        # TOOL-dFramedEntrypoint-1 S4 — the TOTAL-EXEMPTION hole. This returned [] unconditionally,
        # so a README carrying no generated pair passed every trigger however much prose it held:
        # measured on a 45,185-byte fixture with two invented sections, which reported clean. It went
        # unnoticed because no file in the live corpus reached it.
        return [(1, "no generated region pair, so every slot trigger would pass vacuously — "
                    "run --write to create the pairs")]
    first_open = min(o for o, _c in spans)
    inside = {i for o, c in spans for i in range(o, c + 1)}
    out = []
    # Trigger 1 — authored prose AFTER the first generated marker, outside every generated region.
    for i, l in enumerate(lines):
        if i > first_open and i not in inside and l.strip():
            out.append((i + 1, "authored content after the first generated marker"))
    # Trigger 2 — authored prose BETWEEN the plan pair's close and the first generated open.
    pc = _marker_index(lines, PLAN_CLOSE)
    if pc is not None and pc < first_open:
        for i in range(pc + 1, first_open):
            if lines[i].strip():
                out.append((i + 1, "authored content between the plan pair and the generated region"))
    # Trigger 4 — the authored roster pair is MANDATORY, on EVERY tracked build README.
    # TOOL-dHonouredPark-1. It is not gated on `canon`: the contract registry declares which READMEs
    # the heading canon and the SLOT BUDGETS bind, and a roster is neither. The owner ruled this
    # population on 2026-08-25, and the reason it is the whole tracked set is that `build-complete`
    # term 3 reads the pair on every build — so binding a subset would leave a later deletion
    # silently restoring the vacuous pass it exists to remove.
    #
    # THE DISCIPLINE IS THE DRIVER'S, not `_marker_index`'s. `region()` in
    # <prefix>/unattended/unattended.sh refuses unless there is exactly one open, exactly one close, and
    # the open comes first; `_marker_index` returns the FIRST match and has no notion of duplicates or
    # order. An assertion built on the helper would accept what the driver rejects, which is two
    # answers to one question in the two tools that both read this marker.
    #
    # The vocabulary is the driver's too — absent, duplicated, transposed — because it already spells
    # those three words for the sibling region, forty lines from where this is read.
    # H4 (closing review) — MATCH THE DRIVER BYTE FOR BYTE. `region()` compares at column 0 with a
    # trailing CR stripped and nothing else, so `l.strip()` here made this gate CERTIFY an indented
    # or trailing-space pair that the driver then refuses. That is the exact two-answers-to-one-
    # question defect S4 was written to prevent, reintroduced by the implementation of S4.
    # R2-M2 — THE NEAR-MISS SET IS COMPUTED FIRST and reported on its own. A marker indented by two
    # spaces is not an ABSENT marker and it is certainly not a DUPLICATED one, and the count branch
    # said both: it saw zero of that marker and then blamed whichever count was not one. A reader
    # sent to find a duplicate that does not exist reads the file twice and trusts the gate less.
    near = []
    for i, l in enumerate(lines):
        s = l[:-1] if l.endswith("\r") else l
        st = s.strip()
        for m in (PLAN_OPEN, PLAN_CLOSE):
            if s != m and (st == m or s.startswith(m) or st.startswith(m)):
                near.append((i + 1, "a roster marker line is not the marker alone — the driver "
                                    "compares at column 0 with nothing before or after it: %r" % s[:60]))
    # R3-M1 — ACCUMULATE, never return. The first cut returned here, and a canon-bound README with a
    # perturbed marker lost all six of its canon findings — a trigger suppressing another inside a
    # function whose whole contract is that its findings are a union.
    out += near
    n_open = sum(1 for l in lines if check_marker_line(l, PLAN_OPEN))
    n_close = sum(1 for l in lines if check_marker_line(l, PLAN_CLOSE))
    if near:
        pass  # a perturbed marker is already named above; do not also diagnose it as absent
    elif n_open == 0 and n_close == 0:
        out.append((1, "no authored %s pair, which every build README must carry" % PLAN_OPEN))
    elif n_open != 1 or n_close != 1:
        out.append((1, "the authored roster pair is not exactly one open and one close marker — "
                       "found %d open and %d close" % (n_open, n_close)))
    else:
        oi = next(i for i, l in enumerate(lines) if check_marker_line(l, PLAN_OPEN))
        ci = next(i for i, l in enumerate(lines) if check_marker_line(l, PLAN_CLOSE))
        if ci < oi:
            out.append((ci + 1, "the authored roster pair is TRANSPOSED — the close marker precedes "
                                "the open one"))
    # Trigger 3 — the closed heading canon, only over a file the registry BINDS.
    if canon:
        out += scan_canon(lines, first_open)
    return sorted(set(out))


def insert_region(readme_text: str, mark_open: str, mark_close: str) -> str:
    """Create a missing pair at its CANONICAL slot, moving no authored byte (S1b, S8).

    Canonical means the order GEN_REGIONS declares, so the position is a property of that list and
    not of whoever edited the file last. Over a README that violates the slot sequence there is no
    well-defined 'after the prose' point, which is why this anchors on sibling REGIONS only — that is
    the branch every corpus write takes until the surgery unit lands.
    """
    lines = readme_text.split("\n")
    names = [mo for _n, mo, _mc in GEN_REGIONS]
    here = names.index(mark_open)
    for mo, mc in ((GEN_REGIONS[j][1], GEN_REGIONS[j][2]) for j in range(here - 1, -1, -1)):
        c = _marker_index(lines, mc)
        if c is not None:
            return "\n".join(lines[: c + 1] + ["", mark_open, mark_close] + lines[c + 1 :])
    for j in range(here + 1, len(GEN_REGIONS)):
        o = _marker_index(lines, GEN_REGIONS[j][1])
        if o is not None:
            return "\n".join(lines[:o] + [mark_open, mark_close, ""] + lines[o:])
    tail = lines if lines and lines[-1].strip() else lines[:-1] if lines else []
    return "\n".join(tail + ["", mark_open, mark_close, ""])


def render_spec_records(spec_id: str, recs: list, spec_rel: str) -> str:
    """The records naming `spec_id`, rendered for that spec. The empty case is EXPLICIT, never absent.

    An absent region cannot be told from a spec nobody has recorded against, which is the
    absence-reads-as-coverage class. The population is every tracked spec carrying a status header —
    NOT only the ones a record names, which is the narrowing that made this unit's first draft
    declare two opposite populations for one region.
    """
    out = [SPEC_RECORDS_OPEN, ""]
    if not recs:
        out.append("*No record names this unit.*")
    else:
        out += ["| Record | Kind | Also serves |", "|---|---|---|"]
        for r in sorted(recs, key=lambda x: x["path"]):
            # RELATIVE TO THE SPEC'S OWN DIRECTORY, computed rather than assembled. The first cut
            # special-cased the same-build case and fell back to the repo-relative path for a
            # cross-build record — which a markdown reader resolves against the SPEC's directory, so
            # every one of the 17 cross-build edges rendered a link to nothing. Hygiene check 2 caught
            # it; `os.path.relpath` is what should have been there from the start.
            rel = os.path.relpath(r["path"], spec_rel.rsplit("/", 1)[0]).replace(os.sep, "/")  # gov:one-root — two repo-relative names
            label = r["path"].rsplit("/", 1)[-1]
            others = [i for i in r.get("ids", []) if i != spec_id]
            out.append(f"| [{label}]({rel}) | {r.get('kind') or '—'} | "
                       f"{' '.join(others) if others else '—'} |")
    out += ["", SPEC_RECORDS_CLOSE]
    return "\n".join(out)


def build_spec_record_index(builds: list) -> dict:
    """`spec id -> [record]`, inverted from the bindings every build already carries.

    A record filed under one build folder may name a spec in ANOTHER; keying on the id rather than on
    the folder is what puts a cross-build review at the spec a reader is actually looking at.
    """
    out = {}
    for b in builds:
        for r in b.get("records") or []:
            for i in r.get("ids", []):
                out.setdefault(i, []).append(r)
    return out


def add_spec_records_region(spec_text: str) -> str:
    """Create the pair between the status header and the first `## ` section. Nothing else moves."""
    lines = spec_text.split("\n")
    at = next((i for i, l in enumerate(lines) if l.startswith("## ")), None)
    if at is None:
        at = len(lines)
    while at > 0 and not lines[at - 1].strip():
        at -= 1
    return "\n".join(lines[:at] + ["", SPEC_RECORDS_OPEN, SPEC_RECORDS_CLOSE] + lines[at:])


def remove_dead_regions(readme_text: str) -> str:
    """Delete a RETIRED region's marker pair and everything between it, leaving no authored byte.

    A region whose registration is gone but whose pair remains is not inert: `slot_violations` counts
    the orphaned markers and their content as authored material after the first generated marker,
    which is trigger 1. Measured at 750 violation lines across the corpus if the surgery is split
    from the tuple change, which is why they are one commit.
    """
    for _name, mo, mc in DEAD_REGIONS:
        lines = readme_text.split("\n")
        o, c = _marker_index(lines, mo), _marker_index(lines, mc)
        if o is None or c is None or c < o:
            continue
        end = c + 1
        while end < len(lines) and not lines[end].strip():
            end += 1
        start = o
        while start > 0 and not lines[start - 1].strip():
            start -= 1
        readme_text = "\n".join(lines[:start] + lines[end:])
    return readme_text


def plan(root: str, conf: dict, create_missing: bool = False, resolve=None) -> tuple:
    """Return (artifacts, orphans, unmanaged) — the whole render, computed without touching disk.

    `create_missing` is the ONE asymmetry between the two verbs (S7). `--write` passes true and adds
    a registered region a README lacks; `--check` passes false and stays silent about it. Both verbs
    call this function, so without the flag a create-if-missing step would fire under `--check` and
    report every un-paired README stale — which would force a corpus-wide re-render into the commit
    of every unit that registers a region, and is the outcome S1c exists to forbid.
    """
    m = conf["MEMORY_ROOT"]
    reading: dict = {}
    builds = collect(root, conf, backlog_out=reading)
    # DERIVE every inverse by inverting the declared relations, `parents:`'s child set among them.
    # Authoring both directions would put two answers to one question in two files with no gate on this
    # bar able to reconcile them — the defect TOOL-aMouldedFolio-1 recorded one relation over, when it
    # refused a front-matter schema. TOOL-dTotalRecall-6 S5 to S7: a `depends-on` cycle is refused, a red
    # target is refused, and a target outside this tree is pending, which passes, in place of the
    # folder-only refusal a `parents:` slug met here before.
    known = {b["slug"] for b in builds}
    edges = [e for b in builds for e in b["relations"]]
    check_relation_cycles(builds, edges)
    ctx = {"root": root, "conf": conf, "rows": None, "builds": {b["slug"]: b for b in builds}}
    for b in builds:
        for e in b["relations"]:
            if e["form"] == "tag":
                continue  # never red, so the render reads no tag state (section 4 "Target states")
            state, detail = resolve_relation_target(e, ctx)
            if state == "red":
                raise Problem(f"{b['readme']}: {e['key']}: names '{e['target']}', which is red: {detail}")
    inverses = derive_relation_inverses(builds, edges)
    for b in builds:
        b["known"], b["inverses"] = known, inverses.get(b["slug"], {})
        b["children"] = b["inverses"].get(next(inv for kind, inv in b["relation_types"] if kind == ORDER_TYPE), [])
    # The bindings, read ONCE for the whole render and attached per build. Each record is filed under
    # the build folder that HOUSES it, which is not always the build its ids belong to — a
    # cross-build record renders where a reader will look for it.
    try:
        tracked_all = [p for p in run("git", "ls-files", cwd=root).split("\n") if p]
        binds_all = read_bindings(root, tracked_all, conf, counts=LEG_COUNTS.setdefault("unfenced-head", {}))
    except Problem as exc:
        # NARROWED from `except Exception` (TOOL-dScrubbedConduit-1 S1). The render must not depend on
        # the parse succeeding, but swallowing EVERY exception meant read_bindings could die of a
        # decode error and the only visible symptom was a silently empty record table on every build
        # README. A Problem is the parse declining; anything else is this tool being broken, and a
        # broken tool must not render a plausible-looking artifact over the top of it.
        print(f"build-index: record scan declined ({exc}); READMEs render without record tables",
              file=sys.stderr)
        binds_all = {}
    for b in builds:
        pre = f"{m}/builds/{b['slug']}/"
        b["root"] = root        # what a record's repo-relative path joins to (TOOL-dFoldedAudit-6 S3)
        b["records"] = [dict(rec, path=p) for p, rec in binds_all.items()
                        if p.startswith(pre) and rec["state"] in ("bound", "unbound")]
    # TOOL-dTotalRecall-4 S5 — beside the bindings, what the routing region names: whether the run
    # state is tracked, and the count of the build's own asks the backlog fold reads OPEN, None where
    # the build tracks no BACKLOG.md.
    tracked_set = set(tracked_all) if binds_all else {p for p in run("git", "ls-files", "--", m + "/", cwd=root)
                                                          .split("\n") if p}
    fold = reading.get("fold")
    asks_by_path = {f.path: f.asks for f in getattr(reading.get("corpus"), "files", ())}
    for b in builds:
        pre = f"{m}/builds/{b['slug']}/"
        b["run_tracked"] = pre + "RUN.md" in tracked_set
        bl = pre + "BACKLOG.md"
        b["backlog_open"] = None if bl not in tracked_set else sum(
            1 for a in asks_by_path.get(bl, ()) if fold is not None and fold.statuses.get(a.id) == "OPEN")
    # TOOL-dTrueNorth-3 — THE COVERAGE, READ ONCE for the whole render and attached per build before
    # the region loop: a chain build carries its entry, any other build an empty one. Off, no build is
    # a chain build, so no README gains the pair and a held pair renders the off line.
    coverage = read_carries_coverage(root, conf)
    chain = set(coverage.get("builds") or ())
    for b in builds:
        if coverage["state"] == "off":
            b["coverage"] = coverage
        else:
            b["coverage"] = {"state": "armed", "cutoff": coverage["cutoff"], "policy": coverage["policy"],
                             "entry": coverage["builds"].get(b["slug"])}
    cov_mo, cov_mc = next((o, c) for n, o, c in GEN_REGIONS if n == "build-coverage")
    unpaired, stray = [], []
    artifacts = {}
    for b in builds:
        path = os.path.join(root, b["readme"])
        text = remove_dead_regions(read_text(path))
        text = apply_front_matter_ids(text, b["roster"], b["readme"])
        if b["status_retired"]:
            text = remove_front_matter_status(text, b["readme"])
        if create_missing:
            for name, mo, mc in GEN_REGIONS:
                # CREATION IS CHAIN-ONLY for the coverage pair; the render loop below renders it in
                # every README that holds it, so the asymmetry is in creation alone.
                if name == "build-coverage" and b["slug"] not in chain:
                    continue
                lines = text.split("\n")
                if _marker_index(lines, mo) is None and _marker_index(lines, mc) is None:
                    text = insert_region(text, mo, mc)
        # DEMANDED WHERE IT BELONGS (section 8 F2): armed, a chain README without the pair shows the
        # owner no coverage, and a non-chain README holding one is a region for nothing.
        lines = text.split("\n")
        held = _marker_index(lines, cov_mo) is not None or _marker_index(lines, cov_mc) is not None
        if coverage["state"] == "armed":
            if b["slug"] in chain and not held:
                unpaired.append(b["readme"])
            elif b["slug"] not in chain and held:
                stray.append(b["readme"])
        if unpaired or stray:
            continue
        for name, mo, mc in GEN_REGIONS:
            renderer = REGION_RENDERERS[name]
            lines = text.split("\n")
            # S1c's tolerance is for a NEW region a README has not adopted yet. It must NOT extend to
            # `build-index`, whose pair has always been mandatory: apply_region's "leaves the index
            # silently" refusal is the only thing standing between a build README and a hand-authored
            # status block. Measured with a live control — with the skip applied uniformly, deleting
            # four marker lines from a build README left --check, --check-format and the whole hygiene
            # gate green, while the pre-change engine refused the identical tree. The build's own
            # premise is that this file is generated and gated; a skip that covers the index region
            # defeats it in four lines.
            if name != GEN_REGIONS[0][0] and _marker_index(lines, mo) is None \
                    and _marker_index(lines, mc) is None:
                continue  # a region this README has not adopted — S1c
            text = apply_region(text, renderer(b), b["readme"], mo, mc)
        artifacts[b["readme"]] = text
    if unpaired or stray:
        raise Problem("coverage — the build-coverage region is out of place while "
                      f"{CARRIES_KEY} is set:\n"
                      + "".join(f"    {r} is a chain build's README with no '{cov_mo}' pair; run python "
                                f"{kit_rel()}/gen_build_index.py --write to create it\n" for r in unpaired)
                      + "".join(f"    {r} holds a '{cov_mo}' pair and is no chain build of the design view; "
                                f"delete the pair, which renders for nothing\n" for r in stray)
                      + "Nothing was written.")
    # TOOL-dFramedEntrypoint-6 — every record renders inside the SPEC it serves. The population is
    # every tracked spec carrying a status header, not only the ones a record names: an unnamed spec
    # renders an EXPLICIT empty case, because an absent region cannot be told from a spec nobody has
    # recorded against. `--write` creates the pair, `--check` never demands one — the same asymmetry
    # the build-README regions rely on, so this ships without demanding a corpus-wide render.
    inverted = build_spec_record_index(builds)
    for b in builds:
        base = b["readme"].rsplit("/", 1)[0]
        for u in b["units"]:
            # `u["path"]` is ABSOLUTE and mixed-separator on Windows. Every other artifact key here
            # is repo-relative, and `cmd_write` joins the key onto `root` — so an absolute key wrote
            # the right file by luck and computed the wrong relative link. Re-derive it the way
            # `render_region` already does, from the build root plus the tail.
            marker = "/builds/" + b["slug"] + "/"
            tail = u["path"].replace(os.sep, "/").split(marker, 1)[1]
            rel = base + "/" + tail
            stext = read_text(os.path.join(root, rel))
            lines = stext.split("\n")
            has = _marker_index(lines, SPEC_RECORDS_OPEN) is not None
            if not has and not create_missing:
                continue
            if not has:
                stext = add_spec_records_region(stext)
            artifacts[rel] = apply_region(
                stext, render_spec_records(u["id"], inverted.get(u["id"], []), rel), rel,
                SPEC_RECORDS_OPEN, SPEC_RECORDS_CLOSE)
    record = read_landed_unclosed(root, conf, resolve)
    grammar = read_slug_grammar(root)
    designs = design_lib.read_live_designs(root, tracked_set, m)
    artifacts[f"{m}/LIVE.md"] = render_live(
        builds, m, conf, reading, None if record is None else derive_landed_counts(record, builds, m), grammar,
        design_lib.derive_open_overlaps(design_lib.derive_design_overlaps(root, (), None, m, designs), designs, "build"))
    artifacts.update(render_shards(builds, m, grammar))
    # Orphans: a tracked file under ledger/ that this render does not produce. The DELETABLE set is
    # bounded to the month-shard NAME; anything else is reported and left alone.
    tracked = [p for p in run("git", "ls-files", "--", f"{m}/ledger/", cwd=root).split("\n") if p]
    orphans, unmanaged = [], []
    for p in tracked:
        if p in artifacts:
            continue
        (orphans if SHARD_RE.match(os.path.basename(p)) and p.count("/") == 2 else unmanaged).append(p)
    # THE VIEWS ARE RENDERED AFTER THE ORPHAN SCAN, whose population is the ledger directory alone:
    # a view is neither a build README nor a month shard, and adding it to that scan's input would
    # have it reported as an unmanaged file on the first run that wrote one.
    verdicts = list(reading.get("verdicts") or ())
    guarded: dict = {}
    if reading.get("mode") == "builds":
        views, guarded = render_views(root, conf, reading)
        artifacts.update(views)
    return artifacts, sorted(orphans), sorted(unmanaged), verdicts, guarded


# -------------------------------------------------------------------------------------------- modes
def check_archives_tracked(root: str, conf: dict) -> None:
    """Raise when a file under `<MEMORY_ROOT>/archive/` is UNTRACKED. TOOL-dHomedResolver-2.

    Every artifact this module renders derives from `git ls-files`, so a rotation whose archive is
    not yet staged reads as a deletion: the moved rows' ids look gone, and `--write` re-renders every
    README citing one. Adopter ic did exactly that on 2026-10-09 — seventeen unrelated build
    READMEs and LIVE.md, rendered over a half-staged rotation, and no line said why. With the
    archive staged the same render changed nothing. So both verbs refuse, `--check` included: its
    own remedy line is `--write`, the one act that would do the damage.

    WHAT THIS DOES NOT CHECK. An IGNORED file under the archive folder: git will not stage it, so a
    refusal would have no remedy. An untracked file ANYWHERE ELSE under the memory root: an unstaged
    spec draft is ordinary work in progress, and refusing it would make `--write` unusable
    mid-build. A rotation that MOVED rows into a TRACKED archive and deleted nothing is not this
    guard's business either; it is a rotation, and the render is right to follow it.

    The git call's exit is asserted by `run()`, so a failed listing raises rather than reading as an
    empty one — a guard that cannot list the folder must not report it clean.
    """
    m = conf["MEMORY_ROOT"]
    # `-z`: verbatim names, so a space or a non-ASCII byte survives into the remedy as itself rather
    # than C-quoted under `core.quotePath` (TOOL-dHomedResolver-5, L1).
    out = run("git", "ls-files", "-z", "--others", "--exclude-standard", "--", f"{m}/archive/",
              cwd=root)
    untracked = sorted(p for p in out.split("\0") if p)
    if untracked:
        listed = "\n".join(f"    {p}" for p in untracked)
        raise Problem(
            f"REFUSED — {len(untracked)} file(s) under {m}/archive/ are untracked, and every "
            f"artifact here derives from git ls-files, so a row moved into one reads as deleted "
            f"and a render would rewrite every README citing it:\n{listed}\n"
            f"Stage the archive first — git add -- {' '.join(shlex.quote(p) for p in untracked)} — "
            f"then re-run. Nothing was written.")


def check_artifact_drift(root: str, artifacts: dict) -> list:
    """A DRIFT row for each `{rel: text}` whose file is missing or whose text differs from the render."""
    bad = []
    for rel, want in sorted(artifacts.items()):
        path = os.path.join(root, rel)
        if not os.path.isfile(path):
            bad.append(f"{rel} (missing — never rendered)")
        elif read_text(path) != want:
            bad.append(f"{rel} (stale — differs from a fresh render)")
    return bad


def read_library_switch(root: str) -> None:
    """TOOL-dLinkedLibrary-6 S2 — `memory.library-views` read before either verb renders or writes anything: a name no
    library view holds is a Problem naming it."""
    try:
        library_views.read_armed_views(root)
    except ValueError as exc:
        raise Problem(f"library views refused · {exc}; nothing was rendered") from None


def cmd_check(root: str, conf: dict) -> int:
    read_library_switch(root)
    check_archives_tracked(root, conf)
    artifacts, orphans, unmanaged, verdicts, guarded = plan(root, conf)
    bad = check_artifact_drift(root, artifacts)
    for p in orphans:
        bad.append(f"{p} (orphaned ledger shard — no build opened in that month; --write deletes it)")
    for p in unmanaged:
        bad.append(f"{p} (unmanaged file under ledger/ — not a month shard; --write LEAVES IT ALONE)")
    # TOOL-dTrueNorth-6 S5 — the as-built view, once, after every artifact plan() returned. Its drift
    # joins the list below under the same --write remedy; a pin it cannot read is held until every
    # other artifact's drift and verdict has printed, then raised. Its VERDICTS are not read here
    # (TOOL-dTrueNorth-16 S17): `--write` cannot cure one, so they are `--check-asbuilt`'s, and this
    # verb's exit and its DRIFT list mean only what `--write` cures.
    view, refused = {"state": "unread"}, None
    try:
        view = render_asbuilt_view(root, conf)
    except Problem as exc:
        refused = exc
    if view["state"] == "off":
        print(view["line"])
    elif view["state"] == "armed":
        bad += [f"{view['rel']} ({d})" for d in view["drift"]]
    # TOOL-dLinkedLibrary-6 S3 — the library views, once, in the as-built view's shape: an armed view's drift
    # joins the list below under the --write remedy, its findings are a VERDICT block of their own, and a
    # selector it cannot read is held beside the as-built refusal.
    library = {"state": "unread"}
    try:
        library = library_views.render_library_views(root, conf)
    except ValueError as exc:
        refused = refused or Problem(f"library views refused · {exc}")
    if library["state"] == "off":
        print(library["line"])
    elif library["state"] == "armed":
        bad += check_artifact_drift(root, library["views"])
    if not (conf.get(CARRIES_KEY) or "").strip():
        print(f"build-index: coverage is not read — {CARRIES_KEY} is blank, so no README renders a coverage")
    rc = 0
    if bad:
        print(f"build-index DRIFT — run: python {kit_rel()}/gen_build_index.py --write")
        for line in bad:
            print("    " + line)
        rc = 1
    # A GUARDED VIEW IS NEVER IN `bad`: it is not in `artifacts` at all, so the remedy above cannot
    # be printed against it. That is the whole point — the line it would have printed is `--write`.
    rc = print_verdicts(verdicts, guarded, conf) or rc
    # TOOL-dLinkedLibrary-13 S4 — the research-return kind's check, a second VERDICT block: its remedy is
    # the record each row names, never `--write`. A refused read is held beside the as-built one.
    try:
        found, notes = research_returns.check_research_returns(root, None, conf)
    except ValueError as exc:
        found, notes = [], []
        refused = refused or Problem(f"{research_returns.SAY}: refused · {exc}")
    for line in notes:
        print(line)
    if found:
        print(f"build-index VERDICT — {research_returns.SAY}")
        for line in found:
            print("    " + line)
        rc = 1
    rc = print_library_verdicts(library) or rc
    # TOOL-dLinkedLibrary-1 S2 — the reuse entries' check, its own VERDICT block: its remedy is the part each
    # line names. A refused read is held beside the as-built one.
    try:
        reuse = reuse_entries.check_reuse_entries(root, conf)
    except (ValueError, OSError) as exc:
        reuse = []
        refused = refused or Problem(f"{reuse_entries.SAY}: refused · {exc}")
    if reuse:
        print(reuse_entries.VERDICT)
        for line in reuse:
            print("    " + line)
        rc = 1
    if refused:
        raise refused
    if rc == 0:
        print(f"build-index: clean ({len(artifacts) + (view['state'] == 'armed') + len(library.get('views', {}))} "
              "artifact(s))")
    return rc


def print_library_verdicts(library: dict) -> int:
    """TOOL-dLinkedLibrary-6 S3 — the `library view` VERDICT block, one line per finding; 1 when any printed."""
    if not library.get("findings"):
        return 0
    print(library_views.VERDICT)
    for line in library["findings"]:
        print("    " + line)
    return 1


def cmd_check_coverage(root: str, conf: dict, staged: bool = False, resolve=None) -> int:
    """TOOL-dTrueNorth-3 S5 — refuse a chain build's spec at INPROGRESS while that build's coverage is red.

    INPROGRESS is past the build's Design exit, so the findings read are the ones
    `derive_carries_coverage` returns at that exit, every arm, an uncarried clause and an unnamed
    node beside a stale pin — the same value the coverage region renders, through
    `read_carries_coverage`. One line per refused spec naming each finding's arm and reference, and
    exit 1. A spec at any other status is not read: OPEN, SPECCED and BLOCKED precede the exit, and a
    terminal or DEFERRED spec is not building. Under `design.coverage warn` each finding is one
    `coverage WARN` line and refuses nothing; under `off` one line says so (TOOL-dIndexedDesign-16 S3).
    Off, the one line `build-index: coverage off —
    SPEC_CARRIES_CUTOFF is blank` (TOOL-dTrueNorth-20 S3) and exit 0; a Problem is `main()`'s exit 2.
    Hygiene check 29 is this verb's one caller.

    TOOL-dTrueNorth-15 S1: every armed run, refused or green, ends on one count line — the INPROGRESS
    chain specs graded, the chain builds holding one, and every chain build of the view — and at a
    count of zero the line names the empty population and why. A spec reads INPROGRESS only from the
    records commit that dispatches its unit to the records commit after its pass, so outside that window
    a silent green would read as a refusal never applied.

    TOOL-dTrueNorth-16 S21: under `staged` its trigger is the render's. It runs when any staged path
    is a build-index input by `check_index_input`, the carries checker beside the kit included while
    the key is set, so a staged view row is graded like a staged spec; otherwise it prints one held
    line and exits 0. Hygiene check 29 passes `--staged` through and tests no path itself.
    """
    if staged and (conf.get(CARRIES_KEY) or "").strip():
        kit, carries = resolve_render_inputs(root, conf)
        paths = read_staged_paths(root)
        if paths is not None and not any(check_index_input(rel, conf["MEMORY_ROOT"], kit, carries) for rel in paths):
            print("build-index: coverage held under --staged — no staged path is a build-index input or the "
                  "carries checker, so no chain spec's coverage can have moved")
            return 0
    # TOOL-aLightenedLoop-1 S4: under `staged` the read stops after the statuses when no chain spec is
    # INPROGRESS, its `findings` None, so the count line below prints as the full read prints it.
    value = read_carries_coverage(root, conf, resolve, building=staged)
    if value["state"] == "off":
        # TOOL-dTrueNorth-20 S3 — THE OFF LINE'S SPELLING, so the contract clause's
        # `(?m)^build-index: coverage` matches it in an adopter, where the key is blank.
        print(f"build-index: coverage off — {value['key']} is blank")
        return 0
    policy = value["policy"]["design.coverage"]
    if policy == "off":
        print("build-index: coverage off — design.coverage is off")
        return 0
    refused = graded = holding = 0
    for b in sorted(value["builds"]):
        e = value["builds"][b]
        building = [path for path, status in e["specs"] if status == "INPROGRESS"]
        graded += len(building)
        holding += bool(building)
        if not e["findings"]:
            continue
        if policy == "warn":
            for _where, arm, ref, why in e["findings"] if building else ():
                print(f"build-index: coverage WARN — {b} · {arm} {ref} — {why}")
            continue
        red = "; ".join(f"{arm} {ref}" for _where, arm, ref, _why in e["findings"])
        for path in building:
            print(f"build-index: coverage — {path} is INPROGRESS while {b}'s coverage is red: {red}")
            refused += 1
    count = (f"build-index: coverage — check 29 graded {graded} INPROGRESS chain spec(s) in {holding} of "
             f"{len(value['builds'])} chain build(s) at or after {CARRIES_KEY} {value['cutoff']}")
    if not graded:
        count += (" — nothing graded: no chain spec is INPROGRESS; a spec reads INPROGRESS only from the "
                  "records commit that dispatches its unit to the records commit after its pass")
    print(count)
    return 1 if refused else 0


def cmd_check_reuse_scouts(root: str, conf: dict, slug: str | None, staged: bool = False) -> int:
    """TOOL-dIndexedDesign-13 S5, S8: `check_reuse_scout` over every `seams` record of build `slug`, or of every build
    with none given, one line per finding; under `staged` over those the index stages alone, each being graded by its
    own text and the tree at its sha. 0 on none, 1 on a finding, 2 on a slug that names no build, a listing git
    refused or a record that could not be graded. The last line counts the records graded, the `research` ones passed
    over and the unread. Hygiene check 32 runs it over every build."""
    if slug and not os.path.isdir(os.path.join(root, conf["MEMORY_ROOT"], "builds", slug)):
        print(f"build-index: reuse scouts — no build {slug} under {conf['MEMORY_ROOT']}/builds, so nothing was graded")
        return 2
    try:
        rows = read_reuse_scouts(root, slug)
    except (OSError, ValueError) as exc:
        print(f"build-index: reuse scouts — the scout records could not be read, so none was graded: {exc}")
        return 2
    paths = read_staged_paths(root) if staged else None
    if paths is not None:
        rows = [row for row in rows if row[0] in paths]
    graded = passed = unread = found = 0
    for row in rows:
        if row[3] is None:
            passed += 1
            continue
        try:
            findings = check_reuse_scout(row, root)
        except (OSError, ValueError) as exc:
            print(f"build-index: reuse scouts — not graded: {exc}")
            unread += 1
            continue
        graded += 1
        found += len(findings)
        for line in findings:
            print(f"build-index: reuse scouts — {line}")
    print(f"build-index: reuse scouts — {graded} seams record(s) graded, {found} finding(s), {passed} research record(s) "
          f"passed over, {unread} not graded" + (", staged alone" if paths is not None else ""))
    return 2 if unread else 1 if found else 0


#: An opt-in's date, the shape the unattended driver's `check_authorization` admits and nothing looser
AUDIT_DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
#: The conf on stdin evaluated the driver's way (TOOL-dIndexedDesign-52 S2): the key blanked first, then two newlines and
#: a sentinel printed from inside the evaluated text, so it appears only where the read reached the end. The evaluation
#: sits in a function, as the driver's does, since a `return` outside one ends nothing
AUDIT_DEFAULT_SH = ("set -u; _cf=$(cat); SPEC_AUDIT_DEFAULT=''; exec 3>&1; read_conf() { "
                    "eval \"$_cf\"$'\\n\\n''printf \"OK %s\" \"${SPEC_AUDIT_DEFAULT:-}\" >&3'; }; read_conf >/dev/null 2>&1")


def run_audit_read(root: str, argv: list, what: str, blob: bytes | None = None):
    """One bounded child of the opt-in's reader at `root`, `blob` its stdin; one that outlives the kit's bound is a
    Problem naming `what`. Its output goes to files, since the conf it evaluates may start a command that outlives it
    and a pipe that command holds would hold this read past the bound."""
    status, out, err = design_lib.run_bounded(argv, root, design_lib.PROBE_TIMEOUT_SECONDS, text=False,
                                              env=dict(_build_git_env(), PYTHONIOENCODING="utf-8"),
                                              stdin=None if blob is None else blob.decode("utf-8", "replace"))
    if status == "TIMEOUT":
        raise Problem(f"{what}: its reader outlived {design_lib.PROBE_TIMEOUT_SECONDS}s")
    return subprocess.CompletedProcess(argv, status, out, err)


def read_audit_default(root: str) -> tuple:
    """`(landed revision, SPEC_AUDIT_DEFAULT there, blank for none)`, the revision the policy kit's shim names. A revision
    nobody can name, a conf not evaluated to its end and a value that is no date are each a Problem, never no default. No
    default is a revision whose tree lists no conf: a listing git refused, and a listed conf it could not show, are
    Problems too, carrying what git said."""
    say, bash = "the project's SPEC_AUDIT_DEFAULT was not read", scan_bash()
    try:
        shim = backlog.resolve_kit_dir("policy", "policy-shim.sh", os.path.dirname(os.path.abspath(__file__))) / "policy-shim.sh"
    except LookupError as exc:
        raise Problem(f"{say}: {exc}") from None
    if not bash[0]:
        raise Problem(f"{say}: {bash[2]}")
    landed = run_audit_read(root, [bash[0], shim.as_posix(), "landed"], say)
    if landed.returncode:
        raise Problem(f"{say}: {landed.stderr.decode('utf-8', 'replace').strip()}")
    rev = landed.stdout.decode("ascii", "replace").strip()
    listed = design_lib.run_git(root, "ls-tree", "-z", rev, "--", ".unattended.conf")
    if not listed.returncode and not listed.stdout:
        return rev, ""
    held = listed if listed.returncode else design_lib.run_git(root, "show", f"{rev}:.unattended.conf")
    if held.returncode:
        raise Problem(f"{say}: git did not read .unattended.conf at {rev[:8]}: {held.stderr.decode('utf-8', 'replace').strip()}")
    said = run_audit_read(root, [bash[0], "-c", AUDIT_DEFAULT_SH], say, held.stdout).stdout.decode("utf-8", "replace")
    if not said.startswith("OK "):
        raise Problem(f"SPEC_AUDIT_DEFAULT is unknown, source project: the read of .unattended.conf at {rev[:8]} was cut short "
                      "before its end, by a return, an exit, an unbound reference or a syntax error")
    value = said[3:]
    if value and not AUDIT_DATE_RE.fullmatch(value):
        raise Problem(f"SPEC_AUDIT_DEFAULT, source project, reads {value!r} in .unattended.conf at {rev[:8]}, which is no "
                      "YYYY-MM-DD date")
    return rev, value


def check_placed_audit(root: str, rev: str, slug: str) -> bool:
    """Whether the build's `build/` folder at `rev` holds the owner's placed `spec audit`: a disposition record whose Item
    is `item.entry.place`, its Disposition `breakpoint` and its Reason that name, whole or before ` · request `. A listed
    record whose text was not read is a Problem naming it, since it may be the one that declares the audit."""
    folder = f"{load_conf(root)['MEMORY_ROOT']}/builds/{slug}/build/"
    paths = [p for p in read_tree_paths(root, rev) if p.startswith(folder) and re.search(r"-disposition-[0-9][^/]*\.md$", p)]
    for path, text in read_blobs_at_rev(root, rev, paths).items():
        if text is None:
            raise Problem(f"the owner's placed spec audit was not read: {path} at {rev[:8]} is listed and git gave no text of it")
        said = design_lib.read_record_lines(path, text, ())
        if ("item.entry.place" in said.get("Item", ()) and "breakpoint" in said.get("Disposition", ())
                and any(re.match(r"spec audit(?: · request |$)", reason) for reason in said.get("Reason", ()))):
            return True
    return False


def check_spec_audit_declared(root: str, slug: str) -> bool:
    """THE ONE PREDICATE for "the build declares a spec audit" (TOOL-dIndexedDesign-38 S3), over the four sources the
    unattended driver's `check_authorization` reads, in its order (TOOL-dIndexedDesign-46 S11). `review.design` comes first,
    through the loop kit's `breakpoints.py stage --stage=design` at the landed revision: `owed` declares one and `not-owed`
    none, and no other source is read. Under `opt-in`, or where no loop kit answers, a dated `spec-audit:` line of the
    working tree's README declares it, else a dated `SPEC_AUDIT_DEFAULT` at the landed revision, else the owner's placed
    `spec audit` there.

    A key that is there and holds no date, a bare one included, is a Problem naming the key, its source and the value, and
    so is a read that did not finish: only a missing key reads absent (TOOL-dIndexedDesign-52 S1)."""
    say = f"review.design was not read for {slug}"
    try:
        verb = backlog.resolve_kit_dir("loop", "breakpoints.py", os.path.dirname(os.path.abspath(__file__))) / "breakpoints.py"
        done = run_audit_read(root, [sys.executable, str(verb), "stage", "--stage=design", f"--build={slug}"], say)
    except LookupError:   # an install without the loop kit, which the driver reads as opt-in too
        done = None
    said = (done.stdout.strip() or done.stderr.strip()).decode("utf-8", "replace").split("\n")[0].strip() if done else ""
    if done and done.returncode and not (done.returncode == 2 and said.startswith("breakpoints: unarmed · ")):
        raise Problem(f"{say}, exit {done.returncode}: {said}")
    answer = said.rpartition(" · ")[2] if done and not done.returncode else "opt-in"
    if answer != "opt-in":
        return answer == "owed"
    readme = os.path.join(root, load_conf(root)["MEMORY_ROOT"], "builds", slug, "README.md")
    text, why = read_text_or_none(readme) if os.path.isfile(readme) else ("", "")
    if why:
        raise Problem(f"spec-audit, source readme, was not read: the README of {slug} is {why}")
    head = text.split("\n")
    keys = itertools.takewhile(lambda line: line.rstrip() != "---", head[1:] if head[0].rstrip() == "---" else ())
    key = next((line for line in keys if line.startswith("spec-audit:")), None)
    if key is not None:
        value = key.partition(":")[2].strip()
        if not AUDIT_DATE_RE.fullmatch(value):
            raise Problem(f"spec-audit, source readme, reads {value or '(empty)'} in the README of {slug}, which is no "
                          "YYYY-MM-DD date, so whether the build declares a spec audit is unknown")
        return True
    rev, value = read_audit_default(root)
    return bool(value) or check_placed_audit(root, rev, slug)


#: A severity word of a review record's heading, the line that names the units an item's fix would change, and the raw
#: finding ids an item's own heading lists
SEVERITY_WORD_RE = re.compile(r"\b(blockers?|high|medium|low)\b", re.I)
SPECS_LINE_RE = re.compile(r" {0,3}\*\*Specs:\*\*(.*)")
ITEM_IDS_RE = re.compile(r"\((?:ids?|findings?)[ \t]+(\d+(?:[ \t,]+(?:and[ \t]+)?\d+)*)\)")


def read_audit_shape(text: str) -> dict:
    """The fields of a review record's review-shape line, or `{}` where it has none that reads: an audit from before the
    line, two of them, or one its grammar refuses."""
    import shape_run   # the review-shape line's one grammar; it reaches this module's siblings, so not at the top
    try:
        return shape_run.parse_shape_line(shape_run.read_shape_line(text))
    except ValueError:
        return {}


def read_blocked_units(text: str, count, pins, known) -> set | None:
    """The unit ids the blockers of a BLOCKED spec audit's record `text` name on their `**Specs:**` lines, or None, which
    holds every unit the audit pins, wherever they cannot be told apart. `count` is the review-shape line's `blocker=`,
    None where the record has no line that reads; `pins` the ids the record pins; `known` the build's unit ids.

    A blocker ITEM is a heading straight under an outermost severity heading that says blocker, whatever its own title
    says, and a deeper heading is a part of its item. A `**Specs:**` line runs on to the next blank line, heading or
    `**Specs:**` line. None is answered where:
      * the record ends inside a fence, or a blocker section holds no item;
      * a token under a blocker is no id of `known` or `pins`, a `@rev-<N>` or a trailing mark included, so nothing
        unread is dropped, or a line there names no pinned unit;
      * an item has no line of its own, since one of another item covers nothing for it;
      * `count` reads as no number, or is below the number of items;
      * the headings list raw finding ids that total fewer than `count`, an item listing none counted as one. The
        review tallies raw findings and writes one line per item, so `count` over items says a merge and no gap.

    WHAT IT DOES NOT SEE: a blocker the report leaves out where no item heading lists its ids, or one it writes with no
    heading of its own."""
    units, named, heads, lines, last = set(known) | set(pins), set(), [], [], 0
    sections, items = [], []   # `[level, items under it]` per blocker section, `[own line, raw ids]` per item
    for n, line in unfenced_lines(text.replace("\r\n", "\n")):
        if line is None:
            return None
        if head := re.match(r" {0,3}(#{1,6})(?:[ \t]|$)", line):
            last, level = 0, len(head[1])
            heads = [h for h in heads if h[0] < level]
            if heads and heads[0][1]:
                item = None
                if len(heads) == 1:
                    ids = ITEM_IDS_RE.search(line)
                    item = [False, set(re.findall(r"\d+", ids[1])) if ids else set()]
                    items.append(item)
                    sections[-1] += 1
                heads.append((level, True, item))
            elif heads or (word := SEVERITY_WORD_RE.search(line)):
                blocker = not heads and word[1].lower().startswith("blocker")
                if blocker:
                    sections.append(0)
                heads.append((level, blocker, None))
        elif heads and heads[0][1] and (specs := SPECS_LINE_RE.match(line)):
            lines.append(specs[1])
            last = n
            if heads[-1][2] is not None:
                heads[-1][2][0] = True
        elif last and n == last + 1 and line.strip():
            lines[-1] += " " + line
            last = n
        else:
            last = 0
    for line in lines:
        tokens = set(line.replace("`", " ").replace(",", " ").split())
        if tokens - units or not tokens & set(pins):
            return None
        named |= tokens
    if not items or not all(sections) or not all(own for own, _ids in items):
        return None
    if not str(count).isdecimal() or int(count) < len(items):
        return None
    raw = set().union(*(ids for _own, ids in items))
    if raw and len(raw) + sum(not ids for _own, ids in items) < int(count):
        return None
    return named


def read_lens_readings(root: str, conf: dict, slug: str) -> dict:
    """`{unit id: {revision: blocked}}` over the build's tracked coverage-lens readings (TOOL-dIndexedDesign-16
    S9): a `coverage-lens` record, or a `spec-audit` record whose review-shape line says `coverage=with`.
    Each pins the revisions its Serves line names. `blocked` is true where any record at that revision has
    the verdict `BLOCKED`, since a contradiction found stands until the spec moves; a record with no
    `## Verdict` line judged nothing and is no reading. A `spec-audit` record's `BLOCKED` is of the units its
    blockers name alone (`read_blocked_units`), and of every unit it pins where that cannot be told."""
    folder = f"{conf['MEMORY_ROOT']}/builds/{slug}/"
    tracked = [p for p in run("git", "ls-files", "--", folder, cwd=root).split("\n") if p]
    out, known = {}, spec_ids(root, tracked, conf)
    for rel, rec in read_bindings(root, tracked, conf).items():
        if rec["state"] != "bound" or rec["kind"] not in PINNED_RECORD_KINDS or not rec.get("pins"):
            continue
        text, _why = read_text_or_none(os.path.join(root, rel))
        verdict = re.search(r"^## Verdict:[ \t]*(\S+)", text or "", re.M)
        if verdict is None:
            continue
        blocked, named = verdict.group(1) == "BLOCKED", None
        if rec["kind"] == "spec-audit":
            shape = read_audit_shape(text)
            if shape.get("coverage") != "with":
                continue
            named = read_blocked_units(text, shape.get("blocker"), rec["pins"], known) if blocked else None
        for unit, rev in rec["pins"].items():
            at = out.setdefault(unit, {})
            at[int(rev)] = at.get(int(rev), False) or (blocked and (named is None or unit in named))
    return out


def cmd_design_exit(root: str, conf: dict, slug: str, unit: str | None = None, resolve=None) -> int:
    """TOOL-dIndexedDesign-16 S5 — the coverage read at a Design exit, the value `read_carries_coverage` gives
    the region and check 29: a head line, one `spec <path> · <arm> <ref>` line per finding of a spec's own,
    one `build · <arm> <ref>` line per finding of the exit-only arms, and one `lens <id>@rev-<N> ·
    <none|past <M>|blocked>` line per unit whose coverage-lens reading is owed and missing. `unit` keeps that
    unit's spec and lens lines alone. A reading is owed under `design.coverage.semantic every-exit` for every
    unit, under `with-spec-audit` where `check_spec_audit_declared`, and never under `off`.

    Exit 1 when `design.coverage` is `refuse` and any line was printed, else 0; a refusal is `main()`'s 2.
    WHAT IT DOES NOT GRADE, each said on its line: a build the design view does not name, a unit whose spec
    the carries population leaves out, and anything while `SPEC_CARRIES_CUTOFF` is blank."""
    if not os.path.isdir(os.path.join(root, conf["MEMORY_ROOT"], "builds", slug)):
        raise Problem(f"--design-exit names no build folder of this tree: {slug}")
    value = read_carries_coverage(root, conf, resolve)
    if value["state"] == "off":
        print(f"design-exit: off — {value['key']} is blank, so no coverage is read for {slug}")
        return 0
    entry = value["builds"].get(slug)
    if entry is None:
        print(f"design-exit: {slug} is no chain build of the design view, so no coverage is read for it")
        return 0
    coverage, semantic = value["policy"]["design.coverage"], value["policy"]["design.coverage.semantic"]
    alt, units = _id_alternation(conf), {}
    for path, _status in entry["specs"]:
        head = parse_spec_text(read_text(os.path.join(root, path)), path, alt)
        if head and unit in (None, head["id"]):
            units[path] = (head["id"], int(head["rev"]))
    lines = [f"spec {path} · {arm} {ref}" for path in units for arm, ref in (entry["by_spec"] or {}).get(path, ())]
    if unit is None:
        # the exit-only arms: what `by_spec` holds under no spec
        lines += [f"build · {arm} {ref}" for _where, arm, ref, _why in entry["findings"] or ()
                  if arm in ("uncarried", "node")]
    owed = semantic == "every-exit" or (semantic == "with-spec-audit" and check_spec_audit_declared(root, slug))
    findings, readings = len(lines), read_lens_readings(root, conf, slug) if owed and units else {}
    for uid, rev in dict.fromkeys(units.values()) if owed else ():
        at = readings.get(uid, {})
        older = [r for r in at if r < rev]
        if at.get(rev) is not False:
            lines.append(f"lens {uid}@rev-{rev} · " + ("blocked" if rev in at else f"past {max(older)}" if older
                                                        else "none"))
    print(f"design-exit: {slug}{f' · unit {unit}' if unit else ''} · design.coverage {coverage} · "
          f"design.coverage.semantic {semantic} · {len(units)} spec(s) graded · {findings} finding(s) · "
          f"{len(lines) - findings} lens reading(s) missing"
          + (" · coverage off, no join read" if coverage == "off" else "")
          + (f" · no spec at or after {CARRIES_KEY} {value['cutoff']} defines it" if unit and not units else ""))
    for line in lines:
        print(f"design-exit: {line}")
    return 1 if lines and coverage == "refuse" else 0


def cmd_audit_pins(root: str, conf: dict, slug: str) -> int:
    """TOOL-dIndexedDesign-1 S3 — READ-ONLY: one `<unit id><TAB><header rev><TAB><verdict>` line per unit of the
    build, in unit order, for the unattended driver's hand-off. The verdict is `current` where a `spec-audit`
    record of the build pins the unit at its header revision or above, or only the audit's own fold moved it
    past, `past <N>` where `derive_past_pin_ids` names it past its highest pin, and `none` where none pins it.
    It is `blocked` where the highest pin at or above the header revision is a record's whose `## Verdict:` is
    `BLOCKED` (TOOL-dIndexedDesign-38 S26) and whose blockers name the unit, or cannot be told apart, the answer
    `read_blocked_units` gives `read_lens_readings` too: an audit that blocked a spec stands until its revision moves,
    and one with no review-shape line that reads holds every unit it pins.
    It reads the units and the records the render reads, and no other kind of record counts, a `coverage-lens`
    reading included. Exit 0; a slug no build holds is `main()`'s 2."""
    with contextlib.redirect_stdout(sys.stderr):   # a note of `collect`'s is no unit line
        build = next((b for b in collect(root, conf) if b["slug"] == slug), None)
        if build is None:
            raise Problem(f"--audit-pins names no build of this tree: {slug}")
        folder = f"{conf['MEMORY_ROOT']}/builds/{slug}/"
        tracked = [p for p in run("git", "ls-files", "--", folder, cwd=root).split("\n") if p]
        records = [dict(rec, path=p) for p, rec in read_bindings(root, tracked, conf).items() if rec["state"] == "bound"]
    past = dict(token.rsplit("@rev-", 1) for token in derive_past_pin_ids(build["units"], records, root))
    pinned, known = {}, spec_ids(root, tracked, conf)
    for r in records:
        if r.get("kind") == "spec-audit" and r.get("pins"):
            text = read_text_or_none(os.path.join(root, r["path"]))[0] or ""
            verdict = re.search(r"^## Verdict:[ \t]*(\S+)", text, re.M)
            held = ()
            if verdict and verdict[1] == "BLOCKED":
                held = read_blocked_units(text, read_audit_shape(text).get("blocker"), r["pins"], known)
                held = r["pins"] if held is None else held
            for i, rev in r["pins"].items():
                pinned.setdefault(i, []).append((int(rev), i in held))
    for u in build["units"]:
        top = max((rev for rev, _held in pinned.get(u["id"], ())), default=-1)
        blocked = top >= int(u["rev"]) and any(held for rev, held in pinned[u["id"]] if rev == top)
        verdict = (f"past {past[u['id']]}" if u["id"] in past else "blocked" if blocked
                   else "current" if u["id"] in pinned else "none")
        print(f"{u['id']}\t{u['rev']}\t{verdict}")
    return 0


#: A re-design inventory's verdict on a built unit and its `Of` line (TOOL-dIndexedDesign-20 S7)
INVENTORY_VERDICT_RE = re.compile(r"kept|retired|amended (?P<unit>\S+)")
INVENTORY_OF_RE = re.compile(r"(?P<slug>[A-Za-z0-9]+) @ (?P<rev>\S+)")


def check_inventory(root: str, conf: dict, slug: str) -> tuple:
    """TOOL-dIndexedDesign-20 S8 — THE INVENTORY JOIN: `(findings, counts)` over each `inventory` record of the build,
    `counts` the records, the `<slug> @ <sha8>` pins and the built units graded. Each `Of` line names a build at a commit,
    whose specs are read there and never at HEAD, and every unit CLOSED in them owes one `Verdict`.

    A finding names the record, the unit and the token: a CLOSED unit with no verdict, a unit with two, a verdict for a
    unit CLOSED in none of the pins, a verdict of no form or with no reason, an amending unit that is no unit of `slug`,
    is the built unit itself, or backticks its id in neither its Goal nor its Scope, and a record with no `Of` or no
    `Input`. A record that does not bind, an `Of` line of another shape, one whose revision names no commit and one that
    finds no spec there are each a `Problem`, since nothing was graded. What it does not check is `cmd_inventory`'s last
    line."""
    m, findings, counts = conf["MEMORY_ROOT"], [], {"records": 0, "pins": [], "units": 0}
    alt, place = _id_alternation(conf), build_spec_path_re(m)
    try:
        held = design_lib.read_kind_records(root, ("inventory",), slug).get(slug, {}).get("inventory", [])
        specs = {uid: text for _path, uid, text in design_lib.read_unit_specs(root, slug, m)} if held else {}
        for path, _ids, text in held:
            fields, status = design_lib.read_record_lines(path, text, ()), {}
            findings += [f"{path} — it has no `{f}` line" for f in ("Input", "Of") if not fields.get(f)]
            for line in fields.get("Of", ()):
                of = INVENTORY_OF_RE.fullmatch(line)
                if of is None:
                    raise Problem(f"{path}: the Of line `{line}` is not `<slug> @ <rev>`")
                sha, pin = design_lib.resolve_commit(root, of["rev"]), line
                paths = [p for p in read_tree_paths(root, sha) if place.match(p) and p.startswith(f"{m}/builds/{of['slug']}/")]
                units = [parse_spec_text(body, p, alt) for p, body in read_blobs_at_rev(root, sha, paths).items() if body]
                if not any(units):
                    raise Problem(f"{path}: {pin} holds no spec, so no built unit was read")
                for unit in filter(None, units):   # CLOSED at one of two pins of a build is CLOSED
                    if status.get(unit["id"]) != "CLOSED":
                        status[unit["id"]] = unit["status"]
                counts["pins"].append(f"{of['slug']} @ {sha[:8]}")
            built, ruled = [uid for uid, token in status.items() if token == "CLOSED"], []
            counts["records"], counts["units"] = counts["records"] + 1, counts["units"] + len(built)
            for line in fields.get("Verdict", ()):
                uid, verdict, reason = ([*(part.strip(" `") for part in re.split(r"\s·(?:\s|$)", line, maxsplit=2)), "", ""])[:3]
                ruled.append(uid)
                form = INVENTORY_VERDICT_RE.fullmatch(verdict)
                if form is None:
                    findings.append(f"{path} — {uid} · `{verdict}` is no verdict: kept, retired or amended <unit id>")
                if not reason:
                    findings.append(f"{path} — {uid} · `{verdict}` gives no reason")
                if fields.get("Of") and uid not in built:
                    findings.append(f"{path} — {uid} · `{verdict}` rules on a unit that reads "
                                    f"{status.get(uid, 'no status')} at its Of revision, not CLOSED")
                by = form["unit"].strip("`") if form and form["unit"] else None
                if by is None:
                    continue
                named = [tok for tag in ("section.goal", "section.scope")
                         for tok in design_lib.TICKED.findall(design_lib.read_spec_section(specs.get(by, ""), tag) or "")]
                why = ("the unit it amends" if by == uid else f"no unit of {slug}" if by not in specs
                       else None if any(re.search(design_lib.WHOLE_TOKEN % re.escape(uid), tok) for tok in named)
                       else f"a unit whose Goal and Scope backtick {uid} in neither")
                if why:
                    findings.append(f"{path} — {uid} · `{verdict}` names {why}")
            findings += [f"{path} — {uid} · has {ruled.count(uid)} verdicts" for uid in dict.fromkeys(ruled) if ruled.count(uid) > 1]
            findings += [f"{path} — {uid} · reads CLOSED at its Of revision and has no `Verdict`" for uid in built if uid not in ruled]
    except (design_lib.DesignRefusal, OSError) as exc:
        raise Problem(str(exc)) from None
    return findings, counts


def cmd_inventory(root: str, conf: dict, slug: str) -> int:
    """TOOL-dIndexedDesign-20 S8 — READ-ONLY: one line per finding of `check_inventory`, then the population line, last.
    Exit 1 on a finding, 0 on none; a slug no build holds and a record that cannot be graded are `main()`'s 2."""
    if not os.path.isdir(os.path.join(root, conf["MEMORY_ROOT"], "builds", slug)):
        raise Problem(f"--inventory names no build folder of this tree: {slug}")
    findings, counts = check_inventory(root, conf, slug)
    for line in findings:
        print(f"build-index: inventory — {line}")
    print(f"build-index: inventory — {slug} holds " + (
        f"{counts['records']} inventory record(s), over {', '.join(dict.fromkeys(counts['pins'])) or 'no build'}: "
        f"{counts['units']} built unit(s) graded, {len(findings)} finding(s)" if counts["records"]
        else "no inventory record, so nothing was joined")
        + " · does not check whether a verdict is the right one, an Of line the architect left out, or what the Input pin holds")
    return 1 if findings else 0


def cmd_check_asbuilt(root: str, conf: dict, staged: bool = False, here: str | None = None) -> int:
    """TOOL-dTrueNorth-16 S17 — the as-built view's verdicts, the findings `--write` cannot cure.

    It prints TOOL-dTrueNorth-6 S4's findings other than the view's byte drift — a record departing
    from a clause with no row, the head rule's two, a pipe in an `**After:**`, a pinned hash its clause
    does not carry, a moved `Baseline:` line, a view no `merge=ours` attribute guards (TOOL-dTrueNorth-26
    S16) — under `as-built VERDICT`, and exits 1. Its count line
    opens `build-index: as-built` on every armed run (TOOL-dTrueNorth-20 S4): `build-index: as-built
    clean · <n> deviation records` when no finding stands, and `build-index: as-built <k> finding(s)`
    above the `as-built VERDICT` block when any does. Off, all four DESIGN_* keys blank, it prints the
    one off line and exits 0; a partial key set and an unreadable pin are `main()`'s exit 2.

    Under `staged` its trigger is the render's (TOOL-dTrueNorth-20 S20, superseding S17's hand list),
    the one TOOL-dTrueNorth-16 S21 gives check 29: it runs when any staged path is a build-index input
    by `check_index_input`, this kit's own directory and the carries checker beside it included, so a
    staged edit of the verdict's own code is graded, plus DESIGN_RECORD and DESIGN_VIEW where they fall
    outside that set; otherwise it prints one held line and exits 0. `here` places a fixture's kit
    under its root, as `check_staged_render` takes it. Hygiene check 30 is its one caller.
    """
    if staged:
        kit, carries = resolve_render_inputs(root, conf, here)
        named = {str(conf.get(k) or "").strip() for k in ("DESIGN_RECORD", "DESIGN_VIEW")} - {""}
        paths = read_staged_paths(root)
        if paths is not None and not any(
                rel in named or check_index_input(rel, conf["MEMORY_ROOT"], kit, carries) for rel in paths):
            print("build-index: as-built held under --staged — no staged path is a build-index input, DESIGN_RECORD "
                  "or DESIGN_VIEW, so no verdict can have moved")
            return 0
    view = render_asbuilt_view(root, conf)
    if view["state"] == "off":
        print(view["line"])
        return 0
    if not view["findings"]:
        print(f"build-index: as-built clean · {view['records']} deviation records")
        return 0
    print(f"build-index: as-built {len(view['findings'])} finding(s)")
    return print_asbuilt_verdicts(view["findings"])


def print_check_verdicts(root: str, conf: dict) -> None:
    """TOOL-dTrueNorth-27 S4 — `--check --with-verdicts`' sections, printed ahead of `--check`'s own lines.

    Hygiene check 29's verb, `--check-coverage`, and check 30's, `--check-asbuilt`, run in this process,
    each under a captured stdout, a Problem mapped to exit 2 and its `build-index: <message>` line as
    `main()` maps it. Each section opens `build-index: verdict <check> exit <rc>` above the verb's lines,
    and `build-index: verdicts end` closes both, so a full hygiene run reads three verdicts from check 9's
    one generator process and splits them at those marker lines.

    Each verb's stderr is captured with its stdout (TOOL-dTrueNorth-31 S2), so a notice it writes lands in
    its own section and never ahead of the first marker, where the hygiene capture strips it; `main()`
    binds `sys.stderr` to stdout for the rest of the call. Any other exception a verb raises is its
    section's one `build-index: <type>: <message>` line with exit 2 (S12), so `--check` still runs and
    check 9 reads its own verdict rather than a traceback.
    """
    for check, verb in ((29, cmd_check_coverage), (30, cmd_check_asbuilt)):
        said = io.StringIO()
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            try:
                rc = verb(root, conf)
            except Problem as exc:
                print(f"build-index: {exc}")
                rc = 2
            except Exception as exc:  # noqa: BLE001  a crash stays in its own section (S12)
                print(f"build-index: {type(exc).__name__}: {exc}")
                rc = 2
        print(f"build-index: verdict {check} exit {rc}")
        sys.stdout.write(said.getvalue())
    print("build-index: verdicts end")


def extract_build_readmes(paths: list, memory_root: str) -> list:
    """TOOL-aRepatriatedFork-21. The build READMEs among `paths`: exactly `<m>/builds/<slug>/README.md`.

    The slot contract and the survey used to keep every tracked path ending in `/README.md`, at any
    depth, while the render keys on `builds/<slug>/`. An adopter whose legacy records are folders
    with a README inside (adopter ic carried 41) was then graded as 41 malformed builds the render never
    saw. ONE predicate for both verbs, because two copies of it are two answers to one question.
    """
    prefix = memory_root.rstrip("/") + "/builds/"
    return [p for p in paths if p.startswith(prefix) and p.endswith("/README.md")
            and p[len(prefix):].count("/") == 1]


def cmd_check_format(root: str, conf: dict) -> int:
    """The SLOT CONTRACT verb — deliberately NOT reachable from plan(), --write or --check (S1a).

    Build READMEs violate the sequence at this unit's base, so a refusal on the render path would red
    hygiene check 9 across the corpus on this unit's own commit. The leg at the last build position
    is what makes this binding; the surgery unit before it is what makes it pass.

    **WHAT THIS VERB DOES NOT CHECK**, stated here because a structural check reads as a semantic one
    to everybody who did not write it. It grades POSITION for every tracked build README, and SHAPE —
    the closed heading canon — only for the READMEs the declared registry BINDS. It does not grade
    what a slot SAYS, whether the description is the one first authored, or how big any slot is. Size
    is TOOL-dFramedEntrypoint-2's separate budget; immutability is a documented check in
    `memory/HYGIENE.md` and not a gated one, because 26 of 61 description blocks already carry more
    than one commit and a history predicate would have no green starting state.
    """
    m = conf["MEMORY_ROOT"]
    tracked = extract_build_readmes(run("git", "ls-files", "--", f"{m}/builds/", cwd=root).split("\n"), m)
    check_contract_registry(root, conf, tracked)
    bound = read_contract_registry(root, conf)
    # The declaration is asserted on EVERY run, bound population or not. Its integrity is not
    # conditional on anything using it.
    _here = resolve_slot_data_dir()
    if not (_here / SLOT_LIMITS).exists():
        raise Problem(f"{SLOT_LIMITS} is absent at {_here / SLOT_LIMITS}; a slot budget with no "
                      f"declared ceilings would grade nothing and report clean")
    check_slot_table(read_slot_table(str(_here / SLOT_LIMITS)), SLOT_LIMITS)
    bad, adv = [], []
    for rel in sorted(tracked):
        for line, why in slot_violations(read_text(os.path.join(root, rel)), rel, canon=rel in bound):
            bad.append(f"    {rel}:{line} — {why}")
        if rel in bound:
            h, a = scan_slot_budget(root, conf, rel)
            bad += h
            adv += a
    # The advisory prints BEFORE the verdict and never changes it. It also reaches nobody through the
    # runner on a green leg, which is why `--report` exists and why the per-leg log is the other half.
    for line, marker in adv:
        if not line.startswith("BUDGET WARN"):  # a warned breach prints alone (TOOL-dGroundRules-9)
            print("build-index ADVISORY — a slot passed its recorded high-water:")
        print(line)
        if marker:
            print(marker)
    if bad:
        print("build-index FORMAT — authored content outside the slot contract:")
        for line in bad:
            print(line)
        return 1
    graded = len([r for r in tracked if r in bound])
    unarmed = scan_unarmed_slots()
    if unarmed:
        print(f"build-index: NOTE {len(unarmed)} canonical slot(s) ship UNARMED — no declared "
              f"ceiling: {', '.join(unarmed)}")
    print(f"build-index: slot contract clean ({len(tracked)} build README(s); "
          f"heading canon BOUND on {graded})")
    if not graded:
        # A rule binding nothing must SAY so. A green line over an empty declared population is
        # indistinguishable from coverage, which is the class the charter names and the reason a
        # date-keyed cutoff was refused for this contract in the first place.
        print(f"build-index: NOTE the heading canon is bound on ZERO build READMEs — "
              f"{m}/{CONTRACT_REGISTRY} declares none, so trigger 3 graded nothing this run")
    return 0


def cmd_report(root: str, conf: dict) -> int:
    """Every bound README's slot sizes against both numbers. The margin, readable BEFORE a breach.

    This exists because the runner prints one ok line for a passing leg and echoes leg stdout only on
    failure, so an advisory inside a green leg reaches nobody. A warning nobody can read is a check
    nobody runs.
    """
    m = conf["MEMORY_ROOT"]
    here = resolve_slot_data_dir()
    limits = read_slot_table(str(here / SLOT_LIMITS)) if (here / SLOT_LIMITS).exists() else {}
    highs = read_slot_table(str(here / SLOT_HIGHWATER)) if (here / SLOT_HIGHWATER).exists() else {}
    bound = sorted(read_contract_registry(root, conf))
    if not bound:
        print(f"build-index: no build README is BOUND — {m}/{CONTRACT_REGISTRY} declares none, so "
              f"there is nothing to report sizes for. The ceilings below are declared and inert.")
        for h, _e, _b in SLOT_CANON:
            c = limits.get(h)
            print(f"    {h} — ceiling {c if c is not None else 'UNARMED'}")
        return 0
    for rel in bound:
        for head, size in measure_slot_sizes(read_text(os.path.join(root, rel))):
            c, hw = limits.get(head), highs.get(head)
            print(f"    {rel} · {head} — {size} B · high-water {hw if hw is not None else '-'} · "
                  f"ceiling {c if c is not None else 'UNARMED'}")
    return 0


def cmd_bump(root: str, conf: dict) -> int:
    """Rewrite the HIGH-WATER file from the measured tree. It never writes the ceiling file."""
    here = resolve_slot_data_dir()
    bound = sorted(read_contract_registry(root, conf))
    peak = {h: 0 for h, _e, _b in SLOT_CANON}
    for rel in bound:
        for head, size in measure_slot_sizes(read_text(os.path.join(root, rel))):
            peak[head] = max(peak.get(head, 0), size)
    p = str(here / SLOT_HIGHWATER)
    # A COMMENT IS A LINE WITH NO TAB — the same rule `read_slot_table` states, for the same reason,
    # and getting it wrong here duplicated all five rows on every run: 5 -> 10 -> 15. The two
    # functions parse ONE grammar, so they must agree about it; that agreement is now armed.
    keep = [l for l in read_text(p).split("\n") if "\t" not in l] if os.path.exists(p) else []
    while keep and not keep[-1].strip():
        keep.pop()
    rows = [f"{h}\t{peak[h]}" for h, _e, _b in SLOT_CANON]
    write_text(p, "\n".join(keep + rows) + "\n")
    print(f"build-index: high-water rewritten for {len(rows)} slot(s) over {len(bound)} bound "
          f"README(s); {SLOT_LIMITS} untouched")
    return 0


def cmd_survey(root: str, conf: dict) -> int:
    """Run the canon over EVERY tracked build README, bound or not, and report. Never fails.

    This repo requires a new gate predicate to be run over the real tree before it is wired, printing
    hits AND near-misses. It is a verb rather than a flag because `main()` ignores an unrecognised
    argument, so an acceptance criterion naming a flag that does not exist would pass by printing the
    ordinary clean line — which is precisely what this unit's first draft specified.
    """
    m = conf["MEMORY_ROOT"]
    tracked = sorted(extract_build_readmes(run("git", "ls-files", "--", f"{m}/builds/", cwd=root).split("\n"), m))
    bound = read_contract_registry(root, conf)
    hits = 0
    for rel in tracked:
        vs = slot_violations(read_text(os.path.join(root, rel)), rel, canon=True)
        tag = "BOUND  " if rel in bound else "unbound"
        if vs:
            hits += 1
            print(f"{tag} {rel} — {len(vs)} violation(s)")
            for line, why in vs:
                print(f"        :{line} — {why}")
        else:
            print(f"{tag} {rel} — conforms")
    print(f"build-index: survey over {len(tracked)} build README(s) — {hits} would fail the canon, "
          f"{len(tracked) - hits} conform; {len(bound)} are BOUND today")
    return 0


def derive_blob_name(data: bytes, algorithm: str) -> str:
    """The name git gives `data` as a blob, unfiltered, in a repository whose objects use `algorithm`."""
    return hashlib.new(algorithm, b"blob %d\0" % len(data) + data).hexdigest()


def print_rendered(rel: str, text: str | None, algorithm: str) -> None:
    """The line `--write --blobs` owes one path it is about to write as `text`, or to remove where that is None; nothing
    where `algorithm` is '', a write without that flag."""
    if algorithm:
        blob = "-" if text is None else derive_blob_name(text.encode("utf-8"), algorithm)
        print(f"build-index: rendered {blob} {rel}", flush=True)


def cmd_write(root: str, conf: dict, staged: bool = False, blobs: bool = False) -> int:
    """`--write`, and `--write-staged` with `staged`. Under `blobs`, the flag `--write --blobs`, each path this call
    writes is printed as `build-index: rendered <blob> <path>`, `<blob>` naming the bytes it writes and `-` a file it
    removes, so that a caller sharing the tree with another process can tell the render's writes from that one's. The
    line comes just before the write, so a render that raises or is killed part way has named all it touched."""
    read_library_switch(root)
    # TOOL-aLightenedLoop-1 S2 — any stamp goes before anything is written, so a write that refuses
    # part way leaves none behind.
    algorithm = run("git", "rev-parse", "--show-object-format", cwd=root).strip() if blobs else ""
    stamp = resolve_render_stamp(root)
    if stamp:
        with contextlib.suppress(FileNotFoundError):
            os.remove(stamp)
    # `--write-staged` (TOOL-aTrimmedWait-3): the pre-commit hook's remedy for a check 9 refusal. It
    # writes only the artifacts whose bytes moved and stages them, with each removed orphan, into the
    # index the hook was handed; every decline names its reason and exits 1, so the hook refuses as
    # before. Every other line of the render is this function's, never a copy.
    if staged:
        ok, why = check_staged_write(root, conf)
        if not ok:
            print(f"build-index: render NOT staged — {why}")
            return 1
    # TOOL-aLightenedLoop-6 S12 — the key's parts read BEFORE any read the render makes, and again at
    # the stamp: the stamp is written only when the render's own writes are all that moved between.
    before = read_render_state(root) if stamp else None
    written = {}
    check_archives_tracked(root, conf)
    # TOOL-dTrueNorth-16 S20 — THE VIEW FIRST. `plan()` renders the coverage regions from DESIGN_VIEW,
    # so writing the view after it left them rendered from the view as it was, and one `--write` was
    # no fixed point. A view verdict still blocks no write (TOOL-dTrueNorth-6 §4 "The host"), and a
    # pin it cannot read is held until every other artifact is written, then raised.
    view, refused = {"state": "unread"}, None
    try:
        view = render_asbuilt_view(root, conf)
    except Problem as exc:
        refused = exc
    # TOOL-dLinkedLibrary-6 S3 — the library views beside it, by the same rules: written before plan(), a
    # finding blocks no write, and a selector it cannot read is held, or declined here under staged.
    library = {"state": "unread"}
    try:
        library = library_views.render_library_views(root, conf)
    except ValueError as exc:
        refused = refused or Problem(f"library views refused · {exc}")
    if staged and refused:
        # TOOL-aTrimmedWait-8 S1 — a decline writes nothing, so the view refusal is declined here,
        # before the first write, and not raised after the render is staged.
        print(f"build-index: render NOT staged — {refused}")
        return 1
    # TOOL-aTrimmedWait-8 S2 — every path the staged mode writes or removes has its prior bytes
    # recorded first (None: it was absent), and the one `finally` below puts them all back when the
    # mode leaves before `git add` succeeds, on a decline return or on any exception.
    undo: dict = {}
    landed = False
    try:
        # TOOL-aTrimmedWait-4 — both paths write only what moved: a file left in place already holds
        # the bytes `write_text` would give it, so the tree is the one a full rewrite leaves.
        to_stage = []
        views = dict(library.get("views", {}))
        if view["state"] == "armed":
            views[view["rel"]] = view["text"]
        for rel in derive_moved_artifacts(root, views):
            view_path = os.path.join(root, rel)
            if staged:
                to_stage.append(rel)
                undo[rel] = pathlib.Path(view_path).read_bytes() if os.path.isfile(view_path) else None
            print_rendered(rel, views[rel], algorithm)
            write_text(view_path, views[rel])
            written[rel] = views[rel]
        artifacts, orphans, unmanaged, verdicts, guarded = plan(root, conf, create_missing=True)
        if staged and guarded:
            print(f"build-index: render NOT staged — the data-loss guard holds {' '.join(sorted(guarded))}")
            print_verdicts(verdicts, guarded, conf)
            return 1
        rendered = len(artifacts)
        moved = derive_moved_artifacts(root, artifacts)
        artifacts = {rel: artifacts[rel] for rel in moved}
        if staged:
            to_stage += moved + list(orphans)
            if not to_stage:
                print("build-index: render NOT staged — no artifact's bytes moved, so check 9's refusal is "
                      "not drift a render cures")
                return 1
            for rel in [*artifacts, *orphans]:
                path = os.path.join(root, rel)
                undo.setdefault(rel, pathlib.Path(path).read_bytes() if os.path.isfile(path) else None)
        for rel, text in sorted(artifacts.items()):
            print_rendered(rel, text, algorithm)
            write_text(os.path.join(root, rel), text)
            written[rel] = text
        for p in orphans:
            print_rendered(p, None, algorithm)
            os.remove(os.path.join(root, p))
            print(f"build-index: removed orphaned shard {p}")
        for p in unmanaged:
            print(f"build-index: WARNING unmanaged file under ledger/ left in place: {p}")
        print(f"build-index: wrote {len(artifacts)} artifact(s), {rendered - len(artifacts)} unchanged")
        if staged:
            # `run()` drops GIT_INDEX_FILE unless GOV_HOOK_INDEX names the same path; under `git commit -a`
            # only an add through the hook's index lands.
            env = _build_git_env()
            if os.environ.get("GIT_INDEX_FILE"):
                env["GIT_INDEX_FILE"] = os.environ["GIT_INDEX_FILE"]
            try:
                subprocess.run(["git", "add", "-A", "--", *to_stage], cwd=root, capture_output=True,
                               check=True, env=env)
            except (OSError, subprocess.CalledProcessError) as exc:
                raise Problem(f"render NOT staged — git add refused the rendered artifacts ({exc})") from None
        landed = True
    finally:
        if staged and not landed:
            for rel, prior in undo.items():
                path = pathlib.Path(root, rel)
                if prior is None:
                    path.unlink(missing_ok=True)
                else:
                    path.write_bytes(prior)
    if staged:
        for p in to_stage:
            print(f"build-index: staged {p}")
    # A RENDER IS NOT A VERDICT (fork F1). One unparseable ask row must not leave a whole tree
    # unrendered — that is the shape this file's own docstring forbids — so every verdict is
    # PRINTED here and the refusal belongs to `--check`. The data-loss guard is the one exception,
    # and it earns it: the view it names is the only artifact this verb did NOT write, and exiting
    # 0 after skipping a write would read as a successful render of it.
    rc = print_verdicts(verdicts, guarded, conf)
    # TOOL-dTrueNorth-6 S5 — the as-built view, written above before every other artifact, and its
    # findings printed by the same rule: a render is not a verdict.
    if view["state"] == "off":
        print(view["line"])
    elif view["state"] == "armed":
        print(f"build-index: wrote the as-built view {view['rel']}")
        print_asbuilt_verdicts(view["findings"])
    if library["state"] == "off":
        print(library["line"])
    elif library["state"] == "armed":
        for rel in sorted(library["views"]):
            print(f"build-index: wrote the library view {rel}")
    # TOOL-dLinkedLibrary-6 S3 — a library finding fails no write, and a write that printed one leaves no stamp.
    rc = print_library_verdicts(library) or rc
    if refused:
        raise refused
    # TOOL-aLightenedLoop-1 S2 — the stamp, only when `cmd_check` would exit 0 on the tree just written:
    # no verdict, no unmanaged file, no guarded view and no view refusal (raised above); and only when
    # the tree held still around the render but for its own writes (TOOL-aLightenedLoop-6 S12).
    if stamp and rc == 0 and not unmanaged and not guarded:
        after = read_render_state(root)
        if check_render_settled(root, before, after, written, orphans):
            key = derive_render_key(root, after)
            if key:
                write_text(stamp, key + "\n")
    return 1 if guarded else 0


# ----------------------------------------------------------------------------------------- selftest
# ----------------------------------------------------------------------------- the print modes
#: The tokens `--status` accepts. The seven the fold can derive, plus the placeholder it renders
#: when a hold target names nothing — a reader asking "what is UNRESOLVED right now" is asking the
#: same question as one asking what is BLOCKED, and leaving it out would make that question
#: unanswerable by the one mode built to answer it.
ASK_STATUS_TOKENS = STATUS_TOKENS + (backlog.UNRESOLVED,)
ASK_ID_RE = backlog.load_id_grammar().SlugPattern(
    lambda g: r"^[A-Za-z][A-Za-z0-9]*-(?:" + g.slug_class + r")-\d+$")   # the slug grammar's (TOOL-dTotalRecall-5 S7)
ASK_USAGE = ("usage: gen_build_index.py --asks [FAMILY|ID] [--all] [--status <token>] "
             "[--build <slug>] [--json|--tsv] [--ready [IDLIST]] [--target <slug>] "
             "[--live-builds <slug>…] [--at <rev>] [--probe <id>] "
             "[--path <path>… [--limit <n>]]")
#: The options that take a LIST of bare words rather than one value. Their list ends at the next
#: `--option` or at the end of argv, and NOT at the first token starting with `-`: an IDLIST
#: continuation is spelled `-4`, so a one-dash stop would silently truncate every mandate that
#: used the continuation form — the fix-F2 narrowing, reintroduced by the argument parser.
ASK_LIST_OPTIONS = {"--ready": "ready", "--live-builds": "live_builds", "--path": "path"}
ASK_VALUE_OPTIONS = {"--status": "status", "--build": "build", "--target": "target",
                     "--at": "at", "--probe": "probe", "--limit": "limit"}
#: The `summary` field's cap, in encoded UTF-8 bytes with the ellipsis inside it.
ASK_SUMMARY_BYTES = 160
#: How many rows `--path` keeps when no `--limit` is given. `--limit 0` lifts the cap.
ASK_PATH_LIMIT = 20
#: The options `--path` refuses beside it (S5): each reads a population `--path` would silently
#: shrink — `--tsv` and its READY options grade a mandate, and an id or a probe names one ask.
ASK_PATH_CONFLICTS = ("tsv", "ready", "target", "live_builds", "probe")
_ASK_PATH_LINE_RE = re.compile(r":\d+$")


def resolve_ask_path(value: str) -> str:
    """One locator or `--path` value in the form both sides are compared in: a backslash folded to
    a slash, a trailing `:<line>`, a leading `./` and a trailing `/` dropped."""
    out = _ASK_PATH_LINE_RE.sub("", value.strip().replace("\\", "/"))
    while out.startswith("./"):
        out = out[2:]
    return out.rstrip("/")


def check_ask_path(locators, paths, memory_root: str) -> bool:
    """True when one locator is one of `paths`, or a whole-segment directory of one, or under one.

    A locator relative to the memory root matches as if prefixed by it, because the records write
    `builds/<slug>/…` as often as `memory/builds/<slug>/…`. Strings only: nothing is opened.
    """
    for raw in locators:
        loc = resolve_ask_path(raw)
        if not loc:
            continue
        for cand in (loc, f"{memory_root}/{loc}"):
            for path in paths:
                if cand == path or cand.startswith(path + "/") or path.startswith(cand + "/"):
                    return True
    return False


def read_asks_args(argv: list) -> dict:
    """`--asks`'s own argument parse. One positional, ten options, and no silent tolerance.

    The positional is `pick` and NOT `target`: `--target` is TOOL-dDerivedDocket-15's option naming
    the build folder R2 admits a live closing spec from, and one key answering both questions is
    how a filter silently becomes a grading input.
    """
    out = {"pick": "", "all": False, "status": "", "build": "", "json": False, "tsv": False,
           "ready": None, "target": "", "live_builds": None, "at": "", "probe": "",
           "path": None, "limit": ""}
    rest = list(argv)
    while rest:
        token = rest.pop(0)
        if token in ("--all", "--json", "--tsv"):
            out[token[2:]] = True
        elif token in ASK_VALUE_OPTIONS:
            if not rest:
                raise Problem(f"{token} takes a value. {ASK_USAGE}")
            out[ASK_VALUE_OPTIONS[token]] = rest.pop(0)
        elif token in ASK_LIST_OPTIONS:
            got: list = []
            while rest and not rest[0].startswith("--"):
                got.append(rest.pop(0))
            # AN EMPTY LIST IS ACCEPTED, not a usage error (S6). `--ready` with no id sets an EMPTY
            # mandate and an EMPTY examined population, which is a legitimate answer — nothing was
            # mandated, so nothing is graded — and refusing it would make a caller that assembles
            # its list from a filter have to special-case the day the filter matches nothing.
            out[ASK_LIST_OPTIONS[token]] = got
        elif token.startswith("--"):
            raise Problem(f"--asks: unknown option {token}. {ASK_USAGE}")
        elif out["pick"]:
            raise Problem(f"--asks takes at most one FAMILY or ID, and was given `{out['pick']}` "
                          f"and `{token}`. {ASK_USAGE}")
        else:
            out["pick"] = token
    if out["json"] and out["tsv"]:
        raise Problem("--asks: --json and --tsv are two projections of one answer, and a run that "
                      "printed both would put a JSON object in a consumer's TAB stream. "
                      f"{ASK_USAGE}")
    if out["path"] is None:
        if out["limit"]:
            raise Problem(f"--asks: --limit caps what --path matched, and no --path was given. "
                          f"{ASK_USAGE}")
        return out
    for key in ASK_PATH_CONFLICTS:
        if out[key] not in ("", None, False):
            raise Problem(f"--asks: --path and --{key.replace('_', '-')} cannot be combined: "
                          f"--path ranks and caps the rows, which would shrink what that option "
                          f"reads. {ASK_USAGE}")
    if ASK_ID_RE.match(out["pick"]):
        raise Problem(f"--asks: --path and an id pick `{out['pick']}` cannot be combined: an id "
                      f"names one ask already. {ASK_USAGE}")
    if out["limit"] and not out["limit"].isdigit():
        raise Problem(f"--asks: --limit takes a non-negative integer, and was given "
                      f"`{out['limit']}`. {ASK_USAGE}")
    paths = []
    for value in out["path"]:
        folded = value.replace("\\", "/")
        if folded.startswith("/") or re.match(r"^[A-Za-z]:", folded) or ".." in folded.split("/"):
            raise Problem(f"--asks: --path `{value}` is absolute or climbs out with `..`; give a "
                          f"repo-relative path. {ASK_USAGE}")
        paths.append(resolve_ask_path(value))
    out["path"] = paths
    return out


def build_ask_row(ask, fold, evidence: dict) -> dict:
    """One ask's PINNED projection. These field names are a contract, not a convenience.

    The switch-over's drift signals read `closing`, `declining`, `live_specs` and `sev` by name, and
    the agent carriers read the rest. Renaming one is a breaking change to a consumer this file
    cannot see, which is why they are listed in the spec and asserted by an arm.

    `pointer` and `summary` were ADDED by TOOL-aMendedFleet-10, so a reader of one row no longer
    has to open the BACKLOG.md it names; every consumer reads by name, so the addition moves none.
    `data` is the ask row's own `data` clause values in order, `[]` for none, ADDED the same way by
    TOOL-dFurnishedOrders-7: a repair ask carries the fact it repairs there. A SCOPE row's `data` is
    not in it.
    """
    return {
        "data": backlog.read_clause_values(ask.clauses, "data"),
        "pointer": ask.pointer,
        "summary": backlog.render_summary_cell(ask.text, ASK_SUMMARY_BYTES, by_bytes=True),
        "id": ask.id,
        "home": ask.slug,
        "file": ask.path,
        "line": ask.line,
        "filed": ask.filed,
        "unit": bool(ask.unit),
        "status": fold.statuses.get(ask.id, backlog.UNRESOLVED),
        "decided_by": fold.decided.get(ask.id, ""),
        "sev": fold.severities.get(ask.id, backlog.UNLABELLED),
        "closing": list(evidence.get("closing", ())),
        "declining": list(evidence.get("declining", ())),
        "holds": list(evidence.get("holds", ())),
        "live_specs": list(evidence.get("live_specs", ())),
    }


def render_asks_table(picked: list, excerpt: int) -> str:
    """The human form. Header and separator ALWAYS, so an empty result is a visible empty set."""
    out = ["| Ask | Status | Sev | Decided by | Filed | Home | Summary |",
           "|---|---|---|---|---|---|---|"]
    for ask, row in picked:
        out.append(f"| {row['id']} | {row['status']} | {row['sev']} | "
                   f"{row['decided_by'] or backlog.VIEW_NONE} | {row['filed']} | {row['home']} | "
                   f"{backlog.render_summary_cell(ask.text, excerpt)} |")
    return "\n".join(out)


def render_ask_detail(ask, row: dict, clauses: dict = None) -> str:
    """One ask, and EVERYTHING that decided it — which is what the view header promises.

    A terminal ask leaves every view, so this is the only place its story is told; printing the
    status without the evidence would answer "what" and leave "why" to a grep of four files.

    THE MERGED CLAUSES PRINT ONE LINE PER VALUE, not one per label (TOOL-dDerivedDocket-15). A
    label carrying two values — the ask row's and a SCOPE row's — is the normal case once a
    non-filer may scope somebody else's ask, and folding them to one line would be the one-value
    field recording a mixed outcome that this kit already keeps a gotcha about.
    """
    out = [f"{row['id']} · {row['status']} · sev {row['sev']} · filed {row['filed']} · "
           f"home {row['home']} · {row['file']}:{row['line']}"]
    for label, value in (("decided by", row["decided_by"]),
                         ("closing", " ".join(row["closing"])),
                         ("declining", " ".join(row["declining"])),
                         ("held on", " ".join(row["holds"])),
                         ("live specs", " ".join(row["live_specs"]))):
        out.append(f"  {label:<11} {value or backlog.VIEW_NONE}")
    for label in backlog.CLAUSE_LABELS:
        for value in (clauses or {}).get(label, ()):
            out.append(f"  {label:<11} {value}")
    out.append(f"  {'text':<11} {ask.text}")
    return "\n".join(out)


# ------------------------------------------------ TOOL-dDerivedDocket-15 — the ask ENVELOPE
# An unattended run pointed at asks can only execute one that says what was seen, what done looks
# like and where the work lives. The grammar and the predicate are `backlog.py`'s, because they are
# pure text and a pure fold; everything HERE is the part that touches a tree: which paths exist,
# which blobs a rev holds, which command a declaration admits, and what gets written.
IDLIST_ELISIONS = ("...", "…")
#: A bare `-N` or `-N..M` continuation: the family and slug of the id before it, a new sequence.
IDLIST_CONT_RE = re.compile(r"^-(?P<lo>\d+)(?:\.\.(?P<hi>\d+))?$")

#: Every empty field of the machine projection carries THIS, never nothing. The kit reads TAB
#: records with a TAB-separated `read`, where a RUN of tabs collapses, so an empty field would
#: shift every field after it left and a consumer parsing by position would misread a row that
#: still carried the right number of separators.
TSV_NONE = "-"
ASK_TSV_HEAD = "ask"
ASK_TSV_COUNT = 11
ASK_TSV_EXAMINED = "examined"
READY_COLUMNS = ("Ask", "Status", "Sev", "Ready", "Missing", "Holds", "Grant", "Closers")


def read_idlist(tokens, alt: str) -> list:
    """The IDLIST grammar of design §19.2, read ALL OR NOTHING (fix F2).

    A token that fails REFUSES THE WHOLE LIST rather than being dropped, because a re-typed prompt
    once silently narrowed six asks to two and the four it lost were simply never built. An elision
    is refused BY NAME for the same reason: `…` is the one token a reader is sure of and a parser
    cannot be, so it must never expand to "whatever the tool guessed".

    Duplicates collapse, order is preserved, and the answer is the list a caller can iterate.
    """
    ids: list = []
    bad: list = []
    stem = ""
    for token in tokens:
        # AN ELISION IS MATCHED INSIDE A TOKEN, not only as one. `EXMP-aFoo-3...5` is the shape a
        # re-typed prompt actually produced, and a whole-token test reported it as "not an id" —
        # true, and useless to the reader, who then has to work out that the third dot is the
        # whole story. The two-dot RANGE is unaffected, because `..` does not contain `...`.
        hit = [e for e in IDLIST_ELISIONS if e in token]
        if hit:
            bad.append(f"`{token}` (carries `{hit[0]}`, and an elision names no id; write "
                       f"every one, or a `lo..hi` range)")
            continue
        cont = IDLIST_CONT_RE.match(token)
        if cont:
            if not stem:
                bad.append(f"`{token}` (a continuation with no id before it to continue)")
                continue
            lo = int(cont.group("lo"))
            hi = int(cont.group("hi") or cont.group("lo"))
            if hi < lo:
                bad.append(f"`{token}` (a range that counts backwards)")
                continue
            ids += [f"{stem}-{n}" for n in range(lo, hi + 1)]
            continue
        got, wrong = _expand_ids(token, alt)
        if wrong or not got:
            bad.append(f"`{token}` (neither an id, an id range, nor a `-N` continuation)")
            continue
        ids += got
        stem = got[-1].rsplit("-", 1)[0]
    if bad:
        raise Problem("the id list is read ALL or NOTHING, because a dropped token is a mandate "
                      "that silently narrowed: " + "; ".join(bad))
    return list(dict.fromkeys(ids))


def read_tree_paths(root: str, rev: str) -> list:
    """Every path in ONE pinned tree. `git ls-tree`, never `ls-files`, which reads the INDEX."""
    return [p for p in run("git", "ls-tree", "-r", "--name-only", rev, cwd=root).split("\n") if p]


def read_blobs_at_rev(root: str, rev: str, paths: list) -> dict:
    """`path -> text`, or `None` per path the rev does not hold, in ONE `git cat-file --batch`.

    ONE PROCESS FOR THE WHOLE READ. A corpus is a few hundred blobs, and this repo's own memory
    note prices process creation as the dominant cost of a suite on the node that measured it.

    The read is `tree_lib.read_blobs_at`, the kit's one `<rev>:<path>` bytes reader (TOOL-dTrueNorth-20
    S33): each body sliced by its byte size before it is decoded, then UTF-8 with CRLF folded alone,
    exactly as `read_text` does, so a pinned read and a working-tree read of one file cannot disagree
    about a lone CR. A missing object, a tree and a blob that is not UTF-8 each read None. A failed call
    is a `Problem` naming it.
    """
    if not paths:
        return {}
    try:
        blobs = read_blobs_at(root, [(rev, p) for p in paths])
    except OSError as exc:
        raise Problem(str(exc)) from None
    return {p: blobs.get((rev, p)) for p in paths}


def build_path_probe(paths):
    """`path -> bool` over a tracked path list, with every DIRECTORY prefix admitted too.

    Directories are admitted because a POINTER legitimately names a folder — a kit's own directory
    is where a reader is often being sent — and R4 asks whether the tree HOLDS the thing pointed
    at, not whether it is a regular file.

    The prefixes are precomputed rather than tested with a per-call prefix scan: the walk happens
    once per RUN and the probe is called several times per ask, so the scan would otherwise be
    quadratic in a corpus this mode already reads every blob of.
    """
    have = set(paths)
    dirs: set = set()
    for path in have:
        parts = path.split("/")
        for i in range(1, len(parts)):
            dirs.add("/".join(parts[:i]))
    return lambda path: bool(path) and (path in have or path in dirs)


def read_backlog_at_rev(root: str, rev: str, conf: dict) -> dict:
    """`read_backlog`'s reading, over a PINNED tree. The same keys, plus `tracked`.

    **WHAT THIS DOES NOT READ**, because a structural reader reads as a semantic one to everybody
    who did not write it. It reads the BACKLOG files and the spec headers at `<rev>` and nothing
    else: no build README, so the build-status map is empty and V10 — the closeout join over
    FINISHED builds — cannot fire here. That is right for a print mode and wrong for a merge bar,
    which is why this is not the function `--check` calls. The conf is the CALLER's, and a caller
    that means a pinned one reads it with `read_conf_at_rev`.
    """
    m = conf["MEMORY_ROOT"]
    bconf = _read_backlog_conf(conf)
    tracked = read_tree_paths(root, rev)
    families = tuple(sorted({pair.split(":")[1] for pair in conf["FAMILIES"].split()
                             if ":" in pair}))
    out = {"mode": bconf.mode, "conf": bconf, "corpus": None, "fold": None, "families": families,
           "excerpt": backlog.EXCERPT_DEFAULT, "verdicts": [], "line": "", "tracked": tracked}
    if bconf.mode != "builds":
        out["corpus"] = backlog.build_corpus([])
        out["fold"] = backlog.derive_statuses(out["corpus"])
        out["line"] = (f"build-index: backlog layout is `shards` at {rev} — no ask is filed per "
                       f"build there, so every id in a mandate grades `no` on R1")
        return out
    out["excerpt"] = _read_excerpt(conf)
    grammar = backlog.build_grammar(families)
    rows = sorted(p for p in tracked if p.startswith(f"{m}/builds/")
                  and p.endswith("/BACKLOG.md") and p.count("/") == 3)
    spec_sel = re.compile(r"^" + re.escape(m) + r"/builds/[^/]+/spec/.*\.md$")
    specs = sorted(p for p in tracked if spec_sel.match(p))
    blobs = read_blobs_at_rev(root, rev, rows + specs)
    files, verdicts = [], []
    for rel in rows:
        text = blobs.get(rel)
        if text is None:
            verdicts.append(backlog.Verdict(2, f"{rel}: unreadable at {rev}", (rel,)))
            continue
        files.append(backlog.parse_file(rel, text, grammar))
    index: dict = {}
    for rel in specs:
        text = blobs.get(rel)
        if text is None:
            continue
        try:
            unit = parse_spec_text(text, rel, _id_alternation(conf))
        except Problem as exc:
            # A MALFORMED HEADER AT A PINNED REV IS NOT THIS MODE'S REFUSAL. `--check` grades the
            # working tree and owes that verdict there; a print mode asked about history must not
            # refuse to answer because a spec somebody has since repaired was once wrong.
            #
            # IT IS STILL A DEGRADATION, AND IT SAYS SO. A spec dropped here is a spec absent from
            # the index, which moves the status of every ask it closes and therefore moves R2 —
            # so a run that swallowed it would hand back a grade computed over a corpus it never
            # mentioned. The notice is on stderr, with the rest of this mode's notices.
            print(f"build-index: at {rev}, {rel} carries a header this reader refuses, so it is "
                  f"absent from the pinned spec index and any ask it closes grades without it: "
                  f"{exc}", file=sys.stderr)
            continue
        if unit:
            index[unit["id"]] = backlog.Spec(unit["id"], rel, unit["status"],
                                             tuple(unit["closes"]), tuple(unit["advances"]))
    corpus = backlog.build_corpus(files, index, {})
    fold = backlog.derive_statuses(corpus)
    verdicts += backlog.derive_verdicts(corpus, bconf)
    counts = fold.counts
    out.update(corpus=corpus, fold=fold, verdicts=verdicts,
               line=(f"build-index: backlog at {rev} — {counts['asks']} ask(s) · "
                     f"{counts['rows']} row(s) · {counts['links']} link(s) in "
                     f"{counts['files']} file(s) · {counts['live']} live · "
                     f"{len(verdicts)} verdict(s)"))
    return out


def build_grade_row(grader, deciders: dict, ask_id: str) -> dict:
    """One ask's WHOLE answer, as the values both projections print. No field is ever empty.

    The human table and the machine line are rendered from THIS dict and never computed twice: a
    reader comparing a pasted table against a parsed row is entitled to find the same answer, and
    two renderers each deriving their own is how those two stop agreeing.
    """
    rows = [a for p in grader.corpus.files for a in p.asks if a.id == ask_id]
    ready = backlog.derive_ready(grader, ask_id)
    sev = grader.fold.severities.get(ask_id, backlog.UNLABELLED)
    # THE HOME IS NEVER EMPTY. A filed ask's home is the folder it is filed in; an id nobody filed
    # still names its build in its own slug component, and printing THAT rather than a blank is
    # what lets the reader of a `no · R1` row go and look in the right place.
    # Parsed by the one id parser under the caller-bound families (TOOL-dTotalRecall-38 S3); the id
    # itself where it refuses.
    home = rows[0].slug if len(rows) == 1 and rows[0].slug else None
    if home is None:
        try:
            home = backlog.load_id_grammar().parse_id_parts(ask_id, None, alt=backlog.ANY_FAMILY)[1]
        except ValueError:
            home = ask_id
    return {
        "id": ask_id,
        "status": grader.fold.statuses.get(ask_id, backlog.UNRESOLVED),
        "decided_by": ",".join(deciders.get(ask_id, ())) or TSV_NONE,
        "home": home,
        "sev": TSV_NONE if sev == backlog.UNLABELLED else sev,
        "ready": ready.grade,
        "missing": ",".join(ready.missing) or TSV_NONE,
        "holds": ",".join(ready.holds) or TSV_NONE,
        "grant": ",".join(ready.grant) or TSV_NONE,
        "closers": ",".join(ready.closers) or TSV_NONE,
        "file": rows[0].path if len(rows) == 1 else "",
        "text": rows[0].text if rows else "",
    }


def render_grade_tsv(row: dict) -> str:
    """The eleven-field machine line. The field ORDER is the contract; see this unit's §4."""
    return "\t".join((ASK_TSV_HEAD, row["id"], row["status"], row["decided_by"], row["home"],
                      row["sev"], row["ready"], row["missing"], row["holds"], row["grant"],
                      row["closers"]))


def render_ready_table(rows: list, m: str) -> str:
    """The human form of the same data. Header and separator ALWAYS, so empty is a VISIBLE empty.

    THE FIRST CELL IS LINK-WRAPPED, and that is not decoration. The sibling kit's anchor grammar
    reads a bare-id first cell as a line DEFINING that record, so a pasted copy of such a table
    would make every ask in it a second claimant under the id-corpus check. A backtick would not
    help — the anchor pattern admits one. A markdown link does, because its bracket is outside the
    character set that pattern allows in front of the id.
    """
    out = ["| " + " | ".join(READY_COLUMNS) + " |", "|" + "---|" * len(READY_COLUMNS)]
    for row in rows:
        link = row["file"] or f"{m}/builds/{row['home']}/BACKLOG.md"
        out.append(f"| [{row['id']}]({link}) | {row['status']} | {row['sev']} | {row['ready']} "
                   f"| {row['missing']} | {row['holds']} | {row['grant']} | {row['closers']} |")
    return "\n".join(out)


def render_ready_summary(rows: list, at: str) -> str:
    """Every grade counted, and the tree the grades are about.

    The counts are not derivable by a reader who would have to count rows, and `at` is the field a
    stale paste is caught by — a table with no tree named is a claim about no particular day.
    """
    grades = [r["ready"] for r in rows]
    return (f"asks: {len(rows)} examined · {grades.count('yes')} ready · "
            f"{grades.count('legacy')} legacy · {grades.count('no')} not ready · "
            f"at {at or 'the working tree'}")


# ------------------------------------------------------------------------------- the probe runner
#: The conf key that DECLARES which commands `--probe` may execute. Blank ships everywhere,
#: including here (owner ruling D12-e): ask text is written by whoever filed the ask, so this is
#: the one place in the kit that would execute a filer's bytes, and a tree that has not thought
#: about that must not be able to do it by default.
PROBE_ALLOW_KEY = "PROBE_ALLOW"
#: Entries are separated by this and by nothing else, because an ENTRY is a sequence of argv tokens
#: separated by whitespace — the two separators cannot be the same character or a two-token entry
#: would be indistinguishable from two one-token ones.
PROBE_ENTRY_SEP = "|"
#: The bound is `design_lib.PROBE_TIMEOUT_SECONDS`. A command that outlives it is KILLED and reported as never
#: answered, a different outcome from a failure: a probe that hung tells you nothing about the ask, and
#: reporting it as a red would be a claim the run cannot support.
#: How much of a probe's output is printed. The whole of it would land in a transcript.
PROBE_TAIL_LINES = 20
#: Refused BEFORE the command is split, never escaped. Every one of these means something to a
#: shell, this runner starts no shell, and a token carrying one is therefore either a mistake or an
#: attempt — and the two are indistinguishable from here, which is exactly why neither runs.
PROBE_METACHARS = ";|&$<>()[]{}`\\'\"*?!#~\n\r\t"


def read_probe_allow(conf: dict) -> tuple:
    """`PROBE_ALLOW` as a tuple of entries, each a tuple of argv tokens. Blank is the empty tuple."""
    raw = (conf.get(PROBE_ALLOW_KEY) or "").strip()
    return tuple(tuple(entry.split()) for entry in raw.split(PROBE_ENTRY_SEP) if entry.split())


def check_probe_command(command: str, entries: tuple) -> tuple:
    """`(argv, why)` — the command's argv when a declared entry admits it, else the refusal.

    THE MATCH IS TOKEN FOR TOKEN ON A PREFIX, never a string prefix (§8 F5). A string prefix admits
    `python3x` under an entry reading `python3`, and `tools/../x` under one reading `tools/`; both
    were the reason the string form was rejected rather than a hypothetical.

    A SINGLE-TOKEN INTERPRETER ENTRY ADMITS ARBITRARY CODE — `python3` admits `python3 -c` followed
    by anything a filer wrote. That is stated here and in the conf example rather than prevented,
    because a tree may legitimately declare one; what it may not do is declare one unknowingly.
    """
    bad = [c for c in PROBE_METACHARS if c in command]
    if bad:
        shown = " ".join(repr(c) for c in bad)
        return (), (f"the command carries {shown}, which mean something to a shell; this runner "
                    f"starts no shell, so a command carrying one is refused before it is split "
                    f"rather than escaped")
    argv = tuple(command.split())
    if not argv:
        return (), "the command is empty"
    if not entries:
        return (), (f"{PROBE_ALLOW_KEY} is blank in this tree, so no command is admitted; the key "
                    f"that would admit `{' '.join(argv)}` is {PROBE_ALLOW_KEY}")
    for entry in entries:
        if len(entry) <= len(argv) and all(a == b for a, b in zip(entry, argv)):
            return argv, ""
    declared = PROBE_ENTRY_SEP.join(" ".join(e) for e in entries)
    return (), (f"no {PROBE_ALLOW_KEY} entry matches `{' '.join(argv)}` token for token; the tree "
                f"declares: {declared}")


def run_probe(root: str, argv: tuple, timeout: int) -> tuple:
    """`(status, output, answered)` for one bounded run from the repo root, with NO shell.

    `answered` is False when the bound killed it, and the caller prints that rather than a status:
    a killed probe answered nothing, and reporting a synthesised non-zero would be a verdict the
    run did not earn.
    """
    try:
        done = subprocess.run(argv, cwd=root, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=timeout, shell=False)
    except subprocess.TimeoutExpired:
        return None, "", False
    except OSError as exc:
        return None, f"{type(exc).__name__}: {exc}", True
    return done.returncode, (done.stdout or "") + (done.stderr or ""), True


def scan_run_commands(corpus, ask_id: str) -> list:
    """`[(where, seen)]` — every merged `seen` carrying a `run`, WITH the row that wrote it.

    The merge in `backlog.derive_clauses` answers "what do the clauses say"; this walk answers
    "who said it", which is the question the ambiguity refusal has to answer. Two rows carrying a
    command is a refusal naming BOTH, because running one of them would be running a second
    writer's command for somebody else's ask and ignoring the other would be silent (§8 F7).
    """
    out = []
    for parsed in corpus.files:
        for ask in parsed.asks:
            if ask.id != ask_id:
                continue
            for value in backlog.read_clause_values(ask.clauses, "seen"):
                seen = backlog.parse_seen(value)
                if seen.command:
                    out.append((f"{ask.path}:{ask.line}", seen))
        for row in parsed.rows:
            if row.cls != "scope" or row.target != ask_id:
                continue
            for value in backlog.read_clause_values(row.extra["clauses"], "seen"):
                seen = backlog.parse_seen(value)
                if seen.command:
                    out.append((f"{row.path}:{row.line}", seen))
    return out


def cmd_probe(root: str, conf: dict, corpus, ask_id: str) -> int:
    """`--asks --probe <id>`: the ONE path in this kit that may execute a filer's bytes.

    Everything it prints goes to STDOUT, because a probe's answer IS its value; the refusals go to
    stderr with the rest of this mode's notices. It exits 0 when it ran and 2 when it refused,
    which is the shape a caller can tell apart from the probed command's own status.
    """
    found = scan_run_commands(corpus, ask_id)
    if not found:
        print(f"build-index: {ask_id} carries no `seen … run` command in its merged clauses, so "
              f"there is nothing to probe", file=sys.stderr)
        return 2
    if len(found) > 1:
        rows = "; ".join(f"{where} runs `{seen.command}`" for where, seen in found)
        print(f"build-index: {ask_id}'s merged clauses carry {len(found)} `seen … run` commands "
              f"and which one answers it has more than one answer, so nothing ran — {rows}",
              file=sys.stderr)
        return 2
    where, seen = found[0]
    argv, why = check_probe_command(seen.command, read_probe_allow(conf))
    print(f"probe {ask_id} · {where} · locator {seen.kind or 'unreadable'} {seen.path}")
    if why:
        print(f"probe {ask_id} · REFUSED · {why}")
        return 2
    status, output, answered = run_probe(root, argv, design_lib.PROBE_TIMEOUT_SECONDS)
    if not answered:
        print(f"probe {ask_id} · NEVER ANSWERED · `{' '.join(argv)}` outlived the "
              f"{design_lib.PROBE_TIMEOUT_SECONDS}s bound and was killed, so it says nothing about this ask")
        return 2
    print(f"probe {ask_id} · RAN · `{' '.join(argv)}` · exit {status}")
    tail = [line for line in output.split("\n") if line.strip()][-PROBE_TAIL_LINES:]
    for line in tail:
        print("    " + line)
    return 0


def cmd_asks(root: str, conf: dict, args: dict) -> int:
    """The print modes. They write no file, and stdout carries the mode's VALUE and nothing else.

    THE REDIRECT IS AROUND THE WHOLE READ, not around whichever notices this file happens to
    print. `collect()` prints a tolerated-header line and a liveness line on every run, and a JSON
    consumer handed either of them ahead of the object gets a decode error — the class the hygiene
    engine's own ON STDERR note records. Redirecting the read wholesale means a notice added to any
    callee later is on stderr by construction rather than by somebody remembering this rule. Under
    `--tsv` the same rule is what leaves stdout holding the `ask` lines and the `examined` line and
    nothing else, which is the whole reason a consumer may parse it by position.

    EXIT 0 ON A FOLD VERDICT (fork F8). The one tool built to explain a verdict must not refuse to
    run while one exists. A `collect()` REFUSAL is the opposite case and exits 1 with nothing on
    stdout: the tree could not be read, so there is no value to print and a partial one would be
    worse than none. A GRADE NEVER DECIDES THE EXIT STATUS either — an all-`no` mandate is an
    answer, printed in full, at 0; reported as a non-zero it would reach a caller's preflight as a
    producer FAILURE naming an exit status instead of as the refusal that names each id's rules.

    WHICH TREE. `--at <rev>` pins both the records and the DECLARATIONS: the conf is re-read at
    that rev through `read_conf_at_rev`, because `ASK_CUTOFF` decides a `legacy` grade and a grade
    mixing a pinned tree with evaluation-time declarations is not a function of the rev it names.
    """
    if args["status"] and args["status"] not in ASK_STATUS_TOKENS:
        print(f"build-index: --status {args['status']} is not a derived status token; the set is "
              f"{' '.join(ASK_STATUS_TOKENS)}", file=sys.stderr)
        return 2
    at = args["at"]
    reading: dict = {}
    tracked: list = []
    with contextlib.redirect_stdout(sys.stderr):
        try:
            if at:
                conf = read_conf_at_rev(root, at)
                reading = read_backlog_at_rev(root, at, conf)
                tracked = reading["tracked"]
                print(reading["line"], file=sys.stderr)
            else:
                collect(root, conf, backlog_out=reading)
                tracked = [p for p in run("git", "ls-files", cwd=root).split("\n") if p]
        except Problem as exc:
            print(f"build-index: {exc}", file=sys.stderr)
            return 1
    # AN EMPTY CORPUS RATHER THAN `None`, so every reader below is written once. Under `shards`
    # there is no per-build ask at all, and the honest answer to "is this id ready" is then `no` on
    # R1 for every id — which is what an empty corpus produces, with the layout line saying why.
    corpus = reading.get("corpus") or backlog.build_corpus([])
    fold = reading.get("fold") or backlog.derive_statuses(corpus)
    if args["probe"]:
        return cmd_probe(root, conf, corpus, args["probe"])
    pick = args["pick"]
    one = bool(pick) and bool(ASK_ID_RE.match(pick))
    if pick and not one and pick not in reading.get("families", ()):
        print(f"build-index: --asks {pick} is neither an id nor a declared family; the families "
              f"are {' '.join(reading.get('families', ()))}", file=sys.stderr)
        return 2
    evidence = backlog.derive_evidence(corpus)
    picked = []
    for ask in sorted((a for p in corpus.files for a in p.asks), key=backlog.build_ask_sort_key):
        if one and ask.id != pick:
            continue
        if pick and not one and ask.id.split("-")[0] != pick:
            continue
        if args["build"] and ask.slug != args["build"]:
            continue
        row = build_ask_row(ask, fold, evidence.get(ask.id, {}))
        # AN ID ARGUMENT IGNORES BOTH FILTERS ON LIVENESS. The header of every view tells a reader
        # that an id it does not list is terminal and that this mode says what decided it, so a
        # terminal id must answer here or that sentence is false.
        if not one and not args["all"] and row["status"] in backlog.TERMINAL:
            continue
        if args["status"] and row["status"] != args["status"]:
            continue
        picked.append((ask, row))
    envelope: dict = {}
    if args["path"] is not None:
        # RANKED AND CAPPED ONLY HERE (§8 F1): the unfiltered modes keep the view's order. Two
        # stable sorts over the id order: newest filing first, then severity on top of that.
        merged = backlog.derive_clauses(corpus)
        picked = [(ask, row) for ask, row in picked
                  if check_ask_path(backlog.derive_ask_locators(ask, merged.get(ask.id, {}))[0],
                                    args["path"], conf["MEMORY_ROOT"])]
        picked.sort(key=lambda pair: pair[1]["filed"], reverse=True)
        ranks = backlog.SEVERITIES + (backlog.UNLABELLED,)
        picked.sort(key=lambda pair: ranks.index(pair[1]["sev"]) if pair[1]["sev"] in ranks
                    else len(ranks))
        limit = int(args["limit"]) if args["limit"] else ASK_PATH_LIMIT
        matched = len(picked)
        if limit:
            picked = picked[:limit]
        envelope = {"paths": args["path"], "matched": matched, "cut": matched - len(picked)}
    if args["json"]:
        print(json.dumps(dict(envelope, mode=reading.get("mode", ""),
                              examined=len(corpus.files),
                              asks=[row for _ask, row in picked]), indent=2, sort_keys=True))
        return 0
    # THE READY MODES. Asked for by `--tsv` or by any of the three options that only READY reads;
    # asked for by none of them, this mode is byte-identical to what the view unit shipped.
    if args["tsv"] or args["ready"] is not None or args["target"] or args["live_builds"] is not None:
        return cmd_ready(root, conf, args, reading, corpus, fold, tracked,
                         [ask.id for ask, _row in picked])
    if one:
        if not picked:
            print(f"build-index: {pick} is filed in no tracked BACKLOG.md", file=sys.stderr)
            return 0
        print(render_ask_detail(*picked[0], backlog.derive_clauses(corpus).get(pick, {})))
        return 0
    print(render_asks_table(picked, reading.get("excerpt", backlog.EXCERPT_DEFAULT)))
    if envelope:
        print(f"{envelope['cut']} of {envelope['matched']} matched cut by the limit; "
              f"rerun with --limit 0 to see every one")
    return 0


def cmd_ready(root: str, conf: dict, args: dict, reading: dict, corpus, fold, tracked: list,
              filtered: list) -> int:
    """The READY grades, in one of the two projections. Writes nothing, and exits 0 on any grade.

    `--ready` SETS THE EXAMINED POPULATION to the ids its list names, and the mandate M to the same
    set (S6). Without it the population is whatever the view unit's filters picked and each ask is
    graded with M = {A}, which is the conservative reading: an ask held on something nobody
    mandated is not ready, and a single-ask query has mandated exactly one thing.
    """
    try:
        if args["ready"] is not None:
            population = read_idlist(args["ready"], _id_alternation(conf))
            mandate = frozenset(population)
        else:
            population, mandate = list(filtered), None
        grader = backlog.build_grader(corpus, fold, reading["conf"],
                                      build_path_probe(tracked),
                                      mandate=mandate or (), target=args["target"],
                                      live_builds=args["live_builds"])
    except Problem as exc:
        print(f"build-index: {exc}", file=sys.stderr)
        return 2
    except backlog.Problem as exc:
        print(f"build-index: {exc}", file=sys.stderr)
        return 2
    deciders = backlog.derive_deciders(corpus, fold, grader.evidence)
    rows = [build_grade_row(grader if mandate is not None
                            else grader._replace(mandate=frozenset([ask_id])),
                            deciders, ask_id)
            for ask_id in population]
    if args["tsv"]:
        for row in rows:
            print(render_grade_tsv(row))
        print(f"{ASK_TSV_EXAMINED}\t{len(rows)}")
        return 0
    print(render_ready_table(rows, conf["MEMORY_ROOT"]))
    print(render_ready_summary(rows, args["at"]))
    return 0


# ------------------------------------------------------------------------------- the scaffold
NEW_BUILD_USAGE = "usage: gen_build_index.py --new-build <slug> --asks <IDLIST>"
#: The front-matter key naming what a run may execute without asking anybody. `slug` says: the
#: authority is this build folder, which an OWNER committed. The scaffold writes that value and no
#: other, because owner ruling D12-a dropped the zero-commit start it was the alternative to.
AUTHORIZED_BY_SLUG = "slug"
#: The one-line key the mandate lives on. ONE PHYSICAL LINE, ranges collapsed, because a list whose
#: rows each led with an id would make the new build a second claimant for every ask it names.
ASKS_KEY = "asks"


def read_new_build_args(argv: list) -> dict:
    """`--new-build`'s own parse: one positional slug and one `--asks` list."""
    out = {"slug": "", "asks": []}
    rest = list(argv)
    if rest and not rest[0].startswith("--"):
        out["slug"] = rest.pop(0)
    while rest:
        token = rest.pop(0)
        if token == "--asks":
            while rest and not rest[0].startswith("--"):
                out["asks"].append(rest.pop(0))
        else:
            raise Problem(f"--new-build: unknown option {token}. {NEW_BUILD_USAGE}")
    if not out["slug"]:
        raise Problem(f"--new-build takes a slug. {NEW_BUILD_USAGE}")
    if not out["asks"]:
        raise Problem(f"--new-build takes the asks it is opened for; a build answering no ask is "
                      f"a folder. {NEW_BUILD_USAGE}")
    return out


def read_discipline_map(conf: dict) -> dict:
    """`family -> discipline`, from the declared `FAMILIES` pairs and from nothing else."""
    return {p.split(":", 1)[1]: p.split(":", 1)[0]
            for p in conf.get("FAMILIES", "").split() if ":" in p}


def read_git_lines(root: str, *argv: str) -> list:
    """A git command's lines, tolerating the exit 1 that MEANS "no match" for the search verbs.

    A no-match `git grep` exits non-zero and a caller chaining on it reads a PASSING zero-count
    probe as a failure — the class this repo keeps a rule about. Anything above 1 is still a real
    failure and raises, because "the command is broken" and "nothing matched" must not be one
    answer.
    """
    done = subprocess.run(("git",) + argv, cwd=root, capture_output=True, text=True,
                          encoding="utf-8", env=_build_git_env())
    if done.returncode > 1:
        raise Problem(f"git {' '.join(argv)} failed ({done.returncode}): "
                      f"{(done.stderr or '').strip()[:200]}")
    return [line for line in done.stdout.split("\n") if line]


def check_slug_claimed(root: str, conf: dict, slug: str) -> str:
    """Why this slug is already taken, or "" when three probes all find nothing.

    **WHAT THIS DOES NOT CHECK**, stated because a structural reader reads it as a semantic one. It
    is not a content grep of every blob in history: that costs a full-tree grep per commit, and a
    scaffold nobody can afford to run is a scaffold that gets bypassed. The three probes are the
    ones that are cheap AND decisive for a BUILD slug — has any commit ever touched that build
    folder, does any tracked file name the token today, and does any commit message name it. A slug
    that slipped past all three is one that was never a build, never landed and was never
    committed about, which is the residual §2's grep-then-re-roll rule already lives with.
    """
    m = conf["MEMORY_ROOT"]
    ever = read_git_lines(root, "rev-list", "--all", "--max-count=1", "--",
                          f"{m}/builds/{slug}")
    if ever:
        return (f"a commit ({ever[0][:12]}) has already touched {m}/builds/{slug}/, so that folder "
                f"has existed on some ref and its ids are already minted")
    named = read_git_lines(root, "grep", "-I", "-l", "--fixed-strings", "-e", slug, "--", ".")
    if named:
        return (f"{len(named)} tracked file(s) already name `{slug}`, the first being {named[0]}; "
                f"a slug is minted ONCE and re-using one makes two records contest each other")
    logged = read_git_lines(root, "log", "--all", "--max-count=1", "--format=%H",
                            "--fixed-strings", f"--grep={slug}")
    if logged:
        return (f"a commit message ({logged[0][:12]}) already names `{slug}`, so a session has "
                f"already minted it even if nothing it wrote survives in the tree")
    return ""


def derive_readme_cause(root: str, slug: str) -> str | None:
    """The `caused-by:` a new build's README carries (TOOL-dWellOiledMachine-27 S5): the `content-key:` its claim
    carries in this node's cache where it carries one, else the writing session's id, else None."""
    cause = next((ln[len("content-key: "):].strip() for ln in read_claim_lines(root, slug) or ()
                  if ln.startswith("content-key: ")), "") or os.environ.get("CLAUDE_CODE_SESSION_ID", "").strip()
    return cause if re.fullmatch(r"[A-Za-z0-9._-]+", cause) else None


def render_new_build_readme(slug: str, ids: list, opened: str, at: str, grammar: str, caused_by=None) -> str:
    """The scaffolded README: front matter, a title, five GENERATED slot bodies, and the pairs.

    NO AUTHORED PROSE ANYWHERE. Every line below is derived from the mandate, the conf and the
    tree it was read at, so the file an owner lands says nothing a later reader has to verify by
    hand — and the five canonical slots are filled rather than left empty, because three of them
    may not be empty and a scaffold that produced a README the bar refuses is not a scaffold.

    THE BODIES WRAP, through the generator's own id wrapper. A slot body naming one id per mandated
    ask crosses the hygiene engine's per-line build-README entry cap at about a dozen ids, and the
    remedy is never raising that cap: the population grows with every ask a mandate carries, so a
    raise buys one build and reds the next.

    THE PER-SLOT BYTE BUDGET IS A REAL BOUND ON A MANDATE'S SIZE, and it is stated rather than
    discovered. Only the first slot names every id, so only it grows with the mandate; a mandate
    large enough to pass that slot's declared ceiling REDS the budget leg by name, which is the
    outcome a scaffold should have — not a README nobody may land.

    NO DERIVED KEY (TOOL-dTotalRecall-4 S3): `node`, `roster` and `streams` are answered by
    `derive_front_matter`, the roster from the asks below while the build has no id of its own.
    """
    head = [
        "---",
        f"slug: {slug}",
        f"slug-grammar: {grammar}",
        f"opened: {opened}",
        "ids:",
        f"status: {SCAFFOLD_STATUS}",
        f"authorized-by: {AUTHORIZED_BY_SLUG}",
        f"{ASKS_KEY}: {_render_id_ranges(ids)}",
        *([f"caused-by: {caused_by}"] if caused_by else []),
        "---",
        "",
        f"# {slug} — the {len(ids)} filed ask(s) this build carries",
        "",
    ]
    body = [SLOT_CANON[0][0]]
    body += _render_wrapped_ids(
        f"Read at {at or 'the working tree'}, each ask below is filed and live in the build that "
        f"raised it, and no build's roster claims it. This build is the one that answers them:",
        ids)
    body += [
        "",
        SLOT_CANON[1][0],
        "- Every ask named above has ONE build answering it, so no second build claims one.",
        "- What done means for each is read off its own clauses and is never re-decided here.",
        "",
        SLOT_CANON[2][0],
        "- Each ask stays live in its home build with nothing carrying it to done.",
        "- The next run pointed at this mandate grades it and stops, because no build claims it.",
        "",
        SLOT_CANON[3][0],
        f"- Scaffolded from the `{ASKS_KEY}:` key above; the owner's commit of this folder IS the "
        f"authorization a run asserts.",
        "- This README carries no grant key, so it grants nothing that a spec does not.",
        "",
        SLOT_CANON[4][0],
        "",
        PLAN_OPEN,
        PLAN_CLOSE,
        "",
        MARK_OPEN,
        MARK_CLOSE,
    ]
    return "\n".join(head + body) + "\n"


def add_contract_row(root: str, conf: dict, rel: str) -> bool:
    """Append `rel` to the registry as a BOUND ledger row, at HEAD's sha, unless a row of either binding
    names it already: a README both bound and exempt is refused by `check_contract_registry`
    (TOOL-aProppedDoor-2 S5). The exempt rows are NOT touched. -> whether a row was added.

    Bound and not exempt, because an exemption is not coverage and a brand-new README has no
    history to be grandfathered for — it is written by this very function, to the canon's shape.
    """
    path = os.path.join(root, conf["MEMORY_ROOT"], CONTRACT_REGISTRY)
    text = read_text(path)
    if any(line.split("\t", 1)[0] == rel for line in text.split("\n")):
        return False
    sha, why = LL.read_head_sha(root)
    if not sha:
        raise Problem(f"{CONTRACT_REGISTRY}: {why}, so the bound row for {rel} has no sha to carry")
    write_text(path, text.rstrip("\n") + "\n" + "\t".join([rel, "bound", "1", sha, "seeded"]) + "\n")
    return True


def read_slug_grammar(root: str):
    """The slug grammar of `root` (TOOL-dTotalRecall-5), the sibling `id_grammar`'s, its refusal a Problem."""
    import id_grammar  # noqa: PLC0415 — deferred exactly as backlog.py's is
    try:
        return id_grammar.derive_slug_grammar(root)
    except id_grammar.ConfError as exc:
        raise Problem(str(exc)) from None


def check_slug_minted(root: str, slug: str):
    """The grammar in force, when `slug` is a slug it mints; else a Problem naming the grammar and its
    shape, and the reason the defaults apply where they do, before any write (TOOL-dTotalRecall-5 S3)."""
    grammar = read_slug_grammar(root)
    if not grammar.mint_re.match(slug):
        why = f"; {grammar.fallback}" if grammar.fallback else ""
        raise Problem(f"`{slug}` is not a build slug the grammar in force mints: {grammar.record}, the "
                      f"shape `{grammar.mint_re.pattern}`, the node's own lower-case tag followed by its "
                      f"capitalised words{why}")
    return grammar


# ------------------------------------------------------------------- the scaffold's remote claim
# TOOL-dTotalRecall-3 S7. `--new-build` claims its slug on the remote through this kit's claim CLI before
# it writes, so two clones that have not fetched each other cannot both scaffold one slug: the local
# `check_slug_claimed` stays the pre-check, and `refs/gov/claims/<slug>` is the guarantee. The claimant is
# the mandate's content key, so one mandate re-run in any session resumes its own claim, read from this
# node's cache ref with no fetch before the pre-check, whose `git log --all` probe would find the claim
# commit naming the slug. WHAT THIS DOES NOT CHECK: a claim cached by another key, which the CLI's fetch
# answers `taken`; and a remote-less clone, where the CLI prints `local` and the pre-check is the whole check.
#: The claim CLI, beside this file, and the cache namespace its fetch and its writes fill.
CLAIM_CLI = "gov-claim.sh"
CLAIM_CACHE_NS = "refs/gov/remote/claims"


def derive_mandate_key(ids: list) -> str:
    """The first twelve hex digits of the SHA-256 of the sorted ids joined by newlines: the claimant key one
    mandate carries in any session."""
    return hashlib.sha256("\n".join(sorted(ids)).encode("utf-8")).hexdigest()[:12]


def read_claim_lines(root: str, slug: str) -> list | None:
    """The message lines of this node's cache ref of `slug`'s claim, its first-parent history newest first
    and at most 64 commits, read with no fetch; None where the ref is absent (TOOL-dTotalRecall-2 S6). The
    scaffold's resume and the record door's claim rung both read it."""
    done = subprocess.run(["git", "log", "--first-parent", "-n", "64", "--format=%B",
                           f"{CLAIM_CACHE_NS}/{slug}", "--"], cwd=root, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", env=_build_git_env())
    return [x.rstrip("\r") for x in done.stdout.split("\n")] if done.returncode == 0 else None


def read_own_claim(root: str, slug: str, key: str) -> bool:
    """True where this node's cache ref of `slug`'s claim carries `claimant-key: <key>` in its first-parent
    history, read with no fetch; False where the ref is absent or another key's."""
    return f"claimant-key: {key}" in (read_claim_lines(root, slug) or ())


def run_claim_cli(root: str, *argv: str) -> tuple:
    """`(exit, last stdout line)` of the claim CLI run in `root` for `argv`, its `--offline` the policy value
    `leases.offline`, or none where that does not read, so the CLI's `refuse` applies. A Problem where no
    usable bash runs it. The scaffold's slug claim and the record door's counter mint both call it."""
    import corpus_ids  # noqa: PLC0415 — deferred: only a claim needs a bash
    try:
        sh = corpus_ids.resolve_bash()
    except corpus_ids.Problem as exc:
        raise Problem(f"no usable bash runs {CLAIM_CLI}: {exc}") from None
    cmd = [sh, os.path.join(os.path.dirname(os.path.abspath(__file__)), CLAIM_CLI).replace(os.sep, "/"), *argv]
    try:
        cmd += ["--offline", read_policy_value("leases.offline", root)]
    except (LookupError, ValueError) as exc:
        print(f"build-index: leases.offline did not read, so the claim takes the CLI's refuse: {exc}")
    done = subprocess.run(cmd, cwd=root, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          env=_build_git_env(), stdin=subprocess.DEVNULL)
    return done.returncode, (done.stdout.strip().splitlines() or [f"no line, exit {done.returncode}"])[-1]


def write_slug_claim(root: str, slug: str, key: str) -> str:
    """Claim `refs/gov/claims/<slug>` for `key` through the claim CLI. Returns the CLI's line on exit 0; a
    Problem naming the ref and the CLI's line on any other exit."""
    ref = f"refs/gov/claims/{slug}"
    try:
        rc, line = run_claim_cli(root, "slug", slug, "--claimant", key)
    except Problem as exc:
        raise Problem(f"--new-build {slug}: {ref} cannot be claimed, {exc}") from None
    if rc != 0:
        raise Problem(f"--new-build {slug}: {ref} was not claimed, exit {rc}: {line}; "
                      f"nothing was written")
    return line


def cmd_new_build(root: str, conf: dict, args: dict) -> int:
    """Owner ruling D12-a: an owner's id list becomes a build README the OWNER lands.

    THE READINESS TABLE PRINTS BEFORE ANYTHING IS WRITTEN, and a mandate whose every id grades
    `no` stops there. That ordering is the whole ergonomics of the command: a refusal that printed
    nothing would send the owner to a second command to find out why, and a write that happened
    first would leave a folder behind after a refusal.

    IT STAGES THE TWO FILES IT WROTE, and then renders. It has to: `collect()` reads `git
    ls-files`, so an UNTRACKED README is invisible to the render and the generated regions this
    command promises would never be filled. The staging is announced, the commit is still the
    owner's, and nothing else in the index is touched.
    """
    m = conf["MEMORY_ROOT"]
    slug = args["slug"]
    # FIRST, before the slug probe and before any write: the cmd_write this returns would refuse a
    # half-staged rotation only after the README and its contract row were written and staged, and
    # the staged README then blocks the re-run the refusal asks for (TOOL-dHomedResolver-5, M1).
    check_archives_tracked(root, conf)
    grammar = check_slug_minted(root, slug)
    alt = _id_alternation(conf)
    ids = read_idlist(args["asks"], alt)
    # Slug, family, sequence, parsed under the alternation `read_idlist` validated each id against
    # (TOOL-dTotalRecall-38 S3), so no ValueError arises.
    parse_id_parts = backlog.load_id_grammar().parse_id_parts
    ids.sort(key=lambda i: tuple(parse_id_parts(i, None, alt=alt)[k] for k in (1, 0, 2)))
    key = derive_mandate_key(ids)
    claimed = "" if read_own_claim(root, slug, key) else check_slug_claimed(root, conf, slug)
    if claimed:
        raise Problem(f"--new-build {slug}: {claimed}")
    reading: dict = {}
    collect(root, conf, backlog_out=reading)
    corpus = reading.get("corpus") or backlog.build_corpus([])
    fold = reading.get("fold") or backlog.derive_statuses(corpus)
    tracked = [p for p in run("git", "ls-files", cwd=root).split("\n") if p]
    grader = backlog.build_grader(corpus, fold, reading["conf"], build_path_probe(tracked),
                                  mandate=ids, target=slug, live_builds=None)
    deciders = backlog.derive_deciders(corpus, fold, grader.evidence)
    rows = [build_grade_row(grader, deciders, i) for i in ids]
    print(render_ready_table(rows, m))
    print(render_ready_summary(rows, ""))
    filed = {a.id for p in corpus.files for a in p.asks}
    unfiled = [i for i in ids if i not in filed]
    if unfiled:
        raise Problem(f"--new-build {slug}: {' '.join(unfiled)} is filed by no tracked "
                      f"{m}/builds/*/BACKLOG.md, so this build would open against an ask nobody "
                      f"raised; nothing was written")
    if all(row["ready"] == "no" for row in rows):
        raise Problem(f"--new-build {slug}: every id in the mandate grades `no` — the table above "
                      f"names each one's failing rules — so there is nothing a run could execute "
                      f"unasked; nothing was written")
    print(f"build-index: {write_slug_claim(root, slug, key)}")
    rel = f"{m}/builds/{slug}/README.md"
    opened = datetime.date.today().isoformat()
    write_text(os.path.join(root, rel), render_new_build_readme(slug, ids, opened, "", grammar.record,
                                                                derive_readme_cause(root, slug)))
    registry = os.path.join(m, CONTRACT_REGISTRY).replace(os.sep, "/")
    add_contract_row(root, conf, rel)
    run("git", "add", "--", rel, registry, cwd=root)
    print(f"build-index: wrote {rel} and its BOUND row in {registry}, and staged both so the "
          f"render below can see them")
    return cmd_write(root, conf)


# ------------------------------------------------------------------- the placed build's scaffold
# TOOL-dPlacedRequest-21 S4. A placed `patch` or `repeat` request is claimed before any plan record
# kind exists, so its derived plan record is this README scaffold: the required keys and
# `status: OPEN`, then on a patch `parents: <origin>`, the key `collect` parses as the originating
# build, and on a repeat `authorized-by: recipe`, `playbook:` and `pieces:`, the keys the unattended
# driver's `check_authorization` reads in recipe mode. Its slots cite the request by its content key
# and the origin or the playbook by path, and quote no request text, which never leaves its node.
# It runs no slug probe of its own: `--entry-claim` runs `check_slug_claimed` before a fresh claim,
# and a resumed claim is its claimant's. It stages the README and its contract row as `--new-build`
# does and renders nothing, the claim verb committing the two alone before the build's first
# transition record. WHAT THIS DOES NOT CHECK: that the origin is terminal or the playbook a
# playbook, which the placement check read before the claim; the roster of a repeat, which is the
# conf's first declared family, no playbook declaring one.
PLACED_BUILD_USAGE = ("usage: gen_build_index.py --placed-build <slug> --request <content key> "
                      "(--origin <slug> | --playbook <path> --pieces <n>)")
#: A request's content key, as the loop kit's `request.py` derives it.
PLACED_REQUEST_KEY = re.compile(r"[0-9a-f]{12}")
#: The front-matter value a repeat's README carries on `authorized-by:`, the driver's recipe mode.
AUTHORIZED_BY_RECIPE = "recipe"


def read_placed_build_args(argv: list) -> dict:
    """`--placed-build`'s own parse: one positional slug, `--request`, and `--origin` or `--playbook` with
    `--pieces`, each value held to its shape here, the write boundary."""
    out = {"slug": "", "request": "", "origin": "", "playbook": "", "pieces": ""}
    rest = list(argv)
    if rest and not rest[0].startswith("--"):
        out["slug"] = rest.pop(0)
    while rest:
        token = rest.pop(0)
        name = token[2:]
        if name not in ("request", "origin", "playbook", "pieces") or not rest or out[name]:
            raise Problem(f"--placed-build: {token} is unknown, repeated or has no value. {PLACED_BUILD_USAGE}")
        out[name] = rest.pop(0)
    if not out["slug"] or not PLACED_REQUEST_KEY.fullmatch(out["request"]):
        raise Problem(f"--placed-build takes a slug and a content key of 12 hex digits. {PLACED_BUILD_USAGE}")
    if bool(out["origin"]) == bool(out["playbook"]):
        raise Problem(f"--placed-build takes --origin for a patch or --playbook for a repeat, one of the two. "
                      f"{PLACED_BUILD_USAGE}")
    if out["origin"] and out["pieces"]:
        raise Problem(f"--placed-build: --pieces names a repeat's count, and a patch takes none. {PLACED_BUILD_USAGE}")
    if out["playbook"] and not (out["pieces"].isdigit() and int(out["pieces"]) > 0):
        raise Problem(f"--placed-build: a repeat takes --pieces <n>, a positive whole number, not "
                      f"'{out['pieces'] or 'nothing'}'. {PLACED_BUILD_USAGE}")
    return out


def render_placed_build_readme(slug: str, args: dict, opened: str, grammar: str) -> str:
    """The placed build's README: the front matter of a patch or a repeat, five filled slots and the
    pairs `--write` renders into. `args` is `read_placed_build_args`'s; no request text is read. It
    types no derived key (TOOL-dTotalRecall-4 S3): a patch's roster derives from its `parents:`, a
    repeat's from the conf's first `FAMILIES` pair."""
    key = args["request"]
    head = ["---", f"slug: {slug}", f"slug-grammar: {grammar}", f"opened: {opened}", "ids:", f"status: {SCAFFOLD_STATUS}",
            f"caused-by: {key}"]   # TOOL-dWellOiledMachine-27 S5: the claim's content key, its request
    if args["origin"]:
        head.append(f"parents: {args['origin']}")
        what = f"a patch of `{args['origin']}`"
        source = f"- Placed as a patch of the build `{args['origin']}`, whose folder is its origin."
    else:
        head += [f"authorized-by: {AUTHORIZED_BY_RECIPE}", f"playbook: {args['playbook']}",
                 f"pieces: {args['pieces']}"]
        what = f"a repeat of the playbook `{args['playbook']}`"
        source = f"- Placed as a repeat of `{args['playbook']}`, {args['pieces']} piece(s) as its claimant stated."
    return "\n".join(head + [
        "---", "", f"# {slug} — {what}", "",
        SLOT_CANON[0][0],
        f"The request keyed `{key}` was placed as {what} and claimed as this build; its words stay on the "
        f"node that recorded them, and this README cites them by that key alone.",
        "",
        SLOT_CANON[1][0],
        "- The placed request is answered by the one build its claim names.",
        "",
        SLOT_CANON[2][0],
        "- The placed request stays claimed with no build carrying it to done.",
        "",
        SLOT_CANON[3][0],
        source,
        f"- Claimed through `entry.claim` on `refs/gov/claims/{slug}`, the request's content key `{key}`.",
        "",
        SLOT_CANON[4][0],
        "",
        PLAN_OPEN,
        PLAN_CLOSE,
        "",
        MARK_OPEN,
        MARK_CLOSE,
    ]) + "\n"


def cmd_bind_readme(root: str, conf: dict, slug: str) -> int:
    """`--bind-readme <slug>`: the registry row of a build README a person or an agent wrote, added through
    `add_contract_row` and staged (TOOL-aProppedDoor-2 S5). The unattended driver's `--open-build` calls it
    before its render, which refuses a README no row names. It writes no README and renders nothing."""
    m = conf["MEMORY_ROOT"]
    if not read_slug_grammar(root).BUILD_SLUG_RE.match(slug):
        raise Problem(f"--bind-readme: `{slug}` is not a build slug, so it names no README to bind")
    rel = f"{m}/builds/{slug}/README.md"
    if not os.path.isfile(os.path.join(root, rel)):
        raise Problem(f"--bind-readme {slug}: {rel} is not in this tree, so there is nothing to bind")
    registry = f"{m}/{CONTRACT_REGISTRY}"
    # Read whole first, so an absent registry, or one in the old grammar, is that reader's named refusal.
    read_contract_rows(root, conf)
    if not add_contract_row(root, conf, rel):
        print(f"build-index: {registry} already names {rel}, so no row was added")
        return 0
    run("git", "add", "--", registry, cwd=root)
    print(f"build-index: added the row of {rel} to {registry} and staged it")
    return 0


def cmd_placed_build(root: str, conf: dict, args: dict) -> int:
    """`--placed-build`: write a placed patch's or repeat's README and its BOUND contract row, and stage
    both, as `cmd_new_build` stages them; the render and the commit are the caller's."""
    m = conf["MEMORY_ROOT"]
    slug = args["slug"]
    check_archives_tracked(root, conf)
    grammar = check_slug_minted(root, slug)
    rel = f"{m}/builds/{slug}/README.md"
    if os.path.exists(os.path.join(root, rel)):
        raise Problem(f"--placed-build {slug}: {rel} already exists, so nothing was written")
    disciplines = read_discipline_map(conf)
    if args["origin"]:
        origin = args["origin"]
        if not grammar.BUILD_SLUG_RE.match(origin):
            raise Problem(f"--placed-build: --origin `{origin}` is not a build slug: it matches no "
                          f"grammar a build was minted under, `{grammar.BUILD_SLUG_RE.pattern}`")
        source = os.path.join(root, m, "builds", origin, "README.md")
        if not os.path.isfile(source):
            raise Problem(f"--placed-build: the origin {m}/builds/{origin}/README.md is not in this tree")
    else:
        playbook = args["playbook"].replace("\\", "/")
        if playbook.startswith("/") or ".." in playbook.split("/") or not os.path.isfile(os.path.join(root, playbook)):
            raise Problem(f"--placed-build: --playbook {playbook} is no file under this tree")
        args = dict(args, playbook=playbook)
        if not disciplines:
            raise Problem("--placed-build: the conf declares no FAMILIES pair, so a repeat has no roster")
    opened = datetime.date.today().isoformat()
    write_text(os.path.join(root, rel), render_placed_build_readme(slug, args, opened, grammar.record))
    registry = os.path.join(m, CONTRACT_REGISTRY).replace(os.sep, "/")
    add_contract_row(root, conf, rel)
    run("git", "add", "--", rel, registry, cwd=root)
    print(f"build-index: wrote {rel} and its BOUND row in {registry}, and staged both")
    return 0


# ------------------------------------------------------------- the backlog-modes docs drift arm
# TOOL-dDerivedDocket-36 S2. The kit README's backlog-modes section is where an author writing a row
# by hand learns the grammar, and the adopter runbook points there rather than restating it. A
# document beside the code it describes rots on the next change, so `--selftest` compares the two:
# every verdict code and disposition kind the ask module's SOURCE declares must have a line in that
# section defining it. The comparison reads nothing outside this kit, which is where both files are.
#
# WHAT IT DOES NOT CHECK. It asks whether each code and kind is DEFINED, never whether the definition
# is true: a line that says the wrong thing about V7 passes, exactly as a stale sentence does.
#: The section's heading, whole. The runbook names the section, so renaming it strands that pointer.
MODES_HEADING = "## Backlog modes — authored shards and per-build asks"
#: A DEFINING line, not a mention. V15's own line names V9, and a kind appears in every rule that
#: uses it, so a word search stays green after a definition is deleted as long as any other sentence
#: still names the token. The closing backtick is also what keeps `V1` from matching `V10`.
MODES_DEFINES = "- `{}`"
_MODES_HEAD_RE = re.compile(r"^- `[^`]+`")
#: The module constants that declare a disposition kind: every upper-case `*_VERB` or `*_VERBS`
#: assignment EXCEPT `NON_VERBS`, whose members are the derived tokens a row may NOT lead with.
_KIND_CONSTANT_RE = re.compile(r"^(?!NON_)[A-Z][A-Z_]*_VERBS?$")


def extract_ask_vocabulary(source: str) -> tuple:
    """-> (verdict codes, disposition kinds) the ask module's source declares, each sorted.

    FROM THE SOURCE AND NEVER FROM THE README, which is the whole arm: an extractor reading the
    document it grades can only ever agree with it. Parsed with `ast`, not imported, so a fixture can
    hand in a module text this must find empty. The codes are `VERDICT_CODES` united with every
    literal a `Verdict(<n>, …)` call or a `code=<n>` keyword spells, so a code raised without being
    declared is still owed a line.
    """
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return (), ()
    codes: set = set()
    kinds: set = set()
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        for target in node.targets:
            if not isinstance(target, ast.Name):
                continue
            try:
                value = ast.literal_eval(node.value)
            except (ValueError, TypeError, SyntaxError):
                continue
            if target.id == "VERDICT_CODES" and isinstance(value, tuple):
                codes.update(v for v in value if type(v) is int)
            elif _KIND_CONSTANT_RE.match(target.id):
                values = (value,) if isinstance(value, str) else value
                if isinstance(values, tuple):
                    kinds.update(v for v in values if isinstance(v, str))
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        first = node.args[0] if node.args else None
        if (isinstance(node.func, ast.Name) and node.func.id == "Verdict"
                and isinstance(first, ast.Constant) and type(first.value) is int):
            codes.add(first.value)
        for kw in node.keywords:
            if (kw.arg == "code" and isinstance(kw.value, ast.Constant)
                    and type(kw.value.value) is int and kw.value.value):
                codes.add(kw.value.value)
    return tuple(sorted(codes)), tuple(sorted(kinds))


def extract_modes_section(readme: str) -> str:
    """The lines after the backlog-modes heading, up to the next `## `; "" when there is no heading.

    An absent heading is returned as "" and REPORTED by the caller, never read as a section that
    happens to define nothing.
    """
    lines = readme.replace("\r\n", "\n").split("\n")
    starts = [n for n, line in enumerate(lines) if line.rstrip() == MODES_HEADING]
    if not starts:
        return ""
    out = []
    for line in lines[starts[0] + 1:]:
        if line.startswith("## "):
            break
        out.append(line)
    return "\n".join(out)


def scan_modes_doc_drift(source: str, readme: str, extra_codes=()) -> tuple:
    """-> (findings, verdicts compared, kinds compared). Every finding NAMES its code or kind.

    `extra_codes` are the codes a CALLER adds to the module's one sequence: this generator's own
    population verdicts, which continue it past the module's last code. They join AFTER the dead-probe
    test, so they cannot stand in for a module extraction that found nothing — zero codes or zero
    kinds from the module is a DEAD PROBE, because an extractor that finds nothing agrees with every
    document.
    """
    codes, kinds = extract_ask_vocabulary(source)
    if not codes or not kinds:
        return ([f"DEAD PROBE — the ask module's source yielded {len(codes)} verdict code(s) and "
                 f"{len(kinds)} disposition kind(s), and a comparison over an empty side agrees "
                 f"with any README"], len(codes), len(kinds))
    codes = tuple(sorted(set(codes) | set(extra_codes)))
    section = extract_modes_section(readme)
    if not section.strip():
        return ([f"the kit README carries no `{MODES_HEADING}` section, so none of the "
                 f"{len(codes)} verdict(s) and {len(kinds)} kind(s) is defined anywhere an author "
                 f"reads"], len(codes), len(kinds))
    heads = {m.group(0) for m in (_MODES_HEAD_RE.match(line) for line in section.split("\n")) if m}
    findings = []
    for code in codes:
        if MODES_DEFINES.format(f"V{code}") not in heads:
            findings.append(f"V{code} is a verdict code the module raises, and no line of the "
                            f"backlog-modes section defines it")
    for kind in kinds:
        if MODES_DEFINES.format(kind) not in heads:
            findings.append(f"{kind} is a disposition kind the row grammar admits, and no line of "
                            f"the backlog-modes section defines it")
    return findings, len(codes), len(kinds)


# --------------------------------------------------------------- the backlog fixture helpers
#: The fixture corpus declares FOUR families and fills TWO, so "a family with no live ask renders a
#: file" is observable at all. A declaration nothing exercises is a rule with no population.
BL_FAMILIES = ("EXMP", "OTHR", "THRD", "FRTH")

#: The ONE `<discipline>:<FAMILY>` pair a scratch fixture of this kit may declare for the EXAMPLE
#: ids this corpus writes (TOOL-dDerivedDocket-51 S1). One carrier and not two, because the pair is
#: written into a scratch conf in two fields — `DISCIPLINES` takes the half before the colon,
#: `FAMILIES` takes the row whole — and two spellings of one value is how those two fields stop
#: agreeing: a fixture would declare a family under a discipline it never added, and the generator's
#: streams refusal would hide the roster one it was built to reach.
#:
#: DELIBERATELY ABSENT from this repository's own `.memory-tree.conf`. The example family is outside
#: the declared allowlist ON PURPOSE, which is what lets a tracked spec write `EXMP-aFoo-3` in prose
#: and anchor, define and cite nothing; declaring it here would make every example id in every
#: tracked record a real one and the id-corpus checks would start counting them. The declaration is
#: local to a scratch tree by construction, because the sibling kit's `grammar_for(root)` re-reads
#: the conf AT THE ROOT it is handed.
EXAMPLE_ROW = "example:EXMP"


def _render_backlog_conf(mode: str, cutoff: str, excerpt: str) -> str:
    rows = ["MEMORY_ROOT=memory", 'DISCIPLINES="tool"',
            'FAMILIES="tool:EXMP other:OTHR third:THRD fourth:FRTH"',
            f'BACKLOG_MODE="{mode}"', f'ASK_CUTOFF="{cutoff}"']
    if excerpt != "":
        rows.append(f'BACKLOG_EXCERPT_CHARS="{excerpt}"')
    return "\n".join(rows) + "\n"


def _render_backlog_readme(slug: str) -> str:
    return ("---\nslug: " + slug + "\nnode: a\nopened: 2026-09-01\nstreams: tool\n"
            "roster: EXMP\nids: EXMP-" + slug + "-1\n---\n\n# " + slug + "\n\n"
            + MARK_OPEN + "\n" + MARK_CLOSE + "\n")


def _render_backlog_spec(spec_id: str, status: str = "SPECCED", tail: str = "") -> str:
    return (f"# {spec_id} — a unit\n\n**Status:** {status} · rev-1 · 2026-09-01 · node a · "
            f"Tier-2 · base 0123abcd{tail}\n")


def _render_backlog_file(slug: str, asks=(), rows=()) -> str:
    """A build's BACKLOG.md, always through `backlog.py`'s own renderers, so no fixture below
    spells a row by hand and drifts from the grammar the parser reads."""
    body = ([f"# {slug} — asks", "", backlog.H_ASKS] + list(asks)
            + ["", backlog.H_DISPOSITIONS] + list(rows))
    return "\n".join(body) + "\n"


def _build_backlog_fixture(tmp: str, files: dict, *, mode: str = "builds", cutoff: str = "2099-01-01",
                     excerpt: str = "") -> dict:
    """A fixture repo whose memory tree is REPLACED, not added to, on every call.

    Replaced, so no arm can inherit a file — or a rendered view — from the arm before it; and ONE
    `git init` serves every arm below, because `git ls-files` reads the INDEX and a single
    `git add -A` restages a whole tree. Thirty arms at four processes each was the alternative, on
    a node whose own memory note prices process creation as the dominant cost of a suite.
    """
    if not os.path.isdir(os.path.join(tmp, ".git")):
        run("git", "init", "-q", "--template=", ".", cwd=tmp)
    remove_tree(os.path.join(tmp, "memory"))
    write_text(os.path.join(tmp, ".memory-tree.conf"), _render_backlog_conf(mode, cutoff, excerpt))
    write_text(os.path.join(tmp, "memory", STALE_HEADER_WAIVER), "# empty\n")
    for rel, text in files.items():
        write_text(os.path.join(tmp, rel), text)
    run("git", "add", "-A", cwd=tmp)
    return load_conf(tmp)


def _read_mode(fn, *args) -> tuple:
    """(rc, stdout) for a mode function, with `main()`'s own Problem handling reproduced.

    Reproduced rather than called, because `main()` resolves the root with `git rev-parse` in the
    PROCESS's cwd and every fixture here lives somewhere else.
    """
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        try:
            rc = fn(*args)
        except Problem as exc:
            return 1, buf.getvalue() + f"build-index: {exc}"
    return rc, buf.getvalue()


def _read_asks_run(root: str, conf: dict, argv: list) -> tuple:
    """(rc, stdout, stderr) for `--asks`. The two streams are captured SEPARATELY, which is the
    whole property under test: stdout is the value and every notice is on the other one."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            rc = cmd_asks(root, conf, read_asks_args(argv))
        except Problem as exc:
            print(f"build-index: {exc}", file=sys.stderr)
            rc = 2
    return rc, out.getvalue(), err.getvalue()


def _render_fixture_conf(example_family: bool = False) -> str:
    """The scratch `.memory-tree.conf` every fixture below is graded against.

    OFF is byte-identical to what this helper wrote before the keyword existed, and that is the
    whole blast-radius answer: the widening is a property of the arms that ASK for it, and every
    arm that does not is the control saying nothing else moved. Both halves of `EXAMPLE_ROW` move
    together or neither does — see that constant for why one carrier.
    """
    disc = EXAMPLE_ROW.partition(":")[0]
    return ('MEMORY_ROOT=memory\nDISCIPLINES="arch%s"\nFAMILIES="arch:ARCH%s"\n'
            % ((" " + disc, " " + EXAMPLE_ROW) if example_family else ("", "")))


def _fixture(tmp: str, *, marker=True, readme=True, status_key=None, spec_status="INPROGRESS",
             example_family=False):
    run("git", "init", "-q", "--template=", ".", cwd=tmp)
    write_text(os.path.join(tmp, ".memory-tree.conf"), _render_fixture_conf(example_family))
    # The stale-header waiver registry, EMPTY, because `collect()` refuses without it
    # (TOOL-dRetiredFork-3, AC4) and every fixture below goes through `collect()`. Written here
    # rather than in fifteen fixtures: this helper is the one place they all pass through, and a
    # per-fixture copy is fifteen chances for one of them to drift out of the population.
    write_text(os.path.join(tmp, "memory", STALE_HEADER_WAIVER),
               "# empty: the mechanism is inert until a header corrupts\n")
    d = os.path.join(tmp, "memory", "builds", "tOne", "spec")
    os.makedirs(d, exist_ok=True)
    if spec_status:
        write_text(os.path.join(d, "2026-08-01-spec-tOne-1.md"),
                   "# ARCH-tOne-1 — a unit\n\n**Status:** " + spec_status +
                   " · rev-1 · 2026-08-01 · node a · Tier-2 · base 0123abcd\n")
    else:
        write_text(os.path.join(d, "legacy-note.md"), "# no header here\n")
    if readme:
        fm = ["---", "slug: tOne", "node: a", "opened: 2026-08-01", "streams: arch",
              "roster: ARCH", "ids: ARCH-tOne-1"]
        if status_key:
            fm.append(f"status: {status_key}")
        fm.append("---")
        body = ["", "# tOne", ""]
        if marker:
            body += [MARK_OPEN, MARK_CLOSE]
        else:
            body += [MARK_OPEN]
        write_text(os.path.join(tmp, "memory", "builds", "tOne", "README.md"), "\n".join(fm + body) + "\n")
    run("git", "add", "-A", cwd=tmp)
    run("git", "commit", "-q", "-m", "f", "--no-verify", cwd=tmp)
    return load_conf(tmp)


def test_leg_rows(arm) -> None:
    """TOOL-dTotalRecall-23's arm (section 7, AC1 to AC6) over `tree_lib.write_leg_fixture`, its index built
    by the playbook kit's `load_view`: the bindings and `--check` read alike from rows and from text, a
    changed path is parsed and an unchanged one served, a row of another reader version is never served, a
    failing reader fails no tag build, rows leave with their blobs, and an absent index is announced.
    Staged red by `read_rows_at` serving a dirty path from its HEAD row, which AC2 and AC3 see.

    TOOL-dLightToll-2's arms stand on the same tree: a roster read from rows equals the scan of each file,
    over an uncommitted edit, a row of another version, two payloads that are no JSON object and families
    other than the conf's. Staged red by leaving the version out of `read_leg_payloads`' query, by dropping
    `read_rows_at`'s payload guard, and by `rosters` reading rows without comparing the two patterns."""
    import shutil
    import sqlite3
    import tree_lib as tl

    seen: dict = {}
    gbi = os.path.abspath(__file__)
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}

    def run_leg_child(t, *argv):
        p = subprocess.run([sys.executable, gbi, *argv], cwd=t, env=env, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
        legs = [ln for ln in p.stderr.splitlines() if ln.startswith("leg rows:")]
        return p.returncode, p.stdout, [ln for ln in p.stderr.splitlines() if not ln.startswith("leg rows:")], legs

    def read_tracked(t):
        return [p for p in run("git", "ls-files", cwd=t).split("\n") if p]

    def write_leg_commit(t, rel, body):
        with open(os.path.join(t, rel), "wb") as fh:
            fh.write(body)
        run("git", "add", "--", rel, cwd=t)
        run("git", "-c", "user.name=t", "-c", "user.email=t@t.test", "commit", "-q", "--no-verify", "-m", rel, cwd=t)

    with tempfile.TemporaryDirectory() as base:
        t = os.path.join(base, "legs")
        try:
            tl.write_leg_fixture(t)
            fx, conf = tl.LEG_FIXTURE, load_conf(t)
            db = tl.build_fixture_index(t)
            aside = str(db) + ".aside"
            with_ix = run_leg_child(t, "--check")
            os.replace(db, aside)
            without = run_leg_child(t, "--check")
            os.replace(aside, db)
            seen["ac6"] = (f"rc={with_ix[0]} same={with_ix[:3] == without[:3]} with={with_ix[3]} "
                           f"without={without[3]}")
            c1, c2 = {}, {}
            b1 = read_bindings(t, read_tracked(t), conf, counts=c1)
            os.replace(db, aside)
            b2 = read_bindings(t, read_tracked(t), conf, counts=c2)
            os.replace(aside, db)
            seen["ac1"] = (f"equal={b1 == b2} index={c1['index']} parsed={c1['parsed']} "
                           f"fenced={b1[fx['fenced']]['ids']} crlf={b1[fx['crlf']]['state']}")
            late = "memory/builds/tOne/build/2026-08-03-build-ARCH-tOne-1-late.md"
            write_leg_commit(t, late, b"# late\n\n**Serves:** research ARCH-tOne-1\n")  # census: kept cause-writer fixture: a record head its fixture plants
            _rows, got = tl.read_rows_at(t, list(fx.values()) + [late], "unfenced-head")
            seen["ac2"] = f"index={got['index']} parsed={got['parsed']} absent={got['absent']}"
            with open(os.path.join(t, fx["edited"]), "rb") as fh:
                edited = fh.read()
            with open(os.path.join(t, fx["edited"]), "wb") as fh:
                fh.write(b"# edited\n\n**Serves:** research ARCH-tOne-1\n" + edited.split(b"\n", 2)[2])  # census: kept cause-writer fixture: a record head its fixture plants
            b3 = read_bindings(t, read_tracked(t), conf)[fx["edited"]]
            seen["ac3"] = f"{b3['state']} {b3['ids']}"
            blob = run("git", "rev-parse", "HEAD:" + fx["fenced"], cwd=t).strip()
            con = sqlite3.connect(str(db))
            with con:
                con.execute("DELETE FROM leg_row WHERE blob = ? AND reader = 'unfenced-head'", (blob,))
                con.execute("INSERT INTO leg_row VALUES (?,?,?,?)",
                            (blob, "unfenced-head", "0" * 12, '{"head": ["**Serves:** research ARCH-tOne-7"]}'))  # census: kept cause-writer fixture: a record head its fixture plants
            con.close()
            rows, got = tl.read_rows_at(t, [fx["fenced"]], "unfenced-head")
            old = run("git", "rev-parse", "HEAD:" + fx["crlf"], cwd=t).strip()
            write_leg_commit(t, fx["crlf"], b"# crlf\r\n\r\n**Serves:** research ARCH-tOne-1\r\n\r\nbody two\r\n")  # census: kept cause-writer fixture: a record head its fixture plants
            new = run("git", "rev-parse", "HEAD:" + fx["crlf"], cwd=t).strip()
            held = dict(tl.LEG_READERS)
            tl.LEG_READERS["spec-head"] = ("no_such_leg_module:nothing", None)
            try:
                tl.build_fixture_index(t)
            finally:
                tl.LEG_READERS.clear()
                tl.LEG_READERS.update(held)
            con = sqlite3.connect(str(db))
            by = dict(con.execute("SELECT reader, count(*) FROM leg_row WHERE blob = ? GROUP BY reader", (new,)))
            gone = con.execute("SELECT count(*) FROM leg_row WHERE blob = ?", (old,)).fetchone()[0]
            vers = {v for (v,) in con.execute("SELECT DISTINCT version FROM leg_row WHERE reader = 'unfenced-head' "
                                              "AND blob = ?", (new,))}
            con.close()
            seen["ac4"] = (f"other version parsed={got['parsed']} served={'ARCH-tOne-7' in str(rows)} "
                           f"new blob readers={sorted(by)} versions={vers == {tl.derive_leg_version('unfenced-head', t)}} "
                           f"old blob rows={gone}")
            os.replace(db, aside)
            _rows, got = tl.read_rows_at(t, list(fx.values()), "unfenced-head")
            printed = run_leg_child(t, "--print-bindings")
            os.replace(aside, db)
            seen["ac5"] = f"index={got['index']} parsed={got['parsed']} absent={got['absent']} {printed[3]}"

            # TOOL-dLightToll-2: `scan_direct` reads every file itself, the answer each roster read must equal.
            def scan_direct(families):
                id_re, want = build_roster_id_re(families), {}
                for p in read_tracked(t):
                    text = None if p == "memory/LIVE.md" or p.startswith("memory/ledger/") else \
                        read_text_or_none(os.path.join(t, p))[0]
                    for i, s in extract_roster_ids(text or "", id_re):
                        if p != f"memory/builds/{s}/README.md":
                            want.setdefault(s, set()).add(i)
                return {s: sorted(v, key=_roster_sort_key) for s, v in want.items()}

            def read_fixture_rosters(families):
                LEG_COUNTS.pop("roster-ids", None)
                got = rosters(t, [p for p in read_tracked(t) if p.startswith("memory/")], "memory", families)
                counts = LEG_COUNTS.pop("roster-ids", None)
                return got, counts and f"{counts['index']}/{counts['parsed']}"

            def write_roster_row(version, payload):
                con = sqlite3.connect(str(db))
                with con:
                    con.execute("DELETE FROM leg_row WHERE blob = ? AND reader = 'roster-ids'", (blob,))
                    if version:
                        con.execute("INSERT INTO leg_row VALUES (?,?,?,?)", (blob, "roster-ids", version, payload))
                con.close()

            arch = {"ARCH"}
            (clean, n_clean), want_clean = read_fixture_rosters(arch), scan_direct(arch)
            with open(os.path.join(t, fx["cites"]), "rb") as fh:
                cites = fh.read()
            with open(os.path.join(t, fx["cites"]), "ab") as fh:
                fh.write(b"\nand ARCH-tOne-30\n")
            dirty, n_dirty = read_fixture_rosters(arch)
            seen["r2"] = (f"clean={bool(clean) and clean == want_clean and 'ARCH-tOne-30' not in clean['tOne']} "
                          f"{n_clean} dirty={dirty == scan_direct(arch)} {'ARCH-tOne-30' in dirty['tOne']} {n_dirty}")
            with open(os.path.join(t, fx["cites"]), "wb") as fh:
                fh.write(cites)
            at, planted = tl.derive_leg_version("roster-ids", t), '{"ids": {"tOne": ["ARCH-tOne-77"]}}'
            # An older kit leaves the stale row; no writer makes the next two, which stand for a damaged file.
            said = []
            for label, version, payload in (("stale", "0" * 12, planted), ("torn", at, '{"ids": {'),
                                            ("number", at, "3"), ("control", at, planted)):
                write_roster_row(version, payload)
                try:
                    got, n = read_fixture_rosters(arch)
                    said.append(f"{label} same={got == clean} {n}")
                except Exception as exc:  # noqa: BLE001 — the torn payload's own red, named
                    said.append(f"{label} {type(exc).__name__}")
            seen["r3"] = " ".join(said)
            write_roster_row("", "")
            write_leg_commit(t, fx["cites"], cites + b"\nand OTHR-tOne-5\n")
            tl.build_fixture_index(t)
            both = {"ARCH", "OTHR"}
            keyed, other = read_fixture_rosters(arch), read_fixture_rosters({"OTHR"})
            conf_at = os.path.join(t, ".memory-tree.conf")
            write_text(conf_at, read_text(conf_at).replace("arch:ARCH", "arch:ARCH othr:OTHR"))
            wide = read_fixture_rosters(both)
            os.remove(conf_at)
            bare = read_fixture_rosters(arch)
            seen["r4"] = (f"keyed {keyed[1]} other={other} wide={wide[0] == scan_direct(both)} {wide[0]['tOne'][-1]} "
                          f"{wide[1]} no conf={bool(bare[0]) and bare[0] == scan_direct(arch)} {bare[1]}")
        except Exception as exc:  # noqa: BLE001 — every arm below names it
            seen["error"] = f"UNEXPECTED {type(exc).__name__}: {exc}"
        finally:
            remove_tree(t)
    say = seen.get("error", "")
    arm("TOOL-dTotalRecall-23 AC6 — --check over the leg fixture reads alike with and without the index",
        "rc=0 same=True with=['leg rows: roster-ids 8 from the index, 1 parsed', 'leg rows: spec-head 1 from the "
        "index, 0 parsed', 'leg rows: unfenced-head 3 from the index, 1 parsed'] without=['leg rows: roster-ids "
        "index absent, 9 parsed', 'leg rows: spec-head index absent, 1 parsed', 'leg rows: unfenced-head index "
        "absent, 4 parsed']", lambda: seen.get("ac6", say))
    arm("TOOL-dTotalRecall-23 AC1 — read_bindings from rows equals it from text, every committed unchanged "
        "record from the index", "equal=True index=3 parsed=1 fenced=['ARCH-tOne-1'] crlf=bound",
        lambda: seen.get("ac1", say))
    arm("TOOL-dTotalRecall-23 AC2 — a later commit's blob, the edited and the untracked file are parsed, "
        "every other path served", "index=5 parsed=3 absent=False", lambda: seen.get("ac2", say))
    arm("TOOL-dTotalRecall-23 AC3 — an uncommitted edit adding a Serves line is read from the edit",
        "bound ['ARCH-tOne-1']", lambda: seen.get("ac3", say))
    arm("TOOL-dTotalRecall-23 AC4 — another version's row is parsed, a failing reader fails no build, rows "
        "leave with their blob", "other version parsed=1 served=False new blob readers=['id-harvest', "
        "'roster-ids', 'unfenced-head'] versions=True old blob rows=0", lambda: seen.get("ac4", say))
    arm("TOOL-dTotalRecall-23 AC5 — an absent index parses every path and --print-bindings says so",
        "index=0 parsed=7 absent=True ['leg rows: unfenced-head index absent, 5 parsed']",
        lambda: seen.get("ac5", say))
    arm("TOOL-dLightToll-2 AC2 — a roster from rows equals the scan of each file, and an uncommitted id is read "
        "from the edit", "clean=True 9/1 dirty=True True 8/2", lambda: seen.get("r2", say))
    arm("TOOL-dLightToll-2 AC3 — a roster row of another version, a torn one and one that is no object are each "
        "parsed, the current one served", "stale same=True 8/2 torn same=True 8/2 number same=True 8/2 control "
        "same=False 9/1", lambda: seen.get("r3", say))
    arm("TOOL-dLightToll-2 AC4 — other families are scanned, a widened conf misses every row, and a root with no "
        "conf still answers", "keyed 9/1 other=({'tOne': ['OTHR-tOne-5']}, None) wide=True OTHR-tOne-5 0/10 no "
        "conf=True None", lambda: seen.get("r4", say))


def test_process_answers(arm) -> None:
    """TOOL-dLightToll-3's arms (section 7): `_slug_cache.clear()` reaches every grammar kept under a root, as
    asked and as resolved; the three policy reads run side by side and the refusal named is the first in key
    order, though the third key's read ends first; and `scan_static_names` finds the import under each
    statement field, a closure following a module edited while the process runs. The policy reader is a stub,
    so no child starts. Staged red by keeping the asked key in a dict of its own, by reading the policy answers
    as they end, and by leaving `handlers` out of the fields."""
    import threading
    import id_grammar  # noqa: PLC0415 — deferred exactly as read_slug_grammar's is
    import import_walk
    import tree_lib as tl

    fields = ("import a_top\n"
              "def f():\n    import b_body\n"
              "try:\n    pass\nexcept ValueError:\n    import c_handlers\nelse:\n    import d_orelse\n"
              "finally:\n    from e_finalbody.sub import x\n"
              "match 1:\n    case 1:\n        import f_cases\n"
              "from . import g_relative\n__import__('h_dynamic')\n")
    seen: dict = {}
    real, kept = tl.read_policy_value, dict(id_grammar._slug_cache)
    last_ended = threading.Event()

    def read_refused(key, _root):
        if key == "builds.slug-date":
            last_ended.set()
            raise ValueError(f"{key} did not read: third")
        met = last_ended.wait(5)   # unmet where the reads run in turn
        time.sleep(0.05)           # the third read's answer is in before this one's
        if key == "builds.slug-style":
            raise ValueError(f"{key} did not read: second, beside the third {met}")
        return "2-3"

    with tempfile.TemporaryDirectory() as base:
        try:
            conf_at = os.path.join(base, ".memory-tree.conf")
            tl.read_policy_value = lambda key, _root: id_grammar.SLUG_DEFAULTS[key]
            nodes = []
            for node in ("a-c", "d-f"):
                write_text(conf_at, f"MEMORY_ROOT=memory\nRECALL_NODE_TAG_CLASS={node}\n")
                id_grammar._slug_cache.clear()
                nodes.append(id_grammar.derive_slug_grammar(base).node)
            same = id_grammar.derive_slug_grammar(pathlib.Path(base)) is id_grammar.derive_slug_grammar(base)
            seen["cleared"] = f"{nodes} one object={same}"
            tl.read_policy_value = read_refused
            seen["refused"] = " · ".join(id_grammar.read_slug_policy(pathlib.Path(base)))
            mod, sib = os.path.join(base, "planted.py"), os.path.join(base, "sib.py")
            write_text(mod, fields)
            write_text(sib, "")
            static = {n.split(".")[0] for n, _line, kind in import_walk.scan_imports(mod) if kind != "dynamic"}
            names = import_walk.scan_static_names(fields, mod)
            before = import_walk.derive_module_closure(mod, [base])
            write_text(mod, fields + "import sib\n")
            after = import_walk.derive_module_closure(mod, [base])
            seen["names"] = (f"{' '.join(sorted(names))} as scan_imports={set(names) == static} "
                             f"closure {len(before)} then {len(after)}")
        except Exception as exc:  # noqa: BLE001 — every arm below names it
            seen["error"] = f"UNEXPECTED {type(exc).__name__}: {exc}"
        finally:
            tl.read_policy_value = real
            id_grammar._slug_cache.clear()
            id_grammar._slug_cache.update(kept)
    say = seen.get("error", "")
    arm("TOOL-dLightToll-3 AC2 — a cleared slug cache derives the grammar of a conf that moved, by every key",
        "['a-c', 'd-f'] one object=True", lambda: seen.get("cleared", say))
    arm("TOOL-dLightToll-3 AC3 — the refusal named is the first in key order, not the first to end",
        "words=1-3 style=humorous date=none · slug grammar: the policy reader refused builds.slug-style, the "
        "defaults apply: second, beside the third True", lambda: seen.get("refused", say))
    arm("TOOL-dLightToll-3 AC5 — the import under each statement field is found, and an edited module walked again",
        "a_top b_body c_handlers d_orelse e_finalbody f_cases as scan_imports=True closure 1 then 2",
        lambda: seen.get("names", say))


def test_relations(arm) -> None:
    """TOOL-dTotalRecall-6's arms (section 7): the two-build cycle, the pending ref, the withdrawn lease,
    the landed build missing a unit, the inverse render and its hand edit, and the alias pair, each over
    a fresh `_fixture` tree gaining builds under its ARCH family. The found-nowhere target is the
    `tGhost` arm beside the call. Staged red by restoring the folder-only `parents:` check in `plan()`,
    which refuses every tree here naming a slug outside it and never reaches the cycle or the pair."""
    with tempfile.TemporaryDirectory() as base:
        def write_relation_tree(name, builds):
            t = os.path.join(base, name)
            os.makedirs(t)
            conf = _fixture(t, spec_status="OPEN")
            for slug, extra, status in builds:
                folder = os.path.join(t, "memory", "builds", slug)
                write_text(os.path.join(folder, "README.md"), "\n".join(
                    ["---", f"slug: {slug}", "opened: 2026-08-01", f"ids: ARCH-{slug}-1", *extra, "---", "",
                     f"# {slug}", "", MARK_OPEN, MARK_CLOSE]) + "\n")
                write_text(os.path.join(folder, "spec", f"2026-08-01-spec-{slug}-1.md"),
                           f"# ARCH-{slug}-1 — a unit\n\n**Status:** {status} · rev-1 · 2026-08-01 · node x · "
                           "Tier-2 · base 0123abcd\n")
            run("git", "add", "-A", cwd=t)
            run("git", "commit", "-q", "-m", "relations", "--no-verify", cwd=t)
            return t, conf

        def write_lease(t, slug, status):
            sha = run("git", "commit-tree", run("git", "write-tree", cwd=t).strip(), "-m",
                      f"lease {slug}\n\nstatus: {status}", cwd=t).strip()
            run("git", "update-ref", f"refs/gov/leases/{slug}/build", sha, cwd=t)

        alpha = "memory/builds/xAlpha/README.md"
        t, conf = write_relation_tree("cycle", [("xAlpha", ["depends-on: xBeta"], "OPEN"),
                                                ("xBeta", ["depends-on: xAlpha"], "OPEN")])
        arm("TOOL-dTotalRecall-6 AC2 — a two-build depends-on cycle is refused, named", "xAlpha -> xBeta -> xAlpha",
            lambda: plan(t, conf))
        t, conf = write_relation_tree("pending", [("xAlpha", ["depends-on: xRemote"], "OPEN")])
        write_lease(t, "xRemote", "held")
        arm("TOOL-dTotalRecall-6 AC3 — a target on a held lease prints pending, naming the ref",
            "xAlpha\tafter\txRemote\tpending\trefs/gov/leases/xRemote/build",
            lambda t=t, conf=conf: _read_mode(cmd_print_relations, t, conf)[1])
        # The render arms read `plan` as `--write` calls it, `create_missing` true: no fixture README here holds
        # the edges pair, and `plan` adds one only then (TOOL-dSteadyHold-2 S4). The ref this arm refuses is the
        # target's lease ref, never the build's own card ref the routes region names.
        arm("TOOL-dTotalRecall-6 AC3 — a pending target renders and never names its ref", "True",
            lambda t=t, conf=conf: (lambda r: str("xRemote (not in this tree)" in r and "refs/gov/leases/" not in r))(
                plan(t, conf, create_missing=True)[0][alpha]))
        write_lease(t, "xRemote", "withdrawn")
        arm("TOOL-dTotalRecall-6 AC5 — a target whose lease reads withdrawn is red, named",
            "names 'xRemote', which is red: the build xRemote is withdrawn", lambda t=t, conf=conf: plan(t, conf))
        t, conf = write_relation_tree("landed", [("xAlpha", ["patches: ARCH-xDone-9"], "OPEN"),
                                                 ("xDone", [], "CLOSED")])
        arm("TOOL-dTotalRecall-6 AC6 — a landed build's missing unit is red, named",
            "its build xDone is CLOSED and defines no ARCH-xDone-9", lambda t=t, conf=conf: plan(t, conf))
        t, conf = write_relation_tree("live", [("xAlpha", ["patches: ARCH-xDone-9"], "OPEN"), ("xDone", [], "OPEN")])
        arm("TOOL-dTotalRecall-6 AC6 — a live build's missing unit prints pending",
            "xAlpha\tpatches\tARCH-xDone-9\tpending\tfound nowhere",
            lambda t=t, conf=conf: _read_mode(cmd_print_relations, t, conf)[1])
        t, conf = write_relation_tree("inverse", [("xAlpha", ["amends: ARCH-xBeta-1"], "OPEN"), ("xBeta", [], "OPEN")])
        arm("TOOL-dTotalRecall-6 AC7 — the inverse renders in the target's README",
            "- **amended-by:** [xAlpha](../xAlpha/README.md)",
            lambda t=t, conf=conf: plan(t, conf, create_missing=True)[0]["memory/builds/xBeta/README.md"])
        arm("TOOL-dTotalRecall-6 AC7 — the edge renders in the source's README", "- **amends:** `ARCH-xBeta-1`",
            lambda t=t, conf=conf: plan(t, conf, create_missing=True)[0][alpha])
        _read_mode(cmd_write, t, conf)
        run("git", "add", "-A", cwd=t)
        beta = os.path.join(t, "memory", "builds", "xBeta", "README.md")
        write_text(beta, "\n".join(ln for ln in read_text(beta).split("\n") if "amended-by" not in ln))
        arm("TOOL-dTotalRecall-6 AC7 — a hand-deleted inverse line reads stale",
            "memory/builds/xBeta/README.md (stale", lambda t=t, conf=conf: _read_mode(cmd_check, t, conf)[1])
        t, conf = write_relation_tree("alias", [("xAlpha", ["parents: xBeta", "depends-on: xBeta"], "OPEN"),
                                                ("xBeta", [], "OPEN")])
        arm("TOOL-dTotalRecall-6 AC8 — parents: beside depends-on: is refused, naming both",
            "carries both parents: and depends-on:", lambda t=t, conf=conf: plan(t, conf))


def test_slug_claims(arm, files: dict) -> None:
    """TOOL-dTotalRecall-3's arms (section 7) over a bare remote whose default branch is `files`, the
    scaffold's home tree, and its clones: the concurrent slug claim, the parallel counter mints, the replays,
    the floor, the scaffold's refusal and resume, the three offline values and the remote-less clone, and a
    hyphenated slug under a landed `in-slug` date (TOOL-dTotalRecall-121 S4). Staged red by a copy of the
    claim CLI whose push carries no lease, which lets both clones claim one slug."""
    cli = os.path.join(os.path.dirname(os.path.abspath(__file__)), CLAIM_CLI).replace(os.sep, "/")
    import corpus_ids  # noqa: PLC0415 — deferred exactly as the scaffold's own claim
    try:
        sh = corpus_ids.resolve_bash()
    except corpus_ids.Problem as exc:
        arm("TOOL-dTotalRecall-3 — the claim arms have a bash to run the claim CLI", "a usable bash", lambda: str(exc))
        return
    env = dict(_build_git_env(), GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@x", GIT_COMMITTER_NAME="t",
               GIT_COMMITTER_EMAIL="t@x")

    def build_claim_proc(cwd, *argv):
        return subprocess.Popen([sh, cli, *argv], cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                stdin=subprocess.DEVNULL, text=True, encoding="utf-8", errors="replace", env=env)

    def run_claims(*calls):
        """`[(rc, last stdout line)]` of each `(cwd, argv…)` call, all started before any is awaited."""
        procs = [build_claim_proc(c[0], *c[1:]) for c in calls]
        return [(p.returncode, (out.strip().splitlines() or [""])[-1])
                for p, out in ((p, p.communicate()[0]) for p in procs)]

    def read_git(cwd, *argv):
        return subprocess.run(["git", *argv], cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", env=env).stdout.strip()

    with tempfile.TemporaryDirectory() as base:
        seed, remote = os.path.join(base, "seed"), os.path.join(base, "r.git")
        os.makedirs(seed)
        _build_backlog_fixture(seed, files)
        conf_path = os.path.join(seed, ".memory-tree.conf")
        write_text(conf_path, read_text(conf_path).replace('fourth:FRTH"', 'fourth:FRTH tooling:TOOL"'))
        run("git", "add", "-A", cwd=seed)
        run("git", "commit", "-q", "-m", "home", "--no-verify", cwd=seed)
        run("git", "init", "-q", "--bare", remote, cwd=base)
        run("git", "push", "-q", remote, "HEAD:refs/heads/main", cwd=seed)
        run("git", "symbolic-ref", "HEAD", "refs/heads/main", cwd=remote)

        def build_clone(name):
            run("git", "clone", "-q", remote, name, cwd=base)
            return os.path.join(base, name)

        a, b = build_clone("a"), build_clone("b")
        before = check_slug_claimed(b, load_conf(b), "dSame")
        ka, kb = "aaaaaaaaaaaa", "bbbbbbbbbbbb"
        got = run_claims((a, "slug", "dSame", "--claimant", ka), (b, "slug", "dSame", "--claimant", kb))
        won = ka if got[0][0] == 0 else kb
        arm("TOOL-dTotalRecall-3 AC1 — the local pre-check alone finds nothing in either clone", "[]", lambda: f"[{before}]")
        arm("TOOL-dTotalRecall-3 AC1 — two clones claiming one slug at once: one claimed, one taken naming the winner",
            f"[0, 1] claimed refs/gov/claims/dSame taken refs/gov/claims/dSame by {won}",
            lambda: f"{sorted(r for r, _ in got)} {' '.join(sorted(line.rsplit(' ', 1)[0] if r == 0 else line for r, line in got))}")
        body = read_git(remote, "log", "-1", "--format=%B", "refs/gov/claims/dSame")
        arm("TOOL-dTotalRecall-3 AC1 — the remote's claim carries the I23 header and the winner's key",
            f"gov-claim claims/dSame\n\nclaimant-key: {won}", lambda: body.replace("\r", ""))

        minted = []
        for n in range(1, 6):
            minted += [line for _, line in run_claims((a, "ask", "TOOL", "dSame", "--claimant", f"a{n:011d}"),
                                                       (b, "ask", "TOOL", "dSame", "--claimant", f"b{n:011d}"))]
        arm("TOOL-dTotalRecall-3 AC2 — ten mints raced two at a time print TOOL-dSame-1 to -10, no repeat",
            " ".join(f"minted TOOL-dSame-{n}" for n in range(1, 11)),
            lambda: " ".join(sorted(minted, key=lambda x: int(x.rsplit("-", 1)[-1]) if x[-1:].isdigit() else 0)))

        tip = read_git(remote, "rev-parse", "refs/gov/claims/asks/TOOL-dSame")
        again = run_claims((a, "ask", "TOOL", "dSame", "--claimant", "a00000000001"))[0]
        arm("TOOL-dTotalRecall-3 AC3 — a replayed mint prints its id again and the counter's tip does not move",
            "True True", lambda: f"{again == (0, minted[0]) and minted[0].startswith('minted ')} "
                                 f"{tip == read_git(remote, 'rev-parse', 'refs/gov/claims/asks/TOOL-dSame')}")
        arm("TOOL-dTotalRecall-3 AC3 — the counter's tip carries a claimant-key line", "claimant-key: ",
            lambda: read_git(remote, "log", "-1", "--format=%B", "refs/gov/claims/asks/TOOL-dSame"))
        stip = read_git(remote, "rev-parse", "refs/gov/claims/dSame")
        home = a if won == ka else b
        twice = run_claims((home, "slug", "dSame", "--claimant", won)) + run_claims((home, "slug", "dSame", "--claimant", won))
        arm("TOOL-dTotalRecall-3 AC3 — a replayed slug claim exits 0 twice and the claim's tip does not move",
            "[0, 0] True", lambda: f"{[r for r, _ in twice]} {stip == read_git(remote, 'rev-parse', 'refs/gov/claims/dSame')}")

        c = build_clone("c")
        rc4, out4 = _read_mode(cmd_new_build, c, load_conf(c), {"slug": "dSame", "asks": ["EXMP-aFoo-3"]})
        arm("TOOL-dTotalRecall-3 AC4 — a third clone's --new-build of a slug claimed elsewhere refuses, naming the ref",
            "rc=1 readme=False named=True",
            lambda: f"rc={rc4} readme={os.path.exists(os.path.join(c, 'memory/builds/dSame/README.md'))} "
                    f"named={'refs/gov/claims/dSame was not claimed' in out4} :: {out4[-300:]}")
        d = build_clone("d")
        rc5, out5 = _read_mode(cmd_new_build, d, load_conf(d), {"slug": "dOther", "asks": ["EXMP-aFoo-3"]})
        otip = read_git(remote, "rev-parse", "refs/gov/claims/dOther")
        run("git", "reset", "-q", "--hard", cwd=d)
        gone = os.path.exists(os.path.join(d, "memory/builds/dOther/README.md"))
        rc6, out6 = _read_mode(cmd_new_build, d, load_conf(d), {"slug": "dOther", "asks": ["EXMP-aFoo-3"]})
        arm("TOOL-dTotalRecall-3 AC4 — the scaffold claims, and its re-run after a hard reset resumes its own claim",
            "first=0 claimed=True reset-gone=True again=0 unmoved=True readme=True",
            lambda: f"first={rc5} claimed={bool(otip) and 'fatal' not in otip} reset-gone={not gone} again={rc6} "
                    f"unmoved={otip == read_git(remote, 'rev-parse', 'refs/gov/claims/dOther')} "
                    f"readme={os.path.exists(os.path.join(d, 'memory/builds/dOther/README.md'))}"
            + ("" if rc5 == 0 and rc6 == 0 else f" :: {out5[-300:]} :: {out6[-300:]}"))

        write_text(os.path.join(seed, "floor.md"), "names TOOL-dFloor-14\n")
        run("git", "add", "-A", cwd=seed)
        run("git", "commit", "-q", "-m", "floor", "--no-verify", cwd=seed)
        run("git", "push", "-q", remote, "HEAD:refs/heads/main", cwd=seed)
        arm("TOOL-dTotalRecall-3 AC2 — a default branch already naming TOOL-dFloor-14 mints TOOL-dFloor-15 next",
            "(0, 'minted TOOL-dFloor-15')", lambda: str(run_claims((b, "ask", "TOOL", "dFloor", "--claimant", kb))[0]))

        o = build_clone("o")
        run("git", "remote", "set-url", run("git", "remote", cwd=o).strip(), os.path.join(base, "missing.git").replace(os.sep, "/"), cwd=o)
        queue = os.path.join(o, ".git", "gov-queue.log")
        offline = [run_claims((o, "ask", "TOOL", "dSame", "--claimant", "eeeeeeeeeeee", "--offline", v))[0]
                   for v in ("refuse", "warn", "follow-leases")]
        arm("TOOL-dTotalRecall-3 AC6 — offline: refuse exits 2, warn and follow-leases exit 4, nothing queued or cached",
            "[2, 4, 4] refused offline waiting offline waiting offline queue=False cache=''",
            lambda: f"{[r for r, _ in offline]} {' '.join(' '.join(x.split()[:2]) for _, x in offline)} "
                    f"queue={os.path.exists(queue)} "
                    f"cache='{read_git(o, 'for-each-ref', 'refs/gov/remote/claims/asks/TOOL-dSame')}'")
        arm("TOOL-dTotalRecall-3 AC8 — a remote-less clone prints local and writes no ref",
            "(0, 'local refs/gov/claims/dSame · no remote') refs=''",
            lambda: f"{run_claims((seed, 'slug', 'dSame', '--claimant', 'ffffffffffff'))[0]} "
                    f"refs='{read_git(seed, 'for-each-ref', 'refs/gov')}'")
        bad = run_claims((a, "slug", "asks", "--claimant", "ffffffffffff"),
                         (a, "ask", "XYZ", "dSame", "--claimant", "ffffffffffff"),
                         (a, "slug", "dSame", "--claimant", "FFFF"))
        arm("TOOL-dTotalRecall-3 S1 — the slug asks, a family FAMILIES lacks and a malformed key each refuse before the remote",
            "[2, 2, 2] ['refused the slug asks', 'refused the family XYZ', 'refused the claimant key']",
            lambda: f"{[r for r, _ in bad]} {[' '.join(x.split()[:4]) for _, x in bad]}")
        # TOOL-dTotalRecall-122 S3: the pre-check's own words, which the derived grammar's refusal never prints, and
        # no claim of theirs on the remote; red on the pre-check line cut from the claim CLI
        odd = ("9x", "x_y", "x/y")
        got_odd = run_claims(*((a, "slug", s, "--claimant", ka) for s in odd))
        arm("TOOL-dTotalRecall-122 S3 — a slug the pre-check refuses prints its whole reason, before any grammar",
            f"{[2] * 3} {['refused the slug is not a letter, then letters, digits or dashes'] * 3}",
            lambda: f"{[r for r, _ in got_odd]} {[x for _, x in got_odd]}")
        refs = read_git(remote, "for-each-ref", "--format=%(refname)", "refs/gov/claims").split()
        arm("TOOL-dTotalRecall-122 S3 — the pre-check's refusals leave no claim ref of theirs on the remote",
            "[] beside dSame True", lambda: f"{[r for r in refs if r.removeprefix('refs/gov/claims/') in odd]} "
                                            f"beside dSame {'refs/gov/claims/dSame' in refs}")
        dash = run_claims((a, "slug", "-x", "--claimant", ka))
        arm("TOOL-dTotalRecall-122 S3 — a slug opening with a dash is the option parser's to refuse",
            "[(2, 'refused -x is no option')]", lambda: str(dash))
        # TOOL-dTotalRecall-121 AC4: the pre-check leaves the grammar to the policy's, landed on the remote here
        try:
            from backlog import resolve_kit_dir  # noqa: PLC0415 — the kit's inline copy of the sibling resolver
            resolve_kit_dir("policy", "policy.py", os.path.dirname(os.path.abspath(__file__)))
        except LookupError as exc:
            print(f"build-index: SKIP the hyphenated slug claim — no policy kit to read builds.slug-date from: {exc}")
            return
        write_text(os.path.join(seed, ".governance/policy.toml"), '[builds]\nslug-date = "in-slug"\n')
        run("git", "add", "-A", cwd=seed)
        run("git", "commit", "-q", "-m", "in-slug", "--no-verify", cwd=seed)
        run("git", "push", "-q", remote, "HEAD:refs/heads/main", cwd=seed)
        e, dated = build_clone("e"), "d2026-10-26ClosedLoop"
        got7 = run_claims((e, "slug", dated, "--claimant", ka), (e, "ask", "TOOL", dated, "--claimant", ka))
        arm("TOOL-dTotalRecall-121 AC4 — a hyphenated slug the landed in-slug grammar admits is claimed and minted under",
            f"[0, 0] claimed refs/gov/claims/{dated} minted TOOL-{dated}-1",
            lambda: f"{[r for r, _ in got7]} {' '.join(got7[0][1].split()[:2])} {got7[1][1]}")


def test_staged_render(arm) -> None:
    """TOOL-aTrimmedHook-1's arms: `--check --staged` renders exactly when the staged set can move it.

    MODULE-LEVEL so a pass can run it alone, with any `arm(label, want, fn)` callable. Each arm stages
    one edit in a fresh `_fixture` and reads the verdict, so a classifier that ignores ids fails the
    id arm, and a structural set missing a rendered folder fails the parity arm.
    """
    with tempfile.TemporaryDirectory() as base:
        t = os.path.join(base, "staged"); os.makedirs(t)
        conf = _fixture(t)
        notes = os.path.join(t, "memory", "notes.md")
        write_text(notes, "# notes\n\ncites ARCH-tOne-1 and `missing:ARCH-tOne-9`.\n")
        run("git", "add", "-A", cwd=t)
        run("git", "commit", "-q", "-m", "notes", "--no-verify", cwd=t)

        def write_staged(rel, text=None, remove=False):
            run("git", "reset", "-q", "--hard", cwd=t)
            path = os.path.join(t, rel)
            if remove:
                run("git", "rm", "-q", rel, cwd=t)
                return check_staged_render(t, conf)
            write_text(path, (read_text(path) if os.path.isfile(path) else "") + text)
            run("git", "add", "-A", cwd=t)
            return check_staged_render(t, conf)

        arm("TOOL-aTrimmedHook-1 AC1 — a staged edit citing no new id skips the render", "False",
            lambda: str(write_staged("memory/notes.md", "a plain line\n")[0]))
        arm("TOOL-aTrimmedHook-1 AC1 — --check --staged prints the SKIPPED line and exits 0",
            "render SKIPPED under --staged",
            lambda: run(sys.executable, os.path.abspath(__file__), "--check", "--staged", cwd=t))
        arm("TOOL-aTrimmedHook-1 AC2 — a staged line citing a NEW id renders", "True",
            lambda: str(write_staged("memory/notes.md", "now ARCH-tOne-7\n")[0]))
        arm("TOOL-aTrimmedHook-1 AC2 — a new id under the missing: form joins no roster, so it skips",
            "False", lambda: str(write_staged("memory/notes.md", "and `missing:ARCH-tOne-8`\n")[0]))
        arm("TOOL-aTrimmedHook-1 AC3 — a staged ADDED memory file renders", "True",
            lambda: str(write_staged("memory/other.md", "# other\n")[0]))
        arm("TOOL-aTrimmedHook-1 AC3 — a staged DELETED memory file renders", "True",
            lambda: str(write_staged("memory/notes.md", remove=True)[0]))
        arm("TOOL-aTrimmedHook-1 AC4 — a staged build README edit renders", "True",
            lambda: str(write_staged("memory/builds/tOne/README.md", "\n")[0]))
        arm("TOOL-aTrimmedHook-1 AC4 — a staged spec edit renders", "True",
            lambda: str(write_staged("memory/builds/tOne/spec/2026-08-01-spec-tOne-1.md", "\n")[0]))
        arm("TOOL-aTrimmedHook-1 AC4 — a staged conf edit renders", "True",
            lambda: str(write_staged(".memory-tree.conf", "\n")[0]))
        arm("TOOL-aTrimmedHook-1 AC4 — a file under the kit's own directory is structural", "True False",
            lambda: "%s %s" % (check_index_input("pfx/kit/backlog.py", "memory", "pfx/kit"),
                               check_index_input("pfx/kitX/x.py", "memory", "pfx/kit")))
        run("git", "reset", "-q", "--hard", cwd=t)
        # TOOL-aTrimmedHook-4 AC1 — a structural edit staged ONLY into a temporary index, which is what
        # git hands a hook under `commit -a`; `.git/index` itself holds nothing staged.
        _alt = os.path.join(base, "alt-index")
        shutil.copyfile(os.path.join(t, ".git", "index"), _alt)
        _rd = os.path.join(t, "memory", "builds", "tOne", "README.md")
        write_text(_rd, read_text(_rd) + "\n")
        subprocess.run(["git", "add", "memory/builds/tOne/README.md"], cwd=t, check=True,
                       capture_output=True, env=dict(_build_git_env(), GIT_INDEX_FILE=_alt))
        _prev_idx = os.environ.get("GIT_INDEX_FILE")
        os.environ["GIT_INDEX_FILE"] = _alt
        try:
            _alt_verdict = check_staged_render(t, conf)
        finally:
            if _prev_idx is None:
                os.environ.pop("GIT_INDEX_FILE", None)
            else:
                os.environ["GIT_INDEX_FILE"] = _prev_idx
        arm("TOOL-aTrimmedHook-4 AC1 — an edit staged only into the hook's GIT_INDEX_FILE renders", "True",
            lambda: str(_alt_verdict[0]))
        arm("TOOL-aTrimmedHook-4 AC1 — with no GIT_INDEX_FILE the default index holds nothing staged",
            "False", lambda: str(check_staged_render(t, conf)[0]))
        run("git", "reset", "-q", "--hard", cwd=t)
        # TOOL-aTrimmedHook-5 AC1/AC2 — a product-source file staged beside a no-id memory edit.
        os.makedirs(os.path.join(t, "src"), exist_ok=True)
        write_text(os.path.join(t, "src", "x.sh"), "echo cites ARCH-tOne-1\n")
        write_text(notes, read_text(notes) + "a plain line\n")
        run("git", "add", "-A", cwd=t)
        arm("TOOL-aTrimmedHook-5 AC1 — under LIVE_LANDED_UNCLOSED=1 a staged source file renders", "True",
            lambda: str(check_staged_render(t, dict(conf, LIVE_LANDED_UNCLOSED="1"))[0]))
        arm("TOOL-aTrimmedHook-5 AC2 — with the key blank the same pair skips", "False",
            lambda: str(check_staged_render(t, dict(conf, LIVE_LANDED_UNCLOSED=""))[0]))
        run("git", "reset", "-q", "--hard", cwd=t)
        run("git", "clean", "-q", "-fd", "--", "src", cwd=t)
        # TOOL-aTrimmedHook-7 AC1 — a kit on another drive makes os.path.relpath raise; the classifier
        # must answer, never raise. Nothing is staged here, so the answer is a skip.
        _real_relpath = os.path.relpath
        os.path.relpath = lambda *_a, **_k: (_ for _ in ()).throw(ValueError("path is on mount 'D:'"))
        try:
            _m3 = check_staged_render(t, conf)
        except ValueError as exc:
            _m3 = (f"raised {exc}", "")
        finally:
            os.path.relpath = _real_relpath
        arm("TOOL-aTrimmedHook-7 AC1 — a kit on another drive answers instead of raising", "False",
            lambda: str(_m3[0]))
        # AC2 — a path holding a byte that is not UTF-8 reaches the request as a lone surrogate.
        arm("TOOL-aTrimmedHook-7 AC2 — the blob request round-trips a non-UTF-8 path", "True",
            lambda: str(build_blob_request(["memory/n\udcff.md"]).endswith(b":memory/n\xff.md\n")))
        # AC3 — a kit directory UNDER the fixture root, reached through the derivation, not a spelled
        # prefix: a file staged there renders.
        os.makedirs(os.path.join(t, "kitdir"), exist_ok=True)
        write_text(os.path.join(t, "kitdir", "x.py"), "x = 1\n")
        run("git", "add", "-A", cwd=t)
        run("git", "commit", "-q", "-m", "kit", "--no-verify", cwd=t)
        write_text(os.path.join(t, "kitdir", "x.py"), "x = 2\n")
        run("git", "add", "-A", cwd=t)
        arm("TOOL-aTrimmedHook-7 AC3 — a file under the derived kit directory renders", "True",
            lambda: str(check_staged_render(t, conf, here=os.path.join(t, "kitdir"))[0]))
        run("git", "reset", "-q", "--hard", "HEAD~1", cwd=t)
        fam = {pair.split(":")[1] for pair in conf["FAMILIES"].split() if ":" in pair}
        tracked = [p for p in run("git", "ls-files", "--", "memory/", cwd=t).split("\n") if p]
        _union: dict = {}
        _rre = build_roster_id_re(fam)
        for p in tracked:
            if p in ("memory/LIVE.md",) or p.startswith("memory/ledger/"):
                continue
            for i, s in extract_roster_ids(read_text(os.path.join(t, p)), _rre):
                if p != f"memory/builds/{s}/README.md":
                    _union.setdefault(s, set()).add(i)
        arm("TOOL-aTrimmedHook-1 AC5 — rosters() is the per-file union of extract_roster_ids", "True",
            lambda: str(rosters(t, tracked, "memory", fam)
                        == {s: sorted(v, key=_roster_sort_key) for s, v in _union.items()}))
        def _read_refusal(ask):
            try:
                return f"no refusal: {ask()}"
            except Exception as exc:  # noqa: BLE001 — the type is what the arm reads
                return f"{type(exc).__name__}: {exc}"

        for _label, _ask in (("build_roster_id_re", lambda: build_roster_id_re(set())),
                             ("rosters", lambda: rosters(t, tracked, "memory", set()))):
            arm(f"TOOL-dLightToll-2 AC5 — {_label} refuses an empty family set as a Problem, in its own words",
                "True", lambda ask=_ask: str(_read_refusal(ask) == (
                    "Problem: build-index: FAMILIES is empty, so no id can be recognised and every roster would "
                    "render empty — which is also what a clean corpus looks like")))
        arm("TOOL-aTrimmedHook-1 AC6 — every artifact plan() renders is a build-index input", "[]",
            lambda: str([p for p in plan(t, conf)[0] if not check_index_input(p, "memory", None)]))
        # TOOL-aLightenedLoop-1 AC5 AC6 — a modified record under a build's `build/` folder skips while
        # its binding head and cited ids hold; a head edit, a new id, a deviation record and a file in a
        # DESIGN_VIEW folder each render, and a later-listed structural path still names the record.
        t2 = os.path.join(base, "admit"); os.makedirs(t2)
        conf2 = dict(_fixture(t2), DESIGN_VIEW="memory/builds/tTwo/build/2026-08-01-build-ARCH-tTwo-1-as-built.md")
        rec = "memory/builds/tOne/build/2026-08-01-build-ARCH-tOne-1-notes.md"
        dev = "memory/builds/tOne/build/2026-08-01-build-ARCH-tOne-1-deviation-1.md"
        near = "memory/builds/tTwo/build/2026-08-01-build-ARCH-tTwo-1-notes.md"
        # The body sits past the BIND_HEAD_LINES head, as a long record's tail does.
        for rel in (rec, dev, near):
            write_text(os.path.join(t2, rel), "# a record\n\n**Serves:** research ARCH-tOne-1\n\n"  # census: kept cause-writer fixture: a record head its fixture plants
                       + "a filler line\n" * BIND_HEAD_LINES + "body\n")
        run("git", "add", "-A", cwd=t2)
        run("git", "commit", "-q", "-m", "records", "--no-verify", cwd=t2)

        def write_staged_record(*edits):
            run("git", "reset", "-q", "--hard", cwd=t2)
            for rel, old, new in edits:
                path = os.path.join(t2, rel)
                write_text(path, read_text(path).replace(old, new))
            run("git", "add", "-A", cwd=t2)
            return "%s %s" % check_staged_render(t2, conf2)

        arm("TOOL-aLightenedLoop-1 AC5 — a no-id append to a build record skips, naming the record",
            "False 1 modified file(s), none a build-index input, 1 of them build records whose binding head is "
            "unchanged", lambda: write_staged_record((rec, "body\n", "body\na plain line\n")))
        arm("TOOL-aLightenedLoop-1 AC6 — a binding head edit renders with today's reason",
            f"True {rec} is a build-index input or output",
            lambda: write_staged_record((rec, "research", "journal")))
        arm("TOOL-aLightenedLoop-1 AC6 — a build record citing a new id renders", "True",
            lambda: write_staged_record((rec, "body\n", "body\nnow ARCH-tOne-7\n")))
        arm("TOOL-aLightenedLoop-1 AC6 — a deviation record's body edit renders",
            f"True {dev} is a build-index input or output", lambda: write_staged_record((dev, "body\n", "body\nplain\n")))
        arm("TOOL-aLightenedLoop-1 AC6 — a file in a DESIGN_VIEW folder renders",
            f"True {near} is a build-index input or output", lambda: write_staged_record((near, "body\n", "body\nplain\n")))
        arm("TOOL-aLightenedLoop-1 AC6 — a quiet record beside a later-listed spec edit names the record",
            f"True {rec} is a build-index input or output",
            lambda: write_staged_record((rec, "body\n", "body\nplain\n"),
                                 ("memory/builds/tOne/spec/2026-08-01-spec-tOne-1.md", "base 0123abcd\n",
                                  "base 0123abcd\n\nplain\n")))


def test_render_stamp(arm) -> None:
    """TOOL-aLightenedLoop-1's S1 and S2 arms: `write_text` leaves identical bytes alone, and the render
    stamp `--write` leaves answers `--check --staged` on that exact tree and on no other."""
    with tempfile.TemporaryDirectory() as base:
        f = os.path.join(base, "same.txt")
        write_text(f, "x\n")
        os.utime(f, (1000000000, 1000000000))
        write_text(f, "x\n")
        kept = os.path.getmtime(f) == 1000000000
        write_text(f, "y\n")
        arm("TOOL-aLightenedLoop-1 AC1 — write_text keeps an aged mtime over identical bytes and moves it "
            "over different ones", "True True", lambda: f"{kept} {os.path.getmtime(f) != 1000000000}")
        t = os.path.join(base, "stamp"); os.makedirs(t)
        _fixture(t)
        me = os.path.abspath(__file__)
        spec = os.path.join(t, "memory", "builds", "tOne", "spec", "2026-08-01-spec-tOne-1.md")

        def check_staged(root: str = t) -> str:
            out = subprocess.run([sys.executable, me, "--check", "--staged"], cwd=root, capture_output=True,
                                 text=True, encoding="utf-8", env=_build_git_env())
            return f"rc={out.returncode} {out.stdout}"

        write_text(spec, read_text(spec) + "\na body line\n")
        run("git", "add", "-A", cwd=t)
        run(sys.executable, me, "--write", cwd=t)
        run("git", "add", "-u", cwd=t)
        arm("TOOL-aLightenedLoop-1 AC3 — --write, git add -u, then --check --staged answers from the stamp",
            "rc=0 build-index: render owed under --staged", check_staged)
        arm("TOOL-aLightenedLoop-1 AC3 — the stamp line, never the SKIPPED prefix",
            "build-index: render answered by the stamp --write left on this exact tree", check_staged)
        write_text(spec, read_text(spec) + "one more\n")
        arm("TOOL-aLightenedLoop-1 AC4 — one more working-tree byte renders in full", "False",
            lambda: str("answered by the stamp" in check_staged()))
        spec_rel = os.path.join("memory", "builds", "tOne", "spec", "2026-08-01-spec-tOne-1.md")
        # TOOL-aLightenedLoop-6 AC5 — no stamp on a red write: a committed non-shard file in the ledger
        # folder is unmanaged, which only warns, so `not unmanaged` is the guard's sole decider. Then
        # the AC3 sequence. RED with `not unmanaged` deleted from the guard.
        tu = os.path.join(base, "unmanaged"); os.makedirs(tu)
        _fixture(tu)
        write_text(os.path.join(tu, "memory", "ledger", "notes.txt"), "authored\n")
        run("git", "add", "-A", cwd=tu)
        run("git", "commit", "-q", "-m", "unmanaged", "--no-verify", cwd=tu)
        write_text(os.path.join(tu, spec_rel), read_text(os.path.join(tu, spec_rel)) + "\na body line\n")
        run("git", "add", "-A", cwd=tu)
        run(sys.executable, me, "--write", cwd=tu)
        run("git", "add", "-u", cwd=tu)
        tu_stamp, tu_staged = resolve_render_stamp(tu), check_staged(tu)
        arm("TOOL-aLightenedLoop-6 AC5 — an unmanaged ledger file leaves no stamp, and --check --staged "
            "does not answer from one", "False False",
            lambda: (f"{os.path.exists(tu_stamp)} {'answered by the stamp' in tu_staged}" if tu_stamp
                     else "git named no stamp path"))

        def read_stamp_pair(name: str, move) -> str:
            """TOOL-aLightenedLoop-6 AC15 AC16 — `<stamped> <stamped>` over two in-process `--write`s of
            a fresh fixture with a staged spec edit: the first unshimmed, the second with
            `print_verdicts` shimmed to make `move` inside the window, after every write and before
            the stamp."""
            tm = os.path.join(base, name); os.makedirs(tm)
            conf_m = _fixture(tm)
            write_text(os.path.join(tm, spec_rel), read_text(os.path.join(tm, spec_rel)) + "\na body line\n")
            run("git", "add", "-A", cwd=tm)
            stamp_m = resolve_render_stamp(tm)
            if not stamp_m:
                return "git named no stamp path"
            _read_mode(cmd_write, tm, conf_m)
            first = os.path.exists(stamp_m)
            real = globals()["print_verdicts"]

            def run_moved_verdicts(*args):
                move(tm)
                return real(*args)

            globals()["print_verdicts"] = run_moved_verdicts
            try:
                _read_mode(cmd_write, tm, conf_m)
            finally:
                globals()["print_verdicts"] = real
            return f"{first} {os.path.exists(stamp_m)}"

        arm("TOOL-aLightenedLoop-6 AC15 — a new file the render did not write, landing inside the window, "
            "withholds the stamp", "True False",
            lambda: read_stamp_pair("moved-other", lambda r: write_text(os.path.join(r, "memory", "notes.md"),
                                                                        "# notes\n")))
        _readme_rel = os.path.join("memory", "builds", "tOne", "README.md")
        arm("TOOL-aLightenedLoop-6 AC16 — an edit to a path the render wrote, landing inside the window, "
            "withholds the stamp", "True False",
            lambda: read_stamp_pair("moved-written", lambda r: write_text(
                os.path.join(r, _readme_rel), read_text(os.path.join(r, _readme_rel)) + "a line below the region\n")))


def test_staged_write(arm) -> None:
    """TOOL-aTrimmedWait-3's arms: `--write-staged` stages exactly the moved render, and every decline
    writes nothing. MODULE-LEVEL, as `test_staged_render` is. The fixture is the spec's §6: a rendered,
    committed `_fixture` with the switch on, then a spec status change staged and the README unrendered.
    The switch is `memory.staged-render` in the fixture's committed `.governance/policy.toml`, read at
    the fixture's own branch (TOOL-aTrimmedWait-10 S4).
    Each arm reads `ARM-PASS` or `ARM-MISS` followed by the mode's exit and output."""
    gbi = os.path.abspath(__file__)

    def run_write_staged(t, **extra):
        landed = {"GOV_DEFAULT_BRANCH": run("git", "symbolic-ref", "--short", "HEAD", cwd=t).strip(),
                  "GOV_REMOTE": ""}
        p = subprocess.run([sys.executable, gbi, "--write-staged"], cwd=t, capture_output=True, text=True,
                           encoding="utf-8", env=dict(_build_git_env(), **dict(landed, **extra)))
        return p.returncode, p.stdout + p.stderr

    def build_arm_result(ok, rc, out):
        return f"{'ARM-PASS' if ok else 'ARM-MISS'} rc={rc} {out}"

    policy_rel, policy_on = os.path.join(".governance", "policy.toml"), '[memory]\nstaged-render = "on"\n'

    with tempfile.TemporaryDirectory() as base:
        t = os.path.join(base, "sw"); os.makedirs(t)
        conf = _fixture(t)
        cpath = os.path.join(t, ".memory-tree.conf")
        on = read_text(cpath)
        write_text(os.path.join(t, policy_rel), policy_on)
        write_text(os.path.join(t, "memory", "notes.md"), "# notes\n")
        write_text(os.path.join(t, "src", "x.sh"), "echo x\n")
        run(sys.executable, gbi, "--write", cwd=t)
        run("git", "add", "-A", cwd=t)
        run("git", "commit", "-q", "-m", "rendered", "--no-verify", cwd=t)
        # The AC2 off arm's landed revision: a branch whose tip deletes the policy file, HEAD left where it is.
        run("git", "checkout", "-q", "-b", "policy-absent", cwd=t)
        run("git", "rm", "-q", "--", ".governance/policy.toml", cwd=t)
        run("git", "commit", "-q", "-m", "policy absent", "--no-verify", cwd=t)
        run("git", "checkout", "-q", "-", cwd=t)
        spec = "memory/builds/tOne/spec/2026-08-01-spec-tOne-1.md"
        readme = "memory/builds/tOne/README.md"

        def write_staged_change(conf_text=on, tree=t):
            run("git", "reset", "-q", "--hard", cwd=tree)
            sp = os.path.join(tree, spec)
            write_text(sp, read_text(sp).replace("INPROGRESS", "DEFERRED"))
            run("git", "add", spec, cwd=tree)
            write_text(os.path.join(tree, ".memory-tree.conf"), conf_text)

        def read_porcelain(tree=t):
            return run("git", "status", "--porcelain", cwd=tree)

        write_staged_change()
        rc, out = run_write_staged(t)
        printed = sorted(ln.split("build-index: staged ", 1)[1] for ln in out.splitlines()
                         if ln.startswith("build-index: staged "))
        cached = sorted(p for p in run("git", "diff", "--cached", "--name-only", cwd=t).split("\n") if p and p != spec)
        unstaged = run("git", "diff", "--name-only", cwd=t)
        check_rc = subprocess.run([sys.executable, gbi, "--check"], cwd=t, capture_output=True,
                                  env=_build_git_env()).returncode
        arm("TOOL-aTrimmedWait-3 AC1 — --write-staged exits 0 and stages the build README", "ARM-PASS",
            lambda: build_arm_result(rc == 0 and readme in printed, rc, out))
        arm("TOOL-aTrimmedWait-3 AC1 — nothing is left unstaged, the staged paths are the printed ones, "
            "and --check exits 0", "ARM-PASS",
            lambda: build_arm_result(not unstaged and printed == cached and check_rc == 0, rc,
                         f"unstaged={unstaged!r} printed={printed} cached={cached} check={check_rc}"))
        rc, out = run_write_staged(t)
        arm("TOOL-aTrimmedWait-3 AC2 — a second run declines: no artifact's bytes moved", "ARM-PASS",
            lambda: build_arm_result(rc == 1 and "render NOT staged — no artifact's bytes moved" in out, rc, out))
        stale = on + 'STAGED_RENDER="1"\n'  # TOOL-aTrimmedWait-10 S3: the retired conf line, planted
        for landed, conf_text, want, label in (
                ("policy-absent", stale, "render NOT staged — memory.staged-render reads off",
                 "AC2 — memory.staged-render reads off at the landed revision, a stale conf line moves nothing, "
                 "and no status changes"),
                ("no-such-branch", on, "render NOT staged — memory.staged-render did not read",
                 "AC3 — memory.staged-render at a missing branch does not read, and no status changes")):
            write_staged_change(conf_text)
            before = read_porcelain()
            rc, out = run_write_staged(t, GOV_DEFAULT_BRANCH=landed)
            arm(f"TOOL-aTrimmedWait-10 {label}", "ARM-PASS",
                lambda: build_arm_result(rc == 1 and want in out and read_porcelain() == before, rc, out))
        orig_reader = globals()["read_policy_value"]
        globals()["read_policy_value"] = lambda *_a: (_ for _ in ()).throw(LookupError("no policy kit here"))
        try:
            no_kit = check_staged_write(t, conf)
        finally:
            globals()["read_policy_value"] = orig_reader
        arm("TOOL-aTrimmedWait-10 AC3 — with no policy kit the switch reads off and the mode declines",
            "(False, 'no policy kit resolves beside this kit, so memory.staged-render reads off')",
            lambda: str(no_kit))
        write_staged_change()
        foreign = os.path.join(base, "other-index")
        shutil.copyfile(os.path.join(t, ".git", "index"), foreign)
        before = read_porcelain()
        # The second run is the commit hook's: GOV_HOOK_INDEX names the handed index, so the kit keeps
        # GIT_INDEX_FILE in git's environment (TOOL-aSingleRefusal-5 AC1). Red with the guard's
        # `rev-parse` back under `env`.
        for label, extra in (("TOOL-aTrimmedWait-3 AC3 — a foreign GIT_INDEX_FILE is declined by name", {}),
                             ("TOOL-aSingleRefusal-5 AC1 — and so is one GOV_HOOK_INDEX names too, no file moved",
                              {"GOV_HOOK_INDEX": foreign})):
            held = pathlib.Path(foreign).read_bytes()
            rc, out = run_write_staged(t, GIT_INDEX_FILE=foreign, **extra)
            arm(label, "ARM-PASS",
                lambda: build_arm_result(rc == 1 and "render NOT staged" in out and "other-index" in out
                                         and read_porcelain() == before
                                         and pathlib.Path(foreign).read_bytes() == held, rc, out))
        rc, out = run_write_staged(t, GIT_INDEX_FILE=os.path.join(t, ".git", "index"))
        arm("TOOL-aTrimmedWait-3 AC3 — the repository's own index under an absolute path proceeds", "ARM-PASS",
            lambda: build_arm_result(rc == 0 and f"build-index: staged {readme}" in out, rc, out))
        for rel, conf_text, declines in (("memory/notes.md", on, True), ("src/x.sh", on, False),
                                         ("src/x.sh", on + 'LIVE_LANDED_UNCLOSED="1"\n', True)):
            write_staged_change(conf_text)
            run("git", "add", ".memory-tree.conf", cwd=t)
            write_text(os.path.join(t, rel), read_text(os.path.join(t, rel)) + "edit\n")
            before = read_porcelain()
            rc, out = run_write_staged(t)
            ok = (rc == 1 and rel in out and read_porcelain() == before) if declines else rc == 0
            arm(f"TOOL-aTrimmedWait-3 AC4 — an unstaged {rel} {'declines' if declines else 'proceeds'}"
                f"{' under LIVE_LANDED_UNCLOSED=1' if 'LIVE_LANDED' in conf_text else ''}", "ARM-PASS",
                lambda: build_arm_result(ok, rc, out))
        # TOOL-aTrimmedWait-8 AC2 — an empty index.lock with GIT_INDEX_FILE unset: `check_staged_write`
        # reads the index and passes, and `git add` refuses. The lock goes before any later git command.
        write_staged_change()
        lock = os.path.join(t, ".git", "index.lock")
        before = read_porcelain()
        open(lock, "w", encoding="utf-8").close()
        rc, out = run_write_staged(t)
        os.remove(lock)
        ok = (rc == 1 and "git add refused the rendered artifacts" in out and read_porcelain() == before
              and read_text(os.path.join(t, readme)) == run("git", "show", f"HEAD:{readme}", cwd=t))
        arm("TOOL-aTrimmedWait-8 AC2 — a refused git add puts back every file the mode wrote", "ARM-PASS",
            lambda: build_arm_result(ok, rc, out))
        # AC7 — the index's own `.lock`, which `git commit -a` hands the hook, and a relative path.
        write_staged_change()
        shutil.copyfile(os.path.join(t, ".git", "index"), lock)
        rc, out = run_write_staged(t, GIT_INDEX_FILE=lock)
        os.remove(lock)
        arm("TOOL-aTrimmedWait-8 AC7 — GIT_INDEX_FILE naming the index's .lock proceeds", "ARM-PASS",
            lambda: build_arm_result(rc == 0 and f"build-index: staged {readme}" in out, rc, out))
        write_staged_change()
        rc, out = run_write_staged(t, GIT_INDEX_FILE=".git/index")
        arm("TOOL-aTrimmedWait-8 AC7 — a relative GIT_INDEX_FILE naming the own index proceeds", "ARM-PASS",
            lambda: build_arm_result(rc == 0 and f"build-index: staged {readme}" in out, rc, out))
        # AC5 — a committed month shard no record renders into is an orphan, and its removal is staged.
        run("git", "reset", "-q", "--hard", cwd=t)
        shard = "memory/ledger/2020-01.md"
        write_text(os.path.join(t, shard), "stale\n")
        run("git", "add", "--", shard, cwd=t)
        run("git", "commit", "-q", "-m", "orphan", "--no-verify", cwd=t)
        write_staged_change()
        rc, out = run_write_staged(t)
        removed = run("git", "diff", "--cached", "--name-only", "--diff-filter=D", cwd=t).split("\n")
        ok = (rc == 0 and f"build-index: staged {shard}" in out and shard in removed
              and not os.path.exists(os.path.join(t, shard)))
        arm("TOOL-aTrimmedWait-8 AC5 — an orphaned ledger shard's removal is staged", "ARM-PASS",
            lambda: build_arm_result(ok, rc, f"removed={removed} {out}"))
        run("git", "reset", "-q", "--hard", "HEAD~1", cwd=t)
        # `<d>`: the same tree built through the design factory, its view armed, rendered and committed.
        d = os.path.join(base, "sd"); os.makedirs(d)
        _texts, record_rel, view_rel, sha = _build_design_fixture(d)
        on_d = (_render_fixture_conf() + f'DESIGN_RECORD="{record_rel}"\nDESIGN_BASELINE="{sha}"\n'
                f'DESIGN_VIEW="{view_rel}"\nDESIGN_NODES="memory/design/nodes.py"\n')
        write_text(os.path.join(d, ".memory-tree.conf"), on_d)
        write_text(os.path.join(d, policy_rel), policy_on)
        run(sys.executable, gbi, "--write", cwd=d)
        run("git", "add", "-A", cwd=d)
        run("git", "commit", "-q", "-m", "rendered", "--no-verify", cwd=d)
        view_path, readme_d = os.path.join(d, view_rel), os.path.join(d, readme)
        # AC1 — a view that cannot be rendered is declined before the first write.
        write_staged_change(on_d.replace(sha, "0" * 40), d)
        run("git", "add", ".memory-tree.conf", cwd=d)
        before = read_porcelain(d)
        rc, out = run_write_staged(d)
        ok = (rc == 1 and "build-index: render NOT staged — as-built view — DESIGN_BASELINE" in out
              and read_porcelain(d) == before)
        arm("TOOL-aTrimmedWait-8 AC1 — the view refusal declines and writes nothing", "ARM-PASS",
            lambda: build_arm_result(ok, rc, out))
        # AC3 — `plan()` raises over a staged alias pair, `parents: nope` beside `depends-on: nope`, after
        # the moved view was written. A slug naming no folder is pending since TOOL-dTotalRecall-6, so
        # the pair is the refusal `plan()` still raises from a README alone.
        alias_pair = "streams: arch\nparents: nope\ndepends-on: nope"
        write_staged_change(on_d, d)
        write_text(view_path, read_text(view_path).replace("first. | baseline", "first, quietly. | baseline"))
        write_text(readme_d, read_text(readme_d).replace("streams: arch", alias_pair))
        run("git", "add", "--", view_rel, readme, cwd=d)
        before, view_before = read_porcelain(d), pathlib.Path(view_path).read_bytes()
        rc, out = run_write_staged(d)
        ok = (rc == 1 and "carries both parents: and depends-on:" in out and read_porcelain(d) == before
              and pathlib.Path(view_path).read_bytes() == view_before)
        arm("TOOL-aTrimmedWait-8 AC3 — a plan() refusal puts the hand-edited view back", "ARM-PASS",
            lambda: build_arm_result(ok, rc, out))
        write_staged_change(on_d, d)
        write_text(readme_d, read_text(readme_d).replace("streams: arch", alias_pair))
        run("git", "add", "--", readme, cwd=d)
        run("git", "rm", "-q", "--", view_rel, cwd=d)
        before = read_porcelain(d)
        rc, out = run_write_staged(d)
        ok = (rc == 1 and "carries both parents: and depends-on:" in out and read_porcelain(d) == before
              and not os.path.exists(view_path))
        arm("TOOL-aTrimmedWait-8 AC3 — a plan() refusal removes the view the run created", "ARM-PASS",
            lambda: build_arm_result(ok, rc, out))

        # TOOL-aProppedDoor's closing review, round 2, items 2 and 9 — the real `--write --blobs`, whose lines the
        # unattended driver parses. RED with either loop's `print_rendered` taken out, and, for the second arm, with the
        # lines printed after the last write.
        def read_rendered():
            """(exit, {path: blob} of the lines in the one form the driver parses, the other `rendered` lines)."""
            p = subprocess.run([sys.executable, gbi, "--write", "--blobs"], cwd=d, capture_output=True, text=True,
                               encoding="utf-8", env=_build_git_env())
            lines = [ln for ln in p.stdout.splitlines() if ln.startswith("build-index: rendered")]
            hits = [re.fullmatch(r"build-index: rendered ([0-9a-f]{40}|[0-9a-f]{64}|-) (\S.*)", ln) for ln in lines]
            return p.returncode, {m[2]: m[1] for m in hits if m}, [ln for ln, m in zip(lines, hits) if not m]

        def read_moved():
            """{path: the blob git gives the bytes it holds now, `-` where it is gone}, of each path git shows changed."""
            moved = [ln[3:] for ln in run("git", "status", "--porcelain", "-uall", cwd=d).split("\n") if ln]
            return {rel: run("git", "hash-object", "--no-filters", "--", rel, cwd=d).strip()
                    if os.path.isfile(os.path.join(d, rel)) else "-" for rel in moved}

        run("git", "reset", "-q", "--hard", cwd=d)
        write_text(view_path, read_text(view_path).replace("first. | baseline", "first, quietly. | baseline"))
        write_text(os.path.join(d, "memory/LIVE.md"), "stale\n")
        write_text(os.path.join(d, shard), "stale\n")
        run("git", "add", "-A", cwd=d)
        run("git", "commit", "-q", "-m", "stale", "--no-verify", cwd=d)
        got, want = read_rendered(), read_moved()
        arm("TOOL-aProppedDoor-2 — --write --blobs names each path git then shows changed, from both write loops and the "
            "orphan removal, by the blob git gives its bytes", "ARM-PASS", lambda: build_arm_result(
                got == (0, want, []) and want.get(shard) == "-" and {view_rel, "memory/LIVE.md"} <= set(want), got[0],
                f"printed={got[1:]} git={want}"))
        run("git", "reset", "-q", "--hard", cwd=d)
        write_text(readme_d, read_text(readme_d).replace("streams: arch", alias_pair))
        run("git", "add", "--", readme, cwd=d)
        run("git", "commit", "-q", "-m", "a README plan() refuses", "--no-verify", cwd=d)
        got, want = read_rendered(), read_moved()
        arm("TOOL-aProppedDoor-2 — a render plan() refuses has named the view it wrote", "ARM-PASS",
            lambda: build_arm_result(got[0] != 0 and got[1:] == (want, []) and list(want) == [view_rel], got[0],
                                     f"printed={got[1:]} git={want}"))
        run("git", "reset", "-q", "--hard", "HEAD~2", cwd=d)
        # AC4 — the guarded decline over a moved view: an authored row in the ARCH family's view.
        run("git", "reset", "-q", "--hard", cwd=d)
        on_d4 = on_d + 'BACKLOG_MODE="builds"\nASK_CUTOFF="2099-01-01"\n'
        write_text(os.path.join(d, ".memory-tree.conf"), on_d4)
        run(sys.executable, gbi, "--write", cwd=d)
        run("git", "add", "-A", cwd=d)
        run("git", "commit", "-q", "-m", "views", "--no-verify", cwd=d)
        arch = "memory/backlog/ARCH.md"
        write_staged_change(on_d4, d)
        write_text(os.path.join(d, arch), read_text(os.path.join(d, arch)) + "- ARCH-tOne-9 an authored row\n")
        write_text(view_path, read_text(view_path).replace("first. | baseline", "first, quietly. | baseline"))
        run("git", "add", "--", arch, view_rel, cwd=d)
        before, view_before = read_porcelain(d), pathlib.Path(view_path).read_bytes()
        rc, out = run_write_staged(d)
        ok = (rc == 1 and f"render NOT staged — the data-loss guard holds {arch}" in out
              and read_porcelain(d) == before and pathlib.Path(view_path).read_bytes() == view_before)
        arm("TOOL-aTrimmedWait-8 AC4 — the guarded decline puts the moved view back", "ARM-PASS",
            lambda: build_arm_result(ok, rc, out))
        run("git", "reset", "-q", "--hard", cwd=d)
        run("git", "reset", "-q", "--hard", cwd=t)


def test_write_moved(arm) -> None:
    """TOOL-aTrimmedWait-4's arms: plain `--write` writes only the artifacts whose bytes moved. The fixture
    is the spec's §6, a rendered and committed `_fixture`; a second render, a CRLF build README and a
    status flip are staged in turn. Every file's mtime is first set to a fixed past value, so any write
    moves it on a filesystem of any mtime resolution. Each arm reads `ARM-PASS` or `ARM-MISS`."""
    gbi = os.path.abspath(__file__)
    old = 1_000_000_000 * 10**9

    def run_write(t):
        p = subprocess.run([sys.executable, gbi, "--write"], cwd=t, capture_output=True, text=True,
                           encoding="utf-8", env=_build_git_env())
        return p.returncode, p.stdout + p.stderr

    def read_porcelain(t):
        return sorted(ln[3:] for ln in run("git", "status", "--porcelain", "-uall", cwd=t).split("\n") if ln)

    def derive_touched(t, paths):
        # Every path's mtime pinned to `old`, then the write; the paths whose mtime is no longer `old`.
        for p in paths:
            os.utime(os.path.join(t, p), ns=(old, old))
        rc, out = run_write(t)
        touched = set()
        for p in set(paths) | set(read_porcelain(t)):
            fp = os.path.join(t, p)
            if not os.path.isfile(fp) or os.stat(fp).st_mtime_ns != old:
                touched.add(p)
        return rc, out, touched

    with tempfile.TemporaryDirectory() as base:
        t = os.path.join(base, "wm"); os.makedirs(t)
        _fixture(t)
        run(sys.executable, gbi, "--write", cwd=t)
        run("git", "add", "-A", cwd=t)
        run("git", "commit", "-q", "-m", "rendered", "--no-verify", cwd=t)
        tracked = [p for p in run("git", "ls-files", cwd=t).split("\n") if p]
        rc, out, touched = derive_touched(t, tracked)
        ok = rc == 0 and bool(re.search(r"wrote 0 artifact\(s\), [1-9]\d* unchanged", out)) and not touched
        got1 = f"{'ARM-PASS' if ok else 'ARM-MISS'} rc={rc} touched={sorted(touched)} {out}"
        arm("TOOL-aTrimmedWait-4 AC1 — a second --write writes nothing, counts the rest unchanged, and "
            "moves no mtime", "ARM-PASS", lambda: got1)
        readme = "memory/builds/tOne/README.md"
        rp = os.path.join(t, readme)
        lf = pathlib.Path(rp).read_bytes()
        pathlib.Path(rp).write_bytes(lf.replace(b"\n", b"\r\n"))
        rc, out = run_write(t)
        after = pathlib.Path(rp).read_bytes()
        ok = rc == 0 and after == lf and b"\r\n" not in after and "wrote 1 artifact(s)" in out
        got3 = f"{'ARM-PASS' if ok else 'ARM-MISS'} rc={rc} {out}"
        arm("TOOL-aTrimmedWait-4 AC3 — a CRLF build README is rewritten to the render's LF bytes", "ARM-PASS",
            lambda: got3)
        spec = "memory/builds/tOne/spec/2026-08-01-spec-tOne-1.md"
        sp = os.path.join(t, spec)
        write_text(sp, read_text(sp).replace("INPROGRESS", "DEFERRED"))
        rc, out, touched = derive_touched(t, [p for p in tracked if p != spec])
        porcelain = set(read_porcelain(t))
        check_rc = subprocess.run([sys.executable, gbi, "--check"], cwd=t, capture_output=True,
                                  env=_build_git_env()).returncode
        ok = rc == 0 and touched == porcelain and spec in porcelain and len(porcelain) > 1 and check_rc == 0
        got2 = (f"{'ARM-PASS' if ok else 'ARM-MISS'} rc={rc} check={check_rc} touched={sorted(touched)} "
                f"porcelain={sorted(porcelain)} {out}")
        arm("TOOL-aTrimmedWait-4 AC2 — after a status flip the moved mtimes are the spec plus the rendered "
            "paths git reports, and --check exits 0", "ARM-PASS", lambda: got2)


def test_coverage_region(arm) -> None:
    """TOOL-dTrueNorth-3's arms: the `build-coverage` region and `--check-coverage`, over a fixture tree
    whose conf arms SPEC_CARRIES_CUTOFF over a design of its own.

    MODULE-LEVEL, as `test_staged_render` is. Two chain builds — dAlpha, whose two specs carry both its
    clauses and its one owned node, one of them derived from a decision, and dBeta, thirty clauses with
    no backticked name and no spec, so its lists wrap — and tOne, which the view does not name. The
    checker is the one in this kit directory's parent, the reader the generator really loads; the
    view, the record at the fixture's baseline and the deriver are the fixture's own. Every plant is
    undone before the next arm reads the tree. With no checker beside the kit the arms skip aloud.
    """
    if not os.path.isfile(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                       CARRIES_CHECKER)):
        print(f"arm skip  TOOL-dTrueNorth-3 — no {CARRIES_CHECKER} in this kit directory's parent, so the "
              f"coverage arms have no join to read")
        return
    cut = "2026-09-02"
    alpha = {"cl-dAlpha-0001": "The reader takes `alpha-one` first.", "cl-dAlpha-0002": "The run writes `alpha-two`."}
    beta = {"cl-dBeta-%04d" % k: "Beta clause number %d." % k for k in range(1, 31)}
    pins = {cid: hashlib.sha256(text.encode("utf-8")).hexdigest()[:8] for cid, text in alpha.items()}
    mo, mc = next((o, c) for n, o, c in GEN_REGIONS if n == "build-coverage")
    # The view at a dated record name, so its head has the two names it derives (TOOL-dTrueNorth-27 S7).
    view_rel = f"memory/design/{cut}-build-ARCH-dAlpha-1-as-built.md"
    keys = (f'DESIGN_RECORD="memory/design/record.md"\nDESIGN_VIEW="{view_rel}"\n'
            'DESIGN_NODES="memory/design/nodes.py"\n')
    with tempfile.TemporaryDirectory() as base:
        t = os.path.join(base, "coverage"); os.makedirs(t)
        # `main`, because the policy the join is graded by is read at the landed revision (TOOL-dIndexedDesign-16)
        run("git", "init", "-q", "--template=", "-b", "main", ".", cwd=t)
        conf_path = os.path.join(t, ".memory-tree.conf")
        view = os.path.join(t, *view_rel.split("/"))
        s1 = os.path.join(t, "memory", "builds", "dAlpha", "spec", f"{cut}-spec-dAlpha-1.md")
        readme = {s: os.path.join(t, "memory", "builds", s, "README.md") for s in ("dAlpha", "dBeta", "tOne")}

        def write_view(extra=""):
            write_text(view, "# the view\n\n| Build | Clause | Text | Since |\n|---|---|---|---|\n" + "".join(
                f"| {b} | `{cid}` | {text} | baseline |\n" for b, cl in (("dAlpha", alpha), ("dBeta", beta))
                for cid, text in cl.items()) + extra)

        def write_alpha(status):
            write_text(s1, f"# ARCH-dAlpha-1 — a unit\n\n**Status:** {status} · rev-1 · {cut} · node a · Tier-2 · "
                           f"base 0123abcd\n\n" + "".join(f"**Carries:** {cid}@{pins[cid]} whole\n" for cid in alpha)
                       + "**Carries:** node:item.alpha-node\n\nIt reads `alpha-one` and writes `alpha-two`.\n")

        def write_conf(cutoff, baseline, view_key=view_rel):
            write_text(conf_path, _render_fixture_conf() + f'SPEC_CARRIES_CUTOFF="{cutoff}"\n'
                       + keys.replace(view_rel, view_key) + f'DESIGN_BASELINE="{baseline}"\n')
            return load_conf(t)

        write_text(os.path.join(t, "memory", STALE_HEADER_WAIVER), "# empty\n")
        for slug in readme:
            fm = ["---", f"slug: {slug}", "node: a", f"opened: {cut}", "streams: arch", "roster: ARCH",
                  f"ids: ARCH-{slug}-1"] + (["status: OPEN"] if slug == "dBeta" else []) + ["---"]
            write_text(readme[slug], "\n".join(fm + ["", f"# {slug}", "", MARK_OPEN, MARK_CLOSE]) + "\n")
        write_text(os.path.join(t, "memory", "builds", "tOne", "spec", f"{cut}-spec-tOne-1.md"),
                   f"# ARCH-tOne-1 — a unit\n\n**Status:** OPEN · rev-1 · {cut} · node a · Tier-2 · base 0123abcd\n")
        write_alpha("INPROGRESS")
        write_text(os.path.join(t, "memory", "builds", "dAlpha", "spec", f"{cut}-spec-dAlpha-2.md"),
                   f"# ARCH-dAlpha-2 — a unit\n\n**Status:** OPEN · rev-1 · {cut} · node a · Tier-2 · "
                   f"base 0123abcd\n\n**Derived:** ARCH-dAlpha-1\n")
        write_view()
        # TOOL-dTrueNorth-6 — the record holds the `[chain]` the view's rows are, and its working tree's
        # Baseline: line names the pin, because with the design keys declared --write renders DESIGN_VIEW
        # from the record at DESIGN_BASELINE and --check compares the file with that render.
        record = os.path.join(t, "memory", "design", "record.md")
        record_text = ("# a design record\n\n**Serves:** research ARCH-dAlpha-1\n\n## [chain]\n\n"  # census: kept cause-writer fixture: a record head its fixture plants
                       "| Build | Node | Owner | Clauses | Note |\n|---|---|---|---|---|\n"
                       + "".join(f"| {b} | a | b | " + "; ".join(f"{text} `{cid}`" for cid, text in cl.items())
                                 + " | c |\n" for b, cl in (("dAlpha", alpha), ("dBeta", beta)))
                       + "\n## [clause-ids]\n\n")
        write_text(record, record_text + "Retired: `cl-dAlpha-0009`\n")
        write_text(os.path.join(t, "memory", "design", "nodes.py"), 'OWNED = ("item",)\n\n\ndef derive():\n    '
                   'return None, {"item": [{"key": "alpha-node", "rels": [("owner", ["dAlpha"])]}]}\n')
        conf_off = write_conf("", "0" * 40)
        run("git", "add", "-A", cwd=t)
        run("git", "commit", "-q", "-m", "design", "--no-verify", cwd=t)
        sha = run("git", "rev-parse", "HEAD", cwd=t).strip()
        write_text(record, record_text + f"Baseline: `{sha}`\n\nRetired: `cl-dAlpha-0009`\n")
        conf_off = write_conf("", sha)
        # AC5 — blank, a tree with no pair gains none: the key decides creation before anything resolves.
        cmd_write(t, conf_off)
        arm("TOOL-dTrueNorth-3 AC5 — with SPEC_CARRIES_CUTOFF blank, --write gives no README the pair", "0",
            lambda: str(sum(mo in read_text(p) for p in readme.values())))
        run("git", "add", "-A", cwd=t)
        run("git", "commit", "-q", "-m", "rendered off", "--no-verify", cwd=t)
        before = {s: read_text(p) for s, p in readme.items()}
        conf_on = write_conf(cut, sha)
        cmd_write(t, conf_on)
        # AC1 — the chain READMEs gain the pair DIRECTLY after the index region, a blank line between,
        # and nothing outside it moves; the README the view does not name is untouched.
        for slug in ("dAlpha", "dBeta"):
            ls = read_text(readme[slug]).split("\n")
            o, c = _marker_index(ls, mo), _marker_index(ls, mc)
            arm(f"TOOL-dTrueNorth-3 AC1 — {slug}'s README gains the pair right after the index close and "
                f"nothing else moves", "True",
                lambda: str(o is not None and c is not None and ls[o - 2] == MARK_CLOSE and ls[o - 1] == ""
                            and "\n".join(ls[:o - 1] + ls[c + 1:]) == before[slug]))
        arm("TOOL-dTrueNorth-3 AC1 — a README the view's Build column does not name gains no pair", "True",
            lambda: str(read_text(readme["tOne"]) == before["tOne"]))
        alpha_r = read_text(readme["dAlpha"])
        arm("TOOL-dTrueNorth-3 S3 — the region opens with the counts line naming build, clause, node, spec "
            "and cutoff", f"Coverage of dAlpha's 2 clause(s) and 1 owned node(s), over 2 spec(s) at or after "
                          f"SPEC_CARRIES_CUTOFF {cut}:", lambda: alpha_r)
        arm("TOOL-dTrueNorth-3 S3 — every field renders, an empty one as none", "True", lambda: str(all(
            f in alpha_r for f in ("- carried whole: 2\n", "- carried in parts: 0 (none)\n",
                                   "- moved, retired or deferred: none\n", "- uncarried: 0 (none)\n",
                                   "- stale: 0 (none)\n", "- ambiguous: 0 (none)\n",
                                   "- owned nodes no spec names: none\n",
                                   f"- specs derived from no clause: `spec/{cut}-spec-dAlpha-2.md` (ARCH-dAlpha-1)\n",
                                   "- clauses the token arm cannot see: none\n"))))
        # AC3 — a build with no spec: every clause uncarried, listed, and no line past 300.
        beta_r = read_text(readme["dBeta"])
        _bl = beta_r.split("\n")
        _region = _bl[_marker_index(_bl, mo):_marker_index(_bl, mc) + 1]
        _unc = " ".join(x.strip() for x in "\n".join(_region).split("- uncarried: ", 1)[1].split("\n- ", 1)[0].split("\n"))
        arm("TOOL-dTrueNorth-3 AC3 — a chain build with no spec reads over 0 spec(s)", "over 0 spec(s)", lambda: beta_r)
        arm("TOOL-dTrueNorth-3 AC3 — its uncarried field counts and lists every clause the view gives it", "True",
            lambda: str(_unc == "30 (" + ", ".join(beta) + ")"))
        arm("TOOL-dTrueNorth-3 AC3 — the long lists wrap onto two-space lines, none past 300", "True",
            lambda: str(max(len(x) for x in _region) <= 300 and sum(x.startswith("  cl-dBeta-") for x in _region) >= 2))
        # AC4 — fresh render is clean; a hand edit and a chain README with no pair are each named.
        arm("TOOL-dTrueNorth-3 AC4 — --check after --write is clean", "rc=0",
            lambda: f"rc={_read_mode(cmd_check, t, conf_on)[0]}")
        write_text(readme["dAlpha"], alpha_r.replace("- carried whole: 2", "- carried whole: 3"))
        arm("TOOL-dTrueNorth-3 AC4 — one hand-edited byte in the region reds --check naming that README",
            "memory/builds/dAlpha/README.md (stale", lambda: _read_mode(cmd_check, t, conf_on)[1])
        write_text(readme["dAlpha"], alpha_r)
        _ls = beta_r.split("\n")
        write_text(readme["dBeta"], "\n".join(_ls[:_marker_index(_ls, mo) - 1] + _ls[_marker_index(_ls, mc) + 1:]))
        arm("TOOL-dTrueNorth-3 AC4 — a chain README with no pair is refused, naming it and --write", "True",
            lambda: str((lambda r: r[0] == 1 and "memory/builds/dBeta/README.md is a chain build's README with no"
                         in r[1] and "gen_build_index.py --write" in r[1])(_read_mode(cmd_check, t, conf_on))))
        write_text(readme["dBeta"], beta_r)
        write_text(readme["tOne"], before["tOne"] + "\n" + mo + "\n" + mc + "\n")
        arm("TOOL-dTrueNorth-3 S4 — a README the view does not name that holds a pair is refused by --check",
            "memory/builds/tOne/README.md holds a", lambda: _read_mode(cmd_check, t, conf_on)[1])
        arm("TOOL-dTrueNorth-3 S4 — and by --write, which writes nothing", "rc=1",
            lambda: f"rc={_read_mode(cmd_write, t, conf_on)[0]}")
        write_text(readme["tOne"], before["tOne"])
        # AC8 — the refusal reads the same value: clean is 0, a planted uncarried clause stops the
        # INPROGRESS spec, the spec at OPEN is not read, and the region shows the plant.
        arm("TOOL-dTrueNorth-3 AC8 — --check-coverage over a clean chain build at INPROGRESS exits 0", "rc=0",
            lambda: "rc=%s" % _read_mode(cmd_check_coverage, t, conf_on)[0])
        write_view("| dAlpha | `cl-dAlpha-0003` | A planted clause. | baseline |\n")
        arm("TOOL-dTrueNorth-3 AC8 — a planted uncarried clause refuses the INPROGRESS spec, naming it and the "
            "finding", f"rc=1 build-index: coverage — memory/builds/dAlpha/spec/{cut}-spec-dAlpha-1.md is "
                       f"INPROGRESS while dAlpha's coverage is red: uncarried cl-dAlpha-0003\n",
            lambda: "rc=%s %s" % _read_mode(cmd_check_coverage, t, conf_on))
        write_alpha("OPEN")
        arm("TOOL-dTrueNorth-3 AC7 — the same plant with every dAlpha spec OPEN is not refused", "rc=0",
            lambda: "rc=%s" % _read_mode(cmd_check_coverage, t, conf_on)[0])
        arm("TOOL-dTrueNorth-3 AC7 — and the region's uncarried field reads the plant", "- uncarried: 1 (cl-dAlpha-0003)\n",
            lambda: plan(t, conf_on)[0]["memory/builds/dAlpha/README.md"])
        write_alpha("INPROGRESS")
        write_view()
        # The line's spelling is TOOL-dTrueNorth-20 S3's, which the contract clause's expect matches.
        arm("TOOL-dTrueNorth-3 AC8 — a blank key exits 0 on one line naming it", "rc=0 build-index: coverage off — "
            "SPEC_CARRIES_CUTOFF is blank\n", lambda: "rc=%s %s" % _read_mode(cmd_check_coverage, t, conf_off))
        write_conf(cut, sha, "memory/design/no-such-view.md")
        _cli = subprocess.run([sys.executable, os.path.abspath(__file__), "--check-coverage"], cwd=t,
                              capture_output=True, text=True, encoding="utf-8", errors="replace",
                              env=_build_git_env())
        arm("TOOL-dTrueNorth-3 AC8 — a DESIGN_VIEW naming a missing file exits 2 naming the key", "rc=2 True",
            lambda: f"rc={_cli.returncode} {'DESIGN_VIEW names memory/design/no-such-view.md' in _cli.stdout}")
        write_conf(cut, sha)

        # TOOL-dIndexedDesign-16 AC3 AC4 AC11 AC12 — the policy over the same join: check 29's verb, the exit
        # reading and the region. RED staged at the close by a dropped clause passing under `refuse`.
        def write_policy(text):
            write_text(os.path.join(t, ".governance", "policy.toml"), text)
            run("git", "add", "-A", cwd=t)
            run("git", "commit", "-q", "--allow-empty", "-m", "policy", "--no-verify", cwd=t)

        def write_lens(rev, verdict="CLEAN", kind="coverage-lens", tail=""):
            for n in (1, 2):
                write_text(os.path.join(t, "memory", "builds", "dAlpha", "reviews",
                                        f"{cut}-review-ARCH-dAlpha-{n}-lens.md"),
                           f"## Verdict: {verdict}\n\n**Serves:** {kind} ARCH-dAlpha-{n}@rev-{rev}\n"  # census: kept cause-writer fixture: a record head its fixture plants
                           f"**Caused-by:** ARCH-dAlpha-{n}\n{tail}")
            run("git", "add", "-A", cwd=t)

        def read_exit(unit=None):
            rc, said = _read_mode(cmd_design_exit, t, conf_on, "dAlpha", unit)
            return f"rc={rc} " + " | ".join(ln[len("design-exit: "):] for ln in said.splitlines()[1:])

        lens_none = "lens ARCH-dAlpha-1@rev-1 · none | lens ARCH-dAlpha-2@rev-1 · none"
        stale_spec = f"memory/builds/dAlpha/spec/{cut}-spec-dAlpha-1.md"
        arm("TOOL-dIndexedDesign-16 AC11 — every-exit owes a reading per unit, and none refuses", f"rc=1 {lens_none}",
            read_exit)
        write_lens(1)
        arm("TOOL-dIndexedDesign-16 AC4 — a clean build whose units each hold a current reading exits 0", "rc=0 END",
            lambda: read_exit() + "END")
        write_view("| dAlpha | `cl-dAlpha-0003` | A planted clause. | baseline |\n")
        arm("TOOL-dIndexedDesign-16 AC4 — a dropped clause refuses the exit, named on a build line",
            "rc=1 build · uncarried cl-dAlpha-0003 END", lambda: read_exit() + " END")
        arm("TOOL-dIndexedDesign-16 S5 — --unit leaves the build's own line out", "rc=0 END",
            lambda: read_exit("ARCH-dAlpha-1") + "END")
        write_view()
        write_alpha("INPROGRESS")
        write_text(s1, read_text(s1).replace(pins["cl-dAlpha-0001"], "deadbeef"))
        arm("TOOL-dIndexedDesign-16 AC4 — a stale pin is its spec's line", f"rc=1 spec {stale_spec} · stale cl-dAlpha-0001 END",
            lambda: read_exit() + " END")
        cmd_write(t, conf_on)
        arm("TOOL-dIndexedDesign-16 AC12 — the region heads with the policy and names the stale spec's unit", "True",
            lambda: str(f"{mo}\n\ndesign.coverage refuse\n\nCoverage of dAlpha's" in read_text(readme["dAlpha"])
                        and "- uncarried units: ARCH-dAlpha-1\n" in read_text(readme["dAlpha"])
                        and "- uncarried units: none\n" in read_text(readme["dBeta"])))
        write_policy('design.coverage = "warn"\n')
        arm("TOOL-dIndexedDesign-16 AC3 — under warn check 29's verb prints each finding and exits 0",
            "rc=0 build-index: coverage WARN — dAlpha · stale cl-dAlpha-0001 — pins cl-dAlpha-0001@deadbeef",
            lambda: "rc=%s %s" % _read_mode(cmd_check_coverage, t, conf_on))
        arm("TOOL-dIndexedDesign-16 S5 — under warn the exit prints its lines and exits 0",
            f"rc=0 spec {stale_spec} · stale cl-dAlpha-0001 END", lambda: read_exit() + " END")
        write_policy('design.coverage = "off"\n')
        arm("TOOL-dIndexedDesign-16 AC3 — under off it reads nothing and says so",
            "rc=0 build-index: coverage off — design.coverage is off\n",
            lambda: "rc=%s %s" % _read_mode(cmd_check_coverage, t, conf_on))
        arm("TOOL-dIndexedDesign-16 S10 — and the region says so", "design.coverage off\n\n*Coverage is not read: design.coverage is off.*",
            lambda: plan(t, conf_on)[0]["memory/builds/dAlpha/README.md"])
        write_alpha("INPROGRESS")
        write_policy("")
        write_lens(1, "BLOCKED")
        arm("TOOL-dIndexedDesign-16 AC11 — a reading whose verdict is BLOCKED clears nothing",
            "rc=1 lens ARCH-dAlpha-1@rev-1 · blocked | lens ARCH-dAlpha-2@rev-1 · blocked", read_exit)
        write_lens(1)
        write_text(s1, read_text(s1).replace("rev-1", "rev-3"))
        arm("TOOL-dIndexedDesign-16 AC11 — a reading below the header revision reads past it",
            "rc=1 lens ARCH-dAlpha-1@rev-3 · past 1 END", lambda: read_exit() + " END")
        write_alpha("INPROGRESS")
        shape = ("review-shape kind=spec-audit round=1 intensity=full coverage=%s at=synth raw=0 confirmed=0 refuted=0 "
                 "merged=0 unverified=0 blocker=0 high=0 medium=0 low=0 agents=6 out-tokens=unknown\n")
        write_lens(1, kind="spec-audit", tail=shape % "with")
        arm("TOOL-dIndexedDesign-16 S9 — a spec audit that read coverage is a reading", "rc=0 END",
            lambda: read_exit() + "END")
        write_lens(1, kind="spec-audit", tail=shape % "skip")
        arm("TOOL-dIndexedDesign-16 S9 — and one that did not is none", f"rc=1 {lens_none}", read_exit)
        # TOOL-dIndexedDesign-46, the closing review's M5 — a BLOCKED audit is of the units its blockers name, and a unit it
        # does not name reads covered. RED with `named` left None, which holds both, and with every `**Specs:**` line taken
        # for a blocker's, which holds the second.
        reviews = os.path.join(t, "memory", "builds", "dAlpha", "reviews")

        b1_head = "### B1. A high clause contradicts a low one"
        b1 = f"{b1_head}\n\n**Specs:** ARCH-dAlpha-1\n"

        def render_audit(blockers, items=b1):
            """A BLOCKED audit of both units whose blocker section holds `items`, by default one that names the first unit,
            its tally `blockers`, or no review-shape line under None."""
            return ("## Verdict: BLOCKED\n\n**Serves:** spec-audit ARCH-dAlpha-1@rev-1 ARCH-dAlpha-2@rev-1\n"  # census: kept cause-writer fixture: a record head its fixture plants
                    f"**Caused-by:** ARCH-dAlpha-1\n\n## BLOCKER\n\n{items}\n"
                    "## HIGH\n\n### H1. A blocker reworded\n\n**Specs:** ARCH-dAlpha-2\n\n"
                    + ("" if blockers is None else (shape % "with").replace("blocker=0", f"blocker={blockers}")))

        def write_audit(blockers, *more, items=b1):
            """`render_audit`'s record, and each of `more`, a `(name, text)` pair, beside it."""
            shutil.rmtree(reviews)
            for name, body in (("audit", render_audit(blockers, items)), *more):
                write_text(os.path.join(reviews, f"{cut}-review-ARCH-dAlpha-1-{name}.md"), body)
            run("git", "add", "-A", cwd=t)

        write_audit(1)
        arm("TOOL-dIndexedDesign-46 M5 — a BLOCKED audit holds the unit its blocker names and covers the other",
            "rc=1 lens ARCH-dAlpha-1@rev-1 · blocked END", lambda: read_exit() + " END")
        # TOOL-dIndexedDesign-16, the closing review's round 2 — H1 and M1 are what `read_blocked_units` cannot tell apart,
        # and M2 that the hand-off's reader answers as the exit's does. Every case runs over the function, which costs no
        # git call, and the ones marked run through both readers too. RED on the readers before them: a token that did not
        # read, or a line past the first, released the second unit, a merged item held it, and `--audit-pins` held both.
        def read_both():
            rc, said = _read_mode(cmd_audit_pins, t, conf_on, "dAlpha")
            return f"{read_exit()} / rc={rc} " + " | ".join(ln.replace("\t", " ") for ln in said.splitlines()) + " END"

        def render_both(*held):
            """What `read_both` answers where the audit holds `held`, the numbers of the two units."""
            lens = " | ".join(f"lens ARCH-dAlpha-{n}@rev-1 · blocked" for n in held)
            pins = " | ".join(f"ARCH-dAlpha-{n} 1 {'blocked' if n in held else 'current'}" for n in (1, 2))
            return f"rc=1 {lens} / rc=0 {pins} END"

        b2 = "\n### B2. A second one (id 2)\n\n"
        for joint, what, count, items, held in (
                (True, "a blocker naming one of two units holds that one alone", 1, b1, (1,)),
                (True, "one item over two findings holds the unit it names", 2, b1.replace("low one", "low one (ids 1, 2)"), (1,)),
                (False, "two items each naming a unit hold both", 2, b1 + b2 + "**Specs:** ARCH-dAlpha-2\n", (1, 2)),
                (False, "a wrapped line names every unit of it", 1, f"{b1_head}\n\n**Specs:** ARCH-dAlpha-1,\nARCH-dAlpha-2\n", (1, 2)),
                (False, "an item part's own line adds its unit", 1, b1 + "\n#### Beside it\n\n**Specs:** ARCH-dAlpha-2\n", (1, 2)),
                (True, "an id pinned to a revision holds every unit", 1, b1.replace("-1\n", "-1@rev-1\n"), (1, 2)),
                (False, "an id with a mark after it holds every unit", 1, b1.replace("-1\n", "-1;\n"), (1, 2)),
                (False, "the word none holds every unit", 1, b1.replace("ARCH-dAlpha-1", "none"), (1, 2)),
                (False, "one good id beside an unknown one holds every unit", 1, b1.replace("-1\n", "-1 ARCH-dAlpha-9\n"), (1, 2)),
                (False, "a wrapped line whose second half does not read holds every unit", 1, b1.replace("-1\n", "-1,\nARCH-dAlpha-2.\n"), (1, 2)),
                (False, "two lines under one item beside a bare one hold every unit", 2, b1 + "\n**Specs:** ARCH-dAlpha-1\n" + b2 + "Bare.\n", (1, 2)),
                (False, "two items, one with no line of its own, hold every unit", 2, b1 + b2 + "#### Its part\n\n**Specs:** ARCH-dAlpha-1\n", (1, 2)),
                (False, "a blocker section with no item holds every unit", 1, "**Specs:** ARCH-dAlpha-1\n", (1, 2)),
                (False, "a tally above the ids its headings list holds every unit", 2, b1.replace("low one", "low one (id 1)"), (1, 2)),
                (False, "a tally below its items holds every unit", 1, b1 + b2 + "**Specs:** ARCH-dAlpha-1\n", (1, 2))):
            pair = [f"ARCH-dAlpha-{n}" for n in (1, 2)]
            arm(f"TOOL-dIndexedDesign-16 round 2 — {what}", str(held), lambda count=count, items=items: str(tuple(
                n for n, unit in enumerate(pair, 1)
                if (got := read_blocked_units(render_audit(count, items), count, pair, pair)) is None or unit in got)))
            if joint:
                arm(f"TOOL-dIndexedDesign-16 round 2 M2 — both readers answer it: {what}", render_both(*held),
                    lambda count=count, items=items: write_audit(count, items=items) or read_both())
        write_audit(None)
        arm("TOOL-dIndexedDesign-16 round 2 M2 — an audit with no shape line holds every unit it pins, and is no coverage reading",
            "rc=0 ARCH-dAlpha-1\t1\tblocked\nARCH-dAlpha-2\t1\tblocked\nEND",
            lambda: "rc=%s %sEND" % _read_mode(cmd_audit_pins, t, conf_on, "dAlpha"))
        write_text(s1, read_text(s1).replace("rev-1", "rev-2"))
        write_audit(1)
        arm("TOOL-dIndexedDesign-46 M5 — the unit it names, folded, owes a reading of its new revision",
            "rc=1 lens ARCH-dAlpha-1@rev-2 · past 1 END", lambda: read_exit() + " END")
        write_audit(1, ("lens", "## Verdict: CLEAN\n\n**Serves:** coverage-lens ARCH-dAlpha-1@rev-2\n**Caused-by:** ARCH-dAlpha-1\n"))  # census: kept cause-writer fixture: a record head its fixture plants
        arm("TOOL-dIndexedDesign-46 M5 — and that reading clears it", "rc=0 END", lambda: read_exit() + "END")
        write_alpha("INPROGRESS")
        os.remove(os.path.join(reviews, f"{cut}-review-ARCH-dAlpha-1-audit.md"))
        write_lens(1, kind="spec-audit", tail=shape % "skip")
        semantic, clean = 'design.coverage.semantic = "with-spec-audit"\n', read_text(readme["dAlpha"])

        def read_optin(key=None, conf="", policy=""):
            """The exit's lines, or its refusal, over a README holding `spec-audit:<key>`, a committed project conf and
            what `policy` adds to the policy file."""
            write_text(readme["dAlpha"], clean if key is None else clean.replace("\nopened: ", f"\nspec-audit:{key}\nopened: ", 1))
            write_text(os.path.join(t, ".unattended.conf"), conf)
            write_policy(semantic + policy)
            rc, said = _read_mode(cmd_design_exit, t, conf_on, "dAlpha")
            return f"rc={rc} " + " | ".join(ln.removeprefix("design-exit: ") for ln in said.splitlines()
                                            if " · design.coverage.semantic " not in ln) + " END"

        # TOOL-dIndexedDesign-46 AC9 and TOOL-dIndexedDesign-52 AC1, AC2 — each input class of the opt-in answered as the
        # driver answers it. RED staged at the close by a present key that holds no date reading absent.
        dated, placed = f'SPEC_AUDIT_DEFAULT="{cut}"\n', f"memory/builds/dAlpha/build/{cut}-build-ARCH-dAlpha-1-disposition-1.md"
        for said, want, key, conf in (
                ("owes nothing where no audit is declared", "rc=0  END", None, ""),
                ("owes one under a dated README key", f"rc=1 {lens_none} END", f" {cut}", ""),
                ("refuses a README key of no date, a dated default beside it", "spec-audit, source readme, reads yes in", " yes", dated),
                ("refuses a bare README key", "spec-audit, source readme, reads (empty) in", "", ""),
                ("owes one under a dated project default, the conf ending in `false`", f"rc=1 {lens_none} END", None, dated + "false\n"),
                ("refuses a project default of no date", "SPEC_AUDIT_DEFAULT, source project, reads 'soon' in", None,
                 'SPEC_AUDIT_DEFAULT="soon"\n'),
                ("refuses a project conf cut short", "SPEC_AUDIT_DEFAULT is unknown, source project: the read of", None,
                 "return 0\n" + dated)):
            arm(f"TOOL-dIndexedDesign-46 AC9 — with-spec-audit {said}", want, lambda key=key, conf=conf: read_optin(key, conf))

        def read_unheld(path):
            """The exit's answer with the loose object of HEAD's `path` taken out of the repository, put back after."""
            sha = run("git", "rev-parse", f"HEAD:{path}", cwd=t).strip()
            held = pathlib.Path(t, ".git", "objects", sha[:2], sha[2:])
            body = held.read_bytes()
            held.chmod(0o600)
            held.unlink()
            try:
                return "rc=%s %s" % _read_mode(cmd_design_exit, t, conf_on, "dAlpha")
            finally:
                held.write_bytes(body)

        # TOOL-dIndexedDesign-46, the closing review's M2 — a blob git lists and cannot give is no "declared nothing". RED with
        # the failed `git show` answered as no default, and with the placed record's None text read as an empty one.
        arm("TOOL-dIndexedDesign-46 M2 — a listed conf git cannot show refuses, never no default",
            "the project's SPEC_AUDIT_DEFAULT was not read: git did not read .unattended.conf at",
            lambda: (read_optin(None, dated), read_unheld(".unattended.conf"))[1])
        read_optin(" yes")
        _cli = subprocess.run([sys.executable, os.path.abspath(__file__), "--design-exit", "dAlpha"], cwd=t,
                              capture_output=True, text=True, encoding="utf-8", errors="replace",
                              env=_build_git_env())
        # RED staged at the close by `main()` returning 1 on a refusal of `--design-exit`, the code of a missing reading.
        arm("TOOL-dIndexedDesign-52 AC1 — the command itself exits 2 on a refused opt-in, no code of a finding", "rc=2 True",
            lambda: f"rc={_cli.returncode} {'spec-audit, source readme, reads yes in' in _cli.stdout}")
        write_text(os.path.join(t, *placed.split("/")), f"# ARCH-dAlpha-1 disposition 1 — t\n\n**Serves:** disposition ARCH-dAlpha-1\n\n"  # census: kept cause-writer fixture: a record head its fixture plants
                   "- **Item:** item.entry.place\n- **Disposition:** breakpoint\n- **Channel:** prompt\n"
                   "- **Reason:** spec audit · request 0a1b\n- **Caused-by:** ARCH-dAlpha-1\n")
        arm("TOOL-dIndexedDesign-46 AC9 — with-spec-audit owes one where the owner placed a spec audit", f"rc=1 {lens_none} END",
            read_optin)
        arm("TOOL-dIndexedDesign-46 M2 — a listed placed record git cannot give refuses, never no placement",
            f"the owner's placed spec audit was not read: {placed} at ", lambda: (read_optin(), read_unheld(placed))[1])
        os.remove(os.path.join(t, *placed.split("/")))
        # TOOL-dIndexedDesign-38 AC3 — `review.design` outranks the build's own files both ways, through the loop kit's reader.
        # RED staged at the close by `check_spec_audit_declared` answering from the README first.
        try:
            backlog.resolve_kit_dir("loop", "breakpoints.py", os.path.dirname(os.path.abspath(__file__)))
        except LookupError as exc:
            print(f"arm unarmed TOOL-dIndexedDesign-38 AC3 — {exc}")
        else:
            for key in (f" {cut}", " yes"):
                arm(f"TOOL-dIndexedDesign-38 AC3 — a policy of off declares no audit over a README key of{key}", "rc=0  END",
                    lambda key=key: read_optin(key, policy='review.design = "off"\n'))
            arm("TOOL-dIndexedDesign-38 AC3 — a policy of owed declares one with nothing recorded", f"rc=1 {lens_none} END",
                lambda: read_optin(policy='review.design = "owed"\n'))
        write_text(readme["dAlpha"], clean)
        write_policy('design.coverage.semantic = "off"\n')
        arm("TOOL-dIndexedDesign-16 AC11 — off owes nothing", "rc=0 END", lambda: read_exit() + "END")
        run("git", "rm", "-q", "-r", "-f", "--", ".unattended.conf", "memory/builds/dAlpha/reviews", cwd=t)
        write_policy("")
        cmd_write(t, conf_on)
        # AC11 — the checker staged alone owes a render while the key is set, and not while it is blank.
        write_text(os.path.join(t, "pfx", "kit", "x.py"), "x = 1\n")
        write_text(os.path.join(t, "pfx", CARRIES_CHECKER), "x = 1\n")
        run("git", "add", "-A", cwd=t)
        run("git", "commit", "-q", "-m", "a checker beside a kit", "--no-verify", cwd=t)
        write_text(os.path.join(t, "pfx", CARRIES_CHECKER), "x = 2\n")
        run("git", "add", "--", f"pfx/{CARRIES_CHECKER}", cwd=t)
        _kit = os.path.join(t, "pfx", "kit")
        arm("TOOL-dTrueNorth-3 AC11 — a staged carries checker owes a render while the key is set",
            f"(True, 'pfx/{CARRIES_CHECKER} is a build-index input", lambda: str(check_staged_render(t, conf_on, _kit)))
        arm("TOOL-dTrueNorth-3 AC11 — with the key blank the same staged checker skips", "False",
            lambda: str(check_staged_render(t, conf_off, _kit)[0]))
        run("git", "reset", "-q", "--hard", cwd=t)
        # AC5 — blank, a tree holding the pairs renders the off line in each, and --check agrees.
        conf_off = write_conf("", sha)
        cmd_write(t, conf_off)
        arm("TOOL-dTrueNorth-3 AC5 — blank, each held pair renders the off line and no stale body", "True",
            lambda: str(all(f"{mo}\n\n*Coverage is not read: SPEC_CARRIES_CUTOFF is blank.*\n{mc}" in read_text(readme[s])
                            for s in ("dAlpha", "dBeta"))))
        arm("TOOL-dTrueNorth-3 AC5 — and --check over it is clean", "rc=0",
            lambda: f"rc={_read_mode(cmd_check, t, conf_off)[0]}")
        # TOOL-dTrueNorth-16 AC7 — the key rule over the generator. Every DESIGN_* key and the cutoff
        # blank: --check prints the as-built off line and the coverage off line, and raises no Problem.
        # The four keys blank and the cutoff set: a Problem naming the cutoff and the keys.
        write_text(conf_path, _render_fixture_conf())
        conf_blank = load_conf(t)

        def check_raises(c):
            buf = io.StringIO()
            try:
                with contextlib.redirect_stdout(buf):
                    cmd_check(t, c)
            except Problem as exc:
                return f"Problem: {exc}"
            return buf.getvalue()

        arm("TOOL-dTrueNorth-16 AC7 — every DESIGN_* key and the cutoff blank: the as-built off line, the "
            "coverage off line and no Problem", "True",
            lambda: str((lambda o: "as-built view: off — DESIGN_RECORD, DESIGN_BASELINE, DESIGN_VIEW, DESIGN_NODES "
                         "are blank" in o and "build-index: coverage is not read — SPEC_CARRIES_CUTOFF is blank" in o
                         and not o.startswith("Problem: "))(check_raises(conf_blank))))
        write_text(conf_path, _render_fixture_conf() + f'SPEC_CARRIES_CUTOFF="{cut}"\n')
        arm("TOOL-dTrueNorth-16 AC7 — the cutoff set over four blank DESIGN_* keys is a Problem naming both",
            f"Problem: {CARRIES_KEY} is set and the carries join refused, so the coverage cannot be read: "
            f"{CARRIES_KEY} {cut} is set and every DESIGN_* key (DESIGN_RECORD, DESIGN_BASELINE, DESIGN_VIEW, "
            "DESIGN_NODES) is blank", lambda: check_raises(load_conf(t)))
        # TOOL-dTrueNorth-16 AC20 — one --write is a fixed point: an amends record changing a clause a
        # chain spec carries, then ONE --write, and --check exits 0. Red while the view was written after
        # plan(), which rendered the coverage from the view as it stood before the write.
        conf_on = write_conf(cut, sha)
        amend_rel = f"memory/builds/dAlpha/build/{cut}-build-ARCH-dAlpha-1-deviation-1.md"
        write_text(os.path.join(t, amend_rel), "\n".join([
            "# ARCH-dAlpha-1 deviation 1 — an amendment of a carried clause", "",
            "**Serves:** deviation ARCH-dAlpha-1", "",  # census: kept cause-writer fixture: a record head its fixture plants
            f"- **Departs from:** `cl-dAlpha-0002@{pins['cl-dAlpha-0002']}` [chain]",
            "- **Hand-off:** design-revised", f"- **Before:** {alpha['cl-dAlpha-0002']}",
            "- **After:** The run writes `alpha-two` twice.", "- **Cause:** builder discovery",
            "- **Reason:** the fixture's amendment", "- **Evidence:** the fixture", "- **Risk:** additive",
            "- **Approver:** author", f"- **Follow-through:** amends cl-dAlpha-0002@{pins['cl-dAlpha-0002']}",
            "- **Caused-by:** ARCH-dAlpha-1", ""]))
        run("git", "add", "-A", cwd=t)
        _read_mode(cmd_write, t, conf_on)
        arm("TOOL-dTrueNorth-16 AC20 — an amends record changing a carried clause: ONE --write, then --check "
            "exits 0", "rc=0 True", lambda: (lambda r: f"rc={r[0]} {'- stale: 1 (cl-dAlpha-0002)' in read_text(readme['dAlpha'])}")(
                _read_mode(cmd_check, t, conf_on)))
        run("git", "rm", "-q", "-f", "--", amend_rel, cwd=t)
        _read_mode(cmd_write, t, conf_on)
        # TOOL-dTrueNorth-16 AC21 — --check-coverage --staged runs on the render's trigger, so a view row
        # staged alone, at a view path the render reads, refuses the INPROGRESS spec; a staged path the
        # render does not read holds, saying so.
        view_b = f"memory/builds/dAlpha/build/{cut}-build-ARCH-dAlpha-1-as-built.md"
        conf_vb = write_conf(cut, sha, view_b)
        write_text(os.path.join(t, view_b), read_text(view))
        run("git", "add", "-A", cwd=t)
        run("git", "commit", "-q", "-m", "the view in a build folder", "--no-verify", cwd=t)
        write_text(os.path.join(t, view_b), read_text(view) + "| dAlpha | `cl-dAlpha-0003` | A planted clause. | baseline |\n")
        run("git", "add", "--", view_b, cwd=t)
        arm("TOOL-dTrueNorth-16 AC21 — a staged view row alone is graded under --staged, refusing the INPROGRESS "
            "spec", f"rc=1 build-index: coverage — memory/builds/dAlpha/spec/{cut}-spec-dAlpha-1.md is INPROGRESS "
                    "while dAlpha's coverage is red: uncarried cl-dAlpha-0003",
            lambda: "rc=%s %s" % _read_mode(cmd_check_coverage, t, conf_vb, True))
        run("git", "reset", "-q", "--", view_b, cwd=t)
        write_text(os.path.join(t, "notes.txt"), "a path the render does not read\n")
        run("git", "add", "--", "notes.txt", cwd=t)
        arm("TOOL-dTrueNorth-16 AC21 — staged with nothing the render reads, it prints the held line and exits 0",
            "rc=0 build-index: coverage held under --staged",
            lambda: "rc=%s %s" % _read_mode(cmd_check_coverage, t, conf_vb, True))
        run("git", "reset", "-q", "--hard", cwd=t)


def test_coverage_stub(arm) -> None:
    """TOOL-dTrueNorth-16 S16's arms: the coverage read through a stand-in resolver, which run in ANY tree,
    an adopter holding no checker included. The stub supplies the coverage function, as the resolver
    `read_landed_unclosed` takes stands in for a kit; the region and check 29's verb read its value; and
    with the checker's name pointed at no file, the unstubbed read is the named Problem; and a scratch
    checker raising its own `DesignRefusal` under a namesake `design_lib` is that Problem too."""
    global CARRIES_CHECKER
    import types
    spec = "memory/builds/dAlpha/spec/2026-09-02-spec-dAlpha-1.md"
    value = {"state": "armed", "cutoff": "2026-09-02", "measured": 1, "skipped": {}, "withdrawn": [],
             "policy": {"design.coverage": "refuse", "design.coverage.semantic": "off"},
             "builds": {"dAlpha": {"clauses": ["cl-dAlpha-0001"], "nodes": [], "specs": [(spec, "INPROGRESS")],
                                   "whole": [], "split": [], "released": [], "uncarried": ["cl-dAlpha-0001"],
                                   "stale": [], "ambiguous": [], "unnamed": [], "derived": [], "blind": [],
                                   "findings": [("dAlpha", "uncarried", "cl-dAlpha-0001", "carried by no spec")],
                                   "by_spec": {}}}}
    asked = []

    def resolve_stub(path):
        asked.append(path)
        return lambda root, conf=None: value

    with tempfile.TemporaryDirectory() as t:
        conf = {"MEMORY_ROOT": "memory", CARRIES_KEY: "2026-09-02"}
        arm("TOOL-dTrueNorth-16 AC16 — read_carries_coverage with a stub resolve returns the stub's value, the "
            "checker's path handed to it", "True",
            lambda: str(read_carries_coverage(t, conf, resolve_stub) is value and asked[-1].endswith(CARRIES_CHECKER)))
        arm("TOOL-dTrueNorth-16 S16 — check 29's verb over the stub refuses the INPROGRESS chain spec",
            f"rc=1 build-index: coverage — {spec} is INPROGRESS while dAlpha's coverage is red: uncarried cl-dAlpha-0001",
            lambda: "rc=%s %s" % _read_mode(cmd_check_coverage, t, conf, False, resolve_stub))
        arm("TOOL-dTrueNorth-16 S16 — the coverage region renders the stub's value", "- uncarried: 1 (cl-dAlpha-0001)",
            lambda: render_coverage({"readme": "memory/builds/dAlpha/README.md", "slug": "dAlpha",
                                     "coverage": {"state": "armed", "cutoff": "2026-09-02", "policy": value["policy"],
                                                  "entry": value["builds"]["dAlpha"]}}))
        held, CARRIES_CHECKER = CARRIES_CHECKER, "no-such-checker.py"
        try:
            arm("TOOL-dTrueNorth-16 AC16 — without the stub and with no checker beside the kit, the read is the "
                "named Problem", f"{CARRIES_KEY} is set and no-such-checker.py is not in this kit directory's parent",
                lambda: read_carries_coverage(t, conf))
        finally:
            CARRIES_CHECKER = held

        # TOOL-aMeasuredDrag-3 AC1 (S1): with the memo set, one stub derives once and hands back one object,
        # a second stub derives once more, and a refusal is a Problem on each read, never stored; with the
        # memo at None every read derives. Red against no memo, a key without `resolve`, or a stored refusal.
        def read_memo():
            global _COVERAGE_MEMO
            n = []

            def build_counted_stub(tag):
                return lambda p: (n.append(tag), lambda root, conf=None: value)[1]

            def build_refusing_stub(p):
                n.append("bad")
                raise ImportError("planted")

            one, two = build_counted_stub("one"), build_counted_stub("two")
            _COVERAGE_MEMO = {}
            try:
                a, b = read_carries_coverage(t, conf, one), read_carries_coverage(t, conf, one)
                read_carries_coverage(t, conf, two)
                for _ in (1, 2):
                    try:
                        read_carries_coverage(t, conf, build_refusing_stub)
                    except Problem:
                        pass
            finally:
                _COVERAGE_MEMO = None
            read_carries_coverage(t, conf, one)
            read_carries_coverage(t, conf, one)
            return f"{a is b is value} {n}"

        arm("TOOL-aMeasuredDrag-3 AC1 — a set memo derives once per resolver and never stores a refusal; None "
            "reads through", "True ['one', 'two', 'bad', 'bad', 'one', 'one']", read_memo)
        # TOOL-dTrueNorth-32 S12 (AC12): the catch reads the refusal class the checker itself loaded. A
        # scratch checker whose `load_design_lib` returns one object holding its own `DesignRefusal`, and
        # whose `derive_carries_coverage` raises that class, is named by its absolute path, which
        # `os.path.join` returns unchanged, while a namesake `design_lib` holding another `DesignRefusal`
        # sits in `sys.modules`; unstubbed, the read is the named Problem. Red against a catch reading the
        # class from `sys.modules` alone, where the checker's refusal escapes as itself.
        checker = os.path.join(t, "scratch_checker.py")
        write_text(checker, "import types\n\n\nclass DesignRefusal(ValueError):\n    pass\n\n\n"
                            "LIB = types.SimpleNamespace(DesignRefusal=DesignRefusal)\n\n\n"
                            "def load_design_lib():\n    return LIB\n\n\n"
                            "def derive_carries_coverage(root, conf=None):\n"
                            "    raise load_design_lib().DesignRefusal(\"the scratch checker's own refusal\")\n")
        namesake = types.ModuleType("design_lib")
        namesake.DesignRefusal = type("DesignRefusal", (ValueError,), {})
        held, slot = CARRIES_CHECKER, sys.modules.get("design_lib")
        CARRIES_CHECKER, sys.modules["design_lib"] = checker, namesake
        try:
            arm("TOOL-dTrueNorth-32 AC12 — a checker raising its own DesignRefusal under a namesake design_lib is the "
                "named Problem", "carries join refused, so the coverage cannot be read: the scratch checker's own",
                lambda: read_carries_coverage(t, conf))
        finally:
            CARRIES_CHECKER = held
            if slot is None:
                sys.modules.pop("design_lib", None)
            else:
                sys.modules["design_lib"] = slot


def test_forwarded_new_spec(arm) -> None:
    """TOOL-dTotalRecall-20 AC2 — `--new-spec`, forwarded by its shim block to the record door, in one clone of
    a seed repository, and the door's `new spec` in its twin: the same bytes written, `--order` included, one
    stderr line naming both, one journal line. Its RED is the forward dropping `--order`: the twin's header
    then carries `order 3` and the forwarded one does not, so the byte compare fails."""
    here = os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as tmp:
        seed = os.path.join(tmp, "seed")
        write_text(os.path.join(seed, kit_rel(), "record-kinds.toml"), read_text(os.path.join(here, "record-kinds.toml")))
        write_text(os.path.join(seed, ".memory-tree.conf"), 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n')
        write_text(os.path.join(seed, ".unattended.conf"), 'RUN_CLAIMS="on"\n')
        write_text(os.path.join(seed, "memory", "TEMPLATE-SPEC.md"),
                   read_text(os.path.join(here, "SPEC-TEMPLATE.template.md")))
        write_text(os.path.join(seed, "memory", "builds", "xNew", "README.md"), "---\nslug: xNew\n---\n\n# xNew\n")
        run("git", "init", "-q", "--template=", cwd=seed)
        run("git", "add", "-A", cwd=seed)
        run("git", "commit", "-q", "-m", "seed", "--no-verify", cwd=seed)
        got = {}
        # A hook's repository pointers and a shell's remote names are dropped, so each call reads its own
        # clone and the forward's policy read is never refused by a variable this fixture did not set.
        env = {k: v for k, v in _build_git_env().items() if k not in ("GOV_REMOTE", "GOV_DEFAULT_BRANCH")}
        for name, argv in (("fwd", [os.path.join(here, "gen_build_index.py"), "--new-spec"]),
                           ("door", [os.path.join(here, "gov_record.py"), "new", "spec"])):
            run("git", "clone", "-q", seed, name, cwd=tmp)
            t = os.path.join(tmp, name)
            p = subprocess.run([sys.executable, *argv, "TOOL-xNew-1", "--tier", "2", "--order", "3"], cwd=t,
                               capture_output=True, text=True, encoding="utf-8", errors="replace",
                               stdin=subprocess.DEVNULL, env=env)
            specs = [s for s in run("git", "ls-files", "-o", "--exclude-standard", cwd=t).split("\n") if "-spec-" in s]
            journal = os.path.join(t, run("git", "rev-parse", "--git-path", "govkit/shim-calls.jsonl", cwd=t).strip())
            got[name] = {"rc": p.returncode, "err": p.stderr,
                         "spec": open(os.path.join(t, specs[0]), "rb").read() if len(specs) == 1 else None,
                         "journal": read_text(journal).splitlines() if os.path.isfile(journal) else []}
        fwd, door = got["fwd"], got["door"]
        arm("TOOL-dTotalRecall-20 AC2 — the forwarded --new-spec writes the bytes `new spec` writes, `order 3` "
            "in both headers", "True",
            lambda: str(fwd["rc"] == door["rc"] == 0 and door["spec"] is not None and fwd["spec"] == door["spec"]
                        and b" order 3\n" in door["spec"]))
        arm("TOOL-dTotalRecall-20 AC2 — the forward prints one stderr line naming both, and the door none", "True",
            lambda: str([ln for ln in fwd["err"].splitlines() if "has moved to" in ln] == [
                f"gov: {kit_rel()}/gen_build_index.py --new-spec has moved to {kit_rel()}/gov_record.py new spec; "
                f"this forwarder is held only until its deprecation window closes"] and "has moved to" not in door["err"]))
        arm("TOOL-dTotalRecall-20 AC2 — the forward adds one journal line naming its shim", "True",
            lambda: str(len(fwd["journal"]) == 1 and '"shim": "memory-tree/new-spec-to-record"' in fwd["journal"][0]
                        and not door["journal"]))


def test_front_matter_schema(arm) -> None:
    """TOOL-dTotalRecall-4 — the declared front matter: an unknown key refused by name, line and set; a
    value outside its type refused, tree-free in the parser and tree-bound in `collect`; the derived
    keys and their fallback chain; the legacy population read armed and unarmed; the routing region's
    bound and its typed rows; and the design-only build's `B` row pair. Its RED is the open-world parse
    restored: a parser storing any `key: value` it reads fails the first arm and every type arm."""
    with tempfile.TemporaryDirectory() as tmp:
        conf = _fixture(tmp)
        readme = os.path.join(tmp, "memory", "builds", "tOne", "README.md")
        good = read_text(readme)
        for line, want in (("parent: dTrueNorth", "line 8: key 'parent' is not a front-matter key; the declared "
                                                  "set is slug opened ids"),
                           ("pieces: 0", "pieces '0' is not a count value"),
                           ("spec-audit: 2026-13-45", "spec-audit '2026-13-45' is not a date value")):
            write_text(readme, good.replace("ids: ARCH-tOne-1", "ids: ARCH-tOne-1\n" + line))
            arm(f"TOOL-dTotalRecall-4 S2 — the parser refuses `{line}` by name", want,
                lambda: str(parse_front_matter(readme, "tOne")))
        write_text(readme, good.replace("opened: 2026-08-01", "opened: 2026-13-45"))
        # StaleHeader's own message opens `header present but unparseable`, so the type is in the text.
        arm("TOOL-dTotalRecall-4 AC2 — `opened: 2026-13-45` is refused as a StaleHeader naming the date type",
            "header present but unparseable — opened '2026-13-45' is not a date value",
            lambda: str(parse_front_matter(readme, "tOne")))
        write_text(readme, good.replace("ids: ARCH-tOne-1", "ids: ARCH-tOne-1\ndepends-on: d!bad"))
        run("git", "add", "-A", cwd=tmp)
        arm("TOOL-dTotalRecall-4 S2 — collect refuses a tree-bound value outside its type",
            "depends-on 'd!bad' is not a slugs value",
            lambda: _read_mode(lambda r, c: collect(r, c) and 0, tmp, conf)[1])
        # S3 — the chain: ids, then asks, then the parents' rosters, then the conf's first pair. A build's
        # parents are `collect`'s `after` targets (TOOL-dTotalRecall-6 S3), handed here as `collect` hands them.
        cf = {"FAMILIES": "tool:TOOL arch:ARCH", "DISCIPLINES": "tool arch"}
        for label, build, rosters_in, want in (
                ("the ids win", {"slug": "tX", "roster": ["TOOL-tX-1"], "parents": [], "fm": {"asks": "ARCH-tY-1"}},
                 {}, "TOOL"),
                ("the asks next", {"slug": "tX", "roster": [], "parents": [], "fm": {"asks": "ARCH-tY-1..2"}}, {},
                 "ARCH"),
                ("the parents next", {"slug": "tX", "roster": [], "parents": ["tY"], "fm": {"depends-on": "tY"}},
                 {"tY": ["ARCH-tY-3"]}, "ARCH"),
                ("the conf's first pair last", {"slug": "tX", "roster": [], "parents": [], "fm": {}}, {}, "TOOL")):
            arm(f"TOOL-dTotalRecall-4 S3 — derive_front_matter: {label}", f"'node': 't', 'roster': '{want}', "
                f"'streams': '{'tool' if want == 'TOOL' else 'arch'}'",
                lambda b=build, r=rosters_in: str(derive_front_matter(b, r, cf)))
        # S4 — unarmed (no registration): a typed derived key is read and the unarmed line prints.
        write_text(readme, good)
        run("git", "add", "-A", cwd=tmp)
        err = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
            got = collect(tmp, conf)
        arm("TOOL-dTotalRecall-4 S4 — an unregistered population is unarmed, says so, and refuses nothing",
            "True", lambda: str("front-matter: legacy population unarmed: no [[ledger]] table registers "
                                "build-readme-typed-derived" in err.getvalue() and got[0]["fm"]["roster"] == "ARCH"))
        # S4 — armed: tOne is in the population, so its typed key is read and a disagreement prints;
        # tTwo is written after the seed, so its typed `node` is refused.
        write_text(os.path.join(tmp, "kit", "kit.toml"),
                   '[[ledger]]\npopulation = "build-readme-typed-derived"\nleg = "memory hygiene"\nseed = []\n'
                   'key = "record"\nfields = ["path"]\ndrain = "key"\ndirection = "shrink-only"\n'
                   'home = "memory/project/build-readme-typed-derived.txt"\n')
        write_text(os.path.join(tmp, "memory", "project", "build-readme-typed-derived.txt"),
                   "# ledger · build-readme-typed-derived · key record path · direction shrink-only · drain key\n"
                   "memory/builds/tOne/README.md\t1\t0123abcd\tseeded\n")
        write_text(readme, good.replace("streams: arch", "streams: tooling"))
        run("git", "add", "-A", cwd=tmp)
        conf_t = dict(conf, DISCIPLINES="arch tooling")
        err = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
            got = collect(tmp, conf_t)
        arm("TOOL-dTotalRecall-4 S4 — armed, a legacy README's typed key is read, its disagreement printed, "
            "and the derivation renders", "True",
            lambda: str("front-matter: memory/builds/tOne/README.md types streams tooling, derived arch"
                        in err.getvalue() and got[0]["fm"]["streams"] == "arch"))
        write_text(os.path.join(tmp, "memory", "builds", "tTwo", "README.md"),
                   "---\nslug: tTwo\nnode: t\nopened: 2026-08-01\nids: ARCH-tTwo-1\nstatus: OPEN\n---\n\n# tTwo\n")
        run("git", "add", "-A", cwd=tmp)
        arm("TOOL-dTotalRecall-4 S4 — armed, a README outside the population typing `node` is refused",
            "memory/builds/tTwo/README.md: 'node' is a derived front-matter key",
            lambda: _read_mode(lambda r, c: collect(r, c) and 0, tmp, conf_t)[1])
        # S7 — the design-only build: its README's `ids:` defines ARCH-tDesign-1, never ARCH-tDesign-2.
        run("git", "rm", "-q", "-r", "--cached", "memory/builds/tTwo", cwd=tmp)
        write_text(os.path.join(tmp, "memory", "builds", "tDesign", "README.md"),
                   "---\nslug: tDesign\nopened: 2026-08-01\nids: ARCH-tDesign-1\nstatus: OPEN\n---\n\n# tDesign\n")
        write_text(os.path.join(tmp, "memory", "builds", "tDesign", "build", "2026-08-01-build-ARCH-tDesign-1-n.md"),
                   "**Serves:** research ARCH-tDesign-1 ARCH-tDesign-2\n\n# n\n")  # census: kept cause-writer fixture: a record head its fixture plants
        run("git", "add", "-A", "--", "memory/builds/tDesign", cwd=tmp)
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            cmd_print_bindings(tmp, conf)
        b_rows = [ln for ln in out.getvalue().split("\n") if ln.startswith("B\t") and "tDesign" in ln]
        arm("TOOL-dTotalRecall-4 S7 — a design-only build's ids: defines its units; an unlisted id stays a B row",
            "['ARCH-tDesign-2']", lambda: str([ln.split("\t")[2].split()[0] for ln in b_rows]))
    # S5 — the routing region: bounded per purpose, one typed row per member, the card ref always.
    pre = "memory/builds/tR/"
    build = {"slug": "tR", "readme": pre + "README.md", "units": [], "root": "",
             "docs": [pre + f"reviews/2026-08-0{n}-review-ARCH-tR-1-r{n}.md" for n in range(1, 6)],
             "records": [{"path": pre + f"build/2026-08-01-build-ARCH-tR-1-{k}-1.md", "kind": k}
                         for k in TYPED_RECORD_KINDS]}
    region = render_routes(build)
    arm("TOOL-dTotalRecall-4 S5 — the routes region names the two newest reviews and counts the rest",
        "| reviews | `2026-08-05-review-ARCH-tR-1-r5.md`, `2026-08-04-review-ARCH-tR-1-r4.md` and 3 more under reviews/ |",
        lambda: region)
    arm("TOOL-dTotalRecall-4 S5 — one routing row per member of TYPED_RECORD_KINDS, and the card ref", "True",
        lambda: str(all(f"| {k} | `2026-08-01-build-ARCH-tR-1-{k}-1.md` |" in region for k in TYPED_RECORD_KINDS)
                    and "| card ref | `refs/gov/builds/tR/card` |" in region
                    and max(len(ln) for ln in region.split("\n")) <= 350))
    # TOOL-dTotalRecall-40 S1 — a `log` and a `journal` binding in one build both route under `logs`.
    pair = dict(build, docs=[], records=[{"path": pre + f"build/2026-08-0{n}-build-ARCH-tR-1-{k}.md", "kind": k}
                                         for n, k in ((1, "log"), (2, "journal"))])
    arm("TOOL-dTotalRecall-40 S1 — a log and a journal record in one build both route under logs",
        "| logs | `2026-08-02-build-ARCH-tR-1-journal.md`, `2026-08-01-build-ARCH-tR-1-log.md` |",
        lambda: render_routes(pair))


#: The calls of each kit that bound a child and read it through a pipe, `subprocess.run` handed both `capture_output` and
#: `timeout`: on Windows the bound ends the child, and the read waits for whatever it started. A count moves down alone,
#: with its call moved to `run_bounded`; `.` holds the files of no kit.
PIPED_BOUNDS = (".=6 branch-reconcile=2 codebase-map=2 drift-audit=8 gate-lint=4 govkit=37 lexicon=3 lib=8 loop=35 memory-recall=2 "
                "memory-tree=34 playbook=14 policy=5 process-monitor=16 pytest-parallel-guardrails=1 roles=5 run-gates=38 runlog=2 "
                "runtime=263 unattended=7 workflows=1")


def test_bounded_reads(arm) -> None:
    """TOOL-dIndexedDesign-46, the closing review's M1 — a bound that ends the read and not the verdict alone, by the clock:
    a conf whose command outlives the shell that started it, RED with `run_audit_read` over pipes, which waits it out. Then
    the class, over every tracked `.py` beside this kit, RED with one such call added; it needs gov's own tree, since an
    adopter holds the kits it chose, and it runs where this kit's leg does, so a call added elsewhere waits for that. WHAT
    THE COUNT DOES NOT SEE: a pipe spelled `stdout=PIPE`, `check_output`, a `communicate` bound, and a shell's `timeout`."""
    kit = os.path.dirname(os.path.abspath(__file__))
    bash = scan_bash()[0]
    if bash:
        def run_sleeping_conf():
            kept, design_lib.PROBE_TIMEOUT_SECONDS, start = design_lib.PROBE_TIMEOUT_SECONDS, 2, time.monotonic()
            try:
                run_audit_read(kit, [bash, "-c", AUDIT_DEFAULT_SH], "the conf", b"sleep 15\n")
                return "no refusal"
            except Problem as exc:
                return f"{exc} · {'in time' if time.monotonic() - start < 10 else 'late'}"
            finally:
                design_lib.PROBE_TIMEOUT_SECONDS = kept
        arm("TOOL-dIndexedDesign-46 M1 — a conf that sleeps past the bound is refused at the bound", "the conf: its reader "
            "outlived 2s · in time", run_sleeping_conf)
    else:
        print("arm unarmed TOOL-dIndexedDesign-46 M1 — no bash, so no conf was evaluated")
    prefix = os.path.dirname(kit)
    if not os.path.isfile(os.path.join(prefix, "lib", "run_bounded.py")):
        print("arm unarmed TOOL-dIndexedDesign-46 M1 — no gov lib dir beside this kit, so no kit's calls were counted")
        return

    def scan_piped_bounds():
        held: dict = {}
        for rel in run("git", "ls-files", "-z", "--", "*.py", cwd=prefix).split("\0"):
            path = os.path.join(prefix, rel)
            text = read_text(path) if rel and os.path.isfile(path) else ""
            if "capture_output" not in text or "timeout" not in text:
                continue
            found = sum(1 for node in ast.walk(ast.parse(text)) if isinstance(node, ast.Call)
                        and isinstance(node.func, ast.Attribute) and node.func.attr == "run"
                        and {"capture_output", "timeout"} <= {word.arg for word in node.keywords})
            if found:
                home = rel.split("/")[0] if "/" in rel else "."
                held[home] = held.get(home, 0) + found
        return " ".join(f"{home}={count}" for home, count in sorted(held.items())) + " END"

    arm("TOOL-dIndexedDesign-46 M1 — no kit bounds a child through a pipe it did not before, and a call moved off one lowers "
        "its count", f"{PIPED_BOUNDS} END", scan_piped_bounds)


def test_seams_records(arm) -> None:
    """TOOL-dIndexedDesign-33 — over a scratch repository holding a scout record bound `seams` and one bound
    `research`: `read_bindings` binds each under its own kind, and `read_reuse_scouts` returns both, the
    `seams` one with its sections parsed. Its RED is `seams` dropped from `RECORD_KIND_TOKENS`: the record
    then reads malformed and the reader returns the `research` one alone."""
    with tempfile.TemporaryDirectory() as tmp:
        write_text(os.path.join(tmp, ".memory-tree.conf"), 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n')
        stem = "memory/builds/tFix/build/2026-10-28-build-TOOL-tFix-1-reuse-scout"
        body = "TOOL-tFix-1\n**Index:** 0123abcd\n\n## Needs\n- one need\n\n## Matches\n- SHOULD src/a.py :: read_a — call it\n"
        write_text(os.path.join(tmp, stem + ".md"), "**Serves:** seams " + body)  # census: kept cause-writer fixture: a record head its fixture plants
        write_text(os.path.join(tmp, stem + "-b.md"), "**Serves:** research " + body)  # census: kept cause-writer fixture: a record head its fixture plants
        run("git", "init", "-q", "--template=", ".", cwd=tmp)
        run("git", "add", "-A", cwd=tmp)
        conf = load_conf(tmp)

        def read_bound(rel):
            rec = read_bindings(tmp, [rel], conf)[rel]
            return f"{rec['state']} {rec['kind']} {rec['ids']} {rec['why']}"

        arm("TOOL-dIndexedDesign-33 AC1 — a `-reuse-scout` record bound `seams` binds under that kind",
            "bound seams ['TOOL-tFix-1']", lambda: read_bound(stem + ".md"))
        arm("TOOL-dIndexedDesign-33 AC2 — a `-reuse-scout` record bound `research` keeps its kind",
            "bound research ['TOOL-tFix-1']", lambda: read_bound(stem + "-b.md"))
        arm("TOOL-dIndexedDesign-33 AC2 — read_reuse_scouts returns the seams record with its sections, the "
            "research one without", str([("-b.md", "0123abcd", None), (".md", "0123abcd", ("one need", "read_a"))]),
            lambda: str(sorted((rel[len(stem):], sha, got and (got["needs"][0]["need"], got["matches"][0]["symbol"]))
                               for rel, _ids, sha, got in read_reuse_scouts(tmp, "tFix"))))


def test_reentry_joins(arm) -> None:
    """TOOL-dIndexedDesign-20 AC1 to AC8 and AC12 — each re-entry, input and inventory plant of
    `design_lib.write_decompose_fixture`, graded by the verb an operator runs, red cases and clean twins alike. RED,
    observed at the close, by `INTERFACE_CLASSES` giving a removed interface `additive`, and by the loop's F6 row firing on
    `breaking`. The loop kit's own arms are `unarmed` where it is absent."""
    with tempfile.TemporaryDirectory() as tmp:
        def run_verb(plant, verb, *args):
            """`<exit> <stdout>` of one verb in the plant's repository, written on first use."""
            where = os.path.join(tmp, plant)
            if not os.path.isdir(where):
                design_lib.write_decompose_fixture(where, plant)
            out = io.StringIO()
            with contextlib.chdir(where), contextlib.redirect_stdout(out):
                try:
                    code = verb(where, *args)
                except Problem as exc:
                    code, _said = 2, print(f"build-index: {exc}")
            return f"{code} {out.getvalue()}"

        def run_reentry(plant, *args, values=None):
            """`--reentry` over the plant's own two commits, the policy file `values` spells committed over them first."""
            def run_at(where):
                top = design_lib.resolve_commit(where, "HEAD")
                head = run("git", "log", "-1", "--format=%H", "--grep=^the .* plant, its head$", cwd=where).strip()
                if values is not None:
                    spelled = ", ".join(json.dumps(v) for v in values)
                    said = read_text_or_none(os.path.join(where, ".governance", "policy.toml"))[0]
                    text = f"[design]\nreentry = [{spelled}]\n"
                    if said != text:
                        design_lib.write_scratch_commit(pathlib.Path(where), {".governance/policy.toml": text}, "the policy")
                elif top != head:
                    raise Problem("the arms of the catalogue default run before a policy file is planted")
                return design_lib.run_reentry_verb(["tFix", "--base", f"{head}~1", "--head", head, *args])
            return run_verb(plant, run_at)

        def derive_levels(out):
            """The exit, each change's tail, the affected units and the level of one run, on one line."""
            said = [ln.split("feature.record-door · ", 1)[1] for ln in out.splitlines() if "feature.record-door · " in ln]
            return f"{out.split(' ', 1)[0]} " + " | ".join(ln.replace("TOOL-tFix-", "#") for ln in said)

        for ac, plant, want in (
                ("AC1", "reentry-additive", "0 close record · interface added · additive | affected #1 #2 | level unit · triggers "
                                            "none · route item.design.unit-spec"),
                ("AC2", "reentry-consumer", "0 record door · consumers added · additive | affected #3 | level unit · "),
                ("AC2", "reentry-breaking", "0 close record · interface removed · breaking | record door · contract changed · "
                                            "breaking | record list · consumers removed · breaking | affected #1 #2 | level "
                                            "feature · triggers interface-change · route item.design.decompose"),
                ("AC12", "reentry-held", "0 close record · interface added · additive | affected #1 #2 | level feature · triggers "
                                         "two-plus-units · route item.design.decompose")):
            arm(f"TOOL-dIndexedDesign-20 {ac} — --reentry over {plant}", want,
                lambda plant=plant: derive_levels(run_reentry(plant)))
        arm("TOOL-dIndexedDesign-20 S1 — a feature design off its home name is refused at the base revision",
            "2 design-lib: REFUSING — memory/builds/tFix/build/misnamed.md at ", lambda: run_verb("feature", lambda where: (
                design_lib.write_scratch_commit(pathlib.Path(where), {"memory/builds/tFix/build/misnamed.md": read_text(os.path.join(
                    where, "memory/builds/tFix/build", f"{design_lib.FIXTURE_DAY}-build-TOOL-tFix-1-feature-record-door.md"))}, "x"),
                design_lib.run_reentry_verb(["tFix", "--base", "HEAD"]))[1]))

        def run_written():
            """AC5: the two records two writing runs leave, each held to what its run printed."""
            seen = [run_reentry("reentry-breaking", "--write") for _ in range(2)]
            day, where = datetime.date.today().isoformat(), os.path.join(tmp, "reentry-breaking")
            held = []
            for n, out in enumerate(seen, 1):
                text = read_text(os.path.join(where, f"memory/builds/tFix/build/{day}-build-TOOL-tFix-1-diff-{n}.md"))
                field = {k: re.findall(rf"^- \*\*{k}:\*\* (.*)$", text, re.M) for k in ("Change", "Triggers", "Level", "Route")}
                printed = [ln.split("feature.record-door · ", 1)[1] for ln in out.splitlines() if "feature.record-door · " in ln]
                level = f"level {field['Level'][0]} · triggers {field['Triggers'][0]} · route {field['Route'][0]}"
                held.append("**Serves:** diff TOOL-tFix-1 TOOL-tFix-2\n**Caused-by:** " in text
                            and printed[:3] == field["Change"] and printed[4] == level)
            return str(held)

        arm("TOOL-dIndexedDesign-20 AC5 — two runs write two diff records, each as printed", "[True, True]", run_written)
        # the empty set is planted first: over a valid value the policy kit reads the last valid one, its own default
        judged, breaking = ("review-cross-unit-flaw", "planner-or-owner-flag"), "interface-change"
        for ac, plant, values, flag, want in (
                ("AC4", "reentry-consumer", [], None, "2 design-lib: REFUSING — the policy key design.reentry was not read"),
                ("AC3", "reentry-breaking", [breaking], None, "level feature"),
                ("AC3", "reentry-additive", [breaking], None, "level unit"),
                ("AC3", "reentry-additive", ["two-plus-units"], None, "level feature"),
                ("AC3", "reentry-consumer", ["two-plus-units"], None, "level unit"),
                ("AC4", "reentry-breaking", [judged[0]], None, "level unit"),
                ("AC4", "reentry-consumer", [judged[0]], judged[0], "level feature"),
                ("AC4", "reentry-consumer", [judged[0]], judged[1], "level unit"),
                ("AC4", "reentry-consumer", [judged[1]], judged[1], "level feature"),
                ("AC4", "reentry-consumer", None, breaking, "1 design-lib: REFUSING — --flag interface-change is none of")):
            arm(f"TOOL-dIndexedDesign-20 {ac} — {plant} under {values} with the flag {flag}", want,
                lambda plant=plant, values=values, flag=flag: run_reentry(plant, *(("--flag", flag) if flag else ()), values=values)
                if values is not None else run_verb(plant, lambda _where: design_lib.run_reentry_verb(
                    ["tFix", "--base", "HEAD~1", "--flag", flag])))

        pinned = "memory/builds/tFix/prompts/amendment.md"
        for plant, kind, path, want in (
                ("input", "amendment", pinned, f"· amendment · {pinned}@<head> · route item.design.reentry"),
                ("input", "plan-revision", pinned, f"· plan-revision · {pinned}@<head> · route item.design.inventory"),
                ("input", "patch", pinned, "1 design-lib: REFUSING — patch is no design input kind; the kinds are amendment, "
                                           "plan-revision"),
                ("input", "amendment", "absent.md", "1 design-lib: REFUSING — absent.md is no file of <head>"),
                ("reentry-held", "amendment", pinned, "2 design-lib: REFUSING — the loop kit's item.design.input row")):
            arm(f"TOOL-dIndexedDesign-20 AC6 — --input --kind {kind} {path} over {plant}", want,
                lambda plant=plant, kind=kind, path=path: run_verb(plant, lambda where: design_lib.run_input_verb(
                    ["tFix", "--kind", kind, path])).replace(
                        design_lib.resolve_commit(os.path.join(tmp, plant), "HEAD")[:8], "<head>"))

        def run_inventory(plant, edit=None):
            """`--inventory tFix` over the plant, its record rewritten by `edit`, a `(old, new)` pair, for this one run."""
            def run_at(where):
                path = os.path.join(where, "memory/builds/tFix/build", f"{design_lib.FIXTURE_DAY}-build-TOOL-tFix-1-inventory-1.md")
                text = read_text(path)
                write_text(path, text.replace(*edit) if edit else text)
                try:
                    return cmd_inventory(where, load_conf(where), "tFix")
                finally:
                    write_text(path, text)
            return run_verb(plant, run_at)

        retired = "- **Verdict:** TOOL-tFix-3 · retired · nothing reads it\n"
        for ac, plant, edit, want in (
                ("AC7", "inventory", None, "0 build-index: inventory — tFix holds 1 inventory record(s), over tFix @ "),
                ("AC7", "inventory-missing", None, "TOOL-tFix-3 · reads CLOSED at its Of revision and has no `Verdict`"),
                ("AC7", "inventory-unbuilt", None, "TOOL-tFix-3 · `retired` rules on a unit that reads OPEN at its Of"),
                ("AC7", "inventory-amender", None, "TOOL-tFix-2 · `amended TOOL-tFix-4` names a unit whose Goal and Scope"),
                ("S8", "inventory", ("inventory TOOL-tFix-1 TOOL-tFix-2 TOOL-tFix-3\n", "inventory no unit\n"),
                 "2 build-index: memory/builds/tFix/build/"),
                ("S8", "inventory", (" · its door stands", ""), "TOOL-tFix-1 · `kept` gives no reason"),
                ("S8", "inventory", ("· kept ·", "· keep ·"), "TOOL-tFix-1 · `keep` is no verdict"),
                ("S8", "inventory", ("amended TOOL-tFix-4", "amended TOOL-tFix-2"), "names the unit it amends"),
                ("S8", "inventory", ("amended TOOL-tFix-4", "amended TOOL-tFix-9"), "names no unit of tFix"),
                ("S8", "inventory", (retired, retired * 2), "TOOL-tFix-3 · has 2 verdicts"),
                ("S8", "inventory", ("- **Input:** ", "Input: "), "it has no `Input` line"),
                ("S8", "inventory", ("- **Of:** ", "Of: "), "it has no `Of` line"),
                ("AC8", "inventory-of", None, "1 build-index: inventory — memory/builds/tFix/build/2026-11-02-build-TOOL-tFix-1-"
                                              "inventory-1.md — TOOL-tOld-1 · reads CLOSED at its Of revision and has no"),
                ("AC8", "inventory-of", (retired, retired + "- **Verdict:** TOOL-tOld-1 · kept · it stands\n"), "0 build-index"),
                ("AC8", "inventory-of", ("tOld @ ", "tOld @ f00"), "names no commit of this repository")):
            arm(f"TOOL-dIndexedDesign-20 {ac} — --inventory over {plant}{f' with {edit[1].strip()!r}' if edit else ''}", want,
                lambda plant=plant, edit=edit: run_inventory(plant, edit))

    try:
        loop = backlog.resolve_kit_dir("loop", "loop_table.py", os.path.dirname(os.path.abspath(__file__)))
    except LookupError as exc:
        print(f"arm unarmed TOOL-dIndexedDesign-20 AC12 — {exc}")
        return

    def run_move(outcome):
        done = subprocess.run([sys.executable, "-B", str(loop / "loop_table.py"), "move", "--level", "feature", "--from", "designed",
                               "--item", "item.design.reentry", "--outcome", outcome], capture_output=True, text=True,
                              encoding="utf-8", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        return f"{done.returncode} {done.stdout.strip()} END"

    arm("TOOL-dIndexedDesign-20 AC12 — the feature level moves the feature, its witness armed",
        "0 move — feature · designed → decomposed · item.design.reentry END", lambda: run_move("feature"))
    arm("TOOL-dIndexedDesign-20 AC12 — the unit level moves no feature", "1 refused — ", lambda: run_move("unit"))

    def read_routes():
        import tomllib
        rows = tomllib.loads((loop / "loop.toml").read_text(encoding="utf-8"))["item"]
        return str(next(r["routes"] for r in rows if r["tag"] == "item.design.reentry") == design_lib.REENTRY_ROUTES)

    arm("TOOL-dIndexedDesign-20 S13 — the levels --reentry prints are the loop row's outcomes and routes", "True", read_routes)


def check_expand_contract() -> str:
    """TOOL-dTrueNorth-16 AC15 — `backlog.read_header_verbs` over a `closes` header with an `expand` stub
    returning three values: the refusal's text, or what came back instead."""
    try:
        backlog.read_header_verbs("**Status:** OPEN · rev-1 · closes TOOL-dXFix-1", "memory/builds/dXFix/spec/s.md",
                                  lambda value: (["TOOL-dXFix-1"], [], "a third value"))
    except backlog.Problem as exc:
        return f"backlog.Problem: {exc}"
    except ValueError as exc:
        return f"a bare ValueError: {exc}"
    return "no refusal"


def _build_design_fixture(tmp: str) -> tuple:
    """A `_fixture` tree with an armed design committed as its baseline (TOOL-aTrimmedWait-8 S1): a record
    giving dAlpha two clauses in its `[chain]`, the view's merge=ours line, and the `Baseline:` line naming
    the `design` commit, left uncommitted. Returns `(texts, record_rel, view_rel, sha)`; the conf is the
    caller's."""
    texts = {"cl-dAlpha-0001": "The reader takes `alpha-one` first.", "cl-dAlpha-0002": "The run writes `alpha-two`."}
    record_rel = "memory/design/record.md"
    view_rel = "memory/builds/tOne/build/2026-08-01-build-ARCH-tOne-1-as-built.md"
    record = ("# a design record\n\n**Serves:** research ARCH-tOne-1\n\n## [chain]\n\n"  # census: kept cause-writer fixture: a record head its fixture plants
              "| Build | Node | Owner | Clauses | Note |\n|---|---|---|---|---|\n| dAlpha | a | b | "
              + "; ".join(f"{text} `{cid}`" for cid, text in texts.items()) + " | c |\n\n## [clause-ids]\n\n")
    _fixture(tmp)
    write_text(os.path.join(tmp, record_rel), record)
    # TOOL-dTrueNorth-26 S16 — the view's merge=ours line, so an arm asserting check 30 clean reads
    # a guarded view, as the tree's own `.gitattributes` guards DESIGN_VIEW.
    write_text(os.path.join(tmp, ".gitattributes"), f"{view_rel} merge=ours\n")
    run("git", "add", "-A", cwd=tmp)
    run("git", "commit", "-q", "-m", "design", "--no-verify", cwd=tmp)
    sha = run("git", "rev-parse", "HEAD", cwd=tmp).strip()
    write_text(os.path.join(tmp, record_rel), record + f"Baseline: `{sha}`\n")
    return texts, record_rel, view_rel, sha


def test_asbuilt_view(arm) -> None:
    """TOOL-dTrueNorth-6's arms: every `asbuilt_view.py` fixture plant, and the host over a tree of its own.

    MODULE-LEVEL, as `test_coverage_region` is. The plants build their design in a fixture repository of
    their own (TOOL-dTrueNorth-16 S19), so they run whatever this tree declares. The host case
    is a fixture tree whose design record gives dAlpha two clauses in its `[chain]`, committed as the
    baseline, and whose view sits in a build's `build/` folder, where a staged edit of it is a build-index
    input: `--write` renders it; a hand edit staged there reds `--check` with the view under DRIFT; an
    `amends` record staged over the view rendered on zero records makes `--check --staged` render and
    reds it with the view under DRIFT until `--write` re-renders it (TOOL-dTrueNorth-8 S3), and so does
    an edit of a kit path staged alone over a committed record the view does not count (TOOL-dTrueNorth-17
    S3), the render's code being a view input; a record departing from a clause through a `gap` row leaves
    `--check` at 0 and reds `--check-asbuilt` with an `as-built VERDICT` naming it (TOOL-dTrueNorth-16 S17),
    while `--write` still writes every other artifact; a pin naming no commit is a named Problem; every
    DESIGN_* key blank prints the off line and reads nothing; and DESIGN_VIEW alone blank is a partial
    set, the named Problem (S6).
    """
    import asbuilt_view
    import design_lib
    # TOOL-dTrueNorth-16 S19 — the plants build their design in a fixture repository of their own, so
    # they run whatever this tree's conf declares, and never skip.
    try:
        plants = asbuilt_view.run_plant_arms()
    except Exception as exc:  # noqa: BLE001 — a traceback here IS the finding
        plants = [(False, "TOOL-dTrueNorth-6 the fixture plants run", f"UNEXPECTED {type(exc).__name__}: {exc}")]
    for ok, what, detail in plants:
        arm(what, "plant held", lambda ok=ok, detail=detail: "plant held" if ok else detail)
    arm("TOOL-dTrueNorth-16 AC31 — check_view matches rows with design_lib.VIEW_ROW, never a copy", "True",
        lambda: str(asbuilt_view.VIEW_ROW is design_lib.VIEW_ROW))
    dev_rel = "memory/builds/tOne/build/2026-08-01-build-ARCH-tOne-1-deviation-1.md"
    with tempfile.TemporaryDirectory() as tmp:
        texts, record_rel, view_rel, sha = _build_design_fixture(tmp)

        def write_conf(baseline=sha, view=view_rel, record=record_rel, nodes="memory/design/nodes.py"):
            write_text(os.path.join(tmp, ".memory-tree.conf"), _render_fixture_conf()
                       + f'DESIGN_RECORD="{record}"\nDESIGN_BASELINE="{baseline}"\nDESIGN_VIEW="{view}"\n'
                       + f'DESIGN_NODES="{nodes}"\n')
            return load_conf(tmp)

        conf = write_conf()
        view, live = os.path.join(tmp, view_rel), os.path.join(tmp, "memory", "LIVE.md")
        row = "| dAlpha | `cl-dAlpha-0001` | The reader takes `alpha-one` first. | baseline |\n"

        def read_moved_count(n):
            """TOOL-dEarlyRed-6 S5: the view's head carries no record count, and `--check-asbuilt`'s clean
            line carries `n`, the count derived at read time. Red with `{count}` back in VIEW_HEAD."""
            head = read_text(view).split("| Build |", 1)[0]
            said = _read_mode(cmd_check_asbuilt, tmp, conf)[1]
            return ("deviation records" not in head
                    and f"build-index: as-built clean · {n} deviation records\n" in said)

        arm("TOOL-dTrueNorth-6 S5 — --write renders the view, a row per clause of the record at its pin", "True",
            lambda: str(_read_mode(cmd_write, tmp, conf)[0] == 0 and row in read_text(view)
                        and read_moved_count(0)))
        # The view is a record of the build's `build/` folder, which tOne's README indexes once it is
        # tracked, so a second --write renders that index before the tree is committed clean.
        run("git", "add", "-A", cwd=tmp)
        _read_mode(cmd_write, tmp, conf)
        run("git", "add", "-A", cwd=tmp)
        run("git", "commit", "-q", "-m", "rendered", "--no-verify", cwd=tmp)
        arm("TOOL-dTrueNorth-6 S5 — --check after --write is clean, counting the view", "True",
            lambda: str((lambda r: r[0] == 0 and "build-index: clean (" in r[1])(_read_mode(cmd_check, tmp, conf))))
        # TOOL-dTrueNorth-16 S27, TOOL-dTrueNorth-27 S7 — the head's two names are the ones DESIGN_VIEW's
        # dated record name carries, the unit and the instrument beside it, and an edit to the record's own
        # Serves line moves no byte of the view.
        arm("TOOL-dTrueNorth-27 AC12 — the view's head names the unit and the instrument its record name carries",
            "True", lambda: str((lambda head: "\n**Serves:** research ARCH-tOne-1\n" in head  # census: kept cause-writer fixture: a record head its fixture plants
                                 and "Generated by `build/2026-08-01-build-ARCH-tOne-1-asbuilt.py` from" in head)(
                read_text(view).split("| Build |", 1)[0])))
        write_text(os.path.join(tmp, record_rel), read_text(os.path.join(tmp, record_rel)).replace(
            "**Serves:** research ARCH-tOne-1", "**Serves:** research ARCH-tOne-1, edited"))  # census: kept cause-writer fixture: a record head its fixture plants
        arm("TOOL-dTrueNorth-16 AC27 — an edit to the record's Serves line leaves --check clean", "rc=0",
            lambda: f"rc={_read_mode(cmd_check, tmp, conf)[0]}")
        run("git", "checkout", "-q", "--", record_rel, cwd=tmp)
        write_text(view, read_text(view).replace("first. | baseline", "first, quietly. | baseline"))
        run("git", "add", "--", view_rel, cwd=tmp)
        arm("TOOL-dTrueNorth-6 AC8 — a hand-edited view, staged, is a build-index input", "True",
            lambda: str(check_staged_render(tmp, conf)[0]))
        arm("TOOL-dTrueNorth-6 AC8 — and --check exits 1 listing the view under build-index DRIFT, at its first "
            "differing line and naming the clause that cites no record", "True",
            lambda: str((lambda r: r[0] == 1 and r[1].index("build-index DRIFT") < r[1].index(
                f"    {view_rel} (the file differs from its render from line") and
                f"    {view_rel} (cl-dAlpha-0001: its text differs from the baseline's and cites no record)" in r[1])(
                _read_mode(cmd_check, tmp, conf))))
        run("git", "reset", "-q", "--hard", cwd=tmp)
        # TOOL-dTrueNorth-8 S3 — the commit that lands a record re-renders the view. HEAD's view is
        # rendered over zero records; an `amends` record staged beside it is a build-index input, so
        # `--check --staged` renders rather than skips and lists the stale view under DRIFT. After
        # `--write`, the view staged, the check is the fixed point over a view counting the record and
        # citing it on the amended row. The reset leaves the tree as HEAD holds it for the arms below.
        amend_rel = "memory/builds/tOne/build/2026-08-01-build-ARCH-tOne-1-deviation-2.md"
        pin2, after2 = asbuilt_view.derive_clause_hash(texts["cl-dAlpha-0002"]), "The run writes `alpha-two` twice."
        amend_text = "\n".join([
            "# ARCH-tOne-1 deviation 2 — an amendment of a clause", "",
            "**Serves:** deviation ARCH-tOne-1", "",  # census: kept cause-writer fixture: a record head its fixture plants
            f"- **Departs from:** `cl-dAlpha-0002@{pin2}` [chain]",
            "- **Hand-off:** design-to-spec", f"- **Before:** {texts['cl-dAlpha-0002']}",
            f"- **After:** {after2}", "- **Cause:** builder discovery",
            "- **Reason:** the fixture's amendment", "- **Evidence:** the fixture", "- **Risk:** additive",
            "- **Approver:** author", f"- **Follow-through:** amends cl-dAlpha-0002@{pin2}",
            "- **Caused-by:** ARCH-tOne-1", ""])
        amend_row = f"| dAlpha | `cl-dAlpha-0002` | {after2} | deviation `2026-08-01-build-ARCH-tOne-1-deviation-2` |\n"
        write_text(os.path.join(tmp, amend_rel), amend_text)
        run("git", "add", "--", amend_rel, cwd=tmp)
        arm("TOOL-dTrueNorth-8 S3 — an amends record staged over a view rendered on zero records is a "
            "build-index input, so --check --staged renders rather than skips", "True",
            lambda: str(check_staged_render(tmp, conf)[0]))
        arm("TOOL-dTrueNorth-8 S3 — and --check exits 1 listing the stale view under build-index DRIFT, with "
            "no as-built VERDICT", "True",
            lambda: str((lambda r: r[0] == 1 and r[1].index("build-index DRIFT") < r[1].index(
                f"    {view_rel} (the file differs from its render from line") and "as-built VERDICT" not in r[1])(
                _read_mode(cmd_check, tmp, conf))))
        _read_mode(cmd_write, tmp, conf)
        run("git", "add", "--", view_rel, cwd=tmp)
        arm("TOOL-dTrueNorth-8 S3 — after --write, the view staged, --check is the fixed point over a view "
            "citing the record on the amended row, the clean line counting it", "True",
            lambda: str((lambda r: r[0] == 0 and "build-index: clean (" in r[1]
                         and read_moved_count(1) and amend_row in read_text(view))(
                _read_mode(cmd_check, tmp, conf))))
        run("git", "reset", "-q", "--hard", cwd=tmp)
        # TOOL-dTrueNorth-17 S3 — the render's code is a view input. A commit lands the same `amends`
        # record without re-rendering, so HEAD's view counts no record; then an edit of a file under the
        # kit's directory, the fixture's own beside its root, is staged alone. It is a build-index input,
        # so `--check --staged` renders and exits 1 with the stale view under DRIFT, and after `--write`,
        # the view staged, exits 0. TOOL-dTrueNorth-8 S3 stages the record; this stages the renderer.
        # `check_staged` is main's `--staged` branch with `here` placing the kit under the fixture root.
        # The reset drops the commit, so the arms below read the tree as it stood.
        kit_dir, kit_rel = os.path.join(tmp, "pfx", "kit"), "pfx/kit/asbuilt_view.py"
        write_text(os.path.join(tmp, kit_rel), '"""the render."""\n')
        write_text(os.path.join(tmp, amend_rel), amend_text)
        run("git", "add", "--", amend_rel, kit_rel, cwd=tmp)
        run("git", "commit", "-q", "-m", "a record landed without its render", "--no-verify", cwd=tmp)
        write_text(os.path.join(tmp, kit_rel), '"""the render, its docstring edited."""\n')
        run("git", "add", "--", kit_rel, cwd=tmp)

        def check_staged():
            render, why = check_staged_render(tmp, conf, kit_dir)
            return (_read_mode(cmd_check, tmp, conf) if render
                    else (0, f"build-index: render SKIPPED under --staged — {why}"))

        arm("TOOL-dTrueNorth-17 S3 — a kit path staged alone over a committed record the view does not count: "
            "--check --staged exits 1 listing the stale view under build-index DRIFT", "True",
            lambda: str((lambda r: r[0] == 1 and r[1].index("build-index DRIFT") < r[1].index(
                f"    {view_rel} (the file differs from its render from line") and "as-built VERDICT" not in r[1])(
                check_staged())))
        _read_mode(cmd_write, tmp, conf)
        run("git", "add", "--", view_rel, cwd=tmp)
        arm("TOOL-dTrueNorth-17 S3 — after --write, the view staged, the same --check --staged exits 0 over a "
            "view citing the record on the amended row, the clean line counting it", "True",
            lambda: str((lambda r: r[0] == 0 and "build-index: clean (" in r[1]
                         and read_moved_count(1) and amend_row in read_text(view))(
                check_staged())))
        # TOOL-dTrueNorth-20 AC19 (S20) — check 30's staged trigger is the render's: with the view unstaged
        # and only the kit's `asbuilt_view.py` edit staged, `--check-asbuilt --staged` runs its verdict,
        # the clean count line; with the kit outside the fixture's root the same staged set holds. Against
        # S17's hand list, which names no kit path, the first holds too.
        run("git", "reset", "-q", "--", view_rel, cwd=tmp)
        arm("TOOL-dTrueNorth-20 AC19 — a staged edit of the verdict's own code alone runs --check-asbuilt "
            "--staged, which prints the clean count line", "rc=0 build-index: as-built clean · 1 deviation records",
            lambda: "rc=%s %s" % _read_mode(cmd_check_asbuilt, tmp, conf, True, kit_dir))
        arm("TOOL-dTrueNorth-20 AC19 — and the same staged set, the kit outside the root, prints the held line",
            "rc=0 build-index: as-built held under --staged",
            lambda: "rc=%s %s" % _read_mode(cmd_check_asbuilt, tmp, conf, True))
        # TOOL-dTrueNorth-20 AC34 (S38) — A RECORD TAKEN OUT is a view input too: over a commit whose view
        # counts the record, a staged `git rm` of it makes --check --staged render and exit 1 with the
        # view under build-index DRIFT, and after --write, the view staged, exit 0 over a view counting
        # none. The reset drops both fixture commits, so the arms below read the tree as it stood.
        run("git", "add", "--", view_rel, cwd=tmp)
        run("git", "commit", "-q", "-m", "the record, the render and the view", "--no-verify", cwd=tmp)
        run("git", "rm", "-q", "--", amend_rel, cwd=tmp)
        arm("TOOL-dTrueNorth-20 AC34 — a staged git rm of a record the view counts: --check --staged renders and "
            "exits 1 listing the view under build-index DRIFT", "True",
            lambda: str((lambda r: r[0] == 1 and r[1].index("build-index DRIFT") < r[1].index(
                f"    {view_rel} (the file differs from its render from line"))(check_staged())))
        _read_mode(cmd_write, tmp, conf)
        run("git", "add", "--", view_rel, cwd=tmp)
        arm("TOOL-dTrueNorth-20 AC34 — after --write, the view staged, --check --staged exits 0, the clean "
            "line counting no record", "True",
            lambda: str((lambda r: r[0] == 0 and "build-index: clean (" in r[1]
                         and read_moved_count(0))(check_staged())))
        run("git", "reset", "-q", "--hard", "HEAD~2", cwd=tmp)
        write_text(os.path.join(tmp, dev_rel), "\n".join([
            "# ARCH-tOne-1 deviation 1 — a departure from a clause with no row", "",
            "**Serves:** deviation ARCH-tOne-1", "",  # census: kept cause-writer fixture: a record head its fixture plants
            f"- **Departs from:** `cl-dAlpha-0001@{asbuilt_view.derive_clause_hash(texts['cl-dAlpha-0001'])}` [chain]",
            "- **Hand-off:** design-to-spec", f"- **Before:** {texts['cl-dAlpha-0001']}",
            f"- **After:** {texts['cl-dAlpha-0001']}", "- **Cause:** builder discovery",
            "- **Reason:** the fixture's departure", "- **Evidence:** the fixture", "- **Risk:** additive",
            "- **Approver:** author", "- **Follow-through:** gap gap-mem-47", "- **Caused-by:** ARCH-tOne-1", ""]))
        run("git", "add", "--", dev_rel, cwd=tmp)
        # TOOL-dTrueNorth-16 S17 — superseding TOOL-dTrueNorth-6 AC8's verdict half: --check reports only what
        # --write cures, so once --write has rendered the view counting the gap record, which it cannot cure,
        # --check is at 0 with no verdict line, and --check-asbuilt names the record.
        gap = "2026-08-01-build-ARCH-tOne-1-deviation-1: departs from cl-dAlpha-0001 and carries no amends or supersedes row"
        _read_mode(cmd_write, tmp, conf)
        arm("TOOL-dTrueNorth-16 AC17 — a record departing through gap gap-mem-47 leaves --check at 0 with no "
            "as-built VERDICT line", "True",
            lambda: str((lambda r: r[0] == 0 and "as-built VERDICT" not in r[1])(_read_mode(cmd_check, tmp, conf))))
        arm("TOOL-dTrueNorth-16 AC17 — and --check-asbuilt exits 1 naming the record under as-built VERDICT", "True",
            lambda: str((lambda r: r[0] == 1 and "build-index: as-built 1 finding(s)" in r[1]
                         and r[1].index("build-index: as-built 1 finding(s)") < r[1].index("as-built VERDICT")
                         < r[1].index(gap))(_read_mode(cmd_check_asbuilt, tmp, conf))))
        arm("TOOL-dTrueNorth-16 S17 — --check-asbuilt --staged runs with the record staged", "rc=1",
            lambda: f"rc={_read_mode(cmd_check_asbuilt, tmp, conf, True)[0]}")
        run("git", "reset", "-q", "--", dev_rel, cwd=tmp)
        arm("TOOL-dTrueNorth-16 S17 — and holds, saying so, with no record, view, design record or conf staged",
            "rc=0 build-index: as-built held under --staged",
            lambda: "rc=%s %s" % _read_mode(cmd_check_asbuilt, tmp, conf, True))
        run("git", "add", "--", dev_rel, cwd=tmp)
        # TOOL-dTrueNorth-27 AC5 (S4) — `--check --with-verdicts` over the planted gap record: the CLI prints
        # check 29's section, check 30's naming the record, the end marker, then `--check`'s own lines, each
        # section the standalone verb's lines byte for byte, and exits as `--check` does. Red against a
        # flag that prints nothing, a section that differs from its verb, or an exit that is not `--check`'s.
        def read_with_verdicts():
            cli = subprocess.run([sys.executable, os.path.abspath(__file__), "--check", "--with-verdicts"], cwd=tmp,
                                 capture_output=True, text=True, encoding="utf-8", errors="replace",
                                 env=_build_git_env())
            (rc29, out29), (rc30, out30), (rc9, out9) = (
                _read_mode(cmd_check_coverage, tmp, conf), _read_mode(cmd_check_asbuilt, tmp, conf),
                _read_mode(cmd_check, tmp, conf))
            want = (f"build-index: verdict 29 exit {rc29}\n{out29}build-index: verdict 30 exit {rc30}\n{out30}"
                    f"build-index: verdicts end\n{out9}")
            return f"rc={cli.returncode == rc9} 30={rc30} gap={gap in out30} same={cli.stdout == want}"

        arm("TOOL-dTrueNorth-27 AC5 — --check --with-verdicts prints the two verbs' sections, the end marker and "
            "--check's lines, its exit --check's", "rc=True 30=1 gap=True same=True", read_with_verdicts)
        # TOOL-dTrueNorth-31 AC2 AC12 (S2, S12) — ONE PIPE, IN ORDER. A child loads this file by path and
        # patches check 29's verb to write `n29` to stderr, check 30's to return 0 or to raise KeyError, and
        # --check to write `n9` to stderr and `drift` to stdout, then runs --check --with-verdicts with its
        # stderr on its stdout's pipe: `n29` lands in check 29's section, `n9` after the end marker, and
        # the crash is check 30's one line under exit 2 while --check still runs. Red against stderr left
        # unbound, which prints both notices ahead of the first marker, and a crash that escapes the verb.
        child31 = "\n".join([
            "import importlib.util, sys",
            "spec = importlib.util.spec_from_file_location('gen_build_index_child31', sys.argv[1])",
            "mod = importlib.util.module_from_spec(spec)",
            "spec.loader.exec_module(mod)",
            "def coverage(root, conf):",
            "    sys.stderr.write('n29\\n')",
            "    return 0",
            "def asbuilt(root, conf):",
            "    if sys.argv[2] == 'crash':",
            "        raise KeyError('planted')",
            "    return 0",
            "def check(root, conf):",
            "    sys.stderr.write('n9\\n')",
            "    print('drift')",
            "    return 0",
            "mod.cmd_check_coverage, mod.cmd_check_asbuilt, mod.cmd_check = coverage, asbuilt, check",
            "sys.exit(mod.main(['x', '--check', '--with-verdicts']))", ""])

        def _read_one_pipe31(how):
            cli = subprocess.run([sys.executable, "-c", child31, os.path.abspath(__file__), how], cwd=tmp,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                                 errors="replace", env=_build_git_env())
            return cli.returncode, cli.stdout.replace("\r\n", "\n")

        def _read_ordered31():
            (rc_plain, plain), (rc_crash, crash) = _read_one_pipe31("plain"), _read_one_pipe31("crash")
            return "plain=%s crash=%s\n%s\n%s" % (
                rc_plain == 0 and plain == ("build-index: verdict 29 exit 0\nn29\nbuild-index: verdict 30 exit 0\n"
                                            "build-index: verdicts end\nn9\ndrift\n"),
                rc_crash == 0 and crash == ("build-index: verdict 29 exit 0\nn29\nbuild-index: verdict 30 exit 2\n"
                                            "build-index: KeyError: 'planted'\nbuild-index: verdicts end\nn9\n"
                                            "drift\n"), plain, crash)

        arm("TOOL-dTrueNorth-31 AC2 AC12 — under --with-verdicts every stderr line lands in its verb's section or "
            "after the end marker, in order, and a verb's crash is its own section's line under exit 2 while "
            "--check still runs", "plain=True crash=True", _read_ordered31)

        # TOOL-aMeasuredDrag-3 AC2 (S2): a child, built as `child31` is, stubs the three readers to record
        # whether the coverage memo was set when each ran: all three under --check --with-verdicts, and the
        # memo is None once main returns. Red against a main that sets no memo or leaves it set.
        memo3 = "\n".join([
            "import importlib.util, sys",
            "spec = importlib.util.spec_from_file_location('gen_build_index_memo3', sys.argv[1])",
            "mod = importlib.util.module_from_spec(spec)",
            "spec.loader.exec_module(mod)",
            "seen = []",
            "def coverage(root, conf):",
            "    seen.append(mod._COVERAGE_MEMO is not None)",
            "    return 0",
            "def asbuilt(root, conf):",
            "    seen.append(mod._COVERAGE_MEMO is not None)",
            "    return 0",
            "def check(root, conf):",
            "    seen.append(mod._COVERAGE_MEMO is not None)",
            "    return 0",
            "mod.cmd_check_coverage, mod.cmd_check_asbuilt, mod.cmd_check = coverage, asbuilt, check",
            "rc = mod.main(['x', '--check', '--with-verdicts'])",
            "sys.stderr.write('memo %s %s %s\\n' % (rc, seen, mod._COVERAGE_MEMO))", ""])

        def _read_memo_lifetime3():
            cli = subprocess.run([sys.executable, "-c", memo3, os.path.abspath(__file__)], cwd=tmp,
                                 capture_output=True, text=True, encoding="utf-8", errors="replace",
                                 env=_build_git_env())
            return cli.stderr.strip()

        arm("TOOL-aMeasuredDrag-3 AC2 — --check --with-verdicts sets the coverage memo for both verbs and --check, "
            "and main returns with it None", "memo 0 [True, True, True] None", _read_memo_lifetime3)

        def read_flag_refusals():
            said = io.StringIO()
            with contextlib.redirect_stdout(said):
                got = [main(["gen_build_index.py", *argv]) for argv in (
                    ("--check", "--staged", "--with-verdicts"), ("--write", "--with-verdicts"),
                    ("--check-coverage", "--with-verdicts"))]
            return f"{got} {said.getvalue().count('the flag takes --check alone')}"

        arm("TOOL-dTrueNorth-27 S4 — --with-verdicts beside --staged, or with any mode but --check, is the usage "
            "refusal, exit 2", "[2, 2, 2] 3", read_flag_refusals)

        def write_without_live():
            os.remove(live)
            rc, out = _read_mode(cmd_write, tmp, conf)
            # TOOL-dEarlyRed-6 S5: the gap record is a finding, so no clean line prints; the head carries
            # no count and the render's derived count holds the one record.
            return str(rc == 0 and os.path.isfile(live) and "as-built VERDICT" in out
                       and "deviation records" not in read_text(view).split("| Build |", 1)[0]
                       and render_asbuilt_view(tmp, conf)["records"] == 1)

        arm("TOOL-dTrueNorth-6 AC8 — and --write still writes every other artifact and the view, printing the "
            "verdict and exiting 0", "True", write_without_live)
        conf_bad = write_conf(baseline="0" * 40)
        arm("TOOL-dTrueNorth-6 S7 — a DESIGN_BASELINE naming no commit is the host's named Problem",
            "build-index: as-built view — DESIGN_BASELINE " + "0" * 40 + " names no commit",
            lambda: _read_mode(cmd_check, tmp, conf_bad)[1])
        # TOOL-dTrueNorth-16 S6, S7 — the key rule: all four blank is the off line, and TOOL-dTrueNorth-6
        # AC10's off case is observed so; DESIGN_VIEW alone blank is a partial set, the named Problem.
        conf_off = write_conf(baseline="", view="", record="", nodes="")
        arm("TOOL-dTrueNorth-6 AC10 — every DESIGN_* key blank prints the off line naming them, and --check reads "
            "nothing and stays clean", "True",
            lambda: str((lambda r: r[0] == 0 and "\nas-built view: off — DESIGN_RECORD, DESIGN_BASELINE, DESIGN_VIEW, "
                         "DESIGN_NODES are blank in .memory-tree.conf" in r[1] and "build-index: clean (" in r[1])(
                _read_mode(cmd_check, tmp, conf_off))))
        arm("TOOL-dTrueNorth-16 AC6 — DESIGN_VIEW alone blank is a partial set, the host's Problem naming it",
            "build-index: as-built view — DESIGN_VIEW is blank while DESIGN_RECORD, DESIGN_BASELINE, DESIGN_NODES are set",
            lambda: _read_mode(cmd_check, tmp, write_conf(view=""))[1])
        # TOOL-dTrueNorth-27 AC12 — a DESIGN_VIEW named outside the dated record grammar is refused at render,
        # the host's Problem naming the key, and nothing renders. Red against a head that falls back to names
        # the view does not carry.
        arm("TOOL-dTrueNorth-27 AC12 — a view named outside the record grammar is the host's Problem naming "
            "DESIGN_VIEW", "build-index: as-built view — DESIGN_VIEW memory/design/view.md is not named",
            lambda: _read_mode(cmd_check, tmp, write_conf(view="memory/design/view.md"))[1])


def scan_glob_readers(kit_dir: str) -> list:
    """The names the string constants carrying a `:(glob)` pathspec are charged to, over each `*.py`
    directly in `kit_dir`, sorted. A docstring is prose and never counts; a comment is not in the tree.

    TOOL-dTrueNorth-23 S3: the population the pathspec-mode arm grades is DERIVED here, so a reader the
    kit gains is named by the arm instead of skipped by it. Each such constant is charged to the one
    name `tree_lib.py#derive_constant_charges` answers, whose docstring states THE CHARGE RULE
    (TOOL-dTrueNorth-32 S5, S9; TOOL-dDeclaredLoop-88 S13). NOT SEEN: a pathspec composed at run time
    from pieces, as this function's own needle is, and one spelled in a shell script of the kit.
    """
    magic = ":(" + "glob)"     # composed, so this walk's own needle is no constant it finds
    found = set()
    for name in sorted(os.listdir(kit_dir)):
        if not name.endswith(".py"):
            continue
        tree = ast.parse(read_text(os.path.join(kit_dir, name)), name)
        found.update(owner for owner, _rule in derive_constant_charges(tree, name[:-3], lambda s: magic in s))
    return sorted(found)


def cmd_selftest() -> int:
    fails = []

    def arm(label, want, fn):
        try:
            got = fn()
        except Problem as exc:
            got = str(exc)
        except Exception as exc:  # noqa: BLE001 — a traceback here IS the finding
            got = f"UNEXPECTED {type(exc).__name__}: {exc}"
        if want in str(got):
            print(f"arm ok    {label}")
        else:
            fails.append(label)
            print(f"arm FAIL  {label} — expected to see: {want}\n      got: {got}")

    # `_render_id_ranges` — the bindings row's cap remedy (TOOL-dUnstalledConvoy-13). The COLLAPSING arm
    # alone is the fixture-passes-by-finding-nothing shape: a stub returning its input joined would
    # fail it, but so would a greedy version that swallows a gap, and only the second arm can tell
    # those apart. The third holds the boundary at two, where a range is not shorter than the pair.
    arm("a contiguous run collapses to a range", "TOOL-dXFix-2..4",
        lambda: _render_id_ranges(["TOOL-dXFix-2", "TOOL-dXFix-3", "TOOL-dXFix-4"]))
    arm("a GAP is never swallowed by the range", "TOOL-dXFix-2..3 TOOL-dXFix-7",
        lambda: _render_id_ranges(["TOOL-dXFix-2", "TOOL-dXFix-3", "TOOL-dXFix-7"]))
    arm("a differing slug does not join a run", "TOOL-dXFix-2 TOOL-dYFix-3",
        lambda: _render_id_ranges(["TOOL-dXFix-2", "TOOL-dYFix-3"]))
    arm("a non-numeric tail is emitted verbatim", "TOOL-dXFix-head",
        lambda: _render_id_ranges(["TOOL-dXFix-head"]))

    # `_render_wrapped_ids` — the gap lines' cap remedy. The arm asserts the WRAP, not the content: a
    # version that never wraps returns one line and fails on the count, which is the property the
    # 399-character overflow was about.
    arm("a long id list wraps below the cap", "True", lambda: str(
        len(_render_wrapped_ids("Ids no record names:", ["TOOL-dLongSlugHere-%d" % n for n in range(40)])) > 1
        and max(len(x) for x in _render_wrapped_ids(
            "Ids no record names:", ["TOOL-dLongSlugHere-%d" % n for n in range(40)])) <= IDS_WRAP + 1))
    # TOOL-dTrueNorth-3 — the coverage bullets' form: no space after an opening parenthesis, the
    # separator's comma kept at a wrap, continuation lines indented, and the closing `end`.
    arm("the separator, indent and end arguments render a coverage bullet", "['- x: 3 (aaaa, bbbb,', '  cccc)']",
        lambda: str(_render_wrapped_ids("- x: 3 (", ["aaaa", "bbbb", "cccc"], 20, ", ", "  ", ")")))

    with tempfile.TemporaryDirectory() as base:
        # TOOL-dHomedResolver-2 — A HALF-STAGED ROTATION IS REFUSED, by --write and by --check.
        # Every artifact derives from `git ls-files`, so a row moved into an archive nobody has
        # staged reads as deleted. Adopter ic ran --write in exactly that state on 2026-10-09 and
        # seventeen unrelated build READMEs plus LIVE.md were re-rendered, with no line saying why.
        # The tree is rendered and committed FIRST, so the only thing the arms below can be
        # reacting to is the untracked archive; at 5a836bf0 both verbs ran over it in silence.
        th = os.path.join(base, "halfstaged"); os.makedirs(th)
        conf_h = _fixture(th, spec_status="INPROGRESS")
        _read_mode(cmd_write, th, conf_h)
        run("git", "add", "-A", cwd=th)
        run("git", "commit", "-q", "-m", "rendered", "--no-verify", cwd=th)
        os.makedirs(os.path.join(th, "memory", "archive"))
        arch_h = os.path.join(th, "memory", "archive", "DECISIONS.2026-08-02.md")
        write_text(arch_h, "# rotated\n\n- ARCH-tOne-1 · a row this rotation moved here\n")
        arm("--write REFUSES while a file under the archive folder is untracked, and names it",
            "memory/archive/DECISIONS.2026-08-02.md", lambda: _read_mode(cmd_write, th, conf_h))
        arm("the --write refusal names its remedy, staging the archive first", "git add",
            lambda: _read_mode(cmd_write, th, conf_h))
        # NOTHING WRITTEN, counted at the writer (TOOL-dHomedResolver-5, M2). The byte compare this
        # replaces could not fail: the fixture is a rendered fixed point and the untracked archive is
        # invisible to plan(), so a render that ran straight past the guard wrote identical bytes.
        # A shim on `write_text` counts EVERY write before the refusal, whatever it would change.
        _writes_h = []
        _real_write_h = globals()["write_text"]

        def _write_counted_h(path, text):
            _writes_h.append(path)
            return _real_write_h(path, text)

        globals()["write_text"] = _write_counted_h
        try:
            _read_mode(cmd_write, th, conf_h)
        finally:
            globals()["write_text"] = _real_write_h
        arm("a refused --write calls the writer ZERO times", "writes=0",
            lambda: f"writes={len(_writes_h)} {_writes_h[:3]}")
        arm("--check refuses with the same remedy instead of printing --write as one", "git add",
            lambda: _read_mode(cmd_check, th, conf_h))
        # A NAME WITH A SPACE stays ONE argument in the printed remedy (TOOL-dHomedResolver-5, L1).
        # It sorts before the dotted archive, so the remedy's first path is the quoted one.
        sp_h = os.path.join(th, "memory", "archive", "DECISIONS 2026-08-03.md")
        write_text(sp_h, "# rotated, under a name with a space\n")
        arm("the remedy quotes a path with a space as ONE argument after `git add --`",
            "git add -- 'memory/archive/DECISIONS 2026-08-03.md'",
            lambda: _read_mode(cmd_write, th, conf_h)[1])
        os.remove(sp_h)
        # THE IGNORED NEIGHBOUR. git will not stage an ignored file, so refusing one would be a
        # refusal with no remedy. The positive is the rc: a guard that refused everything would
        # pass every arm above and fail only this one.
        os.remove(arch_h)
        write_text(os.path.join(th, ".gitignore"), "memory/archive/*.scratch\n")
        run("git", "add", ".gitignore", cwd=th)
        run("git", "commit", "-q", "-m", "ignore", "--no-verify", cwd=th)
        write_text(os.path.join(th, "memory", "archive", "notes.scratch"), "scratch\n")
        arm("an IGNORED file under the archive folder is not refused", "rc=0",
            lambda: f"rc={_read_mode(cmd_write, th, conf_h)[0]}")

        # AC5 — a build leaves LIVE.md when its units go terminal, with nothing edited by hand.
        t = os.path.join(base, "live"); os.makedirs(t)
        conf = _fixture(t, spec_status="INPROGRESS")
        arm("live build appears in LIVE.md", "| [tOne](builds/tOne/README.md) | INPROGRESS",
            lambda: plan(t, conf)[0]["memory/LIVE.md"])
        t2 = os.path.join(base, "closed"); os.makedirs(t2)
        conf2 = _fixture(t2, spec_status="CLOSED")
        arm("terminal build leaves LIVE.md", "*No live build.*",
            lambda: plan(t2, conf2)[0]["memory/LIVE.md"])
        # The Node cell is the DERIVED node, the slug's first letter (TOOL-dTotalRecall-4 S3), never the typed
        # `node: a` the fixture's README still carries (TOOL-dSteadyHold-2 S3).
        arm("terminal build still appears in its month shard", "| [tOne](../builds/tOne/README.md) | t | 2026-08-01 |",
            lambda: plan(t2, conf2)[0]["memory/ledger/2026-08.md"])

        # TOOL-aMendedFleet-81 AC2 — the month shard is FROZEN: a status flip and an added unit move
        # LIVE.md and leave the shard's bytes alone. Both units end CLOSED so the BUILD's status moves
        # too (SPECCED to CLOSED), or a restored Status column would pass this arm. The LIVE.md half is the arm's liveness: a
        # mutation that never took effect would also leave the shard identical.
        tf = os.path.join(base, "frozen"); os.makedirs(tf)
        conff = _fixture(tf, spec_status="SPECCED")
        before = plan(tf, conff)[0]
        sd = os.path.join(tf, "memory", "builds", "tOne", "spec")
        write_text(os.path.join(sd, "2026-08-01-spec-tOne-1.md"),
                   "# ARCH-tOne-1 — a unit\n\n**Status:** CLOSED · rev-1 · 2026-08-01 · node a · Tier-2 · base 0123abcd\n")
        write_text(os.path.join(sd, "2026-08-02-spec-tOne-2.md"),
                   "# ARCH-tOne-2 — a unit\n\n**Status:** CLOSED · rev-1 · 2026-08-02 · node a · Tier-2 · base 0123abcd\n")
        run("git", "add", "-A", cwd=tf)
        run("git", "commit", "-q", "-m", "flip and add", "--no-verify", cwd=tf)
        after = plan(tf, load_conf(tf))[0]
        arm("a status flip and an added unit leave the month shard byte-identical", "True",
            lambda: str(before["memory/ledger/2026-08.md"] == after["memory/ledger/2026-08.md"]
                        and before["memory/LIVE.md"] != after["memory/LIVE.md"]))

        # AC2 — an unpaired marker is a NAMED error, not a silent departure.
        # TOOL-dFramedEntrypoint-5 S4 class (c) — THE SENTENCE-REMOVAL ARMS ARE RETIRED, all of them,
        # because their subject is. `strip_records_sentence` existed to delete an AUTHORED copy of a
        # sentence this generator also rendered; this unit stops rendering it, so the remover was
        # retired rather than left to delete an author's prose and write nothing back.
        #
        # WHAT THOSE ARMS WERE REALLY WATCHING is kept, not dropped. Two of them asserted the
        # OCCURRENCE COUNT of the derived sentence, and the sentence was the record selector's
        # liveness assertion — nine arms detected a mis-segmented selector by noticing it had gone
        # missing. The replacement is the counted `Records: <n> bound to this build` line and its
        # positive arm above: a build that holds records and reports zero is the same
        # mis-segmentation, said out loud instead of inferred from an absence.

        # AC4 — an absent README is a named error on BOTH modes, never a traceback.
        t4 = os.path.join(base, "noreadme"); os.makedirs(t4)
        conf4 = _fixture(t4, readme=False)
        arm("absent README is named, not a traceback", "no tracked README.md",
            lambda: plan(t4, conf4))

        # AC8 — the status: fallback, both arms.
        t5 = os.path.join(base, "noheader"); os.makedirs(t5)
        conf5 = _fixture(t5, spec_status=None)
        arm("no parseable header and no status: is named", "declare it explicitly with a 'status:'",
            lambda: plan(t5, conf5))
        t6 = os.path.join(base, "declared"); os.makedirs(t6)
        conf6 = _fixture(t6, spec_status=None, status_key="SPECCED")
        arm("declared status is used when nothing is derivable", "| SPECCED |",
            lambda: plan(t6, conf6)[0]["memory/LIVE.md"])
        t7 = os.path.join(base, "conflict"); os.makedirs(t7)
        conf7 = _fixture(t7, spec_status="OPEN", status_key="CLOSED")
        arm("declared status alongside a derivable one is a conflict", "two answers to one",
            lambda: plan(t7, conf7))

        # AC3 — orphan handling, and its BOUND.
        t8 = os.path.join(base, "orphan"); os.makedirs(t8)
        conf8 = _fixture(t8, spec_status="OPEN")
        write_text(os.path.join(t8, "memory", "ledger", "1999-01.md"), "stale\n")
        write_text(os.path.join(t8, "memory", "ledger", "notes.md"), "authored\n")
        run("git", "add", "-A", cwd=t8)
        run("git", "commit", "-q", "-m", "orphans", "--no-verify", cwd=t8)
        arm("an orphaned month shard is reported", "memory/ledger/1999-01.md",
            lambda: str(plan(t8, conf8)[1]))
        arm("a non-shard file under ledger/ is NOT deletable", "memory/ledger/notes.md",
            lambda: str(plan(t8, conf8)[2]))
        cmd_write(t8, conf8)
        arm("--write removed the orphan", "False",
            lambda: str(os.path.exists(os.path.join(t8, "memory", "ledger", "1999-01.md"))))
        arm("--write kept the unmanaged file", "True",
            lambda: str(os.path.exists(os.path.join(t8, "memory", "ledger", "notes.md"))))

        # front matter: line 1 only, keys at column 0.
        t9 = os.path.join(base, "fm"); os.makedirs(t9)
        conf9 = _fixture(t9, spec_status="OPEN")
        rd = os.path.join(t9, "memory", "builds", "tOne", "README.md")
        write_text(rd, "# a heading first\n\n" + read_text(rd))
        arm("front matter must open at line 1", "line 1 must be '---'", lambda: plan(t9, conf9))
        t10 = os.path.join(base, "indent"); os.makedirs(t10)
        conf10 = _fixture(t10, spec_status="OPEN")
        rd10 = os.path.join(t10, "memory", "builds", "tOne", "README.md")
        write_text(rd10, read_text(rd10).replace("node: a", "  node: a"))
        arm("an indented front-matter key is named", "keys live at COLUMN 0", lambda: plan(t10, conf10))

        # --write then --check is a fixed point. Without this a renderer that emits CRLF, or a
        # comparison that normalises differently from the writer, is green on the run that wrote it
        # and red forever after.
        t11 = os.path.join(base, "roundtrip"); os.makedirs(t11)
        conf11 = _fixture(t11, spec_status="OPEN")
        cmd_write(t11, conf11)
        arm("write then check is a fixed point", "0", lambda: str(cmd_check(t11, conf11)))

        # ---- TOOL-aRuledFrontispiece-1: the slot contract, region creation, and the ASYMMETRY.
        # A fixture whose README carries ONLY the build-index pair: the other three are absent.
        t12 = os.path.join(base, "regions"); os.makedirs(t12)
        conf12 = _fixture(t12, spec_status="OPEN")
        rd12 = os.path.join(t12, "memory", "builds", "tOne", "README.md")

        # S1c — the ASYMMETRY. --check must be SILENT about the three absent pairs.
        #
        # ORDER IS THE WHOLE ARM. This ran AFTER cmd_write, which had just created the three pairs, so
        # there was no absent pair left to be silent about and the arm could not fail: mutation-proved
        # by patching cmd_check to pass create_missing=True — the exact regression it claims to catch —
        # and watching the suite still report PASS. It runs BEFORE the write now, on a fixture that
        # genuinely lacks the pairs, and asserts the render directly rather than an exit code.
        # THE ARM MUST RUN THROUGH cmd_check, not through plan(). Two earlier spellings did not, and
        # both were mutation-proved useless: one ran after cmd_write so no pair was absent, and one
        # called plan() directly so patching cmd_check — the site that actually carries the defect —
        # left the suite green. The fixture is rendered FIRST so the build-index region is fresh, then
        # the three other pairs are removed. Now the only thing that can make cmd_check report stale is
        # create_missing leaking into it, which is exactly S1c.
        rd12 = os.path.join(t12, "memory", "builds", "tOne", "README.md")
        cmd_write(t12, conf12)
        # WHOLE regions, markers and body together. Stripping only the marker lines orphans the
        # rendered body as loose authored text, which makes the fixture genuinely non-conforming and
        # reds a later arm for a reason that has nothing to do with what this one tests.
        # ADDRESSED BY NAME, not by tuple index. The index form read `for _i in (3, 2, 1)` and
        # raised IndexError the moment TOOL-dFramedEntrypoint-5 removed the last entry — a break no
        # grep for the marker STRING could have predicted, which is why the spec names this as its
        # own blast-radius class.
        # `build-coverage` is LEFT OUT: its creation is chain-only, this fixture's conf arms no
        # SPEC_CARRIES_CUTOFF, so no write creates it here. TOOL-dTrueNorth-3's arms grade that pair.
        _TRAILING = [r for r in GEN_REGIONS if r[0] not in ("build-index", "build-coverage")]
        _ls = read_text(rd12).split("\n")
        for _n, _mo, _mc in reversed(_TRAILING):
            _o, _c = _marker_index(_ls, _mo), _marker_index(_ls, _mc)
            if _o is not None and _c is not None:
                _ls = _ls[:_o] + _ls[_c + 1:]
        write_text(rd12, "\n".join(_ls))
        arm("check does not CREATE an absent pair", "0", lambda: str(cmd_check(t12, conf12)))
        arm("every trailing pair really is absent for that arm", str(len(_TRAILING)),
            lambda: str(sum(mo not in read_text(rd12) for _n, mo, _mc in _TRAILING)))
        cmd_write(t12, conf12)
        arm("write restores them", "0", lambda: str(
            sum(mo not in read_text(rd12) for _n, mo, _mc in _TRAILING)))
        arm("write CREATED every absent trailing pair", str(len(_TRAILING)),
            lambda: str(sum(mo in read_text(rd12) for _n, mo, _mc in _TRAILING)))
        arm("created pairs land in CANONICAL order", "True", lambda: str(
            all(read_text(rd12).index(_TRAILING[k][1]) < read_text(rd12).index(_TRAILING[k + 1][1])
                for k in range(len(_TRAILING) - 1))))

        # S8 — over a README that VIOLATES the sequence, the pair still lands and no authored byte
        # moves. This is the branch the whole corpus takes until the surgery unit lands, so it is the
        # common case rather than an edge one.
        t13 = os.path.join(base, "violator"); os.makedirs(t13)
        conf13 = _fixture(t13, spec_status="OPEN")
        rd13 = os.path.join(t13, "memory", "builds", "tOne", "README.md")
        write_text(rd13, read_text(rd13) + "\n## Afterword\n\nauthored prose below the region.\n")
        cmd_write(t13, conf13)
        arm("a violating README keeps its authored tail", "authored prose below the region.",
            lambda: read_text(rd13))
        arm("a violating README still gains its pairs", "True",
            lambda: str(all(mo in read_text(rd13) for _n, mo, _mc in _TRAILING)))

        # S4 — BOTH triggers. The second one is the arm an earlier draft of the spec had no rule for,
        # and it is the one the single corpus README carrying a plan pair actually trips.
        arm("slot walk names prose after the first generated marker",
            "authored content after the first generated marker",
            lambda: str(slot_violations(read_text(rd13), "x")))
        t14 = os.path.join(base, "planprose"); os.makedirs(t14)
        conf14 = _fixture(t14, spec_status="OPEN")
        rd14 = os.path.join(t14, "memory", "builds", "tOne", "README.md")
        write_text(rd14, read_text(rd14).replace(
            MARK_OPEN, PLAN_OPEN + "\n| # | unit |\n" + PLAN_CLOSE + "\n\nstray prose.\n\n" + MARK_OPEN))
        arm("slot walk names prose between the plan pair and the region",
            "authored content between the plan pair and the generated region",
            lambda: str(slot_violations(read_text(rd14), "x")))
        # S2 — the generator NEVER writes between the plan markers.
        cmd_write(t14, conf14)
        arm("the authored plan region survives a write verbatim", "| # | unit |",
            lambda: read_text(rd14))

        # A conforming README yields NO violations — the arm that keeps the walk from being vacuous.
        arm("a conforming README trips no trigger", "[]",
            lambda: str(slot_violations(
                read_text(rd12).replace(MARK_OPEN, PLAN_OPEN + "\n| # | Unit |\n" + PLAN_CLOSE
                                        + "\n\n" + MARK_OPEN, 1), "x")))


        # ---------------------------------------------------- TOOL-dFramedEntrypoint-1, trigger 3
        # S4 — the TOTAL-EXEMPTION hole. This is the arm that FAILED before this unit: a README with
        # no generated pair returned [] whatever it held. No live file reaches it, so it needs a
        # fixture or it is never exercised at all.
        arm("a README with no generated pair is a violation, not a pass",
            "no generated region pair",
            lambda: str(slot_violations("---\nslug: x\n---\n\n# x\n\n45 KB of prose.\n", "x")))
        arm("the no-pair violation fires even with canon off", "1",
            lambda: str(len(slot_violations("# x\n\nprose\n", "x", canon=False))))

        def build_canon_readme(slots, plan=True):
            """A build README whose authored half is `slots`, plus a valid generated pair.

            `plan` writes the authored roster pair, which TOOL-dHonouredPark-1 made MANDATORY on
            every tracked build README. It defaults ON because a fixture standing for a conforming
            file has to conform: four arms asserting [] were previously passing on a fixture that
            would red the live leg. Pass plan=False to exercise trigger 4 itself.
            """
            head = ["---", "slug: tOne", "node: t", "opened: 2026-01-01", "streams: s",
                    "roster: ARCH", "ids: ARCH-tOne-1", "---", "", "# tOne", ""]
            tail = ([PLAN_OPEN, "| # | Unit |", PLAN_CLOSE, ""] if plan else [])
            return "\n".join(head + slots + [""] + tail + [MARK_OPEN, MARK_CLOSE, ""])

        GOOD = ["## The problem this build exists to solve", "", "It states the problem.", "",
                "## Expected improvements", "", "- one improvement", "",
                "## Detriments if this is not built", "", "- one detriment", "",
                "## Build-level rules", "",
                "## Parked decisions", ""]
        arm("a canon-conforming README trips trigger 3 not at all", "[]",
            lambda: str(slot_violations(build_canon_readme(GOOD), "x", canon=True)))
        arm("the canon is OPT-IN — an unbound file is graded on position alone", "[]",
            lambda: str(slot_violations(build_canon_readme(
                GOOD + ["", "## Afterword", "", "anything at all"]), "x", canon=False)))
        arm("a heading outside the canon is named", "heading outside the canon: ## Afterword",
            lambda: str(slot_violations(build_canon_readme(
                GOOD + ["", "## Afterword", "", "prose"]), "x", canon=True)))
        arm("canonical slots out of order are named", "out of order",
            lambda: str(slot_violations(build_canon_readme(
                GOOD[4:] + GOOD[:4]), "x", canon=True)))
        arm("prose above the first canonical heading is named",
            "authored content between the title and the first canonical heading",
            lambda: str(slot_violations(build_canon_readme(["stray sentence.", ""] + GOOD),
                                        "x", canon=True)))
        arm("a required slot with an empty body is named",
            "empty body and may not: ## The problem this build exists to solve",
            lambda: str(slot_violations(build_canon_readme(
                ["## The problem this build exists to solve", ""] + GOOD[3:]), "x", canon=True)))
        arm("an OPTIONAL slot with an empty body is legal", "[]",
            lambda: str(slot_violations(build_canon_readme(GOOD), "x", canon=True)))
        # D2 — a DUPLICATED heading made the sequence compare return before any body check ran, so
        # one appended line disabled the entire canon while the leg printed clean.
        # M3's SCOPING, which shipped with no arm: with `h in canon_heads and` deleted, a repeated
        # NON-canonical heading is misreported as a duplicated canonical slot AND the accurate
        # message is suppressed by the early return. This arm reaches that guard; the duplicate arm
        # below does not, because a repeated CANONICAL heading trips both spellings identically.
        arm("a repeated NON-canonical heading says `outside the canon`, not `more than once`",
            "heading outside the canon: ## Notes",
            lambda: str(slot_violations(build_canon_readme(
                GOOD + ["", "## Notes", "", "p", "", "## Notes", "", "q"]), "x", canon=True)))
        arm("...and does NOT claim a canonical slot was duplicated", "False",
            lambda: str("more than once" in str(slot_violations(build_canon_readme(
                GOOD + ["", "## Notes", "", "p", "", "## Notes", "", "q"]), "x", canon=True))))
        arm("a canonical heading repeated is named, not silently disabling the body checks",
            "appears more than once",
            lambda: str(slot_violations(build_canon_readme(GOOD + ["", "## Build-level rules", ""]),
                                        "x", canon=True)))
        # D4 — --bump duplicated all five rows per run because its keep-filter read `## ` as a
        # comment. The two functions parse ONE grammar and must AGREE about it; that is the arm.
        # CALLS `cmd_bump` FOR REAL, twice, and asserts the row count is STABLE. Three rounds of
        # review went by with this uncovered because every earlier attempt RESTATED cmd_bump's filter
        # inline rather than running it — the verb wrote into the installed kit directory, so an arm
        # that called it would have rewritten this repo's own high-water file. `_SLOT_DATA_DIR` is
        # the seam that makes the real call possible; without it the only honest options were a
        # copy (which drifts, and had already drifted) or no arm at all.
        _bt = os.path.join(base, "bumpreal"); os.makedirs(_bt)
        _bconf = _fixture(_bt, spec_status="OPEN")
        _brd = "memory/builds/tOne/README.md"
        write_text(os.path.join(_bt, "memory", CONTRACT_REGISTRY),
                   _render_contract_fixture([(_brd, "bound")]))
        _bdir = os.path.join(base, "bumpdata"); os.makedirs(_bdir)
        write_text(os.path.join(_bdir, SLOT_LIMITS),
                   "# ceilings\n" + "\n".join(f"{h}\t9999" for h, _e, _b in SLOT_CANON) + "\n")
        write_text(os.path.join(_bdir, SLOT_HIGHWATER), "# high-water, seeded empty\n")

        # ------------------------------------------------- TOOL-dHonouredPark-1, trigger 4
        # THE PAIR IS MANDATORY, on every tracked build README and not on the contract's bound
        # subset. Owner ruling. Each of the three conditions is armed by NAME, because a single
        # "malformed" verdict sends a reader to diff a file against a rule it does not state.
        #
        # The discipline is the DRIVER's: exactly one open, exactly one close, open first. The
        # engine's own `_marker_index` returns the first match and has no notion of duplicates or
        # order, so an assertion built on it would accept what the driver refuses.
        arm("an ABSENT roster pair is named", "must carry",
            lambda: str(slot_violations(build_canon_readme(GOOD, plan=False), "x")))
        # R2-M2: the message no longer says DUPLICATED, because it was said over files where nothing
        # was duplicated — a whitespace-perturbed marker counted as absent and then blamed the count.
        arm("a roster pair that is not exactly one open and one close is named", "found 2 open and 1 close",
            lambda: str(slot_violations(build_canon_readme(GOOD)
                                        .replace(PLAN_OPEN, PLAN_OPEN + "\n" + PLAN_OPEN, 1), "x")))
        # R2-M2 / R2-L1 — a marker perturbed by whitespace is NOT absent and NOT duplicated, and the
        # count branch said both. These two arms are the branch's first failing case: it shipped with
        # no arm at all, so nobody had ever seen it red.
        arm("an INDENTED roster marker is named as not-the-marker-alone", "not the marker alone",
            lambda: str(slot_violations(build_canon_readme(GOOD)
                                        .replace(PLAN_OPEN, "  " + PLAN_OPEN, 1), "x")))
        # R3-M3 — the control probes the phrase the module ACTUALLY emits. It probed "DUPLICATED",
        # which R2-M2 had already retired, so it asserted the absence of a string nothing could
        # produce: a fixture passing by finding nothing, which is on this diff's own checklist.
        arm("...and is NOT also diagnosed by the marker-count branch", "False",
            lambda: str("not exactly one open and one close" in str(
                slot_violations(build_canon_readme(GOOD)
                                .replace(PLAN_OPEN, "  " + PLAN_OPEN, 1), "x"))))
        arm("a marker BOTH indented and trailed is still named", "not the marker alone",
            lambda: str(slot_violations(build_canon_readme(GOOD)
                                        .replace(PLAN_OPEN, "  " + PLAN_OPEN + " ", 1), "x")))
        arm("a perturbed marker does NOT suppress the canon findings", "outside the canon",
            lambda: str(slot_violations(build_canon_readme(
                GOOD + ["", "## Notes", "", "p"]).replace(PLAN_OPEN, "  " + PLAN_OPEN, 1),
                "x", canon=True)))
        arm("a TRAILING-SPACE roster marker is named the same way", "not the marker alone",
            lambda: str(slot_violations(build_canon_readme(GOOD)
                                        .replace(PLAN_OPEN, PLAN_OPEN + " ", 1), "x")))
        arm("a TRANSPOSED roster pair is named", "TRANSPOSED",
            lambda: str(slot_violations("\n".join(
                ["---", "slug: tOne", "---", "", "# tOne", ""] + GOOD
                + ["", PLAN_CLOSE, "| # | Unit |", PLAN_OPEN, "", MARK_OPEN, MARK_CLOSE, ""]), "x")))
        # AND IT IS NOT GATED ON `canon`. The contract registry declares which READMEs the heading
        # canon and the SLOT BUDGETS bind; a roster is neither, and binding trigger 4 to that subset
        # would leave a later deletion silently restoring the vacuous pass on every other build.
        arm("trigger 4 fires with canon OFF, like triggers 1 and 2", "must carry",
            lambda: str(slot_violations(build_canon_readme(GOOD, plan=False), "x", canon=False)))
        arm("a well-formed but EMPTY pair is LEGAL", "[]",
            lambda: str(slot_violations(build_canon_readme(GOOD)
                                        .replace("| # | Unit |", ""), "x")))

        def measure_bump_rows():
            global _SLOT_DATA_DIR
            _SLOT_DATA_DIR = _bdir
            try:
                cmd_bump(_bt, _bconf)
                cmd_bump(_bt, _bconf)
                return sum(1 for l in read_text(os.path.join(_bdir, SLOT_HIGHWATER)).split("\n")
                           if "\t" in l)
            finally:
                _SLOT_DATA_DIR = None

        arm("two --bump runs leave exactly one row per canonical slot, not two",
            str(len(SLOT_CANON)), lambda: str(measure_bump_rows()))
        arm("--bump keeps the file's comment lines across a round-trip", "high-water, seeded empty",
            lambda: read_text(os.path.join(_bdir, SLOT_HIGHWATER)))

        arm("a bullet slot carrying prose is named", "requires a bullet list: ## Expected improvements",
            lambda: str(slot_violations(build_canon_readme(
                GOOD[:6] + ["not a bullet."] + GOOD[7:]), "x", canon=True)))
        # The plan pair belongs to NO slot: the authored half must STOP at it, or its table is read
        # as body content of the last canonical slot.
        arm("the authored plan pair does not become body of the last slot", "[]",
            lambda: str(slot_violations("\n".join([
                "# tOne", ""] + GOOD + ["", PLAN_OPEN, "| # | unit |", PLAN_CLOSE, "",
                MARK_OPEN, MARK_CLOSE, ""]), "x", canon=True)))
        # The registry reader: absent file is the EMPTY SET here, and unit 3 turns that into a
        # refusal. Armed so the handover between the two units is visible rather than assumed.
        t16 = os.path.join(base, "registry"); os.makedirs(t16)
        conf16 = _fixture(t16, spec_status="OPEN")
        # INVERTED BY TOOL-dFramedEntrypoint-3, deliberately and in the unit that changed it. Unit 1
        # shipped an absent registry as the EMPTY SET — a pass — so that it did not depend on a file
        # unit 3 had not written yet. Unit 3 makes it a refusal. Leaving unit 1's arm asserting the
        # old behaviour would have been two arms disagreeing about one contract.
        arm("an absent contract registry now REFUSES (was the empty set until unit 3)", "is absent",
            lambda: read_contract_registry(t16, conf16))
        os.makedirs(os.path.join(t16, "memory", "project"), exist_ok=True)
        write_text(os.path.join(t16, "memory", CONTRACT_REGISTRY),
                   _render_contract_fixture([("memory/builds/tOne/README.md", "bound")], "# a comment\n"))
        arm("a registry row binds its path and comments are skipped",
            "memory/builds/tOne/README.md",
            lambda: str(read_contract_registry(t16, conf16)))

        # ------------------------------------- TOOL-dFramedEntrypoint-6, records inside their specs
        _R = {"path": "memory/builds/tOne/reviews/2026-08-01-review-tOne-1.md",
              "kind": "spec-audit", "ids": ["ARCH-tOne-1", "ARCH-tTwo-9"]}
        arm("the region renders a record RELATIVE to the spec's own directory",
            "](../reviews/2026-08-01-review-tOne-1.md)",
            lambda: render_spec_records("ARCH-tOne-1", [_R],
                                        "memory/builds/tOne/spec/2026-08-01-spec-tOne-1.md"))
        # The first cut fell back to the REPO-relative path for a cross-build record, which a reader
        # resolves against the spec's directory — so every cross-build edge linked to nothing.
        arm("a CROSS-BUILD record still resolves, which the repo-relative fallback did not",
            "](../../tOne/reviews/2026-08-01-review-tOne-1.md)",
            lambda: render_spec_records("ARCH-tTwo-9", [_R],
                                        "memory/builds/tTwo/spec/2026-08-01-spec-tTwo-9.md"))
        arm("the region names the OTHER ids a shared record serves", "ARCH-tTwo-9",
            lambda: render_spec_records("ARCH-tOne-1", [_R], "memory/builds/tOne/spec/x.md"))
        arm("a spec no record names renders the EXPLICIT empty case", "*No record names this unit.*",
            lambda: render_spec_records("ARCH-tOne-1", [], "memory/builds/tOne/spec/x.md"))
        arm("the pair is created ABOVE the first numbered section, never inside one", "True",
            lambda: str(add_spec_records_region("# t\n\n**Status:** X\n\n## 1. Goal\n\nbody\n")
                        .index(SPEC_RECORDS_OPEN) <
                        add_spec_records_region("# t\n\n**Status:** X\n\n## 1. Goal\n\nbody\n")
                        .index("## 1. Goal")))
        arm("the inversion keys a record on every id it names, not on its folder", "2",
            lambda: str(len(build_spec_record_index([{"records": [_R]}]))))

        # -------------------------------------------- TOOL-dFramedEntrypoint-3, the contract registry
        t18 = os.path.join(base, "contract"); os.makedirs(t18)
        conf18 = _fixture(t18, spec_status="OPEN")
        reg18 = os.path.join(t18, "memory", CONTRACT_REGISTRY)
        os.makedirs(os.path.dirname(reg18), exist_ok=True)
        trk18 = ["memory/builds/tOne/README.md"]

        def build_reg_check(body):
            write_text(reg18, body)
            return lambda: check_contract_registry(t18, conf18, trk18)

        # An ABSENT registry is a REFUSAL here — the behaviour unit 1 shipped as the empty set, and
        # this unit REPLACES it. Stated in both specs rather than left as two specs disagreeing.
        os.path.exists(reg18) and os.remove(reg18)
        arm("an absent registry refuses, replacing unit 1's empty set", "is absent",
            lambda: check_contract_registry(t18, conf18, trk18))
        # The registry is a ledger population (TOOL-dWitnessedBar-16 S7): its `exempt-pin:` line and the
        # reason refusal retired with the old grammar, and the exempt rows' shrink is the base compare's.
        arm("a tracked README named by no row refuses", "names neither a bound nor an exempt row",
            build_reg_check(_render_contract_fixture([])))
        arm("a row naming a path that is not a tracked README refuses", "stale row silently widens",
            build_reg_check(_render_contract_fixture([("memory/builds/tOne/README.md", "bound"),
                                                      ("memory/builds/ghost/README.md", "bound")])))
        arm("a row binding neither bound nor exempt refuses", "which is neither bound nor exempt",
            build_reg_check(_render_contract_fixture([("memory/builds/tOne/README.md", "pinned")])))
        arm("a path declared both bound and exempt refuses", "both bound and exempt",
            build_reg_check(_render_contract_fixture([("memory/builds/tOne/README.md", "bound"),
                                                      ("memory/builds/tOne/README.md", "exempt")])))
        arm("a row the factory refuses refuses", "the count is not a positive integer",
            build_reg_check(_render_contract_fixture([]) + "memory/builds/tOne/README.md\tbound\tx\tabcdef12\tseeded\n"))
        arm("a bound row passes", "None",
            lambda: str(build_reg_check(_render_contract_fixture([("memory/builds/tOne/README.md", "bound")]))()))
        # TOOL-aRepatriatedFork-21: the population is builds/<slug>/README.md and nothing deeper.
        _pop = ["memory/builds/tOne/README.md", "memory/builds/tOne/build/legacy/README.md",
                "memory/builds/tOne/spec/x.md", "memory/archive/README.md", ""]
        arm("a README below the build level is not a build README", "['memory/builds/tOne/README.md']",
            lambda: str(extract_build_readmes(_pop, "memory")))
        arm("a bound row is BOUND and an exempt row is not",
            "{'memory/builds/tOne/README.md'}",
            lambda: str(read_contract_rows(t18, conf18)[0]))

        # ------------------------------------------------ TOOL-dFramedEntrypoint-2, the slot budget
        # THE READER'S OWN TRAP, armed because it shipped broken for one commit: every canonical slot
        # heading starts with `#`, so a comment predicate keyed on `#` ate every data row and the
        # table parsed to EMPTY — which the leg then reported as five deliberate UNARMED slots.
        _tbl = os.path.join(base, "tbl.txt")
        write_text(_tbl, "# a real comment, no tab\n"
                         "## The problem this build exists to solve\t900\n"
                         "## Expected improvements\t\n")
        arm("a heading row is DATA even though it starts with a hash", "900",
            lambda: str(read_slot_table(_tbl).get("## The problem this build exists to solve")))
        arm("a line with no tab is the comment, and is skipped", "1",
            lambda: str(sum(1 for k in read_slot_table(_tbl) if "real comment" in k) + 1))
        arm("a row with no value is the ANNOUNCED unarmed state, not a missing row", "None",
            lambda: str(read_slot_table(_tbl)["## Expected improvements"]))
        # Both directions over the declaration, asserted whether or not anything is BOUND.
        arm("a limits table missing a canonical slot is a refusal", "has NO ROW for the canonical slot",
            lambda: check_slot_table({"## Expected improvements": 1}, "t.txt"))
        arm("a limits row for an unknown slot is a refusal", "which SLOT_CANON does not declare",
            lambda: check_slot_table({h: 1 for h, _e, _b in SLOT_CANON} | {"## Nope": 1}, "t.txt"))
        # The measured slice: authored only, and it STOPS at the roster pair.
        _sz = dict(measure_slot_sizes("\n".join(
            ["# t", ""] + GOOD + ["", PLAN_OPEN, "| # | a very wide authored roster row |", PLAN_CLOSE,
             "", MARK_OPEN, "generated bytes that must not be billed to a slot", MARK_CLOSE, ""])))
        arm("the last slot's slice stops at the roster pair, not the generated marker", "0",
            lambda: str(_sz["## Parked decisions"]))
        arm("a slot's size counts its authored body only", "22",
            lambda: str(_sz["## The problem this build exists to solve"]))

        # ------------------------------------------------ TOOL-dFramedEntrypoint-4, the order verb
        # The shipped regex ended `(?![0-9])`, which rejects a longer NUMBER and nothing else. Both
        # of these were PROBED against it before the change and both rendered a plausible step.
        arm("a hex-looking order value is refused, not read as 0", "not a positive integer",
            lambda: _parse_order("x · order 0x2 · y", "f.md"))
        arm("a digit-then-letter order value is refused, not read as its digit",
            "not a positive integer",
            lambda: _parse_order("x · order 2x · y", "f.md"))
        arm("a well-formed order value still parses", "3",
            lambda: str(_parse_order("x · base ab · order 3 · streams s", "f.md")))
        arm("an order value at the end of the header parses", "7",
            lambda: str(_parse_order("x · base ab · order 7", "f.md")))
        arm("an absent order verb is None, not an error", "None",
            lambda: str(_parse_order("x · base ab · streams s", "f.md")))
        # The duplicate refusal sat BELOW the early return in the first draft, so a header whose
        # first occurrence was well-formed never reached it: present, correct, and unreachable.
        arm("the order verb twice in one header is refused", "more than once",
            lambda: _parse_order("x · order 2 · order 3 · y", "f.md"))

        # S4/S5 — the roster carries ORDER and TIER, sorts by build order, and keeps the two cells
        # the unattended driver selects on: the link FIRST and the status as a whole |-delimited cell.
        t17 = os.path.join(base, "roster"); os.makedirs(t17)
        conf17 = _fixture(t17, spec_status="OPEN")
        sp17 = os.path.join(t17, "memory", "builds", "tOne", "spec")
        write_text(os.path.join(sp17, "2026-01-02-spec-tOne-2.md"),
                   "# ARCH-tOne-2 — second\n\n**Status:** OPEN · rev-1 · 2026-01-02 · node t · "
                   "Tier-1 · base abcdef12 · order 1\n")
        run("git", "add", "-A", cwd=t17)
        run("git", "commit", "-q", "-m", "r", "--no-verify", cwd=t17)
        reg17 = plan(t17, conf17)[0]["memory/builds/tOne/README.md"]
        arm("the roster header carries Order and Tier", "| Unit | Order | Tier | Status |",
            lambda: reg17)
        # SCOPED TO THE ROWS. The first spelling compared `reg17.index(...)` over the whole region
        # and read False on a correct sort, because both ids appear earlier in the `ids` roster line
        # than in the table. An arm that measures the wrong string fails honestly and proves nothing.
        _rows17 = [l for l in reg17.splitlines() if l.startswith("| [")]
        arm("an ordered unit sorts ahead of an unordered one", "True",
            lambda: str(_rows17[0].startswith("| [ARCH-tOne-2") and
                        _rows17[1].startswith("| [ARCH-tOne-1")))
        arm("a unit with no order verb renders an em-dash in that cell", "| — |", lambda: reg17)
        arm("the tier cell always renders a value", "| 1 | OPEN |", lambda: reg17)
        arm("the link cell stays FIRST, which the driver selects on", "True",
            lambda: str(all(l.startswith("| [") for l in reg17.split("\n")
                            if l.startswith("| [") or " — second](" in l)))

        # TOOL-dFramedEntrypoint-5 — the document inventory is GONE, and so are the two arms that
        # rendered it. What they were really watching is the record SELECTOR: the original defect
        # bucketed each record by its own filename, so no kind matched and the region rendered EMPTY
        # between two markers, which reads as "this build holds no records" rather than as a fault.
        # That watch is KEPT, moved onto the counted line that replaced the derived sentence — a
        # build holding records and reporting zero is the same mis-segmentation, said out loud.
        arm("the document inventory region is no longer rendered at all", "False",
            lambda: str("gen:build-docs" in render_region(
                [b for b in collect(t12, conf12) if b["slug"] == "tOne"][0])))

        # S10, as TOOL-dTotalRecall-6 S5 reads it — an edge to a build this tree does not hold is pending
        # and found nowhere, never red, until its build lands or is withdrawn: it renders, and prints.
        t15 = os.path.join(base, "badedge"); os.makedirs(t15)
        conf15 = _fixture(t15, spec_status="OPEN")
        rd15 = os.path.join(t15, "memory", "builds", "tOne", "README.md")
        write_text(rd15, read_text(rd15).replace("ids: ARCH-tOne-1", "ids: ARCH-tOne-1\nparents: tGhost"))
        run("git", "add", "-A", cwd=t15)
        # Rendered as `--write` renders it, `create_missing` true, since the fixture's README holds no edges
        # pair and `plan` adds one only then (TOOL-dSteadyHold-2 S4).
        arm("an edge to a build found nowhere renders as not in this tree", "tGhost (not in this tree)",
            lambda: plan(t15, conf15, create_missing=True)[0]["memory/builds/tOne/README.md"])
        arm("an edge to a build found nowhere prints pending, found nowhere", "tOne\tafter\ttGhost\tpending\tfound nowhere",
            lambda: _read_mode(cmd_print_relations, t15, conf15)[1])
        test_relations(arm)
        test_leg_rows(arm)
        test_process_answers(arm)
        # ---- the record->spec binding parser.
        # Every arm is a POSITIVE assertion on a classification, because the failure mode of a
        # head-scan is silence: a boundary set one line short reports "absent" for a conformant
        # record and nothing anywhere says so.
        tb = os.path.join(base, "bind"); os.makedirs(tb)
        bconf = {"MEMORY_ROOT": "memory", "FAMILIES": "tooling:TOOL playbook:PLAY"}

        def _rec(rel, body):
            p = os.path.join(tb, rel)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            write_text(p, body)
            return rel

        def _bind(rel):
            return read_bindings(tb, [rel], bconf)[rel]

        r1 = _rec("memory/builds/tOne/reviews/r.md",
                  "# t\n\n**Serves:** spec-audit TOOL-tOne-1 TOOL-tOne-2\n")  # census: kept cause-writer fixture: a record head its fixture plants
        arm("binding parses kind + ids", "bound", lambda: _bind(r1)["state"])
        arm("binding keeps both ids", "['TOOL-tOne-1', 'TOOL-tOne-2']", lambda: str(_bind(r1)["ids"]))

        r2 = _rec("memory/builds/tOne/reviews/r2.md",
                  "# t\n\n**Serves:** none — the build shipped before any spec existed\n")  # census: kept cause-writer fixture: a record head its fixture plants
        arm("none form with a reason is unbound", "unbound", lambda: _bind(r2)["state"])

        r3 = _rec("memory/builds/tOne/reviews/r3.md", "# t\n\n**Serves:** none\n")  # census: kept cause-writer fixture: a record head its fixture plants
        arm("bare none with no reason is malformed", "malformed", lambda: _bind(r3)["state"])

        r4 = _rec("memory/builds/tOne/reviews/r4.md", "# t\n\n**Serves:** postmortem TOOL-tOne-1\n")  # census: kept cause-writer fixture: a record head its fixture plants
        arm("an unknown kind token is malformed", "is not one of", lambda: _bind(r4)["why"])

        r5 = _rec("memory/builds/tOne/build/r5.md", "# t\n\n**Serves:** journal TOOL-tOne-2..4\n")  # census: kept cause-writer fixture: a record head its fixture plants
        arm("a range EXPANDS at authoring time", "['TOOL-tOne-2', 'TOOL-tOne-3', 'TOOL-tOne-4']",
            lambda: str(_bind(r5)["ids"]))

        r6 = _rec("memory/builds/tOne/reviews/r6.md",
                  "\n" * 13 + "**Serves:** spec-audit TOOL-tOne-1\n")  # census: kept cause-writer fixture: a record head its fixture plants
        arm("a Serves line past the head window is not read", "absent", lambda: _bind(r6)["state"])

        r7 = _rec("memory/builds/tOne/reviews/r7.md",
                  "# t\n\n```\n**Serves:** spec-audit TOOL-tOne-1\n```\n")  # census: kept cause-writer fixture: a record head its fixture plants
        arm("a FENCED example never parses as a binding", "absent", lambda: _bind(r7)["state"])

        r8 = _rec("memory/builds/tOne/build/r8.sh",
                  "#!/bin/sh\n# **Serves:** journal TOOL-tOne-1\n")  # census: kept cause-writer fixture: a record head its fixture plants
        arm("a non-markdown record binds through a comment marker", "bound", lambda: _bind(r8)["state"])

        r9 = _rec("memory/builds/tOne/reviews/r9.md",
                  "# t\n\n**Serves:** diff-review TOOL-tOne-1@rev-3 PLAY-tTwo-9\n")  # census: kept cause-writer fixture: a record head its fixture plants
        arm("a rev qualifier is accepted and normalised away",
            "['TOOL-tOne-1', 'PLAY-tTwo-9']", lambda: str(_bind(r9)["ids"]))
        arm("an id may reach into another build", "PLAY-tTwo-9", lambda: str(_bind(r9)["ids"]))

        r10 = _rec("memory/builds/tOne/reviews/r10.md", "# t\n\n**Serves:** journal TOOL-tOne-x\n")  # census: kept cause-writer fixture: a record head its fixture plants
        arm("a malformed id token is reported, not silently dropped", "TOOL-tOne-x",
            lambda: str(_bind(r10)["bad"]))

        r11 = _rec("memory/builds/tOne/reviews/r11.md",
                   "# t\n\n**Serves:** journal TOOL-tOne-1  <!-- inferred: single-spec build -->\n")  # census: kept cause-writer fixture: a record head its fixture plants
        arm("a trailing comment is a note, not a token", "['TOOL-tOne-1']", lambda: str(_bind(r11)["ids"]))
        arm("a trailing comment contributes no malformed token", "[]", lambda: str(_bind(r11)["bad"]))

        _rec("memory/builds/tOne/spec/s.md", "# TOOL-tOne-1 — the unit\n")
        _rec("memory/builds/tOne/spec/units/s2.md", "# PLAY-tTwo-9 — nested, any depth\n")
        arm("spec_ids resolves an H1 id at any depth under spec/", "PLAY-tTwo-9",
            lambda: str(sorted(spec_ids(tb, ["memory/builds/tOne/spec/s.md",
                                             "memory/builds/tOne/spec/units/s2.md"], bconf))))
        arm("a record is NOT a definition source", "[]",
            lambda: str(sorted(spec_ids(tb, [r1], bconf))))

        # The read-only property, asserted as an ON-DISK effect rather than an exit code: a
        # read-only verb that writes is the whole risk of that verb.
        t12 = os.path.join(base, "ro"); os.makedirs(t12)
        conf12 = _fixture(t12)
        cmd_write(t12, conf12)
        _before = {p: read_text(os.path.join(t12, p)) for p in
                   ("memory/LIVE.md", "memory/builds/tOne/README.md")}
        cmd_print_bindings(t12, conf12)
        arm("--print-bindings leaves every generated artifact byte-identical", "True",
            lambda: str(all(read_text(os.path.join(t12, p)) == v for p, v in _before.items())))

        # The S row: a BOUND record is not a finding, so nothing else in this output mentions it,
        # and check 21's filename-vs-header branch has no input without it.
        def _rows(tree, cf, resolve=None):
            import io as _io, contextlib as _cl
            buf = _io.StringIO()
            with _cl.redirect_stdout(buf):
                cmd_print_bindings(tree, cf, resolve)
            return buf.getvalue()

        t13 = os.path.join(base, "srow"); os.makedirs(t13)
        conf13 = _fixture(t13)
        p13 = os.path.join(t13, "memory/builds/tOne/reviews/2026-08-01-review-tOne-1.md")
        os.makedirs(os.path.dirname(p13), exist_ok=True)
        write_text(p13, "# r\n\n**Serves:** spec-audit ARCH-tOne-1\n")  # census: kept cause-writer fixture: a record head its fixture plants
        run("git", "add", "-A", cwd=t13)
        arm("a bound record emits an S row carrying kind and the resolved ids",
            "S\tmemory/builds/tOne/reviews/2026-08-01-review-tOne-1.md\tspec-audit\tARCH-tOne-1",
            lambda: _rows(t13, conf13))
        arm("--print-bindings still exits 0 with an S row present", "0",
            lambda: str(cmd_print_bindings(t13, conf13)))

        # TOOL-dTrueNorth-4 AC8 — THE DEVIATION KIND JOINED TO ITS FILE NAME, both ways, each mismatch an
        # A row naming it: a record named -deviation-<n>.md under another kind, and a deviation record
        # named off that grammar; one in the grammar is an S row. Against the base generator the first
        # is an S row and the other two are A rows for an unknown kind, so all three arms red there.
        t4d = os.path.join(base, "deviation"); os.makedirs(t4d)
        conf4d = _fixture(t4d)
        bd4 = "memory/builds/tOne/build/"
        for name, kind in (("2026-08-01-build-ARCH-tOne-1-deviation-1.md", "research"),
                           ("2026-08-01-build-ARCH-tOne-1-departure-2.md", "deviation"),
                           ("2026-08-01-build-ARCH-tOne-1-deviation-3.md", "deviation")):
            _rec4 = os.path.join(t4d, bd4 + name)
            os.makedirs(os.path.dirname(_rec4), exist_ok=True)
            write_text(_rec4, f"# d\n\n**Serves:** {kind} ARCH-tOne-1\n")  # census: kept cause-writer fixture: a record head its fixture plants
        run("git", "add", "-A", cwd=t4d)
        arm("TOOL-dTrueNorth-4 AC8 — a record named as a deviation under another kind is an A row naming it",
            "A\t" + bd4 + "2026-08-01-build-ARCH-tOne-1-deviation-1.md\tnamed as a deviation record",
            lambda: _rows(t4d, conf4d))
        arm("TOOL-dTrueNorth-4 AC8 — a deviation record named off the grammar is an A row naming it",
            "A\t" + bd4 + "2026-08-01-build-ARCH-tOne-1-departure-2.md\tServes kind deviation, and the file is "
            "not named", lambda: _rows(t4d, conf4d))
        arm("TOOL-dTrueNorth-4 AC8 — a deviation record in the grammar is an S row",
            "S\t" + bd4 + "2026-08-01-build-ARCH-tOne-1-deviation-3.md\tdeviation\tARCH-tOne-1",
            lambda: _rows(t4d, conf4d))

        # TOOL-dTrueNorth-5 AC4 — THE AUDIT PIN. The cutoff arms a P row per unpinned or over-pinned
        # id of a spec-audit record dated on or after it, and a Q row counting the records graded.
        # Five records, one per side of each line the branch draws: unpinned at the cutoff, pinned
        # above the header, pinned at it, a diff review, and a spec audit dated before the cutoff.
        # Against the base generator every arm here reds: it prints neither row.
        def _read_pin_rows(tree, cf, resolve=None):
            rows = _rows(tree, cf, resolve).splitlines()
            return "P=%d %s" % (sum(1 for r in rows if r.startswith("P\t")),
                                " ".join(r for r in rows if r.startswith("Q\t")))

        def _set_pin_cutoff(tree, value):
            cpath = os.path.join(tree, ".memory-tree.conf")
            kept = [ln for ln in read_text(cpath).split("\n") if not ln.startswith("SPEC_AUDIT_PIN_CUTOFF=")]
            write_text(cpath, "\n".join(kept).rstrip("\n") + f'\nSPEC_AUDIT_PIN_CUTOFF="{value}"\n')
            return load_conf(tree)

        t5p = os.path.join(base, "pin"); os.makedirs(t5p)
        _fixture(t5p)
        rv5 = "memory/builds/tOne/reviews/"
        for name, line in (("2026-01-01-review-ARCH-tOne-1-spec-audit.md", "spec-audit ARCH-tOne-1"),
                           ("2026-02-02-review-ARCH-tOne-1-over.md", "spec-audit ARCH-tOne-1@rev-5"),
                           ("2026-02-03-review-ARCH-tOne-1-held.md", "spec-audit ARCH-tOne-1@rev-1"),
                           ("2026-02-04-review-ARCH-tOne-1-diff.md", "diff-review ARCH-tOne-1"),
                           ("2025-12-31-review-ARCH-tOne-1-old.md", "spec-audit ARCH-tOne-1")):
            _rec5 = os.path.join(t5p, rv5 + name)
            os.makedirs(os.path.dirname(_rec5), exist_ok=True)
            write_text(_rec5, f"**Serves:** {line}\n\n# r\n")  # census: kept cause-writer fixture: a record head its fixture plants
        run("git", "add", "-A", cwd=t5p)
        conf5 = _set_pin_cutoff(t5p, "2026-01-01")
        arm("TOOL-dTrueNorth-5 AC4 — an unpinned spec-audit record dated AT the cutoff prints a P row",
            "P\t" + rv5 + "2026-01-01-review-ARCH-tOne-1-spec-audit.md\tARCH-tOne-1 carries no @rev-N pin",
            lambda: _rows(t5p, conf5))
        arm("TOOL-dTrueNorth-5 AC4 — a pin above its spec's header prints a P row naming both revisions",
            "P\t" + rv5 + "2026-02-02-review-ARCH-tOne-1-over.md\tARCH-tOne-1@rev-5 pins a revision its "
            "spec has not reached, header rev-1", lambda: _rows(t5p, conf5))
        arm("TOOL-dTrueNorth-5 AC4 — the held pin, the diff review and the pre-cutoff record print none, "
            "and Q counts the three spec audits graded", "P=2 Q\t3\t2026-01-01", lambda: _read_pin_rows(t5p, conf5))
        arm("TOOL-dTrueNorth-5 AC4 — read_bindings keeps the pin on the record", "{'ARCH-tOne-1': 1}",
            lambda: str(read_bindings(t5p, [rv5 + "2026-02-03-review-ARCH-tOne-1-held.md"], conf5)
                        [rv5 + "2026-02-03-review-ARCH-tOne-1-held.md"]["pins"]))
        arm("TOOL-dTrueNorth-5 AC4 — a blank cutoff prints no P row and a Q row saying off", "P=0 Q\t0\toff",
            lambda: _read_pin_rows(t5p, _set_pin_cutoff(t5p, "")))
        arm("TOOL-dTrueNorth-5 AC4 — a cutoff that is no date exits 2 naming the key",
            "2 build-index: SPEC_AUDIT_PIN_CUTOFF='soon'",
            lambda: (lambda cf: "%s %s" % (cmd_print_bindings(t5p, cf), _rows(t5p, cf).strip()))(
                _set_pin_cutoff(t5p, "soon")))
        # TOOL-dTrueNorth-5 AC6 — THE PAST-PIN LINE, judged only over the ids a record pins. Here the
        # highest pin, rev-5, is above the header, so nothing is past it and the count says one was judged.
        arm("TOOL-dTrueNorth-5 AC6 — a spec at or below its highest pin renders none, counting the pinned ids",
            "Ids whose spec moved past its audited revision: none — 1 of 1 unit id(s) carry a pin.",
            lambda: plan(t5p, _set_pin_cutoff(t5p, "2026-01-01"))[0]["memory/builds/tOne/README.md"])
        t5r = os.path.join(base, "pastpin"); os.makedirs(t5r)
        conf5r = _fixture(t5r)
        _spec5 = os.path.join(t5r, "memory/builds/tOne/spec/2026-08-01-spec-tOne-1.md")
        write_text(_spec5, read_text(_spec5).replace(" · rev-1 · ", " · rev-3 · "))
        _rec5 = os.path.join(t5r, rv5 + "2026-08-02-review-ARCH-tOne-1-spec-audit.md")
        os.makedirs(os.path.dirname(_rec5), exist_ok=True)
        write_text(_rec5, "**Serves:** spec-audit ARCH-tOne-1@rev-2\n\n# r\n")  # census: kept cause-writer fixture: a record head its fixture plants
        run("git", "add", "-A", cwd=t5r)
        arm("TOOL-dTrueNorth-5 AC6 — a spec whose header moved past its highest pin is named at the pin",
            "Ids whose spec moved past its audited revision: ARCH-tOne-1@rev-2.",
            lambda: plan(t5r, conf5r)[0]["memory/builds/tOne/README.md"])
        # TOOL-dFoldedAudit-6 AC7 — AN AUDIT'S OWN FOLD LEAVES THE PAST-PIN LINE, and only when EVERY revision
        # past the pin is one. A unit at rev-3 pinned at rev-1: both entries citing the record clears it,
        # through `plan`, so `root` reaches the read, and the rev-3 entry citing nothing keeps it at its pin.
        # Against a generator clearing a unit on its first citing entry the second arm reds.
        t6f = os.path.join(base, "auditfold"); os.makedirs(t6f)
        conf6f = _fixture(t6f)
        stem6f = "2026-08-02-review-ARCH-tOne-1-spec-audit"
        spec6f = os.path.join(t6f, "memory/builds/tOne/spec/2026-08-01-spec-tOne-1.md")
        body6f = read_text(spec6f).replace(" · rev-1 · ", " · rev-3 · ")
        rec6f = os.path.join(t6f, rv5 + stem6f + ".md")
        os.makedirs(os.path.dirname(rec6f), exist_ok=True)
        write_text(rec6f, "**Serves:** spec-audit ARCH-tOne-1@rev-1\n\n# r\n")  # census: kept cause-writer fixture: a record head its fixture plants

        def _set_fold_log(rev3):
            write_text(spec6f, body6f + f"\n## 9. Revision log\n\n- rev-2 · 2026-08-02 · §6 · folded from {stem6f}\n"
                                        f"- rev-3 · 2026-08-03 · §6 · {rev3}\n")
            run("git", "add", "-A", cwd=t6f)
            return plan(t6f, conf6f)[0]["memory/builds/tOne/README.md"]

        arm("TOOL-dFoldedAudit-6 AC7 — a unit whose every revision past its pin cites the audit leaves the line",
            "Ids whose spec moved past its audited revision: none — 1 of 1 unit id(s) carry a pin.",
            lambda: _set_fold_log(f"folded from {stem6f}"))
        arm("TOOL-dFoldedAudit-6 AC7 — one revision past the pin citing nothing keeps the unit, named at the pin",
            "Ids whose spec moved past its audited revision: ARCH-tOne-1@rev-1.",
            lambda: _set_fold_log("an edit no audit asked for"))

        # TOOL-dIndexedDesign-1 AC5 — `--audit-pins`: three units at rev-2, one pinned there, one below and one named
        # with no pin, beside a coverage-lens record that pins the third and is no audit; then an audit's own fold.
        # RED staged at the close by an unpinned unit read `current`.
        t1h = os.path.join(base, "auditpins"); os.makedirs(t1h)
        conf1h = _fixture(t1h)
        spec1h = os.path.join(t1h, "memory/builds/tOne/spec/2026-08-01-spec-tOne-1.md")
        body1h = read_text(spec1h).replace(" · rev-1 · ", " · rev-2 · ")
        for n in (1, 2, 3):
            write_text(spec1h.replace("tOne-1.md", f"tOne-{n}.md"), body1h.replace("ARCH-tOne-1", f"ARCH-tOne-{n}"))
        for name, serves in (("1-a", "spec-audit ARCH-tOne-1@rev-2"), ("2-b", "spec-audit ARCH-tOne-2@rev-1"),
                             ("3-c", "spec-audit ARCH-tOne-3"), ("3-d", "coverage-lens ARCH-tOne-3@rev-2")):
            rec1h = os.path.join(t1h, rv5 + f"2026-08-02-review-ARCH-tOne-{name}.md")
            os.makedirs(os.path.dirname(rec1h), exist_ok=True)
            write_text(rec1h, f"**Serves:** {serves}\n\n# r\n")  # census: kept cause-writer fixture: a record head its fixture plants
        run("git", "add", "-A", cwd=t1h)
        arm("TOOL-dIndexedDesign-1 AC5 — --audit-pins reads current, past and none, in unit order",
            "rc=0 ARCH-tOne-1\t2\tcurrent\nARCH-tOne-2\t2\tpast 1\nARCH-tOne-3\t2\tnone\nEND",
            lambda: "rc=%s %sEND" % _read_mode(cmd_audit_pins, t1h, conf1h, "tOne"))
        arm("TOOL-dIndexedDesign-1 AC5 — a slug no build holds is refused, naming it",
            "--audit-pins names no build of this tree: tNone", lambda: _read_mode(cmd_audit_pins, t1h, conf1h, "tNone")[1])
        write_text(spec1h.replace("tOne-1.md", "tOne-2.md"), body1h.replace("ARCH-tOne-1", "ARCH-tOne-2")
                   + "\n## 9. Revision log\n\n- rev-2 · 2026-08-02 · §6 · folded from 2026-08-02-review-ARCH-tOne-2-b\n")
        arm("TOOL-dIndexedDesign-1 S3 — a unit only its audit's own fold moved past the pin reads current",
            "ARCH-tOne-2\t2\tcurrent\n", lambda: _read_mode(cmd_audit_pins, t1h, conf1h, "tOne")[1])
        # TOOL-dIndexedDesign-38 AC20 — a blocked audit at the header revision, beside a clean one of the same revision and
        # one of a lower: the first reads `blocked` and the unit whose blocked pin is the lower one does not. RED staged at
        # the close by the verdict never read.
        for name, verdict, serves in (("4-e", "BLOCKED", "ARCH-tOne-1@rev-2"), ("5-f", "BLOCKED", "ARCH-tOne-3@rev-1"),
                                      ("6-g", "CLEAN", "ARCH-tOne-3@rev-2")):
            write_text(os.path.join(t1h, rv5 + f"2026-08-03-review-ARCH-tOne-{name}.md"),
                       f"## Verdict: {verdict}\n\n**Serves:** spec-audit {serves}\n")  # census: kept cause-writer fixture: a record head its fixture plants
        run("git", "add", "-A", cwd=t1h)
        arm("TOOL-dIndexedDesign-38 AC20 — --audit-pins reads a unit its newest audit blocked as blocked",
            "rc=0 ARCH-tOne-1\t2\tblocked\nARCH-tOne-2\t2\tcurrent\nARCH-tOne-3\t2\tcurrent\nEND",
            lambda: "rc=%s %sEND" % _read_mode(cmd_audit_pins, t1h, conf1h, "tOne"))
        # TOOL-dFoldedAudit-15 AC28 — THE GENERATOR CITES FROM THE JOIN'S POPULATION. One cited record clears
        # the unit under `reviews/` and clears nothing outside it, where its pin still counts. Against a
        # generator citing every `spec-audit` record the first arm reds.
        def _read_cited_past_pin(folder):
            _set_fold_log(f"folded from {stem6f}")
            rel = f"memory/builds/tOne/{folder}/{stem6f}.md"
            os.makedirs(os.path.join(t6f, os.path.dirname(rel)), exist_ok=True)
            write_text(os.path.join(t6f, rel), "**Serves:** spec-audit ARCH-tOne-1@rev-1\n\n# r\n")  # census: kept cause-writer fixture: a record head its fixture plants
            return str(derive_past_pin_ids([{"id": "ARCH-tOne-1", "rev": "3", "path": spec6f}],
                                           [{"kind": "spec-audit", "path": rel, "pins": {"ARCH-tOne-1": 1}}], t6f))

        arm("TOOL-dFoldedAudit-15 AC28 — a cited record outside reviews/ clears nothing, and its pin still counts",
            "['ARCH-tOne-1@rev-1']", lambda: _read_cited_past_pin("build"))
        arm("TOOL-dFoldedAudit-15 AC28 — the same record under reviews/ clears the unit", "[]",
            lambda: _read_cited_past_pin("reviews"))
        # TOOL-dFoldedAudit-6 AC5 — THE PREDICATE'S CASES, each over one record, its text naming FIX-xFix-1. The
        # two prefix arms red against either match dropping its boundary, the heading arm against a reader
        # finding the section by ordinal, and the continuation arm against a line-oriented entry.
        import design_lib as _dl6f

        def _check_fold(rev2, unit="FIX-xFix-1", revs=(2,), heading="## 9. Revision log",
                        stem="2026-10-21-review-FIX-xFix-2", text="names FIX-xFix-1"):
            return _dl6f.check_audit_fold(f"# s\n\n{heading}\n\n- rev-1 · initial\n- rev-2 · 2026-10-21 · §6 ·{rev2}\n",
                                          unit, revs, [f"memory/builds/bFix/reviews/{stem}.md"], lambda _p: text)

        arm("TOOL-dFoldedAudit-6 AC5 — a citation wrapped onto a continuation line is the entry's", "True",
            lambda: _check_fold(" a fold,\n  2026-10-21-review-FIX-xFix-2"))
        arm("TOOL-dFoldedAudit-6 AC5 — the section is found by its text, at any ordinal", "True",
            lambda: _check_fold(" 2026-10-21-review-FIX-xFix-2", heading="## 8. Revision log"))
        arm("TOOL-dFoldedAudit-6 AC5 — an empty revs is False", "False",
            lambda: _check_fold(" 2026-10-21-review-FIX-xFix-2", revs=range(3, 3)))
        arm("TOOL-dFoldedAudit-6 AC5 — a stem that is a prefix of the cited stem is no citation", "False",
            lambda: _check_fold(" 2026-10-21-review-FIX-xFix-26"))
        arm("TOOL-dFoldedAudit-6 AC5 — an id that is a prefix of the named id is no naming", "False",
            lambda: _check_fold(" 2026-10-21-review-FIX-xFix-2", text="names FIX-xFix-10"))
        # TOOL-dFoldedAudit-6 AC6 — ONE PREDICATE: the join holds design_lib's own object, and the past-pin
        # reader CALLS it, read from the function's tree because this arm's own text spells the name too.
        import deviation_join as _dj6f

        def _read_fold_callers():
            fn = next(node for node in ast.walk(ast.parse(read_text(os.path.abspath(__file__))))
                      if isinstance(node, ast.FunctionDef) and node.name == "derive_past_pin_ids")
            return any(isinstance(n, ast.Call) and getattr(n.func, "attr", None) == "check_audit_fold"
                       for n in ast.walk(fn))

        arm("TOOL-dFoldedAudit-6 AC6 — the join's predicate is design_lib's, and the past-pin reader calls it",
            "True True", lambda: f"{_dj6f.check_audit_fold is _dl6f.check_audit_fold} {_read_fold_callers()}")
        # TOOL-dTrueNorth-9 S4 — `_expand_ids` RETURNS A PAIR to all four callers, and the pins come
        # from `read_id_pins`. One arm per caller that unpacks two values: a spec header carrying both
        # backlog verbs, an ids list, and a record pinning one id twice beside a range. Against a
        # three-value `_expand_ids` each of the three raises ValueError on its unpack and reds.
        arm("TOOL-dTrueNorth-9 AC2 — a spec header carrying closes and advances reads both verbs",
            "closes=['ARCH-tOne-4'] advances=['ARCH-tOne-5']",
            lambda: (lambda u: f"closes={u['closes']} advances={u['advances']}")(parse_spec_text(
                "# ARCH-tOne-9 — a unit\n\n**Status:** INPROGRESS · rev-1 · 2026-08-01 · node a · Tier-2 · "
                "base 0123abcd · closes ARCH-tOne-4 · advances ARCH-tOne-5\n", "hdr.md", "ARCH")))
        arm("TOOL-dTrueNorth-9 AC2 — an ids list read through read_idlist keeps a pinned id and its "
            "continuation", "['ARCH-tOne-1', 'ARCH-tOne-3']",
            lambda: str(read_idlist(["ARCH-tOne-1@rev-2", "-3"], "ARCH")))
        t9p = os.path.join(base, "twopins"); os.makedirs(t9p)
        conf9p = _fixture(t9p)
        r9p = rv5 + "2026-08-02-review-ARCH-tOne-1-spec-audit.md"
        os.makedirs(os.path.join(t9p, rv5), exist_ok=True)
        write_text(os.path.join(t9p, r9p),
                   "**Serves:** spec-audit ARCH-tOne-1@rev-2 ARCH-tOne-1@rev-3 ARCH-tOne-2..3\n\n# r\n")  # census: kept cause-writer fixture: a record head its fixture plants
        run("git", "add", "-A", cwd=t9p)
        arm("TOOL-dTrueNorth-9 AC3 — a record pinning one id twice keeps the higher pin, and its range pins "
            "nothing", "{'ARCH-tOne-1': 3}", lambda: str(read_bindings(t9p, [r9p], conf9p)[r9p]["pins"]))
        # TOOL-dTrueNorth-20 AC8 (S9, S36) — THE DUPLICATE CASE: the repeated id folds in `read_bindings`,
        # first-seen order, and `_expand_ids` keeps its base return, the repeat included. Against a
        # `read_bindings` storing the list unchanged the first half reds; against a fold moved into
        # `_expand_ids` the second does.
        arm("TOOL-dTrueNorth-20 AC8 — a record serving one id twice reads it once in its ids, first-seen order, "
            "while _expand_ids on the same text returns all four",
            "ids=['ARCH-tOne-1', 'ARCH-tOne-2', 'ARCH-tOne-3'] expand=4",
            lambda: "ids=%s expand=%d" % (read_bindings(t9p, [r9p], conf9p)[r9p]["ids"], len(_expand_ids(
                "ARCH-tOne-1@rev-2 ARCH-tOne-1@rev-3 ARCH-tOne-2..3", _id_alternation(conf9p))[0])))
        # TOOL-dTrueNorth-13 AC4 — the REVIEWED PATHS decide which ids owe a pin, read at HEAD. Four
        # records over one committed tree: a design audit naming two committed build/ files owes none,
        # one naming the spec owes its id, one with no Reviewed: line owes every id, and one naming a
        # path absent at HEAD owes every id it serves. Against the base predicate, which owes every id
        # a pin, the design-only record prints a row and the count reads design=1.
        t13p = os.path.join(base, "reviewed"); os.makedirs(t13p)
        _fixture(t13p)
        b13 = "memory/builds/tOne/build/"
        s13 = "memory/builds/tOne/spec/2026-08-01-spec-tOne-1.md"
        for name in ("a.md", "b.md"):
            write_text(os.path.join(t13p, b13 + name), "# a design document\n")
        for name, serves, reviewed in (
                ("design", "ARCH-tOne-1", f"{b13}a.md@abc1234, {b13}b.md@def5678"),
                ("spec", "ARCH-tOne-1", f"{s13}@abc1234"),
                ("bare", "ARCH-tOne-1", ""),
                ("missing", "ARCH-tOne-1 ARCH-tOne-2", f"{b13}a.md@abc1234, {b13}gone.md@abc1234")):
            write_text(os.path.join(t13p, rv5 + f"2026-02-01-review-ARCH-tOne-1-{name}.md"),
                       f"**Serves:** spec-audit {serves}\n\n# r\n\n" + (f"Reviewed: {reviewed}\n" if reviewed else ""))  # census: kept cause-writer fixture: a record head its fixture plants
        run("git", "add", "-A", cwd=t13p)
        run("git", "commit", "-q", "-m", "r", "--no-verify", cwd=t13p)
        conf13p = _set_pin_cutoff(t13p, "2026-01-01")
        arm("TOOL-dTrueNorth-13 AC4 — a design-only audit owes no pin, a spec-reviewing one and one with no "
            "Reviewed: line owe their id, and a path absent at HEAD owes every id the record serves",
            "design=0 spec=1 bare=1 missing=2 Q\t4\t2026-01-01",
            lambda: (lambda rows: " ".join(
                "%s=%d" % (k, sum(1 for r in rows if r.startswith(f"P\t{rv5}2026-02-01-review-ARCH-tOne-1-{k}.md\t")))
                for k in ("design", "spec", "bare", "missing")) + " " + " ".join(
                r for r in rows if r.startswith("Q\t")))(_rows(t13p, conf13p).splitlines()))
        # TOOL-dTrueNorth-20 S17, superseding S4's window: the head is every unfenced line before the first
        # `## ` heading, so a line behind a ten-line provenance paragraph is read and one under a heading
        # is not. Against the twelve-line window the second value reads None.
        _prov20 = "**Serves:** x\n\n# a design audit\n\n" + "".join(f"provenance line {k}.\n" for k in range(10)) + "\n"  # census: kept cause-writer fixture: a record head its fixture plants
        arm("TOOL-dTrueNorth-13 S4 — read_reviewed_paths cuts each entry at its last @, keeps an empty one, "
            "reads the line behind a ten-line provenance paragraph, and none under a ## heading",
            "['memory/x/a.md', 'b.md', ''] ['a.md'] None",
            lambda: "%s %s %s" % (read_reviewed_paths("**Serves:** x\nReviewed: memory/x/a.md@abc1234, b.md@d, \n"),  # census: kept cause-writer fixture: a record head its fixture plants
                                  read_reviewed_paths(_prov20 + "Reviewed: a.md@abc1234\n"),
                                  read_reviewed_paths(_prov20 + "## Verdict: CLEAN\n\nReviewed: a.md@abc1234\n")))
        # TOOL-dTrueNorth-20 AC16 — the same record graded: a design audit whose Reviewed: line sits behind
        # that paragraph, naming the two committed build/ files, prints no P row for its design id.
        write_text(os.path.join(t13p, rv5 + "2026-02-01-review-ARCH-tOne-1-late.md"),
                   _prov20.replace("**Serves:** x", "**Serves:** spec-audit ARCH-tOne-1")  # census: kept cause-writer fixture: a record head its fixture plants
                   + f"Reviewed: {b13}a.md@abc1234, {b13}b.md@def5678\n")
        run("git", "add", "-A", cwd=t13p)
        run("git", "commit", "-q", "-m", "late", "--no-verify", cwd=t13p)
        arm("TOOL-dTrueNorth-20 AC16 — a design audit whose Reviewed: line follows a ten-line provenance "
            "paragraph owes its design id no pin", "late=0 Q\t5\t2026-01-01",
            lambda: (lambda rows: "late=%d %s" % (
                sum(1 for r in rows if r.startswith(f"P\t{rv5}2026-02-01-review-ARCH-tOne-1-late.md\t")),
                " ".join(r for r in rows if r.startswith("Q\t"))))(_rows(t13p, conf13p).splitlines()))
        # TOOL-dTrueNorth-14 AC1 to AC3 — THE WRITER TEST. Commit A holds a fixture harness lacking
        # renderAuditBinding; a branch from A commits an unpinned record; the trunk lands L, which adds
        # the function, and merges the branch after it. Then the trunk commits a record and stages a
        # third. Against the base predicate, which grades by filename date alone, the merged record
        # prints a P row and the Q row carries no fourth field.
        # TOOL-dTrueNorth-20 S7 — THE HARNESS IS THE FIXTURE'S, REACHED THROUGH A STAND-IN RESOLVER, so
        # these arms read no workflows kit of the machine's and run in any tree, an adopter holding the
        # memory-tree kit alone included; they used to skip there. The fixture keeps its harness in one
        # directory named for no kit, `harness/`, joined once from the fixture root, and the stub returns
        # that directory (TOOL-dTrueNorth-27 S5).
        t14w = os.path.join(base, "writers"); os.makedirs(t14w)
        _fixture(t14w)
        hd14 = os.path.join(t14w, "harness")
        h14 = os.path.join(hd14, "tier2-review.js")
        os.makedirs(hd14)
        write_text(h14, "export function review() {}\n")
        conf14w = _set_pin_cutoff(t14w, "2026-01-01")

        def _resolve_fixture14(*_args):
            return pathlib.Path(hd14)

        def _write_record14(msg, day=None):
            rel = rv5 + f"2026-02-0{day}-review-ARCH-tOne-1-spec-audit.md" if day else None
            if rel:
                os.makedirs(os.path.join(t14w, rv5), exist_ok=True)
                write_text(os.path.join(t14w, rel), "**Serves:** spec-audit ARCH-tOne-1\n\n# r\n")  # census: kept cause-writer fixture: a record head its fixture plants
            run("git", "add", "-A", cwd=t14w)
            if msg:
                run("git", "commit", "-q", "-m", msg, "--no-verify", cwd=t14w)
            return rel

        _write_record14("A")
        trunk14 = run("git", "rev-parse", "--abbrev-ref", "HEAD", cwd=t14w).strip()
        run("git", "checkout", "-q", "-b", "run", cwd=t14w)
        run14 = _write_record14("run", 2)
        run("git", "checkout", "-q", trunk14, cwd=t14w)
        write_text(h14, "export function review() {}\nexport function renderAuditBinding() {}\n")
        _write_record14("L")
        run("git", "merge", "-q", "--no-ff", "--no-edit", "run", cwd=t14w)
        arm("TOOL-dTrueNorth-14 AC1 — an unpinned record a branch committed before the pinning harness "
            "landed prints no P row once merged, and the Q row counts it exempt",
            "P=0 Q\t1\t2026-01-01\t1", lambda: _read_pin_rows(t14w, conf14w, _resolve_fixture14))
        # TOOL-dTrueNorth-20 AC6 — the stand-in decides: a stub returning the fixture harness, which lacked
        # the function at the record's adding commit, exempts it; a stub raising LookupError exempts
        # nothing, and --print-bindings prints the named SKIP line beside the Q row's `-` field and the
        # record's P row. Against a function reading the machine's kit whatever is injected, the second
        # prints no SKIP in gov and the first exempts nothing in an adopter.
        arm("TOOL-dTrueNorth-20 AC6 — a stub resolver returning a fixture harness lacking renderAuditBinding "
            "exempts the record", f"[{run14!r}]",
            lambda: str(sorted(derive_audit_writers(t14w, conf14w["MEMORY_ROOT"], {run14}, _resolve_fixture14) or ())))

        def _resolve_no_kit14(*_args):
            raise LookupError("the self-test's stub resolves no workflows kit")

        def _derive_quietly14(resolve):
            with contextlib.redirect_stdout(io.StringIO()):     # its SKIP line is the arm below's to read
                return derive_audit_writers(t14w, conf14w["MEMORY_ROOT"], {run14}, resolve)

        arm("TOOL-dTrueNorth-20 AC6 — a stub raising LookupError exempts nothing, and --print-bindings prints "
            "the SKIP line naming why, the Q row's - field and the record's P row",
            "none=True skip=True P=1 Q\t1\t2026-01-01\t-",
            lambda: (lambda out: "none=%s skip=%s %s" % (
                _derive_quietly14(_resolve_no_kit14) is None,
                out.count("build-index: SKIP audit-writer test — the workflows kit does not resolve") == 1
                and "the self-test's stub resolves no workflows kit" in out,
                (lambda rows: "P=%d %s" % (sum(1 for r in rows if r.startswith("P\t")),
                                           " ".join(r for r in rows if r.startswith("Q\t"))))(out.splitlines())))(
                _rows(t14w, conf14w, _resolve_no_kit14)))
        # TOOL-dTrueNorth-20 AC7 (S8) — a resolver answering an ABSOLUTE path in backslashes, as a Windows
        # resolver's `str()` does: the request is repo-relative POSIX, so the record is still exempt.
        # Against a request spelling the path as given, cat-file answers `missing` and nothing is exempt.
        arm("TOOL-dTrueNorth-20 AC7 — a stub answering an absolute backslash path still exempts the record",
            f"[{run14!r}]",
            lambda: str(sorted(derive_audit_writers(
                t14w, conf14w["MEMORY_ROOT"], {run14},
                lambda *_a: str(pathlib.Path(hd14).absolute()).replace("/", "\\")) or ())))
        _write_record14("main", 3)
        arm("TOOL-dTrueNorth-14 AC2 — an unpinned record the pinning harness wrote prints its P row",
            "P=1 Q\t2\t2026-01-01\t1", lambda: _read_pin_rows(t14w, conf14w, _resolve_fixture14))
        w14 = _write_record14(None, 4)
        arm("TOOL-dTrueNorth-14 AC3 — a staged record, which has no adding commit, prints its P row",
            f"P\t{w14}\tARCH-tOne-1 carries no @rev-N pin", lambda: _rows(t14w, conf14w, _resolve_fixture14))

        # TOOL-dTrueNorth-19 AC1 to AC4 — THE WRITER READ AT SCALE, AND ITS FAILURES, over one
        # fixture. One commit adds 601 unpinned records, every path at least 98 bytes, beside a
        # harness carrying renderAuditBinding; a branch drops the function and one record, then
        # re-adds that record beside one added there first; git resolves to a stub on `log`; a last
        # commit removes the harness and adds a record. Each reds on its own staged break: AC1 when
        # the paths go on argv, [WinError 206] on Windows only, since a POSIX argv holds 61 KB;
        # AC2 when the newest add is kept; AC3 when a failed log is an empty set or a traceback;
        # AC4 when a missing harness blob exempts its record. The harness is the fixture's, through a
        # stand-in resolver (TOOL-dTrueNorth-20 S7), in the child process too.
        t19 = os.path.join(base, "scale"); os.makedirs(t19)
        _fixture(t19)
        hd19 = os.path.join(t19, "harness")     # the harness directory, named for no kit, as t14w's
        h19 = os.path.join(hd19, "tier2-review.js")
        os.makedirs(hd19)
        write_text(h19, "export function review() {}\nexport function renderAuditBinding() {}\n")
        conf19 = _set_pin_cutoff(t19, "2026-01-01")

        def _resolve_fixture19(*_args):
            return pathlib.Path(hd19)

        def _write_record19(rel):
            write_text(os.path.join(t19, rel), "**Serves:** spec-audit ARCH-tOne-1\n\n# r\n")  # census: kept cause-writer fixture: a record head its fixture plants
            return rel

        def _run_commit19(msg):
            run("git", "add", "-A", cwd=t19)
            run("git", "commit", "-q", "-m", msg, "--no-verify", cwd=t19)

        os.makedirs(os.path.join(t19, rv5), exist_ok=True)
        recs19 = [_write_record19(rv5 + "2026-02-01-review-ARCH-tOne-1-padded-record-name-past-98-%03d-"
                                  "spec-audit.md" % n) for n in range(601)]
        _run_commit19("601 records")
        first_add19 = run("git", "rev-parse", "HEAD", cwd=t19).strip()
        arm("TOOL-dTrueNorth-19 AC1 — 601 graded records, every path at least 98 bytes, are read by one "
            "spawn: 601 P rows and a Q row exempting none",
            "long=True P=601 Q\t601\t2026-01-01\t0",
            lambda: f"long={min(len(r.encode('utf-8')) for r in recs19) >= 98} "
                    + _read_pin_rows(t19, conf19, _resolve_fixture19))
        run("git", "checkout", "-q", "-b", "readd", cwd=t19)
        write_text(h19, "export function review() {}\n")
        os.remove(os.path.join(t19, recs19[0]))
        _run_commit19("drop the function and one record")
        first19 = _write_record19(rv5 + "2026-02-02-review-ARCH-tOne-1-first-added-beside-the-re-add-"
                                  "spec-audit.md")
        _write_record19(recs19[0])
        _run_commit19("re-add")
        arm("TOOL-dTrueNorth-19 AC2 — a record deleted and re-added is keyed to its first adding commit, "
            "and only the record first added beside the re-add is exempt",
            f"[{first19!r}]",
            lambda: str(sorted(derive_audit_writers(t19, conf19["MEMORY_ROOT"], {recs19[0], first19},
                                                    _resolve_fixture19) or ())))
        # TOOL-dTrueNorth-20 AC29 (S32) — ONE ADDING-COMMIT READER: the re-added record's adding commit is
        # its OLDEST, the commit of the 601, read by `tree_lib.read_adding_commits`; the generator and the
        # deviation join both bind that one function and neither module spells a `--diff-filter=A` log of
        # its own. Against a caller keeping its own `git log`, the identity or the scan reds.
        import deviation_join as _dj20
        import tree_lib as _tl20

        _filter20 = "--diff-filter=" + "A"     # composed, so this scan's own needle is no literal it finds

        def _scan_own_log20(path):
            tree = ast.parse(read_text(path))
            return sorted({node.value for node in ast.walk(tree) if isinstance(node, ast.Constant)
                           and node.value == _filter20})

        arm("TOOL-dTrueNorth-20 AC29 — the re-added record's adding commit is its oldest, through the one "
            "reader both callers bind, and neither caller's module spells its own adding-commit log",
            "oldest=True one=True own=[] []",
            lambda: "oldest=%s one=%s own=%s %s" % (
                read_adding_commits(t19, f":(glob){conf19['MEMORY_ROOT']}/builds/*/reviews/**",
                                    {recs19[0]}).get(recs19[0]) == first_add19,
                read_adding_commits is _tl20.read_adding_commits is _dj20.read_adding_commits,
                _scan_own_log20(os.path.abspath(__file__)), _scan_own_log20(_dj20.__file__)))
        # AC3 — git RESOLVES TO A STUB on `log`: the spawn is redirected to a script that prints one
        # stderr line and exits 128, in-process here and through `--print-bindings` in a child,
        # which the same redirect, and the fixture's resolver, are installed in before the generator
        # runs as __main__.
        stub19 = os.path.join(base, "git_log_stub19.py")
        write_text(stub19, "import sys\nsys.stderr.write('fatal: the stub refuses git log\\n')\n"
                           "sys.exit(128)\n")
        shim19 = os.path.join(base, "git_log_shim19.py")
        write_text(shim19, "import os, pathlib, runpy, subprocess, sys\n_real = subprocess.run\n\n\n"
                           "def _resolve(argv, *a, **kw):\n"
                           "    if tuple(argv[:2]) == ('git', 'log'):\n"
                           f"        argv = (sys.executable, {stub19!r})\n"
                           "    return _real(argv, *a, **kw)\n\n\n"
                           "subprocess.run = _resolve\nsys.argv = sys.argv[1:]\n"
                           "sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))\n"
                           "import backlog\n_kit = backlog.resolve_kit_dir\n"
                           f"backlog.resolve_kit_dir = lambda home, *a: (pathlib.Path({hd19!r}) "
                           "if home == 'workflows' else _kit(home, *a))\n"
                           "runpy.run_path(sys.argv[0], run_name='__main__')\n")
        _real_run19 = subprocess.run

        def _read_failed_log19(redirect):
            def _resolve(argv, *a, **kw):
                if tuple(argv[:2]) == ("git", "log"):
                    return redirect(argv, *a, **kw)
                return _real_run19(argv, *a, **kw)

            subprocess.run = _resolve
            try:
                _rows(t19, conf19, _resolve_fixture19)
                return "no Problem raised"
            except Problem as exc:
                return (f"git-log={str(exc).startswith('`git log ')} "
                        f"stub={'fatal: the stub refuses git log' in str(exc)} "
                        f"start={'could not start' in str(exc)}")
            finally:
                subprocess.run = _real_run19

        def _run_stub19(argv, *a, **kw):
            return _real_run19((sys.executable, stub19), *a, **kw)

        def _run_unstartable19(argv, *a, **kw):
            raise FileNotFoundError(2, "the stub has no git to start", argv[0])

        arm("TOOL-dTrueNorth-19 AC3 — a git log exiting 128 raises Problem naming the command and its "
            "first stderr line", "git-log=True stub=True start=False",
            lambda: _read_failed_log19(_run_stub19))
        arm("TOOL-dTrueNorth-19 S2 — a git log that cannot start raises Problem naming the command",
            "git-log=True stub=False start=True", lambda: _read_failed_log19(_run_unstartable19))
        arm("TOOL-dTrueNorth-19 AC3 — --print-bindings exits 2 on that refusal, naming the stub's line",
            "rc=2 named=True",
            lambda: (lambda d: f"rc={d.returncode} named={'fatal: the stub refuses git log' in d.stdout}")(
                _real_run19((sys.executable, shim19, os.path.abspath(__file__), "--print-bindings"),
                            cwd=t19, capture_output=True, text=True, encoding="utf-8",
                            env=_build_git_env())))
        os.remove(h19)
        no_harness19 = _write_record19(rv5 + "2026-02-03-review-ARCH-tOne-1-added-where-no-harness-is-"
                                       "spec-audit.md")
        _run_commit19("remove the harness")
        arm("TOOL-dTrueNorth-19 AC4 — a record whose adding commit holds no harness prints its P row, and "
            "only the record a present harness lacking the function wrote is exempt",
            "absent=1 Q\t603\t2026-01-01\t1",
            lambda: (lambda rows: "absent=%d %s" % (
                sum(1 for r in rows if r.startswith(f"P\t{no_harness19}\t")),
                " ".join(r for r in rows if r.startswith("Q\t"))))(_rows(t19, conf19, _resolve_fixture19).splitlines()))
        # TOOL-dTrueNorth-20 AC30 (S33) — ONE BYTES READER: none of the three readers spells `cat-file`,
        # and each calls `tree_lib.read_blobs_at`. Against a function keeping its own batch parser, the
        # first half reds.
        import design_lib as _dl20

        def _scan_blob_reader20(path, name):
            fn = next(node for node in ast.walk(ast.parse(read_text(path)))
                      if isinstance(node, ast.FunctionDef) and node.name == name)
            doc = fn.body[0].value if fn.body and isinstance(fn.body[0], ast.Expr) else None   # prose, not a call
            spells = any(isinstance(n, ast.Constant) and n is not doc and isinstance(n.value, str)
                         and "cat-file" in n.value for n in ast.walk(fn))
            calls = any(isinstance(n, ast.Call) and getattr(n.func, "id", getattr(n.func, "attr", None)) == "read_blobs_at"
                        for n in ast.walk(fn))
            return f"{name}={'own' if spells else 'none'}/{'calls' if calls else 'no-call'}"

        arm("TOOL-dTrueNorth-20 AC30 — read_blobs_at_rev, read_spec_revisions and derive_audit_writers spell "
            "no cat-file and each calls tree_lib.read_blobs_at",
            "read_blobs_at_rev=none/calls read_spec_revisions=none/calls derive_audit_writers=none/calls",
            lambda: " ".join((_scan_blob_reader20(os.path.abspath(__file__), "read_blobs_at_rev"),
                              _scan_blob_reader20(_dl20.__file__, "read_spec_revisions"),
                              _scan_blob_reader20(os.path.abspath(__file__), "derive_audit_writers"))))

        # TOOL-dTrueNorth-23 AC1 to AC5 — THE KIT'S GLOB-PATHSPEC READERS STRIP THE FOUR PATHSPEC MODES.
        # The readers are DERIVED by `scan_glob_readers`, an `ast` walk of every module here, and must
        # equal the table below both ways; each row names the reader its probe calls, and this suite's
        # own fixtures are exempt by name. Over one fixture of the arm's own, a spec of two commits and a
        # backlog shard holding one row of the declared family, and the two fixtures S7 names below for
        # the two readers that read records (TOOL-dTrueNorth-31), each probe runs with
        # the four unset, then under each set to `1` and restored in a `finally`, and must give the
        # unset answer, which must not be empty. The env half reads the `env` each runner hands
        # `subprocess.run` with all four set. Against the base runner the literal mode reads every probe
        # empty and the env half finds all four keys; a planted reader the table lacks reds the walk.
        # NOT CHECKED: the behavioural half reds on `GIT_LITERAL_PATHSPECS` alone, because a `:(glob)`
        # pathspec answers alike under the other three on paths differing in no case; the env half is
        # what reds on each of the four.
        import design_lib as _dl23
        import row_grammar as _rg23
        import tree_lib as _tl23

        modes23 = ("GIT_LITERAL_PATHSPECS", "GIT_GLOB_PATHSPECS", "GIT_NOGLOB_PATHSPECS", "GIT_ICASE_PATHSPECS")
        t23 = os.path.join(base, "pathspec-modes"); os.makedirs(t23)
        conf23 = _fixture(t23)
        spec23 = "memory/builds/tOne/spec/2026-08-01-spec-tOne-1.md"
        write_text(os.path.join(t23, spec23), read_text(os.path.join(t23, spec23)) + "\nA second revision.\n")
        write_text(os.path.join(t23, "memory", "backlog", "ARCH.md"), "# backlog\n\n- ARCH-tOne-9 · OPEN · a row\n")
        # TOOL-dTrueNorth-32 S6: the backlog reader joins two pathspecs, the shards and every BACKLOG file,
        # so a build's BACKLOG.md holding its own row sits beside the shard, and each pathspec reads a row.
        write_text(os.path.join(t23, "memory", "builds", "tOne", "BACKLOG.md"),
                   "# tOne backlog\n\n- ARCH-tOne-8 · OPEN · a build's row\n")
        run("git", "add", "-A", cwd=t23)
        run("git", "commit", "-q", "-m", "a second revision and a row", "--no-verify", cwd=t23)
        # TOOL-dTrueNorth-31 S7 (AC7): each row CALLS the reader it names. `read_population` reads a
        # deviation fixture of the `audit-pin` plant, whose pinned review and the base's divergence prompt
        # each answer one of its two pathspecs, under the identity strip the arm sets, so no unattended kit
        # is read; its probe keeps the members those pathspecs date. The audit-writer row reads
        # TOOL-dTrueNorth-14's fixture, whose answer is its run record. Red against a row running a shared
        # helper in place of its reader, which a reader spawning its own git passes.
        # TOOL-dTrueNorth-32 S6 (AC6): each probe is empty unless each of its pathspecs read. The
        # population probe answers only when the kinds it read hold both `audit` and `handback`, and the
        # backlog probe only when it dates both ARCH-tOne-8 and ARCH-tOne-9, else an empty answer the arm
        # names. Red against the deviation fixture built without the audit-pin plant, and against t23
        # without its build's BACKLOG row.
        import routed_commits as _rc23

        dj23 = os.path.join(base, "deviation-population")
        _dj20.build_fixture(dj23, ["audit-pin"])
        djconf23, djcommits23 = _dj20.read_fixture_conf(dj23), _rc23.read_routed_commits(dj23, ["HEAD"])
        # TOOL-dLightToll-1: the pathspec both revision readers open with sits in `resolve_revision_paths`, so
        # that row's probe runs both. It empties the fixture's history store first, since a stored tally
        # answers with no log under the pathspec, and answers only when each reader read a revision.
        def _read_revisions23():
            remove_tree(os.path.join(t23, ".git", "history-verdicts"))
            texts = _dl23.read_spec_revisions(t23, [spec23], conf23["MEMORY_ROOT"])[spec23]
            tally = _dl23.read_carried_tallies(t23, [spec23], conf23["MEMORY_ROOT"])[spec23]
            return (texts, tally) if texts and tally else ()

        # TOOL-dSteadyHold-2 S5: the five readers the walk names that landed after this table. ratchet's root
        # confs and record_kinds' tracked paths read t23; `check_home` reds a directory home only where its
        # `<home>/**` glob lists a tracked file; record_origin's check reads its `written-same-build` plant and
        # answers only where no record reads uncommitted, which its landing-commit glob decides; the retrofit
        # progress reads its `two-populations` plant and answers only where `pa`'s seed commit was found.
        import ratchet as _ra23
        import record_kinds as _rk23
        import record_origin as _ro23
        import retrofit_progress as _rp23

        with _dj20.set_fixture_env():
            ro23 = _ro23.build_fixture(pathlib.Path(base, "record-origin"), "written-same-build")
        rp23 = _rp23.build_plant(pathlib.Path(base, "retrofit-progress"), "two-populations")

        probes23 = {
            "design_lib.resolve_revision_paths": _read_revisions23,
            "deviation_join.read_population":
                lambda: (lambda got: got if {kind for kind, _a, _s in got} >= {"audit", "handback"} else [])(
                    sorted((m["kind"], m["address"], m["sha"])
                           for m in _dj20.read_population(dj23, djconf23, djcommits23)[0]
                           if m["kind"] in ("audit", "handback") and m["sha"])),
            "gen_build_index.derive_audit_writers":
                lambda: sorted(derive_audit_writers(t14w, conf14w["MEMORY_ROOT"], {run14}, _resolve_fixture14) or ()),
            "row_grammar._build_backlog_pathspecs":
                lambda: (lambda seen: seen if {"ARCH-tOne-8", "ARCH-tOne-9"} <= set(seen) else {})(
                    _rg23.derive_first_seen(t23, conf23)),
            "ratchet.read_root_confs": lambda: _ra23.read_root_confs(t23),
            "record_kinds.read_tracked": lambda: _rk23.read_tracked(t23, "memory/builds/*/README.md"),
            "record_kinds.check_home": lambda: _rk23.check_home("memory/builds", "row probe23", "", t23),
            "record_origin.check_origin":
                lambda: (lambda got: got[0] if not any("uncommitted" in ln for ln in got[0]) else [])(
                    _ro23.check_origin(ro23)),
            "retrofit_progress.derive_progress":
                lambda: (lambda got: got if ("pa", "armed", 9, 5, 2) in got else [])(_rp23.derive_progress(rp23, 30)),
            "gen_build_index.cmd_selftest": None,    # the suite's own fixtures, exempt by name
        }

        def _read_under_modes23():
            saved = {m: os.environ.pop(m, None) for m in modes23}
            empty, moved = [], []
            try:
                for reader, probe in probes23.items():
                    if probe is None:
                        continue
                    want = probe()
                    if not want:
                        empty.append(reader)
                        continue
                    for mode in modes23:
                        os.environ[mode] = "1"
                        try:
                            got = probe()
                        finally:
                            del os.environ[mode]
                        if got != want:
                            moved.append(f"{reader} under {mode}")
            finally:
                os.environ.update({m: v for m, v in saved.items() if v is not None})
            return f"probed={sum(p is not None for p in probes23.values())} empty={empty} moved={moved}"

        _dj20.set_gen_strip(_dj20.IDENTITY_STRIP)     # the deviation row's, for this arm alone
        try:
            arm("TOOL-dTrueNorth-23 AC1 AC2 AC4 TOOL-dTrueNorth-31 AC7 — every glob-pathspec reader's probe, each "
                "calling the reader it names, gives its unset answer, never empty, under each of the four pathspec "
                "modes", "probed=9 empty=[] moved=[]", _read_under_modes23)
        finally:
            _dj20.set_gen_strip(None)

        def _read_runner_env23(call):
            handed = []

            def _run_captured23(argv, *a, **kw):
                handed.append(kw.get("env"))
                return subprocess.CompletedProcess(argv, 0, b"", b"")

            saved, real = {m: os.environ.get(m) for m in modes23}, subprocess.run
            os.environ.update({m: "1" for m in modes23})
            subprocess.run = _run_captured23
            try:
                call()
            finally:
                subprocess.run = real
                for m, v in saved.items():
                    if v is None:
                        os.environ.pop(m, None)
                    else:
                        os.environ[m] = v
            if not handed or any(env is None for env in handed):
                return f"spawns={len(handed)}, and a spawn handed no env inherits every mode"
            return f"reached={sorted({m for env in handed for m in modes23 if m in env})}"

        location23 = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
                      "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR", "GIT_NAMESPACE", "GIT_PREFIX")
        arm("TOOL-dTrueNorth-23 AC3 — with the four modes set, neither runner reading the kit's leak list hands "
            "one to subprocess.run, and the list holds the eight location variables and the four modes",
            "leaks=True read_git_output reached=[] _build_git_env reached=[]",
            lambda: "leaks=%s read_git_output %s _build_git_env %s" % (
                sorted(GIT_ENV_LEAKS) == sorted(location23 + modes23),
                _read_runner_env23(lambda: _tl23.read_git_output(t23, ("rev-parse", "HEAD"))),
                _read_runner_env23(lambda: run("git", "rev-parse", "HEAD", cwd=t23))))

        def _scan_age_walk23():
            fn = next(node for node in ast.parse(read_text(_rg23.__file__)).body
                      if isinstance(node, ast.FunctionDef) and node.name == "derive_first_seen")
            called = [node.func for node in ast.walk(fn) if isinstance(node, ast.Call)]
            via = any(getattr(f, "id", getattr(f, "attr", None)) == "read_git_output" for f in called)
            own = any(isinstance(f, ast.Attribute) and f.attr == "run" and getattr(f.value, "id", None) == "subprocess"
                      for f in called)
            return f"runner={via} own-spawn={own}"

        arm("TOOL-dTrueNorth-23 AC4 — the age walk reaches git through tree_lib.read_git_output and spawns none "
            "of its own", "runner=True own-spawn=False", _scan_age_walk23)

        def _scan_table23(kit):
            found = scan_glob_readers(kit)
            return (f"met={bool(found)} unlisted={sorted(set(found) - set(probes23))} "
                    f"stale={sorted(set(probes23) - set(found))}")

        arm("TOOL-dTrueNorth-23 AC5 — the kit's glob-pathspec readers, derived by an ast walk of every module, "
            "equal the arm's table both ways", "met=True unlisted=[] stale=[]",
            lambda: _scan_table23(os.path.dirname(os.path.abspath(__file__))))
        plant23 = os.path.join(base, "planted-kit"); os.makedirs(plant23)
        for name in os.listdir(os.path.dirname(os.path.abspath(__file__))):
            if name.endswith(".py"):
                shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), name),
                                os.path.join(plant23, name))
        write_text(os.path.join(plant23, "planted23.py"),
                   '"""A module docstring naming :(glob)memory/** is prose."""\n'
                   'PLANTED = ":(glob)memory/builds/*/spec/**"\n\n\n'
                   'def read_planted():\n    return ":(glob)memory/**"\n\n\n'
                   'def read_prose():\n    """It names :(glob)memory/** in prose only."""\n    return "memory/**"\n\n\n'
                   'async def read_async_prose():\n    """It names :(glob)memory/** in prose only."""\n'
                   '    return "memory/**"\n\n\n'
                   'class Planted:\n    """A class docstring naming :(glob)memory/** is prose."""\n\n'
                   '    PATHS = []\n    PATHS.append(":(glob)memory/builds/*/prompts/**")\n\n'
                   '    def read_method(self):\n        return ":(glob)memory/builds/*/reviews/**"\n\n\n'
                   'if True:\n    GUARDED = ":(glob)memory/backlog/**"\n\n\n'
                   'def outer_class():\n    class Inner:\n        P = ":(glob)memory/builds/**"\n    return Inner.P\n\n\n'
                   'def outer():\n    def inner():\n        return ":(glob)memory/**"\n    return inner\n\n\n'
                   'SPECS = []\nSPECS.append(":(glob)memory/backlog/*.md")\n')
        write_text(os.path.join(plant23, "planted23.txt"), 'TEXT = ":(glob)memory/**"\n')
        # TOOL-dTrueNorth-31 AC5 (S5): the class method and the constant guarded under `if True:` are
        # readers too. Red against the top-level walk, which names neither. TOOL-dTrueNorth-32 AC5 AC9
        # AC13 (S5, S9, S13), the charge rule: the class built inside `outer_class` is charged to that
        # function, the class-level `PATHS.append` to `Planted`, the module-level `SPECS.append` to the
        # module, and the constant `inner` returns to `inner` alone, never to `outer`. Red against a walk
        # stopping at a class nested in a function, which names no `outer_class`, against one naming no
        # expression statement, which names neither `planted23` nor `planted23.Planted`, and against a
        # walk charging a nested def's constant to its enclosing function, which names `planted23.outer`.
        # TOOL-dDeclaredLoop-82 AC8 (S8): `read_async_prose`'s docstring is charged to nothing, so the list
        # holds; red against a docstring set without `async def`, which names `planted23.read_async_prose`.
        arm("TOOL-dTrueNorth-23 AC5 TOOL-dTrueNorth-31 AC5 TOOL-dTrueNorth-32 AC5 AC9 AC13 — a planted module's "
            "glob-pathspec function, constant, class method, guarded constant, class in a function, class-level and "
            "module-level appends and nested def are readers the table lacks, each charged to exactly one name, "
            "and neither a docstring nor a file that is no module is one",
            "met=True unlisted=['planted23', 'planted23.GUARDED', 'planted23.PLANTED', 'planted23.Planted', "
            "'planted23.Planted.read_method', 'planted23.outer.inner', 'planted23.outer_class', "
            "'planted23.read_planted'] stale=[]",
            lambda: _scan_table23(plant23))

        # ---- the rendered Records table and the two coverage joins.
        # TOOL-dFramedEntrypoint-5 S4 classes (b) and (c). The RECORDS TABLE arm and the FOLDER
        # SENTENCE arm both lose their subject here. The sentence was the record selector's liveness
        # assertion — its absence is what nine arms watched for — so the watch moves onto the counted
        # line that replaced it, over the fixture that actually HOLDS a record. A build holding one
        # record and reporting zero is the same mis-segmentation the sentence used to reveal by
        # vanishing, and this says it out loud instead of inferring it from an absence.
        arm("the record selector reports a NON-ZERO count for a build that holds records",
            "Records: 1 bound to this build",
            lambda: plan(t13, conf13)[0]["memory/builds/tOne/README.md"])
        arm("the record count names how many FOLDERS the records sit in", "record folder(s)",
            lambda: plan(t13, conf13)[0]["memory/builds/tOne/README.md"])
        arm("the records TABLE is no longer rendered", "False",
            lambda: str("| Record | Kind | Serves |" in
                        plan(t13, conf13)[0]["memory/builds/tOne/README.md"]))
        # The record above serves the build's only id, so neither join has anything to report. A
        # positive-population arm: an empty table rendering silently is the failure that matters.
        arm("a fully-covered build STILL renders both joins, saying none", "True",
            lambda: str("Ids no record names: none" in
                        plan(t13, conf13)[0]["memory/builds/tOne/README.md"]))
        t14 = os.path.join(base, "gap"); os.makedirs(t14)
        conf14 = _fixture(t14)
        p14 = os.path.join(t14, "memory/builds/tOne/build/2026-08-01-build-tOne-1.md")
        os.makedirs(os.path.dirname(p14), exist_ok=True)
        write_text(p14, "# j\n\n**Serves:** journal ARCH-tOne-1\n")  # census: kept cause-writer fixture: a record head its fixture plants
        run("git", "add", "-A", cwd=t14)
        arm("a build whose only record is a journal names its id as never spec-audited",
            "Ids no `spec-audit` record has ever named: ARCH-tOne-1",
            lambda: plan(t14, conf14)[0]["memory/builds/tOne/README.md"])
        arm("...and its other join says `none`, because a journal DID name that id", "True",
            lambda: str("Ids no record names: none" in
                        plan(t14, conf14)[0]["memory/builds/tOne/README.md"]))
        t15 = os.path.join(base, "norec"); os.makedirs(t15)
        conf15 = _fixture(t15)
        arm("a build with NO records renders no table, and BOTH joins saying none", "True",
            lambda: str("| Record | Kind | Serves |" not in
                        plan(t15, conf15)[0]["memory/builds/tOne/README.md"]))
        arm("TOOL-dTrueNorth-5 AC6 — a build no record pins judges none, and its count says zero",
            "Ids whose spec moved past its audited revision: none — 0 of 1 unit id(s) carry a pin.",
            lambda: plan(t15, conf15)[0]["memory/builds/tOne/README.md"])
        # TOOL-dRetiredFork-18. This arm grades the EMISSION, which is the gap the two arms on
        # `_render_wrapped_ids` could not see: that helper passed in isolation for as long as
        # nothing called it, while a 24-unit build rendered 509- and 531-character gap lines. The
        # subject is therefore the rendered README's widest line, not the helper's return.
        t16 = os.path.join(base, "wide"); os.makedirs(t16)
        conf16 = _fixture(t16)
        d16 = os.path.join(t16, "memory/builds/tOne/spec")
        for n in range(2, 62):
            write_text(os.path.join(d16, "2026-08-01-spec-tOne-%d.md" % n),
                       "# ARCH-tOne-%d — a unit\n\n**Status:** INPROGRESS · rev-1 · 2026-08-01 · "
                       "node a · Tier-2 · base 0123abcd\n" % n)
        run("git", "add", "-A", cwd=t16)
        # SCOPED to the gap PARAGRAPHS, and both scopings were mistakes this arm made first.
        # A draft measured the widest line in the whole render and failed on the front-matter
        # `ids:` line at 398 characters, which check 7 does not grade — an arm whose population is
        # wider than the rule it grades reports a defect nobody owes. A second draft counted lines
        # beginning `Ids no `, which counts PARAGRAPH HEADS: a wrapped continuation carries ids and
        # no prefix, so a working wrap scored 2 and read as no wrap at all.
        def _extract_gap_para(head):
            body = plan(t16, conf16)[0]["memory/builds/tOne/README.md"].split("\n")
            i = next((n for n, x in enumerate(body) if x.startswith(head)), None)
            if i is None:
                return []
            out = [body[i]]
            for x in body[i + 1:]:
                if not x.strip():
                    break
                out.append(x)
            return out

        arm("a 61-unit build's gap paragraph wraps in the RENDER, not only in the helper", "True",
            lambda: str(max((len(x) for x in _extract_gap_para("Ids no record names:")), default=10 ** 6)
                        <= IDS_WRAP + 1))
        # ANTI-VACUITY. Without this the arm above passes on a build whose ids happen to fit, which
        # is what a 31-unit fixture did: 291 characters, one line, no wrap ever exercised.
        arm("...and the wrap actually happened, so the arm cannot pass on a short list", "True",
            lambda: str(len(_extract_gap_para("Ids no record names:")) > 1))
        arm("the spec-audit gap paragraph wraps too", "True",
            lambda: str(len(_extract_gap_para("Ids no `spec-audit` record has ever named:")) > 1
                        and max((len(x) for x in
                                 _extract_gap_para("Ids no `spec-audit` record has ever named:")),
                                default=10 ** 6) <= IDS_WRAP + 1))

        # TOOL-dRetiredFork-2 — the git-environment leak. Git exports GIT_DIR to every hook, and a
        # generator started from one inherits a pointer to a DIFFERENT repository, which it then
        # reads silently. Measured before the scrub was wired: with GIT_DIR naming a decoy, `--check`
        # died `build-index: not a git repo` at exit 2; with it, exit 0 and byte-identical output.
        def _run_under_decoy_git_dir():
            with tempfile.TemporaryDirectory() as decoy:
                saved = os.environ.get("GIT_DIR")
                os.environ["GIT_DIR"] = decoy
                try:
                    return run("git", "rev-parse", "--show-toplevel").strip()
                finally:
                    if saved is None:
                        os.environ.pop("GIT_DIR", None)
                    else:
                        os.environ["GIT_DIR"] = saved

        # ANTI-VACUITY: it asserts the REAL toplevel comes back, not merely that nothing raised. A
        # decoy that happened to resolve would still fail this.
        arm("an inherited GIT_DIR does not redirect the generator's git calls", "True",
            lambda: str(_run_under_decoy_git_dir()
                        == run("git", "rev-parse", "--show-toplevel").strip()))
        arm("...and GIT_DIR is not in the environment run() hands the subprocess", "True",
            lambda: str("GIT_DIR" not in _build_git_env()))

        # TOOL-dRetiredFork-3 — a PRESENT but unparseable header is not an ABSENT one. Before this,
        # both raised the same Problem, so a corrupted header read as a missing one and the index
        # regenerated around it.
        def _derive_kind_exc(body: str):
            try:
                parse_front_matter(_build_header(body), "tOne")
            except StaleHeader as exc:
                return exc
            except Problem:
                return None
            return None

        def _build_header(body: str) -> str:
            d = tempfile.mkdtemp(dir=base)   # under the block's TemporaryDirectory, removed with it
            p = os.path.join(d, "README.md")
            with open(p, "w", encoding="utf-8", newline="") as fh:
                fh.write(body)
            return p

        _good = ("---\nslug: tOne\nnode: t\nopened: 2026-09-02\nstreams: tooling\n"
                 "roster: TOOL\nids: TOOL-tOne-1\n---\n# t\n")

        def _derive_kind(body: str) -> str:
            try:
                parse_front_matter(_build_header(body), "tOne")
            except StaleHeader:
                return "StaleHeader"
            except Problem:
                return "Problem"
            return "parsed"

        arm("a conforming header parses", "parsed", lambda: _derive_kind(_good))
        # THE DISTINCTION ITSELF, and the reason this unit exists. Absent stays Problem; present
        # and malformed becomes StaleHeader. An arm asserting only the second would pass even if
        # BOTH raised StaleHeader, which is the collapse in the other direction.
        arm("an ABSENT header is a Problem, not a StaleHeader", "Problem",
            lambda: _derive_kind("# no front matter here\n"))
        arm("a PRESENT but indented key is a StaleHeader", "StaleHeader",
            lambda: _derive_kind(_good.replace("node: t", "  node: t")))
        arm("a header that never closes is a StaleHeader", "StaleHeader",
            lambda: _derive_kind("---\nslug: tOne\n# never closed\n"))
        arm("a StaleHeader carries the region for the report", "True",
            lambda: str(bool(getattr(_derive_kind_exc(_good.replace("node: t", "  node: t")), "region", ""))))

        def _read_waiver(body: str | None):
            d = tempfile.mkdtemp(dir=base)   # under the block's TemporaryDirectory, removed with it
            os.makedirs(os.path.join(d, "memory", "project"), exist_ok=True)
            if body is not None:
                with open(os.path.join(d, "memory", STALE_HEADER_WAIVER), "w",
                          encoding="utf-8", newline="") as fh:
                    fh.write(body)
            try:
                return str(read_stale_header_waiver(d, "memory", ["memory/builds/xFix/README.md"]))
            except Problem as exc:
                return str(exc)

        arm("an EMPTY waiver registry is not an error", "{}",
            lambda: _read_waiver("# only comments\n\n"))
        arm("a MISSING waiver registry REFUSES", "absent", lambda: _read_waiver(None))
        arm("a waiver row naming an untracked path REFUSES", "outlived",
            lambda: _read_waiver("memory/builds/ghost/README.md\t1\tabcdef12\tseeded\n"))
        arm("a waiver row the ledger factory refuses REFUSES", "not the key's fields",
            lambda: _read_waiver("memory/builds/xFix/README.md   a reason in the old grammar\n"))

        # TOOL-dDerivedDocket-6 — the two BACKLOG verbs, read through `backlog.py` and expanded by
        # this module's own `_expand_ids`. THE DARK ARM IS FIRST and is the one that matters here: a
        # header carrying NEITHER verb must parse exactly as it did before, or this unit moves the
        # corpus it was built not to touch.
        def _read_verbs(tail: str):
            p = os.path.join(base, "hdr.md")
            write_text(p, "# EXMP-aFoo-1 — a fixture spec\n\n"
                          "**Status:** SPECCED · rev-1 · 2026-09-14 · node d · Tier-2 · "
                          "base abc12345" + tail + "\n")
            got = parse_spec(p, "EXMP|OTHR")
            return f"closes={got['closes']} advances={got['advances']}"

        arm("a header carrying NEITHER verb parses with both lists empty", "closes=[] advances=[]",
            lambda: _read_verbs(" · streams tooling"))
        arm("a `closes` RANGE expands at parse time", "closes=['EXMP-aFoo-2', 'EXMP-aFoo-3', "
                                                     "'EXMP-aFoo-4']",
            lambda: _read_verbs(" · closes EXMP-aFoo-2..4"))
        arm("`advances` carries its own list", "advances=['EXMP-cBaz-3']",
            lambda: _read_verbs(" · closes EXMP-aFoo-2..4 · advances EXMP-cBaz-3"))
        arm("a malformed value REFUSES naming the file", "hdr.md: status header carries "
                                                         "`closes 2x`",
            lambda: _read_verbs(" · closes 2x"))
        arm("a SECOND `closes` REFUSES naming the file", "hdr.md: status header carries the "
                                                         "`closes` verb 2 times",
            lambda: _read_verbs(" · closes EXMP-aFoo-2 · closes EXMP-aFoo-3"))
        arm("one id under BOTH verbs REFUSES naming the file",
            "hdr.md: status header names EXMP-aFoo-2 under BOTH",
            lambda: _read_verbs(" · closes EXMP-aFoo-2 · advances EXMP-aFoo-2"))
        arm("a `closes` with no value REFUSES", "carries `closes` with no value",
            lambda: _read_verbs(" · closes · streams tooling"))

        # TOOL-dGroundRules-25 S37, S38 — a step's Parallel column, from two parsed fixture specs at
        # one order: `yes` only where their Files touched are disjoint and neither consumes the other.
        def _render_step(writes_b, edge_b="", writes_a=("tools/x/a.py",), arm_b=""):
            def spec(uid, writes, edge, arm=""):
                return (f"# {uid} — a fixture unit\n\n**Status:** SPECCED · rev-1 · 2026-09-14 · node d · "
                        f"Tier-2 · base abc12345 · order 1\n\n## 3. Non-goals (OUT)\n\n- none\n\n### Edges\n\n"
                        f"{edge or 'none'}\n\n## 4. Design\n\n"
                        + ("" if writes is None else "### Files touched (estimate)\n\n"
                           + "".join(f"- `{w}`\n" for w in writes)) + "\n## 5. Next\n"
                        + (f"\n## 7. Gates\n\n{arm}\n" if arm else ""))
            units = [parse_spec_text(spec("EXMP-aFoo-1", list(writes_a), ""), "a.md", "EXMP"),
                     parse_spec_text(spec("EXMP-aFoo-2", writes_b, edge_b, arm_b), "b.md", "EXMP")]
            return render_order({"units": units}).split("\n")[4]
        arm("two units whose Files touched name one path render `no`", "| 1 | `EXMP-aFoo-1`, `EXMP-aFoo-2` | no |",
            lambda: _render_step(["tools/x/a.py"]))
        arm("two units, one declaring a directory over the other's path, render `no`", "| no |",
            lambda: _render_step(["tools/x/"]))
        arm("two units with disjoint Files touched render `yes`", "| 1 | `EXMP-aFoo-1`, `EXMP-aFoo-2` | yes |",
            lambda: _render_step(["tools/y/b.py"]))
        arm("a unit consuming from its step's other unit renders `no`", "| 1 | `EXMP-aFoo-1`, `EXMP-aFoo-2` | no |",
            lambda: _render_step(["tools/y/b.py"], "- **consumes-from** `EXMP-aFoo-1` — its output"))
        # TOOL-dGroundRules-32 S13: a unit with no Files touched sub-head declared no write set.
        arm("a unit with no Files touched sub-head renders its step `unknown`",
            "| 1 | `EXMP-aFoo-1`, `EXMP-aFoo-2` | unknown |", lambda: _render_step(None))
        # TOOL-dWellOiledMachine-96 S3: an annotated arm line's suite path is its first path-shaped token,
        # so it meets the sibling's Files touched path. The two paths are this kit's own two files, each
        # spelled from its module's location (install-prefix leg).
        dl_rel, gbi_rel = ("/".join(pathlib.Path(m).resolve().parts[-3:]) for m in (design_lib.__file__, __file__))
        arm("an annotated `New arm:` line's suite path joins its unit's write set, so the step renders `no`",
            "| 1 | `EXMP-aFoo-1`, `EXMP-aFoo-2` | no |",
            lambda: _render_step([gbi_rel], writes_a=(dl_rel,),
                                 arm_b=f"New arm: {dl_rel} (its selftest) · covers AC1 · s · none"))

        # ------------------------------------------- TOOL-dDerivedDocket-7 — the family view
        # ONE fixture repo for every arm below. `_build_backlog_fixture` wipes and restages its memory
        # tree per call, so the arms are order-independent even though the `.git` is shared.
        bt = os.path.join(base, "backlogview"); os.makedirs(bt)
        ask2 = backlog.render_ask_row("EXMP-aFoo-2", "2026-09-01", "the second ask")
        ask10 = backlog.render_ask_row("EXMP-aFoo-10", "2026-09-01", "the tenth ask")
        ask3 = backlog.render_ask_row("EXMP-aFoo-3", "2026-09-02", "the terminal ask")
        wide = backlog.render_ask_row(
            "EXMP-aFoo-4", "2026-09-03",
            "a | pipe, a `deep/path/to/a/file.py` token and a [linked thing](../x.md) followed by "
            "enough prose to run past the excerpt cap with room to spare")
        closed3 = backlog.render_status_row("CLOSED", "EXMP-aFoo-3", "done", value="abc1234")
        spec_rel = "memory/builds/aFoo/spec/2026-09-01-spec-aFoo-1.md"
        foo_rel = "memory/builds/aFoo/BACKLOG.md"
        CORE = {
            "memory/builds/aFoo/README.md": _render_backlog_readme("aFoo"),
            spec_rel: _render_backlog_spec("EXMP-aFoo-1"),
            foo_rel: _render_backlog_file("aFoo", [ask2, ask10, ask3, wide], [closed3]),
            "memory/builds/aBar/README.md": _render_backlog_readme("aBar"),
            "memory/builds/aBar/spec/2026-09-01-spec-aBar-1.md": _render_backlog_spec("EXMP-aBar-1"),
            "memory/builds/aBar/BACKLOG.md": _render_backlog_file(
                "aBar", [backlog.render_ask_row("EXMP-aBar-5", "2026-09-01", "a bar ask")]),
            # THE FILING HOME: one tracked file, no README, and not a build.
            "memory/builds/aHome/BACKLOG.md": _render_backlog_file(
                "aHome", [backlog.render_ask_row("OTHR-aHome-1", "2026-09-01", "a home ask")]),
        }
        NOHOME = {k: v for k, v in CORE.items() if "/aHome/" not in k}

        # AC1 — one view per declared family, and the empty ones say so.
        conf_b = _build_backlog_fixture(bt, CORE)
        arts = plan(bt, conf_b)[0]
        arm("builds mode renders one view per DECLARED family",
            "['memory/backlog/EXMP.md', 'memory/backlog/FRTH.md', 'memory/backlog/OTHR.md', "
            "'memory/backlog/THRD.md']",
            lambda: str(sorted(k for k in arts if k.startswith("memory/backlog/"))))
        arm("a family with no live ask renders the EXPLICIT empty case, not an absent file",
            "*No live ask.*", lambda: arts["memory/backlog/THRD.md"])
        arm("every live ask appears exactly ONCE across the rendered views", "1 1 1 1 1",
            lambda: " ".join(str(sum(v.count(f"[{i}]") for k, v in arts.items()
                                     if k.startswith("memory/backlog/")))
                             for i in ("EXMP-aFoo-2", "EXMP-aFoo-4", "EXMP-aFoo-10",
                                       "EXMP-aBar-5", "OTHR-aHome-1")))

        # AC18 — the sort, the terminal exclusion and the summary cell, byte for byte.
        view = arts["memory/backlog/EXMP.md"]
        arm("the view sorts `-2` before `-10`, by NUMBER and not as a string", "True",
            lambda: str(view.index("[EXMP-aFoo-2]") < view.index("[EXMP-aFoo-10]")))
        arm("a TERMINAL ask is not listed, which is what the header promises", "False",
            lambda: str("[EXMP-aFoo-3]" in view))
        arm("the summary cell is reduced and cut at a space",
            "| a / pipe, a deep/path/to/a/file.py token and a linked thing followed by… |",
            lambda: [x for x in view.split("\n") if "EXMP-aFoo-4" in x][0])

        # AC2 — the anchor property, against the REAL grammar, with its own control.
        _anchor_at, _real_g, _why = backlog._resolve_anchor_at()
        if _anchor_at is None:
            print(f"arm SKIP  the view's anchor arms did not run — {_why}")
            fails.append("the anchor arms were SKIPPED, so the anchor property is unobserved")
        else:
            import id_grammar as _anchor_kit  # noqa: PLC0415 — deferred exactly as backlog.py's is
            # THE GRAMMAR IS BOUND TO THE FIXTURE, not to this repo. Bound to this repo it would
            # recognise none of the fixture's families, return nothing for every line, and pass by
            # finding nothing — the empty-classification shape this kit has measured twice.
            _g = _anchor_kit.grammar_for(bt)
            _view_lines = [x for k, v in arts.items() if k.startswith("memory/backlog/")
                           for x in v.split("\n")]
            arm("no line of any rendered view ANCHORS an id", "[]",
                lambda: str([x for x in _view_lines if _anchor_at(x, _g)]))
            arm("the same grammar DOES anchor a bare-id first cell — the control", "EXMP-aFoo-2",
                lambda: str(_anchor_at("| EXMP-aFoo-2 | OPEN | — | — | 2026-09-01 | x |", _g)))
            arm("no view line opens with a list marker", "[]",
                lambda: str([x for x in _view_lines if x.lstrip().startswith(("- ", "* "))]))

        # AC3 — one recipe constant, rendered into the header with the CALLER's prefix.
        _synth = "<!-- generated by KIT/HERE/gen_build_index.py --write — do not hand-edit -->"
        _probe = backlog.render_family_view("EXMP", (), backlog.Fold({}, {}, {}, {}), "memory",
                                            "KIT/HERE", _synth)
        arm("the view header quotes the recipe constant line for line", "True",
            lambda: str(all(("> " + line) in _probe.split("\n")
                            for line in backlog.render_relocation_recipe("KIT/HERE", "memory"))))
        arm("the view header spells no kit literal of its own", "False",
            lambda: str("%s/%s/" % (pathlib.Path(__file__).resolve().parent.parent.name, pathlib.Path(__file__).resolve().parent.name) in _probe))  # this install's own kit path, derived
        arm("an empty kit prefix REFUSES rather than rendering a command that cannot run",
            "empty derivation", lambda: backlog.render_relocation_recipe("", "memory"))
        arm("the view predicate's header SHAPE matches this install's own GEN_HEADER", "True",
            lambda: str(bool(backlog.VIEW_HEADER_RE.match(GEN_HEADER))))

        # AC4 and AC15 — every code `backlog.py` EXPORTS, staged one at a time. The loop iterates
        # that tuple rather than a list typed here, so a code added there with no reporting arm
        # reds this leg instead of disappearing from a check that still looks green.
        def _build_code_tree(code):
            files, cutoff = dict(CORE), "2099-01-01"
            if code == 1:
                files[foo_rel] = _render_backlog_file("aFoo", [backlog.render_ask_row(
                    "EXMP-aBar-7", "2026-09-01", "filed in the wrong folder")])
            elif code == 2:
                files[foo_rel] = _render_backlog_file("aFoo", [ask2, "- matches no declared row shape"])
            elif code == 3:
                files[foo_rel] = _render_backlog_file("aFoo", [ask2, ask2])
            elif code == 4:
                files[foo_rel] = _render_backlog_file("aFoo", [ask2], [
                    backlog.render_status_row("KEEP", "EXMP-aFoo-2", "one"),
                    backlog.render_status_row("KEEP", "EXMP-aFoo-2", "and another")])
            elif code == 5:
                files[foo_rel] = _render_backlog_file("aFoo", [ask2],
                                               ["- SPECCED · EXMP-aFoo-2 · a derived token"])
            elif code == 6:
                files[foo_rel] = _render_backlog_file("aFoo", [ask2], [backlog.render_status_row(
                    "BLOCKED", "EXMP-aFoo-2", "on itself", value="EXMP-aFoo-2")])
            elif code == 7:
                files[foo_rel] = _render_backlog_file("aFoo", [ask2], [backlog.render_status_row(
                    "KEEP", "EXMP-aFoo-9", "nobody filed it")])
            elif code == 8:
                files[foo_rel] = _render_backlog_file("aFoo", [ask2], [backlog.render_status_row(
                    "CLOSED", "EXMP-aFoo-2", "by nothing", value="EXMP-aFoo-88")])
            elif code == 9:
                cutoff = "2026-01-01"
                files[foo_rel] = _render_backlog_file(
                    "aFoo", [backlog.render_ask_row("EXMP-aFoo-1", "2026-09-01", "a spec H1 too")],
                    [backlog.render_sev_row("EXMP-aFoo-1", "LOW", "graded")])
            elif code == 10:
                files[spec_rel] = _render_backlog_spec("EXMP-aFoo-1", "CLOSED")
                files[foo_rel] = _render_backlog_file("aFoo", [ask2])
            elif code == 11:
                files[foo_rel] = _render_backlog_file("aFoo", [ask2], [backlog.render_status_row(
                    "REOPEN", "EXMP-aFoo-2", "of nothing that closes it", value="EXMP-aFoo-1")])
            elif code == 12:
                cutoff = "2026-01-01"
                files[foo_rel] = _render_backlog_file("aFoo", [backlog.render_ask_row(
                    "EXMP-aFoo-2", "2026-09-01", "no severity row anywhere")])
            elif code == 13:
                # A `seen` pinning a LINE and no commit — fix F6's own subject, and the one V13
                # case that needs no second row to stage.
                files[foo_rel] = _render_backlog_file("aFoo", [backlog.render_ask_row(
                    "EXMP-aFoo-2", "2026-09-01", "the second ask",
                    clauses=(("seen", "`bin/x.py`:23"),))])
            elif code == 14:
                cutoff = "2026-01-01"
                files[foo_rel] = _render_backlog_file(
                    "aFoo", [ask2], [backlog.render_sev_row("EXMP-aFoo-2", "LOW", "graded")])
            elif code == 15:
                cutoff = ""
            elif code == 16:
                cutoff = "2026-9-30"
            return files, cutoff

        for _code in backlog.VERDICT_CODES:
            _files, _cut = _build_code_tree(_code)
            _c = _build_backlog_fixture(bt, _files, cutoff=_cut)
            _rc_check, _out_check = _read_mode(cmd_check, bt, _c)
            _rc_write, _out_write = _read_mode(cmd_write, bt, _c)
            # THE FAILURE MESSAGE MUST NOT CONTAIN THE WANTED STRING. It did: the first spelling
            # returned `NO ARM FOR V7 rc=1 :: ...` on a miss, which CONTAINS `V7 rc=1`, so the arm
            # passed on the exact tree it was written to refuse. Staging the break — dropping one
            # code from the report — is what found it, which is the whole reason the break is staged.
            arm(f"--check reports V{_code} with its code and exits 1", f"V{_code} rc=1",
                lambda o=_out_check, r=_rc_check, k=_code:
                    (f"V{k} rc={r}" if f"    V{k} " in o
                     else f"that code reached no reporting arm · exit {r} :: {o}"))
            arm(f"--write renders every artifact over a V{_code} tree and exits 0", "rc=0",
                lambda r=_rc_write, o=_out_write: f"rc={r}" if r == 0 else f"rc={r} :: {o}")
            if _code in (15, 16):
                arm(f"V{_code} names the conf key it disarms", backlog.CUTOFF_KEY,
                    lambda o=_out_check: o)
        # TOOL-aLightenedLoop-6 AC6 — no stamp on a red write: V7's tree in its own folder, COMMITTED so
        # the render key answers, has no unmanaged file and no guarded view (the loop's own `--write`
        # arm above), so `rc == 0` is the guard's sole decider. RED with `rc == 0` deleted from the guard.
        _v7 = os.path.join(base, "v7stamp"); os.makedirs(_v7)
        _v7_files, _v7_cut = _build_code_tree(7)
        _v7_conf = _build_backlog_fixture(_v7, _v7_files, cutoff=_v7_cut)
        run("git", "commit", "-q", "-m", "v7", "--no-verify", cwd=_v7)
        _read_mode(cmd_write, _v7, _v7_conf)
        _v7_stamp = resolve_render_stamp(_v7)
        arm("TOOL-aLightenedLoop-6 AC6 — a --write whose verdicts exit 1 leaves no render stamp", "False",
            lambda: str(os.path.exists(_v7_stamp)) if _v7_stamp else "git named no stamp path")

        # AC5 and AC3's second half — the data-loss guard over an APPENDED authored row.
        _guard_conf = _build_backlog_fixture(bt, CORE)
        _read_mode(cmd_write, bt, _guard_conf)
        _vpath = os.path.join(bt, "memory", "backlog", "EXMP.md")
        _fresh = read_text(_vpath)
        _straggler = "- EXMP-aBar-9 · OPEN · a row a straggler merged in\n"
        write_text(_vpath, _fresh + _straggler)
        _rc_g, _out_g = _read_mode(cmd_write, bt, _guard_conf)
        arm("--write refuses a view carrying an authored row and exits 1", "rc=1",
            lambda: f"rc={_rc_g}")
        arm("the guarded view is left BYTE-unchanged", "True",
            lambda: str(read_text(_vpath) == _fresh + _straggler))
        arm("every OTHER artifact is still written", "True",
            lambda: str(os.path.isfile(os.path.join(bt, "memory", "backlog", "OTHR.md"))))
        arm("the guard names the offending line", "EXMP-aBar-9", lambda: _out_g)
        arm("the guard names all three recipe entry points", "True",
            lambda: str(all(v in _out_g for v in ("--relocate", "--repair", "--ingest"))))
        arm("the guard's message quotes the recipe constant byte for byte", "True",
            lambda: str(all(line in _out_g for line in
                            backlog.render_relocation_recipe(kit_rel(), "memory"))))
        _rc_gc, _out_gc = _read_mode(cmd_check, bt, _guard_conf)
        arm("--check names the same line", "EXMP-aBar-9", lambda: _out_gc)
        arm("--check does NOT offer --write as the remedy for a guarded view", "False",
            lambda: str("build-index DRIFT" in _out_gc))

        # AC16 — a conflict region whose two sides are both view rows is RE-RENDERED over.
        _rows = [x for x in _fresh.split("\n") if x.startswith("| [EXMP-")]
        write_text(_vpath, _fresh.rstrip("\n") + "\n<<<<<<< ours\n" + _rows[0]
                   + "\n=======\n" + _rows[1] + "\n>>>>>>> theirs\n")
        _rc_v, _out_v = _read_mode(cmd_write, bt, _guard_conf)
        arm("a view-against-view conflict is re-rendered over, at exit 0", "rc=0",
            lambda: f"rc={_rc_v}" if _rc_v == 0 else f"rc={_rc_v} :: {_out_v}")
        arm("the re-render announces itself rather than repairing in silence",
            "re-rendered over a view conflict", lambda: _out_v)
        arm("the re-rendered view equals a fresh render", "True",
            lambda: str(read_text(_vpath) == _fresh))
        write_text(_vpath, _fresh.rstrip("\n") + "\n<<<<<<< ours\n" + _rows[0]
                   + "\n=======\n" + _straggler.rstrip("\n") + "\n>>>>>>> theirs\n")
        _rc_m, _out_m = _read_mode(cmd_write, bt, _guard_conf)
        arm("a conflict region holding ONE id-leading row still trips the guard", "rc=1",
            lambda: f"rc={_rc_m}")
        arm("that guard names the line the grammar never emits", "EXMP-aBar-9", lambda: _out_m)

        # AC14 — an authored shard at a view path, carrying no generator header at all.
        write_text(_vpath, "# memory/backlog/EXMP.md — the old authored shard\n\n"
                           "- EXMP-aBar-9 · OPEN · a row nobody relocated\n")
        _shard = read_text(_vpath)
        _rc_s, _out_s = _read_mode(cmd_write, bt, _guard_conf)
        arm("an authored shard with NO generator header still trips the guard", "rc=1",
            lambda: f"rc={_rc_s}")
        arm("the take-theirs shard is left byte-unchanged", "True",
            lambda: str(read_text(_vpath) == _shard))
        arm("the guard names the shard's id-leading line", "EXMP-aBar-9", lambda: _out_s)

        # AC6 — the mode guard, from both of its sides.
        _sh = _build_backlog_fixture(bt, NOHOME, mode="shards")
        _rc_sh, _out_sh = _read_mode(cmd_check, bt, _sh)
        arm("a tracked BACKLOG.md under shards is a mode verdict", f"V{GUARD_MODE}",
            lambda: _out_sh)
        arm("the mode verdict names the file", "memory/builds/aFoo/BACKLOG.md", lambda: _out_sh)
        arm("--check exits 1 on the mode guard", "rc=1", lambda: f"rc={_rc_sh}")
        _sh2files = {k: v for k, v in NOHOME.items() if not k.endswith("/BACKLOG.md")}
        _sh2files[spec_rel] = _render_backlog_spec("EXMP-aFoo-1", tail=" · closes EXMP-aBar-5")
        _sh2 = _build_backlog_fixture(bt, _sh2files, mode="shards")
        _rc_sh2, _out_sh2 = _read_mode(cmd_check, bt, _sh2)
        arm("a `closes` header under shards is the same half-migration, seen from the spec side",
            f"V{GUARD_MODE}", lambda: _out_sh2)
        arm("it names the spec that carries the verb", "2026-09-01-spec-aFoo-1.md",
            lambda: _out_sh2)

        # AC7 — the archive guard, with the innocent neighbour it must not red.
        _a7 = dict(CORE)
        _a7["memory/archive/EXMP.2026-01.md"] = "# a rotated family shard\n"
        _a7["memory/archive/DECISIONS.2026-01.md"] = "# a rotated decision log\n"
        _rc_a, _out_a = _read_mode(cmd_check, bt, _build_backlog_fixture(bt, _a7))
        arm("a rotated backlog archive under builds is a verdict", f"V{GUARD_ARCHIVE}",
            lambda: _out_a)
        arm("the archive verdict names the file", "memory/archive/EXMP.2026-01.md",
            lambda: _out_a)
        arm("a rotated DECISION LOG archive raises nothing", "False",
            lambda: str("DECISIONS.2026-01.md" in _out_a))

        # AC8 — the filing home, and the refusal it must not retire for shards adopters.
        _c8 = _build_backlog_fixture(bt, CORE)
        _arts8 = plan(bt, _c8)[0]
        arm("a filing home's asks are collected", "OTHR-aHome-1",
            lambda: _arts8["memory/backlog/OTHR.md"])
        arm("a filing home reaches no LIVE.md row", "False",
            lambda: str("aHome" in _arts8["memory/LIVE.md"]))
        arm("a filing home reaches no ledger row", "False",
            lambda: str("aHome" in _arts8["memory/ledger/2026-09.md"]))
        _c8s = _build_backlog_fixture(bt, CORE, mode="shards")
        arm("the same folder under SHARDS still raises the no-README refusal",
            "no tracked README.md", lambda: plan(bt, _c8s))

        # AC9 — the roster scan, both modes, over one corpus.
        _f9 = dict(NOHOME)
        _f9["memory/backlog/EXMP.md"] = ("# the authored shard\n\n"
                                         "- EXMP-aBar-99 · OPEN · an id only this file names\n")
        _build_backlog_fixture(bt, _f9)
        _tracked9 = [p for p in run("git", "ls-files", "--", "memory/", cwd=bt).split("\n") if p]
        arm("the builds-mode roster scan reads no file under the backlog directory", "False",
            lambda: str(any("EXMP-aBar-99" in v for v in
                            rosters(bt, _tracked9, "memory", set(BL_FAMILIES),
                                    skip_backlog=True).values())))
        arm("the shards-mode roster scan still reads it — the control", "True",
            lambda: str(any("EXMP-aBar-99" in v for v in
                            rosters(bt, _tracked9, "memory", set(BL_FAMILIES)).values())))
        # TOOL-aMendedFleet-26 — a `missing:` id joins no roster; the plain citation beside it is the
        # control that the scan read the file at all.
        tm = os.path.join(base, "missing-form")
        os.makedirs(os.path.join(tm, "memory/builds/aFoo/spec"))
        with open(os.path.join(tm, "memory/builds/aFoo/spec/s.md"), "w", encoding="utf-8") as fh:
            fh.write("# EXMP-aFoo-1 — a unit\n\nCites EXMP-aBar-7 and missing:EXMP-aBar-8.\n")
        arm("a `missing:` id joins no roster, a plain citation still does", "['EXMP-aBar-7']",
            lambda: rosters(tm, ["memory/builds/aFoo/spec/s.md"], "memory", {"EXMP"}).get("aBar"))
        _ids_b = plan(bt, _build_backlog_fixture(bt, NOHOME))[0]
        _ids_s = plan(bt, _build_backlog_fixture(bt, NOHOME, mode="shards"))[0]
        arm("every build README's ids: renders identically in both modes", "True",
            lambda: str(all([x for x in _ids_b[k].split("\n") if x.startswith("ids:")]
                            == [x for x in _ids_s[k].split("\n") if x.startswith("ids:")]
                            for k in _ids_b if k.endswith("README.md"))))
        arm("a shards render produces no view artifact at all", "[]",
            lambda: str(sorted(k for k in _ids_s if k.startswith("memory/backlog/"))))

        # AC10 — the liveness line, every figure of it DERIVED from the fixture.
        _rc10, _out10 = _read_mode(cmd_check, bt, _build_backlog_fixture(bt, CORE))
        arm("the backlog liveness line prints counts that match the fixture",
            "backlog 6 ask(s) · 1 row(s) · 0 link(s) in 3 file(s) · 5 live · 0 verdict(s)",
            lambda: _out10)
        _rc10s, _out10s = _read_mode(cmd_check, bt, _build_backlog_fixture(bt, NOHOME, mode="shards"))
        arm("a shards tree ANNOUNCES its layout instead of printing a clean zero",
            "backlog layout is `shards`", lambda: _out10s)

        # AC11 and AC17 — the print modes.
        _c11 = _build_backlog_fixture(bt, CORE)
        _rc, _so, _se = _read_asks_run(bt, _c11, ["EXMP-aFoo-3"])
        arm("--asks <id> answers for a TERMINAL ask", "CLOSED", lambda: _so)
        arm("--asks <id> names the evidence that decided it", "abc1234", lambda: _so)
        arm("--asks exits 0 and its notices are on stderr", "rc=0 stderr=True",
            lambda: f"rc={_rc} stderr={'build-index: backlog' in _se}")
        _rc, _so, _se = _read_asks_run(bt, _c11, ["EXMP", "--all", "--json"])
        arm("--asks --json decodes as a WHOLE, with the pinned fields", "True",
            lambda: str(all(k in json.loads(_so)["asks"][0] for k in
                            ("id", "home", "file", "line", "filed", "unit", "status", "decided_by",
                             "sev", "closing", "declining", "holds", "live_specs"))))
        arm("--asks --json carries mode and examined", "builds 3",
            lambda: f"{json.loads(_so)['mode']} {json.loads(_so)['examined']}")
        arm("--asks --all lists the terminal ask too", "True",
            lambda: str(any(r["id"] == "EXMP-aFoo-3" for r in json.loads(_so)["asks"])))
        _rc, _so, _se = _read_asks_run(bt, _c11, ["--build", "aBar"])
        # ROWS, not cells. `count("| EXMP-")` counted the Decided-by cell as well, which made
        # a one-row answer read as two — and would have made a two-row answer read as one.
        def _read_row_count(text):
            return sum(1 for x in text.split("\n") if x.startswith("| EXMP-"))

        arm("--asks --build filters to one filing home", "rows=1 bar=True",
            lambda: f"rows={_read_row_count(_so)} bar={'EXMP-aBar-5' in _so}")
        _f11 = dict(CORE)
        _f11[foo_rel] = _render_backlog_file("aFoo", [ask2, ask10], [backlog.render_status_row(
            "BLOCKED", "EXMP-aFoo-2", "waiting on the other one", value="EXMP-aFoo-10")])
        _c11b = _build_backlog_fixture(bt, _f11)
        _rc, _so, _se = _read_asks_run(bt, _c11b, ["EXMP", "--status", "BLOCKED"])
        arm("--status prints only the matching row, at exit 0", "rows=1 blocked=True rc=0",
            lambda: f"rows={_read_row_count(_so)} blocked={'BLOCKED' in _so} rc={_rc}")
        _rc, _so, _se = _read_asks_run(bt, _c11b, ["EXMP", "--status", "NOPE"])
        arm("an unrecognised --status token refuses BY NAME on stderr and prints nothing",
            "rc=2 out='' named=True",
            lambda: f"rc={_rc} out='{_so}' named={'NOPE' in _se}")
        # A verdict-carrying tree, because the mode built to EXPLAIN a verdict must run while one
        # stands. And a refused tree, where there is no value to print at all.
        _f17 = dict(CORE)
        _f17[foo_rel] = _render_backlog_file("aFoo", [ask2, "- matches no declared row shape"])
        _f17["memory/" + STALE_HEADER_WAIVER] = \
            "memory/builds/aBar/README.md\t1\tabcdef12\tseeded\n"
        _f17["memory/builds/aBar/README.md"] = ("---\nslug: aBar\nthis line has no colon\n---\n"
                                                "\n# aBar\n\n" + MARK_OPEN + "\n"
                                                + MARK_CLOSE + "\n")
        _rc, _so, _se = _read_asks_run(bt, _build_backlog_fixture(bt, _f17), ["EXMP", "--all", "--json"])
        arm("a tolerated header and a fold verdict leave stdout decodable whole", "True",
            lambda: str(isinstance(json.loads(_so), dict)))
        arm("the tolerated-header line went to stderr, not to stdout", "True",
            lambda: str("tolerated by waiver" in _se and "tolerated by waiver" not in _so))
        arm("--asks exits 0 while a fold verdict stands", "rc=0", lambda: f"rc={_rc}")
        _f17b = dict(CORE)
        _f17b["memory/builds/aBar/README.md"] = "not front matter at all\n"
        _rc, _so, _se = _read_asks_run(bt, _build_backlog_fixture(bt, _f17b), ["EXMP", "--json"])
        arm("a collect() REFUSAL exits 1 with nothing on stdout", "rc=1 out=''",
            lambda: f"rc={_rc} out='{_so}'")
        arm("the refusal itself is on stderr", "no front matter", lambda: _se)

        # AC12 — the excerpt key.
        arm("BACKLOG_EXCERPT_CHARS=0 refuses by name", "BACKLOG_EXCERPT_CHARS='0'",
            lambda: plan(bt, _build_backlog_fixture(bt, CORE, excerpt="0")))
        arm("BACKLOG_EXCERPT_CHARS=abc refuses by name", "BACKLOG_EXCERPT_CHARS='abc'",
            lambda: plan(bt, _build_backlog_fixture(bt, CORE, excerpt="abc")))
        arm("a DECLARED excerpt re-cuts the summary",
            "| a / pipe, a deep/path/to/a/file.py… |",
            lambda: [x for x in plan(bt, _build_backlog_fixture(bt, CORE, excerpt="40"))[0]
                     ["memory/backlog/EXMP.md"].split("\n") if "EXMP-aFoo-4" in x][0])

    # ------------------------------------ TOOL-dDerivedDocket-15 — the ask envelope
    # THE CLAUSE GRAMMAR IS GRADED THROUGH THIS FILE'S SELFTEST and not through `backlog.py`'s,
    # because the criteria that own it ask what `--check`, `--asks --tsv` and `--new-build` do with
    # a clause — and only this module has those. The parser arms below call into that module
    # directly, so the grammar is still asserted where a reader of a fixture can see the row.
    _g15 = backlog.build_grammar(BL_FAMILIES)
    #: A locator whose path EXISTS in every fixture below, so R4 turns on the clause rather than on
    #: which file a fixture happened to write.
    _SEEN_HERE = ("seen", "`memory/builds/aFoo/README.md`@abc1234")
    _ACCEPT = ("accept", "the row says what done looks like")

    # AC1 — the tail, read right to left, with the collision that makes a misread LOUD.
    _ac1_row = backlog.extract_row(backlog.render_ask_row(
        "EXMP-aFoo-3", "2026-09-15", "push-main.sh reports a gate RED as a network failure",
        pointer="`bin/lander-granted.sh`",
        clauses=(("seen", "`bin/lander-granted.sh`@7484d8d7:23"),
                 ("accept", "a RED bar prints GATE FAIL and exits non-zero"),
                 ("out", "retry policy"))), _g15)
    arm("the §4 example ask yields its three clauses, its pointer and its text",
        "clauses=3 seen=['`bin/lander-granted.sh`@7484d8d7:23'] "
        "pointer=`bin/lander-granted.sh` text=push-main.sh reports a gate RED as a network failure",
        lambda: f"clauses={len(_ac1_row.extra['clauses'])} "
                f"seen={backlog.read_clause_values(_ac1_row.extra['clauses'], 'seen')} "
                f"pointer={_ac1_row.extra['pointer']} text={_ac1_row.why}")
    # THE COLLISION FIXTURE: the ask TEXT itself ends ` · out `, ahead of the two real clauses. Read
    # left to right, that `out` would swallow both of them and the ask would grade as carrying no
    # acceptance — silently. Read right to left it costs the writer exactly one clause, and the
    # empty value it leaves behind is what V13 names.
    _ac1_collide = backlog.render_ask_row(
        "EXMP-aFoo-4", "2026-09-15", "the real text · out",
        clauses=(_SEEN_HERE, ("accept", "it works")))
    _ac1_bad = backlog.extract_row(_ac1_collide, _g15)
    arm("a TEXT ending in a clause label still yields the REAL seen and accept, read from the right",
        "text=the real text seen=1 accept=['it works'] out=['']",
        lambda: f"text={_ac1_bad.why} "
                f"seen={len(backlog.read_clause_values(_ac1_bad.extra['clauses'], 'seen'))} "
                f"accept={backlog.read_clause_values(_ac1_bad.extra['clauses'], 'accept')} "
                f"out={backlog.read_clause_values(_ac1_bad.extra['clauses'], 'out')}")
    _ac1_legacy = backlog.extract_row(
        backlog.render_ask_row("EXMP-aFoo-6", "2026-01-01", "a legacy ask with no tail"), _g15)
    arm("a clause-free legacy row yields the fields the view unit yielded, and no clause",
        "cls=ask text=a legacy ask with no tail clauses=() pointer= unit=False",
        lambda: f"cls={_ac1_legacy.cls} text={_ac1_legacy.why} "
                f"clauses={_ac1_legacy.extra['clauses']} pointer={_ac1_legacy.extra['pointer']} "
                f"unit={_ac1_legacy.extra['unit']}")

    with tempfile.TemporaryDirectory() as envbase:
        et = os.path.join(envbase, "envelope")
        os.makedirs(et)

        def _render_env_readme(slug):
            """A fixture build README carrying the AUTHORED roster pair the slot contract makes
            mandatory on every tracked build README, which `_render_backlog_readme` predates."""
            return ("---\nslug: " + slug + "\nnode: a\nopened: 2026-09-01\nstreams: tool\n"
                    "roster: EXMP\nids: EXMP-" + slug + "-1\n---\n\n# " + slug + "\n\n"
                    + PLAN_OPEN + "\n" + PLAN_CLOSE + "\n\n" + MARK_OPEN + "\n" + MARK_CLOSE + "\n")

        def _build_env_tree(foo_asks=(), foo_rows=(), bar_asks=(), bar_rows=(), bar_tail=""):
            """The two-build corpus every arm below is graded over. ONE shape, so an arm that
            changes a row cannot also be changing which files exist."""
            return {
                "memory/builds/aFoo/README.md": _render_env_readme("aFoo"),
                "memory/builds/aFoo/spec/2026-09-01-spec-aFoo-90.md":
                    _render_backlog_spec("EXMP-aFoo-90"),
                "memory/builds/aFoo/BACKLOG.md": _render_backlog_file("aFoo", foo_asks, foo_rows),
                "memory/builds/aBar/README.md": _render_env_readme("aBar"),
                "memory/builds/aBar/spec/2026-09-01-spec-aBar-80.md":
                    _render_backlog_spec("EXMP-aBar-80", tail=bar_tail),
                "memory/builds/aBar/BACKLOG.md": _render_backlog_file("aBar", bar_asks, bar_rows),
            }

        # TOOL-aMendedFleet-10 AC4 and AC2 — `--path` over five asks, and the byte-measured
        # summary. Three reach `tools/x/run.sh` (a DIRECTORY pointer, a pinned `seen`, a `matching`
        # `seen`); the fourth points relative to the memory root; the fifth is the near-miss whose
        # `tools/xx/` would match a character prefix and must not match a whole-segment one.
        _pf_long = "a" * 155 + "—" * 81 + "bb"
        _pf_files = _build_env_tree(
            foo_asks=[
                backlog.render_ask_row("EXMP-aFoo-1", "2026-09-01", "dir pointer", pointer="`tools/x/`"),
                backlog.render_ask_row("EXMP-aFoo-2", "2026-09-02", "pinned seen",
                                       clauses=(("seen", "`tools/x/run.sh`@abc1234:7"),
                                                ("data", "handed=k1 read=k2"))),
                backlog.render_ask_row("EXMP-aFoo-3", "2026-09-03", _pf_long,
                                       clauses=(("seen", "`tools/x/run.sh` matching `foo`"),)),
                backlog.render_ask_row("EXMP-aFoo-4", "2026-09-04", "rooted pointer",
                                       pointer="builds/aFoo/README.md"),
                backlog.render_ask_row("EXMP-aFoo-5", "2026-09-05", "the near miss",
                                       pointer="tools/y/other.sh",
                                       clauses=(("seen", "`tools/xx/run.sh`@abc1234"),))],
            foo_rows=[backlog.render_sev_row("EXMP-aFoo-1", "MED", "m"),
                      backlog.render_sev_row("EXMP-aFoo-2", "HIGH", "h"),
                      backlog.render_sev_row("EXMP-aFoo-4", "BLOCKER", "b"),
                      backlog.render_sev_row("EXMP-aFoo-5", "HIGH", "h")])
        _cpf = _build_backlog_fixture(et, _pf_files)
        _rc, _sopf, _se = _read_asks_run(et, _cpf, ["--json", "--path", "tools\\x\\run.sh:12"])
        arm("--path returns exactly the three reaching asks, HIGH then MED then unlabelled",
            "rc=0 ids=['EXMP-aFoo-2', 'EXMP-aFoo-1', 'EXMP-aFoo-3'] paths=['tools/x/run.sh'] "
            "matched=3 cut=0",
            lambda: f"rc={_rc} ids={[r['id'] for r in json.loads(_sopf)['asks']]} "
                    f"paths={json.loads(_sopf)['paths']} matched={json.loads(_sopf)['matched']} "
                    f"cut={json.loads(_sopf)['cut']}")
        _rc, _sopf4, _se = _read_asks_run(et, _cpf, ["--json", "--path", "memory/builds/aFoo/README.md"])
        arm("a pointer relative to the memory root is matched by its rooted path",
            "ids=['EXMP-aFoo-4']", lambda: f"ids={[r['id'] for r in json.loads(_sopf4)['asks']]}")
        _rc, _sopfl, _se = _read_asks_run(et, _cpf, ["--json", "--path", "tools/x", "--limit", "1"])
        arm("--limit caps the ranked rows and `cut` counts what it removed",
            "ids=['EXMP-aFoo-2'] matched=3 cut=2",
            lambda: f"ids={[r['id'] for r in json.loads(_sopfl)['asks']]} "
                    f"matched={json.loads(_sopfl)['matched']} cut={json.loads(_sopfl)['cut']}")
        _pf_sum = [r for r in json.loads(_sopf)["asks"] if r["id"] == "EXMP-aFoo-3"][0]["summary"]
        arm("a 400-byte text's summary is cut in BYTES, on a whole character, ellipsis inside 160",
            "bytes=158 ends=True text=400",
            lambda: f"bytes={len(_pf_sum.encode('utf-8'))} ends={_pf_sum == 'a' * 155 + '…'} "
                    f"text={len(_pf_long.encode('utf-8'))}")
        arm("every row carries its pointer", "`tools/x/`",
            lambda: [r for r in json.loads(_sopf)["asks"] if r["id"] == "EXMP-aFoo-1"][0]["pointer"])
        # TOOL-dFurnishedOrders-7 AC9 — `data`, the field the repair door and the carry read by name.
        arm("every row carries its own data clauses, and one with none an empty list",
            "[('EXMP-aFoo-1', []), ('EXMP-aFoo-2', ['handed=k1 read=k2']), ('EXMP-aFoo-3', [])]",
            lambda: str(sorted((r["id"], r.get("data")) for r in json.loads(_sopf)["asks"])))

        # AC1's second half — the misread `out` value REACHES `--check` as V13, on the real tree.
        _c1 = _build_backlog_fixture(et, _build_env_tree(foo_asks=[_ac1_collide]))
        _rc1, _out1 = _read_mode(cmd_check, et, _c1)
        arm("--check names V13 on the value the TEXT collision misread", "V13", lambda: _out1)
        arm("and it names the label whose value came back empty", "`out` clause with no value",
            lambda: _out1)

        # AC2 — the SCOPE merge: it ADDS a clause and it MOVES no status.
        _ac2_ask = backlog.render_ask_row("EXMP-aFoo-1", "2026-09-01", "seen but not accepted",
                                          clauses=(_SEEN_HERE,))
        _ac2_files = _build_env_tree(
            foo_asks=[_ac2_ask],
            foo_rows=[backlog.render_scope_row("EXMP-aFoo-1", (("accept", "cured from outside"),))])
        _c2 = _build_backlog_fixture(et, _ac2_files)
        _rc, _so, _se = _read_asks_run(et, _c2, ["--tsv", "--all"])
        _ac2_row = [x for x in _so.split("\n") if x.startswith("ask\tEXMP-aFoo-1")][0].split("\t")
        arm("a SCOPE row's `accept` cures an ask the ask row left unaccepted", "ready=yes missing=-",
            lambda: f"ready={_ac2_row[6]} missing={_ac2_row[7]}")
        arm("and the SCOPE row moves no status: the fold still says OPEN", "status=OPEN",
            lambda: f"status={_ac2_row[2]}")
        _ac2_filer, _ac2_scoper = "the filer rule", "the scoper rule"
        _ac2b = _build_env_tree(
            foo_asks=[backlog.render_ask_row("EXMP-aFoo-1", "2026-09-01", "accepted twice over",
                                             clauses=(_SEEN_HERE, ("accept", _ac2_filer)))],
            foo_rows=[backlog.render_scope_row("EXMP-aFoo-1", (("accept", _ac2_scoper),))])
        _c2b = _build_backlog_fixture(et, _ac2b)
        _rc, _so2, _se = _read_asks_run(et, _c2b, ["EXMP-aFoo-1"])
        arm("--asks <id> prints BOTH merged `accept` values, never one picked",
            "filer=True scoper=True",
            lambda: f"filer={_ac2_filer in _so2} scoper={_ac2_scoper in _so2}")
        _ac2c = _build_env_tree(
            foo_asks=[backlog.render_ask_row(
                "EXMP-aFoo-1", "2026-09-01", "granted",
                clauses=(_SEEN_HERE, _ACCEPT, ("may", "`bin/lander-granted.sh`")))],
            foo_rows=[backlog.render_scope_row("EXMP-aFoo-1", (("may", "none"),))])
        _c2c = _build_backlog_fixture(et, _ac2c)
        _rc, _so3, _se = _read_asks_run(et, _c2c, ["--tsv", "--all"])
        # THE WHOLE FIELD, inside a terminator. `arm` matches a SUBSTRING, so an assertion naming
        # only the grant passed over a field reading `<grant>,none` — measured, by staging the
        # break that stops absorbing `none` and watching this arm stay green.
        arm("a SCOPE row's `may none` is ABSORBED and leaves the ask's grant unchanged",
            "grant=[`bin/lander-granted.sh`]",
            lambda: "grant=[" + [x for x in _so3.split("\n")
                                 if x.startswith("ask\t")][0].split("\t")[9] + "]")

        # AC3 — V13's four findings in one tree, each naming its file and its row.
        _ac3 = _build_env_tree(
            foo_asks=[
                backlog.render_ask_row("EXMP-aFoo-1", "2026-09-01", "a line that moves",
                                       clauses=(("seen", "`bin/x.py`:23"),)),
                backlog.render_ask_row("EXMP-aFoo-2", "2026-09-01", "said twice",
                                       clauses=(("accept", "once"), ("accept", "and again"))),
            ],
            foo_rows=[
                backlog.render_scope_row("EXMP-aFoo-88", (("accept", "nobody filed it"),)),
                backlog.render_scope_row("EXMP-aFoo-1", (("verify", "the first row"),)),
                backlog.render_scope_row("EXMP-aFoo-1", (("verify", "and a second one"),)),
            ])
        _rc3, _out3 = _read_mode(cmd_check, et, _build_backlog_fixture(et, _ac3))
        _v13 = [x for x in _out3.split("\n") if "    V13 " in x]
        arm("--check names V13 four times over one tree, and exits 1", "hits=4 rc=1",
            lambda: f"hits={len(_v13)} rc={_rc3}")
        arm("V13 names the bare line number as fix F6's own case, with the remedy",
            "pins a line and no commit", lambda: _out3)
        arm("V13 names the doubled label", "writes the `accept` clause more than once",
            lambda: _out3)
        arm("V13 names the SCOPE row nobody filed a target for", "targets EXMP-aFoo-88",
            lambda: _out3)
        arm("V13 names the second SCOPE row for one target in one file",
            "a second SCOPE row for EXMP-aFoo-1 in this file", lambda: _out3)
        arm("and V7 does NOT also report the unfiled SCOPE target — one finding, one code", "False",
            lambda: str(any("V7 " in x and "EXMP-aFoo-88" in x for x in _out3.split("\n"))))


        # AC4 — V14, FORWARD-ONLY, read off the MERGED clauses. Every ask below is filed ON the
        # cutoff except the control, which is filed the day before: the boundary is the whole
        # question, and a fixture filed a month either side of it would not ask it.
        _cut = "2026-06-01"
        _ac4 = _build_env_tree(
            foo_asks=[
                backlog.render_ask_row("EXMP-aFoo-1", _cut, "no clause at all"),
                backlog.render_ask_row("EXMP-aFoo-2", _cut, "seen but never graded",
                                       clauses=(_SEEN_HERE,)),
                backlog.render_ask_row("EXMP-aFoo-3", _cut, "accepted", clauses=(_ACCEPT,)),
                backlog.render_ask_row("EXMP-aFoo-4", _cut, "runnable", clauses=(
                    ("seen", "`memory/builds/aFoo/README.md`@abc1234 run `git --version`"),)),
                backlog.render_ask_row("EXMP-aFoo-5", _cut, "cured from outside"),
                backlog.render_ask_row("EXMP-aFoo-6", "2026-05-31", "the day before, ungraded"),
            ],
            foo_rows=[backlog.render_scope_row("EXMP-aFoo-5", (("accept", "cured here"),))],
            bar_asks=[backlog.render_ask_row("EXMP-aBar-9", "2026-05-01", "a legacy ask")])
        _rc4, _out4 = _read_mode(cmd_check, et, _build_backlog_fixture(et, _ac4, cutoff=_cut))
        _v14 = sorted(x.split(": ")[1].split(" ")[0] for x in _out4.split("\n") if "    V14 " in x)
        arm("V14 names the ungraded asks filed ON the cutoff, and only those",
            "['EXMP-aFoo-1', 'EXMP-aFoo-2']", lambda: str(_v14))
        arm("V14 says which two clauses would have satisfied it",
            "neither `accept` nor a `seen … run`", lambda: _out4)
        _rc4b, _out4b = _read_mode(cmd_check, et, _build_backlog_fixture(
            et, _ac4, cutoff="2026-06-02"))
        arm("moving the cutoff PAST every ask disarms V14 entirely — the forward-only control",
            "0", lambda: str(len([x for x in _out4b.split("\n") if "    V14 " in x])))
        # TOOL-dTotalRecall-7 S1 — the one predicate V14, R5 and the ask door call: `accept`, or a `seen`
        # carrying its `run` tail, and a bare `seen` is no acceptance. Red on a cut of the `run` test.
        arm("check_ask_acceptable takes accept and a seen … run, and refuses a bare seen and nothing",
            "[True, True, False, False]", lambda: str([backlog.check_ask_acceptable(c) for c in (
                dict([(_ACCEPT[0], (_ACCEPT[1],))]),
                {"seen": (_SEEN_HERE[1] + " run `git --version`",)}, {"seen": (_SEEN_HERE[1],)}, {})]))

        # AC5 — the six rules, one failing fixture each, graded over ONE mandate. The expected
        # table is spelled row by row rather than summarised: a count would pass over two rows that
        # swapped grades.
        _ready_asks = [
            backlog.render_ask_row("EXMP-aFoo-1", "2026-09-01", "open and acceptable",
                                   clauses=(_SEEN_HERE, _ACCEPT)),
            backlog.render_ask_row("EXMP-aFoo-2", "2026-09-01", "held outside the mandate",
                                   clauses=(_SEEN_HERE, _ACCEPT)),
            backlog.render_ask_row("EXMP-aFoo-3", "2026-09-01", "held inside the mandate",
                                   clauses=(_SEEN_HERE, _ACCEPT)),
            backlog.render_ask_row("EXMP-aFoo-4", "2026-09-01", "the hold target",
                                   clauses=(_SEEN_HERE, _ACCEPT)),
            backlog.render_ask_row("EXMP-aFoo-5", "2026-09-01", "filed twice over",
                                   clauses=(_SEEN_HERE, _ACCEPT)),
            backlog.render_ask_row("EXMP-aFoo-5", "2026-09-01", "filed twice over",
                                   clauses=(_SEEN_HERE, _ACCEPT)),
            backlog.render_ask_row("EXMP-aBar-7", "2026-09-01", "filed in a foreign folder",
                                   clauses=(_SEEN_HERE, _ACCEPT)),
            backlog.render_ask_row("EXMP-aFoo-8", "2026-09-01", "pointing at nothing",
                                   clauses=(_ACCEPT,), pointer="`memory/nope/gone.md`"),
            backlog.render_ask_row("EXMP-aFoo-9", "2026-09-01", "outside this repo, unbounded",
                                   clauses=(("seen", "other:bin/x.py@abc1234"), _ACCEPT)),
            backlog.render_ask_row("EXMP-aFoo-10", "2026-01-15", "pre-cutoff, located only",
                                   pointer="`memory/builds/aFoo/README.md`"),
            backlog.render_ask_row("EXMP-aFoo-11", "2026-01-15", "pre-cutoff, neither"),
        ]
        _ready_rows = [
            backlog.render_status_row("BLOCKED", "EXMP-aFoo-2", "w", value="EXMP-aBar-5"),
            backlog.render_status_row("BLOCKED", "EXMP-aFoo-3", "w", value="EXMP-aFoo-4"),
        ]
        _c5 = _build_backlog_fixture(et, _build_env_tree(
            foo_asks=_ready_asks, foo_rows=_ready_rows,
            bar_asks=[backlog.render_ask_row("EXMP-aBar-5", "2026-09-01", "the outside hold")]),
            cutoff=_cut)
        _MANDATE = ["EXMP-aFoo-1", "-2", "-3", "-4", "-5", "-6", "EXMP-aBar-7", "EXMP-aFoo-8",
                    "-9", "-10", "-11"]
        _rc5, _so5, _se5 = _read_asks_run(et, _c5, ["--tsv", "--all", "--ready"] + _MANDATE)

        def _read_grades(text):
            return "\n".join(" ".join((f[1], f[6], f[7]))
                             for f in (x.split("\t") for x in text.rstrip("\n").split("\n"))
                             if f[0] == ASK_TSV_HEAD)

        arm("every READY rule is graded, one failing fixture each, over one mandate",
            "EXMP-aFoo-1 yes -\nEXMP-aFoo-2 no R3\nEXMP-aFoo-3 yes -\nEXMP-aFoo-4 yes -\n"
            "EXMP-aFoo-5 no R1\nEXMP-aFoo-6 no R1,R2,R4,R5\nEXMP-aBar-7 no R1\n"
            "EXMP-aFoo-8 no R4\nEXMP-aFoo-9 no R6\nEXMP-aFoo-10 legacy R5\n"
            "EXMP-aFoo-11 no R4,R5",
            lambda: _read_grades(_so5))
        arm("the `-N` continuation carried the mandate's family and slug", "examined\t11",
            lambda: _so5)
        arm("a pre-cutoff ask failing BOTH R4 and R5 is `no`, never `legacy` — fix F6's rule",
            "EXMP-aFoo-11 no R4,R5", lambda: _read_grades(_so5))
        arm("--ready over a mandate exits 0 whatever the grades are", "rc=0", lambda: f"rc={_rc5}")

        # AC6 — R2, the one rule a caller's own knowledge changes.
        _ac6 = _build_env_tree(
            foo_asks=[
                backlog.render_ask_row("EXMP-aFoo-20", "2026-09-01", "closed from another build",
                                       clauses=(_SEEN_HERE, _ACCEPT)),
                backlog.render_ask_row("EXMP-aFoo-21", "2026-09-01", "a unit of the target folder",
                                       unit=True, clauses=(_SEEN_HERE, _ACCEPT)),
                backlog.render_ask_row("EXMP-aFoo-22", "2026-09-01", "already answered",
                                       clauses=(_SEEN_HERE, _ACCEPT)),
            ],
            foo_rows=[backlog.render_status_row("CLOSED", "EXMP-aFoo-22", "done", value="abc1234")],
            bar_asks=[backlog.render_ask_row("EXMP-aBar-5", "2026-09-01", "an unrelated ask")],
            bar_tail=" · closes EXMP-aFoo-20 EXMP-aFoo-21")
        _c6 = _build_backlog_fixture(et, _ac6, cutoff=_cut)

        def _read_grade(text, ask_id):
            for line in text.rstrip("\n").split("\n"):
                f = line.split("\t")
                if f[0] == ASK_TSV_HEAD and f[1] == ask_id:
                    return f"{f[6]} {f[7]} {f[10]}"
            return "no such row"

        _rc, _so6, _se = _read_asks_run(et, _c6, ["--tsv", "--all"])
        arm("a live closing spec in ANOTHER build is a live claim, so R2 refuses",
            "no R2 EXMP-aBar-80", lambda: _read_grade(_so6, "EXMP-aFoo-20"))
        arm("a TERMINAL ask fails R2 and nothing else", "no R2 -",
            lambda: _read_grade(_so6, "EXMP-aFoo-22"))
        _rc, _so6b, _se = _read_asks_run(et, _c6, ["--tsv", "--all", "--live-builds", "aFoo"])
        arm("--live-builds omitting that build admits the claim and names it STALE",
            "yes - stale:EXMP-aBar-80", lambda: _read_grade(_so6b, "EXMP-aFoo-20"))
        _rc, _so6c, _se = _read_asks_run(et, _c6, ["--tsv", "--all", "--target", "aBar"])
        arm("--target naming that build admits its own spec, unprefixed",
            "yes - EXMP-aBar-80", lambda: _read_grade(_so6c, "EXMP-aFoo-20"))
        _rc, _so6d, _se = _read_asks_run(et, _c6, ["--tsv", "--all", "--target", "aFoo"])
        arm("a `unit` ask of the --target folder is admitted although its closer is foreign",
            "yes - EXMP-aBar-80", lambda: _read_grade(_so6d, "EXMP-aFoo-21"))
        arm("and the SAME option leaves its non-`unit` neighbour refused — the control",
            "no R2 EXMP-aBar-80", lambda: _read_grade(_so6d, "EXMP-aFoo-20"))


        # AC7 — the machine projection, asserted POSITION BY POSITION. A row can carry eleven
        # fields and still be wrong, and a consumer reading it by position would not notice: the
        # arm therefore pins every cell of every row rather than counting tabs.
        # A GRADE NEVER DECIDES THE EXIT STATUS. Reported as a non-zero, an all-`no` mandate would
        # reach a caller's preflight as a PRODUCER FAILURE naming an exit status, instead of as the
        # refusal that names each id's failing rules. Run over AC6's tree, REBUILT here rather than
        # read from the conf that tree was built with: `_build_backlog_fixture` replaces the memory
        # tree on every call, so a conf held from an earlier arm names a tree that is no longer on
        # disk — which is how an arm silently grades the wrong fixture.
        _rc7b, _so7b, _se7b = _read_asks_run(
            et, _build_backlog_fixture(et, _ac6, cutoff=_cut), ["--tsv", "--all"])
        arm("a fixture where every examined ask grades `no` still exits 0, rows and all",
            "rc=0 grades={'no'} rows=4 closes-with=examined\t4",
            lambda: f"rc={_rc7b} "
                    f"grades={ {x.split(chr(9))[6] for x in _so7b.rstrip(chr(10)).split(chr(10)) if x.startswith(ASK_TSV_HEAD)} } "
                    f"rows={len([x for x in _so7b.rstrip(chr(10)).split(chr(10)) if x.startswith(ASK_TSV_HEAD)])} "
                    f"closes-with={_so7b.rstrip(chr(10)).split(chr(10))[-1]}")
        _ac7_asks = [
            backlog.render_ask_row("EXMP-aFoo-30", "2026-09-01", "unlabelled and open"),
            backlog.render_ask_row("EXMP-aFoo-31", "2026-09-01", "answered twice over",
                                   clauses=(_SEEN_HERE, _ACCEPT)),
            backlog.render_ask_row("EXMP-aFoo-32", "2026-09-01", "blocked by its own spec",
                                   clauses=(_SEEN_HERE, _ACCEPT)),
        ]
        _ac7_rows = [
            backlog.render_status_row("CLOSED", "EXMP-aFoo-31", "done", value="abc1234"),
            backlog.render_sev_row("EXMP-aFoo-31", "HIGH", "graded"),
        ]
        _ac7 = {
            "memory/builds/aFoo/README.md": _render_env_readme("aFoo"),
            "memory/builds/aFoo/spec/2026-09-01-spec-aFoo-70.md": _render_backlog_spec(
                "EXMP-aFoo-70", status="CLOSED", tail=" · closes EXMP-aFoo-31"),
            "memory/builds/aFoo/spec/2026-09-01-spec-aFoo-71.md": _render_backlog_spec(
                "EXMP-aFoo-71", status="BLOCKED", tail=" · advances EXMP-aFoo-32"),
            "memory/builds/aFoo/BACKLOG.md": _render_backlog_file("aFoo", _ac7_asks, _ac7_rows),
            # A CORRUPT HEADER, TOLERATED BY WAIVER, so the notice `collect()` prints on every run
            # has somewhere to land — and the arm can say it landed on stderr and not in the rows.
            "memory/builds/aBar/README.md": "---\nslug: aBar\nthis line has no colon\n---\n",
            "memory/" + STALE_HEADER_WAIVER:
                "memory/builds/aBar/README.md\t1\tabcdef12\tseeded\n",
        }
        _c7 = _build_backlog_fixture(et, _ac7, cutoff=_cut)
        _rc7, _so7, _se7 = _read_asks_run(et, _c7, ["--all", "--tsv"])
        arm("--tsv prints every field of every row, position by position, and nothing else",
            "ask\tEXMP-aFoo-30\tOPEN\t-\taFoo\t-\tno\tR4,R5\t-\t-\t-\n"
            "ask\tEXMP-aFoo-31\tCLOSED\tEXMP-aFoo-70,abc1234\taFoo\tHIGH\tno\tR2\t-\t-\t-\n"
            "ask\tEXMP-aFoo-32\tBLOCKED\tEXMP-aFoo-71\taFoo\t-\tyes\t-\t-\t-\tEXMP-aFoo-71\n"
            "examined\t3",
            lambda: _so7.rstrip("\n"))
        arm("every `ask` line carries exactly eleven TAB-separated fields", "[11, 11, 11]",
            lambda: str([len(x.split("\t")) for x in _so7.rstrip("\n").split("\n")
                         if x.startswith(ASK_TSV_HEAD + "\t")]))
        arm("no field is EMPTY, which a run of tabs would collapse away", "False",
            lambda: str(any(f == "" for x in _so7.rstrip("\n").split("\n") for f in x.split("\t"))))
        arm("the waiver notice went to stderr and never into the row stream", "err=True out=False",
            lambda: f"err={'tolerated by waiver' in _se7} "
                    f"out={'tolerated by waiver' in _so7}")
        arm("--tsv exits 0 over a tree carrying a fold verdict", "rc=0", lambda: f"rc={_rc7}")
        _rc7c, _so7c, _se7c = _read_asks_run(et, _c7, ["--tsv", "--ready"])
        arm("--ready naming NO id is an empty mandate and an empty population, at exit 0",
            "rc=0 out=examined\t0", lambda: f"rc={_rc7c} out={_so7c.rstrip(chr(10))}")
        # THE DECIDED-BY SET AGAINST THE ONE VALUE THE FOLD NAMES. Two computations over one
        # corpus, and this arm is the only thing holding them to one answer: the fold picks the
        # MINIMUM of the set for a field that holds one value, so a set that stopped containing
        # that minimum would mean the projection and the table had started describing different
        # records. WHAT IT DOES NOT BUY, said plainly: both are derived here from the same corpus,
        # so this is a consistency check between two implementations and never evidence that
        # either of them names the right records — that is what the fixture's own pinned cells
        # above are for, and the `mixed` count is what says the population was not all singletons.
        _dec_reading: dict = {}
        with contextlib.redirect_stdout(io.StringIO()):
            collect(et, _c7, backlog_out=_dec_reading)
        _dec_corpus, _dec_fold = _dec_reading["corpus"], _dec_reading["fold"]
        _dec = backlog.derive_deciders(_dec_corpus, _dec_fold,
                                       backlog.derive_evidence(_dec_corpus))
        arm("the decided-by SET's minimum is the value the fold itself names, for every ask",
            "mismatch=[] asks=3 mixed=1",
            lambda: "mismatch=%s asks=%d mixed=%d" % (
                [a for a, m in _dec.items()
                 if (min(m) if m else "") != _dec_fold.decided.get(a, "")],
                len(_dec), len([a for a, m in _dec.items() if len(m) > 1])))

        # TOOL-dUnstuckLanding-16 AC7 — LIVE.md's `## Open BLOCKER asks`, from the fold alone. One
        # OPEN BLOCKER ask renders the heading and a line naming its id, its home and its leg; a tree
        # whose OPEN asks are all HIGH, beside a CLOSED ask carrying BLOCKER, renders no heading — so
        # the status filter and the SEV filter are each exercised by a population that could fail it.
        _bl_rows = _ac7_rows + [backlog.render_sev_row("EXMP-aFoo-30", "HIGH", "graded")]
        _bl_ask = backlog.render_ask_row(
            "EXMP-aFoo-34", "2026-09-03",
            "inherited red: leg x leg red at abc12345, older than the 2-landing age bound",
            clauses=(_SEEN_HERE, _ACCEPT))
        _blc = _build_backlog_fixture(et, {**_ac7, "memory/builds/aFoo/BACKLOG.md": _render_backlog_file(
            "aFoo", _ac7_asks + [_bl_ask],
            _bl_rows + [backlog.render_sev_row("EXMP-aFoo-34", "BLOCKER", "aged past the bound")])},
            cutoff=_cut)
        with contextlib.redirect_stdout(io.StringIO()):
            _bl_live = plan(et, _blc)[0]["memory/LIVE.md"]
        arm("an OPEN BLOCKER ask renders `## Open BLOCKER asks` in LIVE.md, naming its id, home and leg",
            "heading=True line=True",
            lambda: f"heading={(chr(10) + LIVE_BLOCKER_HEADING + chr(10)) in _bl_live} "
                    f"line={'- [EXMP-aFoo-34](builds/aFoo/BACKLOG.md) · aFoo · inherited red: leg x leg' in _bl_live}")
        _hic = _build_backlog_fixture(et, {**_ac7, "memory/builds/aFoo/BACKLOG.md": _render_backlog_file(
            "aFoo", _ac7_asks,
            _bl_rows + [backlog.render_sev_row("EXMP-aFoo-31", "BLOCKER", "closed, so not live")])},
            cutoff=_cut)
        with contextlib.redirect_stdout(io.StringIO()):
            _hi_live = plan(et, _hic)[0]["memory/LIVE.md"]
        arm("a tree whose OPEN asks are all HIGH renders no BLOCKER heading, a CLOSED BLOCKER included",
            "heading=False",
            lambda: f"heading={LIVE_BLOCKER_HEADING in _hi_live}")
        # THE _ac7 TREE PUT BACK, because the AC8 arm below commits whatever is on disk as its pin.
        _build_backlog_fixture(et, _ac7, cutoff=_cut)

        # AC8 — the pinned read, and the tree it must leave alone. THE CONTROL RUNS FIRST and the
        # porcelain is sampled AFTER it, because the control rebuilds the fixture and a sample
        # taken before it would be measuring this arm's own setup as a write by the mode.
        run("git", "add", "-A", cwd=et)
        run("git", "commit", "-q", "-m", "pinned", "--no-verify", cwd=et)
        _ac8 = dict(_ac7)
        _ac8["memory/builds/aFoo/BACKLOG.md"] = _render_backlog_file(
            "aFoo", _ac7_asks + [backlog.render_ask_row(
                "EXMP-aFoo-33", "2026-09-02", "filed after the pin",
                clauses=(_SEEN_HERE, _ACCEPT))], _ac7_rows)
        _c8 = _build_backlog_fixture(et, _ac8, cutoff=_cut)
        _rc, _so8ctl, _se = _read_asks_run(et, _c8, ["--tsv", "--all", "--ready", "EXMP-aFoo-33"])
        arm("the id IS ready in the working tree — the control that says the pin did the work",
            "EXMP-aFoo-33 yes -", lambda: _read_grades(_so8ctl))
        _before = run("git", "status", "--porcelain", cwd=et)
        _rc8, _so8, _se8 = _read_asks_run(et, _c8, ["--tsv", "--ready", "EXMP-aFoo-33", "--at",
                                                    "HEAD"])
        _after_at = run("git", "status", "--porcelain", cwd=et)
        arm("--at grades the PINNED tree: a row filed after it is not filed there",
            "EXMP-aFoo-33 no R1,R2,R4,R5", lambda: _read_grades(_so8))
        arm("--at names the tree its declarations came from, on stderr", "conf pinned at HEAD",
            lambda: _se8)
        _rc8b, _so8b, _se8b = _read_asks_run(et, _c8, [
            "--tsv", "--all", "--ready", "EXMP-aFoo-32", "--target", "aFoo",
            "--live-builds", "aBar"])
        arm("no print mode writes a byte: the porcelain is what it was before either run",
            "at=True modes=True",
            lambda: f"at={_after_at == _before} "
                    f"modes={run('git', 'status', '--porcelain', cwd=et) == _before}")

        # THE PINNED READ'S ONE DEGRADATION, REPORTED. A spec whose header this reader refuses at
        # `<rev>` is absent from the pinned index, and an absent spec moves the status of every ask
        # it closes and therefore moves R2 — so a run that dropped it in silence would hand back a
        # grade over a corpus it never mentioned. The arm exists because a report nobody has ever
        # seen fire is a branch, not a report.
        _bad_spec = dict(_ac8)
        _bad_spec["memory/builds/aBar/spec/2026-09-01-spec-aBar-80.md"] = _render_backlog_spec(
            "EXMP-aBar-80", tail=" · order 0x2")
        _c8d = _build_backlog_fixture(et, _bad_spec, cutoff=_cut)
        run("git", "add", "-A", cwd=et)
        run("git", "commit", "-q", "-m", "bad header", "--no-verify", cwd=et)
        _rc8d, _so8d, _se8d = _read_asks_run(et, _c8d, ["--tsv", "--ready", "EXMP-aFoo-32",
                                                        "--at", "HEAD"])
        arm("a spec header the pinned reader refuses is NAMED on stderr, not dropped in silence",
            "absent from the pinned spec index", lambda: _se8d)
        arm("and the run still answers, at exit 0 — a print mode does not refuse over history",
            "rc=0 rows=1", lambda: f"rc={_rc8d} rows="
                                   f"{len([x for x in _so8d.split(chr(10)) if x.startswith(ASK_TSV_HEAD)])}")

        # AC9 — `--probe`, the ONE path that may execute a filer's bytes.
        def _build_probe_tree(allow, asks, rows=()):
            conf = _build_backlog_fixture(et, _build_env_tree(foo_asks=asks, foo_rows=rows),
                                          cutoff=_cut)
            path = os.path.join(et, ".memory-tree.conf")
            write_text(path, read_text(path) + 'PROBE_ALLOW="' + allow + '"\n')
            run("git", "add", "-A", cwd=et)
            return load_conf(et)

        _RUNNABLE = "git --version"
        _probe_ask = [backlog.render_ask_row(
            "EXMP-aFoo-40", "2026-09-01", "answerable by a command",
            clauses=(("seen", "`memory/builds/aFoo/README.md`@abc1234 run `" + _RUNNABLE + "`"),))]
        _rc, _so9, _se9 = _read_asks_run(et, _build_probe_tree("", _probe_ask),
                                         ["--probe", "EXMP-aFoo-40"])
        arm("a BLANK PROBE_ALLOW refuses every command and names the key that would admit it",
            "REFUSED · PROBE_ALLOW is blank", lambda: _so9)
        _rc, _so9b, _se9b = _read_asks_run(et, _build_probe_tree("git status", _probe_ask),
                                           ["--probe", "EXMP-aFoo-40"])
        arm("a declared entry that does not match refuses, naming the key and what IS declared",
            "no PROBE_ALLOW entry matches `git --version` token for token", lambda: _so9b)
        _rc, _so9c, _se9c = _read_asks_run(et, _build_probe_tree(_RUNNABLE, _probe_ask),
                                           ["--probe", "EXMP-aFoo-40"])
        arm("the two-token entry admits exactly its command, which RUNS and reports its status",
            "RAN · `git --version` · exit 0", lambda: _so9c)
        arm("and the run prints the locator it answered for", "locator pinned", lambda: _so9c)
        # THE MATCHING ARMS RUN NOTHING. They ask `check_probe_command` directly, because what is
        # under test is the decision and a fixture that had to EXECUTE to ask it could only ever
        # test the entries whose programs this node happens to have.
        arm("the match is token EQUALITY, so `python3` never admits `python3x`",
            "no PROBE_ALLOW entry matches",
            lambda: check_probe_command("python3x -V", read_probe_allow(
                {PROBE_ALLOW_KEY: "python3"}))[1])
        arm("a two-token entry refuses the second script", "no PROBE_ALLOW entry matches",
            lambda: check_probe_command("python3 q.py", read_probe_allow(
                {PROBE_ALLOW_KEY: "python3 p.py"}))[1])
        arm("and admits the one it declared", "('python3', 'p.py')",
            lambda: str(check_probe_command("python3 p.py", read_probe_allow(
                {PROBE_ALLOW_KEY: "python3 p.py"}))[0]))
        arm("a path entry never admits a traversal out of it", "no PROBE_ALLOW entry matches",
            lambda: check_probe_command("tools/../x", read_probe_allow(
                {PROBE_ALLOW_KEY: "tools/"}))[1])
        arm("a single-token interpreter entry DOES admit arbitrary code — the stated residual",
            "('python3', '-c', 'anything')",
            lambda: str(check_probe_command("python3 -c anything", read_probe_allow(
                {PROBE_ALLOW_KEY: "python3"}))[0]))
        arm("a shell metacharacter refuses BEFORE the command is split", "which mean something "
            "to a shell",
            lambda: check_probe_command("git --version ; rm -rf .", read_probe_allow(
                {PROBE_ALLOW_KEY: "git"}))[1])
        arm("a newline refuses on the same ground", "which mean something to a shell",
            lambda: check_probe_command("git --version\nrm -rf .", read_probe_allow(
                {PROBE_ALLOW_KEY: "git"}))[1])
        # THE BOUND, over `run_probe` itself and with a SHORT one. The argv is passed as a tuple
        # rather than parsed from a string, which is what lets this arm name an interpreter whose
        # own path carries a space on some nodes and a banned byte on others.
        _sleep = run_probe(et, (sys.executable, "-c", "import time; time.sleep(30)"), 1)
        arm("a command that outlives the bound is killed and reported as NEVER ANSWERED",
            "status=None answered=False", lambda: f"status={_sleep[0]} answered={_sleep[2]}")
        arm("the declared default bound is a positive number of seconds", "True",
            lambda: str(isinstance(design_lib.PROBE_TIMEOUT_SECONDS, int) and design_lib.PROBE_TIMEOUT_SECONDS > 0))
        _rc9d, _so9d, _se9d = _read_asks_run(
            et, _build_probe_tree(_RUNNABLE, _probe_ask, rows=[backlog.render_scope_row(
                "EXMP-aFoo-40", (("seen", "`memory/builds/aBar/README.md`@abc1234 run `git log`"),))]),
            ["--probe", "EXMP-aFoo-40"])
        arm("two merged `run` values refuse as AMBIGUOUS and name both rows, running nothing",
            "2 `seen … run` commands", lambda: _se9d)
        arm("the ambiguity refusal names each row and its command", "runs `git log`",
            lambda: _se9d)
        arm("and it puts nothing on stdout", "rc=2 out=''",
            lambda: f"rc={_rc9d} out='{_so9d}'")


    # AC10, AC11 and AC13 — the scaffold, in a repository of its own. Its own, because the command
    # STAGES what it wrote and runs the whole render: an arm sharing the envelope fixture above
    # would leave every later arm grading a tree this one committed to.
    with tempfile.TemporaryDirectory() as scbase:
        sc = os.path.join(scbase, "scaffold")
        os.makedirs(sc)
        _SC_HOME = "memory/builds/aFoo/README.md"
        _sc_cap = int(re.search(r"BUILD_README_ENTRY_CAP_CHARS=(\d+)", read_text(
            os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "check-memory-hygiene.sh"))).group(1))

        def _render_sc_readme(slug):
            return ("---\nslug: " + slug + "\nnode: a\nopened: 2026-09-01\nstreams: tool\n"
                    "roster: EXMP\nids: EXMP-" + slug + "-1\n---\n\n# " + slug + "\n\n"
                    + PLAN_OPEN + "\n" + PLAN_CLOSE + "\n\n" + MARK_OPEN + "\n" + MARK_CLOSE + "\n")

        def _build_sc_tree(asks):
            """The home build every mandate below is filed in, plus the contract registry the
            slot contract refuses to run without. The home README is EXEMPT and the scaffolded one
            is BOUND, which is the whole point: the canon grades the file this command WRITES."""
            return {
                _SC_HOME: _render_sc_readme("aFoo"),
                "memory/builds/aFoo/spec/2026-09-01-spec-aFoo-90.md":
                    _render_backlog_spec("EXMP-aFoo-90"),
                "memory/builds/aFoo/BACKLOG.md": _render_backlog_file("aFoo", asks),
                "memory/" + CONTRACT_REGISTRY:
                    _render_contract_fixture([(_SC_HOME, "exempt")], "# the fixture registry\n"),
            }

        def _build_sc_ask(seq, text, clauses=(_SEEN_HERE, _ACCEPT), pointer=""):
            return backlog.render_ask_row(f"EXMP-aFoo-{seq}", "2026-09-01", text,
                                          clauses=clauses, pointer=pointer)

        _sc_conf = _build_backlog_fixture(sc, _build_sc_tree(
            [_build_sc_ask(3, "the first mandated ask"),
             _build_sc_ask(4, "the second mandated ask")]))
        run("git", "commit", "-q", "-m", "home", "--no-verify", cwd=sc)
        _SC_SLUG = "zFreshDocket"
        _rc10, _out10 = _read_mode(cmd_new_build, sc, _sc_conf,
                                   {"slug": _SC_SLUG, "asks": ["EXMP-aFoo-3", "-4"]})
        _sc_rel = f"memory/builds/{_SC_SLUG}/README.md"
        _sc_text = read_text(os.path.join(sc, _sc_rel)) if os.path.isfile(
            os.path.join(sc, _sc_rel)) else ""
        _sc_fm = [x for x in _sc_text.split("\n---")[0].split("\n") if ":" in x]
        arm("the scaffold writes its README and exits 0", "rc=0 wrote=True",
            lambda: f"rc={_rc10} wrote={bool(_sc_text)}" if _rc10 == 0
            else f"rc={_rc10} :: {_out10}")
        arm("the mandate collapses to ONE physical `asks:` line, in the authoring notation",
            "[asks: EXMP-aFoo-3..4]",
            lambda: "[" + [x for x in _sc_fm if x.startswith("asks:")][0] + "]")
        arm("the front matter carries the keys a run and the bar both read",
            "['slug: zFreshDocket', 'slug-grammar: words=1-3 style=humorous date=none', 'ids:', "
            "'status: OPEN', 'authorized-by: slug']",
            lambda: str([x for x in _sc_fm if not x.startswith(("opened:", "asks:"))]))
        arm("the `ids:` line is the RENDER's, which owns it — empty on a build no id names yet",
            "[ids:]", lambda: "[" + [x for x in _sc_fm if x.startswith("ids:")][0] + "]")
        arm("the README is BOUND by the contract registry, never exempted into it",
            f"{_sc_rel}\tbound\n",
            lambda: "\n".join("\t".join(x.split("\t")[:2]) for x in read_text(
                os.path.join(sc, "memory", CONTRACT_REGISTRY)).split("\n")
                if x.split("\t")[0] == _sc_rel) + "\n")
        arm("the scaffold writes no grant key, so the build it opens can grant nothing", "False",
            lambda: str(any(x.startswith("may:") for x in _sc_text.split("\n"))))
        _rc10c, _out10c = _read_mode(cmd_check, sc, load_conf(sc))
        _rc10f, _out10f = _read_mode(cmd_check_format, sc, load_conf(sc))
        arm("the tree the scaffold left behind passes BOTH bar verbs", "check=0 format=0",
            lambda: f"check={_rc10c} format={_rc10f}" if _rc10c == 0 and _rc10f == 0
            else f"check={_rc10c} format={_rc10f} :: {_out10c} :: {_out10f}")

        # AC13 — the anchor property, through THIS kit's own route, bound to the tree the scaffold
        # just wrote. A generated body naming one id per mandated ask is exactly the shape that
        # would make the new build a SECOND claimant for every ask it was opened to answer.
        import corpus_ids as _sc_cids  # noqa: PLC0415 — deferred exactly as the anchor arms above
        try:
            _sc_anchor = _sc_cids.resolve_anchor(sc)
        except _sc_cids.Problem as _sc_why:
            _sc_anchor = None
            print(f"arm SKIP  the scaffold's anchor arms did not run — {_sc_why}")
            fails.append("the scaffold anchor arms were SKIPPED, so no anchor property held")
        if _sc_anchor is not None:
            _sc_break = "- EXMP-aFoo-3 — the ask"
            arm("no line the scaffold wrote ANCHORS an id, and the file HAS the ids",
                "anchored=[] carries-the-ids=True",
                lambda: f"anchored={[x for x in _sc_text.split(chr(10)) if _sc_anchor(x)]} "
                        f"carries-the-ids={'EXMP-aFoo-3' in _sc_text}")
            arm("the same predicate over the same root DOES answer the break line — the control",
                "EXMP-aFoo-3", lambda: str(_sc_anchor(_sc_break)))

        # AC10's second half — a mandate large enough that an UNWRAPPED body would cross the cap.
        # The ceiling is read off the hygiene engine rather than typed here, because a number typed
        # beside the thing it counts is wrong on the next commit and nobody notices.
        # TWENTY-FIVE, and the number is MEASURED rather than picked: at fifteen the unwrapped
        # body came to roughly 345 characters and slipped under the 350 the hygiene engine
        # declares, so the break that removes the wrap stayed green and this arm proved nothing.
        _sc_many = [str(n) for n in range(10, 35)]
        _sc_conf2 = _build_backlog_fixture(sc, _build_sc_tree(
            [_build_sc_ask(n, f"mandated ask {n}") for n in _sc_many]))
        run("git", "commit", "-q", "-m", "wide", "--no-verify", cwd=sc)
        _SC_WIDE = "zWideDocket"
        _rc10w, _out10w = _read_mode(cmd_new_build, sc, _sc_conf2, {
            "slug": _SC_WIDE, "asks": [f"EXMP-aFoo-{n}" for n in _sc_many]})
        _sc_wide_text = read_text(os.path.join(sc, f"memory/builds/{_SC_WIDE}/README.md"))

        def _measure_entry_lines(text):
            """Every line check 7 would measure: unfenced, and outside the front-matter block."""
            out, fence, inside = [], "", False
            for n, line in enumerate(text.split("\n"), 1):
                if n == 1 and line == "---":
                    inside = True
                    continue
                if inside:
                    inside = line != "---"
                    continue
                mark = "```" if line.lstrip().startswith("```") else (
                    "~~~" if line.lstrip().startswith("~~~") else "")
                if mark:
                    fence = "" if fence == mark else (fence or mark)
                    continue
                if not fence and not line.startswith("#"):
                    out.append(line)
            return out

        arm("a twenty-five-ask mandate scaffolds, and every measured line stays under the cap",
            "rc=0 over=[]",
            lambda: f"rc={_rc10w} over={[len(x) for x in _measure_entry_lines(_sc_wide_text) if len(x) > _sc_cap]}"
            if _rc10w == 0 else f"rc={_rc10w} :: {_out10w}")
        arm("and it WRAPPED: the body naming the asks is more than one line",
            "True",
            lambda: str(len([x for x in _sc_wide_text.split("\n")
                             if x.startswith("EXMP-aFoo-") or "EXMP-aFoo-" in x]) > 2))

        # AC11 — every refusal, each asserted to have written NOTHING.
        def _read_refusal(slug, asks):
            rc, out = _read_mode(cmd_new_build, sc, load_conf(sc), {"slug": slug, "asks": asks})
            return f"rc={rc} folder={os.path.isdir(os.path.join(sc, 'memory', 'builds', slug))} "\
                   f":: {out}"

        arm("an elision is refused BY NAME and the whole list falls with it",
            "rc=1 folder=False", lambda: _read_refusal("zElidedDocket", ["EXMP-aFoo-3...5"]))
        arm("the elision refusal says what it wanted instead", "an elision names no id",
            lambda: _read_refusal("zElidedDocket", ["EXMP-aFoo-3...5"]))
        arm("an id nobody filed is refused, and nothing is written", "rc=1 folder=False",
            lambda: _read_refusal("zUnfiledDocket", ["EXMP-aFoo-3", "EXMP-aFoo-77"]))
        arm("that refusal names the id and the file it looked in", "EXMP-aFoo-77 is filed by no",
            lambda: _read_refusal("zUnfiledDocket", ["EXMP-aFoo-3", "EXMP-aFoo-77"]))
        arm("a slug the all-time probes find is refused", "rc=1",
            lambda: _read_refusal("aFoo", ["EXMP-aFoo-3"]))
        arm("and it says WHICH probe found it", "already touched memory/builds/aFoo/",
            lambda: _read_refusal("aFoo", ["EXMP-aFoo-3"]))
        # A HALF-STAGED ROTATION refuses BEFORE --new-build writes (TOOL-dHomedResolver-5, M1). At
        # 04b0b239 the guard fired inside the cmd_write it returns, after the README and its
        # contract row were written and staged, so the refusal's "Nothing was written" was false and
        # the re-run it asked for was then refused by the slug probe.
        _hs_arch = os.path.join(sc, "memory", "archive", "DECISIONS.2026-08-05.md")
        os.makedirs(os.path.dirname(_hs_arch), exist_ok=True)
        write_text(_hs_arch, "# rotated, and nobody staged it\n")
        _hs_contract = os.path.join(sc, "memory", CONTRACT_REGISTRY)
        arm("--new-build REFUSES over an untracked archive and leaves no folder behind",
            "rc=1 folder=False", lambda: _read_refusal("zHalfStaged", ["EXMP-aFoo-10"]))
        arm("the --new-build refusal names its remedy", "git add",
            lambda: _read_refusal("zHalfStaged", ["EXMP-aFoo-10"]))
        arm("and it added no contract row", "False",
            lambda: str(os.path.isfile(_hs_contract) and "zHalfStaged" in read_text(_hs_contract)))
        os.remove(_hs_arch)
        _sc_conf3 = _build_backlog_fixture(sc, _build_sc_tree(
            [_build_sc_ask(3, "ungradeable", clauses=()),
             _build_sc_ask(4, "ungradeable too", clauses=())]))
        run("git", "commit", "-q", "-m", "nogrades", "--no-verify", cwd=sc)
        arm("a mandate whose every id grades `no` stops at the table, writing nothing",
            "rc=1 folder=False",
            lambda: _read_refusal("zUngradedDocket", ["EXMP-aFoo-3", "-4"]))
        arm("and the readiness table printed BEFORE the refusal", "asks: 2 examined",
            lambda: _read_refusal("zUngradedDocket", ["EXMP-aFoo-3", "-4"]))
        _sc_conf4 = _build_backlog_fixture(sc, _build_sc_tree(
            [_build_sc_ask(3, "granted", clauses=(_SEEN_HERE, _ACCEPT,
                                                  ("may", "`bin/lander-granted.sh`")))]))
        run("git", "commit", "-q", "-m", "granted", "--no-verify", cwd=sc)
        _rc11, _out11 = _read_mode(cmd_new_build, sc, _sc_conf4,
                                   {"slug": "zGrantedDocket", "asks": ["EXMP-aFoo-3"]})
        arm("a mandate over a GRANTED ask still scaffolds a README with no grant key",
            "rc=0 may=False",
            lambda: f"rc={_rc11} may=" + str(any(
                x.startswith("may:") for x in read_text(os.path.join(
                    sc, "memory/builds/zGrantedDocket/README.md")).split("\n")))
            if _rc11 == 0 else f"rc={_rc11} :: {_out11}")

        # TOOL-dPlacedRequest-21 AC5 — the placed build's scaffold, a patch of aFoo and a repeat of a
        # playbook, over the same home tree. RED, observed at the close, is a patch scaffold written with
        # no `parents:` key, which the first arm reads as its origin unrecorded.
        _pb_files = dict(_build_sc_tree([_build_sc_ask(3, "the placed ask")]))
        _pb_files["playbooks/zq-run.md"] = "# a playbook\n"
        _pb_conf = _build_backlog_fixture(sc, _pb_files)
        run("git", "commit", "-q", "-m", "placed", "--no-verify", cwd=sc)

        def _read_placed_fm(slug, argv):
            rc, out = _read_mode(cmd_placed_build, sc, _pb_conf, read_placed_build_args([slug] + argv))
            path = os.path.join(sc, "memory", "builds", slug, "README.md")
            text = read_text(path) if os.path.isfile(path) else ""
            fm = [x for x in text.split("\n---")[0].split("\n")[1:] if ":" in x and not x.startswith("opened:")]
            return f"rc={rc} {fm} quoted={'zq-placed-words' in text} :: {out if rc else ''}"

        arm("a placed patch's README carries parents: <origin> and its staged registry row", "rc=0 ['slug: zFixPatch', "
            "'slug-grammar: words=1-3 style=humorous date=none', "
            "'ids:', 'status: OPEN', 'parents: aFoo'] quoted=False",
            lambda: _read_placed_fm("zFixPatch", ["--request", "3f9c2a7d01be", "--origin", "aFoo"]))
        arm("a placed repeat's README carries authorized-by: recipe, its playbook and its pieces",
            "'status: OPEN', 'authorized-by: recipe', 'playbook: playbooks/zq-run.md', 'pieces: 3'] quoted=False",
            lambda: _read_placed_fm("zRunAgain", ["--request", "3f9c2a7d01be", "--playbook", "playbooks/zq-run.md",
                                                  "--pieces", "3"]))
        arm("both placed READMEs and the registry are staged, nothing else", "memory/builds/zFixPatch/README.md "
            "memory/builds/zRunAgain/README.md memory/project/readme-contract.txt",
            lambda: " ".join(sorted(run("git", "diff", "--cached", "--name-only", cwd=sc).split())))
        arm("a placed repeat with no --pieces is refused before any write", "a repeat takes --pieces <n>",
            lambda: read_placed_build_args(["zNoCount", "--request", "3f9c2a7d01be", "--playbook", "p.md"]))
        arm("a placed patch whose README exists is refused", "already exists, so nothing was written",
            lambda: _read_placed_fm("zFixPatch", ["--request", "3f9c2a7d01be", "--origin", "aFoo"]))

        # TOOL-aProppedDoor-2 AC8 — `--bind-readme` adds one bound row for a README somebody wrote and stages the
        # registry; a second call adds none, and neither does one for a README an exempt row names. RED, observed at
        # the close, is `add_contract_row` looking for a bound row alone, which binds the exempt README too.
        def _read_bind(slug, *exempt):
            """What one `--bind-readme` call adds for `slug`, its README named by an exempt row first where asked."""
            home = f"memory/builds/{slug}/README.md"
            path = os.path.join(sc, "memory", CONTRACT_REGISTRY)
            if exempt:
                write_text(path, "".join(x + "\n" for x in read_text(path).splitlines() if not x.startswith(home + "\t"))
                           + "\t".join([home, "exempt", "1", "abcdef12", "seeded"]) + "\n")
            before = read_text(path)
            rc, _out = _read_mode(cmd_bind_readme, sc, _pb_conf, slug)
            after = read_text(path)
            return (f"rc={rc} added={[x.split(chr(9))[1] for x in after.splitlines() if x not in before.splitlines()]} "
                    f"rows={sum(x.startswith(home + chr(9)) for x in after.splitlines())}")

        write_text(os.path.join(sc, "memory/builds/zWrittenByHand/README.md"), "---\nslug: zWrittenByHand\n---\n")
        arm("TOOL-aProppedDoor-2 AC8 — --bind-readme adds one bound row for a README already written",
            "rc=0 added=['bound'] rows=1", lambda: _read_bind("zWrittenByHand"))
        arm("TOOL-aProppedDoor-2 AC8 — a second call adds none", "rc=0 added=[] rows=1", lambda: _read_bind("zWrittenByHand"))
        arm("TOOL-aProppedDoor-2 AC8 — a README an exempt row names gains no bound row beside it",
            "rc=0 added=[] rows=1", lambda: _read_bind("aFoo", "exempt"))
        arm("TOOL-aProppedDoor-2 AC8 — a slug whose README is not in the tree is refused",
            "is not in this tree, so there is nothing to bind", lambda: cmd_bind_readme(sc, _pb_conf, "zNotWritten"))
        # TOOL-aProppedDoor-2 — the name `--write --blobs` prints for the bytes it wrote is the one git gives them.
        arm("TOOL-aProppedDoor-2 — derive_blob_name names bytes as git does", run("git", "hash-object", "--no-filters", "--",
            f"memory/{CONTRACT_REGISTRY}", cwd=sc).strip(), lambda: derive_blob_name(
                pathlib.Path(sc, "memory", CONTRACT_REGISTRY).read_bytes(),
                run("git", "rev-parse", "--show-object-format", cwd=sc).strip()))

        # TOOL-dTotalRecall-5 AC3 — both doors check a new slug against the grammar in force's
        # `mint_re`, which refuses a dated slug under the default `date=none`, before any write; and
        # a placed patch's `--origin` is read against BUILD_SLUG_RE, every grammar a build was minted
        # under. RED, observed at the close, is `slug-grammar:` dropped from `render_new_build_readme`,
        # which the front-matter arm above reads.
        _sg_dated = "d2026-10-26Loop"
        arm("--new-build refuses a slug the grammar in force does not mint, and writes nothing",
            "rc=1 folder=False", lambda: _read_refusal(_sg_dated, ["EXMP-aFoo-3"]))
        arm("that refusal names the grammar in force and its shape",
            "is not a build slug the grammar in force mints: words=1-3 style=humorous date=none, the shape",
            lambda: _read_refusal(_sg_dated, ["EXMP-aFoo-3"]))
        arm("--placed-build refuses it too, naming the grammar, and writes nothing",
            "rc=1 [] quoted=False :: build-index: `d2026-10-26Loop` is not a build slug the grammar in force mints",
            lambda: _read_placed_fm(_sg_dated, ["--request", "3f9c2a7d01be", "--origin", "aFoo"]))
        arm("a placed patch's --origin `A_b`, which no grammar admits, is refused", "is not a build slug: it matches no grammar",
            lambda: _read_placed_fm("zOtherPatch", ["--request", "3f9c2a7d01be", "--origin", "A_b"]))

        # TOOL-dSteadyHold-3 AC1 — a placed patch with one staged spec renders through --write: the
        # scaffold's `status: OPEN` retires on the first spec header instead of wedging the render.
        # RED, observed at the close, is the derive_status of e0f261ed restored, which refuses the key.
        _sh_conf = _build_backlog_fixture(sc, _pb_files)
        _read_mode(cmd_placed_build, sc, _sh_conf, read_placed_build_args(
            ["zHeldPatch", "--request", "3f9c2a7d01be", "--origin", "aFoo"]))
        _sh_dir = os.path.join(sc, "memory", "builds", "zHeldPatch")
        write_text(os.path.join(_sh_dir, "spec", "2026-09-01-spec-zHeldPatch-1.md"),
                   _render_backlog_spec("EXMP-zHeldPatch-1", status="OPEN"))
        run("git", "add", "-A", cwd=sc)
        _sh_rc, _sh_out = _read_mode(cmd_write, sc, load_conf(sc))
        _sh_text = read_text(os.path.join(_sh_dir, "README.md"))
        arm("TOOL-dSteadyHold-3 AC1 — --write over a placed patch with a staged OPEN spec exits 0, renders the "
            "units pair and leaves no status: line", "rc=0 units=True status=[]",
            lambda: f"rc={_sh_rc} units={UNITS_OPEN in _sh_text} "
                    f"status={[x for x in _sh_text.split(chr(10)) if x.startswith('status:')]}"
                    + ("" if _sh_rc == 0 else f" :: {_sh_out}"))
        # TOOL-dSteadyHold-11 AC6 — the same build with the key typed `status : OPEN`, one key to the parser and
        # so to the remover; and a front matter holding no such line, which the remover refuses by name.
        # RED, observed at the close, is the remover's match on `status:` restored, then its refusal removed.
        write_text(os.path.join(_sh_dir, "README.md"), _sh_text.replace("\nids:", "\nstatus : OPEN\nids:", 1))
        run("git", "add", "-A", cwd=sc)
        _sk_flagged = [b["status_retired"] for b in collect(sc, load_conf(sc)) if b["slug"] == "zHeldPatch"]
        _sk_rc, _sk_out = _read_mode(cmd_write, sc, load_conf(sc))
        _sk_text = read_text(os.path.join(_sh_dir, "README.md"))
        arm("TOOL-dSteadyHold-11 AC6 — --write over a README whose key reads `status : OPEN` exits 0 and leaves no "
            "status key", "flagged=[True] rc=0 status=[]",
            lambda: f"flagged={_sk_flagged} rc={_sk_rc} "
                    f"status={[x for x in _sk_text.split(chr(10)) if parse_front_matter_key(x) == 'status']}"
                    + ("" if _sk_rc == 0 else f" :: {_sk_out}"))
        arm("TOOL-dSteadyHold-11 AC6 — front matter with no status line to take out is refused by the README's name",
            "memory/builds/zHeldPatch/README.md: front matter has no 'status:' line to take out",
            lambda: remove_front_matter_status(_sk_text, "memory/builds/zHeldPatch/README.md"))
        test_slug_claims(arm, _build_sc_tree([_build_sc_ask(3, "the claimed ask")]))


    # ---------------------------------------------------- the example family (TOOL-dDerivedDocket-51)
    # DECLARED BY A SCRATCH CONF AND BY NOTHING TRACKED. The sibling kit's id grammar is an ALLOWLIST
    # of the conf's declared families, so before a fixture declared the example family an `EXMP` id
    # anchored nothing anywhere — and a criterion asserting that a generated body anchors nothing was
    # answered by the allowlist rather than by the generator, green before the generator wrote a line.
    # These arms make that assertion reachable INSIDE a fixture while this repository's own corpus
    # keeps the property the example family exists for: an example id in a tracked spec still anchors
    # nothing, defines nothing and is cited by nobody.
    with tempfile.TemporaryDirectory() as exbase:
        _ex_disc, _, _ex_fam = EXAMPLE_ROW.partition(":")
        _ex_id = f"{_ex_fam}-aFoo-3"
        #: The staged break of the spec's §4, kept as a value so the control arm below and the RED
        #: that was observed by hand are the SAME line and cannot drift apart.
        _ex_break = f"- {_ex_id} — the ask"

        def _example_build(root: str) -> dict:
            """The build README `TOOL-dDerivedDocket-15`'s scaffold will write from example asks.

            Written by hand here because that unit is order 15 and lands after this one. The shape
            is the scaffold's and the point is the front matter: `streams` carries the pair's
            discipline half and `roster` its family half, which is exactly the two declarations this
            unit adds — so a fixture holding one of them trades one refusal for the other.
            """
            d = os.path.join(root, "memory", "builds", "aFoo")
            os.makedirs(os.path.join(d, "spec"), exist_ok=True)
            write_text(os.path.join(d, "spec", "2026-08-01-spec-aFoo-1.md"),
                       f"# {_ex_id} — an ask\n\n**Status:** OPEN · rev-1 · 2026-08-01 · node a · "
                       f"Tier-2 · base 0123abcd\n")
            write_text(os.path.join(d, "README.md"), "\n".join(
                ["---", "slug: aFoo", "node: a", "opened: 2026-08-01",
                 f"streams: {_ex_disc}", f"roster: {_ex_fam}", f"ids: {_ex_id}", "---",
                 "", "# aFoo", "", MARK_OPEN, MARK_CLOSE]) + "\n")
            run("git", "add", "-A", cwd=root)
            return load_conf(root)

        # AC1 — ONE carrier, read back OFF DISK. The assertion never respells the pair: it splits the
        # constant and looks for each half in the field the fixture wrote it into, so a second
        # spelling at the writer reds HERE rather than surfacing three arms later as a refusal whose
        # cause is two files away.
        ex1 = os.path.join(exbase, "declared"); os.makedirs(ex1)
        _fixture(ex1, spec_status="OPEN", example_family=True)
        ex2 = os.path.join(exbase, "undeclared"); os.makedirs(ex2)
        _fixture(ex2, spec_status="OPEN")
        # BOTH CONFS ARE READ OFF DISK, from a real `_fixture` call, and never from the renderer
        # they share. Reading the renderer graded the wrong carrier: a staged break that defaulted
        # the FIXTURE HELPER's keyword ON left these two arms green, because the renderer's own
        # default had not moved. The arm has to see what the helper actually wrote.
        _ex_on = read_text(os.path.join(ex1, ".memory-tree.conf"))
        _ex_off = read_text(os.path.join(ex2, ".memory-tree.conf"))
        _ex_written: dict = {"DISCIPLINES": "", "FAMILIES": ""}
        parse_conf(_ex_on, _ex_written)
        arm("the opted-in fixture declares BOTH halves of EXAMPLE_ROW, read back off disk", "True",
            lambda: str(_ex_disc in _ex_written["DISCIPLINES"].split()
                        and EXAMPLE_ROW in _ex_written["FAMILIES"].split()))

        # AC2 — the default is the control. OFF must be the bytes this helper wrote before the
        # keyword existed, or every arm that never asked for the example family is silently graded
        # by a different alternation than the one its assertions were written against.
        arm("the keyword omitted writes the conf this helper wrote before it existed",
            'MEMORY_ROOT=memory\nDISCIPLINES="arch"\nFAMILIES="arch:ARCH"\n',
            lambda: _ex_off)
        arm("the example family reaches no fixture that did not ask for it", "False",
            lambda: str(_ex_fam in _ex_off or _ex_disc in _ex_off))

        # AC3 — what the declaration BUYS, as the three readers it unblocks. The order is the
        # generator's own: streams is validated before roster, so the streams refusal HIDES the
        # roster one until both halves are declared, and an arm asserting only that SOME refusal
        # fired would pass over a fixture carrying half the pair with its real subject unreachable.
        _ex_conf = _example_build(ex1)
        _ex_rc_w, _ex_out_w = _read_mode(cmd_write, ex1, _ex_conf)
        _ex_rc_c, _ex_out_c = _read_mode(cmd_check, ex1, _ex_conf)
        arm("a build README filed under the example family renders and re-reads clean",
            "write=0 check=0", lambda: f"write={_ex_rc_w} check={_ex_rc_c}")
        _ex_rc2, _ex_out2 = _read_mode(cmd_check, ex2, _example_build(ex2))
        arm("with the keyword omitted the STREAMS refusal fires, naming the value and the enum",
            f"streams value '{_ex_disc}' is outside the DISCIPLINES enum", lambda: _ex_out2)
        ex3 = os.path.join(exbase, "halfway"); os.makedirs(ex3)
        _fixture(ex3, spec_status="OPEN")
        write_text(os.path.join(ex3, ".memory-tree.conf"),
                   f'MEMORY_ROOT=memory\nDISCIPLINES="arch {_ex_disc}"\nFAMILIES="arch:ARCH"\n')
        _ex_rc3, _ex_out3 = _read_mode(cmd_check, ex3, _example_build(ex3))
        arm("with the DISCIPLINE half alone the ROSTER refusal fires, naming the value and the set",
            f"roster value '{_ex_fam}' is outside the FAMILIES set", lambda: _ex_out3)

        # AC4 — the anchor property, through THIS kit's own route and bound to the fixture's root.
        # `resolve_anchor` raises rather than returning None for an absent or outdated sibling kit,
        # because None is also what a line that anchors nothing returns and every caller would then
        # read an uninstalled kit as a clean corpus.
        import corpus_ids as _cids  # noqa: PLC0415 — deferred exactly as the anchor arms above are
        try:
            _ex_anchor = _cids.resolve_anchor(ex1)
            _ex_anchor_off = _cids.resolve_anchor(ex2)
        except _cids.Problem as _ex_why:
            _ex_anchor = _ex_anchor_off = None
            print(f"arm SKIP  the example-family anchor arms did not run — {_ex_why}")
            fails.append("the example-family anchor arms were SKIPPED, so no anchor property held")
        if _ex_anchor is not None:
            _ex_lines = read_text(
                os.path.join(ex1, "memory", "builds", "aFoo", "README.md")).split("\n")
            # THE POPULATION IS ASSERTED NON-EMPTY IN THE SAME VALUE. An empty line list yields the
            # same `[]` a clean README does, which is the vacuous-selector shape this whole unit is
            # about — so the arm also says the README CARRIES the id (its `ids:` line does), and the
            # finding is then "the id is in this file and no line of it anchors" rather than "the
            # scan found nothing", which is what an unrendered or unread file would also report.
            arm("no line of the rendered example build README ANCHORS an id, and it HAS the id",
                "anchored=[] carries-the-id=True",
                lambda: f"anchored={[x for x in _ex_lines if _ex_anchor(x)]} "
                        f"carries-the-id={any(_ex_id in x for x in _ex_lines)}")
            # THE CONTROL, and the reason the arm above is evidence rather than a tautology: the
            # same predicate over the same root DOES answer the break line. Observed RED once by
            # hand with that line in the README body, per the spec's §4.
            arm("the fixture's own grammar DOES anchor the break line — the control", _ex_id,
                lambda: str(_ex_anchor(_ex_break)))
            # AC7 in fixture form: a tree that never declared the family anchors nothing in the very
            # line the declaring tree answers. That is the two-tree property this unit rests on, and
            # it is asserted over a SECOND root rather than assumed from the tracked conf.
            arm("a tree that did not declare the family anchors nothing in that same line", "None",
                lambda: str(_ex_anchor_off(_ex_break)))

    # TOOL-dDerivedDocket-53 — `read_conf_at_rev`. ONE fixture repository, four commits, because the
    # property under test is a DIFFERENCE BETWEEN REVS and a single-commit fixture cannot hold one.
    # No arm below reads this repository's own conf: an arm satisfied by whatever gov happens to
    # declare today would be green over a reader that never looked at the rev at all.
    with tempfile.TemporaryDirectory() as cbase:
        cx = os.path.join(cbase, "pinned")
        os.makedirs(cx)
        run("git", "init", "-q", "--template=", ".", cwd=cx)

        def _build_conf_commit(label: str) -> str:
            run("git", "add", "-A", cwd=cx)
            run("git", "commit", "-q", "-m", label, "--no-verify", cwd=cx)
            return run("git", "rev-parse", "HEAD", cwd=cx).strip()

        write_text(os.path.join(cx, "seed.txt"), "a tree that predates the conf entirely\n")
        _c_noconf = _build_conf_commit("no conf blob at all")
        write_text(os.path.join(cx, ".memory-tree.conf"),
                   "# every line here is a comment\n\n   \n# and not one of them declares a key\n")
        _c_silent = _build_conf_commit("a conf blob that declares nothing")
        write_text(os.path.join(cx, ".memory-tree.conf"),
                   'MEMORY_ROOT=memory-old\nASK_CUTOFF="2026-01-01"\n')
        _c_old = _build_conf_commit("the older declaration")
        write_text(os.path.join(cx, ".memory-tree.conf"),
                   'MEMORY_ROOT=memory-new\nASK_CUTOFF="2026-09-01"\n')
        _c_new = _build_conf_commit("the newer declaration, which the working tree also holds")

        def _read_pinned_conf(rev: str) -> tuple:
            """(conf, stderr) for one pinned read, with S3's notice captured off the suite's own
            stream so an arm can assert on it instead of it decorating the run."""
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                conf = read_conf_at_rev(cx, rev)
            return conf, err.getvalue()

        def _read_conf_refusal(rev: str) -> str:
            """One refusal's text with the REV ITSELF neutralised, so the distinctness arm below
            measures the WORDING and not the argument. Comparing the raw messages would be vacuous:
            every refusal embeds its own rev, so any two of them differ whatever they say, and three
            copies of one sentence would read as three distinct texts."""
            try:
                read_conf_at_rev(cx, rev)
            except Problem as exc:
                return str(exc).replace(rev, "<rev>").replace(rev[:12], "<sha>")
            return "NO REFUSAL"

        # AC1 — and it is the CONTRAST that makes it evidence. A reader that joined the key's path
        # to the working-tree root returns `memory-new` for both halves of this one value, which is
        # exactly the shape this unit exists to remove.
        arm("a pinned read takes its declarations from the REV, not from the checkout",
            "pinned=memory-old working=memory-new",
            lambda: f"pinned={_read_pinned_conf(_c_old)[0]['MEMORY_ROOT']} "
                    f"working={load_conf(cx)['MEMORY_ROOT']}")
        arm("a second key at the same older rev is pinned too, not just the first",
            "2026-01-01", lambda: _read_pinned_conf(_c_old)[0]["ASK_CUTOFF"])

        # AC2 — the three refusals. Each names the rev and the path, and none of them degrades to
        # the working tree, which would still read as pinned.
        arm("a rev that resolves to nothing is a named refusal", "resolves to no commit",
            lambda: read_conf_at_rev(cx, "deadbeef" * 5))
        arm("a rev whose tree carries no conf blob is a named refusal",
            "carries no .memory-tree.conf blob", lambda: read_conf_at_rev(cx, _c_noconf))
        arm("a conf blob that declares nothing is a named refusal, not a parse to the defaults",
            "yields zero declarations", lambda: read_conf_at_rev(cx, _c_silent))
        _c_texts = [_read_conf_refusal("deadbeef" * 5), _read_conf_refusal(_c_noconf),
                    _read_conf_refusal(_c_silent)]
        # THE COUNT OF REFUSALS IS IN THE SAME VALUE as the count of distinct texts, because three
        # reads that all returned a conf would also be "one distinct text" and would pass a
        # distinctness arm that only compared strings.
        arm("the three refusal texts are distinct from one another", "distinct=3 refused=3",
            lambda: f"distinct={len(set(_c_texts))} "
                    f"refused={sum(1 for t in _c_texts if t != 'NO REFUSAL')}")

        # AC3 — the source notice, on stderr, naming the rev. stdout is asserted EMPTY in the same
        # value: a notice that reached stdout would join a machine-read projection there.
        _c_out, _c_err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(_c_out), contextlib.redirect_stderr(_c_err):
            read_conf_at_rev(cx, _c_new)
        arm("the source notice names the rev, on stderr, and stdout stays empty",
            "notice=True names-rev=True stdout=''",
            lambda: f"notice={'conf pinned at' in _c_err.getvalue()} "
                    f"names-rev={_c_new[:12] in _c_err.getvalue()} "
                    f"stdout={_c_out.getvalue()!r}")

        # AC4 — S5's unchanged working-tree path, asserted on its own rather than only as the
        # contrast above. `load_conf` reads the checkout and nothing about it moved.
        arm("the working-tree read still answers from the checkout", "memory-new",
            lambda: load_conf(cx)["MEMORY_ROOT"])
        # THE SEED IS RESPELLED IN TWO PLACES because S4 keeps `load_conf`'s bytes, so the drift
        # that costs is held here instead of by a shared constant: `load_conf` over a root with no
        # conf file IS the seed, and the pinned read's dict must be it plus what the blob declared.
        _c_bare = os.path.join(cbase, "bare")
        os.makedirs(_c_bare)
        _c_defaults = load_conf(_c_bare)
        _c_pinned_new = _read_pinned_conf(_c_new)[0]
        _c_undeclared = ("DISCIPLINES", "FAMILIES")
        # S1's one-parser property, over the bytes that actually split two readers of one file. A
        # SECOND fixture, because this conf must be what the working tree holds AND what the blob
        # holds, and the repository above pins `memory-new` at both. `core.autocrlf` is OFF in it,
        # through the environment `main` sets before the selftest: the global setting is on, and it
        # would fold the CRLF out of the blob before the arm ever saw it.
        cy = os.path.join(cbase, "awkward")
        os.makedirs(cy)
        run("git", "init", "-q", "--template=", ".", cwd=cy)
        # WRITTEN AS BYTES, not through `write_text`, which would normalise the very thing under
        # test. CRLF endings, a LONE CR mid-file, and a utf-8 value outside ASCII: the first is the
        # control, the second is what universal newlines turns into a line break, and the third is
        # what a locale decode mis-reads on a node not in UTF-8 mode.
        with open(os.path.join(cy, ".memory-tree.conf"), "wb") as _c_fh:
            _c_fh.write(b'MEMORY_ROOT=m\xc3\xa9moire\r\nASK_CUTOFF="2026-01-01"\r\nA=1\rB=2\n')
        run("git", "add", "-A", cwd=cy)
        run("git", "commit", "-q", "-m", "an awkward conf", "--no-verify", cwd=cy)
        _c_odd_head = run("git", "rev-parse", "HEAD", cwd=cy).strip()
        _c_odd_err = io.StringIO()
        with contextlib.redirect_stderr(_c_odd_err):
            _c_odd_pinned = read_conf_at_rev(cy, _c_odd_head)
        _c_odd_tree = load_conf(cy)
        arm("the pinned read and the working-tree read agree on a conf built to split them",
            "same=True keys=['A', 'ASK_CUTOFF', 'DISCIPLINES', 'FAMILIES', 'MEMORY_ROOT']",
            lambda: f"same={_c_odd_pinned == _c_odd_tree} keys={sorted(_c_odd_pinned)}")

        arm("the pinned reader's seed is load_conf's seed, key for key and value for value",
            "extra=['ASK_CUTOFF'] missing=[] undeclared-agree=True",
            lambda: f"extra={sorted(set(_c_pinned_new) - set(_c_defaults))} "
                    f"missing={sorted(set(_c_defaults) - set(_c_pinned_new))} "
                    f"undeclared-agree="
                    f"{all(_c_pinned_new[k] == _c_defaults[k] for k in _c_undeclared)}")

    # TOOL-dDerivedDocket-36 S2 — THE BACKLOG-MODES DOCS DRIFT ARM. The module's source is read at
    # the path this file imports it by, and the README from this file's own directory, so the arm
    # names no path at all. The positive arm is the real pair; every negative arm below mutates ONE
    # side of a copy and asserts the finding names what was removed.
    _d_source = read_text(backlog.__file__)
    _d_readme = read_text(os.path.join(os.path.dirname(os.path.abspath(__file__)), "README.md"))
    _d_found, _d_v, _d_k = scan_modes_doc_drift(_d_source, _d_readme, GUARD_CODES)
    print(f"arm info  backlog-modes docs: compared {_d_v} verdicts and {_d_k} kinds")
    arm("the README's backlog-modes section defines every verdict and kind the module declares",
        "live=True findings=[]",
        lambda: f"live={_d_v > 0 and _d_k > 0} findings={_d_found}")

    def _remove_readme_lines(prefix):
        """The real README with every line opening `prefix` removed — one side mutated, one only."""
        return "\n".join(x for x in _d_readme.split("\n") if not x.startswith(prefix))

    arm("a README missing one verdict's line fails naming THAT verdict, and only it",
        "n=1 V7 is a verdict code",
        lambda: (lambda f: f"n={len(f)} {f[0] if f else ''}")(
            scan_modes_doc_drift(_d_source, _remove_readme_lines("- `V7`"), GUARD_CODES)[0]))
    arm("V1's line is not satisfied by V10's — the closing backtick bounds the code",
        "n=1 V1 is a verdict code",
        lambda: (lambda f: f"n={len(f)} {f[0] if f else ''}")(
            scan_modes_doc_drift(_d_source, _remove_readme_lines("- `V1`"), GUARD_CODES)[0]))
    arm("a README missing one kind's line fails naming that kind",
        "n=1 KEEP is a disposition kind",
        lambda: (lambda f: f"n={len(f)} {f[0] if f else ''}")(
            scan_modes_doc_drift(_d_source, _remove_readme_lines("- `KEEP`"), GUARD_CODES)[0]))
    arm("a generator population code missing from the README is named too",
        "V19 is a verdict code",
        lambda: scan_modes_doc_drift(_d_source, _remove_readme_lines("- `V19`"), GUARD_CODES)[0])
    # THE CODES COME FROM THE MODULE. A code the module raises and the README never mentions must be
    # named against the unchanged README — an extractor reading the README could not see it.
    arm("a code raised in the module and absent from the README is named against the real README",
        "V99 is a verdict code",
        lambda: scan_modes_doc_drift(_d_source + "\n_X = Verdict(99, 'x', ())\n",
                                     _d_readme, GUARD_CODES)[0])
    arm("a module whose extraction yields nothing is a DEAD PROBE, not agreement", "DEAD PROBE",
        lambda: scan_modes_doc_drift("", _d_readme, GUARD_CODES)[0])
    arm("codes with no kinds is a DEAD PROBE too — each side is asserted live on its own",
        "DEAD PROBE — the ask module's source yielded 2 verdict code(s) and 0",
        lambda: scan_modes_doc_drift("VERDICT_CODES = (1, 2)\n", _d_readme, GUARD_CODES)[0])
    arm("the generator's extra codes cannot stand in for a dead module extraction", "DEAD PROBE",
        lambda: scan_modes_doc_drift("STATUS_VERBS = ('CLOSED',)\n", _d_readme, GUARD_CODES)[0])
    _d_non = "VERDICT_CODES = (1,)\nSTATUS_VERBS = ('CLOSED',)\nNON_VERBS = ('OPEN',)\n"
    arm("NON_VERBS declares no kind: a derived token is not a disposition", "kinds=('CLOSED',)",
        lambda: f"kinds={extract_ask_vocabulary(_d_non)[1]}")
    arm("a README with no backlog-modes heading is named, not read as an empty agreement",
        "carries no `## Backlog modes",
        lambda: scan_modes_doc_drift(_d_source, _d_readme.replace(MODES_HEADING, "## Elsewhere"),
                                     GUARD_CODES)[0])

    # TOOL-aMendedFleet-12 — LIVE.md's `Last record` and `Activity` columns, three arms (S7).
    _l_spec = "memory/builds/{0}/spec/2026-09-01-spec-{0}-1.md"
    _l_none = ("---\nslug: aNone\nnode: a\nopened: 2026-08-01\nstreams: tool\nroster: EXMP\n"
               "ids: EXMP-aNone-1\nstatus: OPEN\n---\n\n# aNone\n\n" + MARK_OPEN + "\n" + MARK_CLOSE + "\n")
    _l_files = {
        # aSpec's newest date is a status-header date, and it is the anchor.
        "memory/builds/aSpec/README.md": _render_backlog_readme("aSpec"),
        _l_spec.format("aSpec"): _render_backlog_spec("EXMP-aSpec-1").replace("2026-09-01 ·", "2026-09-30 ·"),
        # aFile's is a record FILENAME, exactly 21 days before the anchor: active.
        "memory/builds/aFile/README.md": _render_backlog_readme("aFile"),
        _l_spec.format("aFile"): _render_backlog_spec("EXMP-aFile-1"),
        "memory/builds/aFile/build/2026-09-09-build-EXMP-aFile-1-1-note.md": "# a note\n",
        # aAsk's is an ask's `filed` date, 22 days before the anchor: dormant.
        "memory/builds/aAsk/README.md": _render_backlog_readme("aAsk"),
        _l_spec.format("aAsk"): _render_backlog_spec("EXMP-aAsk-1"),
        "memory/builds/aAsk/BACKLOG.md": _render_backlog_file(
            "aAsk", [backlog.render_ask_row("EXMP-aAsk-2", "2026-09-08", "an ask")]),
        # aNone carries no dated record at all: its cell is its `opened`.
        "memory/builds/aNone/README.md": _l_none,
        "memory/builds/aNone/spec/legacy-note.md": "# no header here\n",
    }
    with tempfile.TemporaryDirectory() as _l_base:
        _l_t = os.path.join(_l_base, "dormant"); os.makedirs(_l_t)
        _l_conf = dict(_build_backlog_fixture(_l_t, _l_files), LIVE_DORMANT_DAYS="21")
        _l_live = plan(_l_t, _l_conf)[0]["memory/LIVE.md"]
        arm("AC3 — every date source reaches its row, the 21-day boundary is active and 22 is dormant",
            "| [aFile](builds/aFile/README.md) | SPECCED | a | 2026-09-01 | tool | 1 | 2026-09-09 | active |\n"
            "| [aSpec](builds/aSpec/README.md) | SPECCED | a | 2026-09-01 | tool | 1 | 2026-09-30 | active |\n"
            "| [aAsk](builds/aAsk/README.md) | SPECCED | a | 2026-09-01 | tool | 2 | 2026-09-08 | dormant |\n"
            "| [aNone](builds/aNone/README.md) | OPEN | a | 2026-08-01 | tool | 1 | 2026-08-01 | dormant |\n",
            lambda: _l_live)
        arm("AC3 — the anchor sentence names the threshold, the newest date and the build that set it",
            "Dormant: no record dated within 21 days of 2026-09-30, the newest record date in this "
            "tree (aSpec).", lambda: _l_live)
        arm("AC3 — a zero LIVE_DORMANT_DAYS refuses by name",
            "LIVE_DORMANT_DAYS='0' is not a positive whole number",
            lambda: plan(_l_t, dict(_l_conf, LIVE_DORMANT_DAYS="0")))
        # AC4 — blank renders the pre-unit file. The oracle is that render, frozen here as it shipped.
        _l_blank = dict(_l_conf, LIVE_DORMANT_DAYS="")
        _l_rows = [f"| [{b['slug']}](builds/{b['slug']}/README.md) | {b['status']} | {b['fm']['node']} | "
                   f"{b['fm']['opened']} | {b['fm']['streams']} | {len(b['roster'])} |"
                   for b in collect(_l_t, _l_blank) if b["status"] not in TERMINAL]
        _l_old = "\n".join([
            GEN_HEADER, "# memory/LIVE.md — builds with at least one non-terminal unit", "",
            "Derived, never authored: a build leaves this file when every one of its units reaches a",
            "terminal status. Nothing here is edited by hand.", "",
            "| Build | Status | Node | Opened | Streams | Ids (n) |", "|---|---|---|---|---|---|"]
            + _l_rows + ["", LIVE_OVERLAP_HEADING, "", "none"]) + "\n"   # TOOL-dIndexedDesign-2 S5: on every render
        arm("AC4 — a blank LIVE_DORMANT_DAYS renders the pre-unit LIVE.md byte for byte", "True",
            lambda: str(len(_l_rows) == 4 and plan(_l_t, _l_blank)[0]["memory/LIVE.md"] == _l_old))
        # TOOL-dIndexedDesign-2 AC5 — the design index's view: two builds' declared paths, before an acknowledgement,
        # after a path one, and after each pair's. RED-first, staged at the close: `render_live_overlaps` keeping
        # the builds of one side only, which drops the second line.
        _ov_t = os.path.join(_l_base, "overlaps"); os.makedirs(_ov_t)

        def _read_overlap_section(edges):
            """The section over two specs of aOne and two of aTwo, `edges` the bullet each of aTwo's carries."""
            shape = "\n## 3. Non-goals (OUT)\n\n### Edges\n\n{}\n\n## 4. Design\n\n### Files touched\n\n{}\n"
            files = {}
            for slug, n, bullet, paths in (("aOne", 1, "none", "`src/a.py` `src/pkg/b.py`"), ("aOne", 2, "none", "`src/a.py`"),
                                           ("aTwo", 1, edges[0], "`src/a.py`"), ("aTwo", 2, edges[1], "`src/pkg/`")):
                files[f"memory/builds/{slug}/README.md"] = _render_backlog_readme(slug)
                files[f"memory/builds/{slug}/spec/2026-09-01-spec-{slug}-{n}.md"] = \
                    _render_backlog_spec(f"EXMP-{slug}-{n}") + shape.format(bullet, paths)
            conf = _build_backlog_fixture(_ov_t, files)
            return plan(_ov_t, conf)[0]["memory/LIVE.md"].partition(LIVE_OVERLAP_HEADING)[2]

        arm("TOOL-dIndexedDesign-2 AC5 — each build's line counts its unacknowledged unit pairs, the other build and the paths",
            "- aOne · 3 unacknowledged unit pair(s) · with aTwo · paths: src/a.py, src/pkg/b.py\n"
            "- aTwo · 3 unacknowledged unit pair(s) · with aOne · paths: src/a.py, src/pkg/b.py\n",
            lambda: _read_overlap_section(("none", "none")))
        arm("TOOL-dIndexedDesign-2 AC5 — a path acknowledged by one side leaves the count",
            "- aOne · 1 unacknowledged unit pair(s) · with aTwo · paths: src/pkg/b.py\n",
            lambda: _read_overlap_section(("- **overlaps** `src/a.py` — any.", "none")))
        arm("TOOL-dIndexedDesign-2 AC5 — with every pair acknowledged the section reads none", "\n\nnone\n",
            lambda: _read_overlap_section(("- **overlaps** `src/a.py` — any.", "- **overlaps** `EXMP-aOne-1` — one.")))
        arm("TOOL-dIndexedDesign-2 S5 — a line is cut at check 7's cap in bytes, and each list names three", "True",
            lambda: str((lambda v: len(v[3].encode()) == 60 and ", +2 · paths: " in render_live_overlaps(
                {"aOne": (9, ["b", "c", "d", "e", "f"], ["p"])})[3])(render_live_overlaps(
                    {"aOne": (9, ["b", "c", "d", "e", "f"], ["p" * 90])}, {"ENTRY_CAP_CHARS": "60"}))))
        # TOOL-aMendedFleet-13 — LIVE.md's `Landed-unclosed` column. The resolvers are dict lookups
        # that raise KeyError, a LookupError, so the AC5 one is exactly what resolve_kit_dir raises.
        arm("TOOL-aMendedFleet-13 AC6 — a blank LIVE_LANDED_UNCLOSED never resolves the drift kit and "
            "moves no byte, with and without the dormancy pair", "True True",
            lambda: "{} {}".format(
                plan(_l_t, dict(_l_blank, LIVE_LANDED_UNCLOSED=""),
                     resolve=lambda *_a: {}["a blank key resolved the drift kit"])[0]["memory/LIVE.md"]
                == _l_old,
                plan(_l_t, dict(_l_conf, LIVE_LANDED_UNCLOSED=" "),
                     resolve=lambda *_a: {}["a blank key resolved the drift kit"])[0]["memory/LIVE.md"]
                == _l_live))
        # PLAY-dOrderedCharter-17 AC3: where this arm asserted the refusal, the slot renders its state.
        arm("PLAY-dOrderedCharter-17 AC3 — a set key whose drift kit does not resolve renders the column "
            "not-installed and proceeds",
            " | active | not-installed: drift-audit |\n",
            lambda: plan(_l_t, dict(_l_conf, LIVE_LANDED_UNCLOSED="1"),
                         resolve=lambda *_a: {}["no drift-audit kit in this fixture"])[0]["memory/LIVE.md"])
        arm("TOOL-aMendedFleet-13 S5 — a value other than blank or 1 refuses by name",
            "LIVE_LANDED_UNCLOSED='yes' is not one of its two legal values",
            lambda: plan(_l_t, dict(_l_conf, LIVE_LANDED_UNCLOSED="yes")))
        _k_read: dict = {}
        _k_live = render_live(collect(_l_t, _l_conf, backlog_out=_k_read), "memory", _l_conf, _k_read,
                              {"aSpec": 2})
        arm("TOOL-aMendedFleet-13 S3 — the sentence follows the dormancy sentence",
            "tree (aSpec).\n\nLanded-unclosed: the build's non-terminal units", lambda: _k_live)
        arm("TOOL-aMendedFleet-13 S3 — the column trails the dormancy pair, zero included",
            "| Last record | Activity | Landed-unclosed |\n|---|---|---|---|---|---|---|---|---|\n"
            "| [aFile](builds/aFile/README.md) | SPECCED | a | 2026-09-01 | tool | 1 | 2026-09-09 | active | 0 |\n"
            "| [aSpec](builds/aSpec/README.md) | SPECCED | a | 2026-09-01 | tool | 1 | 2026-09-30 | active | 2 |\n",
            lambda: _k_live)
        # TOOL-dTotalRecall-5 AC9 — the `shown` date renders beside the slug in the link text, never
        # in its target, and `none` renders the bare slug; both views read one `render_label`.
        import id_grammar as _sg_kit  # noqa: PLC0415 — deferred exactly as the anchor arms above
        _sg_shown = _sg_kit.SlugGrammar(date="shown")
        arm("TOOL-dTotalRecall-5 AC9 — under `shown` a LIVE link's text carries the opened date, its target the slug",
            "| [aSpec (2026-09-01)](builds/aSpec/README.md) | SPECCED |",
            lambda: render_live(collect(_l_t, _l_blank), "memory", _l_blank, None, None, _sg_shown))
        arm("TOOL-dTotalRecall-5 AC9 — and a ledger shard's link text too",
            "| [aSpec (2026-09-01)](../builds/aSpec/README.md) | a | 2026-09-01 |",
            lambda: "".join(render_shards(collect(_l_t, _l_blank), "memory", _sg_shown).values()))
        arm("TOOL-dTotalRecall-5 AC9 — under `none` the label is the bare slug", "dClosedLoop|",
            lambda: _sg_kit.SlugGrammar(date="none").render_label("dClosedLoop", "2026-10-26") + "|")
        # SLUG_DEFAULTS restates the catalogue's three defaults for a tree with no policy kit; held to
        # the rows here wherever the policy kit resolves, one SKIP line where it does not.
        try:
            _sg_pol = backlog.resolve_kit_dir("policy", "catalogue.toml", pathlib.Path(__file__).resolve().parent)
        except LookupError as _sg_why:
            _sg_pol = None
            print(f"arm SKIP  SLUG_DEFAULTS against the catalogue rows — no policy kit resolves: {_sg_why}")
        if _sg_pol is not None:
            import tomllib  # noqa: PLC0415 — only this arm reads the catalogue
            _sg_rows = {k["name"]: k.get("default") for k in tomllib.loads(
                (_sg_pol / "catalogue.toml").read_text(encoding="utf-8")).get("key", [])}
            arm("TOOL-dTotalRecall-5 — SLUG_DEFAULTS is the catalogue rows' defaults, key for key", "True",
                lambda: str({k: _sg_rows.get(k) for k in _sg_kit.SLUG_DEFAULTS} == _sg_kit.SLUG_DEFAULTS))
        # AC2 — the pure mapping over a live build and a terminal one. The third row carries the live
        # unit's OWN id at a path the fixture never tracked, so only the (file, id) pair rejects it.
        _k_t = os.path.join(_l_base, "landed"); os.makedirs(_k_t)
        _k_conf = _build_backlog_fixture(_k_t, {
            "memory/builds/aLive/README.md": _render_backlog_readme("aLive"),
            _l_spec.format("aLive"): _render_backlog_spec("EXMP-aLive-1"),
            "memory/builds/aDone/README.md": _render_backlog_readme("aDone"),
            _l_spec.format("aDone"): _render_backlog_spec("EXMP-aDone-1", "CLOSED"),
        })
        _k_rows = [{"file": _l_spec.format("aLive"), "id": "EXMP-aLive-1"},
                   {"file": _l_spec.format("aDone"), "id": "EXMP-aDone-1"},
                   {"file": "memory/builds/aLive/spec/2026-09-02-spec-aLive-1-copy.md", "id": "EXMP-aLive-1"}]
        arm("TOOL-aMendedFleet-13 AC2 — a terminal or untracked row counts nowhere, the live one once",
            "[('aDone', 0), ('aLive', 1)]",
            lambda: str(sorted(derive_landed_counts({"detail": _k_rows}, collect(_k_t, _k_conf),
                                                    "memory").items())))
        # AC2 — the same tracked bytes committed a year apart render one LIVE.md. The commit dates are
        # asserted apart first, so an arm whose fixtures collapsed to one date cannot pass vacuously.
        _l_renders, _l_dates = [], []
        for _l_n, _l_when in (("y1", "2025-01-15T12:00:00"), ("y2", "2026-01-15T12:00:00")):
            _l_r = os.path.join(_l_base, _l_n); os.makedirs(_l_r)
            _l_c = dict(_build_backlog_fixture(_l_r, _l_files), LIVE_DORMANT_DAYS="21")
            subprocess.run(("git", "commit", "-q", "--no-verify", "-m", "f"), cwd=_l_r, check=True,
                           capture_output=True,
                           env=dict(_build_git_env(), GIT_AUTHOR_DATE=_l_when, GIT_COMMITTER_DATE=_l_when))
            _l_dates.append(run("git", "log", "-1", "--format=%ad %cd", "--date=short", cwd=_l_r).strip())
            _l_renders.append(plan(_l_r, _l_c)[0]["memory/LIVE.md"])
        arm("AC2 — two trees a year apart in commit dates render one LIVE.md", "apart=True same=True",
            lambda: f"apart={_l_dates[0] != _l_dates[1]} same={_l_renders[0] == _l_renders[1]}")

    # TOOL-aMendedFleet-19 AC6 — the attribution delimits the slug on both sides, so `zAFix` never claims
    # `zAFixB`'s README or ids. A substring match would attribute all four and count none elsewhere.
    _d_keys = ["check 9\tmemory/builds/zAFix/README.md", "check 21\tTOOL-zAFix-3 cited by nothing",
               "check 9\tmemory/builds/zAFixB/README.md", "check 21\tTOOL-zAFixB-2 cited by nothing", ""]
    arm("TOOL-aMendedFleet-19 AC6 — zAFix takes its README and id, zAFixB's two count elsewhere",
        "['memory/builds/zAFix/README.md', 'TOOL-zAFix-3 cited by nothing'] 2",
        lambda: "%s %d" % ([k for _r, k in scan_doctor_offenders(_d_keys, "zAFix", "memory")[0]],
                           scan_doctor_offenders(_d_keys, "zAFix", "memory")[1]))
    # AC5 — a hygiene child exiting 2, or exiting 1 naming no key, is unanswered: exit 2, naming the
    # grader, and the slot-contract finding beside it still prints. The third arm holds the answered
    # case at 1, so a verdict returning 2 unconditionally cannot pass the pair.
    _d_slot = {"grader": "slot-contract", "answered": True, "why": "", "mine": [("registry", "no row")],
               "elsewhere": 0}
    for _d_code in (2, 1):
        _d_hyg = {"grader": "hygiene", "answered": True, "why": "", "code": _d_code, "mine": [],
                  "elsewhere": 0}
        arm(f"TOOL-aMendedFleet-19 AC5 — hygiene exit {_d_code} with no key reads exit 2, slot finding kept",
            "2 True True", lambda h=_d_hyg: "%d %s %s" % (
                derive_doctor_verdict("zAFix", [h, _d_slot])[0],
                "doctor zAFix: hygiene did not answer" in "\n".join(derive_doctor_verdict("zAFix", [h, _d_slot])[1]),
                "doctor zAFix: slot-contract registry — no row" in "\n".join(derive_doctor_verdict("zAFix", [h, _d_slot])[1])))
    arm("TOOL-aMendedFleet-19 S4 — an answered hygiene run with a key elsewhere and a slot finding reads 1",
        "1", lambda: str(derive_doctor_verdict("zAFix", [
            {"grader": "hygiene", "answered": True, "why": "", "code": 1, "mine": [], "elsewhere": 3},
            _d_slot])[0]))

    # TOOL-aMendedFleet-20 AC5 — the skeleton follows a FIXTURE template's fence, renamed heading and
    # all, writes one §5 bullet per fixture row, and carries `order` only when given. The heading list
    # is compared whole and in order, so a render that drops or reorders one cannot pass.
    _n_tpl = ("# T\n\n## 1. Prose outside the fence\n\n```markdown\n# <FAMILY-slug-seq> — <title>\n\n"
              "## 1. Aim\n\n## 2. Scope (IN)\n\n## 5. Production-readiness checklist\n\n"
              "```markdown\n- AC1 example\n```\n\n## 6. Acceptance criteria\n\n## 11. Extra\n```\n")
    _n_args = ("memory/TEMPLATE-SPEC.md", "ARCH-aFix-3", "2", "0123abcd", "2026-10-04", "arch")
    _n_out = render_spec_skeleton(_n_tpl, *_n_args, "", ["alpha", "beta / gamma"], slug="aFix")
    _n_ord = render_spec_skeleton(_n_tpl, *_n_args, "7", ["alpha"], slug="aFix")
    arm("TOOL-aMendedFleet-20 AC5 — the fixture fence's headings, in order, and nothing else",
        "['## 1. Aim', '## 2. Scope (IN)', '## 5. Production-readiness checklist', "
        "'## 6. Acceptance criteria', '## 11. Extra']",
        lambda: str([ln for ln in _n_out.split("\n") if ln.startswith("## ")]))
    arm("TOOL-aMendedFleet-20 AC5 — one §5 bullet per fixture READINESS_ROWS row",
        "['- alpha — ', '- beta / gamma — ']",
        lambda: str([ln[:ln.index("— ") + 2] for ln in _n_out.split("## 5.")[1].split("## 6.")[0]
                     .split("\n") if ln.startswith("- ")]))
    arm("TOOL-aMendedFleet-20 AC5 — the header parses, and carries order only when passed",
        "True True False True",
        lambda: "%s %s %s %s" % (bool(HDR_RE.match(_n_out.split("\n")[2])),
                                 bool(HDR_RE.match(_n_ord.split("\n")[2])),
                                 "order" in _n_out.split("\n")[2],
                                 _n_ord.split("\n")[2].endswith("· streams arch · order 7")))
    arm("TOOL-aMendedFleet-20 S3 — a template with no skeleton fence is refused, never guessed",
        "carries no skeleton fence",
        lambda: render_spec_skeleton("# T\n\n## 1. Goal\n", *_n_args, "", [], slug="aFix"))

    # TOOL-aRoutedQuill-1 AC6 — a template carrying BOTH fences, the Tier-1 one above a Tier-2 one
    # that nests a fence. The base generator took the first fence as the start and the last fence
    # line as the end, so it merged both heading lists; each tier must read its own fence only.
    _q_t1 = ("```markdown\n# <FAMILY-slug-seq> — <title>\n\n**Status:** OPEN · rev-1 · YYYY-MM-DD · "
             "node <tag> · Tier-1 · base <sha8>\n\n## 1. Goal\n\n## 2. Scope (IN)\n\n"
             "## 3. Non-goals (OUT)\n\n## 4. Design\n\n## 5. Acceptance criteria\n\n## 6. Gates\n\n"
             "## 7. Open questions\n\n## 8. Revision log\n```\n\n")
    _q_t2 = ("```markdown\n# <FAMILY-slug-seq> — <title>\n\n**Status:** OPEN · rev-1 · YYYY-MM-DD · "
             "node <tag> · Tier-<1|2> · base <sha8>\n\n## 1. Goal\n\n## 5. Production-readiness "
             "checklist\n\n## 6. Acceptance criteria\n\n```markdown\n- AC1 example\n```\n\n"
             "## 9. Revision log\n```\n")
    _q_both = "# T\n\n" + _q_t1 + _q_t2
    _q_args = ("memory/TEMPLATE-SPEC.md", "ARCH-aFix-3", "1", "0123abcd", "2026-10-04", "arch")
    _q_one = render_spec_skeleton(_q_both, *_q_args, "", ["alpha"], slug="aFix")
    _q_two = render_spec_skeleton(_q_both, *(_q_args[:2] + ("2",) + _q_args[3:]), "", ["alpha"], slug="aFix")
    arm("TOOL-aRoutedQuill-1 AC6 — --tier 1 writes the Tier-1 fence's eight headings and nothing else",
        "['## 1. Goal', '## 2. Scope (IN)', '## 3. Non-goals (OUT)', '## 4. Design', "
        "'## 5. Acceptance criteria', '## 6. Gates', '## 7. Open questions', '## 8. Revision log']",
        lambda: str([ln for ln in _q_one.split("\n") if ln.startswith("## ")]))
    arm("TOOL-aRoutedQuill-1 AC6 — Tier-1 section 5 gets the criterion slot, never the readiness rows",
        "True False",
        lambda: "%s %s" % ("- **AC1** — When" in _q_one.split("## 5.")[1].split("## 6.")[0],
                           "- alpha — " in _q_one))
    arm("TOOL-aRoutedQuill-1 AC6 — --tier 2 reads the LAST fence only, byte-identical to a template "
        "without the Tier-1 fence", "True",
        lambda: str(_q_two == render_spec_skeleton("# T\n\n" + _q_t2, *(_q_args[:2] + ("2",)
                                                    + _q_args[3:]), "", ["alpha"], slug="aFix")))
    arm("TOOL-aRoutedQuill-1 S5 — --tier 1 against a template with no Tier-1 fence is refused by name",
        "carries no Tier-1 skeleton fence",
        lambda: render_spec_skeleton("# T\n\n" + _q_t2, *_q_args, "", [], slug="aFix"))

    # TOOL-dIndexedDesign-9 AC9 — SPEC_TAGS_CUTOFF at the skeleton's own date writes every heading by tag, both
    # tiers, each body still its title's; blank or a day later writes the template's bytes, and a title the
    # table lacks refuses. RED with the cutoff never read, which writes numbered headings under the set key.
    def read_skeleton_heads(tier, cutoff):
        text = render_spec_skeleton(_q_both, *(_q_args[:2] + (tier,) + _q_args[3:]), "", ["alpha"], slug="aFix",
                                    tags_cutoff=cutoff)
        return [ln[3:] for ln in text.split("\n") if ln.startswith("## ")], text
    arm("TOOL-dIndexedDesign-9 AC9 — at the cutoff --tier 1 names its eight sections by tag",
        "['[section.goal] Goal', '[section.scope] Scope (IN)', '[section.non-goals] Non-goals (OUT)', "
        "'[section.design] Design', '[section.acceptance] Acceptance criteria', '[section.gates] Gates', "
        "'[section.open-questions] Open questions', '[section.revision-log] Revision log']",
        lambda: str(read_skeleton_heads("1", "2026-10-04")[0]))
    arm("TOOL-dIndexedDesign-9 AC9 — at the cutoff --tier 2 names its sections by tag, each body its title's",
        "['[section.goal] Goal', '[section.readiness] Production-readiness checklist', "
        "'[section.acceptance] Acceptance criteria', '[section.revision-log] Revision log'] True",
        lambda: "%s %s" % (read_skeleton_heads("2", "2026-10-04")[0],
                           "- **AC1** — When" in read_skeleton_heads("2", "2026-10-04")[1]
                           .split("## [section.acceptance]")[1].split("## ")[0]))
    arm("TOOL-dIndexedDesign-9 AC9 — a blank cutoff and a later one write the numbered skeleton's bytes",
        "True True",
        lambda: "%s %s" % (read_skeleton_heads("1", "")[1] == _q_one,
                           read_skeleton_heads("1", "2026-10-05")[1] == _q_one))
    arm("TOOL-dIndexedDesign-9 S9 — a title the tag table lacks is refused by name under the set key",
        "names no section SPEC_SECTION_TAGS tags",
        lambda: render_spec_skeleton(_n_tpl, *_n_args, "", [], slug="aFix", tags_cutoff="2026-10-04"))

    # TOOL-dIndexedDesign-7 AC8 — `--fields` writes the three field sub-heads, each in its own section with a fill
    # slot, and so does a reached cutoff; a blank or a later one writes the bytes it wrote before. RED with one
    # sub-head dropped from the skeleton, and with a blank cutoff writing them unasked.
    def read_field_heads(tpl, cutoff="", **flag):
        text = render_spec_skeleton(tpl, *_q_args, "", ["alpha"], slug="aFix", tags_cutoff=cutoff, **flag)
        out = []
        for sec in ("section.non-goals", "section.design"):
            parts = re.split(r"^### (.*)$", design_lib.read_spec_section(text, sec) or "", flags=re.M)
            out += [f"{sec}:{h}:{FILL_MARKER in b}" for h, b in zip(parts[1::2], parts[2::2])
                    if h in ("Definitions", "Interfaces", "Invariants")]
        return out
    _f_want = "['section.non-goals:Invariants:True', 'section.design:Definitions:True', 'section.design:Interfaces:True']"
    arm("TOOL-dIndexedDesign-7 AC8 — --fields writes the three sub-heads, each with a fill slot in its section",
        _f_want, lambda: str(read_field_heads(_q_both, fields=True)))
    arm("TOOL-dIndexedDesign-7 AC8 — at the cutoff they are written unasked",
        _f_want, lambda: str(read_field_heads(_q_both, "2026-10-04")))
    arm("TOOL-dIndexedDesign-7 AC8 — without the flag a blank cutoff and a later one write none of them", "[] []",
        lambda: f"{read_field_heads(_q_both)} {read_field_heads(_q_both, '2026-10-05')}")
    arm("TOOL-dIndexedDesign-7 S8 — the flag is parsed bare, beside the valued ones, and named in the usage",
        "True False 3 True",
        lambda: "%s %s %s %s" % (read_new_spec_args(["ARCH-aFix-3", "--fields", "--tier", "2", "--order", "3"])["fields"],
                                 read_new_spec_args(["ARCH-aFix-3", "--tier", "2"])["fields"],
                                 read_new_spec_args(["ARCH-aFix-3", "--fields", "--tier", "2", "--order", "3"])["order"],
                                 "[--fields]" in NEW_SPEC_USAGE))

    test_staged_render(arm)
    test_staged_write(arm)
    test_write_moved(arm)
    test_render_stamp(arm)
    test_coverage_region(arm)
    test_coverage_stub(arm)
    arm("TOOL-dTrueNorth-16 AC15 — read_header_verbs refuses an expand returning three values with backlog.Problem "
        "naming the (ids, bad) contract and the spec path", "True",
        lambda: str((lambda o: o.startswith("backlog.Problem: memory/builds/dXFix/spec/s.md:") and "(ids, bad)" in o)(
            check_expand_contract())))
    test_asbuilt_view(arm)
    test_front_matter_schema(arm)
    test_bounded_reads(arm)
    test_seams_records(arm)
    test_reentry_joins(arm)
    test_forwarded_new_spec(arm)
    # TOOL-dLinkedLibrary-13 S8 — the research-return kind's fixture, one arm per case, each reading the case's
    # PASS line; the `design-unmarked` case fails where its planted design record passes the check.
    for case in (None, *research_returns.PLANTS):
        arm(f"TOOL-dLinkedLibrary-13 — research_returns.py --fixture{' --plant ' + case if case else ''}",
            f"fixture {case or 'none'} · PASS", lambda case=case: "\n".join(research_returns.run_fixture(case)[0]))
    # TOOL-dLinkedLibrary-6 S7 — the library views' fixture, one arm per case, each reading the case's PASS
    # line; the `research-empty` case fails where an empty research view passes `--check`.
    for case in (None, *library_views.PLANTS):
        arm(f"TOOL-dLinkedLibrary-6 — library_views.py --fixture{' --plant ' + case if case else ''}",
            f"fixture {case or 'none'} · PASS", lambda case=case: "\n".join(library_views.run_fixture(case)[0]))
    # TOOL-dIndexedDesign-15 — the stream planner's fixture, one arm per case, each reading the case's PASS line; the
    # `pair-cross-stream` case fails where the pairing arm asks only two units of one order, and `pair-root-file` and
    # `parallel-step` fail where the write sets drop a root file (TOOL-dIndexedDesign-37). A harness case where no
    # review harness is installed is printed `unarmed` and counts as no arm that held.
    import plan_streams  # noqa: PLC0415 — it imports this module, so never at the top
    for case in (None, *plan_streams.PLANTS):
        label = f"TOOL-dIndexedDesign-15 — plan_streams.py --fixture{' --plant ' + case if case else ''}"
        said, code = plan_streams.run_fixture(case)
        if code == plan_streams.EXIT_UNARMED:
            print(f"arm unarmed {label} — {said[-1]}")
        else:
            arm(label, f"fixture {case or 'none'} · PASS", lambda said=said: "\n".join(said))
    # TOOL-dSteadyHold-11 AC7 — a branch ref holding garbage beside an unborn one: `git rev-parse --verify --quiet`
    # exits 1 for both, and only the unborn one arms no view. RED, observed at the close, is that exit-1 reading
    # restored in `check_head_born`.
    with tempfile.TemporaryDirectory() as hb:
        _hb = {name: os.path.join(hb, name) for name in ("unborn", "garbage")}
        for name, path in _hb.items():
            os.makedirs(path)
            run("git", "init", "-q", cwd=path)
        _hb_ref = os.path.join(_hb["garbage"], ".git", *read_text(
            os.path.join(_hb["garbage"], ".git", "HEAD")).split()[1].split("/"))
        os.makedirs(os.path.dirname(_hb_ref), exist_ok=True)
        write_text(_hb_ref, "garbage\n")
        arm("TOOL-dSteadyHold-11 AC7 — a garbage branch ref is no unborn HEAD", "unborn=False garbage=True",
            lambda: " ".join(f"{name}={library_views.check_head_born(path)}" for name, path in _hb.items()))
        arm("TOOL-dSteadyHold-11 AC7 — a tree with no commit arms no view", "armed=[]",
            lambda: f"armed={library_views.read_armed_views(_hb['unborn'])}")
        arm("TOOL-dSteadyHold-11 AC7 — a garbage branch ref meets the policy reader's own refusal",
            "ValueError: memory.library-views did not read:", lambda: library_views.read_armed_views(_hb["garbage"]))
    # TOOL-dLinkedLibrary-1 S12 — the reuse entries' and the decision rubric's fixtures, one arm per case, each
    # reading the case's PASS line; the `accept-unproven` case fails where an unproven accept writes a part.
    for module in (reuse_entries, decision_rubric):
        for case in (None, *module.PLANTS):
            arm(f"TOOL-dLinkedLibrary-1 — {module.__name__}.py --fixture{' --plant ' + case if case else ''}",
                f"fixture {case or 'none'} · PASS",
                lambda module=module, case=case: "\n".join(module.run_fixture(case)[0]))

    # THE SIBLING MODULE'S OWN ARMS RUN HERE, inside this leg, rather than as a leg of their own.
    # `backlog.py` is a LIBRARY with no bar leg and no adopter-visible verb; a second leg for it
    # would be one more row in the manifest for a file this one already imports. Its arms print
    # their own lines and hand back the labels that failed, so a red there is a red here, named.
    fails += [f"backlog: {label}" for label in backlog.run_arms()]

    if fails:
        print(f"FAIL — {len(fails)} arm(s) failed")
        return 1
    print("PASS — gen_build_index: all arms held")
    return 0


# ------------------------------------------------------------------ --doctor (TOOL-aMendedFleet-19)
# A new build folder owes several things graded by different checkers, two of which stop at their
# first failure, so a hand-written folder used to surface its rules one bar cycle at a time. The
# doctor runs both graders that own those rules, keeps going past every failure, and prints the ones
# attributed to ONE folder. It reads and prints; it fixes nothing.
#
# WHAT IT DOES NOT CHECK. The spec-token checker sits outside this kit and is never consulted, and a
# hygiene key naming neither the folder's path nor an id of its slug is counted elsewhere rather than
# attributed — the summary's elsewhere count is what keeps such a key visible.
DOCTOR_USAGE = "usage: gen_build_index.py --doctor <slug>"


def read_doctor_args(argv: list) -> str:
    """`--doctor`'s own parse: exactly one slug, never a path (F4). Every refusal names the usage."""
    if len(argv) != 1 or argv[0].startswith("--"):
        raise Problem(f"--doctor takes exactly one build slug. {DOCTOR_USAGE}")
    slug = argv[0]
    if "/" in slug or "\\" in slug:
        raise Problem(f"--doctor takes a slug, not a path: `{slug}`. {DOCTOR_USAGE}")
    if not backlog.check_build_slug(slug):
        raise Problem(f"`{slug}` is not a build slug. {DOCTOR_USAGE}")
    return slug


def scan_doctor_offenders(keys: list, slug: str, memory_root: str) -> tuple:
    """`(mine, elsewhere)` from `check <n><TAB><key>` lines. S2's attribution, delimited both sides.

    A key is this folder's when it carries the folder's path or an id `<FAMILY>-<slug>-<seq>`. The
    slug is delimited on BOTH sides, so slug `zAFix` never claims `zAFixB`'s README or its ids.
    """
    path_re = re.compile(re.escape(f"{memory_root.rstrip('/')}/builds/{slug}") + r"(?![A-Za-z0-9])")
    id_re = re.compile(r"(?<![A-Za-z0-9])[A-Z]+-" + re.escape(slug) + r"-[0-9]+")
    mine, elsewhere = [], 0
    for line in keys:
        if not line.strip():
            continue
        rule, _tab, key = line.partition("\t")
        if not _tab:
            rule, key = "check ?", line
        # A Windows child can join a path with `\`, as check 9's message does at the repo root.
        if path_re.search(key.replace("\\", "/")) or id_re.search(key):
            mine.append((rule.strip(), key.strip()))
        else:
            elsewhere += 1
    return mine, elsewhere


def run_hygiene_offenders(root: str, slug: str, memory_root: str) -> dict:
    """Grader one: the hygiene gate's `--offenders` run as a child, its keys attributed (S2, S5)."""
    out = {"grader": "hygiene", "answered": False, "why": "", "mine": [], "elsewhere": 0}
    script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check-memory-hygiene.sh")
    try:
        # Deferred: only this mode needs a bash, and corpus_ids already owns the Windows rule that a
        # bash on PATH may be a launcher for a different filesystem.
        import corpus_ids  # noqa: PLC0415
        sh = corpus_ids.resolve_bash()
    except Exception as exc:  # noqa: BLE001 — no usable bash is an unanswered grader, never clean
        out["why"] = f"no usable bash: {exc}"
        return out
    try:
        p = subprocess.run([sh, script.replace(os.sep, "/"), "--offenders"], cwd=root,
                           capture_output=True, text=True, encoding="utf-8", env=_build_git_env())
    except OSError as exc:
        out["why"] = f"cannot run {sh}: {exc}"
        return out
    out["answered"], out["code"] = True, p.returncode
    out["mine"], out["elsewhere"] = scan_doctor_offenders(p.stdout.split("\n"), slug, memory_root)
    return out


def check_folder_slots(root: str, conf: dict, slug: str) -> dict:
    """Grader two: the slot contract for this folder's README only (S3), past its first failure."""
    out = {"grader": "slot-contract", "answered": True, "why": "", "mine": [], "elsewhere": 0}
    m = conf["MEMORY_ROOT"]
    rel = f"{m}/builds/{slug}/README.md"
    tracked = extract_build_readmes(run("git", "ls-files", "--", f"{m}/builds/", cwd=root).split("\n"), m)
    bound = set()
    try:
        bound, exempt = read_contract_rows(root, conf)
        if rel not in bound and rel not in exempt:
            out["mine"].append(("registry", f"{m}/{CONTRACT_REGISTRY} names neither a bound nor an "
                                            f"exempt row for `{rel}`"))
        check_contract_registry(root, conf, tracked)
    except Problem as exc:
        # The registry check raises on its FIRST failure: one naming this README is ours, any other
        # is counted elsewhere, and the slot walk below runs either way.
        if rel not in str(exc):
            out["elsewhere"] += 1
        elif not out["mine"]:
            out["mine"].append(("registry", str(exc)))
    if rel not in tracked:
        out["mine"].append(("slot", f"{rel} is not a tracked build README, so no slot rule can grade it"))
        return out
    for line, why in slot_violations(read_text(os.path.join(root, rel)), rel, canon=rel in bound):
        out["mine"].append(("slot", f"{rel}:{line} — {why}"))
    if rel in bound:
        try:
            hard, _adv = scan_slot_budget(root, conf, rel)
        except Problem as exc:
            out["answered"], out["why"] = False, str(exc)
            return out
        out["mine"] += [("budget", h.strip()) for h in hard]
    return out


def derive_doctor_verdict(slug: str, outcomes: list) -> tuple:
    """`(exit, lines)` from both graders' outcomes. A grader that cannot answer is never clean (S5).

    The hygiene child exiting anything but 0 or 1, or exiting 1 naming no key, did not answer — even
    when a caller marked it answered. Every other grader's findings still print beside it.
    """
    lines, unanswered, failing, elsewhere = [], [], 0, 0
    for o in outcomes:
        code = o.get("code")
        if (not o["answered"] or code not in (None, 0, 1)
                or (code == 1 and not o["mine"] and not o["elsewhere"])):
            why = o["why"] or (f"its child exited {code} naming no offender" if code in (0, 1)
                               else f"its child exited {code}")
            unanswered.append(o["grader"])
            lines.append(f"doctor {slug}: {o['grader']} did not answer — {why}")
        for rule, detail in o["mine"]:
            lines.append(f"doctor {slug}: {o['grader']} {rule} — {detail}")
            failing += 1
        elsewhere += o["elsewhere"]
    graders = " and ".join(o["grader"] for o in outcomes)
    lines.append(f"doctor {slug}: {failing} failing rule(s) from graders {graders}; {elsewhere} "
                 f"offender(s) the graders named outside this folder; the spec-token checker outside "
                 f"this kit was not consulted"
                 + (f"; NOT ANSWERED: {', '.join(unanswered)}" if unanswered else ""))
    return (2 if unanswered else 1 if failing else 0), lines


def cmd_doctor(root: str, conf: dict, slug: str) -> int:
    """Every failing build-folder rule for one slug, in one pass (TOOL-aMendedFleet-19)."""
    m = conf["MEMORY_ROOT"]
    folder = f"{m}/builds/{slug}"
    if not os.path.isdir(os.path.join(root, folder)):
        raise Problem(f"--doctor {slug}: no folder {folder}/ on disk. {DOCTOR_USAGE}")
    # S6 — both graders read TRACKED files, so an untracked file is invisible to them. Say so first.
    tracked = [p for p in run("git", "ls-files", "--", f"{folder}/", cwd=root).split("\n") if p]
    untracked = [p for p in run("git", "ls-files", "--others", "--exclude-standard", "--", f"{folder}/",
                                cwd=root).split("\n") if p]
    remedy = f"`git add {folder}` first, because both graders read tracked files only"
    if not tracked:
        print(f"doctor {slug}: {len(untracked)} untracked file(s) and none tracked under {folder}/; "
              f"run {remedy}. Nothing graded.")
        return 2
    if untracked:
        print(f"doctor {slug}: {len(untracked)} untracked file(s) under {folder}/ are invisible to "
              f"both graders; run {remedy}.")
    code, lines = derive_doctor_verdict(slug, [run_hygiene_offenders(root, slug, m),
                                               check_folder_slots(root, conf, slug)])
    for line in lines:
        print(line)
    return code


# ---------------------------------------------------------------- --new-spec (TOOL-aMendedFleet-20)
# Every dated cutoff in the conf adds a shape a new spec must carry, and a copied template skeleton
# learns the missing ones from a red leg, one bar cycle each. This writes a spec that already carries
# every one of those shapes, with each part only an author can write left as a FILL_MARKER slot that
# check 12 refuses until it is filled. It writes one file; it stages nothing and renders nothing,
# because a render rewrites shared generated files that concurrent spec writers contend on (F3).
#
# WHAT IT DOES NOT CHECK. The §7 leg line is a slot, never derived from the paths an author will
# touch: that guard join lives outside this kit and the paths do not exist yet. Nothing here asks
# whether a filled slot says anything true; check 12 grades the shapes and the marker, no more.
NEW_SPEC_USAGE = "usage: gen_build_index.py --new-spec <ID> --tier <1|2> [--order <n>] [--base <sha>] [--fields]"
#: The slot opener. Check 12's placeholder pattern carries it as its third alternative, both tiers.
FILL_MARKER = "<fill:"
#: Each canonical section title and the Tier-2 number whose skeleton body it receives. Bodies are
#: keyed by TITLE because a Tier-1 micro-spec numbers its sections freely (TOOL-aRoutedQuill-1).
SPEC_TITLE_NUMBERS = {
    "Goal": 1, "Scope (IN)": 2, "Non-goals (OUT)": 3, "Design": 4,
    "Production-readiness checklist": 5, "Acceptance criteria": 6, "Gates": 7,
    "Open questions": 8, "Revision log": 9, "Reuse audit": 10,
}


def read_new_spec_args(argv: list) -> dict:
    """`--new-spec`'s own parse: one positional id, `--tier`, optional `--order` and `--base`, and the bare `--fields`."""
    out = {"id": "", "tier": "", "order": "", "base": "HEAD", "fields": False}
    rest = list(argv)
    if rest and not rest[0].startswith("--"):
        out["id"] = rest.pop(0)
    while rest:
        token = rest.pop(0)
        if token == "--fields":
            out["fields"] = True
            continue
        if token not in ("--tier", "--order", "--base") or not rest:
            raise Problem(f"--new-spec: unknown option or missing value at {token}. {NEW_SPEC_USAGE}")
        out[token[2:]] = rest.pop(0)
    if not out["id"]:
        raise Problem(f"--new-spec takes a unit id. {NEW_SPEC_USAGE}")
    if out["tier"] not in ("1", "2"):
        raise Problem(f"--new-spec takes --tier 1 or --tier 2, got `{out['tier']}`. {NEW_SPEC_USAGE}")
    if out["order"] and not re.fullmatch(r"[1-9][0-9]*", out["order"]):
        raise Problem(f"--new-spec: --order takes a positive integer, got `{out['order']}`. "
                      f"{NEW_SPEC_USAGE}")
    return out


def render_spec_skeleton(template: str, template_rel: str, spec_id: str, tier: str, base: str,
                         today: str, streams: str, order: str, rows: list, *, slug: str,
                         tags_cutoff: str = "", fields: bool = False) -> str:
    """The new spec's bytes: a filled header, the template's `##` headings, a slot per authored part.

    The header's node is `slug[0]`, the slug the caller's id match took, and no part of `spec_id` is
    read for it, so a hyphen inside a slug cannot move it (TOOL-dTotalRecall-45 S2).

    The headings are READ from the tier's skeleton fence of the installed template (F2), so the
    section canon keeps one spelling. Tier-2 is the LAST fence opening on the placeholder H1 and
    ends at the file's last fence line, because it nests a fence; Tier-1 is the fence whose status
    line reads `Tier-1` and ends at its own closing line (TOOL-aRoutedQuill-1). A section's body is
    chosen by its TITLE, so a Tier-1 spec numbering Acceptance criteria 5 gets the criterion slot.
    A template with no fence for the tier is a refusal, never a guess.
    """
    lines = template.split("\n")
    opens = [i for i in range(len(lines) - 1) if lines[i].startswith("```")
             and lines[i + 1].startswith("# <FAMILY-slug-seq>")]
    if tier == "1":
        start = end = None
        for i in opens:
            close = next((j for j in range(i + 1, len(lines)) if lines[j].startswith("```")), None)
            if close is not None and any(line.startswith("**Status:**") and "Tier-1 " in line
                                         for line in lines[i + 1:close]):
                start, end = i, close
                break
        if start is None:
            raise Problem(f"--new-spec: {template_rel} carries no Tier-1 skeleton fence (one opening "
                          f"on `# <FAMILY-slug-seq>` whose status line reads `Tier-1`); nothing "
                          f"was written")
    else:
        start = opens[-1] if opens else None
        end = max((i for i, line in enumerate(lines) if line.startswith("```")), default=-1)
    headings = [line.rstrip() for line in lines[start + 1:end]
                if line.startswith("## ")] if start is not None else []
    if not headings:
        raise Problem(f"--new-spec: {template_rel} carries no skeleton fence opening on "
                      f"`# <FAMILY-slug-seq>` with `##` headings under it; nothing was written")
    fill = FILL_MARKER + " {}>"
    # TOOL-dIndexedDesign-7 S8: `fields`, or a `tags_cutoff` this date has reached, adds the three sub-heads the
    # spec-token checker's fields join reads, each in that join's grammar with its slots, so a filled one passes.
    held = fields or bool(tags_cutoff and today >= tags_cutoff)
    invariants = ["### Invariants", "", f"- **V1** — {fill.format('what must hold, or none in place of the list')}. "
                  "Held by AC1.", ""] if held else []
    structured = ["### Definitions", "", f"- **{fill.format('term')}** — "
                  f"{fill.format('its definition, or none in place of the list')}", "",
                  "### Interfaces", "", "| Interface | Direction | Spelling | Counterpart |", "|---|---|---|---|",
                  f"| {fill.format('what crosses, or none in place of the table')} | {fill.format('takes or produces')} "
                  f"| `{fill.format('its spelling')}` | {fill.format('a unit id or external')} |", ""] if held else []
    bodies = {
        1: [fill.format("the change and why it is worth building, in one or two sentences")],
        2: [f"- **S1** — {fill.format('what this unit builds, verifiable at done')}. Observed by AC1."],
        3: [f"- {fill.format('what an eager builder might include but must not')}", "",
            *invariants, "### Edges", "", "none"],
        4: [fill.format("the mechanism: data shapes, contracts, flows"), "", *structured,
            "### Files touched (estimate)", "",
            f"- {fill.format('each path this unit writes, backticked')}"],
        5: [f"- {r} — {fill.format('what is needed, or N/A and why')}" for r in rows]
           or [f"- {fill.format('one line per cross-cutting concern')}"],
        6: [f"- **AC1** — When `{fill.format('the command or file that observes it')}` runs, "
            f"{fill.format('the observable result')}.",
            f"  Red when: {fill.format('the break that turns it red')}."],
        7: [f"`{fill.format('leg')}`"],
        8: ["none"],
        9: [f"- rev-1 · {today} · initial draft."],
        10: [fill.format("the seam this unit extends by path and the probe that named it, or no "
                         "existing seam fits with the evidence"), "",
             f"Recall terms used: {fill.format('the query and its 8-14 terms, verbatim')}"],
    }
    header = (f"**Status:** OPEN · rev-1 · {today} · node {slug[0]} · Tier-{tier} "
              f"· base {base} · streams {streams}" + (f" · order {order}" if order else ""))
    out = [f"# {spec_id} — {fill.format('title')}", "", header]
    for h in headings:
        title = re.sub(r"^## \d+\.\s*", "", h)
        # From SPEC_TAGS_CUTOFF each heading is `## [<tag>] <Title>`, and a title the table lacks refuses; blank
        # or later leaves the template's own headings (TOOL-dIndexedDesign-9 S9).
        if tags_cutoff and today >= tags_cutoff:
            tag = design_lib.SPEC_SECTION_TAGS.get(title)
            if tag is None:
                raise Problem(f"--new-spec: {template_rel}'s heading `{h}` names no section "
                              f"SPEC_SECTION_TAGS tags, and SPEC_TAGS_CUTOFF is {tags_cutoff}; nothing "
                              f"was written")
            h = f"## [{tag}] {title}"
        out += ["", h, ""] + bodies.get(SPEC_TITLE_NUMBERS.get(title, 0),
                                        [fill.format("this section")])
    return "\n".join(out) + "\n"


def cmd_new_spec(root: str, conf: dict, args: dict) -> int:
    """Write one spec skeleton under its build's `spec/` folder; refuse before writing on any conflict."""
    m = conf["MEMORY_ROOT"]
    spec_id = args["id"]
    slug_class = read_slug_grammar(root).slug_class   # the slug grammar's (TOOL-dTotalRecall-5 S7)
    parts = re.fullmatch(r"([A-Z]+)-((?:" + slug_class + r"))-([1-9][0-9]*)", spec_id)
    if not parts or not backlog.SLUG_RE.match(parts.group(2)):
        raise Problem(f"--new-spec: `{spec_id}` is not a unit id, FAMILY-<slug>-<seq> with a node-led "
                      f"CamelCase slug. {NEW_SPEC_USAGE}")
    family, slug = parts.group(1), parts.group(2)
    disciplines = read_discipline_map(conf)
    if family not in disciplines:
        raise Problem(f"--new-spec: family {family} is not declared in FAMILIES "
                      f"(`{conf.get('FAMILIES', '')}`)")
    folder = f"{m}/builds/{slug}"
    if not run("git", "ls-files", "--", f"{folder}/README.md", cwd=root).strip():
        raise Problem(f"--new-spec: {folder}/README.md is not tracked, so {slug} is not a build")
    for rel in run("git", "ls-files", "--", f"{folder}/spec/", cwd=root).split("\n"):
        text, _why = read_text_or_none(os.path.join(root, rel)) if rel else (None, "")
        hit = parse_spec_h1(rel, text, m, list(disciplines)) if text else None
        if hit and hit[1] == spec_id:
            raise Problem(f"--new-spec: {rel} already carries {spec_id} in its H1")
    today = datetime.date.today().isoformat()
    rel = f"{folder}/spec/{today}-spec-{spec_id}.md"
    if os.path.exists(os.path.join(root, rel)):
        raise Problem(f"--new-spec: {rel} already exists")
    try:
        base = run("git", "rev-parse", "--verify", "--quiet", f"{args['base']}^{{commit}}",
                   cwd=root).strip()[:8]
    except subprocess.CalledProcessError:
        base = ""
    if not base:
        raise Problem(f"--new-spec: --base `{args['base']}` does not resolve to a commit")
    template_rel = f"{m}/TEMPLATE-SPEC.md"
    template, why = read_text_or_none(os.path.join(root, template_rel))
    if template is None:
        raise Problem(f"--new-spec: {template_rel} {why}")
    rows = [r for r in conf.get("READINESS_ROWS", "").split("|") if r]
    tags_cutoff = conf.get("SPEC_TAGS_CUTOFF", "")
    if tags_cutoff and not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", tags_cutoff):
        raise Problem(f"--new-spec: SPEC_TAGS_CUTOFF is `{tags_cutoff}`, no ISO date; nothing was written")
    text = render_spec_skeleton(template, template_rel, spec_id, args["tier"], base, today,
                                disciplines[family], args["order"], rows, slug=slug, tags_cutoff=tags_cutoff,
                                fields=args["fields"])
    # TOOL-dTotalRecall-9 S2: a required section the kind's `sections` cell declares and the skeleton
    # lacks refuses by tag, before any byte is written
    import record_kinds  # noqa: E402  this kit's registry reader, imported at the one call that needs it
    try:
        kinds = record_kinds.read_record_kinds(root) or []
        missing = record_kinds.check_sections(next((r for r in kinds if r.get("name") == "spec"), {}), text)
    except record_kinds.RecordKindsError as exc:
        raise Problem(f"--new-spec: {exc}; nothing was written") from None
    if missing:
        raise Problem(f"--new-spec: {template_rel}'s Tier-{args['tier']} skeleton lacks the required "
                      f"section(s) {', '.join(missing)}; nothing was written")
    write_text(os.path.join(root, rel), text)
    print(f"build-index: wrote {rel} carrying {text.count(FILL_MARKER)} fill slot(s); check 12 "
          f"refuses it until every `{FILL_MARKER} …>` is filled. Then: git add {rel} && "
          f"python {kit_rel()}/gen_build_index.py --write")
    return 0


# THE OWNER'S OPT-IN (TOOL-aWarnedSuite-2), INLINED byte-identically from the canonical copy named
# on its marker line and gated by the resolve-python self-test. Under an agent this suite starts
# only on the owner's typed grant, and an admitted run clears CLAUDECODE so what it nests runs too.
# >>> suite_grant_py — canonical copy: suite_grant.py in gov's lib dir (byte-identical; gated)
def check_suite_grant(name, covers):
    """Return when this launch may run the suite <name>; else print the refusal and exit 77."""
    import os
    import re
    import sys
    import time
    if not os.environ.get("CLAUDECODE"):
        return
    life = 43200
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", sid):
        sid = ""
    now = int(time.time())
    common = ""
    if sid:
        # walk up from the suite's own directory to the nearest .git; a FILE means a linked
        # worktree: its gitdir line, then the commondir file beside it, relative to the file's dir
        d = os.path.abspath(os.path.dirname(sys.argv[0]) or ".")
        while True:
            dot = os.path.join(d, ".git")
            if os.path.isdir(dot):
                common = dot
                break
            if os.path.isfile(dot):
                try:
                    with open(dot, encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                if not line.startswith("gitdir: ") or len(line) == len("gitdir: "):
                    break
                g = line[len("gitdir: "):]
                if not re.match(r"/|[A-Za-z]:", g):
                    g = os.path.join(d, g)
                try:
                    with open(os.path.join(g, "commondir"), encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                common = g if not line else line if re.match(r"/|[A-Za-z]:", line) else os.path.join(g, line)
                break
            up = os.path.dirname(d)
            if up == d:
                break
            d = up
    if common:
        try:
            with open(os.path.join(common, "suite-grants", sid + ".tsv"), encoding="utf-8",
                      errors="replace", newline="") as fh:
                for raw in fh:
                    at, s, names = (re.split(r"\t+", raw.rstrip("\n").strip("\t"), maxsplit=2) + ["", ""])[:3]
                    names = names.rstrip("\r")
                    if not at.isdigit() or not at.isascii():
                        continue
                    if s == sid and 0 <= now - int(at) <= life:
                        if (" %s " % name) in (" %s " % names) or " all " in (" %s " % names):
                            return
        except OSError:
            pass
    sys.stdout.flush()
    sys.stdout.buffer.write(("skipped — %s · owner opt-in absent\n  %s covers %s. To let an agent run it "
                             "in this session, the owner types this line in chat: slow suites: %s\n"
                             % (name, name, covers, name)).encode("utf-8"))
    sys.stdout.buffer.flush()
    sys.exit(77)
# <<< suite_grant_py


# >>> gov:shim memory-tree/new-build-to-record
# {prefix}/memory-tree/gen_build_index.py --new-build moved to {prefix}/memory-tree/gov_record.py new build-readme: this forwarder is held until install.deprecation-window closes it.
# Rendered by shims.py from shims.toml; edit the row, never this block.
def run_shim_new_build_to_record(argv):
    import json as _shim_json
    import os as _shim_os
    import subprocess as _shim_sp
    import sys as _shim_sys
    import time as _shim_time
    import runpy as _shim_runpy

    _SHIM_HERE = _shim_os.path.dirname(_shim_os.path.abspath(__file__))
    _shim_rel = _shim_os.path.basename(_SHIM_HERE)
    _shim_anc = _SHIM_HERE
    while True:
        if _shim_os.path.exists(_shim_os.path.join(_shim_anc, ".git")):
            _shim_rel = _shim_os.path.relpath(_SHIM_HERE, _shim_anc).replace(_shim_os.sep, "/")  # gov:one-root — a walk up its own ancestors
            break
        _shim_up = _shim_os.path.dirname(_shim_anc)
        if _shim_up == _shim_anc:
            break
        _shim_anc = _shim_up
    _shim_src = _shim_rel + "/" + "gen_build_index.py --new-build"
    _shim_dst = _shim_os.path.normpath(_shim_rel + "/" + "gov_record.py").replace(_shim_os.sep, "/") + " new build-readme"
    # a read that fails reads warn, and the line says so; neither branch blocks the forward
    mode, why = "warn", " (the policy could not be read, so this reads warn)"
    try:
        p = _shim_sp.run([_shim_sys.executable, _shim_os.path.join(_SHIM_HERE, "../policy", "policy.py"), "get", "install.on-shim-call"],
                         stdin=_shim_sp.DEVNULL, capture_output=True, text=True)
        if p.returncode == 0 and p.stdout.strip() in ("warn", "journal"):  # census: kept alias-compare homonym: the shim install.on-shim-call mode
            mode, why = p.stdout.strip(), ""
    except OSError:
        pass
    if mode != "journal":  # census: kept alias-compare homonym: the shim install.on-shim-call mode
        print("gov: " + _shim_src + " has moved to " + _shim_dst + "; this forwarder is held only until its deprecation window closes" + why, file=_shim_sys.stderr)
    try:
        g = _shim_sp.run(["git", "rev-parse", "--is-inside-work-tree", "--git-path", "govkit/shim-calls.jsonl"],
                         stdin=_shim_sp.DEVNULL, capture_output=True, text=True)
        lines = g.stdout.splitlines() if g.returncode == 0 else []
    except OSError:
        lines = []
    if lines[:1] == ["true"] and len(lines) > 1:
        line = {"utc": _shim_time.strftime("%Y-%m-%dT%H:%M:%SZ", _shim_time.gmtime()), "shim": "memory-tree/new-build-to-record",
                "from": _shim_src, "to": _shim_dst, "mode": mode}
        try:
            _shim_os.makedirs(_shim_os.path.dirname(lines[1]) or ".", exist_ok=True)
            with open(lines[1], "a", encoding="utf-8", newline="\n") as f:
                f.write(_shim_json.dumps(line) + "\n")
        except OSError:
            pass
    else:
        print("gov: shim memory-tree/new-build-to-record journaled nothing: the call runs outside a git work tree", file=_shim_sys.stderr)
    _SHIM_TARGET = _shim_os.path.join(_SHIM_HERE, "gov_record.py")
    _shim_sys.argv = [_SHIM_TARGET, "new", "build-readme", *argv]
    _shim_runpy.run_path(_SHIM_TARGET, run_name="__main__")
    return 0
# <<< gov:shim memory-tree/new-build-to-record


# >>> gov:shim memory-tree/new-spec-to-record
# {prefix}/memory-tree/gen_build_index.py --new-spec moved to {prefix}/memory-tree/gov_record.py new spec: this forwarder is held until install.deprecation-window closes it.
# Rendered by shims.py from shims.toml; edit the row, never this block.
def run_shim_new_spec_to_record(argv):
    import json as _shim_json
    import os as _shim_os
    import subprocess as _shim_sp
    import sys as _shim_sys
    import time as _shim_time
    import runpy as _shim_runpy

    _SHIM_HERE = _shim_os.path.dirname(_shim_os.path.abspath(__file__))
    _shim_rel = _shim_os.path.basename(_SHIM_HERE)
    _shim_anc = _SHIM_HERE
    while True:
        if _shim_os.path.exists(_shim_os.path.join(_shim_anc, ".git")):
            _shim_rel = _shim_os.path.relpath(_SHIM_HERE, _shim_anc).replace(_shim_os.sep, "/")  # gov:one-root — a walk up its own ancestors
            break
        _shim_up = _shim_os.path.dirname(_shim_anc)
        if _shim_up == _shim_anc:
            break
        _shim_anc = _shim_up
    _shim_src = _shim_rel + "/" + "gen_build_index.py --new-spec"
    _shim_dst = _shim_os.path.normpath(_shim_rel + "/" + "gov_record.py").replace(_shim_os.sep, "/") + " new spec"
    # a read that fails reads warn, and the line says so; neither branch blocks the forward
    mode, why = "warn", " (the policy could not be read, so this reads warn)"
    try:
        p = _shim_sp.run([_shim_sys.executable, _shim_os.path.join(_SHIM_HERE, "../policy", "policy.py"), "get", "install.on-shim-call"],
                         stdin=_shim_sp.DEVNULL, capture_output=True, text=True)
        if p.returncode == 0 and p.stdout.strip() in ("warn", "journal"):  # census: kept alias-compare homonym: the shim install.on-shim-call mode
            mode, why = p.stdout.strip(), ""
    except OSError:
        pass
    if mode != "journal":  # census: kept alias-compare homonym: the shim install.on-shim-call mode
        print("gov: " + _shim_src + " has moved to " + _shim_dst + "; this forwarder is held only until its deprecation window closes" + why, file=_shim_sys.stderr)
    try:
        g = _shim_sp.run(["git", "rev-parse", "--is-inside-work-tree", "--git-path", "govkit/shim-calls.jsonl"],
                         stdin=_shim_sp.DEVNULL, capture_output=True, text=True)
        lines = g.stdout.splitlines() if g.returncode == 0 else []
    except OSError:
        lines = []
    if lines[:1] == ["true"] and len(lines) > 1:
        line = {"utc": _shim_time.strftime("%Y-%m-%dT%H:%M:%SZ", _shim_time.gmtime()), "shim": "memory-tree/new-spec-to-record",
                "from": _shim_src, "to": _shim_dst, "mode": mode}
        try:
            _shim_os.makedirs(_shim_os.path.dirname(lines[1]) or ".", exist_ok=True)
            with open(lines[1], "a", encoding="utf-8", newline="\n") as f:
                f.write(_shim_json.dumps(line) + "\n")
        except OSError:
            pass
    else:
        print("gov: shim memory-tree/new-spec-to-record journaled nothing: the call runs outside a git work tree", file=_shim_sys.stderr)
    _SHIM_TARGET = _shim_os.path.join(_SHIM_HERE, "gov_record.py")
    _shim_sys.argv = [_SHIM_TARGET, "new", "spec", *argv]
    _shim_runpy.run_path(_SHIM_TARGET, run_name="__main__")
    return 0
# <<< gov:shim memory-tree/new-spec-to-record


def main(argv: list) -> int:
    global _COVERAGE_MEMO
    mode = argv[1] if len(argv) > 1 else "--check"
    if mode == "--selftest":
        check_suite_grant(os.path.basename(sys.argv[0]), "the build-index selftest leg")
        os.environ.pop("CLAUDECODE", None)
        init_owned_tempdir()
        # TOOL-aSparedSpawn-9 S1: the fixtures' identity and line endings, once for every git the
        # selftest runs, in place of two to four `git config` processes per fixture repository.
        os.environ.update(GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t.test", GIT_COMMITTER_NAME="t",
                          GIT_COMMITTER_EMAIL="t@t.test", GIT_CONFIG_COUNT="1",
                          GIT_CONFIG_KEY_0="core.autocrlf", GIT_CONFIG_VALUE_0="false")
        return cmd_selftest()
    if mode not in ("--check", "--write", "--write-staged", "--check-format", "--print-bindings", "--survey",
                    "--check-asbuilt",
                    "--report", "--bump", "--asks", "--new-build", "--placed-build", "--bind-readme", "--new-spec", "--doctor",
                    "--check-coverage", "--design-exit", "--audit-pins", "--print-front-matter", "--print-typed-derived",
                    "--print-relations",
                    "--print-front-matter-findings", "--latest-records", "--units", "--reuse-scouts", "--inventory"):
        print("usage: gen_build_index.py "
              "[--check [--staged|--with-verdicts]|--write [--blobs]|--write-staged|--check-coverage [--staged]|"
              "--check-asbuilt [--staged]|--design-exit <slug> [--unit <id>]|--audit-pins <slug>|"
              "--check-format|--survey|--report|--bump|"
              "--print-bindings|--print-front-matter <slug>|--print-typed-derived|--print-relations|"
              "--print-front-matter-findings|"
              "--asks|--new-build|--placed-build|--bind-readme <slug>|--new-spec|--doctor|--latest-records <slug>|--units|"
              "--reuse-scouts <slug> [--bug-classes <id>]|--reuse-scouts [<slug>] --check [--staged]|"
              "--inventory <slug>|--selftest]")
        return 2
    # TOOL-dTrueNorth-27 S4: `--with-verdicts` is `--check`'s alone, and never beside `--staged`, whose
    # skip would print no verdict while a full run's checks 29 and 30 read them from these lines.
    with_verdicts = "--with-verdicts" in argv[2:]
    if with_verdicts and (mode != "--check" or "--staged" in argv[2:]):
        print("usage: gen_build_index.py --check --with-verdicts — the flag takes --check alone and never "
              f"--staged; given {' '.join(argv[1:])}")
        return 2
    try:
        root = run("git", "rev-parse", "--show-toplevel").strip()
    except Exception:  # noqa: BLE001
        print("build-index: not a git repo")
        return 2
    conf = load_conf(root)
    # `--print-bindings` turns a `Problem` into 2, the exit check 21 reds as a parse that did not
    # complete: a git read the audit-pin grading needs and could not make (TOOL-dTrueNorth-19 S2) is
    # a named refusal, never a traceback and never an empty exempt set.
    if mode == "--print-bindings":
        try:
            return cmd_print_bindings(root, conf)
        except Problem as exc:
            print(f"build-index: {exc}")
            return 2
        finally:
            print_leg_lines()
    # TOOL-dTotalRecall-4 S3, S4 — two read-only printers whose stdout is a value a program parses, so
    # a refusal goes to stderr and exits 2.
    # TOOL-dTotalRecall-6 S8 — `--print-relations` is a third, the edge list TOOL-dTotalRecall-22 reads.
    # TOOL-dTotalRecall-20 S4 — `--print-front-matter-findings` a fourth, the grade the upgrade step reads.
    if mode in ("--print-front-matter", "--print-typed-derived", "--print-relations", "--print-front-matter-findings"):
        try:
            if mode == "--print-typed-derived":
                return cmd_print_typed_derived(root, conf)
            if mode == "--print-front-matter-findings":
                return cmd_print_front_matter_findings(root, conf)
            if mode == "--print-relations":
                return cmd_print_relations(root, conf)
            if len(argv) != 3 or argv[2].startswith("--"):
                raise Problem("usage: gen_build_index.py --print-front-matter <slug>")
            derived = read_derived_front_matter(root, conf, argv[2])
        except Problem as exc:
            print(f"build-index: {exc}", file=sys.stderr)
            return 2
        for key, value in derived.items():
            print(f"{key}: {value}")
        return 0
    # `--latest-records` (KICK-dKeptSession-13 S3): its stdout is the card's `records —` line's source,
    # so a refusal goes to stderr, as `--asks` puts its own.
    if mode == "--latest-records":
        if len(argv) != 3:
            print("usage: gen_build_index.py --latest-records <slug>", file=sys.stderr)
            return 2
        try:
            return cmd_latest_records(root, conf, argv[2])
        except Problem as exc:
            print(f"build-index: {exc}", file=sys.stderr)
            return 2
    # `--units` (TOOL-dWellOiledMachine-54 §8 F5): its stdout is a value the runtime kit's discovery parses, so a
    # refusal goes to stderr, exit 2.
    if mode == "--units":
        if len(argv) != 2:
            print("usage: gen_build_index.py --units", file=sys.stderr)
            return 2
        try:
            return cmd_units(root, conf)
        except Problem as exc:
            print(f"build-index: {exc}", file=sys.stderr)
            return 2
    # `--reuse-scouts` (TOOL-dLinkedLibrary-2 S6): the house index's slot parses its stdout, so a refusal
    # goes to stderr, exit 2. With `--check` it grades the `seams` records in place of listing them, and with
    # `--bug-classes <id>` it prints the unit's scouted classes (TOOL-dIndexedDesign-14 S11), the work order's reader.
    if mode == "--reuse-scouts":
        slugs = [a for a in argv[2:] if re.fullmatch(r"[A-Za-z0-9]+", a)]
        flags = [a for a in argv[2:] if a not in slugs]
        named = slugs and flags[:1] == ["--bug-classes"] and re.fullmatch(r"[A-Z]+-[A-Za-z0-9]+-[0-9]+", "".join(flags[1:]))
        if slugs[1:] or not (named or slugs + flags and flags in ([], ["--check"], ["--check", "--staged"])):
            print("usage: gen_build_index.py --reuse-scouts <slug> [--bug-classes <id>] | "
                  "--reuse-scouts [<slug>] --check [--staged]", file=sys.stderr)
            return 2
        if named:
            try:
                rel, names = read_scout_classes(root, slugs[0], flags[1])
            except OSError as exc:
                print(f"build-index: --reuse-scouts: {exc}", file=sys.stderr)
                return 2
            for name in names:
                print(f"{name}\t{rel}")
            return 0
        if flags:
            return cmd_check_reuse_scouts(root, conf, slugs[0] if slugs else None, "--staged" in flags)
        try:
            rows = read_reuse_scouts(root, argv[2])
        except OSError as exc:
            print(f"build-index: --reuse-scouts: {exc}", file=sys.stderr)
            return 2
        for rel, ids, sha, _sections in rows:
            print(f"{rel}\t{' '.join(ids)}\t{sha or '-'}")
        return 0
    # `--asks` IS DISPATCHED OUTSIDE THE HANDLER BELOW, which prints its message to stdout. That is
    # right for every other mode and wrong for this one, whose stdout is a value a program parses:
    # a refusal printed there is a decode error rather than a refusal. `cmd_asks` owns all of its
    # own error paths and puts every one of them on stderr.
    if mode == "--asks":
        try:
            args = read_asks_args(argv[2:])
        except Problem as exc:
            print(f"build-index: {exc}", file=sys.stderr)
            return 2
        return cmd_asks(root, conf, args)
    # `--doctor` refuses with 2, not the handler's 1: a refusal there is a usage error, and 1 is the
    # mode's own "a rule fails" verdict.
    if mode == "--doctor":
        try:
            return cmd_doctor(root, conf, read_doctor_args(argv[2:]))
        except Problem as exc:
            print(f"build-index: {exc}")
            return 2
    # `--check-coverage` refuses with 2 for the same reason: 1 is its "a chain spec is refused" verdict,
    # and a coverage it could not read must never read as either answer (TOOL-dTrueNorth-3 S5).
    if mode == "--check-coverage":
        try:
            return cmd_check_coverage(root, conf, staged="--staged" in argv[2:])
        except Problem as exc:
            print(f"build-index: {exc}")
            return 2
    # `--design-exit` likewise (TOOL-dIndexedDesign-16 S5), its stdout UTF-8 because the driver parses it.
    if mode == "--design-exit":
        rest = argv[2:]
        if len(rest) not in (1, 3) or (len(rest) == 3 and rest[1] != "--unit") \
                or not re.fullmatch(r"[A-Za-z0-9]+", rest[0]):
            print("usage: gen_build_index.py --design-exit <slug> [--unit <id>]")
            return 2
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
        try:
            return cmd_design_exit(root, conf, rest[0], rest[2] if len(rest) == 3 else None)
        except Problem as exc:
            print(f"build-index: {exc}")
            return 2
    # `--audit-pins` (TOOL-dIndexedDesign-1 S3): its stdout is a value the driver parses, so a refusal goes to
    # stderr, exit 2.
    if mode == "--audit-pins":
        if len(argv) != 3 or not re.fullmatch(r"[A-Za-z0-9]+", argv[2]):
            print("usage: gen_build_index.py --audit-pins <slug>", file=sys.stderr)
            return 2
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
        try:
            return cmd_audit_pins(root, conf, argv[2])
        except Problem as exc:
            print(f"build-index: {exc}", file=sys.stderr)
            return 2
    # `--inventory` (TOOL-dIndexedDesign-20 S8): 1 is its verdict, so a join it could not make exits 2.
    if mode == "--inventory":
        if len(argv) != 3 or not re.fullmatch(r"[A-Za-z0-9]+", argv[2]):
            print("usage: gen_build_index.py --inventory <slug>")
            return 2
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
        try:
            return cmd_inventory(root, conf, argv[2])
        except Problem as exc:
            print(f"build-index: {exc}")
            return 2
    # `--check-asbuilt` likewise (TOOL-dTrueNorth-16 S17): 1 is its verdict, so an unreadable pin or a
    # partial key set, a view nobody could render, exits 2.
    if mode == "--check-asbuilt":
        try:
            return cmd_check_asbuilt(root, conf, staged="--staged" in argv[2:])
        except Problem as exc:
            print(f"build-index: {exc}")
            return 2
    try:
        # TOOL-dTotalRecall-20 S2: the two scaffold verbs are forwarded to the record door by the shim
        # rows' rendered blocks above `main`, every argument passed through, the door's exit the call's.
        if mode == "--new-build":
            return run_shim_new_build_to_record(argv[2:])
        if mode == "--placed-build":
            return cmd_placed_build(root, conf, read_placed_build_args(argv[2:]))
        if mode == "--bind-readme":
            if len(argv) != 3:
                raise Problem("usage: gen_build_index.py --bind-readme <slug>")
            return cmd_bind_readme(root, conf, argv[2])
        if mode == "--new-spec":
            return run_shim_new_spec_to_record(argv[2:])
        if mode == "--check-format":
            return cmd_check_format(root, conf)
        if mode == "--survey":
            return cmd_survey(root, conf)
        if mode == "--report":
            return cmd_report(root, conf)
        if mode == "--bump":
            return cmd_bump(root, conf)
        # `--check --staged` (TOOL-aTrimmedHook-1): the pre-commit leg's form. A skip ANNOUNCES itself
        # and exits 0; a render owed runs the full check unchanged, so its verdict is `--check`'s.
        if mode == "--check" and "--staged" in argv[2:]:
            render, why = check_staged_render(root, conf)
            if not render:
                print(f"build-index: render SKIPPED under --staged — {why}; the push boundary renders in full")
                return 0
            print(f"build-index: render owed under --staged — {why}")
            # TOOL-aLightenedLoop-1 S2 — a stamp `--write` left on this exact tree answers; any
            # other case renders in full, as before. The owner set `[class]` aside for this read.
            stamp = resolve_render_stamp(root)
            key = (read_text_or_none(stamp)[0] or "").strip() if stamp else ""
            if key and key == derive_render_key(root):
                print("build-index: render answered by the stamp --write left on this exact tree; "
                      "the push boundary renders in full")
                return 0
        if with_verdicts:
            # TOOL-dTrueNorth-31 S2: stderr IS stdout for the whole `--with-verdicts` call, so a line
            # `--check` writes to stderr follows `build-index: verdicts end` in order instead of racing the
            # block-buffered stdout ahead of the markers the hygiene capture splits at.
            held = sys.stderr
            sys.stderr = sys.stdout
            _COVERAGE_MEMO = {}
            try:
                print_check_verdicts(root, conf)
                return cmd_check(root, conf)
            finally:
                sys.stderr = held
                _COVERAGE_MEMO = None
        if mode == "--write-staged":
            return cmd_write(root, conf, staged=True)
        return cmd_check(root, conf) if mode == "--check" else cmd_write(root, conf, blobs="--blobs" in argv[2:])
    except Problem as exc:
        print(f"build-index: {exc}")
        return 1
    finally:
        if mode == "--check":
            print_leg_lines()


def print_leg_lines() -> None:
    """TOOL-dTotalRecall-23 S6: one `leg rows:` line per reader this run read, summed over its calls, on
    stderr, stdout flushed first so a capture merging the two keeps them after every verdict line."""
    sys.stdout.flush()
    for reader, counts in LEG_COUNTS.items():
        print(render_leg_line(reader, counts), file=sys.stderr)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
