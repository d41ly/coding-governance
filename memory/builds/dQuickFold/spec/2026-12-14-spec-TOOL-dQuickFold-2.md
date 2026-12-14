# TOOL-dQuickFold-2 — the unit harness's fold order runs the fold verb first, and the spec writer only on its refusal

**Status:** CLOSED · rev-1 · 2026-12-14 · node d · Tier-2 · base dccec423 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dQuickFold-2-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dQuickFold-2-1-acceptance-ledger.md) | log | — |
| [2026-12-14-prompt-TOOL-dQuickFold-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-1-brief.md) | research | TOOL-dQuickFold-1 TOOL-dQuickFold-3 TOOL-dQuickFold-4 |
| [2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief.md) | research | TOOL-dQuickFold-1 TOOL-dQuickFold-3 TOOL-dQuickFold-4 |
| [2026-12-14-review-TOOL-dQuickFold-1-closing-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dQuickFold-1-closing-diff-review-round1.md) | diff-review | TOOL-dQuickFold-1 TOOL-dQuickFold-3 TOOL-dQuickFold-4 |

<!-- /gen:spec-records -->

## 1. Goal

The `fold` order the unit harness returns after a committed pass tells the main loop to fold the
pass's deviation records with the memory-tree kit's fold verb first, and commit the spec alone when
it succeeds. The spec writer is rendered and spawned only when the verb refuses with its line saying
the spec writer folds the records. An editorial or additive fold then costs one command and one
commit, with no fold record and no agent.

## 2. Scope (IN)

- **S1** — The `fold` string in `tools/workflows/unattended-unit.js` gains, after its sentence
  `When it lists none, there is nothing to fold.`, a sentence naming the memory-tree kit's fold verb,
  `build_records.py fold <each listed record>`, run first over every listed record. Observed by AC1.
- **S2** — The same string gains the verb's success branch: on exit 0, `git add` the spec and commit
  it alone, `git commit -- <specPath>`, under the subject and trailer block the spec-writer route
  already names. Both branches read one constant for that subject and trailer block. Observed by AC2.
- **S3** — The spec-writer route, from `write a fold record at` through the end of its trailer
  sentence, is kept byte for byte, and is now opened by the condition that the verb refused with a line saying
  the spec writer folds the records, or that the kit has no `fold` verb. A last sentence orders that
  any other refusal is acted on as its line says, with no agent spawned. Observed by AC2 and AC3.
- **S4** — Everything else the harness returns and logs at BASE is kept: the opening sentence, the
  listing sentence, `foldOwed`, the `fold: ordered` and `fold: none —` log lines, and `nextAction`.
  Observed by AC3 and AC4.
- **S5** — The docs. The `The fold order` bullet of `tools/workflows/README.md`, and the intro bullet
  and the section `The fold order after a pass` of `help/deviation-close.md`, say the verb runs
  first and the spec writer only on its refusal. Observed by AC5.
- **S6** — `tools/workflows/unattended-build.test.sh` gains arms over the new wording beside the
  FF3 arms. NOT OBSERVED by a criterion of its own: it is the suite arm declared on the `New arm:`
  line in §7, which the main loop observes RED on BASE and GREEN after, at the close.

## 3. Non-goals (OUT)

- The fold verb itself, its refusal predicate, its §9 line and its fixture: `TOOL-dQuickFold-1`.
- A new `args` key carrying the verb's install path. The parent `tools/workflows/unattended-build.js`
  is outside this build's file ownership, and the order names the verb as it already names
  `gov_record.py new deviation`, by kit and file name (§4).
- The main-loop carriers. `tools/unattended/VERBS.template.md` says a `fold` return is acted on as it
  says, then `launching the spec writer is the act`; `tools/unattended/` is a brief non-goal. The
  sentence stays true for the refusal route and defers to the order for the rest. Follow-up: one
  clause there naming the verb, for the session that owns `tools/unattended/`.
- Removing the spec writer from section-rewriting folds; the deviation record grammar and join.
- Any change to when a fold is owed (`foldOwed`) or to the record listing.

### Edges

- **consumes-from** `TOOL-dQuickFold-1` — the verb `build_records.py fold <record>…` over several
  records of one unit. It exits 0 having written the spec's rev bump and its §9 line, committing
  nothing. On a record whose `Departs from` sections would need rewriting it exits non-zero with one
  line naming the record and saying the spec writer folds it (brief D2), having written nothing.
  Without it the order names a verb the kit lacks, and every fold takes the spec-writer route by
  S3's kit-skew clause.
