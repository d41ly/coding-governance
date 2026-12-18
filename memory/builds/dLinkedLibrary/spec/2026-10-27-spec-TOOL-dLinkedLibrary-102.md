# TOOL-dLinkedLibrary-102 — the spec audit of units 92 to 96: its medium and low findings, batched

**Status:** CLOSED · rev-2 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 39 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 |
| [2026-10-27-build-TOOL-dLinkedLibrary-102-deviation-1021.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-102-deviation-1021.md) | deviation | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-102-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-102-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-102-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-102-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-102-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-102-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-102-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-102-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-102-rev2-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-102-rev2-brief.md) | journal | — |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 92 to 96
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md`) confirmed
13 MEDIUM and 8 LOW findings (PINNED, that review record).
`doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` promotes them
into one batch unit, and this is it; each finding is its own scope row below, by report id.

**Two rows stay to build at rev-2: S4 and S5, each rewritten, observed by AC3 and AC16.** Rev-2 re-read
every row at the run head `b049fbb79`. There, units 89, 90, 93, 94 and 95 are CLOSED, units 92 and 97 to
101 are WONTDO, and unit 96 is at rev-4, building its S15 alone. Every row but S4 and S5 carries no
build (§2's table). A retired unit was to build their subject, or they rest on `ci_lines`, a
decode walk or a `raw` keyword of `tools/memory-tree/tree_lib.py#read_blobs_at`, none of which is
built. Others are held by the built tree, or their whole work was a line in a CLOSED unit's ledger
that the ledger no longer lacks.

S4 and S5 stay because the defect of item M4 (ids 4 and 26) still reaches the census, by a route the
tree builds. `tools/memory-tree/adopt_program.py#read_ci_jobs` refuses a file holding U+0085, U+2028 or
U+2029 through `tools/memory-tree/adopt_program.py#derive_ci_file_refusal`, over every job its dialect
reader finds. A break written where an LF should end a job head's line hides that job, and the census
prints no row for it. A file whose breaks hide every head prints no row at all. `TOOL-dLinkedLibrary-93`
§7 names this as what its arm does not check. The pass adds one file-level row, `(file)`, to that one
return, and plants two trees.

## 2. Scope (IN)

Each row of rev-1, re-read at `b049fbb79` by this revision's probes (§4 Evidence). S4 and S5 stay to
build. Every other row is NOT OBSERVED here and carries no criterion, and a pass writes nothing for it.

| Row | Id | Verdict | Evidence |
|---|---|---|---|
| S1 | 1 | no subject | 92 rev-3 is WONTDO and builds no `fixture: blob kept` line for a tree id to sit in. |
| S2 | 11 | no subject | As S1: no compare of a plant with its blob is built. |
| S3 | 23 | held by the built tree | Both fixture writers write bytes, never text. |
| S4 | 4 | **stays to build, rewritten** | A break before a job head hides the job with no row (§4). |
| S5 | 26 | **stays to build, rewritten** | A file whose breaks hide every head prints no row (§4). |
| S6 | 19 | held by the built tree | The break return comes before every other return of `read_ci_jobs`. |
| S7 | 12 | no subject | 92 is WONTDO, and no plant of 93 holds a CR. |
| S8 | 3 | no subject | 94 rev-3 builds no locator and gives AC5 no row. |
| S9 | 25 | held by the built tree | One item read serves the pipeline and every stage. |
| S10 | 17 | held by built cases | Both trees are cases of `FX_CI_APPLIED_BLOCKS`. |
| S11 | 15 | no subject | No `raw` keyword or `ci_lines` is built; 92 has no pass. |
| S12 | 5 | no subject | As S11, and 92 has no ledger to amend. |
| S13 | 13 | no subject | As S12. |
| S14 | 22 | no subject | As S12. |
| S15 | 2 | no subject | 96 rev-4 gives S4 and AC4 no row; 79 built its block credential last in each job's chain. |
| S16 | 31 | no subject | As S15: no class is counted. |
| S17 | 28 | no subject | 97 rev-2 is WONTDO; no decode walk or structural check is built. |
| S18 | 6 | no subject | 96 rev-4 gives S20 and AC20 no row. |
| S19 | 7 | no subject | As S18; 89's ledger names neither unit 96 nor 91 S17. |
| S20 | 8 | held by the specs | No drifted cite is left in the specs of 93 to 96. |
| S21 | 20 | no subject | No pass of 92 to 96 adds a function, and neither does this one. |

