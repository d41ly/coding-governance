# TOOL-dWellOiledMachine-972 — unattended-unit's agent() prompt moves into its rendered PROMPTS region

**Status:** DEFERRED · rev-1 · 2026-12-06 · node a · Tier-2 · base 2513c881 · streams tooling · order 85 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

*No record names this unit.*

<!-- /gen:spec-records -->

## 1. Goal

The unit harness composes the builder's prompt in code, outside the unit registry, its grammar and
its budgets (gap-rt-20). TOOL-dWellOiledMachine-21 hands each harness script's prompts to its own
unit (its §8 F10). This unit moves unattended-unit's one prompt text into a rendered `PROMPTS`
region in the script itself, by the migration rule TOOL-dWellOiledMachine-968 §4 states.

## 2. Scope (IN)

- **S1** — unattended-unit's sections and units. One `## harness.unattended-unit.<key>` section for
  the prompt and one per fragment of §4 "This script's text", in the harness-prompt template spec 21
  S1 creates, under unit 968's R1 to R3, and the fixed text of each as rows of
  `tools/workflows/instructions.toml` under its R4. Observed by AC2, AC4.
- **S2** — The call site. The builder's `agent(` call takes a `renderHarnessPrompt(...)` result (spec
  21 S6, F7). `#PROMPT`, `#DRIVER_STEPS` and `#HANDED` hold no prompt prose: each chooses sections and
  fills slots. `cfg.ground`, the parent's rendered grounding text, is a slot value, and the script's
  check that it names `cfg.scratch` is unchanged. Observed by AC1, AC2.
- **S3** — The region. The script has no `.template.js`, so `render_playbook.py --render-scope
  messages` writes the `gov:harness-prompts` region into `tools/workflows/unattended-unit.js` itself
  (spec 21 S4). Observed by AC3, AC6.
- **S4** — The meaning kept. This script builds every unit of this build, so the pass changes no
  prompt's meaning: each recorded prompt equals today's but for the lines and marks unit 968's R3 and
  R4 force. Each `<!-- gov:fact key=... class=... -->` line keeps its bytes. Observed by AC5.
- **S5** — The suite re-pointed. Each arm of `tools/workflows/unattended-build.test.sh` whose needle
  spans a value line R3 adds reads the rendered prompt: the prebuild join arms and TP1 T2's paragraph
  cut first (§7). Observed by AC5.

## 3. Non-goals (OUT)

- Spec 21's interface and unit 968's migration rule, cited and never changed here.
- Text that is not a prompt: `log` lines, thrown errors such as the `ground` refusal, the label, the
  schema and the return's fields.
- The grounding text itself, which TOOL-dWellOiledMachine-969 renders in the build harness and this
  script receives as a value.
