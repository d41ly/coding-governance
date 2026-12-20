**Serves:** journal TOOL-dWellOiledMachine-981
**Caused-by:** TOOL-dWellOiledMachine-30

# Brief: unit 30's reconcile repair — an experiment act is held to its own table, not the stage's fan and level

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 30 was CLOSED at `36865137c`. Its builder handed back one tension it built past. The main loop then
confirmed it by reading the code at `d7fdde281`.

`tools/runtime/act_binding.py#run_reconcile` runs `check_shape_agents` on every shaped act, an experiment act
included, and only then runs `check_experiment_agents`. `check_shape_agents` holds:

- every agent's `effort` to the stage level `E` its role's stage declares;
- each role's agent count to the sum of the stage `fan`.

An experiment act's agents run at `<level>` from their label `<variant>.<level>#<n>`, and their count is the
reruns owed, not the stage fan. So the act that spec 30's own §4 worked example describes reconciles `void`
under `roles.shape-enforce = refuse`. That act has `fan = 4` and starts six runs, `base.medium#1` to `#3` and
`house-index.medium#1` to `#3`. An experiment run at more than one level is voided the same way. The fault fails
closed, so it does no damage, but the experiment act is unusable under `refuse`.

Unit 30 is CLOSED, so the repair is this new unit, TOOL-dWellOiledMachine-981, adopted as a discovery (M10).

### Items

1. Write a micro-spec for unit 981 at order 34, at the tier the kickoff engine assigns to a change in
   reconcile behaviour. For an act whose named call's `shape-parts` carry `experiment`, the reconcile judges
   each agent's effort and the count of runs by the experiment table, through `check_experiment_agents`, and not
   by `check_shape_agents`'s `efforts` and `fan` compares. Every other shaped act is reconciled exactly as now.
2. Decide whether `check_shape_agents` should still judge an experiment act's `roles`, and whether the table's
   `fan` should bound concurrently started runs. Each is a fork (M3) unless the code or records decide it.
3. Make the acceptance criteria direct probes:
   - A new plant on `python tools/runtime/shape.py --fixture`, or on `act_binding.py --fixture`, reconciles
     the spec-30 worked example clean under `refuse`: six agents at `medium` against `fan = 4`, with a stage
     level other than `medium`.
   - The same plant with one agent at another level still voids, naming `experiment`.
   - Every existing plant of both fixtures still passes.
4. Files touched: `tools/runtime/act_binding.py`, the fixture that carries the new plant, and
   `memory/map/generated/symbols.json` if a symbol moves.

### Acceptance

Spec 981 is written with status SPECCED. `python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it, and it carries the
`**Derived:**` line its siblings 979 and 980 carry.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No edit to unit 30's or unit 19's CLOSED spec.
- No change to how a non-experiment act reconciles.
- No change to the experiment table's keys or the label grammar.

### Limitations

Write only spec 981 under `memory/builds/dWellOiledMachine/spec/`. Its status reads SPECCED until the driver
dispatches it.

### Reuse

The seams are `tools/runtime/act_binding.py#run_reconcile`, `#check_shape_agents` and `#check_experiment_agents`.
Spec 30's §4 worked example is the case the new plant reproduces.
