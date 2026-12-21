#!/usr/bin/env python3
# RAW docstring, and not a style choice: the text below quotes regex fragments, and in a cooked
# string `\b` is the BACKSPACE escape (it reached `main()`'s usage output as a control character) and
# `\s` is an invalid escape that CPython warns about on every single merge — a driver that prints a
# SyntaxWarning to stderr during `git merge` reads as a broken driver.
r"""A row-keyed three-way merge driver for the id-anchored index files (aMendedLedger U9).

    git config merge.rows.driver 'bash <kit>/merge-rows.sh %O %A %B %P'

Auto-resolves the index conflicts that are pure append-collisions — two nodes each appending a row to
`memory/DECISIONS.md` or `memory/backlog/<FAMILY>.md` — without duplicating a record, ENFORCED by
postconditions on the written bytes rather than assumed from the keying.

WHICH FILES IT GOVERNS, and it is three classes rather than two since the per-build backlog landed.
`memory/DECISIONS.md` and the `memory/backlog/<FAMILY>.md` shards, always; and each build's own
`memory/builds/<slug>/BACKLOG.md` once the switch-over adds that attribute line. The third class is
why `%P` is read at all: over a `BACKLOG.md` the duplicate postcondition keys each row by the ROW
CLASS the kit's one classifier assigns (`backlog.extract_row`) instead of by the first id on the
line, because in that grammar every row about one ask — the ask, its SEV row, a status row naming
it — leads with that ask's id, and first-id keying therefore conflicts on a pair a filer and a
triager produce on ordinary work. The audit line names which census ran.

A FOURTH CLASS, THE INSTRUCTION MANIFESTS, IS NOT ROWS OF LINES (PLAY-dOrderedCharter-15, -45). A `%P` named
`instructions.toml` goes to `resolve_tables` before anything below runs, since a `[[unit]]` table spans lines and
no line of it is a row: each side is cut into a preamble and one chunk per array-of-tables entry, keyed by the
array's name with the entry's `tag`, or its `key` where it has no `tag`, and merged per key against the base by
`TABLE_ENVELOPE` (PLAY-dOrderedCharter-52), one row per reachable state of the key in the base, ours and theirs:

    present: unchanged/unchanged base · changed/unchanged ours · unchanged/changed theirs · changed/changed same
             ours · changed/changed different CONFLICT · deleted/unchanged deleted · deleted/changed CONFLICT ·
             changed/deleted CONFLICT · unchanged/deleted deleted · deleted/deleted deleted
    absent:  added/absent ours · absent/added theirs · added/added same ours, once · added/added different CONFLICT

A state the mapping does not hold conflicts too, so a missed row fails closed. A key in conflict is a
`TableConflict`, a whole-file conflict naming each key. A side whose cut does not
reproduce `tomllib`'s read of it fails closed, and the written bytes are re-cut before they are returned, so they
parse, hold each key once and hold each chunk as one side wrote it.

A FIFTH CLASS, THE BASELINE LEDGERS, IS ROWS OF TAB FIELDS (TOOL-dWitnessedBar-13). A ledger's home is
declared in its registration rather than path-shaped, so `check_ledger` reads the header the factory in
`legacy_ledger.py` rendered on all three sides. Its row plane is every line neither blank nor `#`, keyed
by the header's key fields. Drained beats carried, and a key both sides changed merges by the reconcile
rule `RECONCILE_RULES` maps the header's direction to (TOOL-dSummedRow-1): `sum` for `shrink-only` and
`declared-set`, whose rows pin a measured population, so the two deltas add as `%A + %B - %O`; `lower`
for `ceiling`, a cap, so the lower one both branches satisfy is kept; `conflict` for `append-only`. A
row no rule can settle is a row conflict, a direction the table lacks fails the merge closed, and the
audit line counts the keys a rule settled as `<n> reconciled by <rule>`.

A GENERATED VIEW IS NEVER MERGED WITH AN AUTHORED SHARD. After the switch-over
`memory/backlog/<FAMILY>.md` is RENDERED from the per-build files, and a branch forked before it
still edits that path as an authored shard. Line-merging those two is silent damage in both
directions — the shard's rows land inside a generated table nothing re-renders, or the view's rows
overwrite an author's. So `merge()` classifies `%A` and `%B` with the view unit's own predicate
before it does anything else, and refuses the pair with a whole-file conflict plus the relocation
recipe on stderr. The recipe is the view layer's ONE constant, rendered at THIS install's prefix.

WHAT THE REFUSAL DOES NOT COVER, said out loud because a structural refusal reads as a total one.
It fires only where the POST-switch tree's attributes govern: a straggler merged into the default
branch, `git merge --squash`, `git rebase` and `git pull --rebase` of one. The default branch merged
INTO a straggler runs the STRAGGLER's own old driver and is not reached here — the view header's
banner is what the operator reads there. It cannot stop a conflict being resolved by hand in favour
of the shard, and it says nothing about whether a node configured `merge.rows.driver` at all.

WHY NOT `merge=union`, which is one line of config and no code. Tested with git's own driver over
every historical conflict upstream: union never LOSES an id (0 of 441) but INTRODUCES a duplicate in
147 of 151 `DECISIONS.md` conflicts and 118 of 121 backlog conflicts. Those files hold zero duplicate
ids at HEAD, so every one of those is real damage. A design that measured only LOSS concluded union
was safe. It is not, and measuring the other direction is the whole reason this file exists.

WHY THIS IS NOT THE WITHDRAWN `regenerate` DRIVER. That one was withdrawn for a STRUCTURAL reason:
`ort` checks the merge result out only AFTER the per-path merges run, so a generator invoked from
inside a driver renders from the PRE-merge tree and commits a stale artifact.

TWO PLANES, AND THE PARTITION IS THE ROW SHAPE. Every line is classified by ONE stateless predicate
applied to that line alone — `_ROW_RE`, `^\s*[-*]\s` — into ROW or STRUCTURE. Structure is merged by
`git merge-file`, positionally, byte for byte. Only the row set is key-merged here. The partition is
the SHAPE and never the anchor grammar: measured, `git merge-file` is correct on every class of
non-row content this corpus produced (a heading, a placeholder, a repeated lead-in note, a
sub-heading in two sections) and its ONE observed corruption is a row line duplicated at rc 0 —
which is exactly the population keying owns. Partitioning by the grammar would hand git the row
lines it duplicates and rebuild the defect on the other side of the split.

A THIRD PLANE, THE TABLE CLASS, SITS BESIDE THE TWO AND NEVER MEETS THEM. No line of a manifest reaches the
predicate, the skeleton or `git merge-file`: its unit of merge is a whole entry, because a line merge interleaves
two edits of one `text` value and still reads as no tag lost.

THE SKELETON is how the two planes recombine in ORDER rather than by guess. Each of `%O %A %B` is
projected to a line list of the same length in which every ROW line becomes a single token line and
every STRUCTURE line passes through unchanged. The token is the row's id when the grammar keys it
(`\x01row:<id>\x01`) and a digest of its STRIPPED text when it does not (`\x01raw:<hex>\x01`).
Hashing the stripped text is what stops line form smuggling a duplicate: a final copy with no
newline and an interior copy with one produce the same token. The three skeletons are merged by
`git merge-file`, the row set is key-merged separately, and the merged skeleton is then walked and
its tokens substituted.

Keying a row's token on its ID and not its text is what keeps a row EDIT invisible to the structure
plane. Otherwise every row edit is a structural change and git starts arbitrating record text, which
is where duplication comes from — measured: a heading renamed on theirs against the row under it
edited on ours is rc 1 through raw `git merge-file` and rc 0 here, because ours' skeleton is
byte-identical to base's.

THE ROW PLANE IS `key -> LIST`, NEVER `key -> line`. A markdown file may legitimately carry the same
row-shaped line twice (two identical `  - notes` sub-bullets under two different rows is ordinary),
and collapsing those to one made a file FAIL ITS OWN IDENTITY MERGE — a permanent whole-file
conflict no author can clear. So a key resolves to a list of row lines, and `no_row_loss` below is a
CONSERVATION check and explicitly not a uniqueness check.

RECONCILIATION IS FOUR RULES, in order, over the merged skeleton:

  1. A structure line outside a conflict region is emitted byte for byte.
  2. A token outside a region is replaced by the NEXT UNCONSUMED entry of `resolved[key]` — one
     line, or nothing when a delete was honoured, or a marker block. Each occurrence consumes one
     entry; a token that occurs more often than the row plane resolved it is a conservation failure
     and refused by name.
  3. A region whose ours-side and theirs-side consist ENTIRELY of tokens is resolved by POSITIONAL
     CONCATENATION: ours' tokens in order, then theirs'. A theirs-side token is suppressed only when
     the same key also occurs on OURS' side. DEDUP HAPPENS ACROSS SIDES AND NEVER WITHIN A SIDE —
     the within-side form deletes a legitimately repeated note out of an append-only record at rc 0,
     measured, and it is a REGRESSION against the driver this replaces. An empty side counts as
     token-only.
  4. Any other region is emitted as a conflict, and each token inside it is replaced by the row line
     from the SIDE OF THE REGION IT APPEARS ON — never by `resolved[key]`, whose value can itself be
     a marker block. Nested markers close the outer region early and leak unresolved lines into the
     view all four postconditions read; per side, they cannot.

Rule 3 is the whole design. Both sides of a diff hunk sit between the same context lines, so when
every disputed line is a row, section membership is not in dispute — only order among siblings,
which is not semantic, because ids are labels and not ranks. Rule 4 is its converse. Held as one
sentence: THE DRIVER MAY AUTO-RESOLVE WHERE GIT CONFLICTS ONLY WHEN EVERY DISPUTED LINE IS A ROW
TOKEN; A DISPUTED STRUCTURE LINE IS ALWAYS A CONFLICT.

THE CONFLICT STYLE IS PINNED AT THE CALL SITE and that is load-bearing, not tidiness. `git
merge-file` honours the invoking repo's `merge.conflictStyle`, and git runs a merge driver from the
top of the worktree, so a node-local `diff3`/`zdiff3` reaches this process. Under three sections
rules 3 and 4 are undefined: the region stops being token-only, rule 3 evaporates, and the same
driver returns different verdicts per node on identical blobs. `-c merge.conflictStyle=merge`
overrides a configured style — measured on git 2.54 — and buys determinism at the cost of the base
section in the driver's own conflict output. The three-section shape is still handled defensively
below, and it falls to rule 4.

FOUR POSTCONDITIONS, all over the WRITTEN BYTES and on EVERY verdict, over `settled()` — the merged
lines with conflict regions excised. Bytes and not the in-memory emit list: a terminator defect is
invisible in a list where two glued records are still two elements.

  * `no_new_duplicates` line half — no row-shaped line written more often than the most any ONE
    input carried it. This is what refuses the one shape `git merge-file` itself corrupts.
  * `no_new_duplicates` id half — no id leading more rows than in any one input, under a grammar
    deliberately INDEPENDENT of the driver's own. This is what refuses a re-worded duplicate of an
    unkeyable row, and the redesign makes it MORE load-bearing: with the partition on the row shape,
    an inert anchor grammar no longer conflicts loudly, it quietly hashes.
  * `no_misfiled_rows` — no keyed row under a heading no input filed it under. Rule 3 makes
    misfiling structurally unreachable, so this is a backstop; it stays because it is the one
    postcondition that has already caught real damage and it costs a single pass.
  * `no_row_loss` — CONSERVATION. For every key, the count of that key's row lines in the settled
    output equals the number of entries the row plane resolved it to. Keys resolved to a conflict
    block, and keys inside a rule-4 region, are excluded because `settled()` excises their lines by
    design. "That row appears exactly once" is the BANNED wording: it is false for a file carrying a
    legitimately repeated row line, and stating it that way turns an identity merge into a permanent
    whole-file conflict.
  * `structure_identity` — the output's non-row, NON-MARKER lines equal the merged skeleton's
    non-token, NON-MARKER lines, in order, byte for byte. Markers are excluded on BOTH sides and
    that word is load-bearing: the skeleton carries git's markers and the output does not carry the
    same ones, so an asymmetric form is unequal by construction on every conflicted merge AND on
    every rule-3 auto-resolve — it would break the headline case this unit exists for.

THE NEWLINE CONTRACT, seven sites. `read`'s `newline=""`; `text_merge`'s `newline=""` write, its
byte capture and manual decode; `main`'s `write_bytes`. Then: (5) a token carries the terminator of
the row it replaces, so the skeleton is not a mixed-terminator file; (6) every marker line the
DRIVER synthesizes carries the file's dominant terminator, computed over `%A`; (7) a row line
substituted for a token carries the terminator of the TOKEN's position in the merged skeleton, never
the one it carried in its source blob. Site 7 is not a refinement. Measured: ours appending an
unterminated final row while theirs appends a terminated one made rule 3 emit ours' token first, the
empty terminator rode along, and `"".join` FUSED TWO RECORDS ONTO ONE LINE at rc 0 with no markers
and a `clean` audit line, where the `git merge-file` control returns rc 1 with both rows intact.

THE `--check` MODE is not a merge. `merge-rows.py --check` takes no blobs: it asks `git check-attr`
whether every tracked governed path still resolves `merge=rows`, and then drives `merge()` in memory
over a view rendered by the view unit's own renderer against an authored shard, asserting the
refusal fires. It is a REPO-subject gate leg for that reason — the attribute and the refusal are two
facts a commit anywhere in the tree can break, and the replay suite that also covers them is held.
After the probe it runs the reconcile-rule grade (TOOL-dSummedRow-2): `RECONCILE_RULES` against the
factory's directions both ways, and every tracked `merge=rows` path classed as `merge` classes it, so a
direction with no rule, a rule for no direction and a `# ledger` header that does not parse each red.
Its own header states what it cannot see.

Exit 0 = merged clean, or `--check` passed. Exit 1 = conflict markers written to %A (git leaves the
path unmerged), or `--check` failed. Exit 2 = called with fewer than the three input paths (usage).
"""
# Annotations as strings, the same house rule `id_grammar.py` and `map_lib.py` follow. `resolve_python`
# imposes NO version floor — every candidate is accepted on `-c "import sys"` alone — so the
# interpreter a node hands this driver is whatever it has, and a `str | None` in a signature is
# evaluated at def time without this line.
from __future__ import annotations

