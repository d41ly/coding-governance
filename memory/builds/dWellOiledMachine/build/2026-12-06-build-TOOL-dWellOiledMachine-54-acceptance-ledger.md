# TOOL-dWellOiledMachine-54 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-54
**Caused-by:** TOOL-dWellOiledMachine-54

No merge bar and no self-test suite ran in this pass. AC1 to AC5 were observed through `tools/runtime/pick.py
fixture`, the unit's own fixture: four pure cases over planted rows, then one world under `%TEMP%` (`pk*`), a bare
remote `o.git` and two clones, `na` (session `sA`, user `daily-agent`, fleet tag `a`) and `nb` (session `sB`, user
`agent5`, tag `b`), each with its own node profile under its own `GOV_NODE_HOME`, the kits resolved from this tree,
every world case bounded at `CASE_BOUND` 600 s (DERIVED from `tools/runtime/pick.py#CASE_BOUND`). AC6 by `policy.py check` over a scratch repository. AC7 by `grep`
over the page. On node a (win32), base `dd3c98f8`, 2026-12-15. <!-- PINNED 2026-12-15 -->

The last run printed `pick: fixture · 10 of 10 case(s) held`, exit 0, in about eight minutes on a loaded host; <!-- PINNED 2026-12-15 -->
the observations are under `**Evidences:**` at the end.

The planted breaks (§7's first `New arm:` line) are `pick.py fixture --plant no-aside` (a pick that sets nothing
aside), `--plant no-stream` (one that ignores the stream plan) and `--plant no-spread` (one that starts every node at
the head). Each was seen red once on the pure cases by a direct call of `run_pure_cases` with the plant applied:
`no-aside` reds AC2's two pure cases, `no-stream` AC3's, `no-spread` AC5's, and the unplanted run holds all four.
The whole `--plant` runs, and §7's second `New arm:` line (`check_policy.py --fixture role-models` against a
presets check without `check_role_models`), are the main loop's RED-first observations at the close.

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- §6 names the builds `fx` and `gy`. The slug grammar refuses a two-letter slug, as unit 41's fixture found, so the
  fixture's builds are `fxPick`, `gyPick` and a third, `hzPick`, parked for AC4.
- §8 F5 fixes `--units`' unit line, `<slug> · <unit id> · <status> · <order>`. The pick also needs each build's
  `opened:` date (S3 item 2) and its stream plan (S3 item 3), and S1 names no read of either, so `--units` prints
  two more line kinds beside it from the same `collect`: `<slug> · opened · <date>` and
  `<slug> · stream · <name> · <unit id> · <order>`, the latter from the build's newest `stream-plan` record that
  `record_kinds.check_stream_plan` finds no red in. `collect`'s own notes go to stderr in that mode, so stdout is
  the value. `--write` and `--check` are untouched.
- S2's stage-row verb takes a harness script. No verb lists the harness scripts, so `read_harness_names` asks
  `stage-rows` of every `*.js` the workflows kit holds but its templates, a miss exiting 1 and read as none; the
  `build` workflow's loop order is read from that same output. A workflow whose `order` is `null` is not kept.
- S2 names `read_unit_needs(row)`. It takes the repository too, `read_unit_needs(row, repo)`, and the needs are the
  same for every unit of a project, so each roles verb runs once per process.
- S3's `derive_pick` returns `(ordered, aside)`, the rows set aside with their reason, which S4's lines print.
- S1 gives no line for discovery that cannot read. `pick.py next` prints `pick — refused · claims · <why>`, exit 2,
  where `--claims` prints `claims: off` or a sibling verb fails, rather than an empty set.
- AC2's world half sets `roles.harness.gov-builder` to `codex` alone. S6 now refuses that file, so the fixture also
  sets `roles.model.gov-builder.codex = "gpt-5"`, which AC6 admits; the set-aside reason is still `harness`, since
  `nb`'s profile has no `codex`. The `cpus=32` role is planted at `discover.read_role_need`, the one reader of a role's
  need, because the role files are this tree's and a fixture never edits them; `roles_lib.py hardware` itself was
  probed separately (`none` for `gov-builder`).
