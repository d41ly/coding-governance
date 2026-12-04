**Serves:** research TOOL-dMindYourWords-1
**Caused-by:** PLAY-dClosedLoop-1

# dMindYourWords's asks on other builds against main `418a4dfed`: the ask fold's table

Node d, 2026-12-04, on `land/dClosedLoop-askfold-1204` at `418a4dfed`. The owner asked on 2026-12-04, "Can we amend the build specs that will stall to build all the asks in their own units?", scope "All 11 builds". This record edits no spec: its rows feed the spec writers who fold each wait into a unit of this build.

## Method

- **Population.** Every resolved section-8 fork and every section 2 to 6 line of this build's open specs that makes a unit depend on another build's delivery, per the briefs `memory/builds/dClosedLoop/prompts/2026-12-04-prompt-PLAY-dClosedLoop-1-askfold-*-brief.md`; each reader verified the briefs' leads and searched for misses.
- **Readers.** One `gov-reviewer` agent per group, read-only, each framed by a `gov-prompt-writer` agent; their handoffs sit beside the briefs in `memory/builds/dClosedLoop/prompts/`. Agents, by group: d `direct/a88a5cd52029b1721`.
- **The main loop** assembled the table by script from the readers' returns, sorted by spec, dropped the line numbers of code-file citations, and added the Fold column from the rules in `memory/builds/dClosedLoop/build/2026-12-04-build-PLAY-dClosedLoop-1-askfold.md`. It changed no verdict.
- **What it does not check.** No gate, suite or self-test ran. No skeptic re-ran the verdicts; the writer re-reads the code and both specs before it edits.

**Rows:** 9 (DERIVED from the returns): 6 LANDED, 3 WAIT. Fold: 6 LANDED, 3 OWN.

## Rows