### Unit 92: the round-trip proof

- **S1** — id 1, M1. No subject. `TOOL-dLinkedLibrary-92` is WONTDO at rev-3 and builds neither its S2
  compare nor its `fixture: blob kept` line, so no line exists to carry a tree id. NOT OBSERVED: the
  defect, a line that cannot name 90's trees, has no line to reach.
- **S2** — id 11, M5. No subject, as S1. No built check compares a plant's bytes with its blob, so no
  reference copy exists to be wrong. NOT OBSERVED: as S1.
- **S3** — id 23, M5. Held by the built tree.
  `tools/memory-tree/adopt_program.py#write_fixture` and
  `tools/memory-tree/adopt_program.py#write_fixture_files` write every planted file with `write_bytes`
  over its UTF-8 encoding (`tools/memory-tree/adopt_program.py@2ee9312565be:1471`, `:1492`), so no
  Windows newline translation reaches a `ci-census` plant. NOT OBSERVED: the defect does not reach.

### Unit 93: the line-break refusal

- **S4** — id 4, M4. **Stays to build, rewritten.** A case of
  `tools/memory-tree/adopt_program.py#FX_CI_BREAK_TREES`, keyed `TOOL-dLinkedLibrary-102 AC3 header`: a
  `.gitlab-ci.yml` holding a job `test` whose line `  script: [npm test]` ends in U+2028, directly before
  the head `lint:` over `  script: [npm run lint]`, the file otherwise LF-ended. Its rows are `(file)` and
  `test`, each `refused: unreadable line break U+2028`, and no row is named `lint`. The character is
  spelled as an escape, as the constant's other cases are. Rev-1's GitHub and Azure halves have no
  subject: 93 rev-3 plants no lone CR, and its GitHub and Azure trees put the break before
  `permissions: write-all` and before `extends:`, never before `jobs:`. Observed by AC3.
- **S5** — id 26, M4. **Stays to build, rewritten.** The break return of
  `tools/memory-tree/adopt_program.py#read_ci_jobs`
  (`tools/memory-tree/adopt_program.py@2ee9312565be:555-556`) passes
  `tools/memory-tree/adopt_program.py#derive_ci_file_refusal` the job field `(file)` first, then every
  job its dialect reader finds. A file holding a break therefore always prints one row, `<path>#(file)`,
  reading `refused: unreadable line break U+<hex>`, whatever the number of jobs found. No other return
  moves. The function's docstring sentence on the break names the row. The five cases of
  `FX_CI_BREAK_TREES` that 93 planted each gain the `(file)` row in their `State` map. A further case,
  keyed `TOOL-dLinkedLibrary-102 AC3 only`, is a `.gitlab-ci.yml` whose `test` and `lint` jobs are
  separated only by U+2028, with no LF in the file. Its only row is `(file)`, reading
  `refused: unreadable line break U+2028`. The sentence in `help/adopt.md` that 93 S5 wrote names the
  row. Observed by AC3 and AC16.
- **S6** — id 19, L5. Held by the built tree. The break return is the first return of
  `tools/memory-tree/adopt_program.py#read_ci_jobs`, ahead of the `include:` return
  (`tools/memory-tree/adopt_program.py@2ee9312565be:555-557`), as its docstring states. §4's probe read
  an `include: remote.yml` tree beside a U+2028 as both jobs `unreadable line break U+2028`. Rev-1's
  `ci_lines` unpacking has no subject. NOT OBSERVED: both orders refuse the same jobs through one
  function, so a plant would guard a reason's spelling, which S5's `(file)` row does not move.
- **S7** — id 12, M6. No subject. Unit 92 is WONTDO, so no pass of it precedes 93's. 93 is CLOSED and
  none of its plants holds a CR. NOT OBSERVED: no precondition is left to order.

### Unit 94: the next-line value

- **S8** — id 3, M3. No subject. 94 rev-3 builds no locator and gives AC5 no row, so no staged copy is
  left to confuse with 81's key rule. The built item read takes a colon-less `${{` line for no key: §4's
  probe read 94's next-line `  ${{ parameters.vars }}` and 81's `${{ if ... }}:` key each
  `unreadable variables item expression`. NOT OBSERVED: no ledger line of 94 is owed.
