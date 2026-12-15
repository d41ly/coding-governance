# TOOL-dLinkedLibrary-49 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-49
**Caused-by:** TOOL-dLinkedLibrary-49

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-05 from
base `6299b2239d04c829b5b8cf8cc719c85050c8a59a`, each a run of the criterion's own command at the
worktree root, or a scratch fixture repository under `%TEMP%/g49`, removed after. Every line marked
OWED is the main loop's at the close, as are the legs of the spec's Gates section that this ledger
names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-49
- AC1 — `('refused', '') ('passed', '')` — the criterion's own `python -c` printed exactly that (DERIVED by the criterion's own command).
- AC2 — `('unobservable', 'planted exit 2')` — the criterion's own `python -c` printed `('unobservable', 'planted exit 2') ('unobservable', 'planted exit -9') ('unobservable', 'clean exit 3')` (DERIVED by the criterion's own command). OWED: the `New arm:` arm in `tools/memory-tree/gotchas.py#cmd_selftest` seen RED at the close, and the `gotchas selftest` leg.
- AC3 — `None True ('unobservable', 'past 2s') ('unobservable', 'past 2s')` — the criterion's own `python -c` printed exactly that (DERIVED by the criterion's own command). OWED: the `New arm:` arm's `hang leg` case seen RED at the close, and the `gotchas selftest` leg.
- AC4 — `partly-gated` — the criterion's own `python -c` printed `('partly-gated', 'neither a refusal nor a pass was observed — gotchas.py --observe prints why')` (DERIVED by the criterion's own command). The `New arm:` arm's body, run outside the suite over a scratch fixture with the `usage leg` and the `hang leg`, held for both classes on the pass's code, and over the same fixture with HEAD's `cmd_observe` it recorded both as `refused`, status `gated`, so the arm's condition reads RED there (DERIVED from the builder's probe). OWED: that arm seen RED at the close, and the `gotchas selftest` leg.
- AC5 — `unobservable` — `grep -n "unobservable" memory/HYGIENE.md tools/memory-tree/HYGIENE.template.md` found the catalogue sentence in each, its `unobservable` line naming the leg's `ceiling` and its sentence naming a planted exit of 1 as the only refusal and `partly-gated` with the reason printed (DERIVED by the criterion's own command); `memory/HYGIENE.md` is `adopt-memory-tree.sh --render`'s output. OWED: the `kit/dogfood doc parity`, `memory hygiene`, `recall floor` and `recall floor arms` legs at the close.
