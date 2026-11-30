# TOOL-aAnsweredPark-7 — acceptance ledger

**Serves:** journal TOOL-aAnsweredPark-7
**Caused-by:** TOOL-aAnsweredPark-7

One builder pass over base `96aec5b16`. No merge bar, no self-test suite and no gate leg ran in it; each
line below is a direct CLI call over the changed code or a probe of a changed file.

**Evidences:** TOOL-aAnsweredPark-7
- AC1 — owed to the close: arm F7e of `tools/push-main.test.sh`. A probe of the edited claim `sed`, cut from `resolve_commit_build` and run over both slug classes, the legacy `[a-z][A-Za-z]{2,}` and the policy class `--print-slug-re` prints, read `feat(TOOL-tFix-1):` as `tFix`.
- AC2 — owed to the close: arm F7f. The same probe read `feat(TOOL-zOther-2):` as `zOther`.
- AC3 — owed to the close: arm F7g. The same probe read `feat(TOOL-x-1):` as `TOOL-x-1`, `fix(unattended):` as `unattended`, `TOOL-tFix-1:` as `tFix`, `records(tFix): TOOL-zOther-3 cited` as `tFix` and `merge: TOOL-tFix-2 foo` as `tFix`.
- AC4 — `bash tools/push-main.sh --carry --slug aAnsweredPark` in this worktree exited 0 after 210 s, PINNED 2026-11-28 on node a, printed 15 carry lines, and its `grep aAnsweredPark | grep -c 'FOREIGN$'` printed 0; `28f150c8`, `3ca2cdb0`, `8277fed4` and `ace7f1ee` each read `· aAnsweredPark ·`.
- AC5 — `grep -c '<verb>(<unit id>):' tools/push-main.sh` printed 1.
- AC6 — `grep -c 'TOOL-aAnsweredPark-7' tools/run-gates/selftest-budgets.txt` printed 1, on the `push-main self-test` row, whose seconds column reads 3017.
- seen-red — `push-main self-test` — red `02f3a4849` — green `02f3a4849` — F7e and F7f: the lander at `9dcc07a99` restored over the fix reds both, naming `TOOL-tFix-1` and `TOOL-zOther-2`, while F7g stays green
- seen-red — `push-main self-test` — red `02f3a4849` — green `02f3a4849` — F7g: the new expression's middle widened to `[A-Za-z]+` reds it, while F7e and F7f stay green

## Owed to the close

Every leg section 6 of the spec names, at the landing's bar. The main loop saw both `New arm:`
lines red and then green at `02f3a4849`, in a scratch clone running the suite cut after F7g, and the
seen-red lines above record it.
