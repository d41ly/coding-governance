# TOOL-aSharpLatch-3 — a review cannot name an existing bug class as new

**Status:** CLOSED · rev-2 · 2026-12-23 · node a · Tier-2 · base 2199c446 · streams tooling · order 3 · closes TOOL-aCountedHours-41

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aSharpLatch-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aSharpLatch-1-agent-ledger.md) | log | TOOL-aSharpLatch-1 TOOL-aSharpLatch-2 |
| [2026-12-23-build-TOOL-aSharpLatch-3-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aSharpLatch-3-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aSharpLatch-3-deviation-3.md](../build/2026-12-23-build-TOOL-aSharpLatch-3-deviation-3.md) | deviation | — |
| [2026-12-23-build-TOOL-aSharpLatch-3-widen-2.md](../build/2026-12-23-build-TOOL-aSharpLatch-3-widen-2.md) | widen | — |
| [2026-12-23-build-TOOL-aSharpLatch-3-widen-4.md](../build/2026-12-23-build-TOOL-aSharpLatch-3-widen-4.md) | widen | — |
| [2026-12-23-prompt-TOOL-aSharpLatch-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-1-brief.md) | research | TOOL-aSharpLatch-1 TOOL-aSharpLatch-2 |
| [2026-12-23-prompt-TOOL-aSharpLatch-1-fold.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-1-fold.md) | research | TOOL-aSharpLatch-1 TOOL-aSharpLatch-2 |
| [2026-12-23-prompt-TOOL-aSharpLatch-3-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-3-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aSharpLatch-3-2-builder.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-3-2-builder.md) | log | — |
| [2026-12-23-review-TOOL-aSharpLatch-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aSharpLatch-1-diff-review-round1.md) | diff-review | TOOL-aSharpLatch-1 TOOL-aSharpLatch-2 |
| [2026-12-24-review-TOOL-aSharpLatch-1-diff-review-round2.md](../reviews/2026-12-24-review-TOOL-aSharpLatch-1-diff-review-round2.md) | diff-review | TOOL-aSharpLatch-1 TOOL-aSharpLatch-2 |

<!-- /gen:spec-records -->

## 1. Goal

A review tests a `new:` class name only against the classes it was handed. A class that exists and was not handed passes
as new, and the record written from it replaces the old one. This unit hands the review every name on file, so it can
refuse the name and accept `class:<name>` for it.

## 2. Scope (IN)

- **S1** — The resume probe returns the name of every tracked record of the bug-class folder, and their count. It finds
  the folder from the memory root the project declares. Observed by AC3 and AC4.
- **S2** — The harness uses that list whole or not at all, by the rule the leg names follow. A folder with no record is a
  whole list of none. Observed by AC2.
- **S3** — The names join `classSlugs`. So `class:<name>` is legal for each, and the synthesis is handed them to choose
  from. Observed by AC1.
- **S4** — A `new:` name on file is refused. The refusal says that the record exists and that the finding is an instance to
  add to that file. Observed by AC1.
- **S5** — Without a whole list every `new:` is refused, and the log and RUN INTEGRITY say so. Observed by AC2.
- **S6** — `tools/workflows/README.md` states the list, the two refusals and the limits. Observed by AC5.

## 3. Non-goals (OUT)

- A check at the moment a record is written. This unit refuses the review's answer only.
- A retry of the synthesis. A refused set stays refused whole, as today.
- A caller argument for the memory root or for the names.
- Any row of `tools/workflows/instructions.toml` but the three named in section 4. That file belongs to another session.
- `REVIEW_SHAPE` and the review key. The probe's text is no part of the key, so saved lens files stay usable.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| `new:` is tested against `classSlugs`, the handed checklist's slugs, and `class:` is legal only for those | `tools/workflows/tier2-review.template.js#checkDisposition` |
| The probe returns `legs` and `legCount`, and an incomplete list reads as none | `tools/workflows/tier2-review.template.js@9dddcdce:3168` |
| The probe's step for the leg manifest is `unit.harness.tier2-review.probe-rest.p2` | `tools/workflows/instructions.toml@39598f36:319` |
| The template has no placeholder for the memory root | `tools/workflows/tier2-review.template.js` |
| The memory root is `MEMORY_ROOT` in `.memory-tree.conf` | `tools/memory-tree/gotchas.py#load_conf` |
| The harness is not rendered where no memory-tree kit is tracked | `tools/workflows/README.md`, "`MEMORY_TREE_DIR` is probed" |

### How the probe learns the memory root

**It reads `MEMORY_ROOT` from `.memory-tree.conf` at the top of the reviewed repository, when it runs.** That file is where
the memory tree's own tools read it. The harness is rendered only where the memory-tree kit is tracked, so an install that
runs the harness has the file. The probe already runs git and reads files under `{repo}`.

A missing file, a missing value or a failed command leaves both fields out. The list is then not whole, and S5 holds. No
default root is tried, since a wrong one would answer with an empty list and admit every name.

