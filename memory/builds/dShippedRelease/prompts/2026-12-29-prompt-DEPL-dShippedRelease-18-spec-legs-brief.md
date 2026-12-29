**Serves:** journal DEPL-dShippedRelease-18
**Caused-by:** DEPL-dShippedRelease-29

# Brief: eleven unbuilt specs' leg lines gain the leg whose guard the update's report widened

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. `DEPL-dShippedRelease-29` widened the guards of the gate legs `playbook render selftest` and `kit walk selftest` on the run's branch at `2b18a43289`, and they now name files eleven unbuilt specs write, and `--dispatch` refuses each such unit until its spec's leg line holds it.

## The brief

### Goal

Revise each spec listed under Items in place, as one rev bump with one revision-log line each, so `python tools/check-spec-tokens.py --spec <that spec>` prints no hit for it on this branch. No design changes here.

### Items

The spec your handoff names is one of this batch. Revise every spec of the batch, and no other: the handoff's one unit id is the batch's name, not its bound.

1. Add the leg named beside each spec under item 5 to the leg line under its Gates heading, spelled so. Every hit is a `[guards]` one: a path of Files touched trips the leg's guard and the line does not hold the leg.
2. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, every criterion, and every clause token a carried clause quotes, byte-identical.
3. Each status header keeps its status and every other cell: bump `rev-<n>` alone and set the date to 2026-12-29. Add one line at the end of the revision log, in the log's form: `- rev-<n> · 2026-12-29 · §7 · the leg line gains <the leg>, whose guard Files touched trips since DEPL-dShippedRelease-29's report, as the spec-token checker named it at 8b9ddfbb7b, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-18-spec-legs-brief; nothing else moved.`
4. Where the checker names another hit for a spec of the batch once the leg line is right, fix it as it says and name it in your return.
5. The batch, 11 specs (DERIVED from the checker over the twenty-seven unbuilt specs at `8b9ddfbb7b`):

- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-8.md` · `playbook render selftest`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-18.md` · `playbook render selftest`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-24.md` · `playbook render selftest`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-26.md` · `playbook render selftest`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-78.md` · `kit walk selftest`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-122.md` · `playbook render selftest`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-125.md` · `playbook render selftest`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-126.md` · `playbook render selftest`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-138.md` · `playbook render selftest`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-144.md` · `playbook render selftest`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-145.md` · `playbook render selftest`

### Acceptance

- `python tools/check-spec-tokens.py --spec` over the whole batch, in one call, prints no hit.
- `--run-checks` over the batch exits 0, or each hit it prints stood before your edit and is named.

### Gates

The two calls of `tools/check-spec-tokens.py` named under Acceptance. Run no bar, no gate leg and no suite.

### Non-goals

No spec outside the batch, no code, no index render, no commit.

### Limitations

- Write a Python edit to a scratch file and run the file. Never `git stash`.