# Module scope, unlike `id_grammar` and `tempfile` below: this import runs BEFORE `anchors()` appends
# this kit's directory to `sys.path`, so the shadowing the deferred imports guard against cannot
# reach it.
import hashlib
import pathlib
import re
import subprocess
import sys

# Same rationale as this kit's `id_grammar.py`: CPython writes a module's bytecode next to its
# SOURCE, which is inside the worktree being merged. A merge driver that reads three blobs and writes
# one should write nothing else, and this is the whole of that property on the deferred import below.
sys.dont_write_bytecode = True

_ANCHOR_AT = None
_GRAMMAR = None


def _anchor_root() -> pathlib.Path:
    """The nearest ancestor of THIS FILE holding `.memory-tree.conf`.

    Not `git rev-parse --show-toplevel`: in a linked worktree the WSL bash resolves ahead of MSYS and
    cannot read a `gitdir:` pointer, so rev-parse dies for a reason that has nothing to do with the
    merge. Not a fixed `parents[2]` either — that is correct only at this repo's `tools/` install
    prefix, while the walk-up is correct at both the `tools/` and the adopter `<root>/memory-tree/`
    prefix with no env var and no second declaration.
    """
    here = pathlib.Path(__file__).resolve()
    for parent in here.parents:
        if (parent / ".memory-tree.conf").is_file():
            return parent
    raise RuntimeError(
        f"no .memory-tree.conf above {here.as_posix()} — the anchor grammar is read from the "
        f"memory-tree conf, so there is no grammar to key rows with"
    )


def anchors() -> tuple:
    """The ONE anchor grammar, imported lazily and never re-typed.

    Lazy on purpose. At module scope an import failure kills the driver BEFORE `main()` can write
    anything, which is the silent-take-ours shape; raised from in here it lands in the fail-closed
    handler and the author gets conflict markers instead of a quietly truncated file.

    `grammar_for(root)` re-resolves `.memory-tree.conf` at an EXPLICIT root and returns the id
    alternation plus the four anchor regexes built from THAT repo's `FAMILIES`, so an adopting repo
    with different families keys on its own ids. `anchor_at(line, g)` is the "which id does this line
    DEFINE" predicate, as opposed to one that merely cites it.

    THERE IS NO DEGRADED MODE. Falling back to hashing every row would still beat `git merge-file`,
    and that is exactly the trap: the file would merge under a different rule than the one
    configured, silently, on the path where the kit is already broken.
    """
    global _ANCHOR_AT, _GRAMMAR
    if _ANCHOR_AT is None:
        root = _anchor_root()
        # The grammar is this kit's own `id_grammar.py` (PLAY-dOrderedCharter-18), a sibling: an
        # absent or broken one raises here and the driver turns it into a real conflict.
        # APPEND, never `insert(0, …)`: prepending puts the kit dir ahead of the stdlib, so any
        # module name it ever gains shadows the real one — a `tempfile.py` there would silently
        # replace the stdlib module `text_merge` imports below.
        here = str(pathlib.Path(__file__).resolve().parent)
        if here not in sys.path:
            sys.path.append(here)
        import id_grammar as EX  # noqa: PLC0415 — deliberately deferred; see above
        _GRAMMAR = EX.grammar_for(str(root))
        _ANCHOR_AT = EX.anchor_at
    return _ANCHOR_AT, _GRAMMAR


def key(line: str) -> str | None:
    """The record id this line anchors, or None if it anchors none."""
    anchor_at, grammar = anchors()
    return anchor_at(line, grammar)


_VIEW_LAYER = None
_KIT_CONF = None


def resolve_view_layer():
    """This kit's own `backlog.py` — the view predicate, the row classifier and the ONE recipe.

    LAZY for `anchors()`'s reason and not for tidiness: at module scope an import failure kills the
    driver BEFORE `main()` can write `%A`, and git then leaves the path unmerged holding OURS-only
    content with no markers. Raised from in here it lands in the fail-closed handler and the author
    gets conflict markers instead of a quietly truncated file.

    APPEND, never `insert(0, …)`, for the reason spelled at the grammar append above: this
    directory carries module names of its own and prepending it would let one shadow a stdlib
    module. Running as `__main__` already puts this directory first, so the append is what makes the
    import work when the driver is IMPORTED rather than run — which `--check` does.
    """
    global _VIEW_LAYER
    if _VIEW_LAYER is None:
        sys.path.append(str(pathlib.Path(__file__).resolve().parent))
        import backlog as BK  # noqa: PLC0415 — deliberately deferred; see above
        _VIEW_LAYER = BK
    return _VIEW_LAYER


_LEDGER_FACTORY = None


def resolve_ledger_factory():
    """This kit's own `legacy_ledger.py`, the baseline ledger factory whose rendered header names a ledger
    (TOOL-dWitnessedBar-13 S6). LAZY and APPENDED for `resolve_view_layer`'s reasons: an import failure
    raised from in here lands in the fail-closed handler, and the kit directory never shadows the stdlib."""
    global _LEDGER_FACTORY
    if _LEDGER_FACTORY is None:
        sys.path.append(str(pathlib.Path(__file__).resolve().parent))
        import legacy_ledger as LL  # noqa: PLC0415 — deliberately deferred; see above
        _LEDGER_FACTORY = LL
    return _LEDGER_FACTORY


def read_kit_conf() -> dict:
    """`.memory-tree.conf` at the anchor root, through the kit's ONE parser.

    The defaults are the READER's, which is the house rule `corpus_ids.load_conf` writes down: one
    merged defaults dict would hand every reader keys it has no use for and hide which reader
    depends on which. FAMILIES is deliberately NOT read here — the family set the driver keys on is
    the one `anchors()` already resolved, and a second derivation from the same declaration is the
    two-answers-to-one-question class.
    """
    global _KIT_CONF
    if _KIT_CONF is None:
        root = _anchor_root()
        sys.path.append(str(pathlib.Path(__file__).resolve().parent))
        # The parser is `tree_lib`'s and is reached directly, never through `corpus_ids`, which
        # only re-exports it: no sibling imports an engine (TOOL-aRepatriatedFork-9).
        from tree_lib import parse_conf  # noqa: PLC0415 — deliberately deferred; see above
        conf = {"MEMORY_ROOT": "memory", "BACKLOG_MODE": ""}
        with open(root / ".memory-tree.conf", "r", encoding="utf-8",
                  errors="surrogateescape") as fh:
            parse_conf(fh.read(), conf)
        _KIT_CONF = conf
    return _KIT_CONF


def derive_kit_prefix() -> str:
    """This kit's install prefix relative to the anchor root — DERIVED, never spelled.

    The recipe below is a command an operator pastes, and this file is COPY-INSTALLED at whatever
    prefix an adopter chose, so a literal `<prefix>/memory-tree` here would render a dead command in
    their tree. AN EMPTY DERIVATION REFUSES (the shipped-surface rule check-install-prefix.sh holds): `render_relocation_recipe` refuses one
    too, and refusing twice costs nothing against rendering `python /migrate_backlog.py`, which
    looks like an instruction and is not one.
    """
    rel = pathlib.Path(__file__).resolve().parent.relative_to(_anchor_root()).as_posix()
    if not rel or rel == ".":
        raise RuntimeError(
            "this kit resolves to no prefix under its own anchor root, so the relocation recipe "
            "would name a command that cannot run")
    return rel


def render_refusal_recipe() -> list:
    """The relocation recipe's lines, from the view layer's ONE constant, at this install's prefix.

    Rendered where the refusal is RAISED and not where it is printed. A failure here must land in
    `main()`'s fail-closed handler, which writes a conflict; raised from the handler itself it would
    kill the process after nothing had been written, which is the silent-take-ours shape again.
    """
    return resolve_view_layer().render_relocation_recipe(
        derive_kit_prefix(), read_kit_conf()["MEMORY_ROOT"].strip().strip("/") or "memory")


class ViewShardRefused(RuntimeError):
    """One side is a GENERATED family view and the other an AUTHORED shard. Never auto-resolved.

    Not a postcondition and not a failure of this driver: it is the one pair whose CORRECT merge is
    no merge at all. The rows on the shard side belong in a build's own `BACKLOG.md` and get there
    by relocation, so line-merging them into a rendered table either buries them where nothing
    re-renders them or overwrites an author's work with a render. Carries the recipe it was raised
    with, because rendering it inside the handler would put a raise where nothing has been written.
    """

    def __init__(self, message: str, recipe: list):
        super().__init__(message)
        self.recipe = recipe


class TableConflict(RuntimeError):
    """Both sides moved one manifest key apart; the message names each key."""


class DuplicatedContent(RuntimeError):
    """A duplicate postcondition refused the result. Raised, never printed-and-continued."""


class Misfiled(RuntimeError):
    """The placement postcondition refused the result. Raised, never printed-and-continued."""


class RowLoss(RuntimeError):
    """The CONSERVATION postcondition refused the result: a key's row count does not match.

    Not a uniqueness failure. The question is whether the number of lines written for a key equals
    the number the row plane resolved it to — in BOTH directions, so a loss and a duplication are
    the same refusal seen from two sides.
    """


class StructureDrift(RuntimeError):
    """The structure plane and the written file disagree, or the reconstruction is unsound.

    Every member is a should-never-fire invariant on the driver's own construction — a sentinel that
    survived into the output, an unterminated interior line, a region shape git cannot have written.
    Raising lands in `main()`'s fail-closed handler, which is the right direction: a whole-file
    conflict the author resolves by hand beats a file whose bytes the driver cannot account for.
    """


# A RECORD is a row. Every governed index writes one record per `- `/`* ` line, and this predicate is
# the whole reason the duplicate postconditions can be strict without redding a legitimate merge: a
# repeated ROW is corruption, a repeated HEADING is two sections that happen to share a name. Both are
# "a line written twice" and nothing at the line level tells them apart, so the population is named
# here instead of guessed there. It is also the ONLY partition predicate — stateless, one line at a
# time, no parser state, because state is where all three rounds of defects lived.
_ROW_RE = re.compile(r"^\s*[-*]\s")
_MANIFEST_NAME = "instructions.toml"
_TABLE_HEADER = "[["
# Deliberately INDEPENDENT of the driver's own anchor grammar, and not imported from it. The keyed
# path already guarantees uniqueness for what `key()` keys; this exists for the population it does
# NOT key. Keying the postcondition on the same regex as the merge would make it self-consistent and
# blind: an id the grammar stopped recognising would drop out of BOTH the merge and the check on the
# merge.
#
# THE POPULATION IS RE-GROUNDED, because the one this comment used to name is gone. It said "the
# ratified `…-9b` correction form, which the shared session era's trailing `\b` rejects" — true until
# memory-recall kit 1.1 widened that era to `\d+[a-z]*`, after which `- TOOL-zFix-9b · text` keys
# like any other row. It was also wrong in the other direction the whole time: this pattern demands
# `<FAMILY>-<slug>-<digits>` and so is NARROWER than the anchor grammar for both flat eras
# (`ARCH-001`, `ABL-d119` match there and not here). Neither error emptied it. Measured under the
# widened grammar, the live population is a ROW-SHAPED LINE CARRYING AN ID AND NO ANCHOR SEPARATOR:
# every anchor pattern requires `[-—:·]` or `[·|]` after the id, this pattern requires nothing, so
# `- TOOL-zFix-9b carries an id but no anchor separator` is invisible to `key()` and visible here.
# That difference is structural rather than lexical, which is why it is the one worth standing on: an
# era can widen again, and a separator cannot be granted by widening one. `merge-rows.test.sh` case
# 0d asserts both halves live before any arm leans on them.
_ID_RE = None


def read_id_re():
    """`_ID_RE`, a row-leading id whose slug is the anchor root's slug grammar's (TOOL-dTotalRecall-5
    S7), bound at first use beside the anchor grammar and through the same deferred sibling import,
    so a broken grammar raises where `anchors()` raises and becomes a conflict."""
    global _ID_RE
    if _ID_RE is None:
        anchors()
        import id_grammar as EX  # noqa: PLC0415 — deliberately deferred; see `anchors`
        slug = EX.derive_slug_grammar(str(_anchor_root())).slug_class
        _ID_RE = re.compile(r"\b[A-Z]+-(?:" + slug + r")-[0-9]+[a-z]*\b")
    return _ID_RE
