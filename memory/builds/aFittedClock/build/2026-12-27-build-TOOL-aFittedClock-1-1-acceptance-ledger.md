# TOOL-aFittedClock-1 — acceptance ledger

**Serves:** log TOOL-aFittedClock-1
**Made-by:** owner
**Caused-by:** TOOL-aFittedClock-1

`govkit selftest` is held and did not run: it is owed. `settings-merge selftest` ran whole at a8f6d2ac1f and printed PASS. Every
observation is of 2026-12-27 on node a, in scratch repositories outside this tree.

- End to end, by the main loop: a scratch clone of SDR at 931b6f9 with its hand-written `timeout` taken out, then
  `govkit update --write`. At 444ea8d9 the `UserPromptSubmit` entry stayed without a `timeout`. At a8f6d2ac1f, and again at e4c2a55daa, the run printed that
  the wired fragments are rendered again, and the entry holds 45.
- The builder called each arm directly over 444ea8d9 and over its change, and the fix pass over a8f6d2ac1f and over e4c2a55daa.

**Evidences:** TOOL-aFittedClock-1
- AC1 — `render_dispatch_entries` — 45 on `UserPromptSubmit` and none on `PreToolUse` for the same packs, 11 on `SessionEnd`, and
  610, 710 and none for the three `PreToolUse` budgets.
- AC2 — `govkit.py update --write` — `UserPromptSubmit` from none to 45, one fragment rendered again, and the unwired fragment without a pack row.
- AC3 — `run_fragment_merges` — `{}` with the kit in `skip`, and the entry rendered past a missing fragment file.
- AC4 — `GOVKIT_RERENDER=0` — the line saying the wired entries were NOT rendered again, and the settings bytes unmoved.
- AC5 — `python tools/settings-merge.py --check --fragment tools/runtime/stop-guard.fragment.json` — exit 1 before the render and exit 0 after, `UserPromptSubmit` at 40.
- AC6 — `help/runtime.md` — `git grep` prints no line with the old default, and its paragraph states the rule.
- seen-red — `settings-merge selftest` — red `444ea8d9` — green `450e6e5ce4` — one default of 60 for every event, the code of the base
- seen-red — `govkit selftest` — red `444ea8d9` — green `450e6e5ce4` — the base joins no wired fragment, and `touched_kits` put back in the skip set
- seen-red — `govkit selftest` — red `a8f6d2ac1f` — green `e4c2a55daa` — the join by name alone, over a pack wired from another fragment
