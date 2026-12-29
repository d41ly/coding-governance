#!/usr/bin/env python3
"""Check 20 — the row documents' grammar, and the id collisions inside one file.

WHY THIS EXISTS, and why it is NOT a keyability check. The obvious assertion — "every row in every
row document parses" — is a check that CANNOT FAIL on this corpus: measured, 137 of 137 rows key,
and the merge driver already guarantees the property at merge time, where it can actually be
violated. A second answer to a question another gate already answers is this repo's
`two-answers-to-one-question` class, and a check with no reachable failure is
`fixture-passes-by-finding-nothing`. So keyability is kept only as the CHEAP PRECONDITION that makes
the real assertion meaningful (an id the grammar stopped recognising drops silently out of both), and
the assertion this check exists for is UNIQUENESS WITHIN A FILE.

That half has measured live violations and nothing else on the bar can see them: hygiene check 13's
collision scan is scoped to build folders, check 8 does not cover the decision index, and the merge
driver's duplicate guard is merge-time only — both live collisions arrived by ordinary
single-parent commits, so no merge ever inspected them.

SCOPE IS PER FILE, DELIBERATELY. Corpus-wide uniqueness would red 19 ids on day one, every one of
them the designed backlog-row-plus-decision-row pair, and would need a 19-row waiver — the exact
shape `corpus_ids.py` refused in writing for the same reason. Per-file has two violations, both in
the live decision index. NAMED GAP: the live index and its rotated archive are two files by design,
so a row that rotates out and is re-minted is not caught here; the all-time collision grep the
decision index's own header prescribes is what covers that.

THE TOLERATED DUPLICATES ARE A KEYED POPULATION, NOT A COUNT (TOOL-dWitnessedBar-17 S1). A scalar pin
over the duplicates netted a repaired one against a new one to zero and read green while the set it
bounded changed. `<memory>/project/row-duplicates.txt` is the `row-duplicates` ledger, one row per
`(shard, row key)` and its count the rows of that shard carrying the key, read through the ledger
factory: a duplicate with no row reds, a row no duplicate matches reds as stale, and a count that moved
reds. An ABSENT home is the empty population, the strictest value, never a refusal and never off: a
default that can only tighten needs no ceremony. The live-row and unranked-row ceilings per shard were
pins too; their populations, `live-rows` and `severity-unlabelled`, are registered unseeded, so this
check counts both and announces them NOT MEASURED until a unit gives either a seed.

CLI: --check (gate), --report (human), --list-duplicates (the `row-duplicates` seed), --ages (row
age DERIVED from git rather than stored), --check-rotation (check 24), --check-relations [<base>]
(check 27), --measure-relations [<floor> [<base>]] (check 27's replay instrument), --check-content
[<base>] (check 28), --decisions [--json] (every decision row and what it decides, TOOL-dLinkedLibrary-22),
--selftest.

CHECK 27 (TOOL-aGraftedHelix-9) — every decision row and gotcha ADDED since the mainline merge-base
is ranked against the records that existed there, with the index builder in `id_grammar.py`,
and a top hit that clears `NEAR_MATCH_GATE`'s floor AND shares a term of four or more characters
must be named by the new record, or answered with `supersedes`, `coexists-with` or `disputes`. It
OBLIGES a relation and never judges one: which of two records is right is nobody's assertion here.
What check 27 does NOT check, said here because a structural check reads as a semantic one to
everybody who did not write it:
  - a near match BELOW THE TOP HIT. Only the first eligible hit is graded; a second record the new
    one restates just as closely goes unasked.
  - a PARAPHRASE UNDER THE FLOOR. Similarity is a Jaccard over `id_grammar.terms`, so a restatement in
    different words is invisible to it however exact its meaning.
  - a BARE RELATION TOKEN THAT NAMES NO RECORD. `coexists-with` alone satisfies the check whether or
    not it is about the hit; only `supersedes <id>` reaches the superseded-by map.
  - a ROW EDITED IN PLACE. The added set is decided by identity alone, so a changed row whose id was
    already at the base is not graded; the decision index is append-only, which is check 20's and
    the merge driver's business.
Nor a record compared with another added in the same range, nor any record kind but those two.

CHECK 28 (TOOL-aGraftedHelix-6) — check 27's exact half. Every decision row and gotcha gets one
normalized content key (`derive_content_key`), and a key held by two or more distinct identities
reds when at least one holder was ADDED since the mainline merge-base. What check 28 does NOT check:
  - a PARAPHRASE. The key folds case, whitespace, dates, link targets and emphasis, nothing else, so
    a restatement in other words is check 27's to rank, never this one's.
  - an ID HELD TWICE. One identity holding one key twice, in one document or across a rotation, is
    checks 20 and 24's question, and a `snapshot` carry-forward holds it by design.
  - a RECORD OUTSIDE THE TWO KINDS. Backlog asks, specs and every other record are not enumerated.
  - FRONT MATTER. A gotcha is keyed on its body, so two with one body and two descriptions red.
  - a duplicate whose EVERY HOLDER HAD LANDED at the base. It is counted and never reported, because
    nobody may edit or remove a landed append-only record.

PROVENANCE. The backlog-row grammar, the two shard pins and `--ages` were written in adopter nc's
fork of this file and taken upstream by TOOL-aRepatriatedFork-9, with two grammar corrections that
corpus could not surface (a frozen legacy id, a parenthesised `CLOSED by` clause); its two shard pins
are registered unseeded populations now (TOOL-dWitnessedBar-17 S2). Measurements quoted below against `memory/backlog/PKG.md` are that repo's.
"""
import os
import re
import sqlite3
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# TOOL-aRepatriatedFork-9 -- the conf parser, the fence reader and the lifecycle vocabulary come from
# `tree_lib.py`, never from a sibling ENGINE. Importing them from `corpus_ids` and `gen_build_index`
# made both a hard prerequisite of this module, and at an adopter whose copies of those two are its
# own programs this check died on import. `scan_engine_imports` below keeps it that way.
from tree_lib import (  # noqa: E402  the kit's shared helpers
    CENSUS_TERMINAL, FM_RE, STATUS_TOKENS, TERMINAL as TERMINAL_STATUS, parse_conf, read_git_output,
    unfenced_lines,
)

# TOOL-dWitnessedBar-48: the one bash rule; `cmd_selftest`'s `resolve_shell_ere` is its adapter. The
# `resolve_bash_py` block is carried once in `tree_lib.py` (TOOL-dWitnessedBar-57 S7).
from tree_lib import scan_bash  # noqa: E402  the kit's one resolve_bash_py block
from tree_lib import read_slug_class  # noqa: E402  the slug grammar's class (TOOL-dTotalRecall-5 S7)


CHECK = 20
# Check 24 rides this module for the same reason 13-20 do: it walks ROW DOCUMENTS, and the row
# grammar lives here. TOOL-cSpliceWarden-6.
ROTATION_CHECK = 24
DUPLICATES = "project/row-duplicates.txt"  # the `row-duplicates` home under the memory root
# The two shard populations registered unseeded (TOOL-dWitnessedBar-17 S2), named in the announcement.
UNSEEDED_SHARD_POPULATIONS = ("live-rows", "severity-unlabelled")


class Problem(Exception):
    """A named, user-facing failure. Never a traceback."""


def run(*argv, cwd=None):
    p = subprocess.run(argv, cwd=cwd, capture_output=True, text=True, encoding="utf-8")
    if p.returncode != 0:
        raise Problem(f"row-grammar: `{' '.join(argv)}` failed: {p.stderr.strip()}")
    return p.stdout


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def tree_root():
    """The tree being AUDITED, not the tree this file lives in.

    Every sibling delegate resolves it this way (gen_build_index, corpus_ids, gotchas), and the
    first cut of this module did not: it walked up from __file__, so the kit graded ITS OWN repo
    whichever tree it was pointed at — reporting this repo's row count and this repo's pinned
    duplicates, at exit 0, about somebody else's corpus. That is grammar-bound-to-the-wrong-root
    verbatim. No arm caught it because every arm passed an explicit root, so the resolver was never
    executed by the selftest at all; the arm at the bottom now shells out with a foreign cwd.
    """
    return run("git", "rev-parse", "--show-toplevel").strip()


def resolve_root(start=None):
    """Walk up for the conf, bounded by .git — the kit must work at any install prefix."""
    here = os.path.abspath(start or os.path.dirname(__file__))
    while True:
        if os.path.isfile(os.path.join(here, ".memory-tree.conf")):
            return here
        parent = os.path.dirname(here)
        if parent == here or os.path.exists(os.path.join(here, ".git")):
            raise Problem("row-grammar: no .memory-tree.conf found walking up from the kit")
        here = parent


def load_conf(root):
    """This reader carries NO defaults and REFUSES an absent conf, unlike its four siblings.

    TOOL-aWeldedTribunal-5. The difference is deliberate and is preserved rather than smoothed away:
    the other four open with a populated defaults dict AND an `os.path.isfile` guard, so an absent
    conf yields their defaults. This one reads the file unconditionally, so an absent conf RAISES.
    Routing it through the shared parser with a guard bolted on would have converted a hard failure
    into a quiet empty-dict success -- coverage removed rather than failed closed, which is the exact
    class this unit exists to close, reintroduced by the unit closing it.

    Only the PARSE is shared. The disposition on a missing file stays this module's own.
    """
    conf = {}
    parse_conf(read(os.path.join(root, ".memory-tree.conf")), conf)
    return conf


def derive_families(conf):
    """The DECLARED family tokens. One derivation, read by `id_pattern` and by `row_docs`.

    Lifted out when `row_docs` grew its second consumer: two copies of one split is the
    two-answers-to-one-question class, and this one would have drifted silently — a family added to
    the conf would have joined the id grammar and NOT the document set, so its rotated archive would
    have gone unscanned while every row in it still keyed.
    """
    fams = []
    for p in conf.get("FAMILIES", "").split():
        # REFUSED, never dropped, and the shell refuses the same token for the same reason. The two
        # derivations are different expressions over one declaration, so a malformed token is where
        # they diverge: `nocolon` is dropped by both, but `spare:` is dropped by the shell's `*:?*`
        # case and kept HERE as an empty string, which renders an empty alternation branch that
        # matches `.2026-01-01.md`. Refusing is what makes the two agree by construction.
        head, sep, tail = p.partition(":")
        if not sep or not tail:
            raise Problem(f"row-grammar: FAMILIES token '{p}' is not <discipline>:<FAMILY> with a "
                          f"non-empty family; this module and check 10 derive the family set by "
                          f"different expressions and would select different archives from it")
        fams.append(tail)
    if not fams:
        raise Problem("row-grammar: FAMILIES is empty, so no row could be recognised and this check "
                      "would pass by finding nothing")
    return fams


def id_pattern(conf):
    """Built from the DECLARED families, so this module and the index generator read one source.

    The id grammar module is deliberately NOT imported: this pattern needs the declared families
    alone, and binding a whole grammar on every hygiene run is the coupling unit 1 removed. The
    family alternation is declared in this kit's own conf, so both consumers derive
    from one declaration rather than one copying the other.
    """
    fams = derive_families(conf)
    # The sequence admits a REVISION SUFFIX (`-9b`), because a revision row is a row: it occupies a
    # line, carries a key and must survive a key-merge. This is deliberately WIDER than the roster
    # derivation in the index generator, which excludes the same shape — a roster answers "which ids
    # belong to this build", where an amendment is not a member, and this answers "what is on this
    # line", where it is. Two questions, two predicates, stated here so the difference is not read as
    # drift. Without the suffix the numeric prefix matches inside a revision id and 42 real archive
    # rows report as unkeyable.
    slug = read_slug_class()   # the slug grammar's class (TOOL-dTotalRecall-5 S7)
    return re.compile(r"(?:" + "|".join(sorted(re.escape(f) for f in fams)) + r")-(?:" + slug + r")-\d+[a-z]*")


def derive_row_re(conf):
    """The ONE row regex: a dash, optional emphasis, then an id of this tree's families.

    TOOL-aGraftedHelix-32 S14: check 20's scan, check 24's rotation and the three readers of checks 27
    and 28 each built this inline, five byte-equal copies, so a grammar fix applied to one would let
    the others enumerate another row population with no gate noticing. `--selftest` counts the
    literal's prefix in this file and requires one.
    """
    return re.compile(r"^\s*[-*]\s+[`*]*(" + id_pattern(conf).pattern + r")\b")


# Family-INDEPENDENT id shape, used only as the vacuity precondition. Deriving that precondition
# from the declared FAMILIES would assert one value against another the same call derives — the
# tautology this repo records as assertion-between-two-derived-values, and it made the
# wrong-families arm pass by finding nothing twice over.
# Written with a real string builder, never a shell heredoc: the first cut of this line carried a
# word-boundary escape that reached the file as a literal BACKSPACE byte, so the pattern compiled,
# printed correctly, and matched nothing. Only repr() showed it.
def derive_generic_id_re():
    """The generic id pattern over the slug grammar's class (TOOL-dTotalRecall-5 S7), read at the call through
    `tree_lib.read_slug_class`: an import of `id_grammar` here would stop this module, and check 27's named
    refusal with it, in an install whose `id_grammar.py` is absent or too old."""
    return re.compile(r"[A-Z][A-Z0-9]{1,9}-(?:" + read_slug_class() + r")-[0-9]+[a-z]*")


# A rotated archive, by the name of the document it ROTATED: `<STEM>.<iso-date><suffix?>.md`, flat.
# The date half and the STEM half are a conjunction and each carries the other's weight — the date
# keeps a family-named file that is not a rotation out, the stem keeps a dated file that is not a row
# document out. The optional trailing `[a-z0-9]*` is a same-day DISAMBIGUATOR: two builds rotated to
# one date on 2026-08-17 and the second carried a `b` after the date.
#
# ONE FULLMATCH, not startswith-plus-search. The first cut tested the stem with `startswith` and the
# date with `search`, which admits a date ANYWHERE after the stem: `TOOL.notes.2026-01-01.md` passed
# here and was refused by check 10, whose ERE anchors the date immediately after the stem's dot. Two
# readers of one rule that disagree on a real filename is the defect the cross-reader arm exists to
# catch, and it missed this one because its fixture held no such name — so the fixture now does.
# Built from the declared stems so it is the same conjunction the shell spells, in the same order.
def build_rotated_re(conf):
    stems = "|".join(re.escape(x) for x in ["DECISIONS"] + derive_row_stems(conf))
    return re.compile(r"(?:" + stems + r")\.[0-9]{4}-[0-9]{2}-[0-9]{2}[a-z0-9]*\.md\Z")


def resolve_live_index_home(m, stem):
    """The DECLARED HOME of a rotated stem's live index: one path, never a search.

    `DECISIONS` lives at the memory root and a family's shard under `backlog/`. The rule's other
    reader is `resolve_live_index_home` in check-memory-hygiene.sh, which check 10 calls; the
    cross-reader arm in this module's self-test compares the two for every declared stem through
    the shell's `--print-live-index-home`.

    A search by basename was the rule until TOOL-dHomedResolver-1, and it admitted every file that
    merely SHARED the stem's name: adopter ic's two build-folder ledgers named DECISIONS.md made the
    stem resolve to three indexes, so check 24 left the exclusivity half ungraded and check 10
    blamed the rotation. Under `shards` the population here also holds every file below `backlog/`,
    so a namesake in a subfolder of it collided in this reader alone.
    """
    return f"{m}/DECISIONS.md" if stem == "DECISIONS" else f"{m}/backlog/{stem}.md"


def read_backlog_mode(conf):
    """The declared backlog layout, through the PARSER module's one reader — never a second one.

    Lazily imported inside the function: this module imports `corpus_ids.parse_conf` at module
    scope, the parser module reads its conf through that same parser, and a module-level import each
    way is a cycle one edit away. The parser's exception becomes this module's, because every
    failure here is a named line and never a traceback.
    """
    _here = os.path.dirname(os.path.abspath(__file__))
    if _here not in sys.path:
        sys.path.insert(0, _here)
    import backlog  # noqa: E402  (deliberately late: see above)

    try:
        return backlog.read_conf(conf).mode
    except backlog.Problem as exc:
        raise Problem(f"row-grammar: {exc}") from None


def derive_row_stems(conf):
    """The family stems that name a ROW DOCUMENT in this tree's declared layout.

    Under `shards` every family has an authored shard, so every family is a stem. Under `builds` the
    file at `backlog/<FAMILY>.md` is a GENERATED view: its rows are link-wrapped renderings of asks
    filed elsewhere, so reading one as a row document would count a rendering as a keyed row and
    report a mis-segmented grammar against text no author wrote. A family ARCHIVE follows its live
    document out — check 9's archive guard owns it there, and check 10 says so in a count line.
    """
    return [] if read_backlog_mode(conf) == "builds" else derive_families(conf)


def row_docs(root, m, conf, rev=None):
    """Every row-shaped document: the live index, the backlog shards, and the rotated archives.

    `rev` lists them as they stood at that commit, through `git ls-tree`, rather than as tracked now
    — check 27's presence test, which reads the base's row documents with ONE selection rule rather
    than a second spelling of it.

    An archive is a ROTATION of one of those documents, so it is recognised by the name of the
    document it rotated — `DECISIONS` or a DECLARED family. The first cut kept only the `DECISIONS.`
    prefix, which left every rotated BACKLOG shard unscanned: measured at the widening, three files
    and 161 rows, carrying two duplicated ids that had been invisible to the bar since the day the
    archive holding them was written.

    NOT "every .md under archive/". That sweeps in the frozen charter snapshots and the retired
    ledger shards, which are prose. They contributed no keyed rows at 993b64c54 (2026-09-13), so the
    naive widening looked harmless — measured then, it moved the row count by nothing and the
    `loose` count by seven — but a
    quoted example row inside one would red the `unkeyed` branch on a file nobody is permitted to
    edit, and the only remedy would be to edit it.

    The family set is DECLARED rather than derived from the tree, deliberately: resolving an
    archive's stem against a live index would mean that deleting a shard silently removes its
    archives from the scan, which is the vacuity class this module exists to avoid. Check 10 DOES
    resolve, because its question is "which index should name this" — and it resolves at the stem's
    declared home, `resolve_live_index_home`, never by a search. This one's question is "is this a
    row document", and a declared answer cannot narrow behind your back.

    THE DECLARED LAYOUT NARROWS IT, and that is a declaration too rather than a resolution. Under
    `builds` the set is `DECISIONS.md` and its own archives, nothing else: the family files are
    generated views, ask uniqueness is the fold's corpus-wide verdict rather than a per-file one,
    and the per-build ask files hold one row per id by construction.
    """
    lister = ("git", "ls-tree", "-r", "--name-only", rev) if rev else ("git", "ls-files")
    tracked = [p for p in run(*lister, "--", m + "/", cwd=root).split("\n") if p]
    rot = build_rotated_re(conf)
    shards = read_backlog_mode(conf) != "builds"
    keep = []
    for p in tracked:
        base = os.path.basename(p)
        if p == f"{m}/DECISIONS.md" or (shards and p.startswith(f"{m}/backlog/")):
            keep.append(p)
        elif p.startswith(f"{m}/archive/") and "/" not in p[len(f"{m}/archive/"):]:
            if rot.match(base):
                keep.append(p)
    return sorted(keep)


def scan(root, conf):
    """-> (rows, unkeyed, dupes, loose, open_fences).

    `unkeyed` is [(path, line)] and `open_fences` is [(path, line)] — both carry LOCATIONS, because a
    bare count tells an operator a rule was broken and not where, and the duplicate branch beside them
    has always printed path and line.

    Fence handling is DELEGATED to the index generator's reader, which already strips one trailing CR,
    recognises `~~~`, and closes a fence only with the marker that opened it. This module shipped a
    private boolean toggle that did none of the three; a second fence machine in one kit is the
    two-answers class, and this one was the weaker copy.
    """
    m = conf["MEMORY_ROOT"]
    idre = id_pattern(conf)
    # A ROW leads with a dash and then an id, optionally emphasised. Anything else on the line is
    # prose and is not this check's business.
    rowre, generic = derive_row_re(conf), derive_generic_id_re()
    rows = loose = 0
    unkeyed, dupes, open_fences = [], [], []
    for p in row_docs(root, m, conf):
        seen = {}
        try:
            text = read(os.path.join(root, p))
        except OSError:
            # Tracked but absent from the worktree. Before this branch the open() raised
            # FileNotFoundError straight out of a gate leg, so a deleted-but-tracked row document
            # ended check 20 in a traceback rather than in the named failure this module's own
            # Problem docstring promises. Named, and TERMINAL for the same reason the open-fence
            # branch is: a duplicate hiding in a file nobody could read is invisible either way.
            raise Problem(f"row-grammar: {p} is tracked but is not on disk, so its rows could not "
                          f"be read — a document nobody can open is not a drained one")
        for n, line in unfenced_lines(text):
            if line is None:          # the document ended inside a fence; n is where it opened
                open_fences.append((p, n))
                continue
            if generic.search(line):
                loose += 1
            mm = rowre.match(line)
            if not mm:
                # A dash-led line that carries no id at all is prose, not an unkeyed row. A line that
                # leads with a dash AND holds an id somewhere later is the shape that would silently
                # drop out of a key-merge, so it is counted.
                if re.match(r"^\s*[-*]\s+", line) and idre.search(line):
                    unkeyed.append((p, n))
                continue
            rows += 1
            seen.setdefault(mm.group(1), []).append(n)
        for i, lines in sorted(seen.items()):
            if len(lines) > 1:
                dupes.append((p, i, lines))
    return rows, unkeyed, dupes, loose, open_fences


def read_duplicate_rows(root, conf):
    """-> {(shard, row key): count} of the `row-duplicates` home, read through the ledger factory this
    kit carries; an absent home is the empty population, the strictest one. A refused row is a Problem
    naming it, never a skipped line."""
    import legacy_ledger as LL  # noqa: E402  (deliberately late, as corpus_ids imports it)
    path = os.path.join(root, conf["MEMORY_ROOT"], DUPLICATES)
    if not os.path.isfile(path):
        return {}
    rows, bad = LL.read_rows(path, 2)
    if bad:
        raise Problem(f"row-grammar: {conf['MEMORY_ROOT']}/{DUPLICATES}: {LL.render_malformed(bad[0])}")
    return {key: row[0] for key, row in rows.items()}


def measure_duplicates(dupes):
    """-> {(shard, row key): count} of `scan`'s duplicates, each count the rows of its shard carrying it."""
    return {(p, i): len(lines) for p, i, lines in dupes}


