# TOOL-dWellOiledMachine-41 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-41
**Caused-by:** TOOL-dWellOiledMachine-41

No merge bar and no self-test suite ran in this pass. AC1 to AC5 were observed through `tools/runtime/unit_holder.py
fixture`, the unit's own fixture: one world under `%TEMP%` (`uh*`), a bare remote `o.git` and two clones, `na` (session
`sA`, user `daily-agent`, fleet tag `a`) driving the build and `nb` (session `sB`, user `agent5`, tag `b`), the kits
resolved from this tree, every case bounded at `CASE_BOUND` 600 s. AC6 by `grep` over the page. On node a (win32), <!-- PINNED 2026-12-15 -->
base `693e25f3`, 2026-12-15. <!-- PINNED 2026-12-15 -->

The third run printed `unit-holder: fixture · 8 of 8 case(s) held`, exit 0; the observations are under
`**Evidences:**` at the end. The driver's own `--lease acquire build fxHold` in `na` printed
`lease — fxHold/build · create · epoch 1` in 10 s. Every case stayed inside `CASE_BOUND` 600 s; the whole run took <!-- PINNED 2026-12-15 -->
about four minutes on a loaded host. <!-- PINNED 2026-12-15 -->

The planted breaks (§7's `New arm:` line) are `fixture --plant no-key`, an offer verb whose `read_unit_holders`
answers `any-session` without reading the key (AC2 reds: the offer is written), and `fixture --plant
no-branch-check`, an `integrate_unit` whose `check_holder_branch` admits every branch (AC4 reds: the planted
transition merges). Their RED-first observation is the main loop's, at the close; neither ran in this pass.

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- §6 names the build `fx`. The slug grammar refuses a two-letter slug (`build_records.SLUG`, and `--register
  decision` runs `check_slug`), so `fx` reaches no verb; the fixture's build is `fxHold`, its units
  `TOOL-fxHold-1` to `-3`, as `door_fixture.py` took `fxFix` for the same reason.
- S1 cites `tools/policy/catalogue.toml@e2b2532a:1003-1007`; at this base the `build.unit-holders` row is at line 1162, and
  the strict cell at `tools/policy/presets.toml@410cd02f:676`. <!-- PINNED 2026-12-15 -->
- S2's `driver-only` admits only the build lease's own holder, read as `<fleet tag>/<session>` from
  `--lease status build <slug>`'s second and third fields once `read_lease_class` answered `mine`; the comparison of
  holder and session stays the loop kit's. The driver's `--lease offer` refuses an offer to its own session, so under
  `driver-only` every offer is refused.
- S3's rule reads `build.unit-holders` in the door through `tree_lib.read_policy_value`, the memory-tree kit's one
  policy read, an unread key reading `driver-only`; the holder test is the door's existing `read_build_holder` over
  the record's `session`, its `fleet-tag` already held to this node by the write rule. It runs only on a unit lease's
  write, so no other ref pays the policy read.
- S4: `allocate_workspace` gained `held=False`, a held unit per-unit whatever `build.worktree` says (the hand-off
  TOOL-dWellOiledMachine-11 §3 names). The holder's push needed `tools/runtime/commit_queue.py`, which §4's Files
  touched does not list; it was declared with `--dispatch --writes`. `write_return_commit` pushes a unit branch
  `gov/<build>/<unit>` outside the build's fence (TOOL-dWellOiledMachine-60 S7), as S4's
  `run_build_push(repo, "gov/<slug>/<unit>")` spells it with no build: the fence is the build lease's, and a holder
  holds none (TOOL-dWellOiledMachine-60's AC6 shows a non-holder's fenced push printing `lease refused`). The
  build branch `_build` stays fenced. AC3 observes the unfenced holder push land.
- S4's "each push renews the unit lease with `--witness <pushed tip>`" is NOT built. `--lease renew --witness`
  runs `check_lease_witness`, which admits a transition of the build, an open question or a progress row naming the
  commit (TOOL-dPlacedRequest-25, TOOL-dWellOiledMachine-46 S8), and refuses anything else under every
  `leases.renewal` value. A pushed return is none of them: S6 bars a transition from a unit branch, and the
  supervisor writes its progress row at the act's exit, after the push. The fixture's second run observed the
  renewal refused: `lease not written — the witness <sha> records no transition of fxHold, is no open question to
  it, and no progress row or open wait of it names it`. A renewal that is always refused would be a dead arm, so
  it was deleted, and the help page does not promise it. The spec owes a revision naming the unit lease's renewal
  witness.
- S5: `read_holder_decisions` fetches the registers into `refs/gov/remote/decisions/<slug>/`, the cache ref
  `--register` reads, and reads the unit lease's holder through `workspace.read_lease_row`, the six fields
  `read_lease_verdict` already parsed, now one reader. The merged range is the build tip's merge, `<tip>^1..<tip>^2`.
- S6: `check_holder_branch` returns `(rc, line)` as `check_unit_integrated` does, and `integrate_unit` raises its line.

Owed to the close: the `New arm:` line's RED-first observation, each plant above seen red by the main loop; and
§7's legs, `memory hygiene`, `runtime selftest`, `runtime points registry` and `runtime workspace fixtures`. The
fixture rides no gate leg: none of the four runs `unit_holder.py fixture`.

**Evidences:** TOOL-dWellOiledMachine-41
- AC1 under `build.unit-holders = "any-session"`, `na`'s offer `--to b` printed
  `lease — fxHold/unit/TOOL-fxHold-2 · offer b · epoch 1`, exit 0, and `nb`'s `--lease acquire unit` printed
  `lease — fxHold/unit/TOOL-fxHold-2 · take · epoch 2`, exit 0, in 34 s. <!-- PINNED 2026-12-15 -->
- AC2 under `driver-only`, `na`'s offer printed `offer refused — driver-only · fxHold/unit/TOOL-fxHold-2 · b`, exit 1;
  `nb`'s direct acquisition printed `lease not written — door — refused · refs/gov/leases/fxHold/unit/TOOL-fxHold-2 ·
  driver-only`, exit 2; the remote held no unit lease ref, in 23 s; the same three under `preset = "strict"`, in
  23 s. <!-- PINNED 2026-12-15 -->
- AC3 `nb`'s return, committed by `write_return_commit` in its per-unit worktree on `gov/fxHold/TOOL-fxHold-2`
  under `build.worktree` shared, landed on the remote, and a decision registered; `na`'s `integrate_unit` merged
  `ret.txt` into the build branch and printed `holder decision — TOOL-fxHold-2 · TOOL-fxHold-2+F1`, in 17 s. <!-- PINNED 2026-12-15 -->
  <!-- PINNED 2026-12-15 -->
- AC4 a planted `Gov-Transition:` commit: `integrate_unit` raised `integrate — refused · holder-transition · <sha8>`;
  a planted `Pass: TOOL-fxHold-3`: `holder-scope`; the build branch moved under neither, 1 s each. <!-- PINNED 2026-12-15 -->
  <!-- PINNED 2026-12-15 -->
- AC5 `nb`, holding no build lease, ran the offer of `TOOL-fxHold-3 --to a`: `offer refused — not the driver · fxHold`,
  exit 1, and the remote held no unit lease ref, in 5 s. <!-- PINNED 2026-12-15 -->
- AC6 `grep -n "unit-holders" help/runtime.md` printed the section heading, its table head and its `toml` example
  in `runtime.md`; the section names both values, who may offer and both integration refusals.
