# TOOL-dUncutBrief-1 — both units' arms seen red on the code before them and green on it

**Serves:** log TOOL-dUncutBrief-1 TOOL-dUncutBrief-2
**Caused-by:** TOOL-dUncutBrief-1

Every run below was made on 2026-12-24 by the main loop, in clones of this repository outside this worktree. Unit
1's red is the unit's own suite file laid over the commit before the unit; unit 2's are breaks staged over its commit.

The roles adopter suite is held, and no owner typed `slow suites:`, so it was not run whole. Arm 56 ran as a slice:
the suite's prologue, then that arm's block. Arms 22, 23, 34, 35, 43 and 51, the others that render a brief or read
a return, ran the same way at `55f16d930810d97f4e5dc883141aadc79b69be99` and no assertion failed.

The render self-test ran whole, `python tools/roles/render_agents.py --selftest`. At
`55f16d930810d97f4e5dc883141aadc79b69be99` it read `PASS (165 assertions)`.

**Evidences:** TOOL-dUncutBrief-1
- seen-red — `roles adopter self-test` — red `38e1fb79766c4a65a93a080bfe4d4dd504f3afa8` — green `8ab99968e010423e3b5a59652d171e7ad5d48103` — the roles kit before the unit, where no role reads `brief:limitations`: arm 56's `filled`, `absent` and `placeholder` cases
  - Red: all three failed, each naming the six roles that read a brief.
  - Green: all three read ok.

**Evidences:** TOOL-dUncutBrief-2
- seen-red — `roles render selftest` — red `55f16d930810d97f4e5dc883141aadc79b69be99` — green `55f16d930810d97f4e5dc883141aadc79b69be99` — `roles_lib.py` and `handoff.py` put back to `0696757dd3018a2859585142a24be2ac049f07af`, before the unit: arm 24's `framed-lines`, `framed-lines-mixed`, `framed-lines-forged` and `framed-lines-left`
  - Red: all four failed and no other assertion did. `return-one-line` passed there, as its arm says it does.
  - Green: all four passed.
- seen-red — `roles render selftest` — red `55f16d930810d97f4e5dc883141aadc79b69be99` — green `55f16d930810d97f4e5dc883141aadc79b69be99` — `elif held and not name` cut to `elif held` in `extract_return_object`, so a repeated field's line joins the open value: arm 22's `return-one-line`
  - Red: `return-one-line` failed on its repeated `matches` line, and `framed-lines-left` with it, which repeats `job`.
  - Green: both passed.
