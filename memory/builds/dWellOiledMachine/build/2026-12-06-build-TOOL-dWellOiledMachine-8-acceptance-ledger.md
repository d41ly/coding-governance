# TOOL-dWellOiledMachine-8 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-8
**Caused-by:** TOOL-dWellOiledMachine-8

The builder ran no merge bar, no self-test suite and no gate leg in this pass except the naming lexicon
(`python tools/lexicon/lexicon.py`, OK at the re-measured verb pin). The criteria were observed on 2026-12-13 at the
pass's base `3d18d6c89`, over the pass's working tree, by the unit's own CLIs over scratch fixtures under the host
temp directory and by direct `node` and `grep` probes. The second pass applied that work at `0d84acd87`, under
spec rev-6, and re-ran each fixture and probe below on 2026-12-13 (PINNED 2026-12-13); where it differs, the line
says so. The third pass applied the second's saved work unchanged at `29f30ace7`, under spec rev-7, re-stamped the
kickoff manifest's `last-audit`, re-rendered the build index, and re-ran `--plant persist` and the naming lexicon
(both PASS, PINNED 2026-12-13); the files it left out of the saved work feed no fixture, so no other was re-run.

Folded by M3, none a design change of the store, its key or its hand-back:
- S3 names the pack's class `record`, and S4 says a held return's exit 2 keeps the agent running. The dispatcher
  (TOOL-dWellOiledMachine-10, -31) says a `record` pack's refusal and never obeys it, so both cannot hold. The pack is
  `refuse`, failing `open`, with one declared refusal row `return-held` whose `rule —` line closes each hold's
  stderr, which is what makes S4's hold reach the agent; every other exit of the pack is unchanged.
- §4's evidence line numbers moved: the harnesses' `agent(` sites at the base are tier2-review's `runWithRetries`
  (three stages), the two finder fans and the skeptic fan; unattended-build's `runWithRetries`, the spec-writer fan,
  the spec commit, the round record and the disposal; the unit harness's one. Each asks `readKeptReturn` first.
- AC4's `5 file(s)` counts the carriers beside the canonical: the two templates, their two renders and the unit
  harness. `returns-block.js` is the comparison's source and is not counted.
- S9 says `leg_factory.py` is not in the tree; it is, so the leg was declared with `leg_factory.py new` and rendered
  with `--write`, and no hand edit of `gate-legs.json` stands in.
- S7's harness args exist only for an in-session act, whose prompt `launch.render_session_text` writes; it now
  carries a work order's `returns` (tools/runtime/launch.py, declared). The supervisor's fixture had no `bare-default`
  row since TOOL-dWellOiledMachine-56, so every launching plant was refused; FX_TABLE gains `bare-default = "no"`.
- The New arm for AC5 is a second runner in `tools/workflows/tier2-review.test.sh` (declared), since that suite's
  `run.js` evaluates the review harness's prelude alone.
- The pack is wired here by `settings-merge.py --fragment` (`.claude/hook-packs.json`), with its loop stage row, its
  subject pin, the runtime dossier's claims and the re-rendered HYGIENE kind region and map.

**Evidences:** TOOL-dWellOiledMachine-8
- AC1: `python tools/runtime/returns.py --fixture --plant persist`: one site file under the key, its `return`
  byte-equal (sorted JSON) to the run journal's `result`, its `site` the `.meta.json` description, and `act`,
  `instance` and `task-sha` read from the act's pending record; `returns: PASS — 0 failed`.
- AC2: `--plant rewrite`: a second stop of the site with another return exits 1 naming `never changes`, the file's
  bytes unchanged; an equal one exits 0.
- AC3: `--plant oversized`: a return of exactly RETURN_CAP_BYTES + 1 bytes (PINNED 2026-12-13) exits 2, 2, 2,
  then writes `outcome: refusal` naming RETURN_CAP_BYTES at exit 0. `--plant unbound`: no GOV_ACT, empty stdout,
  exit 0, no store. Through the live dispatcher (`node tools/runtime/dispatch.js SubagentStop`): unbound exit 0 and silent; a
  bound empty return exits 2 with `refusal — returns · rule return-held · actor self · remedy ...`.
- AC4: `python tools/runtime/returns.py --check-block` over the tree printed `returns: 5 file(s) carry gov_returns_js
  · 0 differ`; `--plant drift` red on one byte changed in a scratch copy of the unit harness's block (exit 1 naming
  it), green on a clean copy, red on an empty population. Second pass: `--check-block` is now the leg `runtime
  returns block parity`, which a role agent may not run, so the tree-wide count is owed to the close; a direct
  `python -c` byte comparison of each `gov_returns_js` region against `returns-block.js` read the five carriers equal.
- AC5: the runner the tier2-review suite writes, extracted and run directly by `node`: a null `agent()` returns
  `exit: 'deferred-platform'`, `why: 'deferred-platform'`, `key` and `pending` the unit's label; a return kept under
  the label spawns no agent and is the result. Both RED on the base's `unattended-unit.js` (a bare
  `committed: false`, and one spawn).
- AC6: `python tools/runtime/supervise.py --fixture --plant relaunch-returns`: the killed act stored `fx-a1` and
  `fx-a2`; the fresh relaunch's harness args carried exactly those under `returns`; the stub spawned
  `fx-a3`, `fx-a4`, `fx-a5`; after its `witness=ok` exit the key's directory is gone; `supervise: PASS — 0 failed`.
  `--plant one-act`, `relaunch-fresh` and `relaunch-resume` pass beside it. Second pass: every other plant passed
  but `double-tick` and `stale-claim-race`, two twenty-run plants this unit does not touch, which
  overran a 120 s bound (PINNED 2026-12-13) and were skipped.
- AC7: `grep -n -A12 'name = "return"' tools/memory-tree/record-kinds.toml` prints `lifecycle = "current-state"` and
  `fields` equal to RETURN_FIELDS, and `record_kinds.check_row` over the row returns no red; the `SubagentStop` row
  of `witnesses.toml` names `returns` and `supervise.py` with no `armed-by`; `grep -n -A16 'runtime returns block
  parity' tools/runtime/kit.toml` prints its `[[gate_leg]]` with `enforces = ["principle.p26"]`.
- AC8: `grep -n "deferred-platform\|GOV_RETURN_KEY" runtime.md`, run in `help/`, names both, in the new section
  "Persisted returns".

Owed to the main loop at the close:
- the `New arm:` lines' RED-first observations: returns.py's plants against a pack keyed by `agent_id` and with the
  cap check removed, and the parity check fed one drifted copy; tier2-review.test.sh's DM8 runner against the null
  path as it stood (observed RED here by direct `node`); supervise.py's `relaunch-returns` against a supervisor that
  passes no `returns`.
- the legs §7 names, the `runtime returns block parity` leg among the new, and `check-wiring` for the new pack; the
  unattended kit's suites are waived for this build's landing (README rule 8).
