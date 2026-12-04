# Fix — aLoweredFloor: arm 15's stub parent declares in its guard the files it reads

**Serves:** research TOOL-aLoweredFloor-6
**Caused-by:** TOOL-aLoweredFloor-6

## The prompt

> Run slow suites

The owner's answer on 2026-12-04 to the question of how the landing should proceed, after the pre-push bar refused the push. The owner then typed the opt-in `slow suites: all`, and the main loop ran the four owed suites at `4bcf07ff9`. This brief replaces `2026-12-04-prompt-TOOL-aLoweredFloor-6-fix-2`: that pass, run `wf_1458277d-5bf`, returned a divergence, and its diagnosis stands.

## The brief

### Goal
Close the canary red at `4bcf07ff9`. Arm 15f of `tools/run-gates/run-gates.test.sh` fails three assertions, not two. One is its control: `scope: control, the parent is reused: no line matched /^GATE reuse big  /`. The second bar of 15f prints `run-gates: reuse — big is quarantined until its manifest row changes`, then runs `big` and scopes `kid`. The runner is right to do so.

The cause is arm 15's fixture. The stub parent `big` reads `bad/`, but its guard names `watched/` only. Since TOOL-aLoweredFloor-3, a guarded leg's key covers its row, its entry script and its guard, so `big`'s key ignores `bad/`. In 15b the planted `bad/one` turns `big` red under the key that holds 15a's cached `ok`. The cache-disagreement block then quarantines `big`'s row, and that quarantine lasts into 15f.

### Items
1. Arm 15's setup in `tools/run-gates/run-gates.test.sh` declares what its stub parent reads. Add `bad/` to `big`'s guard in the stub manifest, or make the smallest setup change that leaves no quarantine of `big` at 15f. Choose by which keeps the assertions of 15a to 15e meaning what they say today. The assertions of 15f are not edited.
2. No runner change. `tools/run-gates/run-gates.sh`, `tools/run-gates/pass_legs.py`, `KIT_RUN_GATES_VERSION` and the README stay as they are, unless the pass finds a runner fault, which it then returns as a divergence.
3. The suite's assertion floor moves only if the count of pass lines changes.
4. The unit's acceptance ledger records what the pass observed. It states that the canary suite's run is the main loop's.

### Acceptance
A fixture bar reproduces 15b then 15f's two bars over the stub pair, outside the suite. Run the runner directly in a scratch repository built as arm 15 builds it. Against the setup at `4bcf07ff9` it shows the quarantine line and no `GATE reuse big`. With the edited setup it shows `GATE reuse big` in 15f's second bar and no quarantine line. The main loop then runs the canary suite.

### Gates
`run-gates canary` · the pass legs. The pass runs no suite and no bar beyond its own fixture bars. The main loop re-runs the canary suite on the owner's typed opt-in.

### Non-goals
No change to the runner, to which pairs are proven, or to `tools/run-gates/scope-proof.txt`. No change to the two inherited suite reds: evidence AC2 (`GATE_CAUSE`) and the gov canary's map claims on the `portability` legs, both red on main at `6dbd38193`.

### Limitations
The fixture bar stands in for the suite's own run, which is the main loop's.

### Reuse
Arm 15's setup and its helpers `write_so_commit`, `run_hv_bar` and `read_hv_record` in `tools/run-gates/run-gates.test.sh`.

## Drawn from the session

> The parent was never reused. It ran, so scoping the child was the correct behaviour.
— gov-builder, run `wf_1458277d-5bf`, the divergence on the second fix brief
