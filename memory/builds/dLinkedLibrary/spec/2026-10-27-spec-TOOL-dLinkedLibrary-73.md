# TOOL-dLinkedLibrary-73 — the CI census reads a block scalar across blank lines and as a list item

**Status:** CLOSED · rev-3 · 2026-12-08 · node d · Tier-2 · base 5fede642 · streams tooling · order 23 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-73-deviation-731.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-73-deviation-731.md) | deviation | — |
| [2026-12-08-build-TOOL-dLinkedLibrary-73-acceptance-ledger.md](../build/2026-12-08-build-TOOL-dLinkedLibrary-73-acceptance-ledger.md) | log | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-73-1-prompt-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-73-1-prompt-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-73-2-spec-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-73-2-spec-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-73-alignment-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-73-alignment-brief.md) | journal | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-73-build-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-73-build-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-74 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 54 to 64
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md`) confirmed
finding **id 39 at HIGH**, report item **H6**. No other id shares the item.

Rev-2 of `TOOL-dLinkedLibrary-63` S1 read a block scalar "up to the first line indented no deeper than the
key". Under that rule a blank line, of indent zero, ends a `|` or `>` block that YAML continues, and a list
item that is itself a block scalar, `- |` under `script:`, the common GitLab multi-line form, is unread. A
`script: |` holding `npm ci`, a blank line and `npm publish` would read `importable`.

At the run branch's head the census reads neither layout wrong: a job's text is every line under its head,
blank lines kept (section 2, divergences). This unit pins that extent with plant jobs of both layouts, so a
reader that narrows it, as units 77 and 78 restate the reader, goes red. It repairs `TOOL-dLinkedLibrary-63`
and builds one step after it (order 23).

## 2. Scope (IN)

Preconditions this unit calls and does not build, each re-read at the run branch's head `5aef448ab`.
Landed by `TOOL-dLinkedLibrary-8`, CLOSED: the census reader
`tools/memory-tree/adopt_program.py#read_ci_jobs`, its GitLab job heads (a top-level key outside
`tools/memory-tree/adopt_program.py#GITLAB_KEYS`) and GitHub job heads (the least-indented children of
`jobs:`), and its nested `read_block`, which lowercases a job's head and every following line until the
first line that is non-blank, no comment, and indented no deeper than the head; the fixture
`tools/memory-tree/adopt_program.py#run_fixture` and the record reader
`tools/memory-tree/adopt_program.py#read_build_records`. Landed by `TOOL-dLinkedLibrary-51` (CLOSED at
`3998d5c99`): `tools/memory-tree/adopt_program.py#derive_ci_line`,
`tools/memory-tree/adopt_program.py#CI_REFUSE_PATTERNS`, `npm publish` and `cargo publish` among its
entries, `tools/memory-tree/adopt_program.py#read_ci_grant`, the plant list
`tools/memory-tree/adopt_program.py#PLANTS` holding `ci-census`, and the plant's tree, states and check
`tools/memory-tree/adopt_program.py#FX_CI_TREE`, `tools/memory-tree/adopt_program.py#FX_CI_STATES` and
`tools/memory-tree/adopt_program.py#check_ci_census_plant`, which runs `core.py adopt census` and demands
one record per job `FX_CI_STATES` names. Landed by `TOOL-dLinkedLibrary-63` (merged at `ebc27b934`, CLOSED at
`014f91342`): the GitLab files of `FX_CI_TREE`, `FX_CI_STATES` keyed `TOOL-dLinkedLibrary-63 AC<n>`, the
`default:` join over `tools/memory-tree/adopt_program.py#GITLAB_DEFAULT_KEYS`, and the refusals over
`tools/memory-tree/adopt_program.py#CI_OPAQUE_KEYS`, `tools/memory-tree/adopt_program.py#CI_CREDENTIAL_WORDS`
and `tools/memory-tree/adopt_program.py#CI_VARIABLE_RE`, which this unit leaves unchanged;
`tools/memory-tree/adopt_program.py#FX_CI_DEFAULT` stays as landed. Landed by `TOOL-dLinkedLibrary-47`: the
`adopt program selftest` leg of `tools/gate-legs.json`, which runs every plant.

