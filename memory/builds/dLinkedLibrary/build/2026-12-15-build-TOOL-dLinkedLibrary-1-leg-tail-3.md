# TOOL-dLinkedLibrary-1 leg-tail 3 — spec tokens (the pass's own spec) failed in run unattended-179734513323012220667-264894

**Serves:** leg-tail TOOL-dLinkedLibrary-1

- **Leg:** spec tokens (the pass's own spec)
- **Hash:** 39f21d385fee9ffde235007e9c448f31caae33b9
- **Run:** unattended-179734513323012220667-264894
- **Sha:** bb692598e1dd1b81f5d70ed7ab8c380a3073465e
- **Cause:** run:dLinkedLibrary

```
# run-gates | leg spec tokens (the pass's own spec) | exit 1
spec-tokens: --pass-spec · HEAD~1..HEAD · TOOL-dLinkedLibrary-11 · memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md
BUDGET WARN — memory/builds/*/spec/ · memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md · 70641 bytes over 49152 · budgets.enforce is warn
gate-warn	size	memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md	memory/builds/*/spec/ · 70641 bytes over 49152
spec-tokens: --spec · 1 named spec(s) graded whatever their status · 1 live spec(s) · 0 terminal spec(s) not graded · 30 token(s) graded · 0 citation(s) skipped (untracked path) · 53 waiver(s)
spec-tokens: bar join · 65 token(s) examined in 1 live spec(s) at/after SPEC_DIRECT_CUTOFF 2026-09-15 · 0 pre-cutoff live spec(s) carry one and are not graded
spec-tokens: guards join · 14 declared path(s) examined in 1 live spec(s) at/after SPEC_GUARD_LEGS_CUTOFF 2026-09-22 · 0 pre-cutoff live spec(s) carry a missing guarded leg and are not graded · 0 carry no Files touched sub-head · 0 declare a path and carry no Gates heading, not joined · excluded as broad (carried by more than 5 legs): tools/lib/ (37) tools/memory-tree/ (26) tools/memory-recall/ (22) tools/policy/ (22) tools/runlog/ (21) tools/playbook/ (20) tools/loop/ (19) tools/roles/ (19) tools/ (15) .githooks/ (11) tools/run-gates/ (8) tools/workflows/replay_scorer.py (8) tools/workflows/review_replay.py (8)
spec-tokens: claims join · 0 dossier-claim sentence(s) examined · 0 live spec(s) carry one · 0 object(s) cleared · canary held over 4 arm(s)
spec-tokens: covers join · 3 New arm line(s) in 1 live spec(s) · 3 carry a covers field · 6 token(s) graded
spec-tokens: source join · 0 sourced file(s) examined in 0 live spec(s) · 0 by bare name
spec-tokens: ac-order join · 1 of 1 live spec(s) · graded at/after SPEC_AC_ORDER_CUTOFF 2026-10-23 · 0 out of order
spec-tokens: 0 live spec(s) carry a Gates heading contributing NO leg name · 0 carry no Gates heading to grade · SPEC_LEGLINE_CUTOFF 2026-09-08
spec-tokens: hands-off join · 0 bullet(s) graded in live spec(s) · 0 payload token(s) · 3 silent (no live target in the build, or no source uid) · SPEC_HANDOFF_CUTOFF 2026-10-02
spec-tokens: size join · 1 live spec(s) · ceiling 49152 (default: not set in .governance/policy.toml; its legacy home tools/template-size-limits.txt:322 holds 49152) · mode warn, budgets.enforce is warn · largest unheld 70641 B memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md · 0 held at a recorded high-water · 1 warned
spec-tokens: carries join · skipped under --spec
spec-tokens: packet join · skipped under --spec
spec-tokens: supersede join · 0 live spec(s) at/after SPEC_SUPERSEDE_CUTOFF 2026-11-03 · 0 hit(s) · 0 pre-cutoff live spec(s) carry it and are not graded · of 1 live spec(s) · no waiver reaches a hit
spec-tokens: arm-labels join · 0 label(s) in 0 spec(s), every status but WONTDO, not only live spec(s) · 0 hit(s)
spec-tokens: memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md [guards] `annotations-read self-test <- tools/memory-tree/annotations.py` — §4 files-touched names tools/memory-tree/annotations.py, which trips the guard of leg 'annotations-read self-test', absent from the §7 leg line
spec-tokens: 1 unwaived hit(s), 0 stale row(s)
```
