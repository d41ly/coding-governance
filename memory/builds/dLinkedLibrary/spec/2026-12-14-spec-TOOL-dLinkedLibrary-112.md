# TOOL-dLinkedLibrary-112 — the red-fix door derives its Rerun line from the gate ledger, green only where the leg ran whole at or after the fix

**Status:** CLOSED · rev-1 · 2026-12-14 · node a · Tier-2 · base 3ebf5bc6 · streams tooling · order 1 · ratified 2026-12-14

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dLinkedLibrary-112-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-112-acceptance-ledger.md) | journal | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-112-red-fix-25.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-112-red-fix-25.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-112-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-112-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-112-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-112-spec-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

Round 2 of the closing diff review confirmed, as its finding 3 (BLOCKER, class
`criterion-asserts-what-its-own-command-cannot-show`), that red-fix record
`memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-4-red-fix-22.md` certified the
`codebase-map kit selftest` leg fixed from arms called by hand, while the leg's byte-identity arm
stayed red (`memory/builds/dLinkedLibrary/reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md`).
The instance was repaired by `bfb0b7ed6`. The class lives in the door: `--rerun` is free text, so a
record says whatever its writer typed.

This unit makes the door write the `Rerun` line itself, from the one store that records a whole leg
run: the bar runner's gate ledger. The line reads green only where the ledger shows the leg passed
whole at or after the fix commit, and reads OWED, due at VERIFYING, everywhere else. A held self-test
leg, which the gate guard refuses before VERIFYING, therefore records OWED in a form unit 114 reads back.

## 2. Scope (IN)

Preconditions this unit calls and does not build, each read at `3ebf5bc67`:

| Precondition | Where | The shape this unit relies on |
|---|---|---|
| the door | `tools/memory-tree/build_records.py#write_red_fix` | validates `--leg`, `--red-line`, `--commit` and `--rerun` as non-empty, resolves the commit, requires a `Red-fix:` trailer naming the leg, derives `Files` and `Commit`, and writes `Rerun` from the flag as typed |
| the record reader | `tools/memory-tree/build_records.py#read_red_fix` | the fields under their own names; `Rerun` is required by the kind row and graded for presence only, as J6 of `tools/memory-tree/build_records.py#check_red_fix_join` |
| the gate ledger | `tools/run-gates/run-gates.sh@3ebf5bc6:6046` | `<git dir>/gate-ledger.tsv`, one row per leg, nine TAB-separated fields: name, seconds, status, input key, ended-at, run, full, manifest_blob, head; a run carries forward every row it did not measure, so a row is the leg's LAST execution in this worktree |
| the ledger's dir | `tools/run-gates/run-gates.sh@3ebf5bc6:129` | `git rev-parse --git-dir`, the worktree's own git dir |
| the status values | `tools/run-gates/run-gates.sh@3ebf5bc6:6081` | `ok` on a first-attempt pass, `retried` only where a retry exited 0, any other value a red |
| the git reader | `tools/memory-tree/routed_commits.py#run_git` | `may_fail=True` returns None on a non-zero exit |

- **S1** — `write_red_fix` takes no `rerun` argument. It writes `Rerun` from a new
  `derive_rerun(root, leg, sha)`, which reads the ledger row of `leg` through a new
  `read_ledger_row(root, leg)`. The value is the GREEN form where the row's status is `ok` or
  `retried`, its head is `sha` or a descendant of it, and that head is an ancestor of or equal to
  `HEAD`. Every other reading writes the OWED form, its reason naming which: no ledger file or no row
  for the leg, a red status, a head that precedes or is not descended from the fix, a head off
  `HEAD`'s history. Observed by AC1.
- **S2** — The Rerun grammar, this unit's contract with TOOL-dLinkedLibrary-114, and its one parser.
  Observed by AC2.

  ```text
  green · run <run id> · head <40-hex>
  OWED · VERIFYING · <reason>
  ```

  `read_rerun(value)` returns `("green", run, head)`, `("owed", "VERIFYING", reason)` or
  `("legacy", value)` for any other text, the records written before this unit among them. A legacy
  value never parses as green.
