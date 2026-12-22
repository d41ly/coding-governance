**Serves:** journal TOOL-dWellOiledMachine-9
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: spec 9's rev-6 — the runtime points registry leg, and the citations units 6, 19 and 981 made stale

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 9 is next in roster order, at order 35. Its dispatch runs the spec-token checker, and
`python tools/check-spec-tokens.py --spec` reports one unwaived `[guards]` hit on spec 9 at HEAD `7ff87b1bc`.
§4's Files touched names `tools/runtime/slots.py`, which trips the guard of the leg `runtime points registry`, and
§7 does not name that leg. A dispatch over a spec with a token hit is refused, so the spec is revised before its
dispatch, as specs 19 and 30 were for the same hit.

### Items

1. Revise spec TOOL-dWellOiledMachine-9 to rev-6. Add `runtime points registry` to §7's leg list. Name any other
   leg that `check-spec-tokens.py --spec` reports as tripped by §4's Files touched.
2. Read the spec's citations of units that have since landed, and fold any that is stale:
   - unit 6 (CLOSED at `12cf8f00e`), which built `tools/runtime/supervise.py`: its launch, its tick start and
     its reconcile. S4 to S6 and the §2 Edges row name the points where the supervisor reserves, beats,
     releases and rebuilds; re-point each to the function unit 6 built, read at HEAD;
   - unit 19 (CLOSED at `7234e2ec6`), which derives each stage's `fan` into the named call and the stage rows.
     The Edges row that reads "dBoundRoles' work order carries no `fan` or `cap`" may now be false for `fan`;
   - unit 981 (CLOSED at `7ff87b1bc`), only where the spec reads the reconcile's per-role count.

   Change only what a landed unit makes false. Record each fold in §9.
3. A citation of a line in a file that has moved since the spec's base (`tools/policy/policy.py@345437d4:912`,
   `tools/policy/catalogue.toml@79782691:478`, `run-gates.sh#ts_try_reap`) is pinned to the spec's base, `path@<blob>:<line>`, or
   re-pointed to `path#symbol`.
4. Record the revision in §9, citing this brief.

### Acceptance

Spec 9 reads rev-6. `python tools/check-spec-tokens.py --spec <path>` reports 0 unwaived hits on it, and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to a CLOSED spec.
- No change to unit 9's design, its criteria or its order.

### Limitations

Write only spec 9 under `memory/builds/dWellOiledMachine/spec/`. Its status stays DEFERRED until the driver
dispatches it.

### Reuse

Spec 30's rev-8, the same revision for the same leg, as the shape to follow.
