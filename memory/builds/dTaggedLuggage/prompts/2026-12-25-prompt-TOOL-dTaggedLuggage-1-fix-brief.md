# Brief — dTaggedLuggage: one fix pass after round 1 of the closing review

**Serves:** research TOOL-dTaggedLuggage-1
**Caused-by:** TOOL-dTaggedLuggage-1

## The prompt

> make the writer and the check agree through one mechanism […] Done means: a build holding a written role-metrics file passes memory hygiene, a dated markdown record with no Serves line still fails it, the new test was seen failing on the old code, and the merge bar is green apart from reds main already has.

Those are the words of the session that started this one. The closing review found no blocker and no high item, and two
medium items, both missing test cases over code that is correct. The owner ruled on 2026-12-22 that a finding below a
blocker is a fix pass with a record and no spec (TOOL-aCountedHours-17).

## The brief

### Goal

The render self-test fails when either per-build writer loses its binding lines. Close items M1 and M2 of
`memory/builds/dTaggedLuggage/reviews/2026-12-25-review-TOOL-dTaggedLuggage-1-diff-review-round1.md`.

### Items

1. **M2.** `check_metrics_file_arm` in `tools/roles/render_agents.py` gains the cases `causeless`, `body-binding` and
   `serveless`, with the before and after bytes item M2 spells. Its docstring names all three, and says which states
   the table holds in place of the claim that it holds each one.
2. **M1.** The same arm, or one beside it, calls `handoff.write_agent_ledger` over four ledgers and compares whole bytes
   spelled in the arm: a new one, one whose build has gained a unit, one with a Serves line and no cause line, and one
   with no Serves line.

### Acceptance

- Every case passes on the writers as they stand.
- Each of these breaks, staged in memory over `tools/roles/handoff.py`, reds the case written for it: the cause insertion
  suppressed where a Serves line exists; the whole text handed to `set_binding_lines` by the metrics writer; a cause line
  inserted whenever the Serves line is absent; `text = old` in the ledger writer; an empty string for its new head; and
  the `# ` prefix forced inside `set_binding_lines`.

### Gates

`lexicon naming predicates` · `codebase-map coverage + freshness`. The main loop runs `roles render selftest` after it.

### Non-goals

- Any change to `tools/roles/handoff.py`, the adopter suite, the pages or check 21.

### Limitations

- The arm is called in process; the self-test, any held suite and the bar are not the builder's to run. The build merges
  nothing and pushes nothing.

### Reuse

- The case table and the scratch build of `check_metrics_file_arm`, and AC3's fixture in the unit's spec for the ledger.
- Recall terms used: check_metrics_file_arm write_agent_ledger set_binding_lines render selftest arm Serves Caused-by.

## Drawn from the session

> I loaded handoff.py in memory with four breaks and ran check_metrics_file_arm plus my own ledger writes.
— agent, a skeptic of the closing review, 2026-12-25

## Owner confirmation

Asked: nothing was asked of the owner in this session.
Answer: none from the owner here; the ruling above settles the route.
