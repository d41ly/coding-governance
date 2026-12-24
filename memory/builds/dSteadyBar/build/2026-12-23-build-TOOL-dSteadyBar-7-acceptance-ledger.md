# TOOL-dSteadyBar-7 — acceptance ledger

**Serves:** log TOOL-dSteadyBar-7
**Caused-by:** TOOL-dSteadyBar-7

This pass ran no merge bar, no suite and no gate: it mints no function, so the naming lexicon had nothing to grade.
It started from base `1ba15b1e67`. Each run below is an excerpt of `.githooks/pre-push.runlog.test.sh` on node d: the
suite's own setup and helpers, then the named arm, cut from the suite's text and run under `bash` in a short temp
root of its own. A staged break is an edit of the excerpt, never of the tree.

**Evidences:** TOOL-dSteadyBar-7
- AC1 — `bypass-refused` — the `check_byp_refused` excerpt, `main` pushed first, printed no `FAIL` line over its 8
  assertions (PINNED 2026-12-23), and the fixture's `pre-push-refusal` opened with that token. With the hook root and
  the kits back in `$WORK` it printed six and the token was `bar-refused`; the base's own text gave the same six.
- AC2 — `presets.py` — the listing after the copy loop read `budgets.py caps.toml catalogue.toml policy.py presets.py
  presets.toml`, with no `kit.toml`. With `presets` filtered out of the derived list the refusal-text assertion failed
  and the hook's output held `No module named 'presets'`.
- AC3 — `check_exits` — the excerpt over the shipped hook printed no `FAIL` line over 14 assertions (PINNED
  2026-12-23). Without the `secret-value` row four failed, the unknown exit printed with its text; the base's table
  failed six.
- AC4 — `check_ac7_spawns` — the excerpt of the AC1 and AC7 arms printed no `FAIL` line over 86 assertions (PINNED
  2026-12-23). The external execs read 8 and 8 on both skip paths, 19 and 19 on both full paths, baseline first
  (PINNED 2026-12-23). With `core.hooksPath` naming an absent directory the decision lines were missing and the AC1
  arm failed.
- AC5 — `shell-role` — the row reads 1111 (PINNED 2026-12-23), written by `ratchet.py widen`, and `measure_code_lines` of
  `tools/gate-lint/sh_hygiene.py` over the suite returns the same count. The `--shell-role` run itself is a gate leg
  a role agent may not start, so it is owed to the close.

Owed to the close: the `portability (shell lines only shrink)` leg for AC5, and the whole run of the `pre-push run-log
line`, which waits for the owner's typed opt-in and is the only run that grades the `EXITS` decision join, since a
selected run skips it. S5, the daily held job's green, is read after the landing.
