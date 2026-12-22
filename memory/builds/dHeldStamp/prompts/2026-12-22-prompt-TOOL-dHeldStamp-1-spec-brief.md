# Spec brief — TOOL-dHeldStamp-1: a re-render keeps the base's stamp on a row a merge dropped

**Serves:** research TOOL-dHeldStamp-1
**Caused-by:** TOOL-dHeldStamp-1

The unit's `order` verb is 1, and it is the build's only unit. The build's brief is `memory/builds/dHeldStamp/prompts/2026-12-22-prompt-TOOL-dHeldStamp-1-brief.md`. Tier-2: it changes a shipped kit's contract, `write_list`'s stamp rule.

## The brief

### Goal
A merge of main into a build branch, or `push-main.sh --prepare`, that touches no function leaves that function's row in `memory/project/code-purpose-pending.txt` with its sha unchanged, so `ratchet (seed laundering)` stops redding on rows nobody changed.

### The cause, observed at BASE
- `.gitattributes` gives the pending list `merge=ours`. A merge of main into a branch whose list also changed keeps the branch's file, without the rows main added. A later `--prepare` checks out main's tip R and merges the branch onto it; there the merge-base IS R, so git takes the branch's file as a trivial one-side change and never asks the driver.
- The landing's `regen.py --write` then runs `tools/playbook/code_enrich.py#run_population_write`, which writes through `tools/playbook/positional.py#write_list`. That writer keeps a held row's count, sha and disposition, but stamps every key the working file lacks with HEAD's sha and `seeded`, though the compare base (`resolve_compare_base`, the base the ratchet grades against) holds that key with its own sha.
- `tools/memory-tree/ratchet.py#run_seed_laundering` reads that as `re-dated`. Seen: dSettledFork's first prepared merge `2ce32855` re-stamped 19 rows main held at c628af34; its branch tip before the prepare, `f0313538`, lacked them, and its merge-base with `d840c6fe` was `d840c6fe` itself. dGradedGrowth (`818cebdf` to `5d6dbb08`) and dLeanLanding (two rows re-stamped `0430fb43` over main's `aadd5f11`) are the same shape; the hand repairs are commits `23ceb727e0`, `51b0cfbfce` and `fccc04b429`.

### Items
- `tools/playbook/positional.py#write_list`: a key the working file lacks takes the count, sha and disposition the rows at `resolve_compare_base`'s sha hold for it; only a key that base lacks is stamped HEAD's sha and `seeded`. A held row keeps its own values, as today. The base is read only when some key is not held, once per call.
- No base (no remote-tracking ref, a ladder refusal), no home at the base, or a base home that does not parse: fall back to today's HEAD stamp, refusing nothing new; the ratchet still grades the result.
- Read the base through the factory's existing primitives, the way `tools/memory-tree/legacy_ledger.py#compare_to_base` and `tools/memory-tree/ratchet.py#read_base_rows` already do (`resolve_compare_base`, `_run_git`, `_parse_rows`, `_derive_rekeyed_rows` with `read_renames` for a `site` key). Do not edit the inlined `legacy_ledger.py` block: it is byte-identical across three kits under a parity gate. Decide in §10 whether to reuse `ratchet.read_base_rows` (its module imports cleanly; it is memory-tree's, a kit positional already reaches through `load_memory_tree`) or to write the read in `positional.py`, and record why.
- A test that reproduces the defect: a plant in a scratch repository, beside `tools/playbook/code_enrich.py`'s plants or `positional.py`'s fixtures, whichever leg already runs on the bar. The scratch repo has a remote-tracking `refs/remotes/origin/main`, a pending row main added after the branch forked, and a branch whose list lost that row the way `merge=ours` loses it; then the population is re-rendered. The arm asserts the row carries main's sha, and that a key the base lacks still carries HEAD's sha and `seeded`. It must go RED on the old writer by a staged break the main loop observes, so name the break.
- Docs: the docstring of `write_list`, `tools/playbook/README.md` where it describes the population's rendering, and `help/code.md` only if it states the stamp rule.

### Acceptance
- RED on the base, GREEN after: the plant's arm fails on today's `write_list` (the row carries HEAD's sha) and passes on the fix (the row carries main's sha).
- A key the base lacks is stamped HEAD's sha and `seeded`; a held row keeps its count, sha and disposition; with no compare base the writer stamps HEAD's sha and refuses nothing new.
- The push bar is green under `GATE_JOBS=1`, `ratchet (seed laundering)` among its legs, and the build lands through `tools/push-main.sh` with the hook on.

### Non-goals
- No change to `tools/memory-tree/ratchet.py`'s seed-laundering logic.
- No change to the pending list's `merge=ours` attribute, or to any other registry's merge driver or count semantics, including the `merge=rows` count rule behind dLeanLanding's `spawn-idiom-sites.txt` repair.
- No repair of rows already re-dated on other branches.
- No change to `tools/playbook/adopt_instructions.py#write_list_counts` or `tools/memory-tree/gen_build_index.py#add_contract_row`.

### Notes
- No slow suite runs and `GATE_SELFTESTS=1` is never set: the owner typed no opt-in. A unit runs no gate; it runs the test it writes, directly.
- Run `python tools/check-spec-tokens.py --list` on the spec before dating it, so its leg line names every leg its files touched trip, and pin every figure the spec states.
- Prior records: TOOL-dWitnessedBar-61 (a seed never re-dates its rows), TOOL-dTotalRecall-76 (the laundering leg's base and history reads), TOOL-dLinkedLibrary-15 S6 and TOOL-dLinkedLibrary-53 S8 (the pending population and its `merge=ours`).
- Recall terms used: `merge=ours generated ledger code-purpose-pending stamp HEAD sha seeded write_list seed laundering re-dated`.
