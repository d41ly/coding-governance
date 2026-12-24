# TOOL-dUncutBrief-3 — each plant seen red with its guard taken out and green with it back

**Serves:** log TOOL-dUncutBrief-3
**Caused-by:** TOOL-dUncutBrief-3

Every run below was made on 2026-12-24 by the main loop, in a clone of this repository outside this worktree. Each ran
`python tools/roles/render_agents.py --selftest` whole over one cut of the spec's section 6, staged in the clone's
sources. With no cut it read `PASS (172 assertions)`, seven more than before the unit.

**Evidences:** TOOL-dUncutBrief-3
- seen-red — `roles render selftest` — red `a0b21d4a4e675adb3109375079a62c3361d7348e` — green `a0b21d4a4e675adb3109375079a62c3361d7348e` — the cuts `first-read`, `one-line` and `framed-read`, one run each: arm 22's `answers-other-order` and `answers-one-line` and arm 24's `framed-lines-answers`
  - Red: each run failed the one plant the spec pairs with its cut, and no other.
  - Green: all three passed.
- seen-red — `roles render selftest` — red `a0b21d4a4e675adb3109375079a62c3361d7348e` — green `a0b21d4a4e675adb3109375079a62c3361d7348e` — the cuts `second-read` and `join`, one run each: arm 24's `refused-lines` and `refused-lines-wrapped`
  - Red: `second-read` failed `refused-lines`, `refused-lines-answers` and `refused-lines-breaker`, each on `it gave no remedy`. `join` failed `refused-lines-wrapped`, and with it the three plants of TOOL-dUncutBrief-2 that hold a continuation line.
  - Green: all of them passed.
- seen-red — `roles render selftest` — red `a0b21d4a4e675adb3109375079a62c3361d7348e` — green `a0b21d4a4e675adb3109375079a62c3361d7348e` — the cuts `remedy-answers` and `remedy-optional`, one run each: arm 24's `refused-lines-answers` and `refused-lines-breaker`
  - Red: each run failed the one plant its cut names. With `handoff.py` put back to `55f16d930810d97f4e5dc883141aadc79b69be99` both failed and no other did.
  - Green: both passed.