### The prompt rows

Three rows of `tools/workflows/instructions.toml` change, and no other:

| Row | Change |
|---|---|
| `unit.harness.tier2-review.probe-rest.p2` | loses its last line, the shape of the return |
| `unit.harness.tier2-review.probe-rest.p3` | new: step 6 and the shape of the return |
| `unit.harness.tier2-review.synth-classes-none.p1` | new: the RUN INTEGRITY line of S5 |

Step 6 does not fit in `p2` under the block budget of `tools/playbook/instruction_units.py#BUDGET_BYTES`. The texts:

```text
6. Read the MEMORY_ROOT value in {repo}/.memory-tree.conf, without its quotes, and run `git -C "{repo}" ls-files --
"<that value>/gotchas/"`. Return classes: the file name without `.md` of every line ending in .md but INDEX.md, in
order, and classCount: the number of those lines. No such line is classes: [] and classCount: 0. When the file or the
value is missing, or the command fails, leave both out.
Return JSON {commonDir, {shape}finds:[...], verifies:[...], skipped:[...], legs:[...], legCount, classes:[...], classCount}.

`Bug-class` records: the list of names on file did not arrive whole, so every new: disposition is refused.
```

The first text is two lines in the row, step 6 and the return. It is wrapped here. Its pathspec ends at the folder and
holds no star. The prompt is a string in the harness script, and the codebase map reads a slash before a star there as the
start of a comment, which would hide the functions after it.

- Both new rows carry `owner = "dWellOiledMachine"`, as every row of the file does. An owner outside the chain registry reds
  the instruction legs, as commit `4550f2a852` records.
- `synth-classes-none` needs its own section in `tools/playbook/templates/harness-prompt.template.md`, with no slot. It
  stands before `synth-dispositions`.
- Then `render_playbook.py --render-scope messages` renders the template's region, and
  `check-protocol-parity.test.sh --render` renders `tier2-review.js`. No region is edited by hand.

### The harness

1. The probe's schema gains `classes`, an array, and `classCount`, an integer. Both are optional, as `legs` is.
2. `readWholeList(list, count)` holds the rule that stands inline for `legs` today. It answers a copy of the list, or null
   where it is no array, its length is not `count`, or a member is no string, empty or repeated.
3. `legs` is that answer, with an empty list read as null, as now. `classesOnFile` is that answer as it stands, so an empty
   list is whole. A dead probe gives null for both.
4. The log says how many names are on file, or warns that the list did not arrive whole and every `new:` is refused.
5. `classSlugs` is the handed slugs, then `classesOnFile`, each name once.
6. RUN INTEGRITY carries `synth-classes-none` where `classesOnFile` is null, before the dispositions block.

`checkDisposition` tests a `new:` name in this order:

| Test | Answer |
|---|---|
| The name is outside the slug grammar | refused, as today |
| `classesOnFile` is null | refused: the names did not arrive whole, so no `new:` is legal |
| The name is in `classesOnFile` | refused: the record `<name>.md` exists, so the finding is an instance to add to that file; dispose it as `class:<name>` |
| The name is a handed slug | refused, as today |
| None of these | accepted |

The synthesis sees every name in the `Class` slugs line it already gets. That is what lets it answer rightly the first
time. In this repository the line grows by 209 names and about 8 KB (PINNED 2026-12-23).

A draft on a clone in the scratchpad, rendered by the two commands above, gave each verdict of AC1 on 2026-12-23. It also
gave AC2's for a short list, an absent one and an empty whole one.

### What this does not check

- That the probe copied the names truly. A list and a count that are wrong together pass, as for the legs.
- A record that is on disk and not tracked, or that another branch added.
- What kind a record is. The folder also holds invariants, and `class:` becomes legal for their names too. A `new:` record
  of that name would overwrite one just the same.

### Inventory

| Name | Kind | Cell | Lexicon answer |
|---|---|---|---|
| `readWholeList` | function in the template | `js.function` | OK |
| `classesOnFile` | constant in the template | none declared | not graded |
| `classes`, `classCount` | fields of the probe's return | none declared | not graded |
| `harness.tier2-review.synth-classes-none` | prompt section | none declared | not graded |

### Files touched (estimate)

- `tools/workflows/tier2-review.template.js`
- `tools/workflows/tier2-review.js`
- `tools/workflows/tier2-review.test.sh`
- `tools/workflows/instructions.toml`
- `tools/workflows/README.md`
- `tools/playbook/templates/harness-prompt.template.md`
- `memory/project/shell-role.txt`
- `memory/map/generated/symbols.json`

`tools/workflows/tier2-review.js` is rendered. The suite grows, so its row in `memory/project/shell-role.txt` needs a widen
record. The pass commit also carries the unit's own records and the indexes the pre-commit hook asks for.

### Alternatives rejected

- **A `MEMORY_ROOT` placeholder filled at render.** It copies a value the conf owns, and is stale until the next render
  where an adopter moves the root.
