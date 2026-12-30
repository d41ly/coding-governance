# DEPL-dShippedRelease-125 — the fix pass of the closing review's round 1, the runtime's and the lander's half

**Serves:** log DEPL-dShippedRelease-125
**Caused-by:** DEPL-dShippedRelease-125

The builder pass of 2026-12-30, node d, from `69cfaaa4cd`, over the brief `2026-12-30-prompt-DEPL-dShippedRelease-125-fix-brief.md` and the
review `2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md`. It ran no merge bar, no self-test suite and no gate
leg but the naming lexicon. Each arm ran alone. Its red was seen in a scratch clone under the temp folder that held this pass's files with
the one repair taken out, and its green in this pass's own tree. Every world is a bare folder and its clones, so nothing reached this
repository's remote.

One line per break: the finding, the arm, the break it was seen RED on, and that it is GREEN with the repair in.

- H1 — `waits_fixture.py --case close-undone` — RED with the wake answering its close's exit and the caller reading anything but a false as done: a close that exits 2, 124 or 3 was run once and never again — GREEN.
- H1 — `waits_fixture.py --case every-wake`, the table: each wake of `WAIT_KINDS` over a stub that exits 2, then one that exits 0 — RED on the same break for `owner-request` and `core-settled` — GREEN.
- H1 — `lifecycle_fixture.py --case request-undone` — RED on the same break, each row; RED again, on its one row, with the test for a newer request taken out: a pause the owner had resumed since was tried again — GREEN.
- H1 — `deploy_fixture.py --case core-wake-held`, a close that met a held landing ticket — RED on the same break: the first sweep read as done and no later one landed the close — GREEN.
- H2 — `intake.py fixture --case landing-text` — RED with the filing's own test out; RED with no test of the text at the read, the plant `any-landing-text`, where words of anybody's own ratified under every origin; RED with the finding unasked, where a refuted one ratified — GREEN.
- H2 — `deploy_fixture.py --case core-routes`, the rows marked H2, over a real disposal: the two confirmed findings ratify and the refuted one does not — GREEN. Its red is the case above, which holds the same three tests.
- M2 — `deploy_items.py --fixture --plant attended-held`, row 126 of `push-main.test.sh` — RED with the test of the prior tip and the tried push out: held back by the queue and by the ticket, each landing read `landed-ungated` and a build left the queue — GREEN.
- M7 — `deploy_items.py --fixture --plant landed-again`, row 127 of `push-main.test.sh` — RED with `nothing-pushed` writing the row `landed`: the entry of the next run went too — GREEN. The third check of `attended-held` was red on that break as well.
- M7 — `deploy_fixture.py --case queue-records-landing`, a records landing run once more by hand — GREEN. Its break is the one above.
- M10 — `cadence.py --fixture`, every plant — RED with the block that reads a row's `landed` event out: the plant `landed-wake` missed — GREEN, each plant held.
- M10 — `selftest.py`, the arm `test_fixture_routes` — RED with the bare `--fixture` of `cadence.py` out: it names that module as one no leg runs — GREEN. It named `spike.py` as well, whose case `env` no leg ran, so `test_spike_env` runs it.
- M9 — `cadence.py --fixture --plant landed-wake`, a landing with a commit of records on top, both pushed ahead of the tick — RED with the tip alone asked about: that landing woke nothing — GREEN.
- M11 — `selftest.py`, the arm `test_cut_session` — RED with the condition on `every-landing` inverted: the daily and weekly rows cut at a session's start and the per-landing ones did not — GREEN.

**M12, the floors of `unattended.test.sh`.** Counted by a direct run of the blocks this build changed and nothing else, every verb a stub, since
the floor counts the assertions that run. One line per unit says how many and in which region. The floor of region two had held the three
parity assertions of DEPL-dShippedRelease-106, which run in region one, so they moved there. The suite did not run, so the counts are not
compared with one of its own.

**The pages of item 7** are written against `41b32cc438`. The same three things are now said in `tools/loop/README.md`, `tools/runtime/README.md`
and `help/runtime.md`.

**Where a repair departs from a spec:** the deviation records 1404, 1405, 1406 and 1407 of this unit.

**What is not done here.** `help/loop.md` says that a landing takes out every tree the build had in the queue, and its table of outcomes does
not say that one which found its commit held takes out only what that commit holds. It is no path this pass declares. The two arms of
`selftest.py` and the bare `cadence.py --fixture` lengthen the leg `runtime selftest`, whose ceiling this pass did not measure again.