# A marker line is INVENTED by the merge, so it has no input count to be measured against, and the
# same three markers legitimately repeat once per conflicting region. `|||||||` is written under
# diff3 style, which `text_merge` now overrides at the call site — it is still recognised here
# because recognising a shape the driver refuses to request costs nothing and mis-reading one is how
# a base section leaks into the ours side.
_OPEN, _CLOSE, _SEP, _BASE = "<<<<<<<", ">>>>>>>", "=======", "|||||||"
_MARKER_RE = re.compile(r"^(?:<<<<<<<|>>>>>>>|=======|\|\|\|\|\|\|\|)")
_HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s")
# The token delimiter. Fail-closed in both directions: no INPUT line may contain it (so tokenization
# is unambiguous) and no OUTPUT line may (so a reconstruction bug is caught before it reaches the
# worktree).
_SENT = "\x01"


def settled(lines: list[str]) -> list[str]:
    """`lines` with every conflict region dropped — the part of the file an author reads as decided.

    The postconditions below run on THIS, never on the raw output, and they run on every verdict. The
    first cut ran them only when the verdict was clean, reasoning that a conflict hunk repeats context
    from both sides by construction. True, and it argues for excising the REGIONS, not for switching
    the check off: one unrelated both-sides row edit anywhere in the file turned the detector off for
    the whole file, and the duplicate was then written OUTSIDE the markers — reproduced. An author
    resolves the marked hunks and commits everything else unread, so rc 1 hides a duplicate exactly as
    well as rc 0 does.
    """
    out, inside = [], False
    for ln in lines:
        s = ln.lstrip()
        if not inside and s.startswith(_OPEN):
            inside = True
            continue
        if inside:
            if s.startswith(_CLOSE):
                inside = False
            continue
        out.append(ln)
    return out


def census(lines: list[str], plane=None) -> dict[str, int]:
    """How many times each ROW-SHAPED line occurs, keyed on the stripped text.

    Stripped because the question is about content, not endings: this driver's whole newline contract
    exists so a CRLF region survives as CRLF, and a census that compared raw bytes would answer "not
    a duplicate" for the same line arriving from a CRLF side and an LF side — or for one side's copy
    of a row landing as the file's final line with no terminator, which is the reachable shape.
    `plane` is the `(predicate, key)` pair `merge` selected; None is the generic bullet plane.
    """
    is_row = (plane or GENERIC_PLANE)[0]
    out: dict[str, int] = {}
    for ln in lines:
        if not is_row(ln):
            continue
        s = ln.strip()
        if s:
            out[s] = out.get(s, 0) + 1
    return out


def row_ids(lines: list[str]) -> dict[str, int]:
    """How many rows LEAD with each id — the record-level census the line-level one cannot do."""
    out: dict[str, int] = {}
    for ln in lines:
        if not _ROW_RE.match(ln):
            continue
        m = read_id_re().search(ln)
        if m:
            out[m.group(0)] = out.get(m.group(0), 0) + 1
    return out


# `%P` NAMES A PER-BUILD BACKLOG when it matches this, and the census keys by row class there. The
# pattern is deliberately unanchored at the front: git hands the driver a repo-relative path, but a
# scratch fixture and an adopter's memory root both put a different number of segments in front of
# `builds/`, and the segment that decides is the FOLDER the file sits in.
_BUILD_BACKLOG_RE = re.compile(r"(?:^|/)builds/[^/]+/BACKLOG\.md$")


def check_build_backlog(path: str | None) -> bool:
    """Does `%P` name a `builds/<slug>/BACKLOG.md`? Absent `%P` answers False and keeps the generic
    census, which is the honest disposition: a driver called with three blobs and no path cannot
    know which grammar the file follows, and guessing one from the content would key the check on
    the same grammar it is checking."""
    if not path:
        return False
    return bool(_BUILD_BACKLOG_RE.search(path.replace("\\", "/")))


def measure_row_classes(lines: list[str]) -> dict[str, int]:
    """How many rows carry each record key, by the kit's ONE row classifier.

    THE REPLACEMENT FOR `row_ids` OVER A `BACKLOG.md`, and the reason is the grammar rather than a
    preference. There, every row about one ask leads with that ask's id — the ask itself, its SEV
    row, a status row naming it — so `row_ids` counts a SEV row added on one branch and a KEEP added
    on another as one id written three times against two, and the whole file conflicts on a pair a
    filer and a triager produce on ordinary work. Keying by (class, target) drops that false contest
    and keeps the real one: two status rows for one target are still one key twice.

    A provenance row keys on its target AND its sha, because two RELOCATED rows for one target from
    two different merges are two records and not a duplicate.

    A row the classifier cannot place falls back to the generic first-id key — that is the very
    population the id half was written for — and the namespaces are prefixed so the two cannot
    collide. The families come from the grammar `anchors()` already resolved, never from a second
    reading of the same declaration.
    """
    bk = resolve_view_layer()
    _, g = anchors()
    grammar = bk.build_grammar(g.families)
    out: dict[str, int] = {}
    for ln in lines:
        if not _ROW_RE.match(ln):
            continue
        row = bk.extract_row(ln.strip(), grammar)
        if row is None or row.cls == "unknown" or not row.target:
            m = read_id_re().search(ln)
            if m:
                out["id:" + m.group(0)] = out.get("id:" + m.group(0), 0) + 1
            continue
        k = (f"provenance:{row.target}:{row.value}" if row.cls == "provenance"
             else f"{row.cls}:{row.target}")
        out[k] = out.get(k, 0) + 1
    return out


def _over(merged: dict[str, int], inputs: list[dict[str, int]]) -> list[tuple]:
    """Everything written more often than the most any ONE input carried it.

    The cap is a MAXIMUM over the inputs rather than a sum: an index that legitimately repeats a
    placeholder twice at base must still be allowed to carry it twice, while two sides that each
    carry a line once may not become two. (A sum would pass the exact shape this exists to refuse.)
    """
    cap: dict[str, int] = {}
    for side in inputs:
        for s, n in side.items():
            if n > cap.get(s, 0):
                cap[s] = n
    return sorted((s, n, cap.get(s, 0)) for s, n in merged.items() if n > 1 and n > cap.get(s, 0))


def no_new_duplicates(merged: list[str], *inputs: list[str], ids=row_ids, plane=None) -> None:
    """Refuse to write a row, or a record key, more times than the most any ONE input carried it.

    The backstop for everything the anchor grammar cannot key. The row plane guarantees conservation
    for every key; this is the check that the KEYS themselves did not launder a duplicate — two
    nodes minting the same unkeyable row in different regions produce two distinct `raw:` keys with
    identical text, and nothing in the row plane can see that they are the same record.

    TWO HALVES, because the line half alone is blind to a re-worded duplicate. Two nodes each minting
    the same unkeyable id with different prose produce two DIFFERENT lines, so the line census sees
    each once, the cap holds, and the id lands twice in an append-only record at exit 0 — measured.
    So the same rule is lifted from line to record. The population is named at `_ID_RE`: a row-shaped
    line carrying an id and no anchor separator.

    `ids` IS THE RECORD KEYING AND IT IS A PARAMETER, decided by the caller from `%P` rather than
    sniffed from the content: `row_ids` for the id-anchored indexes, `measure_row_classes` for a
    per-build `BACKLOG.md`, whose grammar puts one ask's id at the head of every row about it. The
    line half is unchanged by either, because a line is a line in both grammars. A ledger's row plane
    reaches the line half through `plane`, and its key census through `ids` (TOOL-dWitnessedBar-13).
    """
    clean = settled(merged)
    sides = [settled(side) for side in inputs]
    over = _over(census(clean, plane), [census(s, plane) for s in sides])
    if over:
        s, n, was = over[0]
        raise DuplicatedContent(
            f"{len(over)} row line(s) would be written more often than any single input carries "
            f"them, e.g. {s[:72]!r} x{n} against x{was}"
        )
    over = _over(ids(clean), [ids(s) for s in sides])
    if over:
        s, n, was = over[0]
        raise DuplicatedContent(
            f"{len(over)} record key(s) would lead more rows than in any single input, e.g. "
            f"{s!r} x{n} against x{was} — the same record written on two nodes in two wordings"
        )


def sections(lines: list[str]) -> dict[str, str]:
    """id -> the `#` heading it sits under, over a WHOLE file (preamble included).

    Whole file on purpose: `memory/DECISIONS.md` opens `## PLAY — playbook` BEFORE its first anchored
    row, so a scan scoped to the rows would report `None` for every PLAY row and see no misfiling
    when one moved out.
    """
    out: dict[str, str] = {}
    cur = ""
    for ln in lines:
        if _HEADING_RE.match(ln):
            cur = ln.strip()
            continue
        k = key(ln)
        if k is not None and k not in out:
            out[k] = cur
    return out


def _unmarked(lines: list[str]) -> list[str]:
    """`lines` with the MARKER lines dropped and every content line kept.

    The placement view, and deliberately not `settled()`. Excision is right for the duplicate
    question — a conflict hunk repeats content from both sides by construction — and WRONG for the
    section question, because a hunk's headings still bound the sections around it. Measured: two
    nodes renaming the same heading differently puts that heading inside a region, `settled()` drops
    both versions, and every row below it reads as having moved to whatever heading precedes the
    region. `no_misfiled_rows` then refuses a correct, scoped, one-hunk conflict and `main()`'s
    fail-closed handler converts it into a whole-file marker sandwich — the ergonomics complaint,
    manufactured by the check rather than found by it.
    """
    return [ln for ln in lines if not _MARKER_RE.match(ln.lstrip())]


def no_misfiled_rows(merged: list[str], *inputs: list[str]) -> None:
    """Refuse to file a row under a heading no input filed it under.

    A BACKSTOP now rather than the primary mechanism. Placement no longer comes from a splice this
    driver computes; it comes from git's own diff of the skeleton, and rule 3 only ever concatenates
    within a region whose context lines both sides share. So misfiling is structurally unreachable —
    which is an argument for keeping the check cheap, not for deleting it. It is the one
    postcondition that has already caught real damage (a `PLAY` decision auto-committed under
    `## KICK`; a row filed under `## closed` because ours relocated the neighbour it arrived behind)
    and it costs a single pass.

    "An input that carries it", not "%A", deliberately: a row whose section is unchanged on both
    sides has one answer, and a row only one side carries has exactly one input to answer for it.
    """
    clean = sections(_unmarked(merged))
    per_side = [sections(side) for side in inputs]
    bad = []
    for k, sect in sorted(clean.items()):
        was = [s[k] for s in per_side if k in s]
        if was and sect not in was:
            bad.append((k, sect, sorted(set(was))))
    if not bad:
        return
    k, sect, was = bad[0]
    raise Misfiled(
        f"{len(bad)} row(s) would be filed under a heading no input filed them under, e.g. {k!r} "
        f"under {sect[:48]!r} against {[w[:48] for w in was]}"
    )


def text_merge(o: list[str], a: list[str], b: list[str]) -> tuple[list[str], bool]:
    """Ordinary three-way text merge, via `git merge-file`. The single call site, for the skeleton.

    THE CONFLICT STYLE IS PINNED, and that is the one contract change this redesign makes to a
    retained function. `git merge-file` honours the invoking repo's `merge.conflictStyle`, and git
    runs a merge driver from the top of the worktree, so a node that set `diff3` or `zdiff3` gets a
    third `||||||| base` section here. Reconciliation rules 3 and 4 are defined over an ours side and
    a theirs side; under three sections rule 3 evaporates and every auto-resolve this unit exists for
    vanishes on that node only — the same driver answering two ways on identical blobs. `-c` wins
    over a configured value (measured, git 2.54), so the region shape reaching the rules cannot be
    changed by an adopter's config. The cost is that the driver's own conflict output carries no base
    section even where the adopter asked for one.
    """
    if a == b:
        return a, False
    if o == a:
        return b, False
    if o == b:
        return a, False
    import tempfile  # noqa: PLC0415 — deferred with the sys.path.append above in mind
    with tempfile.TemporaryDirectory() as td:
        p = pathlib.Path(td)
        for name, data in (("o", o), ("a", a), ("b", b)):
            # `newline=""` — site 2 of the newline contract. Without it Python translates every "\n"
            # in the joined text to the platform separator on write, and a CRLF region round-trips as
            # CRCRLF.
            (p / name).write_text("".join(data), encoding="utf-8", errors="surrogateescape",
                                  newline="")
        # -L labels the markers `ours`/`base`/`theirs`. Without them git labels a conflict with the
        # temp FILENAMES, so a real conflict reads `<<<<<<< C:\\Users\\…\\tmpqm5j4r78\\a` — an
        # absolute scratch path in the file the author now has to resolve by hand.
        # THE LABELS CARRY THE SENTINEL, and that is the only way to tell git's markers from the
        # input's. A governed index can already contain a committed, unresolved conflict block —
        # this build's own risk section records two merges auto-committed before anyone looked — and
        # those `<<<<<<<` lines are STRUCTURE that rule 1 passes through byte for byte. Matching on
        # the marker TEXT made the reconciliation read that block as a region IT had produced:
        # measured, rule 3 concatenated it, erased all three marker lines, and silently accepted
        # both disputed wordings into an append-only record at rc 0 with a `clean` audit line, where
        # `git merge-file` preserves them. No input line can contain the sentinel — that is refused
        # up front — so a sentinel-labelled marker is git's by construction. The labels are rewritten
        # to plain `ours`/`theirs` before anything is written out.
        r = subprocess.run(["git", "-c", "merge.conflictStyle=merge", "merge-file", "-p",
                            "-L", _SENT + "ours", "-L", _SENT + "base", "-L", _SENT + "theirs",
                            str(p / "a"), str(p / "o"), str(p / "b")],
                           capture_output=True)
        # SITE 3 of the newline contract, and the one upstream does not solve: it passes
        # `text=True`, which is universal-newline mode, so a CRLF region comes back as LF and the
        # careful `newline=""` two lines up is undone. Capture BYTES and decode by hand instead —
        # this repo's nodes run `core.autocrlf=true` and the governed indexes are CRLF in the
        # worktree, which is exactly the format git hands a merge driver.
        return _lines(r.stdout.decode("utf-8", "surrogateescape")), r.returncode != 0


