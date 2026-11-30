# Revision — aDeferredReader: TOOL-aDeferredReader-2 F1 resolved as B

**Serves:** research TOOL-aDeferredReader-2
**Caused-by:** TOOL-aDeferredReader-2

## The prompt

> Clear the `policy check` red on `origin/main` (`9dcc07a99` when this was written). Its arm `arm_reader_coverage` in `tools/policy/check_policy.py` finds no reader for three catalogue keys owned by dTotalRecall: `help.atlas`, `memory.map-budget` and `memory.map-overflow`.

> Build unit 2 first

## The brief

### Goal
Mark §7 F1 of `memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-2.md` RESOLVED as option B, the owner's answer "B: tools/policy/README (Recommended)": the README's deferred-disposition paragraph names each rule's sub-case, the help page is unchanged, and S5, §3, AC6 and §6 stand as written.

### Items
1. Mark F1 `RESOLVED (owner, 2026-11-28): B` in place, quoting the owner's answer; bump the rev and add the revision-log line naming this record; change no other text of substance.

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

