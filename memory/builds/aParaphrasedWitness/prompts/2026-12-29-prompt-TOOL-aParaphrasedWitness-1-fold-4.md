# Fold 4 — aParaphrasedWitness: the last fix pass's two deviation records into the spec

**Serves:** research TOOL-aParaphrasedWitness-1
**Caused-by:** TOOL-aParaphrasedWitness-1

## The prompt

> the spec writer folds it

— the follow-through `usage spec-revised` of the two records, 2026-12-29

## The brief

### Goal

FOLD: bring the spec to what was built at 8a35818e0f, one rev bump, naming the records `memory/builds/aParaphrasedWitness/build/2026-12-29-build-TOOL-aParaphrasedWitness-1-deviation-8.md` and `memory/builds/aParaphrasedWitness/build/2026-12-29-build-TOOL-aParaphrasedWitness-1-deviation-9.md` by their file stems in section 9.

### Items

1. `2026-12-29-build-TOOL-aParaphrasedWitness-1-deviation-8`: the refusal's remedy names git and the image's `before`, and prints the facts line for a bullet that stays.
   §4's remedy and each sentence that repeats it follow.
2. `2026-12-29-build-TOOL-aParaphrasedWitness-1-deviation-9`: the arm's four added cases, in §4 "The probe" and §7.

### Acceptance

- Each section the records name says what was built. No status, criterion label or number moves.
- The spec-writer gates exit 0 over the spec.

### Gates

`check-spec-tokens.py --run-checks` over the spec, and the bar at the close.

### Non-goals

- No other sentence of the spec, and no code.

### Limitations

- The bytes of the pass commit are the truth where a record and the spec disagree.

### Reuse

The two deviation records under this build's `build/` folder, and `tools/govkit/steps/kickoff_facts_moved.py`.
