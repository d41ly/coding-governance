# Fix pass — aFittedClock: an adopter's own pack, and a seed the first run staged

**Serves:** research TOOL-aFittedClock-1 DEPL-aFittedClock-3
**Caused-by:** TOOL-aFittedClock-1 DEPL-aFittedClock-3

## The prompt

> F1: the join matches wired packs by name alone, so a landed settings-merge.py replaces an adopter's own same-named pack with
> gov's. F2: a second apply over an uncommitted first install still refuses over the first run's own seed and adopter writes.

— the closing reviewer's two findings, both medium, 2026-12-27

## The brief

### Goal

End both findings of the closing review of 7a43f14791..a8f6d2ac1f in one commit. The reviewer reproduced each over a scratch
target.

### Items

1. **F1, unit 1** — `run_fragment_merges` in `tools/govkit/govkit.py` joins a receipt fragment where a pack of its name is wired,
   and never reads which fragment that pack came from. So an adopter that wired its own fragment under a name gov also ships
   loses its hook to gov's. The design: a receipt fragment joins only where the pack row of its name holds no `fragment` key, a
   row of an older vintage, or one equal to the receipt row's path.
2. **F2, unit 3** — the first run stages a seed, and the second skips an existing seed, so the seed is dirty before the second
   run and is no write of it. The design: at the first read, in both verbs, a path whose receipt row records an `oid` leaves the
   answer where `dirty_claimed_paths`, given that path and that `oid`, does not return it. That function is the one definition of
   gov's own staging, so an operator's edit to a seed still refuses. No second test of an `oid` is written.
3. A file an adopter program wrote in an earlier, uncommitted run has no `oid` in the receipt, so a second run over it still
   refuses, as at the base. That is a stated limit: the comment at `apply`'s guard and the spec's AC1 say which files come off.

### Acceptance

- F1: over a target whose `stop-guard` pack row names another fragment path, a landed `settings-merge.py` leaves that row and the
  settings entry as they are, and still renders the packs wired from the receipt's own fragments. RED over a8f6d2ac1f.
- F2: a first `apply` of a kit with a seed, over a target that pins every path, then the same `apply` again and `apply --resume`
  with nothing committed, each exit 0. The same second `apply` with the seed edited in between still refuses and names it. RED
  over a8f6d2ac1f for the first half.
- Every arm of `check_fragment_wiring`, `check_merger_rerender` and `check_renormalize_guard` still passes.

### Non-goals

- No change to `dirty_claimed_paths`, to how a seed is skipped, or to what the receipt records.
- No new receipt key for an adopter program's output.

### Gates

The lexicon and govkit selfcheck; `govkit selftest` is held, so each new case is observed RED and GREEN by a direct call.
