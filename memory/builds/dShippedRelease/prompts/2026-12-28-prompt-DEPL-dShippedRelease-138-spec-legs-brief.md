**Serves:** journal DEPL-dShippedRelease-138
**Caused-by:** TOOL-dIndexedDesign-16

# Brief: three unbuilt specs' leg lines gain a leg whose guard main widened

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. Main at `f995d2c6ff` was merged into the run's branch at `542900c015`, and in it the guard of the gate leg `runtime selftest` holds `tools/unattended/SKILL.template.md`, which three unbuilt specs write. `--dispatch` refuses each such unit until its spec's leg line holds the leg.

## The brief

### Goal

Revise each spec listed under Items in place, as one rev bump with one revision-log line each, so `python tools/check-spec-tokens.py --spec <that spec>` prints no hit for it on this branch. No design changes here.

### Items

The spec your handoff names is one of this batch. Revise every spec of the batch, and no other: the handoff's one unit id is the batch's name, not its bound.

1. Add `runtime selftest` to the leg line under each spec's Gates heading, spelled so. Every hit is a `[guards]` one: a path of Files touched trips the leg's guard and the line does not hold the leg.
2. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, every criterion, and every clause token a carried clause quotes, byte-identical.
3. Each status header keeps its status and every other cell: bump `rev-<n>` alone and set the date to 2026-12-28. Add one line at the end of the revision log, in the log's form: `- rev-<n> · 2026-12-28 · §7 · the leg line gains runtime selftest, whose guard Files touched trips since the merge of main, as the spec-token checker named it at 2231daf887, by the brief 2026-12-28-prompt-DEPL-dShippedRelease-138-spec-legs-brief; nothing else moved.`
4. Where the checker names another hit for a spec of the batch once the leg line is right, fix it as it says and name it in your return.
5. The batch, 3 specs (DERIVED from the checker over the sixty-eight unbuilt specs at `2231daf887`):

- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-106.md`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-125.md`
- `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-138.md`

### Acceptance

- `python tools/check-spec-tokens.py --spec` over the whole batch, in one call, prints no hit.
- `--run-checks` over the batch exits 0, or each hit it prints stood before your edit and is named.

### Gates

The two calls of `tools/check-spec-tokens.py` named under Acceptance. Run no bar, no gate leg and no suite.

### Non-goals

No spec outside the batch, no code, no index render, no commit.

### Limitations

- Write a Python edit to a scratch file and run the file. Never `git stash`.
