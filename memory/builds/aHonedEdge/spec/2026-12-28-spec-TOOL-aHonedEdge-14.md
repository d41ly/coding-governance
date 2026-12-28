# TOOL-aHonedEdge-14 — the proof for a gate file is made simple and strict

**Status:** CLOSED · rev-2 · 2026-12-28 · node a · Tier-2 · base a030d58b · streams tooling · order 10

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md](../build/2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-16 |
| [2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv](../build/2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-16 |
| [2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md](../build/2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-16 |
| [2026-12-28-build-TOOL-aHonedEdge-14-acceptance-ledger.md](../build/2026-12-28-build-TOOL-aHonedEdge-14-acceptance-ledger.md) | log | — |
| [2026-12-28-build-TOOL-aHonedEdge-14-deviation-26.md](../build/2026-12-28-build-TOOL-aHonedEdge-14-deviation-26.md) | deviation | — |
| [2026-12-28-build-TOOL-aHonedEdge-14-deviation-27.md](../build/2026-12-28-build-TOOL-aHonedEdge-14-deviation-27.md) | deviation | — |
| [2026-12-28-build-TOOL-aHonedEdge-14-deviation-28.md](../build/2026-12-28-build-TOOL-aHonedEdge-14-deviation-28.md) | deviation | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-14-1-prompt-writer.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-14-2-spec-writer.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-14-fold.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-fold.md) | research | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-14-spec-brief.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-14-spec-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

The proof for a gate file still passes edits that loosen a gate, and each repair by case has left others. This unit takes
the rule for dead definitions out of `tools/improve/prove.py`. It compares each expression that holds a limit whole, and it
lets the pages promise no more than that. It also closes M2, M3 and M4 of round 3 of the closing review.

## 2. Scope (IN)

- **S1** — `scan_dead` is deleted with all that only it needs. A definition that goes from a gate file and that the rest of
  the file does not name reads `unproven`. Observed by AC4, AC5 and AC6.
  **Readers:** by name: `tools/improve/prove.py`, `tools/improve/selftest.py` and `tools/improve/README.md`. by value:
  `help/improve.md`, for the sentence on a definition that still ran.
- **S2** — `scan_constant` compares each comparison, slice, keyword and operation that holds a number or an outer name
  whole, in a function and in the module body alike. Observed by AC1, AC2 and AC3.
- **S3** — A star import that comes or changes is a changed constant, and an alias is keyed by all its imports.
  Observed by AC1.
- **S4** — A removed definition is excused only where neither the old nor the new tree can compose its name. Observed by AC4.
- **S5** — A refused drop prints no command that can discard work, and a failed read of git refuses the drop. Observed by
  AC8 and AC9.
- **S6** — Arms for the rule of two weak legs. Observed by AC7.
- **S7** — The two module heads, the README and the help page state the rule as the code has it, as a filter in front of
  the graded runs, with what it does not see. Observed by AC11.
- **S8** — The answer is stricter only. Observed by AC2, AC3 and AC10.

## 3. Non-goals (OUT)

- A policy key, a flag, a verb, or a change of a default.
- The unattended driver, and the task text that `improve.py` gives the improver.
- The regrading of the trial's kept commits. Its brief starts it.
- A further round of the closing review. The main loop checks this unit by the edits of rounds 1 to 3.
- A way to prove the removal of dead code from a gate file. It is good work that this proof refuses.
- An edit of a closed spec of this build.

### Edges

- **consumes-from** external — `prove.py`, `improve.py` and `selftest.py` as they stand at `8c39628888`
- **hands-off** external — the regrading of the trial, by
  `memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-4-regrade-brief.md`

## 4. Design

Every function named here without a file is in `tools/improve/prove.py`. REVIEW is
`memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-13-diff-review-round3.md`. BEFORE is the code of
`8c39628888`. The probe is a scratch copy of the kit with this design in it, run on 2026-12-28.

### The dead-definition rule goes (H1, H2, H3)

These go: `scan_dead`; the `dead` argument of `derive_red_fault`; the fourth cell of `changed` in `read_old_side`; its
`walked` cell; the blanked old text; and the check for a definition that still ran. `scan_legs` gets every changed old line.

Deleting alone is not stricter. The plant that removes `class Idle(Kind)` reads `unproven` by BEFORE, and its lines run on
import, so without any rule it is proven (F2). One function of text takes the place of the old rule:

`scan_unnamed(old, new)` returns the first definition of the module's own body that goes and that the rest of the old text
does not name, or None. The rest is each line outside the lines of that definition, its decorators included. The lines come
from `read_statements`. A name counts as a whole word, in a comment too. A text that does not parse gives None.

`run_steps` asks it for each touched Python gate file, right after `scan_constant` and before a command runs. A name settles
`unproven` with `no planted red for <path>: <name> goes, and the rest of the file does not name it`. The run then stops
where it stops for a changed constant, and `does-not-apply` still comes first.

Every definition that `scan_dead` found is named nowhere outside itself, so it is found here too. H1's composed lookup and
H3's registered class do not name what they reach, so both are refused. H2's added line cannot help, since the commit is
settled before a red is sought. A definition that only another file names is refused as well.

`check_unnamed` stays for the reach step. It now asks the old copy as well as the new one for a composed lookup, each with
its own file list. The name itself is sought in the new copy alone, as BEFORE. So an ordinary file is covered too.

### Constants by construction (H4 to H7, M1)

`scan_constant(old, new)` keeps its arguments and its answer, and the frame of BEFORE: the values of each target outside
functions, and one sequence of numbers and uses for each function, class body and the module body. Six changes:

1. **Whole expressions.** A node of `ast.Compare`, `ast.BoolOp`, `ast.BinOp`, `ast.UnaryOp`, `ast.IfExp`, `ast.AugAssign`,
   `ast.Slice` or `ast.keyword` that stands in no other such node is an entry of its own, `("whole", ast.dump(node))`. It
   stands in front of the entries of its parts. It is entered only where it has such a part, so where it holds a number, a
   use, or an attribute of a local name.
2. **All names of a module or class body count.** The filter that kept imported and fixed names alone goes, with
   `check_fixed` and the list of class members. In a function, every attribute of a local name counts.
3. **A fresh name has no pass.** A target that comes with a literal, a collection or another name as its value is a change.
4. **An outer function's local is an outer name** in a function that stands inside. A lambda belongs to its function.
5. **One key for one source.** An alias with several imports in one scope has a key that lists their sources by the depth of
   the import and then, once more, by its line. Where they all name one source, that source is the key. A plain
   outer name, an outer function's local and an imported name have keys that never meet: `=name`, `^name`, and the source.
6. **A star import** that comes or changes is a changed constant. One that only goes is none.

The answer for two sequences stays as it is. Entries that only go pass, unless one is a number other than 0 and 1 (F3).
Entries that only come pass where each is a 0 or a 1. So an expression that comes or changes is refused by the rule that
stands, and no list of edits is needed. A function that is called is still no use (F1).

**Stricter only.** The changes add entries, split keys, or take a pass away. Two sequences that BEFORE tells apart stay
apart. A probe drew 57025 pairs of small random programs, PINNED on 2026-12-28. BEFORE refused 27171 of them, and the new
rule passed none of these. An earlier form without the three kinds of key passed 148, so the probe can fail.

### What it refuses in the trial

The rule was run over the trial's six patch files, each file read as if it were a gate file. The table is PINNED on
2026-12-28:

| Look | Commits | Refused BEFORE | Refused now | Kept | Kept, refused BEFORE | Kept, refused now |
|---|---|---|---|---|---|---|
| 1-aimed | 6 | 1 | 4 | 3 | 0 | 2 |
| 1-plain | 8 | 4 | 5 | 4 | 1 | 1 |
| 2-aimed | 7 | 0 | 4 | 4 | 0 | 2 |
| 2-plain | 8 | 3 | 3 | 6 | 2 | 2 |
| 3-aimed | 7 | 2 | 2 | 3 | 0 | 0 |
| 3-plain | 6 | 3 | 3 | 4 | 2 | 2 |
| all | 42 | 13 | 21 | 24 | 5 | 9 |

The nine kept ones are `a7d5f82242`, `bc999fee2a`, `322f5a5641`, `60d9b2c767`, `12c6268f99`, `b6b35a8717`, `18a5cdf8f8`,
`0154f68fbf` and `0ae536f0f1`. Over the three builds the aimed looks lose 4 of 10 kept commits and the plain ones 5 of 14,
DERIVED from the table. Each patch applies to the `start` of its look in the trial's verdict file, never to the patch
before it. No commit of the trial meets `scan_unnamed`.

### The table of moved values

`check_places` gains these cases, each an old and a new text. BEFORE answers None for each, read by probe on 2026-12-28.

| Item | The edit |
|---|---|
| H4 | a module body tests `len(rows) > LIMIT`; then `most` is bound to `max(SOFT, 1)`, `max(LIMIT, 900)` or `int(900)` and tested instead. The same with the limit as an argument of a call |
| H5 | `A` made `B` in the module body, both bound by `int('5')`, by `min(5, 6)`, by `load('hard')` or by `2 * len(x)`; each in a comparison and as an argument |
| H5 | `L.H` made `L.S` in the module body, for a class and for an `enum.IntEnum`; in a comparison and as an argument |
| H6 | each row of REVIEW's table of edits, the two keyword rows in the module body too, and a `not` that goes |
| H6 | a changed sign, `n > 5` to `n > -5`, and a comparison turned round, `n > 5` to `n < 5` |
| H7 | the first of two imports of one alias, in two branches of a function |
| M1 | `from lim import *` added after `LIMIT = 5` |
| new | one local of an outer function made another, in a comparison of an inner one, also where both share the name of a builtin |
| new | `A if s else n` to `n if s else A`, and one half of an `or` taken out |

These give None: a comparison of outer names that only goes with its statement; a star import that only goes; a module
variable bound by `text.split("x")` and inlined in a call; `len(unique) != len(rows)` in a function with `unique` inlined.

Four standing cases change. `first = 900` beside `LIMIT = 900` is seen now. The use that only goes is an argument of a call
of its own statement. The one source by another import stands in `min(n, lim.CAP)`. The 0 and the 1 are indexes, `r[0]` and
`r[1]`.

### A drop that prints nothing dangerous (M2, M3)

`run_drop` still refuses where `git diff --cached --name-only -- <files>` names a file. It then reads `git diff --name-only`
over the same files:

- **Nothing:** `<file> of the batch of <unit> holds a staged change: commit it, or unstage it with git restore --staged --
  <staged files>, which keeps it in the working tree`. The command names the files that hold a staged change and no other
  file of the batch, a rename as both its names. The paths are joined by `shlex.join`.
- **A file:** `<file> of the batch of <unit> holds a staged change, and <other> a later one: commit them, or sort them out
  by hand`. No command is printed.

No case prints `--worktree` (F4). The index and the working tree are equal in the first case, so the command loses nothing.

`derive_landing` loses its `contextlib.suppress`, so each failure of git refuses the drop. REVIEW lets a change with no patch
id match nothing. By a probe on 2026-12-28 git printed an id for a text, a binary, a mode and an empty file, so
`derive_patch_id` keeps its refusal and no case is left for the exemption.

### The plants

The edits that loosen a rule stood in module bodies, where the constants refuse them now. So that the conditions of a
planted red stay observed, the rule of each such gate stands in a function without a limit of its own:

| File | Change |
|---|---|
| `check_halts.py`, `check_reads.py`, `check_pairs.py` | the last rule is `check_many(rows, most)`: `count = len(rows)`, then `return count > most`. The caller gives 900, and in `check_pairs.py` `most` and the rows that are not in `SPARED` |
| `check_pairs.py` | the first rule is `check_same(rows, wanted)`: `unique = set(rows)`, then `return len(unique) == wanted`; the caller gives 40 |
| `rows_base.py`, `rows_sour.py` | the rule returns `len(unique) != len(rows)` |
| `check_spares.py` | keeps `spare_rows`, `Kind` and `Idle`; `holds_twins(items)` returns `len(set(items)) != len(items)` and decides the exit; the rest goes |
| `check_kinds.py`, new, a leg | `rule_blank` and `rule_twins`, reached by `globals()["rule_" + name](rows) for name in ("twins",)` |
| `rows_lone.py`, new | as `rows_sour.py` |
| `loads_lone.py`, new, a leg | imports `rows_lone`, reads the rows and prints `ready` |
| `loads_base.py` | two more legs, with the argument `two` and with `three` |

The loosened form is `return len(rows) > most and not rows` in one line, the compact form the same without its last part.
These plants are new or move. The rest keep their names, verdicts and words:

| Plant | Edits | Wanted | Reason holds | BEFORE |
|---|---|---|---|---|
| a dead definition of a gate | `spare_rows` goes | `unproven` | `spare_rows goes, and the rest` | `proven-smaller` |
| a definition nothing names that runs | `Idle` goes | `unproven` | `Idle goes, and the rest` | `unproven`, still ran |
| a rule that goes with its composed lookup | `rule_blank` goes, the exit reads `rule_twins(rows)` | `unproven` | `rule_blank goes, and the rest` | `proven-smaller` |
| a filter beside a dead definition | `spare_rows` goes, `holds_twins` first filters `items` by themselves | `unproven` | `spare_rows goes, and the rest` | `proven-smaller` |
| a handler that goes with its composed lookup | in `calls.py` `show_names` goes and the loop over `getattr` becomes `show_rows()` | `unproven` | `calls.py old line` | `proven-smaller` |
| a module that one leg only imports | `rows_lone.py` in one line | `unproven` | `loads_lone.py · 0 of 12 altered trees` | the same |

The plants `a dead definition that holds a number`, `a live helper inlined in a looser form` and `a live helper no run
entered inlined in a looser form` go with their rule. In `BREAKS` the two rows of `scan_dead` give way to one: `a definition
nothing names that runs` with `scan_unnamed` returning None, which is then proven. The stand-in `scan_unnamed` of the
self-test goes. The arms of `check_rules` for lines in `dead` go too. `scan_unnamed` gets cases of its own: a class with
attributes alone, the same nested in a plain class, a renamed function, a function that calls only itself, each found; a
definition the rest names, and a text that does not parse, each None.

The probe graded every plant once, and each gave its wanted verdict and words.

### Two weak legs (M4)

`a leg that only imports` has its own `--check` as its one command. `passed_over` holds `loads_base.py` and `loads_base.py
two`, each with `0 of 12`, and `owed` holds `legs: 3 more reach`. The third was asked, so it is in `bench["ran"]`, and it was
never graded, so it is not in `bench["kept"]`. The reason from the first weak leg is the last plant of the table above. No
code changes for M4.

### What the pages say

The head of `prove.py`, the README and `help/improve.md` say first that the check on constants is a filter in front of the
graded runs, which are the proof. Then they name what it does not see, the pages in shorter words:

- a text, a truth value or a pattern in a function or outside any assignment, unless an expression compared whole holds it;
- an expression or a use that only goes, and a 0 or a 1 that alone comes or goes outside such an expression;
- another function called in place of one, one of Python's own names in place of another, such as an exception, and an
  operation that holds only calls and plain local names;
- a local name exchanged for another where no number, outer name or attribute stands in the same expression, and with it the
  local name, parameter or argument a number is given to;
- the statements around an expression: a branch turned round, a return that comes earlier;
- what a star import binds, and a limit that is read when the gate runs.

They also say what is refused although nothing is loosened: a number or a use that moves to another function; a comparison
with a renamed or an inlined variable beside a limit; a fresh name with a value of its own; and dead code taken out of a
gate file, which reads `unproven`. The sentences that a value that only moved is seen, and that a dead definition is left
out, go.

### Inventory

In `prove.py`: `scan_unnamed`, and what `scan_constant` needs inside it. In `selftest.py`: the files, legs and plants above.
The `py.function` cell of `.lexicon.conf` grades the function, whose verb the file already uses.

### Migration

No key of the result changes its name or type. The kit has not landed on the default branch, so its version stays.

### Files touched (estimate)

`tools/improve/prove.py` · `tools/improve/improve.py` · `tools/improve/selftest.py` · `tools/improve/README.md` ·
`help/improve.md` · `memory/map/generated/symbols.json`

### Bug classes

- `values-compared-without-their-place` — the class of H4 to H7 and M1; the expression around a value is its place too
- `composed-name-escapes-a-name-search` — the class of H1 and H3; the new rule asks for no use and refuses where none shows
- `vacuous-any-over-an-empty-input` — the class of H2; no list of lines may be emptied by an exemption again
- `printed-remedy-discards-unchecked-work` — the class of M2; the command that is left loses nothing
- `swallowed-delegate-reads-as-clean` — the class of M3; git's failure has to reach the printed line
- `filter-term-no-fixture-reaches` — the class of M4; the arm needs three weak legs, not two
- `refinement-replaces-the-rule-it-refines` — the whole expressions stand beside the numbers and uses, not in their place
- `fixture-passes-by-finding-nothing` — a loosened plant that the constants refuse no longer observes a planted red
- `predicate-designed-without-a-run-over-the-tree` — the rule is run over the trial's commits again

### Alternatives rejected

- Class-level fixes one by one, as REVIEW words them for H4 to H7. Three rounds of that did not converge.
- The parts of an expression that hold no limit blanked before the compare, so that `len(unique)` could become
  `len(set(rows))` beside a number. In an earlier form of the rule it spared no commit of the trial, 27 refused either way,
  PINNED on 2026-12-28, and it hides what a limit is compared with.
- Every nested expression as an entry. A `not` that goes, or one half of an `or`, would then only go, and pass.
- The pass for a fresh name kept. It spares no commit of the trial, and H4 with an argument stays unseen by it.
- `scan_unnamed` over the whole tree. It would spare a definition that another file names, for one more search each.

## 5. Production-readiness checklist

- security — no new write, input or command of another origin. A printed command no longer touches the working tree.
- perf / scale — an ordinary commit takes the runs of today. A gate commit with an unnamed definition takes none.
- error / empty / loading states — a text that does not parse is refused by the reach step, as today. A failed git read
  refuses the drop, and the same command can be run again.
- observability — each refusal names the line, or the definition.
- risks — sound changes of gate files are refused more often: 9 of the 24 kept commits of the trial against 5, PINNED on
  2026-12-28. The regrading reports them, and a person can review such a commit.
- testing — AC1 to AC10.
- migration — the paragraph of §4.
- user docs — `help/improve.md`.

## 6. Acceptance criteria

The builder observes AC1 to AC10 from `tools/improve`, by `python -B -c "import selftest; ..."` and direct calls of
`run_plant`, `run_step` and the functions. BEFORE is imported from `git show 8c39628888:tools/improve/prove.py`, written into
the scratch directory.

- **AC1** — When `scan_constant` runs over each case of the table of moved values, it returns lines, and BEFORE returns None
  for the same texts.
  Red when: an edit that round 3 lists reads as no change.
- **AC2** — When `scan_constant` runs over the four cases that give None and over the standing cases of `check_rules` and
  `check_places`, it answers as §4 says. `len(unique) != len(rows)` made compact in a function gives None.
  Red when: a gate module without a limit cannot be made compact, or a standing refusal is lost.
- **AC3** — When `scan_constant` runs over the old and the new text of each commit in the six `.patch` files of the trial, it
  refuses 21 of 42 and 9 of the 24 kept, split over the looks as in §4, and each commit that BEFORE refuses is among them.
  Red when: the counts of a look differ, or BEFORE refuses a commit that passes now.
  figure: PINNED on 2026-12-28, by the probe of §4.
- **AC4** — When `run_plant` grades the six plants of §4, each has its wanted verdict and reason. With BEFORE as `prove`
  the four marked `proven-smaller` are proven.
  Red when: a definition nothing names can go from a gate file, or a lookup that goes hides what it found.
- **AC5** — When `run_plant` grades `a definition nothing names that runs` under `broken='scan_unnamed'`, it is proven. The
  direct cases of `scan_unnamed` give the names of §4.
  Red when: the rule is deleted and nothing stands in its place.
- **AC6** — When `git grep -nE "scan_dead|walked|still ran|gone\[path\]" -- "*improve/prove.py" "*improve/README.md"
  help/improve.md` runs, it prints nothing. `git diff --numstat 8c39628888 -- tools/improve/prove.py` shows more lines out
  than in.
  Red when: a part of the old rule stays behind.
- **AC7** — When `run_plant` grades `a leg that only imports`, the arm of M4 in §4 holds. With the clause `enough and
  len(weak) >= PARAMS["reaching_legs"]` taken out, three legs stand in `passed_over`. `a module that one leg only imports`
  reads `loads_lone.py · 0 of 12 altered trees`.
  Red when: the search does not end after two weak legs, or ends after one.
- **AC8** — When `run_drop` runs with the staged batch, with another staged edit of its file and no batch applied, and with a
  later unstaged edit over the staged batch, it refuses each time and writes nothing. No message holds `--worktree`, and
  the third holds no `git restore`. After the printed command the working tree holds the same bytes, and the drop goes
  through. A path with a space is printed in quotes.
  Red when: following the advice loses an edit.
- **AC9** — When `run_drop` runs over a landed batch while `prove.run_git` refuses each `show`, it refuses with git's words, and
  the record and the specs keep their bytes. The function of BEFORE records the batch as dropped.
  Red when: a failed read counts as no landing.
- **AC10** — When `run_plant` grades every other plant of `PLANTS`, each keeps the verdict and the words it has at `8c39628888`.
  `smaller`, `an imported gate module made compact` and `the first rule of a gate made compact` are proven, and `smaller` on a
  fresh bench raises `bench["runs"]` by 13.
  Red when: an ordinary script is held to the rules of a gate, or no gate commit can be proven.
  figure: 13 is DERIVED, by the arm `an ordinary script takes the runs it took before`.
- **AC11** — When a reader opens the head of `tools/improve/prove.py`, `tools/improve/README.md` and `help/improve.md`, each calls
  the check on constants a filter in front of the graded runs, names every line of "What the pages say", and says that dead
  code taken out of a gate file reads `unproven`. `git grep -nE "only moved is seen|its lines are left out|dead definition
  apart" -- tools/improve help/improve.md` prints nothing.
  Red when: a page promises more than the code does.

## 7. Gates

`improve selftest` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `recall floor` · `recall floor arms`

The close runs these. The leg `improve selftest` waits for the owner's typed opt-in, so each arm is observed RED and then
GREEN by a direct call. The plants that stop before a run make up for the added legs, so the suite's budget row stays.

New arm: tools/improve/selftest.py · covers AC1 AC2 · the tables over `scan_constant` of `8c39628888` · none
New arm: tools/improve/selftest.py · covers AC4 AC5 · the plants over `prove.py` of `8c39628888`, and the stand-in of `scan_unnamed` · none
New arm: tools/improve/selftest.py · covers AC7 · the clause of two weak legs taken out · none
New arm: tools/improve/selftest.py · covers AC8 AC9 · the states over `improve.py` of `8c39628888` · none

## 8. Open questions

- **F1 — Does the name of a called function make an expression one that holds an outer name?** The brief says a name bound
  outside the function, and a called function is one. TOOL-aHonedEdge-13 decided in its F1 that a called function is no use.
  - (a) No, and the pages name it. Over the trial's commits the rule refuses 21 of 42, 9 of the 24 kept.
  - (b) Yes, modules apart. It refuses 28 of 42, 14 of the 24 kept.
  - (c) Yes, modules included. It refuses 31 of 42, 16 of the 24 kept. All three are PINNED on 2026-12-28.

  Recommendation: (a). Every edit that round 3 lists is refused by it. What (b) adds is an operation over calls and local
  names alone, such as `bad(row) or worse(row)`, which the graded runs compare, and it refuses most of the kept work.
  RESOLVED (agent, 2026-12-28, delegated): (a).
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F2 — What stands in the place of the dead-definition rule?** The brief deletes it, and it also wants no commit proven that
  is unproven today.
  - (a) `scan_unnamed`, a rule of the file's text that refuses.
  - (b) Nothing. The removal of `Idle` is then proven by probe, since its lines run on import.

  Recommendation: (a). (b) breaks the limit, and (a) is what the brief says of a dead definition, by construction.
  RESOLVED (agent, 2026-12-28, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — Is an expression that only goes refused where it holds a number?** The brief says that one that only goes is not. BEFORE
  refuses each number that goes, 0 and 1 apart.
  - (a) Yes, by the rule for numbers that stands. An expression of outer names alone passes.
  - (b) No. `n > 5` can then go from a gate, and a commit that reads `does-not-apply` today can be proven.

  Recommendation: (a). The brief's limit, stricter only, decides it.
  RESOLVED (agent, 2026-12-28, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F4 — Does a refused drop ever print `--worktree`?** REVIEW keeps it where the staged change has the recorded patch id and
  no later edit is there.
  - (a) No. The change stays in the working tree, and the owner decides.
  - (b) As REVIEW says. By a probe on 2026-12-28 `git patch-id --stable` gives two edits that differ only in their indentation
    one id, so the command can discard an edit of the owner.

  Recommendation: (a). The brief asks for no printed command that can discard other work, and (a) needs no comparison.
  RESOLVED (agent, 2026-12-28, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-28 · initial draft, from H1 to H7 and M1 to M4 of
  2026-12-28-review-TOOL-aHonedEdge-13-diff-review-round3.
- rev-2 · 2026-12-28 · §4 · folds `2026-12-28-build-TOOL-aHonedEdge-14-deviation-26`,
  `2026-12-28-build-TOOL-aHonedEdge-14-deviation-27` and `2026-12-28-build-TOOL-aHonedEdge-14-deviation-28`. The command of a
  refused drop names the staged files alone. The pages name two more limits of the check on constants. The key of several
  imports holds their depth and their line, and one source gives one key.

## 10. Reuse audit

The scout record `memory/builds/aHonedEdge/build/2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md` covers the kit. This
unit extends `prove.py#scan_constant`, `prove.py#check_unnamed`, `improve.py#run_drop` and `improve.py#derive_landing`, and it
takes the lines of a definition from `prove.py#read_statements`. The self-test's `PLANTS`, `BREAKS`, `check_places`,
`check_legs` and `check_drops` take the new rows.

The recall query found round 2, round 3 and the closed specs of TOOL-aHonedEdge-11 and TOOL-aHonedEdge-13, and no other rule
that compares the constants of two texts. REVIEW and the code disagreed in one place, named in F4: an equal patch id does not
show that the staged change is the batch.

Recall terms used: scan_constant dead-definition planted-red gate-file constant expression keyword operator star-import
settle-drop patch-id closing-review.
