# DEPL-dShippedRelease-88 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-88
**Caused-by:** DEPL-dShippedRelease-88

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each case was
run alone by `--case`, which stands in for the leg `emitted ci self-test` and does not replace it.

**Evidences:** DEPL-dShippedRelease-88
- AC1 — `python ci_emit.py --fixture --case apply-not-declared` — `apply` over a project with no `[gate_runner.ci]` prints
  `adopter exit 3 — ci-not-declared [accepted stop]` and `not rendered`, exits 0, reports no problem and writes no file.
  DEPL-dShippedRelease-74 built the case and DEPL-dShippedRelease-87 moved its row, so this pass had nothing to add to it.
- AC2 — `python ci_emit.py --fixture --case apply-opting` — over a project that declares the table `apply` exits 0, writes
  `gov-bar.yml` with a job for each platform, and no line holds `landed-but-inert`. By deviation the case drives `update` as well.

**What stood already.** The first sentence of S1, by DEPL-dShippedRelease-87: the row at `code = 3`. The goal's fault, a stop that
hides a lost render or a working run that trips it, was gone with it. `kit.toml` is not changed here.

**One row or two.** Both descriptors were driven over scratch projects. With no row of exit 0, an opting project's install, its update
with nothing changed and its update with a moved pin each exit 0, and so they do with the row. The difference is one case: the file is
gone and the render exits 0 and writes nothing. With the row, `update` prints `REFUSED` and exits 1. Without it, `update` exits 0 on
`outcome: applied`, and nothing else in the deployer refuses it, `check` included. So the row stays, by deviation. `apply` refuses that
loss with the row and without it, by its look at the absent file. Where the file is still there, neither reads an emptied render.

**The word the kit reports.** S2 says `adopted`. `check` reads `landed-unmeasured` for this kit in each state, since its `[check]` holds
a reason and no argv.

**Who reads an exit of `render`.** `classify_outcome` and `outcome_accepted` were called over the shipped rows. An exit of 0 is
accepted with the file and refused without it; 2 is refused; 3 is the accepted stop, with the file or without it.

| Reader | 0 | 2 | 3 |
|---|---|---|---|
| `_cmd_apply`, the adopter's argv, `install` too | goes on to look for the file | fails | accepted stop, `not rendered` |
| `_cmd_update`, the regenerate row | the row decides | refused | accepted, the receipt's record kept |
| `_cmd_update`, a kit the update gains | the row decides | refused | accepted |
| `cmd_mint`, the regenerate row | goes on | fails | fails, until DEPL-dShippedRelease-122 |

The first two rows were driven, 2 by the case `apply-render-lost` for `apply` alone. The third and the fourth were read. The regenerate
step of the bar runs no row with no `stage`, so it never runs this one.

**A project that asked for nothing.** `apply` reads the stop at exit 3, and an update with a moved pin prints `exit 3 (ci-not-declared)`,
keeps the record and exits 0.

**What is left to DEPL-dShippedRelease-89.** The absence term of the stop, with the line that names a file left behind; the emptied
emitter over `apply`; and the project that holds a file of that name of its own, which DEPL-dShippedRelease-125 S25 gives its exit.

**Seen to miss.** In a scratch copy three breaks of the descriptor were planted, and `apply-opting` missed each: the stop back at
`code = 0`, the row DEPL-dShippedRelease-74 was specified with standing alone, and no row of exit 0. `apply-not-declared` missed the
first. The unbroken copy held. OWED: the arm `apply-opting` seen red by the main loop.

**What each case took.** `apply-opting` takes 6.3 s on node d by itself, three of the deployer's verbs in one process, and longer beside
other work. No ceiling moved.

**Not driven.** The whole set of `--fixture`. An update that gains this kit. The minter.
