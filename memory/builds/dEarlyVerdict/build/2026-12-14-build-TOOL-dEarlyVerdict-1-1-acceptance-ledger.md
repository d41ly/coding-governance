# TOOL-dEarlyVerdict-1 — acceptance ledger

**Serves:** log TOOL-dEarlyVerdict-1
**Made-by:** lease-dEarlyVerdict
**Caused-by:** TOOL-dEarlyVerdict-1

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is
the builder's pass-time probe of this unit's own code on 2026-12-14, node d, from base `35c5a841`, over
fixture R built as section 6 states it in a short scratch path, the verb and the hook run as there. Two suite
arms are owed a RED-first observation at the close, named by the spec's `New arm:` lines: the
`routed_commits.py --selftest` arm `TOOL-dEarlyVerdict-1 AC3`-`AC6` with the verb removed, and
`transition-audit.test.sh` F12 (deviation 1) with the red-fix block deleted from the hook.

**Evidences:** TOOL-dEarlyVerdict-1
- AC1 — `routed_commits` — a probe importing it from tools/memory-tree printed `''` for a leg, `` `Red-fix: leg one (x)` names no leg of legs.json at that commit ``, the `no leg manifest reads at legs.json in that commit` text for body None, and the `LEG_MANIFEST is blank` text for manifest `''`.
- AC2 — `check_red_fix_legs` — `grep -n "parse_leg_names("` printed two hits, one inside it and one inside `run_selftest`; `check_routed_commits` and `main` each call it.
- AC3 — `--red-fix-message m1` — in R exited 1 printing `` routed-commits FAILED — `Red-fix: leg one (the detail)` names no leg of legs.json at the index ``.
- AC4 — `no Red-fix: trailer in the final trailer block` — m2 exited 0 with `1 value(s), each a leg of legs.json in the index`, m3 exited 1 naming `leg nine`, m4 exited 0 printing that line.
- AC5 — `stages no path under ROUTED_PATHS` — m5 exited 0 naming `TOOL-tFix-1`; with a.txt unstaged and notes.txt staged, m1 exited 0 printing that line.
- AC6 — `GIT_INDEX_FILE` — with legs.json staged as leg two, m2 exited 1 naming `leg one`; under an index built by `git read-tree HEAD` plus the staged a.txt, it exited 0.
- AC7 — `git commit -F m1` — through the hook copy in R it exited 1, its output carried `leg one (the detail)` and HEAD was unchanged; `git commit -F m2` then committed. The base hook's copy, `git show 35c5a841:.githooks/commit-msg`, admitted m1.
- AC8 — `bash -x` — over m0 exited 0 with no `routed_commits` and no `resolve_python` in its trace; over m2 the trace held `--red-fix-message`.
- AC9 — `MERGE_HEAD` — written by hand in R, `bash -x` over m1 held no `--red-fix-message` in its trace; the file was removed after.
- AC10 — `date +%s%N` — on node d, m2 read 487 467 487 445 552 ms and m0 176 180 147 171 217 ms; medians 487 and 176, added 311 ms, under 1000.
- AC11 — `commit-msg` — `grep -n "red-fix-message"` printed help/red-fix-lane.md:68 and the README's `routed_commits.py` row, each naming the verb and the `commit-msg` hook.
- seen-red — `transition-audit arms` — red `527e0c25c` — green `79be2a404` — this build's `transition-audit.test.sh` run over the base's `commit-msg` hook and kit: its three F12 lines, AC7 twice and AC8, fail; restored, the suite exits 0
