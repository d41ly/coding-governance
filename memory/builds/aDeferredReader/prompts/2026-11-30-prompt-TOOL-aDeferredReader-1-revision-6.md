# Revision — aDeferredReader: TOOL-aDeferredReader-1, the round-3 closing review's item 1

**Serves:** research TOOL-aDeferredReader-1
**Caused-by:** TOOL-aDeferredReader-1

## The prompt

> Clear the `policy check` red on `origin/main` (`9dcc07a99` when this was written). Its arm `arm_reader_coverage` in `tools/policy/check_policy.py` finds no reader for three catalogue keys owned by dTotalRecall: `help.atlas`, `memory.map-budget` and `memory.map-overflow`.

> Fix pass now (Recommended)

## The brief

### Goal
Revise `memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md` (rev-6 to rev-7), then build it. Close item 1 (id 1) of `memory/builds/aDeferredReader/reviews/2026-11-30-review-TOOL-aDeferredReader-3-diff-review-round3.md`, CLEAN WITH FIXES, with the fix its skeptic judged sound. After the fix a spec's status has one reading.
- Today `read_spec_token` (`tools/policy/check_policy.py@03bc4c0d:753`) returns the token of the first line anywhere in the text that `tree_lib.HDR_RE` matches, fenced lines included.
- memory-tree's `gen_build_index.parse_spec_head` reads only a spec's first five unfenced lines.
- So a carrier whose own header does not parse, but whose body holds a fenced `**Status:** DEFERRED …` example, counts as DEFERRED, and its `has no reader` finding becomes a disposition line. That contradicts `tools/policy/README.md:716` and `help/policy.md`, which say a header that does not parse leaves the finding.

### Items
1. **The one reading (spec, then builder).**
   - `read_spec_token` takes the token through the first-five-unfenced-lines rule: `gen_build_index.parse_spec_head` itself, or `tree_lib`'s unfenced-line reader under the same bound.
   - It returns None when no header is found.
   - `derive_landed_builds` calls the same helper (unit 1's extraction). The spec states what that does to the landed-owner derivation. On the real tree the set of landed owners must not change.
2. **A sub-case seen red (spec, then builder).**
   - A `reader-coverage-deferred` sub-case, `carrier-fenced-header`, plants a carrier whose header token is PARKED (not a status token) and whose body holds a fenced DEFERRED status line, with the `RC_CARRIES` binding.
   - It must keep the `has no reader` finding.
   - It is seen red against the current helper and green after the fix.

### Acceptance
- `python tools/policy/check_policy.py --fixture reader-coverage-deferred` exits 0 with 0 WRONG and prints `carrier-fenced-header`.
- With the current `read_spec_token` restored alone, uncommitted, that sub-case prints WRONG.
- `python tools/policy/check_policy.py` exits 0 on the tree. It prints the three dTotalRecall dispositions, and its `arm_reader_coverage` line still reads `145 of 277 catalogue key(s) graded`.
- The other reader fixtures (`reader-coverage`, `reader-coverage-declared`, `reader-coverage-relocated`, `reader-quoted-pattern`, `reader-coverage-carried`) each still exit 0, run alone.

### Gates
The `policy check` leg, `policy fixtures` (the reader fixtures run alone), and the full bar (`bash tools/run-gates/run-gates.sh`).

### Non-goals
- Changing which keys are graded, the landed revision, or the disposition's printed line.
- Items 2 to 5 of the same review, which are TOOL-aDeferredReader-3's revision.
- `tools/loop/position.py`, `tools/memory-tree/routed_commits.py` and `tools/memory-tree/gen_build_index.py`.
- The `kit-root-threaded` bypass.

### Limitations
The fixture reads a planted repository, so it shows the helper's reading, not the real tree's specs. The real tree's evidence is AC3's unchanged graded count and disposition lines.

### Reuse
`gen_build_index.parse_spec_head` (`tools/memory-tree/gen_build_index.py@59ce2518:804-817`), or the unfenced-line reader it uses, reached the way `check_policy.py` already loads the memory-tree kit. The `reader-coverage-deferred` fixture's existing carrier sub-cases.
