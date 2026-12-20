# TOOL-dGradedGrowth-5 — the observations dFreeFlow's units 13 to 15 owed, made by probe and plant

**Serves:** log TOOL-dGradedGrowth-5 TOOL-dFreeFlow-13 TOOL-dFreeFlow-14 TOOL-dFreeFlow-15
**Made-by:** lease-dGradedGrowth
**Caused-by:** TOOL-dFreeFlow-13

`T` is `1df6eca1138b8819d3639fff651f429910894044`, the branch tip with units 1 to 4 of this build committed. No suite
ran, whole or in part: no `*.test.sh` file, no slice of one and no self-test flag. Every red and green below was
made on 2026-12-20 in a scratch clone of `T` outside the repository, deleted at the end. Each break is one edit a
script refused to write unless it matched exactly one place, and each was undone before the next.

What this record does not show. A direct probe shows that the break reds the code an arm grades and that the text
the arm asserts is the text the code prints. It does not show that the arm is reached in its suite, so every such
arm stays named in `TOOL-dGradedGrowth-6`. `seen_red.py --build dFreeFlow` reads that build's own records alone, so
it does not see the lines here. O1 to O4 are plain bullets and not seen-red lines, since the roles suite's own arm
was not run: the dispatch forbids a slice of a suite, and deviation 4 of this unit records it.

The two `tags positional selftest` lines are read by leg, so `seen_red.py --build dGradedGrowth` now calls that leg
recorded. They show the `positional-handed` rows alone. The three arms `TOOL-dGradedGrowth-3` added to the same leg
were not observed here and still owe their own lines.

O1 to O4 ran `handoff.py render` and `check_roles.py --root` by their own command lines over a second clone holding
the break, with a build `tFix` planted in it. O5 ran the plant through `gov_tag.py`, and the probe compared its exit
and output with each row's two fields. O6 to O8 ran in a clone beside the first. O9 evaluated the harness in `node`
under stub hooks. O10 and O11 sourced the clone's own driver in a subshell; O10 replaced the family reader, the
sequence reader, the ask read-back and the view render by stubs.

**Evidences:** TOOL-dFreeFlow-13
- O2, `arm 53`, by direct probe, the suite's arm not run. Break: `render_handoff` without its `render_policy_blocks` call.
  - Red: gov-builder's render, with `build.divergence = "hand-back"` committed, exited 0 and held no `### build.divergence` block.
  - Green: it held one, reading `hand-back`.
  - Control: gov-tester's render held no such block either way.
- O3, `arm 54`, by direct probe, the suite's arm not run. Break: `add_defect` returns at once where its rule is `R17`.
  - Red: the tuple emptied (AC5), the unit harness with the key's spelling removed (AC6) and two uncited members added (AC7) each left exit 0 and no R17 line. So did the case `TOOL-dGradedGrowth-2` added, a key cited after a code span wrapped over two lines.
  - Green: AC5 printed one line naming `gov-builder.agent.md` and `build.divergence`; AC6 one naming `unattended-unit.js`, the workflow build and the stage builder; AC7 two naming `roles_lib.py`; the wrapped case one naming `gov-tester.agent.md`.
  - Control: the clean tree printed `R17 1 citation(s) over 3 route(s)` and no R17 line either way. Arm 54's unarmed, overlay and excluded cases belong to `TOOL-dGradedGrowth-2` and were not probed here.

**Evidences:** TOOL-dFreeFlow-14
- AC4 — `bash tools/roles/adopt-roles.sh --check` — O12, an owed green, run by the main loop at `T`: it exited 0, last line `render_agents: 12 agent type(s) and 1 index graded`; and `bash tools/unattended/adopt-unattended.sh --check` exited 0, last line `unattended: in sync (skill rendered from template + .unattended.conf)`.
- O1, the two `FF14` rows of `arm 51`, by direct probe, the suite's arm not run. Break: the `### inputs` skip tests the keys the role's `reads` declares, not `handed_reads`.
  - Red: the item over a brief with no Non-goals opened ``Handed above: `input:spec`, `card:route`, `brief:non-goals`.``; the item requiring `field.brief.non-goals` exited 0.
  - Green: the first opened ``Handed above: `input:spec`, `card:route`.`` and named `brief:non-goals` on its `Not supplied, optional:` line; the second exited 1 naming `field.brief.non-goals`.
- O4, the first row of `arm 55`, by direct probe, the suite's arm not run. Break: the branch of the R5 warn path that files `grew from` is never taken.
  - Red: gov-spec-writer grown past its budget since `origin/main` exited 0 with `BUDGET WARN — role-body · tools/roles/agents/gov-spec-writer.agent.md · 13386 bytes over 9306`.
  - Green: it exited 1 with one R5 line, `its source grew from 4612 to 8708 bytes since 74861469 (origin/main tip)`.
  - Control: the same role with only its budget lowered was a `BUDGET WARN` note either way.