# --------------------------------------------------------------------------------------------
# The skeleton
# --------------------------------------------------------------------------------------------

# WHAT A LINE IS, declared ONCE. `str.splitlines()` also breaks on VT, FF, FS, GS, RS, NEL, U+2028
# and U+2029 — eight characters `_split_term` does not recognise as terminators, and neither does
# git. Splitting with one rule and terminating with another makes the two halves of the newline
# contract disagree about what a line is: measured, a file carrying a U+2028 soft break (the
# ordinary Word/macOS paste) failed its OWN IDENTITY MERGE and the fail-closed body then wrote the
# line back split in two by a `\n` that was never in the input, where `git merge-file` returns it
# byte for byte at rc 0. So the split is defined here, over exactly the three terminators the rest
# of this file honours, and `str.splitlines` is used nowhere.
_LINE_RE = re.compile(r"[^\r\n]*(?:\r\n|[\r\n])|[^\r\n]+")


def _lines(text: str) -> list[str]:
    """`text` split into lines with terminators kept, on `\r\n` / `\n` / `\r` and nothing else."""
    return _LINE_RE.findall(text)


def _split_term(line: str) -> tuple[str, str]:
    """(body, terminator). The empty terminator of an unterminated final line is a real answer."""
    for t in ("\r\n", "\n", "\r"):
        if line.endswith(t):
            return line[:-len(t)], t
    return line, ""


def _dominant(*sides: list[str]) -> str:
    """The file's dominant line terminator — site 6. LF when nothing is terminated, or on a tie.

    `%A` decides whenever it can, and the later sides are a FALLBACK rather than a vote: a merge
    where ours emptied the file, or where ours is a single unterminated line, has no terminator
    evidence in `%A` at all, and defaulting to LF there writes LF markers into an all-CRLF file —
    which is the exact asymmetry site 6 exists to remove. Measured on the fail-closed path with
    `%A` empty and `%O`/`%B` CRLF: three LF marker lines in a file whose every other line ends CRLF.
    A side that carries terminators is never overridden by a later one, so this cannot change any
    verdict where `%A` had an answer.
    """
    for lines in sides:
        n = {"\r\n": 0, "\n": 0, "\r": 0}
        for ln in lines:
            t = _split_term(ln)[1]
            if t:
                n[t] += 1
        top = max(n.values())
        if top == 0:
            continue
        winners = [t for t, c in n.items() if c == top]
        if len(winners) == 1:
            return winners[0]
        return "\n"
    return "\n"


def _row_key(line: str) -> str:
    """The row plane's key for a row-shaped line: its id when the grammar keys it, else a digest.

    The digest drops the TERMINATOR and any trailing whitespace, which is what makes line form
    unable to smuggle a duplicate past the plane: a final copy with no newline and an interior copy
    with one hash the same. It KEEPS LEADING WHITESPACE, and that is the correction to an earlier
    `line.strip()`: indentation is nesting, nesting is content, and `- notes` and `  - notes` are
    two different records in markdown. Collapsing them to one key made the row plane resolve two
    distinct lines as one, and rule 4 then substituted one side's body for the other's — measured,
    a line carried identically by all three inputs and touched by nobody was DESTROYED while
    another was written twice, at rc 1, with the loss OUTSIDE the marked hunk where the author
    resolving the conflict has no signal.

    `row:`/`raw:` prefixes keep the two namespaces from colliding and make the audit line's
    keyed/hashed split derivable from the keys themselves.
    """
    k = key(line)
    if k is not None:
        return "row:" + k
    body = _split_term(line)[0].rstrip()
    return "raw:" + hashlib.sha1(body.encode("utf-8", "surrogateescape")).hexdigest()[:16]


# THE ROW PLANE `merge` SELECTS ONCE AND PASSES TO EVERY READER OF ROWS: a predicate naming which lines
# are rows and a key for each (TOOL-dWitnessedBar-13 S6). The generic plane is the bullet test and
# `_row_key`, and every reader's default, so every non-ledger merge runs as it did before the ledger
# class arrived; `build_ledger_plane` is the other one.
GENERIC_PLANE = (_ROW_RE.match, _row_key)


def build_ledger_plane(arity: int) -> tuple:
    """A ledger's row plane: every line neither blank nor `#` is a row, keyed by its first `arity` TAB
    fields, `arity` read from the header the factory rendered."""
    def check_row(line: str) -> bool:
        return bool(line.strip()) and not line.lstrip().startswith("#")

    def derive_key(line: str) -> str:
        return "row:" + "\t".join(f.strip() for f in _split_term(line)[0].split("\t")[:arity])
    return check_row, derive_key


def measure_ledger_keys(lines: list[str], plane: tuple) -> dict[str, int]:
    """How many rows carry each ledger key — the `ids` census `no_new_duplicates` takes for a ledger, as
    `measure_row_classes` is for a per-build backlog."""
    is_row, row_key = plane
    out: dict[str, int] = {}
    for ln in lines:
        if is_row(ln):
            k = row_key(ln)
            out[k] = out.get(k, 0) + 1
    return out


def check_ledger(path: str | None, lines: list) -> bool:
    """Are the sides, `lines` in `%O`, `%A`, `%B` order, a ledger opening with its rendered header? The
    home is declared rather than path-shaped, so the header the factory wrote decides, never `path`;
    `%A` and `%B` both carry it, and `%O` carries it too or carries none, empty or a legacy grammar, as
    a home both sides seeded or converted from one base has none (TOOL-dWitnessedBar-51 S31). Either
    side with no header keeps the generic plane. Headers that disagree raise `StructureDrift`: a merge
    cannot choose between two registrations."""
    ll = resolve_ledger_factory()
    heads = []
    for n, side in enumerate(lines):
        head = _split_term(side[0])[0] if side else ""
        try:
            ll.parse_header(head)
        except ValueError:
            if n == 0:
                continue
            return False
        heads.append(head.strip())
    if len(set(heads)) > 1:
        raise StructureDrift(f"{path or 'the merged path'}: the three ledger headers disagree "
                             f"({' | '.join(heads)}), so no one registration describes the merge")
    return True


def _token_of(body: str) -> str | None:
    """The key a token line names, or None when the line is structure."""
    if len(body) > 2 and body.startswith(_SENT) and body.endswith(_SENT):
        return body[1:-1]
    return None


def skeleton(lines: list[str], plane=None) -> tuple[list[str], dict[str, list[str]]]:
    """(the line list with every ROW replaced by its token, key -> the BODIES of its row lines).

    Bodies and not lines: the terminator a row carried in its source blob is used HERE, on the
    token, and nowhere else. On the way back a substituted row takes the terminator of the TOKEN's
    position in the merged skeleton (site 7), so carrying the source terminator any further is what
    fuses two records onto one line when the merge relocates a formerly-final row. `plane` is the
    `(predicate, key)` pair `merge` selected; None is the generic bullet plane.
    """
    is_row, row_key = plane or GENERIC_PLANE
    skel: list[str] = []
    rows: dict[str, list[str]] = {}
    for ln in lines:
        body, term = _split_term(ln)
        if not is_row(ln):
            skel.append(ln)
            continue
        k = row_key(ln)
        rows.setdefault(k, []).append(body)
        skel.append(_SENT + k + _SENT + term)
    return skel, rows


# --------------------------------------------------------------------------------------------
# The row plane
# --------------------------------------------------------------------------------------------

def _quote(entries: list[tuple]) -> str:
    """The row TEXT behind a key, for a refusal message.

    A `raw:` key is a digest, so a refusal that names only the key tells an author nothing about
    which line the driver refused over — and every one of these refusals lands in front of a human
    resolving a merge by hand. The keyed half is legible on its own and quoted the same way, because
    two message shapes for one failure is a worse cost than one redundant id.
    """
    for kind, payload in entries:
        if kind == "row":
            return repr(payload.strip()[:72])
    return "a conflict block"


def _conflict(ours: list[str] | None, theirs: list[str] | None) -> tuple:
    """A marker block, as BODIES. Site 6 attaches the dominant terminator at emit time."""
    open_ln = _OPEN + " ours" + ("" if ours is not None else " (deleted)")
    close_ln = _CLOSE + " theirs" + ("" if theirs is not None else " (deleted)")
    return ("conflict", [open_ln] + list(ours or []) + [_SEP] + list(theirs or []) + [close_ln])


# THE RECONCILE RULE OF EACH LEDGER DIRECTION (TOOL-dSummedRow-1), keyed by the factory's `DIRECTIONS`
# and spelled nowhere else. `compare_counts` reds both a rise and a fall on every direction but
# `ceiling`, so a `shrink-only`, `declared-set` or `append-only` row is an exact pin of a measured
# population: two branches moving one add their deltas, and picking a side loses the other's. An
# `append-only` row records history, and a count both branches moved has no sum anything states. A
# `ceiling` row is a cap: the lower one is the cap both branches satisfy, and a raise is a decision
# neither branch can make for the other. A direction this table lacks is no default: `merge` fails
# closed on it.
RECONCILE_RULES = {
    "shrink-only": "sum",
    "declared-set": "sum",
    "ceiling": "lower",
    "append-only": "conflict",
}


def read_row_count(bodies: list[str], arity: int) -> int | None:
    """The count a ledger side holds for one key: the field after its `arity` key fields, when the side is
    exactly one row and that field is all ASCII digits, else None."""
    if len(bodies) != 1:
        return None
    fields = bodies[0].split("\t")
    c = fields[arity].strip() if len(fields) > arity else ""
    return int(c) if c.isascii() and c.isdigit() else None


def _resolve_lower_count(a: list[str], b: list[str], arity: int) -> list[str] | None:
    """The `lower` rule's comparison for a key both sides changed: the side with the lower count, its sha
    and disposition with it, or None where the counts tie or either side is not one row with a count."""
    def read_count(bodies):
        return read_row_count(bodies, arity)
    ca, cb = read_count(a), read_count(b)
    if ca is None or cb is None or ca == cb:
        return None
    return a if ca < cb else b


def resolve_ledger_row(o: list[str] | None, a: list[str], b: list[str], *, arity: int,
                       rule: str | None) -> list[tuple]:
    """Settle one ledger key both sides changed, differently, by its direction's reconcile rule: the key's
    entries, one row, none, or one conflict block.

    `o` is the key's `%O` bodies, None where `%O` lacks the key. `sum` writes `a + b - o` into the body
    of the side whose count moved the way the net change did (the higher when it rose, the lower when it
    fell, `%A` on equal counts) and writes no row at zero, since the factory refuses a count below 1 and
    an absent key is how a ledger spells a drained population; a net change of zero, a negative sum, a
    key absent from `%O` or an unreadable count conflicts. `lower` keeps the lower count with its
    fields where neither side rose above `%O`, a key both added included; a raise, equal counts or an
    unreadable count conflicts. `conflict`, and any rule this function does not know, conflicts.
    """
    ca, cb = read_row_count(a, arity), read_row_count(b, arity)
    co = read_row_count(o, arity) if o is not None else None
    if rule == "sum":
        if o is None or ca is None or cb is None or co is None:
            return [_conflict(a, b)]
        s = ca + cb - co
        if s < 0 or s == co:
            return [_conflict(a, b)]
        if s == 0:
            return []
        side = a if ca == cb else (a if ca > cb else b) if s > co else (a if ca < cb else b)
        fields = side[0].split("\t")
        fields[arity] = str(s)
        return [("row", "\t".join(fields))]
    if rule == "lower":
        if o is not None and (co is None or ca is None or cb is None or ca > co or cb > co):
            return [_conflict(a, b)]
        lower = _resolve_lower_count(a, b, arity)
        return [("row", body) for body in lower] if lower else [_conflict(a, b)]
    return [_conflict(a, b)]


