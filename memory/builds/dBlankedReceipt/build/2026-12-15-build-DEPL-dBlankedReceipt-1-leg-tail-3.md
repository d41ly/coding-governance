# DEPL-dBlankedReceipt-1 leg-tail 3 — spec tokens (a spec's own names resolve) failed in run unattended-179728116154478216793-1207969

**Serves:** leg-tail DEPL-dBlankedReceipt-1

- **Leg:** spec tokens (a spec's own names resolve)
- **Hash:** c82ac04891b0df0c832ff23c0deae3aa233575df
- **Run:** unattended-179728116154478216793-1207969
- **Sha:** 6ff4356594dad702a983b858882c5bc70b9343a3
- **Cause:** run:dBlankedReceipt

```
# run-gates | leg spec tokens (a spec's own names resolve) | exit 1
BUDGET WARN — memory/builds/*/spec/ · memory/builds/aMendedLedger/spec/units/2026-08-09-spec-aMendedLedger-5-u5-merge-driver.md · 49984 bytes over 49152 · budgets.enforce is warn · held at its recorded high-water 49730 in tools/template-size-highwater.txt, grown +254
gate-warn	size	memory/builds/aMendedLedger/spec/units/2026-08-09-spec-aMendedLedger-5-u5-merge-driver.md	memory/builds/*/spec/ · 49984 bytes over 49152
BUDGET WARN — memory/builds/*/spec/ · memory/builds/dClosedLoop/spec/2026-10-20-spec-PLAY-dClosedLoop-1.md · 125164 bytes over 49152 · budgets.enforce is warn · held at its recorded high-water 122396 in tools/template-size-highwater.txt, grown +2768
gate-warn	size	memory/builds/dClosedLoop/spec/2026-10-20-spec-PLAY-dClosedLoop-1.md	memory/builds/*/spec/ · 125164 bytes over 49152
spec-tokens: 31 live spec(s) · 3248 terminal spec(s) not graded · 848 token(s) graded · 269 citation(s) skipped (untracked path) · 40 waiver(s)
spec-tokens: bar join · 739 token(s) examined in 11 live spec(s) at/after SPEC_DIRECT_CUTOFF 2026-09-15 · 19 pre-cutoff live spec(s) carry one and are not graded
spec-tokens: guards join · 121 declared path(s) examined in 11 live spec(s) at/after SPEC_GUARD_LEGS_CUTOFF 2026-09-22 · 18 pre-cutoff live spec(s) carry a missing guarded leg and are not graded · 3 carry no Files touched sub-head · 0 declare a path and carry no Gates heading, not joined · excluded as broad (carried by more than 5 legs): tools/lib/ (36) tools/memory-tree/ (20) tools/memory-recall/ (16) tools/policy/ (16) tools/ (15) tools/runlog/ (15) tools/loop/ (13) tools/playbook/ (13) tools/roles/ (13) .githooks/ (11) tools/run-gates/ (8) tools/workflows/replay_scorer.py (8) tools/workflows/review_replay.py (8) tools/memory-tree/id_grammar.py (6) tools/memory-tree/tree_lib.py (6)
spec-tokens: claims join · 0 dossier-claim sentence(s) examined · 0 live spec(s) carry one · 0 object(s) cleared · canary held over 4 arm(s)
spec-tokens: covers join · 17 New arm line(s) in 10 live spec(s) · 14 carry a covers field · 35 token(s) graded
spec-tokens: source join · 0 sourced file(s) examined in 0 live spec(s) · 0 by bare name
spec-tokens: ac-order join · 1 of 31 live spec(s) · graded at/after SPEC_AC_ORDER_CUTOFF 2026-10-23 · 0 out of order
spec-tokens: 12 live spec(s) carry a Gates heading contributing NO leg name · 0 carry no Gates heading to grade · SPEC_LEGLINE_CUTOFF 2026-09-08
spec-tokens: hands-off join · 8 bullet(s) graded in live spec(s) · 7 payload token(s) · 0 silent (no live target in the build, or no source uid) · SPEC_HANDOFF_CUTOFF 2026-10-02
spec-tokens: size join · 31 live spec(s) · ceiling 49152 (default: not set in .governance/policy.toml; its legacy home tools/template-size-limits.txt:322 holds 49152) · mode warn, budgets.enforce is warn · largest unheld 48945 B memory/builds/aMendedLedger/spec/units/2026-08-09-spec-aMendedLedger-6-u6-doc-truth.md · 3 held at a recorded high-water · 2 warned
spec-tokens: carries join · 1584 chain spec(s) measured in 22 build(s), every status but WONTDO, not only live spec(s) · 509 clause(s) · 0 withdrawn · 524 owned node(s) · 0 finding(s), 0 at the Design exit only · SPEC_CARRIES_CUTOFF 2026-10-21
spec-tokens: packet join · 1 live chain run(s) · 1 packet(s) checked
spec-tokens: supersede join · 1 live spec(s) at/after SPEC_SUPERSEDE_CUTOFF 2026-11-03 · 0 hit(s) · 0 pre-cutoff live spec(s) carry it and are not graded · of 31 live spec(s) · no waiver reaches a hit
spec-tokens: arm-labels join · 21 label(s) in 4 spec(s), every status but WONTDO, not only live spec(s) · 0 hit(s)
spec-tokens: memory/builds/aOrientedCast/spec/2026-10-13-spec-TOOL-aOrientedCast-28.md [guards] `govkit selftest <- tools/unattended/` — §4 files-touched names tools/unattended/, which trips the guard of leg 'govkit selftest', absent from the §7 leg line
spec-tokens: memory/builds/aScoutedSeam/spec/2026-10-11-spec-DEPL-aScoutedSeam-1.md [guards] `govkit selftest <- WIRE-INTO-PROJECT.md` — §4 files-touched names WIRE-INTO-PROJECT.md, which trips the guard of leg 'govkit selftest', absent from the §7 leg line
spec-tokens: memory/builds/dPinnedHandoff/spec/2026-09-22-spec-TOOL-dPinnedHandoff-1.md [guards] `govkit selftest <- tools/memory-tree/.memory-tree.conf.example` — §4 files-touched names tools/memory-tree/.memory-tree.conf.example, which trips the guard of leg 'govkit selftest', absent from the §7 leg line
spec-tokens: memory/builds/dTotalRecall/prompts/2026-10-21-prompt-PLAY-dClosedLoop-1-packet.md [packet] `dTotalRecall` — packet.py --check exited 1: packet: dTotalRecall · memory/builds/dTotalRecall/prompts/2026-10-21-prompt-PLAY-dClosedLoop-1-packet.md · byte compare red · completeness 0 findings over clauses 26, gaps 22, parents 3, owed 7, roster 26, asks 21 · pin arm 7 instruments, 0 findings
spec-tokens: 4 unwaived hit(s), 0 stale row(s)
```
