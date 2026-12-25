# Revision — dRedeemedHarness: two specs name the leg their paths trip

**Serves:** research TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-6
**Caused-by:** TOOL-dRedeemedHarness-2

## The prompt

Condensed from the prompt the reviewing session relayed, which the first brief,
`2026-12-23-prompt-TOOL-dRedeemedHarness-1-brief.md`, holds: carry one build for the HIGH held-red asks
on `tools/unattended/`, each red fixed at its cause.

## The brief

### Goal

The spec-token checker reads no hit in this build's specs, so `--dispatch` admits its units again.

### Items

1. In the spec of `TOOL-dRedeemedHarness-2`, add the leg `govkit selftest` to the leg line of the gates
   section. The guard of that leg covers `tools/push-main.sh`, which the spec's files-touched list names.
2. In the spec of `TOOL-dRedeemedHarness-6`, add the same leg for the same reason: the guard covers
   `tools/workflows/unattended-build.test.sh`.
3. Each spec takes one rev bump and one revision-log line that names this record by its file stem.

### Acceptance

`python tools/check-spec-tokens.py` prints no unwaived hit in a spec of this build.

### Gates

The writer's own four, over the two specs.

### Non-goals

No other section, criterion or status changes. No other file is edited, and nothing is committed or
staged: unit 1's finished work is staged in the same index.

### Limitations

One writer holds both specs.

### Reuse

None: a leg name joins a line that exists.
