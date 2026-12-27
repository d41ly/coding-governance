# TOOL-aProppedDoor-6 — acceptance ledger

**Serves:** log TOOL-aProppedDoor-6
**Caused-by:** TOOL-aProppedDoor-6

The gov-builder pass made each observation on node a, 2026-12-26, by direct runs of the kit's CLI from base `3a0b94c3a1`. No gate and no
self-test suite was run. "Before" is the kit as that commit holds it. OWED at the close: the gates of the spec's section 7, and the RED-first
observation of the three arms inside the suite. The breaks below were staged in copies of the kit, not in the suite.

**Evidences:** TOOL-aProppedDoor-6

- AC1 — `runlog.py turns` — over the three rows of the criterion, before: each printed `owner typed`. After: the typed `go` alone, then
  `untimed 0`. With a rule that tests the first block alone, the row of two pairs read as a turn again.
- AC2 — `runlog.py turns` — a notice followed by `hold on` printed `owner typed` with human origin and with none, before and after. With a
  rule that stops at a leading notice, the row with no origin lost its turn. Words between two notices stay a turn; with the blocks matched
  as one repeated pattern they were lost, which is why `_check_app_notice` walks block by block.
- AC3 — `runlog.py turns --session` — the owner turns printed before and after, both read within minutes of each other: 135 and 25 for
  `a0aa0907-f6ff-46c6-9278-55f9fa2d2160`, 70 and 9 for `05c6d9b7-85ad-490e-8e43-808b7607394e`, 47 and 12 for
  `3590dc8b-dbe1-4ae6-a729-bd2101afed30` (PINNED 2026-12-26). They fall by 110, 61 and 35.
- AC4 — `handoff.py owner-question` — over a scratch `CLAUDE_CONFIG_DIR`, a notice the only row after `--since`. Before:
  `owner · owner-turn typed at` the notice's time. After: `resolve · away: attendance=unattended, no owner turn since` the start. With a
  typed row after the notice, `owner · owner-turn typed at` that row's time.
- AC5 — `grep -n 'app notice'` — no hit in either page before; after, one in the owner-turn rule of `tools/runlog/README.md` and one in the
  passage of `help/roles.md` on when you attend.

The narration arm's assertion was seen the same way: `runlog.py narration` over the rows of AC1 printed the notice before and not after.
