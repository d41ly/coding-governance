#!/usr/bin/env python3
"""routed_commits.py — every commit touching a product path names a unit specced before it.

TOOL-aRoutedQuill-3. The write gate (`scratch-guard.js`) sees Edit and Write calls only, so a product
file changed through a shell, a hook-less run or an unwired install reaches a commit with no unit
behind it. This leg grades the COMMITS: every non-merge commit touching a path under `ROUTED_PATHS`
must name a unit id whose spec existed at that commit's first parent.

    python routed_commits.py                          # grade the range, print the summary
    python routed_commits.py --newest-unit <range> [<path>]  # the newest unit id <range>'s commits
                                                      # attribute, those touching <path> alone if named
    python routed_commits.py --red-fix-limits <rev>   # one `Red-fix:` commit against the lane's limits
    python routed_commits.py --red-fix-message <file> # the commit being made, or those a pending merge brings in,
                                                      # by every rule, at the commit-msg hook
    python routed_commits.py --grade-commits <rev>    # the commits on standard input, by every rule, at the
                                                      # pre-push hook, <rev> the pushed tip
    python routed_commits.py --debt-write             # file the landed commits that break a rule, once each
    python routed_commits.py --debt-check             # refuse a line of that file that is no landed violation
    python routed_commits.py --selftest               # the arms, over scratch repositories

WHAT BLOCKS (TOOL-aLapsedWaiver-3). The leg refuses the commits that have not landed. With `$GATE_PUSH_BASE`
naming a commit of this clone that is `$GATE_PUSH_BASE..HEAD` (RANGE), the pushed commits at the pre-push hook,
and it blocks even where those have landed by now, since remote CI and a person ask about one landing. With it
unset, all zeros or naming no commit it is what HEAD holds past the landed tip (UNLANDED), which
`resolve_landed_tip` answers. Where no tip can be told and no base names a commit, all of HEAD blocks, with the
reason; a red fix is then admitted whatever the lane key says, because old history is in it. A history whose HEAD and
tip have several best merge bases, after two branches merged each other, has landed up to each of them.

WHAT HAS LANDED BLOCKS NOTHING. The landed commits past the mark of `<MEMORY_ROOT>/project/routed-debt.txt` are
graded beside the others and printed under LANDED until a later landing files them, and they never move the exit.
The file holds one mark line, `judged-through <sha>`, up to which the history was judged, and one row for each
violation: the sha, the landing that brought it in, the finding, parted by one tab. No row and no mark lets a
commit through. The leg reads the file in the working tree, and prints each line of the landed copy that does not
parse.

THE TWO VERBS OF THE FILE. `--debt-write` starts from the copy at the landed point, the merge base of HEAD and the
landed tip, whose rows it keeps byte for byte, else from the working tree's, whose rows it judges again. Where HEAD
and the tip have several merge bases none is the end, so it says so and leaves the file alone, and a refusal of
`--debt-check` there names the merge that comes before the write. It judges the landed commits past the mark, or past the cutoff where the file is absent, a line does not parse or the mark
is missing, doubled or no landed commit; then it adds a row for each violation that has none and moves the mark to
the landed point. `--debt-check` exits 1 on a line that does not parse, on a mark that is missing, doubled or not
landed, and on a row that the landed copy does not hold and today's rules do not give; a missing row, an older
mark and an absent file pass. Both exit 0 and do nothing, saying why, where the conf arms no rule, where the
landed tip is not the remote's own ref though a remote exists, and where nothing has landed; both exit 2 on the
cut histories that the leg refuses. The kit declares the file as a generated output, so `regen.py` runs both.
WHAT THEY NO LONGER CATCH: a landed commit that only a later rule, path or moved spec would refuse; a verdict that
was wrong when it was filed; a row deleted or a mark moved on by hand, once that landed past the lander; and what
is on the remote's branch and not fetched here.

ATTRIBUTION is the UNION of the ids among the subject's whole tokens and the ids a `Pass:` trailer
names; `Pass: none` adds none and keeps the subject's. It is the `union` view of the kit's one trailer
reader, `commit_trailers.py` (TOOL-dDeclaredLoop-23), and deliberately not its `replace` view, which
`read_attribution_tokens` in the unattended kit names, where a trailer REPLACES the subject: that reader
decides which commit is a unit's pass, this leg only whether a commit is attributed to any unit.
Which spec defines an id is `tree_lib.parse_spec_h1` over every spec at HEAD.

THE RED-FIX LANE (TOOL-aNimbleMend-8). A graded commit that names no unit, or only ids no spec defines
(TOOL-aLapsedWaiver-1), an ask's id among them, is admitted when it carries
at least one `Red-fix: <leg name>` trailer, one leg per trailer line, and every value is a leg name
of the `LEG_MANIFEST` file in that commit's own tree; each summary line counts them as `<n> red-fix`.
A blank `LEG_MANIFEST` reads as `gate-legs.json` beside the run-gates kit found beside this one
(`resolve_leg_manifest`, TOOL-aNimbleMend-15). A value that names no leg, a blank `LEG_MANIFEST`
with no such kit inside the repository, and a commit holding no manifest are violations that say so; one
that names an undefined id then keeps the line it has with no trailer, `no spec defines it at HEAD`. A
commit naming an id a spec defines is graded by that spec and its trailer is not read. The policy
key `bar.inline-red-fixes` gates the commits that block, and never the landed ones beside them: off, a
`Red-fix:` commit that has not landed is `names no unit`, and turning the key off reds nothing that landed.
Where all of HEAD blocks the key is not asked. It is read once, by `read_lane_state`, and only when a blocking
commit is a candidate; a history with no trailer costs no spawn it did not cost before.

THE SAME RULES BEFORE THE LANDING (TOOL-aLapsedWaiver-2). `check_commit_rules` holds every rule, and four callers ask
it: this leg, the `commit-msg` hook at a commit and at a merge, and the `pre-push` hook. `--red-fix-message <file>`
is the hook's verb for both; its name is older than what it grades. With no merge pending it makes the commit this
one would be, the index's tree on HEAD, held by no ref, and grades it against the specs the index holds. Git
strips a message's comment lines after an editor and keeps them under `-m` and `-F`, so the message is read both ways
and only both failing refuses. A conf with no product path, and a commit that changes none and has no `Red-fix:`
trailer, print nothing. No hook is told an amend, so a red fix naming no specced unit is also graded where HEAD's own
change, `read_head_change`, writes a product path (TOOL-dEarlyVerdict-10 S4), and the limits read what the commit
adds to HEAD. With a `MERGE_HEAD` it grades the commits the merge brings in that have not landed. What has landed is
`resolve_landed_tip`: the remote's default branch, or the local one where the clone holds no ref for that, said with
the command that ends it. Exit 0 no finding, 1 a finding, 2 a refusal, a landed tip that cannot be told among them.
`--grade-commits <rev>` reads commits on standard input and grades each, their specs looked up in the tree of
`<rev>`: the pre-push hook hands it what a push of `<rev>` publishes for the first time, on every ref. Under the
local default branch it leaves out the commits that branch holds, so old violations stop no first push to a new
remote. It exits as the message verb does, and 3 where the conf is armed and a listed commit cannot be read, so the
hook refuses the push and no later push hides that commit. Each reads the lane key for a red
fix naming no specced unit. They look for a spec in the folder of the build that the id names.
An amend of a merge reads as a commit on it, so a message that keeps the subject of a merge at HEAD passes with one
line, a `Red-fix:` one aside; a new commit that repeats that subject passes too, and the push grades it.
NOT CHECKED before the landing: a commit made and pushed with `--no-verify`; at the commit, an amend against the
commit it replaces, so one of the message alone, one that adds code to the commit of its spec and one that grows a
red fix past a limit pass there and are refused at the push; and a merge's own content.

THE LANDER'S MINT (TOOL-dEarlyVerdict-8). A graded commit that names no unit and is no lane candidate
is admitted when `check_lander_mint` holds: its subject is `mint: kit versions onto <remote>/<branch>
at <sha8>` whole, its `Pass:` values read the token `none` alone, and its one `Gov-Mint:` value is a
full sha, 40 lowercase hex, opening with that `<sha8>`. Every population reads it, and each summary
line counts it as `<n> lander mint(s)`. The key is read only where the trailer
key table registers it; under the floor keys it is not requested and an id-less mint reds `no unit
id`. It does not check that the lander wrote the commit, that the sha names the tip it minted onto,
or what the commit changes: a hand-written commit spelling all three passes.

THE LANE'S LIMITS (TOOL-aNimbleMend-10). Every non-merge commit of each population carrying a
`Red-fix:` trailer, whether or not it names a unit, is graded against four limits, and a finding on
a commit that blocks moves the exit to 1. L1 size: at most RED_FIX_MAX_LINES lines, added plus deleted, over the paths under
`ROUTED_PATHS`, however many, a binary path over the bound. L2: no path the
policy kit's `guarded-paths.txt` lists in the tree of the commit's first parent, at the path the list
has in the working tree (TOOL-aTemperedLane-2); the working tree's list where that parent holds none,
the commit has no parent, or the list lies outside the repository; where the working tree's list does
not resolve, no path under `.governance/`. L3: no path under any build's `spec/` folder, less a plain
modification, its mode unchanged, confined to the spec's one `gen:spec-records` region: each side
holds exactly one marker pair in order and every byte outside it, both marker lines included, is
unchanged (TOOL-aTemperedLane-1). L4: no path added under `ROUTED_PATHS`, a rename read as a deletion
and an addition. L1 AND L2 LEAVE OUT A FRESH GENERATED FILE (TOOL-aLapsedWaiver-1): a path the first
parent declares as a `[[generated]]` output, whose `kit.toml` the commit leaves alone and whose declared
check passes in a checkout of the commit. The run-gates kit's `regen.py --fresh <rev>` answers, and it is
asked only for a commit over L1 or L2 without it. Any other path counts: a hand edit, a stale render, a row
with no check, and every one where that kit is absent or its verb fails, which one line says. A finding
names each declared file it counted and why, and one line under the findings names both ways out, a
smaller commit or a unit. One `red-fix limits` line per population says how many were
graded. A population holding no fix commit costs no git call. Any other costs one log, plus one read
of the parents' lists where a fix commit has a parent and the list lies inside the repository, plus
one read of spec blobs where a fix commit plainly modifies a spec: three calls at most, whatever the
count of fix commits, plus one `regen.py` process for each commit over L1 or L2, asked one after another,
which makes a checkout and runs the declared checks only where a counted path is a declared output. `--red-fix-limits <rev>` grades the one commit `<rev>` names,
merge or not: exit 0 inside the limits, 1 over one, 2 when the rev names no commit
or the commit carries no trailer. The hooks grade the same limits
beside every other rule.
NOT checked: whether the change is a fix, a new surface made
inside an existing file, a deleted path, any record outside `spec/`, and the number of product files a
fix touches inside the line bound. Nor, for a generated file whose check passes: the size of its change;
a generator changed with the file to match, since the graded commit's own programs render the fresh copy,
the changed program counting where it lies under `ROUTED_PATHS`; a row an earlier commit added; what the
declared check does not compare; and a hand-made file inside a declared folder that its check does not own.
A mistyped unit id beside a valid trailer is admitted as a red fix, and only the message verb says that no
spec defines it; the two verbs of the hooks read an id whose spec lies outside its own build's folder as undefined. L2 does not check a path the
list gained after the commit or in it, whenever the commit lands; nor a path an earlier commit took
off the list, so a path unlisted in one commit, fixed in the next and relisted later passes; nor an
edit of the list alone, since the list does not name itself; nor a list that has moved, a parent
holding none at its present path being graded by the working tree's, which the graded run controls;
nor the list's file mode, a symbolic link there read as its target text. A guarded list
absent from the working tree, deleted by the fix commit or by any later one, leaves only the
`.governance/` prefix, whatever the first parent's list holds (TOOL-aTemperedLane-3).
L3 no longer checks what a fix commit writes between two unchanged marker lines: whether it is the generator's row is `gen_build_index.py --check`'s answer, at the graded tip
and never per commit, so a hand-written line there that a later commit removes is seen by nothing.
Nor where the pair sits: the region's extent is the parent's, so a pair an earlier commit widened
widens what a fix commit may write.

Exit 0 clean · 1 a violation that has not landed · 2 REFUSED, the leg cannot give an answer worth
reading (an unarmed conf, a shallow clone, an empty id map, a truncated log stream).

WHAT THIS DOES NOT CHECK, stated because a structural check reads as a semantic one to everybody who
did not write it. ANY named id with a spec at the first parent passes (F1): whether that unit's
scope covers the change is not read, nor the spec's quality, tier or status. A merge's own content
is not graded, so a conflict resolution that adds product code passes; its non-merge parents are
graded. Commits committed before `ROUTED_COMMIT_CUTOFF` are counted and not graded, and the cutoff
is a date the committer sets. The graded run controls the conf, so it can narrow `ROUTED_PATHS`
or move the cutoff: the summary prints both as a trace, not a guard. A spec
moved since the commit is looked for at its HEAD path and reads as absent, and so is a leg manifest
moved since a `Red-fix:` commit: it is looked for at the path HEAD's conf names. The lane checks
neither that the commit fixes the red nor that the named leg was ever red: the gate ledger is per
clone and untracked, so this leg reads none, and a trailer naming a real leg passes. Pass-order history
(the unattended kit) answers "spec at the first parent" from a header window and lets a trailer
replace the subject; this file reads the H1 and the union, and NOTHING machine-joins the two files.

Every git call is pinned (`--no-replace-objects`, `tree_lib.build_git_env`) and counted: the
self-test holds the number of spawns constant whatever the range holds.

THE DEVIATION JOIN (TOOL-dTrueNorth-4) is hosted here, its core `deviation_join.py`, over the pushed
range, where a base names a commit, and always the whole history, which this leg reads on every run. Its RANGE half
asks whether each design or spec departure in the pushed range had its deviation record in its departing
commit's tree, its WHOLE half joins every departure at HEAD and grades every approver. Its lines follow this leg's under `routed-commits:
deviation`, and it runs the chain's `report` value, so a chain member never moves the exit. A member of a
build opened on or after `DEVIATION_BUILDS_CUTOFF` that no record joins does, one finding each
(TOOL-dFreeFlow-2 S6). Off unless the conf
declares all four DESIGN_* keys, in one line and with no git call, so the
constant spawn count holds there; armed, its spawns grow with the chain-build specs' revisions. A
declared design it cannot measure is REFUSED, exit 2.

THE HISTORY VERDICT STORE (TOOL-dQuietDisk-4). A commit's log record never changes once its id exists,
so the leg keeps the parsed records in TOOL-dQuietDisk-1's history verdict store, through this kit's
copy of `history_store.py`, under the leg name `routed-commits`. An item is one bucket: the records of
every commit of HEAD's history whose id opens with the same RECORD_BUCKET_HEX hex digits, a JSON array
sorted by id, keyed by the prefix and a digest of its member ids, and by the working bytes of this
file, the trailer reader, `tree_lib.py` and the trailer key table, so an edit to any of them misses
every bucket. A run reads each bucket, recovers a moved bucket's old members through this worktree's
last filled tip, and logs only the commits no bucket holds: by id, or over `HEAD` past
LOG_BATCH_BOUND. Each population is one `git rev-list` over the records of that one read, so a warm run with no new commit runs
no `log --name-only` and still pays the store's resolve, the switch's policy read and one `rev-parse`,
which are not in the counted spawns above. A torn, foreign or misshapen bucket is logged again, and a
fill that leaves a commit unread writes nothing. The policy key `tests.history-verdicts` is the switch:
at `regraded`, or where the store cannot resolve, the history is read by one log pass and nothing
is written. No verdict is stored there. The verdicts on landed commits are the rows of the debt file.
"""
from __future__ import annotations

import contextlib
import datetime
import hashlib
import io
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import threading

# CPython writes bytecode beside the SOURCE, inside the tree a hook may be committing.
sys.dont_write_bytecode = True

KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.append(str(KIT))
from tree_lib import read_slug_class  # noqa: E402  the slug grammar's class
from tree_lib import (GIT_ENV_LEAKS, RED_FIX_TRAILER, SPEC_RECORDS_CLOSE, SPEC_RECORDS_OPEN,  # noqa: E402
                      build_git_env, build_spec_path_re, check_marker_line, parse_conf, parse_leg_names,
                      parse_spec_h1, read_policy_value)
from commit_trailers import derive_attribution, derive_tokens, read_commits, read_key_table  # noqa: E402  the kit's one trailer reader
from history_store import HistoryStore, resolve_store  # noqa: E402  the kit's copy of the history verdict store

SAY = "routed-commits"
FX_REMOTE = "ori" "gin"   # the fixtures' remote, assembled as the remote-literals gate assembles its own
#: TOOL-dQuietDisk-4: the most commit ids one log reads by id; past it the fill logs `HEAD` whole.
#: 500 ids at 41 bytes hold the argv near 21 KB, under the 32,767-character command line of Windows.
LOG_BATCH_BOUND = 500
#: TOOL-aLapsedWaiver-2: the most `spec/` folders one listing names; past it the whole `builds/` folder is listed.
SPEC_HOMES_BOUND = 100
#: TOOL-aLapsedWaiver-2: git's scissors line, past which it reads nothing of a message, after any comment string.
SCISSORS_RE = re.compile(rb"(?m)^\S+ -+ >8 -+[ \t\r]*$")
#: TOOL-dQuietDisk-4: the hex digits of a commit id that name its bucket, so 256 buckets.
RECORD_BUCKET_HEX = 2
#: TOOL-aNimbleMend-10 F1: the most lines, added plus deleted, one `Red-fix:` commit may change over its
#: paths under ROUTED_PATHS, whatever their number (TOOL-aLapsedWaiver-1). Raised from
#: 60 on the owner's word, 2026-11-26, to admit d0e02120b's 69 lines rather than rewrite pushed history.
RED_FIX_MAX_LINES = 69
#: TOOL-dEarlyVerdict-8 S2: the lander's trailer on its mint, the full sha of the tip it minted onto.
MINT_TRAILER = "Gov-Mint"
#: TOOL-dEarlyVerdict-8 S3: the attended lander's mint subject, `<sha8>` its one group.
MINT_SUBJECT = re.compile(r"mint: kit versions onto \S+ at ([0-9a-f]{8})")
ZERO_SHA_RE = re.compile(r"^0+$")
#: TOOL-aLapsedWaiver-3: the debt file's name under `<MEMORY_ROOT>/project/`, its mark's word, its shas and its first line.
DEBT_NAME = "routed-debt.txt"
DEBT_MARK = "judged-through"
DEBT_SHA_RE = re.compile(r"[0-9a-f]{40}")
DEBT_HEADER = (f"# {DEBT_NAME} — landed commits that break a rule of routed_commits.py. Written by "
               f"`routed_commits.py --debt-write`. A row excuses nothing.")
#: Every git process this module starts, counted so the self-test can hold it constant (AC6).
GIT_SPAWNS = [0]
#: TOOL-aHonedLegs-3 S4: held for the one count, so the deviation join's concurrent pickaxe logs lose none.
GIT_SPAWN_LOCK = threading.Lock()


class Refusal(Exception):
    """S7: the leg cannot give an answer worth reading. Exit 2, never a reassuring zero. `code` is the exit: 3 where
    the check is armed and a listed commit cannot be read, which refuses a push (TOOL-aLapsedWaiver-2)."""
    code = 2


def run_git(repo, *args, stdin: bytes | None = None, may_fail: bool = False, index=None):
    """One pinned git call in `repo`, its stdout as bytes; None on failure when `may_fail`.

    Its env is `build_git_env` less `tree_lib.GIT_ENV_LEAKS`, the kit's one list, `GIT_NAMESPACE`
    included (TOOL-dTrueNorth-26 S1): every call here names its repository explicitly, so dropping the
    variables a hook exports is always correct, and it is what keeps a self-test fixture from reading
    the real repository when the bar runs inside a hook. `index`, where given, is set back as
    `GIT_INDEX_FILE` after that drop, so a caller reading the index a hook was handed names it
    (TOOL-dEarlyVerdict-1 S2)."""
    with GIT_SPAWN_LOCK:
        GIT_SPAWNS[0] += 1
    env = {k: v for k, v in build_git_env().items() if k not in GIT_ENV_LEAKS}
    if index:
        env["GIT_INDEX_FILE"] = str(index)
    argv = ["git", "--no-replace-objects", "-c", "log.showSignature=false", "-C", str(repo), *args]
    proc = subprocess.run(argv, input=stdin, capture_output=True, env=env)
    if proc.returncode != 0:
        if may_fail:
            return None
        detail = proc.stderr.decode("utf-8", "replace").strip()
        refusal = Refusal(f"`git {' '.join(args)}` failed: {detail}")
        # TOOL-dDeclaredLoop-37 S5: a caller whose verb answers through its status reads it here.
        refusal.status, refusal.out = proc.returncode, proc.stdout
        raise refusal
    return proc.stdout


