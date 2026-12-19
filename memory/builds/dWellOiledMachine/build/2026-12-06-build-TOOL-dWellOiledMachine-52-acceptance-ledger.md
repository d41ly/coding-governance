# TOOL-dWellOiledMachine-52 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-52
**Caused-by:** TOOL-dWellOiledMachine-52

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --check`, OK, `VERB_OFFENDER_PIN` unchanged at 1468: every function minted <!-- PINNED 2026-12-14 -->
takes a declared verb). The criteria were observed on 2026-12-14 at base `98c3b43ad` with this pass's change <!-- PINNED 2026-12-14 -->
applied. `python beat.py fixture`, run in `tools/runtime/`, printed `beat: PASS — 0 failed` over 8 checks in <!-- PINNED 2026-12-14 -->
about 1.2 s, each case under a scratch `GOV_NODE_HOME` it makes and removes, so no case writes this node's home. <!-- PINNED 2026-12-14 -->

Folded by M3:

- `members` (S5) is not built: §8 F3 is resolved by the owner (2026-10-29) to build no `members` read before
  the read-only `read_claims` verb lands, and that verb is ask TOOL-dPlacedRequest-112, filed and unbuilt, so
  `read_claims` (`tools/unattended/unattended.sh#read_claims`) still drops every `node-` key. The help page names
  the verb as not yet available. The node keys are written onto the lease beat (S4) all the same.
- The free slots, holds and plan lines reuse `ledgers.read_node_ledgers`, `read_pool_reading`, `parse_utc` and
  `render_utc` (TOOL-dWellOiledMachine-53); a pool whose hold has passed reads as no reading, as admission reads it.
- `render_node_beat` runs `check_node_beat` itself and returns the refusal line in place of the payload;
  `beat.py render` prints it and exits 1, and `write_claim_beat` keeps the output only on exit 0.
- The plan line's `<source>` is checked as a lowercase word (`[a-z][a-z-]*`), the shape of the plan reader's one
  source today, `limit-hold`, since S1's value list names no grammar for it.
- `node-hold` is one line per held pool, as `node-plan` is one per harness; `none` where no pool is held.
- A ledger file the reader refuses leaves the ledger-derived values `-`; an invalid profile reads as none.
- `loadavg` is clamped at 1, AC2's range; `system-times` is the busy fraction, already inside it. <!-- PINNED 2026-12-14 -->
- AC4's `--case wired` is not a `beat.py` case: its world (a bare remote, two clones, the fleet's session bindings
  and a run-state file) is the record door's fixture's, in another kit. AC4 was observed by a scratch probe driving
  that fixture's `World` instead, below.

**Evidences:** TOOL-dWellOiledMachine-52
- AC1 — `--case render` (capacity 6, `pa-proj` and `pb-proj` holding 3 and 1 slots, pool `personal` with no <!-- PINNED 2026-12-14 -->
  reading): `render` exited 0 printing `node-capacity: 6`, `node-free-slots: 2` and <!-- PINNED 2026-12-14 -->
  `node-plan: claude-code · unknown · none · - · personal`, and no line named either project, act or kind.
  `--plant project-name`: the projects' names printed, FAIL, 1 failed. <!-- PINNED 2026-12-14 -->
- AC2 — `--case load`, two renders a second apart on node a (win32): the first printed `node-load: -` with no <!-- PINNED 2026-12-14 -->
  `[load]` sample, the second a `node-load` between 0 and 1 and `node-load-source: system-times`, and the patched <!-- PINNED 2026-12-14 -->
  `subprocess.Popen` counted no spawn. figure: DERIVED, the load is read at observation time.
  `--plant subprocess-load`: two spawns counted, FAIL, 1 failed. <!-- PINNED 2026-12-14 -->
- AC3 — `--case foreign-build`, a plan-ledger pool `fy-TOOL-fy-1` held an hour ahead: `render` exited 1 printing <!-- PINNED 2026-12-14 -->
  only `beat — refused · node-hold · not a node value`, no `node-` line and no `fy`. `--plant pass-check`: exit 0 <!-- PINNED 2026-12-14 -->
  printing `node-hold: fy-TOOL-fy-1@<reset>`, FAIL, 2 failed. The beat's record carrying no `node-` line follows <!-- PINNED 2026-12-14 -->
  from `write_claim_beat` keeping `render`'s output only on exit 0, which AC4's probe drives.
- AC4 — a scratch probe over `door_fixture.World` (a bare remote under `%TEMP%`, clone `a`, session `s1`, the <!-- PINNED 2026-12-14 -->
  build `fxFix`), its node home scratch holding capacity 6 and one harness on `personal`: `--lease acquire build <!-- PINNED 2026-12-14 -->
  fxFix`, then `--beat fxFix` printed `beat — fxFix · renewed`, and the remote's lease record carried the seven
  `node-` keys after `beat-utc` and `clock-offset` (`node-capacity: 6`, `node-free-slots: 6`, `node-load: -`, <!-- PINNED 2026-12-14 -->
  `node-load-source: system-times`, `node-hold: none`, the plan line, `node-unaccounted: 0`); the following <!-- PINNED 2026-12-14 -->
  `--lease renew build fxFix` wrote a record ending at `clock-offset`, no `node-` line. The probe took 34 s. <!-- PINNED 2026-12-14 -->
- AC5 — NOT OBSERVED: `beat.py members` is not built, waiting on ask TOOL-dPlacedRequest-112 (§8 F3, owner
  2026-10-29); the `New arm:` line's AC5 plant, a stale beat counted, is owed with it.
- AC6 — run in `help/`, `grep -n "node-free-slots" runtime.md` printed lines 491 and 500 of the section <!-- PINNED 2026-12-14 -->
  `## The node beat`, which names the seven keys and `beat.py members`.

Owed at the close: the `runtime selftest` leg's new arm `test_beat` (its RED-first observation by the three plants
above), `memory hygiene`, `driver populations`, `scratch-guard self-test`, `tier2-review self-test` and
`runtime points registry`. The unattended kit's suites are waived for this landing (README rule 8).
