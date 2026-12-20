**Serves:** journal TOOL-dWellOiledMachine-4
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: the §7 leg folds over every unbuilt spec, and spec 4's F3 re-pointed to ask TOOL-dPlacedRequest-113

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Since the specs were aligned at base `0689e7fa`, units built in this run added gate legs whose guards cover paths
the unbuilt specs touch. `python tools/check-spec-tokens.py --spec <path>` now reports, for 29 DEFERRED specs, a
`[guards]` hit: §4 Files touched names a path that trips a leg the §7 leg line does not name. Each such spec is
revised before its dispatch, so that its builder is handed a §7 that names what the close runs over it. Spec 4 is
also re-pointed: its §8 F3 cites the ask as `TOOL-dPlacedRequest-19`, and the ask is now filed as
TOOL-dPlacedRequest-113, built by the adopted unit TOOL-dWellOiledMachine-984.

### Items

1. For each spec below, add each named leg to the §7 leg line, in the line's own order and spelling. Where the leg
   guards a path a new arm of the spec would cover, say so on the spec's `New arm:` line; otherwise add the leg
   alone. The legs, per spec, as the checker printed them:
   - spec 3: `runtime points registry`
   - spec 4: `runtime points registry`
   - spec 5: `runtime points registry`
   - spec 18: `runtime points registry`
   - spec 24: `runtime points registry`
   - spec 25: `runtime points registry`
   - spec 26: `runtime points registry`
   - spec 27: `runtime points registry`
   - spec 28: `runtime points registry`
   - spec 29: `runtime points registry`
   - spec 41: `runtime points registry`, `runtime workspace fixtures`
   - spec 44: `runtime points registry`
   - spec 46: `runtime points registry`
   - spec 47: `runtime points registry`
   - spec 48: `runtime points registry`
   - spec 50: `runtime points registry`
   - spec 51: `commit-keys selftest`
   - spec 54: `runtime points registry`
   - spec 59: `runtime points registry`
   - spec 64: `runtime points registry`
   - spec 65: `runtime points registry`
   - spec 75: `runtime points registry`
   - spec 76: `runtime points registry`
   - spec 79: `commit-keys selftest`, `runtime points registry`, `runtime session-binding fixtures`, `runtime workspace fixtures`
   - spec 81: `runtime points registry`
   - spec 85: `commit-keys selftest`, `runtime points registry`
   - spec 90: `commit-keys selftest`, `runtime points registry`, `runtime session-binding fixtures`, `runtime workspace fixtures`
   - spec 91: `runtime points registry`
   - spec 94: `commit-keys selftest`, `runtime points registry`
2. In spec 4, re-point §8 F3's ask citation to TOOL-dPlacedRequest-113, and state that unit TOOL-dWellOiledMachine-984
   builds `request.py key -` ahead of unit 4. Read `tools/loop/request.py#main` at HEAD and keep F3's resolution (b)
   as the owner gave it.
3. Bump each revised spec's rev by one and its date to 2026-12-14, keep its status DEFERRED, and record the
   revision in its §9, citing this brief.
4. Touch nothing else in these specs. A stale citation you meet is left for the spec's own revision before its
   dispatch.

### Acceptance

`python tools/check-spec-tokens.py --spec <path>` reports 0 unwaived hits for each of the 29 specs (DERIVED: the per-spec list in brief:items), and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 for each.

### Gates

The spec-token checker and hygiene check 12 over each spec. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to a CLOSED spec, and none to spec 984, which a sibling spec pass writes.
- No change to any unit's design: a leg names what the close runs, nothing more.

### Limitations

Write only the 29 specs listed (DERIVED: the per-spec list in Items), under `memory/builds/dWellOiledMachine/spec/`.

### Reuse

Spec 52's rev-6 and spec 45's rev-6 are the shape to follow: each added `runtime points registry` to §7 and recorded
the revision in §9.