# =========================================================================== THE EXPORTED GRAMMAR
# PKG-dCandidLodestar-59 S3/S4. One parse of a backlog row, so `PKG-dCandidLodestar-61` (severity
# backfill) and `PKG-dCandidLodestar-65` (`opened:` backfill) build their fields on ONE shape rather
# than inventing a fourth predicate. `scan()` above is DELIBERATELY not folded into this: it answers
# "is this line keyable and unique in its file", a per-file uniqueness question over every row
# document; this answers "what are this row's fields", and only the backlog shards carry status.
#
# WHY THIS IS A PARSE AND NOT A REGEX EVERY CALLER RE-SPELLS. Three predicates in this tree answered
# "how many live rows does memory/backlog/PKG.md carry" and returned three numbers. Measured at
# 8c8661a2:
#
#   plain `^- <ID> · <LIVE> · `                       260   misses the bolded id AND the 7 qualified
#   the same, tolerant of `**`                        261   misses the 7 comma-qualified statuses
#   drift_report.build_live_backlog_rows              271   counts DEFERRED and both `CLOSED by` rows
#
# The truth under this grammar is 268, and none of the three printed it. That is the repo's own
# `two-answers-to-one-question` class with a third answer bolted on. (Adopter nc's corpus throughout
# this block; see the module docstring.)
#
# THE FOUR DIVERGENCES, each a deliberate ruling rather than an accident:
#
#  1. `DEFERRED` IS TERMINAL. `memory/TEMPLATE-SPEC.md` and the charter's DoD both name CLOSED /
#     DEFERRED / WONTDO as the terminal set a spec header flips to, and this unit's own §6 AC1
#     spells live as OPEN|SPECCED|INPROGRESS|BLOCKED. `drift_report.py`'s `_TERMINAL_STATUSES` is
#     `("CLOSED", "WONTDO")` only, so it reads the one DEFERRED row live. That is the difference; it
#     is named here rather than silently reconciled, because a report-only signal counting a
#     deferred row as outstanding work is defensible and a GATE doing it is not. BOTH sets are
#     declared in `tree_lib.py` (`TERMINAL` for the index and check 24, `CENSUS_TERMINAL` here), so
#     the difference is one decision in one place — TOOL-aRepatriatedFork-9's section 8 F1.
#  2. A COMMA-QUALIFIED STATUS KEYS ON ITS FIRST TOKEN. Seven live rows read `OPEN, BACKEND`,
#     `OPEN, OPERATOR` or `BLOCKED, BACKEND`. Both `· <STATUS> · ` predicates drop all seven, so the
#     rows most likely to carry a security finding are the ones the count cannot see.
#  3. `CLOSED by <id>` KEYS AS CLOSED, with the id returned. `memory/backlog/PKG.md` documents this
#     form and three shipped rows use it, yet `drift_report`'s substring test looks for `· CLOSED ·`
#     and reads every one of them LIVE, while `check_core_ask_closures.ASK_ID` needs `([A-Z]+) ·`
#     and cannot see them at all. A closure form the file prescribes and no reader parses is worse
#     than one nobody uses.
#  4. AN ID-LESS ROW IS CLASSIFIED, NOT DROPPED. `memory/backlog/BRAND.md` carries nine rows in a
#     pre-dash `STATUS BRAND — text` form and two dash rows whose id is the bare family. Hygiene
#     check 8 needs a leading `-` or `|` AND an id-shaped token on one line, so all eleven are
#     invisible to it: eleven live rows nothing measures. They parse here as `legacy` and `unkeyed`
#     and they COUNT, which is the whole point of measuring a live set.
#
# WHAT IS DEFINED BUT NOT POPULATED. `severity` is returned raw and is NOT validated against a
# vocabulary: 24 rows carry one and the tokens observed run MED / LOW / HIGH / CORE ASK / GATE GAP /
# LEFT-SHIFT OWED and a dozen more, so a closed enum here would red the corpus on day one and hand
# `-61` a fight it has not chosen yet. `opened` has its PLACE fixed (immediately after severity,
# `opened: YYYY-MM-DD`) and zero rows carry it; `-65` populates it. Fixing the slot now is what
# stops `-65` from having to move every severity token to make room.

# DERIVED from the one vocabulary rather than retyped, so `STATUS_VOCAB` equals
# `tree_lib.STATUS_TOKENS` as a set by construction and a token added there is classified here.
TERMINAL_STATUSES = CENSUS_TERMINAL
LIVE_STATUSES = tuple(s for s in STATUS_TOKENS if s not in CENSUS_TERMINAL)
STATUS_VOCAB = LIVE_STATUSES + TERMINAL_STATUSES

# Longest-first, so `INPROGRESS` cannot be shadowed and `CLOSED` cannot swallow a longer neighbour.
_STATUS_ALT = "|".join(sorted(STATUS_VOCAB, key=len, reverse=True))
# An id, or the BARE FAMILY a row may carry instead. Written family-independently on purpose: the
# family alternation is `id_pattern`'s job and a row whose family is not declared is still a row
# whose status a census must count. Refusing it here would delete eleven BRAND rows from the answer.
#
# ANY NUMBER OF DASH SEGMENTS, not "bare family or family-slug-seq" (TOOL-aRepatriatedFork-9). The
# two-shape pattern the fork shipped had nothing between them, and adopter ic carries FROZEN legacy-era
# ids exactly there — `ABL-015`, `DPL-a012`, `PBL-011` — so 58 of its 796 dash-led backlog rows read
# as prose, 54 of them live: the under-count this grammar exists to end, moved to the next corpus.
# Measured 2026-09-23 on node a under this pattern: gov 629 of 629 rows, ic 796 of 796, and
# adopter nc's live count unchanged at 196. `keyed` still means "carries at least one dash".
_ROW_ID = r"[A-Z][A-Za-z0-9]{1,9}(?:-[A-Za-z0-9]+)*"
_MIDDOT = "·"

_DASH_ROW = re.compile(
    r"^\s*[-*]\s+"
    r"(?P<wrap>\*\*|`|)(?P<id>" + _ROW_ID + r")(?P=wrap)"
    r"\s*" + _MIDDOT + r"\s*(?P<status>" + _STATUS_ALT + r")\b"
    r"(?P<qual>(?:\s*,\s*[A-Z][A-Z0-9/-]*)*)"
    # The `by` token may be followed by ONE parenthetical before the separator: gov's own
    # `memory/backlog/TOOL.md` closes a row `CLOSED by deletion (<id>)`, and a `by` group admitting
    # one token and then demanding the middot read that row as prose (TOOL-aRepatriatedFork-9).
    r"(?:\s+by\s+(?P<by>[`*]{0,2}[A-Za-z0-9._-]+[`*]{0,2})(?:\s*\([^)]*\))?)?"
    r"\s*" + _MIDDOT + r"\s*(?P<body>.*)$"
)
# The pre-dash form nine BRAND rows still carry: `STATUS <ID or FAMILY> — text`.
_LEGACY_ROW = re.compile(
    r"^(?P<status>" + _STATUS_ALT + r")\b"
    r"(?P<qual>(?:\s*,\s*[A-Z][A-Z0-9/-]*)*)"
    r"\s+(?P<id>" + _ROW_ID + r")\s*[—-]\s+(?P<body>.*)$"
)
# A severity token heads the body and ends at the first `:` or `,`. Bounded to three words and 24
# characters so a body that merely OPENS in capitals ("NOT REAL. ...") is not mistaken for one.
_SEVERITY = re.compile(r"^(?P<sev>[A-Z][A-Z0-9]*(?:[ /-][A-Z0-9]+){0,2})\s*[:,]\s+(?P<rest>.*)$")
_OPENED = re.compile(r"^opened:\s*(?P<opened>\d{4}-\d{2}-\d{2})\s*[.,;]?\s*(?P<rest>.*)$")
_ARROW = "→"

# ---------------------------------------------------- PKG-dCandidLodestar-61: the DECLARED slot
# `-61` asked for severity to become a declared slot, and the shape it assumed — a vocabulary GROWN
# from whatever ships — is refused by the measurement rather than by preference. Over the 245 live
# rows of `memory/backlog/PKG.md` at 32bf8c15 the raw prefix above takes 46 DISTINCT values, and
# they are not 46 severities. Five different kinds of thing share that one position:
#
#   an urgency            BLOCKER 1 · HIGH 6 · MED 29 · LOW 17          53 rows
#   a kind of work        CORE ASK 11 · GATE GAP 5 · LEFT-SHIFT OWED 5 · …
#   a review-finding id   A5 · C8 · C10 · C17                            4 rows
#   an evidence state     CONFIRMED · MEASURED · RESEARCHED · UNVERIFIED 4 rows
#   a capitalised opener  `SIX, not five. …` at PKG-bLucidCadence-21     1 row
#
# A vocabulary grown from what ships would therefore DECLARE `SIX` and `C10` severities, and a
# triage sorting on it would rank a sentence opener against a blocker. That is not a stricter
# version of the raw field; it is the same field with a certificate stapled to it.
#
# So the slot is declared by SPLITTING the question, never by validating the answer. `severity`
# keeps `-59`'s contract byte for byte — raw, unvalidated, whatever the row put there, so every
# caller reading it sees what it always saw. `rank` is the DECLARED severity, populated only from
# the closed set below; any other prefix leaves it None with the raw token still readable beside it.
# Nothing is lost, no live row is reddened, and `rank` can never return `SIX`.
#
# THE SET IS CLOSED AT FOUR AND STAYS CLOSED. Those four are the only urgency-shaped tokens this
# corpus has ever run — checked over both live shards, their terminal rows, and all seven rotated
# `memory/archive/BACKLOG.*.md` snapshots. THE RULE FOR ADDING A FIFTH is a diff to this tuple plus
# an arm in the selftest: a code change a reviewer reads, never a config knob a session turns. That
# is the difference between a vocabulary and a registry, and the registry is what `corpus_ids.py`
# refused in writing.
#
# ORDER IS SEVERITY ORDER, most severe first, so `SEVERITY_VOCAB.index(row.rank)` is the triage
# sort key and no second table anywhere has to agree with this one.
SEVERITY_VOCAB = ("BLOCKER", "HIGH", "MED", "LOW")


class ParsedRow:
    """One backlog row's fields. Attribute access, so a later field is additive for every caller.

    `form` is 'dash' | 'legacy'; `keyed` is False when the id is a bare family with no slug and no
    sequence, which is a ROW without an id rather than a line that is not a row — the distinction
    hygiene check 8 cannot make and the reason BRAND rows of that shape go uncounted.
    """

    __slots__ = ("raw", "form", "id", "keyed", "status", "qualifiers", "closed_by",
                 "live", "severity", "rank", "opened", "body", "pointer")

    def __init__(self, **kw):
        for s in self.__slots__:
            setattr(self, s, kw.get(s))


def parse_row(line):
    """-> ParsedRow, or None when the line is prose rather than a row.

    Returning None for prose and a ParsedRow for an id-less row is the whole contract: a caller that
    conflates the two re-invents the bug in divergence 4 above.
    """
    line = line.rstrip("\n").rstrip("\r")
    m = _DASH_ROW.match(line)
    form = "dash"
    if not m:
        m = _LEGACY_ROW.match(line)
        form = "legacy"
    if not m:
        return None
    body = m.group("body").strip()
    pointer = None
    if _ARROW in body:
        body, _, pointer = body.rpartition(_ARROW)
        body, pointer = body.strip(), pointer.strip() or None
    severity = opened = None
    sm = _SEVERITY.match(body)
    if sm:
        severity, body = sm.group("sev"), sm.group("rest").strip()
    om = _OPENED.match(body)
    if om:
        opened, body = om.group("opened"), om.group("rest").strip()
    rid = m.group("id")
    qual = tuple(q.strip() for q in m.group("qual").split(",") if q.strip())
    by = m.groupdict().get("by")
    return ParsedRow(raw=line, form=form, id=rid, keyed=("-" in rid),
                     status=m.group("status"), qualifiers=qual,
                     closed_by=(by.strip("`*") if by else None),
                     live=(m.group("status") in LIVE_STATUSES),
                     severity=severity,
                     # The declared slot. Membership, not normalisation: a prefix the vocabulary
                     # does not hold leaves this None rather than being coerced into the nearest
                     # value, because a guess here is exactly the "labelled by guess" the unit's
                     # own §3 puts out of scope.
                     rank=(severity if severity in SEVERITY_VOCAB else None),
                     opened=opened, body=body, pointer=pointer)


def scan_backlog_shards(root, conf):
    """The shards a live-row census reads: every tracked `.md` under <memory>/backlog/."""
    m = conf["MEMORY_ROOT"]
    return sorted(p for p in run("git", "ls-files", "--", f"{m}/backlog/", cwd=root).split("\n")
                  if p.endswith(".md"))


def measure_census(root, conf):
    """-> [{shard, live, terminal, unkeyed, rows, dashes, note}], one entry per tracked shard.

    A shard tracked but absent from the worktree reports `note` and None counts rather than 0 — a
    missing file is a different fact from a drained one, and reporting it as 0 is how a deleted
    shard reads as a successful drain (`drift_report.py:1103` is the model).
    """
    out = []
    for rel in scan_backlog_shards(root, conf):
        try:
            text = read(os.path.join(root, rel))
        except OSError:
            out.append({"shard": rel, "live": None, "terminal": None, "unkeyed": None,
                        "rows": None, "dashes": None, "unranked": None,
                        "note": "tracked but not on disk"})
            continue
        live = term = unkeyed = rows = dashes = unranked = 0
        for _n, line in unfenced_lines(text):
            if line is None:
                continue
            if re.match(r"^\s*[-*]\s+", line):
                dashes += 1
            r = parse_row(line)
            if r is None:
                continue
            rows += 1
            if not r.keyed:
                unkeyed += 1
            if r.live:
                live += 1
                # Counted over LIVE rows only. A terminal row nobody will ever rank again is not
                # debt, and counting it would make the ratchet move when a row CLOSES — a pin that
                # falls for the right reason and rises for the wrong one measures neither.
                if r.rank is None:
                    unranked += 1
            else:
                term += 1
        out.append({"shard": rel, "live": live, "terminal": term, "unkeyed": unkeyed,
                    "rows": rows, "dashes": dashes, "unranked": unranked, "note": None})
    return out


def check_census_floor(rows):
    """The NON-VACUITY floor for the census, as a list of messages.

    Without it a grammar that stopped matching prints `live=0` for every shard and reads as the
    drain this unit exists to perform — a gate whose success state and whose total failure state are
    the same bytes. The floor is a RATIO, not a count: a shard that legitimately drains to zero rows
    has no dash-led lines either, so `dashes > 0 and rows == 0` selects only the broken case.
    """
    bad = []
    for r in rows:
        if r["note"]:
            bad.append(f"{r['shard']}: {r['note']} — a tracked shard nobody can read is not a "
                       f"drained one, and counting it as 0 live rows would say it is")
        elif r["dashes"] and not r["rows"]:
            bad.append(f"{r['shard']}: {r['dashes']} dash-led line(s) and NOT ONE parsed as a row — "
                       f"the row grammar has stopped matching, and every count below it is 0 for "
                       f"the wrong reason")
    return bad



# The names adopter nc's two importers already call (`check_closed_build_rows.py` and the census floor
# it reads). The definitions above lead with a declared verb, per the unit's section 8 F4; these are
# ALIASES, not definitions, so that fork's callers run against gov's bytes unchanged until they follow.
backlog_shards = scan_backlog_shards
census = measure_census
census_problems = check_census_floor

def cmd_check(root, conf):
    rows, unkeyed, dupes, loose, open_fences = scan(root, conf)
    bad = []
    if rows == 0 and loose:
        bad.append(f"check {CHECK}: {loose} line(s) under the row documents carry id-shaped text but "
                   f"NOT ONE keyed as a row — the grammar is mis-segmented. (A tree with no ids at "
                   f"all is young, not broken, and stays silent.)")
    # An open fence is checked BEFORE anything derived from the scan, because a document the reader
    # could not finish is a document whose row set is unknown — reporting "0 duplicates" over it would
    # be the silent skip this branch exists to replace.
    if open_fences:
        bad.append(f"check {CHECK}: {len(open_fences)} row document(s) end inside a fenced block that "
                   f"is never closed, so every line after it was unreadable and any duplicate below "
                   f"it is invisible:")
        for p, n in open_fences:
            bad.append(f"    {p}: fence opened at line {n} and never closed")
        # TERMINAL. The duplicates below are derived from a read that stopped early, so comparing
        # them against the population would call every row the fence hid stale. Refuse first.
        print(chr(10).join(bad))
        return 1
    if unkeyed:
        bad.append(f"check {CHECK}: {len(unkeyed)} dash-led line(s) carry an id the row grammar "
                   f"cannot key, so a key-merge would drop or duplicate them:")
        for p, n in unkeyed:
            bad.append(f"    {p}:{n}")
    # The duplicates against their population (TOOL-dWitnessedBar-17 S1), both ways through the ledger
    # factory's `compare_counts`: a new duplicate is a key with no row, a repaired one a row no
    # duplicate matches, so a repair and a new duplicate can never net to zero.
    import legacy_ledger as LL  # noqa: E402  (deliberately late, as `read_duplicate_rows`)
    home = f"{conf['MEMORY_ROOT']}/{DUPLICATES}"
    lines_of = {(p, i): lines for p, i, lines in dupes}
    found = LL.compare_counts(measure_duplicates(dupes), read_duplicate_rows(root, conf), "shrink-only")
    new = [(key, have) for name, key, have, _want in found if name == "undeclared site"]
    if new:
        bad.append(f"check {CHECK}: {len(new)} id(s) appear more than once within one row document "
                   f"with no row in {home} — an index that answers to one id twice has two "
                   f"answers to one question:")
        for (p, i), _have in new:
            bad.append(f"    {p}: {i} at lines {', '.join(str(x) for x in lines_of[(p, i)])}")
    for name, (p, i), have, want in found:
        if name == "unmeasured row":
            bad.append(f"check {CHECK}: {home} holds the row {p} {i}, which no duplicate matches — a "
                       f"stale row; the population is shrink-only, so delete it to lock the repair in")
        elif name in ("count rose", "count fell"):
            bad.append(f"check {CHECK}: {p}: {i} appears {have} time(s) against its row's {want} in "
                       f"{home} — {'a duplicate grew' if name == 'count rose' else 'lower the row'}")
    # The census floor (S3). This arm asserts nothing about HOW MANY live rows there should be — that
    # population, `live-rows`, is registered unseeded — only that the grammar still resolves the
    # population at all. Without it, `--report`'s numbers and every consumer built on `parse_row`
    # degrade to zero silently.
    shards = measure_census(root, conf)
    floor = check_census_floor(shards)
    bad.extend(f"check {CHECK}: {msg}" for msg in floor)
    if bad:
        print(chr(10).join(bad))
        return 1
    live = sum(s["live"] for s in shards)
    print(f"row-grammar: clean ({rows} row(s) across the row documents, {len(dupes)} keyed "
          f"duplicate(s), {live} live backlog row(s) across {len(shards)} shard(s))")
    # A skip announces itself, INSIDE the green output, because that is the only place the operator
    # who could arm it is looking. The live-row and unranked-row populations are registered with
    # `seed = []` (TOOL-dWitnessedBar-17 S2), so each shard's two counts are measured and not gated.
    for s in shards:
        if s["note"] is None:
            print(f"row-grammar: NOT MEASURED — {s['shard']}: {s['live']} live row(s), "
                  f"{s['unranked']} of them unranked, counted and NOT gated; "
                  f"{' and '.join(UNSEEDED_SHARD_POPULATIONS)} are registered unseeded")
    return 0


# The lifecycle vocabulary is `tree_lib`'s, imported at the top rather than retyped: it is the single
# source check 8 already reads, and a second copy here would be the two-answers class inside the
# module that exists to stop it. Retyping it is also what let the first cut read the prose words
# `ONE`, `S`, `W` and `CORRECTS` as status tokens in a decision archive.


def check_rotation(root, conf):
    """-> (findings, graded, mode). Does this tree HONOUR its declared ROTATION_MODE?

    Under `cut` an id sits in exactly ONE file, so a rotated archive owes two things: every row in it
    is terminal, and none of its ids is also in the live index it was cut from. Those two together
    are what `cut` means.

    Under `snapshot` the overlap is legal by construction and the assertion inverts to "an archived
    row is never edited after the rotation" — a git-history property whose baseline is the commit
    that ADDED the archive. That baseline is NOT resolvable here and the measurement is recorded
    rather than assumed: `git log --diff-filter=A` returns EMPTY for two of this repo's four
    archives, because a rotation lands inside a MERGE and only `git log -m` sees it; the plain,
    `--full-history` and `-m` spellings disagree on a third; and `git log ""..HEAD -- <path>` exits 0
    printing nothing, so an unresolved baseline reports a clean archive. An arm that cannot find its
    own starting point and says so by staying silent is the reassuring zero this kit refuses. The
    mode is ANNOUNCED as ungraded instead, on every run.
    """
    m = conf["MEMORY_ROOT"]
    mode = conf.get("ROTATION_MODE", "").strip()
    idre = id_pattern(conf)
    rowre = derive_row_re(conf)
    statusre = re.compile(r"^\s*[-*]\s+[`*]*" + idre.pattern + r"[`*]*\s*·\s*("
                          + "|".join(STATUS_TOKENS) + r")\b")
    docs = row_docs(root, m, conf)
    archives = [p for p in docs if p.startswith(f"{m}/archive/")]
    live = [p for p in docs if not p.startswith(f"{m}/archive/")]
    if mode not in ("cut", "snapshot"):
        return ([f"check {ROTATION_CHECK}: ROTATION_MODE is UNDECLARED, so nothing grades what a "
                 f"rotation means in this tree. {len(archives)} rotated archive(s) are ungraded. "
                 f"Declare `cut` or `snapshot` in .memory-tree.conf to turn this check on."], 0, mode)
    if mode == "snapshot":
        return ([f"check {ROTATION_CHECK}: ROTATION_MODE is `snapshot`, which this engine does NOT "
                 f"grade — see check_rotation's docstring for the measurement. {len(archives)} "
                 f"rotated archive(s) are ungraded, and nothing here says your archives are "
                 f"faithful."], 0, mode)

    bad = []
    for a in archives:
        stem = os.path.basename(a).split(".")[0]
        # The declared home, and only it (TOOL-dHomedResolver-1). `live` is the tracked row-document
        # set, so a home that is not tracked yields no index and the branch below names it.
        home = resolve_live_index_home(m, stem)
        idx = [home] if home in live else []
        # A shard under backlog/ carries a lifecycle token per row; the decision index does not.
        status_bearing = bool(idx) and idx[0].startswith(f"{m}/backlog/")
        rows, ids = [], set()
        for n, line in unfenced_lines(read(os.path.join(root, a))):
            if line is None:
                continue                      # check 20 owns the unterminated-fence refusal
            mm = rowre.match(line)
            if not mm:
                continue
            ids.add(mm.group(1))
            st = statusre.match(line)
            rows.append((n, mm.group(1), st.group(1) if st else None))
        # (a) TERMINAL ONLY. A row whose status this cannot READ is NOT counted terminal — it is a
        # row the check could not grade, and a skip that looks like a pass is not coverage.
        nonterm = [r for r in rows if r[2] is not None and r[2] not in TERMINAL_STATUS]
        ungraded = [r for r in rows if r[2] is None] if status_bearing else []
        if not status_bearing:
            # A decision row carries no lifecycle token, so "terminal only" is vacuously true here
            # and asserting it is a category error — this build's forensics record says so. The
            # EXCLUSIVITY half below still applies, and is where a decision id duplicated between
            # the index and its archive would surface.
            nonterm = []
        if nonterm:
            bad.append(f"    {a}: {len(nonterm)} non-terminal row(s) in a `cut` archive — under cut a "
                       f"non-terminal row stays in the live index and never rotates: "
                       + ", ".join(f"{r[1]} ({r[2]}) at line {r[0]}" for r in nonterm[:6]))
        if ungraded:
            bad.append(f"    {a}: {len(ungraded)} row(s) carry no readable status token, so this check "
                       f"could not grade them either way: "
                       + ", ".join(f"{r[1]} at line {r[0]}" for r in ungraded[:6]))
        # (b) EXCLUSIVITY. One id, one file.
        if not idx:
            bad.append(f"    {a}: stem '{stem}' declares its live index at {home}, which is not "
                       f"tracked, so the exclusivity half was NOT graded for it (check 10 reports "
                       f"the missing home)")
            continue
        live_ids = {mm.group(1) for _n, line in unfenced_lines(read(os.path.join(root, idx[0])))
                    if line is not None and (mm := rowre.match(line))}
        both = sorted(ids & live_ids)
        if both:
            bad.append(f"    {a}: {len(both)} id(s) also live in {idx[0]}, so the pair does not "
                       f"partition the family: " + " ".join(both[:8]))
    return (bad, len(archives), mode)


