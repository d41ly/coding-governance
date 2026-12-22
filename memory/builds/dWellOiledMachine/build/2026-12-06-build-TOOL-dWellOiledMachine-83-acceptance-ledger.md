# TOOL-dWellOiledMachine-83 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-83
**Caused-by:** TOOL-dWellOiledMachine-83

The builder ran no merge bar, no self-test suite and no gate leg in this pass but the naming lexicon: no function
name was minted, and `python tools/lexicon/lexicon.py --check` printed `lexicon OK`. The criteria were observed on 2026-12-13 at the pass's base `e3a722fb6`, over
the pass's working tree; the supervisor fixtures over scratch installs under the host temp directory, the AC4 probe
over a scratch repository under the session scratchpad.

Folded by M3, none a design change:
- `tools/unattended/unattended.test.sh` reads `NODE_LOCK_BOUND` off the file at a fifth site, the request-race arm's
  `pr_bound`, beside the four cuts §4 Evidence counts; it reads the kit library now, as the four cuts do.
- The kit library's WHAT IT HOLDS header names the `gov_feed_sh` block it now carries, and `supervise.py`'s module
  docstring names the factory the tick's claim is taken through.
- The race plant is a `stale` argument on `run_plant_double_tick` rather than a new function, as §4 Inventory
  mints no function name: each run plants a dead tick's claim stamped 2020 and starts three ticks together.
- The codebase map's `symbols.json` re-rendered: 22 symbols moved file, `unattended.sh` to `lib-unattended.sh`
  (DERIVED from its diff).

**Evidences:** TOOL-dWellOiledMachine-83
- AC1: `python tools/runtime/supervise.py --fixture --plant double-tick`:
  `supervise: ok · double-tick · 78 AC1 two ticks together start exactly one supervisor, twenty runs over` and
  `supervise: PASS — 0 failed`, in 2m50s (PINNED 2026-12-13), the two ticks now taking the claim through the factory.
- AC2: `python tools/runtime/supervise.py --fixture --plant stale-claim-race`:
  `supervise: ok · stale-claim-race · 83 AC2 a stale claim raced by two reapers and a fresh claimer starts exactly one supervisor, twenty runs over`
  and `supervise: PASS — 0 failed`, in 3m9s (PINNED 2026-12-13). Each run must
  break the planted claim to start anything, so a pass is never a run where no tick broke it;
  `grep -n "starting.stale" tools/unattended/resume-tick.sh` printed nothing, exit 1.
- AC3: `grep -c '^# >>> gov_feed_sh'` printed 0 over `tools/unattended/unattended.sh` and 1 over
  `tools/unattended/lib-unattended.sh`, and
  `bash -c 'source tools/unattended/lib-unattended.sh && type -t write_dir_lock'`
  printed `function`; at the base the two counts read 1 and 0 (DERIVED from `git show HEAD:`).
- AC4: the spec's probe, its `mktemp -d` replaced by a scratchpad directory, printed `no:1`, `yes:0`, `b` and
  `default:0`; the same probe over the base's library with the base's canonical cut sourced beside it printed
  `no:1`, `yes:1`, no owner, `default:0`, the red the criterion names.
- AC5: `supervise.py --fixture --plant` over `stale-claim`, `empty-claim`, `torn-claim` and `young-empty-claim`
  each printed `supervise: PASS — 0 failed`.
- Parity probe: the `gov_feed_sh` cut, CRs dropped, hashed identical across all seven carriers `git grep -l` finds,
  the canonical and the library among them; `bash -n` over the four edited shell files exited 0; the library
  sourced alone under `set -eu` in an empty environment, and the driver's `--status dWellOiledMachine` answered
  exit 0 through the moved block.

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation: the `stale-claim-race` plant staged against 78 S4's rename break
  with no guard.
- the legs §7 names, the parity leg `python resolver (behaviour + inline parity + idiom ban)` among them, which
  runs the library's copy beside its own `health_log_sh` block.
- the unattended kit's suite, waived for this landing, whose four cuts and `pr_bound` read the library now.
