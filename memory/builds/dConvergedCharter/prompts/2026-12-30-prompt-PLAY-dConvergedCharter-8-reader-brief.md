# Brief: unit 8's spec names a reader that is no longer in the tree

**Serves:** journal PLAY-dConvergedCharter-8
**Caused-by:** DEPL-dShippedRelease-10

## The prompt

> /unattended dShippedRelease

The owner's mandate for the run of dShippedRelease, 2026-12-26. That run removed a file this deferred spec cites, so the run repairs the citation.

## The brief

### Goal

REVISION: `DEPL-dShippedRelease-10` removed `tools/memory-tree/check-verdict-epoch.sh` and its test at `798b75cb79`, when the kit factory took over the one version check. The spec of `PLAY-dConvergedCharter-8` names both as readers, and hygiene check 25 refuses the whole tree until each reader it names is there. Take the two names out, or answer for them the way that check asks.

### Items

1. In section 2, item S3, the `**Readers:**` clause no longer lists `tools/memory-tree/check-verdict-epoch.sh` nor its test. If `tools/playbook/kit_factory.py` or `memory/project/` now holds the reading those two did, name that reader in their place, after you read it.
2. The same name in section 4, Files touched, is taken out for the same reason.
3. One rev bump, and one revision-log line naming `798b75cb79` and this brief.

### Acceptance

- `bash tools/memory-tree/check-memory-hygiene.sh --only 25` names this spec no more.
- `python tools/check-spec-tokens.py --spec <path>` exits 0 on it.

### Gates

Hygiene check 25 and the spec-token checker. No code is written, and no suite runs.

### Non-goals

- No other edit to that spec, and none to another file. Its status stays DEFERRED.

### Limitations

- Do not commit: the main loop commits it with its records.
