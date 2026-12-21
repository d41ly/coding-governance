# the brief of TOOL-dLeanLanding-5, the closing review's five standing minors

**Serves:** research TOOL-dLeanLanding-5
**Caused-by:** TOOL-dLeanLanding-1

## The prompt

The closing diff review of dLeanLanding converged at round 2 with five items of round 1 still standing: M1, M2, L1, L2 and L3 of `memory/builds/dLeanLanding/reviews/2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1.md`. M8 of the build method batches them into one unit. Spec it, then build it.

## The brief

### Goal

Close the five standing items of the closing review together, so every refusal branch, floor, budget row and branch-naming S-line the build added is held by a check that fails when it breaks, and the one sentence that contradicts the code is corrected.

### Items

1. `memory/builds/dLeanLanding/spec/2026-12-21-spec-TOOL-dLeanLanding-5.md`, a new spec, one mechanism per item [planned TOOL-dLeanLanding-5]
2. `tools/unattended/unattended.test.sh`: the h9b arm's two new fake-listing modes, the gates-green one-pass arm, and the raised floors [planned TOOL-dLeanLanding-5]
3. `tools/run-gates/run-gates.test.sh`: the raised floor for block 9e4 [planned TOOL-dLeanLanding-5]
4. `tools/run-gates/selftest-budgets.txt`: the re-priced rows of every suite the build's arms grew [planned TOOL-dLeanLanding-5]
5. `memory/gotchas/`: the bug class timestamp-units-mixed-in-one-comparison, with the codebase-map claim it owes [planned TOOL-dLeanLanding-5]

### Acceptance

- D1 Each of M1, M2, L1, L2 and L3 has at least one acceptance criterion with its Red when, and each new arm is seen red on its staged break and green on the shipped code.
- D2 No line of `tools/unattended/unattended.sh` or `tools/run-gates/run-gates.sh` changes: the review judged their behaviour correct.
- D3 Specs 1 to 4 are CLOSED and unchanged; the corrected statement of spec 2's S3 lives in this unit's spec.

### Gates

The spec writer's own gates over the spec; the builder's pass legs and checklist over the pass. No slow suite runs without the owner's typed `slow suites:` opt-in, so a measurement that needs one is owed at the close.

### Non-goals

- Any change to the shipped behaviour of the unattended driver or the bar runner.
- Anything under `tools/roles/`, `tools/playbook/` or `tools/gate-lint/`.
- A further review round: this unit is the review's exit and is not re-reviewed.
