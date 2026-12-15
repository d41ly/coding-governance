# TOOL-dLinkedLibrary-65 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-65
**Caused-by:** TOOL-dLinkedLibrary-65

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-05 from
base `d312ea64c2b698cd98a3270dc6d3e5d1285f9afb`, each a run of the criterion's own command at the
worktree root or a scratch install under `%TEMP%/mf65`, that variable resolved through `cmd` before bash used it, and
removed after. Every line marked OWED is the
main loop's at the close, as are the legs of the spec's Gates section that this ledger names nowhere
else.

**Evidences:** TOOL-dLinkedLibrary-65
- AC1 — `declare -F region` — the three greps at the pass's edits each printed one line, the guard's number one greater than the `# <<< region_sh` marker's and less than the `block=$(region` read's (DERIVED by the criterion's own commands). OWED: the `micro-format definitions` and `govkit acceptance matrix` legs at the close.
- AC2 — `region_sh block is absent` — the gate copied alone to `gov/` of a scratch git repository holding the tip's `coding-governance-agents.template.md` exited 0 as shipped; S2's stripped copy, built by the awk pass unit 55's arm in `tools/check-microformats.test.sh` uses, exited 2 printing `check-microformats: the inline region_sh block is absent, ...`; with the tip's `tools/lib/region.sh` at `gov/lib/region.sh` it exited 0 (DERIVED from the builder's probe). The same strip over the HEAD gate exited 2 printing the fence-pair refusal and no `region_sh` line, so the new assertion's condition reads RED there (DERIVED from the builder's probe). OWED: the `New arm:` arm in `tools/check-microformats.test.sh` seen RED at the close, and the `micro-format gate selftest` leg.
- AC3 — `FLOOR_ASSERTIONS` — `grep -c 'region_sh block is absent' tools/check-microformats.test.sh` printed 1 (PINNED, one assertion) and the floor line reads one above its value at the pass's start (DERIVED by the criterion's own commands). OWED: the `micro-format gate selftest` leg at the close, which runs the raised floor, and the `memory hygiene` and `spec tokens (a spec's own names resolve)` legs.
