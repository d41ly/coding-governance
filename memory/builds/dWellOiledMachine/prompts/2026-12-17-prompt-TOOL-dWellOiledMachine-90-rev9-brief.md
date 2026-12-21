**Serves:** journal TOOL-dWellOiledMachine-90
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: spec 90 rev-9 — every rev bump of a CLOSED spec dropped under P19, each item's code part kept, and AC2's dangling render pointer repaired

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 90 is next in roster order. Its spec, at rev-8 after unit 95's spec pass `24ceb3147`, has unit 90 rev-bump
specs 8, 9, 12, 14, 16, 32, 38, 63, 64, 65, 67, 70, 74 and 79. Every one of them reads CLOSED at `24ceb3147`, and
a CLOSED spec is frozen (P19): its correction is a new unit on top, never an edit. Spec 79 rev-8 settled the same
conflict by dropping its CLOSED-spec rev bumps before its build. This revision does the same for spec 90, so that
the builder is handed only work it can do.

### Items

1. In every §2 scope item, drop the part that has unit 90 rev-bump a CLOSED spec, leaving its text in place with a
   `Mark:` line saying it is dropped under P19 and naming the CLOSED spec. Where the item also has a code or record
   change outside a CLOSED spec, keep that part as written. Where nothing else is left (at `24ceb3147` this looks
   like S4, S7, S11, S12, S26, S27, S30, S42 and S44, but verify each against the spec), mark the whole item dropped.
2. Mark every §6 acceptance criterion that observes only a dropped rev bump as dropped under P19, leaving its text in
   place. Keep each criterion that also observes a kept code part, narrowed to that part.
3. Drop the CLOSED specs' rev bumps from Files touched.
4. AC2 opens "When the same render runs", which pointed at the render of AC1 before unit 95 rewrote AC1, so it now
   points at nothing. Name the render AC2 means, using the command it observed before the rewrite.
5. Take a rev bump to rev-9, dated 2026-12-17, keeping the status word DEFERRED, with a §9 line citing this brief and
   P19.

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` exits 0 on spec 90.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on spec 90.
- No line under Files touched names a CLOSED spec's file.

### Gates

The spec-token checker and hygiene check 12 over spec 90. No code is written, and no suite runs.

### Non-goals

- No edit to any spec other than spec 90, including the 14 CLOSED specs.
- No change to a kept item's code design.
- No re-scope beyond the dropped rev bumps and AC2's pointer.

### Limitations

Write only spec 90.

### Reuse

Spec 79 rev-8 (`memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-79.md`, its §9 rev-8 line)
for the grammar of a dropped CLOSED-spec rev bump.
