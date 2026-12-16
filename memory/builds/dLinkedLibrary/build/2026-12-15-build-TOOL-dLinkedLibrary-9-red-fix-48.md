# TOOL-dLinkedLibrary-9 red-fix 48 — loop stage coverage fixed in 61a82063

**Serves:** red-fix TOOL-dLinkedLibrary-9

- **Leg:** loop stage coverage
- **Red line:** stage-coverage: unclaimed leg record origin (stored origin against history) · no claim
- **Files:** memory/guides/SESSION-KICKOFF.md, tools/gate-legs.json, tools/loop/loop.toml, tools/memory-tree/kit.toml
- **Commit:** 61a820639bbfb212a53a059db7287146b7dc2a45
- **Rerun:** the leg's own command, `stage_coverage.py --selftest`, exits 0 with `242 parts · 0 unclaimed · 0 stale` (PINNED, at 61a82063). The two legs came from unit 9 and the hook from unit 7; each claim copies its siblings': `step.test` for a memory-tree leg, every stage for a read hook like `recall-opened.js`
- **Caused-by:** TOOL-dLinkedLibrary-9
