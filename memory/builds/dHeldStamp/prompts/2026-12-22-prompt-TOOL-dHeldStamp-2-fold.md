# Fold — TOOL-dHeldStamp-2: deviation 1 into the spec

**Serves:** research TOOL-dHeldStamp-2
**Caused-by:** TOOL-dHeldStamp-2

## The prompt

Fold deviation 1 of TOOL-dHeldStamp-2 into its spec as a new revision, and cite the build method's closing step by its alias tag; the brief below is the work order.

## The brief

### Goal
FOLD: `memory/builds/dHeldStamp/build/2026-12-22-build-TOOL-dHeldStamp-2-deviation-1.md` into `memory/builds/dHeldStamp/spec/2026-12-22-spec-TOOL-dHeldStamp-2.md`, at the sections it departs from: section 4's staged-break table and AC3's red-when, narrowed to the break that raises only where the base home does not parse. In the same revision, cite the build method's closing step as `doc.build-method#m8-closing-the-build`, the alias row's tag, wherever the spec spells it as the method file's upper-case name followed by `M8`, since the positional leg reds that spelling.

### Items
1. `tools/playbook/positional.py#write_list` gives a key its working file lacks the count, sha and disposition the rows at `resolve_compare_base`'s sha hold for it, and stamps HEAD's sha and `seeded` only on a key that base lacks; a scratch-repository test reproduces the re-dating red on the old writer and green on the fix [planned TOOL-dHeldStamp-1]

### Acceptance
- A scratch repository where main adds a pending row, a branch merged over it under `merge=ours` keeps its own file, and the population is re-rendered through `write_list`: on the old writer the row carries HEAD's sha and `ratchet.py seed-laundering` prints `re-dated` for it; on the fix the row carries main's sha and the leg prints no `re-dated` line. Observed RED on the base and GREEN on the fix, recorded as a seen-red line.
- A key the base lacks is still stamped HEAD's sha and `seeded`, and a held row keeps its own count, sha and disposition.
- With no compare base (no remote-tracking ref), `write_list` stamps HEAD's sha as before and refuses nothing new.
- The push bar is green under `GATE_JOBS=1` and the build has landed through `tools/push-main.sh` with the hook on.

### Gates
The merge bar `GATE_JOBS=1 bash tools/run-gates/run-gates.sh` green at the push boundary, `ratchet (seed laundering)`, `playbook render selftest` and `policy fixtures` among its legs. No slow suite runs and `GATE_SELFTESTS=1` is never set, since the owner typed no opt-in: an arm in a slow suite is observed by a direct check, and the suite is named OWED.

### Non-goals
- No change to `tools/memory-tree/ratchet.py`'s seed-laundering logic.
- No change to the `merge=ours` attribute of the pending list, or to any other registry's merge driver or count semantics, including the `merge=rows` count rule that kept stale counts in dLeanLanding's merge.
- No repair of rows already re-dated on other branches.
- No change to `tools/playbook/adopt_instructions.py#write_list_counts` or `tools/memory-tree/gen_build_index.py#add_contract_row`, whose homes are `merge=rows` or append-only.

