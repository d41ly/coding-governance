# KICK-aFullMint-2 — acceptance ledger

**Serves:** log KICK-aFullMint-2
**Made-by:** owner
**Caused-by:** KICK-aFullMint-2

No self-test suite and no full bar ran. `manifest-check self-test`, `govkit selftest`, `runtime session-binding fixtures`, `policy fixtures`,
`record door fixtures` and `recall floor arms` are owed. Every observation is of 2026-12-29 on node a, outside this tree unless a line says otherwise.

- The main loop ran the block of new arms alone, as the spec's section 7 says, over dfaed86dff. All of its `run` calls passed.
  Over the checker of b917efc7 the six that must be green failed. Over a `check_version_only_diff` that always succeeds the eighteen that must be red failed.
- The main loop ran the real lander at 3f48cbb9c3 in two scratch clones, as the ledger of TOOL-aFullMint-1 says. After `--prepare`, and after the
  attended mint commit, the new checker exited 0 with no stamp moved, and the checker of b917efc7 printed `check 5 FAILED`.

**Evidences:** KICK-aFullMint-2
- AC1 — `bash <checker>` — exit 0 where both files moved to 1.5, and `check 5 FAILED` from the checker of b917efc7.
- AC2 — `check 5 FAILED` — one arm per change, each red.
- AC3 — `check 5 FAILED` — red for a real change below a marker-only commit, and exit 0 with a stamp between the two.
- AC4 — `--no-commit` — exit 0 against either parent. Red for another watched line, for a change of each side, and for a merge back to files from
  before the stamp.
- AC5 — `bash <checker> --staged` — exit 0 for the markers alone, and exit 1 with another line staged beside them.
- AC6 — `GIT_EXTERNAL_DIFF` — both answers unchanged under the operator's settings, and `check 5 FAILED` where `diff-tree` exits 128.
- AC7 — `1c1da64da2` — the builder's two clones: the new checker prints no `check 5 FAILED` line there or at `161cf5a378`, the old one does at both, and a changed word
  on top of either brings it back.
- AC8 — `git grep -nE "still reds C5|re-stamp the kickoff manifest" -- tools/push-main.sh` — it prints nothing, and every changed line of the lander opens with `#`.
- seen-red — `manifest-check self-test` — red `dfaed86dff` — green `dfaed86dff` — the block of new arms alone: the checker of b917efc7 in the place of this one, then `check_version_only_diff` returning 0 always
