**Serves:** research TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

# Fold brief 3: deviation records 7, 8 and 9 of unit 1 become part of its spec

## The prompt

> Build it

## The brief

### Goal

FOLD: the unit's third, fourth and fifth fix passes are built and reviewed, and three records say where the built work departs
from the spec's rev-3. Fold them into the section they name, the later one standing where two differ, so the spec states what was built:

- `memory/builds/aUntrackedPacket/build/2026-12-25-build-TOOL-aUntrackedPacket-1-deviation-7.md`
- `memory/builds/aUntrackedPacket/build/2026-12-25-build-TOOL-aUntrackedPacket-1-deviation-8.md`, which corrects one clause of the first
- `memory/builds/aUntrackedPacket/build/2026-12-25-build-TOOL-aUntrackedPacket-1-deviation-9.md`, which corrects one clause of the second

### Items

1. Rewrite the re-pin section of the design, its table of graded commands and its time limit included, from what the
   records replace to what they leave standing. Where another sentence of the spec states the same replaced fact, correct it too.
2. Take a rev bump to rev-4, dated 2026-12-25, keeping the status word CLOSED, with a revision-log line that names the three records.

### Acceptance

- The records' `After` texts and the spec agree, and no sentence of the spec still states a `Before`.
- `python tools/check-spec-tokens.py --spec <path>` exits 0 on the spec.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on the spec.

### Gates

The spec-token checker and hygiene check 12 over this one spec. No code is written, and no suite runs.

### Non-goals

- No new mechanism, scope item or criterion, and no change to what an acceptance criterion observes.
- No edit to a deviation record, to the acceptance ledger or to code.

### Limitations

Write only the spec. Do not run the build-index renderer; the main loop renders it. Do not commit.

### Reuse

The records carry the text to fold; `derive_graded_commands` in the packet instrument is the built behaviour.
