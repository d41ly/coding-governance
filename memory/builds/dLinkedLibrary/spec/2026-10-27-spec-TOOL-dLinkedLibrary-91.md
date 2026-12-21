# TOOL-dLinkedLibrary-91 — the spec audit of units 81 to 86: its medium and low findings, batched

**Status:** CLOSED · rev-4 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 35 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-87-promoted-fix-return.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-87-promoted-fix-return.md) | research | TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-90 |
| [2026-10-27-build-TOOL-dLinkedLibrary-91-deviation-911.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-91-deviation-911.md) | deviation | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-91-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-91-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-87-promoted-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-87-promoted-fix-brief.md) | research | TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-90 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-91-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-91-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-91-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-91-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-91-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-91-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-91-rev4-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-91-rev4-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-87-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-87-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-90 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 81 to 86
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md`) confirmed
19 MEDIUM and 11 LOW findings (PINNED by that record).
`doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` promotes them into
one batch unit, and this is it; each finding is its own scope row by report id, S1 to S30:

- MEDIUM: 2 (item M1), 3 and 32 (M2), 5 (M3), 6 and 29 (M4), 8 (M5), 13 and 34 (M6), 14 and 23 (M7),
  15 (M8), 18 (M9), 21 (M10), 22 (M11), 24 (M12), 28 (M13), 35 (M14), 36 (M15).
- LOW: 4 (L1), 7 and 25 (L2), 9 (L3), 11 (L4), 12 (L5), 16 and 26 (L6), 17 (L7), 19 (L8), 37 (L9).

**Rows left to build at rev-4.** Rev-4 re-read every row against the run head `6bd68c6e3`, where units
81 to 88, every unit this one corrects, are CLOSED. Four rows stay to build (DERIVED from §2): S3, the
census page's paragraph naming the Azure `variables:` item forms, and S7, S9 and S11, plants of three
branches of the flow reader that no `ci-census` case reaches. They are observed by AC3, AC7, AC9 and
AC11. Every other row is held by the built tree, moot because the sibling text it corrects is gone, or
retired under R2 because its whole work was a landing or a line in a CLOSED unit's spec or ledger; §2's
table names which for each. The unit does not retire.

One unit and not two: the kept rows write one paragraph of `help/adopt.md` and a few cases of two
existing plant constants, and no split by `doc.build-method#m6-passes-commits-parallelism` leaves a
write set worth a pass of its own.

## 2. Scope (IN)

Each row of rev-3, re-read at `6bd68c6e3` by rev-4's probes (§4 Evidence), each sibling read at its
CLOSED revision. A row that does not stay is NOT OBSERVED here and carries no criterion: its pass writes
nothing for it, and the pass's acceptance ledger copies its line. **Rows that stay to build: S3, S7, S9
and S11.**

