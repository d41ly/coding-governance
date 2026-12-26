# PLAY-aKeenWhetstone-3 — acceptance ledger

**Serves:** log PLAY-aKeenWhetstone-3
**Caused-by:** PLAY-aKeenWhetstone-3

The raw files are commit `92c8f58ae0` and the comparison is commit `c1f75930a2`, on 2026-12-26, node a. The builder
observed each criterion; AC7's grade ended after the commit.

**Evidences:** PLAY-aKeenWhetstone-3
- AC1 — `git log --diff-filter=A --format=%H -- <file>` — the design's commit is an ancestor of the raw files', which is
  an ancestor of the comparison's, and each of the ten raw files has one commit.
- AC2 — `REPLAY --json` run again equals the committed replay by `cmp`.
- AC3 — `REPLAY --score` over the four JSON blobs equals the committed `score` by `cmp`.
- AC4 — `CHECK` — exit 0, no finding, 8 sections, 20 measures, 17 commits (DERIVED) and, after the second fix pass `0e74838060`,
  103 prose figures (DERIVED).
- AC5 — `CHECK` over a scratch copy — each of the six breaks exits 1 and prints its own kind.
- AC6 — `CHECK` with a raw file deleted — exit 2 and `REFUSING` with the file's name.
- AC7 — `JUDGE --grade` over arm T's patch in a fresh clone — `proven-smaller`, as committed; every field of the entry
  but the sha is the same.
- AC8 — `git log --first-parent --no-merges --format= --name-only 04dc1950eb..HEAD` lists no path outside `memory/`.
- AC9 — `grep -c "None is landed" COMPARISON` prints 1; the first step leans on `none`, and the plan's owner decision is
  in section 7.

**What was graded twice.** AC7 covers arm T's one verdict. The main loop then graded three commits of arm W again, from
its commits in a fresh clone and a fresh work folder: `003f2d4825` read `proven-faster` and `proven-less-work`, where the
first grade had `proven-less-work` alone; `85e4fe8e24` read `proven-faster` and `proven-less-work` again; `d3996d9609`
read `unproven` again. The committed verdicts stand. No verdict of arm M was made a second time.
