**Serves:** log TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2 TOOL-aSingleRefusal-3 TOOL-aSingleRefusal-4 TOOL-aSingleRefusal-5 TOOL-aSingleRefusal-7
**Caused-by:** TOOL-aSingleRefusal-1

# Acceptance ledger — aSingleRefusal, the two hook fixes, the three units its closing review promoted, and the hooks refresh

Node `a`, 2026-12-23 and 2026-12-24, on a machine about ten sessions shared. The unit's builder made each observation unless
the line names the main loop. No suite ran whole: each arm was cut from its suite with the suite's own fixture and run by itself.
"Clone" is a scratch clone of this repository that runs the changed hooks.

**Evidences:** TOOL-aSingleRefusal-1

- AC1 — `tail -n 4` — in the clone the commit was refused once, and the last four lines were the count, the prose, the typed
  count and the bad record name.
- AC2 — `git commit -- <paths>` — in the clone that commit and the plain one each landed in one try. Both hold `symbols.json` and
  `memory/LIVE.md`, and `git status --short` printed nothing.
- AC3 — `git commit -a` — a new record under a bad name, given by path and under `-a`, was refused in the clone by
  the hygiene line `recording-file names not matching`.
- AC4 — `memory.staged-render` — with the key `off` and in the four other states the clone refused the commit, with the reason
  under the stale check's entry.
- AC5 — `git cat-file -p <id>` — in the clone the refusal held one fault, the rendered files kept their bytes, and the command
  printed what was put aside. The retry without the bad record landed. A created file's removal was seen on the stand-in.
- AC6 — `gen_map.py` — in both forms of the commit the failed renderer's files were taken back out, and the created one was gone.
  In the plain replay the index render stayed staged, as rev-2 of the criterion says.
- AC7 — `timeit.sh` — the main loop's reading. The document met it in both forms in round one. The record missed it in round
  one and met it in round two, over five pairs with the committed hook. The figures are in
  `2026-12-23-build-TOOL-aSingleRefusal-1-research-concept-tests`, "The built hook, timed again".
- AC8 — `deviation_join.py` — it, `ratchet.py` and `lexicon.py` as stand-ins were each listed by name at exit 1. At exit 2 the
  commit landed with the `could not run` line.
- AC9 — `grep -c "never staged there" help/commit-render.md` — it and the grep over `tools/run-gates/precommit.py` each printed 0.
- seen-red — `branch-guard self-test` — red `e225ed9f` — green `e225ed9f` — the final list, the add into the kept index, the put-back and the declined reason each cut in turn

**Evidences:** TOOL-aSingleRefusal-2

- AC1 — `routed_commits.py --red-fix-message <file>` — it exited 1 with `L1 size`, the `git reset --soft` line and the trailer
  finding, and again on the limit with a message that names a unit.
- AC2 — `GIT_INDEX_FILE` — with it naming the index of four paths the verb exited 1. For a clean fix the output and the exit
  were byte-identical to the verb at `e0f261ed`.
- AC3 — `git rev-parse HEAD` — unchanged in the clone after a refused plain commit, one with `-a` and one by path. The diff of
  `.githooks/commit-msg` moved comment lines alone.
- AC4 — `git ls-remote` — the branch was absent after the refused push of a `git commit --no-verify`, of an amend, and of a
  commit below the tip.
- AC5 — `routed_commits.py` — the tracing `python` logged no start of it for a clean push and for a deletion, and one for a
  refused push. With the kit gone, and with a verb that exits 2, the push landed with one line.
- AC6 — `GATE_PUSH_BASE` — the stub bar of the close loop recorded the advertised tip under `in-place` and unset under
  `primary`. The stat of `tools/unattended/unattended.sh` shows one line added.
- AC7 — `GATE_PUSH_BASE` — the main loop's full run over this tree: with it set to the parent of `e5b59e23`,
  `routed_commits.py` exited 1 and named that commit with L2. Unset, it exited 0.
- AC8 — `grep -c "nor the limits" tools/memory-tree/README.md` — it and the grep over `.githooks/commit-msg` each printed 0.
- seen-red — `routed-commits selftest` — red `59dded13` — green `8ae471a9` — the limits cut from the verb, and the tree written from the real index
- seen-red — `pre-push self-test` — red `59dded13` — green `8ae471a9` — the block cut from the hook, and its listing limited to the default branch

**Evidences:** TOOL-aSingleRefusal-3

- AC1 — `git commit -a` — in the clone it and `git commit -- <paths>` each landed in one try without the record's name in the
  README, and the full `gen_build_index.py --check` exited 0.
- AC2 — `git rev-parse HEAD` — unchanged in the clone after the refusal, whose line under check 9's entry names the record.
- AC3 — `git status --short` — the commit landed in one try in the clone, and the record still showed as staged.
- AC4 — `tree_lib.GIT_ENV_LEAKS` — `python -c` printed `True` with neither variable, with either alone and with two paths. It
  printed `False` with one path.
- AC5 — `grep -c 'GOV_HOOK_INDEX=\$hook_index' .githooks/pre-commit` — it printed 5. The join's line holds `with_hook_index`,
  and no line of the derived legs holds the variable.