| Row | Id | Verdict | Evidence |
|---|---|---|---|
| S1 | 2 | held by unit 81 | The cases `TOOL-dLinkedLibrary-81 AC1 list` and `TOOL-dLinkedLibrary-81 AC1 mapping` of `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS` nest `- group: release-vars` and `NUGET_API_KEY: $(nugetKey)`, but the nested `read_ci_credential` joins each deeper line to the unread item above it and reads no name from it. §4's copy giving the `expression` form no reason read every job of both cases with no reason, so only 81 S2's expression branch fires on them, which is what S1 asked. AC1 has no row. |
| S2 | 28 | held by unit 87 | 87's acceptance ledger AC5 line records 81 S2's unknown-key branch observed by 87 AC1 and its scalar branch by 87 AC2. 87 rev-3 dropped its AC3 and holds its S3 by the case `TOOL-dLinkedLibrary-82 AC1` (87 §8 F2), so 81 S3's interim template reason is no branch of its own at the head, and rev-3's "87 AC1 to AC3" reads 87 AC1 and AC2. AC2 has no row. |
| S3 | 7 | stays | `grep -c 'unreadable variables item' help/adopt.md` prints 0 (DERIVED, §4). 88 §3 leaves the paragraph to this row, and 88 closed without it. |
| S4 | 25 | retired (R2) | Its whole work was landing S3's paragraph at 81's pass. 81 is CLOSED, so the paragraph lands at this unit's pass, and AC3 reads the page at this pass's start. AC4 has no row. |
| S5 | 11 | moot | 82 rev-3 keeps AC1 and AC2 alone, so the AC4 its covers half completes is gone. The re-render half has no subject: the kept rows add cases to existing constants and a page paragraph, and no function. AC5 has no row. |
| S6 | 14 | held by the built reader | The GitLab job-wide walk of `tools/memory-tree/adopt_program.py#read_ci_jobs` names `<child>` as the innermost key holding the hit, on the hit's line or above it, its comment citing this row. 84's acceptance ledger AC3 line records the case `TOOL-dLinkedLibrary-84 AC3` reading `workflow:variables` by that rule. AC6 has no row. |
| S7 | 23 | stays, as a plant | The nested `read_flow_step` returns the key at the token's own flow depth, and §4's probe read S7's tree `default:key`. No case holds a token below the first flow depth: §4's copy naming the outermost flow key read S7's tree `default:cache` and moved no existing case. |
| S8 | 4 | held by unit 84's case | §4's probe read S8's tree `default:key`. §4's copy naming the block's direct child reads the case `TOOL-dLinkedLibrary-84 AC3` of `tools/memory-tree/adopt_program.py#FX_CI_JOB_WIDE` as `workflow:rules`, so the break S8 stages is already red (§8 F3). AC8 has no row. |
| S9 | 6 | stays, as a plant | §4's probe read S9's tree `default:before_script`. §4's copy whose flow read ends at the line's end read it `default:` and moved no existing case, so no case reads a flow mapping across a line break. |
| S10 | 29 | held by the built reader | §4's probe read S10's tree `alias default:before_script` with no raise, at the head and under the line-end copy alike, because the block-line walk reads `before_script: *base` too. The same tree with no alias read every job with no reason, read to the end of the file. No break of the flow read turns the tree red, so its plant observes nothing S9's does not (§8 F3). AC10 has no row. |
| S11 | 24 | stays, as a plant | The nested `read_flow_step` counts a `*` only where a node starts, and §4's probe read both glob trees with no reason. §4's copy counting any `*` read them `alias default:` and `alias cache:` and moved no existing case: no case holds a `*` that is not an alias. |
| S12 | 3 | held by unit 84's cases | §4's probe read S12's trees as S12 states, and a top-level `after_script:` likewise. Each block runs through the one loop over `tools/memory-tree/adopt_program.py#GITLAB_JOB_WIDE_KEYS` whose token test the cases `TOOL-dLinkedLibrary-84 AC1` and `TOOL-dLinkedLibrary-84 AC3` red; a tree per block would add only the block's membership of that tuple, which 86 §8 F2 held for `after_script:` (§8 F3). AC12 has no row. |
| S13 | 32 | held by the built reader | `tools/memory-tree/adopt_program.py#GITLAB_KEYS` holds every block of 84 S1, and a GitLab head is a top-level key outside it. `tools/memory-tree/adopt_program.py#check_ci_census_plant` compares each `FX_CI_JOB_WIDE` tree's rows with its two jobs exactly. AC13 has no row. |
| S14 | 19 | held by the built reader | 84's block hits reach every job through `tools/memory-tree/adopt_program.py#derive_ci_file_refusal`, the call the `include:` and `extends:` refusals make, passing the reason text alone. AC14 has no row. |
| S15 | 12 | held by the history | `git merge-base --is-ancestor` of 83's merge `ad7c38daf` and 84's build commit `40b6a0a87` exits 0 (DERIVED, §4). AC15 has no row. |
| S16 | 5 | held by unit 85's case | The job `fold-sibling`, graded under `TOOL-dLinkedLibrary-85 AC4` in `tools/memory-tree/adopt_program.py#FX_CI_STATES`, is the discriminating case: 85's acceptance ledger AC4 line records the dash-measured copy reading it `importable`. S16's sibling reads `npm publish` under either extent, as rev-3's 85 edge said. AC16 has no row. |
| S17 | 8 | moot | 86 rev-4 holds its S7 by the built reader and keeps no AC6, so the observation S17 corrects is gone. AC17 has no row. |
| S18 | 9 | moot | 86 rev-4 keeps no AC26. AC18 has no row. |
| S19 | 35 | moot | 86 rev-4's S14 goes with 80's held S12, and `tools/memory-tree/gotchas.py` holds no `/proc` read (§4). AC19 has no row. |
| S20 | 15 | moot | 86 rev-4 keeps no AC19. AC20 has no row. |
| S21 | 36 | moot | The same. AC21 has no row. |
| S22 | 13 | moot | 86 §8 F3 reads each Python block hosted outside `*.py` as its own host and slices no program, so no `-c` container is read. AC22 has no row. |
| S23 | 34 | moot | The same: no container is recognised, so none goes unread. AC23 has no row. |
| S24 | 18 | moot | The same; `tools/lib/resolve-python.test.sh` calls neither `extract_heredoc_body` nor `unfenced_lines` (§4). AC24 has no row. |
| S25 | 16 | moot | 86 rev-4's S20 goes with 80's AC1, so no Readers line exists. AC25 has no row. |
| S26 | 26 | moot | The same. AC26 has no row. |
| S27 | 22 | moot | 86 rev-4 holds its S27 by the lander, so no carrier move runs. AC27 has no row. |
| S28 | 37 | moot | The same: no selector runs. AC28 has no row. |
| S29 | 21 | moot | 86 rev-4 keeps no AC23. §4's grep prints one distinct codebase-map marker, equal to `tools/codebase-map/map_lib.py#KIT_CODEBASE_MAP_VERSION`. AC29 has no row. |
| S30 | 17 | retired (R2) | Its whole work was amendment lines in the ledgers of 81, 83, 84 and 86 correcting line cites in their specs. 81 rev-5 cites 79 by row id and 86 rev-4 cites neither 76 AC2 nor 77 AC1 by line; the cites left sit in 83 rev-2 and 84 rev-2, CLOSED, whose built code no pass re-reads them for. AC30 has no row. |