| # | Spec | Order | Group | Fork | Verdict | Fold | Target | Deliverable | At HEAD | Change |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | d | F1 + §2 S6 — once dWitnessedBar's factory lands (MISS) | LANDED | LANDED | dWitnessedBar | TOOL-dWitnessedBar-13's legacy_ledger factory | tools/lib/legacy_ledger.py (with copies in memory-tree and gate-lint) | re-cite to tools/lib/legacy_ledger.py and drop the wait |
| 2 | 1 | 1 | d | F2 — the upgrade step when its grammar's build is not an ancestor | LANDED | LANDED | dSafePassage | TOOL-dSafePassage-1's step grammar and upgrade_steps.py | tools/govkit/upgrade_steps.py#STEP_KEYS / #STEPS_FILE is tracked at HEAD, so option (a)'s first branch holds and S9 builds. dSafePassage is now an ancestor (via dFurnishedOrders > dBoundRoles > dDeclaredLoop > dOrderedCharter), so the §3 line 'not an ancestor's' is stale | re-cite to tools/govkit/upgrade_steps.py#STEP_KEYS and drop the wait |
| 3 | 9 | 14 | d | F1 — Where does the slice's vocabulary point come from? (MISS) | WAIT | OWN | dFurnishedOrders | ORDER_SLOTS carries vocabulary | absent: no ORDER_SLOTS in tools/roles; the FO-4 spec tuple (:37-38) lacks 'vocabulary' (render_slot and ORDER_SLOTS themselves are CHAIN-BUILT by FO-4 S1) Ask row: TOOL-dMindYourWords-19, memory/builds/dMindYourWords/BACKLOG.md. Target terminal: no (dFurnishedOrders DEFERRED). Seam: tools/roles/roles_lib.py#ORDER_SLOTS (FO-4 S1, unbuilt). Readers: 9@14. | home: TOOL-dMindYourWords-9 (order 14), as its option (a) already says |
| 4 | 9 | 14 | d | F4 — How does the commit check reach .githooks/pre-commit? (MISS) | WAIT | OWN | dWellOiledMachine | a git-hook pack renderer for pre-commit staged arms | absent: .githooks/pre-commit has 0 'lexicon' lines and no pack-field renderer; WOM-10 renders harness events only Ask row: TOOL-dMindYourWords-20, memory/builds/dMindYourWords/BACKLOG.md. Target terminal: no. Seam: .githooks/pre-commit (its staged-arm sequence); WOM-10's dispatcher. Readers: 11@5, 9@14, 29@19. | home: TOOL-dMindYourWords-11 (order 5), whose S4 writes the first hand-written pre-commit block |
| 5 | 9 | 14 | d | §2 (MISS) | LANDED | LANDED | dTotalRecall | read_defs_at | tools/lexicon/extract_code.py#read_defs_at | re-cite to tools/lexicon/extract_code.py#read_defs_at and drop the wait |
| 6 | 12 | 4 | d | §2 build-run precondition (MISS) | LANDED | LANDED | dTotalRecall | extract_code, read_defs_at, extract_ranges | tools/lexicon/extract_code.py#read_defs_at and #extract_ranges | re-cite to tools/lexicon/extract_code.py#read_defs_at and drop the wait |
| 7 | 16 | 15 | d | §2 (MISS) | LANDED | LANDED | dWitnessedBar / dTotalRecall / dOrderedCharter | leg_factory, the pack key, read_defs_at | tools/run-gates/leg_factory.py; tools/run-gates/held_halves.py#DECLARATIVE_LEG_KEYS holds 'pack'; tools/lexicon/extract_code.py#read_defs_at | re-cite to tools/run-gates/leg_factory.py; and drop the wait |
| 8 | 17 | 17 | d | F4 — The two runtime keys spelling the session sense | WAIT | OWN | dWellOiledMachine | rename of the two runtime keys, or a recorded decision | absent: tools/policy/catalogue.toml and :538 still name runtime.attended-judge and -allowance; WOM-7/10/25 carry them unchanged Ask row: TOOL-dMindYourWords-21, memory/builds/dMindYourWords/BACKLOG.md. Target terminal: no. Seam: tools/policy/catalogue.toml (the runtime.attended-* rows). Readers: 17@17. | home: TOOL-dMindYourWords-17 (order 17); a rename edits WOM's carried nodes, so this unit's own recorded decision is the in-build form |
| 9 | 17 | 17 | d | §2 build-run precondition (MISS) | LANDED | LANDED | dOrderedCharter | instructions_edit.py, instruction_units.py | tools/playbook/instructions_edit.py and tools/playbook/instruction_units.py are tracked (dOrderedCharter 80/80 CLOSED) | re-cite to tools/playbook/instructions_edit.py and drop the wait |

## Fold outcome

- **Specs:** 6 specs revised (1, 9, 11, 12, 16, 17) (DERIVED: `git diff --stat` over the build's spec folder), each with one rev bump and one revision-log line; spec tokens and hygiene check 12 clean over each.
- **Rows:** rows 3, 4 and 8 folded; 1, 2, 5, 6, 7 and 9 re-cited; none refused; after the owner's approval of E1 to E6 (PLAY-dClosedLoop-1005, record 2026-12-04-prompt-PLAY-dClosedLoop-1-owner-edges): TOOL-dMindYourWords-16 builds its legs on TOOL-dTendedCadence-18 S1's `run_signal_leg` (E5, deviation 522, AC9).
- **Ask row to close:** TOOL-dMindYourWords-19 (unit 9), -20 (unit 11), -21 (unit 17), each when its unit lands.
- **Ask row to close:** TOOL-dTendedCadence-26, when TOOL-dMindYourWords-16 lands.
- **For the owner:** Row 4: spec 11 S12 adds pack fields to the landed derived commit-time list instead of rendering a hand-written lexicon block; spec 11 §8 F6 records it under principle.p18.
- **Left as found:** Spec 9's leg-factory wait was re-cited to `tools/run-gates/leg_factory.py#run_write` at the main loop's follow-up.
- **Left as found:** DEFERRED TOOL-dMindYourWords-29 still names unit 11's hook block; untouched.
