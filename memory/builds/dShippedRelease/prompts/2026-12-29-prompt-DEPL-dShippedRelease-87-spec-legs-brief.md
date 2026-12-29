**Serves:** journal DEPL-dShippedRelease-87
**Caused-by:** DEPL-dShippedRelease-26

# Brief: two unbuilt specs' leg lines gain the leg of the emitted CI's own cases

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. `DEPL-dShippedRelease-26` widened the guard of the gate leg `emitted ci self-test` on the run's branch at `6b3baefea3` to a file two unbuilt specs write, and `--dispatch` refuses each such unit until its spec's leg line holds it.

## The brief

### Goal

Revise each spec listed under Items in place, as one rev bump with one revision-log line each, so `python tools/check-spec-tokens.py --spec <that spec>` prints no hit for it on this branch. No design changes here.

### Items

Revise every spec of the batch, and no other: the handoff's one unit id is the batch's name, not its bound.

1. Add `emitted ci self-test` to the leg line under each spec's Gates heading, spelled so. Every hit is a `[guards]` one: a path of Files touched trips the leg's guard and the line does not hold the leg.
2. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, every criterion, and every clause token a carried clause quotes, byte-identical.
3. Each status header keeps its status and every other cell: bump `rev-<n>` alone and set the date to 2026-12-29. Add one line at the end of the revision log, in the log's form: `- rev-<n> · 2026-12-29 · §7 · the leg line gains emitted ci self-test, whose guard Files touched trips since DEPL-dShippedRelease-26 widened it, as the spec-token checker named it at 86d666a40e, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-87-spec-legs-brief; nothing else moved.`
4. Where the checker names another hit for a spec of the batch once the leg line is right, fix it as it says and name it in your return.
5. The batch, 2 specs (DERIVED from the checker over the unbuilt specs at `86d666a40e`):

- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-19.md`
- `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-22.md`

The unit your handoff names, DEPL-dShippedRelease-87, is not one of them: it is the next unit the checker holds back. Its spec stays as it is.

### Acceptance

- `python tools/check-spec-tokens.py --spec` over the whole batch, in one call, prints no hit.
- `--run-checks` over the batch exits 0, or each hit it prints stood before your edit and is named.

### Gates

The two calls of `tools/check-spec-tokens.py` named under Acceptance. Run no bar, no gate leg and no suite.

### Non-goals

No spec outside the batch, no code, no index render, no commit.

### Limitations

- Write a Python edit to a scratch file and run the file. Never `git stash`.