- **S3** — id 7, L2. `help/adopt.md` gains one paragraph after the census table, beside 86's
  multi-line-scalar and global-key paragraphs, reading: "An Azure `variables:` block, at the pipeline, a
  stage or a job, is read as a closed set of item forms: a list item `- name:`, `- group:` or
  `- template:`, or a plain mapping key. Any other item, a mapping key opening `${{`, a scalar value on
  the key's line, or a flow-style value or item refuses every job the block applies to as `refused:
  unreadable variables item <form>`, `<form>` being `expression`, `flow` or the item's first key. A value
  of exactly `[]` or `{}` declares no variable and refuses nothing, and `[ ]` with a space reads `flow`.
  A `- group:` item reads `refused: unreadable credentials group <name>`, and a pipeline-level or
  stage-level `- template:` item `refused: unreadable credentials template <path>`, since their values
  live outside the file." Each clause is the built reading of 81 S1 and S2, 82 S1 and 88 S1 to S4, as
  the docstring of `tools/memory-tree/adopt_program.py#read_ci_jobs` states it. Observed by AC3.
- **S7** — id 23, M7. A case of `tools/memory-tree/adopt_program.py#FX_CI_DEFAULT_LINES`, named
  `TOOL-dLinkedLibrary-91 AC7`: the line `default: { cache: { key: !reference [.ck, key] } }` over a
  hidden `.ck` whose `key:` is `abc`. `tools/memory-tree/adopt_program.py#FX_CI_PLAIN_JOBS` gains this
  unit's plain jobs, `test` running `npm test` and `lint` running `npm run lint`, between which the
  plant writes the tree. Both read `refused: opaque step !reference default:key`, the innermost key, as
  S6's block reading gives. Observed by AC7.
- **S9** — id 6, M4. A case of the same constant, named `TOOL-dLinkedLibrary-91 AC9`: the line
  `default: { before_script:`, then the line `  !reference [.publish, script] }`, over a hidden
  `.publish` whose `script:` runs `npm publish`, between the same jobs. Both read `refused: opaque step
  !reference default:before_script`, the `<child>` coming only from reading the flow mapping across the
  line break. Observed by AC9.
