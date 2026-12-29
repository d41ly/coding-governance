# DEPL-dShippedRelease-74 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-74
**Caused-by:** DEPL-dShippedRelease-74

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each case was
run alone by `--case`, which stands in for the leg `emitted ci self-test` and does not replace it.

**Evidences:** DEPL-dShippedRelease-74
- AC1 — `python ci_emit.py --fixture --case apply-not-declared` — the deployer's `apply` installs the kit into a scratch project
  with no `[gate_runner.ci]`. It reads `ci-not-declared`, prints `not rendered` beside the workflow's path, exits 0, reports no
  problem and writes no workflow.
- AC2 — `python ci_emit.py --fixture --case apply-render-lost` — a project that declares the table gets its file and reads
  `ci-rendered`. The same project with its default branch unknown gets a refusal: `apply` exits 1 and names
  `.github/workflows/gov-bar.yml` as absent, and no line holds `ci-not-declared`. By deviation, the loss is that refusal.

**What stood already.** DEPL-dShippedRelease-8 landed the row of S1 and, beside it, `ci-rendered`. Neither case existed. What is
new here is the two cases, the presence term of the first row and the `ok` taken off the second.

**What the row still accepts.** An emitter emptied to no bytes was planted under a project that declares the table. It exits 0 and
writes nothing, and `apply` reads `ci-not-declared` and exits 0. So S2 does not hold for that loss. The shipped emitter does not end
so over a declared table: it writes, finds the file unchanged, or refuses. DEPL-dShippedRelease-87, DEPL-dShippedRelease-88 and
DEPL-dShippedRelease-89 are the units that close it, by an exit of the stop's own.

**What `install` prints.** Over the project that asked for nothing it reads the same stop, leaves no order, and closes with
`govkit install — outcome: applied`. The stop is an exit of 0, so it is no line of what an install leaves to its owner. Over the
refusal it closes with `no outcome` and the refusal's own words.

**Seen to miss.** In a scratch copy, with both rows out, each case missed. With the first row out AC1's case missed, and with the
second out AC2's did. With the first row made to accept the refusal's exit both missed. The unbroken copy held.

**The matrix's rule.** `check_outcome_probes` was called by `python -c` over the rows as they landed and over the new ones. It
fails the landed ones twice: the absence alone, and the two stops that disagree about one path. It passes the new ones. OWED: the
leg `govkit acceptance matrix`.

**Not driven.** An `update` over either project: the engine's own readers of the two rows were called instead, and they accept an
exit of 0 with the file and without it, and refuse an exit of 2. The leg's guard names the `ci` folder alone, so an edit of the
descriptor's rows by itself does not select the leg that drives them.
