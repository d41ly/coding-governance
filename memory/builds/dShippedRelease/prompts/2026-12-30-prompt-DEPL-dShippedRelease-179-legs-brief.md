# Brief: unit 179 names the leg its paths now trip

**Serves:** journal DEPL-dShippedRelease-179
**Caused-by:** DEPL-dShippedRelease-78

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26, whose mandate is the build README at BASE.

## The brief

### Goal

REVISION: the fix pass of `DEPL-dShippedRelease-78`, merged at `41b32cc438`, widened the guard of the leg `govkit acceptance matrix` to the integrations kit. The spec of `DEPL-dShippedRelease-179` writes `tools/integrations/ci_import.py`, so its leg line owes that leg, and the spec-token checker refuses every dispatch of this build until it names it.

### Items

1. In section 7 of the spec, add `govkit acceptance matrix` to the leg line, among the legs the close runs. Nothing else of the section moves.
2. One rev bump, and one revision-log line naming the merge above and the reason.

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on the spec.

### Gates

The spec-token checker and hygiene check 12 over that spec. No code is written, and no suite runs.

### Non-goals

- No other edit to that spec, and none to another file.

### Limitations

- Do not commit: the main loop commits it with its records.
