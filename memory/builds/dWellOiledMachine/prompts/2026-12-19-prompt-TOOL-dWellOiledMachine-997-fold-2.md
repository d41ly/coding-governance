**Serves:** research TOOL-dWellOiledMachine-997
**Caused-by:** TOOL-dWellOiledMachine-997

# Brief: spec 997's gates line misses two legs unit 996 widened, folded into rev-3 ahead of its pass

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

FOLD: unit 996 landed at `f65af94e3` and widened four runtime leg guards. Two more legs now guard
`tools/runtime/workspace.py`, which spec 997 edits, and the spec-token checker refused unit 997's dispatch on
2026-12-19 because section 7 does not name them. This revision closes that before unit 997 is dispatched.

### Items

1. Add `runtime session-binding fixtures` and `commit-keys selftest` to section 7's leg line.
2. Correct what section 7 says the gates do not check: it reads the `runtime workspace fixtures` guard as a list of
   five files that skips an edit to `facts.py`. Read that leg's guard in `tools/gate-legs.json` as it stands now, and
   state what is true of it, or take the sentence out where nothing is left to say.
3. Check each other sentence of spec 997 that describes a leg guard against the same file, and correct any that unit
   996 made false.
4. Take a rev bump to rev-3, dated 2026-12-19, keeping the status word INPROGRESS, with a revision-log line citing
   this fold record.

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` exits 0 on spec 997.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on spec 997.

### Gates

The spec-token checker and hygiene check 12 over spec 997. No code is written, and no suite runs.

### Non-goals

- No edit to any spec other than spec 997.
- No change to the mechanism, to Files touched or to an acceptance criterion the unit already states.

### Limitations

Write only spec 997. Do not run the build-index renderer; the main loop renders it.

### Reuse

Spec 997's own section 7, which already names the legs its other paths trip.
