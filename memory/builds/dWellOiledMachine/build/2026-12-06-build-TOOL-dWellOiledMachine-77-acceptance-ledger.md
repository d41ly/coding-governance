# TOOL-dWellOiledMachine-77 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-77
**Caused-by:** TOOL-dWellOiledMachine-77

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon. The criteria
were observed on 2026-12-07 at base `ad85770cb` with this pass's change applied, from the worktree root.
The `resume-tick-env` plant of `python tools/runtime/session_binding.py --fixture --plant <case>` builds its
own scratch repository under the temp dir and removes it after. The section 7 `New arm:` line was written,
not run: its RED-first observation, and the legs section 7 lists, are owed to the main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-77
- AC1 — `--plant resume-tick-env` exit 0: `launcher exports CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS
  GOV_SESSION_KIND · s-tick owner machine act none · … · held`; the plant reads the exports from the
  launcher block of the unattended kit's `resume-tick.sh`, so a launcher without the marker binds `yes`
  and the plant says MISSED.
- AC2 — the same plant: `s-hand owner yes act none` with neither marker; `s-act owner act-0123456789ab
  act act-0123456789ab` under `GOV_ACT`; `s-empty owner machine act none` under an empty
  `GOV_SESSION_KIND` (§5's empty state). `grep -n "GOV_SESSION_KIND=machine" tools/unattended/resume-tick.sh`
  printed `584:    printf 'export GOV_SESSION_KIND=machine\n'` (PINNED 2026-12-07).
- AC3 — the spec's `python -c "… launch.launch_act('item.x', …)[1]['GOV_SESSION_KIND'])"` printed `act`.
- AC4 — `grep -n "by hand, outside every launcher" help/runtime.md` printed line 656 (PINNED 2026-12-07),
  `- The limit: a headless session started by hand, outside every launcher, binds `owner: yes`,`.
- AC5 — `grep -n "owner: machine" help/runtime.md` printed line 652 (PINNED 2026-12-07), the
  session-binding section's line naming `GOV_SESSION_KIND`.

Beside them: `--plant miss` under `GOV_SESSION_KIND=act` exit 0 (`card misses — 1`), since every plant's
environment now drops both markers; `--plant sources`, `precompact` and `race` exit 0; `check_field('owner',
'machine')` returned `machine` and `'robot'` was refused.

**M3 fold (AC2).** AC2 spells the act id `a-1`; unit 12's `run_bind` refuses a `GOV_ACT` outside `ACT_RE`,
`act-` and twelve hex digits, so the plant observes the act case with `act-0123456789ab`, the id the
`sources` plant already uses, beside `GOV_SESSION_KIND=act` as an act launch carries it.
