**Serves:** journal DEPL-dShippedRelease-138
**Caused-by:** DEPL-dShippedRelease-140

# Brief: one unbuilt spec names the file its cases live in, and two built ones say what the code does

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The passes of units 89, 140 and 145 left sentences in three specs that the code at this branch's HEAD has since answered. One of the three is still to build.

## The brief

### Goal

Revise each of the three specs under Items in place, as one rev bump with one revision-log line each, so that each says what the code at this branch's HEAD does. The first is still to build, and its revision must leave it buildable; no other design changes here.

### Items

Revise these three specs, and no other.

1. `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-138.md`, not built yet: AC18, AC19 and their `New arm:` lines spell the cases of `mint` on `tools/integrations/ci/ci_emit.py`. The home of every such case is `MINT_CASES` of `tools/govkit/matrix.py`, by `--case <name>`, since DEPL-dShippedRelease-140, which left `mint-no-descriptor` and `mint-memory-tree-stop` to this unit. Respell each command, and its Files touched, edges and leg line where they follow from it. Every other command of the spec that names a `mint-` case follows too.
2. `memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-87.md`: S2 and AC2 say an unmarked workflow with no `[ci]` table exits 3. The code exits 4, by the row `ci-file-not-ours` that DEPL-dShippedRelease-89 added. Read `tools/integrations/ci/ci_emit.py` for which state takes which exit before you change a word.
3. `memory/builds/dShippedRelease/spec/2026-11-01-spec-DEPL-dShippedRelease-140.md`: S1 leaves `mint-regenerate-kits` out of the run with no argument, which its fold took from deviation record 1276. DEPL-dShippedRelease-145 reversed that in the same file: `MINT_HELD` and its two printed lines are gone, and a run with no argument takes every case. Say so in S1 and wherever the spec follows it, name the unit that reversed it, and leave the record's stem on the log line that folded it.
4. Read the code each sentence speaks of before you change it, and where it says something else than this brief, follow the code and say so in your return.
5. Leave every status word, every label and number, every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, every generated region, and every token a hands-off bullet names that a sibling's spec is checked for, byte-identical: the checker reds a token one side drops. A reference by section or rule number that you remove leaves a stale row in `memory/project/positional-refs.txt`: name it in your return. Set each header's date to 2026-12-30 and bump `rev-<n>` alone. Each log line names what moved and this brief by its file stem.

### Acceptance

- `python tools/check-spec-tokens.py --spec` over the three specs, in one call, prints no hit.
- `--run-checks` over the three exits 0, or each hit it prints stood before your edit and is named.

### Gates

The two calls of `tools/check-spec-tokens.py` named under Acceptance. Run no bar, no gate leg and no suite.

### Non-goals

No spec outside the batch, no code, no index render, no commit.

### Limitations

- Write a Python edit to a scratch file and run the file. Never `git stash`.
