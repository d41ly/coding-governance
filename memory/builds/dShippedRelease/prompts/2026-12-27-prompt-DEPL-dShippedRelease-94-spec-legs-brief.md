**Serves:** journal DEPL-dShippedRelease-94
**Caused-by:** DEPL-dShippedRelease-15

# Brief: the leg lines of the unbuilt specs gain the legs the integrations kit brought

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. `DEPL-dShippedRelease-15` landed two gate legs on the run's branch at `9962c8cfbe`, whose guards name files many unbuilt specs write, and `--dispatch` refuses each such unit until its spec's leg line holds them.

## The brief

### Goal

Revise each spec listed under Items in place, as one rev bump with one revision-log line each, so `python tools/check-spec-tokens.py --spec <that spec>` prints no hit for it on this branch. No design changes here.

### Items

The spec your handoff names is one of this batch. Revise every spec of the batch, and no other: the handoff's one unit id is the batch's name, not its bound.

1. Add to the leg line under each spec's Gates heading the legs listed for it below, spelled so. Every hit is a `[guards]` one: a path of Files touched trips the leg's guard and the line does not hold the leg. A script of your own over the batch is the right tool. Read three of the results by eye.
2. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, every criterion, and every clause token a carried clause quotes, byte-identical.
3. Each status header keeps its status and every other cell: bump `rev-<n>` alone and set the date to 2026-12-27. Add one line at the end of the revision log, in the log's form: `- rev-<n> · 2026-12-27 · §7 · the leg line gains <legs>, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.`
4. Where the checker names another hit for a spec of the batch once the leg line is right, fix it as it says and name it in your return.
5. The batch, 65 specs (DERIVED from the checker over the ninety-four unbuilt specs at `25a6a4b691`), each `memory/builds/dShippedRelease/spec/*-spec-DEPL-dShippedRelease-<n>.md`:

- spec 3: `integrations release`
- spec 5: `integrations release`
- spec 6: `integrations adapters` · `integrations release`
- spec 7: `integrations release`
- spec 8: `integrations adapters` · `integrations release`
- spec 16: `integrations release`
- spec 17: `integrations release`
- spec 19: `integrations adapters` · `integrations release`
- spec 22: `integrations adapters` · `integrations release`
- spec 26: `integrations adapters` · `integrations release`
- spec 27: `integrations release`
- spec 30: `integrations adapters` · `integrations release`
- spec 52: `integrations release`
- spec 54: `integrations adapters` · `integrations release`
- spec 55: `integrations adapters` · `integrations release`
- spec 57: `integrations adapters` · `integrations release`
- spec 60: `integrations release`
- spec 64: `govkit selftest`
- spec 73: `integrations release`
- spec 74: `integrations adapters` · `integrations release`
- spec 77: `integrations adapters` · `integrations release`
- spec 78: `integrations adapters` · `integrations release`
- spec 79: `integrations release`
- spec 80: `integrations release`
- spec 83: `integrations release`
- spec 84: `integrations release`
- spec 85: `integrations release`
- spec 86: `integrations adapters` · `integrations release`
- spec 87: `integrations adapters` · `integrations release`
- spec 88: `integrations adapters` · `integrations release`
- spec 89: `integrations adapters` · `integrations release`
- spec 90: `integrations release`
- spec 91: `integrations adapters` · `integrations release`
- spec 94: `integrations release`
- spec 95: `integrations release`
- spec 105: `integrations adapters` · `integrations release`
- spec 106: `integrations adapters` · `integrations release`
- spec 108: `integrations release`
- spec 109: `integrations release`
- spec 110: `integrations release`
- spec 112: `integrations release`
- spec 113: `integrations release`
- spec 114: `integrations release`
- spec 115: `integrations release`
- spec 116: `integrations release`
- spec 117: `integrations release`
- spec 118: `integrations release`
- spec 120: `integrations adapters` · `integrations release`
- spec 122: `integrations adapters` · `integrations release`
- spec 123: `integrations release`
- spec 124: `integrations adapters` · `integrations release`
- spec 125: `integrations adapters` · `integrations release`
- spec 126: `integrations adapters` · `integrations release`
- spec 127: `integrations adapters` · `integrations release`
- spec 128: `integrations adapters` · `integrations release`
- spec 130: `integrations release`
- spec 131: `integrations release`
- spec 133: `integrations release`
- spec 134: `integrations adapters` · `integrations release`
- spec 135: `integrations release`
- spec 136: `integrations release`
- spec 138: `integrations adapters` · `integrations release`
- spec 140: `integrations adapters` · `integrations release`
- spec 142: `integrations release`
- spec 144: `integrations adapters` · `integrations release`

### Acceptance

- `python tools/check-spec-tokens.py --spec` over the whole batch, in one call, prints no hit.
- `--run-checks` over the batch exits 0, or each hit it prints stood before your edit and is named.

### Gates

The two calls of `tools/check-spec-tokens.py` named under Acceptance. Run no bar, no gate leg and no suite.

### Non-goals

No spec outside the batch, no code, no index render, no commit.

### Limitations

- Write a Python edit to a scratch file and run the file. Never `git stash`.
