# Brief — aKeenWhetstone: a continuous improvement methodology for gov, and its plans tested against each other

**Serves:** research PLAY-aKeenWhetstone-1 PLAY-aKeenWhetstone-2
**Caused-by:** PLAY-aKeenWhetstone-1

## The prompt

> The purpose of this build is to lay foundation for a significant expansion of the Gov project: continuous improvement methodology. The idea behind it is that every time code is touched, existing or new, it's reviewed for potential improvements to result in better code - more compact, more efficient, fasted. If points or improvement are found, they are tested and implemented without the need of owner interaction. Your task here is to gather as much information about continuous improvement as possible, structure it in a single, comprehensive methodology, and try for implementation methods into the Gov with consideration to the dClosedLoop rework. How could a continuous improvement process work alongside the standard Gov purpose? What would make it fast and efficient? Produce several plans and test them against each other for me to evaluate the results - do not implement the process itself yet.

## Placement

request: fedd6116e74e
placed-utc: 2026-12-26T00:42:25Z
disposition: new
build: aKeenWhetstone
playbook: none
reason: The prompt opens a build of its own: research, one methodology and several plans tested against each other, with the process not implemented. No live or closed build holds that work, and the named chain builds are context it considers.
evidence: memory/builds/aKeenWhetstone/prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-1-brief.md:8-8; memory/builds/aKeenWhetstone/README.md:35-37; tools/loop/scenarios.toml@b1d4f7a4:11-17; tools/loop/scenarios.toml@b1d4f7a4:42-48
observations: 0
placer: agent
scenarios: scenario.feature+scenario.design-only
facts: design-only=true; entry=feature
check: pass

## The brief

### Goal
One methodology record for continuous improvement of code an agent touches, and several plans for running it inside gov, scored against each other on gov's own history and code so the owner can choose one. The process itself is not built.

### Items
1. Gather as much information about continuous improvement as possible: the general discipline, its software forms, automated and agent-run forms, and what gov already holds [planned PLAY-aKeenWhetstone-1]
2. Structure it in a single, comprehensive methodology that covers finding, testing and applying an improvement with no owner turn [planned PLAY-aKeenWhetstone-1]
3. Work out how the process runs alongside gov's standard purpose, with the dClosedLoop rework considered [planned PLAY-aKeenWhetstone-2]
4. Work out what makes the process fast and efficient [planned PLAY-aKeenWhetstone-1 PLAY-aKeenWhetstone-2]
5. Produce several plans and test them against each other, the results laid out for the owner to evaluate [planned PLAY-aKeenWhetstone-2]

### Acceptance
- One methodology record exists; every external claim in it links its source, and every claim about gov names a path, a record id or an instrument.
- At least three plans that differ in mechanism are each stated with a trigger, an actor, a proof, a landing route, a cost bound and the dClosedLoop builds they lean on.
- Each plan's losing condition is recorded before its test runs, and one results table scores every plan on the same history window and the same sample of real files, from instruments kept in this build's folder that re-run to the same figures.
- `git diff --stat` from the run's base names nothing outside this build's folder and the generated indexes.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` at the push boundary; memory hygiene over this build's records.

### Non-goals
- Implementing any part of the improvement process: no kit, hook, gate leg, role, policy key, charter line or cadence row.
- Landing any improvement the trial finds in real code.
- Changing the status, scope or spec of any dClosedLoop chain build.

### Limitations
- The trial runs on node a's hardware, and its timings are that node's.
- No held self-test suite runs without the owner's typed opt-in, so an oracle that lives in one is used as a slice or not at all.
- The Maintain and Review builds of the chain are specced and not built, so a plan that leans on them is costed from their specs.

### Reuse
The Maintain cadence of build dTendedCadence, the value ledger and Loop Review of build dCalibratedLens, `tools/runtime/cadence.py`, the lens catalogue `tools/workflows/lenses.toml`, the pass legs and the fix pass are the seams the plans extend; whether each fits is unit 2's question. No prior record holds a code-improvement process: the recall query below returned Maintain's design rounds (`memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-design-rounds.md`) and its research record, whose fixes are bookkeeping. Recall terms: maintain improvement refactor boy-scout left-shift ratchet discoveries-adopted expansion simplify debt efficiency touched-code autonomy.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
