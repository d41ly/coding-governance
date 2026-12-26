# Order brief: unit 100 moves ahead of unit 65

**Serves:** research DEPL-dShippedRelease-100
**Caused-by:** DEPL-dShippedRelease-100

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The driver's `--dispatch` refused unit 65 and unit 100 in turn, each waiting on the other.

## The brief

### Goal

Change one declared verb in the header of `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-100.md`: `order 3` becomes `order 2`.

### Items

1. The cause. `DEPL-dShippedRelease-65`'s spec names `tools/check-kit-versions.sh`, which `DEPL-dShippedRelease-10` deleted, so the spec-token checker reds on it and `--dispatch` refuses it. The path rows that hold such a name are what `DEPL-dShippedRelease-100` builds, and the driver refuses that unit at order 3 while unit 65, at order 2, is undispatched. Unit 100 consumes from units 10 and 66 alone, both CLOSED, so order 2 breaks no edge. Check that last sentence against the spec's own Edges before you edit.
2. One rev bump and one revision-log line stating that cause. The status word stays as it is.

### Acceptance

The header reads `order 2`, no other line but the rev and the log line moved, and the spec checks your role runs are green.

### Gates

None in the pass. The bar runs once, at the close.

### Non-goals

No other spec, no code, no scope, design or criterion moved.

### Limitations

Edit that one spec only, commit nothing and render no index: the main loop does both. Edit nothing between the `gen:spec-records` markers.
