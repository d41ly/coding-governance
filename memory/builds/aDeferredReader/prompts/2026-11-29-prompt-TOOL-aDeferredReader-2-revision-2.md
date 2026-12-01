# Revision — aDeferredReader: TOOL-aDeferredReader-2, the round-2 closing review's fixes

**Serves:** research TOOL-aDeferredReader-2
**Caused-by:** TOOL-aDeferredReader-2

## The prompt

> Clear the `policy check` red on `origin/main` (`9dcc07a99` when this was written). Its arm `arm_reader_coverage` in `tools/policy/check_policy.py` finds no reader for three catalogue keys owned by dTotalRecall: `help.atlas`, `memory.map-budget` and `memory.map-overflow`.

> Fix pass now (Recommended)

## The brief

### Goal
Close the five items that closing review round 2 confirmed:
- H1, M1, L1, L2 and L3 of `memory/builds/aDeferredReader/reviews/2026-11-29-review-TOOL-aDeferredReader-2-diff-review-round2.md`, CLEAN WITH FIXES.
- Each is closed with the fix its skeptic judged sound.
- The spec moves to rev-3, so that AC3 and AC5 state reds their own commands can show.
- Unit 2 closes again only after both are re-observed.

### Items
1. **M1 (spec):** AC5 compares only lines that read the built repository.
   - The `arm_summaries` line is derived from the kit root: `arm_summaries` calls `policy.resolve_compare_base(kit)` (`tools/policy/check_policy.py@24351f3a:510`).
   - The criterion names that line as excluded, and states that it is left to the `kit-root-threaded` follow-up.
   - AC5's first red-when and the sentence that both runs resolve HEAD to the built commit are restated to match.
   - AC5 also names the pinning it needs: a run where `origin/main` resolves to `9dcc07a99`, as a `--shared` scratch clone with that ref set gives.
   - The live `origin/main` has moved, which is what made the first run's output move.
2. **L3 (spec):** AC3's red-when for the hold removed from `run_reader_carried` names what the probe prints.
   - The probe dies with `FileNotFoundError` in `run_reader_coverage`, copying `tools/memory-tree/tree_lib.py` from the deleted temp kit, before it reaches its `import state` line.
   - The alternative: drop that arm from AC3 and cite AC4, which observes the same break in its exact words.
3. **H1 (gotcha, builder):** `memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md` is amended in two places.
   - The fix paragraph (`@5873f025:161`) says that pointing the base checker at the built repository fixes only the lines derived from the repository. A line derived from the kit root, such as `arm_summaries`' compare base, still resolves the checker's own checkout. The criterion must exclude such lines by name, or run both checkers from one checkout.
   - The `## Where it bit` paragraph (`@5873f025:118-123`) records that TOOL-aDeferredReader-2's re-observation tripped its `arm_summaries` red-when.
4. **L1 (code, builder):** `run_reader_deferred`'s docstring (`tools/policy/check_policy.py@5873f025:4425-4426`) loses its stale opening clause.
   - The clause says a disposed sub-case prints the disposition "naming unit 2's spec".
   - The fix: say instead that it names the carriers its `RC_DEFERRED` entry lists, or delete the clause and keep the later sentence about the order the fixture spells.
5. **L2 (ledger, main loop):** the acceptance ledger's AC2 bullet says five sub-cases read `green` where `red` is expected.
   - `carrier-malformed` reads `raised`.
   - `carriers-both-deferred` reads `green` as expected, and its WRONG comes from its printed disposition line failing the equality check.

### Acceptance
- Under the rev-3 AC5, the pinned run prints exactly the four `<` and four `>` reader-coverage lines, and the base and built runs exit 1 and 0.
- Under the rev-3 AC3, the run with the hold removed prints the red-when it names.
- `grep -n "kit root\|kit-root" memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md` prints a line under `## The fix`, and `python tools/memory-tree/gotchas.py --check` exits 0.
- `run_reader_deferred`'s docstring no longer contains "naming unit 2's spec".
- `python tools/policy/check_policy.py --fixture reader-coverage-deferred` still exits 0 with 0 WRONG.

### Gates
The `policy check` leg, `policy fixtures` (`reader-coverage-deferred` run alone), and the full bar (`bash tools/run-gates/run-gates.sh`).

### Non-goals
- Changing any sub-case, the disposition, its printed line, or which keys it disposes.
- The `kit-root-threaded` bypass itself.
- The left-shift record checks the review proposes under `memory hygiene`, which are new gates.
- `tools/loop/position.py` and `tools/memory-tree/routed_commits.py`.
- The dBoundRoles reader-coverage findings, which are TOOL-aDeferredReader-3's.

### Limitations
The re-observation of AC5 needs `origin/main` pinned at `9dcc07a99`. The live ref has moved to `03ef4e6c0`. The main loop runs AC3 and AC5 on demand, and the bar runs neither.

### Reuse
The review record names each fix and its file:line. The ledger's AC3 and AC5 bullets record the observed text. The scratch-clone recipe is the one the ledger's AC5 bullet describes.
