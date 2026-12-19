# TOOL-dWellOiledMachine-40 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-40
**Caused-by:** TOOL-dWellOiledMachine-40

The builder ran no merge bar, no self-test suite and no gate leg in this pass, except the naming lexicon, which
printed `OK` for `write_return_commit`, `derive_push_due`, `run_build_push` and `test_build_push`. The criteria were
observed on 2026-12-08 at the pass's base `0ace2ea47`, over the pass's working tree. The evidence is the new arm,
`test_build_push` in `tools/runtime/selftest.py`, run alone by a scratch probe under the resolved Python: one bare
remote and two clones `na` and `nb` under `%TEMP%`, each pushing through a copy of `.githooks/pre-push`, the build
`tFx` of five units planted on main; 8 of 8 held in 159 s (PINNED 2026-12-08), and direct probes of the module.

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation: `test_build_push` against a queue that never pushes
- the legs section 7 lists; `runtime selftest` now carries the new arm, about 159 s more (PINNED 2026-12-08),
  which its 60 s row in `tools/run-gates/selftest-budgets.txt` does not hold; that row is outside this pass's
  declared paths

**Evidences:** TOOL-dWellOiledMachine-40
- AC1: under each of `every-item`, `every-pass`, `every-transition` and `at-landing`, committed as `build.push` on
  main, `na`'s queue replayed `item-witness`, `pass-commit`, `transition`, `landing`, one return committed at
  each through `write_return_commit`; the `build push —` lines named exactly the events of S1's row for the
  value, each return ended with a `next —` line, and `git ls-remote origin refs/heads/build/fx-<value>`
  printed the last pushed commit's sha. Direct probe: `derive_push_due` over the table printed every-item
  item-witness pass-commit landing, every-pass pass-commit landing, every-transition transition landing,
  at-landing landing, and refused an unknown value with ValueError.
- AC2: a child process in `na` under `every-pass` committed units 1 to 3's returns at `pass-commit`, each a work
  file then the acceptance record naming that commit, printed `returns made`, and was tree-killed; `nb` fetched
  and checked out `origin/build/fx`, and `python next.py tFx` printed
  `next — item.build.base · unit TOOL-tFx-4 · …`;
  `git diff --name-only <base>..origin/build/fx` listed `ret-1.txt`, `ret-2.txt`, `ret-3.txt` and the three
  acceptance records.
- AC3: with `push-main-active` in `na`'s git dir and `na`'s `git push origin main` running a 60-second stub bar
  (`GOV_GATE_CMD_TEST=1`, ready file written), `run_build_push` from `nb` returned in 1.7 s (PINNED 2026-12-08)
  printing `build push — build/fx <sha8> · pass-commit`, and the last `ev=end` line of `nb`'s `runlog/pushes.log`
  read `decision=skip-nondefault`; with a tracked `.githooks/gate-env.sh` declaring `GOV_BRANCH_GATE_CMD`, the
  next push's line read `decision=branch-gated`.
- AC4: with `pre-push-refusal`, `pre-push-bar` and `pre-push-allow` planted in `na`'s git dir beside
  `push-main-active`, `run_build_push` from `na` pushed `build/fx-lander`, and each file's bytes equalled its
  planted copy.
- AC5: `grep -n "build.push" help/runtime.md` finds the section `The build push: build.push`, its table naming
  `every-item`, `every-pass`, `every-transition` and `at-landing`, the paragraph "No lander lock is taken" and
  the paragraph "Which bar runs", naming `GOV_BRANCH_GATE_CMD`, `branch-gated` and `skip-nondefault`.
