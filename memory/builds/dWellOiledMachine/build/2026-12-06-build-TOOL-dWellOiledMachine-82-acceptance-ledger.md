# TOOL-dWellOiledMachine-82 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-82
**Caused-by:** TOOL-dWellOiledMachine-82

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon. The criteria
were observed on 2026-12-06 at base `5b27e607c` with this pass's change applied, by a probe script outside
the tree that builds the two scratch targets the new `check_fragment_wiring` cases build (the repository's
`settings-merge.py`, `runtime/dispatch.js`, the unattended kit's stop-guard and stall-recorder and the hooks
kit's format-guard copied under a scratch `tools/`) and calls `govkit.py#run_fragment_merges` and
`#remove_wired_fragments` through the module. The section 7 `New arm:` lines were written, not run: their
RED-first observation, and the legs section 7 lists, are owed to the main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-82
- AC1 — stop-guard and format-guard wired in one `settings-merge.py --fragment` call (both rows in the
  scratch `hook-packs.json`), stop-guard's fragment copy given `budget-ms` 60001, then
  `run_fragment_merges(t, rows, {stop-guard}, set(), "update")`: the returned map is `{}` and the line reads
  `govkit update — hooks: tools/unattended/stop-guard.fragment.json wired (a stale pack rewritten)`. Green
  at the base too, as S1 records unit 10 built it. Owed: the govkit selftest's `shared-event-rewire` case.
- AC2 — `remove_wired_fragments(t, rows, [], "update")` over that target: its `hook-packs.json` still
  names `stop-guard` and `format-guard`. Owed: the same case's rollback check.
- AC3 — a scratch target whose `.claude/settings.json` holds only stop-guard's own `Stop` entry and no
  `hook-packs.json`, landing stop-guard and stall-recorder: the returned map is
  `{'unattended': ['tools/unattended/stall-recorder.fragment.json']}`, stop-guard's line reading
  `wired (a stale pack rewritten)`. The same probe with the base's `govkit.py` returned both fragments, so
  the fixture reds against the base. Owed: the govkit selftest's `no-table` case.
- AC4 — `python tools/settings-merge.py` with `--resolve-legacy` over stop-guard's fragment in that target
  before the merge printed `stop-guard`, exit 0; after the merge, the file holding only the `Stop`
  dispatcher entry, it printed nothing, exit 0. Owed: the
  settings-merge selftest's arm 9d, which also reads an absent file as nothing and an unreadable one as
  exit 2.
