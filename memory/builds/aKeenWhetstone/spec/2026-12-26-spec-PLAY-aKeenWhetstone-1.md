# PLAY-aKeenWhetstone-1 — the methodology record for continuous improvement of touched code

**Status:** CLOSED · rev-2 · 2026-12-27 · node a · Tier-2 · base 04dc1950 · streams playbook · records-only · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-26-build-PLAY-aKeenWhetstone-1-1-research.md](../build/2026-12-26-build-PLAY-aKeenWhetstone-1-1-research.md) | research | PLAY-aKeenWhetstone-2 |
| [2026-12-26-build-PLAY-aKeenWhetstone-1-2-methodology.md](../build/2026-12-26-build-PLAY-aKeenWhetstone-1-2-methodology.md) | log | — |
| [2026-12-26-build-PLAY-aKeenWhetstone-1-3-methodology-check.py](../build/2026-12-26-build-PLAY-aKeenWhetstone-1-3-methodology-check.py) | log | — |
| [2026-12-26-build-PLAY-aKeenWhetstone-1-4-acceptance-ledger.md](../build/2026-12-26-build-PLAY-aKeenWhetstone-1-4-acceptance-ledger.md) | log | — |
| [2026-12-26-build-PLAY-aKeenWhetstone-1-agent-ledger.md](../build/2026-12-26-build-PLAY-aKeenWhetstone-1-agent-ledger.md) | log | PLAY-aKeenWhetstone-2 PLAY-aKeenWhetstone-3 |
| [2026-12-26-build-PLAY-aKeenWhetstone-1-deviation-1.md](../build/2026-12-26-build-PLAY-aKeenWhetstone-1-deviation-1.md) | deviation | — |
| [2026-12-26-build-PLAY-aKeenWhetstone-1-role-metrics.tsv](../build/2026-12-26-build-PLAY-aKeenWhetstone-1-role-metrics.tsv) | log | PLAY-aKeenWhetstone-2 PLAY-aKeenWhetstone-3 |
| [2026-12-26-prompt-PLAY-aKeenWhetstone-1-1-orienter.md](../prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-1-1-orienter.md) | log | — |
| [2026-12-26-prompt-PLAY-aKeenWhetstone-1-2-prompt-writer.md](../prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-1-2-prompt-writer.md) | log | — |
| [2026-12-26-prompt-PLAY-aKeenWhetstone-1-3-orienter.md](../prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-1-3-orienter.md) | log | — |
| [2026-12-26-prompt-PLAY-aKeenWhetstone-1-4-prompt-writer.md](../prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-1-4-prompt-writer.md) | log | — |
| [2026-12-26-prompt-PLAY-aKeenWhetstone-1-5-researcher.md](../prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-1-5-researcher.md) | log | — |
| [2026-12-26-prompt-PLAY-aKeenWhetstone-1-6-prompt-writer.md](../prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-1-6-prompt-writer.md) | log | — |
| [2026-12-26-prompt-PLAY-aKeenWhetstone-1-7-builder.md](../prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-1-7-builder.md) | log | — |
| [2026-12-26-prompt-PLAY-aKeenWhetstone-1-brief.md](../prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-1-brief.md) | research | PLAY-aKeenWhetstone-2 |
| [2026-12-26-prompt-PLAY-aKeenWhetstone-1-spec-brief.md](../prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-1-spec-brief.md) | research | — |
| [2026-12-27-prompt-PLAY-aKeenWhetstone-3-fold.md](../prompts/2026-12-27-prompt-PLAY-aKeenWhetstone-3-fold.md) | research | PLAY-aKeenWhetstone-2 PLAY-aKeenWhetstone-3 |
| [2026-12-26-review-PLAY-aKeenWhetstone-1-diff-review-round1.md](../reviews/2026-12-26-review-PLAY-aKeenWhetstone-1-diff-review-round1.md) | diff-review | PLAY-aKeenWhetstone-2 PLAY-aKeenWhetstone-3 |
| [2026-12-26-review-PLAY-aKeenWhetstone-1-diff-review-round2.md](../reviews/2026-12-26-review-PLAY-aKeenWhetstone-1-diff-review-round2.md) | diff-review | PLAY-aKeenWhetstone-2 PLAY-aKeenWhetstone-3 |

