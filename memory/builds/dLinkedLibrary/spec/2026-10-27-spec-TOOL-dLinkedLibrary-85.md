# TOOL-dLinkedLibrary-85 — the CI census reads a block-scalar header on a list item that opens with a key, the GitHub `- run: |` step

**Status:** CLOSED · rev-3 · 2026-12-13 · node d · Tier-2 · base 5fede642 · streams tooling · order 25 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-85-deviation-851.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-85-deviation-851.md) | deviation | — |
| [2026-12-13-build-TOOL-dLinkedLibrary-85-acceptance-ledger.md](../build/2026-12-13-build-TOOL-dLinkedLibrary-85-acceptance-ledger.md) | log | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-85-1-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-1-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-85-2-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-2-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md) | journal | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-85-rev3-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-rev3-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-86 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 75 to 80
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md`) confirmed
finding **id 35 at HIGH**, report item **H4**: the CI census did not read a block-scalar header on a list
item that opens with a key, the GitHub step `- run: |`. Id 1, item M1, binds the same defect at MEDIUM
and is an item of the minors batch `TOOL-dLinkedLibrary-86`.

At `a19950747` the header is read. `TOOL-dLinkedLibrary-78` (`ee5f7c617`) wrote the header test in
`tools/memory-tree/adopt_program.py#read_ci_jobs`'s nested `derive_block_lines` with an optional dash
before an optional key, so `      - run: | # release`, `- run: &a |` and `- run: !!str |2-` open a block,
and `- - |` and `- run: "|"` do not. S1 and S3 are built; rev-2's claim that the census refuses the third
form no longer holds.

The extent is not built. `derive_block_lines` ends a block at the first line indented no deeper than the
header line, the dash's column, not the key's. A sibling key of the step, at the key's column, therefore
joins the block. Under a `>` header it sets the block's least indentation below the folded lines, so
`npm` and `publish` stay two lines and the step reads `importable`: a missed publish refusal. This unit
measures the extent from the key and plants the case that tells the two measures apart. It is not
retired: S2 and S4 are unbuilt.

## 2. Scope (IN)

- **S1** — The third form. Built by `TOOL-dLinkedLibrary-78` (`ee5f7c617`): the `head` test in
  `derive_block_lines` admits a dash and whitespace before the key. No change. Observed by AC1 and AC2.
- **S2** — Its extent. In `derive_block_lines`, a header whose line opens with a dash and then a key
  ends its block at the first non-blank line indented no deeper than the key's column, the dash's column
  plus the dash and the whitespace after it. A `- |` header keeps the dash's column, and a key header has
  no dash. Observed by AC4.
- **S3** — The grammar. Built by `TOOL-dLinkedLibrary-78`: its `head` test is the grammar, and 77's
  section 4 probe pattern, which the code never used, is superseded. No change. Observed by AC1.
- **S4** — The plants, jobs of `FX_CI_TREE`'s `.github/workflows/ci.yml` with their states in
  `FX_CI_STATES`, run by `adopt_program.py --fixture --plant ci-census`, and named in the `#:` comments
  above both: `comment-run`, a step `      - run: | # release` holding `npm publish`; `anchor-run`, a
  step `      - run: &a |` holding `npm publish`; `next-run`, a step `      - run: |` holding `npm test`
  followed by the step `      - run: echo done`; and `fold-sibling`, a step `      - run: >` holding `npm`
  and `publish` on two lines, then the sibling key `        shell: bash` at the key's column, then the
  step `      - run: echo done`. The first three are regression plants, green at `a19950747`; the fourth
  is S2's failing case. Observed by AC1 to AC4.

## 3. Non-goals (OUT)

- The plant spelling 77 AC1's GitHub header as a `- run: !!str |2-` step: the minors batch
  `TOOL-dLinkedLibrary-86`, its item for id 1.
- Folding and continuation: `TOOL-dLinkedLibrary-78`, unchanged.
- A nested sequence `- - |`: no CI dialect the census reads writes one, and the header test refuses it.
- `TOOL-dLinkedLibrary-91` S16's `name: npm publish` plant: it stays unit 91's (F2).

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-77` — S1's key header, S2's list-item header and section 4's probe pattern, which S1 to S3 extend to a list item opening with a key (id 35)
- **hands-off** `TOOL-dLinkedLibrary-86` — the `- run: !!str |2-` step of 77 AC1's GitHub plant, which unit 86 spells and grades against this unit's third form (id 1)
- **hands-off** `TOOL-dLinkedLibrary-91` — S16's key-column sibling `name: npm publish`, which reads `refused: npm publish` under either extent because every job line is pattern-tested, so it cannot turn AC3 red and its AC16 `importable` fails at both; this unit's AC4 plant is the discriminating case, and unit 91 respells or retires S16 (id 5)

## 4. Design

### Evidence

At `a19950747`, in `tools/memory-tree/adopt_program.py#read_ci_jobs`: `derive_block_lines` computes a
header's `end` as the first line with `read_indent` no greater than the header line's, and its `>` fold
joins only lines at the block's `least` indentation; `read_job_refusal` tests every line of the job's
block, header lines and sibling keys included, against `CI_REFUSE_PATTERNS`.

### The extent, as a probe

