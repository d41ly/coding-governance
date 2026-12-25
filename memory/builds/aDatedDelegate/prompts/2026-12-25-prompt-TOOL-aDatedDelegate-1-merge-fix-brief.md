# Brief — aDatedDelegate: one row leaves the guard after the merge of origin/main

**Serves:** research TOOL-aDatedDelegate-1
**Caused-by:** TOOL-aDatedDelegate-1

## The prompt

> land this

Those are the owner's words of 2026-12-25. The branch took origin/main at `0561beeb0b` in `6a77a7787b`, and one arm that
TOOL-dFurnishedOrders-48 landed there goes red over the merged tree.

## The brief

### Goal

The guard of the `govkit selftest` leg no longer names `tools/check-spec-tokens.py`, so every arm of
`check_selftest_guard_inputs` holds again.

### Items

1. In `tools/govkit/registry.toml`, the `govkit selftest` row's guard loses `"{prefix}/check-spec-tokens.py",`, the row the fix pass
   `a40611aaa1` added. `"{prefix}/memory-tree/check-verdict-epoch.sh",` stays.
2. `tools/gate-legs.json` is rendered by `python tools/run-gates/leg_factory.py --write`.
3. One deviation record: section 4 of the spec says the guard gains the gate and the checker, and it now gains the gate alone.

### Acceptance

- `check_selftest_guard_inputs`, called alone with the leg factory loaded first, ends with no failure. Before the change its one red
  line is `[dFO-48 AC6] the guard under a registry with one more entry names the one path it lacks`.
- `check_own_delegates`, called alone, ends with no failure.

### Gates

`govkit selftest`, by the two functions named above, called alone.

### Non-goals

- Any change to `tools/govkit/selftest.py` or `tools/govkit/govkit.py`.

### Limitations

- `tools/gate-legs.json` is on the kickoff manifest's `watch:` line. The main session has already re-stamped
  `memory/guides/SESSION-KICKOFF.md`: stage that file into the same commit, and do not edit it.
- Never run the whole `tools/govkit/selftest.py`. Bump no version, merge nothing, push nothing.

### Reuse

The arm's planted entry is `check-spec-tokens.py`, chosen because no guard row covers it. The new arm of this unit asks only that
the checker is a file on disk and a word of the list, so its bytes are no input of the suite.

## Drawn from the session

> FAIL [dFO-48 AC6] the guard under a registry with one more entry names the one path it lacks — []
— agent, `check_selftest_guard_inputs` over `6a77a7787b`, 2026-12-25; the same call over `0561beeb0b` printed no red line

## Owner confirmation

Asked: nothing.
Answer: "land this", 2026-12-25.