<!-- /gen:spec-records -->

## 1. Goal

Write one design record that states what continuous improvement of touched code is, the rules the
evidence supports, the cycle that runs it without an owner turn, and how it fails. The plans of this
build and any later build then start from one sourced text instead of an opinion.

## 2. Scope (IN)

- **S1** — The methodology record exists at the path under Files touched, with the ten sections of
  §4 in order, each with a body. Observed by AC1 and AC2.
- **S2** — Its opening says it is a design record that binds nobody until a later build ships it.
  Observed by AC1 and AC2.
- **S3** — Every rule carries its evidence, every row id resolves in the research record, every link
  is one the research record holds, and a row read only as an abstract or a summary keeps that mark.
  Observed by AC1 and AC2.
- **S4** — The seven enumerable sections are tables whose required rows are present and whose cells
  are filled, so every class has a proof and every failure names a rule. Observed by AC1 and AC2.
- **S5** — The record is at most 24576 bytes. Observed by AC1 and AC2. PINNED: the brief's 24 KiB.
- **S6** — A checker beside the record grades S1 to S5 and proves each of its findings on a planted
  break. Observed by AC2, AC3 and AC4.
- **S7** — The record names no plan as the winner and does not fix when the cycle runs, because that
  is what the trial compares. Observed by AC5.
- **S8** — The unit writes nothing but those two files. Observed by AC6.

## 3. Non-goals (OUT)

- No plan, no trigger moment, no landing route and no trial. Those are units 2 and 3.
- No rule, kit, gate leg, role, policy key, hook or charter line. The checker is an instrument kept
  beside its record, and no leg runs it.
- No new research. A claim the research record does not hold is left out, not looked up.
- No edit to the research record. An error found in it is returned to the main loop.
- No meaning check. The checker grades shape and joins; whether a rule follows from its rows is the
  closing review's question.

### Edges

- **hands-off** `PLAY-aKeenWhetstone-2` — the rules, the cycle, the classes, the proof standard and
  the authority boundary every plan has to keep.
- **consumes-from** external — the research record of 2026-12-26, already committed in this build's
  folder. Without its rows no rule here has evidence.

## 4. Design

### The record's head

The title line is `# Methodology — continuous improvement of touched code`. Two lines follow it,
`**Serves:** log PLAY-aKeenWhetstone-1` and `**Caused-by:** PLAY-aKeenWhetstone-1`. Then this
sentence stands on one line:

> This is a design record. It binds nobody until a later build ships it.

One more sentence links the research record by its file name and says that E and G ids are its rows.

### How evidence is written

- An external row is cited as a shortcut link, `[E3]`, and never as a bare `E3`.
- Each cited E row has one definition line at the end of the file, `[E3]: <url>`. The URL is copied
  from that row's Source cell, so each address is typed once.
- A row whose Source cell carries a parenthesis naming `abstract` or `summary` is a marked row. Each
  citation of it is followed at once by the mark: `[E6] (summary)`. The set is derived from the
  research table and never listed by hand. At 04dc1950 it is E5, E6, E13 and E14.
- A gov fact is cited by its G id. A gov fact with no G row names the path that holds it.
- A figure is copied from its row and never rounded, combined or recomputed.

### The ten sections

Headings are `## <n>. <title>`. The column names and the required first cells below are the contract
the checker reads, spelled exactly so. A table may hold more rows than the required ones.

