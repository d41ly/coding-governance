# TOOL-dEarlyRed-8 — acceptance ledger

**Serves:** log TOOL-dEarlyRed-8
**Made-by:** lease-dEarlyRed
**Caused-by:** TOOL-dEarlyRed-8

No merge bar, self-test suite or gate leg ran in this pass. Every observation below is the builder's
pass-time probe on 2026-12-14 in its pass tree, cut from base `7bd0a9afd`, where the runner is still
blob `40e740f0` and the suite `8fe72266`, the blobs at the review's `4fb28718`. AC1 and AC2 run the
merge bar's runner in a fixture, which a role agent may not run, so each is owed to the main loop at
the close; arm 7c's silent-red sub-case of `run-gates.test.sh`, the `New arm:` of §7, is AC1's case
and is owed its RED-first observation there too. In their place the builder lifted the cached `fail`
arm's body from the runner by line range, with `read_offender_set` by name, into a scratch probe
under `D:/tmp/claude/s/066523575844/scratchpad/dEarlyRed/wf/u8`, and drove it over pairs of
run-record copies that each open with the `# run-gates | leg NAME | exit RC` header, once with this
pass's runner and once with the base's.

**Evidences:** TOOL-dEarlyRed-8
- AC1 — `silent` — the lifted arm, over two header-only copies with exit 1 at both ends, read `DEAD PROBE · R's output normalises to nothing while it exits 1, cached from run run7` with this pass's runner and `INHERITED` with 0 offenders with the base's. An empty body at R beside text at L read R's reason, and an empty body at L beside text at R read `L's output normalises to nothing while it exits 1 (KF14)`; the base read both MIXED. The fixture run of the bar at B, and its no `R worktree` line, is owed to the main loop.
- AC2 — `INHERITED` — the lifted arm, over two copies whose body is `bad` and whose headers read exit 1 at L and exit 2 at R, read `INHERITED · byte-identical output at L and at R's cached run run7` with this pass's runner and MIXED with inherited 1 and own 0 with the base's. The fixture run with a data file holding the exit code is owed to the main loop.
- AC3 — `cmp -s` — `git grep -n -e 'normalises to nothing' -e 'cmp -s' -e 'tail -n +2' -- tools/run-gates/run-gates.sh` printed, between line 5447 holding `if [ "$cst" = fail ]` and line 5482 holding `# ---- THE R RUN`, both inside `derive_attribution` (5388): `tail -n +2` at 5456 and 5457, `normalises to nothing` at 5461 and 5464, and `cmp -s` at 5466, with no `tail -n +2` line after it.
- AC4 — `normalises to nothing` — `git grep -n 'normalises to nothing' -- help/bar-attribution.md tools/run-gates/README.md` printed two lines in the help page, its cache table's two DEAD PROBE rows, and three in the README, two of them in "The attribution cache".
- AC5 — `memory/project/shell-role.txt` — `python tools/gate-lint/sh_hygiene.py --shell-role --measure . tools/run-gates/run-gates.sh tools/run-gates/run-gates.test.sh` printed 4005 and 3440, the second fields of the two rows, whose last fields name `2026-12-14-build-TOOL-dEarlyRed-8-widen-7` and `2026-12-14-build-TOOL-dEarlyRed-8-widen-8`. The spawn-idiom scan's counts for both files equalled their rows, so no spawn-idiom row moved.