def resolve_rows(O: dict, A: dict, B: dict, *, ledger_arity: int | None = None,
                 ledger_rule: str | None = None) -> dict[str, list[tuple]]:
    """key -> the LIST of entries it resolves to. An entry is one row body, or one marker block.

    A pure per-key decision with NO ordering — ordering is the skeleton's job. `key -> LIST` and
    never `key -> line`: a file may legitimately carry the same row-shaped line twice, and collapsing
    those made it fail its own identity merge.

    The resolved list is the branch's own list, which on every branch where both sides keep the
    content is `max(len(A[k]), len(B[k]))`. It is deliberately NOT forced to that maximum on the
    branch where one side is unchanged and the other REMOVED a copy of a repeated row: forcing the
    max there resurrects a deletion the author made.

    THE DELETE COMPARISON IS THE ROW LINE ALONE, and that is correct rather than a relapse. The
    defect that forced a lead-in-plus-anchor comparison was that a side which filed content ABOVE a
    deleted row read as untouched and its content was discarded. In this design there is no lead-in:
    adjacent structure lines are on the other plane and merged by git, and an adjacent ROW is a
    separate key with its own decision. The concept the repair repaired no longer exists.

    A `raw:` key cannot be "in both sides with different text", because different text is a different
    key. Editing an unkeyable row therefore reads as a delete of the old key plus an add of the new
    one — right in the one-sided case, and keeping BOTH wordings in the both-sides case. That last
    outcome is deliberate and guarded: if the row carries an id, `no_new_duplicates`' id half refuses
    it; if it carries none, it is a note and not a record, and keeping both is what an append-only
    record does.

    THE LEDGER RULE, under `ledger_arity` (TOOL-dWitnessedBar-13 S6): drained beats carried, which the
    one-sided delete branch already honours, and a key one side took out and the other changed stays a
    conflict region (TOOL-dWitnessedBar-51 S31). A key both sides changed differently, or both ADDED
    differently, goes to `resolve_ledger_row` under `ledger_rule`, the reconcile rule `RECONCILE_RULES`
    maps the header's direction to (TOOL-dSummedRow-1): `sum` adds the two deltas, `lower` keeps the
    lower cap, `conflict` conflicts. One-sided and identical changes merge as on the generic plane.
    """
    resolved: dict[str, list[tuple]] = {}
    order = list(O) + [k for k in A if k not in O] + [k for k in B if k not in O and k not in A]
    rows = lambda bodies: [("row", b) for b in bodies]  # noqa: E731 — one expression, used thrice
    for k in order:
        in_o, in_a, in_b = k in O, k in A, k in B
        if in_a and in_b:
            if A[k] == B[k]:
                entries = rows(A[k])
            elif ledger_arity is not None and (not in_o or (O[k] != A[k] and O[k] != B[k])):
                # a ledger key both sides changed or added, differently: its direction's rule decides
                entries = resolve_ledger_row(O.get(k), A[k], B[k], arity=ledger_arity, rule=ledger_rule)
            elif not in_o:
                entries = [_conflict(A[k], B[k])]     # both minted it, differently
            elif O[k] == A[k]:
                entries = rows(B[k])                  # only theirs changed it
            elif O[k] == B[k]:
                entries = rows(A[k])                  # only ours changed it
            else:
                entries = [_conflict(A[k], B[k])]     # all three differ
        elif in_a:
            if not in_o:
                entries = rows(A[k])                  # ours added it; theirs never saw it
            elif O[k] == A[k]:
                entries = []                          # theirs deleted what ours left alone — honour
            else:
                # DELETE/MODIFY: ours edited it, theirs deleted it. Silently keeping ours would
                # discard a deliberate delete; silently dropping ours would discard a deliberate
                # edit. Neither is ours to choose.
                entries = [_conflict(A[k], None)]
        elif in_b:
            if not in_o:
                entries = rows(B[k])                  # theirs added it
            elif O[k] == B[k]:
                entries = []                          # ours deleted what theirs left alone — honour
            else:
                entries = [_conflict(None, B[k])]     # the mirror, and the one that lost data
        else:
            entries = []                              # in %O only — both deleted it
        resolved[k] = entries
    return resolved


# --------------------------------------------------------------------------------------------
# Reconciliation
# --------------------------------------------------------------------------------------------

def _parse_region(block: list[str]) -> dict:
    """Split one conflict region into its sections. Raises when the shape is not one git writes."""
    open_ln, close_ln = block[0], block[-1]
    body = block[1:-1]
    sep = base_mark = None
    for i, ln in enumerate(body):
        s = ln.lstrip()
        if base_mark is None and s.startswith(_BASE):
            base_mark = i
        if s.startswith(_SEP):
            sep = i
            break
    if sep is None:
        raise StructureDrift("a conflict region carries no '=======' separator — "
                             "the merged skeleton is not a shape git merge-file writes")
    if base_mark is None:
        return {"open": open_ln, "ours": body[:sep], "basemark": None, "base": [],
                "sep": body[sep], "theirs": body[sep + 1:], "close": close_ln}
    return {"open": open_ln, "ours": body[:base_mark], "basemark": body[base_mark],
            "base": body[base_mark + 1:sep], "sep": body[sep], "theirs": body[sep + 1:],
            "close": close_ln}


def _is_git_open(line: str) -> bool:
    """Did GIT write this marker in this merge, or did it arrive in the input?"""
    return line.lstrip().startswith(_OPEN + " " + _SENT)


def _region_end(skel: list[str], i: int) -> int:
    for j in range(i + 1, len(skel)):
        if skel[j].lstrip().startswith(_CLOSE + " " + _SENT):
            return j
    raise StructureDrift("a conflict region in the merged skeleton is never closed")


def _token_only(sec: dict) -> bool:
    """Rule 3's predicate. An empty side counts as token-only; a base section never does."""
    if sec["basemark"] is not None:
        return False
    return all(_token_of(_split_term(ln)[0]) is not None
               for ln in sec["ours"] + sec["theirs"])


def reconcile(skel: list[str], resolved: dict, O: dict, A: dict, B: dict, term: str) -> tuple:
    """Walk the merged skeleton and apply the four rules. Returns (lines, facts)."""
    out: list[str] = []
    cursor: dict[str, int] = {}
    conflict_done: set[str] = set()
    # How many of each key's rows land in SETTLED text — i.e. outside every marker
    # pair. This is what conservation compares the written bytes against, and it is
    # exact where the old `region_keys` blanket exclusion was blind: a key with one
    # token inside a rule-4 region and another outside it was excused ENTIRELY, so a
    # row destroyed at the outside occurrence was invisible to every check.
    emitted: dict[str, int] = {}
    region_keys: set[str] = set()
    outside_keys: set[str] = set()
    moved_vs_deleted: set[str] = set()
    n_regions = 0

    def take(k: str, t: str, in_region: bool = False) -> list[str]:
        """Rule 2. One token occurrence consumes one entry of `resolved[k]`."""
        outside_keys.add(k)
        entries = resolved.get(k)
        if entries is None:
            raise RowLoss(f"the merged skeleton carries a token for {k!r} that the row plane never "
                          f"resolved — a row would be written that no input carries")
        if not entries:
            # A DELETE THE ROW PLANE HONOURED — but the row plane is POSITION-BLIND, and that is
            # where it needs the other plane's help.
            #
            # Inside a rule-3 region the drop is right and is what turns "a delete abutting new
            # content" from git's refusal into an auto-resolve: the delete is honoured AND whatever
            # the other side filed beside it survives, because that content is a separate key with
            # its own decision.
            #
            # OUTSIDE a region it is wrong, and this is TOOL-aMendedLedger-9. The delete branch
            # compares the key's row BODIES, which a RELOCATION does not change, so a side that
            # deliberately moved a record read as having left it alone and the other side's delete
            # was honoured — measured on the flat backlog shape and confirmed through a real
            # `git merge`: auto-committed, `1 deletion(-)`, no markers, where `git merge-file` keeps
            # the row at rc 0. The skeleton is exactly where position lives, and git has already
            # ruled on it: a surviving token for a key the row plane deleted can only mean the side
            # that kept it MOVED it, because a side that left a row alone contributes no token git
            # would place anywhere new.
            #
            # So the two planes DISAGREE, and neither answer is the driver's to pick silently.
            # Honouring the delete discards a deliberate relocation; honouring the move discards a
            # deliberate delete. That is delete/modify by another name — §4 carve-out 3 already
            # rules that "neither the edit nor the delete is the driver's to discard" — so it takes
            # the same answer: a scoped conflict on that key, naming both. It is the one shape in
            # this suite where the driver conflicts and git resolves, and it is counted by name.
            if in_region:
                return []
            # A KEY BOTH SIDES CARRY AND THE ROW PLANE RESOLVED TO NONE is no delete at all: only a
            # ledger's reconcile rule settles such a key so, a summed drain (TOOL-dSummedRow-1), and
            # neither side moved or deleted it, so there is nothing to arbitrate and no row to write.
            if k in A and k in B:
                return []
            surviving = A.get(k) or B.get(k)
            if not surviving:
                return []                              # both sides deleted it; nothing to arbitrate
            if k in moved_vs_deleted:
                raise RowLoss(
                    f"key {k!r}: a row one side MOVED and the other DELETED has more than one "
                    f"surviving token, so the conflict cannot be placed — {_quote([('row', surviving[0])])}")
            moved_vs_deleted.add(k)
            conflict_done.add(k)
            ours = surviving if k in A else None
            theirs = None if k in A else surviving
            block = _conflict(ours, theirs)[1]
            rt = t or term
            return [b + (term if _MARKER_RE.match(b) else rt) for b in block]
        i = cursor.get(k, 0)
        if i >= len(entries):
            # NO SHORT-CIRCUIT FOR A CONFLICTED KEY, and the absence is deliberate. Letting a marker
            # block "speak for every occurrence" and emitting nothing for the later ones reads as a
            # tidy way to avoid a refusal; measured, it RELOCATES content across a section boundary.
            # One key carried in two `## FAMILY` sections and edited on both sides collapsed into a
            # single block under the FIRST heading and left the second section empty, at rc 1, where
            # `git merge-file` emits two scoped conflicts in place. Whichever side the author then
            # picks, the record has permanently left the section it was filed under. Refusing is
            # loud, lossless, and the only answer the driver is entitled to give.
            raise RowLoss(
                f"key {k!r}: the merged skeleton carries its token {i + 1} time(s) and the row plane "
                f"resolved it to {len(entries)} — {_quote(entries)} would be written twice or "
                f"invented")
        cursor[k] = i + 1
        kind, payload = entries[i]
        if kind == "row":
            emitted[k] = emitted.get(k, 0) + 1
            return [payload + t]                       # SITE 7: the TOKEN's terminator, not the row's
        conflict_done.add(k)
        # SITE 6 for the MARKERS the driver synthesizes, SITE 7 for the row bodies between them.
        # Applying the dominant terminator to the whole block rewrites the rows' own endings —
        # measured, an LF row inside an otherwise-CRLF file came back CRLF, and the mirror flipped a
        # CRLF row to LF — which is precisely the translation this contract exists to prevent. The
        # token's terminator falls back to the dominant one only when the token is the file's last
        # line and carries none, where an interior block line must still be terminated.
        rt = t or term
        return [b + (term if _MARKER_RE.match(b) else rt) for b in payload]

    # ONE CURSOR PER SIDE, and they are file-wide rather than per-region. Sharing a single cursor
    # across a region's ours/base/theirs sections is a defect, not a simplification: each section
    # indexes a DIFFERENT body dict, so a key present on both sides — the most ordinary rule-4 shape
    # there is, two nodes renaming the same heading while each appends a row — consumed ours' only
    # body on the ours side and then found the cursor past the end on the theirs side. Measured: a
    # `StructureDrift` refusal and a whole-file marker sandwich where `git merge-file` returns a
    # scoped ten-line hunk. Per side, the driver's output is byte-identical to git's.
    #
    # File-wide rather than per-region because a key of multiplicity 2 can appear in two different
    # regions on the same side, and a cursor that restarted per region would substitute the same
    # body twice. It cannot exhaust: every region-slice token on side S is a distinct line of S's
    # own skeleton, and S's skeleton carries exactly `len(S[k])` tokens for k.
    side_seen: dict[int, dict[str, int]] = {}

    def per_side(sec_lines: list[str], side: dict) -> list[str]:
        """Rule 4. A token is replaced by the row from the side of the region it appears on."""
        seen = side_seen.setdefault(id(side), {})
        got: list[str] = []
        for ln in sec_lines:
            body, t = _split_term(ln)
            k = _token_of(body)
            if k is None:
                got.append(ln)
                continue
            region_keys.add(k)
            bodies = side.get(k)
            if bodies is None:
                bodies = O.get(k) or A.get(k) or B.get(k)
            i = seen.get(k, 0)
            if not bodies or i >= len(bodies):
                # Unreachable by the counting argument above. Refusing stays the fail-closed
                # direction if that argument ever stops holding — but note that it converts a
                # SCOPED hunk into a whole-file conflict, so it must stay genuinely unreachable.
                raise StructureDrift(f"key {k!r} appears in a conflict region more often than the "
                                     f"side it is on carries it")
            seen[k] = i + 1
            got.append(bodies[i] + t)
        return got

    i = 0
    while i < len(skel):
        ln = skel[i]
        if _is_git_open(ln):
            j = _region_end(skel, i)
            sec = _parse_region(skel[i:j + 1])
            if _token_only(sec):
                # RULE 3. Positional concatenation: ours in order, then theirs. A theirs-side token
                # is suppressed only when the same key also occurs on OURS' side — ACROSS sides and
                # never within one. The within-side form is set union wearing a rule's clothes, and
                # it deletes a legitimately repeated note out of an append-only record at rc 0.
                ours_keys = {_token_of(_split_term(x)[0]) for x in sec["ours"]}
                for x in sec["ours"]:
                    body, t = _split_term(x)
                    out.extend(take(_token_of(body), t, in_region=True))
                for x in sec["theirs"]:
                    body, t = _split_term(x)
                    k = _token_of(body)
                    if k in ours_keys:
                        continue
                    out.extend(take(k, t, in_region=True))
            else:
                # RULE 4. The moment a structure line is in dispute, the structure is in dispute —
                # and structure is precisely the class git is right about and this driver has been
                # wrong about three times.
                n_regions += 1
                out.append(sec["open"].replace(_SENT, "", 1))
                out.extend(per_side(sec["ours"], A))
                if sec["basemark"] is not None:
                    out.append(sec["basemark"].replace(_SENT, "", 1))
                    out.extend(per_side(sec["base"], O))
                out.append(sec["sep"])
                out.extend(per_side(sec["theirs"], B))
                out.append(sec["close"].replace(_SENT, "", 1))
            i = j + 1
            continue
        body, t = _split_term(ln)
        k = _token_of(body)
        if k is None:
            out.append(ln)                             # RULE 1
        else:
            out.extend(take(k, t))
        i += 1

    # CONSERVATION AT THE CONSTRUCTION LEVEL, the other direction from `take`'s. Every entry the row
    # plane resolved must have been consumed, unless the key lives inside a rule-4 region where
    # `settled()` excises it by design.
    # A KEY MAY NOT BE PLACED BOTH INSIDE A rule-4 REGION AND OUTSIDE ONE. Inside, the region's own
    # sides speak for the key; outside, `resolved` does. Split across both, the two cursors are
    # independent and start at 0, so the outside occurrence writes entry 0 while the region writes a
    # side's body — and entry 1 is never written at all. Measured: a row byte-identical in all three
    # inputs vanished from the file while another was written twice, at rc 1, with the loss OUTSIDE
    # the markers where the author resolving the conflict never looks, and every postcondition
    # silent because the old form excused the whole key. Refusing is loud and lossless.
    split = sorted(region_keys & outside_keys)
    if split:
        raise RowLoss(
            f"{len(split)} key(s) are placed both inside a conflict region and outside one, e.g. "
            f"{split[0]!r} ({_quote(resolved.get(split[0], []))}) — the region and the row plane "
            f"would each write a different one of its rows and the rest would be lost")
    for k, entries in resolved.items():
        if k in region_keys or k in conflict_done:
            continue
        if cursor.get(k, 0) != len(entries):
            raise RowLoss(
                f"key {k!r}: the row plane resolved {len(entries)} row(s) and the merged skeleton "
                f"carries {cursor.get(k, 0)} token(s) — a row would be lost")
    return out, {"regions": n_regions, "conflicts": conflict_done,
                 "region_keys": region_keys, "emitted": emitted}


