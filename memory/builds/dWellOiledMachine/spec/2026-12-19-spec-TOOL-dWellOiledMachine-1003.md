# TOOL-dWellOiledMachine-1003 — `budget.py disposition --build <slug> --item <tag>`: one read-only verb prints the path of the disposition record that releases an item, and Plan's ratification reads its fallback through it

**Status:** CLOSED · rev-1 · 2026-12-19 · node a · Tier-2 · base ce47cf6a0 · streams tooling · order 96 · advances TOOL-dWellOiledMachine-62 · closes TOOL-dDeclaredLoop-122
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1003-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1003-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1003-deviation-1640.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1003-deviation-1640.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-1003-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-1003-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

Plan's fallback witness is the owner's disposition record, judged by the commit that added it. No verb
prints that record's path, so `tools/runtime/ratify.py` finds no commit and reads every fallback as
`none`. A claimed build whose owner released the plan gate by a record is therefore held. This unit
builds the read in the loop kit's `budget.py`, and points `ratify.py` at it.

The scope is the folded item S8 of spec 5, with its criterion AC7, read whole at
`memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-5.md@6bc3085b:91-98`.

## 2. Scope (IN)

- **S1** — The verb. `tools/loop/budget.py#main` gains `disposition --build <slug> --item <tag>`, both
  flags required, beside `ending`. It answers from
  `tools/loop/adapt.py#read_newest_dispositions`, the reader `read_disposition_release` already stands
  on, and prints one line:
  - `loop: budget · disposition · <tag> · <word> · <path>`, exit 0, for the newest well-formed record of
    the build whose `Item` is the tag. The path is the record's own repository-relative `path`.
  - `loop: budget · disposition · <tag> · unrecorded`, exit 1, where the build holds none.

  A refused read exits 2 through `main`'s existing handlers, as `ending`'s does. The verb draws nothing
  and writes nothing. The module docstring's verb list, its exit paragraph and the usage line name it.
  Observed by AC1 and AC2.
- **S2** — The reader. `tools/runtime/ratify.py#read_disposition_path` runs
  `budget.py disposition --build <build> --item item.plan.exit` in place of the `loop_lib.py` call it
  makes today, which no kit answers. It returns the last field of that line, and None on any other
  output or exit, its reason on stderr as today. The new call is the only route to the path: the failing
  one does not stay beside it. The module docstring and the function's own name the new verb. Observed by AC3 and AC4.
- **S3** — The fixture's waiting checks become real ones. `check_disposition_verb` and `check_owed` are
  deleted from `tools/runtime/ratify.py`, with the `owed` word, its tally and its ask id. The four checks
  they wrapped each report `ok` or `FAIL`. The summary line reads `ratify: PASS — <n> failed` or
  `ratify: FAIL — <n> failed`. Observed by AC3 and AC4.
  **Readers:**
  by name: `tools/runtime/ratify.py`, whose cases `run_case_codex` and `run_case_crossing` call both
  functions, and the generated `memory/map/generated/symbols.json`, re-rendered by S5;
  by value: `tools/runtime/selftest.py`, whose `test_ratify` matches the prefix `ratify: PASS — 0 failed`,
  which both the old and the new summary line open with.
- **S4** — The selftest. `tools/runtime/selftest.py#test_ratify` also requires that no line of the whole
  run opens `ratify: owed`. Its docstring and the module docstring's `ratify.py fixture` entry stop
  saying that a fallback's own command waits for a verb. Observed by AC3 and AC4.
- **S5** — The pages and the render. The paragraph of `help/runtime.md` that opens "Not yet live."
  becomes one saying which verb the fallback reads its record through, and that a record not yet
  committed reads `none`. The budget section of `tools/loop/README.md` gains the verb, beside `count`.
  `memory/map/generated/symbols.json` is re-rendered by its generator. Observed by AC5.

## 3. Non-goals (OUT)

- The rest of folded spec 5. Its S1 to S7 are built at this base: the drain, the adapter, the witness
  rule, the plan gate's reader and the placement reader (`tools/runtime/ratify.py`,
  `tools/loop/breakpoints.py#read_plan_ratification`). S2 here changes the one call inside its S3.
- No `disposition` verb in `tools/loop/loop_lib.py`, and no disposition parser in the runtime kit.
- No change to the witness rule, the drain, or what any owner gate other than Plan's reads.
- No check that the owner wrote the record. A record anyone commits still releases the gate, as it does
  for `budget.py ending`.
- No row in `tools/govkit/usage.toml` and no entry in `help/loop.md`. The verb's reader is code, and
  `count`, its nearest sibling, is documented in the kit README alone.
- No edit to the CLOSED spec 5 (P19).

### Edges

