# Brief — aDeferredReader: the closing review's minors, batched

**Serves:** research TOOL-aDeferredReader-2
**Caused-by:** TOOL-aDeferredReader-1

## The prompt

> Clear the `policy check` red on `origin/main` (`9dcc07a99` when this was written). Its arm `arm_reader_coverage` in `tools/policy/check_policy.py` finds no reader for three catalogue keys owned by dTotalRecall: `help.atlas`, `memory.map-budget` and `memory.map-overflow`.

> Build unit 2 first

## The brief

### Goal
Close the four items the closing diff review of TOOL-aDeferredReader-1 confirmed (`memory/builds/aDeferredReader/reviews/2026-11-28-review-TOOL-aDeferredReader-1-diff-review-round1.md`, CLEAN WITH FIXES, M1, M2, M3 and L1), promoted at its exit as one batched unit by `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it`, each with the class-level fix the review's skeptic judged and the left-shift the review names.

### Items
1. M1: `run_reader_carried` and `run_reader_deferred` snapshot `sys.modules` and `sys.path` before each `build_carried_repo` call and restore both in full in each sub-case's `finally`: every evicted entry put back, every module first imported during the sub-case dropped. Left-shift: a `policy fixtures` arm that fingerprints `{name: __file__}` of the kit modules in `sys.modules` before and after each case and fails a case that leaves one pointing at a path outside the real kit or one that no longer exists.
2. M2: TOOL-aDeferredReader-1's AC1 cannot pass as written, because its base and built runs resolve different HEADs. This unit's own criterion re-observes AC1's intent with a comparison that covers only what that unit moves (the `reader coverage` lines and the `arm_reader_coverage ·` line), or runs both checkers against one HEAD, and states what each run resolves HEAD to. Left-shift: the `criterion-asserts-what-its-own-command-cannot-show` class gains that a base-against-built criterion names what each run resolves HEAD to.
3. M3: `RC_DEFERRED` gains one sub-case per carrier rule `help/policy.md` states, each the key's only carrier and each seen red when its rule is dropped from `read_key_carriers`: an untracked DEFERRED spec; a tracked file under the owner's `spec/` that `build_spec_file_re` does not match; a carry line inside a fence; a malformed carry line beside a valid one, which raises no Refusal; a header `HDR_RE` does not match; a DEFERRED spec of another build. Left-shift: the `rule-stated-with-no-check-that-fails` class gains that each rule a help page states for a check names the sub-case that reds when the rule is dropped.
4. L1: a sub-case where two specs carry the key and both are DEFERRED, asserting the exact disposition line with both paths sorted and joined by `, `, seen red with `sorted` removed and the carriers inserted in reverse order.

### Acceptance
Each sub-case M3 and L1 add is green at the built commit and red on its staged break. The `policy fixtures` suite runs in one process green with the M1 fingerprint arm armed, and that arm reds at TOOL-aDeferredReader-1's `build_carried_repo` (`dbb85e5e7`), which leaks. The re-observed AC1 shows only the reader-coverage lines moving. `python tools/policy/check_policy.py` still exits 0 on the tree.

### Gates
The `policy check` leg, `policy fixtures` run whole on demand (it is a held kit self-test), and the full bar (`bash tools/run-gates/run-gates.sh`).

### Non-goals
Changing the disposition itself, its printed line, or which keys it disposes; building `gov_map.py` or `gen_atlas.py`; editing `tools/policy/catalogue.toml`, `presets.toml` or `unsummarised-keys.txt`; changing how landed owners or the landed revision are derived; `tools/loop/position.py` and `tools/memory-tree/routed_commits.py`; the `kit-root-threaded` bypass in a full run, which TOOL-aDeferredReader-1 §3 hands to a follow-up.

### Limitations
TOOL-aDeferredReader-1's spec closes before this unit is built and stays frozen, so M2's correction is this unit's criterion and record, never a rev of that spec. The bar does not run `policy fixtures`, a held kit self-test, so the whole-suite run is observed on demand by the main loop.

### Reuse
The review record names each fix and its file:line. `build_carried_repo`, `run_reader_carried`, `run_reader_deferred`, `RC_DEFERRED` and `read_key_carriers` in `tools/policy/check_policy.py` are the seams. The two bug classes are `memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md` and `memory/gotchas/rule-stated-with-no-check-that-fails.md`.

## Owner confirmation

Asked: aDeferredReader's first bar is RED on 8 legs (PINNED, the bar run of 2026-11-28). Three are fixed records (pins, causes, README row). Two are HOST timeouts (policy check, routed commits; spawn cost 18–24x the floor). Two more need spec 1 touched: unpinned figures in the spec, and drift-audit reading TOOL-aDeferredReader-1 as a cited spec that isn't CLOSED. The closing review's 3 mediums and 1 low go to one batched unit, TOOL-aDeferredReader-2. Its M1, the eviction leaking into a full fixture run, can only bite the held `policy fixtures` self-test, which the bar doesn't run. How far before you're asked to land?
Answer: Build unit 2 first

Asked: TOOL-aDeferredReader-2's spec (Tier-1, 10 carrier sub-cases plus a module-state check on the fixture suite) has one open fork, F1. Each carrier rule should name the fixture sub-case that reds when the rule is dropped. Where is that written?
Answer: B: tools/policy/README (Recommended)
