# TOOL-dFurnishedOrders-47 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-47
**Caused-by:** TOOL-dFurnishedOrders-47

No merge bar, no self-test suite and no gate leg but the naming lexicon was run in this pass. The observations are probes over scratch target repositories, built under `%TEMP%` and removed, on node d, 2026-12-22, from base `a3d635ca1c`. `scan_apply_outcome` was called over the captured output of two real applies, and the arm `check_receipt_home_parity` was called alone, outside its suite, with bytecode writing off. OWED at the close, none of them run: the gates of the spec's section 7, and the arm's RED-first observation inside `govkit selftest`.

**Evidences:** TOOL-dFurnishedOrders-47
- AC1 — `python tools/govkit/govkit.py apply --target <t> --all` — into a target at prefix `scripts` with memory-recall moved, exited 1 after its final receipt step. The rule proceeded and printed `home parity: apply exit 1`, its count the total that `apply` printed, naming check-agent-cap-restatement, playbook-render, process-monitor, review-harness and unattended, which are all the entries those problem lines quote. agent-instructions, which the spec's dated probe saw, raises no problem at this base. The arm then compared the receipt and passed. With the rule staged to fail on every nonzero exit, the arm failed.
- AC2 — `apply exit 2` — named with the seeded-token refusal over a target whose `[answers]` sets `kit`. The first run's output with its receipt step line removed, at exit 1, failed naming `no final receipt line`, and so did a receipt file that was not there and an exit 3. With the rule staged to tolerate the missing line, the arm's own case for it failed.
- AC3 — `grep -n "^govkit selftest" tools/run-gates/selftest-budgets.txt` — printed a budget over the formula of S3, the note naming `1065` and the seconds `apply` took in this pass.
