# DEPL-dShippedRelease-120 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-120
**Caused-by:** DEPL-dShippedRelease-120

The builder pass of 2026-12-30, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each case was
run alone by `--case`, which stands in for the leg `emitted ci self-test` and does not replace it.

**Evidences:** DEPL-dShippedRelease-120
- AC1 — `python ci_emit.py --fixture --case apply-not-declared` — `apply` prints `not rendered` and `accepted stop` and exits 0.
  `python -c` over the descriptor by `tomllib` reads `must_exist` as `{kit}/ci/ci_emit.py` on the row of `code = 3`, beside its
  `must_not_exist`. DEPL-dShippedRelease-74 built the case and DEPL-dShippedRelease-89 left the row so.
- AC2 — `python ci_emit.py --fixture --case stop-kit-file-absent` — the stub removes itself from the project and exits 3. `apply`
  exits 1, reads `unclassified`, names the workflow as absent, and no line holds `not rendered`, `accepted` or `ci-not-declared`. By
  deviation the same stub is installed first where it stays, and that is the accepted stop.

**What stood already.** All of S1: the presence, the code and the absence, by three earlier units. `kit.toml` is not changed here. What
is new is the case of S2, and the helper that empties the emitter now takes the text of any stub.

**Seen to miss.** In a scratch clone two breaks of the descriptor were planted, each alone. With `must_exist` cut from the row of exit 3,
`stop-kit-file-absent` missed on its second install: exit 0, the accepted stop. `apply-not-declared` held over that break, so no case
saw it before this one. With the row moved off its code, the first install missed. The unbroken clone held. OWED: the arm
`stop-kit-file-absent` seen red by the main loop, `must_exist` cut out.

**The matrix's rule.** `check_outcome_probes` was called by `python -c`. Over the shipped descriptor it passes the two accepted stops and
the pair, and over the first break it prints `FAIL` on `ci-not-declared`, a run that died before writing. OWED: the leg
`govkit acceptance matrix`, whose guard names no path of this kit, so only a bar told to take it runs it for this change.

**S4.** The two corrections are written in the deviation record that names section 2 S4. The specs of DEPL-dShippedRelease-88 and
DEPL-dShippedRelease-89 are not edited.

**What the case took**, by itself on node d: `stop-kit-file-absent` 3.2 s, two installs in one process. No ceiling moved.

**Not driven.** The whole set of `--fixture`. An `install` and an `update` over an emitter that is gone. `install` runs the code of
`apply`, and `update` asks the same `classify_outcome` and then `outcome_accepted`, which refuses a non-zero exit with no row; `apply`
reads the row's `ok` itself and does not call that second one. The row of exit 4 with the emitter gone, whose presence is the same term.