- **consumes-from** external — the disposition record and its reader (TOOL-dDeclaredLoop-16, TOOL-dDeclaredLoop-31), and the witness rule of TOOL-dWellOiledMachine-5, CLOSED, all built at the base
- **hands-off** external — dRankedPlan, which arms `item.plan.exit` over `check_ratification_witness` and inherits a fallback branch that now answers

## 4. Design

### What is built already, and what is not

Read at base `ce47cf6a0`, 2026-12-19.

| Part | State |
|---|---|
| The reader of the newest record per item | built, `tools/loop/adapt.py#read_newest_dispositions`; each value carries `path` |
| `budget.py ending` | built, `tools/loop/budget.py#read_ending`; prints the word for one fixed item and no path |
| A verb printing a path | absent; `tools/loop/loop_lib.py#main` has no `disposition` arm either |
| The reader S3 of spec 5 gives the verb | built against the absent verb: `tools/runtime/ratify.py#read_disposition_path` runs `loop_lib.py disposition --hold item.plan.exit --build <slug>` and gets a usage error |
| The commit read, `git log --first-parent --diff-filter=A -1` | built, `tools/runtime/ratify.py#read_witness_commit`, unchanged here |

So the code at the base does not reach the path by another route. It makes a call that always fails,
and fails closed. S2 replaces that call.

### The flow after this unit

```
breakpoints.py list --build <slug>
  -> ratify.py check --build <slug> --request <key>
       intake receipt ratifies                 -> intake · <origin>
       budget.py disposition --build <slug> --item item.plan.exit
         ... · <word> · <path>    exit 0       -> C = the first-parent commit adding <path> -> the drain rule
         ... · unrecorded         exit 1       -> none
         anything else                         -> none, the reason on stderr
```

### The verb

```python
if argv[:1] == ["disposition"]:
    ...  # --build and --item, both required, as `count` declares them
    held = read_newest_dispositions(root, args.build).get(args.item)
    word = held.get("Disposition", "").strip("`") if held else "unrecorded"
    print(" · ".join(["%s: budget · disposition" % SAY, args.item, word] + ([held["path"]] if held else [])))
    return 0 if held else 1
```

`path` is last on the line so a reader can take the final field. The record name grammar admits no
` · `, so the split is safe. The reader lists tracked files only
(`tools/memory-tree/build_records.py#read_records`), so a record neither staged nor committed is
`unrecorded`. A staged one prints its path, and `ratify.py` then finds no commit and answers `none`.

### What changes for a live build

Today a claimed build with a plan-gate record reads `held`. After this unit it reads by the drain rule.
Neither shipped adapter's `prompt-submit` row reads `yes` at the base
(`tools/runtime/harnesses/claude-code.toml`, `tools/runtime/harnesses/codex.toml`), so each such record
reads `undrained` and the gate releases. That is RC-9's fallback, as spec 5 states it.

### The probe

The rule was run over this path in scratch, with `read_disposition_path` replaced in memory by a call
of `read_newest_dispositions` (PINNED 2026-12-19). The `crossing` case printed `fallback · before drain`
for the early build and `fallback refused · claude-code drained at` for the late one. The `codex` case
printed `fallback · codex undrained`. The plan gate of that case runs its own subprocess, which the
probe could not reach. `read_plan_ratification` returns `authorization` for an accepted fallback, so
the check `the plan gate releases` is expected to hold, and AC3 observes it.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `disposition` | `budget.py` verb | none |
| `disposition` | `PLANTS` member of `tools/loop/budget.py` | none |

No function is minted.

### Files touched (estimate)

- S1: `tools/loop/budget.py`
- S2, S3: `tools/runtime/ratify.py`
- S4: `tools/runtime/selftest.py`
- S5: `help/runtime.md`, `tools/loop/README.md`, `memory/map/generated/symbols.json`

No gate leg is added or re-guarded, so the rendered leg table does not change. No file here is on the
kickoff manifest's `watch:` line, so its stamp does not move.

### Alternatives rejected

- **The verb on `loop_lib.py`, as the ask spells it.** The fold withdrew that form: the as-built reader
  is `budget.py`'s, and a second verb over the same reader would be a second route (§8 F1).
- **A path field added to the `ending` line.** That line answers one fixed item, and the unattended
  driver parses it.
- **Keeping the `owed` tally for a later absent verb.** Nothing would produce it.

## 5. Production-readiness checklist

- security — the verb reads tracked records and opens no write path. The build and the tag are compared
  and never joined into a path or a command. `ratify.py` passes them as separate arguments, the build
  already held to a slug.
