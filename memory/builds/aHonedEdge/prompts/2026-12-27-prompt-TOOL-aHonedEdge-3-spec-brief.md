# Spec brief — TOOL-aHonedEdge-3: the improvement unit

**Serves:** research TOOL-aHonedEdge-3
**Caused-by:** TOOL-aHonedEdge-3

## What it is

The step that puts units 1 and 2 to work: at the end of a build that asks for it, one improver looks once at the
picked files, and only what `prove.py` proves reaches the branch, landing with that build.

## The owner's rule for gates

2026-12-27, verbatim: "batch gate changes but my approval is only required when explicitly opted-in 0 - gov builds are
_always_ unattended." So a proven gate change lands with no owner turn unless the project has opted in to one. This
replaces the methodology's line that a gate goes to the owner in every case; `help/improve.md` states the rule in
force, and the closed record stays as it is.

## What it has to do

1. **Two policy keys**, in the catalogue with their readers and defaults, each with its summary and usage:
   - `improve.close`: `off`, `opt-in`, `every`. Default `opt-in`: a build asks by a dated `improve:` key in its README,
     read at the run's base, as `spec-audit:` is.
   - `improve.gates`: `auto`, `owner`. Default `auto`. The shape is `patch.ratify`'s.
   No run writes a value into `.governance/policy.toml`.
2. **Owed or not.** A command answers, for a slug, `not owed`, `owed` or `done`, from the policy, the README and the
   record. The driver asks it before it takes a closing review of the build, through an optional conf key in the way
   `SPEC_TOKENS_CLI` is one: blank means the kit is not adopted and nothing changes. While it answers `owed`, the
   closing review is refused, and the refusal names the next command.
3. **Opening.** Another command runs `measure.py` over the build's range, writes the pick into the record, and prints
   what the main loop needs: the `--rescope --act add` line, the new unit's micro-spec and the improver's task. A build
   that touched no provable code gets a record that says so, and no agent.
4. **The improver** is `gov-builder` in a scratch clone, one session, at most 45 minutes and eight commits, shown the
   picked files whole with their measurements. The task text is the trial design's common text with arm M's insert,
   changed only where this build changed a rule.
5. **Settling.** A third command grades each commit of the clone with `prove.py`, puts the kept ones together in two
   batches, ordinary and gate, grades each batch once more as a whole, and applies them to the branch. The gate batch
   is a unit and a commit of its own, so it can be reverted alone. Under `improve.gates: owner` the gate batch is not
   applied: its patch stays in the build's folder and one ask names it.
6. **The record**, one per build: the pick, each commit with its verdict and reason, kept and dropped alike, the
   agent's time and tokens, and what is owed. A dropped change keeps its measurements.
7. **Stops.** An improver that returns nothing, a limit passed, or a batch that fails its second grading ends the
   step with a record that says so. The build then closes as it would have. An improvement never blocks a landing.

## Limits

- No edit to `tools/loop/loop.toml`, to a chain build's spec, or to a role definition.
- The unit's commits follow the pass rules of `memory/guides/BUILD-METHOD.md` M6 as they stand.
- One ask, filed in this build's `BACKLOG.md`, names what each unbuilt part of dClosedLoop will take over: the
  executor of dScopedBuild running the proof as the unit's acceptance, the readings and the ask filing of
  dTendedCadence, the ledger and the lens of dCalibratedLens.

## Acceptance to spec

On a fixture build: a build with no key closes as before, byte for byte in the driver's output; with the key, the
closing review is refused until the record exists; a proven ordinary change and a proven gate change land as two
commits; under `owner` the gate change is absent from the branch and named in an ask; an improver that returns
nothing leaves a record and no refusal.