| n | Title | Form |
|---|---|---|
| 1 | Scope | prose and bullets |
| 2 | Rules the evidence supports | table: Id, Rule, Evidence |
| 3 | The cycle | table: Step, Takes in, Hands on, Who, Ends when |
| 4 | Classes of improvement | table: Class, Signal, Proof, Usual gain, Main risk |
| 5 | The proof standard | prose and bullets |
| 6 | Authority | table: Goes to the owner, Why |
| 7 | What makes the process fast and efficient | prose and bullets |
| 8 | Measures and stop rules | table: Measure, Taken by, Switches off when |
| 9 | How it can fail | table: Failure, Caught by |
| 10 | What is unknown | table: Unknown, Answered by |

**1 Scope.** An improvement makes code more compact, more efficient or faster, with behaviour
unchanged. A feature, a bug fix, a rename for taste and a style pass are not improvements. A bug met
on the way is handed to the route bugs already have.

**2 Rules.** One line each. The Id cell is R1, R2 and so on. These nine come first, in this order,
and the Evidence cell holds at least the rows named here. A further rule is allowed from R10 when a
row supports it.

| Id | Rule | Least evidence |
|---|---|---|
| R1 | measure before changing | E4, E5 |
| R2 | one improvement per commit, never mixed with a feature | E1, E8, E9 |
| R3 | green tests are not proof | E2, E3 |
| R4 | a speed claim is a difference between intervals, on the machine that took them | E6, E7 |
| R5 | keep it small | E8, E9 |
| R6 | look where change is frequent | E13, G14 |
| R7 | stop at a bound | E9, E10 |
| R8 | keep the losses | E14 |
| R9 | an improvement never repairs or removes a check that would judge it | E5 |

R7's text says the bound is a budget and not the first gain, because E5 reports that going on past
the first passing patch is what helped.

**3 The cycle.** Seven rows, in order: Notice, Qualify, Predict, Change, Prove, Keep or drop, Learn.
Who is `command` or `agent`, with the reason in a few words. Notice, Qualify, Prove, Keep or drop and
Learn are commands wherever a command can do them, since G13 prices an agent. Predict writes the
class, the observable, the expected gain and the reading that would drop the change, before Change
starts. Learn records a dropped candidate with its measurements as it records a kept one. The
section says that the moment the cycle starts is left to the plans.

**4 Classes.** Seven required rows, their Class cells spelled so: dead code, true duplication,
needless process spawns, repeated reads or parses, algorithmic cost, verbose code, stale flexibility.
Signal names something a command can print where one exists. Proof names which parts of section 5 the
class needs. Below the table one sentence says that deliberate inline copies between kits are not a
finding, and cites G9.

**5 The proof standard.** Four parts, each a bullet:

- old against new over the same inputs, with planted inputs that make the output change, so that a
  comparison which cannot fail is seen;
- repeated paired timing of old and new, reported as intervals, with the machine named;
- the suites the change can reach. G7 says when a suite may run, so the bullet states the
  constraint and leaves the moment to the plans;
- the rule against gaming, from E5: no cache that outlives a run, and no change to the test or the
  timer.

A class whose gain is size and not speed owes the first, third and fourth parts and a size measured
before and after.

**6 Authority.** The no-owner boundary is the strictly beneficial test of section 11 of
`memory/guides/UNATTENDED-PROTOCOL.md`, cited by path and G1 and pointed at, not restated. Four rows
are required, spelled so: a public surface; a gate or its threshold; a security, data or write
surface; a behaviour change. The last says "however good" in its Why cell. The section also says that
built work is not rewritten in place, citing G2.

**7 Fast and efficient.** One bullet for each of: when an agent is worth starting, with G13's
figures; cheap signals first; never look twice at bytes already looked at, keyed on content; share
the bar the change already pays for, citing G8 and G16; a budget per build; stop on a dry spell. G15
is cited for what a collision costs, as a measured fact and without choosing a landing moment.

**8 Measures.** At least four rows: yield per look, share of kept changes later reverted or fixed,
cost per kept change, and share of candidates dropped at Prove. Each Switches off cell holds a
reading and says whether it stops one class or the whole process. No source supplies a threshold, so
each figure there is written as `proposed` and is the owner's to set.

