# TOOL-dWellOiledMachine-992 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-992
**Caused-by:** TOOL-dWellOiledMachine-992

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py`, `lexicon OK`, and `--suggest <name> --as py.function` `OK` for each of the
eight names this pass adds). The criteria were observed on 2026-12-17 at base `0761bc7ec` with this pass's change
applied, each through the unit's own fixture or a probe of its own code.

Folded by M3, no design change:
- S1: the waived unattended suite's DPR15 case expects `--lease fence unit tFix u1` to exit 2 with the old
  refusal line; S1 admits that form, so the case reads the old behaviour. `tools/unattended/unattended.test.sh` is
  outside this unit's files, and the suite is waived for this build's landing (README rule 8).
- S1: `help/runtime.md`'s holder section said a unit branch is pushed outside the build's fence; it now names the
  unit fence, the `[docs]` rule making the changed push not done until its page is current.
- S1: `door_fixture.py`'s `fenced-push-forged` plant replaced `read_build_fence` with a two-argument lambda; it
  takes the new `unit` argument too, or the case raises.
- S3: `bindings.py`'s fixture wires the door with the node each `write_binding` names as the writing node, so
  every existing fixture write, the runtime selftest's foreign-node binding among them, stays its node's own;
  `door_fixture.py --case binding-node` is the fleet-tag rule's refusal case.
- S3: a decision written on a node with no fleet row carries `fleet-tag: -`, which the door refuses `no-node`,
  as it refuses any write the fleet-tag rule cannot judge.

**Evidences:** TOOL-dWellOiledMachine-992
- AC1 — `unattended.sh --lease fence unit <slug> <id>` in a two-clone scratch remote, `na` holding the unit lease
  `fxQueue u1`, printed `fence — refs/gov/leases/fxQueue/unit/u1 <tip> <beat>`, exit 0; `na`'s `run_build_push`
  of `gov/fxQueue/u1` landed the branch and a beat; after `nb` took the unit lease over, the next push printed
  `build push — not pushed: lease refused · lease refused — live-holder · fxQueue/unit/u1 · node b · …` and the
  remote branch was unchanged (PINNED 2026-12-17). The selftest arm `992 AC1` in `test_queue_fence` holds the
  same case; its RED-first observation is owed to the close.
- AC2 — `enforces` is non-empty on each runtime leg's declaration, read by `tomllib`: five `[[gate_leg]]` rows
  of the runtime kit's `kit.toml` and the two `[[exempt_leg]]` rows of `tools/govkit/registry.toml` (PINNED
  2026-12-17); `python tools/run-gates/leg_factory.py --conform` is the `gate-leg conformance` leg, which the
  role hook refused here, owed to the close. No file changed for S2.
- AC3 — `python door_fixture.py --case life-token` printed
  `door — refused · refs/gov/life/fxFix · token-shape github-token · population lease` after its clean request
  was written, `held`, exit 0; `--case binding-node`
  printed `cross-node` for a `refs/gov/bindings/` write naming node `b` under `--node a`, and wrote the
  supervisor's own with no session set, `held`, exit 0; `git grep -c "refs/gov/bar-red) ;;" -- tools/lib/gov-ref.sh tools/unattended/unattended.sh tools/run-gates/post-merge.sh tools/memory-tree/gov-claim.sh tools/runtime/bindings.sh`
  printed 1 for each file, the five block bodies hashing alike (PINNED 2026-12-17).
- AC4 — `python tools/govkit/steps/node_salt.py --fixture` printed `node-salt: PASS`, exit 0: over the in-memory
  stand-in for `secret_scan`'s store, the up carried the `gov-node-salt` value byte-equal to `node_salt`, kept
  the old entry, the witness exited 0 after it and 1 before, and a second up wrote nothing (PINNED 2026-12-17).
- AC5 — `git grep -n "runtime returns block parity" -- tools/workflows` printed nothing, exit 1, and
  `git grep -l "PARITY_ROWS" -- tools/workflows` listed the five files S5 names (PINNED 2026-12-17).

**Owed to the close (M6):** the RED-first observation of the new arm `tools/runtime/selftest.py` · AC1, staged
against a `run_build_push` unfenced on the unit lease; the legs §7 names, `gate-leg conformance` for AC2 among
them. Neither `door_fixture.py` nor `node_salt.py --fixture` runs under a leg (§7), so AC3 and AC4 rest on the
direct runs above.
