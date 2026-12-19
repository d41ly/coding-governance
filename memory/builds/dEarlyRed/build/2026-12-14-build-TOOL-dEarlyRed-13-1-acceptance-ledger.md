# TOOL-dEarlyRed-13 — acceptance ledger

**Serves:** log TOOL-dEarlyRed-13
**Made-by:** lease-dEarlyRed
**Caused-by:** TOOL-dEarlyRed-13

No merge bar, self-test suite or gate leg ran in this pass except the naming lexicon. Every
observation below is the builder's own probe on 2026-12-14 (UTC), in its pass tree cut from base
`84b784bd1`. `P` is `python tools/run-gates/pass_shell.py` from the repository root. AC6 and AC7 drove
`python tools/run-gates/attr_cache.py` over a fixture repository under `%TEMP%/er13d` and its fake
common dir, laid out as §4 "Arm 7d" states, through a probe script kept under
`D:/tmp/claude/s/066523575844/scratchpad/dEarlyRed/wf/er13`. AC8 runs the merge bar's runner in a
fixture and AC9 runs the pass-leg runner, which a role agent may not run, so both are owed to the main
loop at the close, as are the RED-first observations of §7's four `New arm:` lines in
`run-gates.test.sh`. In place of AC9 the builder drove `P --base HEAD~1 --verdict-exit` itself over a
scratch fixture under `%TEMP%/er13p`, holding the kit's modules and the gate-lint scanner, for each
14h2 case.

**Evidences:** TOOL-dEarlyRed-13
- AC1 — `rc=14` — `P --base HEAD --verdict-exit` printed `pass-legs: NOTE shell scan — no shell file touched since 84b784bd` and exited 14; `P --base no-such-rev --verdict-exit` printed one `pass-legs: FINDING shell refused: --base 'no-such-rev' resolves to no commit in a repository here` line and exited 12.
- AC2 — `ModuleNotFoundError` — with `pass_shell.py` and `pass_legs.py` copied without `precommit.py` under `D:/tmp/claude/s/066523575844/scratchpad/dEarlyRed/wf/er13/ac2`, the copy run with `--base HEAD --verdict-exit` printed one `pass-legs: FINDING shell refused: ModuleNotFoundError: No module named 'precommit'` line and exited 12. Observed first: the module at `79b244c0`, copied out by `git show`, printed a traceback ending `ModuleNotFoundError: No module named 'precommit'` and exited 1.
- AC3 — `10) PL_SHELL=clean` — `git grep -n 'PL_SHELL=clean' -- tools/run-gates/pass-legs.sh` printed one line, 391: `10) clean`, `11) red`, `13) unarmed`, `14) none`, `*) refused`.
- AC4 — `lower or delete` — `python -c` importing `pass_shell` from `tools/run-gates` and calling `derive_remedy` gave a line carrying `lower or delete` and no `widen` for a `count fell`, a `the file is gone`, a `declares 3 site(s) at` measuring 2 and a `no longer finds` finding, and a line carrying `ratchet.py widen` for an `above its row's` and a `declares 3 site(s) at` measuring 4 finding.
- AC5 — `add_attr_worktree` — `git grep -n 'add_attr_worktree' -- memory/builds/dEarlyRed/build/` printed the `After` line of `2026-12-14-build-TOOL-dEarlyRed-5-deviation-18` and the unit-5 ledger's AC6 line, and an `awk` over `tools/run-gates/run-gates.sh` from `derive_attribution() {` (5388) to its `}` alone (5549) printed the `attr_cache.py read` line, 5431, before the `add_attr_worktree ||` line, 5483.
- AC6 — `29 failed 0` — after one `write`, the read exited 0; each of the eleven binding cases staged alone (`run` `../gate-run/r1`, `index` `x`, the header's head forty `b`s, `tree_clean` `no`, another `worktree`, the leg row's status `ok`, its rc `2`, a byte on the record's `0.out`, a byte on the cached `.out`, the `index` and `digest` lines stripped, the entry cut to its first line) made it exit 1 printing nothing, and 0 again once restored. With the record moved under `worktrees/w/gate-run/r1` it exited 0.
- AC7 — `prune` — `--row rowhash-b` exited 1 printing nothing, and so did the read after `fx/x.sh` gained a line, each 0 again once restored; with the sha directory backdated 31 days and no `pruned` stamp, a `write` for forty `c`s exited 0, left the `cc/` directory, and the backdated directory was gone.
- AC8 — `owed` — the six 7c cases, each in a fixture built by `build_cache_fixture` or `build_age_fixture` and graded on its `GATE attr` line and its `R worktree` line, run the merge bar's runner: owed to the main loop at the close, with arm 7c's RED-first observation. Record `2026-12-14-build-TOOL-dEarlyRed-13-deviation-20` names the break the dirty-at-A case needs.
- AC9 — `owed` — the seven 14h2 cases run `pass-legs.sh`: owed to the main loop at the close. The builder's module-level stand-in printed `assertions 8 failed 0`: growth 11 with the widen remedy, the shrink 11 with `count fell`, `lower or delete` and no `widen` after it, no shell file touched 14, the suite's forking `printf` 11 on a `printf-subst` finding naming `fx/s.test.sh`, and 12 with one refused line and no traceback for a ledger naming no file, a manifest that does not parse, a stub past its ceiling of 1 s (PINNED by the fixture row) and `precommit.py` absent.
- AC10 — `14h2 FAILED` — the `git grep` printed line 5098 holding `ls-files --error-unmatch`, then 5102 holding `14h2 FAILED`, then 5104 holding `14h2 SKIPPED`, in 14h2's branch after its armed half; the skip counts 22, the armed half's 8 and 14.
- AC11 — `derive_remedy` — `git grep -n 'lower or delete' -- help/pass-legs.md` printed line 105, the README's `--verdict-exit` paragraph printed lines 1770 and 1772 naming `10 to 14` and 14 for `none`, and `git grep -n derive_remedy -- memory/map/generated/symbols.json` printed line 16976.
- AC12 — `widened:2026-12-14-build-TOOL-dEarlyRed-13-widen-11` — `python tools/gate-lint/sh_hygiene.py --shell-role --measure . tools/run-gates/run-gates.test.sh tools/run-gates/pass-legs.sh` printed 323 and 3637; `pass-legs.sh`'s row holds 323 and did not move, and the suite's row holds 3637 under that widen record. The spawn-idiom counts of both files, read through `sh_hygiene.scan_spawn_file`, are unchanged from base, so no spawn-idiom row moved.
- AC13 — `FLOOR_ASSERTIONS=600` — `git grep -n 'FLOOR_ASSERTIONS='` printed line 396, 600, 55 above the 545 of `79b244c0`, under a comment line naming TOOL-dEarlyRed-13: arm 7c's 12, arm 7d's 29 and arm 14h2's 14, counted by reading.
