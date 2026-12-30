# DEPL-dShippedRelease-126 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-126
**Caused-by:** DEPL-dShippedRelease-126

The builder pass of 2026-12-30, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. No mint and no
lander ran over this repository: the one mint of the pass is over a scratch gov the case makes, which has no remote.

**Evidences:** DEPL-dShippedRelease-126
- AC1 — `derive_home_ctx` — called by `python -c` it answers `tools/integrations` for `integrations` and `tools/playbook` for
  `playbook-render`, and `derive_regenerate_argvs` resolves `tools/integrations/ci/ci_emit.py` and the playbook kit's adopter from
  those. A kit with no `home`, `playbook`, reads the tool root. One whose descriptor keeps its home outside the tool root,
  `kickoff-manifest`, reads `skills/session-kickoff`.
- AC2 — `cmd_mint` — walked by `ast`, it calls `derive_home_ctx`, and neither `load_deploy` nor `target_context`.
- AC3 — `regenerate stopped` — by deviation the case is the matrix's: `python tools/govkit/matrix.py --case mint-answer-dash` exits
  0. Its first row reads that a target's context refuses the planted `answers.stream_ownership` for this kit, and its second that
  `mint` over the same tree raises the kit, prints the stop and exits 0. So the answer is one that would refuse, and it is not read.

**Seen to miss.** Three breaks of `cmd_mint` were put in one at a time, in the process of a probe and never in a file, and the
second row missed on each. With `target_context` restored it quotes the refusal of `answers.stream_ownership`. With that context
given no answers, the probe reads the kit's id where its home is, so the stop is refused. With every exit but 0 refused, the stop is
refused as well. Put back, both rows held. OWED: the arm seen red by the main loop, on the first of them.

**What stood before this pass.** S1, S2 and S3 were built by DEPL-dShippedRelease-122, and the engine is not changed here. Read over
gov's own `.governance/deploy.toml`, a target's context still refuses no kit that has a regenerate row, and still names another folder
than the kit's own for `playbook-render` and `review-harness`. So section 4's evidence holds, and only AC3 was left to build.

**The two repairs.** Each check was read by the function it runs, on this tree before and after.
- The counter of `tools/check-install-prefix.sh`, over its whole population: exit 1 on the row of `tools/loop/loop.toml` before, exit 0
  after. The row holds `kit` and `anchor` now, as an adapter row does. Each row of the table was asked of the rule as it was and as it
  is, with its point declared and not, and with the integrations kit there and not. Only the words of that one row's refusal moved.
  The plant `filled-by-kit` holds, three malformed rows among its scenarios.
- `check_plant_tokens` of `tools/run-gates/run-selftests.sh`, over the row `loop guard fixtures`: exit 1 before, exit 0 after. Every
  plant of `tools/loop/guard.py#PLANTS` was run by itself and timed, and the row states the sum.

The page `help/tracker-mirror.md` was read against the changed refusal. It says that the value is refused where the kit is not
installed, and quotes no line of it, so it stands as it is.

**What the case takes.** `mint-answer-dash` took 2 s by itself, PINNED at `873d29ad`. `govkit acceptance matrix` pays it, and no ceiling
moved.

**Not driven.** `matrix.py` with no argument. `mint-moved-kit`, whose code this pass leaves alone. The leg of `check_roles.py`,
owed as the brief says.