- **consumes-from** `TOOL-dQuickFold-1` — the verb's paragraph on the help page that documents
  folds. This unit rewrites only the intro bullet and the section `The fold order after a pass` of
  `help/deviation-close.md`, after unit 1 is built.

## 4. Design

### Where the code was read

| What | Where |
|---|---|
| The `fold` string and `foldOwed` | `tools/workflows/unattended-unit.js@a0bc65e7:635-655` |
| The `fold:` log line | `tools/workflows/unattended-unit.js@a0bc65e7:656-659` |
| The no-paths rule of the file header | `tools/workflows/unattended-unit.js@a0bc65e7:39-41` |
| A kit verb named by file, `gov_record.py new deviation` | `tools/workflows/unattended-unit.js@a0bc65e7:487-489` |
| A kit verb named by file, `handoff.py facts` | `tools/workflows/unattended-unit.js@a0bc65e7:259` |
| The parent's spelled install paths, `CHECKLIST` | `tools/workflows/unattended-build.js@3b4ea369:686` |
| The FF3 and FF14 arms, and `read_fold` | `tools/workflows/unattended-build.test.sh@aa9e9b21:1499-1531` |
| The suite's owner opt-in | `tools/workflows/unattended-build.test.sh@aa9e9b21:13-16` |
| The kit README's fold bullet | `tools/workflows/README.md@8929f415:832-846` |
| The help page's intro bullet and fold section | `help/deviation-close.md@f1afc54f:11-13`, `help/deviation-close.md@f1afc54f:42-61` |
| The main-loop carrier's fold sentence | `tools/unattended/VERBS.template.md@39765b60:1389-1391` |

### The order

The harness stays one straight line: one new constant and one longer string concatenation, no new
definition. The constant holds the commit tail both branches name, so the subject is spelled once:

```js
// TOOL-dQuickFold-2 S2 - THE FOLD COMMIT'S SUBJECT AND TRAILER, read by both branches of the order.
const foldCommit = 'under the subject `records(' + cfg.unitId + '): fold <n> deviation record(s)`, ' +
  'ending in the trailer block `Pass: none` beside `Co-Authored-By:`.'
```

The order's text, with `<B>` the build folder, `<u>` the unit id, `<from>` the `passFrom` or `<rev>`,
`<sha>` the pass commit, `<S>` the `specPath` and `<C>` the constant above. The bracketed clause is
present when `passBase` was given, as at BASE:

> Fold this pass's deviation records into its spec beside the next dispatch, never before it, or
> before the build's close where no dispatch follows[, once the pass's worktree is merged back].
> List them with
> `git diff --name-only --diff-filter=A <from> <sha> -- ':(glob)<B>build/*-build-<u>-deviation-*.md'`.
> When it lists none, there is nothing to fold. Otherwise run the memory-tree kit's fold verb over
> every listed record first, `build_records.py fold <each listed record>`, at the repository root;
> it spawns no agent. Where it exits 0, `git add` the spec and commit it alone,
> `git commit -- <S>`, <C> Where it refuses with a line saying the spec writer folds the records,
> or the kit has no `fold` verb, write a fold record at `<B>prompts/<date>-prompt-<u>-fold.md`,
> numbered `-fold-2` and on past the first. It holds `**Serves:** research <u>`,
> `**Caused-by:** <u>`, `## The brief` and no `## The prompt`. Its Goal opens `FOLD:` and names
> each listed record by its path; its other four sub-heads are copied from the build's brief.
> Render the spec writer on it as a revision's is rendered, with
> `--input spec=<S> --input prompt=<that record>`, and spawn it in the background. When it
> returns, `git add` the spec and the fold record and commit those two alone,
> `git commit -- <S> <fold record>`, <C> Where it refuses with any other line, act on that line
> and spawn no agent.

The spec-writer route keeps every byte it has at BASE, from `write a fold record at` through the end
of the trailer sentence, because the spec-writer route's tail now reads `<C>` and `<C>` is that
tail's text. Only its opening changes, from `Otherwise` to the refusal condition. The string carries
no double-quote character, since the suite's `read_fold` reads the JSON value up to the first one.

**Why the verb is named by file.** The file header rules that this harness spells no install path:
paths arrive in `args`. The parent spells its own (`CHECKLIST`), and it is outside this build's
ownership. The harness already names kit verbs to the main loop by kit and file name: the
proceed-recorded order calls `gov_record.py new deviation` the memory-tree kit's record door, and
the main loop resolves the kit's path as it does there. The verb ships in the same kit directory as that door.

**Why the kit-skew clause.** `tools/workflows/` and `tools/memory-tree/` are separate kits, so an
adopter can carry this harness with a memory-tree kit that has no `fold` verb. Its argparse error is
then not the refusal line, and without the clause that fold would never be made. With it, the fold
takes the BASE route.

