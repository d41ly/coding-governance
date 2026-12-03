# TOOL-aMendedHold-21 — the verdict-epoch fixtures count and vouch for the import walk they lay beside every engine

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 20

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `verdict-epoch self-test` fails three arms, because every fixture lays `import_walk.py`
beside its engine and the gate has dated that module as a delegate since 2026-11-23. Two arms pin a
sibling count that is one short, and the fixture receipt vouches for one scanned file of two. The
two counts and the receipt follow the gate's scan set, so the three arms read what the gate prints
today.

## 2. Scope (IN)

- **S1** — The two closure arms of `tools/memory-tree/check-verdict-epoch.test.sh` expect
  `3 sibling module(s) and 1 other scanned file(s)` where they expect `2 sibling module(s)` today.
  Observed by AC1.
- **S2** — `write_receipt` in that suite writes one receipt row for each blob of the fixture's kit
  directory at HEAD, each with `oid` and `gov_oid` set to that blob, the engine's row carrying the
  version. Observed by AC2 and AC3.
- **S3** — Nothing else of the suite moves: no arm is added, dropped or re-ordered, and no owed exit
  changes. Observed by AC4.
- **S4** — The leg, run alone, exits 0 with no fewer `arm ok` lines than the base run printed plus
  three. Observed by AC5.

## 3. Non-goals (OUT)

- No edit to `tools/memory-tree/check-verdict-epoch.sh` or `tools/memory-tree/import_walk.py`. The
  gate dating the walk is a landed fix, and section 4 says why it is right.
- No removal of `import_walk.py` from the fixtures. The gate runs the walk from the graded tree's
  kit directory, so a fixture without it is no install.
- No speed-up of the leg and no change to its row in `tools/gate-legs.json`.

## 4. Design

### The reading, diagnosed

The leg was read alone on 2026-12-03 under the owner's `slow suites: all`. It exits 1 with `FAIL —
3 arm(s) failed`. The record is
`memory/builds/aMendedHold/build/2026-12-02-build-TOOL-aMendedHold-1-alone-base-lines.md`.

Every fixture is built by `engine`, which copies `import_walk.py` beside the engine
(`tools/memory-tree/check-verdict-epoch.test.sh@83edcce38f67:117`). That copy arrived with commit
cc767f77a, PLAY-dOrderedCharter-16, when the gate began to run the walk from the graded tree. The
gate's `DELEGATES` gained `import_walk.py` with commit dfbcba2f0 on 2026-11-23, because
`tree_lib.py` imports it since TOOL-dTotalRecall-23
(`tools/memory-tree/check-verdict-epoch.sh@f12c180078fe:290`). From that commit the scan set of
every fixture holds one more sibling than the suite was written against.

The three arms sit at lines 295, 323 and 379 of
`tools/memory-tree/check-verdict-epoch.test.sh@83edcce38f67`.

| Arm | What it owes | What the gate prints |
|---|---|---|
| the vouching receipt, line 295 | exit 0, `vendored at gov's memory-tree 1.6` | exit 1, `the bump is OLDER` |
| the closure control, line 323 | `2 sibling module(s) and 1 other` | `3 sibling module(s) and 1 other` |
| the lifted walk, line 379 | `2 sibling module(s) and 1 other` | `3 sibling module(s) and 1 other` |

The closure line counts the read paths directly inside the kit directory
(`tools/memory-tree/import_walk.py@f6e62503953c:121`). In the control fixture those are
`asbuilt_view.py`, `deviation_join.py` and `import_walk.py`.

The receipt check passes only when every scanned file has a row whose `oid` and `gov_oid` are its
blob at HEAD (`tools/memory-tree/check-verdict-epoch.sh@f12c180078fe:484`). `write_receipt` writes
one row, the engine's (`tools/memory-tree/check-verdict-epoch.test.sh@83edcce38f67:285`). The scan
set of that fixture is the engine and `import_walk.py`, so the walk has no row, the check returns 1
and the gate falls through to the topological rule.

Both readings were reproduced on 2026-12-03 by running the gate over scratch repositories built as
the suite builds them. The closure fixture prints the `3 sibling` line and exits 0. The vendored
fixture with the engine-only receipt exits 1 on `the bump is OLDER`.

### Product or suite

The defect is in the suite. Commit dfbcba2f0 added the module to `DELEGATES` on purpose: a change
to the walk moves the leg readers' versions, so the gate must date it. An install receipt records
every installed file, so a receipt that vouches for the engine alone is a fixture no install
writes. The two counts were true when PLAY-dOrderedCharter-16 wrote them and went stale against
the list.

### The fix

**The two needles.** Each takes `3` for `2`. The count still discriminates: the lifted-walk arm is
red against a walk that counts a dynamic load, which exits 2 naming `newmod.py`, and the control is
red against a label that counts the tool-root checker as a sibling, which reads 4.