- **S3** — The door's `--rerun` flag is retired, deleted from the `new red-fix` parser and from its
  callers, so no writer can type a Rerun value. Observed by AC3.
  **Readers:**
  by name: `help/red-fix-lane.md`, `memory/HYGIENE.md`, `tools/memory-tree/HYGIENE.template.md`,
  `tools/govkit/usage.toml`, `tools/memory-tree/build_records.py`,
  `tools/memory-tree/check-memory-hygiene.test.sh`, `tools/policy/check_policy.py`.
  by value: NO VALUE READERS — no code compares, counts or derives from the flag's text;
  `check_red_fix_join` grades the `Rerun` field's presence alone (J6).
- **S4** — A fixture plant, `red-fix-rerun`, added to `tools/memory-tree/build_records.py#PLANTS`.
  In a scratch repository holding a commit before the fix, the fix carrying the trailer, a child of
  the fix and a side-branch descendant of the fix, it plants a ledger under the repository's git dir
  per case and runs the door: a row `ok` at the child; a row `retried` at the child; a row `fail` at
  the child; a row `ok` at the commit before the fix; a row `ok` on the side branch; no ledger file.
  It then parses each written value, and the Rerun text of the red-fix-22 record as a legacy value.
  It prints `build-records: PASS red-fix-rerun` or one `FAIL` line per case that did not hold.
  Observed by AC1 and AC2.
- **S5** — The `red-fix-join` plant and the `DOOR_ARGV` row for `red-fix` call the door with the
  flags S3 leaves. The plant's J6 case keys on the derived `Rerun` line, which in its fixture
  repository, holding no ledger, is the OWED form. Observed by AC4.
- **S6** — The text that describes the door says what it now writes: the module's `THE RED-FIX KIND`
  paragraph in `tools/memory-tree/build_records.py`, the command and the `Rerun` row of
  `help/red-fix-lane.md`, and the red-fix sentence of the hygiene catalogue, edited in
  `tools/memory-tree/HYGIENE.template.md` and its installed copy `memory/HYGIENE.md`. Each names
  the two forms, the ledger as the source and VERIFYING as where an OWED leg is due. Observed by AC5.

## 3. Non-goals (OUT)

- Refusing anything at the close. Reading the OWED form back and refusing a run whose red-fix leg
  was never seen green is TOOL-dLinkedLibrary-114.
- Running a leg from the door. A door that starts a suite runs it inside a pass, which the gate
  guard refuses before VERIFYING (section 8 F1).
- Rewriting the red-fix records already tracked. They are frozen, and `read_rerun` reads them as
  legacy values.
- The codebase-map gate and its template, and the arm that compares the pair: TOOL-dLinkedLibrary-113.
- Any change to the gate ledger's grammar or its writer in `tools/run-gates/run-gates.sh`.
- The protocol and verb pages of the unattended kit.

### Edges

- **hands-off** `TOOL-dLinkedLibrary-114` — the `OWED · VERIFYING` form, the `green · run` form and `read_rerun`, which its close-time check reads, with `read_ledger_row` for the ledger half

## 4. Design

### The derivation

`read_ledger_row(root, leg)` asks `git rev-parse --absolute-git-dir` under `root` through
`run_git`, reads `gate-ledger.tsv` there as UTF-8, and returns the first row whose name field
equals `leg`, as `{"status", "run", "head"}` from the fields of those names in the ledger grammar
(`tools/run-gates/run-gates.sh@3ebf5bc6:6046`). A missing file, an unreadable one, a row short of
that grammar's fields or no row returns None. The runner writes the ledger in the
same per-worktree git dir (the precondition table), so the door reads the rows of the worktree the
fix was made in.

`derive_rerun(root, leg, sha)` grades that row in this order, the first match deciding:

| Reading | Rerun |
|---|---|
| None | `OWED · VERIFYING · no ledger row for the leg` |
| status neither `ok` nor `retried` | `OWED · VERIFYING · its last run was <status> at <head8>` |
| `git merge-base --is-ancestor <sha> <head>` exits non-zero | `OWED · VERIFYING · its last green at <head8> does not follow the fix` |
| `git merge-base --is-ancestor <head> HEAD` exits non-zero | `OWED · VERIFYING · its last green at <head8> is not on HEAD` |
| otherwise | `green · run <run> · head <head>` |