def cmd_check_rotation(root, conf):
    findings, graded, mode = check_rotation(root, conf)
    if mode not in ("cut",):
        print(findings[0])
        return 0
    if findings:
        print(f"check {ROTATION_CHECK}: the declared ROTATION_MODE is `cut` and this tree does not "
              f"honour it — an id must sit in exactly ONE file:")
        print("\n".join(findings))
        return 1
    # ANTI-VACUITY. A clean verdict over zero archives is the reassuring zero this kit refuses, in
    # the check whose whole subject is a population that may legitimately be empty.
    if graded == 0:
        print(f"rotation-mode: `cut` declared and NO rotated archive exists yet — this check graded "
              f"NOTHING, and a green verdict here is coverage of nothing.")
        return 0
    print(f"rotation-mode: clean (`cut`, {graded} rotated archive(s): terminal-only and disjoint "
          f"from their live indexes)")
    return 0


# ============================== CHECK 27 — a newly added record that ranks as a near match names it
# TOOL-aGraftedHelix-9. Prior art used to be checked only as a lens of a spec audit, so two nodes
# could each record what is in effect one decision, or a decision that quietly narrows an older one,
# with every leg green. The predicate is pinned in the unit's spec §4 because its §8 F1 measured the
# floor with exactly this construction; a different one is a different floor. What it does NOT check
# is stated in the module docstring.
RELATION_CHECK = 27
RELATION_KEY = "NEAR_MATCH_GATE"
# The three tokens that answer a near match on their own. Only `supersedes <id>` reaches the
# superseded-by map, which is why a finding's remedy names that form.
RELATION_TOKEN_RE = re.compile(r"\b(supersedes|coexists-with|disputes)\b", re.I)
# The replay's band edges, printed on every `--measure-relations` run.
RELATION_BANDS = (0.10, 0.125, 0.15, 0.175, 0.20)
# `(?<![\w-])` / `(?![\w-])`: a name delimited so `TOOL-a-1` is not found inside `TOOL-a-12`.
NAME_EDGE = (r"(?<![\w-])(?:", r")(?![\w-])")


def read_relation_gate(conf):
    """-> `(mode, floor)` from NEAR_MATCH_GATE, or None when it is blank, which is NOT ARMED.

    Blank is the kit's shipped value and is announced on every run rather than passed over: a floor
    measured on one corpus is not a floor for another, so arming is the adopter's measured act
    (`--measure-relations` is the instrument). A malformed value is a named refusal, never a
    traceback and never a guess at what was meant.
    """
    raw = conf.get(RELATION_KEY, "").strip()
    if not raw:
        return None
    mm = re.fullmatch(r"(red|warn):([0-9]*\.?[0-9]+)", raw)
    floor = float(mm.group(2)) if mm else 0.0
    if not mm or not 0 < floor <= 1:
        raise Problem(f"row-grammar: {RELATION_KEY}='{raw}' is not `red:<floor>` or `warn:<floor>` "
                      f"with the floor a decimal in (0, 1]; blank it to leave check {RELATION_CHECK} "
                      f"unarmed")
    return mm.group(1), floor