- Rewording the prompt.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-21` — the harness-prompt template, the `message` namespace, the unit form, the `messages` render scope that writes the region, and `renderHarnessPrompt` with its one-pass fill; unbuilt and ordered first
- **consumes-from** `TOOL-dWellOiledMachine-968` — §4 "The migration rule", R1 to R8, and its §8 F1 to F4, which this unit applies

## 4. Design

### Evidence

Read at base `2513c881`.

- Spec 21 §4 "The population at this base" counts unattended-unit at 1 `agent(` site, PINNED
  2026-12-06. Re-checked: the builder's call
  (`tools/workflows/unattended-unit.js@231cd419:500`), handed `#PROMPT`.
- `#PROMPT` opens with `cfg.ground`, then branches on a typed `builder`, on `passBase` for the
  worktree paragraph, on `facts` between paths and `#HANDED`, on `builder` again for the reading
  craft, then `#DRIVER_STEPS`, then `prebuild` for its paragraph, then the no-gate, bound and commit
  paragraphs, the last branching on `builder`. `#DRIVER_STEPS` branches three ways, attended, own
  worktree, and recorded.
- `#HANDED` writes two `<!-- gov:fact key=<key> class=<class> -->` lines, each followed by its fact's
  text.
- `tools/workflows/unattended-build.test.sh` evaluates this script as `C` with recording stubs and
  asserts on the recorded prompt. Its prebuild arms pin the joins on both sides of the prebuild
  paragraph (`tools/workflows/unattended-build.test.sh@4120508d:1436` and `@4120508d:1437`), and TP1
  T2 cuts the worktree paragraph out and compares the rest with the default attended prompt
  (`@4120508d:1528`). Outside the script, only that suite spells these phrases (`git grep -F` over
  `tools/`, 2026-12-06).

### This script's text

| Text | Site | Composed from | Variants (R2) |
|---|---|---|---|
| build | the builder's `agent(` | `cfg.ground`, the role line, the worktree paragraph, the documents line, `#HANDED`, the reading craft, `#DRIVER_STEPS`, the prebuild paragraph, the no-gate, bound and commit paragraphs, the checklist line | typed builder, `passBase`, `facts`, mode, `prebuild` |

The builder derives the full section list under R1 and R2, and AC2 holds the list and the call
equal both ways, so no count is pinned here.

### Inventory

| Identifier | Kind | Where |
|---|---|---|
| `harness.unattended-unit.<stage>`, `harness.unattended-unit.<name>` | section keys, `message.` members | the harness-prompt template |
| `unit.harness.unattended-unit.<stage-or-name>.<part>` | unit tags, 29 bytes (PINNED 2026-12-06) before the stage | `tools/workflows/instructions.toml` |

No code identifier is minted.

### Migration

None beyond the kit update: an adopter receives the region with the workflows kit.

### Files touched (estimate)

- `tools/workflows/unattended-unit.js` — S2, S3
- `tools/workflows/instructions.toml` — S1's units
- `tools/workflows/messages.json` — where the `messages` scope writes this kit's keys (spec 21 S4)
- `tools/playbook/templates/harness-prompt.template.md` — S1's sections
- `tools/workflows/unattended-build.test.sh` — S5
- `memory/map/generated/symbols.json` — the region's functions
- `memory/LIVE.md`, `memory/backlog/TOOL.md` and `memory/builds/dWellOiledMachine/README.md` — the
  index renders the close moves

### Alternatives rejected

- **Rendering the grounding text here from its key.** The build harness's section lives in that
  script's region, which this script cannot read; it arrives as `cfg.ground`.

## 5. Production-readiness checklist

- security — the brief and spec texts handed as facts are slot values filled once and never read
  again (spec 21 F13), so a spec holding `{unit}` is not expanded.
- perf / scale — one fill per unit pass; the prompt grows by one line per in-line value (unit 968 R3).
- error / empty / loading states — a missing declared slot throws naming the key and the slot (spec
  21 S6) before the builder spawns.
- observability — `--check-render --scope messages` names a drifted region by path.
- risks — every unit of this build is built through this script, so a broken render stops the run;
  AC5's probe and AC6's parse run before the pass commits.
- testing — AC1 to AC6, and §7's arm.
- migration — none, §4 "Migration".
- user docs — N/A — no page under `help/` quotes this prompt; `help/runtime.md` documents how a
  harness adds a message (spec 21 S9).

## 6. Acceptance criteria

- **AC1** — When `sed '/\/\* gov:harness-prompts \*\//,/\/\* \/gov:harness-prompts \*\//d' tools/workflows/unattended-unit.js | grep -cF -e 'THIS PASS BUILDS IN A WORKTREE OF ITS OWN' -e 'Build exactly ONE unit: ' -e 'NO GATE, SUITE OR BAR RUNS INSIDE THIS PASS' -e 'YOUR PRIMARY OBJECTIVE IS CODE WRITTEN AND COMMITTED' -e 'IN THAT SAME COMMIT, set this unit' -e 'Before your first write, read `git rev-parse HEAD`' -e 'This stage runs as the '`
  runs, it prints `0`.
  Red when: the prompt text is still composed in code outside the region.
  figure: PINNED, the same command prints `8` at base `2513c881`, measured 2026-12-06.
- **AC2** — When the sorted, de-duplicated key literals of the `renderHarnessPrompt('harness.unattended-unit.`
  calls outside the region of `tools/workflows/unattended-unit.js` are compared by `comm -3` with
  the template's `## harness.unattended-unit.` headings, it prints nothing, and
  `grep -cP "agent\(\s*[\x22\x27\x60]" tools/workflows/unattended-unit.js` prints `0`.
  Red when: a section no call renders, a call naming no section, or the `agent(` call handed a literal.
- **AC3** — When `python tools/playbook/render_playbook.py --check-render --scope messages` runs after
  the pass, it exits 0; after one `unit.harness.unattended-unit.` row's text changes, it exits 1
  naming `tools/workflows/unattended-unit.js`.
  Red when: a stale region passes.
- **AC4** — When `python tools/playbook/instruction_units.py schema` and
  `python tools/playbook/instruction_units.py grammar` run, neither prints a red naming a
  `unit.harness.unattended-unit.` tag.
  Red when: a unit is over its budget, untyped, or typed against its text.
- **AC5** — When unit 968's scratchpad probe, `node prompt-trace.js`, evaluates the base's script,
  read by `git show` at `2513c881`, and the pass's `tools/workflows/unattended-unit.js` with the
  build harness suite's child arguments, attended and unattended, typed and untyped, with `facts`,
  with `passBase` and with `prebuild`, and `diff` compares the two printed prompt traces, every
  changed line is a value line unit 968's R3 adds or a line differing only by its R4's code spans,
  and each `<!-- gov:fact` line is unchanged.
  Red when: the prompt loses, reorders or rewords a line, or a fact marker line moves.
  cost: one node run per argument set, seconds.
- **AC6** — When `node tools/workflows/check-workflow-syntax.js tools/workflows/unattended-unit.js`
  runs, it exits 0.
  Red when: the region does not parse, or a region line carries `git commit` with no ` -- `.

## 7. Gates

`policy fixtures` · `review-join self-test` · `spawn-guard self-test` · `tier2-review self-test` · `unattended-build self-test` · `verifier fan-out self-test` · `recall floor` · `recall floor arms` · `workflow script syntax` · `instruction units (schema, one fact)` · `instruction grammar (statement types, provenance lock)` · `instruction render (one renderer of record)` · `memory hygiene` · `lexicon naming predicates`

The legs the Files touched guards trip are derived by
`python tools/check-spec-tokens.py --legs-for <path>...` over §4's paths; the syntax and instruction
legs carry no guard and are named for the region and the units they read.

New arm: tools/workflows/unattended-build.test.sh · covers AC5 · the prebuild join arms and TP1 T2's paragraph cut re-pointed to the rendered prompt, staged against a prompt whose prebuild paragraph or worktree paragraph loses a line · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-06 · initial draft, by the brief
  2026-12-06-prompt-TOOL-dWellOiledMachine-964-migration-specs-brief.

## 10. Reuse audit

The seams extended are spec 21's harness-prompt template, `message` namespace, unit manifest,
`messages` render scope and `renderHarnessPrompt`, applied by unit 968's migration rule. The probe
`python tools/codebase-map/reuse_lookup.py "move a workflow harness agent prompt into a rendered prompt table with slots"`,
run 2026-12-06, ranked `load_workflows`, `derive_repository_slot` and `extract_prompt_marker`
(`tools/roles/roles_lib.py`), and `derive_slot_units` (`tools/playbook/overlay.py`); none renders a
harness prompt, so no existing code seam fits beyond spec 21's.

Recall terms used: `python tools/memory-recall/query.py "how does a workflow harness agent prompt
move into a rendered prompts region" --terms "harness prompt PROMPTS region renderHarnessPrompt slot
section units workflows template agent tier2-review migration"`
