# TOOL-dFurnishedOrders-44 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-44
**Caused-by:** TOOL-dFurnishedOrders-44

No merge bar, no self-test suite and no gate leg but the naming lexicon was run in this pass. The observations are probes over scratch target repositories, built under `%TEMP%` and removed, on node d, 2026-12-22, from base `21e147a705`. The arm `check_receipt_home_parity` was called alone, outside its suite, over the step program and over copies of it each carrying a staged break, with bytecode writing off. OWED at the close, none of them run: the gates of the spec's section 7, and the arm's RED-first observation inside `govkit selftest`.

**Evidences:** TOOL-dFurnishedOrders-44
- AC1 — `python tools/govkit/govkit.py apply --target <t> --all` — into a target at prefix `scripts` with memory-recall moved to `scripts/recall`, exited 1 on adopters and renders a bare target cannot satisfy, and wrote its receipt. The compare printed no disagreement and a counts line naming the kits and rows it compared. With the home formula of unit 40 staged into the step it printed `home parity: memory-recall scripts/recall receipt-only` and `home parity: review-harness scripts/review-harness receipt-only`, and the arm failed. It failed too with `{kit}` alone as the home, with the per-kit override ignored, and with a home added that no row sits in, which printed `derived-only`. With `[answers]` `kit` set, `apply` exited 2 and the arm failed naming the refusal.
- AC2 — `DEAD PROBE` — printed over the receipt with every row of a kit whose home moved deleted, over the receipt with no row, over the same receipt read with no per-kit override, and over a second target applied from a `deploy.toml` without the `kit.memory-recall.kit` line.