# --------------------------------------------------------------------------------------------
# The two new postconditions
# --------------------------------------------------------------------------------------------

def no_row_loss(merged: list[str], resolved: dict, facts: dict, plane=None) -> None:
    """CONSERVATION, over the written bytes: each key's row count equals what the plane resolved.

    NOT a uniqueness check, and the distinction is the whole point. "That row appears exactly once"
    is false for a file that legitimately carries the same row-shaped line twice, and asserting it
    that way turns an IDENTITY merge of such a file into a permanent whole-file conflict no author
    can clear — measured.

    NO KEY IS EXCLUDED, and that is the correction to an earlier form which excused every key that
    appeared inside a rule-4 region. A key can appear BOTH inside a region and outside it, and the
    blanket exclusion then hid a real loss at the outside occurrence — measured: a row carried
    identically by all three inputs and edited by neither was destroyed while another was written
    twice, and all five postconditions were silent. So the comparison is against what the
    reconciliation actually EMITTED into settled text, which is zero for a marker block and zero for
    a rule-4 substitution by construction, rather than against `len(resolved[key])` with a list of
    excuses. Rows are counted on the plane `merge` selected (`plane`, None the generic one): on the
    bullet plane a ledger's TAB rows would count as nothing and every ledger merge would refuse.
    """
    is_row, row_key = plane or GENERIC_PLANE
    seen: dict[str, int] = {}
    for ln in settled(merged):
        if not is_row(ln):
            continue
        k = row_key(ln)
        seen[k] = seen.get(k, 0) + 1
    emitted = facts["emitted"]
    bad = []
    for k in sorted(set(seen) | set(emitted)):
        got = seen.get(k, 0)
        want = emitted.get(k, 0)
        if got != want:
            bad.append((k, got, str(want), _quote(resolved.get(k, []))))
    if bad:
        k, got, want, txt = bad[0]
        raise RowLoss(f"{len(bad)} key(s) written a different number of times than the row plane "
                      f"resolved them, e.g. {k!r} ({txt}) written x{got} against {want}")


def structure_identity(merged: list[str], skel: list[str], plane=None) -> None:
    """The output's structure is the merged skeleton's structure, byte for byte, in order.

    MARKERS ARE EXCLUDED ON BOTH SIDES and that word is load-bearing. The skeleton carries git's own
    `<<<<<<< ours` / `=======` / `>>>>>>> theirs`; the output carries the driver's, in different
    places and different numbers. Excluding them on the output side only makes the two lists unequal
    BY CONSTRUCTION on every conflicted merge and on every rule-3 auto-resolve — it would refuse the
    headline case this unit exists for.

    Cheap, total, and it is the assertion that says out loud that structure correctness here is a
    property of CONSTRUCTION rather than of a heuristic. Rows are told from structure on the plane
    `merge` selected (`plane`, None the generic one).
    """
    is_row = (plane or GENERIC_PLANE)[0]
    want = [ln for ln in skel
            if not _MARKER_RE.match(ln.lstrip()) and _token_of(_split_term(ln)[0]) is None]
    got = [ln for ln in merged
           if not _MARKER_RE.match(ln.lstrip()) and not is_row(ln)]
    if want == got:
        return
    for i, (w, g) in enumerate(zip(want, got)):
        if w != g:
            raise StructureDrift(f"structure line {i} of the output is {g!r} where the merged "
                                 f"skeleton has {w!r}")
    raise StructureDrift(f"the output carries {len(got)} structure line(s) where the merged "
                         f"skeleton has {len(want)}")


# --------------------------------------------------------------------------------------------

def check_manifest(path: str | None) -> bool:
    """Whether `%P` names an instruction manifest, a store of array-of-tables entries."""
    return path is not None and path.replace("\\", "/").rsplit("/", 1)[-1] == _MANIFEST_NAME


def read_tables(lines: list[str]) -> tuple[str, dict]:
    """`(preamble, {entry key: chunk})` of one side, an entry key being the array's name with the entry's `tag`, or
    its `key` where it has none. A chunk runs from its header to the next. A column-0 `[[` whose prefix does not
    parse sits inside a value, a multi-line string's line say, since a cut there leaves that value open, so it cuts
    nothing. A chunk that is not one entry, an entry with neither field, a key twice, or a cut that does not rebuild
    `tomllib`'s read of the whole side raises, and the driver fails closed."""
    import tomllib  # noqa: PLC0415 — deferred, as the driver's other imports are; see `anchors()`
    whole = tomllib.loads("".join(lines))
    pieces, start = [], 0
    for cut in [*(i for i, ln in enumerate(lines) if ln.startswith(_TABLE_HEADER)), len(lines)]:
        text = "".join(lines[start:cut])
        try:
            pieces.append((text, tomllib.loads(text)))
        except tomllib.TOMLDecodeError:
            continue
        start = cut
    (preamble, head), *chunks = pieces
    tables, rows = {}, {}
    for text, parsed in chunks:
        name, entries = next(iter(parsed.items()))
        if len(parsed) != 1 or not isinstance(entries, list) or len(entries) != 1:
            raise StructureDrift(f"the chunk {text[:40]!r} is not one array-of-tables entry")
        ident = entries[0].get("tag", entries[0].get("key"))
        if ident is None:
            raise StructureDrift(f"a [[{name}]] entry carries neither a tag nor a key")
        entry = f"{name}.{ident}"
        if entry in tables:
            raise DuplicatedContent(f"{entry} heads two entries of one side")
        tables[entry] = text
        rows.setdefault(name, []).append(entries[0])
    if {**head, **rows} != whole:
        raise StructureDrift("the cut does not reproduce tomllib's read of the whole side")
    return preamble, tables


# PLAY-dOrderedCharter-52: the table class's envelope, one row per reachable `(base, ours, theirs[, agreement])`
# state; a state with no row is a conflict, never a side. The driver's suite enumerates every state.
TABLE_ENVELOPE = {
    ("present", "unchanged", "unchanged"): "base",
    ("present", "changed", "unchanged"): "ours",
    ("present", "unchanged", "changed"): "theirs",
    ("present", "changed", "changed", "same"): "ours",
    ("present", "changed", "changed", "different"): "conflict",
    ("present", "deleted", "unchanged"): "deleted",
    ("present", "deleted", "changed"): "conflict",
    ("present", "changed", "deleted"): "conflict",
    ("present", "unchanged", "deleted"): "deleted",
    ("absent", "added", "absent"): "ours",
    ("absent", "absent", "added"): "theirs",
    ("present", "deleted", "deleted"): "deleted",
    ("absent", "added", "added", "same"): "ours",
    ("absent", "added", "added", "different"): "conflict",
}


def derive_side_state(base: str | None, ours: str | None, theirs: str | None) -> tuple:
    """One key's `TABLE_ENVELOPE` state, None an absent side, line endings folded before any comparison."""
    o, a, b = (t if t is None else t.replace("\r\n", "\n") for t in (base, ours, theirs))
    if o is None:
        sides = tuple("absent" if t is None else "added" for t in (a, b))
    else:
        sides = tuple("deleted" if t is None else "unchanged" if t == o else "changed" for t in (a, b))
    agreement = ("same" if a == b else "different",) if sides in (("changed", "changed"), ("added", "added")) else ()
    return ("absent" if o is None else "present", *sides, *agreement)


def resolve_table(base: str | None, ours: str | None, theirs: str | None) -> tuple[str | None, bool]:
    """One key's three-way from `TABLE_ENVELOPE`, None an absent side: `(its text, whether it conflicts)`. A state
    the mapping does not hold conflicts, so a missed row fails closed."""
    result = TABLE_ENVELOPE.get(derive_side_state(base, ours, theirs), "conflict")
    if result == "conflict":
        return None, True
    return {"base": base, "ours": ours, "theirs": theirs, "deleted": None}[result], False


def resolve_tables(o_lines, a_lines, b_lines) -> list[str]:
    """The manifests' merge: ours' surviving entries in ours' order, then theirs' entries whose result is `theirs` and
    that ours does not hold, in theirs'; a `deleted` result is emitted nowhere. Returned only once the
    written text parses, holds the merged keys each once, and holds each chunk byte for byte as one side wrote it,
    modulo the terminator: every kept chunk is written with its terminators folded to the file's dominant one,
    so a CRLF side and an LF side merge to one terminator throughout (PLAY-dOrderedCharter-55 S22)."""
    (o_pre, O), (a_pre, A), (b_pre, B) = read_tables(o_lines), read_tables(a_lines), read_tables(b_lines)
    preamble, clash = resolve_table(o_pre, a_pre, b_pre)
    conflicts, kept = ["the preamble"] * clash, {}
    for entry in [*A, *(k for k in B if k not in A)]:
        text, clash = resolve_table(O.get(entry), A.get(entry), B.get(entry))
        if clash:
            conflicts.append(entry)
        elif text is not None:
            kept[entry] = text
    if conflicts:
        raise TableConflict(", ".join(conflicts))
    term = _dominant(a_lines, b_lines, o_lines)

    def derive_terminated(t):
        # PLAY-dOrderedCharter-70 S6: a side's unterminated last chunk is written terminated; PLAY-dOrderedCharter-55
        # S22: each of its terminators folded to `term`, so the written file holds one terminator throughout
        if not t:
            return t
        body = t.replace("\r\n", "\n").replace("\r", "\n")
        return (body if body.endswith("\n") else body + "\n").replace("\n", term)
    merged = _lines("".join(derive_terminated(p) for p in [preamble or "", *kept.values()]))
    written = read_tables(merged)[1]    # text that does not parse, or a key twice, raises here
    if list(written) != list(kept):
        raise RowLoss(f"the written tables {list(written)} are not the merged {list(kept)}")
    for entry, text in written.items():
        if text not in (derive_terminated(O.get(entry)), derive_terminated(A.get(entry)), derive_terminated(B.get(entry))):
            raise StructureDrift(f"the written chunk of {entry} is byte-identical to no side's")
    print(f"merge-rows: tables O/A/B {len(O)}/{len(A)}/{len(B)} -> {len(written)} written, clean", file=sys.stderr)
    return merged


