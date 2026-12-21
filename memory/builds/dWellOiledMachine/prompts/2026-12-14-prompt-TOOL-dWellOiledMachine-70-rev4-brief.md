**Serves:** journal TOOL-dWellOiledMachine-70
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: spec 70's rev-4 — four guard legs, the slot ledger and locks as built, and no edit to CLOSED spec 9

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 70 is in roster order at order 36. `python tools/check-spec-tokens.py --spec` reports four unwaived `[guards]`
hits on spec 70 at HEAD `488c3e20e`: §4's Files touched trips `runtime points registry` through
`tools/runtime/slots.py`, and `runtime session-binding fixtures`, `runtime workspace fixtures` and
`commit-keys selftest` through `tools/runtime/locks.py`. §7 names none of them, and a dispatch over a spec with a
token hit is refused.

Spec 70 was written while `slots.py` and `locks.py` were unbuilt. Unit 12 (CLOSED at `ea0f78762`) built
`locks.py`, and unit 9 (CLOSED at `488c3e20e`) built `slots.py`. S4 and §4's Files touched also have this unit
bump spec 9's rev, but spec 9 is now CLOSED and frozen.

### Items

1. Revise spec TOOL-dWellOiledMachine-70 to rev-4. Add the four legs to §7's leg list, and any other leg
   `check-spec-tokens.py --spec` reports as tripped by §4's Files touched.
2. Fold the citations unit 9 and unit 12 make stale, read at HEAD:
   - the `Readers:` lines that read `slots.py` and `locks.py` as unbuilt now name their readers in the tree;
   - S1 to S3 and the §2 Edges row name the functions unit 9 built: `remove_reservation` and
     `remove_stale_slots`, and the nonce reads they do, read in `tools/runtime/slots.py` at HEAD;
   - unit 9's `slots.py adopt` and `release` verbs and `resume-tick.sh#run_reconcile`'s release of a killed
     act's slots, where S1 to S3 reap or release a slot;
   - the `locks.py` stale-lock break S2 or S3 replaces, read at HEAD, where unit 12 built it.
3. Spec 9 is CLOSED, so drop it from §4's Files touched. Replace S4's rev bump of spec 9 with a statement in
   `slots.py`'s own docstring, which this unit already edits. Change AC4 only so far as it observed the
   rev bump.
4. A line citation into a file that has moved since the spec's base (`spec-9.md:45-48` and any other) is pinned
   to the spec's base, `path@<blob>:<line>`, or re-pointed to `path#symbol`.
5. Record the revision in §9, citing this brief.

### Acceptance

Spec 70 reads rev-4. `python tools/check-spec-tokens.py --spec <path>` reports 0 unwaived hits on it, and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to a CLOSED spec, spec 9 included.
- No change to unit 70's design beyond what item 3 requires, its other criteria or its order.

### Limitations

Write only spec 70 under `memory/builds/dWellOiledMachine/spec/`. Its status stays DEFERRED until the driver
dispatches it.

### Reuse

Spec 9's rev-6, the same revision for the same legs, as the shape to follow.
