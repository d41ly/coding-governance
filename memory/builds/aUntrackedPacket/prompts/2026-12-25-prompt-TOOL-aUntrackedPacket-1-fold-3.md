**Serves:** research TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

# Fold brief 3: deviation records 7 and 8 of unit 1 become part of its spec

## The prompt

> Build it

## The brief

### Goal

FOLD: the unit's third and fourth fix passes are built and reviewed, and two records say where the built work departs from the
spec's rev-3. Fold both into the section they name, so the spec states what was built:

- `memory/builds/aUntrackedPacket/build/2026-12-25-build-TOOL-aUntrackedPacket-1-deviation-7.md`
- `memory/builds/aUntrackedPacket/build/2026-12-25-build-TOOL-aUntrackedPacket-1-deviation-8.md`, which corrects one clause of the first

### Items

1. Rewrite the re-pin section of the design, its table of graded commands and its time limit included, from each record's `Before` to
   its `After`. Where another sentence of the spec states the same replaced fact, correct it too.
2. Take a rev bump to rev-4, dated 2026-12-25, keeping the status word CLOSED, with a revision-log line that names both records.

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