- **S11** — id 24, M12. Two cases, each between the same jobs, each holding a glob in a plain scalar and
  no token: `TOOL-dLinkedLibrary-91 AC11 default` in `FX_CI_DEFAULT_LINES`, the line `default: {
  before_script: [cp build/*.jar out] }`; and `TOOL-dLinkedLibrary-91 AC11 cache` in
  `tools/memory-tree/adopt_program.py#FX_CI_JOB_WIDE`, the top-level line `cache: { paths: [vendor/*.so]
  }`. Every job of both reads `importable`. Observed by AC11.

## 3. Non-goals (OUT)

- The HIGH findings of the same audit: units 87 to 90, one per id.
- Re-opening any unit's design: the kept rows add a page paragraph and plants of the built reader, and
  change no reading.
- Any row §2 names held, moot or retired: its pass writes nothing for it, plants and ledger lines
  included (§8 F3).
- A line in a CLOSED unit's spec or acceptance ledger: a CLOSED spec's correction is a new unit.
- Widening the flow `<child>` for a token inside a flow sequence, and the alias-position plants:
  `TOOL-dLinkedLibrary-95`.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-81` — S1 and S2's closed item set, built, which S3's paragraph states, and S4's `${{ if }}` trees, built, which hold S1; S3's "Observed by" claim, §5's user docs and its Rollout, which S2, S4 and S5 corrected, are held, retired or moot (ids 2, 28, 7, 25, 11, 17)
- **consumes-from** `TOOL-dLinkedLibrary-82` — S1's template reason, which S3's paragraph names; §7 keeps no AC4, so S5 is moot (ids 7, 11)
- **consumes-from** `TOOL-dLinkedLibrary-83` — S1's whole-value and cross-line flow reading and its node-start alias test, built, which S7, S9 and S11 plant; S2's `<child>` and seam, built, which hold S6, S10 and S14; §4's 76 cite, which S30 retires (ids 14, 23, 4, 6, 29, 24, 19, 12, 17)
- **consumes-from** `TOOL-dLinkedLibrary-84` — S2's reason and seam, S5's plants with AC3 and AC4, and its order after 83, built, which hold S6, S8 and S12 to S15; §4's 79 cite, which S30 retires (ids 14, 3, 32, 19, 12, 17)
- **consumes-from** `TOOL-dLinkedLibrary-85` — S4's `fold-sibling` plant, built, which holds S16 (id 5)
- **consumes-from** `TOOL-dLinkedLibrary-86` — S3 and S9's page paragraphs, built, beside which S3's paragraph sits; S5, S7, S14 to S16, S20, S22, S25, S27 and S28 with AC6, AC19, AC21, AC23 and AC26, held or carrying no row at rev-4, so S17 to S29 are moot (ids 23, 8, 9, 35, 15, 36, 13, 34, 18, 16, 26, 22, 37, 21, 17)
- **consumes-from** `TOOL-dLinkedLibrary-87` — AC1, AC2 and its ledger's AC5 line, which hold S2; rev-3 keeps no AC3 (id 28)
- **consumes-from** `TOOL-dLinkedLibrary-88` — S1 to S4's `flow` and empty-collection readings, built, which S3's paragraph names, `[ ]` with a space reading `flow` (ids 7, 25)
- **hands-off** `TOOL-dLinkedLibrary-95` — S6's `<child>` rule and S11's node-start alias test, held at rev-4 by 83's and 84's built reader, and S11's glob plants, built at this unit's pass, beside which unit 95 plants one alias position each and widens the flow rule for a token inside a flow sequence (id 23)
- **hands-off** `TOOL-dLinkedLibrary-96` — S3's paragraph, which lands at this unit's pass and not 88's; at rev-4 S2 is held, S4 retired, and S17, S18, S22, S24 and S29 with AC4, AC17, AC18, AC22 and AC29 carry no row, so unit 96's restatements of them have no subject (ids 2, 3, 9, 10, 6, 13, 19)

## 4. Design

### Evidence

Rev-4's probes ran on 2026-12-14 at `6bd68c6e3` under `python -I`, loading
`tools/memory-tree/adopt_program.py` by its path and calling `read_ci_jobs` on literal texts. Each copy
in the table carries one staged break and was read over the trees of S7 to S12 and over every existing
case of `FX_CI_DEFAULT_LINES`, `FX_CI_JOB_WIDE`, `FX_CI_GITLAB_DEFAULTS`, `FX_CI_AZURE_TEMPLATES` and
`FX_CI_APPLIED_BLOCKS`, and the YAML files of `FX_CI_TREE` against `FX_CI_STATES`.

| Reader | Existing cases moved | This unit's trees moved |
|---|---|---|
| the head | none | none: S7 and S8 read `default:key`, S9 `default:before_script`, both S11 trees no reason |
| flow read ending at the line's end | none | S9's tree reads `default:` |
| flow `<child>` from the outermost flow key | none | S7's tree reads `default:cache` |
| an alias counted at any `*` | none | S11's trees read `alias default:` and `alias cache:` |
| block `<child>` from the block's direct child | `TOOL-dLinkedLibrary-84 AC3` reads `workflow:rules` | S8's tree reads `default:cache` |

- S1: a copy whose unread-form branch gives `expression` no reason read every job of the cases
  `TOOL-dLinkedLibrary-81 AC1 list` and `TOOL-dLinkedLibrary-81 AC1 mapping` with no reason.
- S10: the tree read `opaque step alias default:before_script` at the head and under the line-end copy;
  with `*base` replaced by `node:20`, every job read no reason and nothing raised.
- S12: the trees read `alias image:`, `!reference services:`, `alias cache:` and `!reference
  before_script:`, and `after_script: !reference [.p, script]` read `!reference after_script:`.
- S15: `git merge-base --is-ancestor ad7c38daf 40b6a0a87` exited 0.
- S3: `grep -c 'unreadable variables item' help/adopt.md` printed 0 (DERIVED); the page holds 86's
  `unreadable multi-line scalar` paragraph and its global-key paragraph.
- S19, S24: `grep -c '/proc' tools/memory-tree/gotchas.py` and `grep -c
  'extract_heredoc_body\|unfenced_lines' tools/lib/resolve-python.test.sh` each printed 0 (DERIVED).
- S29: `git grep -h -o -E 'codebase-map@[0-9][0-9.]*[0-9]' -- tools memory/map/generated` printed one
  distinct value (DERIVED), equal to the constant.
- R4's BOM constant: no constant of that name is at the head. Unit 90, INPROGRESS, plants its BOM-led
  trees in its own pass, and none of them is a tree of S7, S9 or S11.

### What the plants do not check

- A block-style alias position other than straight after `key: `: unit 95's plants.
- S3's paragraph against the reader: a later reason change leaves it stale, and no leg compares the page
  with `read_ci_jobs`.

### Rollout

Order 35, after units 90 and 94 at order 34, which also write `tools/memory-tree/adopt_program.py`, so
`doc.build-method#m6-passes-commits-parallelism`'s clause 1 sequences the passes. No kept row touches
what either writes: unit 90 the split in `read_ci_jobs` and its own trees, unit 94 the nested
`read_ci_credential` and cases of `FX_CI_APPLIED_BLOCKS`.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S7, S9 and S11, the cases joining `FX_CI_DEFAULT_LINES` and
  `FX_CI_JOB_WIDE`, this unit's entry of `FX_CI_PLAIN_JOBS`, and the comments on those constants and
  the docstring of `check_ci_census_plant` naming them