def merge(o_lines, a_lines, b_lines, *, path=None) -> tuple[list[str], bool]:
    # `path` IS KEYWORD-ONLY, and that is the gotcha class
    # `row-driver-emits-a-plausible-file-with-rows-missing.md` closed structurally rather than by
    # care: a fourth POSITIONAL beside three interchangeable line lists is a transposition waiting
    # to happen, and a transposed argument here yields a well-formed file with rows missing.
    #
    if check_manifest(path):
        return resolve_tables(o_lines, a_lines, b_lines), False
    # THE VIEW/SHARD REFUSAL COMES FIRST — before the skeleton, the key merge and every
    # postcondition. There is nothing to reconcile on this pair: one side is a generated table and
    # the other is authored rows that belong in a build's own file, and any merge of them is damage
    # in one direction or the other. Only the FIRST TWO LINES of each side are handed to the
    # predicate, which is what makes it safe to ask mid-merge: the rest of either file may
    # legitimately be a conflict.
    bk = resolve_view_layer()
    view_a = bk.check_family_view("".join(a_lines[:2]))
    view_b = bk.check_family_view("".join(b_lines[:2]))
    if view_a != view_b:
        mine, yours = ("%A", "%B") if view_a else ("%B", "%A")
        raise ViewShardRefused(
            f"{mine} is a GENERATED family view and {yours} is an AUTHORED backlog shard, so one "
            f"branch predates the per-build backlog; those rows are RELOCATED, never line-merged",
            render_refusal_recipe())
    for name, side in (("%O", o_lines), ("%A", a_lines), ("%B", b_lines)):
        for n, ln in enumerate(side, 1):
            if _SENT in ln:
                raise StructureDrift(f"{name} line {n} contains the token sentinel U+0001, so "
                                     f"tokenization cannot be unambiguous")
    # THE LEDGER CLASS (TOOL-dWitnessedBar-13 S6), asked after the table class and the view/shard
    # refusal and before the skeleton, since the plane it selects is what the skeleton splits by. The
    # plane, its predicate and its key are chosen ONCE here and handed to every reader of rows below.
    ledger_arity = None
    ledger_rule = None
    plane = GENERIC_PLANE
    if check_ledger(path, [o_lines, a_lines, b_lines]):
        head = resolve_ledger_factory().parse_header(_split_term(a_lines[0])[0])
        ledger_arity = len(head["fields"])
        # THE DIRECTION PICKS THE RECONCILE RULE (TOOL-dSummedRow-1), and a direction the table lacks
        # fails closed: `main` turns this into the whole-file conflict, never a default rule.
        ledger_rule = RECONCILE_RULES.get(head["direction"])
        if ledger_rule is None:
            raise StructureDrift(f"{path or 'the merged path'}: the ledger header names direction "
                                 f"{head['direction']}, which RECONCILE_RULES holds no rule for")
        plane = build_ledger_plane(ledger_arity)
    term = _dominant(a_lines, b_lines, o_lines)
    o_skel, O = skeleton(o_lines, plane)
    a_skel, A = skeleton(a_lines, plane)
    b_skel, B = skeleton(b_lines, plane)
    resolved = resolve_rows(O, A, B, ledger_arity=ledger_arity, ledger_rule=ledger_rule)
    # The bool is deliberately discarded: whether the SKELETON conflicted is not the verdict. A
    # token-only region becomes an auto-resolve (rule 3) and any other becomes a conflict (rule 4),
    # and the verdict below is read off the bytes actually written.
    skel, _ = text_merge(o_skel, a_skel, b_skel)
    # Only the line that ends the file may be unterminated. Normalising the SKELETON rather than the
    # output is what makes site 7 total: every token then carries a real terminator, so a substituted
    # row cannot inherit an empty one from a formerly-final position and fuse with its neighbour.
    skel = [ln if ln.endswith(("\n", "\r")) else ln + term for ln in skel[:-1]] + skel[-1:]

    out, facts = reconcile(skel, resolved, O, A, B, term)
    for n, ln in enumerate(out[:-1], 1):
        if not ln.endswith(("\n", "\r")):
            raise StructureDrift(f"output line {n} carries no terminator and is not the last line — "
                                 f"joining would fuse two records onto one line")
    merged = _lines("".join(out))
    for n, ln in enumerate(merged, 1):
        if _SENT in ln:
            raise StructureDrift(f"output line {n} still carries a token sentinel — a token was not "
                                 f"substituted")

    # ALL FIVE POSTCONDITIONS, on EVERY verdict, over the WRITTEN BYTES, and BEFORE the audit line is
    # printed — a run about to refuse must not first announce a clean result. Bytes and not the emit
    # list: a terminator defect is invisible in a list where two glued records are still two
    # elements, and both new postconditions passed a list-level reading of the exact corruption they
    # exist to catch.
    by_class = check_build_backlog(path)
    if ledger_arity is not None:
        ids = lambda lines: measure_ledger_keys(lines, plane)  # noqa: E731 — the key census, bound to the plane
    else:
        ids = measure_row_classes if by_class else row_ids
    no_new_duplicates(merged, o_lines, a_lines, b_lines, ids=ids, plane=plane)
    # Unchanged on a ledger, and what it does not check there: its `sections` keys a line through the
    # anchor grammar's `key`, which keys a bullet-led line only, so over TAB rows it compares nothing.
    no_misfiled_rows(merged, o_lines, a_lines, b_lines)
    no_row_loss(merged, resolved, facts, plane)
    structure_identity(merged, skel, plane)

    # THE AUDIT LINE. Every number is derived from the written bytes and the three inputs AFTER the
    # fact — never from a counter incremented at an emit site, which is how the retired line came to
    # print `38 row(s) from ours … clean` on a merge that had just deleted one. `k` and `h` are what
    # make an inert grammar visible during a real merge: on the governed indexes `h` reads 0 while
    # the grammar is in step, and
    # a FAMILIES drift turns every row hashed without moving any other number.
    clean = settled(merged)
    is_row = plane[0]
    written = [ln for ln in clean if is_row(ln)]
    # A ledger row is keyed by construction — its key is its first TAB fields — so every one is keyed.
    keyed = len(written) if ledger_arity is not None else sum(1 for ln in written if key(ln) is not None)
    nrow = lambda side: sum(1 for ln in side if is_row(ln))  # noqa: E731 — used three times
    # The keys a reconcile rule settled (TOOL-dSummedRow-1), derived from the inputs and the resolved
    # map like every other count here: in both `A` and `B`, differing, `O` neither of them or absent,
    # and resolved to no conflict block. A summed drain is counted here and never as an honoured delete.
    rule_keys = {k for k in resolved if k in A and k in B and A[k] != B[k]
                 and O.get(k) not in (A[k], B[k]) and not any(kind == "conflict" for kind, _ in resolved[k])}
    honoured = sum(1 for k, e in resolved.items() if not e and k not in rule_keys)
    conflicted = any(ln.lstrip().startswith(_OPEN) for ln in merged)
    pairs = sum(1 for ln in merged if ln.lstrip().startswith(_OPEN))
    if pairs != len(facts["conflicts"]) + facts["regions"]:
        raise StructureDrift(
            f"the written file holds {pairs} conflict region(s) against {len(facts['conflicts'])} "
            f"row conflict(s) plus {facts['regions']} structure conflict(s) — the audit line would "
            f"describe a file this is not")
    verdict = "CONFLICT" if conflicted else "clean"
    # The census field sits BEFORE the verdict and the verdict stays last: the suite's audit arm
    # reads the verdict off the end of the line, and every other field off a named neighbour. The
    # reconciled field follows the structure count, whose neighbour `conflicts,` the arm reads it off.
    print(f"merge-rows: rows O/A/B {nrow(o_lines)}/{nrow(a_lines)}/{nrow(b_lines)} -> "
          f"{len(written)} written ({keyed} keyed, {len(written) - keyed} hashed), "
          f"{honoured} deletes honoured, {len(facts['conflicts'])} row conflicts, "
          f"{facts['regions']} structure conflicts, "
          f"{len(rule_keys)} reconciled by {ledger_rule if ledger_rule is not None else 'none'}, "
          f"census {'ledger-keyed' if ledger_arity is not None else 'class-keyed' if by_class else 'generic'}, "
          f"{verdict}", file=sys.stderr)
    return merged, conflicted


def read(p: str) -> list[str]:
    # SITE 1 of the newline contract. `newline=""` suppresses universal-newline translation, so a
    # CRLF line keeps its "\r\n" and every downstream comparison is over the real bytes.
    # `_lines` rather than `str.splitlines`, which also breaks on eight characters this driver does
    # not treat as terminators. And `errors="surrogateescape"` rather than `"replace"`, which is a
    # correctness fix and not a nicety: `"replace"` turns every byte that is not valid UTF-8 into
    # U+FFFD and `write_bytes` then commits the replacement, so a CP-1252 apostrophe pasted into a
    # record was DESTROYED at rc 0 with a `clean` audit line — and two sides carrying DIFFERENT
    # invalid bytes at one spot decoded EQUAL and auto-resolved to a third value neither author
    # wrote. `git merge-file` preserves those bytes exactly; surrogateescape round-trips them.
    with open(p, "r", encoding="utf-8", errors="surrogateescape", newline="") as fh:
        return _lines(fh.read())


def write_conflict_body(a: str, b: str, label: str) -> int:
    """Rewrite `%A` as a whole-file conflict carrying BOTH sides. Always returns 1.

    ONE body, TWO callers, and they differ only in the closing label. A merge driver that raises
    exits non-zero WITHOUT writing `%A`, and git then leaves the path unmerged holding OURS-only
    content with no conflict markers in it — the incoming rows are simply absent and nothing says
    so. That is silent, unrecoverable loss, and it is strictly worse than the crash or the refusal
    that caused it.

    SITE 6 of the newline contract: the markers carry the dominant terminator, so a refusal on a
    CRLF worktree file does not write three LF lines into it. And ours' own final line is terminated
    before `=======` follows it — an unterminated last line is the ordinary shape of "one node's
    editor left no trailing newline", and joining it to a marker is the same record-fusing defect
    site 7 closes on the merge path.
    """
    try:
        ours, theirs = read(a), read(b)
    except Exception:  # noqa: BLE001 — cannot even read the inputs
        return 1  # leave %A untouched and refuse
    t = _dominant(ours, theirs)
    cap = lambda side: [ln if ln.endswith(("\n", "\r")) else ln + t for ln in side]  # noqa: E731
    body = ([_OPEN + " ours" + t] + cap(ours) + [_SEP + t] + cap(theirs)
            + [_CLOSE + " " + label + t])
    pathlib.Path(a).write_bytes("".join(body).encode("utf-8", "surrogateescape"))
    return 1


def derive_governed_paths(memory_root: str, mode: str, tracked) -> list:
    """Every TRACKED path whose merges this driver must own, under the mode in hand.

    Derived from the conf and the index, never listed: a hand-kept population is the half that goes
    stale, and the one shape this check must not have is passing by finding nothing. The two always
    classes are the authored indexes; `builds/<slug>/BACKLOG.md` joins them only under `builds`,
    because before the switch-over those files are not the family's home and carry no attribute.
    """
    m = (memory_root or "").strip().strip("/") or "memory"
    shard_dir = f"{m}/backlog/"
    out = [p for p in tracked if p == f"{m}/DECISIONS.md"]
    out += sorted(p for p in tracked
                  if p.startswith(shard_dir) and p.endswith(".md")
                  and "/" not in p[len(shard_dir):])
    if mode == "builds":
        out += sorted(p for p in tracked
                      if p.startswith(f"{m}/") and _BUILD_BACKLOG_RE.search(p))
    return out


def _git(root: pathlib.Path, *args: str, stdin: bytes = b"") -> bytes:
    """One `git` call at an EXPLICIT root, with the two inherited-directory levers scrubbed.

    `GIT_DIR` reaching a process that means to ask about a worktree is a measured defect in this
    kit (TOOL-aCollapsedScan-7 made the driver inert until its root was derived rather than asked
    for), so this passes `-C <root>` AND removes both variables rather than trusting the ambient
    environment to be empty.
    """
    import os  # noqa: PLC0415 — the only use in this module, and only on the --check path
    env = {k: v for k, v in os.environ.items() if k not in ("GIT_DIR", "GIT_WORK_TREE")}
    done = subprocess.run(["git", "-C", str(root), *args], input=stdin,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, check=False)
    if done.returncode != 0:
        raise RuntimeError(f"`git {' '.join(args)}` exited {done.returncode}: "
                           f"{done.stderr.decode('utf-8', 'replace').strip()[:200]}")
    return done.stdout


def read_merge_attrs(root: pathlib.Path, paths) -> dict:
    """`{path: value}` of the `merge` attribute git resolves for each of `paths`, in ONE `check-attr` call.

    `check-attr -z` emits <path> NUL <attr> NUL <value> NUL per path, so the triples are read
    positionally. A path is keyed back by its own field rather than by input order, because git is free
    to answer in any order and a positional zip would then mislabel every row after the first divergence.
    """
    out = _git(root, "check-attr", "-z", "merge", "--stdin",
               stdin="\0".join(paths).encode("utf-8", "surrogateescape"))
    fields = out.decode("utf-8", "surrogateescape").split("\0")
    return {fields[i]: fields[i + 2] for i in range(0, len(fields) - 2, 3)}


def check_rule_table(rules, directions) -> list:
    """The reconcile-rule table graded against the ledger factory's directions, both ways (TOOL-dSummedRow-2):
    one finding per direction with no rule, in `directions` order, then one per rule keyed by no direction,
    sorted. Empty when the two key sets agree."""
    findings = [f"direction {d} has no reconcile rule" for d in directions if d not in rules]
    findings += [f"rule for {k} names no direction legacy_ledger declares"
                 for k in sorted(k for k in rules if k not in directions)]
    return findings


