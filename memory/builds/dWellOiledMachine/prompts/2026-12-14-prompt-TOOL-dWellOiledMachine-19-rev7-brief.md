**Serves:** journal TOOL-dWellOiledMachine-19
**Caused-by:** TOOL-dWellOiledMachine-19

# Brief: spec 19 names the runtime points registry leg its files touched trip

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 19 is next in roster order, at order 33. Its dispatch runs the spec-token checker, and
`python tools/check-spec-tokens.py --spec` reports one unwaived `[guards]` hit on spec 19 at HEAD `c869d5eac`.
§4's Files touched names `tools/runtime/shape.py`, which trips the guard of the leg `runtime points registry`, and
§7 does not name that leg. The leg joined `tools/gate-legs.json` after spec 19's rev-6. A dispatch over a spec with
a token hit is refused, so the spec is revised before its dispatch.

### Items

1. Revise spec TOOL-dWellOiledMachine-19 to rev-7. Add `runtime points registry` to §7's leg list. Name any other
   leg that `check-spec-tokens.py --spec` reports as tripped by §4's Files touched.
2. Read the spec's citations of units that have since landed, and fold any that is stale:
   - unit 975 (CLOSED at `65638be24`), which built `handoff.py stage-rows` and `agents --run --json`;
   - unit 7 (CLOSED at `d239e4229`, renamed at `056d9193c`), which built `tools/runtime/act_binding.py`,
     `act-binding.js` and the in-script reconcile.

   Change only what a landed unit makes false. Record each fold in §9.
3. Record the revision in §9, citing this brief.

### Acceptance

Spec 19 reads rev-7. `python tools/check-spec-tokens.py --spec <path>` reports 0 unwaived hits on it, and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to a CLOSED spec.
- No change to unit 19's design, its criteria or its order.

### Limitations

Write only spec 19. Its status stays DEFERRED, and the driver dispatches it.

### Reuse

Spec 19's rev-6 line, which named the runtime selftest leg the same way.