- seen-red — `routed-commits selftest` — red `1df6eca1138b8819d3639fff651f429910894044` — green `1df6eca1138b8819d3639fff651f429910894044` — O6, the plant `cutoff-unfolded` run alone: `read_host_lines` without its `read_unfolded_records` call
  - Red: `--plant cutoff-unfolded --host routed-commits` exited 0 with no `is not folded into its spec` line.
  - Green: it exited 1 with one, naming `2026-10-21-build-FIX-dFixE-1-deviation-5` and `FIX-dFixE-1@rev-1`.
  - Control: `--plant cutoff-recorded --host routed-commits` exited 0 under O6, O7 and O8 and restored.
- seen-red — `routed-commits selftest` — red `1df6eca1138b8819d3639fff651f429910894044` — green `1df6eca1138b8819d3639fff651f429910894044` — O7, the plant `cutoff-stale` run alone: the `StaleHeader` handler of `read_cutoff_builds` continues
  - Red: it exited 0.
  - Green: it exited 2, `memory/builds/dFixS/README.md opens a front-matter header that does not parse`.
- seen-red — `routed-commits selftest` — red `1df6eca1138b8819d3639fff651f429910894044` — green `1df6eca1138b8819d3639fff651f429910894044` — O8, the plant `cutoff-nofm` run alone: the `Problem` handler of `read_cutoff_builds` raises `Unmeasured`
  - Red: it exited 2, nothing measured, naming `memory/builds/dFixN/README.md`.
  - Green: it exited 0.
- seen-red — `unattended-build self-test` — red `1df6eca1138b8819d3639fff651f429910894044` — green `1df6eca1138b8819d3639fff651f429910894044` — O9, the `FF14` AC3 row, by direct probe, the suite's arm not run: the last-unit clause cut from the fold text
  - Red: the returned `fold` read `never before it. List them with`.
  - Green: it read `never before it, or before the build's close where no dispatch follows. List them`.
- seen-red — `unattended-build self-test` — red `1df6eca1138b8819d3639fff651f429910894044` — green `1df6eca1138b8819d3639fff651f429910894044` — O9, the two `FF14` AC15 rows, by direct probe, the suite's arm not run: the proceed-recorded text replaced by the hand-back text
  - Red: the prompt read `Write no path outside it. Where you need one, stop`, so both rows failed.
  - Green: it read `Write no path outside it but this unit's own deviation records,` with the record path under `mem/builds/tBFix/build/`.
- seen-red — `unattended-build self-test` — red `1df6eca1138b8819d3639fff651f429910894044` — green `1df6eca1138b8819d3639fff651f429910894044` — O9, the two `FF14` AC16 rows, by direct probe, the suite's arm not run: `buildDir` read from `indexOf('/builds/')`
  - Red: no `fold` was returned, and the log said the spec path `lies under no builds/tBFix/ folder`.
  - Green: the `fold` held `':(glob)builds/tBFix/build/*-build-A-tBFix-1-deviation-*.md'` and the log `fold: ordered`.
  - Each of the three O9 breaks failed the rows it names and no other.
- O10, the filer's two declines, by direct probe, the suite's arm not run. No leg runs its suite.
  - Red with the `case "$risk" in` decline cut: deviation-4, whose two `Risk` lines read editorial and then loosening, was filed as a third ask, and its `not filed` line was gone.
  - Red with the empty-`$sha` decline cut: deviation-5, staged and in no commit, was filed with nothing after `git revert --no-edit`, and its `not filed` line was gone.
  - Green: `Risk reads 'editorial', not filed` and `in no commit, so no revert names its pass; not filed` printed, no ask named either record, and the count line read `5 record(s) of tFix, 2 loosening or breaking, 2 filed or reused`. Both breaks moved that line to `3 loosening or breaking, 3 filed or reused`.
  - Control: the committed loosening and breaking records were filed throughout.
- O11, the `pass_commit` pair, by direct probe, the suite's arm not run. No leg runs its suite. Break: the selector's `check_deviation_path` call cut.
  - Red: it printed the commit holding only the unit's own deviation record.
  - Green: it printed the work commit.
  - Control: with a sibling unit's record in that commit it printed that commit either way.

**Evidences:** TOOL-dFreeFlow-15
- seen-red — `tags positional selftest` — red `1df6eca1138b8819d3639fff651f429910894044` — green `1df6eca1138b8819d3639fff651f429910894044` — O5, the `positional-handed` rows read off the plant's own run: `read_handed_lines` maps no line
  - Red: rows 6 to 10 failed, the three `positional — handed:` lines, `3 handed copies` and `the handoff's rows:`.
  - Green: all ten rows read ok, the plant exiting 1 as each row asks.
  - Control: rows 1 to 5, which name an unlisted reference, stayed ok, so this break cannot fail them.
- seen-red — `tags positional selftest` — red `1df6eca1138b8819d3639fff651f429910894044` — green `1df6eca1138b8819d3639fff651f429910894044` — O5, the same rows: `read_handed_lines` maps every line of a handoff
  - Red: rows 3 and 4, the handoff's own two citations, failed, and so did rows 9 and 10, its count and its list of rows, which the spec does not list.
  - Green: all ten rows read ok.
  - Control: rows 1, 2 and 5, of the brief and the fold record, stayed ok under both breaks, so neither shows them able to fail.
