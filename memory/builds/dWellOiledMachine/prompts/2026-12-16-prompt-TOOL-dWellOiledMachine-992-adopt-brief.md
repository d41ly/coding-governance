**Serves:** journal TOOL-dWellOiledMachine-992
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 992 — spec 79's five unbuilt items, carried to a unit of their own

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 79's first pass (`894f2c84d`, `35022dc27`) and its fix pass (`33b221189`) built every item of spec 79 but five, and its
fix-pass loop ended CONVERGED at reds 0. The driver's check 37 now refuses any further dispatch of unit 79, because a
terminal fix-pass loop takes no second pass. Spec 79 rev-8 (`f67e99335`) re-specced the five for a second pass: S10 (the
`unit` lease fence and `run_build_push`'s use of it), S40, S47 (the door's namespaces in all five `gov_ref_sh` copies),
S50 (the node-salt upgrade step `runtime/node-salt-to-secret-ref`) and S51 (the stale `runtime returns block parity`
comments). This unit, TOOL-dWellOiledMachine-992, adopted as a discovery (M10, run-state rescope row 2026-12-16), carries
those five so they are built; spec 79 closes over what its passes built.

### Items

1. Write spec 992, ordered directly after unit 79, Tier-2, base `f67e99335`, status SPECCED, `advances TOOL-dWellOiledMachine-62`.
2. Carry S10, S40, S47, S50 and S51 from spec 79 rev-8 as this spec's items, each with its design, its §4 Files touched
   rows, its acceptance criterion and its §7 gate lines as rev-8 states them. Renumber them S1 to S5 and their criteria AC1
   to AC5, and name the spec 79 item each came from. Carry fork F1 and its `RESOLVED (agent, 2026-12-16, delegated)` mark
   with the principle.p18 record it cites, since it decides S47's door wiring.
3. Re-check each carried item against the tree at `f67e99335`, where the fix pass renamed `commit_queue.py`'s nested
   helpers to `run_ticket` and `add_arrival`. Where the tree no longer matches rev-8's text, state the tree's form.
4. §10 names spec 79 rev-8 as the source and the acceptance ledger
   `memory/builds/dWellOiledMachine/build/2026-12-16-build-TOOL-dWellOiledMachine-79-acceptance-ledger.md` as what is built.

### Acceptance

Spec 992 is written with status SPECCED. `python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it, and it carries the
`**Derived:**` line its sibling 991 carries.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No edit to spec 79 or any other spec: a sibling spec pass closes spec 79.
- No item beyond the five; no change to what unit 79 built.

### Limitations

Write only spec 992 under `memory/builds/dWellOiledMachine/spec/`.

### Reuse

Spec 991, the adoption of a discovery as its own unit, as the shape to follow; spec 79 rev-8 as the source of every item.