def load_index_builder():
    """-> this kit's `id_grammar` module, check 27's index builder, or a refusal naming it and the key.

    An absent or too-old index builder while the key is armed is a NAMED refusal: a check that could
    not rank anything and exited 0 would read as a clean range. Imported with
    `sys.dont_write_bytecode` set first, so the import writes nothing inside the audited tree.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    where = os.path.join(here, "id_grammar.py").replace(os.sep, "/")
    if not os.path.isfile(where):
        raise Problem(f"row-grammar: check {RELATION_CHECK} is armed by {RELATION_KEY} and ranks with "
                      f"this kit's index builder in id_grammar.py, which is not installed — {where}. "
                      f"Restore it from the memory-tree kit, or blank {RELATION_KEY}")
    sys.dont_write_bytecode = True
    if here not in sys.path:
        sys.path.insert(0, here)
    try:
        import id_grammar  # noqa: E402  (deliberately late: an unarmed run never needs it)
    except Exception as exc:  # noqa: BLE001 — a traceback here would be the finding
        raise Problem(f"row-grammar: check {RELATION_CHECK} could not import this kit's "
                      f"id_grammar.py from {here}: {type(exc).__name__}: {exc}") from None
    missing = [n for n in ("build_fts_rows", "match_expr", "terms", "ALIAS_WEIGHT")
               if not hasattr(id_grammar, n)]
    if missing:
        raise Problem(f"row-grammar: check {RELATION_CHECK} is armed by {RELATION_KEY}, but this "
                      f"kit's id_grammar.py at {here} predates {', '.join(missing)}; update it, or "
                      f"blank {RELATION_KEY}")
    return id_grammar


def derive_relation_successors(root):
    """-> `{old id: [[new id, 'whole'|'partial'], ...]}`, the map `TOOL-aGraftedHelix-4` serves.

    That unit's two functions and no third, called the way `query.py`'s row writer calls them:
    `extract_supersessions` over every file `id_grammar.corpus_inputs` lists, then one
    `derive_supersession_map` with every anchored id as defined. Read directly rather than from
    recall's rows in the shared tag index, because `query.load_served_set` writes those rows for any
    pair it has not extracted, and a hygiene leg must not write a shared index as a side effect of
    grading.

    `id_grammar` binds its default grammar to the repository this kit is INSTALLED in, which is the
    audited one on every real run (`grammar-bound-to-the-wrong-root`). The self-test's arms that
    reach this run a copy-install fixture for that reason. Call it after `load_index_builder`, which
    put the kit on `sys.path`.
    """
    import pathlib
    try:
        import id_grammar  # noqa: E402  (deliberately late: only an unsatisfied near match needs it)
        need = ("corpus_inputs", "extract_records", "extract_supersessions", "derive_supersession_map")
        missing = [n for n in need if not hasattr(id_grammar, n)]
        if missing:
            raise Problem(f"row-grammar: check {RELATION_CHECK} needs the superseded-by map, and this "
                          f"kit's id_grammar.py predates {', '.join(missing)}; update it")
        repo = pathlib.Path(root)
        files, _declared = id_grammar.corpus_inputs(repo)
        edges, defined = [], set()
        for path in files:
            try:
                text = (repo / path).read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            if not text:
                continue
            recs = id_grammar.extract_records(path, text)
            defined.update(r["id"] for r in recs)
            edges += id_grammar.extract_supersessions(path, text, recs)
        return id_grammar.derive_supersession_map(edges, defined)[0]
    except Problem:
        raise
    except Exception as exc:  # noqa: BLE001 — the sibling's own errors are different classes
        raise Problem(f"row-grammar: check {RELATION_CHECK} could not derive the superseded-by map "
                      f"from id_grammar.py: {type(exc).__name__}: {exc}") from None


def scan_records(root, conf):
    """-> one dict per record of check 27's population, in a FIXED order the index's rowids follow.

    Every row the row grammar keys in the decision index and its rotated archives (the members of
    `row_docs()` whose stem is `DECISIONS`), then every tracked gotcha record directly under
    `<memory>/gotchas/` except its `INDEX.md`. Texts are read from the worktree, which is HEAD's on a
    clean tree. Fields: `kind` (row | gotcha) · `ident` (the id | the file stem) · `names` (what a
    record names it by: the id | the stem and the front-matter `name`) · `where` (`<path>:<line>` |
    `<path>`) · `path` · `summary` (what similarity is measured on: the line after the keyed prefix |
    the front-matter `description`) · `full` (what satisfaction reads: the whole line | the whole
    file) · `slug` (the id's middle segment | None) · `body`, a gotcha's only (what check 28 keys:
    the text after the front-matter block, or the whole file when it has none).
    """
    m = conf["MEMORY_ROOT"]
    rowre = derive_row_re(conf)
    # A row's slug is the id parser's, under the default tree's slug class the row regex bound and
    # any family (TOOL-dTotalRecall-45 S3); `backlog` is imported late, as `read_backlog_mode` says.
    _here = os.path.dirname(os.path.abspath(__file__))
    if _here not in sys.path:
        sys.path.insert(0, _here)
    import backlog  # noqa: E402  (deliberately late: see `read_backlog_mode`)
    parse_id_parts = backlog.load_id_grammar().parse_id_parts
    out = []
    for p in row_docs(root, m, conf):
        if os.path.basename(p).split(".")[0] != "DECISIONS":
            continue
        try:
            text = read(os.path.join(root, p))
        except OSError:
            raise Problem(f"row-grammar: {p} is tracked but is not on disk, so check "
                          f"{RELATION_CHECK} could not read its rows") from None
        for n, line in unfenced_lines(text):
            mm = rowre.match(line) if line is not None else None
            if mm:
                rid = mm.group(1)
                try:
                    slug = parse_id_parts(rid, None, alt=backlog.ANY_FAMILY)[1]
                except ValueError:
                    slug = ""
                out.append({"kind": "row", "ident": rid, "names": [rid], "where": f"{p}:{n}",
                            "path": p, "summary": line[mm.end():], "full": line, "slug": slug})
    gdir = f"{m}/gotchas/"
    for p in run("git", "ls-files", "--", gdir, cwd=root).split("\n"):
        if not p.endswith(".md") or "/" in p[len(gdir):] or p == f"{gdir}INDEX.md":
            continue
        try:
            with open(os.path.join(root, p), encoding="utf-8", errors="replace") as fh:
                text = fh.read()
        except OSError:
            raise Problem(f"row-grammar: {p} is tracked but is not on disk, so check "
                          f"{RELATION_CHECK} could not read it") from None
        # Column-0 `key: value` lines inside the block, the rule `gotchas.py` enforces for checks
        # 17-19; a malformed block is theirs to red, and reads here as an empty description.
        fm = {}
        hm = FM_RE.match(text)
        for line in (hm.group(1).split("\n") if hm else []):
            if line[:1].isspace() or ":" not in line:
                continue
            k, _, v = line.partition(":")
            fm[k.strip()] = v.strip()
        stem = os.path.basename(p)[:-3]
        out.append({"kind": "gotcha", "ident": stem, "names": [stem, fm.get("name", "")],
                    "where": p, "path": p, "summary": fm.get("description", ""), "full": text,
                    "slug": None, "body": text[hm.end():] if hm else text})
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


def derive_relation_base(root, base=None, check=None):
    """-> the commit check 27 measures from: `base` resolved, or the mainline merge-base.

    `check-verdict-epoch.sh`'s derivation: the merge-base of `<remote>/<branch>` and HEAD, then of
    `<branch>` and HEAD, with `<branch>` from GOV_DEFAULT_BRANCH or `main`. The remote first, so a
    stale local `main` cannot widen the range. No base while armed is a RED naming it, because the
    bar judges a leg by its exit code and a zero-status skip would read as a pass. `check` names the
    caller in an unresolvable explicit base's refusal; check 28 reads the same base.
    """
    if base:
        p = subprocess.run(["git", "rev-parse", "--verify", "--quiet", base + "^{commit}"], cwd=root,
                           capture_output=True, text=True, encoding="utf-8")
        if p.returncode != 0 or not p.stdout.strip():
            raise Problem(f"row-grammar: check {check or RELATION_CHECK} was given the base '{base}', "
                          f"which does not resolve to a commit here")
        return p.stdout.strip()
    # The remote and its branch are the ladder's (TOOL-dLadderedRemote-2), `main` when none is named;
    # a refusal is the same red, naming it, because falling back to local is what the remote-first
    # order exists to prevent.
    remote, branch, _observed, refusal = resolve_remote(root)
    if refusal:
        raise Problem(f"row-grammar: check {RELATION_CHECK} is armed and found no mainline base — {refusal}")
    branch = branch.strip() or "main"
    refs = (f"{remote}/{branch}", branch) if remote else (branch,)
    for ref in refs:
        p = subprocess.run(["git", "merge-base", ref, "HEAD"], cwd=root, capture_output=True,
                           text=True, encoding="utf-8")
        if p.returncode == 0 and p.stdout.strip():
            return p.stdout.strip()
    raise Problem(f"row-grammar: check {RELATION_CHECK} is armed and found no mainline base — neither "
                  f"{' nor '.join(refs)} shares history with HEAD, so no added record can be "
                  f"told from an old one. Fetch full history, set GOV_DEFAULT_BRANCH, or pass a base")


def scan_added_records(root, conf, base, recs):
    """-> `(added, eligible)`: the records of `recs` whose identity is absent at `base`, and those
    present there, both as the same dicts `scan_records` returned.

    IDENTITY, never diff lines. A row is present at the base when the row grammar keys its id in
    the base's row documents, each read with `git show`; a gotcha when `git ls-tree` lists its path.
    So a gotcha renamed inside the range is added under its new name and never eligible under its
    old one, which `--diff-filter=A` with git's default rename detection would get wrong.
    """
    m = conf["MEMORY_ROOT"]
    rowre = derive_row_re(conf)
    present = set()
    for p in row_docs(root, m, conf, rev=base):
        if os.path.basename(p).split(".")[0] != "DECISIONS":
            continue
        for _n, line in unfenced_lines(run("git", "show", f"{base}:{p}", cwd=root)):
            mm = rowre.match(line) if line is not None else None
            if mm:
                present.add(("row", mm.group(1)))
    for p in run("git", "ls-tree", "--name-only", base, "--", f"{m}/gotchas/", cwd=root).split("\n"):
        if p.endswith(".md") and os.path.basename(p) != "INDEX.md":
            present.add(("gotcha", os.path.basename(p)[:-3]))
    added = [r for r in recs if (r["kind"], r["ident"]) not in present]
    eligible = [r for r in recs if (r["kind"], r["ident"]) in present]
    return added, eligible


def measure_near_match(ig, db, recs, tsets, i, eligible):
    """-> `(j, jaccard, shared, own)` for record `i`'s TOP ELIGIBLE hit; `j` is None when it has none.

    Steps 2 to 4 of the spec's predicate. The query is `id_grammar.match_expr` over the record's summary,
    ranked by `bm25(d, 1.0, 1.0, ALIAS_WEIGHT)`, LIMIT 200, and the first returned rowid `eligible`
    accepts is the hit. `own` is a hit that is a row of the record's own slug: grading ENDS there
    and never advances to the next hit, because the measurement dropped those pairs and advancing was
    not measured. `shared` is the shared terms of four or more characters; the caller applies the
    floor, so the replay can count every band from one ranking. No syntax error is caught here:
    `match_expr` double-quotes every term, so a MATCH that fails is a broken index, not a miss.
    """
    r = recs[i]
    ranked = [x[0] for x in db.execute(
        "SELECT rowid FROM d WHERE d MATCH ? ORDER BY bm25(d, 1.0, 1.0, ?) LIMIT 200",
        (ig.match_expr(r["summary"]), ig.ALIAS_WEIGHT))]
    j = next((x for x in ranked if x != i and eligible(x)), None)
    if j is None:
        return None, 0.0, [], False
    h = recs[j]
    if r["kind"] == "row" and h["kind"] == "row" and r["slug"] == h["slug"]:
        return j, 0.0, [], True
    a, b = tsets[i], tsets[j]
    return j, len(a & b) / max(1, len(a | b)), sorted(t for t in a & b if len(t) >= 4), False


def check_relations(root, conf, base, gate, ig):
    """-> `(findings, stats)` for every record added since `base`. Step 5 of the predicate is here.

    The index holds the WHOLE population at HEAD, so its term statistics are the replay's; only the
    records present at the base are eligible hits. A near match is satisfied when the new record's
    full text names the hit, names a successor the superseded-by map holds for it, or carries a
    relation token. The map costs a corpus walk, so it is derived only when some near match is
    unsatisfied by the cheap two, and once.
    """
    mode, floor = gate
    recs = scan_records(root, conf)
    added, eligible = scan_added_records(root, conf, base, recs)
    stats = {"graded": len(added), "base": len(eligible), "near": 0, "satisfied": 0, "own": 0}
    if not added:
        return [], stats
    db = ig.build_fts_rows(sqlite3.connect(":memory:"), "d", [
        {"id": r["ident"] if r["kind"] == "row" else "", "path": r["path"], "text": r["summary"]}
        for r in recs])
    tsets = [set(ig.terms(r["summary"])) for r in recs]
    pos = {id(r): i for i, r in enumerate(recs)}
    ok = {pos[id(r)] for r in eligible}
    unsat = []
    for r in added:
        j, jac, shared, own = measure_near_match(ig, db, recs, tsets, pos[id(r)], ok.__contains__)
        if own:
            stats["own"] += 1
            continue
        if j is None or not shared or jac < floor:
            continue
        stats["near"] += 1
        names = [x for x in recs[j]["names"] if x]
        named = re.compile(NAME_EDGE[0] + "|".join(map(re.escape, names)) + NAME_EDGE[1])
        if named.search(r["full"]) or RELATION_TOKEN_RE.search(r["full"]):
            stats["satisfied"] += 1
            continue
        unsat.append((r, recs[j], jac, shared))
    smap = derive_relation_successors(root) if unsat else {}
    findings = []
    for r, h, jac, shared in unsat:
        edges = smap.get(h["ident"], [])
        succ = [n for n, _kind in edges]
        if succ and re.search(NAME_EDGE[0] + "|".join(map(re.escape, succ)) + NAME_EDGE[1],
                              r["full"]):
            stats["satisfied"] += 1
            continue
        # The tag is `TOOL-aGraftedHelix-4`'s spelling (`query.render_supersession_tag`): the whole
        # successors, or the partial ones when there is no whole edge.
        whole = [n for n, kind in edges if kind == "whole"]
        tag = (f" [superseded by {', '.join(whole)}]" if whole else
               f" [partly superseded by {', '.join(succ)}]" if succ else "")
        head = f"check {RELATION_CHECK}:" if mode == "red" else "WARN"
        terms = ", ".join(f"`{t}`" for t in shared[:3])
        findings.append(f"{head} {r['ident']} ({r['where']}) near-matches {h['ident']}{tag} at "
                        f"{jac:.3f}, shared {terms} — name it, or carry supersedes <id>, "
                        f"coexists-with or disputes")
    return findings, stats


def cmd_check_relations(root, conf, base=None):
    gate = read_relation_gate(conf)
    if gate is None:
        # An unarmed run reads no history at all, so a tree with no mainline still runs green.
        print(f"row-grammar: check {RELATION_CHECK} NOT ARMED — {RELATION_KEY} is blank, so no added "
              f"record was compared")
        return 0
    ig = load_index_builder()
    sha = derive_relation_base(root, base)
    findings, st = check_relations(root, conf, sha, gate, ig)
    for f in findings:
        print(f)
    print(f"row-grammar: check {RELATION_CHECK} graded {st['graded']} added record(s) in "
          f"{sha[:8]}..HEAD against {st['base']} at base — {st['near']} near match(es), "
          f"{st['satisfied']} satisfied, {st['own']} own-session, mode {gate[0]} floor {gate[1]:g}")
    return 1 if findings and gate[0] == "red" else 0


def cmd_measure_relations(root, conf, floor=None, base=None):
    """The replay §8 F1 decided the floor with, shipped so an adopter can measure their own.

    Every row and gotcha present at HEAD (and at `base`, when given, so a measurement repeats exactly
    after newer records have moved the index's term statistics) is ranked against the records OLDER
    than it with the check's own predicate. A row's add commit is the first commit in
    `git log --reverse -m -p` over the decision index and its archives whose diff adds a line the
    row grammar keys with its id; `-m` because a merge's own resolution can add a row no parent
    carries. A gotcha's is the first `--diff-filter=A` commit naming its path in the same flags.
    OLDER is an earlier committer time. A record with no add commit is neither ranked nor ranked
    against, and is counted.
    """
    gate = read_relation_gate(conf)
    if floor is None:
        if gate is None:
            raise Problem(f"row-grammar: --measure-relations needs a floor: pass one, or declare "
                          f"{RELATION_KEY}")
        floor = gate[1]
    else:
        try:
            floor = float(floor)
        except ValueError:
            floor = -1.0
        if not 0 < floor <= 1:
            raise Problem("row-grammar: --measure-relations takes a floor that is a decimal in (0, 1]")
    ig = load_index_builder()
    m = conf["MEMORY_ROOT"]
    recs = scan_records(root, conf)
    sha = derive_relation_base(root, base) if base else None
    if sha:
        recs = scan_added_records(root, conf, sha, recs)[1]
    docs = [p for p in row_docs(root, m, conf) if os.path.basename(p).split(".")[0] == "DECISIONS"]
    rowre = derive_row_re(conf)
    gdir = f"{m}/gotchas/"
    times, cur = {}, None
    walks = (("row", ["-p", "-U0", "--"] + docs),
             ("gotcha", ["--diff-filter=A", "--name-only", "--", gdir]))
    for kind, argv in walks:
        p = subprocess.run(["git", "log", "--reverse", "-m", "--no-renames", "--format=@@C %H %ct"]
                           + argv, cwd=root, capture_output=True, text=True, encoding="utf-8",
                           errors="replace")
        if p.returncode != 0:
            raise Problem(f"row-grammar: the replay's {kind} walk failed: {p.stderr.strip()}")
        for line in p.stdout.split("\n"):
            if line.startswith("@@C "):
                cur = int(line.split()[2])
            elif kind == "row" and line.startswith("+") and not line.startswith("+++"):
                mm = rowre.match(line[1:])
                if mm:
                    times.setdefault(("row", mm.group(1)), cur)
            elif kind == "gotcha" and line.startswith(gdir) and line.endswith(".md") \
                    and "/" not in line[len(gdir):]:
                times.setdefault(("gotcha", os.path.basename(line)[:-3]), cur)
    t = [times.get((r["kind"], r["ident"])) for r in recs]
    db = ig.build_fts_rows(sqlite3.connect(":memory:"), "d", [
        {"id": r["ident"] if r["kind"] == "row" else "", "path": r["path"], "text": r["summary"]}
        for r in recs])
    tsets = [set(ig.terms(r["summary"])) for r in recs]
    pairs, graded, own, smap = [], 0, 0, None
    for i, r in enumerate(recs):
        if t[i] is None:
            continue
        j, jac, shared, is_own = measure_near_match(
            ig, db, recs, tsets, i, lambda x: t[x] is not None and t[x] < t[i])
        if j is None:
            continue
        graded += 1
        if is_own:
            own += 1
            continue
        if not shared:
            continue
        h = recs[j]
        names = [x for x in h["names"] if x]
        if re.search(NAME_EDGE[0] + "|".join(map(re.escape, names)) + NAME_EDGE[1], r["full"]) \
                or RELATION_TOKEN_RE.search(r["full"]):
            continue
        if smap is None:
            smap = derive_relation_successors(root)
        succ = [n for n, _kind in smap.get(h["ident"], [])]
        if succ and re.search(NAME_EDGE[0] + "|".join(map(re.escape, succ)) + NAME_EDGE[1],
                              r["full"]):
            continue
        pairs.append((jac, r, h, shared))
    nrows = sum(1 for r in recs if r["kind"] == "row")
    scope = f" present at {sha[:8]} and HEAD" if sha else " present at HEAD"
    print(f"row-grammar: check {RELATION_CHECK} replay over {len(recs)} record(s){scope} "
          f"({nrows} rows, {len(recs) - nrows} gotchas), {t.count(None)} with no add commit — "
          f"{graded} top hit(s) graded, {own} own-session")
    for edge in sorted(set(RELATION_BANDS + (floor,))):
        hit = [p for p in pairs if p[0] >= edge]
        rows = sum(1 for p in hit if p[1]["kind"] == "row")
        print(f"row-grammar: band {edge:.3f} would flag {len(hit)} record(s): {rows} rows, "
              f"{len(hit) - rows} gotchas")
    flagged = sorted((p for p in pairs if p[0] >= floor), key=lambda p: -p[0])
    print(f"row-grammar: {len(flagged)} pair(s) flagged at floor {floor:g}, new record > top hit:")
    for jac, r, h, shared in flagged:
        print(f"  {jac:.3f}  {r['ident']} > {h['ident']}  shared "
              + ", ".join(f"`{x}`" for x in shared[:3]))
    return 0


# ============================== CHECK 28 — a record whose normalized text another record holds
# TOOL-aGraftedHelix-6. Check 20 reds an id held twice and nothing redded one TEXT held under two
# identities, so one decision recorded by two nodes, or one gotcha under two file names, passed every
# leg. The key is pinned by the unit's spec §4 "The key", in its order; what the check does NOT
# check is stated in the module docstring.
CONTENT_CHECK = 28
CONTENT_LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")
CONTENT_DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
# Two row shapes live in one decision index, `- <id> · <text>` and `- **<id>** — **<text>**`, so the
# emphasis marks and this leading separator run are what a re-mint in the other shape differs by.
CONTENT_LEAD = "·—:- "


def derive_content_key(text):
    """-> `text` with links reduced to their text, ISO dates and `*`, `_`, backtick dropped, case and
    whitespace runs folded, and a leading separator run stripped. Ids cited inside stay in the key."""
    t = CONTENT_DATE_RE.sub("", CONTENT_LINK_RE.sub(r"\1", text))
    return " ".join(re.sub(r"[*_`]", "", t).lower().split()).lstrip(CONTENT_LEAD)


def check_content(root, conf, base):
    """-> `(findings, stats)`: one finding per key two or more identities hold, one of them added.

    Identity is `(kind, ident)`, so one id carried into a rotated archive, or held twice in one
    document, is ONE identity and is checks 20 and 24's question. A key every holder of which is
    present at `base` is LANDED: counted, never reported. `base` None grades every key as added.
    """
    recs = scan_records(root, conf)
    added = {id(r) for r in (scan_added_records(root, conf, base, recs)[0] if base else recs)}
    nrows = sum(1 for r in recs if r["kind"] == "row")
    stats = {"graded": len(recs), "rows": nrows, "gotchas": len(recs) - nrows, "empty": 0,
             "dupes": 0, "landed": 0}
    held = {}
    for r in recs:
        key = derive_content_key(r["summary"] if r["kind"] == "row" else r["body"])
        if key:
            held.setdefault(key, []).append(r)
        else:
            stats["empty"] += 1
    findings = []
    for key, rs in held.items():
        if len({(r["kind"], r["ident"]) for r in rs}) < 2:
            continue
        if not any(id(r) in added for r in rs):
            stats["landed"] += 1
            continue
        stats["dupes"] += 1
        findings.append(f"check {CONTENT_CHECK}: {len(rs)} records hold one content key — "
                        + ", ".join(f"{r['where']} ({r['ident']})" for r in rs)
                        + f" — key \"{key[:50]}{'…' if len(key) > 50 else ''}\"")
    return findings, stats


def cmd_check_content(root, conf, base=None):
    if base:
        sha = derive_relation_base(root, base, CONTENT_CHECK)
    else:
        try:
            sha = derive_relation_base(root)
        except Problem:
            sha = None   # its one refusal with no base given: no mainline shares history with HEAD
    findings, st = check_content(root, conf, sha)
    for f in findings:
        print(f)
    scope = f"in {sha[:8]}..HEAD" if sha else "with no mainline base, every key graded"
    print(f"row-grammar: check {CONTENT_CHECK} graded {st['graded']} record(s) {scope} — "
          f"{st['rows']} row(s), {st['gotchas']} gotcha(s), {st['empty']} with an empty key, "
          f"{st['dupes']} key(s) held twice, {st['landed']} landed key(s) held twice and not reported")
    return 1 if findings else 0


# TOOL-dLinkedLibrary-22 S5, S6 — every decision row with what it decides. A log row decides the commit
# that first added its text, and any target its own `· decides=<target>[,<target>]` segment writes; a
# `Decided:` trailer value is a row deciding its own commit, read from the trailer reader's one parse.
DECIDES_SEGMENT_RE = re.compile(r"·\s*decides=(?P<targets>[^·]*?)\s*(?=·|$)")
COMMIT_MARK = "@@C "


def derive_first_commits(root, conf, rev):
    """`{row text: sha12}`: the first commit on `rev`'s history whose added lines carry each row text of
    the decision log and its rotated archives, from ONE `git log --reverse -p` over them. Keyed on the
    text after the id, so a re-keyed or rotated row keeps the commit that first wrote it.

    A merge is read against its first parent, so a row a conflict resolution wrote has the merge for
    its commit; `--topo-order` puts every ancestor first, so a row the merge only carries in keeps the
    commit that wrote it on its own side."""
    m = conf["MEMORY_ROOT"]
    rowre = derive_row_re(conf)
    try:
        raw = read_git_output(root, ["log", "--reverse", "--topo-order", "--diff-merges=first-parent",
                                     "--no-renames", "--no-color", "--no-ext-diff", "--no-textconv",
                                     f"--format={COMMIT_MARK}%H", "-p", rev, "--",
                                     f"{m}/DECISIONS.md", f"{m}/archive/DECISIONS.*"])
    except OSError as exc:
        raise Problem(f"row-grammar: decisions — the decision log's history could not be read: {exc}") from None
    first, sha = {}, None
    for line in raw.decode("utf-8", "replace").split("\n"):
        if line.startswith(COMMIT_MARK):
            sha = line[len(COMMIT_MARK):].strip()[:12]
        elif line.startswith("+") and sha:
            mm = rowre.match(line[1:])
            if mm:
                first.setdefault(line[1 + mm.end():].strip(), sha)
    return first


def derive_decision_rows(root, conf, rev="HEAD"):
    """One dict per decision row: each keyed row of `<memory>/DECISIONS.md` and its rotated archives
    (`id`, `text`, `source` "log", `decides`, `refused`, and the `path` and 1-based `line` it is read at,
    TOOL-dLinkedLibrary-17 S3), then each `Decided:` trailer value on `rev`'s
    history (`key` "<sha12>:<k>", `text`, `source` "trailer", `decides` [sha12]).

    A log row's `decides` is its written targets, each graded by the playbook kit's edge grammar, then
    the commit that first added its text; a target the grammar faults is kept out and its reason put in
    `refused`. The grammar loads only when a row writes a segment, and LookupError names the row when no
    playbook kit resolves. Trailer values come from `commit_trailers.read_commits` alone, git's parse."""
    m = conf["MEMORY_ROOT"]
    rowre = derive_row_re(conf)
    first = derive_first_commits(root, conf, rev)
    rows, grammar = [], None
    for p in row_docs(root, m, conf):
        if os.path.basename(p).split(".")[0] != "DECISIONS":
            continue
        try:
            text = read(os.path.join(root, p))
        except OSError:
            raise Problem(f"row-grammar: {p} is tracked but is not on disk, so its decision rows could not "
                          f"be read") from None
        for n, line in unfenced_lines(text):
            mm = rowre.match(line) if line is not None else None
            if not mm:
                continue
            rid, body = mm.group(1), line[mm.end():].rstrip("\r\n")
            decides, refused = [], []
            for seg in DECIDES_SEGMENT_RE.finditer(body):
                if grammar is None:
                    grammar = resolve_edge_grammar(rid)
                for t in (s.strip() for s in seg["targets"].split(",")):
                    why = grammar.derive_target_fault(t)
                    if why:
                        refused.append(why)
                    else:
                        decides.append(t)
            sha = first.get(body.strip())
            if sha:
                decides.append(sha)
            rows.append({"id": rid, "text": body, "source": "log", "decides": decides, "refused": refused,
                         "path": p, "line": n})
    import commit_trailers  # noqa: E402  the one trailer reader (TOOL-dDeclaredLoop-23 S3), at the call
    try:
        commits = commit_trailers.read_commits(root, [rev], keys=("Decided",))
    except (OSError, ValueError) as exc:
        raise Problem(f"row-grammar: decisions — the Decided trailers could not be read: {exc}") from None
    for c in commits:
        for k, value in enumerate(c["trailers"]["Decided"], 1):
            rows.append({"key": f"{c['sha'][:12]}:{k}", "text": value, "source": "trailer",
                         "decides": [c["sha"][:12]]})
    return rows


def resolve_edge_grammar(rid):
    """The playbook kit's edge grammar, by the kit's one route to it (`gen_build_index.load_edge_grammar`
    over `backlog.resolve_kit_dir`), or LookupError naming the row whose segment needed it."""
    import backlog  # noqa: E402  late, as `read_backlog_mode` says
    import gen_build_index  # noqa: E402  the route to the playbook kit's edge grammar, at the call
    try:
        kit = backlog.resolve_kit_dir("playbook", "edge_grammar.py", os.path.dirname(os.path.abspath(__file__)))
    except LookupError as exc:
        raise LookupError(f"row-grammar: decisions — {rid} writes a decides= segment, and no playbook kit "
                          f"resolves to grade it: {exc}") from None
    return gen_build_index.load_edge_grammar(kit)


def cmd_decisions(root, conf, as_json=False):
    """`--decisions [--json]`: every decision row and what it decides. Exit 1 when a row has no target or
    writes a target the edge grammar refuses, 2 when a segment finds no playbook kit."""
    try:
        rows = derive_decision_rows(root, conf)
    except LookupError as exc:
        print(str(exc))
        return 2
    logs = [r for r in rows if r["source"] == "log"]
    unknown = sum(1 for r in rows if not r["decides"])
    refused = [(r["id"], why) for r in logs for why in r["refused"]]
    if as_json:
        import json
        print(json.dumps(rows, indent=1, ensure_ascii=False))
    else:
        for r in rows:
            print(f"{r.get('id') or r['key']} · {r['source']} · "
                  + (f"decides={','.join(r['decides'])}" if r["decides"] else "no decides target"))
        for rid, why in refused:
            print(f"row-grammar: decisions — {rid} {why}")
        print(f"decisions — {len(logs)} log row(s), {len(rows) - len(logs)} trailer row(s), "
              f"{unknown} with no decides target")
    return 1 if unknown or refused else 0


def cmd_report(root, conf):
    rows, unkeyed, dupes, loose, open_fences = scan(root, conf)
    print(f"rows keyed   : {rows}")
    print(f"unkeyed rows : {len(unkeyed)}")
    for p, n in unkeyed:
        print(f"  {p}:{n}")
    print(f"open fences  : {len(open_fences)}")
    for p, n in open_fences:
        print(f"  {p}: opened at line {n}")
    print(f"duplicates   : {len(dupes)}")
    for p, i, lines in dupes:
        print(f"  {p}: {i} at lines {', '.join(str(x) for x in lines)}")
    # The per-shard census (S3 AC2). Printed on EVERY run, green or red, and printed as counts
    # beside the population they came out of: `live=208` alone is a number to trust blindly, and
    # `live=208 terminal=112 rows=320 dashes=320` is a number a reader can falsify in one glance.
    shards = measure_census(root, conf)
    print(f"backlog shards: {len(shards)}")
    for s in shards:
        if s["note"]:
            print(f"  {s['shard']}: {s['note']}")
            continue
        print(f"  {s['shard']}: live={s['live']} terminal={s['terminal']} "
              f"unkeyed={s['unkeyed']} rows={s['rows']} dash-led={s['dashes']} "
              f"unranked={s['unranked']}")
    print(f"live rows    : {sum(s['live'] for s in shards if s['live'] is not None)}")
    # The rank census (PKG-dCandidLodestar-61). Printed as the declared values BESIDE the raw
    # prefixes they were drawn from, because the whole finding of that unit is that the two are
    # different populations: a reader who sees only `unranked=192` cannot tell an unlabelled row
    # from a row whose prefix is `CORE ASK`.
    ranks = {v: 0 for v in SEVERITY_VOCAB}
    raw_only = {}
    for rel in scan_backlog_shards(root, conf):
        try:
            text = read(os.path.join(root, rel))
        except OSError:
            continue
        for _n, line in unfenced_lines(text):
            if line is None:
                continue
            r = parse_row(line)
            if r is None or not r.live:
                continue
            if r.rank:
                ranks[r.rank] += 1
            elif r.severity:
                raw_only[r.severity] = raw_only.get(r.severity, 0) + 1
    print("declared rank (live): " + " ".join(f"{v}={ranks[v]}" for v in SEVERITY_VOCAB))
    print(f"raw prefixes that are NOT a declared rank: {len(raw_only)} distinct, "
          f"{sum(raw_only.values())} row(s)")
    for k, v in sorted(raw_only.items(), key=lambda kv: (-kv[1], kv[0]))[:12]:
        print(f"  {v:4d}  {k}")
    for msg in check_census_floor(shards):
        print(f"  FLOOR: {msg}")
    return 0


def cmd_list_duplicates(root, conf):
    """`--list-duplicates`: the `row-duplicates` seed, one `<shard> TAB <row key> TAB <count>` row per
    duplicated key (TOOL-dWitnessedBar-17 S1), check 20's own measurement. A partial read prints no row:
    a population seeded from a corpus the scanner could not finish reading would hide what the fence
    hid, so it exits 1 and the seed reads unarmed."""
    _rows, _unkeyed, dupes, _loose, open_fences = scan(root, conf)
    if open_fences:
        for p, n in open_fences:
            print(f"row-grammar: {p} ends inside a fence opened at line {n}; no row is listed "
                  f"from a partial read")
        return 1
    for (p, i), n in sorted(measure_duplicates(dupes).items()):
        print(f"{p}\t{i}\t{n}")
    return 0


# ============================================== PKG-dCandidLodestar-65: ROW AGE, DERIVED NOT STORED
# `-65` was specced to add an authored `opened: YYYY-MM-DD` field to every row, backfilled from the
# archive snapshots, because `git blame` over `memory/backlog/PKG.md` reports NO row older than 60
# days against a backlog holding rows from six rotations back. Its premise — "rotation rewrites the
# file, so every carried-forward row gets a fresh timestamp" — is REFUTED by measurement, twice, and
# the field is not built:
#
#  1. ROTATION DOES NOT REWRITE CARRIED ROWS. The 2026-08-13 rotation `c31f1027` is +4/-80 on the
#     live shard: it DELETES the terminal rows and adds the archive snapshot beside them. A carried
#     row's bytes are never touched, so its blame survives — which is why blame's oldest line is
#     47.3d, older than the FIRST rotation at 2026-07-25.
#  2. THE 60-DAY CEILING IS THE REPO'S OWN AGE. The first backlog row was committed 2026-07-05, 64
#     days before this was measured. No row in this repo is 60 days old, by any instrument, so
#     `-65`'s AC3 ("reports rows older than 60 days") asks for evidence that cannot exist and an
#     authored field would not have produced it either.
#
# WHAT WAS ACTUALLY WRONG IS THE INSTRUMENT, NOT THE DATA. `git blame` answers "who last TOUCHED
# this line", so a row edited in place — a status flip, a body correction — reads as new. Blame's
# median age is 6.5d against this derivation's 15d over the same file: the gap is editing, not
# rotation. Asking git the other question instead — "in which commit did this id FIRST appear on an
# added line under the backlog paths" — is immune to both, because an edit changes a line that was
# already counted and a rotation adds a snapshot of ids already counted.
#
# MEASURED, at 32bf8c15: 247 of 247 live keyed rows dated, zero misses, in 0.27 s. Validated
# against a 3-minute independent walk that reconstructs the row set at all 1298 commits touching
# `memory/`: 484 ids, ZERO date disagreements. It also beats `-65` S2's own proposed backfill
# source — the archive snapshots cover only 101 of the 247 live rows, and on 82 of those 101 they
# report a date LATER than the truth, because a snapshot is a lower bound and this is a measurement.
#
# So the authored field is a second copy of a fact git already holds, at worse precision, which is
# the charter's single-source rule and its "memory holds only the non-derivable" rule in one. The
# field's PLACE stays fixed in the grammar above (`-59` fixed it, zero rows use it, and a row that
# genuinely predates its own file's history can still carry one); nothing populates it.
_DIFF_ROW_TAIL = r"\s*[-*]\s+[`*]*("


def _build_backlog_pathspecs(conf):
    """Glob pathspecs covering the backlog shards AND every path they have ever lived at.

    Written as globs rather than as the three literal paths this repo happens to have, because the
    live shard has already moved once (`memory/package/BACKLOG.md` -> `memory/backlog/PKG.md`,
    R097) and a literal list is a fact that goes stale the next time it moves. `--follow` is not an
    option: it takes exactly one path, and the rotated archives are a second one.
    """
    m = conf["MEMORY_ROOT"]
    return [f":(glob){m}/backlog/*.md", f":(glob){m}/**/*BACKLOG*.md"]


def derive_first_seen(root, conf):
    """-> {row-id: 'YYYY-MM-DD'}, the commit date a row id first appeared on an added backlog line.

    `-m` IS LOAD-BEARING. Without it `git log -p` shows no diff for a merge commit, and five rows
    of this corpus were introduced by a conflict resolution rather than by either parent — measured,
    they are the exact five ids the walk misses when `-m` is dropped. With it, a merge's diff is
    taken against EACH parent, so a row already present in one parent reads as added against the
    other; that is harmless here and only here, because the walk is `--reverse` and keeps the FIRST
    date it sees, so a genuine earlier introduction always wins.

    THE ID SHAPE IS THE CENSUS'S, behind the DECLARED families (TOOL-aRepatriatedFork-9). A declared
    family followed by ONE OR MORE dash segments, so a frozen legacy id such as `ABL-015` — keyed and
    live under `parse_row` — is dated like any other. With `id_pattern`'s family-slug-seq shape the
    walk never matched one, and adopter ic, which declares `ABL` and its siblings as families, would have
    had every live legacy row reported undated at exit 1. The families stay the gate on purpose: a
    families list that recognises nothing still dates nothing, which is the vacuity `cmd_ages` refuses.

    GIT IS REACHED THROUGH `tree_lib.read_git_output`, the kit's one runner (TOOL-dTrueNorth-23 S2), so
    the walk inherits neither a hook's location variables nor a caller's pathspec mode: under an
    ambient `GIT_LITERAL_PATHSPECS` its own spawn dated zero ids at exit 0. The bytes decode as UTF-8
    with replacement and their line ends fold to `\\n`, as the text-mode spawn it replaced read them.
    """
    fams = "|".join(sorted(re.escape(f) for f in derive_families(conf)))
    rowre = re.compile(r"^\+" + _DIFF_ROW_TAIL + r"(?:" + fams + r")(?:-[A-Za-z0-9]+)+)\b")
    try:
        out = read_git_output(root, ["log", "--reverse", "--date=short", "--format=__C__ %H %ad", "-p", "-m",
                                     "--no-color", "--"] + _build_backlog_pathspecs(conf))
    except OSError as exc:
        raise Problem(f"row-grammar: the age walk's `git log` failed: {exc}") from None
    first, date = {}, None
    for line in out.decode("utf-8", "replace").replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        if line.startswith("__C__ "):
            parts = line.split()
            date = parts[2] if len(parts) > 2 else None
            continue
        mm = rowre.match(line)
        if mm and mm.group(1) not in first:
            first[mm.group(1)] = date
    return first


def cmd_ages(root, conf):
    """Row age over the live set, DERIVED. Refuses rather than printing an empty distribution."""
    import datetime
    first = derive_first_seen(root, conf)
    live = []
    for rel in scan_backlog_shards(root, conf):
        try:
            text = read(os.path.join(root, rel))
        except OSError:
            continue
        for n, line in unfenced_lines(text):
            if line is None:
                continue
            r = parse_row(line)
            if r is not None and r.live and r.keyed:
                live.append((rel, n, r))
    # The non-vacuity floor, and it is the same shape as the census floor above: an empty
    # derivation and a corpus with no rows print the same distribution, so the case where the walk
    # silently stopped matching has to be separated from the case where there is nothing to date.
    if live and not first:
        raise Problem("row-grammar: the age walk dated ZERO ids while the shards hold "
                      f"{len(live)} live keyed row(s) — the diff-line grammar has stopped "
                      f"matching, and every age below it would be 'undated' for the wrong reason")
    today = datetime.date.today()
    dated, undated = [], []
    for rel, n, r in live:
        d = first.get(r.id)
        if d is None:
            undated.append((rel, n, r.id))
            continue
        y, mo, dy = (int(x) for x in d.split("-"))  # census: kept slug-grammar not a unit id: a date
        dated.append(((today - datetime.date(y, mo, dy)).days, r.id, d))
    dated.sort()
    print(f"live keyed rows : {len(live)}")
    print(f"dated from git  : {len(dated)}")
    print(f"undated         : {len(undated)}")
    for rel, n, rid in undated:
        print(f"  {rel}:{n} {rid}")
    if dated:
        bands = [(0, 7), (7, 14), (14, 30), (30, 60), (60, 10 ** 6)]
        print(f"oldest          : {dated[-1][0]}d  {dated[-1][1]} opened {dated[-1][2]}")
        print(f"median          : {dated[len(dated) // 2][0]}d")
        for lo, hi in bands:
            label = f"{lo}-{hi}d" if hi < 10 ** 6 else f"{lo}d+"
            print(f"  {label:>8}: {sum(1 for a, _i, _d in dated if lo <= a < hi)}")
    # An undated live row is the one failure this mode can have that is not vacuity: git holds no
    # record of the id ever being added, which means the row arrived by a path the walk cannot see.
    return 1 if undated else 0


ENGINE_OWNERS = ("corpus_ids", "gen_build_index")


def scan_engine_imports(kit_dir):
    """-> (hits, graded): every import of `corpus_ids` or `gen_build_index` by ANOTHER module here.

    TOOL-aRepatriatedFork-9. The shared helpers live in `tree_lib.py` so that an adopter's own copy
    of either engine cannot kill its siblings on import; a later edit re-adding `from corpus_ids
    import ...` to a sibling would reopen that silently, because in THIS tree the import resolves.
    The two owners' use of each other is exempt, as the spec states. Parsed with `ast`, so a
    comment or a docstring naming the module is not an import. An import in a function body runs at
    the call and kills no sibling on import, so it is no hit (TOOL-dTotalRecall-2, -19).

    NOT CHECKED: a load by path (`importlib.util.spec_from_file_location`), which `gotchas.py` uses
    to ASK `corpus_ids` a question at run time and which degrades to a named failure rather than an
    import error. `graded` is the number of modules parsed, so an empty directory cannot pass.
    """
    import ast
    hits, graded = [], 0
    for name in sorted(os.listdir(kit_dir)):
        if not name.endswith(".py"):
            continue
        stem = name[:-3]
        with open(os.path.join(kit_dir, name), encoding="utf-8") as fh:
            tree = ast.parse(fh.read(), name)
        graded += 1
        if stem in ENGINE_OWNERS:
            continue
        late = {id(n) for f in ast.walk(tree) if isinstance(f, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda))
                for n in ast.walk(f)}
        for node in ast.walk(tree):
            if id(node) in late:
                continue
            if isinstance(node, ast.ImportFrom) and node.level == 0:
                mods = [node.module or ""]
            elif isinstance(node, ast.Import):
                mods = [a.name for a in node.names]
            else:
                continue
            hits.extend((name, node.lineno, m) for m in mods if m.split(".")[0] in ENGINE_OWNERS)
    return hits, graded


# ----------------------------------------------------------------------------------------- selftest
def _tree(tmp, decisions, *, families="arch:ARCH", dupes=None, archives=None, shards=None):
    """`shards` is {basename: text} written under <memory>/backlog/ and TRACKED, so the census arms
    below exercise `scan_backlog_shards`'s `git ls-files` walk rather than a directory listing.
    `dupes` is {(shard, row key): count}, written as the `row-duplicates` home's rows; None writes no
    home, the empty population (TOOL-dWitnessedBar-17 S1)."""
    run("git", "init", "-q", "--template=", ".", cwd=tmp)
    with open(os.path.join(tmp, ".memory-tree.conf"), "w", encoding="utf-8") as fh:
        fh.write(f'MEMORY_ROOT=memory\nFAMILIES="{families}"\n')
    os.makedirs(os.path.join(tmp, "memory", "backlog"), exist_ok=True)
    if dupes is not None:
        os.makedirs(os.path.join(tmp, "memory", "project"), exist_ok=True)
        with open(os.path.join(tmp, "memory", DUPLICATES), "w", encoding="utf-8", newline="") as fh:
            fh.write("# ledger · row-duplicates · key record shard,row-key · direction shrink-only · drain key\n")
            fh.writelines(f"{s}\t{i}\t{n}\tabcdef12\tseeded\n" for (s, i), n in dupes.items())
    with open(os.path.join(tmp, "memory", "DECISIONS.md"), "w", encoding="utf-8") as fh:
        fh.write(decisions)
    # A live shard, so an archive has an index to be resolved against and to be DISJOINT from.
    for name, body in (shards or {}).items():
        with open(os.path.join(tmp, "memory", "backlog", name), "w", encoding="utf-8") as fh:
            fh.write(body)
    # ARCHIVES ARE WRITTEN BEFORE `git add -A`, and that ordering is load-bearing rather than tidy:
    # `row_docs` enumerates through `git ls-files`, so a fixture staged afterwards is invisible and
    # every arm over it would pass by finding nothing — this module's own vacuity class.
    for name, body in (archives or {}).items():
        dest = os.path.join(tmp, "memory", "archive", name)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as fh:
            fh.write(body)
    run("git", "add", "-A", cwd=tmp)
    run("git", "commit", "-q", "-m", "f", "--no-verify", cwd=tmp)
    return load_conf(tmp)


def cmd_selftest():
    import tempfile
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

    def cap(root, conf, fn=cmd_check):
        import io
        from contextlib import redirect_stdout
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = fn(root, conf)
        return f"rc={rc} " + buf.getvalue()

    # TOOL-aGraftedHelix-32 S14: the row regex is built in ONE place. The prefix is spelled here with
    # doubled backslashes, so this line is not a copy of the one it counts; a sixth inline copy reds.
    def measure_row_re_copies():
        with open(__file__, encoding="utf-8") as fh:
            n = fh.read().count('r"^\\s*[-*]\\s+[`*]*("')
        return f"{n} copy(ies) of the row regex's prefix in row_grammar.py"
    arm("the row regex is built once, in derive_row_re", "1 copy(ies) of the row regex's prefix",
        measure_row_re_copies)

    with tempfile.TemporaryDirectory() as base:
        # POSITIVE: a clean corpus passes and says how much it looked at.
        t = os.path.join(base, "clean"); os.makedirs(t)
        c = _tree(t, "- ARCH-tOne-1 · one\n- ARCH-tOne-2 · two\n")
        arm("a clean corpus passes and reports its population", "row-grammar: clean (2 row(s)",
            lambda: cap(t, c))
        # NEGATIVE: the assertion this check exists for.
        t2 = os.path.join(base, "dupe"); os.makedirs(t2)
        c2 = _tree(t2, "- ARCH-tOne-1 · one\n- ARCH-tOne-1 · one again, different text\n")
        arm("a duplicate id within one file is named, with both line numbers",
            "two answers to one question", lambda: cap(t2, c2))
        arm("the duplicate's id and lines are printed", "ARCH-tOne-1 at lines 1, 2",
            lambda: cap(t2, c2))
        # The population admits a keyed duplicate, and a row no duplicate matches reds as stale
        # (TOOL-dWitnessedBar-17 S1): the keyed compare bites in both directions.
        _dk = ("memory/DECISIONS.md", "ARCH-tOne-1")
        t3 = os.path.join(base, "pinned"); os.makedirs(t3)
        c3 = _tree(t3, "- ARCH-tOne-1 · one\n- ARCH-tOne-1 · again\n", dupes={_dk: 2})
        arm("a duplicate keyed in row-duplicates.txt passes", "row-grammar: clean", lambda: cap(t3, c3))
        t4 = os.path.join(base, "stale"); os.makedirs(t4)
        c4 = _tree(t4, "- ARCH-tOne-1 · one\n", dupes={_dk: 2})
        arm("a row no duplicate matches reds as stale, so a repair must drain it",
            "which no duplicate matches — a stale row", lambda: cap(t4, c4))
        # THE NET-TO-ZERO CASE a scalar pin passed: one keyed duplicate repaired, one new one landed.
        t4b = os.path.join(base, "netzero"); os.makedirs(t4b)
        c4b = _tree(t4b, "- ARCH-tOne-2 · two\n- ARCH-tOne-2 · again\n", dupes={_dk: 2})
        arm("a new duplicate beside a repaired one reds on the new key",
            "ARCH-tOne-2 at lines 1, 2", lambda: cap(t4b, c4b))
        arm("...and on the repaired key's row as stale", "holds the row memory/DECISIONS.md ARCH-tOne-1",
            lambda: cap(t4b, c4b))
        t4c = os.path.join(base, "grown"); os.makedirs(t4c)
        c4c = _tree(t4c, "- ARCH-tOne-1 · one\n- ARCH-tOne-1 · again\n- ARCH-tOne-1 · thrice\n",
                    dupes={_dk: 2})
        arm("a keyed duplicate that gained a row reds on its count", "appears 3 time(s) against its row's 2",
            lambda: cap(t4c, c4c))
        t5 = os.path.join(base, "nopin"); os.makedirs(t5)
        c5 = _tree(t5, "\n".join(["- ARCH-tOne-1 · one",
                                  "- ARCH-tOne-1 · the same id twice", ""]))
        # An absent home is the STRICTEST population, not a refusal and not off: this fixture holds
        # one duplicate and no home, so it must RED on the duplicate rather than on the missing file.
        arm("an absent row-duplicates.txt reds on a duplicate rather than on the missing home",
            "two answers to one question", lambda: cap(t5, c5))
        # VACUITY: the wrong-grammar case must red, not pass by finding nothing.
        t6 = os.path.join(base, "wrongfam"); os.makedirs(t6)
        c6 = _tree(t6, "- ARCH-tOne-1 · one\n", families="other:OTHER")
        arm("a families list that recognises nothing reds instead of passing",
            "the grammar is mis-segmented", lambda: cap(t6, c6))
        # An id inside a fenced block is an example, not a row.
        t7 = os.path.join(base, "fenced"); os.makedirs(t7)
        c7 = _tree(t7, "- ARCH-tOne-1 · one\n\n```\n- ARCH-tOne-1 · an example in a fence\n```\n")
        arm("an id inside a fenced block is not a row", "row-grammar: clean (1 row(s)",
            lambda: cap(t7, c7))
        # ---- the delegated fence reader. The private toggle this replaced recognised neither of the
        # ---- first two shapes, and no reader in either kit had the third.
        t7b = os.path.join(base, "tildefence"); os.makedirs(t7b)
        c7b = _tree(t7b, "\n".join(["- ARCH-tOne-1 · one", "", "~~~",
                                    "- ARCH-tOne-1 · an example inside a tilde fence", "~~~", ""]))
        arm("a ~~~ fence is a fence", "row-grammar: clean (1 row(s)", lambda: cap(t7b, c7b))
        t7c = os.path.join(base, "nested"); os.makedirs(t7c)
        c7c = _tree(t7c, "\n".join(["- ARCH-tOne-1 · one", "", "~~~", "```",
                                    "- ARCH-tOne-1 · content, not a toggle", "```", "~~~", ""]))
        arm("a ``` marker inside a ~~~ block is content, not a toggle",
            "row-grammar: clean (1 row(s)", lambda: cap(t7c, c7c))
        # AC3: the fixture MUST hide a duplicate after the opener. A fixture whose unterminated fence
        # conceals nothing cannot tell "refused" from "silently skipped" — both print clean.
        t7d = os.path.join(base, "openfence"); os.makedirs(t7d)
        c7d = _tree(t7d, "\n".join(["- ARCH-tOne-1 · one", "", "```",
                                    "- ARCH-tOne-1 · a duplicate the open fence would hide", ""]))
        arm("an unterminated fence REDS instead of silently hiding the rest",
            "never closed", lambda: cap(t7d, c7d))
        arm("the unterminated fence names the line it opened on", "fence opened at line 3",
            lambda: cap(t7d, c7d))
        # [14]/[15]: the refusal must be TERMINAL in both modes — a count or a pin derived from a
        # read that stopped at an unclosed fence is a number an operator would act on.
        t7e = os.path.join(base, "openfencepin"); os.makedirs(t7e)
        c7e = _tree(t7e, chr(10).join(["- ARCH-tOne-1 . one", "", "```",
                                       "- ARCH-tOne-1 . the duplicate the row exists for", ""]),
                    dupes={("memory/DECISIONS.md", "ARCH-tOne-1"): 2})
        arm("an open fence stops --check before any population comparison", "TERMINAL",
            lambda: "LEAKED" if "stale row" in cap(t7e, c7e) else "TERMINAL")
        arm("--list-duplicates refuses on a partial read instead of listing a row",
            "no row is listed", lambda: cap(t7d, c7d, cmd_list_duplicates))
        # A dash-led line holding an id the grammar cannot KEY is counted, not ignored.
        t8 = os.path.join(base, "unkeyed"); os.makedirs(t8)
        c8 = _tree(t8, "- ARCH-tOne-1 · one\n- see ARCH-tOne-9 for the rationale\n")
        arm("a dash-led line whose id is not in key position is counted unkeyed",
            "the row grammar cannot key", lambda: cap(t8, c8))
        arm("an unkeyed line is reported with its path and line, not a bare count",
            "memory/DECISIONS.md:2", lambda: cap(t8, c8))
        # AC5: --report and --list-duplicates unpack scan() too; rev-1 named neither as a consumer.
        arm("--report survives the return-shape change", "open fences  : 0",
            lambda: cap(t, c, cmd_report))
        arm("--list-duplicates survives the return-shape change", "rc=0",
            lambda: cap(t, c, cmd_list_duplicates))
        arm("--list-duplicates prints each duplicate as the seed's row, its count the rows carrying it",
            "memory/DECISIONS.md\tARCH-tOne-1\t2", lambda: cap(t2, c2, cmd_list_duplicates))

        # THE WIDENING (TOOL-cSpliceWarden-3). The archive branch admitted a file only when its
        # basename began `DECISIONS.`, so every rotated BACKLOG shard went unscanned — three of them
        # in this kit's own dogfood repo, one carrying two duplicated ids past a green bar for a
        # month. The duplicate below uses an id the live index does NOT carry, so a red can only have
        # come from the archive file itself.
        t10 = os.path.join(base, "archivedupe"); os.makedirs(t10)
        c10 = _tree(t10, "- ARCH-tOne-1 · one\n",
                    archives={"ARCH.2026-01-01.md": "- ARCH-tTwo-1 · a rotated row\n"
                                                    "- ARCH-tTwo-1 · the same id again\n"})
        arm("a duplicate inside a rotated BACKLOG archive is found, not skipped",
            "two answers to one question", lambda: cap(t10, c10))
        arm("the rotated backlog archive is named with its lines",
            "memory/archive/ARCH.2026-01-01.md: ARCH-tTwo-1 at lines 1, 2", lambda: cap(t10, c10))

        # THE SCOPE NEGATIVE, which is what pins the narrow predicate against the naive one. "Every
        # .md under archive/" would sweep in frozen snapshots and retired shards; a quoted example
        # row inside one would then red the unkeyed branch on a file nobody is permitted to edit, and
        # the only remedy would be to edit it. Three shapes are refused here: a name with no date, a
        # date whose stem is not a declared family, and a file nested below archive/.
        t11 = os.path.join(base, "archivescope"); os.makedirs(t11)
        c11 = _tree(t11, "- ARCH-tOne-1 · one\n",
                    archives={"playbook-v-2-0.md": "- ARCH-tNope-1 · quoted in a frozen snapshot\n"
                                                   "- ARCH-tNope-1 · and quoted twice\n",
                              "NOTAFAMILY.2026-01-01.md": "- ARCH-tNope-2 · dated, wrong stem\n"
                                                          "- ARCH-tNope-2 · twice\n",
                              # The date must sit IMMEDIATELY after the stem's dot. This name has the
                              # right stem and a date further along, and the two readers split on it
                              # until the Python side became one anchored fullmatch.
                              "ARCH.notes.2026-01-01.md": "- ARCH-tNope-4 · a date, but not a rotation\n"
                                                          "- ARCH-tNope-4 · twice\n",
                              os.path.join("ledger", "a.md"): "- ARCH-tNope-3 · a retired shard\n"
                                                              "- ARCH-tNope-3 · twice\n",
                              # THE POSITIVE. Without one that MUST be selected, both readers
                              # returning nothing is "agreement", and the arm passes over a predicate
                              # that selects nothing at all.
                              "ARCH.2026-02-02.md": "- ARCH-tYes-1 · a real rotation, selected\n",
                              # THE SAME-DAY DISAMBIGUATOR, which nothing else exercises: delete
                              # `[a-z0-9]*` from either reader and every other arm stays green.
                              # The dogfood repo's second rotation of 2026-08-17 is why it exists.
                              "ARCH.2026-02-02b.md": "- ARCH-tYes-2 · the second rotation of one day\n"})
        arm("a frozen non-row file under archive/ is NOT scanned, and a same-day disambiguated one IS",
            "row-grammar: clean (3 row(s)", lambda: cap(t11, c11))

        # THE TWO READERS OF ONE RULE. check 10 in check-memory-hygiene.sh enumerates the same set in
        # shell; this module does it in Python. Neither can import the other, so the rule would be
        # two copies free to drift — and the drift is silent in the worst direction, since a narrower
        # Python side simply scans less and still prints a clean count. The shell PRINTS its ERE and
        # this arm asserts the two agree over a tree holding one of every shape.
        shell_used, shell_refused = [], []

        def resolve_shell_ere(sh, cwd):
            """The shell's own ERE, or None. An adapter over the `resolve_bash_py` block in
            `tree_lib.py` (TOOL-dWitnessedBar-48, -57 S7): it runs the block's `found` bash and no candidate of its own, so
            WSL's launcher, which a bare `bash` reaches on Windows, is refused by the block's rule. The
            bash that answered is kept in `shell_used`, so the home comparison below asks the SAME
            shell rather than probing again; on the block's refusal its text is kept in
            `shell_refused` and this returns None, the "no ERE" contract.
            """
            found, _tried, refusal = scan_bash(sh)
            if not found:
                shell_refused.append(refusal)
                return None
            try:
                r = subprocess.run([found, sh, "--print-rotated-archive-ere"], cwd=cwd,
                                   capture_output=True, text=True, encoding="utf-8", timeout=60)
            except (OSError, subprocess.TimeoutExpired):
                return None
            if r.returncode != 0:
                return None
            out = [l for l in (r.stdout or "").strip().split("\n") if l.strip()]
            # The print modes sit below an observability echo, so the ERE is the LAST line.
            if out and out[-1].startswith("^"):
                shell_used.append(found)
                return out[-1]
            return None

        def check_readers_agree():
            sh = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check-memory-hygiene.sh")
            if not os.path.isfile(sh):
                return ("JOIN-OK SKIPPED — check-memory-hygiene.sh is not installed beside this "
                        "module, so the two readers were NOT compared and nothing here asserts they "
                        "agree")
            ere = resolve_shell_ere(sh, t11)
            if ere is None:
                # PRINTED, not merely returned. `arm()` prints the label alone on success, so a skip
                # returned as a passing value is indistinguishable from a verified one — which is the
                # whole objection to a silent skip.
                print("arm SKIP  the cross-reader join did NOT run: no resolved bash executed "
                      "`--print-rotated-archive-ere` on this node. The two readers were NOT compared. "
                      "Set GOV_BASH to a usable bash to exercise it."
                      + (" " + shell_refused[-1] if shell_refused else ""))
                return ("JOIN-OK SKIPPED — announced above; this arm verified nothing")
            rx = re.compile(ere.replace("$M", "memory"))
            tracked = [x for x in run("git", "ls-files", "--", "memory/", cwd=t11).split("\n") if x]
            shell_set = sorted(x for x in tracked if rx.search(x))
            py_set = sorted(x for x in row_docs(t11, "memory", c11) if x.startswith("memory/archive/"))
            if shell_set != py_set:
                return f"DISAGREE shell={shell_set} python={py_set}"
            # ANTI-VACUITY, and it is the whole value of this arm. Two readers that both select
            # NOTHING agree, and so do two that are both broken. The fixture holds names that must be
            # selected and names that must not, so the comparison is checked against a tree whose
            # answer is known rather than merely equal on both sides.
            if not py_set:
                return ("VACUOUS — both readers selected NOTHING, so the agreement says only that two "
                        "predicates are equally silent; the fixture must hold a selectable archive")
            if len(py_set) == len(tracked):
                return ("VACUOUS — both readers selected EVERY tracked file, so nothing was "
                        "discriminated")
            # THE SECOND RULE THE TWO READERS SHARE: where a selected archive's live index lives.
            # Asked for DECISIONS and every DECLARED family, not only the stems this fixture
            # rotated, so a family the fixture never archived cannot drift unseen. A shell that
            # prints nothing is a disagreement, never agreement with a Python reader that did too.
            stems = ["DECISIONS"] + derive_families(c11)
            homes = []
            for stem in stems:
                r = subprocess.run([shell_used[0], sh, "--print-live-index-home", stem], cwd=t11,
                                   capture_output=True, text=True, encoding="utf-8", timeout=60)
                got = [l for l in (r.stdout or "").strip().split("\n") if l.strip()]
                shell_home = got[-1] if (r.returncode == 0 and got) else None
                py_home = resolve_live_index_home("memory", stem)
                if shell_home != py_home:
                    return (f"DISAGREE on the home of {stem}: shell={shell_home!r} (rc "
                            f"{r.returncode}) python={py_home!r}")
                homes.append(py_home)
            return (f"JOIN-OK AGREE (both selected {sorted(py_set)} of {len(tracked)} tracked files, "
                    f"and both resolve {len(homes)} stem(s) to {homes})")
        arm("check 10's shell enumeration and row_docs() select the same archives, and both "
            "readers resolve every declared stem to the same home", "JOIN-OK", check_readers_agree)

        # CHECK 24 — the declared ROTATION_MODE, every branch. TOOL-cSpliceWarden-6.
        # The clean case first, so the reds below are known to be reds and not a broken fixture.
        t24 = os.path.join(base, "rotcut"); os.makedirs(t24)
        c24 = _tree(t24, "- ARCH-tOne-1 · one\n",
                    shards={"ARCH.md": "- ARCH-tLive-1 · OPEN · the live row\n"},
                    archives={"ARCH.2026-01-01.md": "- ARCH-tGone-1 · CLOSED · a terminal row, cut-legal\n"})
        _conf24 = dict(c24); _conf24["ROTATION_MODE"] = "cut"
        arm("a `cut` tree whose archive is terminal-only and disjoint passes, and says what it graded",
            "rotation-mode: clean (`cut`, 1 rotated archive(s)",
            lambda: cap(t24, _conf24, cmd_check_rotation))

        # (a) a non-terminal row in a cut archive.
        t24b = os.path.join(base, "rotnonterm"); os.makedirs(t24b)
        c24b = _tree(t24b, "- ARCH-tOne-1 · one\n",
                     shards={"ARCH.md": "- ARCH-tLive-1 · OPEN · the live row\n"},
                     archives={"ARCH.2026-01-01.md": "- ARCH-tGone-1 · CLOSED · terminal\n"
                                                     "- ARCH-tStay-1 · OPEN · under cut this never rotates\n"})
        _c24b = dict(c24b); _c24b["ROTATION_MODE"] = "cut"
        arm("a non-terminal row in a `cut` archive is named with its id, status and line",
            "ARCH-tStay-1 (OPEN) at line 2", lambda: cap(t24b, _c24b, cmd_check_rotation))

        # (a2) THE BOLD-ID EVASION. The first cut of this check spelled its own row predicate in
        # shell and a bold-wrapped id passed it silently — and `memory/DECISIONS.md` carries fifteen
        # such rows. Delegating to this module's grammar is what closes it, so the arm pins it.
        t24c = os.path.join(base, "rotbold"); os.makedirs(t24c)
        c24c = _tree(t24c, "- ARCH-tOne-1 · one\n",
                     shards={"ARCH.md": "- ARCH-tLive-1 · OPEN · the live row\n"},
                     archives={"ARCH.2026-01-01.md": "- **ARCH-tBold-1** · SPECCED · bold-wrapped\n"})
        _c24c = dict(c24c); _c24c["ROTATION_MODE"] = "cut"
        arm("a BOLD-WRAPPED id in a cut archive is still a row, and is still graded",
            "ARCH-tBold-1 (SPECCED)", lambda: cap(t24c, _c24c, cmd_check_rotation))

        # (b) exclusivity: one id, two files.
        t24d = os.path.join(base, "rotboth"); os.makedirs(t24d)
        c24d = _tree(t24d, "- ARCH-tOne-1 · one\n",
                     shards={"ARCH.md": "- ARCH-tBoth-1 · OPEN · the id the archive also carries\n"},
                     archives={"ARCH.2026-01-01.md": "- ARCH-tBoth-1 · CLOSED · also live in the shard\n"})
        _c24d = dict(c24d); _c24d["ROTATION_MODE"] = "cut"
        arm("an id in BOTH an archive and its live index breaks the partition and is named",
            "does not partition the family: ARCH-tBoth-1",
            lambda: cap(t24d, _c24d, cmd_check_rotation))

        # (b2) A NAMESAKE BESIDE THE HOME. Under `shards` the live set is every tracked file below
        # backlog/, so a file named ARCH.md in a subfolder of it shares the stem's name. At
        # 5a836bf0 the basename search counted it, the stem resolved to two indexes, and the
        # exclusivity half went UNGRADED — so this arm asks for the partition finding itself, which
        # only a graded half can print (TOOL-dHomedResolver-1).
        t24n = os.path.join(base, "rotnamesake"); os.makedirs(t24n)
        c24n = _tree(t24n, "- ARCH-tOne-1 · one\n",
                     shards={"ARCH.md": "- ARCH-tBoth-2 · OPEN · the id the archive also carries\n"},
                     archives={"ARCH.2026-01-01.md": "- ARCH-tBoth-2 · CLOSED · also live in the shard\n"})
        os.makedirs(os.path.join(t24n, "memory", "backlog", "sub"))
        with open(os.path.join(t24n, "memory", "backlog", "sub", "ARCH.md"), "w",
                  encoding="utf-8") as fh:
            fh.write("# a note that happens to share the family's name\n")
        run("git", "add", "-A", cwd=t24n)
        run("git", "commit", "-q", "-m", "namesake", "--no-verify", cwd=t24n)
        _c24n = dict(c24n); _c24n["ROTATION_MODE"] = "cut"
        arm("a NAMESAKE beside the declared home is not an index: the exclusivity half is graded",
            "does not partition the family: ARCH-tBoth-2",
            lambda: cap(t24n, _c24n, cmd_check_rotation))

        # (b3) A MISSING HOME. A `cut` archive whose family has no shard is named, and its
        # exclusivity half is said to be ungraded. No arm reached this branch before
        # TOOL-dHomedResolver-1 either; the closing review found the gap and refuted it as older than
        # the build, and TOOL-dHomedResolver-5 adopts it.
        t24m = os.path.join(base, "rotnohome"); os.makedirs(t24m)
        c24m = _tree(t24m, "- ARCH-tOne-1 · one\n",
                     archives={"ARCH.2026-01-01.md": "- ARCH-tGone-3 · CLOSED · its shard is gone\n"})
        _c24m = dict(c24m); _c24m["ROTATION_MODE"] = "cut"
        arm("a cut archive whose declared home is not tracked is named, and its half is ungraded",
            "declares its live index at memory/backlog/ARCH.md, which is not tracked",
            lambda: cap(t24m, _c24m, cmd_check_rotation))

        # A DECISIONS archive has no lifecycle token per row, so the terminal half is a category
        # error there and is deliberately not asserted. Without this arm, scoping it out is
        # indistinguishable from forgetting it.
        t24e = os.path.join(base, "rotdecisions"); os.makedirs(t24e)
        c24e = _tree(t24e, "- ARCH-tOne-1 · one\n",
                     archives={"DECISIONS.2026-01-01.md": "- ARCH-tDec-1 · CORRECTS an earlier row, and this is prose\n"})
        _c24e = dict(c24e); _c24e["ROTATION_MODE"] = "cut"
        arm("a DECISIONS archive is not graded terminal-only — a decision row carries no status",
            "rotation-mode: clean", lambda: cap(t24e, _c24e, cmd_check_rotation))

        # The two modes this engine does NOT grade must ANNOUNCE, never pass quietly.
        _c24s = dict(c24); _c24s["ROTATION_MODE"] = "snapshot"
        arm("`snapshot` announces that it is NOT graded, and says how many archives that leaves",
            "does NOT grade", lambda: cap(t24, _c24s, cmd_check_rotation))
        _c24u = dict(c24); _c24u["ROTATION_MODE"] = ""
        arm("an UNDECLARED mode announces rather than passing quietly",
            "UNDECLARED", lambda: cap(t24, _c24u, cmd_check_rotation))

        # ANTI-VACUITY: `cut` over a tree with no rotated archive must SAY it graded nothing.
        t24f = os.path.join(base, "rotempty"); os.makedirs(t24f)
        c24f = _tree(t24f, "- ARCH-tOne-1 · one\n")
        _c24f = dict(c24f); _c24f["ROTATION_MODE"] = "cut"
        arm("`cut` with NO rotated archive says it graded nothing rather than reporting clean",
            "graded NOTHING", lambda: cap(t24f, _c24f, cmd_check_rotation))

        # ---- THE DECLARED BACKLOG LAYOUT (TOOL-dDerivedDocket-8). ONE FIXTURE, BOTH MODES, so no
        # ---- arm here can pass because the tree happened to hold nothing: the same duplicated id
        # ---- sits in the decision log, in the family file and in a family archive, and what moves
        # ---- between the two runs is only the declared mode. Under `builds` the family file is a
        # ---- GENERATED view whose rows are renderings of asks filed elsewhere, so reading one as a
        # ---- row document would report a mis-segmented grammar against text no author wrote.
        tBM = os.path.join(base, "backlogmode"); os.makedirs(tBM)
        cBM = _tree(tBM, "- ARCH-tDec-1 · one\n- ARCH-tDec-1 · the same id twice\n",
                    shards={"ARCH.md": "- ARCH-tView-1 · OPEN · a live row\n"
                                       "- ARCH-tView-1 · OPEN · the same id twice\n"},
                    archives={"DECISIONS.2026-01-01.md": "- ARCH-tDrot-1 · a rotated decision\n",
                              "ARCH.2026-01-01.md": "- ARCH-tArch-1 · CLOSED · a rotated ask\n"})
        _cBMs = dict(cBM); _cBMs["BACKLOG_MODE"] = "shards"; _cBMs["ROTATION_MODE"] = "cut"
        _cBMb = dict(cBM); _cBMb["BACKLOG_MODE"] = "builds"; _cBMb["ROTATION_MODE"] = "cut"
        arm("under `shards` the family file IS a row document, and its duplicate is named",
            "memory/backlog/ARCH.md: ARCH-tView-1 at lines 1, 2", lambda: cap(tBM, _cBMs))
        arm("under `builds` the decision log's own duplicate still fails check 20",
            "memory/DECISIONS.md: ARCH-tDec-1 at lines 1, 2", lambda: cap(tBM, _cBMb))
        arm("under `builds` the family view is NOT a row document, so its duplicate is not named",
            "ABSENT",
            lambda: "PRESENT" if "backlog/ARCH.md" in cap(tBM, _cBMb) else "ABSENT")
        # The ROW COUNT is the positive half: "not named" alone would also hold if the whole scan
        # had stopped reading. Three keyed rows under `builds` — the decision log's two plus its
        # archive's one — against six under `shards`, over one unchanged tree.
        arm("under `builds` the scan still reads the decision log and its archive, and says so",
            "rows keyed   : 3",
            lambda: cap(tBM, _cBMb, cmd_report))
        arm("under `shards` the same tree gives the scan twice as many keyed rows",
            "rows keyed   : 6",
            lambda: cap(tBM, _cBMs, cmd_report))
        # CHECK 24 follows `row_docs` out: under `builds` the family archive is check 9's archive
        # guard's, and check 10 prints the count it left. Grading it here too would be three findings
        # for one fact, and the exclusivity half would name a generated view as its "live index".
        arm("under `builds` check 24 grades exactly the decision-log archive",
            "1 rotated archive(s)", lambda: cap(tBM, _cBMb, cmd_check_rotation))
        arm("under `shards` the same tree gives check 24 both archives",
            "2 rotated archive(s)", lambda: cap(tBM, _cBMs, cmd_check_rotation))
        # An unrecognised mode RAISES on this side too. The shell engine aborts at exit 2 before it
        # ever delegates here, and a module that shrugged where the shell refused is how a typo
        # half-migrates a tree.
        _cBMx = dict(cBM); _cBMx["BACKLOG_MODE"] = "buildz"
        arm("an unrecognised BACKLOG_MODE refuses by name rather than reading as `shards`",
            "BACKLOG_MODE='buildz' is not one of", lambda: cap(tBM, _cBMx))

        # THE ARM THE FIRST CUT DID NOT HAVE. Every arm above passes an explicit root, so none of
        # them executes the resolver — which is exactly how this module shipped a review blocker:
        # it walked up from __file__ and graded the KIT's repo whichever tree it was pointed at,
        # reporting this repo's counts at exit 0 about a foreign corpus. An arm that cannot reach
        # the resolver cannot see that, so this one SHELLS OUT with a foreign cwd.
        t9 = os.path.join(base, "foreign"); os.makedirs(t9)
        _tree(t9, "\n".join(["- ARCH-tOne-1 · one",
                             "- ARCH-tOne-1 · the same id twice", ""]))
        def _foreign():
            r = subprocess.run([sys.executable, os.path.abspath(__file__), "--check"],
                               cwd=t9, capture_output=True, text=True, encoding="utf-8")
            return f"rc={r.returncode} {r.stdout}{r.stderr}"
        arm("--check grades the tree it is RUN IN, not the tree the kit lives in",
            "two answers to one question", _foreign)

        # ------------------------------------------------- the exported grammar (S3) and its floor
        # Every arm below states the FIELD it is about, because the three fields `-61` and `-65`
        # build on are exactly the ones no existing predicate returns.
        def read_field(line, attr):
            r = parse_row(line)
            return "None" if r is None else repr(getattr(r, attr))

        arm("a plain dash row returns its id", "'ARCH-tOne-1'",
            lambda: read_field("- ARCH-tOne-1 · OPEN · a body", "id"))
        arm("a plain dash row returns its status", "'OPEN'",
            lambda: read_field("- ARCH-tOne-1 · OPEN · a body", "status"))
        arm("a plain dash row returns its pointer", "'scripts/x.py'",
            lambda: read_field("- ARCH-tOne-1 · OPEN · a body → scripts/x.py", "pointer"))
        arm("the pointer is stripped OFF the body rather than left in it", "'a body'",
            lambda: read_field("- ARCH-tOne-1 · OPEN · a body → scripts/x.py", "body"))
        # The single bolded id at memory/backlog/PKG.md is why the naive predicate under-counts by 1.
        arm("a BOLDED id parses, which is the row the naive predicate misses", "'ARCH-tOne-1'",
            lambda: read_field("- **ARCH-tOne-1** · OPEN · a body", "id"))
        arm("a BACKTICKED id parses too", "'ARCH-tOne-1'",
            lambda: read_field("- `ARCH-tOne-1` · OPEN · a body", "id"))
        # Divergence 2: seven live rows carry this and BOTH `· <STATUS> · ` predicates drop them.
        arm("a comma-qualified status keys on its FIRST token", "'OPEN'",
            lambda: read_field("- ARCH-tOne-1 · OPEN, BACKEND · a body", "status"))
        arm("a comma-qualified row is still LIVE", "True",
            lambda: read_field("- ARCH-tOne-1 · OPEN, BACKEND · a body", "live"))
        arm("the qualifier is returned rather than discarded", "('BACKEND',)",
            lambda: read_field("- ARCH-tOne-1 · OPEN, BACKEND · a body", "qualifiers"))
        # Divergence 3: drift_report reads this row LIVE and check_core_ask_closures cannot see it.
        arm("`CLOSED by <id>` is TERMINAL, not live", "False",
            lambda: read_field("- ARCH-tOne-1 · CLOSED by ARCH-tTwo-9 · a body", "live"))
        arm("`CLOSED by <id>` returns the superseding id", "'ARCH-tTwo-9'",
            lambda: read_field("- ARCH-tOne-1 · CLOSED by ARCH-tTwo-9 · a body", "closed_by"))
        arm("a backticked `CLOSED by` pointer is unwrapped", "'-7'",
            lambda: read_field("- ARCH-tOne-1 · CLOSED by `-7` · a body", "closed_by"))
        # Divergence 1, stated as an arm so a later reconcile cannot flip it by accident.
        arm("DEFERRED is TERMINAL here, unlike drift_report's two-token set", "False",
            lambda: read_field("- ARCH-tOne-1 · DEFERRED · a body", "live"))
        # Divergence 4: the eleven BRAND rows hygiene check 8 cannot see.
        arm("a pre-dash legacy row parses instead of being dropped", "'legacy'",
            lambda: read_field("CLOSED ARCH-tOne-1 — a body", "form"))
        arm("a row whose id is a BARE FAMILY is classified, not dropped", "'ARCH'",
            lambda: read_field("OPEN ARCH — a body", "id"))
        arm("a bare-family row is marked unkeyed rather than keyed", "False",
            lambda: read_field("OPEN ARCH — a body", "keyed"))
        arm("a bare-family row still carries its status, so it COUNTS", "True",
            lambda: read_field("- ARCH · OPEN · a body", "live"))
        # The two fields -61 and -65 build on. `opened` may be empty on every real row; its SLOT
        # is what this unit fixes, so the arm is what stops -65 from having to move severity.
        arm("severity is lifted off the head of the body", "'MED'",
            lambda: read_field("- ARCH-tOne-1 · OPEN · MED: a body", "severity"))
        arm("a multi-word severity is lifted whole", "'CORE ASK'",
            lambda: read_field("- ARCH-tOne-1 · OPEN · CORE ASK: a body", "severity"))
        arm("a body with no severity returns None rather than eating its first clause", "None",
            lambda: read_field("- ARCH-tOne-1 · OPEN · the walk stopped matching, so nothing fired",
                      "severity"))
        arm("`opened:` is lifted from its slot after severity", "'2026-09-05'",
            lambda: read_field("- ARCH-tOne-1 · OPEN · MED: opened: 2026-09-05 a body", "opened"))
        arm("prose is None, which is NOT the same answer as an id-less row", "None",
            lambda: read_field("> Mutable — each row leads with one status token.", "id"))
        arm("a dash-led line with no id and no status is prose", "None",
            lambda: read_field("- just a bullet", "id"))

        # THE CENSUS AND ITS FLOOR. AC4's failing case is observed here rather than only in the
        # tree: a fixture whose rows stop parsing must RED, because `live=0` is byte-identical to a
        # successful drain and a check whose pass and total-failure states print the same thing is
        # not a check.
        _live = "\n".join(["# backlog", "- ARCH-tOne-1 · OPEN · one",
                           "- ARCH-tOne-2 · CLOSED · two", "- ARCH-tOne-3 · OPEN, BACKEND · three",
                           "- ARCH-tOne-4 · DEFERRED · four", ""])
        t10 = os.path.join(base, "census"); os.makedirs(t10)
        c10 = _tree(t10, "- ARCH-tOne-1 · one\n", shards={"ARCH.md": _live})
        arm("the census counts a qualified row live and a DEFERRED row terminal",
            "live=2 terminal=2", lambda: cap(t10, c10, cmd_report))
        arm("--check prints the live population beside the row population",
            "2 live backlog row(s) across 1 shard(s)", lambda: cap(t10, c10))
        # OBSERVED RED [1]: dash-led lines that no longer parse.
        _broken = "\n".join(["# backlog", "- ARCH-tOne-1 : OPEN : one", "- ARCH-tOne-2 : OPEN : two",
                             ""])
        t11 = os.path.join(base, "brokengrammar"); os.makedirs(t11)
        c11 = _tree(t11, "- ARCH-tOne-1 · one\n", shards={"ARCH.md": _broken})
        arm("a shard whose rows ALL stop parsing REDS instead of reporting a drain to zero",
            "the row grammar has stopped matching", lambda: cap(t11, c11))
        arm("the floor names the shard and how many lines it could not read",
            "2 dash-led line(s) and NOT ONE parsed", lambda: cap(t11, c11))
        # An EMPTY shard is young, not broken: no dash-led lines, so the floor must stay silent.
        t12 = os.path.join(base, "emptyshard"); os.makedirs(t12)
        c12 = _tree(t12, "- ARCH-tOne-1 · one\n", shards={"ARCH.md": "# backlog\n\n> Mutable.\n"})
        arm("an EMPTY shard reads as 0 live rows and passes", "row-grammar: clean",
            lambda: cap(t12, c12))
        # OBSERVED RED [2]: tracked but absent. Distinguished from a drain on purpose.
        t13 = os.path.join(base, "missingshard"); os.makedirs(t13)
        c13 = _tree(t13, "- ARCH-tOne-1 · one\n", shards={"ARCH.md": _live})
        os.remove(os.path.join(t13, "memory", "backlog", "ARCH.md"))
        arm("the census reports a tracked-but-absent shard rather than counting it 0 live",
            "tracked but not on disk",
            lambda: "; ".join(check_census_floor(measure_census(t13, c13))))
        arm("--check on a tracked-but-absent row document fails NAMED, never in a traceback",
            "is tracked but is not on disk", lambda: cap(t13, c13))

        # ------------------------------------------- PKG-dCandidLodestar-61: the declared rank slot
        # Every arm states which of the TWO fields it is about. The unit's whole finding is that
        # `severity` and `rank` are different populations, so an arm that does not say which one it
        # asserts over is an arm that cannot detect them being merged back together.
        arm("a declared severity populates rank", "'MED'",
            lambda: read_field("- ARCH-tOne-1 · OPEN · MED: a body", "rank"))
        arm("rank is populated for every member of the declared vocabulary", "[]",
            lambda: repr([v for v in SEVERITY_VOCAB
                          if parse_row(f"- ARCH-tOne-1 · OPEN · {v}: a body").rank != v]))
        # THE FINDING, as an arm. `SIX, not five.` is a live row at memory/backlog/PKG.md, and a
        # vocabulary grown from what ships would have declared it a severity.
        arm("a capitalised sentence opener is raw severity but NOT a rank", "None",
            lambda: read_field("- ARCH-tOne-1 · OPEN · SIX, not five. The asides are orphaned", "rank"))
        arm("that same row still returns its raw prefix, so nothing is lost", "'SIX'",
            lambda: read_field("- ARCH-tOne-1 · OPEN · SIX, not five. The asides are orphaned", "severity"))
        arm("a kind-of-work prefix is raw severity but NOT a rank", "None",
            lambda: read_field("- ARCH-tOne-1 · OPEN · CORE ASK: a body", "rank"))
        arm("a review-finding id is raw severity but NOT a rank", "None",
            lambda: read_field("- ARCH-tOne-1 · OPEN · C10: manifest check 11 caps traps bullets", "rank"))
        # The comma-tailed shape S3 normalised out of the tree, kept as an arm so the parse is
        # asserted rather than remembered: the file no longer carries an instance to fail on.
        arm("a comma-tailed severity still ranks, which is why S3's rewrite was byte-neutral",
            "'LOW'", lambda: read_field("- ARCH-tOne-1 · OPEN · LOW, core: a hydration warning", "rank"))
        arm("the vocabulary is ordered most-severe-first, so index() is the triage sort key",
            "[0, 1, 2, 3]",
            lambda: repr([SEVERITY_VOCAB.index(v) for v in ("BLOCKER", "HIGH", "MED", "LOW")]))
        # ---- the ratchet. Both directions, plus the two ways it could fail to be a check at all.
        _sev = "\n".join(["# backlog", "- ARCH-tOne-1 · OPEN · HIGH: ranked",
                          "- ARCH-tOne-2 · OPEN · CORE ASK: not a rank",
                          "- ARCH-tOne-3 · OPEN · plain prose, no prefix at all",
                          "- ARCH-tOne-4 · CLOSED · terminal and unranked, must NOT count", ""])
        t14 = os.path.join(base, "sevpin"); os.makedirs(t14)
        c14 = _tree(t14, "- ARCH-tOne-1 · one\n", shards={"ARCH.md": _sev})
        # The two shard populations are registered unseeded (TOOL-dWitnessedBar-17 S2): each shard's
        # live and unranked counts are measured, TERMINAL unranked rows uncounted, and nothing gated.
        arm("a shard's live and unranked rows are counted and not gated, TERMINAL rows uncounted",
            "row-grammar: NOT MEASURED — memory/backlog/ARCH.md: 3 live row(s), 2 of them unranked",
            lambda: cap(t14, c14))
        arm("...inside the GREEN output", "rc=0 row-grammar: clean", lambda: cap(t14, c14))
        arm("the announcement names both unseeded populations",
            "live-rows and severity-unlabelled are registered unseeded", lambda: cap(t14, c14))
        # The ordering hazard: a shard whose grammar broke reports 0 live, and an announcement over it
        # would state a count from a read that matched nothing. The floor must fire and nothing else.
        arm("a broken-grammar shard reds on the FLOOR and announces no count",
            "FLOOR-ONLY",
            lambda: "LEAKED" if "NOT MEASURED" in cap(t11, c11) else
                    ("FLOOR-ONLY" if "stopped matching" in cap(t11, c11) else "NEITHER"))
        arm("--report prints the declared rank census, not just a raw prefix list",
            "declared rank (live): BLOCKER=0 HIGH=1 MED=0 LOW=0",
            lambda: cap(t14, c14, cmd_report))
        arm("--report separates raw prefixes that are NOT a declared rank", "CORE ASK",
            lambda: cap(t14, c14, cmd_report))

        # -------------------------------------------- PKG-dCandidLodestar-65: row age, DERIVED
        # These arms encode the two REFUTATIONS, not the specced field. An arm that only asserted
        # "the walk returns a date" would pass under `git blame` too, which is the instrument that
        # produced the wrong answer in the first place.
        def _write_commit(tmp, date, files, msg="c"):
            env = dict(os.environ, GIT_AUTHOR_DATE=f"{date}T12:00:00", GIT_AUTHOR_NAME="t",
                       GIT_AUTHOR_EMAIL="t@t.test", GIT_COMMITTER_DATE=f"{date}T12:00:00",
                       GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t.test")
            for rel, text in files.items():
                p = os.path.join(tmp, rel)
                os.makedirs(os.path.dirname(p), exist_ok=True)
                if text is None:
                    os.remove(p)
                    continue
                with open(p, "w", encoding="utf-8") as fh:
                    fh.write(text)
            subprocess.run(["git", "add", "-A"], cwd=tmp, capture_output=True, text=True, encoding="utf-8")
            subprocess.run(["git", "commit", "-q", "-m", msg, "--no-verify"], cwd=tmp,
                           capture_output=True, text=True, encoding="utf-8", env=env)

        t15 = os.path.join(base, "ages"); os.makedirs(t15)
        c15 = _tree(t15, "- ARCH-tOne-1 · one\n", shards={"ARCH.md": "# backlog\n"})
        _write_commit(t15, "2026-01-01", {"memory/backlog/ARCH.md":
                                "# backlog\n- ARCH-tOld-1 · OPEN · minted first\n"})
        _write_commit(t15, "2026-02-01", {"memory/backlog/ARCH.md":
                                "# backlog\n- ARCH-tOld-1 · OPEN · minted first\n"
                                "- ARCH-tNew-1 · OPEN · minted second\n"})
        # THE BLAME REFUTATION. Edit the old row in place on a much later commit: `git blame` would
        # report that later date, and this walk must still report the mint.
        _write_commit(t15, "2026-03-01", {"memory/backlog/ARCH.md":
                                "# backlog\n- ARCH-tOld-1 · OPEN · minted first, EDITED in place\n"
                                "- ARCH-tNew-1 · OPEN · minted second\n"})
        # THE ROTATION REFUTATION. Rotate exactly as this repo does it — snapshot the whole file into
        # memory/archive/BACKLOG.<date>.md and drop the terminal rows from the live shard.
        _write_commit(t15, "2026-04-01", {
            "memory/archive/BACKLOG.2026-04-01.md":
                "# rotated\n- ARCH-tOld-1 · OPEN · minted first, EDITED in place\n"
                "- ARCH-tNew-1 · OPEN · minted second\n",
            "memory/backlog/ARCH.md":
                "# backlog\n- ARCH-tOld-1 · OPEN · minted first, EDITED in place\n"
                "- ARCH-tNew-1 · OPEN · minted second\n"})
        arm("an EDITED row keeps its mint date, which is the answer git blame gets wrong",
            "'2026-01-01'", lambda: repr(derive_first_seen(t15, c15).get("ARCH-tOld-1")))
        arm("a row CARRIED through a rotation keeps its mint date, refuting the specced premise",
            "'2026-02-01'", lambda: repr(derive_first_seen(t15, c15).get("ARCH-tNew-1")))
        arm("--ages dates every live keyed row and exits 0", "rc=0 ",
            lambda: cap(t15, c15, cmd_ages))
        arm("--ages reports the oldest row by its MINT date, not the rotation's",
            "opened 2026-01-01", lambda: cap(t15, c15, cmd_ages))
        # THE `-m` ARM. Five real rows in this corpus were introduced by a conflict resolution and
        # by neither parent; without `-m` the walk misses exactly those five.
        t16 = os.path.join(base, "agesmerge"); os.makedirs(t16)
        c16 = _tree(t16, "- ARCH-tOne-1 · one\n", shards={"ARCH.md": "# backlog\n"})
        _write_commit(t16, "2026-01-01", {"memory/backlog/ARCH.md": "# backlog\n- ARCH-tBase-1 · OPEN · base\n"})
        subprocess.run(["git", "checkout", "-q", "-b", "side"], cwd=t16, capture_output=True, text=True, encoding="utf-8")
        _write_commit(t16, "2026-01-02", {"memory/backlog/ARCH.md":
                                "# backlog\n- ARCH-tBase-1 · OPEN · base\n- ARCH-tSide-1 · OPEN · side\n"})
        subprocess.run(["git", "checkout", "-q", "-"], cwd=t16, capture_output=True, text=True, encoding="utf-8")
        _write_commit(t16, "2026-01-03", {"memory/backlog/ARCH.md":
                                "# backlog\n- ARCH-tBase-1 · OPEN · base\n- ARCH-tMain-1 · OPEN · main\n"})
        subprocess.run(["git", "merge", "-q", "--no-commit", "side"], cwd=t16,
                       capture_output=True, text=True, encoding="utf-8")
        _write_commit(t16, "2026-01-04", {"memory/backlog/ARCH.md":
                                "# backlog\n- ARCH-tBase-1 · OPEN · base\n- ARCH-tMain-1 · OPEN · main\n"
                                "- ARCH-tSide-1 · OPEN · side\n- ARCH-tMerge-1 · OPEN · born in the merge\n"},
            msg="merge")
        arm("a row introduced ONLY by a conflict resolution is dated, which needs `-m`",
            "'2026-01-04'", lambda: repr(derive_first_seen(t16, c16).get("ARCH-tMerge-1")))
        arm("the merge walk still dates the pre-merge rows at their own commits", "'2026-01-01'",
            lambda: repr(derive_first_seen(t16, c16).get("ARCH-tBase-1")))
        # OBSERVED RED [65-1]: the vacuity floor. A families list that recognises nothing makes the
        # diff-line grammar match nothing, and an ungated --ages would print "undated: N" as though
        # the rows were merely young.
        c15v = dict(c15); c15v["FAMILIES"] = "other:OTHER"
        arm("--ages REFUSES when the walk dates zero ids against a populated shard",
            "has stopped matching", lambda: cap(t15, c15v, cmd_ages))
        # OBSERVED RED [65-2]: a live row git has no record of is NAMED and exits 1.
        t17 = os.path.join(base, "agesundated"); os.makedirs(t17)
        c17 = _tree(t17, "- ARCH-tOne-1 · one\n", shards={"ARCH.md": "# backlog\n"})
        _write_commit(t17, "2026-01-01", {"memory/backlog/ARCH.md": "# backlog\n- ARCH-tOld-1 · OPEN · committed\n"})
        with open(os.path.join(t17, "memory", "backlog", "ARCH.md"), "a", encoding="utf-8") as fh:
            fh.write("- ARCH-tGhost-1 · OPEN · never committed, so git cannot date it\n")
        arm("--ages names an undated live row and exits non-zero", "rc=1 ",
            lambda: cap(t17, c17, cmd_ages))
        arm("the undated row is reported with its shard, line and id", "ARCH-tGhost-1",
            lambda: cap(t17, c17, cmd_ages))

        # --------------------------------------------- TOOL-aRepatriatedFork-9: the two corrections
        # AC2. A FROZEN legacy id — family, one dash, a number — sits between the bare family and the
        # family-slug-seq shape. The fork's pattern had nothing there and read the row as prose.
        arm("a frozen legacy id parses as a row", "'ABL-015'",
            lambda: read_field("- ABL-015 · OPEN · body", "id"))
        arm("a legacy id with a node-tagged sequence parses too", "'DPL-a012'",
            lambda: read_field("- DPL-a012 · CLOSED · body", "id"))
        arm("a frozen legacy id is KEYED, not a bare family", "True",
            lambda: read_field("- ABL-015 · OPEN · body", "keyed"))
        t18 = os.path.join(base, "legacyid"); os.makedirs(t18)
        c18 = _tree(t18, "- ARCH-tOne-1 · one\n",
                    shards={"ABL.md": "# backlog\n- ABL-015 · OPEN · body\n"})
        arm("the census counts a legacy-id row live and keyed",
            "memory/backlog/ABL.md: live=1 terminal=0 unkeyed=0 rows=1", lambda: cap(t18, c18, cmd_report))
        # AC3. A `CLOSED by` clause carrying a parenthetical before its separator, the shape gov's
        # own TOOL shard uses. The fork's `by` group took one token and demanded the middot.
        arm("`CLOSED by <token> (<id>)` is CLOSED", "'CLOSED'",
            lambda: read_field("- ARCH-tOne-1 · CLOSED by deletion (ARCH-tTwo-1) · a body", "status"))
        arm("...and TERMINAL", "False",
            lambda: read_field("- ARCH-tOne-1 · CLOSED by deletion (ARCH-tTwo-1) · a body", "live"))
        arm("...and its `by` token is returned without the parenthetical", "'deletion'",
            lambda: read_field("- ARCH-tOne-1 · CLOSED by deletion (ARCH-tTwo-1) · a body", "closed_by"))
        # The age walk dates what the census keys. A frozen legacy id under a DECLARED family is live
        # and keyed, so a walk still spelled in family-slug-seq would report it undated at exit 1.
        t19 = os.path.join(base, "ageslegacy"); os.makedirs(t19)
        c19 = _tree(t19, "- ARCH-tOne-1 · one\n", shards={"ARCH.md": "# backlog\n"})
        _write_commit(t19, "2026-01-05", {"memory/backlog/ARCH.md": "# backlog\n- ARCH-015 · OPEN · a frozen legacy id\n"})
        arm("the age walk dates a frozen legacy id under a declared family", "'2026-01-05'",
            lambda: repr(derive_first_seen(t19, c19).get("ARCH-015")))
        arm("...so --ages over it exits 0 with nothing undated", "undated         : 0",
            lambda: cap(t19, c19, cmd_ages))
        arm("the names adopter nc's importers call are the verb-led definitions, not copies", "True",
            lambda: repr(census is measure_census and census_problems is check_census_floor
                         and backlog_shards is scan_backlog_shards))
        # The split is DERIVED from tree_lib's tuples, so it is asserted against the spec's LITERAL
        # contract rather than against the tuples it came from, which could not disagree.
        arm("the census's live and terminal sets are the contract's four and three", "True",
            lambda: repr(LIVE_STATUSES == ("OPEN", "SPECCED", "INPROGRESS", "BLOCKED")
                         and TERMINAL_STATUSES == ("CLOSED", "WONTDO", "DEFERRED")))

        # AC8. The import graph. GREEN over this kit's own directory, and observed RED on a staged
        # re-import, so the arm is not passing because it matched nothing.
        kit = os.path.dirname(os.path.abspath(__file__))
        arm("no sibling engine in this kit imports corpus_ids or gen_build_index", "hits=[]",
            lambda: "hits={0} graded={1}".format(*scan_engine_imports(kit)))
        arm("...and the scan graded this module itself, so the green is not an empty walk",
            "graded-self=True",
            lambda: f"graded-self={scan_engine_imports(kit)[1] >= 2 and os.path.isfile(__file__)}")
        staged = os.path.join(base, "stagedimport"); os.makedirs(staged)
        with open(os.path.join(staged, "row_grammar.py"), "w", encoding="utf-8") as fh:
            fh.write("# a docstring naming corpus_ids is not an import\nimport os\n")
        with open(os.path.join(staged, "check-arms.py"), "w", encoding="utf-8") as fh:
            fh.write("from corpus_ids import parse_conf\n")
        with open(os.path.join(staged, "late.py"), "w", encoding="utf-8") as fh:
            fh.write("def read_late():\n    import corpus_ids\n    return corpus_ids\n")
        with open(os.path.join(staged, "gen_build_index.py"), "w", encoding="utf-8") as fh:
            fh.write("from corpus_ids import parse_conf\n")
        arm("a staged sibling re-import is named with its file, line and module",
            "('check-arms.py', 1, 'corpus_ids')",
            lambda: repr(scan_engine_imports(staged)[0]))
        arm("...and an import in a function body, which no sibling's import runs, is no hit", "late-exempt",
            lambda: "late-exempt" if not [h for h in scan_engine_imports(staged)[0] if h[0] == "late.py"] else "FLAGGED")
        arm("...and the two owners' own mutual use is exempt", "owner-exempt",
            lambda: "owner-exempt" if not [h for h in scan_engine_imports(staged)[0]
                                           if h[0] == "gen_build_index.py"] else "FLAGGED")

        # ------------------------------------------------- CHECK 27 (TOOL-aGraftedHelix-9)
        # EVERY ARM RUNS A COPY-INSTALL FIXTURE, as a subprocess whose cwd is the fixture: this kit's
        # modules are copied into the fixture repository, so the fixture IS the kit's repository.
        # `id_grammar` binds its default grammar to the repository it is installed in, and an
        # in-process arm reaching the superseded-by map would grade THIS repo's grammar over a
        # foreign root and pass (`grammar-bound-to-the-wrong-root`). An inherited
        # GOV_DEFAULT_BRANCH is dropped, because the base derivation reads it.
        # The fixture lays the kit out where THIS install has it, relative to its checkout, so the
        # arms spell no kit path (the install-prefix ban) and run at an adopter's prefix too. Its
        # install receipt rides along when there is one.
        import shutil
        kdir = os.path.dirname(os.path.abspath(__file__))
        kroot = kdir
        while not os.path.exists(os.path.join(kroot, ".git")) and os.path.dirname(kroot) != kroot:
            kroot = os.path.dirname(kroot)
        mrel = os.path.relpath(kdir, kroot)  # gov:one-root — a walk up from the kit directory
        receipt = os.path.join(".governance", "install.json")

        def build_fixture(name):
            t = os.path.join(base, name)
            os.makedirs(os.path.join(t, mrel))
            for f in os.listdir(kdir):
                if f.endswith(".py"):
                    shutil.copyfile(os.path.join(kdir, f), os.path.join(t, mrel, f))
            if os.path.isfile(os.path.join(kroot, receipt)):
                os.makedirs(os.path.join(t, os.path.dirname(receipt)))
                shutil.copyfile(os.path.join(kroot, receipt), os.path.join(t, receipt))
            run("git", "init", "-q", "--template=", ".", cwd=t)
            run("git", "symbolic-ref", "HEAD", "refs/heads/main", cwd=t)
            _write_commit(t, "2026-01-01", dict(rel_base), msg="base")
            return t, run("git", "rev-parse", "HEAD", cwd=t).strip()

        def run_fixture(t, *args, branch=None):
            env = dict(os.environ)
            env.pop("GOV_DEFAULT_BRANCH", None)
            if branch:
                env["GOV_DEFAULT_BRANCH"] = branch
            me = os.path.join(t, mrel, os.path.basename(os.path.abspath(__file__)))
            p = subprocess.run([sys.executable, me] + list(args), cwd=t, capture_output=True,
                               text=True, encoding="utf-8", env=env)
            return f"rc={p.returncode} {p.stdout}{p.stderr}"

        def set_branch(t, sha, files, date="2026-02-01"):
            run("git", "checkout", "-q", "-B", "arm", sha, cwd=t)
            _write_commit(t, date, files, msg="arm")
            return t

        def build_gotcha(stem, desc, body="A body.\n"):
            return f"---\nname: {stem}\ndescription: {desc}\n---\n\n{body}"

        rows = ["# decisions", "",
                "- ARCH-tBase-1 · rotation archives keep terminal rows only, and a live row never moves into one",
                "- ARCH-tBase-2 · the merge driver keys every row by its identifier and refuses a duplicated key",
                "- ARCH-tOld-1 · reviewers receive the security model before hunting findings in a diff",
                "- ARCH-tNext-1 · SUPERSEDES ARCH-tOld-1 — priming moved into the harness prompt template",
                "- ARCH-tLedger-1 · acceptance ledgers record one line per criterion with the sha it ran at",
                "- ARCH-tWider-1 · supersedes ARCH-tLedger-1's line format: each entry names its command too",
                ""]
        conf = 'MEMORY_ROOT=memory\nFAMILIES="arch:ARCH"\nNEAR_MATCH_GATE="{}"\n'
        rel_base = {
            ".gitignore": "__pycache__/\n",
            ".memory-tree.conf": conf.format("red:0.125"),
            "memory/DECISIONS.md": "\n".join(rows),
            "memory/gotchas/INDEX.md": "# gotchas\n",
            "memory/gotchas/crlf-breaks-shebang-lines.md": build_gotcha(
                "crlf-breaks-shebang-lines",
                "a carriage return left in a shell script breaks its shebang line on every node"),
            "memory/gotchas/heredoc-mangles-backslashes.md": build_gotcha(
                "heredoc-mangles-backslashes",
                "a bash heredoc mangles backslash escapes before python ever reads them"),
        }
        restated = "- ARCH-tNew-1 · rotation archives keep terminal rows only, so a live row never moves into one"
        unrelated = "- ARCH-tNew-2 · zebra quokka axolotl"

        def add_rows(*lines):
            return {"memory/DECISIONS.md": "\n".join(rows[:-1] + list(lines) + [""])}

        f1, b0 = build_fixture("relations")
        # AC1 — a restated row reds, naming itself, its line and the base row it restates. The
        # unrelated row has no eligible hit at all, which is the `none` branch beside it.
        set_branch(f1, b0, add_rows(restated, unrelated))
        arm("check 27: a restated decision row reds naming its id, line and the base row",
            "rc=1 check 27: ARCH-tNew-1 (memory/DECISIONS.md:9) near-matches ARCH-tBase-1 at",
            lambda: run_fixture(f1, "--check-relations", b0))
        arm("check 27: the summary counts both added rows and the one near match",
            f"graded 2 added record(s) in {b0[:8]}..HEAD against 8 at base — 1 near match(es), "
            f"0 satisfied, 0 own-session, mode red floor 0.125",
            lambda: run_fixture(f1, "--check-relations", b0))
        # The replay instrument over the same history: the restated row is the one flagged pair.
        arm("--measure-relations flags the restated row against the record it restates",
            "ARCH-tNew-1 > ARCH-tBase-1", lambda: run_fixture(f1, "--measure-relations", "0.125"))
        arm("--measure-relations with no floor reads the declared one",
            "flagged at floor 0.125", lambda: run_fixture(f1, "--measure-relations"))
        arm("--measure-relations refuses a floor outside (0, 1]", "takes a floor that is a decimal",
            lambda: run_fixture(f1, "--measure-relations", "2"))
        # AC2 — a relation token, and separately the hit's id, each satisfy it.
        set_branch(f1, b0, add_rows(restated + "; coexists-with the archive rule"))
        arm("check 27: a relation token satisfies the near match", "rc=0 row-grammar: check 27 "
            "graded 1 added record(s) in " + b0[:8] + "..HEAD against 8 at base — 1 near "
            "match(es), 1 satisfied", lambda: run_fixture(f1, "--check-relations", b0))
        set_branch(f1, b0, add_rows(restated + ", as ARCH-tBase-1 already rules"))
        arm("check 27: naming the hit's id satisfies the near match", "1 near match(es), 1 satisfied",
            lambda: run_fixture(f1, "--check-relations", b0))
        # The own-session branch: a top hit of the record's own slug ends its grading.
        set_branch(f1, b0, add_rows(restated.replace("ARCH-tNew-1", "ARCH-tBase-9")))
        arm("check 27: a top hit of the added row's own slug is counted own-session, not graded",
            "rc=0 row-grammar: check 27 graded 1 added record(s) in " + b0[:8] + "..HEAD against "
            "8 at base — 0 near match(es), 0 satisfied, 1 own-session",
            lambda: run_fixture(f1, "--check-relations", b0))
        # AC3 — a gotcha whose description restates a base gotcha's; then its body names it.
        g = "memory/gotchas/carriage-return-kills-the-interpreter-line.md"
        gdesc = "a carriage return left in a shell script breaks the shebang line on every windows node"
        set_branch(f1, b0, {g: build_gotcha("carriage-return-kills-the-interpreter-line", gdesc)})
        arm("check 27: a restated gotcha reds naming both stems",
            "rc=1 check 27: carriage-return-kills-the-interpreter-line (" + g + ") near-matches "
            "crlf-breaks-shebang-lines at", lambda: run_fixture(f1, "--check-relations", b0))
        set_branch(f1, b0, {g: build_gotcha("carriage-return-kills-the-interpreter-line", gdesc,
                                           "Narrows crlf-breaks-shebang-lines to Windows.\n")})
        arm("check 27: a gotcha whose body names the base stem passes", "1 near match(es), 1 satisfied",
            lambda: run_fixture(f1, "--check-relations", b0))
        # AC12 — the superseded-by map: naming the hit's SUCCESSOR satisfies; without it the
        # finding carries that unit's tag, whole and partial.
        told = "- ARCH-tNew-3 · reviewers receive the security model before they hunt findings in any diff"
        set_branch(f1, b0, add_rows(told + ", per ARCH-tNext-1"))
        arm("check 27: naming the successor the superseded-by map holds satisfies the match",
            "rc=0 row-grammar: check 27 graded 1 added record(s) in " + b0[:8] + "..HEAD against 8 "
            "at base — 1 near match(es), 1 satisfied", lambda: run_fixture(f1, "--check-relations", b0))
        arm("--measure-relations reads the same map, so a named successor is not flagged",
            "row-grammar: 0 pair(s) flagged at floor 0.125",
            lambda: run_fixture(f1, "--measure-relations", "0.125"))
        set_branch(f1, b0, add_rows(told))
        arm("check 27: a superseded hit is tagged with its whole successor",
            "near-matches ARCH-tOld-1 [superseded by ARCH-tNext-1] at",
            lambda: run_fixture(f1, "--check-relations", b0))
        set_branch(f1, b0, add_rows("- ARCH-tNew-4 · acceptance ledgers record one line per "
                                    "criterion and the sha each ran at"))
        arm("check 27: a partly superseded hit carries the partial tag",
            "near-matches ARCH-tLedger-1 [partly superseded by ARCH-tWider-1] at",
            lambda: run_fixture(f1, "--check-relations", b0))
        # The map's two refusals: an id_grammar.py too old to derive it, and one whose map raises.
        # Each plant is this kit's own module with ONE edit, so the index builder still ranks and
        # the refusal is the map's own.
        stub = os.path.join(mrel, "id_grammar.py").replace(os.sep, "/")
        with open(os.path.join(kdir, "id_grammar.py"), encoding="utf-8") as fh:
            real = fh.read()
        old_map = real.replace("def corpus_inputs(", "def _absent_corpus_inputs(", 1)
        sig = "def derive_supersession_map(edges, defined) -> tuple[dict, dict]:\n"
        raising = real.replace(sig, sig + "    raise RuntimeError('broken kit')\n", 1)
        set_branch(f1, b0, dict(add_rows(restated), **{stub: old_map}))
        arm("check 27: an id_grammar.py that predates the map is a named refusal",
            "id_grammar.py predates corpus_inputs", lambda: run_fixture(f1, "--check-relations", b0))
        set_branch(f1, b0, dict(add_rows(restated), **{stub: raising}))
        arm("check 27: a map derivation that raises is a named refusal, not a traceback",
            "could not derive the superseded-by map from id_grammar.py: RuntimeError",
            lambda: run_fixture(f1, "--check-relations", b0))
        # AC4 / AC5 — the key's modes.
        set_branch(f1, b0, dict(add_rows(restated), **{".memory-tree.conf": conf.format("warn:0.125")}))
        arm("check 27: warn mode prints a WARN line and exits 0",
            "rc=0 WARN ARCH-tNew-1 (memory/DECISIONS.md:9) near-matches ARCH-tBase-1",
            lambda: run_fixture(f1, "--check-relations", b0))
        set_branch(f1, b0, dict(add_rows(restated), **{".memory-tree.conf": conf.format("")}))
        arm("check 27: a blank key is NOT ARMED, announced, and exits 0",
            "rc=0 row-grammar: check 27 NOT ARMED", lambda: run_fixture(f1, "--check-relations", b0))
        arm("--measure-relations with no floor and a blank key refuses", "needs a floor",
            lambda: run_fixture(f1, "--measure-relations"))
        for bad in ("red:1.5", "amber:0.1"):
            set_branch(f1, b0, {".memory-tree.conf": conf.format(bad)})
            arm(f"check 27: a malformed key '{bad}' refuses naming the key, with no traceback",
                f"rc=1 row-grammar: NEAR_MATCH_GATE='{bad}' is not",
                lambda: (lambda o: o if "Traceback" not in o else "TRACEBACK " + o)(
                    run_fixture(f1, "--check-relations", b0)))
        # The population reader's refusal: a tracked document that is not on disk.
        set_branch(f1, b0, add_rows(restated))
        os.remove(os.path.join(f1, "memory", "DECISIONS.md"))
        arm("check 27: a tracked decision index missing from disk fails named",
            "memory/DECISIONS.md is tracked but is not on disk", lambda: run_fixture(f1, "--check-relations", b0))
        run("git", "checkout", "-q", "--", "memory/DECISIONS.md", cwd=f1)
        os.remove(os.path.join(f1, "memory", "gotchas", "heredoc-mangles-backslashes.md"))
        arm("check 27: a tracked gotcha missing from disk fails named",
            "heredoc-mangles-backslashes.md is tracked but is not on disk",
            lambda: run_fixture(f1, "--check-relations", b0))
        run("git", "checkout", "-q", "--", "memory/gotchas/", cwd=f1)
        # AC7 — an explicit base that does not resolve; the base equal to HEAD.
        arm("check 27: an explicit base that resolves to no commit is a named refusal",
            "was given the base 'nosuchref'", lambda: run_fixture(f1, "--check-relations", "nosuchref"))
        run("git", "checkout", "-q", "--detach", b0, cwd=f1)
        arm("check 27: a base equal to HEAD exits 0 with a graded count of 0",
            f"rc=0 row-grammar: check 27 graded 0 added record(s) in {b0[:8]}..HEAD",
            lambda: run_fixture(f1, "--check-relations", b0))
        # AC14 — the no-argument base. The remote's main sits BEHIND a local main that moved on with a
        # non-record commit, and the branch under test leaves that local main: the merge-base with
        # the REMOTE is b0, with the local main b1, so the base8 printed says which was preferred.
        run("git", "checkout", "-q", "main", cwd=f1)
        _write_commit(f1, "2026-01-15", {"notes.txt": "a commit that adds no record\n"}, msg="b1")
        b1 = run("git", "rev-parse", "HEAD", cwd=f1).strip()
        # The remote is CONFIGURED, because the ladder reads configuration and a ref alone names no
        # remote; it is named through a variable and not after the convention (TOOL-dLadderedRemote-2).
        rg_remote = "upstream"
        run("git", "remote", "add", rg_remote, f"../{rg_remote}.git", cwd=f1)
        run("git", "update-ref", f"refs/remotes/{rg_remote}/main", b0, cwd=f1)
        set_branch(f1, "main", add_rows(restated))
        arm("check 27: with no argument the base is the merge-base with the remote main, not a stale local main",
            f"graded 1 added record(s) in {b0[:8]}..HEAD", lambda: run_fixture(f1, "--check-relations"))
        # ...and the MERGE-BASE, never the remote tip: here the remote main has moved past the fork.
        run("git", "checkout", "-q", "-B", "side", b0, cwd=f1)
        _write_commit(f1, "2026-01-20", {"side.txt": "the remote moved on\n"}, msg="side")
        run("git", "update-ref", f"refs/remotes/{rg_remote}/main", "side", cwd=f1)
        run("git", "checkout", "-q", "arm", cwd=f1)
        arm("check 27: the base is the merge-base with the remote main, not its tip",
            f"graded 1 added record(s) in {b0[:8]}..HEAD", lambda: run_fixture(f1, "--check-relations"))
        # AC7's missing base, then GOV_DEFAULT_BRANCH naming the only mainline there is.
        run("git", "update-ref", "-d", f"refs/remotes/{rg_remote}/main", cwd=f1)
        run("git", "branch", "-m", "main", "trunk", cwd=f1)
        arm("check 27: no remote main and no main is a red naming the missing base",
            "rc=1 row-grammar: check 27 is armed and found no mainline base",
            lambda: run_fixture(f1, "--check-relations"))
        arm("check 27: GOV_DEFAULT_BRANCH=trunk resolves trunk",
            f"graded 1 added record(s) in {b1[:8]}..HEAD",
            lambda: run_fixture(f1, "--check-relations", branch="trunk"))

        # AC6 — no id_grammar.py installed beside this module; then one too old, then one that
        # cannot load.
        f2, b2 = build_fixture("relations-nogrammar")
        stub = os.path.join(f2, mrel, "id_grammar.py")
        os.remove(stub)
        arm("check 27: an armed key with no id_grammar.py installed refuses naming it and the key",
            "check 27 is armed by NEAR_MATCH_GATE and ranks with this kit's index builder in "
            "id_grammar.py, which is not installed", lambda: run_fixture(f2, "--check-relations", b2))
        arm("...and prints no traceback", "NO-TRACEBACK",
            lambda: "TRACEBACK" if "Traceback" in run_fixture(f2, "--check-relations", b2) else "NO-TRACEBACK")
        with open(stub, "w", encoding="utf-8") as fh:
            fh.write("ALIAS_WEIGHT = 0.4\n")
        arm("check 27: an id_grammar.py that predates the index builder refuses by name",
            "predates build_fts_rows, match_expr, terms", lambda: run_fixture(f2, "--check-relations", b2))
        with open(stub, "w", encoding="utf-8") as fh:
            fh.write("raise RuntimeError('half-installed')\n")
        arm("check 27: an id_grammar.py that cannot be imported refuses by name",
            "could not import this kit's id_grammar.py",
            lambda: run_fixture(f2, "--check-relations", b2))

        # TOOL-dTotalRecall-45 AC3 — `scan_records` keys a row's slug through the id parser, so a
        # hyphenated slug is taken whole. Copy-install, because the row regex binds the slug class of
        # the tree its module sits in: the build README's recorded grammar admits the slug there with
        # no policy kit, and a `python -c` in the fixture imports the copy. The split answered `d2026`.
        f3, b3 = build_fixture("slug-hyphenated")
        set_branch(f3, b3, dict(add_rows("- ARCH-d2026-10-26ClosedLoop-3 · a decision of a hyphenated slug"), **{
            "memory/builds/d2026-10-26ClosedLoop/README.md":
                "---\nslug: d2026-10-26ClosedLoop\nslug-grammar: words=1-3 style=humorous date=in-slug\n"
                "opened: 2026-10-26\n---\n\n# d2026-10-26ClosedLoop\n"}))
        arm("scan_records keys a hyphenated slug whole, through the id parser",
            "['d2026-10-26ClosedLoop']",
            lambda: (lambda p: p.stdout + p.stderr)(subprocess.run(
                [sys.executable, "-c", "import sys; sys.path.insert(0, sys.argv[1]); import row_grammar as r; "
                 "print([x['slug'] for x in r.scan_records('.', r.load_conf('.')) "
                 "if x['ident'] == 'ARCH-d2026-10-26ClosedLoop-3'])", os.path.join(f3, mrel)],
                cwd=f3, capture_output=True, text=True, encoding="utf-8",
                env={k: v for k, v in os.environ.items() if k != "GOV_DEFAULT_BRANCH"})))

        # ------------------------------------------------- CHECK 28 (TOOL-aGraftedHelix-6)
        # In-process: the check reads no sibling kit, so no copy-install fixture is owed. Each
        # fixture commits a base, then ADDS what the arm grades, and passes that base explicitly.
        def build_content(name, decisions, files):
            t = os.path.join(base, name); os.makedirs(t)
            c = _tree(t, decisions)
            b = run("git", "rev-parse", "HEAD", cwd=t).strip()
            if files:
                _write_commit(t, "2026-02-01", files)
            return t, c, b

        def run_content(t, c, b):
            return cap(t, c, lambda r, cc: cmd_check_content(r, cc, b))

        def build_body(stem, body):
            return f"---\nname: {stem}\ndescription: the {stem} record\n---\n\n{body}"

        # AC1 — two bodies apart only by case, whitespace runs, a date, a link target and emphasis.
        t28, c28, b28 = build_content("content5", "", {
            "memory/gotchas/crlf-a.md": build_body("crlf-a", "A CRLF  breaks the [shebang](a.md) "
                                                   "line, seen 2026-01-01, **always**.\n"),
            "memory/gotchas/crlf-b.md": build_body("crlf-b", "a crlf breaks the\n[shebang](b.md) "
                                                   "line, seen 2026-03-09, always.\n")})
        arm("check 28: two gotcha bodies apart only by case, whitespace, a date, a link target and "
            "emphasis red, naming both paths",
            "rc=1 check 28: 2 records hold one content key — memory/gotchas/crlf-a.md (crlf-a), "
            "memory/gotchas/crlf-b.md (crlf-b) — key \"a crlf breaks the shebang line, seen , always.\"",
            lambda: run_content(t28, c28, b28))
        arm("check 28: ...in exactly one finding line", "findings=1",
            lambda: f"findings={run_content(t28, c28, b28).count('check 28:')}")
        # AC2 — a row re-minted in the decision index's other shape.
        t28, c28, b28 = build_content("contentshape", "- ARCH-tAFix-1 · a row the other shape re-mints\n", {
            "memory/DECISIONS.md": "- ARCH-tAFix-1 · a row the other shape re-mints\n"
                                   "- **ARCH-tBFix-1** — **a row the other shape re-mints**\n"})
        arm("check 28: a row re-minted in the bold-and-dash shape reds naming both locations",
            "rc=1 check 28: 2 records hold one content key — memory/DECISIONS.md:1 (ARCH-tAFix-1), "
            "memory/DECISIONS.md:2 (ARCH-tBFix-1)", lambda: run_content(t28, c28, b28))
        # AC3 — one identity across a snapshot rotation, and two distinct bodies: neither is graded.
        snap = "- ARCH-tSnap-1 · a row a snapshot rotation carries forward\n"
        t28, c28, b28 = build_content("contentsnap", "", {
            "memory/DECISIONS.md": snap, "memory/archive/DECISIONS.2026-01-01.md": snap,
            "memory/gotchas/one.md": build_body("one", "One body.\n"),
            "memory/gotchas/two.md": build_body("two", "Another body.\n")})
        c28 = dict(c28); c28["ROTATION_MODE"] = "snapshot"
        arm("check 28: one id across a snapshot rotation and two distinct bodies print no finding",
            f"rc=0 row-grammar: check 28 graded 4 record(s) in {b28[:8]}..HEAD — 2 row(s), "
            f"2 gotcha(s), 0 with an empty key, 0 key(s) held twice", lambda: run_content(t28, c28, b28))
        # AC4 — no decision index and no gotcha: the summary still prints, counting 0.
        t28, c28, b28 = build_content("contentempty", "", {"memory/DECISIONS.md": None})
        arm("check 28: an empty population exits 0 and prints its summary with a graded count of 0",
            f"rc=0 row-grammar: check 28 graded 0 record(s) in {b28[:8]}..HEAD — 0 row(s), 0 gotcha(s)",
            lambda: run_content(t28, c28, b28))
        # AC10 — a pair landed at the base is counted, never reported; an added restatement reds.
        landed = "- ARCH-tLFix-{} · a text two ids already hold at the base\n"
        t28, c28, b28 = build_content("contentlanded", landed.format(1) + landed.format(2), {})
        arm("check 28: a duplicate landed at the base is counted and not reported",
            "rc=0 row-grammar: check 28 graded 2 record(s) in " + b28[:8] + "..HEAD — 2 row(s), "
            "0 gotcha(s), 0 with an empty key, 0 key(s) held twice, 1 landed key(s) held twice and "
            "not reported", lambda: run_content(t28, c28, b28))
        _write_commit(t28, "2026-02-01", {"memory/DECISIONS.md": "".join(landed.format(n) for n in (1, 2, 3))})
        arm("check 28: an added restatement of a landed pair reds naming all three holders",
            "rc=1 check 28: 3 records hold one content key — memory/DECISIONS.md:1 (ARCH-tLFix-1), "
            "memory/DECISIONS.md:2 (ARCH-tLFix-2), memory/DECISIONS.md:3 (ARCH-tLFix-3)",
            lambda: run_content(t28, c28, b28))
        # AC11 — two empty keys are counted and never compared; three holders across two kinds.
        t28, c28, b28 = build_content("contentblank", "", {
            "memory/DECISIONS.md": "- ARCH-tEFix-1 · 2026-01-01\n- ARCH-tEFix-2 · **2026-02-02**\n"})
        arm("check 28: two records whose keys are empty do not red each other, and are counted",
            "rc=0 row-grammar: check 28 graded 2 record(s) in " + b28[:8] + "..HEAD — 2 row(s), "
            "0 gotcha(s), 2 with an empty key, 0 key(s) held twice", lambda: run_content(t28, c28, b28))
        t28, c28, b28 = build_content("contentthree", "", {
            "memory/DECISIONS.md": "- ARCH-tTFix-1 · three records hold this text\n"
                                   "- ARCH-tTFix-2 · **three  records hold this text**\n",
            "memory/gotchas/three.md": build_body("three", "Three records hold this text\n")})
        arm("check 28: three holders across a row and a gotcha are all named",
            "rc=1 check 28: 3 records hold one content key — memory/DECISIONS.md:1 (ARCH-tTFix-1), "
            "memory/DECISIONS.md:2 (ARCH-tTFix-2), memory/gotchas/three.md (three)",
            lambda: run_content(t28, c28, b28))
        # No mainline base: every key is graded as added, and the summary says so.
        run("git", "branch", "-m", "no-mainline", cwd=t28)

        def run_nobase():
            saved = os.environ.pop("GOV_DEFAULT_BRANCH", None)
            try:
                return cap(t28, c28, cmd_check_content)
            finally:
                if saved is not None:
                    os.environ["GOV_DEFAULT_BRANCH"] = saved
        arm("check 28: with no mainline base every key is graded and the summary says so",
            "graded 3 record(s) with no mainline base, every key graded — 2 row(s), 1 gotcha(s)",
            run_nobase)
        arm("check 28: ...and a duplicate there reds", "rc=1 check 28: 3 records hold", run_nobase)
        arm("check 28: an explicit base that resolves to no commit is refused as check 28's",
            "row-grammar: check 28 was given the base 'nosuchref'",
            lambda: run_content(t28, c28, "nosuchref"))

        # ---- TOOL-dLinkedLibrary-22 AC7, AC8: `Decided:` trailers read as decision rows through the one
        # ---- trailer reader, and a log row's written `decides=` targets graded by the edge grammar.
        td = os.path.join(base, "decisions"); os.makedirs(td)
        cd = _tree(td, "- ARCH-tDec-1 · a decision\n")
        first12 = run("git", "rev-parse", "HEAD", cwd=td).strip()[:12]
        _write_commit(td, "2026-02-01", {"x.txt": "x\n"}, msg="c\n\nDecided: a — why\nDecided: b — why\n")
        dec12 = run("git", "rev-parse", "HEAD", cwd=td).strip()[:12]

        def read_trailer_rows():
            return "trailer rows: " + str([(r["key"], r["decides"]) for r in derive_decision_rows(td, cd)
                                           if r["source"] == "trailer"])
        arm("--decisions: each Decided trailer is a row keyed <sha12>:<k>, deciding its own commit",
            f"trailer rows: [('{dec12}:1', ['{dec12}']), ('{dec12}:2', ['{dec12}'])]", read_trailer_rows)
        arm("--decisions: a log row decides the commit that first added its text",
            f"ARCH-tDec-1 · log · decides={first12}", lambda: cap(td, cd, cmd_decisions))
        import commit_trailers  # noqa: E402  the reader the stub below empties

        def read_with_reader_emptied():
            real = commit_trailers.read_commits
            commit_trailers.read_commits = lambda *a, **k: [dict(c, trailers={"Decided": []}) for c in real(*a, **k)]
            try:
                return read_trailer_rows()
            finally:
                commit_trailers.read_commits = real
        arm("--decisions: with the one reader's Decided lists emptied no trailer row appears, so no second "
            "parse of the message exists", "trailer rows: []", read_with_reader_emptied)
        _write_commit(td, "2026-02-02", {"memory/DECISIONS.md": "- ARCH-tDec-1 · a decision\n"
                                         "- ARCH-tDec-2 · roles · decides=feature.roles\n"
                                         "- ARCH-tDec-3 · bad · decides=not a target\n"})
        seg12 = run("git", "rev-parse", "HEAD", cwd=td).strip()[:12]
        arm("--decisions: a written target is listed with the row's commit",
            f"ARCH-tDec-2 · log · decides=feature.roles,{seg12}", lambda: cap(td, cd, cmd_decisions))
        arm("--decisions: a malformed written target exits 1 naming the row and the grammar's reason",
            "row-grammar: decisions — ARCH-tDec-3 holds the target 'not a target', and a target holds no space",
            lambda: cap(td, cd, cmd_decisions))
        arm("--decisions: ...at exit 1", "rc=1 ", lambda: cap(td, cd, cmd_decisions))

    if fails:
        print(f"FAIL — {len(fails)} arm(s) failed")
        return 1
    print("PASS — row_grammar: all arms held")
    return 0


def main(argv):
    mode = argv[1] if len(argv) > 1 else "--check"
    if mode == "--selftest":
        # TOOL-aSparedSpawn-9 S1: the fixtures' identity and line endings, once for every git the
        # selftest runs, in place of two to four `git config` processes per fixture repository.
        os.environ.update(GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t.test", GIT_COMMITTER_NAME="t",
                          GIT_COMMITTER_EMAIL="t@t.test", GIT_CONFIG_COUNT="1",
                          GIT_CONFIG_KEY_0="core.autocrlf", GIT_CONFIG_VALUE_0="false")
        return cmd_selftest()
    try:
        root = tree_root()
    except Problem:
        print("row-grammar: not a git repo")
        return 2
    conf = load_conf(root)
    if mode == "--check":
        return cmd_check(root, conf)
    if mode == "--report":
        return cmd_report(root, conf)
    if mode == "--list-duplicates":
        return cmd_list_duplicates(root, conf)
    if mode == "--ages":
        return cmd_ages(root, conf)
    if mode == "--check-rotation":
        return cmd_check_rotation(root, conf)
    if mode == "--check-relations":
        return cmd_check_relations(root, conf, argv[2] if len(argv) > 2 else None)
    if mode == "--measure-relations":
        return cmd_measure_relations(root, conf, argv[2] if len(argv) > 2 else None,
                                     argv[3] if len(argv) > 3 else None)
    if mode == "--check-content":
        return cmd_check_content(root, conf, argv[2] if len(argv) > 2 else None)
    if mode == "--decisions":
        if argv[2:] not in ([], ["--json"]):
            print("usage: row_grammar.py --decisions [--json]")
            return 2
        return cmd_decisions(root, conf, as_json=argv[2:] == ["--json"])
    print(f"row-grammar: unknown argument '{mode}'; the modes are --check, --check-rotation, "
          f"--check-relations, --measure-relations, --check-content, --decisions, --report, "
          f"--list-duplicates, --ages and --selftest")
    return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    try:
        sys.exit(main(sys.argv))
    except Problem as exc:
        print(str(exc))
        sys.exit(1)