- **A caller argument.** Each caller would have to pass it, and one that did not would need a default.
- **`gotchas.py --front-matter`.** It reads the root itself, but leaves invariants out and reads untracked files.
- **A note in the prompt and no refusal.** The ask wants the name refused.

## 5. Production-readiness checklist

- security — No new write path. The probe puts a value of the reviewed repository's own tracked conf inside double quotes in
  one read-only git command.
- perf / scale — One git command more in a probe that already runs. The synthesis prompt grows by the names.
- error / empty / loading states — Missing or cut, the list refuses every `new:` and says so. Empty and whole, it refuses
  none.
- observability — One log line on every run, and one RUN INTEGRITY line where the list is not whole.
- risks — Under `unclassed: 'refuse'`, a run without the list has no form for a finding of a new class, so its set is
  refused whole. The brief chose that, as for the legs.
- testing — The suite's stubs return the list. No criterion runs a live agent.
- migration — A probe that returns neither field is read as no list. Nothing stored changes.
- user docs — `tools/workflows/README.md`. `help/loop.md` names the `new:` form only to tell it from another set, so it
  stays true.

## 6. Acceptance criteria

- **AC1** — When a node probe runs the rendered `tier2-review.js` with stubbed agents and a list holding `zeta-old`, which
  was not handed, three answers come back. `new:zeta-old` refuses the set and names `zeta-old.md` as the file to add an
  instance to. `class:zeta-old` is accepted. `new:fresh-class` is accepted.
  Red when: the names are left out of `classSlugs`, or the on-file test is cut from `checkDisposition`.
- **AC2** — When the probe's stub returns a list one short of `classCount`, a repeated name, a member that is no string, or
  neither field, `new:fresh-class` is refused. The log warns and the synthesis prompt holds the line of S5. With
  `classes: []` and `classCount: 0` it is accepted, with no warning.
  Red when: the list is taken without `readWholeList`, or an empty list is read as null.
- **AC3** — When the `resume:probe` prompt of that run is read, step 6 names `.memory-tree.conf` and `MEMORY_ROOT`, holds no
  root of its own, and the return line names `classes` and `classCount`.
  Red when: the step names a literal root instead of the declared one.
- **AC4** — When the `git ls-files` command of step 6 runs in a fixture repository whose conf says
  `MEMORY_ROOT="docs/mem"`, with two records and an `INDEX.md` tracked under that root's bug-class folder, it prints three
  lines, two of them records.
  Red when: the pathspec is built from any other root; it then prints none.
- **AC5** — When `grep -n "classCount" tools/workflows/README.md` runs, the paragraph it finds states the list, both
  refusals and that the root comes from the conf.
  Red when: the paragraph still calls `new:` a slug that is no handed slug and says no more.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`tier2-review self-test` · `unattended-build self-test` · `verifier fan-out self-test` · `review-join self-test` · `spawn-guard self-test` · `policy fixtures` · `playbook render selftest` · `memory hygiene` · `lexicon naming predicates` · `review-protocol parity (kit vs dogfood)` · `workflow script syntax` · `instruction units (schema, one fact)` · `instruction render (one renderer of record)` · `portability (shell lines only shrink)` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

The suite's shared `buildProbe` stub gains `classes: []` and `classCount: 0`. Without them every standing arm that answers
`new:` would be refused.

New arm: tools/workflows/tier2-review.test.sh · covers AC1 · the three answers over a list holding a name that was not handed; staged by the on-file test cut from `checkDisposition`, then by the names cut from `classSlugs` · FLOOR_ASSERTIONS up by the assertions added
New arm: tools/workflows/tier2-review.test.sh · covers AC2 AC3 · the four incomplete lists, the empty whole one and the probe's prompt; staged by `readWholeList` answering its list unread, and by an empty list read as null · FLOOR_ASSERTIONS up by the assertions added

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §4 The prompt rows · folds one deviation record:
  `2026-12-23-build-TOOL-aSharpLatch-3-deviation-3` (step 6 lists the folder and counts the lines ending in `.md`).

## 10. Reuse audit

The seam is the resume probe and the whole-or-not rule for `legs` in `tools/workflows/tier2-review.template.js`, which
TOOL-dFairHearing-8 and TOOL-dFairHearing-23 built. This build has no scout record. For the rule itself no existing seam fits,
since it stands inline. The second list makes it a function, `readWholeList`, in place of a copy. The suite's
`buildDisposingSynth` and `buildStubs` hold the new arms.

`gotchas.py --for-paths` over the touched files selects `degradation-known-but-unreported`, answered by S5,
`vacuous-any-over-an-empty-input`, answered by AC2's empty list, and `unvalidated-arg-reaches-an-agent-shell-line`,
answered in the security row. Recall also names `new-record-overwrites-the-one-of-its-name`, the class of this ask.

Recall terms used: tier2-review checkDisposition classSlugs new-class gotchas resume-probe legCount gateManifest memory-root
