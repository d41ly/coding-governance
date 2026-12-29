# DEPL-dShippedRelease-87 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-87
**Caused-by:** DEPL-dShippedRelease-87

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each case was
run alone by `--case`, which stands in for the leg `emitted ci self-test` and does not replace it.

**Evidences:** DEPL-dShippedRelease-87
- AC1 — `python ci_emit.py --fixture --case render` — a project with no `[gate_runner.ci]`, and one with no `deploy.toml`, reads
  `ci emit — not declared`, exits 3 and gains no file. The project that holds the table gains `gov-bar.yml` at exit 0. `render` run
  by its own command over a scratch repository exits 3 too.
- AC2 — `python ci_emit.py --fixture --case refusals` — a `gov-bar.yml` with no marker, with the marker on a later line, with a
  longer first line and with nothing in it exits 2 under a declared table, and each keeps its bytes. DEPL-dShippedRelease-8 built
  the case, and it held unchanged. With no table such a file exits 3 and stays, by deviation.

**What the deployer prints between this unit and the next.** With the exit moved and the outcome row left at 0, a project that asked
for nothing was driven through three verbs. `apply` and `install` end at exit 1, on `its adopter exited 3 — unclassified` and on the
absent workflow, and `install` closes on `no outcome`. `update` ends at exit 1 on `no declared outcome accepts that` and does not
stamp the receipt again. So the row moved here, by deviation. With it `apply` and `install` print
`adopter exit 3 — ci-not-declared [accepted stop]` and `not rendered`, `update` prints `exit 3 (ci-not-declared)`, and each exits 0,
the last two on `outcome: applied`.

**A project that holds a file of that name and asked for nothing.** With this row `apply` and `update` exit 0 and leave its bytes, as
they did before. With the row as DEPL-dShippedRelease-88 states it, whose probe wants the file absent, both end at exit 1 and name no
reason. A file an earlier render left behind is accepted too, until DEPL-dShippedRelease-89 gives it its line.

**A render that is lost.** An emitter that exits 0 and writes nothing, under a declared table, ends `apply` at exit 1 naming
`gov-bar.yml`, and `update` at exit 1 where the file was gone. Both were read by a scratch probe. DEPL-dShippedRelease-89 plants the
case.

**Seen to miss.** In a scratch copy the reserved code was made 0: `render` and `apply-not-declared` missed. The refusal was made to
exit by the reserved code: `refusals` and `apply-render-lost` missed. The row was put back at 0: `apply-not-declared` missed. The
unbroken copy held. OWED: the arm seen red by the main loop.

**The minter stops.** Gov's own `deploy.toml` holds no `[gate_runner.ci]`, so `render` exits 3 in gov's tree. `cmd_mint` was called
over a scratch clone that holds this change: it raised the kit's version, printed `FAILED · regenerate exited 3` and answered 1. No
landing that moves this kit can be prepared until DEPL-dShippedRelease-122 lands.

**The matrix's rule.** `check_outcome_probes` was called by `python -c` over the new rows and names no fault in them. OWED: the leg
`govkit acceptance matrix`.

**Not driven.** An opting project through `install`. The whole set of `--fixture`.