- `help/adopt.md`: S3
- this unit's acceptance ledger under `memory/builds/dLinkedLibrary/build/`: every row, the held lines
  included

### Alternatives rejected

- **One unit per finding.** The M4 section cited in §1 forbids it.
- **Retiring the unit.** The closed item set has no line on the page, which the charter's docs rule makes
  owed, and three branches of the flow reader have no red case (§8 F3).
- **Building every plant row.** §8 F3.
- **S3's paragraph at 88's pass, as unit 96 S3 placed it.** 88 is CLOSED.
- **S6 by the direct-child reading.** §8 F2.
- **S11 by excluding quoted strings only.** A glob in a plain scalar carries no quotes; the node-start
  rule is YAML's own.

## 5. Production-readiness checklist

- security — S7, S9 and S11 plant flow-reader branches that refuse an injected job; no reading changes.
- perf / scale — the `ci-census` plant gains a scratch adopter per case, each one `adopt census` run.
- error / empty / loading states — S10's unclosed flow mapping reads to the end of the file, held (§2).
- observability — each case names its criterion; S3 names every reason the item read gives.
- risks — S3's paragraph goes stale if a reason changes and the page does not (§4).
- testing — AC3 by grep against the pass-start page; AC7, AC9 and AC11 by an in-process read and a
  staged scratch copy, and the plant arm.
