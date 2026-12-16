**Serves:** journal TOOL-dLinkedLibrary-107
**Caused-by:** TOOL-dLinkedLibrary-107

# Divergence brief — TOOL-dLinkedLibrary-107, its build pass stopped by its own S6 rule

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-12-07-spec-TOOL-dLinkedLibrary-107.md` (rev-2) to rev-3, so its next
build pass can build it as written at the run branch's head. The pass of workflow run `wf_893e9875-852`, cut at
`041f21311`, committed nothing and returned a divergence. It built S1 and S3 in a scratch copy and ran the budget arm
with `--base 1f80ac2362ca`, which is also the base `tools/memory-tree/annotations.py#resolve_arm_base` resolves at that
head.

- The old predicate printed `830 touched blocks · 1893 long blocks · 55 findings · 1886 legacy`, and the new one
  printed `826 touched blocks · 1893 long blocks · 63 findings · 1882 legacy` (DERIVED, that pass's return).
- Both list the same 48 lines worded `a comment block a hunk touches` (DERIVED, that pass's return). Each is a real
  edit to comment text this run's commits made, most of them in module docstrings. 3 lie in unit 107's write set and
  45 do not (DERIVED, that pass's return), across files in six kits.
- 7 `untouched-long-blocks ·` findings come from unit 7's landing and owe nothing to S1 or S3 (DERIVED, that pass's
  return). They are 4 undeclared sites, in `tools/hooks/annotations-read.js`, `tools/runlog/follow_through.py` and
  `tools/memory-tree/annotations.py`, and 3 counts that rose, in `.lexicon.conf`, `tools/playbook/code_record.py` and
  `tools/runlog/selftest.py`.
- S3's re-key count of 4 holds. 2 of those blocks, `tools/runlog/prose.py`'s and one in
  `tools/hooks/annotations-read.js`, re-key to the hash of an empty comment line (DERIVED, that pass's return).
- The widen record `tools/memory-tree/ratchet.py#run_widen` writes is not on the dispatched write set.

### Items

- **R1 — F4, the touched blocks the run made, settled here under the delegated mandate.** The bar grades a landing
  against the merge-base, so the 48 blocks this run touched stay touched for this build's own landing whichever
  predicate runs. Turning `budget` on inside this build reds this build's landing by construction.
  - Options: (a) S6 leaves this build, so the leg keeps its `--only` set and `budget` keeps running by hand. The leg is
    turned on by a follow-up after this build lands, when the merge-base moves past these commits, and the main loop
    files that follow-up as an ask at the close. (b) The pass cuts all 48 blocks. That writes files in six
    kits, several on the write sets of units 14, 46 and 52 still to come, against veto 3. (c) Module docstrings are
    carved out of the block definition. That is an exemption read as coverage, which the charter's gate practice
    refuses. (d) A later base. F1 (d) already rejects it.
  - Write F4 in section 8 with its mark: `RESOLVED (agent, 2026-12-07, delegated):` (a), the one survivor, then
    `options: (a) the leg turned on after landing > (b) every touched block cut · pick: (a) the leg turned on after
    landing · admitted-by: principle.p18`.
  - Restate S6 as out of scope. Section 3 names the follow-up and why, and the paths S6 alone wrote leave Files
    touched: `tools/memory-tree/kit.toml`, `tools/gate-legs.json` and `memory/guides/SESSION-KICKOFF.md`.
  - AC6 becomes an observation of `python tools/memory-tree/annotations.py check --only budget`: it prints its
    `annotations: budget:` summary line, and the leg's `argv` in `tools/gate-legs.json` is unchanged.
  - S7 restates the touched rule and the anchor rule, and keeps the page's sentence that `budget` runs by hand,
    naming the follow-up. AC7 follows.
- **R2 — the population, reconciled through one widen record.** S3's sentence "No other row changes" no longer holds
  at the head. The 7 drift findings above and S3's 4 re-keyed rows go through one
  `python tools/memory-tree/ratchet.py widen untouched-long-blocks ... --unit TOOL-dLinkedLibrary-107` call. A widen on
  an existing key raises its count (`tools/memory-tree/ratchet.py#run_plant_ceiling_widened`). AC4 then holds as
  written. Name the widen record's path, under this build's `build/` folder, in Files touched.
- **R3 — the anchor skips an empty comment line.** S3 keys a block by its first comment line holding a stamp-free,
  non-empty text, or by its first comment line where none does. That way no row keys to the empty line's hash. The
  hash, the ordinal and `tools/memory-tree/annotations.py#derive_block_anchor` stay as they are. Re-derive S3's count
  at the head.
- **R4 — S5 at the pass's own head.** The probe runs in the pass tree, with base `1f80ac2362ca`, twice. The old
  predicate runs as the pass base's `tools/memory-tree/annotations.py`, read into the pass's scratch dir with
  `git show`. The new one runs as the pass's own copy. Drop the detached worktree of `b1301b392`, which the
  worktree-isolation hook refuses. Re-read every "at `b1301b392`" precondition at the head, and restate AC5 to the head.
- Every bare `path:line` cite is re-spelled with a symbol or a section. Write no numeric fact without an id, a
  path#symbol, PINNED or DERIVED on its line. Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the
  lander. Re-derive the section 7 leg line from the Files touched left. Name each Edges change in the revision line:
  unit 52's S23 no longer reads the bar's case from this unit. List these items and this brief in the section 9 rev-3
  line.

### Acceptance

- Unit 107 is at rev-3, `INPROGRESS`, and its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-107` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 107, save an Edges mirror on units 7, 11 or 52 that the revision moves, named in the return.
