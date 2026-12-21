**Serves:** journal TOOL-dWellOiledMachine-30
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: spec 30's rev-8 — the runtime points registry leg, and the citations units 975, 7 and 19 made stale

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 30 is next in roster order, at order 34. Its dispatch runs the spec-token checker, and
`python tools/check-spec-tokens.py --spec` reports one unwaived `[guards]` hit on spec 30 at HEAD `5f24b7ae2`.
§4's Files touched names `tools/runtime/shape.py`, which trips the guard of the leg `runtime points registry`, and
§7 does not name that leg. A dispatch over a spec with a token hit is refused, so the spec is revised before its
dispatch, as spec 19's rev-7 was for the same hit.

### Items

1. Revise spec TOOL-dWellOiledMachine-30 to rev-8. Add `runtime points registry` to §7's leg list. Name any other
   leg that `check-spec-tokens.py --spec` reports as tripped by §4's Files touched.
2. Read the spec's citations of units that have since landed, and fold any that is stale:
   - unit 975 (CLOSED at `65638be24`), which built `handoff.py stage-rows` and `agents --run --json`. §8 F3 and
     §2 still read the agents verb as an ask of dBoundRoles;
   - unit 7 (CLOSED at `d239e4229`, renamed at `056d9193c`), which built `tools/runtime/act_binding.py`,
     `act-binding.js` and the in-script reconcile;
   - unit 19 (CLOSED at `7234e2ec6`, renamed at `c819feeab`), which built `handoff.py shape-digest`
     (`derive_shape_digest`), the shape fields on the named call, the role-harnesses point with
     `tools/runtime/shape.py --check-rows`, the call check and reconcile check under `roles.shape-enforce`, and
     the shape-run row through `shape.py row`.

   Change only what a landed unit makes false. Spec 30 extends what unit 19 built, so its S1 to S5 name unit 19's
   built functions where they now exist. Record each fold in §9.
3. A citation of a line in a file a landed unit has moved is pinned to the spec's base, `path@<blob>:<line>`, or
   re-pointed to `path#symbol`.
4. Record the revision in §9, citing this brief.

### Acceptance

Spec 30 reads rev-8. `python tools/check-spec-tokens.py --spec <path>` reports 0 unwaived hits on it, and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to a CLOSED spec.
- No change to unit 30's design, its criteria or its order.

### Limitations

Write only spec 30 under `memory/builds/dWellOiledMachine/spec/`. Its status stays DEFERRED until the driver
dispatches it.

### Reuse

Spec 19's rev-7, the same revision for the same leg, as the shape to follow.
