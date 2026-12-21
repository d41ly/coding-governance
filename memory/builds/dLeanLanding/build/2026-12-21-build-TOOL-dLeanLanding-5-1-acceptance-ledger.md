# TOOL-dLeanLanding-5 — acceptance ledger

**Serves:** log TOOL-dLeanLanding-5
**Made-by:** lease-dLeanLanding
**Caused-by:** TOOL-dLeanLanding-5

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is
the builder's pass-time probe of this unit's own code on 2026-12-21, node d, from base `20c58e8e`. The h9b
probe builds the arm's fixture at a short path under the temp root, cuts the fake generator's body from the
suite as edited, sources the driver whole, slices the arm's functions out of it and lays the arm's doubles
over them, as the suite does, and reports with its own lines. The tLn probe cuts unit 4's fixture builders
and `seed_gates_run` from the suite as definitions and runs the driver as a process. Each staged break was
made in the working tree's `tools/unattended/unattended.sh`, observed, and reverted by `git checkout`, and
`git diff --exit-code` then read the file unchanged. The two new suite arms are owed their RED-first run in
the suite at the close, and the suite's run is owed on the owner's typed `slow suites:` opt-in.

**Evidences:** TOOL-dLeanLanding-5
- AC1 — `FAKE_LISTING=count` — over `alpha,alpha two,beta,gamma,beta` the output held three lines opening `gates-green: the declared ask generator's listing did not read, so each candidate is read back alone, as before: ` with the reasons `the listing's examined line does not count its 3 row(s)`, `4 row(s)` and `5 row(s)`; the tRun backlog held two SEV rows, ARCH-tRun-1 for beta and ARCH-tRun-2 for gamma, and the second beta printed `ask ARCH-tRun-1 already OPEN HIGH for suite beta ... · reused`; `load_ask_listing` called directly returned 1 with `AL_STATE=failed`. With the examined-count block deleted the count read 0, the backlog held three SEV rows, the reused line was absent and `load_ask_listing` returned 0 with `AL_STATE=read`, while `fail` and `bad` read three lines and two rows as before.
- AC2 — `FAKE_LISTING=late` — over the same rows the output held three failure lines with the reason `the declared ask generator exited 3 after 0s`, the backlog held the same two SEV rows and the second beta reused ARCH-tRun-1. With the `if [ "$rc" != 0 ]` line deleted the count read 0 and `load_ask_listing` returned 0 with `AL_STATE=read`, while `fail`, `bad` and `count` read as before.
- AC1 — `ROOT` — with ROOT unset, as `--shard 8/8` leaves it at h9b, every mode read five DEAD PROBE failure lines and no SEV row, and a sourced `run_bounded echo hi` printed `ROOT: unbound variable` and returned 127; with `ROOT="$h9b_dir"` held local in `run_h9b` the four modes read as above. Deviation ten records it.
- AC3 — `grep -n -e FLOOR_ASSERTIONS= -e FLOOR_SHARD_8= tools/unattended/unattended.test.sh` — read the effective `FLOOR_ASSERTIONS=4454` and `FLOOR_SHARD_8=1540`, each under three RAISED comments naming TOOL-dLeanLanding-5: 19 for TOOL-dLeanLanding-1's h9b, 8 for the S1 modes and 2 for the S4 arm. Whether each raised floor reds with h9b deleted is owed at the close by a run of shard 8.
- AC4 — `grep -n '^FLOOR_ASSERTIONS=' tools/run-gates/run-gates.test.sh` — read 626, under the comment `619 -> 626, TOOL-dLeanLanding-5: block 9e4's seven, TOOL-dLeanLanding-2's top-level check_hv_value calls`. The canary's staged-break run with 9e4 deleted is owed at the close.
- AC5 — `grep -n 'TOOL-dLeanLanding-5' tools/run-gates/selftest-budgets.txt` — named four rows, each four TAB-separated fields under `awk -F'\t'`: shard 8/8 6877 -> 7221 (h9b read 21.3s and the one-pass arm read 20.7s by this pass's probes, unit 4's block an ESTIMATE of 186.9s off them, r 228.9s), run-gates canary 3660 -> 4173 (an ESTIMATE, r 341.4s), leg-factory selftest 120 -> 121 (the three `exclusive` plants read 0.2s by a direct python call of the kit's functions) and routed-commits selftest 500 -> 503 (the many-path calls and their fixture read 1.5s by a direct python call).
- AC6 — `--close tLn --override gates-green --reason r` — over `build_ll_fixture -` with `seed_gates_run "$LN_R"` the close exited 1, printed one `UNATTENDED check 13 FAILED` line naming demo-item, no `unattended: --close refused before the merge bar` line and no check 83 line, and the bar stub never started. With the `if ! is_overridden gates-green` guard removed and its body kept, the refusal line printed and demo-item was still named once. `grep -n 'seed_gates_run'` named the definition, the three bare calls and the one passing `$LN_R`.
- AC7 — `grep -n 'warn.units' tools/run-gates/run-gates.sh` — named line 6181, the redirect of the one python's stdout, whose stdin is the `printf '%s\n' "${subjs[@]}"` pipe at line 6124; `git diff --exit-code bc671804 -- memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-2.md` exited 0.
- AC8 — `python tools/memory-tree/gotchas.py --for-paths tools/run-gates/run-gates.test.sh` — named `timestamp-units-mixed-in-one-comparison`; the grep counted 1 in `memory/map/features/run-gates.md` and 1 in `memory/map/generated/inventories.json`; `gotchas.py --check` named no finding on the record.
- AC9 — `git diff --exit-code bc671804 -- tools/unattended/unattended.sh tools/run-gates/run-gates.sh` — exited 0 after every staged break was reverted.
