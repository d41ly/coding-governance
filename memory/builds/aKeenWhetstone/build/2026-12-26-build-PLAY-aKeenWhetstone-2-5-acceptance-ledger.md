# PLAY-aKeenWhetstone-2 — acceptance ledger

**Serves:** log PLAY-aKeenWhetstone-2
**Caused-by:** PLAY-aKeenWhetstone-2

One builder pass, commit `2008ec8c36`, on 2026-12-26, node a. The role-gate hook refuses `--selftest` and the format
check to a builder, so AC5, AC7 and AC8 were observed by the main loop after the commit.

**Evidences:** PLAY-aKeenWhetstone-2
- AC1 — `grep -c` for each of the fifteen fields printed 5; the advocacy `grep` printed nothing.
- AC2 — `grep -cF` found each line of `--conditions` once in the trial design.
- AC3 — `grep -nE "^## "` lists the seven sections, and "stands for" is counted six times.
- AC4 — `--json` under two time zones compared equal in the pass, and two more runs after it did too, by `cmp`. The five
  figures are the ones the spec pins.
- AC5 — `REPLAY --selftest` — exit 0, 28 plants (DERIVED), each `ok`.
- AC6 — `--score` with a missing trial file printed `REFUSING` with its path and exited 2.
- AC7 — `JUDGE --selftest` — exit 0, 17 plants (DERIVED), each with its wanted verdict.
- AC8 — `JUDGE --grade` over two commits in a clone at `04dc1950eb` — the comment edit reads `no-gain`, and the edit of a
  printed line reads `behaviour-changed` with the old and new line.
- AC9 — `JUDGE --pick <replay.json> --list` printed 77 candidates (DERIVED) by falling touches and started none.
- AC10 — `git show --stat` lists the four files, four deviation records and the hook's index render; no result among
  them. The deviation is `2026-12-26-build-PLAY-aKeenWhetstone-2-deviation-2.md`.