A head that is not 40-hex reads as no row. The ancestry test admits `head == sha`, the leg run green
over the fix commit itself.

### The contract with unit 114

The two forms of S2 are the whole contract, and `read_rerun` is their one reader, so 114 imports it
and never re-spells the grammar. The OWED form names VERIFYING alone, because that is the one phase
where both a pass leg and a held self-test can be run whole: the bar and, on the owner's typed opt-in,
the flagged bar. A green form is evidence the door read, so 114 may accept it without the ledger,
which matters when the close runs on another node.

### What it does not check

- That the ledger is honest. A ledger row is the runner's, and a hand-edited ledger writes a false green.
- That the green run graded the fix's tree rather than a later one. A head after the fix may carry
  other changes too; the form says the leg passed whole at a commit holding the fix, and no more.
- A flaky leg: `retried` counts as green, since the retry ran the leg whole and exited 0.
- A leg whose last run predates a later red. The ledger keeps one row per leg, so the door sees the
  last execution only, which is the reading S1 wants.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `tools/memory-tree/build_records.py#read_ledger_row` | function | `lexicon naming predicates` |
| `tools/memory-tree/build_records.py#derive_rerun` | function | `lexicon naming predicates` |
| `tools/memory-tree/build_records.py#read_rerun` | function | `lexicon naming predicates` |
| `red-fix-rerun` | fixture plant, a member of `PLANTS` | AC1 |

### Files touched (estimate)

- `tools/memory-tree/build_records.py`: S1, S2, S3, S4, S5 and the S6 docstring
- `tools/memory-tree/check-memory-hygiene.test.sh`: the RF31 door call without `--rerun`, and the new arm
- `tools/policy/check_policy.py`: the lane fixture's door call without `--rerun`
- `tools/govkit/usage.toml`: `--rerun=` out of the `build_records.py#new` row
- `help/red-fix-lane.md`: S6
- `tools/memory-tree/HYGIENE.template.md`: S6
- `memory/HYGIENE.md`: S6, the installed copy

### Alternatives rejected

- **A `--rerun` restricted to the leg's own argv and an exit code.** The door still cannot show the
  run happened, which is the finding's class.
- **A new `Seen` field beside a free `Rerun`.** Two fields for one fact, and the free one keeps the
  certificate the finding names.

## 5. Production-readiness checklist

- security — the door gains one read, a file under the repository's own git dir, parsed as TAB
  fields and never executed; the values it writes are a run id and a sha read from that file, and a
  head that is not 40-hex reads as no row, so no ledger text reaches the record unchecked.
- perf / scale — one `rev-parse`, one small file read and a `merge-base` call per ancestry test, per record.
- error / empty / loading states — a missing or malformed ledger writes the OWED form, never a refusal,
  so a fresh worktree can still record a fix.
- observability — the record's `Rerun` line is the observation, and the door's `wrote` line names the record.
- risks — a run that relied on typing `--rerun` gets an argparse error naming the flag; every
  tracked caller is in Files touched.
