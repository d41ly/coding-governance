# TOOL-dWellOiledMachine-59 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-59
**Caused-by:** TOOL-dWellOiledMachine-59

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --offenders`: no offender in `tools/runtime/cadence.py` and no new one in
`tools/loop/budget.py` or `tools/unattended/resume-tick.sh`). The criteria were observed on 2026-12-16 at base
`c2b88904c` with this pass's change applied, each plant run as `python cadence.py --fixture --plant <case>` from
the runtime kit's folder, a bare remote and a clone under the host temp directory.

Folded by M3, no design change:
- S5 cites `endings.py derive --value --state`; no such module exists, and `derive_ending` is `budget.py`'s
  (TOOL-dDeclaredLoop-31 as built). The tick runs `budget.py ending --key run/<cadence>/<period>`, which reads
  `flow.on-exhausted` at HEAD as the build form's `read_ending` does and answers `derive_ending` with no units;
  the policy read of that key is `budget.py`'s, one reader, not a second `policy.py get`.
- S4's key form answers `open <s>/<t>` or `exhausted <s>/<t>` as S4 states; the build form answers `spent`, so
  "as it answers for a build" was read as the shape, not the word.
- S5's owner exit `--lease release run <name> <period> --as withdrawn` is refused by the driver on a run lease
  (`--as landed|aborted` only); the help page names acquire then `--as aborted`.
- The lease cache is fetched by `--claims`, never by a lease write, so the tick reads the period's witness first
  (the fetch) and its budget second, else the spend lags one lap.
- A lease write passes the record door only under an I17 session binding; the fixture plants `s-fx` on node `a`
  through `session_binding.py set`.
- The catalogue cite `:766-770` is `:887-890` at this base.

**Evidences:** TOOL-dWellOiledMachine-59
- AC1 — plant `check`: three rows (`period = "hourly"`, `host-key = "no.such-key"`, `run = []`) each printed
  `cadence — <name> · refused · ...`, exit 1; the `fx-loop` row alone printed `cadence — 1 item(s) registered`,
  exit 0; no row printed `cadence — 0 item(s) registered · unarmed`, exit 2; `held` (PINNED 2026-12-16).
- AC2 — plant `never-converges`: ticks 1 to 4 printed `ran · exit 1 · released`, tick 5
  `cadence — fx-loop 2026-10-26 · budget spent 4/4 · ending close-incomplete`, tick 6 `ended aborted`; the program
  ran 4 times and the chain read four `released` then `aborted`; `held` (PINNED 2026-12-16).
- AC3 — plant `park`: four runs, ticks 5 and 6 each printed `parked · budget spent 4/4`, the chain's tip
  `released`; `held` (PINNED 2026-12-16).
- AC4 — plant `converges`: tick 1 `ran · exit 0 · landed`, ticks 2 and 3 `witnessed by a`, one run; plant
  `next-period`: the 2026-10-27 period read `open 0/4` before its first tick, which ran the program, its chain
  `live`, `released`; both `held` (PINNED 2026-12-16).
- AC5 — plant `host-not-ready`: `cadence — fx-loop · host requesting-node not ready`, no run and no lease; plant
  `dry-run`: `bash resume-tick.sh --repo <clone> --dry-run` printed `cadence — fx-loop · host requesting-node not
  ready (dry-run)`, this node's tick being unregistered, with no run and no lease; both `held` (PINNED 2026-12-16).
- AC6 — `grep -n "point.cadence-items\|flow.on-exhausted" runtime.md`, run over help/runtime.md, named both, the new section at
  lines 323 and 367 (PINNED 2026-12-16).
- AC7 — plant `unreachable`: three ticks printed `not read · --claims exited 2 ...` and wrote nothing; restored,
  the budget read `open 0/4` and the next tick ran the program, its chain `live`, `released`; `held`
  (PINNED 2026-12-16).

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation: each plant against `derive_period_budget` stubbed to answer open
  (never-converges and park run every tick) and `check_cadence_row` stubbed to admit every row (check).
- the legs §7 names at the bar: `spec tokens`, `memory hygiene`, `lexicon naming predicates`, `unattended kit
  gate`, `runtime selftest` and `runtime points registry`.
