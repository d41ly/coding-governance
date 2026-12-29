# KICK-aFullMint-2 — acceptance ledger

**Serves:** log KICK-aFullMint-2
**Made-by:** owner
**Caused-by:** KICK-aFullMint-2

No self-test suite and no full bar ran. `manifest-check self-test`, `govkit selftest`, `runtime session-binding fixtures`, `policy fixtures`,
`record door fixtures` and `recall floor arms` are owed. Every observation is of 2026-12-29 on node a, outside this tree unless a line says otherwise.

- The main loop ran the block of new arms alone, as the spec's section 7 says, over 3bab58dde9, after the three fix passes. Every call passed.
  Each arm was seen wrong under at least one checker put in its place: that of b917efc7, that of 45004d3835, one whose `check_version_only_diff` always succeeds, and one
  without `--ancestry-path` or without `-m`. One arm is the exception, the uncommitted stamp that names `HEAD`: the builder saw it red with the fallback taken out.
- The main loop ran the real lander at 3f48cbb9c3 in two scratch clones, as the ledger of TOOL-aFullMint-1 says. After `--prepare`, and after the
  attended mint commit, the new checker exited 0 with no stamp moved, and the checker of b917efc7 printed `check 5 FAILED`. That was before the fix passes.
- The rule built last was read by the main loop over the newest 976 landed commits (PINNED 2026-12-29): none that is green at b917efc7 turns red. The record is
  `2026-12-29-build-KICK-aFullMint-2-stamp-by-value.md`.

**Evidences:** KICK-aFullMint-2
- AC1 — `bash <checker>` — exit 0 where both files moved to 1.5, and `check 5 FAILED` from the checker of b917efc7.
- AC2 — `check 5 FAILED` — one arm per change, each red.
- AC3 — `check 5 FAILED` — red for a real change below a marker-only commit. Exit 0 with a stamp between the two, for a change fully undone, and for a pure move of the manifest.
- AC4 — `--no-commit` — exit 0 wherever the marker move stands, and for a merge that stamps itself. Red for another watched line, for a change of each side with no stamp, and for
  every merge that drops the audited change: a marker moved or not, a stamp of its own on the stale side or none, or the stamp picked onto it.
- AC5 — `bash <checker> --staged` — exit 0 for the markers alone, and exit 1 with another line staged beside them.
- AC6 — `GIT_EXTERNAL_DIFF` — both answers unchanged under the operator's settings, and `check 5 FAILED` where `diff-tree` or `log` exits 128, with no output or after a whole answer.
- AC7 — `1c1da64da2` — the builder's clone at 3bab58dde9, checked out at five landed commits: the new checker prints no `check 5 FAILED` line there or at `161cf5a378`, the old one does at both, and a changed word
  on top of either brings it back.
- AC8 — `git grep -nE "still reds C5|re-stamp the kickoff manifest" -- tools/push-main.sh` — it prints nothing, and every changed line of the lander opens with `#`.
- seen-red — `manifest-check self-test` — red `3bab58dde9` — green `3bab58dde9` — the block of new arms alone: the checkers of b917efc7 and 45004d3835 in the place of this one, then `check_version_only_diff` returning 0 always, `--ancestry-path` taken out and `-m` taken out