Divergences at the head. Rev-2's S1 and S2 are built: `read_block` breaks only on a non-blank line, so a
blank line inside a block scalar is kept, and a `- |` item's lines, indented past the job head, are lines
of the job. No block-scalar reader of unit 51's exists; `read_block`'s indentation is the extent, as unit
63's rev-3 records. Probed in process at `5aef448ab` over S1's texts: `read_ci_jobs` gave
`blank-script` `npm publish`, `item-script` `cargo publish` and `blank-run` `npm publish`; with `read_block`'s
`ln.strip() and` clause removed, all three gave no reason. Rev-2's AC1 and AC2 are staged regression checks.

- **S1** — The plants. `FX_CI_TREE`'s `.gitlab-ci.yml` gains a job `blank-script` whose `script: |` holds
  `npm ci`, a blank line, then `npm publish`, and a job `item-script` whose `script:` list holds `- npm ci`
  then a `- |` item holding `cargo build`, a blank line, then `cargo publish`. Its
  `.github/workflows/ci.yml` gains a job `blank-run` whose step `run: |` holds `npm ci`, a blank line, then
  `npm publish`. Each blank line is empty. Observed by AC1 and AC2.
- **S2** — The states. `FX_CI_STATES` gains the key `TOOL-dLinkedLibrary-73 AC1` holding
  `.gitlab-ci.yml#blank-script` and `.github/workflows/ci.yml#blank-run`, each `refused: npm publish`, and
  the key `TOOL-dLinkedLibrary-73 AC2` holding `.gitlab-ci.yml#item-script`, `refused: cargo publish`.
  The comments above `FX_CI_TREE` and `FX_CI_STATES` and the docstring of `check_ci_census_plant` name
  this unit's criteria beside units 51's and 63's; the check's code is unchanged. Observed by AC1 and AC2.

## 3. Non-goals (OUT)

- The reader: `read_ci_jobs` and its nested `read_block` are unchanged.
- Which keys a dialect's job runs: unit 63's S1, unchanged.
- The opaque-step keys and their plant jobs: `TOOL-dLinkedLibrary-71` and `TOOL-dLinkedLibrary-72`.
- Flow scalars split over lines and other YAML forms the census does not read: the census stays a text
  reader, as unit 63's section 3 keeps it.
- The page: the `ci-job` row of `help/adopt.md` section "1. `adopt census`" reads "a line of the job",
  which the head's extent already honours.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-63` — the whole-job extent of `read_ci_jobs`'s nested `read_block`, which S1 and S2 pin (id 39)
- **hands-off** `TOOL-dLinkedLibrary-77` — the `blank-script` and `item-script` plant jobs, whose key header and list-item header unit 77 restates to YAML's grammar without narrowing the extent (id 34 of the spec audit of units 65 to 74)
- **hands-off** `TOOL-dLinkedLibrary-78` — the per-line reading of a block the plant jobs pin, which unit 78 folds and joins before matching (id 35 of the spec audit of units 65 to 74)

## 4. Design

### Evidence

- Rev-2 of unit 63's S1: "a block scalar (`|`, `>`, with or without a chomping indicator) up to the first
  line indented no deeper than the key".
- YAML's block-scalar chapter: empty lines inside a literal or folded block scalar belong to its content,
  and the block's indentation is set by its first non-empty line.
- `tools/memory-tree/adopt_program.py#read_ci_jobs`: the nested `read_block`'s break reads
  `ln.strip() and not ln.lstrip().startswith("#") and read_indent(ln) <= read_indent(lines[i])`.

### The plant jobs

```yaml
blank-script:
  script: |
    npm ci

    npm publish          # refused: npm publish
item-script:
  script:
    - npm ci
    - |
      cargo build

      cargo publish      # refused: cargo publish
```

### Rollout

Order 23, after `TOOL-dLinkedLibrary-71` and `TOOL-dLinkedLibrary-72`. All three write
`tools/memory-tree/adopt_program.py`, so BUILD-METHOD M6's clause 1 sequences the passes. This unit adds
three job names and two `FX_CI_STATES` keys, each spelled with `73` or a name neither sibling's spec
mints; it adds no constant, no plant and no help row. The `adopt program selftest` row of
`tools/run-gates/selftest-budgets.txt` does not move: the plant keeps one tree and one `core.py adopt
census` run, and the row's ESTIMATE is re-declared by the main loop's first reading of the leg, as the row
states.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 and S2

### Alternatives rejected

- **A block-scalar reader of its own.** The head's `read_block` already holds YAML's extent; a second
  reader would be a second extent.
- **A YAML library.** Unit 63's section 3 and unit 8's section 5 keep the census a text reader with no new
  dependency (M3 veto 2).