- perf / scale — one subprocess, replacing one that fails. It is bounded by `VERB_TIMEOUT_S` as today.
- error / empty / loading states — no record is `unrecorded`, exit 1; a refused read is exit 2; both
  leave the witness `none`, which holds the gate.
- observability — the verb's line names the record, and `ratify.py` keeps its stderr reason.
- risks — a claimed build held today by the failing call is released by its owner's record. That is the
  rule spec 5 states, and §4 says why it applies to both shipped adapters.
- testing — the criteria in §6 and the arms in §7.
- migration — N/A — no stored data changes shape.
- user docs — `help/runtime.md` (S5).

## 6. Acceptance criteria

- **AC1** — When `python tools/loop/budget.py --fixture --plant disposition` runs, it exits 0 and prints
  `held`. The plant commits two disposition records for `item.plan.exit` in two commits, and a later
  third record for another item. The verb prints the second record's word and path, exit 0, and
  `git log --first-parent --diff-filter=A -1` over that path names the commit that added it.
  Red when: the verb prints the older record's path, or the other item's.
- **AC2** — When the same plant, `--plant disposition`, asks for an item no record names, the verb
  prints `loop: budget · disposition · <tag> · unrecorded` and exits 1. With the driver's conf naming
  another records root, it prints `loop: budget · refused · records root:` and exits 2. The build's
  folder is byte-identical after every call.
  Red when: an absent record exits 0, a refused read is reported as `unrecorded`, or a call writes.
- **AC3** — When `python tools/runtime/ratify.py fixture` runs, it exits 0, prints `ratify: PASS — 0
  failed`, and no line opens `ratify: owed`. Four checks print `ok` that print `owed` at the base: the
  `codex` case's `check` line and its released plan gate, and the `crossing` case's two `check` lines.
  Red when: `read_disposition_path` calls a verb that does not answer, so the four checks print `FAIL`.
- **AC4** — When `grep -cE "loop_lib.py disposition|check_disposition_verb|check_owed|dDeclaredLoop-122"`
  runs over `tools/runtime/ratify.py` and over the kit's selftest module, it prints 0 for each.
  Red when: the failing call, a wrapper or a sentence about the absent verb is left beside the new route.
- **AC5** — When `grep -c "Not yet live" help/runtime.md` runs, it prints 0, and
  `grep -n "budget.py disposition"` prints a line of `help/runtime.md` and a line of
  `tools/loop/README.md`.
  Red when: the page still says the fallback cannot be read, or either document omits the verb.

## 7. Gates

`loop budget fixtures` · `runtime selftest` · `loop breakpoint fixtures` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/loop/budget.py · covers AC1 AC2 · the `disposition` plant, staged against a verb that takes the first record read for the tag rather than the newest · none
New arm: tools/runtime/selftest.py · covers AC3 · `test_ratify`'s run of every case with no `owed` line, staged against `read_disposition_path` running the absent `loop_lib.py` verb · none

What these gates do not check: that a record's writer is the owner, and that a path printed for a record
on an unmerged branch has a first-parent commit on the default branch, which spec 5 §5 states.

## 8. Open questions

- **F1 — Where does the witness rule learn the disposition record's commit?** Carried from spec 5 §8 F3
  at the folded blob, which the fold settled. (a) A loop kit verb prints the found record's path, and
  the rule reads the commit with `git log`. (b) `ratify.py` parses the records itself, a second parser.
  (c) The runtime kit declares an edge to the loop kit and calls the reader in process.
  RESOLVED (owner, 2026-10-29): (a). The fold then withdrew the ask on dDeclaredLoop, whose premise of a
  `loop_lib.py` verb did not land, and gave the verb to `budget.py`. So this unit's header closes
  TOOL-dDeclaredLoop-122: its need is met, and its accept line's outputs and exits hold under the verb
  name the fold chose.

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-1003-adopt-brief:
  spec 5's folded S8 and AC7 as S1, and the reader its S3 names as S2 to S5.

## 10. Reuse audit

The seams extended: `tools/loop/adapt.py#read_newest_dispositions`, the one reader of the record, which
`read_disposition_release` and so `budget.py ending` and the owner gates already stand on; the verb
table and error handlers of `tools/loop/budget.py#main`; the fixture's `write_disposition` use in the
`ending` plant; and `tools/runtime/ratify.py#read_disposition_path`, whose shape is kept and whose
command changes. The build's scout record `2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md`
found no seam for the witness reader, which spec 5 then built. No existing seam fits a path-printing
read: `ending` is the only verb over the reader, and it prints no path.

Recall terms used: `python tools/memory-recall/query.py "which verb prints the path of the owner's disposition record that releases the plan gate" --terms "budget.py disposition verb record path read_newest_dispositions read_disposition_release item.plan.exit ratify fallback drain first-parent commit"`