**Why any other refusal spawns no agent.** The other refusals the spec brief asks of unit 1 are a spec whose rev is not the
departed rev, a §9 that already names the record (a retry), records of two units, and a record that
does not read as a deviation. A spec writer spawned on a retry folds the record twice, which is the
idempotence class unit 1's refusal exists to stop. The brief keys the fall-through on the one
refusal line (Items 2, D3).

**Timing is unchanged.** The order still runs beside the next dispatch and never before it. The
verb is fast, so the fold commit usually lands before the next pass returns, and
`git commit -- <S>` commits that path alone, as the BASE route's commit does.

### The probe (read by AC1 to AC4)

Saved by the builder under the run's scratch directory as `fold-probe.js`. It evaluates the harness
as the suite's `run_wf` does, with stub hooks, and prints each log line and the `fold` value as JSON:

```js
const fs = require('fs')
const src = fs.readFileSync(process.argv[2], 'utf8').replace(/^\s*export\s+const\s+meta\s*=/m, 'const meta =')
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
const args = { repo: '/r', slug: 'tBFix', scratch: '/s', unitId: 'A-tBFix-1', specPath: 'mem/builds/tBFix/spec/s1.md',
  briefPath: 'b1', driver: 'bash drv.sh', ground: 'G. goes under /s. ', checklist: 'CK', mode: 'unattended' }
const ret = process.argv[3] ? JSON.parse(process.argv[3])
  : { committed: true, sha: '1'.repeat(40), base: '2'.repeat(40), why: '', summary: 's' }
new AsyncFunction('args', 'agent', 'parallel', 'pipeline', 'phase', 'log', 'budget', 'workflow', src)(
  args, async () => ret, async () => [], async () => [], () => {}, (m) => console.log('log:' + m), {}, async () => ({}))
  .then((r) => console.log('fold:' + JSON.stringify(r.fold)))
```

The BASE copy is what `git show` prints for `tools/workflows/unattended-unit.js` at `dccec423`,
saved beside it. The probe was run over that copy while this spec was written: it printed the BASE
order and `fold: ordered`, and for an uncommitted return it printed `fold:undefined` with
`fold: none — the builder committed nothing`.

### Files touched (estimate)

- `tools/workflows/unattended-unit.js` — the constant, the order text, one comment line.
- `tools/workflows/unattended-build.test.sh` — the new arms beside the FF3 arms.
- `tools/workflows/README.md` — the `The fold order` bullet.
- `help/deviation-close.md` — the intro bullet and the section `The fold order after a pass`.

### Alternatives rejected

- **A new optional `args` key, `foldVerb`, spelled by the parent.** It is how `checklist` and
  `passLegs` travel, but the parent is outside this build's ownership, and the key with no parent
  passing it would be a dead branch.
- **Deriving the kit path from `cfg.checklist`.** It reads the memory-tree directory off the
  `gotchas.py` path, which holds only while the checklist keeps that shape. A regex over another
  argument's prose is a second contract nobody declared.
- **The spec writer on any non-zero exit.** It spawns an agent on a retry the verb refused as already
  folded, and the brief keys the fall-through on the one refusal line.
- **Running the verb inside the harness.** The harness reads no file and runs no command; the main
  loop acts on what it returns.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `foldCommit` | JS `const` in a workflow script | none: the lexicon's functions pattern grades definitions, and a `const` holding a string is none |

## 5. Production-readiness checklist

- **security** — The order is built from `specPath`, `slug`, `unitId` and two shape-checked shas,
  as at BASE. The verb's operands are the paths the main loop's own `git diff` lists, never a field
  an agent returned, so no agent text reaches the instruction channel
  (`agent-output-interpolated-into-an-instruction`).
- **perf / scale** — The harness adds string work only. The main loop runs one verb call and one
  commit per fold in place of a fold record, a render and a spec-writer spawn.
- **error / empty / loading states** — An empty listing folds nothing, as at BASE. A refusal naming
  the spec writer, and a kit with no `fold` verb, take the BASE route. Any other refusal is acted on
  as its line says, with no agent.
- **observability** — The `fold` string names the verb, and the log lines are as at BASE. The fold
  commit's subject is the same under both routes; the absence of a fold record under `prompts/` is
  what tells a verb fold from a spec-writer fold.
- **risks** — Unit 1's refusal line must say the spec writer folds the records (brief D2), or every
  section-rewriting fold reads as `any other line` and is not made. The edge in §3 states it, and the
  deviation join's `not folded into its spec` line names any record left unfolded at the bar.