**9 How it can fail.** At least six rows: a wrong change passes green tests; a speedup that is a
cached answer or a changed timer; noise read as a gain; the process costs more than it returns; it
collides with a build in flight; churn that improves nothing measured. Caught by names one or more R
ids of section 2.

**10 What is unknown.** The rows of the research record's section 4 that bear on the method, and any
this record adds. Answered by is one of three values: the history replay, the real-code sample, or
not answered in this build. The first two are parts of the trial that `PLAY-aKeenWhetstone-3` runs.
The section ends by saying that the trial supplies the comparison and the owner chooses.

The verdict column of the research record's candidate table is not repeated as settled. The run
brief sends all four candidates into the trial again.

### The checker

One Python file, standard library only, run with no argument or with `--self-test`. It finds both
records beside itself by file name.

- `read_research(text)` returns each E and G row's id, its URLs and its mark, from the tables.
- `check_record(text, rows)` returns the findings, each a kind and a detail. It decides nothing else
  and prints nothing, so the self-test and the real run share it.
- `run_self_test()` applies each plant to an in-memory copy of the real record.

| Kind | Finding |
|---|---|
| opening | the sentence that binds nobody is absent above the first section |
| section | a heading is missing, extra, out of order or renamed, or its body is empty |
| table | a column, a required first cell or the content of any cell is missing |
| row-id | a rule cites no row, an E or G id has no research row, or an E id is written bare |
| link | a URL is not in the research record, a definition's URL is not in its own row, or a cited E row has no definition |
| mark | a citation of a marked row is not followed by its mark |
| rule-ref | a Caught by cell names no R id, or one that section 2 lacks |
| size | the text is over the S5 cap, counted as UTF-8 with LF line ends |

A section body is counted without heading lines, blank lines and link definitions. Ids are matched
with word boundaries, so E1 does not match inside E15. The plain run prints one
`methodology-check: <kind> · <detail>` line per finding, then one summary line. That line gives the
finding count and what it graded: sections, rules, row citations, links, classes and bytes. It exits
0 when clean and 1 on a finding. It exits 2 with a `REFUSING` line when a file is missing or the
research tables yield no E row or no G row.

The self-test first requires the unplanted record to be clean. Each plant must change the text, or
the self-test fails and names it. Each plant must then give a finding of its own kind. There is at
least one plant per kind, and four for `table`: a class with an empty proof, a class removed, a
required rule removed and a step removed. It fails when a kind in the table has no plant. It prints
one line per plant and a count, and exits 0 or 1.

The file opens with its `# **Serves:** log PLAY-aKeenWhetstone-1` and `# **Caused-by:**
PLAY-aKeenWhetstone-1` lines, reads and writes text as UTF-8, and says in its docstring what it does
not check: truth, relevance and tone.

### Inventory

| Name | Cell that grades it |
|---|---|
| `read_research`, `check_record`, `run_self_test` | `py.function`, snake, verbs of the declared table |
| the two file names | the recording-name grammar of hygiene check 5 |

### Files touched (estimate)

- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-1-2-methodology.md`
- `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-1-3-methodology-check.py`

### Bug classes

- `fixture-passes-by-finding-nothing` — a plant that no longer changes the text would pass while
  proving nothing.
- `vacuous-any-over-an-empty-input` — a table that parses to no rows would satisfy every per-row
  check.
- `inline-fence-swallows-the-rest-of-the-file` — the record quotes link and mark syntax in prose.
- `two-answers-to-one-question` — section 6 could restate the protocol's test instead of pointing
  at it.

### Alternatives rejected

- Inline links at every citation. Each address would be typed many times and use up the size cap.
- A hand-made check with `grep` and no checker. It cannot join a definition to its own row, and it
  leaves no planted break behind.
- A gate leg for the checker. The record is written once, and the build adds no gate.

## 5. Production-readiness checklist

- security — N/A — two files in a build folder; the checker reads two local files, opens no
  connection and writes nothing.
- perf / scale — the checker reads two small files once and starts no process.
- error / empty / loading states — a missing file or an unreadable research table is exit 2, never a
  clean run.
- observability — the summary line prints what was graded, so an empty population shows.
- risks — a rule can cite a row that does not support it, which no command sees; the closing review
  reads for it.
- testing — the checker's own `--self-test`.
- migration — N/A — nothing reads either file today.
- user docs — N/A — nothing a user runs changes, so no page under `help/` moves.

## 6. Acceptance criteria

`CHECK` stands for
`python memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-1-3-methodology-check.py`,
run from the repository root.

- **AC1** — When `CHECK` runs, it exits 0 and its summary line reports no finding, ten sections, at
  least nine rules, at least seven classes, and a byte count of 24576 or less.
  Red when: a section is empty, a rule has no row, a link is foreign, a mark is dropped, a class has
  no proof, or the record grows past the cap.
  figure: the counts are DERIVED at observation; the cap is PINNED from the brief.
- **AC2** — When `CHECK --self-test` runs, it exits 0 and prints one line per plant, with every kind
  of the §4 checker table among them.
  Red when: a finding kind has no plant, a plant leaves the text unchanged, or a plant gives no
  finding of its own kind.
- **AC3** — When a scratch folder holds copies of the checker and both records, and the word
  `(summary)` after one `[E6]` is deleted from the methodology copy, running the copied checker
  exits 1 and prints a `methodology-check: mark` line.
  Red when: the plain run does not reach the check the self-test exercises.
- **AC4** — When that scratch folder's research copy is emptied, running the copied checker exits 2
  and prints `REFUSING`.
  Red when: an empty research table reads as a clean record.
- **AC5** — When `grep -niE "winner|recommend|best plan|preferred plan"` runs over the methodology
  record, it prints nothing, and `grep -n "left to the plans"` prints a line inside section 3.
  Red when: the record picks a plan, or fixes the moment the cycle starts. The first command sees
  those words only; a pick in other words is the closing review's to find.
- **AC6** — When `git show --stat --format=%s <pass commit>` runs on the unit's pass commit, it lists
  the two files of §4 Files touched, the unit's deviation record, and two files the pre-commit hook
  renders and stages: the build README and this spec, each moved only inside its generated regions and
  the README's generated record count. The unit authors no other path.
  Red when: the pass writes a rule, a kit, a gate or another unit's file.

## 7. Gates

`memory hygiene` · `recall floor` · `recall floor arms` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates`

The close runs these. The unit adds and moves no gate arm: the checker's plants are its own
`--self-test`, which AC2 observes directly.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-26 · initial draft.
- rev-2 · 2026-12-27 · AC6 · folds 2026-12-26-build-PLAY-aKeenWhetstone-1-deviation-1: the pass
  commit also lists that record and the two files the pre-commit hook renders. No mechanism changes.

## 10. Reuse audit

No existing seam fits the record: the run brief's reuse field reports that no prior record holds a
code-improvement process, and that the nearest, Maintain's design rounds in the dClosedLoop build,
fix bookkeeping only. The record therefore points at section 11 of
`memory/guides/UNATTENDED-PROTOCOL.md` for its authority test and at the research record for its
evidence, and restates neither. This build has no reuse scout record.

No existing seam fits the checker either. `tools/check-spec-tokens.py` grades specs, and
`tools/memory-tree/research_returns.py` grades a declared kind line; neither joins a record's
citations to another record's table. The precedent followed is an instrument kept beside its record
under `build/`, as `memory/builds/dWitnessedBar/build/2026-11-22-build-TOOL-dWitnessedBar-1-replay.py`
is.

Recall terms used: maintain improvement refactor boy-scout left-shift ratchet discoveries-adopted
simplify debt efficiency touched-code autonomy.
