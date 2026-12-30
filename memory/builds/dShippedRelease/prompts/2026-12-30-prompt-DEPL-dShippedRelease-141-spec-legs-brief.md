**Serves:** journal DEPL-dShippedRelease-141
**Caused-by:** DEPL-dShippedRelease-125

# Brief: two built specs name the cases and the arguments the code has

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The folds of units 78 and 125 found sentences no deviation record names, which the code at this branch's HEAD answers otherwise, and left them for a brief of their own. Both specs are built and closed.

## The brief

### Goal

Revise each of the two specs under Items in place, as one rev bump with one revision-log line each, so that each says what the code at this branch's HEAD does. No design changes here, and no criterion is weakened: where a named case does not exist, name the one that observes the same thing, and where none does, say so in words.

### Items

Revise these two specs, and no other: the handoff's one unit id is the batch's name, and the spec of DEPL-dShippedRelease-141 stays as it is.

1. `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-78.md`: AC22 names a case `helper-spawned`, AC48 a case `tagless-clone` and AC57 a case `conclusions`; no program holds them. Its acceptance ledger names `credential` and `tagged-clone` for the first two, and for AC57 a table of `tools/integrations/ci_import.py` and that program's `cases` leg. Read each program's case table, and name what observes each criterion now. Section 4's Files touched omits `tools/govkit/matrix.py`, which the pass changed.
2. `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-125.md`: S36 and the Inventory name a flag `--from` of `--lease released`, and the driver takes the epoch as a plain argument. The `New arm:` line on `tools/check-spec-tokens.test.sh` says no floor moves, and the pass raised it. Section 4 says the spec is written under the size ceiling, which it is not. AC36 asks for a row in `tools/template-size-highwater.txt` that was taken out again after the pass, since the spec-token checker reds the row of a terminal spec: say what holds now and why.
3. Read the code each sentence speaks of before you change it, and where it says something else than this brief, follow the code and say so in your return.
4. Leave every status word, every label and number, every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, every generated region, and every token a hands-off bullet names that a sibling's spec is checked for, byte-identical: the checker reds a token one side drops. A reference by section or rule number that you remove leaves a stale row in `memory/project/positional-refs.txt`: name it in your return. Set each header's date to 2026-12-30 and bump `rev-<n>` alone. Each log line names what moved and this brief by its file stem.

### Acceptance

- `python tools/check-spec-tokens.py --spec` over the two specs, in one call, prints no hit.
- `--run-checks` over the two exits 0, or each hit it prints stood before your edit and is named.

### Gates

The two calls of `tools/check-spec-tokens.py` named under Acceptance. Run no bar, no gate leg and no suite.

### Non-goals

No spec outside the batch, no code, no index render, no commit.

### Limitations

- Write a Python edit to a scratch file and run the file. Never `git stash`.