- **testing** — The probe in §4 for AC1 to AC4, and the `New arm:` in §7, observed RED on BASE and
  GREEN after by the main loop at the close.
- **migration** — None. A pass committed before this unit carries the BASE order in its return, and
  the next return carries the new one.
- **user docs** — `help/deviation-close.md` and `tools/workflows/README.md` (S5).

## 6. Acceptance criteria

- **AC1** — When `node fold-probe.js tools/workflows/unattended-unit.js` runs with no return argument,
  the printed `fold` value holds `build_records.py fold <each listed record>`, and its offset is
  below the offset of `--input spec=` followed by the probe's spec path. The value holds the substring
  `there is nothing to fold. Otherwise run the memory-tree kit's fold verb`, and carries no escaped
  double quote.
  Red when: the order names no verb, names the spec writer's render first, or carries a `"`.
- **AC2** — When the AC1 probe runs, the value holds three spans in this order. The first is
  ``Where it exits 0, `git add` the spec and commit it alone, `git commit -- mem/builds/tBFix/spec/s1.md`, under the subject `records(A-tBFix-1): fold <n> deviation record(s)` ``.
  The second is
  ``Where it refuses with a line saying the spec writer folds the records, or the kit has no `fold` verb, write a fold record at``.
  The value ends with the third, `Where it refuses with any other line, act on that line and spawn no agent.`
  Red when: the fold record is ordered without the refusal condition, or the verb's branch commits
  a fold record.
- **AC3** — When the probe runs over `tools/workflows/unattended-unit.js`, and over the BASE copy
  that `git show` prints for that path at `dccec423`, the BASE value's span from `write a fold record at`
  through its end is a substring of the new value. The BASE value's prefix through
  `there is nothing to fold.` is the new value's prefix, byte for byte. Both hold for a second pair
  of runs whose `args` carry `passBase` and `writes`.
  Red when: a byte of the spec-writer route, the opening or the listing sentence moved.
- **AC4** — When the probe runs over both files with the return
  `{"committed":false,"sha":"","why":"w","summary":"s"}`, each prints `fold:undefined` and the log
  line `fold: none — the builder committed nothing`. With no return argument, each prints the log
  line `fold: ordered`.
  Red when: the change touched `foldOwed` or a log line.
- **AC5** — When `grep -n 'build_records.py fold'` runs over `tools/workflows/README.md` and
  `help/deviation-close.md`, each prints a line inside the fold-order bullet and inside the section
  `The fold order after a pass` respectively. The help page's intro bullet no longer says the
  harness orders the spec writer for every fold.
  Red when: either doc still describes the spec writer as the only route.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `workflow script syntax` · `unattended-build self-test` · `spawn-guard self-test` · `verifier fan-out self-test` · `tier2-review self-test` · `review-join self-test` · `policy fixtures` · `docs` · `help reference pages` · `help page commands` · `line length` · `lexicon naming predicates`

New arm: `tools/workflows/unattended-build.test.sh` · covers AC1 AC2 AC3 · `has` arms over `read_fold` of the FF3 child call: the verb sentence right after `there is nothing to fold.`, the exit-0 branch, the refusal condition opening `write a fold record at`, and the closing other-refusal sentence; its failing case is the BASE harness, where none of the four is present · none

The suite carries the owner's opt-in, so the close observes its new arm RED by the AC1 to AC3
probe over the BASE copy, and the suite runs only on the owner's typed grant. The merge bar runs
once at the close, after every unit is terminal.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft.

## 10. Reuse audit

The seam this unit extends is the `fold` order of `tools/workflows/unattended-unit.js`
(`tools/workflows/unattended-unit.js@a0bc65e7:635-655`, TOOL-dFreeFlow-3 S4), and the verb it names is
`TOOL-dQuickFold-1`'s. `python tools/codebase-map/reuse_lookup.py "order the main loop to fold
deviation records into a spec without spawning an agent"` ranked `build_records.py`'s `read_record`,
`write_record` and `read_records` as seams, which are unit 1's to extend, and named no existing seam
that orders a fold without an agent. The way of naming a kit verb to the main loop is reused from
the same file's `gov_record.py new deviation` order, not invented. `gotchas.py --for-paths` over the
files touched selected `agent-output-interpolated-into-an-instruction`, answered in §5. The recall
query ranked TOOL-dFreeFlow-3's spec first, which §4 cites.

Recall terms used: `python tools/memory-recall/query.py "how does the unit harness order the spec fold of deviation records" --terms "fold order deviation record spec writer unit harness nextAction Pass none rev bump revision log"`