- testing — the `red-fix-rerun` plant and the updated `red-fix-join` plant.
- migration — none; tracked records keep their text and parse as legacy.
- user docs — `help/red-fix-lane.md`, S6.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/build_records.py --fixture --plant red-fix-rerun` runs, it
  exits 0 printing `build-records: PASS red-fix-rerun`, the `ok` and `retried` cases each write a
  `Rerun` opening `green · run`, and the `fail`, before-the-fix, side-branch and no-ledger cases each
  write one opening `OWED · VERIFYING`.
  Red when: the door writes green from a red row, from a row whose head precedes the fix or is off `HEAD`.
- **AC2** — When the same plant runs, its parse cases print `read_rerun` returning `green` for the green
  value, `owed` for an OWED value and `legacy` for the Rerun text of
  `memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-4-red-fix-22.md`.
  Red when: a hand-typed value parses as green.
- **AC3** — When `python tools/memory-tree/build_records.py new red-fix --build tKinds --unit ARCH-tKinds-1 --leg x --red-line x --commit HEAD --rerun x`
  runs, it exits 2 naming `--rerun` as unrecognized, and `git grep -n -e "--rerun" -- tools help memory/HYGIENE.md`
  prints nothing.
  Red when: the flag is still accepted, or a caller or a page still spells it.
- **AC4** — When `python tools/memory-tree/build_records.py --fixture --plant red-fix-join` runs, it exits
  0 printing `build-records: PASS red-fix-join`.
  Red when: the J6 case keys on the old typed Rerun text and stages nothing.
- **AC5** — When `grep -c "OWED · VERIFYING" help/red-fix-lane.md memory/HYGIENE.md tools/memory-tree/HYGIENE.template.md`
  runs, each file counts at least one line, and `grep -n "gate-ledger.tsv" help/red-fix-lane.md` names
  the ledger as the Rerun line's source.
  Red when: a page still describes `Rerun` as the command and result the writer typed.

## 7. Gates

`memory hygiene` · `memory-hygiene self-test` · `policy fixtures` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `docs` · `help page commands` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC1 AC2 · a `--fixture --plant red-fix-rerun` call beside the `red-fix-join` one, its failing case staged by `derive_rerun` reading the status field alone · none

## 8. Open questions

- **F1 — Where does the Rerun value come from?** Options: (a) the door derives it from the gate
  ledger's row for the leg; (b) the writer types the leg's own argv and an exit code, which the door
  checks against the manifest; (c) the door runs the leg itself. (c) starts a suite inside a pass,
  which the gate guard refuses before VERIFYING (section 3). (b) is still an assertion the door cannot
  show, which is the class the finding names, so it fails section 1's goal (veto 1).
  RESOLVED (agent, 2026-12-14, delegated): (a), the one survivor.
  options: (a) derived from the gate ledger · pick: (a) derived from the gate ledger · admitted-by: principle.p18
  widens: none · relaxes: none
- **F2 — Is the hygiene catalogue's red-fix sentence edited here?** It names `--rerun` and calls
  `Rerun` the command the writer typed, both false once S1 and S3 land. Options: (a) edit it through
  the kit template `tools/memory-tree/HYGIENE.template.md` and its installed copy, the sentence
  restating this kit's own record grammar; (b) leave it, the catalogue then naming a flag no door
  takes. (b) leaves a carrier sentence false about the tool it documents, which the charter's
  one-fact practice refuses. The edit states a record grammar the kit's door owns and moves no rule;
  this mandate's units TOOL-dLinkedLibrary-3 and TOOL-dLinkedLibrary-52 edited the same template's
  record and check sentences the same way (`b4199ec1c`, `7ff956656`).
  RESOLVED (agent, 2026-12-14, delegated): (a), the one survivor, the edit limited to the red-fix
  sentence.
  options: (a) the catalogue's red-fix sentence edited · pick: (a) the catalogue's red-fix sentence edited · admitted-by: principle.p18
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft, from the spec brief 2026-12-14-prompt-TOOL-dLinkedLibrary-112-spec-brief,
  items R1 and R2, closing finding 3 (BLOCKER) of the review record
  2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2, read at the head `3ebf5bc67`.

## 10. Reuse audit

No existing seam fits a derived leg verdict for a record: nothing in the memory-tree kit reads the gate
ledger today, and the only readers of it are the runner's own dispatch and lineage modes and
`tools/run-gates/profile_bar.py`. The seam extended is the door itself,
`tools/memory-tree/build_records.py#write_red_fix`, with its plant table `PLANTS` and the
`red-fix-join` plant beside it, and the git reader `tools/memory-tree/routed_commits.py#run_git` the
door already imports. No reuse scout record names this unit. `python tools/codebase-map/house_index.py`,
run at `0305f1b7e`, listed no primitive reading `gate-ledger.tsv`; its `common_git_dir` primitive
answers the common dir, and the ledger sits in the worktree's own git dir, so it does not fit.
The recall query below, started at `0305f1b7e`, printed nothing before this pass returned, so it
answered no why-question here; the regrounding step of `doc.build-method#m7-regrounding` re-runs it from the line below.

Recall terms used: `python tools/memory-recall/query.py "how does a red-fix record show its leg was rerun green after the fix" --terms "red-fix record Rerun leg gate-ledger whole run held selftest VERIFYING owed door"`