**The receipt.** `write_receipt` reads `git ls-tree -r HEAD` over the fixture's kit directory and
writes one row per blob, with the fields it writes today. The engine's row keeps the `version`
field built from the function's second argument. The gate reads `path`, `oid`, `gov_oid` and the
engine row's `version`, and no other field. Deriving the rows from the tree keeps the receipt whole
when the fixture gains another module.

The fix was probed on 2026-12-03 over the vendored fixture, with a receipt holding both rows.

| Receipt | Exit | Line read |
|---|---|---|
| engine row only, version 1.6 | 1 | `the bump is OLDER than the change it claims to date` |
| both rows, version 1.6 | 0 | `clean — vendored at gov's memory-tree 1.6` |
| both rows, version 1.5 | 1 | `the bump is OLDER than the change it claims to date` |

All three readings are PINNED, measured 2026-12-03 on node `a`.

The third row is a gain. The arm `a receipt naming another version than the constant still FAILS`
passes today on the missing row, before the version is compared. With a whole receipt it fails on
the version alone, which is what its label says it tests. The arm `a local edit the receipt does
not record still FAILS` keeps its meaning: its edit moves the engine's blob off the receipt.

No help page moves. No page under `help/` names this suite's fixtures.

### Alternatives rejected

- Dropping `import_walk.py` from `DELEGATES`. It reverses commit dfbcba2f0 and edits the grader so
  its own red goes away.
- Stopping `engine` from copying the walk into the three fixtures. The gate runs the walk from the
  fixture's kit directory, so it would exit 2 there with the walk's file missing.
- Adding the walk's row to the receipt as a second typed literal. The receipt would go stale at the
  next module a fixture lays, as the count did.

### Files touched (estimate)

- `tools/memory-tree/check-verdict-epoch.test.sh`

## 5. Acceptance criteria

- **AC1** — When `grep -c "is 3 sibling module(s) and 1 other scanned file(s)"
  tools/memory-tree/check-verdict-epoch.test.sh` runs, it prints `2`, and the same count for `is 2
  sibling module(s)` prints `0`.
  Red when: a closure arm still pins the count from before the walk was a delegate.
- **AC2** — When the vendored fixture is built in a scratch repository as the suite builds it, its
  receipt written by the new `write_receipt` at version 1.6, and `bash
  tools/memory-tree/check-verdict-epoch.sh` runs in it with `GATE_PUSH_BASE` at the fixture's base,
  the gate exits 0 and prints `clean — vendored at gov's memory-tree 1.6`.
  Red when: the receipt lacks a row for a scanned file, where the gate exits 1 on `the bump is
  OLDER`, the base reading.
  - `fixture:` a scratch repository under `%TEMP%`, built by the pass; the tree holds none.
  - `cost:` under a minute.
- **AC3** — When the same fixture's receipt is written at version 1.5, the gate run of AC2 exits 1
  and prints `the bump is OLDER`, and the receipt the fixture committed, read by `git show`, holds a
  row whose `path` ends `import_walk.py`.
  Red when: the version mismatch is masked by a missing row, or the receipt is engine-only.
- **AC4** — When `git diff 41554698f -- tools/memory-tree/check-verdict-epoch.test.sh` runs, every
  changed line sits inside `write_receipt` or is one of the two needles, and `grep -c "arm '"` over
  the suite prints the count it prints over `git show
  41554698f:tools/memory-tree/check-verdict-epoch.test.sh`.
  Red when: the diff adds, drops or re-labels an arm, or moves an owed exit.
  - `figure:` DERIVED. Both counts are read by the one pattern, at the base and at the fix commit.
- **AC5** — When the leg `verdict-epoch self-test` runs alone at the fix commit, it exits 0 and
  prints `PASS — check-verdict-epoch: all arms held`.
  Red when: any line begins `arm FAIL`.
  - `permission:` the main loop runs the leg, under the owner's typed opt-in for this slow suite; a
    role agent runs no suite.
  - `figure:` DERIVED. The `arm ok` counts are read from the two runs' own logs.

## 6. Gates

The main loop observes the leg below alone at the close, by its argv in `tools/gate-legs.json` with
`{prefix}` as `tools`. It owes exit 1 at the base and exit 0 at the fix commit, with three more
`arm ok` lines than the base run printed. Both readings land under `build/`. The unit adds and
moves no arm: the three arms are red at the base and are the regression arm.

`verdict-epoch self-test`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is the suite's own `write_receipt` and `engine` helpers in
`tools/memory-tree/check-verdict-epoch.test.sh`; the unit changes what one writes and two needles,
and builds nothing. `tools/codebase-map/reuse_lookup.py "a fixture install receipt vouches for
every scanned delegate blob"` ranked the `fixture` helpers of three other suites, none of which
writes a receipt. Recall returned the PLAY-dOrderedCharter-16 acceptance ledger, which holds the
closure line as that unit first pinned it, and the TOOL-dTrueNorth-25 spec for the closure walk.

Recall terms used: legacy_ledger dead-path waivers DELEGATES import_walk receipt CODEX_MAX charter
cap check-8 exit table RUNLOG_CLEAN refuse_wrong_shell policy-unrecorded bypass
