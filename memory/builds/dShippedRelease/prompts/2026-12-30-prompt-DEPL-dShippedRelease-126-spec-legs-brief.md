**Serves:** journal DEPL-dShippedRelease-126
**Caused-by:** DEPL-dShippedRelease-22

# Brief: one unbuilt spec gains a leg, and four built ones lose a sentence that is no longer true

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. `DEPL-dShippedRelease-22` landed the gate leg `tracker mirror selftest` on the run's branch at `e3585c4f3e`, whose guard names a file one unbuilt spec writes, and `--dispatch` refuses each unit while a live spec's leg line lacks it. The passes of units 88, 89, 120 and their folds left four sentences in sibling specs that the code has since answered.

## The brief

### Goal

Revise each of the five specs under Items in place, as one rev bump with one revision-log line each, so that each says what the code at this branch's HEAD does. No design changes here.

### Items

Revise these five specs, and no other: the handoff's one unit id is the batch's name, and the spec of DEPL-dShippedRelease-126 stays as it is.

1. `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-78.md`: add `tracker mirror selftest` to the leg line under its Gates heading, spelled so. The hit is a `[guards]` one.
2. `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-87.md`: its section 3 non-goal and its hands-off edge to DEPL-dShippedRelease-88 say that unit takes out the outcome row `ci-rendered`. That unit kept it, by its deviation record 1233: an `update` whose render exits 0 over a missing file is refused by that row alone. Say that the row stands and who looked at it.
3. `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-88.md`: the third Evidence bullet of section 4 says the `seed-and-stop` row of `tools/memory-tree/kit.toml` carries no `must_exist`. It carries one, by deviation record 1252. And its hands-off edge to DEPL-dShippedRelease-120 says that unit supersedes S1's row, which stood already when that unit was built.
4. `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-89.md`: the first non-goal of section 3 says no clause of this build names the gate it describes. `check_outcome_probes` of `tools/govkit/matrix.py` is that gate, by deviation record 1252.
5. `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-120.md`: section 2 S2 says `outcome_accepted` refuses the exit under `apply`. `apply` reads the matched row's `ok` itself in its CONFIGURE step, and `outcome_accepted` is what `update` and `mint` call. The outcome S2 states is right.
6. Read the code each sentence speaks of before you change it, and where it says something else than this brief, follow the code and say so in your return.
7. Leave every status word, every criterion, every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, every generated region, and every token a hands-off bullet names that a sibling's spec is checked for, byte-identical: the checker reds a token one side drops. Set each header's date to 2026-12-30 and bump `rev-<n>` alone. Each log line names what moved and this brief by its file stem.

### Acceptance

- `python tools/check-spec-tokens.py --spec` over the five specs, in one call, prints no hit.
- `--run-checks` over the five exits 0, or each hit it prints stood before your edit and is named.

### Gates

The two calls of `tools/check-spec-tokens.py` named under Acceptance. Run no bar, no gate leg and no suite.

### Non-goals

No spec outside the batch, no code, no index render, no commit.

### Limitations

- Write a Python edit to a scratch file and run the file. Never `git stash`.
