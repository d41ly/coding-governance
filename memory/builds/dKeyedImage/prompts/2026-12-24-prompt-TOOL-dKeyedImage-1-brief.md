# Brief — dKeyedImage: a counted pin's `-2` step keys its before-image to its own id

**Serves:** research TOOL-dKeyedImage-1
**Caused-by:** TOOL-dKeyedImage-1

## The prompt

> Open a gov unit, through `/session-kickoff`, gov-spec-writer and gov-builder (it is a shipped-kit edit, so Tier-2), that fixes HIGH finding H1 from `memory/builds/dMendedShelf/reviews/2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md`.
>
> The defect: `tools/govkit/steps/conf_pins_home_dir.py` `cmd_up` ends in `pre.cmd_up(...)` from `tools/govkit/steps/conf_pins_to_ledger.py`. That writes the before-image under the predecessor's id through `derive_step_id`, which yields `<entry>/<pin>-pin-to-ledger` with no `-2` suffix. Consequences: `govkit update --write` stages none of the three `-2` steps' writes (`memory-tree/row-duplicate-pin-to-ledger-2`, `memory-tree/record-unbound-pin-to-ledger-2`, `codebase-map/dossier-decisions-empty-pin-to-ledger-2`), and rollback staging misses them as well.
>
> The skeptics' agreed fix:
> - key the image to the `-2` id;
> - add a `down` verb to `conf_pins_home_dir.py`;
> - repoint the three kit.toml rows' down argv (`tools/memory-tree/kit.toml`, `tools/codebase-map/kit.toml`);
> - add a walk fixture and a rollback fixture that are red against the current step.
>
> Also fold in from the same record:
> - M1: no bar check runs `conf_pins_home_dir.py`.
> - M2: retiring the predecessor rows in `tools/govkit/registry.toml` refuses some rollbacks, and spec TOOL-dMendedShelf-5 is silent on it.
>
> Leave `conf_pins_to_ledger.py` at its frozen blob. Done means:
> - the new arms were observed red at the current tip and pass after the fix;
> - `python tools/govkit/step_gate.py` and `python tools/govkit/upgrade_steps.py frozen` exit 0;
> - the merge bar `bash tools/run-gates/run-gates.sh` is green.
>
> Upgrade-walk is a held slow suite: run it only on the owner's typed `slow suites:`, and otherwise say it is owed.

The prompt arrived from the coordinating session (dMendedShelf's) as this session's task. The base it names is dMendedShelf's branch, `branch/kits-adopter-highs-3f4bb4` at `8674b893e0`, which has not landed on main.

## The brief

### Goal
The three counted pins' `-2` steps write their before-image at their own `-2` id, restore from it with their own down, and are run by an arm in every phase, so `govkit update --write` and `--rollback` stage what the step writes and restores; and the rollback refusal the predecessor's retirement causes is stated and fixtured.

### Items
1. `conf_pins_home_dir.py up` writes the before-image at `<entry>/<pin>-pin-to-ledger-2`, reusing the frozen predecessor's helpers [planned TOOL-dKeyedImage-1]
2. `conf_pins_home_dir.py down` restores from the `-2` image only, and the three `-2` rows' `down` argv name it in `tools/memory-tree/kit.toml` and `tools/codebase-map/kit.toml` [planned TOOL-dKeyedImage-1]
3. An upgrade-walk fixture and a rollback fixture whose conf assigns the pin, red at `8674b893e0`, assert the staged paths, for a fresh adopter and for one whose receipt records the predecessor `applied` (H1) [planned TOOL-dKeyedImage-1]
4. A govkit selftest arm spawns every phase of `conf_pins_home_dir.py`, and its STEP_RUN_EXEMPT row goes (M1) [planned TOOL-dKeyedImage-1]
5. The rollback refusal for a receipt recording a retired predecessor `applied` is stated in the spec and the user-facing help page, and a fixture asserts it (M2) [planned TOOL-dKeyedImage-1]

### Acceptance
- A scratch probe of `conf_pins_home_dir.py up` over a conf assigning `ROW_DUPLICATE_PIN` finds no `-2.before.json` at `8674b893e0` and finds it after the fix; its `down` restores the conf from it.
- The new walk, rollback and selftest arms are observed red against the current program and green after the fix, or, where they sit in a held suite and the owner has typed no `slow suites:`, that run is named owed.
- `python tools/govkit/step_gate.py` and `python tools/govkit/upgrade_steps.py frozen` exit 0.

### Gates
The merge bar, `bash tools/run-gates/run-gates.sh`, green; `step-gate` and `step-rows-frozen` among its legs. The held `govkit selftest` and `upgrade-walk` legs run only on the owner's typed `slow suites:`.

### Non-goals
- No byte of `tools/govkit/steps/conf_pins_to_ledger.py` changes.
- No change to the walk's machinery in `tools/govkit/upgrade_steps.py`: the refusal in `derive_reverse_steps` stays.
- No edit to dMendedShelf's records or specs; its B1, M3 and L1 stay that build's.
- No new gate leg.

### Limitations
- The `-2` rows and `conf_pins_home_dir.py` are frozen once landed: this unit lands with or before dMendedShelf, else the fix ships as `-3` successors.
- Shipped files may not name an adopter.
- Kit self-test suites run only on the owner's typed `slow suites:`.

### Reuse
The seam is the frozen predecessor module, loaded by `conf_pins_home_dir.load_predecessor`, and govkit's before-image helpers `write_before_image` and `write_from_before_image`. The precedent successor is `tools/govkit/steps/spawn_guard_pack.py`, whose `STEP_ID` is its own `-2` id for its up and its down. Recall returned the round-2 record itself and TOOL-dSafePassage-17 (a down's verdict with no before-image) and TOOL-dSafePassage-76 (the retired-row rollback rule).

## Drawn from the session

> Leave `conf_pins_to_ledger.py` at its frozen blob.
— agent, the coordinating session's task, 2026-12-24

## Owner confirmation

Asked: the coordinating session's task, which names the unit, its route and its done line
Answer: Open a gov unit, through `/session-kickoff`, gov-spec-writer and gov-builder (it is a shipped-kit edit, so Tier-2), that fixes HIGH finding H1
