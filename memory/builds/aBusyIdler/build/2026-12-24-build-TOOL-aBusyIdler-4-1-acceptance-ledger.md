**Serves:** log TOOL-aBusyIdler-4
**Caused-by:** TOOL-aBusyIdler-4

# Acceptance ledger — TOOL-aBusyIdler-4, the first-commit reader starts its rename walk at the commits that add the path

Node `a`, 2026-12-24, git 2.56.1. The unit's base is `08be5df807`, whose tree holds local main `03cbee4b6b`.
The builder took the readings of AC3 and AC4 in its pass. It started the run of AC1 and AC2 there too, and the main loop
read its end after the pass commit `9e97885ec0`.

**Evidences:** TOOL-aBusyIdler-4

- AC1 — `same date on` — the program of the spec's section 4, run as `bash ac1.sh 08be5df807` in the unit's worktree,
  exited 0. `cmp` printed nothing and the program printed `same date on 312 reads, 60 distinct dates, 0 empty`. That is
  twice the 156 tracked run records (PINNED 2026-12-24, node a).
- AC2 — `first.live` — the same run printed four timing lines. The live median fell to 0.53 of the base's and the archive
  median to 0.54, both under three quarters (PINNED 2026-12-24, node a). The run shared the node with other sessions:

  | Line | Reads | Median | Max | Total | Read |
  |---|---|---|---|---|---|
  | `landed.live` | 270 | 3043 ms | 22199 ms | 1064 s | PINNED 2026-12-24 |
  | `first.live` | 270 | 1598 ms | 4770 ms | 475 s | PINNED 2026-12-24 |
  | `landed.archive` | 42 | 7631 ms | 33383 ms | 414 s | PINNED 2026-12-24 |
  | `first.archive` | 42 | 4112 ms | 8609 ms | 179 s | PINNED 2026-12-24 |
- AC3 — `read_first_commit_date` — one scratch repository per reader held the four paths of the criterion, and the walk
  from HEAD was read beside each. The variants were seen first, then the built library. Every call exited 0 under
  `set -u`:

  | Path | From HEAD | Reader at the base | From the oldest touch | From the oldest add | Built reader |
  |---|---|---|---|---|---|
  | added, then renamed to an archive | `2026-01-01` | the same | the same | the same | the same |
  | added, removed, added again as a copy | `2026-01-01` | the same | `2026-02-01`, WRONG | `2026-02-01`, WRONG | the same |
  | entered in a merge, removed, added again | `2026-04-01` | the same | nothing, WRONG | the same | the same |
  | no commit | nothing | the same | the same | the same | the same |
- AC4 — `grep -n "every commit that adds the path" tools/unattended/lib-unattended.sh` — it finds line 2525, in the
  comment above the function. The comment names the copy and the merge-entry histories as the reason, and the merge that
  joins a line lacking the path as the difference left. `git diff --name-only 08be5df807` names the library as the one
  product file, no caller and nothing of `tools/drift-audit/`.

OWED until the owner types `slow suites:`: `unattended kit gate` with its self-test and `drift-audit selftest`, the slow
suites of the spec's section 6. The other legs of that section run in the bar at the close.
OWED after landing: the median `--dispatch` of the first run on the new reader, by
`memory/builds/aBusyIdler/build/2026-12-23-build-TOOL-aBusyIdler-1-verb-times.py`. No criterion grades it.
