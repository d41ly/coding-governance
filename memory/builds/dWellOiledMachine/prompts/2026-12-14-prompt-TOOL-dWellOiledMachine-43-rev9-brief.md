**Serves:** journal TOOL-dWellOiledMachine-43
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: spec 43's rev-9 — `run-state` read from unit 982, and the citations its builder found stale

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 43's builder handed its pass back at HEAD `0cf1d69d7` (run `wf_9d86d316-066`). S3, S5, S7, AC4 and AC5 read
a session's runs through `handoff.py run-state`, which §8 F4 asked of dBoundRoles and which was never built. The
ask is now TOOL-dBoundRoles-114, and the verb is adopted as TOOL-dWellOiledMachine-982, built ahead of unit 43.
Spec 43 is revised so that it consumes unit 982's verb and its citations are current.

### Items

1. Revise spec TOOL-dWellOiledMachine-43 to rev-9. Its §3 Edges gain a consumes-from on
   TOOL-dWellOiledMachine-982 for `handoff.py run-state`. §8 F4's resolution stands. Add a line beneath it
   saying the ask was filed as TOOL-dBoundRoles-114 and is built by unit 982.
2. Fold the stale citations the builder reported, each read at HEAD:
   - `SETTINGS_VARS` and `render_settings` in `tools/policy/policy.py`;
   - `build_self_chain` in `tools/process-monitor/scope.py`;
   - `NOTIFICATION_RE`, `load_session_calls` and `load_run_journal` in `tools/roles/handoff.py`;
   - rule 7, which now lives in `tools/roles/spawn-guard.js#checkSettingsInForce` and not in
     `tools/hooks/agent-cap.js`.
   Re-point each to `path#symbol`, or pin it to the spec's base as `path@<blob>:<line>`.
3. `.claude/settings.json` is the render of `policy.py settings --write`. Check 49 refuses a dispatch that
   declares it together with its generator. Drop it from §4 Files touched and name it as the regenerated
   render.
4. Run `check-spec-tokens.py --spec` and name in §7 every leg §4's Files touched trips.
5. Record the revision in §9, citing this brief.

### Acceptance

Spec 43 reads rev-9. `python tools/check-spec-tokens.py --spec <path>` reports 0 unwaived hits on it, and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to a CLOSED spec.
- No change to unit 43's design beyond reading `run-state` from unit 982, and no change to its other criteria.

### Limitations

Write only spec 43 under `memory/builds/dWellOiledMachine/spec/`. Its status stays DEFERRED until the driver
dispatches it.

### Reuse

Spec 7's rev-8, which consumed unit 975's verbs after the same kind of hand-back, as the shape to follow.
