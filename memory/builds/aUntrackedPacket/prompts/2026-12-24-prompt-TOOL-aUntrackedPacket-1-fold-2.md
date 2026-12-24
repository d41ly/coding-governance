**Serves:** research TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

# Fold brief 2: deviation record 6 of unit 1 becomes part of its spec

## The prompt

> a re-pin that changes content is still caught and recorded

## The brief

### Goal

FOLD: the unit's second fix pass is built and reviewed, and one record says where the built work departs from the
spec's rev-2. Fold it into the section it names, so the spec states what was built:

- `memory/builds/aUntrackedPacket/build/2026-12-24-build-TOOL-aUntrackedPacket-1-deviation-6.md`

### Items

1. Rewrite the re-pin section of the design, its table of graded commands included, from the record's `Before` to its
   `After`. Where another sentence of the spec states the same replaced fact, a scope item or a criterion included,
   correct it too.
2. Take a rev bump to rev-3, dated 2026-12-24, keeping the status word CLOSED, with a revision-log line that names the
   record.

### Acceptance

- The record's `After` text and the spec agree, and no sentence of the spec still states its `Before`.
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

The record carries the text to fold; `derive_graded_commands` in the packet instrument is the built behaviour.
