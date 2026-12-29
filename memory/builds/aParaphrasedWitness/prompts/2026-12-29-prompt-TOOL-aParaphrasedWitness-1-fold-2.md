# Fold 2 — aParaphrasedWitness: the fix pass's three deviation records into the spec

**Serves:** research TOOL-aParaphrasedWitness-1
**Caused-by:** TOOL-aParaphrasedWitness-1

## The prompt

> the spec writer folds it

— the follow-through `usage spec-revised` of the three records, 2026-12-29

## The brief

### Goal

FOLD: bring the spec to what was built at bc9117b168, one rev bump, naming the records `memory/builds/aParaphrasedWitness/build/2026-12-29-build-TOOL-aParaphrasedWitness-1-deviation-2.md`, `memory/builds/aParaphrasedWitness/build/2026-12-29-build-TOOL-aParaphrasedWitness-1-deviation-3.md` and `memory/builds/aParaphrasedWitness/build/2026-12-29-build-TOOL-aParaphrasedWitness-1-deviation-4.md` by their file stems in
section 9.

### Items

1. `2026-12-29-build-TOOL-aParaphrasedWitness-1-deviation-2` departs from §4, "Taking over a killed up": `remove_stopped_up` replaces `write_stopped_image`. S3, the
   program sketch, the adopter table, the inventory, the rejected alternatives, AC5 and AC6 say the old mechanism too.
2. `2026-12-29-build-TOOL-aParaphrasedWitness-1-deviation-3` departs from §4, "The program": the program's own `cmd_down`, and `reverted = "down-exit"` on the row.
3. `2026-12-29-build-TOOL-aParaphrasedWitness-1-deviation-4` departs from §7: the arm's added cases and the breaks that red them. The manifest condition's break now reds
   `edited` as well as `added`, so AC6's closing sentence and §7's on `edited` describe the older program.

### Acceptance

- Each section the records name, and each other sentence that states the replaced mechanism, says what was built. No status, criterion label or
  number moves, and each criterion still states an observation its command shows.
- §4 states the three kills the program's docstring says it does not catch, and that they are accepted.
- The spec-writer gates exit 0 over the spec.

### Gates

`check-spec-tokens.py --run-checks` over the spec, and the bar at the close.

### Non-goals

- No other sentence of the spec, and no code.

### Limitations

- The bytes of the pass commit are the truth where a record and the spec disagree.

### Reuse

The three deviation records under this build's `build/` folder, `tools/govkit/steps/kickoff_facts_moved.py`, and
`tools/govkit/selftest.py#check_kickoff_facts_moved`.
