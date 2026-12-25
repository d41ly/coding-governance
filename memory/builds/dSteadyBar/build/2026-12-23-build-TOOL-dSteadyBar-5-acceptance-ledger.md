# TOOL-dSteadyBar-5 — acceptance ledger

**Serves:** log TOOL-dSteadyBar-5
**Caused-by:** TOOL-dSteadyBar-5

This pass ran no merge bar and no suite, and asked the naming lexicon about its two new names. It started from
base `fb303b9d01`. Each run below is an excerpt of `.githooks/pre-push.test.sh` on node d: the suite's own setup,
then the sections named, cut from the suite's text and run under `bash` in a short temp root of its own.
"The base" is the same excerpt cut from the suite at `fb303b9d01`.

**Evidences:** TOOL-dSteadyBar-5
- AC1 — `policy.py get verdict.blocks --rev HEAD` — exited 0 and printed `every-red` in the committed fixture, and
  the `PK` arm printed its `ok` line. With `presets.py` dropped from `POLICY_COPY` the arm failed, exit 2, its
  message naming `presets.py`. The list held six files (PINNED 2026-12-23).
- AC2 — `grep -n 'PK/budgets.py' .githooks/pre-push.test.sh` — printed nothing, and `write_policy_kit` stood at the
  eight former sites and at `PK` (PINNED 2026-12-23).
- AC3 — `FAIL` — no excerpt over the `IR`, `SEL`, `BG` selection, `BP`, `FL` and secret-scan sections printed one, nor
  did `H49`, `FX` and `DOCS`. At the base `IR` with `FL` printed 24, `SEL` with `H49` 5, `BG` 10, `BP` 2 and the
  secret scan 9 (PINNED 2026-12-23).
- AC4 — `verdict.blocks at` — the ENVIRONMENT push read `own-only` at R and the arm printed its `ok` line; its pattern
  now holds that reading. With the new fixture's line removed, R read `every-red` and the arm failed, the leg
  reading ENVIRONMENT and blocking.
- AC5 — `check_knob_classes` — the `H49 class` arm, which passes only on empty output, printed its `ok` line. At the base
  it failed with `unclassified-or-twice GOV_ACT (0)`.
- AC6 — `read_native_dir` — printed `C:/Program Files` for `C:/PROGRA~1` and for the long name, and nothing for a
  directory that does not exist or an empty argument.
- seen-red — `pre-push self-test` — red `facf0c1c33` — green `facf0c1c33` — `presets.py` dropped from `POLICY_COPY`; the PK arm's excerpt run alone, the suite itself not run

The `DOCS` excerpt printed the same 13 `ok` lines at the base (PINNED 2026-12-23), as the spec says of its park arm.

Not observed: the `FX` arm itself under a short temp root, since node d's temp volume holds no 8.3 names.

Owed to the close: the `PK` arm observed RED with `presets.py` dropped and GREEN restored, as a seen-red line. The
whole run of the `pre-push self-test` waits for the owner's typed opt-in. S6, the daily held job's green, is read
after the landing.
