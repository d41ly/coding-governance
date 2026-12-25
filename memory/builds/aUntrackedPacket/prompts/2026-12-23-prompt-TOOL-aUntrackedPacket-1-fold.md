**Serves:** research TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

# Fold brief: the five deviation records of unit 1 become part of its spec

## The prompt

> a re-pin that changes content is still caught and recorded

## The brief

### Goal

FOLD: the unit is built and closed, and five records say where the built work departs from the spec's rev-1. Fold each
into the section it names, so the spec states what was built:

- `memory/builds/aUntrackedPacket/build/2026-12-23-build-TOOL-aUntrackedPacket-1-deviation-1.md`
- `memory/builds/aUntrackedPacket/build/2026-12-23-build-TOOL-aUntrackedPacket-1-deviation-2.md`
- `memory/builds/aUntrackedPacket/build/2026-12-23-build-TOOL-aUntrackedPacket-1-deviation-3.md`
- `memory/builds/aUntrackedPacket/build/2026-12-23-build-TOOL-aUntrackedPacket-1-deviation-4.md`
- `memory/builds/aUntrackedPacket/build/2026-12-23-build-TOOL-aUntrackedPacket-1-deviation-5.md`

### Items

1. Rewrite the section each record's `Departs from` line names, from its `Before` to its `After`: Files touched
   (record 1), Migration (record 2), The packet (record 3) and The re-pin (records 4 and 5). Where another sentence of
   the spec states the same replaced fact, a scope item or a criterion included, correct it too.
2. Take a rev bump to rev-2, dated 2026-12-23, keeping the status word CLOSED, with a revision-log line that names the
   five records.

### Acceptance

- The records' `After` text and the spec agree, and no sentence of the spec still states a `Before`.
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

The five records carry the text to fold; `tools/chain-packet.py` and the packet instrument are the built behaviour.