The builder may write it another way. On 2026-12-13, under `python -I`, `read_ci_jobs` over a one-job
GitHub workflow at `a19950747`, and over a scratch copy whose `end` reads from
`col = read_indent(ln) + len(m.group(0))` where `m = re.match(r"-\s+(?=[\w.-]+:)", ln.lstrip())`, else
`read_indent(ln)`, gave:

| Step | `a19950747` | key column |
|---|---|---|
| `- run: >` holding `npm`, `publish`, then `shell: bash` | `importable` | `refused: npm publish` |
| `- run: \|` holding `npm test`, then `- run: echo done` | `importable` | `importable` |
| `- run: \|` holding `npm test`, then `name: npm publish` | `refused: npm publish` | `refused: npm publish` |
| `- run: \| # release`, `- run: &a \|`, `- run: !!str \|2-`, each holding `npm publish` | `refused: npm publish` | `refused: npm publish` |

### Rollout

Order 25 beside `TOOL-dLinkedLibrary-83` and `TOOL-dLinkedLibrary-84`, both CLOSED, so BUILD-METHOD M6's
clause 1 sequencing is met.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S2, S4

### Alternatives rejected

- **Ending the block at the first line shallower than its first content line.** It is YAML's own
  rule, but it sets a second extent rule beside 73 S1's column rule, and no plant tells them apart.
- **Refusing any `- <key>: >` step followed by a sibling key.** It refuses a readable block, which deny
  by default does not require.

## 5. Production-readiness checklist

- security — closes the missed `npm publish` refusal of a folded `run:` step followed by a sibling key.
- perf / scale — one match per header, as before.
- error / empty / loading states — a header with nothing after it reads an empty block, as 73 states.
- observability — a refusal names the verb, as 51 states.
- risks — none beyond 77's: the form is YAML's own.
- testing — S4's plants under `adopt_program.py --fixture`.
- migration — none.
- user docs — none under `help/`: the page names the keys read, and the header is YAML's own.

## 6. Acceptance criteria

- **AC1** — When `python adopt_program.py --fixture --plant ci-census` runs `adopt census`, the jobs
  `comment-run` and `anchor-run` each read `refused: npm publish`.
  Red when: the header test loses its optional dash before the key.
- **AC2** — When the same plant runs, no job of `ci.yml` reads `refused: unreadable multi-line scalar
  run`.
  Red when: an unread `- run:` header reaches 78 S3's split-scalar refusal.
- **AC3** — When the same plant runs, `next-run` reads `importable`, its block ending at the second step.
  Red when: the extent runs past the next step's dash.
- **AC4** — When the same plant runs, `fold-sibling` reads `refused: npm publish`, its `>` block folded
  with `shell: bash` outside it.
  Red when: the extent is measured from the dash, as at `a19950747`, where it reads `importable`.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 AC3 AC4 · the `ci-census` plant's four `- run:` steps, the failing case staged by the dash-measured extent at `a19950747` (AC4) · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Does `TOOL-dLinkedLibrary-91` S16's plant move into this unit as S2's failing case?** Options:
  (a) this unit plants its own discriminating case, `fold-sibling`, and S16 stays unit 91's, its defect
  handed off on the Edges line; (b) S16's `name: npm publish` sibling moves here as written. (b) stages
  no failing case: the probe in section 4 reads it `refused: npm publish` under either extent, since the
  `name:` line is itself pattern-tested, and a criterion never seen red is not one (`[gate]`).
  Recommendation: (a). RESOLVED (agent, 2026-12-13, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 75 to 80, id 35 (HIGH, item
  H4).
- rev-2 · 2026-10-27 · §3 · the hands-off edges to units 91, the mirrors of the consumes-from
  edges their specs declare, promoted from the spec audit of units 81 to 86; no scope or criterion moved.
- rev-3 · 2026-12-13 · section 1 · section 2 S1 to S4 · section 3 Non-goals, Edges · section 4 · section 5 ·
  section 6 AC1 to AC4 · section 7 · section 8 F2 added, resolved · section 10 · by the brief
  2026-12-13-prompt-TOOL-dLinkedLibrary-85-rev3-brief, against `a19950747`: B1, S1 and S3 built by
  `TOOL-dLinkedLibrary-78` (`ee5f7c617`), restated as built, S4's three steps kept as regression plants;
  B2, S2 unbuilt, its failing case the `fold-sibling` plant and AC4, since 91 S16's sibling reads refused
  under either extent (F2). Edges mirror moved: the hands-off to `TOOL-dLinkedLibrary-91`, mirrored in
  its consumes-from edge at its rev-3.

## 10. Reuse audit

The seam extended is `derive_block_lines`'s block extent in
`tools/memory-tree/adopt_program.py#read_ci_jobs`, the reader 51 S2 built and 73, 77 and 78 extended: one
column rule changed, no second reader. `python tools/codebase-map/reuse_lookup.py "read a yaml block
scalar header on a list item that opens with a key"` ranked `read`, `read_text`, `key` and `keys`, none a
YAML reader, so no existing seam fits beyond the census's reader.

Recall terms used: `python tools/memory-recall/query.py "how is a block scalar header read on a github step list item" --terms "census ci-job block scalar header list-item dash run key anchor tag pattern"`
