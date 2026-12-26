**Serves:** log TOOL-aProppedDoor-2
**Caused-by:** TOOL-aProppedDoor-2

# Acceptance ledger — TOOL-aProppedDoor-2, one command opens a build or reopens a finished one

Node `a`, 2026-12-26, on a machine that many sessions shared. The unit's builder made each observation by a direct run. No suite, gate or
bar ran. "The clone" is a clone of this repository under `%TEMP%` with a bare remote, whose `main` holds this pass's files, `WIRING_CHECK="true"`
and `RUN_CLAIMS="off"`. "The fixture" is a small repository of its own, over which the text of the new arms ran as a script beside the
suite, with a stand-in index generator. Before the change every call of the verb is `UNATTENDED check 14 FAILED — unknown argument`, seen with
the driver at `bafb40d4`. "Broken" names a copy of the driver with the one change the criterion warns of.

**Evidences:** TOOL-aProppedDoor-2

- AC1 — `--open-build tDoor --keepalive-id k1` — in the clone, on a branch with the untracked folder alone: `preflight OK`, exit 0, after 266 s (PINNED).
  `HEAD` is one commit with the folder, the row, `memory/LIVE.md` and the month's ledger shard, and `git diff --cached --name-only`
  prints the new `RUN.md` alone. It ended the same way with `attendance = "confirm-steps"` on that `main`. Broken so that no row is bound,
  the fixture's commit lacks `memory/project/readme-contract.txt`.
- AC2 — `--open-build aStandingOrder --keepalive-id k2` — with a new prompt record: `retired the finished record`, one `RUN.LANDED.*.md`
  and a `RUN.md` at `phase: RUNNING`. Broken so that any `RUN.md` is a run in progress, nothing is retired and the phase stays.
- AC3 — `git show HEAD:memory/builds/tDoor/README.md` — with the quoted ask it holds `spec-audit: 2026-10-01` right after `authorized-by:`, and preflight
  prints `spec-audit — opted in by README`. With no `authorized-by:` the README has no key and `spec-audit — not taken` is printed. AC1's
  prompt asks for nothing, and its output has neither line but preflight's own `not owed`. Broken so that the record is read at `HEAD`, neither
  the key nor a line appears.
- AC4 — `git status --porcelain` — with a changed `tools/push-main.sh` check 114 names `uncommitted tools/push-main.sh`; with `phase: BUILDING` check 122
  names `--resume`; with no id check 8 stands. After each, the status, the hash of `git ls-files -s`, `HEAD`, the branches and the README's checksum were
  what they were. Broken so that the tree is staged before the question, the stage differs. The recipe check 114 prints was run as
  printed, with its three placeholders filled, and opened the build in the new worktree.
- AC5 — `pre-commit` — a hook that exits 1: exit 1, the hook's line printed, and the same five readings as before. Broken so that
  the index alone is put back, the readings differ.
- AC6 — `--open-build tDoor --keepalive-id k1` — opened on 2026-12-26 with no `## The brief`: check 112 (and 119), and the last line names the commit
  that `HEAD` is, not pushed, and the same command. With the date set to 2026-10-01 that command printed `preflight OK`. The first form of
  this unit refused that second call at check 114 over the views the first call had rendered, which the record `2026-12-26-build-TOOL-aProppedDoor-2-deviation-11` tells. Broken so that
  a committed README is a build already open, the second call opens nothing.
- AC7 — `git merge-base --is-ancestor <commit> branch/tDoor` — with an unpushed commit of another build on local `main`: exit 1, `main` where it
  was, `preflight OK` on `branch/tDoor`. Broken so that the branch is cut from `HEAD`, check 114 refuses the foreign commit.
- AC8 — `gen_build_index.py --bind-readme aBatchedLintel` — the registry keeps its bytes. For a README with no row a first call adds one
  bound row and a second none. Broken so that a bound row alone is looked for, the exempt README gains a second row.
- AC9 — `git ls-remote origin` — under `ANCHOR_SCOPE="published"` the remote lists the run's branch at the opening commit, and preflight passes. Under
  a blank value check 122 names the anchor, and nothing is committed or pushed. Broken so that the push follows the preflight,
  preflight refuses the unpublished branch.
- AC10 — `check_record_creating` — `True` for an ended `--open-build` with exit 0 and no phase, `False` for exit 1. `scan_preflights` returns the
  session and slug of a transcript that ran it. With the two modules of `95b7ecac` the first is `False` and the second is empty.
- AC11 — `grep -c -- '--open-build'` — the guide, the Skill and `help/open-build.md` each hold it, and at `bafb40d4` the first two hold none. The Skill's
  render is 11629 bytes (DERIVED), which is its row, and equals the template with this project's values filled in.

S6 has no criterion for its old caller. `write_ask_views` was run by the driver of `bafb40d4` and by this one over seven states of a small repository, and
the printed lines and the stages were identical.

Owed to the close, because only a suite observes them: the arms of `--open-build` in region 3 of `tools/unattended/unattended.test.sh`, its parity row and its
case in the hostile matrix; the arm beside the placed build's in `gen_build_index.py --selftest`; and the two checks in `tools/runlog/selftest.py`.
Each was seen red and green here outside its suite, except the parity row and the matrix case, which were seen green alone.