- AC4's parked build is parked by a real recorded move, a `Gov-Transition: building -> parked` commit on the E2
  row. `position.py hzPick --json` reads `state` `parked` and exits 2 in the fixture's clone, because the parked
  path asks the playbook kit's tag resolver, which the clone does not install. Either way the build contributes no
  row, and the case reads the state from the JSON whatever the exit.
- S6: `validate` now imports `presets` for every file. A `presets.py` that does not import is one problem naming the
  module, at the `presets` table's line where the file has one and at line 0 otherwise.

Owed to the close: the `New arm:` lines' RED-first observations above; §7's legs, `policy fixtures`, `policy check`,
`memory hygiene`, `spawn-guard self-test`, `unattended-build self-test`, `tier2-review self-test`, `runtime selftest`
and `runtime points registry`. The pick fixture rides no gate leg, as unit 41's does not: none of those legs runs
`pick.py fixture`.

**Evidences:** TOOL-dWellOiledMachine-54
- AC1 `na` acquired then released `gyPick`'s build lease, both exit 0; `nb`'s `resume-tick.sh --repo nb` exited 0 and
  printed `pick — gyPick/build · released · offer -` first among its rows, then
  `lease — gyPick/build · take · epoch 2`; `git ls-remote origin refs/gov/leases/gyPick/build` named the tip, and
  `nb`'s `--claims` read the lease's fleet tag `b`, in 87 s. <!-- PINNED 2026-12-15 -->
- AC2 pure: over `fxPick/TOOL-fxPick-2` (its builder on `codex` alone) and `gyPick/TOOL-gyPick-5`, both offered to
  `b`, beside a released `gyPick/build`, `derive_pick` with tag `b` returned `gyPick/TOOL-gyPick-5` first, then
  `gyPick/build`, and set `fxPick/TOOL-fxPick-2` aside as `harness`; a role needing 32 cpus set it aside as
  `hardware`. World: `pick.py next` in `nb` printed `pick — set aside · fxPick/TOOL-fxPick-2 · harness` and never
  listed the unit, in 43 s; with the 32-cpu role, `pick — set aside · fxPick/TOOL-fxPick-2 · hardware`, in 46 s. <!-- PINNED 2026-12-15 -->
- AC3 with the plan `TOOL-fxPick-3` at order 1 and `TOOL-fxPick-4` at order 2, `python pick.py next` in `nb` listed `TOOL-fxPick-3` and not
  `TOOL-fxPick-4`; once `na` acquired `TOOL-fxPick-3`'s unit lease it listed `TOOL-fxPick-4` and not
  `TOOL-fxPick-3`, in 104 s. The pure case agrees. <!-- PINNED 2026-12-15 -->
- AC4 `TOOL-fxPick-1`'s unit lease released `--as landed`, exit 0: `derive_claimable_set` returned no row for it,
  none for the parked `hzPick`, and every row's `offer` read `-`, in 57 s. <!-- PINNED 2026-12-15 -->
- AC5 `derive_pick` twice over one input returned equal lists and left the input unchanged; over three fresh units of
  one tier, tag `a` started at `TOOL-fxPick-3` and tag `b` at `TOOL-fxPick-1`, the rotations `derive_spread_start`
  computes (DERIVED from the SHA-256 of each tag).
- AC6 `policy.py check` over a scratch repository whose committed file sets
  `roles.harness.gov-builder = ["claude-code", "codex"]` exited 2 printing the refusal at line 1 of
  `.governance/policy.toml`, `policy: refused · <path>:<line> · roles.harness.gov-builder: roles.harness.gov-builder
  names codex, which has no model for gov-builder; set roles.model.gov-builder.codex`; with `roles.model.gov-builder.codex = "gpt-5"` it exited 0,
  `is valid`.
- AC7 `grep -n "spread start" help/runtime.md` printed the paragraph in the section "Discovery and the pick", which
  names the three filters (`harness`, `model`, `hardware`) and that an offer only reorders.