- AC6 — `bash -x` — in the clone both hooks started the same commands in the same order.
- AC7 — `gen_build_index.py --check --staged` — the four arms printed `ok` over it. With a stand-in that answers from its own
  text, three of the four failed.
- seen-red — `branch-guard self-test` — red `3b37e84b` — green `3b37e84b` — the two lines of tree_lib.py cut, and the prefix cut from the hygiene leg

**Evidences:** TOOL-aSingleRefusal-4

- AC1 — `ImportError('x')` — the push landed with the traceback and one `red-fix limits were NOT checked` line. The real
  script still refused the fix over a limit, with the branch absent on the remote.
- AC3 — `--not --remotes` — a published fix over a limit sat below the clean pushes, and the tracing `python` logged no start.
- AC4 — `test_generated_artifacts_are_fresh` — renamed in a scratch copy, the derivation ended with exit 2. A second
  `python tools/run-gates/leg_factory.py --write` changed nothing.
- AC5 — `git commit` — in the seven states it exited 1 with the state's reason, and the map file was as it was.
- AC6 — `ok   test_between` — no entry held it. The four entries were compared whole, the cut at 300 characters among them.
- AC7 — `log.showSignature` — with it `true` the signed fix was graded once and landed, with no `NOT checked for` line.
- AC8 — `.git/runs` — `dh` after the clean commit, and `ddhh` after the one that renders both.
- AC9 — `python tools/policy/policy.py mirror --write` — run again after the second commit, it left the mirror as it was.
  `help/policy.md` names the pre-commit hook in the key's row.
- AC10 — `J1` — the commit was refused with that line, the fix and `leg one`, and `git rev-parse HEAD` was unchanged.
- AC11 — `ast.dump` — equal for `gen_build_index.py` before and after, and the grep printed 2.
- AC12 — `gen_build_index.py` — the tracing `python` logged 9 starts, and both named breaks turned their arms red.
- AC13 — `tools/run-gates/selftest-budgets.txt` — neither number moved. The row says that its reading is owed.
- seen-red — `branch-guard self-test` — red `061c4e9b` — green `99bb20f5` — each branch of the fault list, each declined reason, the second grading and the join's index broken in turn
- seen-red — `pre-push self-test` — red `061c4e9b` — green `99bb20f5` — the test of the finding line cut, the published exclusion cut, and the signature pin cut

**Evidences:** TOOL-aSingleRefusal-5

- AC1 — `gen_build_index.py --write-staged` — with both variables naming a foreign index it exited 1 with that path, and no
  file moved. With both naming the own index's `.lock` under a real `git commit -a`, the render landed.
- AC2 — `git ls-files -s` — the same for both indexes after the plain commit was refused, once by the map's entry and once by
  the build index's. Each entry names the foreign index, and `git rev-parse HEAD` did not move.
- AC3 — `index.lock` — none was left after the refused commit given paths. The plain form, `-a` and the form given paths still
  landed with a render under the own index.
- AC4 — `pre-push-refusal` — it held `red-fix-limits-unjudged` after the crash and `red-fix-limits` after the crash beside a
  breach, with no branch on the remote either time.
- AC5 — `git push` — it landed with one line in the shared text over an exit 2, a missing kit and a `Red-fix:` line in the body.
- AC6 — `grep -c "still grades" .githooks/pre-push` — it printed 0, and `check_exit_table` reported no unknown exit that holds
  `red-fix-limits`.
- seen-red — `branch-guard self-test` — red `aa826102` — green `a94d0c94` — each half of the comparison cut, and the generator's own question asked with the handed index
- seen-red — `pre-push self-test` — red `aa826102` — green `a94d0c94` — the crash let through, the breach's name dropped, and exit 2 refused
- seen-red — `pre-push run-log line` — red `aa826102` — green `a94d0c94` — either new row of the table of exits cut
- seen-red — `build-index selftest` — red `aa826102` — green `a94d0c94` — the guard's question asked with the handed index still in the environment

**Evidences:** TOOL-aSingleRefusal-7

- AC1 — `check-wiring.sh --fix` — the hard link kept the old bytes, the copy held the new hook, and no folder was left beside it.
- AC2 — `the trusted copy was NOT refreshed` — printed with `cannot write` for the unreadable blob and for a refused `chmod`, and
  with `cannot move` for a refused `mv`. Each time `diff -r` found the copy unchanged, and no folder was left.
- AC3 — `grep -n "replaces each hook whole" help/runtime.md` — one line, in the paragraph on the trusted copy.
- seen-red — `check-wiring self-test` — red `b5f4a5b6` — green `9574d2f8` — the in-place write put back, the chmod dropped or its status ignored, the move's failure ignored, and each clean-up dropped

## What is owed

- These suites are held at the bar and were not run whole: `branch-guard self-test`, `pre-push self-test`, `routed-commits
  selftest`, `memory-hygiene self-test`, `build-index selftest`, `policy fixtures`, `govkit selftest`, `run-gates canary`,
  `tier2-review self-test`, `pre-push run-log line`, `check-wiring self-test`, `recall floor arms` and the driver's suite. Each needs the owner's `slow suites:` opt-in.
- `branch-guard self-test` and `pre-push self-test` owe a time on a free machine.
- The changed hooks grade this repository's commits only after the landing, since `core.hooksPath` names a shared folder.
