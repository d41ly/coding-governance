# TOOL-dGradedGrowth-17 — the quoting rows of units 4, 10 and 17 seen red on their breaks and green restored

**Serves:** log TOOL-dGradedGrowth-17 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-10
**Made-by:** lease-dGradedGrowth
**Caused-by:** TOOL-dGradedGrowth-17

`T` is `4bac29a8bd9fc44929734d6be4055892c2f50ae0`, the branch at VERIFYING, whose product files equal those of unit 17's commit. Every red and green below
was made on 2026-12-20 by the main loop, in a detached worktree of `T` outside this one, with the run at VERIFYING.
Each run was the whole suite, `python tools/gate-lint/sh_hygiene.py --selftest`. Each break was written over the
blob at `T` by a script that refused an edit matching other than one place, and the next break began from that blob
again. The green run of `T` read `PASS (407 assertions)`. A row is named by its label in `quoting_cases`.

The code before a unit is its walk grafted in: the module's text from the comment that opens the quote rules down to
`scan_spawn_file`, taken from the commit before the unit, and defined after the walk at `T`, so its names win.
`main` is the code as it stands on `origin/main`, where no literal map is read, staged as a walk that returns no
marks and no certainty.

What this record does not show. A row turned by a cut of the walk is counted from a probe of `read_silent_cuts`
that scores every row under every cut instead of stopping at the first. The suite itself only shows that each cut
turns some row. Unit 10's own-rule cuts of its rules-kept arm name `TRAP_LEAD` and single rules, and those names
are gone since unit 17. The cut probe stands for them, as deviation records of unit 17 say.

**Evidences:** TOOL-dGradedGrowth-4
- seen-red — `shell-hygiene selftest` — red `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the walk replaced by `main`'s reading, no marks and no certainty: the six near-miss rows of AC1
  - Red: all six failed, each counted as a site.
  - Green: all six read ok.
- seen-red — `shell-hygiene selftest` — red `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — each cut of the walk the probe makes, for the four site rows of AC2
  - Red: every one of the four was turned under at least one cut, by its value or by a raise the suite counts as turned.
  - Green: all four read ok.
- seen-red — `shell-hygiene selftest` — red `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the fallback cut from `scan_spawn_file` and the walk made to mark the rest of an unclosed quote, for AC3
  - Red: `after a quote that never closes` failed, counted as a near miss. Two rows of unit 17 failed with it.
  - Green: it read ok.
  - Control: with the fallback cut alone, that row stayed ok, because the walk marks nothing past a quote it cannot close. The two rows of unit 17 failed even so.
  - Control: with the marking alone, every quoting row stayed ok and the cut arm named `not rest` as silent.
- seen-red — `shell-hygiene selftest` — red `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the print of each unclosed source cut from the run, for the run that names a source
  - Red: `the run names each source whose quoting does not close, and no other` failed with no line.
  - Green: it read ok. It failed under `main`'s reading too.

**Evidences:** TOOL-dGradedGrowth-10
- seen-red — `shell-hygiene selftest` — red `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the walk before unit 10, from `6c2f611452388a8c27627f18505fbdae2cecdca1`: the report's rows, the rows found while specifying, the handler rows and the rows the build added
  - Red: thirty-six of the forty-three rows unit 10 added that `T` still holds failed. That is every row of those four arms. The seven rows of the rules kept stayed ok, as their arm says they are green on the code before.
  - Green: every row read ok.
  - Control: the eleven rows of unit 4 stayed ok under this walk.
- seen-red — `shell-hygiene selftest` — red `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — each cut of the walk the probe makes, for the seven rows of the rules kept
  - Red: every one of the seven was turned under at least one cut.
  - Green: all seven read ok.

**Evidences:** TOOL-dGradedGrowth-17
- seen-red — `shell-hygiene selftest` — red `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the walk before unit 17, from `116f733253f3aa4761729678f65562c4d2e314db`: the rows red on the code as it stands
  - Red: sixty-three rows failed: the rows the arm counts and the row whose value unit 17 changed. No row of units 4 or 10 failed.
  - Green: every row read ok. The walk of `244ac77575260ff102b217ab072f47e1abdc9af3` failed the same sixty-three.
- seen-red — `shell-hygiene selftest` — red `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — each cut of the walk the probe makes, for the rows green on the code as it stands
  - Red: every quoting row was turned under at least one cut. Thirteen rows were turned only by a raise, which the suite counts as turned. The probe made two hundred and sixty-eight cuts.
  - Green: every row read ok.
- seen-red — `shell-hygiene selftest` — red `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the row `in a quoted default in a heredoc` taken out of `quoting_cases`
  - Red: `every cut of the quote walk turns a row` failed, naming the cut of `'heredoc'` at line 112 of the walk.
  - Green: it read ok.
- seen-red — `shell-hygiene selftest` — red `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — `read_silent_cuts` returning no cut at once
  - Red: `over one row alone, cuts of the quote walk are named as silent` failed.
  - Green: it read ok.