- **S9** — id 25, M9. Held by the built tree. The nested `read_ci_credential` reads a stage's
  `variables:` (`tools/memory-tree/adopt_program.py@2ee9312565be:459`) by the same item read as the
  pipeline's, and the case `TOOL-dLinkedLibrary-79 AC2 stages` already reds a reader wired at pipeline
  level only. §4's probe read S9's two-stage tree as `unreadable variables item flow` in the first stage
  and no reason in the second. NOT OBSERVED: a plant would be a second instance of that case's class.

### Unit 99: the same-indent list, over 81's and 82's forms

- **S10** — id 17, M8. Held by built cases. S10's two trees are the cases
  `TOOL-dLinkedLibrary-81 AC1 list` and `TOOL-dLinkedLibrary-82 AC1` of
  `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`, graded `expression` and
  `template release-vars.yml`. Unit 99 is WONTDO, and its S5 copy is not staged. NOT OBSERVED: the
  cases exist.

### Unit 92: the raw read its goal rests on

- **S11** — id 15, M7. No subject. `tools/memory-tree/tree_lib.py#read_blobs_at` takes `root` and
  `requests` alone, no census reader calls it, and no `ci_lines` is built. The census reads a CI file
  through `tools/memory-tree/adopt_program.py#read_blob` over
  `tools/memory-tree/adopt_program.py#run_git`, whose text-mode read folds every CR. NOT OBSERVED: no
  raw read exists for a scratch copy to change.
- **S12** — id 5, L1. No subject. Unit 92 is WONTDO, wrote no acceptance ledger, and §3 of its rev-3
  states no `read_blobs_at` premise. NOT OBSERVED: no ledger line is owed.
- **S13** — id 13, L1. No subject, as S12. NOT OBSERVED: as S12.
- **S14** — id 22, L1. No subject, as S12. NOT OBSERVED: as S12.

### Unit 96: the file-wide refusal class

- **S15** — id 2, M2. No subject. 96 rev-4 gives S4 and AC4 no row, so no class predicate or count
  exists for 79's branch to fall into. `TOOL-dLinkedLibrary-79` §8 F2 built a block's credential last in
  each job's own chain (`tools/memory-tree/adopt_program.py@2ee9312565be:521`), not as a file-wide
  return: §4's probe read a pipeline-level `- group: g` over a `publish` job running `npm publish` as
  `publish` `npm publish` and `test` `unreadable credentials group g`. Routing it through
  `derive_ci_file_refusal` would override a job's own reason and re-open 79's design, which §3 excludes.
  NOT OBSERVED: §8 F2's pick builds nothing at rev-2.
- **S16** — id 31, M11. No subject, as S15: no class is counted, by any store form. NOT OBSERVED: as
  S15.

### Unit 97: the subprocess twins, end to end

- **S17** — id 28, M10. No subject. Unit 97 is WONTDO at rev-2, and no decode walk or structural check
  is built for a twin of `text=True` to slip past. NOT OBSERVED: no check is left to observe.

### Unit 96: the ledger lines on 89

- **S18** — id 6, L2. No subject. 96 rev-4 gives S20 and AC20 no row, so no scoped grep is left.
  NOT OBSERVED: no criterion is left to scope.
- **S19** — id 7, L3. No subject, as S18. `grep -n 'TOOL-dLinkedLibrary-96\|91 S17'` over 89's
  acceptance ledger prints nothing (DERIVED, §4), and 89 is CLOSED. NOT OBSERVED: no line is owed.

### Units 93 to 96: the cites

- **S20** — id 8, L4. Held by the specs. Each of 93, 94, 95 and 96 was rewritten at its last revision,
  and a grep for every drifted cite rev-1's table names prints nothing over the four specs (DERIVED,
  §4). Their ledgers therefore lack nothing this row would record. NOT OBSERVED: no cite is left to
  correct.

### Units 92 to 96: the naming leg

- **S21** — id 20, L6. No subject. The build commits of 93, 94 and 95 on
  `tools/memory-tree/adopt_program.py` add no `def` line (DERIVED, §4), 92 has no pass, 96 rev-4 adds no
  function and mints no identifier, and S4 and S5 add none. NOT OBSERVED: no function is left to name.

