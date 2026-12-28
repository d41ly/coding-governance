# Units 35, 39, 44 and 50 compared with the tree at 13ad8a5c

**Serves:** research TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-50
**Caused-by:** TOOL-dIndexedDesign-35

One `gov-researcher` read each criterion of the four units at `13ad8a5c35c36780cc867fca52c2a55fa329303b`, unit 16's pass commit, from the brief `memory/builds/dIndexedDesign/prompts/2026-12-26-prompt-TOOL-dIndexedDesign-35-compare.md`. The method's rule is `doc.build-method#m2-the-spec-set-decompose-detect-classify-act`: a unit with nothing left to build closes in a records commit.

## What it found

| Unit | Sort | Left |
|---|---|---|
| `TOOL-dIndexedDesign-35` | small edit | AC2, AC3 and the Rollout hold words unit 16's commit made false |
| `TOOL-dIndexedDesign-39` | nothing left | AC1 and AC2 through the leg's own script, and the note of AC4 |
| `TOOL-dIndexedDesign-44` | small edit | its arm landed in unit 16's commit, so the words that its pass builds it are false |
| `TOOL-dIndexedDesign-50` | small edit | S2's words on unit 44's pass, and AC2, AC3 and AC4 at commits and ledgers not yet there |

No behaviour the four specs ask for was absent, and no criterion was false by its `Red when:`.

## How each reading was tested

- The bound of `tools/workflows/tier2-review.js`: the landed render was admitted, and a scratch copy with a sixth `SPEC_LENSES` entry was refused naming `SLOTS` and `literal unit-spec`.
- The coverage stage under `with`, `only` and `skip`: a stub runtime over the landed render, against staged copies that left the stage out of the finder counts, dropped the skip under `only`, ran it under `skip`, ignored the durable file and dropped its key test. Each staged copy failed the criterion it was staged for.
- `runCoverageArms` of `tools/workflows/tier2-review.test.sh`, taken out and run alone: green over the landed render, and red under its declared staging.
- The history criteria: `git log -S` over the run's range, with a control search for a lens that does exist.

## What it does not check

- The stub runs show what the script does with canned returns, never what a live agent returns.
- No gate leg and no suite ran, and the render was not compared with its template.
- Under its declared staging `runCoverageArms` throws at the missing synthesis prompt after its first failures, so its later assertions do not run there.
