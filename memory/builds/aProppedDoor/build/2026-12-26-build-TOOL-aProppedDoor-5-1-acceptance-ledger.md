**Serves:** log TOOL-aProppedDoor-5
**Caused-by:** TOOL-aProppedDoor-5

# Acceptance ledger — TOOL-aProppedDoor-5, a build's work is refused while the build has no live run

Node `a`, 2026-12-26. The unit's builder made each observation by a direct run. No suite, gate or bar ran. "The clone" is a clone under
`%TEMP%` whose remote is a bare repository, with this pass's files and `RUN_RECORD_CUTOFF="2026-12-01"` on its `main`, and `core.hooksPath` at
its own `.githooks`. Its `pre-commit` was taken out, since that hook grades the form of a fixture and not this rule. "Before" names the
kit and the two hooks at `bafb40d4` in the same clone. "Broken" names a copy with the one change the criterion warns of, run under the
new arms of the driver's suite, which were read out of the file and run alone behind helpers written for it.

**Evidences:** TOOL-aProppedDoor-5

- AC1 — `git commit -m "records(TOOL-tWork-1): the spec"` — exit 1, `UNATTENDED check 123 FAILED` with `tWork, none`, the spec's path and
  `--open-build`, and the same `HEAD`. Before, the commit was made. Broken so that the rule is asked below the return that no run on this branch
  takes, the arm reads `0 none`.
- AC2 — `git commit -m "records(PLAY-aStandingOrder-9): the spec"` — refused, `aStandingOrder, finished`. With one line of an existing record
  changed and `gen_build_index.py --write` run, the commit was made. With a `RUN.md` of a new `base` at `phase: RUNNING` the new
  spec was committed. Before, the first was made. Broken so that `LANDING` always reads as live, the arm reads `0 none`.
- AC3 — `git commit -m "TOOL-tWork-1: a file"` — check 123 names `tools/fx-new.txt`. With `Red-fix: docs` there was no check 123, and the
  routed-commits check refused the file under its own limit; with `PLAY-aStandingOrder-9` beside the unit, its run live, the commit was made.
  Before, no check 123 was printed. Broken so that only the touched folders name the builds, the arm reads `0 none`.
- AC4 — `git merge --no-ff --no-commit origin/main`, then `git commit` — made, where `main` had gained another build's spec and a file under
  `tools/`, and so was the next commit, which repaired the README and an index. With `tools/fx-slip.txt` staged in the merge it was refused with
  that path. A marker line at the top of `regen.py` was never reached by either, and was by a direct start of that file. Before, the merge
  with the slipped file was made. Broken so that the staged set is compared with `HEAD` alone, what `main` gained is refused.
- AC5 — `git push origin HEAD:refs/heads/branch/bad` — exit 1, `work-unrecorded` in the refusal file, and no such branch on the remote, though a
  later commit of the push held a live `RUN.md`. The same spec under a live run was pushed, its run ended by the tip. Before, the arm of
  `.githooks/pre-push.test.sh` pushes the branch. Broken so that every commit is judged by the tip's tree, the arm names another commit.
- AC6 — `git commit -m "docs: x"` — with a driver that only writes a marker file, a commit of `help/` left none; the commit of AC1 left one, and with the
  key blank it left none and printed nothing new. Broken so that the hook starts the driver before it lists the paths, the first left one.
- AC7 — `git commit -m "records(TOOL-tWork-1): the spec"` — made with an `opened:` of 2026-11-30, and so was a commit of one row in the
  `BACKLOG.md` of a build with no run. With the key at `soon`, `unattended.sh --version` exited 2 naming the key and the value. Before, it exited 0.
  Broken so that the load skips the key's shape, the arm reads `0 none`.
- AC8 — `grep -c RUN_RECORD_CUTOFF` — 2 in `tools/unattended/.unattended.conf.example`, 1 in `memory/guides/UNATTENDED-PROTOCOL.md` and 1 in
  `help/commit-checks.md` (DERIVED). At `bafb40d4` each is 0. The two guides equal their templates.

Beside the criteria:

- `unattended.sh --open-build tDoor --attended` — through the two hooks, exit 0, and its three commits before any work, the opening, the run record and the
  held record, were each made.
- A commit that ends a run and holds that run's own record was made; the next new record of that build was refused.
- The last 400 commits of this history went through `--check-pushed` in 14 s (PINNED), the merges left out.
- One list of staged paths took 0.06 s and one driver call that refuses 1.8 s, of which the start alone 0.9 s (PINNED).

Owed to the close, because only a suite observes them: the arms of region 4 and the `check-pushed` parity row of
`tools/unattended/unattended.test.sh`, and the five cases of `.githooks/pre-push.test.sh` (DERIVED). Each block was run here alone, outside
its suite, green, and red on a staged break. AC6 has no arm, so the close observes it by hand.