- migration — N/A: no row moves stored data.
- user docs — `help/adopt.md`, S3.

## 6. Acceptance criteria

- **AC3** — When `grep -n 'unreadable variables item'` runs over `help/adopt.md` at this tip, it prints
  S3's paragraph, which also names `flow`, `unreadable credentials group` and `unreadable credentials
  template`; over the page at this pass's start, read with `git show`, it prints nothing.
  Red when: the closed item set ships with no paragraph on the page.
- **AC7** — When `python -I -c` loads `tools/memory-tree/adopt_program.py` by its path and reads the case
  `TOOL-dLinkedLibrary-91 AC7` of `FX_CI_DEFAULT_LINES` between its `FX_CI_PLAIN_JOBS` jobs through
  `read_ci_jobs`, both jobs read `opaque step !reference default:key`; over a scratch copy whose nested
  `read_flow_step` names the outermost flow key, they read `opaque step !reference default:cache`.
  Red when: a token below the first flow depth is named by an enclosing key.
- **AC9** — When the same read runs over the case `TOOL-dLinkedLibrary-91 AC9`, both jobs read `opaque
  step !reference default:before_script`; over a scratch copy whose flow read ends at the line's end,
  they read `opaque step !reference default:`.
  Red when: the continuation line is read without its flow mapping.
- **AC11** — When the same read runs over the cases `TOOL-dLinkedLibrary-91 AC11 default` and
  `TOOL-dLinkedLibrary-91 AC11 cache`, every job reads no reason, and the case `TOOL-dLinkedLibrary-83
  AC1` still reads `opaque step alias default:`; over a scratch copy counting an alias at any `*`, the
  glob cases read `opaque step alias default:` and `opaque step alias cache:`.
  Red when: a glob in a plain scalar reads as an alias.

## 7. Gates

`adopt program selftest` · `docs` · `help page commands` · `help reference pages` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC7 AC9 AC11 · the `ci-census` plant's depth-two flow tree, split flow tree and two glob trees, the failing case staged by a flow `<child>` from the outermost key, a flow read ending at the line's end and an alias counted at any `*` · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of a repaired unit's clause. (b) splits clauses the
  repaired units carry whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3,
  the precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Which key does `<child>` name for a token two or more levels below its block?** Options: (a) the
  innermost key holding the token, which 83 S2's flow rule already gives; (b) the block's direct child,
  76 S2's literal wording, with 84 AC3 changed to `workflow:rules`. (b) fails 84 AC3 as written; veto 1
  discards it. RESOLVED (agent, 2026-10-27, delegated): (a), S6. widens: none · relaxes: none
- **F3 — Which plant rows earn a build at `6bd68c6e3`, now the built reader gives every reading S7 to
  S12 ask for?** Options: (a) build a row's plant only where a staged break of the reader moves no
  existing case and turns the row's tree red, so S7, S9 and S11, and hold S8, S10 and S12; (b) build
  every plant row, S7 to S12; (c) build none and keep S3 alone. (b) adds S8's tree to a break 84 AC3
  already reds, S12's trees to the one loop 84 AC1 and AC3 already red, and S10's tree, which no break
  of the flow read turns red: 86 §8 F2 and 75 §8 F2 vetoed that kind of plant under the charter's yagni
  and class rules. (c) leaves the depth, line-break and node-start branches of the flow read with no red
  case, which the charter's gate rule vetoes. RESOLVED (agent, 2026-12-14, delegated): (a), the one
  surviving option. options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 81 to 86, 19 MEDIUM and 11 LOW
  findings batched in one unit.
- rev-2 · 2026-10-27 · §3 · the hands-off edges to units 95 and 96, the mirrors of the
  consumes-from edges their specs declare, promoted from the spec audit of units 87 to 91;
  no scope or criterion moved.
- rev-3 · 2026-12-13 · section 3 Edges · the consumes-from edge to `TOOL-dLinkedLibrary-85`, the
  mirror of its rev-3 hands-off by the brief 2026-12-13-prompt-TOOL-dLinkedLibrary-85-rev3-brief, F2:
  S16's sibling cannot turn 85's extent red; no scope or criterion moved.
- rev-4 · 2026-12-14 · §1, §2 S1 to S30 and its row table, §3 and its Edges, §4, §5, §6 AC1, AC2, AC4
  to AC6, AC8, AC10 and AC12 to AC30 dropped, AC3, AC7, AC9 and AC11 rewritten, §7, §8 F3 added and
  resolved, §10 · re-read at `6bd68c6e3` by the brief 2026-12-14-prompt-TOOL-dLinkedLibrary-91-rev4-brief.
  R1: units 81 to 88 are CLOSED; S1, S2, S6, S8, S10 and S12 to S16 are held by the built tree, S5 and
  S17 to S29 are moot, and S3, S7, S9 and S11 stay. R2: S4 and S30 retire, their work a landing or a
  line in a CLOSED unit; S3 becomes a change to `help/`, S7, S9 and S11 changes to a fixture, and every
  other row a line in this unit's own ledger. R3: S2's cite of 87 AC1 to AC3 reads 87 AC1 and AC2, 87's
  S3 held by 82's case; no row names 86's CRLF S2; S3's paragraph names `flow` and `[ ]` with a space
  reading `flow`, as 88 built. R4: 81's `${{ if }}` cases of `FX_CI_APPLIED_BLOCKS` hold S1's trees and
  85's `fold-sibling` of `FX_CI_STATES` holds S16; the trees of S7, S9 and S11 are new; no BOM tree
  constant is at the head; the page holds 86's two paragraphs and not S3's. R5: the hands-off to unit 95
  reads true of S6's rule and S11's alias test as 83 and 84 built them, and of S11's glob plants; the one
  to unit 96 reads true of S3's paragraph alone, now at this unit's pass; no kept row overlaps unit 90 or
  94 beyond the file all three write. Mirrors moved: unit 95's consumes-from edge and §1, and unit 96's
  S3, S4, S10, S11, S16, S17 and S19. Rows that stay to build: S3, S7, S9 and S11, observed by AC3, AC7,
  AC9 and AC11; the unit does not retire.

## 10. Reuse audit

The seams extended are the `ci-census` plant's constants `FX_CI_DEFAULT_LINES` and `FX_CI_JOB_WIDE`, run
by `tools/memory-tree/adopt_program.py#check_ci_census_plant` between the plain jobs
`tools/memory-tree/adopt_program.py#FX_CI_PLAIN_JOBS` names, rather than a constant and loop of this
unit's own; and the census paragraphs of `help/adopt.md` that 86 S3 and S9 added, beside which S3's sits.
No reuse scout record of dLinkedLibrary names this unit. The lookup `reuse_lookup.py` is absent from the
tree at `6bd68c6e3`, as unit 81 rev-5 records, so no ranking is re-run; the seams are read from the code
they extend, and no other seam fits.

Recall terms used: `python tools/memory-recall/query.py "how does the census plant a gitlab flow tree whose indirection sits deeper than the default line" --terms "census ci-job gitlab flow alias reference child plant default_lines job_wide glob node-start"`.
At `6bd68c6e3` the query raised an `AttributeError` inside `tools/playbook/instruction_units.py` while it
loaded, so no recall hit is recorded.
