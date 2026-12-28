# Spec brief — TOOL-aHonedEdge-3: the improvement unit

**Serves:** research TOOL-aHonedEdge-3
**Caused-by:** TOOL-aHonedEdge-3

## What it is

The step that puts units 1 and 2 to work: at the end of a build that asks for it, one improver looks once at the
picked files, and only what `prove.py` proves reaches the branch, landing with that build.

The seams are in the scout record
`memory/builds/aHonedEdge/build/2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md`: read it whole before the design.

## The owner's rule for gates

2026-12-27, verbatim: "batch gate changes but my approval is only required when explicitly opted-in 0 - gov builds are
_always_ unattended." So a proven gate change lands with no owner turn unless the project has opted in to one. This
replaces the methodology's line that a gate goes to the owner in every case; `help/improve.md` states the rule in
force, and the closed record stays as it is.

## What it has to do

1. **Two policy keys**, in the catalogue with their readers and defaults, each with its summary and usage:
   - `improve.close`: `off`, `opt-in`, `every`. Default `opt-in`: a build asks by a dated `improve:` key in its README,
     read at the run's base, as `spec-audit:` is. A run that writes its own README may carry the key only where the
     prompt record quotes the owner asking for it, the rule check 89 holds `spec-audit:` to.
   - `improve.gates`: `auto`, `owner`. Default `auto`. The shape is `patch.ratify`'s.
   No run writes a value into `.governance/policy.toml`.
2. **Owed or not.** A command answers, for a slug, `not owed`, `owed` or `done`, from the policy, the README and the
   record. The driver asks it in `verb_review`, only where the subject is the build's slug and before the round draws on
   any budget. It finds the kit through `resolve_kit_dir`, as `run_loop_verb` finds the loop kit, and passes its own
   derived base. No kit there means nothing is said and nothing changes. While the answer is `owed`, the closing review
   is refused, and the refusal names the next command. No new conf key: `tools/policy/policy.py#check_legacy_homes` refuses one.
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
- The unit's commits follow the pass rules of `doc.build-method#m6-passes-commits-parallelism` as they stand.
- One ask, filed in this build's `BACKLOG.md`, names what each unbuilt part of dClosedLoop will take over: the
  executor of dScopedBuild running the proof as the unit's acceptance, the readings and the ask filing of
  dTendedCadence, the ledger and the lens of dCalibratedLens.

## Acceptance to spec

On a fixture build: a build with no key closes as before, byte for byte in the driver's output; with the key, the
closing review is refused until the record exists; a proven ordinary change and a proven gate change land as two
commits; under `owner` the gate change is absent from the branch and named in an ask; an improver that returns
nothing leaves a record and no refusal.

## What unit 1 settled, added 2026-12-27

- `measure_commit(repo, commit, work, limit, timed, bench)` of `tools/improve/prove.py` returns the object `--json`
  prints. Commits that share a parent can share one bench, so an improver's commits, each cut from the clone's one
  starting commit, are graded over one bench and one set of old readings.
- Grading is the long part. Arm T's one commit took 46 minutes here (PINNED, in unit 1's acceptance ledger). The
  settling command keeps each verdict as it is made, so a stopped run goes on, and it runs in the background.
- By unit 1's rule each file a leg names is a gate file. In this repository nearly every picked file is one, so the
  gate batch is the common case here and not the exception.
- `check_judging_file(path)` says which files an improver may never touch. The improver's task names that rule.

## What unit 2 settled, added 2026-12-27

- `measure_range(repo, base, head, order, work, budget)` and `render_table(found)` of `tools/improve/measure.py` stand
  at `20de7da222`. A refusal raises `prove.Refused`.
- The self-test's leg has a ceiling of 600 s (PINNED), which this build set in `tools/govkit/registry.toml` before the suite had
  its later parts. Unit 2 read about 1107 s for the parts by direct calls on the loaded node (PINNED, its budget row).
  This unit adds parts again, so it sets the ceiling once more, from what the parts take, in the registry row and in the
  leg manifest its generator writes. The figure is this build's own and has not landed, so no owner ceiling moves.
- Keep the planted builds cheap: the stand-in for `measure_commit` is the default, and one case uses the shipped one.
