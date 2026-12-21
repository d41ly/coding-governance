# TOOL-dWellOiledMachine-76 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-76
**Caused-by:** TOOL-dWellOiledMachine-76

No merge bar and no self-test suite ran in this pass. Each criterion was observed through `intake.py fixture`, the
unit's own CLI, over scratch repositories, on node a (win32), with this pass's change applied.
The base was `ab61db8d`, on 2026-12-15. <!-- PINNED 2026-12-15 -->

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- S1: `check_intake_ratifies(receipt, repo)` keeps its signature, and a receipt carries no key of its own. The
  key of the record a mailbox receipt belongs to is read by `read_filed_message`, which already finds the
  `<key>.intake` that files a message id. A mailbox message id is filed once (27 S1). The record's key is its
  file's stem, which `write_intake` derived through `request.py key -`, so through `derive_request_content_key`.
  The stored `.md` is redacted and capped, so re-deriving from it would key a different text. No hash was added.
- S2: the refusal is the reason `check_intake_ratifies` returns, so `ratifies` prints it on stderr as
  `intake — <key> · does not ratify · mailbox · proof names <other key>`. The stdout line stays
  `intake — <key> · does not ratify · mailbox`, which 27's `proof` and `act-proposes` cases read exactly.
- §7's New arm is staged as the plant `check-named-ref-only`. It swaps `check_intake_ratifies` for 27 S3's rule
  alone: a mailbox proof that `--request-check` proves ratifies, whatever text it proves.

**Evidences:** TOOL-dWellOiledMachine-76
- AC1: `python intake.py fixture --case borrowed-proof` filed the owner's text under its own key and published
  that key's request ref. That intake ratified, which shows the ref is valid. Other words were then filed with
  `--proof` naming the owner's key. `ratifies` exited 1 and printed
  `does not ratify · mailbox · proof names <owner key>`. Both checks were ok, and the case exited 0.
- AC1 red: the same case under `--plant check-named-ref-only` printed `FAIL` on the borrowed check. The borrowed
  intake read `ratifies · mailbox`, exit 0, and the case exited 1.
- AC2: `python intake.py fixture --case proof` exited 0. The verbatim intake, its own key as `proof`, printed
  `ratifies · mailbox`. The forged ref was still refused with `unproven: proof`.
- Regression: `--case act-proposes` and `--case origins` each exited 0.
- Each fixture command was bounded by `timeout`. <!-- PINNED 2026-12-15 -->
  - The bound: 280 s. <!-- PINNED 2026-12-15 -->
  - The tool call's bound: 600000 ms. <!-- PINNED 2026-12-15 -->

Owed at the close, by the main loop:

- The §7 New arm in `tools/runtime/selftest.py`'s `test_intake`: the pair `check-named-ref-only` /
  `borrowed-proof`. Its RED observation is under the staged break, and GREEN is with it restored.
- The `runtime selftest`, `runtime points registry`, `policy fixtures` and `memory hygiene` legs (§7).
