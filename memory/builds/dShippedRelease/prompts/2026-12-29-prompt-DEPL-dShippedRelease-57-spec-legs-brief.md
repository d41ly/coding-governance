**Serves:** journal DEPL-dShippedRelease-57
**Caused-by:** DEPL-dShippedRelease-54

# Brief: eighteen unbuilt specs' leg lines gain the run-gates adopter's own suite

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. `DEPL-dShippedRelease-54` widened the guard of the gate leg `run-gates adopter e2e` on the run's branch at `8cf8c9e06e` to a folder eighteen unbuilt specs write, and `--dispatch` refuses each such unit until its spec's leg line holds it.

## The brief

### Goal

Revise each spec listed under Items in place, as one rev bump with one revision-log line each, so `python tools/check-spec-tokens.py --spec <that spec>` prints no hit for it on this branch. No design changes here.

### Items

The spec your handoff names is one of this batch. Revise every spec of the batch, and no other: the handoff's one unit id is the batch's name, not its bound.

1. Add `run-gates adopter e2e` to the leg line under each spec's Gates heading, spelled so. Every hit is a `[guards]` one: a path of Files touched trips the leg's guard and the line does not hold the leg.
2. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, every criterion, and every clause token a carried clause quotes, byte-identical.
3. Each status header keeps its status and every other cell: bump `rev-<n>` alone and set the date to 2026-12-29. Add one line at the end of the revision log, in the log's form: `- rev-<n> · 2026-12-29 · §7 · the leg line gains run-gates adopter e2e, whose guard Files touched trips since DEPL-dShippedRelease-54 widened it, as the spec-token checker named it at 172e7bb6d8, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-57-spec-legs-brief; nothing else moved.`
4. Where the checker names another hit for a spec of the batch once the leg line is right, fix it as it says and name it in your return.
5. The batch, 18 specs (DERIVED from the checker over the unbuilt specs at `172e7bb6d8`). Hand it on as this one list and not as a population of its own:

- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-19.md`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-22.md`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-26.md`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-57.md`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-74.md`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-78.md`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-87.md`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-88.md`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-89.md`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-106.md`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-120.md`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-122.md`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-126.md`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-127.md`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-128.md`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-138.md`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-140.md`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-144.md`

### Acceptance

- `python tools/check-spec-tokens.py --spec` over the whole batch, in one call, prints no hit.
- `--run-checks` over the batch exits 0, or each hit it prints stood before your edit and is named.

### Gates

The two calls of `tools/check-spec-tokens.py` named under Acceptance. Run no bar, no gate leg and no suite.

### Non-goals

No spec outside the batch, no code, no index render, no commit.

### Limitations

- Write a Python edit to a scratch file and run the file. Never `git stash`.
