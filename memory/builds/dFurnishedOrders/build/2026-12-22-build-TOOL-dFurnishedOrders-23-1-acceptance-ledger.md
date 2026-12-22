# TOOL-dFurnishedOrders-23 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-23

No merge bar, no self-test suite and no gate leg but the naming lexicon was run by this pass, and `check_roles.py` was not run. The observations are a scratch probe over a fixture repository under `%TEMP%`, holding copies of this tree's hook, its sibling kits and the rendered `.claude/roles.json`, on node d, 2026-12-22, from base `806c87f73c`. The probe is no copy of the suite; the suite's own pair generator was run by itself and yielded the same pairs. OWED at the close: the gates of the spec's section 7, `check_roles.py`, `tools/roles/answered-calls.test.sh` itself, and the RED-first observation of its FO23 arm, staged by keying `deriveAnswer`'s exemption on `verifies` again.

**Evidences:** TOOL-dFurnishedOrders-23
- AC1 — `tools/roles/answered-calls.js#deriveAnswer` — AMENDED by the merge of the two reviewers: `gov-reviewer`'s read of the range under `### input:spec` exited 0 and the session's file gained no line, and the same payload as `gov-builder` exited 2 on a `refused` record. The hook of the base commit exited 2 on the reviewer's payload.
- AC2 — `tools/roles/answered-calls.js#deriveAnswer` — AMENDED by the same merge: `gov-tester`, the verifier whose handed criterion is off its `subject-reads`, exited 2 on a `refused` record under `### input:spec` and 0 with no record under `### input:diff`; `gov-reviewer` exited 0 under `### input:diff`.
- AC3 — `tools/roles/answered-calls.js#deriveAnswer` — with `gov-skeptic`'s `subject-reads` absent, a bare string or a list holding a number, the range under `### input:diff` exited 2 each time, and the record held one `refused` line and no `hook-failed` one.
- AC4 — `tools/roles/answered-calls.test.sh` — a `bash` loop over every role of the index and every `input:` slot of its `reads` line exited 0 with no record for each subject pair and 2 with a `refused` record for each other pair; every role whose `verifies` is not empty had a subject pair. `grep -c "input:claim"` printed 0, which it did before this pass too, as the deviation record says.