def load_conf(repo: pathlib.Path) -> dict:
    """The tree's `.memory-tree.conf`, through the kit's one parser."""
    path = repo / ".memory-tree.conf"
    if not path.is_file():
        raise Refusal(f"no .memory-tree.conf at {repo.as_posix()}, so there is no ROUTED_PATHS to grade against")
    return parse_conf(path.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n"), {})


def build_id_re(families):
    """A unit id as a whole token, over the declared family prefixes."""
    alt = "|".join(sorted(set(families))) or "(?!)"
    slug = read_slug_class()   # the slug grammar's class (TOOL-dTotalRecall-5 S7)
    return re.compile(r"(?<![A-Za-z0-9-])(?:" + alt + r")-(?:" + slug + r")-\d+(?![A-Za-z0-9-])")


def extract_unit_ids(text: str, id_re) -> list:
    """Every id `text` names, in order, once each."""
    seen: list = []
    for m in id_re.finditer(text):
        if m.group(0) not in seen:
            seen.append(m.group(0))
    return seen


def extract_families(conf: dict) -> list:
    """The prefixes of `FAMILIES` (`TOOL`, not `tooling:TOOL`), each VALIDATED as letters: a prefix is
    spliced into the id pattern, and an escaped one would match nothing while a `|` would match all."""
    families = [p.split(":", 1)[-1] for p in (conf.get("FAMILIES") or "").split() if p.split(":", 1)[-1]]
    for fam in families:
        if not re.fullmatch(r"[A-Za-z]+", fam):
            raise Refusal(f"FAMILIES prefix '{fam}' is not letters only, so it cannot name an id family")
    return families


def check_conf(conf: dict, tracked: list) -> tuple:
    """`(entries, cutoff, families, memory_root)`, or a Refusal naming the key or entry (S7)."""
    memory_root = (conf.get("MEMORY_ROOT") or "memory").strip().strip("/")
    routed = (conf.get("ROUTED_PATHS") or "").strip()
    if not routed:
        raise Refusal("ROUTED_PATHS is blank or absent in .memory-tree.conf, so the leg has no product set to grade")
    cutoff = (conf.get("ROUTED_COMMIT_CUTOFF") or "").strip()
    if not cutoff:
        raise Refusal("ROUTED_COMMIT_CUTOFF is blank or absent in .memory-tree.conf; declare the date the leg arms from")
    try:
        datetime.date.fromisoformat(cutoff)
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", cutoff):
            raise ValueError(cutoff)
    except ValueError:
        raise Refusal(f"ROUTED_COMMIT_CUTOFF '{cutoff}' is not an ISO date (YYYY-MM-DD)") from None
    entries = []
    for raw in routed.split():
        entry = raw.replace("\\", "/")
        while entry.startswith("./"):
            entry = entry[2:]
        bare = entry.rstrip("/")
        if re.match(r"^([A-Za-z]:|/|~)", entry):
            raise Refusal(f"ROUTED_PATHS entry {raw} is absolute; entries are repo-root-relative")
        if ".." in entry.split("/"):
            raise Refusal(f"ROUTED_PATHS entry {raw} climbs through ..")
        # Two-way (TOOL-aRoutedQuill-12 S6): an entry under MEMORY_ROOT covers it as surely as one above it.
        if (bare in ("", ".") or memory_root == bare or memory_root.startswith(bare + "/")
                or bare.startswith(memory_root + "/")):
            raise Refusal(f"ROUTED_PATHS entry {raw} covers MEMORY_ROOT ({memory_root}), so a spec commit "
                          f"would need a spec before itself")
        if not any(test_routed_path(p, [entry]) for p in tracked):
            raise Refusal(f"ROUTED_PATHS entry {raw} names nothing tracked at HEAD; a directory entry ends in /")
        entries.append(entry)
    families = extract_families(conf)
    if not families:
        raise Refusal("the id map is empty: FAMILIES is blank in .memory-tree.conf, so no commit could name a unit")
    return entries, cutoff, families, memory_root


def test_routed_path(path: str, entries: list):
    """The entry `path` lies under — equal to a file entry, or under a directory entry — or None."""
    for entry in entries:
        if (entry.endswith("/") and path.startswith(entry)) or path == entry:
            return entry
    return None


def read_blob_batch(repo, names: list, index=None) -> dict:
    """`{name: the blob's bytes, or None}` for every object name of `names`, in ONE `git cat-file --batch`
    and no call for an empty list. None where the answer is not a blob with a size, a body of another
    type skipped so the next header is read where it starts. A stream that ends early is a Refusal
    (TOOL-aTemperedLane-1 S3). `index` is `run_git`'s, so a `:<path>` name reads that index."""
    names = list(dict.fromkeys(names))
    if not names:
        return {}
    raw = run_git(repo, "cat-file", "--batch", stdin="".join(f"{n}\n" for n in names).encode("utf-8"), index=index)
    got, pos = {}, 0
    for name in names:
        end = raw.find(b"\n", pos)
        if end < 0:
            raise Refusal(f"`git cat-file --batch` ended before it answered {name}")
        head, pos = raw[pos:end].split(), end + 1
        got[name] = None
        if len(head) != 3 or not head[2].isdigit():
            continue                            # `missing`, `ambiguous`: no body follows
        size = int(head[2])
        if pos + size >= len(raw):              # the body and the LF that closes it
            raise Refusal(f"`git cat-file --batch` ended inside {name}")
        if head[1] == b"blob":
            got[name] = raw[pos:pos + size]
        pos += size + 1
    return got


def read_head_change(repo) -> tuple:
    """`(parent, {path: status})`: the paths HEAD's own commit changed against its first parent, each with
    its `--name-status` letter (TOOL-dEarlyVerdict-10 S4). One `rev-list --parents -n 1 HEAD` and one
    `diff-tree -r --no-renames --name-status -z`: with one parent the diff is `<parent> HEAD` and `parent`
    its sha; with none, `--root HEAD` and `parent` None. A merge and an unborn HEAD give `(None, {})`: the
    RANGE half grades no merge, and a merge's first-parent diff carries a whole branch graded on it.
    Neither hook is told an amend, so a caller at commit time reads this beside the index's names. A git
    read that fails on a HEAD that resolves is a Refusal."""
    got = run_git(repo, "rev-list", "--parents", "-n", "1", "HEAD", may_fail=True)
    if got is None:
        if run_git(repo, "rev-parse", "--verify", "--quiet", "HEAD", may_fail=True) is None:
            return None, {}                     # an unborn HEAD changed nothing
        got = run_git(repo, "rev-list", "--parents", "-n", "1", "HEAD")
    shas = got.decode("utf-8").split()
    parents = shas[1:]
    if len(parents) > 1:
        return None, {}
    parent = parents[0] if parents else None
    raw = run_git(repo, "diff-tree", "-r", "--no-renames", "--no-commit-id", "--name-status", "-z",
                  *((parent, "HEAD") if parent else ("--root", "HEAD")))
    parts = raw.decode("utf-8", "replace").split("\0")
    return parent, {parts[i + 1]: parts[i] for i in range(0, len(parts) - 1, 2) if parts[i] and parts[i + 1]}


def load_spec_paths(repo, tracked: list, memory_root: str, families: list, rev: str = "HEAD", index=None) -> tuple:
    """`({id: [spec paths]}, specs tracked)`: which spec of `tracked` defines each id at `rev`, in ONE read.
    An empty `rev` reads the index, `index` where given, else the repository's own (TOOL-aLapsedWaiver-1 S7)."""
    spec_re = build_spec_path_re(memory_root)
    specs = [p for p in tracked if spec_re.match(p) and p.endswith(".md")]
    id_map: dict = {}
    if not specs:
        return id_map, 0
    bodies = read_blob_batch(repo, [f"{rev}:{p}" for p in specs], index=index)
    for path in specs:
        body = bodies[f"{rev}:{path}"]
        if body is None:
            continue
        hit = parse_spec_h1(path, body.decode("utf-8", "replace").replace("\r\n", "\n"), memory_root, families)
        if hit:
            id_map.setdefault(hit[1], []).append(path)
    return id_map, len(specs)


def derive_commit_range(repo, env) -> tuple:
    """`(base sha, label, why)`: `RANGE <base8>..<head8>` over `$GATE_PUSH_BASE..HEAD`, else an empty base and label,
    with `why` where the variable was set and gives no range (TOOL-aRoutedQuill-3 S4)."""
    head = run_git(repo, "rev-parse", "--verify", "HEAD").decode("utf-8").strip()
    base = (env.get("GATE_PUSH_BASE") or "").strip()
    if not base:
        return "", "", ""
    if ZERO_SHA_RE.match(base):
        return "", "", "GATE_PUSH_BASE is all zeros, a push creating the branch"
    got = run_git(repo, "rev-parse", "--verify", "--quiet", base + "^{commit}", may_fail=True)
    if not got:
        return "", "", f"GATE_PUSH_BASE {base[:12]} names no commit in this clone"
    sha = got.decode("utf-8").strip()
    return sha, f"RANGE {sha[:8]}..{head[:8]}", ""


def read_routed_commits(repo, rev_args: list, held: dict | None = None) -> list:
    """Every commit in the range, newest first, from ONE log pass (S6): sha, parents, committer date,
    subject, `Pass:` trailer and the paths it touches, renames read as a deletion plus an addition.
    `red_fix` is the list of its `Red-fix:` trailer values (TOOL-aNimbleMend-8 S5), one leg name per
    trailer line: a leg name holds spaces, commas and parentheses, so a value is its whole line.
    The pass is the one trailer reader's, run through this module's pinned, counted runner
    (TOOL-dDeclaredLoop-23 S5); a key the trailer table does not register and a stream that ends
    mid-record are each a Refusal. Where no playbook kit resolves, or its table holds no row, the
    reader reads its floor keys, which hold both keys read here (TOOL-dDeclaredLoop-40).

    `held` is the leg's one dict per run (TOOL-dQuietDisk-4 S1). Given, the first call fills it from
    the history verdict store over `git rev-list HEAD`, and each population's order is one `rev-list`
    over its revision arguments, `HEAD` reusing the fill's, its records taken from the fill's map. A
    commit no record holds is skipped, so a short log yields a short list. With the store off, and
    with `held` absent, the read is the one log pass above.

    `mint` is the list of its `Gov-Mint:` values (TOOL-dEarlyVerdict-8 S2), read only where the trailer
    key table registers `MINT_TRAILER`; under the floor keys it is not requested and every `mint` is
    empty, so the lander-mint admission is off and the reader refuses nothing."""
    try:
        registered = read_key_table()[0]
    except (LookupError, ValueError) as exc:
        raise Refusal(f"the commit log cannot be read: {exc}") from None
    keys = ("Pass", RED_FIX_TRAILER) + ((MINT_TRAILER,) if MINT_TRAILER in registered else ())

    def read_logged_commits(revs) -> list:
        try:
            return read_commits(repo, revs, keys, files=True, run=lambda at, argv: run_git(at, *argv))
        except (LookupError, ValueError) as exc:
            raise Refusal(f"the commit log cannot be read: {exc}") from None

    def derive_routed_record(c) -> dict:
        c["trailer"] = " ".join(c["trailers"]["Pass"]).strip()
        c["red_fix"] = [v for v in c["trailers"][RED_FIX_TRAILER] if v]
        c["mint"] = [v for v in c["trailers"].get(MINT_TRAILER, []) if v]
        return c

    def derive_bucket_fields(prefix, members) -> list:
        return [prefix, hashlib.sha256("\n".join(sorted(members)).encode("ascii")).hexdigest()]

    def parse_bucket(body, members) -> dict:
        """`{sha: record}` from a bucket's body; ValueError on a body that does not parse, a record
        of another shape, or a set of ids other than `members` (S4)."""
        rows = json.loads(body)
        strs = (lambda v: isinstance(v, list) and all(isinstance(x, str) for x in v))
        got = {}
        for row in rows if isinstance(rows, list) else [None]:
            if not (isinstance(row, dict)
                    and set(row) == {"sha", "parents", "date", "subject", "trailers", "paths"}
                    and isinstance(row["sha"], str) and isinstance(row["date"], str)
                    and isinstance(row["subject"], str) and strs(row["parents"]) and strs(row["paths"])
                    and isinstance(row["trailers"], dict) and set(row["trailers"]) == set(keys)
                    and all(strs(v) for v in row["trailers"].values())):
                raise ValueError("a bucket record is not the reader's shape")
            got[row["sha"]] = row
        if len(got) != len(rows) or set(got) != set(members):
            raise ValueError("a bucket holds ids other than its members")
        return got

    def render_bucket(members, records) -> str:
        keys = ("sha", "parents", "date", "subject", "trailers", "paths")
        rows = [{k: records[sha][k] for k in keys} for sha in sorted(members)]
        return json.dumps(rows, sort_keys=True, separators=(",", ":"))

    def read_bucket(store, prefix, members):
        body = store.read(derive_bucket_fields(prefix, members))
        try:
            return None if body is None else parse_bucket(body, members)
        except ValueError:
            return None

    def load_record_map() -> None:
        """S2, S3: open the store once, then fill `held` over HEAD's whole order, logging only the
        commits no bucket holds, and write only when every commit of the order has its record."""
        try:
            _keys, table = read_key_table()
        except (LookupError, ValueError) as exc:
            raise Refusal(f"the commit log cannot be read: {exc}") from None
        code = [KIT / name for name in ("routed_commits.py", "commit_trailers.py", "tree_lib.py")]
        store = held["store"] = resolve_store(repo, SAY, code + ([pathlib.Path(table).resolve()] if table else []))
        if not store.stored:
            return
        order = held["order"] = run_git(repo, "rev-list", "HEAD").decode("ascii").split()
        buckets: dict = {}
        for sha in order:
            buckets.setdefault(sha[:RECORD_BUCKET_HEX], []).append(sha)
        records, missed = {}, []
        for prefix, members in buckets.items():
            got = read_bucket(store, prefix, members)
            if got is None:
                missed.append(prefix)
            else:
                records.update(got)
        tip = store.read_tip()
        if missed and tip and tip != order[0]:
            # A moved bucket's old members, through the last filled tip; a tip naming no commit gives none.
            old: dict = {}
            moved = set(missed)
            for sha in (run_git(repo, "rev-list", tip, may_fail=True) or b"").decode("ascii", "replace").split():
                if sha[:RECORD_BUCKET_HEX] in moved:
                    old.setdefault(sha[:RECORD_BUCKET_HEX], []).append(sha)
            for prefix, members in old.items():
                records.update(read_bucket(store, prefix, members) or {})
        lack = [sha for sha in order if sha not in records]
        if len(lack) > LOG_BATCH_BOUND:
            records.update((c["sha"], c) for c in read_logged_commits(["HEAD"]))
        elif lack:
            records.update((c["sha"], c) for c in read_logged_commits(["--no-walk=unsorted", *lack]))
        held["records"] = records
        if all(sha in records for sha in order):     # S5: a short log writes nothing
            for prefix in missed:
                store.write(derive_bucket_fields(prefix, buckets[prefix]), render_bucket(buckets[prefix], records))
            if tip != order[0]:
                store.write_tip(order[0])
            store.remove_aged()

    if held is None:
        return [derive_routed_record(c) for c in read_logged_commits(rev_args)]
    if not held:
        load_record_map()
    if not held["store"].stored:
        return [derive_routed_record(c) for c in read_logged_commits(rev_args)]
    order = held["order"] if rev_args == ["HEAD"] else run_git(repo, "rev-list", *rev_args).decode("ascii").split()
    return [derive_routed_record(dict(held["records"][sha])) for sha in order if sha in held["records"]]


def read_lane_state(repo) -> tuple:
    """`(on, why)`: the red-fix lane's key, `bar.inline-red-fixes`, by the ask contract's five outcomes
    (TOOL-aNimbleMend-8 S7). On for the answer `on`, and for a repository with no policy kit, where
    `why` is the NOTE the contract asks for; off for `off`, for a refused read, where `why` is the
    reader's own line, and for any other value, where `why` names the key and the value."""
    try:
        value = read_policy_value("bar.inline-red-fixes", repo)
    except LookupError:
        return True, "NOTE — no policy kit resolves beside this kit, so bar.inline-red-fixes reads on"
    except ValueError as exc:
        return False, str(exc)
    if value == "on":
        return True, ""
    if value == "off":
        return False, ""
    return False, f"bar.inline-red-fixes reads {value}, neither on nor off, so the red-fix lane is closed"


def resolve_leg_manifest(repo, conf: dict) -> str:
    """The leg manifest a `Red-fix:` value is checked against, as a path relative to `repo`: the conf's
    `LEG_MANIFEST` where it is not blank, else `gate-legs.json` beside the run-gates kit found beside
    this one (TOOL-aNimbleMend-15 S7), so a default install grades the lane with the key left blank.
    The empty string where no run-gates kit resolves or that file sits outside `repo`."""
    named = (conf.get("LEG_MANIFEST") or "").strip()
    if named:
        return named
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    try:
        beside = resolve_kit_dir("run-gates", "run-gates.sh", KIT).parent / "gate-legs.json"
        return beside.resolve().relative_to(pathlib.Path(repo).resolve()).as_posix()
    except (LookupError, OSError, ValueError):
        return ""


def check_red_fix_legs(values, body, manifest) -> str:
    """'' when every value of `values` is a leg name of the manifest `body` holds; else the violation
    the RANGE half prints. `body` None, or not a leg manifest by `parse_leg_names`, is a manifest that
    does not read."""
    if not manifest:
        return f"its `{RED_FIX_TRAILER}:` trailer cannot be checked: LEG_MANIFEST is blank"
    try:
        names = None if body is None else parse_leg_names(body.decode("utf-8", "replace"))
    except ValueError:
        names = None                            # not a leg manifest: read as absent
    if names is None:
        return f"its `{RED_FIX_TRAILER}:` trailer cannot be checked: no leg manifest reads at {manifest} in that commit"
    strays = [v for v in values if v not in names]
    if strays:
        return f"`{RED_FIX_TRAILER}: {strays[0]}` names no leg of {manifest} at that commit"
    return ""


def read_guarded_paths():
    """The lines of the policy kit's `guarded-paths.txt` as the working tree holds it, the kit found
    beside this one; None where no policy kit resolves or the list does not read, which limit L2
    answers by refusing every path under `.governance/` (TOOL-aNimbleMend-10 S3)."""
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    try:
        text = (resolve_kit_dir("policy", "guarded-paths.txt", KIT) / "guarded-paths.txt").read_text(encoding="utf-8")
    except (LookupError, OSError, ValueError):
        return None
    return parse_guarded_paths(text)


def parse_guarded_paths(text: str) -> list:
    """The paths a guarded list's text names: its lines, less `#` comments and blank ones."""
    return [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.strip().startswith("#")]


def resolve_guarded_path(repo) -> str:
    """The policy kit's `guarded-paths.txt` as a path relative to `repo`, the kit found as
    `read_guarded_paths` finds it; the empty string where it does not resolve or lies outside `repo`
    (TOOL-aTemperedLane-2 S1)."""
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    try:
        listed = resolve_kit_dir("policy", "guarded-paths.txt", KIT) / "guarded-paths.txt"
        return listed.resolve().relative_to(pathlib.Path(repo).resolve()).as_posix()
    except (LookupError, OSError, ValueError):
        return ""


def read_parent_lists(repo, fixes: list) -> dict:
    """`{sha: the paths its first parent's guarded list names}`, in ONE batched read, holding only the
    commits of `fixes` whose first parent holds a UTF-8 list at the path it has in the working tree.
    No git call where that path is not inside `repo`, or no commit has a parent (TOOL-aTemperedLane-2
    S3)."""
    path = resolve_guarded_path(repo)
    if not path:
        return {}
    names = {c["sha"]: f"{c['parents'][0]}:{path}" for c in fixes if c["parents"]}
    bodies = read_blob_batch(repo, list(names.values()))
    got = {}
    for sha, name in names.items():
        if bodies[name] is None:
            continue
        try:
            got[sha] = parse_guarded_paths(bodies[name].decode("utf-8"))
        except UnicodeDecodeError:
            pass                                # no list reads there: the caller's fallback answers
    return got


def extract_outside_records(body):
    """A spec blob's text outside its one `gen:spec-records` region, both marker lines kept; None where
    `body` is None or does not hold exactly one open and one close marker line, the open first.

    latin-1 is lossless over any bytes and the split is on LF alone, so nothing is folded: a line ending
    that moved outside the region, a marker line's included, is a difference (TOOL-aTemperedLane-1)."""
    if body is None:
        return None
    lines = body.decode("latin-1").split("\n")
    opens = [n for n, ln in enumerate(lines) if check_marker_line(ln, SPEC_RECORDS_OPEN)]
    closes = [n for n, ln in enumerate(lines) if check_marker_line(ln, SPEC_RECORDS_CLOSE)]
    if len(opens) != 1 or len(closes) != 1 or opens[0] > closes[0]:
        return None
    return "\n".join(lines[:opens[0] + 1] + lines[closes[-1]:])


def read_fresh_outputs(repo, sha: str, paths: list) -> tuple:
    """`(fresh, counted)` over `paths`, the changed paths of `sha` that L1 or L2 counts: the set of those
    that are declared generated outputs equal to their render in that commit, and `{path: reason}` for each
    declared one that is not (TOOL-aLapsedWaiver-1 S3). The run-gates kit's `regen.py --fresh` answers, run
    in `repo` with `run_git`'s environment. With no such kit, any exit but 0 or a run that cannot start,
    nothing is fresh, and one line says that the generated files were not checked and why."""
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    try:
        verb = resolve_kit_dir("run-gates", "regen.py", KIT) / "regen.py"
        got = subprocess.run([sys.executable, str(verb), "--fresh", sha], cwd=repo, capture_output=True,
                             input="".join(f"{p}\n" for p in paths).encode("utf-8"),
                             env={k: v for k, v in build_git_env().items() if k not in GIT_ENV_LEAKS})
        said = got.stdout.decode("utf-8", "replace").splitlines()
        why = "" if got.returncode == 0 else f"`regen.py --fresh` exited {got.returncode}" + "".join(
            f": {ln}" for ln in (said or got.stderr.decode("utf-8", "replace").splitlines())[-1:])
    except (LookupError, OSError) as exc:
        said, why = [], str(exc)
    if why:
        print(f"{SAY}: the generated files of {sha[:8]} were not checked, so each one counts: {why}", flush=True)
        return set(), {}
    fresh, counted = set(), {}
    for ln in said:
        if ln.startswith("regen: fresh · "):
            fresh.add(ln[len("regen: fresh · "):])
        elif ln.startswith("regen: counted · "):
            path, _, reason = ln[len("regen: counted · "):].partition(" · ")
            counted[path] = ("its check did not pass" if reason.startswith("check: ")
                             else reason.replace("the commit changes ", "this commit changes ", 1))
    return fresh, counted


def render_kit_path(repo, name: str) -> str:
    """The path of this kit's file `name`, relative to `repo` where the kit lies inside it, else in full."""
    path = KIT / name
    try:
        path = path.resolve().relative_to(pathlib.Path(repo).resolve())
    except ValueError:
        pass                                    # a kit outside the repository keeps its full path
    return path.as_posix()


def render_spec_door(repo) -> str:
    """The command of this kit's own door that writes a micro-spec."""
    return f"`python {render_kit_path(repo, 'gov_record.py')} new spec <ID> --tier 1`"


def render_limits_remedy(repo) -> str:
    """The one line that names both ways out of a refusal over a limit: a smaller commit, or a unit whose
    micro-spec this kit's own door writes (TOOL-aLapsedWaiver-1 S8)."""
    return (f"{SAY}: the way out is a smaller commit, or a unit: {render_spec_door(repo)} "
            f"writes its micro-spec. Commit the spec first, then this change under that id with no "
            f"`{RED_FIX_TRAILER}:` trailer")


def render_unit_remedy(repo) -> str:
    """The one line that names the way out for a commit that no earlier spec covers (TOOL-aLapsedWaiver-2)."""
    return (f"{SAY}: the way out is a unit id in the subject or a `Pass:` trailer, whose spec an earlier commit holds. "
            f"{render_spec_door(repo)} writes a micro-spec")


def check_red_fix_limits(repo, fixes: list, entries: list, memory_root: str, guarded: list) -> dict:
    """`{sha: [finding]}` over `fixes`, the `Red-fix:` commits of one population: the inline lane's four
    limits (TOOL-aNimbleMend-10), one finding per limit a commit is over, and no key for a commit
    inside all four.

    L1 size: more than RED_FIX_MAX_LINES lines added plus deleted over the paths under ROUTED_PATHS, or a
    binary one, whatever their number. L2 guarded policy file: a path the policy kit's
    list names in the tree of the commit's first parent, else in the working tree, else any path under
    `.governance/` (TOOL-aTemperedLane-2 S1 S2). L3 spec edit: a path under any build's `spec/` folder, less a plain modification, its
    status `M` and its mode unchanged, whose two blobs are byte-identical outside their one
    `gen:spec-records` region (TOOL-aTemperedLane-1 S1). L4 new surface: a path added under
    ROUTED_PATHS, a rename read as a deletion and an addition.

    A commit over L1 or L2 is asked once, by `read_fresh_outputs`, which of the paths those two count are
    generated files that equal their fresh render. Those leave both limits, and a finding names a declared
    one that counts and why. A commit inside both is never asked (TOOL-aLapsedWaiver-1 S3, S4).

    No git call of this module's own where `fixes` is empty, else THREE at most, whatever the commit count:
    `read_parent_lists`'s batched read where one is owed, a `git log` over those commits alone, the shas on stdin, carrying
    the numeric and the raw status form, then, where a fix commit plainly modifies a spec, one batched
    read of those specs' blobs by the ids its raw lines carry. A merge is read against its first parent.
    `guarded` is the caller's one-slot cache of `read_guarded_paths`, filled here on the first fix
    commit of the run and never before."""
    if not fixes:
        return {}
    if not guarded:
        guarded.append(read_guarded_paths())
    parent_lists = read_parent_lists(repo, fixes)
    spec_re = build_spec_path_re(memory_root)
    raw = run_git(repo, "log", "--no-walk=unsorted", "--stdin", "--root", "--no-renames", "--raw", "--numstat",
                  "-z", "--no-abbrev", "--no-color", "--diff-merges=first-parent", "--format=%x1e%H%x1f",
                  stdin="".join(c["sha"] + "\n" for c in fixes).encode("utf-8")).decode("utf-8", "replace")
    graded = []
    for rec in raw.split("\x1e")[1:]:
        sha, rest = rec.split("\x1f", 1)
        tokens = iter(rest.split("\0"))
        paths, added, moved, sizes = [], [], {}, {}     # sizes: a routed path's changed lines, None if binary
        for tok in tokens:
            tok = tok.lstrip("\n")
            stat = re.match(r"(\d+|-)\t(\d+|-)\t(.+)$", tok, re.S)
            if tok.startswith(":"):                 # the raw form: `:modes shas STATUS`, then its path
                path = next(tokens, "")
                paths.append(path)
                old_mode, new_mode, old_id, new_id, status = tok[1:].split()
                if status.startswith("A") and test_routed_path(path, entries):
                    added.append(path)
                if status == "M" and old_mode == new_mode and spec_re.match(path):
                    moved[path] = (old_id, new_id)
            elif stat and test_routed_path(stat.group(3), entries):
                sizes[stat.group(3)] = None if stat.group(1) == "-" else int(stat.group(1)) + int(stat.group(2))
        graded.append((sha, paths, added, moved, sizes))
    bodies = read_blob_batch(repo, [i for _s, _p, _a, moved, _z in graded for pair in moved.values() for i in pair])

    def check_size(sizes) -> bool:
        """True where the paths of `sizes` are over L1."""
        return None in sizes.values() or sum(sizes.values()) > RED_FIX_MAX_LINES

    def render_counted(counted, paths) -> str:
        """The tail of a finding: each reason a declared output among `paths` was counted, once."""
        reasons = dict.fromkeys(counted[p] for p in paths if p in counted)
        return "".join(f" · counted, {why}: {', '.join(p for p in paths if counted.get(p) == why)}" for why in reasons)

    found = {}
    for sha, paths, added, moved, sizes in graded:
        kept = {}                                   # the spec paths whose change is inside the records region
        for path, pair in moved.items():
            old, new = (extract_outside_records(bodies[i]) for i in pair)
            kept[path] = old is not None and old == new
        listed = parent_lists.get(sha, guarded[0])
        held = [p for p in paths if (p.startswith(".governance/") if listed is None else p in listed)]
        specs = [p for p in paths if spec_re.match(p) and not kept.get(p)]
        out, counted = [], {}
        if held or check_size(sizes):
            fresh, counted = read_fresh_outputs(repo, sha, [p for p in paths if p in sizes or p in held])
            sizes = {p: n for p, n in sizes.items() if p not in fresh}
            held = [p for p in held if p not in fresh]
        if check_size(sizes):
            out.append(f"L1 size: {sum(n or 0 for n in sizes.values())} line(s) over {len(sizes)} path(s)"
                       f"{', a binary one' if None in sizes.values() else ''}; the bound is {RED_FIX_MAX_LINES} line(s)"
                       f"{render_counted(counted, list(sizes))}")
        if held:
            out.append(f"L2 guarded policy file: {', '.join(held)}{render_counted(counted, held)}")
        if specs:
            out.append(f"L3 spec edit: {', '.join(specs)}")
        if added:
            out.append(f"L4 new surface: {', '.join(added)}")
        if out:
            found[sha] = out
    return found


def check_lander_mint(c) -> bool:
    """True when `c` is the lander's id-less mint (TOOL-dEarlyVerdict-8): its subject is
    `MINT_SUBJECT` whole, its `Pass:` values are the token `none` alone, and its one `Gov-Mint:`
    value is 40 lowercase hex opening with the subject's sha8.
    WHAT IT DOES NOT CHECK: that the lander wrote the commit, that the sha names the tip it minted
    onto, or what the commit changes; a hand-written commit spelling all three passes."""
    m = MINT_SUBJECT.fullmatch(c["subject"])
    mint = c.get("mint") or []
    return bool(m and derive_tokens(" ".join(c["trailers"]["Pass"])) == ["none"] and len(mint) == 1
                and re.fullmatch(r"[0-9a-f]{40}", mint[0]) and mint[0].startswith(m.group(1)))


def read_commit_rules(repo) -> dict:
    """What the rules read of the repository, once for a run (TOOL-aLapsedWaiver-2 S1): the conf and its checked
    values, the paths tracked at HEAD, the leg manifest's path and the id pattern. It also holds the run's two
    caches, `guarded`, the guarded list of `check_red_fix_limits`, and `lane`, the answer of `read_lane_state`,
    each filled at its first use. An unarmed conf is a Refusal."""
    conf = load_conf(repo)
    tracked = [p for p in run_git(repo, "ls-tree", "-r", "-z", "--name-only", "HEAD").decode("utf-8", "replace").split("\0") if p]
    entries, cutoff, families, memory_root = check_conf(conf, tracked)
    return {"conf": conf, "tracked": tracked, "entries": entries, "cutoff": cutoff, "families": families,
            "memory_root": memory_root, "id_re": build_id_re(families),
            "manifest": resolve_leg_manifest(repo, conf), "guarded": [], "lane": []}


def check_commit_rules(repo, rules: dict, commits: list, id_map: dict, landed: bool) -> tuple:
    """`(violations, over, counts)` of `commits`, records of `read_routed_commits`, by every rule of this file: the
    one predicate that the leg, the commit hook, a merge and the push ask (TOOL-aLapsedWaiver-2 S1).
    `violations` is `[(commit, ids, why)]`, `over` the `{sha: [finding]}` of `check_red_fix_limits`, and `counts`
    how many commits went each way. `id_map` says which spec defines an id, never that it came first: that
    is read at each commit's first parent. `landed` True admits a red fix whatever the lane key says, for commits
    that no one can change any more; False reads the key, once a run and only where a red fix with no defined
    unit is met (TOOL-aNimbleMend-8 S7, TOOL-aLapsedWaiver-1 S6). It prints no verdict."""
    entries, cutoff, manifest, lane = (rules[k] for k in ("entries", "cutoff", "manifest", "lane"))
    merges = exempt = not_routed = graded = 0
    violations, pending, candidates, red_fix_n, mint_n = [], [], [], 0, 0
    for c in commits:
        if len(c["parents"]) >= 2:
            merges += 1
        elif c["date"][:10] < cutoff:
            exempt += 1
        elif not any(test_routed_path(p, entries) for p in c["paths"]):
            not_routed += 1
        else:
            graded += 1
            ids = derive_attribution(c, "union", rules["id_re"])
            pairs = [(i, p) for i in ids for p in id_map.get(i, [])]
            if not pairs and c["red_fix"] and not landed and not lane:
                lane.append(read_lane_state(repo))
            if not pairs and c["red_fix"] and (landed or lane[0][0]):
                candidates.append((c, ids))     # a lane candidate: its trailer is graded below
            elif not ids and check_lander_mint(c):
                mint_n += 1                 # TOOL-dEarlyVerdict-8 S3: the lander's id-less mint, in every population
            elif not ids:
                violations.append((c, ids, "names no unit"))
            elif not c["parents"]:
                violations.append((c, ids, "no first parent"))
            elif not pairs:
                violations.append((c, ids, "no spec defines it at HEAD"))
            else:
                pending.append((c, ids, pairs))
    if pending:
        query = "".join(f"{c['parents'][0]}:{p}\n" for c, _, pairs in pending for _, p in pairs)
        answers = iter(run_git(repo, "cat-file", "--batch-check", stdin=query.encode("utf-8")).decode("utf-8", "replace").split("\n"))
        for c, ids, pairs in pending:
            present = [not next(answers).endswith(" missing") for _ in pairs]
            if not any(present):
                paths = ", ".join(sorted({p for _, p in pairs}))
                violations.append((c, ids, f"no spec at its first parent {c['parents'][0][:8]}: {paths}"))
    if candidates:
        # TOOL-aNimbleMend-8 S6: each candidate's manifest, in ONE batched read made only when a
        # candidate exists. Every value a leg name at its own commit admits; anything else says so.
        # TOOL-aLapsedWaiver-1 S6: one that names ids no spec defines keeps the line it has without a trailer.
        bodies = read_blob_batch(repo, [f"{c['sha']}:{manifest}" for c, _ in candidates]) if manifest else {}
        for c, ids in candidates:
            why = check_red_fix_legs(c["red_fix"], bodies.get(f"{c['sha']}:{manifest}"), manifest)
            if why and ids:
                why = "no spec defines it at HEAD" if c["parents"] else "no first parent"
            if why:
                violations.append((c, ids, why))
            else:
                red_fix_n += 1
    # TOOL-aNimbleMend-10 S1: every non-merge `Red-fix:` commit of the population against the lane's
    # four limits, whether or not it names a unit. No git call where the population holds none.
    fixes = [c for c in commits if c["red_fix"] and len(c["parents"]) < 2]
    over = check_red_fix_limits(repo, fixes, entries, rules["memory_root"], rules["guarded"])
    return violations, over, {"graded": graded, "merges": merges, "exempt": exempt, "not_routed": not_routed,
                              "red_fix": red_fix_n, "mint": mint_n, "limited": len(fixes)}


def read_history_rules(repo) -> tuple:
    """`(rules, id map)` of `read_commit_rules` and `load_spec_paths` at HEAD, for the three readers of the history,
    the leg and the two verbs of the debt file. A shallow clone, and tracked specs of which none defines an id, are
    each a Refusal: a verdict over a history cut short would be wrong for good once it is filed."""
    load_conf(repo)                             # a missing conf is refused ahead of a shallow clone
    if run_git(repo, "rev-parse", "--is-shallow-repository").decode("utf-8").strip() == "true":
        raise Refusal("this clone is shallow, so the history the leg grades is cut short; fetch full history "
                      "(`fetch-depth: 0` on actions/checkout)")
    rules = read_commit_rules(repo)
    memory_root, families = rules["memory_root"], rules["families"]
    id_map, spec_count = load_spec_paths(repo, rules["tracked"], memory_root, families)
    if spec_count and not id_map:
        raise Refusal(f"the id map is empty: {spec_count} spec file(s) are tracked under {memory_root}/builds/*/spec/ "
                      f"and no H1 defines an id over FAMILIES {' '.join(families)}")
    return rules, id_map


def read_whole_range(repo, rev_args: list, held: dict | None = None) -> list:
    """`read_routed_commits` over `rev_args`, or a Refusal where git counts more commits than the log gave."""
    commits = read_routed_commits(repo, rev_args, held)
    total = int(run_git(repo, "rev-list", "--count", *rev_args).decode("utf-8").strip())
    if total != len(commits):
        raise Refusal(f"the log pass parsed {len(commits)} commit(s) and `git rev-list --count` reports {total} "
                      f"over the same range; a truncated stream is not a clean one")
    return commits


def check_routed_commits(repo, env) -> tuple:
    """`(exit code, lines)`: grade the commits that have not landed, or the pushed range, which block, and the landed
    ones past the debt file's mark beside them, which do not (TOOL-aLapsedWaiver-3 S1, S2). Raises Refusal on S7."""
    repo = pathlib.Path(repo)
    rules, id_map = read_history_rules(repo)
    cutoff, lane, routed = rules["cutoff"], rules["lane"], " ".join(rules["entries"])
    base, label, why = derive_commit_range(repo, env)
    # The history is read once, for the join; each population is a list of ids over that read's records.
    whole = read_whole_range(repo, ["HEAD"], {})
    records = {c["sha"]: c for c in whole}

    def read_records(*rev_args) -> list:
        return [records[sha] for sha in run_git(repo, "rev-list", *rev_args).decode("ascii").split()]

    tip, ref, reason = resolve_landed_tip(repo)
    if base:
        commits = read_records(f"{base}..HEAD")
    else:
        commits = read_records("HEAD", f"^{tip}") if tip else whole
        label = f"UNLANDED past {ref} {tip[:8]}" if tip else "UNLANDED, all of HEAD"
    # Where all of HEAD blocks, old history is in it, so the lane key is not asked (S1).
    violations, over, n = check_commit_rules(repo, rules, commits, id_map, landed=not (base or tip))
    failed = bool(violations or over)

    def render_counts(n) -> str:
        return (f"graded {n['graded']} · {n['exempt']} exempt by the {cutoff} cutoff · {n['merges']} merge(s) · "
                f"{n['not_routed']} not routed" + (f" · {n['red_fix']} red-fix" if n["red_fix"] else "")
                + (f" · {n['mint']} lander mint(s)" if n["mint"] else ""))

    lines = [f"{SAY}: {label} · {render_counts(n)} · {len(id_map)} spec id(s) at HEAD · ROUTED_PATHS {routed}"]
    if why:
        lines.append(f"{SAY}: {why}")
    if not tip:
        lines.append(f"{SAY}: what has landed cannot be told: {reason}")
    elif reason:
        lines.append(f"{SAY}: {ref} says what has landed: {reason}")
    if lane and lane[0][1]:
        lines.append(f"{SAY}: {lane[0][1]}")
    if n["graded"] == 0:
        lines.append(f"{SAY}: graded 0 — the range holds {len(commits)} commit(s) and none of its non-merge commits "
                     f"on or after the {cutoff} cutoff touches ROUTED_PATHS {routed}")
    if violations:
        lines.append(f"{SAY} FAILED — a commit touching ROUTED_PATHS names no unit specced before it:")
        lines += render_rule_findings(repo, commits, violations, {}, remedy=False)
    limit_lines = [f"{SAY}: red-fix limits · graded {n['limited']} · bound {RED_FIX_MAX_LINES} line(s)"]
    if over:
        limit_lines.append(f"{SAY} FAILED — a Red-fix commit is outside the inline lane's limits:")
        limit_lines += render_rule_findings(repo, commits, [], over)
    if tip:
        path = derive_debt_path(rules)
        points = derive_landed_points(repo, tip)
        upto = render_points(points)
        marks, rows, _bad = parse_debt_file(read_debt_copy(repo, path))
        mark = derive_valid_mark(repo, marks, points)
        blocking = {c["sha"] for c in commits}
        landed = [c for c in (read_records(*points, *([f"^{mark}"] if mark else [])) if points else [])
                  if c["sha"] not in blocking]
        violations, over, n = check_commit_rules(repo, rules, landed, id_map, landed=True)
        filed = {row[0] for row in rows}
        violations = [v for v in violations if v[0]["sha"] not in filed]
        over = {sha: found for sha, found in over.items() if sha not in filed}
        span = f"{mark[:8]}..{upto}" if mark else f"up to {upto}" if points else "· it shares no commit with HEAD"
        lines.append(f"{SAY}: LANDED on {ref} {span} · {render_counts(n)} · "
                     f"{len({v[0]['sha'] for v in violations} | set(over))} not filed · {len(rows)} row(s) in {path}")
        limit_lines.append(f"{SAY}: red-fix limits · graded {n['limited']} · bound {RED_FIX_MAX_LINES} line(s)")
        if violations or over:
            lines.append(f"{SAY}: LANDED — on {ref} and against a rule. It blocks nothing, and a later landing files it:")
            lines += render_rule_findings(repo, landed, violations, over, remedy=False)
        torn = dict.fromkeys(ln for point in points for ln in parse_debt_file(read_debt_copy(repo, path, point))[2])
        lines += [f"{SAY}: LANDED — a line of {path} does not parse, and a later landing files its commit again: "
                  f"{ln[:200]}" for ln in torn]
    # TOOL-dTrueNorth-4 S7: the deviation join over the pushed range and the whole history. A chain member lists
    # and never moves the exit; a cutoff build's unrecorded member does (TOOL-dFreeFlow-2 S6).
    read = [("RANGE", label, commits), ("WHOLE", "WHOLE beside RANGE", whole)] if base else [("WHOLE", "WHOLE", whole)]
    join_lines, join_found = check_deviation_join(repo, rules["conf"], read)
    return (1 if failed or join_found else 0), lines + limit_lines + join_lines


# ------------------------------------------------------------------------------------- the debt file
def derive_debt_path(rules) -> str:
    """The debt file's path relative to the repository."""
    return f"{rules['memory_root']}/project/{DEBT_NAME}"


def read_debt_copy(repo, path: str, rev: str = ""):
    """The debt file's text in the working tree, or at `rev`; None where there is none."""
    if rev:
        body = read_blob_batch(repo, [f"{rev}:{path}"])[f"{rev}:{path}"]
    else:
        body = (repo / path).read_bytes() if (repo / path).is_file() else None
    return None if body is None else body.decode("utf-8", "replace").replace("\r\n", "\n")


def parse_debt_mark(line: str) -> str:
    """The sha of a mark line, `judged-through`, a tab and a full sha; '' for any other line."""
    word, _, sha = line.partition("\t")
    return sha if word == DEBT_MARK and DEBT_SHA_RE.fullmatch(sha) else ""


def parse_debt_file(text) -> tuple:
    """`(marks, rows, bad)` of the debt file's text, None read as empty: each mark's sha, each row as `(sha, landing,
    finding, line)`, and each line that is neither, a `#` comment and a blank line aside, in the file's order."""
    marks, rows, bad = [], [], []
    for line in (text or "").split("\n"):
        if not line.strip() or line.startswith("#"):
            continue
        mark, parts = parse_debt_mark(line), line.split("\t", 2)
        if mark:
            marks.append(mark)
        elif len(parts) == 3 and all(DEBT_SHA_RE.fullmatch(p) for p in parts[:2]) and parts[2].strip():
            rows.append((*parts, line))
        else:
            bad.append(line)
    return marks, rows, bad


def check_ancestor(repo, sha: str, *tips) -> bool:
    """True where `sha` is a commit that one of `tips` holds, the tip itself included."""
    return any(run_git(repo, "merge-base", "--is-ancestor", sha, tip, may_fail=True) is not None for tip in tips)


def derive_landed_points(repo, tip: str) -> list:
    """Every best merge base of HEAD and `tip`, up to which the history of HEAD has landed, so a branch that is behind
    is judged on what it holds; empty where the two share no commit. One, but where two branches merged each other:
    git then has several, none holding another, and a commit has landed where any of them holds it."""
    return (run_git(repo, "merge-base", "--all", "HEAD", tip, may_fail=True) or b"").decode("ascii").split()


def render_points(points: list) -> str:
    """The landed points as the lines name them, eight digits each."""
    return " and ".join(point[:8] for point in points)


def derive_valid_mark(repo, marks: list, points: list) -> str:
    """The one mark of a debt file where one of `points` holds it, else ''."""
    return marks[0] if len(marks) == 1 and check_ancestor(repo, marks[0], *points) else ""


def read_landed_range(repo, points: list, mark: str) -> list:
    """The non-merge commits that `points` hold past `mark`, oldest first, or `read_whole_range`'s Refusal."""
    return read_whole_range(repo, ["--reverse", "--no-merges", *points, *([f"^{mark}"] if mark else [])])


def derive_landing(repo, points: list, shas) -> dict:
    """`{sha: landing}` for each of `shas` that one of `points` holds: the oldest commit on the first-parent line of
    the first such point that holds it, so the merge that brought it in, or the commit itself where it was made on
    that line. One git call whatever the count. The algorithm is `build_landing_index`'s of the drift-audit kit,
    which an adopter may not have."""
    owed, got, seen, parents = set(shas), {}, set(), {}
    if not owed:
        return got
    for line in run_git(repo, "rev-list", "--parents", *points).decode("ascii").splitlines():
        sha, *above = line.split()
        parents[sha] = above
    links = []
    for point in points:
        chain = [point]
        while parents.get(chain[-1]):
            chain.append(parents[chain[-1]][0])
        links += reversed(chain)
    for link in links:
        if len(got) == len(owed):
            break
        stack = [link]
        while stack:
            sha = stack.pop()
            if sha in seen:
                continue
            seen.add(sha)
            if sha in owed:
                got[sha] = link
            stack += parents.get(sha, [])
    return got


def render_debt_findings(violations: list, over: dict) -> dict:
    """`{sha: finding}`: the leg's own words for each commit of `check_commit_rules`'s answer, its ids first where
    it names any, several findings joined by ` ; `, and no tab or line end, which part the file's fields."""
    found: dict = {}
    for c, ids, why in violations:
        found.setdefault(c["sha"], []).append(f"{' '.join(ids)} — {why}" if ids else why)
    for sha, limits in over.items():
        found.setdefault(sha, []).extend(limits)
    return {sha: re.sub(r"[\t\r\n]", " ", " ; ".join(parts)).strip() for sha, parts in found.items()}


def read_debt_state(repo) -> tuple:
    """`(rules, id map, landed points)` for the two verbs of the debt file, or `(None, None, why)` where neither has
    anything to do: the conf arms no rule, the landed tip is not the remote's own though a remote exists, or HEAD
    holds nothing landed. A local branch can be behind the remote's or ahead of it, so a file written from it could
    lose rows. A history cut short is `read_history_rules`'s Refusal, asked first."""
    conf = load_conf(repo) if (repo / ".memory-tree.conf").is_file() else {}
    for key in ("ROUTED_PATHS", "ROUTED_COMMIT_CUTOFF"):
        if not (conf.get(key) or "").strip():
            return None, None, f"{key} is blank or absent in .memory-tree.conf, so no commit is graded"
    rules, id_map = read_history_rules(repo)
    tip, ref, reason = resolve_landed_tip(repo)
    if reason:
        return None, None, f"the remote's default branch cannot be read here: {reason}"
    points = derive_landed_points(repo, tip)
    return (rules, id_map, points) if points else (None, None, f"HEAD holds no commit of {ref}, so nothing here has landed")


def write_debt_file(repo) -> int:
    """`--debt-write`: file the landed commits that break a rule and have no row, and move the mark to the landed
    point (TOOL-aLapsedWaiver-3 S3, S4, S12). The rows of the copy at that point stay as they are; where it holds
    none, each row of the working tree's file is judged again. With several landed points no one copy is the landed
    one and no one commit the end, so the file stays as it is. Exit 0 written, unchanged or nothing to do."""
    rules, id_map, points = read_debt_state(repo)
    if rules is None:
        print(f"{SAY}: debt · nothing written: {points}")
        return 0
    path = derive_debt_path(rules)
    if len(points) > 1:
        print(f"{SAY}: debt · nothing written: HEAD and the landed branch merged each other, so what has landed ends at "
              f"{render_points(points)}; a later landing writes {path}")
        return 0
    point = points[0]
    text = read_debt_copy(repo, path, point)
    settled = text is not None
    marks, rows, bad = parse_debt_file(text if settled else read_debt_copy(repo, path))
    for line in bad:
        print(f"{SAY}: debt · dropped, a line of {path} that does not parse: {line[:200]}")
    start = "" if bad else derive_valid_mark(repo, marks, points)
    fresh = read_landed_range(repo, points, start)
    held = {c["sha"] for c in fresh}
    again = [] if settled else list(dict.fromkeys(row[0] for row in rows))
    landing = derive_landing(repo, points, again + list(held))
    again = [sha for sha in again if sha in landing]
    commits = read_listed_commits(repo, [sha for sha in again if sha not in held]) + fresh
    violations, over, _n = check_commit_rules(repo, rules, commits, id_map, landed=True)
    found = render_debt_findings(violations, over)
    kept = [row[3] for row in rows] if settled else [f"{sha}\t{landing[sha]}\t{found[sha]}" for sha in again if sha in found]
    filed = {line.split("\t", 1)[0] for line in kept}
    added = [f"{c['sha']}\t{landing[c['sha']]}\t{found[c['sha']]}" for c in fresh if c["sha"] in found and c["sha"] not in filed]
    body = "\n".join([DEBT_HEADER, f"{DEBT_MARK}\t{point}", *kept, *added, ""]).encode("utf-8")
    at = repo / path
    moved = not at.is_file() or at.read_bytes() != body
    if moved:
        at.parent.mkdir(parents=True, exist_ok=True)
        at.write_bytes(body)
    print(f"{SAY}: debt · {path} {'written' if moved else 'unchanged'} · {len(kept) + len(added)} row(s), {len(added)} "
          f"new · judged through {point[:8]}")
    return 0


def check_debt_file(repo) -> int:
    """`--debt-check`: exit 1 naming each line of the working tree's debt file that is no landed violation, or a mark
    that is missing, doubled or not landed (TOOL-aLapsedWaiver-3 S5). A row that the copy at a landed point holds
    is not judged. An absent file, a missing row and an older mark exit 0: a later landing files them. The range that
    the write would judge is read first, whatever the file holds, so a cut log is a Refusal here as it is there. The
    last line names what ends the refusal: the write, and with several landed points the merge that must come first."""
    rules, id_map, points = read_debt_state(repo)
    if rules is None:
        print(f"{SAY}: debt · nothing checked: {points}")
        return 0
    path = derive_debt_path(rules)
    marks, rows, bad = parse_debt_file(read_debt_copy(repo, path))
    read_landed_range(repo, points, derive_valid_mark(repo, marks, points))
    if not (repo / path).is_file():
        print(f"{SAY}: debt · no {path}; a later landing writes it")
        return 0
    wrong = [(line, "it does not parse") for line in bad]
    if not marks:
        wrong.append((DEBT_MARK, "the file holds no mark line"))
    for n, mark in enumerate(marks):
        if n:
            wrong.append((f"{DEBT_MARK}\t{mark}", "the file holds more than one mark line"))
        elif not check_ancestor(repo, mark, *points):
            wrong.append((f"{DEBT_MARK}\t{mark}", f"it names no commit that has landed, up to {render_points(points)}"))
    settled = {row[3] for point in points for row in parse_debt_file(read_debt_copy(repo, path, point))[1]}
    new = [row for row in rows if row[3] not in settled]
    landing = derive_landing(repo, points, [row[0] for row in new])
    commits = read_listed_commits(repo, list(landing))
    violations, over, _n = check_commit_rules(repo, rules, commits, id_map, landed=True)
    found = render_debt_findings(violations, over)
    for sha, brought, finding, line in new:
        if sha not in landing:
            wrong.append((line, "its commit has not landed"))
        elif brought != landing[sha] and not (check_ancestor(repo, brought, *points) and check_ancestor(repo, sha, brought)):
            wrong.append((line, "its landing has not landed, or does not hold the commit"))
        elif found.get(sha) != finding:
            wrong.append((line, f"today's rules say of that commit: {found.get(sha, 'it breaks none')}"))
    if not wrong:
        print(f"{SAY}: debt · {path} · {len(rows)} row(s), {len(new)} judged · clean")
        return 0
    print(f"{SAY} FAILED — {path} holds a line that is no landed violation:")
    for line, why in wrong:
        print(f"  {line[:200]} — {why}")
    write = f"write the file again with `python {render_kit_path(repo, 'routed_commits.py')} --debt-write`"
    if len(points) > 1:
        ref = resolve_landed_tip(repo)[1]       # merged into HEAD, its tip is the one landed point
        write = f"HEAD and {ref} merged each other, so run `git merge {ref}` first, and once that merge is committed {write}"
    print(f"{SAY}: {write}")
    return 1


def load_named_specs(repo, rules: dict, commits: list, rev: str = "HEAD", index=None) -> dict:
    """The id map for the ids that `commits` name, read by `load_spec_paths` at `rev` from the `spec/` folders of
    those builds alone, since a unit's spec lies in its own build's folder (TOOL-aLapsedWaiver-2 S1). An empty `rev`
    reads the index, `index` where given. An id whose spec lies elsewhere reads as undefined."""
    ids = [i for c in commits for i in derive_attribution(c, "union", rules["id_re"])]
    builds = f"{rules['memory_root']}/builds"
    homes = sorted({f"{builds}/{i.split('-')[1]}/spec" for i in ids})
    if not homes:
        return {}
    if len(homes) > SPEC_HOMES_BOUND:
        homes = [builds]                        # more specs than are named, and the same answer for each id
    raw = (run_git(repo, "ls-tree", "-r", "-z", "--name-only", rev, "--", *homes) if rev else
           run_git(repo, "ls-files", "-z", "--", *(f":(literal){h}" for h in homes), index=index))
    near = [p for p in raw.decode("utf-8", "replace").split("\0") if p]
    return load_spec_paths(repo, near, rules["memory_root"], rules["families"], rev=rev, index=index)[0]


def resolve_landed_tip(repo) -> tuple:
    """`(sha, ref, reason)`: the commit that everything landed is reachable from, the ref it was read from, and why
    that is not the remote's own ref (TOOL-aLapsedWaiver-2, "What has landed"). The remote and its branch are the
    ladder's, `row_grammar.resolve_remote`. Four outcomes: the remote's ref, no reason; the local default branch
    of a clone with no remote, no reason; that branch where the clone holds no ref for the remote's, the reason
    naming the cause and the command that ends it; and two empty strings and a reason where no tip can be told.
    A remote's `main` is never guessed: with no `HEAD` of the remote a stale one would pass for its tip."""
    import deviation_join  # noqa: E402  a sibling, loaded only here: its one environment holder
    import row_grammar  # noqa: E402  the kit's copy of the remote ladder

    def read_tip(ref) -> str:
        return (run_git(repo, "rev-parse", "--verify", "--quiet", ref + "^{commit}", may_fail=True) or b"").decode("ascii").strip()

    with deviation_join.set_env_aside(GIT_ENV_LEAKS):
        remote, branch, _observed, refusal = row_grammar.resolve_remote(repo)
    branch = branch.strip()
    if remote and branch:
        ref = f"refs/remotes/{remote}/{branch}"
        sha = read_tip(ref)
        if sha:
            return sha, ref, ""
        reason = (f"this clone holds no {ref}; run `git remote set-branches --add {remote} {branch}`, then "
                  f"`git fetch {remote}`")
    elif remote:
        reason = (f"this clone does not know the default branch of {remote}; run "
                  f"`git fetch {remote} '+refs/heads/*:refs/remotes/{remote}/*'`, then `git remote set-head {remote} -a`")
    else:
        reason = refusal
    # A landing declaration the ladder refuses never falls back to main, which it says is the wrong branch
    # (TOOL-aNamedLanding-1).
    guess = "" if refusal.startswith(".governance/landing-branch at ") else "main"
    local = branch or (os.environ.get("GOV_DEFAULT_BRANCH") or "").strip() or guess
    sha = read_tip(f"refs/heads/{local}") if local else ""
    if sha:
        return sha, f"refs/heads/{local}", reason
    return "", "", reason or (f"this clone has no remote and no local branch {local}; run "
                              f"`export GOV_DEFAULT_BRANCH=<branch>`")


def read_listed_commits(repo, shas: list) -> list:
    """The records of the commits `shas` lists, in order, at most LOG_BATCH_BOUND to one log call. A log that
    answers fewer is a Refusal."""
    got = []
    for at in range(0, len(shas), LOG_BATCH_BOUND):
        got += read_routed_commits(repo, ["--no-walk=unsorted", *shas[at:at + LOG_BATCH_BOUND]])
    if len(got) != len(shas):
        raise Refusal(f"the log pass parsed {len(got)} of {len(shas)} listed commit(s); a truncated stream is not a clean one")
    return got


def render_rule_findings(repo, commits: list, violations: list, over: dict, remedy: bool = True) -> list:
    """The lines under a refusal of listed commits: one for each finding, then, with `remedy`, the way out of each
    kind."""
    lines = [f"  {c['sha'][:8]} {c['subject']} — {' '.join(ids) or 'no unit id'} — {why}" for c, ids, why in violations]
    lines += [f"  {c['sha'][:8]} {c['subject']} — {found}" for c in commits for found in over.get(c["sha"], [])]
    if not remedy:
        return lines
    return lines + ([render_unit_remedy(repo)] if violations else []) + ([render_limits_remedy(repo)] if over else [])


def check_merge_commits(repo, heads: list) -> int:
    """Grade the commits a pending merge of `heads` brings in that have not landed, at the commit-msg hook
    (TOOL-aLapsedWaiver-2 S4): exit 0 none breaks a rule, 1 one does, 2 no landed tip can be told. The merge's own
    content is not graded, as the leg does not grade it."""
    rules = read_commit_rules(repo)
    tip, ref, reason = resolve_landed_tip(repo)
    if not tip:
        print(f"{SAY}: merge · what has landed cannot be told: {reason}")
        return 2
    shas = run_git(repo, "rev-list", "--no-merges", *heads, "^HEAD", f"^{tip}").decode("ascii").split()
    print(f"{SAY}: merge · {len(shas)} commit(s) not on {ref}{f' · {reason}' if reason else ''}")
    commits = read_listed_commits(repo, shas)
    id_map = load_named_specs(repo, rules, commits, rev="", index=resolve_hook_index(repo))
    violations, over, _counts = check_commit_rules(repo, rules, commits, id_map, landed=False)
    for _on, why in rules["lane"]:
        if why:
            print(f"{SAY}: {why}")
    if not violations and not over:
        return 0
    print(f"{SAY} FAILED — a commit that is not on {ref} breaks a rule:")
    print("\n".join(render_rule_findings(repo, commits, violations, over)))
    print(f"{SAY}: this merge was not made. Leave it with `git merge --abort`, change the commit on its branch, "
          f"and merge again")
    return 1


def check_published_commits(repo, rev: str, names: list) -> int:
    """`--grade-commits <rev>`: grade the commits `names` lists, which a push of `rev` publishes for the first time
    (TOOL-aLapsedWaiver-2 S5): exit 0 none breaks a rule, 1 one does. Exit 2 is a check that is not armed here. A
    Refusal after that, a name of no commit or a log that does not read, exits 3: one commit that cannot be read
    leaves every other of the list ungraded, and a published one is never listed again."""
    rules = read_commit_rules(repo)
    try:
        return check_listed_commits(repo, rules, rev, names)
    except Refusal as exc:
        exc.code = 3
        raise


def check_listed_commits(repo, rules: dict, rev: str, names: list) -> int:
    """`check_published_commits` once the rules are read: exit 0 or 1, or a Refusal. The list is the caller's and is
    graded as it stands. Only where the local default branch says what has landed are the commits it holds left out,
    and their count and that ref are printed. Where no tip can be told every commit is graded, and a red fix
    whatever the lane key says, since old history is then in the list."""
    end = run_git(repo, "rev-parse", "--verify", "--quiet", "--end-of-options", rev + "^{commit}", may_fail=True)
    if not end:
        raise Refusal(f"--grade-commits {rev} names no commit in this clone")
    end = end.decode("ascii").strip()
    asked = "".join(f"{n}^{{commit}}\n" for n in names).encode("utf-8")
    said = run_git(repo, "cat-file", "--batch-check", stdin=asked).decode("utf-8", "replace").split("\n") if names else []
    shas = []
    for name, answer in zip(names, said):
        words = answer.split()
        if len(words) != 3 or words[1] != "commit":
            raise Refusal(f"--grade-commits was handed {name}, which names no commit in this clone")
        shas.append(words[0])
    shas = list(dict.fromkeys(shas))
    tip, ref, reason = resolve_landed_tip(repo)
    left = ""
    if ref.startswith("refs/heads/"):
        new = set(run_git(repo, "rev-list", end, f"^{tip}").decode("ascii").split())
        kept = [s for s in shas if s in new]
        left = f" · {len(shas) - len(kept)} left out, on {ref}{f' · {reason}' if reason else ''}"
        shas = kept
    commits = read_listed_commits(repo, shas)
    id_map = load_named_specs(repo, rules, commits, rev=end)
    violations, over, _counts = check_commit_rules(repo, rules, commits, id_map, landed=not tip)
    print(f"{SAY}: push · {len(shas)} commit(s) graded{left}")
    for _on, why in rules["lane"]:
        if why:
            print(f"{SAY}: {why}")
    if not violations and not over:
        return 0
    print(f"{SAY} FAILED — a listed commit breaks a rule:")
    print("\n".join(render_rule_findings(repo, commits, violations, over)))
    if not tip:
        print(f"{SAY}: every listed commit was graded, since what has landed cannot be told: {reason}")
    print(f"{SAY}: change the commit on its branch with `git rebase`, and push again")
    return 1


def resolve_hook_index(repo):
    """The index a hook was handed, as an absolute path, or None for the repository's own: git starts a hook at
    the repository top, so a relative name is relative to `repo`."""
    index = os.environ.get("GIT_INDEX_FILE") or None
    return str(pathlib.Path(repo) / index) if index and not os.path.isabs(index) else index


def check_commit_message(repo, path: str) -> int:
    """`--red-fix-message <file>`: what the commit-msg hook asks of every commit (TOOL-aLapsedWaiver-2 S2 S3 S4).

    With a merge pending, `check_merge_commits` answers. Else the commit this one would be is made, held by no ref:
    the index's tree, HEAD as its parent and the message. Git strips comment lines after an editor and keeps
    them under `-m` and `-F`, and no hook is told which, so where the two differ there are two such commits, and only
    both failing refuses. Exit 0 no finding, 1 a finding, 2 a Refusal. A conf that declares no product path, and
    a commit that changes none and carries no `Red-fix:` trailer, print nothing.
    Where HEAD is a merge, a message with no `Red-fix:` trailer that keeps HEAD's subject is read as an amend of that
    merge, which no rule grades, and passes with one line. Under another subject it is refused with the way out.
    WHAT IT DOES NOT CHECK: an amend against the commit it replaces, since no hook is told of one."""
    if not (repo / ".memory-tree.conf").is_file():
        return 0
    conf = load_conf(repo)
    if not all((conf.get(k) or "").strip() for k in ("ROUTED_PATHS", "ROUTED_COMMIT_CUTOFF")):
        return 0
    pending = repo / run_git(repo, "rev-parse", "--git-path", "MERGE_HEAD").decode("utf-8").strip()
    if pending.is_file():
        return check_merge_commits(repo, pending.read_text(encoding="ascii").split())
    index = resolve_hook_index(repo)
    try:
        raw = pathlib.Path(path).read_bytes()
    except OSError as exc:
        raise Refusal(f"--red-fix-message {path} does not read: {exc}") from None
    raw = SCISSORS_RE.split(raw, maxsplit=1)[0]
    rules = read_commit_rules(repo)
    entries = rules["entries"]
    staged = run_git(repo, "diff", "--cached", "--name-only", "--no-renames", "-z", index=index)
    said = run_git(repo, "interpret-trailers", "--parse", stdin=raw).decode("utf-8", "replace")
    if (not any(test_routed_path(p, entries) for p in staged.decode("utf-8", "replace").split("\0"))
            and not re.search(rf"(?im)^{RED_FIX_TRAILER}[ \t]*:[ \t]*\S", said)):
        return 0
    tree = run_git(repo, "write-tree", index=index).decode("ascii").strip()
    texts = dict.fromkeys(run_git(repo, "stripspace", *flag, stdin=raw) for flag in (["--strip-comments"], []))

    def check_text(text) -> tuple:
        """`(findings, the lines to print, its record)` of the commit that `text` would make."""
        # Its identity is typed, so a clone that names none is graded too.
        made = run_git(repo, "-c", "user.name=gov", "-c", "user.email=gov@invalid", "commit-tree", tree, "-p", "HEAD",
                       stdin=text).decode("ascii").strip()
        c = read_listed_commits(repo, [made])[0]
        id_map = load_named_specs(repo, rules, [c], rev="", index=index)
        ids = derive_attribution(c, "union", rules["id_re"])
        named = any(i in id_map for i in ids)
        if c["red_fix"] and not named:
            # TOOL-dEarlyVerdict-10 S4: no hook is told an amend, so a message-only amend of a red fix is graded by
            # the paths HEAD's own change wrote.
            c["paths"] = c["paths"] + list(read_head_change(repo)[1])
        violations, over, counts = check_commit_rules(repo, rules, [c], id_map, landed=False)
        out = [f"{SAY}: {why}" for _on, why in rules["lane"] if why]
        if c["red_fix"] and ids and (named or all(on for on, _why in rules["lane"])):
            out.append(f"{SAY}: red-fix message · names {' '.join(ids)}, " + (
                "so its trailer is not read, as the RANGE half reads it" if named else
                "which no spec defines, so its trailer is read"))
        if c["red_fix"] and not named and not any(test_routed_path(p, entries) for p in c["paths"]):
            out.append(f"{SAY}: red-fix message · neither the index nor HEAD's own change writes a path under "
                       f"ROUTED_PATHS, so its trailer is not graded")
        if counts["red_fix"]:
            out.append(f"{SAY}: red-fix message · {len(c['red_fix'])} value(s), each a leg of {rules['manifest']} in the index")
        found = [f"{SAY} FAILED — this {RED_FIX_TRAILER} commit is outside the inline lane's limits: {f}"
                 for f in over.get(made, [])]
        if found:
            found += [f"{SAY}: the limits read what this commit adds to HEAD; to make an earlier commit smaller, "
                      f"run `git reset --soft HEAD~1` and commit again", render_limits_remedy(repo)]
        found += [f"{SAY} FAILED — this commit changes a path under ROUTED_PATHS: {' '.join(ids) or 'no unit id'} — {why}"
                  for _c, _ids, why in violations]
        if violations and not over:             # the way out of a limit names the unit already
            found.append(render_unit_remedy(repo))
        return found, out + found, c

    first, records = None, []
    for text in texts:
        found, lines, c = check_text(text)
        if not found:
            print("\n".join(lines + [f"{SAY}: this commit holds every rule as a new commit on HEAD; an amend is judged "
                                     f"at the push"]))
            return 0
        first = first or lines
        records.append(c)
    head = read_routed_commits(repo, ["-1", "HEAD"])[0]
    if len(head["parents"]) >= 2 and not any(c["red_fix"] for c in records):
        if any(c["subject"] == head["subject"] for c in records):
            print(f"{SAY}: HEAD is a merge and this message keeps its subject, so this is read as an amend of that "
                  f"merge, which no rule grades; a new commit is judged at the push")
            return 0
        first.append(f"{SAY}: HEAD is a merge. To amend it and change its subject, run `git commit --amend --no-edit` "
                     f"first, then `git commit --amend` for the message alone")
    print("\n".join(first))
    return 1


def check_deviation_join(repo, conf, read) -> tuple:
    """`(lines, findings)` of the deviation join (TOOL-dTrueNorth-4 S7), hosted over the populations this
    leg read: `read` is `[(mode, label, commits)]`, its WHOLE list among them, so the join reads history once.

    Its RANGE half asks whether each member departing in the pushed range has its record in that
    commit's tree; its WHOLE half joins every member at HEAD and grades every approver. It runs the
    chain's values, `report` and `author-recorded`, so a chain member lists and never moves the exit.
    `findings` counts the WHOLE half's members of a build opened on or after `DEVIATION_BUILDS_CUTOFF`
    that no record joins, which the caller folds into its exit (TOOL-dFreeFlow-2 S6). Its states are
    the key rule's, `design_lib.read_design_keys` (TOOL-dTrueNorth-16 S5): OFF when all four DESIGN_*
    keys are blank, one line and no git call, so a tree declaring no design keeps this leg's constant
    spawn count. ARMED, its spawns grow with the chain-build specs' revisions. A partial key set, and a
    declared design it cannot measure, its pin unreadable among them, is a Refusal, exit 2, as an
    unarmed conf is here.
    """
    import deviation_join  # noqa: E402  the join's core, a sibling loaded only here
    try:
        armed, why = deviation_join.read_join_state(repo, conf)
        if not armed:
            return [f"{SAY}: deviation join off — {why}"], 0
        lines, found = deviation_join.read_host_lines(repo, conf, read)
        return [f"{SAY}: {ln}" for ln in lines], found
    except deviation_join.Unmeasured as exc:
        raise Refusal(f"the deviation join is armed and measures nothing: {exc}") from None


def read_newest_unit(repo, rev_range: str, path: str | None = None) -> str:
    """The first id, walking the non-merge commits of `rev_range` newest first, that a spec at HEAD
    defines, by the union reading; '' when none does. The attended lander's mint names this unit (S11),
    so an unspecced id or a merge's id would name one the leg cannot grade (TOOL-aRoutedQuill-12 S2).
    `path` limits the walk to the commits touching it, `git log ... <range> -- <path>`, read as a
    literal pathspec: the runner's size-warning attribution (TOOL-dWitnessedBar-29 S4, S5)."""
    repo = pathlib.Path(repo)
    specs = load_unit_specs(repo)
    if specs is None:
        return ""
    return read_path_unit(repo, rev_range, path, *specs)


def load_unit_specs(repo):
    """`(id_map, id_re)` for the tree at HEAD, or None where the conf declares no family: the half of
    `read_newest_unit` every path shares, the conf, the families, the `ls-tree` and the spec map
    (TOOL-dLeanLanding-2 S1). A conf that does not read is a Refusal, as `load_conf` raises it."""
    repo = pathlib.Path(repo)
    conf = load_conf(repo)
    families = extract_families(conf)
    if not families:
        return None
    memory_root = (conf.get("MEMORY_ROOT") or "memory").strip().strip("/")
    tracked = [p for p in run_git(repo, "ls-tree", "-r", "-z", "--name-only", "HEAD").decode("utf-8", "replace").split("\0") if p]
    id_map, _ = load_spec_paths(repo, tracked, memory_root, families)
    return id_map, build_id_re(families)


def read_newest_units(repo, rev_range: str, paths) -> list:
    """One answer per entry of `paths`, in order: a unit id, '' for none, or the exception that path's
    walk raised (TOOL-dLeanLanding-2 S1, S2). The shared load runs once, and its Refusal is raised from
    the call; each path is then walked by `read_path_unit`, today's argv, under
    `min(deviation_join.PICKAXE_JOBS_MAX, the host's CPUs)` workers, the kit's one bound on its concurrent
    logs. A worker's exception is that path's answer alone, so one bad path spoils no other: the
    deviation join's pool surfaces the first from the whole call, which is why it is not reused."""
    repo = pathlib.Path(repo)
    paths = list(paths)
    specs = load_unit_specs(repo)
    if specs is None:
        return ["" for _ in paths]
    if not paths:
        return []
    import concurrent.futures
    import deviation_join  # a sibling, loaded only here, for its pool bound
    with concurrent.futures.ThreadPoolExecutor(min(deviation_join.PICKAXE_JOBS_MAX, os.cpu_count() or 1)) as pool:
        walks = [pool.submit(read_path_unit, repo, rev_range, p, *specs) for p in paths]
        return [w.exception() or w.result() for w in walks]


def read_path_unit(repo, rev_range: str, path, id_map, id_re) -> str:
    """The first id a spec defines, walking the non-merge commits of `rev_range` touching `path` newest
    first, every commit where `path` is None; '' when none does. A log that cannot be read is a
    Refusal, as `read_newest_unit` raised it before its split (TOOL-dLeanLanding-2 S1)."""
    try:
        # The path rides after its own `--`; the reader's trailing `--` is then one more literal
        # pathspec, `--`, which names no file.
        revs = ["--no-merges", rev_range] + (["--", f":(literal){path}"] if path else [])
        commits = read_commits(repo, revs, ("Pass",), run=lambda at, argv: run_git(at, *argv))
    except (LookupError, ValueError) as exc:
        raise Refusal(f"the commit log cannot be read: {exc}") from None
    for c in commits:
        for uid in derive_attribution(c, "union", id_re):
            if uid in id_map:
                return uid
    return ""


#: TOOL-dDeclaredLoop-37 S5: the two spellings of a consumer's own trailer parse, each a case-insensitive
#: extended pattern (TOOL-dDeclaredLoop-67 S54) split inside its literal, so the probe never reads this line
#: as a hit. S19 cuts the REGION of the reader's inline block, from its opening marker line to its closing
#: one, never the carrier file: the same spelling below the closing marker, or in a carrier holding no
#: block, is graded like any other line. A comment line is cut wherever it sits.
TRAILER_PARSE_NEEDLES = ("trailers:[^)]*key=" "pass", "interpret-trailers " "--parse")
#: The inline block whose region the scan cuts, by its marker lines.
TRAILER_BLOCK = "commit_trailers_py"


def read_marker_ranges(text: str, block: str = TRAILER_BLOCK) -> list:
    """`[(first, last)]`, the 1-based line numbers of each `# >>> <block>` line and the `# <<< <block>`
    line closing it in `text`, both included; a region left open runs to the last line."""
    ranges, start = [], None
    lines = text.split("\n")
    for n, line in enumerate(lines, 1):
        bare = line.strip()
        if start is None and bare.startswith("# >>> " + block):
            start = n
        elif start is not None and bare.startswith("# <<< " + block):
            ranges.append((start, n))
            start = None
    if start is not None:
        ranges.append((start, len(lines)))
    return ranges


def check_trailer_parses(root, rev=None) -> list:
    """Every code line under `root` that spells its own trailer parse, as `<path>:<line>` relative to
    `root`: ONE `git grep -n -z -i -E` for the two patterns, run in `root`, over its tracked files, or
    over the tree of `rev` when given, less `*.test.sh`. A hit inside a reader block's marker region,
    or on a line whose first non-blank characters are `#` or `//`, is cut, each hit's file read once
    at the same revision, or from the working tree. [] where git greps and finds none; Refusal where
    git cannot grep `root` or read a hit's file at `rev`.

    It does not read a parse spelled another way, a key other than `Pass`, or an untracked file."""
    argv = ["grep", "-n", "-z", "-i", "-E"]
    for needle in TRAILER_PARSE_NEEDLES:
        argv += ["-e", needle]
    argv += ([rev] if rev else []) + ["--", ".", ":!*.test.sh"]
    try:
        out = run_git(root, *argv)
    except Refusal as exc:
        # git grep exits 1 for no match; any other failure is git unable to grep, never an empty answer.
        if exc.status == 1 and not exc.out.strip():
            return []
        raise
    hits, texts = [], {}
    for line in out.decode("utf-8", "replace").split("\n"):
        if not line:
            continue
        path, num = line.split("\0")[:2]
        path = path[len(rev) + 1:] if rev else path
        if path not in texts:
            raw = run_git(root, "show", f"{rev}:{path}") if rev else (pathlib.Path(root) / path).read_bytes()
            text = raw.decode("utf-8", "replace").replace("\r\n", "\n")
            texts[path] = (text.split("\n"), read_marker_ranges(text))
        lines, ranges = texts[path]
        n = int(num)
        code = lines[n - 1].lstrip() if n <= len(lines) else ""
        if code.startswith(("#", "//")) or any(a <= n <= b for a, b in ranges):
            continue
        hits.append(f"{path}:{num}")
    return hits


def check_lf_lines(out: bytes, shas: list) -> list:
    """TOOL-dDeclaredLoop-58 S2: the findings of a `tokens` run's bytes `out` against `shas`, the
    commits git lists for the same revisions; [] when clean. Each non-empty line must open with the
    next sha and a space, none missing or extra, before a CR is looked for, so an empty or short
    output is named as such and never passes on nothing. An empty `shas` is a finding of its own.

    It splits on LF alone, so a CR stays on its line and is named by the CR read, not the match."""
    if not shas:
        return ["no commit to compare against: git listed no sha"]
    lines = [line for line in out.split(b"\n") if line]
    if ([line[:40].decode("ascii", "replace") for line in lines] != list(shas)
            or any(line[40:41] != b" " for line in lines)):
        return [f"{len(lines)} sha-led lines read, {len(shas)} expected: "
                f"read {[line[:41].decode('ascii', 'replace') for line in lines]!r}, git lists {list(shas)!r}"]
    return ["a CR reached the output"] if b"\r" in out else []


# ------------------------------------------------------------------------------------- self-test
BASE_EPOCH = 1767225600      # 2026-01-01, after every fixture cutoff
OLD_EPOCH = 959817600        # 2000-06-01, before the fixture cutoff 2001-01-01
SPEC1 = "memory/builds/tFix/spec/2026-01-01-spec-TOOL-tFix-1.md"
SPEC2 = "memory/builds/tFix/spec/2026-01-01-spec-TOOL-tFix-2.md"


def build_fixture(root: pathlib.Path, name: str, commits: list, branch: str = "main") -> tuple:
    """A scratch repository from ONE `git fast-import`: `(repo, [sha per commit])`, its one branch `branch`.

    Each commit is `{msg, files: {path: text | bytes | None}, date?, parent?, merge?, exec?}`, parents
    named by their 1-based position; a commit's first parent defaults to the one before it. A path
    `exec` lists is written at mode 100755, every other at 100644."""
    repo = root / name
    repo.mkdir()
    run_git(repo, "init", "-q", "--template=")      # no template seeds node state (TOOL-dTrueNorth-32 S7)
    (repo / ".git" / "HEAD").write_bytes(b"ref: refs/heads/%s\n" % branch.encode("ascii"))
    out = bytearray()
    for n, c in enumerate(commits, 1):
        when = c.get("date", BASE_EPOCH + n * 60)
        msg = c["msg"].encode("utf-8")
        out += b"commit refs/heads/%s\nmark :%d\n" % (branch.encode("ascii"), n)
        out += b"author T <t@e> %d +0000\ncommitter T <t@e> %d +0000\n" % (when, when)
        out += b"data %d\n%s\n" % (len(msg), msg)
        parent = c.get("parent", n - 1)
        if parent:
            out += b"from :%d\n" % parent
        for m in c.get("merge", []):
            out += b"merge :%d\n" % m
        for path, text in c.get("files", {}).items():
            if text is None:
                out += b"D %s\n" % path.encode("utf-8")
            else:
                body = text if isinstance(text, bytes) else text.encode("utf-8")
                mode = b"100755" if path in c.get("exec", []) else b"100644"
                out += b"M %s inline %s\ndata %d\n%s\n" % (mode, path.encode("utf-8"), len(body), body)
    marks = repo / ".git" / "fixture-marks"
    run_git(repo, "fast-import", "--quiet", f"--export-marks={marks.as_posix()}", stdin=bytes(out))
    by_mark = dict(line.split(" ", 1) for line in marks.read_text(encoding="utf-8").split("\n") if line)
    return repo, [by_mark[f":{n}"].strip() for n in range(1, len(commits) + 1)]


def set_fixture_conf(repo: pathlib.Path, **keys) -> None:
    """Write the fixture's conf: the defaults, overridden by `keys`."""
    conf = {"MEMORY_ROOT": "memory", "ROUTED_PATHS": "src/", "ROUTED_COMMIT_CUTOFF": "2001-01-01",
            "FAMILIES": "tooling:TOOL"}
    conf.update(keys)
    (repo / ".memory-tree.conf").write_bytes("".join(f'{k}="{v}"\n' for k, v in conf.items()).encode("utf-8"))


def run_selftest() -> int:
    """The arms, each over a scratch repository. Exit 0 all held, 1 any failed."""
    import deviation_join  # noqa: E402  a sibling: its one environment holder, and its plants below
    failed = []

    def print_arm(ok: bool, what: str, detail: str = "") -> None:
        print(f"  {'ok  ' if ok else 'FAIL'} — {what}" + ("" if ok else f"\n{detail}"))
        if not ok:
            failed.append(what)

    def run_check(repo, env=None, **gov) -> tuple:
        """The leg over `repo` with `env` for its base and `gov` alone for the keys of the remote ladder. Without `gov`
        the default branch is one the fixture lacks, so no landed tip can be told and all of HEAD blocks."""
        try:
            with deviation_join.set_env_aside(("GOV_REMOTE", "GOV_DEFAULT_BRANCH"), **(gov or {"GOV_DEFAULT_BRANCH": "none"})):
                rc, lines = check_routed_commits(repo, env or {})
        except Refusal as exc:
            return 2, f"{SAY} REFUSED — {exc}"
        return rc, "\n".join(lines)

    root = pathlib.Path(tempfile.mkdtemp(prefix="rc-"))
    # TOOL-dQuietDisk-4 S7: every arm runs the store off, so each keeps the one log pass and its spawn
    # count; the record-store arm alone restores the real resolver.
    real_store = globals()["resolve_store"]
    globals()["resolve_store"] = lambda _repo, leg, _paths: HistoryStore(None, leg, "", "", False)
    try:
        # ---- AC1 AC2 AC3: one history, graded whole and by range
        repo, s = build_fixture(root, "main", [
            {"msg": "init", "files": {"README.md": "x\n"}},
            {"msg": "spec TOOL-tFix-1", "files": {SPEC1: "# TOOL-tFix-1 — one\n"}},
            {"msg": "TOOL-tFix-1: code", "files": {"src/a.txt": "a\n"}},
            {"msg": "TOOL-tFix-2: code with its spec", "files": {SPEC2: "# TOOL-tFix-2 — two\n", "src/b.txt": "b\n"}},
            {"msg": "chore: no id", "files": {"src/c.txt": "c\n"}},
            {"msg": "chore: trailer none\n\nPass: none", "files": {"src/d.txt": "d\n"}},
            {"msg": "chore: trailer names it\n\nPass: TOOL-tFix-1", "files": {"src/e.txt": "e\n"}},
            {"msg": "TOOL-tFix-1: subject, trailer none\n\nPass: none", "files": {"src/f.txt": "f\n"}},
            {"msg": "docs only", "files": {"README.md": "y\n"}},
        ])
        set_fixture_conf(repo)
        rc, out = run_check(repo)
        red = {sha[:8] for sha in s if f"  {sha[:8]} " in out}
        print_arm(rc == 1 and s[3][:8] in red and SPEC2 in out and f"first parent {s[2][:8]}" in out and s[2][:8] not in red,
            "AC1 a spec landed with its code reds naming the commit, the spec and the parent; one landed earlier passes", out)
        print_arm(red == {s[3][:8], s[4][:8], s[5][:8]} and out.count("no unit id") == 2,
            "AC2 no id and `Pass: none` alone red `no unit id`; a trailer id passes; `Pass: none` keeps the subject's id", out)
        print_arm(out.startswith(f"{SAY}: UNLANDED, all of HEAD · ") and "what has landed cannot be told: " in out
            and "graded 6" in out and "3 not routed" in out and "LANDED on" not in out,
            "AC3 no base and no landed tip grade the whole history, with the reason", out)
        rc, out = run_check(repo, {"GATE_PUSH_BASE": s[4]})
        print_arm(rc == 1 and out.startswith(f"{SAY}: RANGE {s[4][:8]}..") and f"  {s[5][:8]} " in out
            and f"  {s[3][:8]} " not in out and f"  {s[4][:8]} " not in out and "what has landed cannot be told: " in out,
            "AC3 a resolvable base reads RANGE: a violation after it reds, one before it does not", out)
        rc, out = run_check(repo, {"GATE_PUSH_BASE": "0" * 40})
        print_arm(rc == 1 and "all zeros" in out and f"  {s[3][:8]} " in out,
            "AC3 an all-zeros base reads as none, and says so", out)
        rc, out = run_check(repo, {"GATE_PUSH_BASE": "0123456789abcdef0123456789abcdef01234567"})
        print_arm(rc == 1 and "names no commit" in out and f"  {s[3][:8]} " in out,
            "AC3 a base naming no commit widens and never narrows", out)

        # ---- AC4 AC9: refusals
        repo, s = build_fixture(root, "refuse", [
            {"msg": "init", "files": {"README.md": "x\n"}},
            {"msg": "spec TOOL-tFix-1", "files": {SPEC1: "# TOOL-tFix-1 — one\n"}},
            {"msg": "TOOL-tFix-1: code", "files": {"src/a.txt": "a\n"}},
        ])
        for keys, needle, what in (
                ({"ROUTED_PATHS": ""}, "ROUTED_PATHS is blank", "ROUTED_PATHS blank"),
                ({"ROUTED_COMMIT_CUTOFF": ""}, "ROUTED_COMMIT_CUTOFF is blank", "the cutoff blank"),
                ({"ROUTED_COMMIT_CUTOFF": "yesterday"}, "'yesterday' is not an ISO date", "a cutoff that is not a date"),
                ({"ROUTED_PATHS": "nothing/"}, "nothing/ names nothing tracked", "an entry naming nothing tracked"),
                ({"ROUTED_PATHS": "../src/"}, "../src/ climbs", "an entry climbing through .."),
                ({"ROUTED_PATHS": "/src/"}, "/src/ is absolute", "an absolute entry"),
                ({"ROUTED_PATHS": "memory/"}, "covers MEMORY_ROOT", "an entry covering MEMORY_ROOT"),
                ({"ROUTED_PATHS": "src/ memory/builds/"}, "memory/builds/ covers MEMORY_ROOT", "an entry under MEMORY_ROOT"),
                ({"FAMILIES": ""}, "the id map is empty: FAMILIES is blank", "AC9 FAMILIES blank"),
                ({"FAMILIES": "tooling:T|X"}, "'T|X' is not letters only", "AC9 a FAMILIES prefix that is not letters")):
            set_fixture_conf(repo, **keys)
            rc, out = run_check(repo)
            print_arm(rc == 2 and needle in out, ("" if what.startswith("AC9") else "AC4 ") + what + " refuses at exit 2", out)
        set_fixture_conf(repo)
        orig = globals()["read_routed_commits"]
        globals()["read_routed_commits"] = lambda *a: orig(*a)[1:]
        try:
            rc, out = run_check(repo)
        finally:
            globals()["read_routed_commits"] = orig
        print_arm(rc == 2 and "parsed 2 commit(s)" in out and "reports 3" in out,
            "AC9 a log stream shorter than rev-list refuses naming both counts", out)
        (repo / ".git" / "shallow").write_bytes(s[0].encode("utf-8") + b"\n")
        rc, out = run_check(repo)
        print_arm(rc == 2 and "fetch-depth: 0" in out, "AC4 a shallow clone refuses naming fetch-depth: 0", out)

        repo, s = build_fixture(root, "deadmap", [
            {"msg": "init", "files": {"README.md": "x\n", "memory/builds/tFix/spec/x.md": "# Not an id\n"}},
            {"msg": "TOOL-tFix-1: code", "files": {"src/a.txt": "a\n"}},
        ])
        set_fixture_conf(repo)
        rc, out = run_check(repo)
        print_arm(rc == 2 and "the id map is empty: 1 spec file(s)" in out, "AC9 spec files defining no id refuse", out)

        # ---- AC5: nothing graded still says what it saw
        repo, s = build_fixture(root, "zero", [
            {"msg": "old", "files": {"src/a.txt": "a\n"}, "date": OLD_EPOCH},
            {"msg": "docs", "files": {"README.md": "x\n"}},
            {"msg": "docs again", "files": {"README.md": "y\n"}},
        ])
        set_fixture_conf(repo)
        rc, out = run_check(repo)
        print_arm(rc == 0 and "graded 0 — the range holds 3 commit(s)" in out and "ROUTED_PATHS src/" in out,
            "AC5 a range with no graded commit prints graded 0, its commit count and ROUTED_PATHS", out)
        # TOOL-dTrueNorth-4 AC12: a conf declaring no design key prints ONE join-off line naming the keys,
        # and the exit is the leg's own; the spawn arm below holds that it reads no history.
        print_arm(rc == 0 and out.count(f"{SAY}: deviation join off — ") == 1
            and "DESIGN_RECORD, DESIGN_BASELINE, DESIGN_VIEW, DESIGN_NODES are blank" in out,
            "TOOL-dTrueNorth-4 AC12 the deviation join is off with the design keys blank, in one line", out)

        # ---- AC6: the spawn count does not grow with the commits
        counts = []
        for n in (3, 30):
            repo, s = build_fixture(root, f"spawn{n}", [{"msg": "spec TOOL-tFix-1", "files": {SPEC1: "# TOOL-tFix-1 — one\n"}}]
                                    + [{"msg": f"TOOL-tFix-1: step {k}", "files": {f"src/{k}.txt": f"{k}\n"}} for k in range(n)])
            set_fixture_conf(repo)
            before = GIT_SPAWNS[0]
            rc, out = run_check(repo)
            counts.append((GIT_SPAWNS[0] - before, rc, f"graded {n}" in out))
            before = GIT_SPAWNS[0]
            rc, out = run_check(repo, {"GATE_PUSH_BASE": s[0]})
            counts.append((GIT_SPAWNS[0] - before, rc, f"graded {n}" in out))
        print_arm(counts[0][0] == counts[2][0] and counts[1][0] == counts[3][0] and all(c[1] == 0 and c[2] for c in counts),
            f"AC6 3 and 30 routed commits cost the same git spawns, with a base and without ({counts})", repr(counts))

        # ---- AC7: exempt, merge, and a move out of ROUTED_PATHS
        repo, s = build_fixture(root, "edges", [
            {"msg": "init", "files": {"README.md": "x\n", "src/keep.txt": "k\n"}, "date": OLD_EPOCH},
            {"msg": "old: no id", "files": {"src/old.txt": "o\n"}, "date": OLD_EPOCH + 60},
            {"msg": "spec TOOL-tFix-1", "files": {SPEC1: "# TOOL-tFix-1 — one\n"}},
            {"msg": "side: docs", "files": {"README.md": "side\n"}},
            {"msg": "TOOL-tFix-1: main step", "files": {"src/m.txt": "m\n"}, "parent": 3},
            {"msg": "Merge side", "files": {"README.md": "side\n"}, "parent": 5, "merge": [4]},
            {"msg": "move it out", "files": {"src/m.txt": None, "docs/m.txt": "m\n"}},
        ])
        set_fixture_conf(repo)
        rc, out = run_check(repo)
        red = {sha[:8] for sha in s if f"  {sha[:8]} " in out}
        print_arm(rc == 1 and red == {s[6][:8]} and "2 exempt" in out and "1 merge(s)" in out,
            "AC7 a pre-cutoff commit is exempt, a merge is counted, a move out of ROUTED_PATHS reds", out)

        # ---- AC11: the lander's mint names the range's unit, with `Pass: none`
        mint = "mint: kit versions onto upstream/main at 1234abcd"
        for name, subject, want in (("mint", f"{mint} for TOOL-tFix-1", 0), ("bare", mint, 1)):
            repo, s = build_fixture(root, name, [
                {"msg": "init", "files": {"README.md": "x\n"}},
                {"msg": "spec TOOL-tFix-1", "files": {SPEC1: "# TOOL-tFix-1 — one\n"}},
                {"msg": "TOOL-tFix-1: code", "files": {"src/a.txt": "a\n"}},
                {"msg": f"{subject}\n\nPass: none", "files": {"src/VERSION": "2\n"}},
            ])
            set_fixture_conf(repo)
            rc, out = run_check(repo, {"GATE_PUSH_BASE": s[1]})
            if want == 0:
                print_arm(rc == 0 and "RANGE" in out, "AC11 a mint naming the range's unit with `Pass: none` passes in RANGE", out)
            else:
                print_arm(rc == 1 and f"  {s[3][:8]} " in out and "no unit id" in out, "AC11 an id-less mint reds `no unit id`", out)
                newest = read_newest_unit(repo, f"{s[1]}..HEAD")
                print_arm(newest == "TOOL-tFix-1", f"AC11 --newest-unit reads past an id-less commit to the unit (got '{newest}')")
        # ---- TOOL-dEarlyVerdict-8 AC2-AC5: the id-less mint carrying the lander's `Gov-Mint:` trailer is
        # admitted over all of HEAD and over a range, and counted; without it, with another sha8 or a short value, in
        # another subject, naming an unspecced unit, or under the floor keys, it reds.
        import commit_trailers  # noqa: E402  the floor keys, which the floor case's table reads
        sha40 = "1234abcd" + "0" * 32
        lander = {"admitted": f"{mint}\n\nPass: none\nGov-Mint: {sha40}",
                  "no trailer": f"{mint}\n\nPass: none",
                  "another sha8": f"{mint}\n\nPass: none\nGov-Mint: {'abcd1234' + '0' * 32}",
                  "not 40 hex": f"{mint}\n\nPass: none\nGov-Mint: 1234abcd",
                  "another subject": f"chore: versions\n\nPass: none\nGov-Mint: {sha40}",
                  "an unspecced unit": f"{mint}\n\nPass: TOOL-tFix-9\nGov-Mint: {sha40}",
                  # TOOL-dEarlyVerdict-10 S9: the `Pass:` conjunct alone decides these two.
                  "no Pass line": f"{mint}\n\nGov-Mint: {sha40}",
                  "a free-text Pass": f"{mint}\n\nPass: pending\nGov-Mint: {sha40}"}
        got = {}
        for n, (case, msg) in enumerate(lander.items()):
            repo, s = build_fixture(root, f"lander{n}", [
                {"msg": "init", "files": {"README.md": "x\n"}},
                {"msg": "spec TOOL-tFix-1", "files": {SPEC1: "# TOOL-tFix-1 — one\n"}},
                {"msg": "TOOL-tFix-1: code", "files": {"src/a.txt": "a\n"}},
                {"msg": msg, "files": {"src/VERSION": "2\n"}},
            ])
            set_fixture_conf(repo)
            got[case] = (run_check(repo), run_check(repo, {"GATE_PUSH_BASE": s[1]}), s[3][:8])
            if case == "admitted":
                real_table = globals()["read_key_table"]
                globals()["read_key_table"] = lambda: (set(commit_trailers.FLOOR_KEYS), None)
                try:
                    got["under the floor keys"] = (run_check(repo), run_check(repo, {"GATE_PUSH_BASE": s[1]}), s[3][:8])
                finally:
                    globals()["read_key_table"] = real_table
        (w_rc, whole), (r_rc, rng), _ = got["admitted"]
        print_arm(w_rc == 0 and "1 lander mint(s)" in whole.split("\n")[0] and r_rc == 0
            and "1 lander mint(s)" in rng.split("\n")[0] and rng.startswith(f"{SAY}: RANGE"),
            "TOOL-dEarlyVerdict-8 AC2 an id-less mint carrying `Pass: none` and a matching `Gov-Mint:` passes, "
            "counted `1 lander mint(s)` over all of HEAD and over a range", whole + "\n" + rng)
        for case in [c for c in got if c != "admitted"]:
            (w_rc, whole), (r_rc, rng), sha8 = got[case]
            print_arm(w_rc == 1 and r_rc == 1 and f"  {sha8} " in whole and f"  {sha8} " in rng
                and "lander mint" not in whole + rng
                and (case not in ("no trailer", "under the floor keys", "no Pass line", "a free-text Pass")
                     or "no unit id" in whole + rng),
                f"TOOL-dEarlyVerdict-8 AC3-AC5 a mint with {case} reds over all of HEAD and over a range", whole + "\n" + rng)
        # TOOL-aRoutedQuill-12 AC2: an unspecced id and a merge's id are walked past to a specced unit.
        repo, s = build_fixture(root, "newest", [
            {"msg": "init", "files": {"README.md": "x\n"}},
            {"msg": "spec TOOL-tFix-1", "files": {SPEC1: "# TOOL-tFix-1 — one\n"}},
            {"msg": "TOOL-tFix-1: code", "files": {"src/a.txt": "a\n"}},
            {"msg": "TOOL-tFix-9: unspecced, newest", "files": {"src/b.txt": "b\n"}},
        ])
        set_fixture_conf(repo)
        newest = read_newest_unit(repo, f"{s[1]}..HEAD")
        print_arm(newest == "TOOL-tFix-1", f"AC11 --newest-unit walks past an id no spec defines to a specced unit (got '{newest}')")
        repo, s = build_fixture(root, "newestmerge", [
            {"msg": "init", "files": {"README.md": "x\n"}},
            {"msg": "spec TOOL-tFix-1 and TOOL-tFix-2", "files": {SPEC1: "# TOOL-tFix-1 — one\n", SPEC2: "# TOOL-tFix-2 — two\n"}},
            {"msg": "TOOL-tFix-1: code", "files": {"src/a.txt": "a\n"}},
            {"msg": "side: docs", "files": {"README.md": "side\n"}, "parent": 2},
            {"msg": "Merge TOOL-tFix-2 side", "files": {"README.md": "side\n"}, "parent": 3, "merge": [4]},
        ])
        set_fixture_conf(repo)
        newest = read_newest_unit(repo, f"{s[1]}..HEAD")
        print_arm(newest == "TOOL-tFix-1", f"AC11 --newest-unit skips a newest merge commit's id (got '{newest}')")
        # TOOL-dWitnessedBar-29 AC5: a path walks only the commits touching it, so the newest unit, which
        # never touched it, is passed over for the one that did; with no path the newest is named.
        repo, s = build_fixture(root, "newestpath", [
            {"msg": "init", "files": {"README.md": "x\n"}},
            {"msg": "spec TOOL-tFix-1 and TOOL-tFix-2", "files": {SPEC1: "# TOOL-tFix-1 — one\n", SPEC2: "# TOOL-tFix-2 — two\n"}},
            {"msg": "TOOL-tFix-1: grows the guide", "files": {"src/guide.md": "grown\n"}},
            {"msg": "TOOL-tFix-1: a spaced name", "files": {"src/a b.md": "s\n"}},
            {"msg": "TOOL-tFix-2: elsewhere, newest", "files": {"src/other.txt": "o\n"}},
        ])
        set_fixture_conf(repo)
        newest = read_newest_unit(repo, "HEAD", "src/guide.md")
        print_arm(newest == "TOOL-tFix-1", f"dWB29 AC5 --newest-unit with a path names the unit that touched it (got '{newest}')")
        newest = read_newest_unit(repo, "HEAD")
        print_arm(newest == "TOOL-tFix-2", f"dWB29 AC5 --newest-unit with no path names the newest unit (got '{newest}')")
        # TOOL-dLeanLanding-2 AC1 AC2: the many-path form answers each path as the single-path form does,
        # the spaced name one path, and a planted failure of one walk is that path's answer alone. Red at
        # its BASE, where the module has no `read_newest_units` and the call is an AttributeError.
        many = ["src/guide.md", "src/a b.md", "src/other.txt", "roster slot x"]
        got = read_newest_units(repo, "HEAD", many)
        single = [read_newest_unit(repo, "HEAD", p) for p in many]
        print_arm(got == single == ["TOOL-tFix-1", "TOOL-tFix-1", "TOOL-tFix-2", ""],
                  f"dLL2 AC1 the many-path form answers each path as the single-path form (got {got!r}, single {single!r})")
        reader = globals()["read_commits"]

        def read_planted(at, revs, *rest, **kw):
            if any(r.endswith("src/other.txt") for r in revs):
                raise ValueError("planted")
            return reader(at, revs, *rest, **kw)

        globals()["read_commits"] = read_planted
        try:
            got = read_newest_units(repo, "HEAD", many)
        finally:
            globals()["read_commits"] = reader
        print_arm(isinstance(got[2], Refusal) and str(got[2]) == "the commit log cannot be read: planted"
                  and [got[0], got[1], got[3]] == ["TOOL-tFix-1", "TOOL-tFix-1", ""],
                  f"dLL2 AC2 a planted failure of one walk is that path's answer alone (got {got!r})")

        # ---- TOOL-aWrappedRoster-1 AC1: the manifest parser reads both shapes an adopter commits, a
        # bare list of rows and an object holding them under `legs`, and still refuses an object without.
        def read_shape(text):
            try:
                return parse_leg_names(text)
            except ValueError:
                return None

        print_arm(read_shape('[{"name": "leg one"}]') == {"leg one"}
            and read_shape('{"_doc": "x", "legs": [{"name": "leg one"}]}') == {"leg one"}
            and read_shape('{"_doc": "x"}') is None and read_shape('"legs"') is None,
            "TOOL-aWrappedRoster-1 AC1 parse_leg_names reads a bare row list and an object's `legs` list, "
            "and refuses an object with no `legs` list and a scalar")

        # ---- TOOL-aNimbleMend-8 AC4 AC5 AC6: the red-fix lane. Four commits, all of HEAD and then a range graded with
        # the lane key stubbed on and then off, then a trailer-free twin for the spawn count. Against a
        # grader that reads no `Red-fix:` trailer every arm but the last two reads RED.
        # TOOL-aNimbleMend-10: the two fix commits CHANGE a file the pre-cutoff init holds, since a fix
        # commit adding a path is over limit L4, and these arms grade the lane's admission alone.
        lane_files = [{"README.md": "x\n", "legs.json": '[{"name": "leg one"}]\n', "src/a.txt": "0\n", "src/b.txt": "0\n"},
                      {"src/a.txt": "a\n"}, {"src/b.txt": "b\n"}, {"src/c.txt": "c\n"}]
        lane_msgs = ["init", "fix: clear leg one\n\nRed-fix: leg one\nPass: none", "fix: names no leg\n\nRed-fix: leg nine",
                     "chore: no id"]
        lane_dates = [{"date": OLD_EPOCH}, {}, {}, {}]
        repo, s = build_fixture(root, "lane", [{"msg": m, "files": f, **d} for m, f, d in zip(lane_msgs, lane_files, lane_dates)])
        free, _s = build_fixture(root, "lanefree", [{"msg": m.split("\n")[0], "files": f, **d}
                                                    for m, f, d in zip(lane_msgs, lane_files, lane_dates)])
        set_fixture_conf(repo, LEG_MANIFEST="legs.json")
        set_fixture_conf(free, LEG_MANIFEST="legs.json")
        c2, c3, c4 = (f"  {x[:8]} " for x in s[1:])
        asked, spawns = [], {}
        orig_lane = globals()["read_lane_state"]
        try:
            for on in (True, False):
                globals()["read_lane_state"] = lambda _repo, on=on: (asked.append(on) or on, "")
                before = GIT_SPAWNS[0]
                rc_w, whole = run_check(repo)
                spawns["lane"] = GIT_SPAWNS[0] - before
                rc_r, both = run_check(repo, {"GATE_PUSH_BASE": s[0]})
                rng = both.split("\n")[0]
                if on:
                    print_arm(rc_w == 1 and c2 not in whole and "1 red-fix" in whole.split("\n")[0]
                        and any(c3 in ln and "leg nine" in ln and "legs.json" in ln for ln in whole.split("\n"))
                        and any(c4 in ln and ln.endswith("names no unit") for ln in whole.split("\n")),
                        "TOOL-aNimbleMend-8 AC4 all of HEAD admits a commit whose `Red-fix:` value is a leg at its own "
                        "commit and counts it, reds a value that is no leg naming it and the manifest, and "
                        "still reds a trailer-free commit `names no unit`", whole)
                    print_arm(rc_r == 1 and c2 not in both and "1 red-fix" in rng
                        and any(c3 in ln and "leg nine" in ln and "legs.json" in ln for ln in both.split("\n"))
                        and any(c4 in ln and ln.endswith("names no unit") for ln in both.split("\n")),
                        "TOOL-aNimbleMend-8 AC4 RANGE with the key on does the same", both)
                else:
                    print_arm(rc_r == 1 and "red-fix" not in rng
                        and all(any(c in ln and ln.endswith("no unit id — names no unit") for ln in both.split("\n"))
                                for c in (c2, c3, c4)),
                        "TOOL-aNimbleMend-8 AC5 the key off, RANGE reds all three `no unit id — names no unit`", both)
                    print_arm(rc_w == 1 and c2 not in whole and "1 red-fix" in whole.split("\n")[0],
                        "TOOL-aNimbleMend-8 AC5 the key off reds no lane commit where all of HEAD blocks", whole)
            print_arm(asked == [True, False],
                f"TOOL-aNimbleMend-8 S7 the lane key is read once per RANGE grading and never for all of HEAD (asked {asked})")
            set_fixture_conf(repo)
            rc, out = run_check(repo)
            print_arm(rc == 1 and any(c2 in ln and "cannot be checked" in ln and "LEG_MANIFEST is blank" in ln for ln in out.split("\n")),
                "TOOL-aNimbleMend-8 S6 a blank LEG_MANIFEST reds a lane commit saying its trailer cannot be checked", out)
            set_fixture_conf(repo, LEG_MANIFEST="absent.json")
            rc, out = run_check(repo)
            print_arm(rc == 1 and any(c2 in ln and "cannot be checked" in ln and "absent.json" in ln for ln in out.split("\n")),
                "TOOL-aNimbleMend-8 S6 a commit holding no manifest reds saying its trailer cannot be checked", out)

            def check_lane_unread(_repo):
                raise AssertionError("the lane key was read for a trailer-free history")

            globals()["read_lane_state"] = check_lane_unread
            before = GIT_SPAWNS[0]
            try:
                rc, out = run_check(free)
                rc2, out2 = run_check(free, {"GATE_PUSH_BASE": _s[0]})
            except AssertionError as exc:
                rc, out, rc2, out2 = -1, str(exc), -1, ""
            spawns["free"] = GIT_SPAWNS[0] - before
        finally:
            globals()["read_lane_state"] = orig_lane
        before = GIT_SPAWNS[0]
        run_check(free)
        spawns["free whole"] = GIT_SPAWNS[0] - before
        print_arm(rc == 1 and rc2 == 1 and " red-fix ·" not in out + out2 and spawns["lane"] == spawns["free whole"] + 2
            and out.count("red-fix limits · graded 0") == out2.count("red-fix limits · graded 0") == 1,
            "TOOL-aNimbleMend-8 AC5 a trailer-free history reads no lane key, prints no red-fix count and costs "
            "two git spawns fewer than its lane twin, the batched manifest read and the limits read; "
            f"TOOL-aNimbleMend-10 AC6 it prints `red-fix limits · graded 0` once per population ({spawns})", out + "\n" + out2)

        # ---- TOOL-aNimbleMend-15 S9: the REAL `read_lane_state`, reached through a stub of the one
        # policy read it makes. Every arm above replaces the function itself, so its three other
        # outcomes ran nowhere: a refused read and an unknown value close the lane under the reader's
        # line, and no policy kit opens it under the NOTE. Staged by stubbing `read_lane_state` in
        # place of the reader, which leaves each `why` line unprinted.
        def check_reader_refused(_key, _root):
            raise ValueError("policy: refused · the fixture's reader said no")

        def check_reader_absent(_key, _root):
            raise LookupError("no policy kit in this fixture")

        set_fixture_conf(repo, LEG_MANIFEST="legs.json")
        orig_reader = globals()["read_policy_value"]
        try:
            for stub, why in ((check_reader_refused, "policy: refused · the fixture's reader said no"),
                              (lambda _key, _root: "maybe",
                               "bar.inline-red-fixes reads maybe, neither on nor off, so the red-fix lane is closed")):
                globals()["read_policy_value"] = stub
                rc, both = run_check(repo, {"GATE_PUSH_BASE": s[0]})
                listed = both.split("\n")
                print_arm(rc == 1 and "red-fix" not in listed[0] and f"{SAY}: {why}" in listed
                    and any(c2 in ln and ln.endswith("no unit id — names no unit") for ln in listed),
                    f"TOOL-aNimbleMend-15 S9 through the real read_lane_state, a reader answering `{why}` closes the "
                    "lane: RANGE lists the fix commit `names no unit` under that line", both)
            globals()["read_policy_value"] = check_reader_absent
            rc, both = run_check(repo, {"GATE_PUSH_BASE": s[0]})
            listed = both.split("\n")
            print_arm("1 red-fix" in listed[0] and not any(c2 in ln for ln in listed)
                and f"{SAY}: NOTE — no policy kit resolves beside this kit, so bar.inline-red-fixes reads on" in listed,
                "TOOL-aNimbleMend-15 S9 through the real read_lane_state, no policy kit opens the lane: RANGE "
                "counts `1 red-fix` under the NOTE line", both)
        finally:
            globals()["read_policy_value"] = orig_reader

        # ---- TOOL-aNimbleMend-15 S7: a blank LEG_MANIFEST falls back to the manifest beside the
        # run-gates kit found beside this one. The fixture holds such a kit on disk and the manifest
        # in its commits, and this module's own location is stubbed to sit beside it. Staged by
        # taking the fallback out of `resolve_leg_manifest`: the commit reds `LEG_MANIFEST is blank`,
        # as the arm above shows it does where the kit beside this module is outside the repository.
        home, anchor = "run-gates", "run-gates.sh"      # the resolver's own two arguments, as the function passes them
        repo, s = build_fixture(root, "lanebeside", [
            {"msg": "init", "date": OLD_EPOCH,
             "files": {"README.md": "x\n", "kits/gate-legs.json": '[{"name": "leg one"}]\n', "src/a.txt": "0\n"}},
            {"msg": "fix: clear leg one\n\nRed-fix: leg one\nPass: none", "files": {"src/a.txt": "a\n"}}])
        set_fixture_conf(repo)
        kits = repo / "kits"
        (kits / home).mkdir(parents=True)
        (kits / home / anchor).write_bytes(b"#!/usr/bin/env bash\n")
        const = "KIT"       # the module constant's name, held apart: the hygiene suite reads a quoted
        orig_kit = globals()[const]      # capital name in a subscript as a conf key, and this is none
        try:
            globals()[const] = kits / orig_kit.name
            found = resolve_leg_manifest(repo, {})
            rc, out = run_check(repo)
        finally:
            globals()[const] = orig_kit
        print_arm(found == "kits/gate-legs.json" and rc == 0 and "1 red-fix" in out.split("\n")[0]
            and "LEG_MANIFEST is blank" not in out,
            f"TOOL-aNimbleMend-15 S7 a blank LEG_MANIFEST beside a run-gates kit reads that kit's manifest "
            f"(got '{found}') and admits the lane commit", out)
        policy_get = "policy" + ".py"       # spelled apart: AC6 counts that name in this file as zero
        import build_records  # noqa: E402  a sibling, for the one policy read's second caller
        import inspect
        import tree_lib  # noqa: E402
        print_arm(callable(getattr(tree_lib, "read_policy_value", None))
            and "read_policy_value" in inspect.getsource(build_records.read_override_value)
            and policy_get not in pathlib.Path(__file__).read_text(encoding="utf-8"),
            "TOOL-aNimbleMend-8 AC6 the policy read lives once, in tree_lib, the override door calls it, and "
            "this file spells no policy reader of its own")

        # ---- TOOL-dEarlyVerdict-1 AC3-AC6: `--red-fix-message` over a fixture whose index stages a routed
        # change, each message a file. The index is named through GIT_INDEX_FILE, as the commit-msg hook
        # hands it, and restored after by the join's `set_env_aside`. Against a module with no verb every
        # call exits 2 for an unknown argument, and every arm here reads RED.
        import deviation_join  # noqa: E402  the join's core, a sibling: its one environment holder

        def run_message_verb(repo, msg: str, index) -> tuple:
            path = root / "rfmsg.txt"
            path.write_bytes(msg.encode("utf-8"))
            here, said = os.getcwd(), io.StringIO()
            os.chdir(repo)
            try:
                with deviation_join.set_env_aside(GIT_INDEX_FILE=str(index)), contextlib.redirect_stdout(said):
                    rc = main(["routed_commits.py", "--red-fix-message", str(path)])
            finally:
                os.chdir(here)
            return rc, said.getvalue()

        rf_msgs = {"m1": "fix: a\n\nRed-fix: leg one (the detail)\n", "m2": "fix: a\n\nRed-fix: leg one\n",
                   "m3": "fix: a\n\nRed-fix: leg one\nRed-fix: leg nine\n",
                   "m4": "fix: a\n\nRed-fix: leg nine\n\nPass: none\n",
                   "m5": "TOOL-tFix-1: fix a\n\nRed-fix: leg one (the detail)\n"}
        # TOOL-dEarlyVerdict-10 S4: a second commit writing only `notes.txt`, so HEAD's own change is unrouted
        # and AC5's unrouted message is still not graded once the verb reads HEAD's change beside the index.
        repo, s = build_fixture(root, "rfmsg", [
            {"msg": "init", "files": {"README.md": "x\n", "legs.json": '[{"name": "leg one"}]\n', "src/a.txt": "0\n",
                                      SPEC1: "# TOOL-tFix-1 — one\n"}},
            {"msg": "notes", "files": {"notes.txt": "0\n"}}])
        set_fixture_conf(repo, LEG_MANIFEST="legs.json")
        index = repo / ".git" / "index"
        (repo / "src").mkdir()
        (repo / "src" / "a.txt").write_bytes(b"a\n")
        run_git(repo, "read-tree", "HEAD", index=index)
        run_git(repo, "add", "src/a.txt", index=index)
        got = {k: run_message_verb(repo, m, index) for k, m in rf_msgs.items()}
        said = "\n".join(f"{k}: rc {rc} · {out.strip()}" for k, (rc, out) in got.items())
        print_arm(got["m1"][0] == 1 and f"no unit id — `{RED_FIX_TRAILER}: leg one (the detail)` names no leg of "
            "legs.json at that commit" in got["m1"][1],
            "TOOL-dEarlyVerdict-1 AC3 a `Red-fix:` value with a parenthesised detail is refused, exit 1, naming it, "
            "the manifest and the commit it would make", said)
        print_arm(got["m2"][0] == 0 and "1 value(s), each a leg of legs.json in the index" in got["m2"][1]
            and got["m3"][0] == 1 and f"`{RED_FIX_TRAILER}: leg nine`" in got["m3"][1]
            and got["m4"][0] == 1 and "no unit id — names no unit" in got["m4"][1] and "leg nine" not in got["m4"][1],
            "TOOL-dEarlyVerdict-1 AC4 a leg admits, every value of one block is graded, and a body line above the "
            "final trailer block is no trailer, so that commit names no unit", said)
        (repo / "notes.txt").write_bytes(b"n\n")
        run_git(repo, "reset", "-q", "HEAD", "--", "src/a.txt", index=index)
        run_git(repo, "add", "notes.txt", index=index)
        unrouted = run_message_verb(repo, rf_msgs["m1"], index)
        print_arm(got["m5"][0] == 0 and "names TOOL-tFix-1" in got["m5"][1]
            and unrouted[0] == 0 and "neither the index nor HEAD's own change writes a path under ROUTED_PATHS"
            in unrouted[1],
            "TOOL-dEarlyVerdict-1 AC5 a message naming a specced unit and one staging no routed path are not graded, as the "
            "RANGE half reads neither", said + f"\nunrouted: rc {unrouted[0]} · {unrouted[1].strip()}")
        run_git(repo, "reset", "-q", "HEAD", "--", "notes.txt", index=index)
        run_git(repo, "add", "src/a.txt", index=index)
        (repo / "legs.json").write_bytes(b'[{"name": "leg two"}]\n')
        run_git(repo, "add", "legs.json", index=index)
        moved = run_message_verb(repo, rf_msgs["m2"], index)
        alt = root / "rfalt-index"
        run_git(repo, "read-tree", "HEAD", index=alt)
        run_git(repo, "add", "src/a.txt", index=alt)
        other = run_message_verb(repo, rf_msgs["m2"], alt)
        print_arm(moved[0] == 1 and f"`{RED_FIX_TRAILER}: leg one` names no leg of legs.json at that commit" in moved[1]
            and other[0] == 0 and "each a leg of legs.json in the index" in other[1],
            "TOOL-dEarlyVerdict-1 AC6 the manifest is the one the named index stages, never HEAD's or the working "
            "tree's", f"staged: rc {moved[0]} · {moved[1].strip()}\nalt: rc {other[0]} · {other[1].strip()}")
        # TOOL-dEarlyVerdict-10 AC5: a message-only amend of a routed commit, the index equal to HEAD, is graded
        # by HEAD's own change; against BASE's staged-only routed test it exits 0 reading no routed path.
        repo, s = build_fixture(root, "rfamend", [
            {"msg": "init", "files": {"README.md": "x\n", "legs.json": '[{"name": "leg one"}]\n', "src/a.txt": "0\n"}},
            {"msg": "fix: a", "files": {"src/a.txt": "a\n"}}])
        set_fixture_conf(repo, LEG_MANIFEST="legs.json")
        index = repo / ".git" / "index"
        run_git(repo, "read-tree", "HEAD", index=index)
        amend = run_message_verb(repo, rf_msgs["m1"], index)
        print_arm(amend[0] == 1 and f"`{RED_FIX_TRAILER}: leg one (the detail)` names no leg" in amend[1]
            and read_head_change(repo) == (s[0], {"src/a.txt": "M"}),
            "TOOL-dEarlyVerdict-10 AC5 a message-only amend of a routed commit is graded by HEAD's own change, "
            "read against its first parent", f"amend: rc {amend[0]} · {amend[1].strip()}")

        # ---- TOOL-aSingleRefusal-2 AC1 AC2: the four limits at the commit. HEAD's real index stages one routed
        # path and `rflim-index` four, whose lines are over the bound together and inside it one by one, so the
        # breach is seen only through the index GIT_INDEX_FILE names. Red
        # with the limits cut from the arm, and with its tree written with no `index`.
        repo, s = build_fixture(root, "rflim", [
            {"msg": "init", "files": {"README.md": "x\n", "legs.json": '[{"name": "leg one"}]\n',
                                      SPEC1: "# TOOL-tFix-1 — one\n", **{f"src/{k}.txt": "0\n" for k in "abcd"}}}])
        set_fixture_conf(repo, LEG_MANIFEST="legs.json")
        index, four = repo / ".git" / "index", root / "rflim-index"
        (repo / "src").mkdir()
        each = RED_FIX_MAX_LINES // 4 + 1       # the lines each file gains, beside the one it loses
        for k in "abcd":
            (repo / "src" / f"{k}.txt").write_bytes(b"1\n" * each)
        for at, paths in ((index, "a"), (four, "abcd")):
            run_git(repo, "read-tree", "HEAD", index=at)
            run_git(repo, "add", *(f"src/{k}.txt" for k in paths), index=at)
        got = {k: run_message_verb(repo, rf_msgs[k], four) for k in ("m1", "m2", "m5")}
        clean = {k: run_message_verb(repo, rf_msgs[k], index) for k in ("m2", "m5")}
        said = "\n".join(f"{k}: rc {rc} · {out.strip()}" for k, (rc, out) in [*got.items(), *clean.items()])
        over, way_out = f"limits: L1 size: {4 * (each + 1)} line(s) over 4 path(s)", "gov_record.py new spec <ID> --tier 1"
        print_arm(all(rc == 1 and over in out and "git reset --soft HEAD~1" in out for rc, out in got.values())
            and "names no leg of legs.json" in got["m1"][1] and "names TOOL-tFix-1" in got["m5"][1],
            "TOOL-aSingleRefusal-2 AC1 four routed paths over the line bound are refused whether or not the message "
            "names a unit, with the way out and the trailer's own finding in the same run", said)
        print_arm(all(out.count(way_out) == 1 and out.count("a smaller commit") == 1 for _rc, out in got.values())
            and not any("the way out" in out for _rc, out in clean.values()),
            "TOOL-aLapsedWaiver-1 AC10 the message verb names both ways out once under a limit's finding, and never "
            "for a fix inside the limits", said)
        holds = f"{SAY}: this commit holds every rule as a new commit on HEAD; an amend is judged at the push\n"
        print_arm(clean["m2"] == (0, f"{SAY}: red-fix message · 1 value(s), each a leg of legs.json in the index\n{holds}")
            and clean["m5"] == (0, f"{SAY}: red-fix message · names TOOL-tFix-1, so its trailer is not read, as the "
                                   f"RANGE half reads it\n{holds}"),
            "TOOL-aSingleRefusal-2 AC2 a fix inside the limits prints the lines on its trailer, then the verdict, over "
            "the index the environment names and never the real one", said)

        # ---- TOOL-aNimbleMend-10 AC1-AC5 AC7: the inline lane's limits. One history, c1 before the cutoff
        # and trailer-free, c2 and the four files of c3 inside every limit, c4 to c7 one commit per limit; each fix names the unit,
        # so the routing half is green and every red below is the limits pass's. Graded through the verb,
        # then by the leg. Against a grader with no limits pass every arm here reads RED.
        def run_limits_verb(repo, rev: str) -> tuple:
            here, said = os.getcwd(), io.StringIO()
            os.chdir(repo)
            try:
                with contextlib.redirect_stdout(said):
                    rc = main(["routed_commits.py", "--red-fix-limits", rev])
            finally:
                os.chdir(here)
            return rc, said.getvalue()

        fix_msg = "TOOL-tFix-1: fix {}\n\nRed-fix: leg one"
        # c4 swaps `half` rows and appends one: 2 * half + 1 lines, one or two over the bound, whatever it is.
        half = (RED_FIX_MAX_LINES + 1) // 2
        rows = [f"a{k}\n" for k in range(half + 10)]
        big = ["A0\n"] + [f"B{k}\n" for k in range(1, half + 1)] + rows[half + 1:] + ["c2\n", "c3\n", "c4\n"]
        policy_toml = ".governance/policy.toml"
        repo, s = build_fixture(root, "limits", [
            {"msg": "init", "date": OLD_EPOCH, "files": {
                "src/a.txt": "".join(rows), "src/b.txt": "b\n", "src/c.txt": "c\n", "src/d.txt": "d\n",
                SPEC1: "# TOOL-tFix-1 — one\n", policy_toml: "x = 1\n"}},
            {"msg": fix_msg.format("c2"), "files": {"src/a.txt": "".join(["A0\n"] + rows[1:] + ["c2\n"])}},
            {"msg": fix_msg.format("c3"), "files": {"src/a.txt": "".join(["A0\n"] + rows[1:] + ["c2\n", "c3\n"]),
                                                    "src/b.txt": "b\nc3\n", "src/c.txt": "c\nc3\n", "src/d.txt": "d\nc3\n"}},
            {"msg": fix_msg.format("c4"), "files": {"src/a.txt": "".join(big)}},
            {"msg": fix_msg.format("c5"), "files": {"src/a.txt": "".join(big + ["c5\n"]), policy_toml: "x = 1\ny = 2\n"}},
            {"msg": fix_msg.format("c6"), "files": {"src/a.txt": "".join(big + ["c5\n", "c6\n"]),
                                                    SPEC1: "# TOOL-tFix-1 — one\nrevised\n"}},
            {"msg": fix_msg.format("c7"), "files": {"src/e.txt": "e\n"}},
        ])
        set_fixture_conf(repo)
        got = [run_limits_verb(repo, sha) for sha in s]
        bound = f"; the bound is {RED_FIX_MAX_LINES} line(s)"
        print_arm(all(got[n][0] == 0 and f"is inside all four · bound {RED_FIX_MAX_LINES} line(s)" in got[n][1] for n in (1, 2))
            and got[3][0] == 1 and f"L1 size: {2 * half + 1} line(s) over 1 path(s){bound}\n" in got[3][1]
            and "L1" not in got[4][1] + got[5][1] + got[6][1],
            "TOOL-aNimbleMend-10 AC1 TOOL-aLapsedWaiver-1 AC1 the verb exits 0 for a 3-line fix and for one line in each "
            f"of four files, and 1 naming L1, both counts and the bound for {half} lines deleted with {half + 1} added",
            "\n".join(out for _rc, out in got))
        orig_guarded = globals()["read_guarded_paths"]
        try:
            globals()["read_guarded_paths"] = lambda: None
            bare = run_limits_verb(repo, s[4])
            globals()["read_guarded_paths"] = lambda: [".governance/other.toml"]
            other = run_limits_verb(repo, s[4])
        finally:
            globals()["read_guarded_paths"] = orig_guarded
        print_arm(got[4][0] == 1 and f"L2 guarded policy file: {policy_toml}" in got[4][1]
            and bare[0] == 1 and f"L2 guarded policy file: {policy_toml}" in bare[1] and other[0] == 0,
            "TOOL-aNimbleMend-10 AC2 the verb exits 1 naming L2 and the guarded path, still does with no policy "
            "kit resolving, and reads a resolved list by its lines, not the directory", got[4][1] + bare[1] + other[1])
        print_arm(got[5][0] == 1 and f"L3 spec edit: {SPEC1}" in got[5][1] and "L2" not in got[5][1],
            "TOOL-aNimbleMend-10 AC3 the verb exits 1 naming L3 and the spec's path", got[5][1])
        print_arm(got[6][0] == 1 and "L4 new surface: src/e.txt" in got[6][1] and "L4" not in got[2][1] + got[3][1],
            "TOOL-aNimbleMend-10 AC4 the verb exits 1 naming L4 and the added path, and a changed path is no addition",
            got[6][1])
        none = run_limits_verb(repo, "0123456789abcdef0123456789abcdef01234567")
        print_arm(none[0] == 2 and f"{SAY} REFUSED — " in none[1] and "names no commit in this clone" in none[1]
            and got[0][0] == 2 and f"{SAY} REFUSED — commit {s[0][:8]} carries no `{RED_FIX_TRAILER}:` trailer" in got[0][1],
            "TOOL-aNimbleMend-10 AC7 the verb refuses at exit 2 a rev naming no commit and a commit carrying no "
            "trailer, saying which", none[1] + got[0][1])
        limits_head = f"{SAY} FAILED — a Red-fix commit is outside the inline lane's limits:"
        rc, out = run_check(repo)
        under = out.split(limits_head)[-1]
        print_arm(rc == 1 and out.count(limits_head) == 1 and all(f"  {x[:8]} " in under for x in s[3:])
            and not any(f"  {x[:8]} " in out for x in s[1:3])
            and f"red-fix limits · graded 6 · bound {RED_FIX_MAX_LINES} line(s)\n" in out
            and f"{SAY} FAILED — a commit touching" not in out,
            "TOOL-aNimbleMend-10 AC5 the leg exits 1 listing c4 to c7 under the limits header and not c2 or c3, the "
            "routing half green", out)
        print_arm(all(said.count(way_out) == 1 and said.count("a smaller commit") == 1 for said in (out, got[3][1], got[5][1]))
            and "the way out" not in got[1][1] + got[2][1],
            "TOOL-aLapsedWaiver-1 AC10 the leg and the verb each name both ways out once under what is over a limit, "
            "and the verb never does for a fix inside", out + got[3][1])
        # The bound split over four paths, the remainder to the first ones: exactly RED_FIX_MAX_LINES lines, then
        # one line past it, then a binary file. Staged by a file count put back beside the line bound: the first reds.
        share, extra = divmod(RED_FIX_MAX_LINES, 4)
        added = ["".join(f"n{k}\n" for k in range(share + (1 if i < extra else 0))) for i in range(4)]
        at_bound = {f"src/{k}.txt": f"{k}\n" + added[i] for i, k in enumerate("abcd")}
        repo, s = build_fixture(root, "limitbound", [
            {"msg": "init", "date": OLD_EPOCH, "files": {**{f"src/{k}.txt": f"{k}\n" for k in "abcd"}, "src/x.bin": b"\x00a",
                                                         SPEC1: "# TOOL-tFix-1 — one\n"}},
            {"msg": fix_msg.format("at the bound"), "files": {**at_bound, "README.md": "x\n"}},
            {"msg": fix_msg.format("past it"), "parent": 1, "files": {**at_bound, "src/a.txt": at_bound["src/a.txt"] + "more\n"}},
            {"msg": fix_msg.format("binary"), "parent": 1, "files": {"src/x.bin": b"\x00b"}},
        ])
        set_fixture_conf(repo)
        got = [run_limits_verb(repo, sha) for sha in s[1:]]
        print_arm(got[0][0] == 0 and "is inside all four" in got[0][1]
            and got[1][0] == 1 and f"L1 size: {RED_FIX_MAX_LINES + 1} line(s) over 4 path(s){bound}\n" in got[1][1]
            and got[2][0] == 1 and f"L1 size: 0 line(s) over 1 path(s), a binary one{bound}\n" in got[2][1],
            f"TOOL-aNimbleMend-10 AC1 TOOL-aLapsedWaiver-1 AC1 {RED_FIX_MAX_LINES} changed lines over four routed paths "
            "are at the bound and not over it, one line more is L1, and so is a changed binary file",
            "".join(out for _rc, out in got))

        # ---- TOOL-aLapsedWaiver-1 AC6: the freshness question is asked once, for a commit over L1, and never for
        # one inside the limits; and where the verb exits 2 or no kit holds it, every path counts and one line says
        # why. Staged by asking for every commit, and by reading a failed verb as fresh.
        ask, asked = "read_fresh_outputs", []
        real_ask = globals()[ask]
        globals()[ask] = lambda _repo, sha, paths: (asked.append((sha, paths)), (set(), {}))[1]
        try:
            check_red_fix_limits(repo, [{"sha": x, "parents": [s[0]]} for x in s[1:3]], ["src/"], "memory", [[]])
        finally:
            globals()[ask] = real_ask
        print_arm(asked == [(s[2], [f"src/{k}.txt" for k in "abcd"])],
            "TOOL-aLapsedWaiver-1 AC6 a commit inside the limits asks nothing of the generated files, and one over L1 "
            "asks once, naming the paths it counts", repr(asked))
        kit_home, anchor, stood = "run-gates", "regen.py", []      # the resolver's own two arguments
        for where, body in (("nokit", None), ("oldkit", b"import sys\nprint('usage: an older verb')\nsys.exit(2)\n")):
            home = root / f"fresh-{where}"
            sibling = home / kit_home
            sibling.mkdir(parents=True)
            if body:
                (sibling / anchor).write_bytes(body)
            try:
                globals()[const] = home / orig_kit.name
                stood.append(run_limits_verb(repo, s[2]))
            finally:
                globals()[const] = orig_kit
        print_arm(all(rc == 1 and "L1 size: " in out and out.count("were not checked, so each one counts: ") == 1 for rc, out in stood)
            and "no run-gates kit holding regen.py" in stood[0][1] and "exited 2: usage: an older verb" in stood[1][1],
            "TOOL-aLapsedWaiver-1 AC6 with no run-gates kit, and with one whose verb exits 2, the commit is graded on "
            "every path and one line says why", "".join(out for _rc, out in stood))

        # ---- TOOL-aLapsedWaiver-1 AC8 AC9: an id no spec defines does not hide the trailer. Staged by the lane test
        # reading the ids and not the pairs, and by the verb returning on any id: the first arm of each reds.
        legs = '[{"name": "leg one"}]\n'
        repo, s = build_fixture(root, "unknownid", [
            {"msg": "init", "date": OLD_EPOCH, "files": {"legs.json": legs, "src/a.txt": "0\n", SPEC1: "# TOOL-tFix-1 — one\n"}},
            {"msg": "TOOL-tFix-9: a\n\nRed-fix: leg one", "files": {"src/a.txt": "1\n"}},
            {"msg": "TOOL-tFix-9 TOOL-tFix-1: a\n\nRed-fix: leg nine", "files": {"src/a.txt": "2\n"}},
        ])
        set_fixture_conf(repo, LEG_MANIFEST="legs.json")
        rc, out = run_check(repo)
        print_arm(rc == 0 and "graded 2 " in out and "1 red-fix" in out.split("\n")[0],
            "TOOL-aLapsedWaiver-1 AC8 a commit whose only id no spec defines is admitted by its valid trailer, and one "
            "that names a specced unit beside it is graded by the spec, its trailer unread", out)
        bad_repo, b = build_fixture(root, "unknownbad", [
            {"msg": "init", "date": OLD_EPOCH, "files": {"legs.json": legs, "src/a.txt": "0\n", SPEC1: "# TOOL-tFix-1 — one\n"}},
            {"msg": "TOOL-tFix-9: b\n\nRed-fix: leg nine", "files": {"src/a.txt": "1\n"}},
            {"msg": "TOOL-tFix-9: c", "files": {"src/a.txt": "2\n"}},
        ])
        set_fixture_conf(bad_repo, LEG_MANIFEST="legs.json")
        rc, out = run_check(bad_repo)
        print_arm(rc == 1 and "red-fix ·" not in out.split("\n")[0] and all(
                any(f"  {x[:8]} " in ln and ln.endswith("— TOOL-tFix-9 — no spec defines it at HEAD") for ln in out.split("\n"))
                for x in b[1:]),
            "TOOL-aLapsedWaiver-1 AC8 the same id with a trailer naming no leg, and with none, is refused by the line it "
            "had before", out)
        index = repo / ".git" / "index"
        (repo / "src").mkdir()
        (repo / "src" / "a.txt").write_bytes(b"3\n")
        run_git(repo, "read-tree", "HEAD", index=index)
        run_git(repo, "add", "src/a.txt", index=index)
        got = [run_message_verb(repo, f"TOOL-tFix-{n}: a\n\nRed-fix: leg {leg}\n", index)
               for n, leg in ((9, "one"), (9, "nine"), (1, "nine"))]
        said = "\n".join(f"rc {rc} · {out.strip()}" for rc, out in got)
        print_arm(got[0][0] == 0 and "names TOOL-tFix-9, which no spec defines, so its trailer is read" in got[0][1]
            and got[1][0] == 1 and "TOOL-tFix-9 — no spec defines it at HEAD" in got[1][1]
            and got[2][0] == 0 and "names TOOL-tFix-1, so its trailer is not read" in got[2][1],
            "TOOL-aLapsedWaiver-1 AC9 the message verb reads the trailer beside an id no spec defines, refuses one "
            "naming no leg by the line the leg has, and leaves the trailer of a specced unit's message unread", said)

        # ---- TOOL-aLapsedWaiver-2 AC2 AC3: the message verb asks every rule of a commit with no trailer. Staged by the
        # early return for a message with no `Red-fix:` line put back, which admits the three bad ones, by the lane key
        # left unread, and by the spec map taken as proof that the spec came first.
        repo, s = build_fixture(root, "msgrules", [
            {"msg": "init", "files": {"README.md": "x\n", "legs.json": legs, "src/a.txt": "0\n", SPEC1: "# TOOL-tFix-1 — one\n"}},
            {"msg": "notes", "files": {"notes.txt": "0\n"}}])
        set_fixture_conf(repo, LEG_MANIFEST="legs.json")
        index = repo / ".git" / "index"
        for path, text in (("src/a.txt", "1\n"), (SPEC2, "# TOOL-tFix-2 — two\n")):
            (repo / path).parent.mkdir(parents=True, exist_ok=True)
            (repo / path).write_bytes(text.encode("utf-8"))
        run_git(repo, "read-tree", "HEAD", index=index)
        run_git(repo, "add", "src/a.txt", SPEC2, index=index)
        got = {m: run_message_verb(repo, f"{m}\n", index) for m in ("fix: a", "TOOL-tFix-9: a", "TOOL-tFix-2: a", "TOOL-tFix-1: a",
                                                                     "#12 TOOL-tFix-1: a", "#12 fix: a")}
        said = "\n".join(f"{m}: rc {rc} · {out.strip()}" for m, (rc, out) in got.items())
        head = f"{SAY} FAILED — this commit changes a path under ROUTED_PATHS: "
        print_arm([rc for rc, _out in got.values()] == [1, 1, 1, 0, 0, 1] and f"{head}no unit id — names no unit" in got["fix: a"][1]
            and f"{head}TOOL-tFix-9 — no spec defines it at HEAD" in got["TOOL-tFix-9: a"][1]
            and f"{head}TOOL-tFix-2 — no spec at its first parent {s[1][:8]}: {SPEC2}" in got["TOOL-tFix-2: a"][1]
            and all(out.count("the way out is a unit id") == rc and way_out in out + way_out * (1 - rc) for rc, out in got.values()),
            "TOOL-aLapsedWaiver-2 AC2 AC12 the message verb refuses no unit, an unknown one and a spec staged with the "
            "code, each with the way out, and admits a specced unit, in a subject opening with # too", said)
        run_git(repo, "rm", "-q", "--cached", SPEC2, index=index)      # a spec is over limit L3
        orig_lane = globals()["read_lane_state"]
        try:
            globals()["read_lane_state"] = lambda _repo: (False, "")
            shut = run_message_verb(repo, rf_msgs["m2"], index)
        finally:
            globals()["read_lane_state"] = orig_lane
        lane_on = run_message_verb(repo, rf_msgs["m2"], index)
        # Under `git commit -v` the hook reads the scissors line and the diff below the message. Staged by the cut
        # at that line taken out: the trailer that stands only in the diff then admits the commit.
        below = "# ------------------------ >8 ------------------------\n# Do not modify or remove the line above.\ndiff --git a/n b/n\n+n\n"
        verbose = [run_message_verb(repo, msg, index) for msg in (f"fix: a\n\n{below}\nRed-fix: leg one\n", rf_msgs["m2"] + below)]
        print_arm(verbose[0][0] == 1 and f"{head}no unit id — names no unit" in verbose[0][1] and verbose[1] == lane_on,
            "TOOL-aLapsedWaiver-2 S2 of a verbose commit nothing below git's scissors line is read, so a trailer in the diff "
            "admits nothing and one above it counts", repr(verbose))
        run_git(repo, "read-tree", "HEAD", index=index)
        (repo / "notes.txt").write_bytes(b"1\n")
        run_git(repo, "add", "notes.txt", index=index)
        quiet = [run_message_verb(repo, "records: a\n", index)]
        run_git(repo, "add", "src/a.txt", index=index)
        for key in ("ROUTED_PATHS", "ROUTED_COMMIT_CUTOFF"):
            set_fixture_conf(repo, **{key: ""})
            quiet.append(run_message_verb(repo, "fix: a\n", index))
        print_arm(shut[0] == 1 and f"{head}no unit id — names no unit" in shut[1] and lane_on[0] == 0,
            "TOOL-aLapsedWaiver-2 AC3 with the lane key off the message verb refuses a red fix naming no unit",
            f"off: {shut!r}\non: {lane_on!r}")
        print_arm(quiet == [(0, "")] * 3, "TOOL-aLapsedWaiver-2 AC2 AC12 a commit changing no product path, and any commit "
            "under a conf with a blank path or cutoff key, prints nothing", repr(quiet))

        # An amend of a merge, with a product path staged. No hook is told of one, so the subject says it: HEAD's own
        # passes with one line, another is refused with the two steps that do it, and a `Red-fix:` trailer is graded.
        # The last message is the first one's over the merge's parent. Staged by the branch on a merge at HEAD cut.
        repo, s = build_fixture(root, "mergeamend", [
            {"msg": "init", "files": {"legs.json": legs, "src/a.txt": "0\n", SPEC1: "# TOOL-tFix-1 — one\n"}},
            {"msg": "side", "files": {"side.txt": "0\n"}},
            {"msg": "Merge branch 'x'", "files": {"notes.txt": "0\n"}, "parent": 1, "merge": [2]}])
        set_fixture_conf(repo, LEG_MANIFEST="legs.json")
        index = repo / ".git" / "index"
        (repo / "src").mkdir()
        (repo / "src/a.txt").write_bytes(b"1\n")
        run_git(repo, "read-tree", "HEAD", index=index)
        run_git(repo, "add", "src/a.txt", index=index)
        got = [run_message_verb(repo, msg, index) for msg in ("Merge branch 'x'\n\nits body\n", "Merge branch 'x', resolved\n",
                                                              "Merge branch 'x'\n\nRed-fix: leg nine\n")]
        run_git(repo, "update-ref", "--no-deref", "HEAD", s[0])
        got.append(run_message_verb(repo, "Merge branch 'x'\n", index))
        print_arm([rc for rc, _out in got] == [0, 1, 1, 1] and got[0][1].count("\n") == 1 and "read as an amend of that merge" in got[0][1]
            and f"{head}no unit id — names no unit" in got[1][1] and "run `git commit --amend --no-edit` first" in got[1][1]
            and "names no leg of legs.json" in got[2][1] and all("HEAD is a merge" not in out for _rc, out in got[2:]),
            "TOOL-aLapsedWaiver-2 an amend of a merge that keeps its subject is not refused for naming no unit, one that changes it "
            "is refused with its way out, and a red fix or a commit on no merge is graded", repr(got))

        # ---- TOOL-aLapsedWaiver-2 AC3 AC9 AC11 AC13: what has landed, and the two verbs that ask it. One source
        # history: 1 the spec, 2 an old `fix: a` that landed, 3 a good commit, 4 a new `fix: b` on 3, and 5 to 7 on
        # 2 the lander's mint, the same without its trailer, and a red fix with no unit. Clones of it hold
        # each outcome. Staged by `landed=True` handed in where a tip is known, by `origin/main` guessed with no
        # `HEAD` of the remote, and by the local fallback cut.
        def run_tip_verb(verb, *args) -> tuple:
            said = io.StringIO()
            try:
                with contextlib.redirect_stdout(said):
                    rc = verb(*args)
            except Refusal as exc:
                return exc.code, f"{SAY} REFUSED — {exc}"
            return rc, said.getvalue()

        def build_clone(name, *args, src=None) -> pathlib.Path:
            run_git(root, "clone", "-q", "--template=", *args, (src or source).as_uri(), name)
            set_fixture_conf(root / name, LEG_MANIFEST="legs.json")
            return root / name

        source, s = build_fixture(root, "landsrc", [
            {"msg": "init", "files": {"README.md": "x\n", "legs.json": legs, "src/a.txt": "0\n", SPEC1: "# TOOL-tFix-1 — one\n"}},
            {"msg": "fix: a", "files": {"src/a.txt": "1\n"}},
            {"msg": "TOOL-tFix-1: good", "files": {"src/a.txt": "2\n"}},
            {"msg": "fix: b", "files": {"src/a.txt": "3\n"}},
            {"msg": lander["admitted"], "files": {"src/a.txt": "4\n"}, "parent": 2},
            {"msg": lander["no trailer"], "files": {"src/a.txt": "5\n"}, "parent": 2},
            {"msg": "fix: c\n\nRed-fix: leg one", "files": {"src/a.txt": "6\n"}, "parent": 2}])
        first, old, good, bad, minted, unminted, red = s
        for ref, sha in (("main", old), ("side", good), ("bad", bad), ("mint", minted), ("unminted", unminted), ("red", red)):
            run_git(source, "update-ref", f"refs/heads/{ref}", sha)
        set_branches, set_head = f"git remote set-branches --add {FX_REMOTE} main", f"git remote set-head {FX_REMOTE} -a"
        fetch_all = f"git fetch {FX_REMOTE} '+refs/heads/*:refs/remotes/{FX_REMOTE}/*'"
        with deviation_join.set_env_aside(("GOV_REMOTE", "GOV_DEFAULT_BRANCH")):
            at = build_clone("landed")
            run_git(at, "reset", "-q", "--hard", first)
            tip = resolve_landed_tip(at)
            landed, new = (run_tip_verb(check_merge_commits, at, [x]) for x in (old, bad))
            print_arm(tip == (old, f"refs/remotes/{FX_REMOTE}/main", "") and landed == (0, f"{SAY}: merge · 0 commit(s) not on {tip[1]}\n")
                and new[0] == 1 and f"  {bad[:8]} fix: b — no unit id — names no unit" in new[1] and old[:8] not in new[1]
                and "git merge --abort" in new[1] and f"merge · 2 commit(s) not on {tip[1]}" in new[1],
                "TOOL-aLapsedWaiver-2 AC4 AC5 a merge grades what the remote's default branch does not hold, a local main "
                "behind it or not, and names the bad commit alone", f"{tip!r}\n{landed!r}\n{new!r}")
            mints = [run_tip_verb(check_published_commits, at, x, [x]) for x in (minted, unminted)]
            print_arm(mints[0][0] == 0 and mints[1][0] == 1 and "no unit id — names no unit" in mints[1][1]
                and run_tip_verb(check_merge_commits, at, [minted])[0] == 0 and run_tip_verb(check_merge_commits, at, [unminted])[0] == 1,
                "TOOL-aLapsedWaiver-2 AC9 the lander's mint is admitted at the push and at a merge, and refused without its "
                "trailer", repr(mints))
            missing = run_tip_verb(check_published_commits, at, good, ["0" * 39 + "1"])
            # One commit that does not read must not let the others of its list out: exit 3 refuses the push, where 2 goes on.
            # Staged by the exit put back to 2, and by the records split again on a byte that a subject can hold.
            here, stdin = os.getcwd(), sys.stdin
            exits = []
            try:
                os.chdir(at)
                for paths in ("src/", ""):
                    set_fixture_conf(at, LEG_MANIFEST="legs.json", ROUTED_PATHS=paths)
                    sys.stdin = io.StringIO("0" * 39 + "1\n")
                    with contextlib.redirect_stdout(io.StringIO()):
                        exits.append(main(["routed_commits.py", "--grade-commits", good]))
            finally:
                os.chdir(here)
                sys.stdin = stdin
                set_fixture_conf(at, LEG_MANIFEST="legs.json")
            real_reader = globals()["read_routed_commits"]
            globals()["read_routed_commits"] = lambda *a: real_reader(*a)[1:]
            try:
                short = run_tip_verb(check_published_commits, at, bad, [good, bad])
            finally:
                globals()["read_routed_commits"] = real_reader
            print_arm(missing[0] == 3 and "names no commit in this clone" in missing[1] and exits == [3, 2]
                and short[0] == 3 and "parsed 1 of 2 listed commit(s)" in short[1],
                "TOOL-aLapsedWaiver-2 S5 a listed name that is no commit, and a log that is short, exit 3, and a conf that "
                "arms no rule exits 2", f"{missing!r}\n{exits!r}\n{short!r}")
            odd, o = build_fixture(root, "oddbytes", [
                {"msg": "init", "files": {"legs.json": legs, "src/a.txt": "0\n", SPEC1: "# TOOL-tFix-1 — one\n"}},
                {"msg": "fix: a", "files": {"src/a.txt": "1\n"}},
                {"msg": "docs: \x1e, \x1f and \x1d\n\nPass: none", "files": {"a b.md": "x\n", "c.md": "x\n"}},
                {"msg": "records: no file"}])
            set_fixture_conf(odd, LEG_MANIFEST="legs.json")
            try:
                read, bare = read_routed_commits(odd, ["HEAD"]), read_commits(odd, ["HEAD"], ("Pass",))
            except (Refusal, ValueError) as exc:
                read = bare = [{"sha": str(exc)}]
            with deviation_join.set_env_aside(GOV_DEFAULT_BRANCH="none"):
                beside = run_tip_verb(check_published_commits, odd, o[3], o[1:])
            print_arm([c["sha"] for c in read] == [c["sha"] for c in bare] == o[::-1]
                and [c["subject"] for c in read[:2]] == [c["subject"] for c in bare[:2]] == ["records: no file", "docs: \x1e, \x1f and \x1d"]
                and read[0]["paths"] == [] and read[1]["paths"] == ["a b.md", "c.md"] and read[1]["trailer"] == "none"
                and beside[0] == 1 and f"  {o[1][:8]} fix: a — no unit id — names no unit" in beside[1],
                "TOOL-aLapsedWaiver-2 S5 a subject holding the bytes 0x1d, 0x1e and 0x1f is read whole, and the bad commit beside it "
                "is refused", f"{read!r}\n{beside!r}")

            # A signed commit read through a runner that pins no setting, where git is told to show signatures. The signer is
            # a stub that prints one line, so no arm needs a key. Staged by `--no-show-signature` cut from the reader's call.
            def run_plain_git(at, argv) -> bytes:
                return subprocess.run(["git", "-C", str(at), *argv], capture_output=True, check=True,
                                      env={k: v for k, v in os.environ.items() if k not in GIT_ENV_LEAKS}).stdout

            signer = root / "signer"
            signer.write_bytes(b'#!/usr/bin/env bash\necho "signed by nobody" >&2\n')
            signer.chmod(0o755)
            for key, value in (("gpg.program", signer.as_posix()), ("log.showSignature", "true")):
                run_git(odd, "config", key, value)
            fields, _, body = run_git(odd, "cat-file", "commit", o[2]).partition(b"\n\n")
            signature = b"\ngpgsig -----BEGIN PGP SIGNATURE-----\n \n iQstub\n -----END PGP SIGNATURE-----\n\n"
            signed = run_git(odd, "hash-object", "-t", "commit", "-w", "--stdin", stdin=fields + signature + body).decode("ascii").strip()
            shown = run_plain_git(odd, ["log", "-1", "--format=%H", signed])
            try:
                got = [[(c["sha"], c.get("paths")) for c in read_commits(odd, [signed], ("Pass",), files=files, run=run_plain_git)]
                       for files in (False, True)]
            except ValueError as exc:
                got = str(exc)
            print_arm(b"signed by nobody" in shown and got == [[(signed, None), (o[1], None), (o[0], None)],
                    [(signed, ["a b.md", "c.md"]), (o[1], ["src/a.txt"]), (o[0], ["legs.json", SPEC1, "src/a.txt"])]],
                "TOOL-aLapsedWaiver-2 S5 a signed commit is read through a runner that does not pin log.showSignature, with its "
                "paths and without", f"{shown!r}\n{got!r}")
            # Each cause, with the local branch and without it, then the command that its reason names, and the ask again.
            causes = {"no HEAD of the remote": (("remote", "set-head", FX_REMOTE, "-d"), (fetch_all, set_head)),
                      "no ref of the named branch": (("update-ref", "-d", f"refs/remotes/{FX_REMOTE}/main"), (set_branches, f"git fetch {FX_REMOTE}"))}
            for n, (cause, (breaks, commands)) in enumerate(causes.items()):
                at = build_clone(f"cause{n}")
                run_git(at, *breaks)
                local = resolve_landed_tip(at)
                run_git(at, "checkout", "-q", "--detach")
                run_git(at, "branch", "-q", "-D", "main")
                run_git(at, "update-ref", f"refs/remotes/{FX_REMOTE}/stale", first)
                gone = resolve_landed_tip(at)
                for command in commands:
                    run_git(at, *command.replace("'", "").split()[1:])
                mended = resolve_landed_tip(at)
                print_arm(local[:2] == (old, "refs/heads/main") and gone[:2] == ("", "") and local[2] == gone[2]
                    and all(f"`{command}`" in gone[2] for command in commands) and mended == (old, f"refs/remotes/{FX_REMOTE}/main", ""),
                    f"TOOL-aLapsedWaiver-2 AC13 {cause}: the local branch answers with the reason, no local branch is "
                    f"no tip, and the commands the reason names end the cause", f"{local!r}\n{gone!r}\n{mended!r}")
            at = build_clone("single", "--single-branch", "--branch", "side")
            one = resolve_landed_tip(at)
            for command in (fetch_all, set_head):
                run_git(at, *command.replace("'", "").split()[1:])
            print_arm(one[:2] == ("", "") and set_head in one[2] and resolve_landed_tip(at) == (old, f"refs/remotes/{FX_REMOTE}/main", ""),
                "TOOL-aLapsedWaiver-2 AC13 in a single-branch clone the named commands give the remote's ref", repr(one))
            at = build_clone("alone")
            run_git(at, "remote", "remove", FX_REMOTE)
            alone = resolve_landed_tip(at)
            run_git(at, "branch", "-q", "-m", "main", "trunk")
            none = resolve_landed_tip(at)
            with deviation_join.set_env_aside(GOV_DEFAULT_BRANCH="trunk"):
                named = resolve_landed_tip(at)
            unmerged = run_tip_verb(check_merge_commits, at, [bad])
            print_arm(alone == (old, "refs/heads/main", "") and none[:2] == ("", "") and "export GOV_DEFAULT_BRANCH=<branch>" in none[2]
                and named == (old, "refs/heads/trunk", "") and unmerged[0] == 2 and none[2] in unmerged[1],
                "TOOL-aLapsedWaiver-2 AC5 AC13 with no remote the local default branch answers, the environment can name it, "
                "and a merge where none can be told exits 2 with the reason", f"{alone!r}\n{none!r}\n{named!r}\n{unmerged!r}")
            # Two remotes: the one asked is the branch's own, else the one the environment names.
            at = build_clone("two")
            run_git(at, "remote", "add", "up", source.as_uri())
            run_git(at, "update-ref", "refs/remotes/up/main", bad)
            run_git(at, "symbolic-ref", "refs/remotes/up/HEAD", "refs/remotes/up/main")
            asked = {}
            for name, env in (("own", {}), ("up", {"GOV_REMOTE": "up"}), ("none", {"GOV_REMOTE": "none"}), ("side", {"GOV_DEFAULT_BRANCH": "side"})):
                with deviation_join.set_env_aside(**env):
                    asked[name] = resolve_landed_tip(at)
            run_git(at, "checkout", "-q", "--detach")
            asked["detached"] = resolve_landed_tip(at)
            print_arm(asked["own"] == (old, f"refs/remotes/{FX_REMOTE}/main", "") and asked["up"] == (bad, "refs/remotes/up/main", "")
                and asked["side"] == (good, f"refs/remotes/{FX_REMOTE}/side", "")
                and asked["none"][:2] == asked["detached"][:2] == (old, "refs/heads/main")
                and "GOV_REMOTE names none" in asked["none"][2] and "export GOV_REMOTE=<remote>" in asked["detached"][2],
                "TOOL-aLapsedWaiver-2 AC13 of two remotes the branch's own is asked, GOV_REMOTE and GOV_DEFAULT_BRANCH "
                "choose another, and a refusal of the ladder is the reason beside the local branch", repr(asked))
            # A landing declaration the ladder refuses is no tip: the local main it would fall back to is the branch
            # the declaration says builds do not land on (TOOL-aNamedLanding-1).
            at = build_clone("landing")
            (at / ".governance").mkdir()
            (at / ".governance" / "landing-branch").write_bytes(b"land\nmain\n")
            run_git(at, "add", "-f", ".governance/landing-branch")
            tree = run_git(at, "write-tree").decode("ascii").strip()
            run_git(at, "update-ref", f"refs/remotes/{FX_REMOTE}/main",
                    run_git(at, "-c", "user.name=t", "-c", "user.email=t@e", "commit-tree", "-m", "d", tree).decode("ascii").strip())
            refused = resolve_landed_tip(at)
            with deviation_join.set_env_aside(GOV_DEFAULT_BRANCH="main"):
                named = resolve_landed_tip(at)
            print_arm(refused[:2] == ("", "") and refused[2].startswith(".governance/landing-branch at ")
                and named == (old, "refs/heads/main", refused[2]),
                "TOOL-aNamedLanding-1 a refused landing declaration is no tip, never the local main, and the environment "
                "can still name one", f"{refused!r}\n{named!r}")
            # A default branch that is not `main`, and a stale `origin/main` that must not pass for it.
            other, t = build_fixture(root, "trunksrc", [
                {"msg": "init", "files": {"legs.json": legs, "src/a.txt": "0\n", SPEC1: "# TOOL-tFix-1 — one\n"}},
                {"msg": "TOOL-tFix-1: trunk", "files": {"src/a.txt": "1\n"}}])
            run_git(other, "update-ref", "refs/heads/trunk", t[1])
            run_git(other, "symbolic-ref", "HEAD", "refs/heads/trunk")
            run_git(other, "update-ref", "refs/heads/main", t[0])
            at = build_clone("trunk", src=other)
            known = resolve_landed_tip(at)
            run_git(at, "remote", "set-head", FX_REMOTE, "-d")
            guess = resolve_landed_tip(at)
            print_arm(known == (t[1], f"refs/remotes/{FX_REMOTE}/trunk", "") and guess[:2] == ("", "") and set_head in guess[2]
                and f"{FX_REMOTE}/main" not in guess[2],
                "TOOL-aLapsedWaiver-2 AC13 a default branch that is not main is read from the remote's HEAD, and with none "
                f"a stale {FX_REMOTE}/main is never guessed", f"{known!r}\n{guess!r}")
            # A first push to a new, empty remote: a side branch, then the default branch, each list unpublished.
            at = build_clone("firstpush")
            run_git(at, "remote", "set-url", FX_REMOTE, "file:///nowhere")
            for ref in (f"refs/remotes/{FX_REMOTE}/HEAD", f"refs/remotes/{FX_REMOTE}/main"):
                run_git(at, "update-ref", "--no-deref", "-d", ref)
            listed = {k: run_git(at, "rev-list", x).decode("ascii").split() for k, x in (("side", good), ("main", old), ("bad", bad), ("red", red))}
            with deviation_join.set_env_aside(GOV_DEFAULT_BRANCH="main"):
                pushed = {k: run_tip_verb(check_published_commits, at, shas[0], shas) for k, shas in listed.items()}
            print_arm(pushed["side"][0] == pushed["main"][0] == 0 and "1 commit(s) graded · 2 left out, on refs/heads/main" in pushed["side"][1]
                and pushed["bad"][0] == 1 and f"  {bad[:8]} " in pushed["bad"][1] and old[:8] not in pushed["bad"][1],
                "TOOL-aLapsedWaiver-2 AC11 a first push of a side branch, then of the default branch, is not refused for "
                "what the local default branch holds, and a new bad commit is named alone", repr(pushed))
            try:
                globals()["read_lane_state"] = lambda _repo: (False, "")
                shut = [run_tip_verb(check_published_commits, root / "landed", red, [red]),
                        run_tip_verb(check_merge_commits, root / "landed", [red])]
                with deviation_join.set_env_aside(GOV_DEFAULT_BRANCH="main"):
                    shut.append(run_tip_verb(check_published_commits, at, red, [red]))
                run_git(at, "checkout", "-q", "--detach")
                run_git(at, "branch", "-q", "-D", "main")
                shut.append(run_tip_verb(check_published_commits, at, red, [red]))
                all_of = run_tip_verb(check_published_commits, at, bad, listed["bad"])
            finally:
                globals()["read_lane_state"] = orig_lane
            print_arm([rc for rc, _out in shut] == [1, 1, 1, 0] and all("no unit id — names no unit" in out for _rc, out in shut[:3])
                and all_of[0] == 1 and f"  {old[:8]} " in all_of[1] and "what has landed cannot be told: " in all_of[1],
                "TOOL-aLapsedWaiver-2 AC11 the lane key off refuses a red fix under the remote's ref, at the push and at a merge, and under "
                "the local one, and admits it where no tip can be told, where every listed commit is graded and "
                "the reason is printed", f"{shut!r}\n{all_of!r}")

        # ---- TOOL-aLapsedWaiver-3 AC1-AC5 AC11 AC12 AC14 AC15 AC16: what has landed is filed once and blocks nobody.
        # Each fixture is a repository with a bare remote, its commits landed. Staged by the landed half put back into
        # the exit, by the mark ignored, by the mark read as landed, by the local branch not asked, by
        # `landed=False` over all of HEAD, and by a line that does not parse dropped with its mark kept.
        debt, good_msg = derive_debt_path({"memory_root": "memory"}), "TOOL-tFix-1: good"
        started = {"msg": "init", "date": OLD_EPOCH, "files": {"legs.json": legs, "src/a.txt": "0\n", SPEC1: "# TOOL-tFix-1 — one\n"}}

        def add_commit(at, msg, files=None, *flags) -> str:
            for path, text in ({"src/a.txt": f"{msg}\n"} if files is None else files).items():
                (at / path).parent.mkdir(parents=True, exist_ok=True)
                if text is None:
                    (at / path).unlink()
                else:
                    (at / path).write_bytes(text.encode("utf-8"))
                run_git(at, "add", "-A", "--", path)
            run_git(at, "-c", "user.name=T", "-c", "user.email=t@e", "commit", "-q", "--no-verify", "-m", msg, *flags)
            return run_git(at, "rev-parse", "HEAD").decode("ascii").strip()

        def write_landing(at, branch="main") -> None:
            run_git(at, "push", "-q", "--no-verify", FX_REMOTE, f"HEAD:refs/heads/{branch}")
            run_git(at, "fetch", "-q", FX_REMOTE)

        def build_debt_repo(name, commits, branch="main", remote=True) -> tuple:
            at, shas = build_fixture(root, name, [started, *commits], branch=branch)
            run_git(at, "config", "core.autocrlf", "false")
            run_git(at, "reset", "-q", "--hard")
            set_fixture_conf(at, LEG_MANIFEST="legs.json")
            if remote:
                run_git(root, "init", "-q", "--bare", "--template=", "-b", branch, f"{name}.git")
                run_git(at, "remote", "add", "origin", (root / f"{name}.git").as_uri())
                write_landing(at, branch)
                run_git(at, "remote", "set-head", FX_REMOTE, "-a")
            return at, shas

        def run_leg(at, env=None, **gov) -> tuple:
            return run_check(at, env, **{"GOV_DEFAULT_BRANCH": "", **gov})

        def run_debt(at, verb, **gov) -> tuple:
            with deviation_join.set_env_aside(("GOV_REMOTE", "GOV_DEFAULT_BRANCH"), **gov):
                return run_tip_verb(verb, at)

        def read_body(at) -> bytes:
            return (at / debt).read_bytes() if (at / debt).is_file() else b""

        def read_debt(at) -> list:
            """The mark line and the rows of the file in the working tree, none where there is no file."""
            return read_body(at).decode("utf-8").split("\n")[1:-1]

        def read_listed(out) -> tuple:
            """The sha8 of each commit listed ahead of the LANDED list, and of each in it."""
            return tuple([ln.split()[0] for ln in half.split("\n") if ln.startswith("  ")]
                         for half in (out + f"\n{SAY}: LANDED — on").split(f"{SAY}: LANDED — on")[:2])

        def render_row(sha, landing, finding="names no unit") -> str:
            return f"{sha}\t{landing}\t{finding}"

        at, s = build_debt_repo("debt1", [{"msg": "fix: a", "files": {"src/a.txt": "1\n"}}])
        bad = s[1]
        add_commit(at, good_msg)
        first, filed = run_leg(at), run_debt(at, write_debt_file)
        after = run_leg(at)
        print_arm(first[0] == 0 and read_listed(first[1]) == ([], [bad[:8]]) and "1 not filed · 0 row(s)" in first[1]
            and filed[0] == 0 and read_debt(at) == [f"{DEBT_MARK}\t{bad}", render_row(bad, bad)]
            and after[0] == 0 and read_listed(after[1]) == ([], []) and "0 not filed · 1 row(s)" in after[1],
            "TOOL-aLapsedWaiver-3 AC1 a landed violation is printed under LANDED and blocks nothing, and once filed it "
            "is only counted", f"{first[1]}\n{filed!r}\n{after[1]}")
        fresh, tip = add_commit(at, "fix: b"), run_git(at, "rev-parse", f"refs/remotes/{FX_REMOTE}/main").decode("ascii").strip()
        got = {name: run_leg(at, {"GATE_PUSH_BASE": base})
               for name, base in (("none", ""), ("tip", tip), ("zeros", "0" * 40), ("absent", "12" * 20))}
        run_git(at, "checkout", "-q", "--detach", tip)
        held = {name: run_leg(at, {"GATE_PUSH_BASE": base})[0]
                for name, base in (("before", s[0]), ("at", bad), ("zeros", "0" * 40), ("none", ""))}
        print_arm(all(rc == 1 and read_listed(out)[0] == [fresh[:8]] for rc, out in got.values())
            and got["tip"][1].startswith(f"{SAY}: RANGE ") and got["zeros"][1].startswith(f"{SAY}: UNLANDED past ")
            and held == {"before": 1, "at": 0, "zeros": 0, "none": 0},
            "TOOL-aLapsedWaiver-3 AC2 a commit that has not landed blocks under every base, and a landed one only in a "
            "range that names it", f"{got!r}\n{held!r}")

        at, s = build_debt_repo("debt3", [{"msg": "fix: a", "files": {"src/a.txt": "1\n"}},
            {"msg": "docs", "files": {"README.md": "x\n"}, "parent": 1},
            {"msg": "Merge side", "files": {"src/a.txt": "1\n"}, "parent": 3, "merge": [2]},
            {"msg": "fix: on main", "files": {"src/a.txt": "2\n"}}])
        filed = run_debt(at, write_debt_file)
        want = [f"{DEBT_MARK}\t{s[4]}", render_row(s[1], s[3]), render_row(s[4], s[4])]
        body, again = read_body(at), []
        for base in ("", s[1], s[4], "0" * 40):
            with deviation_join.set_env_aside(GATE_PUSH_BASE=base):
                again.append(run_debt(at, write_debt_file)[0] == 0 and read_body(at) == body)
        cost = []
        for shas in ([s[1]], [s[1], s[4]]):
            before = GIT_SPAWNS[0]
            cost.append((len(derive_landing(at, [s[4]], shas)), GIT_SPAWNS[0] - before))
        print_arm(filed[0] == 0 and read_debt(at) == want and all(again) and cost == [(1, 1), (2, 1)],
            "TOOL-aLapsedWaiver-3 AC3 the merge is the landing of what it brought in and a commit of main its own, a second "
            f"write under any base keeps the bytes, and the landings of one row and of two cost one git call ({cost})",
            f"{filed!r}\n{read_debt(at)!r}\n{want!r}\n{again!r}")

        at, s = build_debt_repo("debt4", [{"msg": good_msg, "files": {"src/a.txt": "1\n"}},
                                          {"msg": "TOOL-tFix-2: early", "files": {"src/a.txt": "2\n"}}])
        run_debt(at, write_debt_file)
        row = read_debt(at)[1]
        run_git(at, "add", "--", debt)
        add_commit(at, "the debt file", {})
        add_commit(at, "the spec goes", {SPEC1: None})
        add_commit(at, "a late spec", {SPEC2: "# TOOL-tFix-2 — two\n"})
        write_landing(at)
        name, judged = "check_commit_rules", []
        real_rules = globals()[name]
        globals()[name] = lambda repo, rules, commits, id_map, landed: (
            judged.extend(c["sha"] for c in commits), real_rules(repo, rules, commits, id_map, landed))[1]
        try:
            seen = run_leg(at)
            filed, checked = (run_debt(at, verb) for verb in (write_debt_file, check_debt_file))
        finally:
            globals()[name] = real_rules
        print_arm(seen[0] == 0 and read_listed(seen[1]) == ([], []) and filed[0] == checked[0] == 0
            and read_debt(at)[1:] == [row] and judged and not set(judged) & set(s),
            "TOOL-aLapsedWaiver-3 AC4 a spec that moves later judges no commit up to the mark again, and a filed row keeps "
            "its bytes", f"{seen[1]}\n{filed!r}\n{checked!r}\n{judged!r}\n{read_debt(at)!r}")

        at, s = build_debt_repo("debt5", [{"msg": good_msg, "files": {"src/a.txt": "1\n"}}, {"msg": "fix: a", "files": {"src/a.txt": "2\n"}}])
        fresh = add_commit(at, "fix: b")
        run_debt(at, write_debt_file)
        body = read_body(at).decode("utf-8")
        lines = {"a good commit": render_row(s[1], s[1]), "not landed": render_row(fresh, fresh), "no commit": render_row("ab" * 20, s[2]),
                 "another finding": render_row(s[2], s[2], "L1 size: 9"), "a landing without it": render_row(s[2], s[1]),
                 "no tab": f"{s[2]} names no unit", "a second mark": f"{DEBT_MARK}\t{s[1]}"}
        wrong = {}
        for case, line in lines.items():
            (at / debt).write_bytes((body + line + "\n").encode("utf-8"))
            rc, out = run_debt(at, check_debt_file)
            mended = (run_debt(at, write_debt_file)[0], read_body(at).decode("utf-8") == body)
            if not (rc == 1 and f"  {line} — " in out and "--debt-write`" in out and mended == (0, True)):
                wrong[case] = (rc, out, mended)
        for case, text, want in (("a mark not landed", body.replace(s[2], fresh, 1), 1), ("no mark", body.replace(DEBT_MARK, "# "), 1),
                                 ("a row taken out", body.replace(render_row(s[2], s[2]) + "\n", ""), 0),
                                 ("an older mark", body.replace(s[2], s[0], 1), 0), ("no file", None, 0)):
            (at / debt).unlink() if text is None else (at / debt).write_bytes(text.encode("utf-8"))
            rc, out = run_debt(at, check_debt_file)
            if rc != want:
                wrong[case] = (rc, out)
        print_arm(len(lines) == 7 and not wrong, "TOOL-aLapsedWaiver-3 AC5 AC15 the check refuses each line that is no landed "
            "violation and the write takes it out, and a missing row, an older mark and no file pass", repr(wrong))

        at, s = build_debt_repo("debt11", [{"msg": "fix: a", "files": {"src/a.txt": "1\n"}},
            {"msg": "fix: r\n\nRed-fix: leg one", "files": {"src/a.txt": "2\n"}}], branch="trunk")
        run_git(at, "update-ref", f"refs/remotes/{FX_REMOTE}/main", s[0])
        run_git(at, "remote", "set-head", FX_REMOTE, "-d")
        run_git(at, "checkout", "-q", "--detach")
        run_git(at, "branch", "-q", "-D", "trunk")
        try:
            globals()["read_lane_state"] = lambda _repo: (False, "")
            shut = run_leg(at)
        finally:
            globals()["read_lane_state"] = orig_lane
        idle = [run_debt(at, verb) for verb in (write_debt_file, check_debt_file)]
        for command in (fetch_all, set_head):
            run_git(at, *command.replace("'", "").split()[1:])
        mended = run_leg(at)
        print_arm(shut[0] == 1 and read_listed(shut[1]) == ([s[1][:8]], []) and set_head in shut[1] and f"{FX_REMOTE}/main" not in shut[1]
            and shut[1].startswith(f"{SAY}: UNLANDED, all of HEAD") and [rc for rc, _out in idle] == [0, 0] and not (at / debt).exists()
            and mended[0] == 0 and f"LANDED on refs/remotes/{FX_REMOTE}/trunk" in mended[1],
            "TOOL-aLapsedWaiver-3 AC11 where no tip can be told all of HEAD blocks with the reason, no stale main is "
            "guessed, a landed red fix stands with the lane key off, and both verbs write nothing", f"{shut!r}\n{idle!r}\n{mended!r}")

        at, s = build_debt_repo("debt12", [{"msg": good_msg, "files": {"src/a.txt": "1\n"}}])
        add_commit(at, good_msg)
        name, handed = "check_deviation_join", []
        real_join = globals()[name]
        globals()[name] = lambda _repo, _conf, read: (handed.append([(m, label, [c["sha"] for c in cs]) for m, label, cs in read]), ([], 0))[1]
        try:
            for base in ("", s[1]):
                run_leg(at, {"GATE_PUSH_BASE": base})
        finally:
            globals()[name] = real_join
        order = run_git(at, "rev-list", "HEAD").decode("ascii").split()
        print_arm(handed == [[("WHOLE", "WHOLE", order)], [("RANGE", f"RANGE {s[1][:8]}..{order[0][:8]}", order[:1]),
                                                          ("WHOLE", "WHOLE beside RANGE", order)]],
            "TOOL-aLapsedWaiver-3 AC12 the deviation join is handed the whole history, and the range beside it where a base "
            "names a commit", repr(handed))

        # No remote, then a remote whose default branch this clone cannot read: the local branch says what has landed.
        at, s = build_debt_repo("debt14", [{"msg": "fix: a", "files": {"src/a.txt": "1\n"}}], remote=False)
        alone = run_leg(at)
        run_debt(at, write_debt_file)
        kept = read_body(at)
        marked = add_commit(at, "the debt file", {debt: kept.decode("utf-8")})
        run_git(at, "checkout", "-q", "-b", "work")
        fresh = add_commit(at, "fix: b")
        beside = run_leg(at)
        run_git(at, "checkout", "-q", "main")
        add_commit(at, "the debt file, amended", {}, "--amend")
        run_debt(at, write_debt_file)
        run_git(at, "checkout", "-q", "-f", "work")
        amended = run_leg(at)
        run_git(at, "checkout", "-q", "main")
        on_main = add_commit(at, "fix: c")
        landed, ranged = run_leg(at), run_leg(at, {"GATE_PUSH_BASE": f"{on_main}~1"})
        red = add_commit(at, "fix: d\n\nRed-fix: leg one")
        try:
            globals()["read_lane_state"] = lambda _repo: (False, "")
            shut = run_leg(at, {"GATE_PUSH_BASE": on_main})
        finally:
            globals()["read_lane_state"] = orig_lane
        print_arm(alone[0] == 0 and "LANDED on refs/heads/main" in alone[1] and read_listed(alone[1]) == ([], [s[1][:8]])
            and beside[0] == 1 and read_listed(beside[1]) == ([fresh[:8]], [])
            and amended[0] == 1 and fresh[:8] in read_listed(amended[1])[0] and landed[0] == 0 and on_main[:8] in read_listed(landed[1])[1]
            and ranged[0] == 1 and ranged[1].startswith(f"{SAY}: RANGE ") and shut[0] == 1
            and f"  {red[:8]} fix: d — no unit id — names no unit" in shut[1],
            "TOOL-aLapsedWaiver-3 AC14 with no remote the local default branch has landed and a branch beside it blocks, the "
            "mark letting nothing through; a range blocks on it and asks the lane key",
            "\n".join(out for _rc, out in (alone, beside, amended, landed, ranged, shut)))
        states = {"an empty remote": (), "a side branch alone": (("push", "-q", "--no-verify", FX_REMOTE, "main:side"), ("fetch", "-q", FX_REMOTE)),
                  "two remotes": (("push", "-q", "--no-verify", FX_REMOTE, "main"), ("fetch", "-q", FX_REMOTE), ("remote", "set-head", FX_REMOTE, "-a"),
                                  ("remote", "add", "up", "file:///nowhere"), ("checkout", "-q", "--detach"))}
        for n, (state, steps) in enumerate(states.items()):
            at, s = build_debt_repo(f"debt14{n}", [{"msg": "fix: a", "files": {"src/a.txt": "1\n"}}], remote=False)
            run_debt(at, write_debt_file)
            kept = read_body(at)
            run_git(at, "tag", "tip", add_commit(at, "the debt file", {debt: kept.decode("utf-8")}))
            run_git(root, "init", "-q", "--bare", "--template=", "-b", "main", f"debt14{n}.git")
            run_git(at, "remote", "add", "origin", (root / f"debt14{n}.git").as_uri())
            for step in steps:
                run_git(at, *step)
            old = [run_leg(at, {"GATE_PUSH_BASE": base}) for base in ("", "0" * 40)]
            run_git(at, "checkout", "-q", "--detach")
            fresh = add_commit(at, "fix: b")
            new = [run_leg(at, {"GATE_PUSH_BASE": base}) for base in ("", "0" * 40)]
            idle = [run_debt(at, verb)[0] for verb in (write_debt_file, check_debt_file)]
            run_git(at, "branch", "-q", "-f", "main", s[0])      # behind the file's mark
            idle += [run_debt(at, verb)[0] for verb in (write_debt_file, check_debt_file)]
            print_arm(all(rc == 0 and "refs/heads/main says what has landed: " in out and (f"`git fetch {FX_REMOTE} " in out or "export GOV_REMOTE" in out)
                          for rc, out in old) and all(rc == 1 and read_listed(out)[0] == [fresh[:8]] for rc, out in new)
                and idle == [0] * 4 and read_body(at) == kept,
                f"TOOL-aLapsedWaiver-3 AC14 {state}: the local branch says what has landed, with the command that ends it, a new "
                "bad commit alone blocks, and neither verb touches the file", f"{old!r}\n{new!r}\n{idle!r}")
        later = add_commit(at, "fix: e")
        write_landing(at)
        chosen, filed = run_leg(at, GOV_REMOTE=FX_REMOTE), run_debt(at, write_debt_file, GOV_REMOTE=FX_REMOTE)
        print_arm(chosen[0] == 0 and f"LANDED on refs/remotes/{FX_REMOTE}/main" in chosen[1] and filed[0] == 0
            and render_row(later, later) in read_debt(at),
            "TOOL-aLapsedWaiver-3 AC14 of two remotes GOV_REMOTE names the one that says what has landed, and the write files "
            "the row", f"{chosen!r}\n{filed!r}")

        # Two branches that merged each other: 2 on `work` and 3 on main, 4 and 5 the merges, so HEAD at 4 and the tip at 5
        # have two best merge bases. What either holds has landed. Staged by one merge base taken for all of them.
        at, s = build_fixture(root, "cross", [started, {"msg": "fix: work", "files": {"src/w.txt": "1\n"}},
            {"msg": "fix: main", "files": {"src/m.txt": "1\n"}, "parent": 1},
            {"msg": "Merge main", "files": {"src/m.txt": "1\n"}, "parent": 2, "merge": [3]},
            {"msg": "Merge work", "files": {"src/w.txt": "1\n"}, "parent": 3, "merge": [2]}])
        set_fixture_conf(at, LEG_MANIFEST="legs.json")
        run_git(at, "remote", "add", "origin", "file:///nowhere")
        for ref, sha in ((f"refs/remotes/{FX_REMOTE}/main", s[4]), ("refs/heads/main", s[4]), ("refs/heads/work", s[3])):
            run_git(at, "update-ref", ref, sha)
        run_git(at, "symbolic-ref", f"refs/remotes/{FX_REMOTE}/HEAD", f"refs/remotes/{FX_REMOTE}/main")
        run_git(at, "symbolic-ref", "HEAD", "refs/heads/work")
        (at / debt).parent.mkdir(parents=True)
        both = [render_row(s[1], s[1]), render_row(s[2], s[2])]
        crossed = {}
        for case, mark, rows, listed, clean in (("no file", "", [], {1, 2}, 0), ("a mark on work", s[1], [], {2}, 0), ("a mark on main", s[2], [], {1}, 0),
                                                ("both rows", s[2], both, set(), 0), ("a row not landed", s[1], [render_row(s[3], s[3])], {2}, 1)):
            body = "\n".join([DEBT_HEADER, f"{DEBT_MARK}\t{mark}", *rows, ""]).encode("utf-8") if mark else b""
            if mark:
                (at / debt).write_bytes(body)
            seen, checked, wrote = run_leg(at), run_debt(at, check_debt_file), run_debt(at, write_debt_file)
            if not (seen[0] == 0 and read_listed(seen[1])[0] == [] and set(read_listed(seen[1])[1]) == {s[n][:8] for n in listed}
                    and checked[0] == clean and wrote[0] == 0 and "nothing written: " in wrote[1]
                    and all(x[:8] in wrote[1] for x in s[1:3]) and read_body(at) == body):
                crossed[case] = (seen, checked, wrote)
        run_git(at, "update-ref", f"refs/remotes/{FX_REMOTE}/main", s[3])
        (at / debt).unlink()
        linear = run_debt(at, write_debt_file)
        print_arm(len(derive_landed_points(at, s[4])) == 2 and not crossed and linear[0] == 0
            and read_debt(at) == [f"{DEBT_MARK}\t{s[3]}", render_row(s[1], s[1]), render_row(s[2], s[3])],
            "TOOL-aLapsedWaiver-3 S1 S3 S4 where HEAD and the tip have two merge bases the leg lists what either holds, the check takes a "
            "mark and a row that either holds, and the write leaves the file until a landing with one", f"{crossed!r}\n{linear!r}\n{read_debt(at)!r}")
        # The way out that a refusal prints there, followed as it is printed: the merge, which leaves one merge base, then the
        # write. Staged by the write named alone, whatever the number of landed points.
        run_git(at, "update-ref", f"refs/remotes/{FX_REMOTE}/main", s[4])
        run_git(at, "reset", "-q", "--hard")
        (at / debt).write_bytes("\n".join([DEBT_HEADER, f"{DEBT_MARK}\t{s[1]}", render_row(s[3], s[3]), ""]).encode("utf-8"))
        refused = run_debt(at, check_debt_file)
        steps = re.findall(r"`(git merge \S+|python [^`]+ --debt-write)`", refused[1].rstrip("\n").split("\n")[-1])
        if len(steps) == 2 and steps[0].startswith("git "):
            run_git(at, "-c", "user.name=T", "-c", "user.email=t@e", *steps[0].split()[1:], "--no-edit", "--no-verify")
        followed = run_debt(at, write_debt_file), run_debt(at, check_debt_file)
        print_arm(refused[0] == 1 and steps == [f"git merge refs/remotes/{FX_REMOTE}/main",
                                                f"python {render_kit_path(at, 'routed_commits.py')} --debt-write"]
            and [rc for rc, _out in followed] == [0, 0] and read_debt(at) == [f"{DEBT_MARK}\t{s[4]}", render_row(s[2], s[2])],
            "TOOL-aLapsedWaiver-3 S12 where HEAD and the tip have two merge bases a refused file names the merge that comes before "
            "the write, and the two steps end the refusal", f"{refused!r}\n{steps!r}\n{followed!r}\n{read_debt(at)!r}")

        # The same shape with a debt file committed at each merge base, so each reader of the landed copies must read both: the
        # rows that no check judges again, the lines that do not parse, and the landing that a row names. Each file holds one
        # row that today's rules would not give. Staged by each of the three reading the first landed point alone.
        at, s = build_debt_repo("crossdebt", [{"msg": f"fix: {n}", "files": {"src/a.txt": f"{n}\n"}} for n in "ab"])
        old_rows = [render_row(sha, sha, "a rule of its day") for sha in s[1:]]
        torn_lines = ["a torn line of work", "a torn line of main"]
        ends = []
        for row, torn_line in zip(old_rows, torn_lines):
            run_git(at, "checkout", "-q", "--detach", s[2])
            ends.append(add_commit(at, "docs", {debt: "\n".join([DEBT_HEADER, f"{DEBT_MARK}\t{s[2]}", row, torn_line, ""])}))
        merges = [run_git(at, "-c", "user.name=T", "-c", "user.email=t@e", "commit-tree", f"{one}^{{tree}}", "-p", one, "-p", two,
                          "-m", "Merge").decode("ascii").strip() for one, two in (ends, ends[::-1])]
        run_git(at, "checkout", "-q", "--detach", merges[0])
        run_git(at, "update-ref", f"refs/remotes/{FX_REMOTE}/main", merges[1])
        seen, judged = run_leg(at), {}
        for case, rows in (("the rows of both", old_rows), ("a landing on work", [render_row(s[1], ends[0])]),
                           ("a landing on main", [render_row(s[1], ends[1])])):
            (at / debt).write_bytes("\n".join([DEBT_HEADER, f"{DEBT_MARK}\t{s[2]}", *rows, ""]).encode("utf-8"))
            judged[case] = run_debt(at, check_debt_file)
        print_arm(sorted(derive_landed_points(at, merges[1])) == sorted(ends) and seen[0] == 0
            and all(f"{SAY}: LANDED — a line of {debt} does not parse, and a later landing files its commit again: {ln}\n" in seen[1] + "\n"
                    for ln in torn_lines)
            and [rc for rc, _out in judged.values()] == [0] * 3 and "2 row(s), 0 judged" in judged["the rows of both"][1]
            and all("1 row(s), 1 judged" in judged[f"a landing on {end}"][1] for end in ("work", "main")),
            "TOOL-aLapsedWaiver-3 S1 S5 with a debt file at each of two merge bases the check judges no row of either and takes a "
            "landing that one of them holds, and the leg prints the line of each that does not parse", f"{seen!r}\n{judged!r}")

        # A landed file with a line that does not parse, its sha readable or not; then rows no landed commit holds.
        for case, broken in (("a readable sha", "{} names no unit"), ("no sha", "<<<<<<< HEAD")):
            at, s = build_debt_repo("debt15" + case[0], [{"msg": f"fix: {n}", "files": {"src/a.txt": f"{n}\n"}} for n in "ab"])
            run_debt(at, write_debt_file)
            full, line = read_debt(at), broken.format(s[1][:8])
            add_commit(at, "a torn file", {debt: "\n".join([DEBT_HEADER, full[0], line, full[2], ""])})
            write_landing(at)
            seen, torn, filed = run_leg(at), run_debt(at, check_debt_file), run_debt(at, write_debt_file)
            print_arm(seen[0] == 0 and any(ln.startswith(f"{SAY}: LANDED — a line of {debt} does not parse") and ln.endswith(f": {line}")
                                           for ln in seen[1].split("\n"))
                and torn[0] == 1 and filed[0] == 0 and line in filed[1] and read_debt(at)[1:] == [full[2], full[1]]
                and run_debt(at, check_debt_file)[0] == 0,
                f"TOOL-aLapsedWaiver-3 AC15 a landed line that does not parse, {case}: the leg prints it, and the write files "
                "its commit again and keeps the other row", f"{seen[1]}\n{torn!r}\n{filed!r}\n{read_debt(at)!r}")
        at, s = build_debt_repo("debt15c", [{"msg": good_msg, "files": {"src/a.txt": "1\n"}}, {"msg": "the spec goes", "files": {SPEC1: None}},
                                            {"msg": "fix: a", "files": {"src/a.txt": "2\n"}}])
        run_debt(at, write_debt_file)
        two = read_debt(at)
        add_commit(at, "the spec is back", {SPEC1: "# TOOL-tFix-1 — one\n"})
        write_landing(at)
        stale, filed = run_debt(at, check_debt_file), run_debt(at, write_debt_file)
        print_arm(two[1:] == [render_row(s[1], s[1], "TOOL-tFix-1 — no spec defines it at HEAD"), render_row(s[3], s[3])]
            and stale[0] == 1 and two[1] in stale[1] and "it breaks none" in stale[1] and filed[0] == 0
            and read_debt(at)[1:] == two[2:] and run_debt(at, check_debt_file)[0] == 0,
            "TOOL-aLapsedWaiver-3 AC15 while no landed commit holds the file its rows are judged again, and one that no "
            "longer holds is refused and then dropped", f"{two!r}\n{stale!r}\n{filed!r}")

        # Each history that no verb may judge, the file left as it stands; then a landing that names no id.
        run_git(root, "clone", "-q", "--template=", "--depth", "1", (root / "debt15c.git").as_uri(), "debt16")
        cut = root / "debt16"
        set_fixture_conf(cut)
        (cut / debt).parent.mkdir(parents=True, exist_ok=True)
        (cut / debt).write_bytes((at / debt).read_bytes())
        kept, got = (at / debt).read_bytes(), {"a shallow clone": [run_debt(cut, verb) for verb in (write_debt_file, check_debt_file)]}
        set_fixture_conf(at, FAMILIES="kickoff:KICK")
        got["no spec defines an id"] = [run_debt(at, verb) for verb in (write_debt_file, check_debt_file)]
        set_fixture_conf(at)
        (at / debt).write_bytes(kept.replace(read_debt(at)[0].encode("ascii"), f"{DEBT_MARK}\t{s[0]}".encode("ascii")))
        older = (at / debt).read_bytes()
        real_reader = globals()["read_routed_commits"]
        globals()["read_routed_commits"] = lambda *a: real_reader(*a)[1:]
        try:
            got["a cut log"] = [run_debt(at, verb) for verb in (write_debt_file, check_debt_file)]
        finally:
            globals()["read_routed_commits"] = real_reader
        same = (cut / debt).read_bytes() == kept and (at / debt).read_bytes() == older
        docs = add_commit(at, "docs", {"README.md": "docs\n"})
        write_landing(at)
        filed = run_debt(at, write_debt_file)
        print_arm(all([rc for rc, _out in pair] == [2, 2] for pair in got.values()) and len(got) == 3 and same
            and filed[0] == 0 and read_debt(at) == [f"{DEBT_MARK}\t{docs}", *two[2:]],
            "TOOL-aLapsedWaiver-3 AC16 both verbs refuse a shallow clone, specs that define no id and a cut log, and leave "
            "the file; a landing that names no id moves the mark", f"{got!r}\n{same}\n{filed!r}\n{read_debt(at)!r}")
        # The same cut log over a debt file that landed, its mark one landing behind, the state of each later run, and
        # over no file. Staged by the check reading the log of the unsettled rows alone, and by its return for no file first.
        landed_body = read_body(at)
        add_commit(at, "the debt file", {debt: landed_body.decode("utf-8")})
        write_landing(at)
        cuts = {}
        for state in ("landed", "no file"):
            if state == "no file":
                (at / debt).unlink()
            full = run_debt(at, check_debt_file)[0]
            globals()["read_routed_commits"] = lambda *a: real_reader(*a)[1:]
            try:
                cuts[state] = (full, [run_debt(at, verb) for verb in (write_debt_file, check_debt_file)], read_body(at))
            finally:
                globals()["read_routed_commits"] = real_reader
        print_arm([(full, [rc for rc, _out in pair], left) for full, pair, left in cuts.values()]
                  == [(0, [2, 2], landed_body), (0, [2, 2], b"")]
            and all("truncated stream" in out for _full, pair, _left in cuts.values() for _rc, out in pair),
            "TOOL-aLapsedWaiver-3 AC16 a cut log is refused by both verbs where every row has landed, and where there is no file", repr(cuts))
        # Where there is nothing to do: each key blank, no conf, and a HEAD that shares no commit with what landed. Staged
        # by the loop over the keys cut, by the conf read with no test that it is there, and by no landed point let through.
        (at / debt).write_bytes(landed_body)
        idle, conf = {}, at / ".memory-tree.conf"
        for state, said in (("ROUTED_PATHS", "ROUTED_PATHS is blank or absent"), ("ROUTED_COMMIT_CUTOFF", "ROUTED_COMMIT_CUTOFF is blank or absent"),
                            ("no conf", "blank or absent"), ("an orphan", "nothing here has landed")):
            set_fixture_conf(at, LEG_MANIFEST="legs.json", **({state: ""} if state.startswith("ROUTED_") else {}))
            if state == "no conf":
                conf.unlink()
            if state == "an orphan":
                run_git(at, "checkout", "-q", "--detach", run_git(at, "-c", "user.name=T", "-c", "user.email=t@e", "commit-tree", "HEAD^{tree}",
                                                                  "-m", "alone").decode("ascii").strip())
            got = [run_debt(at, verb) for verb in (write_debt_file, check_debt_file)]
            if not (all(rc == 0 and said in out for rc, out in got) and read_body(at) == landed_body):
                idle[state] = got
        print_arm(not idle and SPEC1 in run_git(at, "ls-tree", "-r", "--name-only", "HEAD").decode("utf-8"),
            "TOOL-aLapsedWaiver-3 S5 both verbs exit 0, say why and leave the file where a key is blank, where there is no conf and "
            "where HEAD holds nothing that has landed", repr(idle))

        # ---- TOOL-aLapsedWaiver-1 AC13: a fix cannot exempt itself. A fixture kit declares src/out.txt as a
        # hundred copies of src/in.txt, its check the kit's `[check]` argv. The first commit is the control: a
        # large FRESH render is left out, so the reds below are not a fixture that never asks. Staged by the rows
        # read at the graded commit with no rule on a changed kit.toml: the last three of the first five pass. The two
        # after them hold L2's half: staged by the fresh paths left in it, and by the question asked over L1 alone.
        from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
        try:
            resolve_kit_dir("run-gates", "regen.py", KIT)
            above = next(d for d in KIT.parents if (d / ".git").exists())
        except (LookupError, StopIteration):
            print("  ok   — TOOL-aLapsedWaiver-1 AC13 NOT GRADED: no run-gates kit holds regen.py in a repository beside "
                  "this kit, so no commit was asked for its fresh files")
        else:
            tool_rel = KIT.parent.relative_to(above).as_posix()
            home = f"{'' if tool_rel == '.' else tool_rel + '/'}gen/"
            toml, passing = f"{home}kit.toml", '["python", "-c", "pass"]'
            check = json.dumps(["python", "-c", "import sys; sys.exit(open('src/out.txt').read() != open('src/in.txt').read() * 100)"])
            row = '\n[[generated]]\npath = "{}"\n'
            declared = f'id = "gen"\n\n[check]\nargv = {check}\n' + row.format("src/out.txt")
            own_row = f"write = {passing}\ncheck = {passing}\nstage = 1\n"
            by_hand = "z\n" * 100
            # A guarded file with a check of its own, in the first parent: `.governance/` is guarded with no policy kit too.
            policy_json = ".governance/policy.json"
            same = json.dumps(["python", "-c", f"import sys; sys.exit(open('{policy_json}').read() != open('src/in.txt').read())"])
            declared += row.format(policy_json) + f"write = {passing}\ncheck = {same}\nstage = 1\n"
            repo, s = build_fixture(root, "freshgen", [
                {"msg": "init", "date": OLD_EPOCH, "files": {toml: declared, "src/in.txt": "a\n", "src/out.txt": "a\n" * 100,
                    "src/big.txt": "a\n" * 100, policy_toml: "x = 1\n", policy_json: "a\n", SPEC1: "# TOOL-tFix-1 — one\n"}},
                *({"msg": fix_msg.format(n), "parent": 1, "files": files} for n, files in (
                    ("fresh", {"src/in.txt": "b\n", "src/out.txt": "b\n" * 100}),
                    ("by hand", {"src/out.txt": by_hand}),
                    ("own row, guarded", {policy_toml: "x = 2\n", toml: declared + row.format(policy_toml) + own_row}),
                    ("own row over a folder", {"src/big.txt": by_hand, toml: declared + row.format("src") + own_row}),
                    ("own check", {"src/out.txt": by_hand, toml: declared.replace(check, passing)}),
                    ("guarded, fresh", {"src/in.txt": "b\n", policy_json: "b\n"}),
                    ("guarded, by hand", {policy_json: "z\n"}))),
            ])
            set_fixture_conf(repo, ROUTED_PATHS=f"src/ {home}")
            got = [run_limits_verb(repo, sha) for sha in s[1:]]
            said = "".join(f"rc {rc} · {out}" for rc, out in got)
            print_arm(got[0][0] == 0 and "is inside all four" in got[0][1]
                and got[1][0] == 1 and f"L1 size: 200 line(s) over 1 path(s){bound} · counted, its check did not pass: src/out.txt\n"
                in got[1][1],
                "TOOL-aLapsedWaiver-1 S3 a large generated file that equals its fresh render is left out of L1, and one "
                "edited by hand counts, the finding saying that its check did not pass", said)
            print_arm(got[2][0] == 1 and f"L2 guarded policy file: {policy_toml}\n" in got[2][1]
                and got[3][0] == 1 and "L1 size: " in got[3][1]
                and got[4][0] == 1 and f"counted, this commit changes {toml}: src/out.txt\n" in got[4][1],
                "TOOL-aLapsedWaiver-1 AC13 a fix that declares its own guarded file, or its own folder, as generated, and "
                "one that replaces the kit's check, still count what they changed", said)
            print_arm(got[5][0] == 0 and "is inside all four" in got[5][1]
                and got[6][0] == 1 and f"L2 guarded policy file: {policy_json} · counted, its check did not pass: {policy_json}\n" in got[6][1],
                "TOOL-aLapsedWaiver-1 S3 a small fix that renders a guarded generated file again is left out of L2, and a hand edit "
                "of it is not", said)

        # ---- TOOL-aTemperedLane-1 AC2-AC7: the L3 exemption. Each r commit is one child of one pre-cutoff
        # commit holding two specs. r1 is the one exempt change; every other stands on one test of S1.
        head, rows, tail = "# TOOL-tFix-{} — spec\n\nintro\n\n", "\n| row 0 |\n\n", "\n## 1. Goal\n\nbody\n"
        more = rows + "| row 1 |\n"
        m_open, m_close = SPEC_RECORDS_OPEN + "\n", SPEC_RECORDS_CLOSE + "\n"
        one, two = head.format(1), head.format(2)
        index = "\n<!-- gen:build-index -->\nunits\n<!-- /gen:build-index -->\n"
        spec_one = one + m_open + rows + m_close + tail
        spec_two = two + m_open + rows + m_close + tail + index
        grown = one + m_open + more + m_close + tail
        moved_to = SPEC1.replace("tFix-1.md", "tFix-9.md")
        cases = [
            ({"files": {SPEC1: grown, "src/a.txt": "a\nr1\n"}}, None),
            ({"files": {SPEC1: grown.replace("body", "edited")}}, SPEC1),
            ({"files": {SPEC1: grown.replace("intro", "edited")}}, SPEC1),
            ({"files": {SPEC1: one.replace("\n", "\r\n") + m_open + rows + m_close + tail.replace("\n", "\r\n")}}, SPEC1),
            ({"files": {SPEC1: one + tail + m_open + rows + m_close}}, SPEC1),
            ({"files": {SPEC1: one + tail}}, SPEC1),
            ({"files": {SPEC1: one + m_open + rows + m_close + m_open + rows + m_close + tail}}, SPEC1),
            ({"files": {SPEC1: spec_one.replace(m_close, SPEC_RECORDS_CLOSE + " \n")}}, SPEC1),
            ({"files": {SPEC1: spec_one.replace(m_open, SPEC_RECORDS_OPEN + "\r\n")
                        .replace(m_close, SPEC_RECORDS_CLOSE + "\r\n")}}, SPEC1),
            ({"files": {moved_to: spec_one}}, moved_to),
            ({"files": {SPEC1: None}}, SPEC1),
            ({"files": {SPEC1: None, moved_to: spec_one}}, f"{SPEC1}, {moved_to}"),
            ({"files": {SPEC1: grown}, "exec": [SPEC1]}, SPEC1),
            ({"files": {SPEC1: grown, SPEC2: spec_two.replace("body", "edited")}}, SPEC2),
            ({"files": {SPEC2: spec_two.replace("units", "edited")}}, SPEC2),
        ]
        repo, s = build_fixture(root, "region", [
            {"msg": "init", "date": OLD_EPOCH, "files": {"src/a.txt": "a\n", SPEC1: spec_one, SPEC2: spec_two}},
            *({"msg": fix_msg.format(f"r{n}"), "parent": 1, **c} for n, (c, _named) in enumerate(cases, 1))])
        set_fixture_conf(repo)
        got = [run_limits_verb(repo, sha) for sha in s[1:]]
        wrong = [f"r{n}: {rc} {out}" for n, ((rc, out), (_c, named)) in enumerate(zip(got, cases), 1)
                 if (rc, "L3" in out) != ((0, False) if named is None else (1, True))
                 or (named and f"L3 spec edit: {named}\n" not in out)]
        print_arm(len(got) == 15 and not [w for w in wrong if w.startswith("r1:")],
            "TOOL-aTemperedLane-1 AC2 the verb exits 0 for a row added inside the records region", "".join(wrong))
        for ac, names, what in (
                ("AC3", (2, 3, 4, 15), "an edit outside the region, a line ending's and another generated region's included"),
                ("AC4", (5, 6, 7, 8, 9), "a marker pair moved, removed, doubled or altered"),
                ("AC5", (10, 11, 12, 13), "a spec added, deleted, renamed or given another mode"),
                ("AC6", (14,), "the edited spec alone where a second one holds only a row")):
            print_arm(not [w for w in wrong if w.startswith(tuple(f"r{n}:" for n in names))],
                f"TOOL-aTemperedLane-1 {ac} the verb exits 1 naming L3 and exactly the path for {what}", "".join(wrong))
        rooted, r = build_fixture(root, "regionroot", [
            {"msg": fix_msg.format("root"), "files": {"src/a.txt": "a\n", SPEC1: spec_one}}])
        set_fixture_conf(rooted)
        rc, out = run_limits_verb(rooted, r[0])
        print_arm(rc == 1 and f"L3 spec edit: {SPEC1}\n" in out,
            "TOOL-aTemperedLane-1 AC5 a parentless fix commit that adds a spec is an L3 finding", out)
        cost = []
        for shas in ([], s[11:14], s[1:2], s[1:]):
            before = GIT_SPAWNS[0]
            check_red_fix_limits(repo, [{"sha": sha} for sha in shas], ["src/"], "memory", [[]])
            cost.append(GIT_SPAWNS[0] - before)
        print_arm(cost == [0, 1, 2, 2],
            f"TOOL-aTemperedLane-1 AC7 the limits cost 0, 1, 2 and 2 git calls over no fix commit, commits that "
            f"plainly modify no spec, r1, and r1 to r15 ({cost})")

        # ---- TOOL-aTemperedLane-2 AC2-AC8: L2 reads the first parent's list. One line of history beside a
        # policy kit inside the fixture, this module's location stubbed as the `lanebeside` arm stubs it.
        # The disk copy of the list names src/a.txt alone, so every verdict says which list was read.
        home, anchor = "policy", "guarded-paths.txt"
        list_path, agent = f"kits/{home}/{anchor}", ".claude/agents/gov-x.md"
        long_list, short_list = f"# a note\nsrc/b.txt\n\n{agent}\n", f"{agent}\n"
        repo, s = build_fixture(root, "parentlist", [
            {"msg": "init", "date": OLD_EPOCH, "files": {"src/a.txt": "a\n", "src/b.txt": "b\n", agent: "x\n",
                                                         policy_toml: "x = 1\n", SPEC1: "# TOOL-tFix-1 — one\n"}},
            {"msg": fix_msg.format("g2"), "files": {"src/a.txt": "a\ng2\n"}},
            {"msg": "chore: the list", "files": {list_path: long_list}},
            {"msg": fix_msg.format("g4"), "files": {"src/a.txt": "a\ng4\n"}},
            {"msg": fix_msg.format("g5"), "files": {"src/b.txt": "b\ng5\n"}},
            {"msg": fix_msg.format("g6"), "files": {agent: "x\nby hand\n"}},
            {"msg": fix_msg.format("g7"), "files": {list_path: short_list, "src/b.txt": "b\ng7\n"}},
            {"msg": fix_msg.format("g8"), "files": {"src/b.txt": "b\ng8\n"}},
            {"msg": fix_msg.format("g9"), "files": {list_path: short_list + "src/a.txt\n", "src/a.txt": "a\ng9\n"}},
            {"msg": fix_msg.format("g10"), "files": {policy_toml: "x = 2\n"}},
        ])
        rooted, r = build_fixture(root, "parentroot", [
            {"msg": fix_msg.format("root"), "files": {"src/a.txt": "a\n", SPEC1: "# TOOL-tFix-1 — one\n"}},
            *({"msg": fix_msg.format(n), "files": {"src/a.txt": f"a\n{n}\n"}} for n in range(30))])
        # TOOL-aTemperedLane-3: a list that is not UTF-8, a directory at its path, and the list deleted by
        # the fix commit itself; then a trailered merge whose two parents hold different lists.
        started = {"msg": "init", "date": OLD_EPOCH, "files": {"src/a.txt": "a\n", "src/b.txt": "b\n",
                                                               SPEC1: "# TOOL-tFix-1 — one\n"}}
        odd, h = build_fixture(root, "parentodd", [
            started,
            {"msg": "chore: the list, not UTF-8", "files": {list_path: b"src/b.txt\n\xff\n"}},
            {"msg": fix_msg.format("h3"), "files": {"src/a.txt": "a\nh3\n"}},
            {"msg": "chore: a directory there", "files": {list_path: None, f"{list_path}/x": "x\n"}},
            {"msg": fix_msg.format("h5"), "files": {"src/a.txt": "a\nh5\n"}},
            {"msg": "chore: the list again", "files": {f"{list_path}/x": None, list_path: "src/b.txt\n"}},
            {"msg": fix_msg.format("h7"), "files": {list_path: None, "src/b.txt": "b\nh7\n"}},
        ])
        joined, m = build_fixture(root, "parentmerge", [
            started,
            {"msg": "side: the list", "files": {list_path: "src/a.txt\n"}},
            {"msg": "chore: the list", "files": {list_path: "src/b.txt\n"}, "parent": 1},
            {"msg": fix_msg.format("m4"), "files": {"src/b.txt": "b\nm4\n"}, "parent": 3, "merge": [2]},
        ])
        for at in (repo, rooted, odd, joined):
            set_fixture_conf(at)
            (at / list_path).parent.mkdir(parents=True)
            (at / list_path).write_bytes(b"src/a.txt\n")
        try:
            globals()[const] = repo / "kits" / orig_kit.name
            got = dict(enumerate((run_limits_verb(repo, sha) for sha in s), 1))
            whole = run_check(repo)
            # AC7: the leg reads newest first, so g2's absent answer is its last and shifts nothing after
            # it. Oldest first it is the first, and an answer paired with its commit by position shows.
            first_up = [c for c in reversed(read_routed_commits(repo, ["HEAD"])) if c["red_fix"]]
            oldest = check_red_fix_limits(repo, first_up, ["src/"], "memory", [])
            # AC8: g5's parent list replaced in this clone by a blob with no lines.
            listed = run_git(repo, "rev-parse", f"{s[3]}:{list_path}").decode("ascii").strip()
            blank = run_git(repo, "hash-object", "-w", "--stdin", stdin=b"# none\n").decode("ascii").strip()
            run_git(repo, "replace", listed, blank)
            swapped = run_limits_verb(repo, s[4])
            (repo / list_path).unlink()
            bare = run_limits_verb(repo, s[9])
            globals()[const] = rooted / "kits" / orig_kit.name
            parentless = run_limits_verb(rooted, r[0])
            population, cost = read_routed_commits(rooted, ["HEAD"]), []
            for inside, fixes in ((True, []), (True, population[-1:]), (True, population[:1]), (True, population[:30]),
                                  (False, population[:30])):
                globals()[const] = rooted / "kits" / orig_kit.name if inside else orig_kit
                before = GIT_SPAWNS[0]
                with contextlib.redirect_stdout(io.StringIO()):     # no run-gates kit is beside this stub: one line each
                    check_red_fix_limits(rooted, fixes, ["src/"], "memory", [])
                cost.append(GIT_SPAWNS[0] - before)
            globals()[const] = odd / "kits" / orig_kit.name
            torn, dirred, deleted = (run_limits_verb(odd, h[n - 1]) for n in (3, 5, 7))
            (odd / list_path).unlink()
            unlisted = run_limits_verb(odd, h[6])
            globals()[const] = joined / "kits" / orig_kit.name
            merged = run_limits_verb(joined, m[3])
        finally:
            globals()[const] = orig_kit
        l2 ="L2 guarded policy file: {}\n".format
        detail = "".join(f"g{n}: {rc} {out}" for n, (rc, out) in got.items())
        print_arm(all(got[n][0] == 1 and l2(p) in got[n][1] for n, p in ((5, "src/b.txt"), (6, agent))),
            "TOOL-aTemperedLane-2 AC2 the verb exits 1 naming L2 and the path the first parent's list names and the "
            "working list does not, a rendered agent file edited by hand included", detail)
        print_arm(all(got[n][0] == 0 for n in (4, 8, 9)),
            "TOOL-aTemperedLane-2 AC3 the verb exits 0 where only the working list names the path, where an earlier "
            "commit took it off the list, and where the commit itself adds it", detail)
        print_arm(got[7][0] == 1 and l2("src/b.txt") in got[7][1],
            "TOOL-aTemperedLane-2 AC4 the verb exits 1 naming L2 and the path whose line the commit removed", detail)
        print_arm(got[2][0] == 1 and l2("src/a.txt") in got[2][1]
            and parentless[0] == 1 and l2("src/a.txt") in parentless[1],
            "TOOL-aTemperedLane-2 AC5 a parent with no list, and no parent, are graded by the working tree's list",
            got[2][1] + parentless[1])
        print_arm(got[10][0] == 0 and bare[0] == 1 and l2(policy_toml) in bare[1],
            "TOOL-aTemperedLane-2 AC6 the verb exits 0 for the policy file while the list resolves, and 1 naming L2 "
            "and that file once it does not", got[10][1] + bare[1])
        red = {sha[:8] for sha in s if any(f"  {sha[:8]} " in ln and "L2 " in ln for ln in whole[1].split("\n"))}
        early = {sha[:8] for sha, found in oldest.items() if any(f.startswith("L2 ") for f in found)}
        print_arm(whole[0] == 1 and len(first_up) == 8 and red == early == {s[n - 1][:8] for n in (2, 5, 6, 7)},
            "TOOL-aTemperedLane-2 AC7 the history graded whole, newest first and oldest first, names L2 for g2, g5, "
            "g6 and g7 alone", f"{whole[1]}\n{early}")
        print_arm(len(population) == 31 and cost == [0, 1, 2, 2, 1],
            f"TOOL-aTemperedLane-2 AC7 the limits cost 0, 1, 2, 2 and 1 git calls over no fix commit, a parentless "
            f"one, one, 30, and 30 with the list outside the repository ({cost})")
        print_arm(listed != blank and swapped[0] == 1 and l2("src/b.txt") in swapped[1],
            "TOOL-aTemperedLane-2 AC8 a replace ref over the parent's list blob is not read", swapped[1])

        # ---- TOOL-aTemperedLane-3 AC3-AC6, over the two fixtures graded above.
        print_arm(deleted[0] == 1 and l2("src/b.txt") in deleted[1] and unlisted[0] == 0 and "L2" not in unlisted[1],
            "TOOL-aTemperedLane-3 AC3 a fix commit that deletes the list is graded by its parent's while the working "
            "tree holds one, and by the .governance/ prefix alone once it holds none", deleted[1] + unlisted[1])
        for ac, (rc, out), what in (("AC4", torn, "a first parent's list that is not UTF-8"),
                                    ("AC5", dirred, "a directory at the first parent's list path")):
            print_arm(rc == 1 and l2("src/a.txt") in out,
                f"TOOL-aTemperedLane-3 {ac} {what} leaves the working tree's list to grade", out)
        print_arm(merged[0] == 1 and l2("src/b.txt") in merged[1],
            "TOOL-aTemperedLane-3 AC6 a merge is graded by its first parent's list and not the side lineage's", merged[1])

        # ---- TOOL-aTemperedLane-3 AC7: `read_blob_batch` over a stubbed stream cut before a header, one cut
        # inside a body, and one whose tree body holds an LF before the blob asked for next.
        run_name, answers = "run_git", []
        real_git = globals()[run_name]
        for stream in (b"n1 blob 2\nok\n", b"n1 blob 2\nok\nn2 blob 3\nxy", b"n1 tree 3\nx\ny\nn2 blob 2\nok\n"):
            globals()[run_name] = lambda *_a, stream=stream, **_k: stream
            try:
                answers.append(read_blob_batch(root, ["n1", "n2"]))
            except Refusal as exc:
                answers.append(str(exc))
            finally:
                globals()[run_name] = real_git
        print_arm(answers == ["`git cat-file --batch` ended before it answered n2",
                              "`git cat-file --batch` ended inside n2", {"n1": None, "n2": b"ok"}],
            "TOOL-aTemperedLane-3 AC7 a stream cut before a header and one cut inside a body are refused, and a body "
            "that is not a blob is skipped whole", repr(answers))

        # ---- TOOL-dTrueNorth-4 AC1-AC7 AC10 AC13: the deviation join's fixture over every plant, each
        # plant's failing case staged by the plant itself, and the record-late plant through this host.
        # TOOL-dTrueNorth-12 AC1 AC3 AC6: run from a tree whose conf declares no DESIGN_* key, so a fixture
        # reading this tree's design cannot build, the composed run last; then again under a resolver
        # stub raising LookupError, so the kit's absence is one named SKIP and every other plant, the
        # record-late arm through this host included, runs under the identity strip.
        import deviation_join  # noqa: E402  the join's core, a sibling
        repo, _s = build_fixture(root, "nodesign", [{"msg": "init", "files": {"README.md": "x\n"}}])
        set_fixture_conf(repo)

        def resolve_no_kit(*_args):
            raise LookupError("the self-test's stub resolves no kit")

        here, skipped = os.getcwd(), io.StringIO()
        os.chdir(repo)
        try:
            for ok, what, detail in deviation_join.run_plant_arms():
                print_arm(ok, what, detail)
            with contextlib.redirect_stdout(skipped):
                stubbed = deviation_join.run_plant_arms(resolve=resolve_no_kit)
        finally:
            os.chdir(here)
        held = deviation_join.STRIP_PLANTS
        out = skipped.getvalue()
        print_arm(out.count("deviation: SKIP — the unattended kit does not resolve") == 1
            and "the self-test's stub resolves no kit" in out and f"· {' '.join(held)}" in out
            and not any(f" plant {p} " in what for _ok, what, _d in stubbed for p in held)
            and any(" AC10 " in what for _ok, what, _d in stubbed) and any(" AC6 " in what for _ok, what, _d in stubbed),
            "TOOL-dTrueNorth-12 AC1 a resolver stub raising LookupError is one SKIP line naming why and the "
            f"plants it holds back, {' '.join(held)}, which run no arm, and the record-late host arm and the "
            "composed run still run", out)
        for ok, what, detail in stubbed:
            print_arm(ok, f"under the resolver stub: {what}", detail)

        # ---- TOOL-dTrueNorth-20 AC15 (S16): a RESOLVED kit that cannot strip is the unresolved kit. A
        # scratch kit whose lib-unattended.sh holds no single-line assignment, then an empty one, then a
        # good one with no awk on PATH: each raises LookupError naming the file and GEN_REGION_AWK.
        # Against the base reader the first raised Unmeasured, the second returned '', and every
        # revision then read as status-only, and the third passed the strip to a run that cannot start.
        kit20 = root / "kit20"
        kit20.mkdir()
        lib20 = kit20 / "lib-unattended.sh"
        real_which = shutil.which
        for case, text, which in (("no single-line assignment", "#!/usr/bin/env bash\nOTHER='x'\n", real_which),
                                  ("an empty value", "GEN_REGION_AWK=''\n", real_which),
                                  ("no awk on PATH", "GEN_REGION_AWK='{ print }'\n", lambda *_a, **_k: None)):
            lib20.write_bytes(text.encode("utf-8"))
            shutil.which = which
            try:
                got = f"returned {deviation_join.read_gen_region_awk(lambda *_a: kit20)!r}"
            except LookupError as exc:
                got = f"LookupError {exc}"
            finally:
                shutil.which = real_which
            print_arm(got.startswith("LookupError ") and lib20.as_posix() in got and "GEN_REGION_AWK" in got,
                f"TOOL-dTrueNorth-20 AC15 a resolved kit with {case} raises LookupError naming the file and "
                "GEN_REGION_AWK", got)

        # ---- TOOL-dTrueNorth-20 AC17 (S18): the revision reader over 601 spec paths, every one at least 98
        # bytes, returns one revision each through ONE glob pathspec, where the paths on argv raise
        # [WinError 206]; and a revision log exiting 128 is the named refusal, never an empty history.
        import design_lib  # noqa: E402  the one revision reader, a sibling
        specs20 = {f"memory/builds/dAlpha/spec/2026-10-21-spec-TOOL-dAlpha-{n}-a-padded-name-past-ninety-eight-"
                   f"bytes-{n:03d}.md": f"# TOOL-dAlpha-{n} — one\n" for n in range(1, 602)}
        repo, _s = build_fixture(root, "revs601", [{"msg": "601 specs", "files": specs20}])
        try:
            got = design_lib.read_spec_revisions(repo, list(specs20))
            seen = f"read {sum(len(v) == 1 for v in got.values())} of {len(got)}"
        except (OSError, design_lib.DesignRefusal) as exc:
            seen = f"{type(exc).__name__} {exc}"
        print_arm(min(len(p.encode("utf-8")) for p in specs20) >= 98 and seen == "read 601 of 601",
            "TOOL-dTrueNorth-20 AC17 read_spec_revisions over 601 spec paths of at least 98 bytes reads one "
            "revision each, raising no OSError", seen)
        stub20 = root / "git_log_stub20.py"
        stub20.write_bytes(b"import sys\nsys.stderr.write('fatal: the stub refuses git log\\n')\nsys.exit(128)\n")
        real_run = subprocess.run

        def run_log_stub(argv, *a, **kw):
            if "log" in tuple(argv[:3]) and tuple(argv[:1]) == ("git",):
                return real_run((sys.executable, str(stub20)), *a, **kw)
            return real_run(argv, *a, **kw)

        subprocess.run = run_log_stub
        try:
            design_lib.read_spec_revisions(repo, list(specs20))
            seen = "no refusal"
        except design_lib.DesignRefusal as exc:
            seen = str(exc)
        finally:
            subprocess.run = real_run
        print_arm("the spec revision log failed" in seen and "fatal: the stub refuses git log" in seen,
            "TOOL-dTrueNorth-20 AC17 a revision log exiting 128 raises the named refusal, its stderr line in it", seen)

        # ---- TOOL-dDeclaredLoop-37 AC3 (S5): no consumer spells its own trailer parse. The live arm
        # reads the tracked files of the tool root this kit sits in; the planted arm a scratch
        # repository, by revision, since the fixture checks nothing out. Both sit outside every
        # counted GIT_SPAWNS window.
        try:
            hits = check_trailer_parses(KIT.parent)
            print_arm(not hits, "TOOL-dDeclaredLoop-37 AC3 no tracked file under the tool root spells its own "
                "trailer parse", "\n".join(hits))
        except Refusal:
            print("  ok   — TOOL-dDeclaredLoop-37 AC3 NOT GRADED: the tool root is not in a git work tree, so no "
                  "file was read for a trailer parse")
        planted = "fmt = '" "%(trailers:key=" "Pass,valueonly)'\n"
        repo, s = build_fixture(root, "parses", [{"msg": "plant", "files": {
            "kit/consumer.sh": "# a consumer\n" + planted, "kit/consumer.test.sh": planted,
            # TOOL-dDeclaredLoop-67 S19: the reader's own spelling sits inside its block, which is cut
            "kit/commit_trailers.py": "# >>> commit_trailers_py\n" + planted + "# <<< commit_trailers_py\n"}}])
        hits = check_trailer_parses(repo, s[0])
        try:
            seen = f"returned {check_trailer_parses(repo, '0' * 40)!r}"
        except Refusal as exc:
            seen = f"Refusal {exc}"
        print_arm(hits == ["kit/consumer.sh" + ":" + "2"] and seen.startswith("Refusal "),
            "TOOL-dDeclaredLoop-37 AC3 a planted consumer's trailer parse is named by path and line, the suite "
            "and the reader beside it are not, and a revision git cannot grep is a Refusal",
            f"hits {hits!r}\nan unreadable revision: {seen}")

        # ---- TOOL-dDeclaredLoop-67 AC13 (S19, S20, S40, S41, S54): five plants, one scratch commit. The
        # reordered lowercase spelling on a code line is a hit; on a comment line it is not; inside a
        # carrier's block it is cut and below the block's closing marker it is graded; a file named for
        # the reader that carries no block is graded like any other.
        spelt = "fmt = '%(trailers:valueonly,key=" "pass)'\n"
        block = "# >>> commit_trailers_py\n" + spelt + "# <<< commit_trailers_py\n"
        repo, s = build_fixture(root, "parses67", [{"msg": "plant", "files": {
            "kit/code.py": spelt, "kit/comment.py": "# " + spelt, "kit/carrier.py": block + spelt,
            "kit/commit_trailers.py": spelt}}])
        hits = check_trailer_parses(repo, s[0])
        owed = ["kit/carrier.py" + ":" + "4", "kit/code.py" + ":" + "1", "kit/commit_trailers.py" + ":" + "1"]
        print_arm(sorted(hits) == owed,
            "TOOL-dDeclaredLoop-67 AC13 a lowercase reordered spelling on a code line, the line below a carrier's "
            "block and a blockless reader file are named; the comment line and the in-block literal are not",
            f"hits {hits!r}, owed {owed!r}")

        # ---- TOOL-dDeclaredLoop-67 AC9 (S52): the reader's `tokens` verb over a trailer key table that does
        # not parse, then one whose [[trailer]] row has no key: each refused naming the table, exit 2,
        # never the floor. The reader is copied beside a scratch table its resolver finds as a sibling kit,
        # the table's folder named as the tree's own table's is.
        import commit_trailers  # noqa: E402  the kit's one trailer reader
        table_home = commit_trailers.read_key_table()[1].parent.name
        fix52 = commit_trailers.build_fixture(root / "keys52")
        (fix52 / "kit" / "reader").mkdir(parents=True)
        (fix52 / "kit" / table_home).mkdir()
        shutil.copyfile(KIT / "commit_trailers.py", fix52 / "kit" / "reader" / "commit_trailers.py")
        seen52 = []
        for label, table, needle in (("does not parse", "[[trailer]\nkey = 1\n", "does not parse"),
                                     ("a keyless row", '[[trailer]]\nkey = "Pass"\n[[trailer]]\ntype = "x"\n',
                                      "holds a [[trailer]] row 2 with no key")):
            (fix52 / "kit" / table_home / "edges.toml").write_text(table, encoding="utf-8")
            p52 = subprocess.run([sys.executable, str(fix52 / "kit" / "reader" / "commit_trailers.py"), "tokens",
                                  "HEAD"], cwd=fix52, capture_output=True, text=True, encoding="utf-8",
                                 errors="replace",
                                 env={k: v for k, v in build_git_env().items() if k not in GIT_ENV_LEAKS})
            said = p52.stdout + p52.stderr
            seen52.append(f"{label}: exit {p52.returncode} · {said.strip()[:300]}")
            print_arm(p52.returncode == 2 and "commit_trailers: refused · the trailer key table " in said
                      and needle in said and "edges.toml" in said,
                "TOOL-dDeclaredLoop-67 AC9 a trailer key table that " + label.replace("a keyless row", "holds a "
                "keyless row") + " is refused naming the table, exit 2", seen52[-1])

        # ---- TOOL-dDeclaredLoop-38 AC1, TOOL-dDeclaredLoop-58 AC1: the trailer CLI's stdout over the
        # planted fixture holds one sha-led line per commit `git rev-list HEAD` lists, then no CR.
        # The CR half is live on win32 only: where the default newline is LF it cannot turn red.
        import commit_trailers  # noqa: E402  already imported above; build_fixture is the reader's own
        fix38 = commit_trailers.build_fixture(root / "lf38")
        out38 = subprocess.run([sys.executable, str(KIT / "commit_trailers.py"), "tokens", "HEAD"], cwd=fix38,
                               capture_output=True,
                               env={k: v for k, v in build_git_env().items() if k not in GIT_ENV_LEAKS}).stdout
        shas38 = run_git(fix38, "rev-list", "HEAD").decode("ascii").split()
        lf38 = check_lf_lines(out38, shas38)
        print_arm(not lf38,
            "TOOL-dDeclaredLoop-38 AC1 TOOL-dDeclaredLoop-58 AC1 `tokens HEAD` over the planted fixture writes "
            f"one line per listed commit, LF only, on {sys.platform}"
            + ("" if sys.platform == "win32" else " (the CR half is not live here: the default newline is LF;"
               " the count half is)"), "\n".join(lf38) + f"\n{out38!r}")

        # ---- TOOL-dDeclaredLoop-39 AC4: this kit's copy of the reader drops tree_lib's leak list, the
        # canonical's copy compared with the kit's own tuple, member for member and in order.
        import tree_lib  # noqa: E402
        print_arm(pathlib.Path(commit_trailers.__file__).resolve().parent == KIT
                  and commit_trailers.GIT_ENV_LEAKS == tree_lib.GIT_ENV_LEAKS,
            "TOOL-dDeclaredLoop-39 AC4 this kit's commit_trailers.GIT_ENV_LEAKS equals tree_lib.GIT_ENV_LEAKS",
            f"reader {commit_trailers.__file__}: {commit_trailers.GIT_ENV_LEAKS!r}\ntree_lib: {tree_lib.GIT_ENV_LEAKS!r}")

        # ---- TOOL-dDeclaredLoop-40 AC2 AC3 AC5 AC6: this kit's copy of the reader in a scratch tree with
        # no trailer key table, then with a table of no rows, reads the floor keys, refuses any other by
        # name, and notes the skipped check once per process on stderr, never on stdout.
        top40 = root / "floor40"
        (top40 / "kit").mkdir(parents=True)
        shutil.copy(KIT / "commit_trailers.py", top40 / "kit")
        fix40 = commit_trailers.build_fixture(top40)
        env40 = {k: v for k, v in build_git_env().items() if k not in GIT_ENV_LEAKS}
        read40 = ("import sys; sys.path.insert(0, sys.argv[1]); import commit_trailers as ct\n"
                  "for keys, files in ((('Pass',), 0), (('Pass',), 0), (('Pass', 'Red-fix'), 1), (('Gov-Nope',), 0)):\n"
                  "    try: print([c['trailers'] for c in ct.read_commits('.', ['-1', 'HEAD'], keys, files)])\n"
                  "    except ValueError as exc: print('ValueError', exc)\n")

        def run40(*argv):
            return subprocess.run([sys.executable, *argv], cwd=fix40, capture_output=True, text=True, encoding="utf-8", env=env40)

        note40 = "unregistered-key check skipped: no edges.toml"
        want40 = ["[{'Pass': ['TOOL-tFix-2']}]"] * 2 + ["[{'Pass': ['TOOL-tFix-2'], 'Red-fix': []}]"]
        got = run40("-c", read40, str(top40 / "kit"))
        lines = got.stdout.splitlines()
        print_arm(lines[:3] == want40 and len(lines) > 3 and "'Gov-Nope'" in lines[3] and lines[3].startswith("ValueError")
                  and got.stderr.count(note40) == 1,
            "TOOL-dDeclaredLoop-40 AC2 AC3 AC6 with no trailer key table the reader reads Pass and Red-fix, "
            "refuses Gov-Nope by name, and notes the skipped check once", f"{got.stdout}\n{got.stderr}")
        tok = run40(str(top40 / "kit" / "commit_trailers.py"), "tokens", "-1", "HEAD")
        print_arm(tok.returncode == 0 and "PASSTRAILER TOOL-tFix-2" in tok.stdout and note40 not in tok.stdout
                  and note40 in tok.stderr,
            "TOOL-dDeclaredLoop-40 AC3 `tokens` with no trailer key table exits 0, its note on stderr only",
            f"exit {tok.returncode}\n{tok.stdout}\n{tok.stderr}")
        edge_kit = "playbook"   # the trailer key table's kit folder, named once, never joined as a literal
        (top40 / edge_kit).mkdir()
        (top40 / edge_kit / "edges.toml").write_text("# no [[trailer]] row\n", encoding="utf-8")
        got = run40("-c", read40, str(top40 / "kit"))
        print_arm(got.stdout.splitlines()[:1] == want40[:1] and note40 in got.stderr,
            "TOOL-dDeclaredLoop-40 AC5 a trailer key table of no rows reads the floor keys, with the note",
            f"{got.stdout}\n{got.stderr}")

        # ---- TOOL-dQuietDisk-4 AC4 AC5: the record store against this module's own store-off read, over
        # one history holding a lane commit, a merge and an unattributed routed commit: cold, warm, after
        # one added commit and after one torn bucket. The bound is patched to 2, so the cold fill logs
        # HEAD and the later ones log by id. Staged by a fill that reads the buckets and logs no lack:
        # the added commit and the torn bucket's members then go unread, and the leg refuses at exit 2.
        repo, s = build_fixture(root, "stored", [
            {"msg": "init", "date": OLD_EPOCH,
             "files": {"README.md": "x\n", "legs.json": '[{"name": "leg one"}]\n', "src/a.txt": "0\n"}},
            {"msg": "spec TOOL-tFix-1", "files": {SPEC1: "# TOOL-tFix-1 — one\n"}},
            {"msg": "fix: clear leg one\n\nRed-fix: leg one\nPass: none", "files": {"src/a.txt": "a\n"}},
            {"msg": "side: docs", "files": {"README.md": "side\n"}},
            {"msg": "TOOL-tFix-1: main step", "files": {"src/m.txt": "m\n"}, "parent": 3},
            {"msg": "Merge side", "files": {"README.md": "side\n"}, "parent": 5, "merge": [4]},
            {"msg": "chore: no id", "files": {"src/c.txt": "c\n"}},
        ])
        set_fixture_conf(repo, LEG_MANIFEST="legs.json")
        items = repo / ".git" / "history-verdicts" / "v1" / SAY / "items"
        bound_name, logged, seen4 = "LOG_BATCH_BOUND", [], []
        off_store, real_read, real_bound = globals()["resolve_store"], globals()["read_commits"], globals()[bound_name]

        def read_spied_commits(at, revs, *a, **kw):
            logged.append(list(revs))
            return real_read(at, revs, *a, **kw)

        def check_stored_read(what, owed_logs) -> None:
            globals()["resolve_store"] = off_store
            want = run_check(repo, GOV_DEFAULT_BRANCH="")      # its own `main`, so the landed half is read too
            globals()["resolve_store"] = real_store
            logged.clear()
            got = run_check(repo, GOV_DEFAULT_BRANCH="")
            files = sorted(p for p in items.rglob("*") if p.is_file()) if items.is_dir() else []
            seen4.append(f"{what}: logs {logged} · {len(files)} item(s)")
            print_arm(got == want and logged == owed_logs and bool(files),
                f"TOOL-dQuietDisk-4 AC4 AC5 {what}: the store-on read prints the store-off read's bytes and exit, "
                f"logging {owed_logs}", f"{seen4[-1]}\nwant {want!r}\ngot  {got!r}")

        def add_fixture_commit(msg, path) -> str:
            head = run_git(repo, "rev-parse", "HEAD").decode("ascii").strip()
            data, when = msg.encode("utf-8"), BASE_EPOCH + 3600
            run_git(repo, "fast-import", "--quiet", stdin=b"commit refs/heads/main\ncommitter T <t@e> %d +0000\n"
                    b"data %d\n%s\nfrom %s\nM 100644 inline %s\ndata 2\nn\n\n"
                    % (when, len(data), data, head.encode("ascii"), path.encode("utf-8")))
            return run_git(repo, "rev-parse", "HEAD").decode("ascii").strip()

        globals()["read_commits"], globals()[bound_name] = read_spied_commits, 2
        try:
            check_stored_read("cold", [["HEAD"]])
            check_stored_read("warm at an unmoved HEAD", [])
            added = add_fixture_commit("chore: added, no id", "src/n.txt")
            check_stored_read("after one added commit", [["--no-walk=unsorted", added]])
            # A LIVE bucket: one whose members are every commit under its prefix, never the item the added
            # commit's bucket left behind, which no run reads again.
            order = run_git(repo, "rev-list", "HEAD").decode("ascii").split()
            for torn in sorted(p for p in items.rglob("*") if p.is_file()):
                data = torn.read_bytes()
                members = [row["sha"] for row in json.loads(data.partition(b"\n")[2].decode("utf-8"))]
                if sorted(members) == sorted(x for x in order if x[:RECORD_BUCKET_HEX] == members[0][:RECORD_BUCKET_HEX]):
                    break
            torn.write_bytes(data[: len(data) // 2])
            lack = [x for x in order if x in members]
            check_stored_read("after one torn bucket", [["HEAD"] if len(lack) > 2 else ["--no-walk=unsorted", *lack]])
        finally:
            globals()["read_commits"], globals()[bound_name] = real_read, real_bound
            globals()["resolve_store"] = off_store
    finally:
        globals()["resolve_store"] = real_store
        import deviation_join  # noqa: E402  its remover: git's objects are read-only on Windows
        deviation_join.remove_tree(root)
    print(f"{SAY} selftest: {'all arms held' if not failed else f'{len(failed)} arm(s) FAILED'}")
    return 1 if failed else 0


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


def main(argv: list) -> int:
    args = argv[1:]
    if args == ["--selftest"]:
        check_suite_grant(os.path.basename(sys.argv[0]), "the routed-commits selftest leg")
        os.environ.pop("CLAUDECODE", None)
        return run_selftest()
    try:
        repo = pathlib.Path(run_git(os.getcwd(), "rev-parse", "--show-toplevel").decode("utf-8").strip())
        if len(args) in (2, 3) and args[0] == "--newest-unit":
            unit = read_newest_unit(repo, args[1], args[2] if len(args) == 3 else None)
            if unit:
                print(unit)
            return 0
        if len(args) == 2 and args[0] == "--red-fix-limits":
            # TOOL-aNimbleMend-10 S8: the one commit the rev names, merge or not, against the same
            # predicate the leg runs.
            rules = read_commit_rules(repo)
            got = run_git(repo, "rev-parse", "--verify", "--quiet", "--end-of-options", args[1] + "^{commit}", may_fail=True)
            if not got:
                raise Refusal(f"--red-fix-limits {args[1]} names no commit in this clone")
            fix = read_routed_commits(repo, ["-1", got.decode("utf-8").strip()])[0]
            if not fix["red_fix"]:
                raise Refusal(f"commit {fix['sha'][:8]} carries no `{RED_FIX_TRAILER}:` trailer, so the inline "
                              f"lane's limits do not grade it")
            over = check_red_fix_limits(repo, [fix], rules["entries"], rules["memory_root"], []).get(fix["sha"], [])
            if not over:
                print(f"{SAY}: red-fix limits · {fix['sha'][:8]} is inside all four · bound {RED_FIX_MAX_LINES} line(s)")
                return 0
            print(f"{SAY} FAILED — a Red-fix commit is outside the inline lane's limits:")
            for found in over:
                print(f"  {fix['sha'][:8]} {fix['subject']} — {found}")
            print(render_limits_remedy(repo))
            return 1
        if len(args) == 2 and args[0] == "--red-fix-message":
            return check_commit_message(repo, args[1])
        if len(args) == 2 and args[0] == "--grade-commits":
            return check_published_commits(repo, args[1], sys.stdin.read().split())
        if args == ["--debt-write"]:
            return write_debt_file(repo)
        if args == ["--debt-check"]:
            return check_debt_file(repo)
        if args:
            print(f"{SAY}: unknown arguments {' '.join(args)}; the verbs are none, --newest-unit <range> [<path>], "
                  f"--red-fix-limits <rev>, --red-fix-message <file>, --grade-commits <rev>, --debt-write, --debt-check "
                  f"and --selftest")
            return 2
        rc, lines = check_routed_commits(repo, os.environ)
    except Refusal as exc:
        print(f"{SAY} REFUSED — {exc}")
        return exc.code
    print("\n".join(lines))
    return rc


if __name__ == "__main__":
    # The deviation join imports this module by name; one copy keeps one Refusal class and one counter.
    sys.modules.setdefault("routed_commits", sys.modules[__name__])
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv))