## 5. Production-readiness checklist

- security — pins the publish refusal against a reader that drops blank-line or list-item block lines.
- perf / scale — three records more in one census run.
- error / empty / loading states — none new: the reader is unchanged.
- observability — a refusal names the verb, as unit 51 states.
- risks — the staged break is a hand edit the builder reverts; the arm states it.
- testing — S1's jobs under `python tools/memory-tree/adopt_program.py --fixture --plant ci-census`.
- migration — none.
- user docs — none under `help/`: the page names a line of the job, and the extent is YAML's own.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` runs, its
  `TOOL-dLinkedLibrary-73 AC1` case holds: the GitLab job `blank-script` and the GitHub job `blank-run`
  each read `refused: npm publish`.
  Red when: the read stops at a blank line inside a block (staged).
- **AC2** — When the same plant runs, its `TOOL-dLinkedLibrary-73 AC2` case holds: the GitLab job
  `item-script`, whose `- |` item runs `cargo publish` after a blank line, reads `refused: cargo publish`.
  Red when: a list-item block scalar's lines are not read (staged).

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `kit epoch (shipped bytes move, the version moves)` · `adopt program selftest`

`python tools/check-spec-tokens.py --legs-for tools/memory-tree/adopt_program.py` at `5aef448ab` gives
broad guards only, `adopt program selftest` among them, so the join owes no leg. The line names the legs
the change reads: the kit epoch for the kit's shipped bytes, its version left to the lander, and the leg
that runs the plant. S1 and S2 add no code name, so the lexicon leg reads nothing new.

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 · the `ci-census` plant's `blank-script`, `item-script` and `blank-run` jobs; both criteria pass at the head's reader and are staged red by `read_block`'s `ln.strip() and` clause removed, so a blank line ends a block · none

What the arm does not check: a reader that reads `<key>: |` blocks but skips a `- |` item with no blank
line in it, since the staged break is the blank line; a `>` block's folding, unit 78's; and a block whose
first line is blank, which no plant job holds.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 54 to 64, id 39 (HIGH, item
  H6).
- rev-2 · 2026-10-27 · section 3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-77, TOOL-dLinkedLibrary-78, promoted from the spec
  audit of units 65 to 74; nothing else moved.
- rev-3 · 2026-12-08 · section 1 · section 2 preconditions, divergences, S1 and S2 rewritten, S3 removed ·
  section 3, Edges · section 4 · section 5 · section 6 AC1, AC2 · section 7 · re-aligned to `5aef448ab` by
  the brief 2026-12-08-prompt-TOOL-dLinkedLibrary-73-alignment-brief; `git log 5fede642..5aef448ab` over
  Files touched names units 8, 51 and 63, and unit 47 landed the leg that runs the plant. R1: the preconditions are written out by path and
  symbol; divergences named: rev-2's S1 and S2 are built by `read_block`'s whole-job extent, no
  block-scalar reader of unit 51's exists, and AC1 and AC2 become staged regression checks, probed in
  process at the head and under the staged break. R2: the plants restate to `FX_CI_TREE` and
  `FX_CI_STATES` as unit 63 left them, keyed by this unit's criteria; the reader edit is dropped. R3:
  every S-item cites units 51's and 63's landed symbols; the job names `blank-script`, `item-script` and
  `blank-run` and the keys `TOOL-dLinkedLibrary-73 AC1` and `AC2` are this unit's alone, no constant,
  plant or help row added; the `adopt program selftest` budget row does not move. Cites re-spelled by
  path and symbol, each section sign by name; Files touched holds no generated output and no watched
  path; the leg line is re-derived by `--legs-for`. Hand-off change: units 77 and 78 now consume the
  head's `read_block` extent and this unit's plant jobs, not a block-scalar reader this unit builds; the
  edge pairs do not move.

## 10. Reuse audit

The seam extended is `TOOL-dLinkedLibrary-51` S2's block-scalar reader in
`tools/memory-tree/adopt_program.py`, the one reader 63 S1 applies to every dialect. `python
tools/codebase-map/reuse_lookup.py "read a yaml block scalar by indentation including blank lines"`
ranked `read`, `read_text`, `read_conf` and `read_journal`, none a YAML reader, so no existing seam fits
beyond the census's reader.

Recall terms used: `python tools/memory-recall/query.py "how does a promoted high finding of a spec audit repair a unit at the next order step" --terms "spec-audit promoted high finding repairs order staged break conf reader row grammar census indirection"`
