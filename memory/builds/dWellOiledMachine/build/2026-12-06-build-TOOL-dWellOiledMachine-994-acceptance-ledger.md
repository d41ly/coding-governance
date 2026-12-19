# TOOL-dWellOiledMachine-994 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-994
**Caused-by:** TOOL-dWellOiledMachine-994

This pass ran no merge bar and no self-test suite; the one gate it ran is the naming lexicon, `lexicon.py --check`.
The pass started from base `123feedca`. `checkAllowance` in `tools/runtime/dispatch.js` now tests a PowerShell rule's
subject against `POWERSHELL_COMPOUND_RE`, and a `:*` suffix ends at a word. Every command below ran from the
repository root in Git Bash, as the criterion spells it. The base readings were taken before the first edit.

**Evidences:** TOOL-dWellOiledMachine-994
- AC1 — the three review probes printed `false false false` (PINNED 2026-12-19). Liveness: the same command at the base printed `true true true` (PINNED 2026-12-19). §4's fourth call, the script block, printed `false` beside them, `true` at the base (PINNED 2026-12-19).
- AC2 — printed `false false false` (PINNED 2026-12-19); at the base it printed `true false true` (PINNED 2026-12-19).
- AC3 — printed `true true true true` (PINNED 2026-12-19), as at the base: it guards against a set or an anchor that refuses too much.
- AC4 — printed `true true` (PINNED 2026-12-19), as at the base: the bare `*` and Bash's set are unchanged.
- AC5 — printed `deny:shell-allow deny:shell-allow deny:shell-allow allow:shell` (PINNED 2026-12-19); at the base it printed `allow:shell` four times (PINNED 2026-12-19).
- AC6 — the three `grep -c` commands printed `1`, `1` and `1` (PINNED 2026-12-19); at the base each printed `0` (PINNED 2026-12-19).
- AC7 — `gotchas.py --for-paths tools/runtime/dispatch.js` names `prefix-allowance-guard-speaks-one-shell`, which it did not at the base, and `gotchas.py --check` exited 0 (PINNED 2026-12-19).
  Rev-2's claim was made and observed by the main loop when it landed this pass: the criterion's `grep -n` printed
  the `gotcha-classes` line of `memory/map/features/runtime.md` and the class's row of
  `memory/map/generated/MAP.md`, whose claimant is `runtime` (PINNED 2026-12-19).

## The arms' cases, probed and not run as suites

- `run_plant_shell`, called from `python -c` over its own scratch fixtures, read true on all 10 of its rows, the 4 new ones among them, in 15.5 s wall (PINNED 2026-12-19). It stands in for that one plant of the `runtime selftest` leg, never for the leg.
- `bash -n` parses `tools/runtime/dispatch.test.sh`, and its `render_payload` line, evaluated alone, printed the five payloads the block feeds: `Bash` where the second argument is absent, the named tool where it is given (PINNED 2026-12-19). The suite itself did not run.

## Folds and readings

- S3's three refused probes run in one loop, one `check_case` each, and the allowed `git log --oneline` is a fourth `check_case` line, so the suite gains four lines for the spec's cases (DERIVED).
- The page's two sentences are verbatim and wrapped to the page's width, each phrase AC6 greps held on one line.
- No deviation from the spec is recorded: each claim of §4 Evidence this pass re-read held at its base.

Owed to the main loop at the close: the legs §7 names, and the RED-then-GREEN of both `New arm:` lines, the three probes of `tools/runtime/dispatch.test.sh`'s AC8 allowance block and the second fixture of `run_plant_shell`. By AC1's and AC5's base readings each should red against `tools/runtime/dispatch.js` as it stood at `123feedca`; no arm was observed red in this pass. No leg runs `tools/runtime/dispatch.test.sh` at this base, so its arm is a direct check.
