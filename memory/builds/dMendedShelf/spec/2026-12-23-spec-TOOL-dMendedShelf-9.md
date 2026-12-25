# TOOL-dMendedShelf-9 — the roles adopter self-test's arm 31 fixture carries the memory-tree modules its reader loads, and arm 36 is re-grounded

**Status:** CLOSED · rev-3 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · advances TOOL-dQuietDisk-49

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedShelf-9-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedShelf-9-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dMendedShelf-9-deviation-17.md](../build/2026-12-23-build-TOOL-dMendedShelf-9-deviation-17.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-9-deviation-18.md](../build/2026-12-23-build-TOOL-dMendedShelf-9-deviation-18.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-9-deviation-19.md](../build/2026-12-23-build-TOOL-dMendedShelf-9-deviation-19.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-9-deviation-20.md](../build/2026-12-23-build-TOOL-dMendedShelf-9-deviation-20.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md) | research | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-23-prompt-TOOL-dMendedShelf-9-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-9-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-9-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-9-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-9-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-9-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-9-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-9-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-9-fold.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-9-fold.md) | research | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-9-revision.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-9-revision.md) | research | — |
| [2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |

<!-- /gen:spec-records -->

## 1. Goal

The roles adopter self-test reds three cases of arm 31 and one of arm 36, and is killed at its held
bound, PINNED at 566 s like the rest to held run 51049694464. Arm 31's fixture copies the policy and playbook kits
but not the memory-tree modules the playbook kit's unit reader now loads, so its unit join reads
unarmed. This unit fixes arm 31's fixture, finds and fixes arm 36's cause, and files the bound's
row as an ask for the build that owns `tools/run-gates/`. No criterion here claims the suite fits its
bound. `TOOL-dQuietDisk-49` stays open after this unit, advanced by arms 31 and 36, not closed.

## 2. Scope (IN)

- **S1** — Arm 31's fixture copies `design_lib.py` and `tree_lib.py` from the memory-tree kit into the
  fixture's tool root, through the single-file copy loop that already copies
  `workflows/replay_scorer.py`. Observed by AC1.
- **S2** — The pass runs §8 F1's probe first, before any edit, and records its two counts and its
  list in the unit's acceptance ledger. F1 printed 8 facts, 7 heads and no fact naming `nothing.md`.
  The eighth fact belongs to the `### task:reuse` block. `TOOL-dLinkedLibrary-2` S8 hands that block
  to every role a named unit is rendered for, and `handoff.py` appends `task:reuse?` to `reads` for it
  (`tools/roles/handoff.py@f1dfa650:1447`). That is a closed unit's recorded design. So arm 36's case
  moves, not the render: it counts the `task` family and wants 8, with `### task:reuse` among the heads
  (`tools/roles/adopt-roles.test.sh@505e2f69:2258`). `tools/roles/handoff.py` is untouched. Observed
  by AC2.
- **S3** — The unit files one ask for the build that owns `tools/run-gates/`, in the shape §4 "The
  bound" gives. It changes no budget row and closes no held-bound ask. Observed by AC3.

## 3. Non-goals (OUT)

- The playbook kit's dependency on `design_lib.py`, added by `PLAY-dOrderedCharter-12`, which stands.
- Copying the whole memory-tree kit into the fixture. Its tree is large, and the suite is already over
  its bound.
- Editing `tools/run-gates/selftest-budgets.txt`. The file stays untouched, and its row is the filed
  ask's to re-price.
- Closing `TOOL-dQuietDisk-49`. It stays open after this unit, advanced not closed, because only the
  re-priced row can turn the held run green.

### Edges

none

## 4. Design

### Arm 31

The held log's evidence lines for cases `ac6b` and `ac6a` both read `the unit join is unarmed — no
playbook kit reads the instruction units ... no memory-tree kit holding design_lib.py in this
install`. Case `ac6b` wants `5 unit tag(s) resolved` and `ac6a` an R9 line for a planted orientation
tag; neither can appear while the join is unarmed. Case `ac4b`'s `render_agents.py --write` exits 2
with a traceback out of the fixture's `tools/playbook/load_sets.py`. Its cause is read as the same
missing module, and AC1 confirms it.

The fixture copies `policy` and `playbook` whole, then `workflows/replay_scorer.py` alone
(`tools/roles/adopt-roles.test.sh@d623d750:1779`). `tools/memory-tree/design_lib.py` imports
`tools/memory-tree/tree_lib.py` at module level, and imports `history_store` only inside a function
that tolerates its absence. S1 adds the two modules as rows of that loop.

### Arm 36

The case asserts `len(facts) == len(heads) == 7` with no fact naming the spec's planted
`nothing.md`. The 7 is derived from the fixture's own `reads:` line, which names six brief fields and
`field.input.spec?`. F1's probe runs first and has three outcomes, and S2's fix follows the one it
prints.

- A count departs from 7. Either the render hands a block the line does not name, or a handed block
  has no fact line. The fix is in `tools/roles/handoff.py`.
- A fact names `nothing.md`. A fact of the spec leaks into the handed facts. The fix is in
  `tools/roles/handoff.py`.
- Both counts are 7, no fact names `nothing.md`, and the case is still red. The case reads the render
  wrongly. The fixture's case moves, naming the unit that changed the render.

Whichever outcome holds, the ledger records the probe's printed values before the fix.

### The bound

The held bound is the row's budget plus `max(floor, fraction × budget)`. The row is
`tools/run-gates/selftest-budgets.txt@974dbcd3:125`, a budget PINNED at 283 s that its own text says
was PINNED by declaration and a proxy, never measured from a run. This unit leaves that row as it
stands and hands it on.

S3 files the ask through the memory-tree kit's records door, `gov_record.py new ask`
(`tools/memory-tree/gov_record.py#write_new_ask`). Its shape:

- `--build dMendedShelf` and `--family TOOL`. No build owns `tools/run-gates/`, because the charter's
  streams have no fixed ownership. `dLeanLanding`, which edits it, holds no `BACKLOG.md`
  (`memory/builds/dLeanLanding/README.md@7689db93:41`). A row written into another build's record from
  this branch would be a shared-record write. The ask is `TOOL-dMendedShelf-14`, filed the same way
  `TOOL-dMendedShelf-13` was for the playbook row.
- `--text` addressed to the owner of `tools/run-gates/`, naming the row
  `tools/run-gates/selftest-budgets.txt@974dbcd3:125` and asking it re-priced from a reading of the
  roles adopter self-test alone, as the row's own text asks.
- `--sev HIGH`, the severity `TOOL-dQuietDisk-49` holds, its reason the held kill.
- a `--clause accept` that the held job's next run of the roles adopter self-test ends inside its
  bound. The door refuses an ask with no `accept` clause
  (`tools/memory-tree/backlog.py#check_ask_acceptable`).
- the held log's kill line for this suite, cited with run 51049694464, in the text or a `--clause`.

### Files touched (estimate)

- `tools/roles/adopt-roles.test.sh` — S1, and S2's move of arm 36's case
- `memory/builds/dMendedShelf/BACKLOG.md` — S3's ask, written through `gov_record.py new ask`
  (`tools/memory-tree/gov_record.py#write_new_ask`)
- `memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-9-1-acceptance-ledger.md` —
  the probe values S2 and AC2 name

## 5. Production-readiness checklist

- security — N/A for S1; an S2 change to the render keeps every handed block fenced as
  `TOOL-dBoundRoles-45` narrows it.
- perf / scale — S1 copies two files; the suite's cost is F2's.
- error / empty / loading states — with the modules present, the join's unarmed note no longer
  prints, which arm 31's `ac6c` case still observes by renaming the reader away.
- observability — the arm labels are unchanged.
- risks — F2 left open leaves the ask red on the held job; the unit's summary says so.
- testing — AC1 and AC2 run arms 31 and 36 alone, seen red at BASE.
- migration — N/A: no stored shape moves.
- user docs — N/A unless S2 changes what a render hands; then `help/roles.md` moves with it.

## 6. Acceptance criteria

- **AC1** — When arm 31's block of the roles adopter suite runs alone under a probe that
  sources the suite's fixture helpers, cases `ac6b`, `ac4b` and `ac6a` print `1`, and `ac6c` still
  prints `1`. At BASE the first three print `0` with the unarmed-join evidence line.
  Red when: the fixture still lacks `design_lib.py` or `tree_lib.py`.
- **AC2** — When arm 36's block runs alone under the same probe, `facts 1` prints, whichever of
  §4's three outcomes F1's probe printed. At BASE `facts 0` prints. A `grep` of the unit's acceptance
  ledger's F1 section finds the probe's fact count, its head count and its `nothing.md` list. The
  probe ran at BASE before any edit, and the ledger's text records that order. The ledger itself is
  committed in the pass commit, beside the fix. A ledger-only commit ahead of the fix would red the
  pre-commit hook's check 9, which renders the build index over a worktree where the ask door has
  already staged its rows.
  Red when: the count of fact lines and the count of handed blocks still differ, a spec fact is read
  as a handed one, or the ledger holds no probe values.
- **AC3** — When `grep -n 'selftest-budgets.txt@974dbcd3:125'` runs over
  `memory/builds/dMendedShelf/BACKLOG.md`, it finds the filed ask, addressed to the owner of
  `tools/run-gates/`, and that ask carries an `accept` clause. The unit's acceptance
  ledger names the ask's id and `TOOL-dQuietDisk-49` still open. `git diff` of the unit's commits
  touches no line of `tools/run-gates/selftest-budgets.txt`.
  Red when: no ask names the row, the unit closes `TOOL-dQuietDisk-49`, or the budgets file moves.

## 7. Gates

`roles adopter self-test` · `spawn-guard self-test` · `unattended-build self-test` · `recall floor` · `recall floor arms` · `policy fixtures` · `kit epoch (shipped bytes move, the version moves)` · `memory hygiene` · `writing practice (records and units)`

New arm: tools/roles/adopt-roles.test.sh · covers AC1 AC2 · the BASE fixture copy loop, and the BASE render or fixture F1 names · none

## 8. Open questions

- **FACT-QUESTION · F1** — Which count departs from 7 in arm 36's render at BASE, and why?
  - Probe: run arm 36's render at BASE under the probe AC1 uses, and print the number of fact lines,
    the number of handed `### brief:` and `### input:` heads, and any fact naming `nothing.md`.
  - Decides: more heads than the `reads:` line names is a render handing an undeclared block; fewer
    facts than heads is a block handed without its fact; a `nothing.md` fact is the spec's leak. Each
    is fixed in `tools/roles/handoff.py`. Both counts at 7 with the case still red means the case reads
    the render wrongly, and the fixture moves, naming the unit that changed the render.
  - Liveness: the probe prints two integers and a list, and any of the three outcomes is a value it
    can print.
  - Recommendation: run it first in the pass and record the counts in the unit's acceptance ledger.
  - RESOLVED (agent, 2026-12-23, delegated): as recommended. The probe runs first in the pass, and its
    counts go to the acceptance ledger. §2 S2, §4 "Arm 36" and §6 AC2 hold for each of its outcomes.
    options: (probe-first) · pick: (probe-first) · admitted-by: principle.p18
- **F2** — How does the roles adopter self-test come to fit its held bound?
  - (a) Re-price the suite's row in `tools/run-gates/selftest-budgets.txt` from a reading of the suite
    alone, under the owner's `slow suites:`, as the row's own text asks. This widens the build's
    non-goal by one row of a file a sibling build owns.
  - (b) Hand the row to the build that owns `tools/run-gates/`, as an ask naming the held log, and
    leave `TOOL-dQuietDisk-49` open here.
  - (c) Cut the suite's cost inside the roles kit, which needs the same reading (a) takes.
  - Recommendation: (a), the same added unit `TOOL-dMendedShelf-7`'s F1 recommends, so one reading
    session re-prices both rows. It needs the owner's `slow suites:` and the owner's widening.
  - RESOLVED (agent, 2026-12-23, delegated): (b), as for `TOOL-dMendedShelf-7`. The row goes to the
    owning build as the ask §4 "The bound" shapes, and `TOOL-dQuietDisk-49` stays open here. (a) and
    (c) each need a slow suite the owner has not opted into, and (a) also works outside the build's
    owned area.
    options: (b) · pick: (b) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §1 §2 §3 §4 §6 §8 · revised by `2026-12-23-prompt-TOOL-dMendedShelf-9-revision`.
  F1 is resolved as recommended. Its probe runs first and its counts go to the ledger, and S2, §4 and
  AC2 now hold for each of its three outcomes. F2 is resolved as (b). S3 files the bound's row as an
  ask, whose shape §4 names. §3 keeps the budgets file untouched and `TOOL-dQuietDisk-49` open.
  AC3 observes the filed ask, and the status tail now advances that ask rather than closing it.
- rev-3 · 2026-12-23 · §2 S2 · §4 The bound · §4 Files touched · §6 AC2 · AC3 · §7 · folds
  `2026-12-23-build-TOOL-dMendedShelf-9-deviation-17`, `2026-12-23-build-TOOL-dMendedShelf-9-deviation-18`,
  `2026-12-23-build-TOOL-dMendedShelf-9-deviation-19` and
  `2026-12-23-build-TOOL-dMendedShelf-9-deviation-20`. S2 records F1's 8 facts and 7 heads, where the
  eighth fact is the `task:reuse` block, so arm 36's case moves and `handoff.py` does not. The bound's
  ask `TOOL-dMendedShelf-14` is filed in this build's backlog for the owner of `tools/run-gates/`, and
  AC3 greps that backlog. Files touched names the backlog and the ledger, and §7 gains the
  `recall floor` and `recall floor arms` legs whose guard that backlog trips. AC2's ledger is committed in
  the pass commit, and the probe still ran before any edit.

## 10. Reuse audit

No existing seam fits beyond the fixture's own single-file copy loop, which S1 extends by two rows
rather than adding a second copy path. No reuse scout record exists for this build, and the recall
probe returned only the held-red ask filings, which is the evidence.

Recall terms used: `held self-test daily job runner fixture default branch init GOV_DEFAULT_BRANCH environment red`
