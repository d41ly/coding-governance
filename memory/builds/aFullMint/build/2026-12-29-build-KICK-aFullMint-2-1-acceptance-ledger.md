# KICK-aFullMint-2 — acceptance ledger

**Serves:** log KICK-aFullMint-2
**Made-by:** owner
**Caused-by:** KICK-aFullMint-2

No self-test suite and no full bar ran. `manifest-check self-test`, `govkit selftest`, `runtime session-binding fixtures`, `policy fixtures`,
`record door fixtures` and `recall floor arms` are owed. Every observation is of 2026-12-29 on node a, outside this tree unless a line says otherwise.

- The main loop ran the block of new arms alone, as the spec's section 7 says, over a4800d292c, after the two fix passes. All 33 `run` calls passed (PINNED 2026-12-29).
  Over the checker of b917efc7 the eight that must be green failed, and the one where `rev-list` fails. Over a `check_version_only_diff` that always succeeds every other one that
  must be red failed. Over the checker of db29e8ee1b the four merges that drop an audited change, past the bare fork, failed.
- The main loop ran the real lander at 3f48cbb9c3 in two scratch clones, as the ledger of TOOL-aFullMint-1 says. After `--prepare`, and after the
  attended mint commit, the new checker exited 0 with no stamp moved, and the checker of b917efc7 printed `check 5 FAILED`. That was before the fix passes. The comparison
  they put in place of the walk was read by the main loop over the real landings 1c1da64da2, 161cf5a378 and c22cc94d86: markers alone in each.

**Evidences:** KICK-aFullMint-2
- AC1 — `bash <checker>` — exit 0 where both files moved to 1.5, and `check 5 FAILED` from the checker of b917efc7.
- AC2 — `check 5 FAILED` — one arm per change, each red.
- AC3 — `check 5 FAILED` — red for a real change below a marker-only commit, and exit 0 with a stamp between the two.
- AC4 — `--no-commit` — exit 0 wherever the marker move stands. Red for another watched line, for a change of each side, and for a merge that drops an
  audited change: at the bare fork, past it, with a bundled stamp, and with the markers raised on the stale side.
- AC5 — `bash <checker> --staged` — exit 0 for the markers alone, and exit 1 with another line staged beside them.
- AC6 — `GIT_EXTERNAL_DIFF` — both answers unchanged under the operator's settings, and `check 5 FAILED` where `diff-tree` exits 128 with no output or after a whole patch.
- AC7 — `1c1da64da2` — the builder's clones at a4800d292c: the new checker prints no `check 5 FAILED` line there or at `161cf5a378`, the old one does at both, and a changed word
  on top of either brings it back.
- AC8 — `git grep -nE "still reds C5|re-stamp the kickoff manifest" -- tools/push-main.sh` — it prints nothing, and every changed line of the lander opens with `#`.
- seen-red — `manifest-check self-test` — red `a4800d292c` — green `a4800d292c` — the block of new arms alone: the checker of b917efc7, then that of db29e8ee1b in the place of this one, then `check_version_only_diff` returning 0 always