## 3. Non-goals (OUT)

- The HIGH findings of the same audit: units 97 to 101, one per id.
- Re-opening any unit's design: S15's routing would reverse 79 §8 F2, and stays unbuilt.
- A plant for a reading the built tree holds and no probed break moves: S6, S9 and S10.
- A gate per left-shift the report proposes, among them a records check of landing rows and a resolver
  of line cites.
- Lines in the acceptance ledgers of CLOSED units: no row of rev-2 writes one.
- A `(file)` row for any refusal but the line break: the other file-wide returns read a file whose lines
  the census does know.
- The rescope of the rows other units hold against this unit: the main loop's `--rescope`.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-71` — S2's one file-wide function, `tools/memory-tree/adopt_program.py#derive_ci_file_refusal`, which S5's `(file)` row is passed through; at rev-2 S6 and S15 carry no row, so this unit calls the function at the break return alone (ids 26, 19, 2)
- **consumes-from** `TOOL-dLinkedLibrary-79` — S3's block credential, which rev-1's S15 was to route through 71 S2's function; at rev-2 S15 carries no row, since 79 §8 F2 built the credential last in each job's chain, so the edge no longer reads true and stays as the mirror of 79's hands-off (id 2)
- **consumes-from** `TOOL-dLinkedLibrary-89` — its ledger, where rev-1's S19 narrowed a line of 96's; at rev-2 S18 and S19 carry no row, so the edge no longer reads true and stays as the mirror of 89's hands-off (ids 7, 6)
- **consumes-from** `TOOL-dLinkedLibrary-90` — AC2's BOM-led CRLF Azure tree, which rev-1's S11 staged; at rev-2 S11 carries no row and no `ci_lines` strips a CR, so the edge no longer reads true and stays as the mirror of 90's hands-off (id 15)
- **consumes-from** `TOOL-dLinkedLibrary-92` — S1 to S3, §3, §4 and §10, which rev-1's S1 to S3, S11 to S14 and S21 settled and recorded; at rev-2 unit 92 is WONTDO and none of those rows carries a build, so the edge no longer reads true and stays as the mirror of 92's hands-off (ids 1, 11, 23, 15, 5, 13, 22, 20)
- **consumes-from** `TOOL-dLinkedLibrary-93` — S1 and S2's break scan and return in `tools/memory-tree/adopt_program.py#read_ci_jobs`, S3's cases of `tools/memory-tree/adopt_program.py#FX_CI_BREAK_TREES` and S5's sentence in `help/adopt.md`, which S4 and S5 extend with the `(file)` row and two plants; S6 and S7 carry no row (ids 4, 26, 19, 12)
- **consumes-from** `TOOL-dLinkedLibrary-94` — S1, S3 and AC5, which rev-1's S8 and S9 settled; at rev-3 of 94 no locator is built, so the edge no longer reads true and stays as the mirror of 94's hands-off (ids 3, 25, 8, 20)
- **consumes-from** `TOOL-dLinkedLibrary-95` — §4's cites and the naming leg at its pass; at rev-2 S20 and S21 carry no row, so the edge no longer reads true and stays as the mirror of 95's hands-off (ids 8, 20)
- **consumes-from** `TOOL-dLinkedLibrary-96` — S4, S8, S20, AC4 and AC20, which rev-1's S11 and S15 to S19 restated; at 96 rev-4 none carries a row, so the edge no longer reads true and stays as the mirror of 96's hands-off (ids 2, 31, 15, 6, 7, 8, 20)
- **consumes-from** `TOOL-dLinkedLibrary-97` — S2's subprocess keyword row, which rev-1's S17 observed; at 97 rev-2 no table is built, so the edge no longer reads true and stays as the mirror of 97's hands-off (id 28)
- **consumes-from** `TOOL-dLinkedLibrary-99` — S1's same-indent read and S5's staged copy, which rev-1's S10 ran over 81's and 82's trees; at 99 rev-2 those trees are built cases and no copy is staged, so the edge no longer reads true and stays as the mirror of 99's hands-off (id 17)

## 4. Design

### Where each item lands

| Lands at the pass of | Items |
|---|---|
| this unit (order 39) | S4 and S5, observed by AC3 and AC16 |

