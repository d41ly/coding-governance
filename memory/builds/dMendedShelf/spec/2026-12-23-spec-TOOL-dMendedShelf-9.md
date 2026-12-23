# TOOL-dMendedShelf-9 — the roles adopter self-test's arm 31 fixture carries the memory-tree modules its reader loads, and arm 36 is re-grounded

**Status:** SPECCED · rev-1 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · closes TOOL-dQuietDisk-49

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md) | research | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |

<!-- /gen:spec-records -->

## 1. Goal

The roles adopter self-test reds three cases of arm 31 and one of arm 36, and is killed at its held
bound, PINNED at 566 s like the rest to held run 51049694464. Arm 31's fixture copies the policy and playbook kits
but not the memory-tree modules the playbook kit's unit reader now loads, so its unit join reads
unarmed. This unit fixes arm 31's fixture, finds and fixes arm 36's cause, and holds the bound for
the owner in §8 F2.

## 2. Scope (IN)

- **S1** — Arm 31's fixture copies `design_lib.py` and `tree_lib.py` from the memory-tree kit into the
  fixture's tool root, through the single-file copy loop that already copies
  `workflows/replay_scorer.py`. Observed by AC1.
- **S2** — Arm 36's `facts` case is fixed where §8 F1's probe finds its cause. Observed by AC2.
- **S3** — The held bound is resolved as §8 F2's answer says, and this unit closes its ask only once
  that answer is built. Observed by AC3.

## 3. Non-goals (OUT)

- The playbook kit's dependency on `design_lib.py`, added by `PLAY-dOrderedCharter-12`, which stands.
- Copying the whole memory-tree kit into the fixture. Its tree is large, and the suite is already over
  its bound.
- Editing `tools/run-gates/selftest-budgets.txt`, unless F2's answer widens this build to it.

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
`field.input.spec?`. So either the render hands a block the line does not name, or a handed block has
no fact line, or a fact of the spec leaks. F1's probe says which, and S2 fixes the render or the
fixture accordingly.

### The bound

The held bound is the row's budget plus `max(floor, fraction × budget)`. The row is
`tools/run-gates/selftest-budgets.txt@974dbcd3:125`, a budget PINNED at 283 s that its own text says
was PINNED by declaration and a proxy, never measured from a run.

### Files touched (estimate)

- `tools/roles/adopt-roles.test.sh` — S1, and S2 where F1 finds the fixture stale
- `tools/roles/handoff.py` — S2 where F1 finds the render at fault, with `KIT_ROLES_VERSION` in
  `tools/roles/roles_lib.py` as the kit epoch leg asks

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
- **AC2** — When arm 36's block runs alone under the same probe, `facts 1` prints. At BASE `facts 0`
  prints.
  Red when: the count of fact lines and the count of handed blocks still differ, or a spec fact is
  read as a handed one.
- **AC3** — When §8 F2 reads `RESOLVED`, the unit's acceptance ledger names the answer and the
  observation that the held bound fits, or names `TOOL-dQuietDisk-49` still open.
  Red when: the unit closes the ask while F2 is unresolved.
  permission: measuring the suite's cost runs a slow suite, on the owner's typed `slow suites:` only.

## 7. Gates

`roles adopter self-test` · `spawn-guard self-test` · `unattended-build self-test` · `policy fixtures` · `kit epoch (shipped bytes move, the version moves)` · `memory hygiene` · `writing practice (records and units)`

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
- **F2** — How does the roles adopter self-test come to fit its held bound?
  - (a) Re-price the suite's row in `tools/run-gates/selftest-budgets.txt` from a reading of the suite
    alone, under the owner's `slow suites:`, as the row's own text asks. This widens the build's
    non-goal by one row of a file a sibling build owns.
  - (b) Hand the row to the build that owns `tools/run-gates/`, as an ask naming the held log, and
    leave `TOOL-dQuietDisk-49` open here.
  - (c) Cut the suite's cost inside the roles kit, which needs the same reading (a) takes.
  - Recommendation: (a), the same added unit `TOOL-dMendedShelf-7`'s F1 recommends, so one reading
    session re-prices both rows. It needs the owner's `slow suites:` and the owner's widening.

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.

## 10. Reuse audit

No existing seam fits beyond the fixture's own single-file copy loop, which S1 extends by two rows
rather than adding a second copy path. No reuse scout record exists for this build, and the recall
probe returned only the held-red ask filings, which is the evidence.

Recall terms used: `held self-test daily job runner fixture default branch init GOV_DEFAULT_BRANCH environment red`