def read_reconcile_class(path: str, lines: list[str], rules) -> tuple:
    """`(class, rule word)` of one side, decided as `merge` decides it and through the same predicates: an
    instruction manifest `("manifest", "")`, a ledger `("ledger", <its direction's rule>)`, or the generic
    bullet plane `("generic", "")`. `ValueError` for a parsed direction `rules` lacks, which `merge` fails
    closed on, and for a first line opening `# ledger` that does not parse, which `merge` would quietly
    take onto the generic plane."""
    if check_manifest(path):
        return "manifest", ""
    if check_ledger(path, [lines, lines, lines]):
        direction = resolve_ledger_factory().parse_header(_split_term(lines[0])[0])["direction"]
        if direction not in rules:
            raise ValueError(f"{path}: the ledger header names direction {direction}, which no "
                             f"reconcile rule covers")
        return "ledger", rules[direction]
    if lines and _split_term(lines[0])[0].startswith("# ledger"):
        raise ValueError(f"{path}: the `# ledger` header does not parse, so the driver would merge "
                         f"it on the generic plane")
    return "generic", ""


def check_reconcile_rules(root: pathlib.Path, tracked, rules, *, attrs: dict | None = None) -> tuple:
    """`(findings, tally)` over every tracked path whose `merge` attribute reads `rows`, each read from the
    working tree under `root` by `read` and classed by `read_reconcile_class`. A path that cannot be read
    is a finding. `tally` maps each class to its count and `"rules"` to every rule word of `rules` with
    its count of ledger homes, a word no home uses at 0. `attrs` is a `read_merge_attrs` answer over
    `tracked` the caller already holds; absent, it is read here."""
    attrs = read_merge_attrs(root, tracked) if attrs is None else attrs
    findings: list = []
    tally: dict = {"manifest": 0, "ledger": 0, "generic": 0,
                   "rules": {word: 0 for word in sorted(set(rules.values()))}}
    for p in tracked:
        if attrs.get(p) != "rows":
            continue
        try:
            lines = read(str(root / p))
        except OSError as exc:
            findings.append(f"{p}: cannot be read ({exc.__class__.__name__}), so its rule is unknown")
            continue
        try:
            cls, word = read_reconcile_class(p, lines, rules)
        except ValueError as exc:
            findings.append(str(exc))
            continue
        tally[cls] += 1
        if cls == "ledger":
            tally["rules"][word] += 1
    return findings, tally


def load_generator():
    """`gen_build_index`, LOADED BY PATH from beside this driver and never imported by name.

    Only `--check` needs it, for the generated header the view probe renders with. No sibling module
    in this kit imports an engine (TOOL-aRepatriatedFork-9, graded by
    `row_grammar.scan_engine_imports`), so an adopter's own copy of the generator cannot kill the
    driver on import; a generator that will not load fails this probe exactly as the import it
    replaces did, and never reaches a merge.
    """
    import importlib.util  # noqa: PLC0415 — only on the --check path
    src = pathlib.Path(__file__).resolve().parent / "gen_build_index.py"
    spec = importlib.util.spec_from_file_location("gen_build_index", src)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def cmd_check(argv: list[str]) -> int:
    """The repo-subject arm: the attribute is still declared, and the refusal still fires.

    TWO FACTS, both breakable by a commit anywhere in the tree and neither covered by any unheld
    leg before this one. `.gitattributes` routing the governed paths to `merge=rows` is asserted
    through `git check-attr` and never by reading the file — an attribute can be overridden in a
    nested `.gitattributes`, and a grep of the declaration would agree with a tree in which it is.
    The refusal is asserted by DRIVING it, over a view this install's own renderer produced, so a
    header change in the view layer reds here rather than in a suite nobody ran.

    WHAT IT DOES NOT CHECK, stated in the mode rather than left to be inferred: whether any node
    configured `merge.rows.driver` (gov's wiring checker owns that, and it is the half a commit
    cannot break), whether a straggler branch's own OLD driver conflicts (it does not run here at
    all), and whether anyone later resolves a refused conflict by discarding rows.

    AND THE LIMIT OF THE PROBE ITSELF, which is the more useful admission. The view it classifies is
    rendered by the same module whose predicate classifies it, so a break on ONE side reds here — a
    renderer that stopped emitting the header makes both sides read as shards and nothing is
    refused — while a break that moves the renderer and the predicate TOGETHER passes. Holding those
    two spellings to each other is the view unit's own parity arm and is deliberately not duplicated
    here; what this probe buys is that the refusal is WIRED and reachable over this install's real
    header, which no fixture copy of that header could tell you.

    THE RECONCILE-RULE GRADE (TOOL-dSummedRow-2), a third fact, run after the probe. `check_rule_table`
    holds `RECONCILE_RULES` to the ledger factory's `DIRECTIONS` both ways, and `check_reconcile_rules`
    classes every tracked path `check-attr` reads `merge=rows` for as `merge` would: a manifest, a ledger
    whose direction carries a rule, or the generic plane. A direction with no rule, a rule for no
    direction, and a `# ledger` header that does not parse each red, so the next direction or registry
    added without a rule reds here rather than at a landing. The green run counts every class and every
    rule word. WHAT THE GRADE DOES NOT CHECK: a path another driver merges, `merge=ours` included, or an
    untracked one; whether a rule is RIGHT for its population, only that one exists; and a manifest's
    entries or the generic plane's rows, whose both-changed case is already a row conflict.
    """
    if argv:
        print(f"merge-rows: --check takes no arguments, got {' '.join(argv)!r}", file=sys.stderr)
        return 2
    root = _anchor_root()
    bk = resolve_view_layer()
    conf = read_kit_conf()
    memory_root = conf["MEMORY_ROOT"].strip().strip("/") or "memory"
    mode = bk.read_conf(conf).mode
    tracked = [p for p in _git(root, "ls-files", "-z").decode("utf-8", "surrogateescape").split("\0")
               if p]
    governed = derive_governed_paths(memory_root, mode, tracked)
    if not governed:
        print(f"merge-rows: check FAILED — no tracked path under {memory_root}/ is governed by this "
              f"driver, so every assertion below would pass by finding nothing. Expected "
              f"{memory_root}/DECISIONS.md and {memory_root}/backlog/<FAMILY>.md at minimum",
              file=sys.stderr)
        return 1
    builds = [p for p in governed if _BUILD_BACKLOG_RE.search(p)]
    if mode == "builds" and not builds:
        print(f"merge-rows: check · no tracked {memory_root}/builds/*/BACKLOG.md yet — a young "
              f"builds tree is legal and this half of the population is empty, announced rather "
              f"than passed over", file=sys.stderr)
    # ONE `check-attr` read over every tracked path: the governed half reads its paths' values from it,
    # and the reconcile-rule grade below takes its `merge=rows` population from it.
    attrs = read_merge_attrs(root, tracked)
    wrong = [f"{p} -> {attrs.get(p, '<no answer>')}" for p in governed if attrs.get(p) != "rows"]
    if wrong:
        print(f"merge-rows: check FAILED — {len(wrong)} governed path(s) do not resolve "
              f"merge=rows, so their conflicts fall back to git's line merge, which is measured to "
              f"DUPLICATE a row at rc 0 on this corpus:", file=sys.stderr)
        for row in wrong[:8]:
            print(f"    {row}", file=sys.stderr)
        return 1
    # THE PROBE. The family token is taken from a shard this repo actually tracks, so the rendered
    # H1 is the one a reader meets; with no shard tracked it falls back to a fixture token, which
    # is honest because the predicate's H1 pattern back-references the family and is otherwise
    # family-agnostic.
    shards = [p for p in governed if p.startswith(f"{memory_root}/backlog/")]
    family = pathlib.Path(shards[0]).stem if shards else "PROBE"
    view = bk.render_family_view(family, (), bk.Fold({}, {}, {}, {}), memory_root,
                                 derive_kit_prefix(), load_generator().GEN_HEADER)
    shard = (f"# {family} backlog\n\n- {family}-zProbe-1 · OPEN · an authored shard row\n")
    # ONE failure branch and not two. "It merged" and "it raised something else" are the same
    # verdict — the refusal did not fire — and splitting them puts a `return 1` on a path no staged
    # break can reach: with the refusal off, this pair trips a postcondition long before it merges
    # clean, so the merged-clean branch would be an arm nobody has ever seen red.
    outcome = ""
    try:
        merge(_lines(shard), _lines(view), _lines(shard + f"- {family}-zProbe-2 · OPEN · another\n"))
        outcome = "merged it"
    except ViewShardRefused:
        outcome = ""
    except Exception as exc:  # noqa: BLE001 — any other outcome is the probe failing, not passing
        outcome = f"raised {exc.__class__.__name__} ({exc})"
    if outcome:
        print(f"merge-rows: check FAILED — the view-against-shard probe did not refuse: it "
              f"{outcome}. A view rendered by this install's own renderer must be refused against "
              f"an authored shard, or a straggler branch's rows are line-merged into a generated "
              f"table with nothing refusing", file=sys.stderr)
        return 1
    # THE RECONCILE-RULE GRADE (TOOL-dSummedRow-2), both halves run before either verdict so one run
    # names every finding: the rule table against the factory's directions, and every `merge=rows` path
    # classed as `merge` would class it.
    findings = check_rule_table(RECONCILE_RULES, resolve_ledger_factory().DIRECTIONS)
    graded, tally = check_reconcile_rules(root, tracked, RECONCILE_RULES, attrs=attrs)
    findings += graded
    if findings:
        print(f"merge-rows: check FAILED — {len(findings)} reconcile-rule finding(s): a merge=rows path "
              f"or a ledger direction has no declared rule", file=sys.stderr)
        for row in findings:
            print(f"    {row}", file=sys.stderr)
        return 1
    print(f"merge-rows: check · {len(governed)} governed path(s) resolve merge=rows · mode {mode} "
          f"· view refusal armed")
    total = tally["manifest"] + tally["ledger"] + tally["generic"]
    words = ", ".join(f"{word} {n}" for word, n in sorted(tally["rules"].items()))
    print(f"merge-rows: check · {total} merge=rows path(s) graded: {tally['manifest']} manifest, "
          f"{tally['ledger']} ledger, {tally['generic']} generic · ledger rules: {words}")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) > 1 and argv[1] == "--check":
        return cmd_check(argv[2:])
    if len(argv) < 4:
        # The first TWO paragraphs: the summary sentence AND the `git config` line carrying the four
        # `%O %A %B %P` placeholders. Upstream prints `[0]` — the summary alone — so its usage text
        # tells an operator nothing about how to wire the driver it is refusing to run.
        # TOOL-aRepatriatedFork-25 S1: `<kit>` is filled with this kit's directory from the repo
        # root, derived from `__file__`, so the wiring line is right at any install prefix. It names
        # the kit's own `merge-rows.sh`, the launcher that ships beside this file.
        kit = pathlib.Path(__file__).resolve().parent
        top = subprocess.run(["git", "-C", str(kit), "rev-parse", "--show-toplevel"],
                             capture_output=True, text=True, encoding="utf-8").stdout.strip()
        try:
            here = kit.relative_to(pathlib.Path(top).resolve()).as_posix() if top else kit.as_posix()
        except ValueError:  # a kit outside the repo git reports: its absolute path is still true
            here = kit.as_posix()
        print("\n\n".join((__doc__ or "").split("\n\n")[:2]).replace("<kit>", here), file=sys.stderr)
        return 2
    o, a, b = argv[1], argv[2], argv[3]
    # `%P` IS OPTIONAL AND IS READ HERE ONLY. Git supplies it, `check-wiring.sh`'s smoke supplies a
    # placeholder, and a caller that omits it gets the generic census — never a guess.
    path = argv[4] if len(argv) > 4 else None
    # FAIL CLOSED. A merge driver that raises exits non-zero WITHOUT writing %A, and git then leaves
    # the path unmerged holding OURS-only content with no conflict markers in it — the incoming rows
    # are simply absent and nothing says so. That is silent, unrecoverable loss, and it is strictly
    # worse than the crash that caused it. So any exception is converted into a REAL conflict: both
    # sides written out with markers, so the author sees the incoming content and git refuses the
    # commit until it is resolved.
    try:
        merged, conflicted = merge(read(o), read(a), read(b), path=path)
    except ViewShardRefused as exc:
        # THE BODY IS WRITTEN BEFORE ANYTHING IS PRINTED. stderr can fail — a closed pipe, a dead
        # console — and a refusal that printed first and died would leave exactly the ours-only
        # unmerged path the fail-closed rule exists to prevent. The recipe goes out VERBATIM, with
        # no prefix on its lines, because the relocation engine's `--recipe` output is compared
        # against this block byte for byte.
        rc = write_conflict_body(a, b, "theirs (refused: view vs shard)")
        print(f"merge-rows: REFUSED — {exc}", file=sys.stderr)
        for line in exc.recipe:
            print(line, file=sys.stderr)
        return rc
    except TableConflict as exc:
        rc = write_conflict_body(a, b, f"theirs (table conflict: {exc})")
        print(f"merge-rows: CONFLICT — each side changed {exc} apart", file=sys.stderr)
        return rc
    except Exception as exc:  # noqa: BLE001 — deliberately total; see above
        print(f"merge-rows: FAILED ({exc.__class__.__name__}: {exc}) — writing a conflict rather "
              f"than a silent take-ours", file=sys.stderr)
        return write_conflict_body(a, b, "theirs (merge-rows failed; resolve by hand)")
    # SITE 4 of the newline contract: written as BYTES, with the newlines already carried by the
    # source lines. `write_text` translates on Windows and would rewrite the whole file's line
    # endings — the governed indexes are CRLF in this repo's worktrees, so that is every line of
    # every file, on a merge that was supposed to add one row.
    pathlib.Path(a).write_bytes("".join(merged).encode("utf-8", "surrogateescape"))
    return 1 if conflicted else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