`doc.build-method#m6-passes-commits-parallelism` sequences the passes. S4 and S5 write
`tools/memory-tree/adopt_program.py` after unit 96's pass (order 37), which writes the same file, and
neither reads the other's case.

### The return under S5

```python
if brk:   # S2: a hidden key leaves every other file-wide reading unknown; S5: the file is always a row
    return derive_ci_file_refusal(["(file)", *(job for _i, job in heads)],
                                  f"unreadable line break U+{ord(brk.group(0)):04X}")
```

No job of any dialect can be named `(file)`: each head pattern opens with a word character
(`tools/memory-tree/adopt_program.py@2ee9312565be:442`, `:468`, `:505`). An owner ruling `import` on the
row is refused, as on any refused practice, by `tools/memory-tree/adopt_program.py#run_practices`.

### Evidence

Each probe ran on 2026-12-14 at `b049fbb79`, by `python -I` over a scratch script under `%TEMP%/p102`
that loaded `tools/memory-tree/adopt_program.py` (blob `2ee9312565be`) by its path and passed each tree
to `tools/memory-tree/adopt_program.py#read_ci_jobs`, unless the line says otherwise (each DERIVED,
this revision's probe).

| Tree or copy | Read at the head |
|---|---|
| `.gitlab-ci.yml`, `test` and `lint` separated only by U+2028, no LF | no row |
| `.gitlab-ci.yml`, `test`'s step line ending in U+2028 before `lint:` | `test` alone, `unreadable line break U+2028` |
| the same with U+0085 | `test` alone, `unreadable line break U+0085` |
| a GitHub workflow whose `jobs:` line ends in U+2028 before `  test:` | no row |
| an Azure file whose `jobs:` line ends in U+2028 before `- job: test` | no row |
| the first two GitLab trees, committed and read back by `read_blob` | the same rows |
| a `.gitlab-ci.yml` of lone CRs alone, committed and read back by `read_blob` | `test` and `lint`, no reason; the blob kept its CRs and the text holds none |
| a copy whose break return passes `(file)` first, the five trees above it | `(file)` alone, or `(file)` then `test` |
| the same copy, each case of `FX_CI_BREAK_TREES` | `(file)` then the case's own jobs, each with its break |
| `include: remote.yml` with a U+2028 on a comment line, over `test` and `lint` | both `unreadable line break U+2028` |
| a two-stage Azure file, stage one's `variables:` over `    [ { group: stage-vars } ]` | stage one's jobs `unreadable variables item flow`, stage two's no reason |
| 94's next-line `  ${{ parameters.vars }}` and 81's `${{ if ... }}:` key, each over `FX_CI_AZURE_PLAIN_JOBS` | both jobs `unreadable variables item expression`, each tree |
| a pipeline-level `- group: g` over `publish` running `npm publish` and `test` | `publish` `npm publish`, `test` `unreadable credentials group g` |

- The lone-CR tree is why rev-1's CR plants have no subject:
  `tools/memory-tree/adopt_program.py#run_git` reads git's output with `text=True`
  (`tools/memory-tree/adopt_program.py@2ee9312565be:150`), and that read turns each lone CR into LF.
  U+0085, U+2028 and U+2029 pass through it unchanged.
- The GitLab head pattern (`tools/memory-tree/adopt_program.py@2ee9312565be:468`) and the GitHub
  `jobs:` pattern (`:499`) each need the whole line, so a break inside it hides the head.
- `grep -n 'TOOL-dLinkedLibrary-96\|91 S17'` over
  `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-89-acceptance-ledger.md`
  prints nothing, and `grep -c 'TOOL-dLinkedLibrary-102'` over every acceptance ledger of the build
  prints 0 for each (DERIVED).
- A grep over the specs of 93 to 96 for each `Was` cite of rev-1's corrected-cites table prints nothing
  (DERIVED).
- `git log --grep='TOOL-dLinkedLibrary-<n>)' -- tools/memory-tree/adopt_program.py` names one build
  commit each for 93, 94 and 95, `ab254bf59`, `2b7562336` and `b3e49219f`, and `git show` counts no added
  `def` line in any (DERIVED).
- `git diff --quiet b049fbb79 HEAD -- tools` exits 0 on this worktree, so the code read is the run
  head's (DERIVED).

### Inventory

S5 mints the job field `(file)`, a census row of a CI file holding a break. S4 and S5 add the case keys
`TOOL-dLinkedLibrary-102 AC3 header` and `TOOL-dLinkedLibrary-102 AC3 only` to an existing constant. No
function or constant is minted, so the generated map is not re-rendered.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S5's return and docstring sentence in `read_ci_jobs`; the
  `(file)` row in 93's cases, S4's and S5's cases and the comment above `FX_CI_BREAK_TREES`; the
  docstring of `check_ci_census_plant`, naming the new cases
- `help/adopt.md`: S5's sentence

### Alternatives rejected

- **One unit per finding.** The M4 section cited in §1 forbids it.
- **A `(file)` row only where the reader finds no job.** A break before a later head still hides that
  job behind rows that look like a normal refusal, the report's consequence for id 26; §8 F5.
- **Splitting on the three breaks to find the hidden jobs.** It reads the file as YAML 1.1 does, which
  93's alternatives reject, since a YAML 1.2 forge reads it otherwise.
- **Retiring the unit.** §8 F5 weighs it.

## 5. Production-readiness checklist

- security — closes a CI file the census calls unreadable going unreported: every such file prints a
  refused row, so an owner sees it, and no job of it is importable.
- perf / scale — one more row per file holding a break; two more scratch trees in the `ci-census` plant.
- error / empty / loading states — a file whose breaks hide every job prints its `(file)` row alone.
- observability — the `(file)` row names the file and the break's code point.
- risks — a census already taken at a sha gains the row only on a re-run; S5 changes no job's reason.
- testing — AC3 by the plant and a staged copy, AC16 by a grep.
- migration — none: a census re-run at a new SHA re-reads.
- user docs — `help/adopt.md`, S5's sentence, observed by AC16.

## 6. Acceptance criteria

Every other criterion of rev-1 carries no row at rev-2; §2 names why for each row.

- **AC3** — When `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` runs at the
  pass tip, it prints `TOOL-dLinkedLibrary-102 AC3 header · held` and
  `TOOL-dLinkedLibrary-102 AC3 only · held`, and each of 93's five `FX_CI_BREAK_TREES` cases held with
  its `(file)` row. When `python -I` loads a scratch copy of `tools/memory-tree/adopt_program.py` whose
  break return passes only the jobs found, and reads S5's `only` tree through `read_ci_jobs`, it prints
  `[]`, and S4's `header` tree prints `test` alone.
  Red when: a file whose break hides a job prints no row naming the file.
- **AC16** — When `grep -n '(file)'` runs over `help/adopt.md` at the pass tip, it prints the line
  holding 93's `unreadable line break` sentence, and over the page at the pass's start, read with
  `git show`, it prints no such line.
  Red when: the row ships with no word on the page.

## 7. Gates

`adopt program selftest` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC3 · the `ci-census` plant's break-before-head and break-only trees and 93's five cases with their `(file)` rows, the failing case staged by the head's break return, which passes only the jobs found · none

What the arm does not check: a break in a GitHub or Azure file that hides every job, which the one
return serves as it does GitLab's and §4's probe reads; nor a CI file outside the census's
`CI_WORKFLOWS` paths, which is read by no reader.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of a repaired unit's clause. (b) splits clauses the
  repaired units carry whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3,
  the precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — How does 96 S4's class leave 79 S3's pipeline-level scoping out?** Options: (a) exclude 79 S3's
  scoping helper at every level by name; (b) route the pipeline-level hit through 71 S2's file-wide
  function and exclude only the stage-level loop. Both are the report's. (a) leaves a second file-wide
  refusal path, a follow-up against 86 S7's one function; (b) closes it and reuses 71 S2's seam.
  RESOLVED (agent, 2026-10-27, delegated): (b), S15. widens: none · relaxes: none. At rev-2 S15 carries
  no row: 96 rev-4 builds no class, and 79 §8 F2 built the credential in each job's chain, so the pick
  builds nothing.
- **F3 — Does a mismatch stop the fixture?** Options: (a) stop at the first; (b) compare every tree and
  print each mismatch. (a) lets the trees' order decide which tree 92 AC2 names, failing it on a correct
  build; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (b), S1. widens: none · relaxes:
  none. At rev-2 S1 carries no row, since unit 92 builds no compare.
- **F4 — How does 94 AC5 tell the locator from 81's key rule?** Options: (a) state that a key needs a
  colon outside quotes and `${{ }}`; (b) relax AC5 to any reason other than AC1's to AC3's; (c) plant
  AC3's scalar without `${{`. (b) and (c) leave 94 S3's disjointness claim false; (a) satisfies every
  criterion and leaves none open. RESOLVED (agent, 2026-10-27, delegated): (a), S8. widens: none ·
  relaxes: none. At rev-2 S8 carries no row, since 94 rev-3 builds no locator.
- **F5 — Which rows earn a build at `b049fbb79`, and how does id 26 close?** Options: (a) S4 and S5,
  one `(file)` row on every break return, beside each job found; (b) S4 and S5, a `(file)` row only where
  the reader finds no job; (c) none, and the unit retires `WONTDO`. (c) leaves the census dropping a
  file it calls unreadable with no word, which §4's probe shows on the built route and 93 §7 states as
  unchecked; deny by default holds, but the owner never sees the hidden jobs, and the charter's security
  and gate rules veto it. (b) leaves a job hidden by a later break behind rows that read as an ordinary
  refusal, the report's consequence for id 26, so it closes only the empty case. (a) is the report's
  sound fix, one expression in the one return. Every other row has no subject or is held (§2). RESOLVED
  (agent, 2026-12-14, delegated): (a), the one surviving option. options: (a) · pick: (a) ·
  admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 92 to 96, 13 MEDIUM and 8 LOW
  findings batched in one unit.
- rev-2 · 2026-12-14 · §1, §2 S1 to S21 and its row table, §3 and its Edges, §4, §5, §6 AC3 rewritten,
  AC16 added and AC1, AC2 and AC4 to AC15 given no row, §7, §8 F2 to F4 annotated and F5 added and
  resolved, §10 · re-read at `b049fbb79` by the brief 2026-12-14-prompt-TOOL-dLinkedLibrary-102-rev2-brief,
  items R1 to R3. R1: units 89, 90, 93, 94 and 95 are CLOSED, 92 and 97 to 101 are WONTDO, and 96 at
  rev-4 builds its S15 alone. S1, S2, S7, S8, S11 to S19 and S21 have no subject, since a retired unit
  was to build it or it rests on `ci_lines`, a decode walk or a `raw` keyword, none of which is built.
  S3, S6, S9 and S10 are held by the built tree or its cases. S20 is held by the rewritten specs, whose
  ledgers lack nothing it records. R2: ids 4 and 26 still reach the census through a U+0085, U+2028 or
  U+2029 written where a job head's LF should be, which hides the job with no row (§4), so S4 and S5 are
  rewritten against that route (F5). Every other id does not reach the tree by a route it builds, and
  §2 says why for each. R3: the consumes-from edges to units 71 and 93 still read true, re-cited to
  what was built. The edges to 79, 89, 90, 92, 94, 95, 96, 97 and 99 no longer read true and stay,
  reworded, as the mirrors of those units' hands-off edges. Mirrors moved: the hands-off edges of
  units 71, 79, 89, 90, 93 and 94, and 79's §3 line and §8 F2 naming S15's routing. Rows that stay to
  build: S4 and S5, observed by AC3 and AC16; the unit does not retire.

## 10. Reuse audit

S4 and S5 extend the break return of `tools/memory-tree/adopt_program.py#read_ci_jobs`, the one call
of `tools/memory-tree/adopt_program.py#derive_ci_file_refusal` that a line break makes, and the
constant `tools/memory-tree/adopt_program.py#FX_CI_BREAK_TREES`, whose cases
`tools/memory-tree/adopt_program.py#check_ci_census_plant` already writes as whole-file trees and
compares row for row. `git grep -n '(file)' -- tools/memory-tree/adopt_program.py` finds no file-level
row in any return (DERIVED, this revision's probe), so no existing seam fits beyond the return and the
constant being extended. No reuse scout record of this build names this unit, and
`tools/codebase-map/reuse_lookup.py` is not in the tree at the head.

Recall terms used: `git grep -n "derive_ci_file_refusal\|(file)\|unreadable line break" -- tools help`, and rev-1's `python tools/memory-recall/query.py "how does the census fixture prove a planted ci file kept its bytes" --terms "census fixture plant blob kept write_bytes autocrlf crlf tree id ci_lines line break locator"`.
