# TOOL-dMendedMail-4 — the `driver-exhausted-by` plant owes the exhaustion row's pick tail

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-1 · base e0f261ed · streams tooling · order 1 · closes TOOL-dQuietDisk-46

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-build-TOOL-dMendedMail-4-deviation-10.md](../build/2026-12-23-build-TOOL-dMendedMail-4-deviation-10.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-4-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-4-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-4-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-4-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-4-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-4-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-4-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-4-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-4-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-4-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-4-6-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-4-6-spec-writer.md) | log | — |
| [2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md) | diff-review | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 |

<!-- /gen:spec-records -->

## 1. Goal

The budget plant `driver-exhausted-by` reds at steps 4 and 5 because its row check still owes
` · cause spend-cap` as the row's last field. TOOL-dSettledFork-1 gave every exhaustion row a
` · pick <ending>` tail after it. The plant's check owes that tail with the ending derived from the
module's own reader, so the case holds again with its intent kept.

## 2. Scope (IN)

- **S1** — In `tools/loop/budget.py#run_budget_plant`, the `driver-exhausted-by` branch reads the
  ending once after step 1 from `tools/loop/budget.py#read_ending` with `any_state=True`. The step 4
  and step 5 check then owes the row to end with ` · cause spend-cap · pick <that ending>`, and its
  miss text names the owed tail. Observed by AC1.
- **S2** — The case's `PLANTS` text says that spend-cap parks once under its derived pick, and that
  `lap` is a value the catalogue refuses. Step 6's miss text says the same. Observed by AC2.

## 3. Non-goals (OUT)

- The driver's row grammar: `derive_exhausted_tail` and `run_exhausted` in
  `tools/unattended/unattended.sh` stay as they are.
- The catalogue's `flow.on-exhausted` value set, and `tools/loop/budget.py#derive_ending`.
- Step 6's planted value `lap`, which stays a literal (§4, Alternatives rejected).
- Any other plant of the budget suite, `driver-exhausted` included. Its row check matches a
  substring, so the tail does not strand it.
- The help page: the plant's printed header is fixture output, not a user-facing surface.

### Edges

none

## 4. Design

### The cause, as observed

The plant was re-run alone on 2026-12-23 at `e63f57de`, whose `tools/loop/budget.py` blob equals
base `e0f261ed`'s. It printed `MISSED step 4` and `step 5`, each naming the parked row
`... · cause spend-cap · pick close-incomplete`, and exited 1. Step 6 held. The check that misses is
`rows[0].endswith(" · cause spend-cap")` at `tools/loop/budget.py@255b7cc0e70b:1183`.

The tail comes from `derive_exhausted_tail` in `tools/unattended/unattended.sh@7de7ef2f72af:10046`.
It writes ` · withheld policy` for `park-for-owner` and ` · pick <ending>` for every other ending.
`run_exhausted` appends it after the cause field at `tools/unattended/unattended.sh@7de7ef2f72af:10082`.
Commit `5fedb10051` (TOOL-dSettledFork-1) added it. That commit is an ancestor of `dcfa9270`, the
commit the held run 51049694464 read.

The prompt that framed this unit blamed the step 4 miss on `lap`. The run above shows otherwise:
the miss is at step 4, and step 6, the only step that reads `lap`, holds. The defect's class is still
a-spelling-change-strands-its-readers, but the spelling that moved is the row's tail.

### The check

After step 1 the branch reads the ending through the same function the driver's
`budget.py ending --build <slug> --any-state` call ends at (`tools/loop/budget.py#read_ending`).
It runs in-process at the plant repository, as step 1's `budget_state` call already does. The
ending is the third ` · ` field of the line it returns. On this plant the policy sets no
`flow.on-exhausted`, so the catalogue's default `best-effort-ending` applies
(`tools/policy/catalogue.toml@faf632bd8aca:897`). Every plant unit is open, so
`tools/loop/budget.py#derive_ending` answers `close-incomplete`.

Steps 4 and 5 owe one row whose end is ` · cause spend-cap · pick <ending>`, with the `spent` field
check unchanged. Because the ending is derived and not typed, a change to the default or to
`derive_ending` moves the owed tail with it. A change to the driver's tail shape still reds the
check, which is that check's job.

### Step 6 and its value

Step 6 plants `on-exhausted = "lap"` at `tools/loop/budget.py@255b7cc0e70b:1189`. The value was never
in the catalogue's set: `git log -S'"lap"' -- tools/policy/` finds no commit. The spec that built the
step says it stages the module refusing, and that a policy-reader refusal before `derive_ending` runs
still holds it
(`memory/builds/dWellOiledMachine/spec/2026-12-15-spec-TOOL-dWellOiledMachine-990.md@e6c43c535bf7:182`).
The ending this step exercises is therefore not a catalogue ending at all. It is a value outside the
set, which `budget.py ending --any-state` cannot answer. That is the case's intent and it holds
today, so only its words change.

### Alternatives rejected

- **Derive step 6's value from the catalogue's set.** The catalogue's allowed list and the set
  `derive_ending` accepts are the same three values (`tools/policy/catalogue.toml@faf632bd8aca:896`,
  `tools/loop/budget.py#derive_ending`). A value drawn from the set is one the module answers, so
  step 6 would red. The literal guards itself: if `lap` ever became legal to both readers, step 6
  would red instead of passing silently.
- **Mirror the `withheld policy` arm in Python.** The plant's ending is never `park-for-owner`. A
  second copy of the driver's tail rule is a fact in two places and has no case to exercise it.
- **Match ` · cause spend-cap · ` as a substring.** That stops pinning the tail, and a row whose
  pick disagreed with its ending would pass.

### Files touched (estimate)

- `tools/loop/budget.py`

## 5. Acceptance criteria

- **AC1** — When `python tools/loop/budget.py --fixture --plant driver-exhausted-by` runs, it prints
  `loop: fixture · driver-exhausted-by · held` and exits 0. Its step 4 line prints
  `ending close-incomplete` and `cause spend-cap`, and no line prints `MISSED`.
  Red when: the step 4 check still owes ` · cause spend-cap` as the row's end, so steps 4 and 5
  print `MISSED` naming ` · pick close-incomplete`, as observed at base on 2026-12-23. It is also red
  when the owed pick is typed rather than read from `read_ending`, and a change to the default ending
  leaves it stale.
  cost: a scratch repository and the driver, 20 seconds (PINNED, node d, 2026-12-23).
  figure: DERIVED — the owed pick is the ending `read_ending` answers at step 1.
- **AC2** — When `grep -n "a value the catalogue refuses" tools/loop/budget.py` runs, it prints the
  `driver-exhausted-by` entry of `PLANTS` and the step 6 miss text.
  Red when: the case text still describes `lap` as an ordinary ending, or only one of the two lines
  carries the words.

## 6. Gates

`memory hygiene` · `lexicon naming predicates` · `loop budget fixtures`

`loop budget fixtures` is held: it runs `--selftest` only on the owner's typed `slow suites:` line,
and is named OWED otherwise. No new arm: the plant already exists, and AC1 observes it directly.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §5 · folds `2026-12-23-build-TOOL-dMendedMail-4-deviation-10`, the pin on the
  measured cost of AC1.
