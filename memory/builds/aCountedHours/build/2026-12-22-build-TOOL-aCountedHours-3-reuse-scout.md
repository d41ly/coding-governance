**Serves:** none — the concept tests that precede units 36 to 39; each spec cites them, and the ask they are named for has no spec
**Caused-by:** TOOL-aCountedHours-3
**Answers:** memory/builds/aCountedHours/prompts/2026-12-22-prompt-TOOL-aCountedHours-3-2-reuse-scout.md task-sha=ef3c165e0209

# Reuse scout — the next unit starts without waiting for the pass legs, its return

The return of the gov-reuse-scout spawned from `memory/builds/aCountedHours/prompts/2026-12-22-prompt-TOOL-aCountedHours-3-2-reuse-scout.md`,
extracted from its transcript by script. It serves the fix the owner ruled on 2026-12-22 as "Don't wait", which no unit builds yet.

## Matches
- tools/workflows/unattended-unit.js (nextAction, lines 843-871) — start the next unit without waiting — change the order here: line 861 says 'at the main loop before the next dispatch and before any later commit'. The fold field of the same return is the precedent: tools/roles/SKILL.template.md:152 acts on it 'beside the next dispatch and never before it'.
- tools/workflows/unattended-unit.js (passBase) with tools/unattended/pass-tree.sh --merge — a still tree for the legs to grade — a pass can already build in its own worktree and its legs run there; that order still says 'before that worktree is merged back', a second wait to settle.
- tools/run-gates/pass-legs.sh — run the legs beside other work — reuse as is: it takes --base, sets GATE_TURNSTILE=0 and records base, head, verdict and a status per leg in <git-dir>/gate-pass-legs.txt, which each run replaces.
- tools/hooks/scratch-guard.js (readOpenReds, checkRedLane) — a red found later still reaches a fix — reuse: a ledger row stays open at HEAD or at any unlanded ancestor, so a later unit's commit does not close the lane.
- tools/memory-tree/build_records.py (new, join and seen red-fix) and tools/memory-tree/routed_commits.py (--red-fix-limits) — record and bound the late fix — reuse unchanged.
- tools/unattended/unattended.sh (verb_dispatch --fix-of leg:<leg name>) — a late fix run as a dispatched fix pass — reuse: it records the red at the pass's key and keeps the check's own files out of the write set.
- tools/unattended/unattended.sh (verb_dispatch: the read_open_passes sibling set and the consumes-from edge refusal near line 20747) — hold only units that share files with, or build on, the unit being checked — extend the edge refusal: it admits a consumer once its producer is CLOSED or WONTDO, and no read of the producer's leg result was found there.
- tools/memory-tree/BUILD-METHOD.template.md (M6), tools/unattended/PROTOCOL.template.md (section 12, lines 704-706), tools/unattended/VERBS.template.md:1511, tools/roles/SKILL.template.md:151 — the rule's text — edit these four with their live copies: BUILD-METHOD.md, UNATTENDED-PROTOCOL.md and UNATTENDED-VERBS.md under memory/guides/, and .claude/skills/build/SKILL.md. M6 also says 'A pass whose check is red is not followed by another', which the ruling narrows.

**Index:** 4630b8c2

**Seam:** `tools/workflows/unattended-unit.js`

## Evidence

ROWS, one per member of the population:
- the build loop starting the next unit without waiting for the pass legs of the one before · searched 'pass legs', PASS_LEGS, nextAction and 'before the next dispatch' over tools, memory/guides, .claude and skills; read the return in unattended-unit.js, the hand-out in unattended-build.template.js, and verb_dispatch · seam · the wait is an instruction in one return field and four source texts, and no code in --dispatch was found that enforces it
- a red found later still reaching a fix · searched red-fix, readOpenReds, gate-ledger.tsv and fix-of; read the scratch-guard lane, the ledger writer in run-gates.sh, the red-fix records in memory/HYGIENE.md, and item.build.fix-pass in tools/loop/loop.toml · seam · the red-fix lane and --fix-of already carry a late red, but holding dependents on it is not built

GAPS THE SEAMS LEAVE OPEN:
1. Moving tree: if the next unit writes in the tree the legs are grading, a run with no failed leg ends TREE MOVED, exit 3 (tools/run-gates/run-gates.sh@bd3d8e66:6257-6259, 6628). A failed leg outranks that, so it may be the next unit's half-written work.
2. Ledger per worktree: readRedLane reads only the writing worktree's own git dir, so a red recorded in a pass worktree is not seen from the run's main tree after the merge.
3. Dependents: the scope row at memory/builds/aCountedHours/BACKLOG.md:63 wants a red fixed 'before anything builds on that unit'. The edge refusal reads spec status, so a CLOSED producer with a red leg does not hold its consumer.
4. Order gate: it already admits a later unit once every earlier one is terminal or dispatched, so it does not add the wait.

CENSUS: a unit's return orders follow-up work in two ways only, nextAction before the next dispatch and fold beside it. No majority binds; fold matches the ruling.

TESTS pinning today's wording: tools/workflows/unattended-build.test.sh@027f6931:1465, 1553, 1610.

BUG CLASSES from gotchas.py --for-paths that bear on this: fixed-base-assumes-one-commit-per-pass, orchestrator-hand-off-owed-a-disposition, two-answers-to-one-question, degradation-known-but-unreported.

LIMITS: the index was read whole as printed, but it cuts its longer lists with '… more' lines. The --asks --path probe returned no ask for the two harness paths. One recall query printed nothing with its error stream hidden, so it counts as no evidence. No gate or test was run.
