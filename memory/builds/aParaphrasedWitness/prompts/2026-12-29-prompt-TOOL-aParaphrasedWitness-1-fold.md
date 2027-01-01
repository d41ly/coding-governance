# Fold — aParaphrasedWitness: the deviation record into the spec

**Serves:** research TOOL-aParaphrasedWitness-1
**Caused-by:** TOOL-aParaphrasedWitness-1

## The prompt

> the spec writer folds it

— the follow-through `usage spec-revised` of the record, 2026-12-29

## The brief

### Goal

FOLD: bring the spec to what was built at a780879c, one rev bump, naming the record
`memory/builds/aParaphrasedWitness/build/2026-12-29-build-TOOL-aParaphrasedWitness-1-deviation-1.md` by its file stem in section 9.

### Items

1. `2026-12-29-build-TOOL-aParaphrasedWitness-1-deviation-1` departs from §7, and touches §4 "The probe" and AC6 of §6: the arm holds a sixth case, `added`, a
   finished up with no fact edited and a bullet added at a held tag. It is the case that reds with the manifest condition of the take-over
   removed; `edited` stays green under that break.

### Acceptance

- Each section the record names says what its `After` says. No status, criterion label or number moves.
- The spec-writer gates exit 0 over the spec.

### Gates

`check-spec-tokens.py --run-checks` over the spec, and the bar at the close.

### Non-goals

- No other sentence of the spec, and no code.

### Limitations

- The bytes of the pass commit are the truth where the record and the spec disagree.

### Reuse

The deviation record under this build's `build/` folder, and `tools/govkit/selftest.py#check_kickoff_facts_moved`.
