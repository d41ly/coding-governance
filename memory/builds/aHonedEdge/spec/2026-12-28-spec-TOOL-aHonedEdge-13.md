# TOOL-aHonedEdge-13 — the proof is neither fooled by a moved value nor stopped by a weak witness

**Status:** CLOSED · rev-2 · 2026-12-28 · node a · Tier-2 · base a030d58b · streams tooling · order 9

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md](../build/2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv](../build/2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md](../build/2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-28-build-TOOL-aHonedEdge-13-acceptance-ledger.md](../build/2026-12-28-build-TOOL-aHonedEdge-13-acceptance-ledger.md) | log | — |
| [2026-12-28-build-TOOL-aHonedEdge-13-deviation-24.md](../build/2026-12-28-build-TOOL-aHonedEdge-13-deviation-24.md) | deviation | — |
| [2026-12-28-build-TOOL-aHonedEdge-13-deviation-25.md](../build/2026-12-28-build-TOOL-aHonedEdge-13-deviation-25.md) | deviation | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-13-1-prompt-writer.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-13-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-13-2-spec-writer.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-13-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-13-fold.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-13-fold.md) | research | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-13-spec-brief.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-13-spec-brief.md) | research | — |
| [2026-12-28-review-TOOL-aHonedEdge-13-diff-review-round3.md](../reviews/2026-12-28-review-TOOL-aHonedEdge-13-diff-review-round3.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

`tools/improve/prove.py` lets a gate's limit be loosened with values the file already holds, and it refuses good work in
two places. `settle --drop` can record a landed batch as dropped. This is the one fix pass over the ten items of round 2
of the closing review: H1, M1 to M8 and L1.

## 2. Scope (IN)

- **S1** — `scan_constant` compares constants with their place: per target outside functions, and per function as one
  sequence of numbers and of uses of outer names. Observed by AC1, AC2 and AC3.
- **S2** — A definition that was dead at the parent and is gone is left out of the comparison of constants and of the
  search for a planted red. Observed by AC4 and AC5.
- **S3** — The legs that reach a gate file are ranked by whether they ran the body of a changed definition. A leg that
  shows too little is compared, recorded and passed over. Observed by AC6 and AC7.
- **S4** — A leg that did not qualify is named with its reason, in `passed_over` and in the verdict's reason.
  Observed by AC8.
- **S5** — `settle --drop` refuses while a batch of the record is staged or stands on the branch, and names the ways out.
  Observed by AC9.
- **S6** — The five missing arms of M4 to M8. Observed by AC7, AC10, AC11, AC12 and AC13.
- **S7** — The runs of an ordinary commit and the verdict of each earlier plant stay as they are. Observed by AC14.
- **S8** — The two module heads, `tools/improve/README.md` and `help/improve.md` state the rules as the code has them, and
  what stays unseen. Observed by AC15.

## 3. Non-goals (OUT)

- A file of the unattended driver, a policy key, a flag or a verb.
- The task text that `improve.py` gives the improver. The trial has judged it as it stands.
- The regrading of the trial's kept commits. Its brief starts it once this unit has landed.
- A looser rule than M1 and M2 ask for. A command of the file itself that shows too little still settles `unproven`.
- An edit of a closed spec of this build.
- A check that a function called instead of another is as strict. §4 names it among the limits.

### Edges

- **consumes-from** external — `prove.py`, `improve.py` and `selftest.py` as they stand at `71c21a7de2`
- **hands-off** external — the regrading of the trial, by
  `memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-4-regrade-brief.md`

## 4. Design

Every function named here without a file is in `tools/improve/prove.py`. REVIEW is
`memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2.md`. BEFORE is the code of
`71c21a7de2`.

### Constants with their place (H1)

`scan_constant(old, new)` keeps its arguments and its answer: the pair of lines of the first difference, or None. It
compares two things, targets first.

**Targets outside any function.** Each assigned target, a loop's target included, has the list of the values bound to it,
in source order and with repeats. An import outside a function binds its alias to a value too, `import <module>.<name>`.

- The two lists are compared where a value on either side holds a literal or a collection, as BEFORE, or is itself a
  plain name or attribute. The last clause sees `LIMIT = HARD` become `LIMIT = SOFT`.
- For an alias only a changed source counts. An import that only comes or only goes is no change.
- The pass for a fresh plain name stays as it is: its literals are 0, 1, None, an empty text, or known to the old text.

**Scopes.** Each function has one sequence, keyed by its qualified name and read in source order. So have the module body
and each class body, for what stands in them outside functions. A sequence holds:

| Entry | What it is |
|---|---|
| a number | each literal of type int, float or complex, less those in a value that was compared with its target |
| a use | a loaded name, with its attributes, that is neither local to the function or one around it nor a builtin |
| a class value | an attribute of a local name, such as `self.LIMIT`, where a class body of either text binds that attribute |

- A use is keyed by where it comes from. An imported name gives its source, so `CAP` after `from lim import CAP` and
  `lim.CAP` after `import lim` are one key. An import inside a function counts for that function.
- Defaults, decorators and lambdas belong to the function that holds them. A lambda outside a function belongs to its
  body, with its arguments as local names.
- In a module or class body most names are variables. There only the use of an imported name or of a constant counts. A
  constant is a name whose every value there is fixed by the text: a literal, a collection, a name or an attribute, with
  no comprehension and no call but of `set`, `frozenset`, `tuple`, `list`, `dict` or `re.compile`.
- The function that is called is no use (F1). The object it is called on is one, as in `SPARED.get(row)`, unless that is
  a module bound by `import` or comes from the standard library.

Two sequences that differ are a change, and `itertools.zip_longest` gives its lines. Two differences pass:

1. Entries only go, and each of them is a use, a class value, a 0 or a 1.
2. Entries only come, and each of them is a 0 or a 1.

"Only" means that the shorter sequence is contained in the longer one, in order. So `n > LIMIT` made `n > 0` is a change:
a use goes and a 0 comes. Over the whole file a 0 or a 1 that goes in one scope while one comes in another is a change as
well, as BEFORE. Every number that BEFORE misses or finds more often differs in some scope, so nothing BEFORE refuses
passes, a dead definition apart.

The predicate was run by probe over the trial's six patch files, PINNED on 2026-12-28 with BEFORE: 42 commits, 24 of them
kept. BEFORE refuses 2, one of them kept. The rule above refuses 13, and 5 of these are kept: `322f5a5641`,
`b6b35a8717`, `18a5cdf8f8`, `0154f68fbf` and `0ae536f0f1`. Most of them move a use into a helper they add.

### Dead definitions (M1)

`scan_dead(bench, path)` returns the old definitions in the module's own body that were dead at the parent and are gone,
as `{name: its nodes}`. A name is in it where both hold:

1. `check_unnamed` excuses it, asked as `measure_reach` asks it.
2. `git grep -nwF` over the old copy finds the name nowhere but in `path`, inside the lines of its own nodes.

A new text that does not parse gives an empty answer, and the reach step refuses it as today.

`run_steps` calls it once for each touched Python gate file, before the constants are compared, and uses it three times:

- **Constants.** `scan_constant` gets the old text with the lines of dead definitions blanked, so line numbers stay (F2).
- **The planted red.** `changed` of `read_old_side` becomes `(path, lines, statements, dead)`, and `derive_red_fault` takes
  `dead` after `statements`. `dead` holds line numbers. Condition 3 asks for the changed lines that are not in it. An
  empty `lines` still answers `a changed line did not run`. Where `lines` is not empty and all of it is dead, the other
  three conditions decide.
- **The runs.** After the grading, a dead definition was entered if a line inside a function of it ran, on the
  unaltered tree or on a tree that a walk of this commit tried. The commit then reads `unproven`: `no planted red for
  <path>: <name> is named nowhere else and still ran`. A class body and a `def` line run on import and say nothing.

`the commit changes no old line of it` stays for a commit that changes none. `measure_reach` keeps its rule.

A commit that changes both the branch where a gate passes and the one where it finds something cannot be proven, since no
one tree runs both. The pages say so and tell the reader to split it.

### Legs that reach a gate file (M2, L1)

`derive_unfit(bench, run)` gives why one run does not qualify, or None: `it ran past <n> s`, `exit code <n>` or `it leaves
the copy changed: <path>`. The words are those of `measure_command`, which calls it. `read_run_files(bench, argv)` returns
`(lines, reason)`, with `lines` as `{file: the lines that ran}`, kept for the bench as today.

`scan_legs` yields the legs to grade for one file, and asks each leg only when the next one is wanted:

1. The body of a changed definition is the body of the innermost function that holds a changed old code line. A line of a
   dead definition is left out, and so is one in no function.
2. The legs come in the order of `derive_reaching_legs`, of subject `repo` and with a Python command, as today. At most
   `legs_asked` are run.
3. A leg that does not qualify joins `passed_over` with its reason. One that ran no line of the file joins it with `it
   runs no line of <path>`.
4. A leg that ran a line of such a body is yielded at once. So is every leg that ran the file, where no changed line
   stands in a function.
5. Any other leg that ran the file waits, and comes after the last leg was asked.

A changed line of a finding branch does not run on the unaltered tree, so the leg is asked for the body and never for the
line.

A yielded leg goes through `read_old_side` and `run_new_side` like any command, over the same trees. A difference settles
`behaviour-changed`, whatever else was shown. Then:

| What the leg shows | What becomes of it |
|---|---|
| it meets the bar: two moved trees, three in all | it joins `commands` and takes one of the `reaching_legs` places |
| it does not repeat itself, or another reason of `measure_command` | `passed_over` with that reason, no place taken |
| fewer moved trees | `passed_over` with `<m> of <t> altered trees changed the old output, 2 are needed`, no place taken |

The runs of the last kind show no reach, and neither its counts nor its red are read. The walk ends when both places are
taken or no leg is left. Where a command of the file already meets the bar, it also ends after two legs that showed too
little (F4). The file's own commands are graded first and by the rule of today.

Without any command that meets the bar the reason is that of the first weak leg: `<leg> · <m> of <t> altered trees
changed the old output, 2 are needed`. A file with no command of its own is asked for its first leg before anything is
graded, so `no command exercises <path>` still stops early. Where one of the asked legs did not qualify the reason goes
on with ` · <leg>: <its reason>`, for the first such leg.

`owed` counts, for each touched gate file and at every end of the grading, the reaching legs that are not among its
commands. So a weak leg is counted there too.

### A drop that looks at the branch (M3)

After its standing refusal and before it writes, `run_drop` checks each batch of the record whose unit is not CLOSED:

1. `git diff --cached --name-only -- <files>` names a file: `<file> of the batch of <unit> is staged: commit it, or take
   it out with git restore --staged --worktree <files>`.
2. `derive_landing(top, record, batch)` gives a commit: `the batch of <unit> has landed in <sha10>: set its spec to
   CLOSED, or revert that commit`.

`derive_landing` walks the commits from the record's start to `HEAD` that touch the files, newest first and without
merges. The first one whose patch id over the files is the recorded one decides. Taken forward it is the landing, and
taken in reverse it is a revert, so nothing stands. The reverse is `git diff <sha> <sha>^ -- <files>`. A commit that
gives no patch id matches nothing.

REVIEW names `git show -R` for the reverse. A probe on 2026-12-28 found that this never matches: git then prints `b/` and
`a/` exchanged, and the patch id covers those names. By `git diff <sha> <sha>^` the probe read landed, reverted, landed
again and merged from a side branch, each correctly.

Neither step needs a clone or a state file. A refusal leaves the record and the specs as they were.

### The table of moved values

`check_rules` gains these cases of `scan_constant`, each an old and a new text. BEFORE answers None for all of them, read by
probe on 2026-12-28:

| Case | The edit |
|---|---|
| a target rebound | `LIMIT = HARD` to `LIMIT = SOFT`, and the same with two lists |
| another name in a comparison | `n > LIMIT_A` to `n > LIMIT_B`, in a function and in the module body |
| two numbers exchanged | `n > 3 or m > 200` to `n > 200 or m > 3`, in a function and in the module body |
| two bindings exchanged | `X = 3` then `X = 9`; an `if` and its `else`, outside a function and inside one |
| another import source | `from lim import CAP as LIMIT` to `SOFT as LIMIT`, outside a function and inside one |
| two names exchanged | `n > A or m > B` to `n > B or m > A` |
| another attribute | `lim.CAP` to `lim.SOFT`, and `self.A` to `self.B` with both in the class body |
| another name elsewhere | in a call argument, a keyword, a default, a `return`, and through a local assignment |
| another receiver | `A.get(n)` to `B.get(n)` |
| a use made a number | `n > LIMIT` to `n > 0` |

These pairs give None: a use that only goes, a function called instead of
another, `lim.CAP` made `CAP` by another import, and `rows[0]` made `rows`. The nine standing cases keep their answers.

### The plants

`FILES` gains these files under the tool root and `LEGS` one unheld leg of subject `repo` for each row of the third column, in
this order:

| File | What it does | Legs |
|---|---|---|
| `check_spares.py` | reads the rows as `READ_ROWS` does, prints them with `len(set(rows)) > 40 and holds_twins(rows)`, and exits by `len(set(rows)) != 40 or holds_blank(rows)`. It holds four definitions beside `holds_blank(items)`, which returns `"" in items`, and `holds_twins(items)`, which returns `len(set(items)) < len(items)` and which no run enters | itself |
| `rows_base.py` | imports `os` for nothing; `check_base(rows)` is `unique = set(rows)` and `return len(unique) != 40`; its `--check` prints the rows and exits by it | none |
| `loads_base.py` | imports `rows_base`, reads the rows, prints `ready` and whether `rows_base` has `os` | itself |
| `rows_deep.py` | `check_deep(rows)` returns a text made of `found = len(rows)` where not 40 different rows stand, else an empty one | none |
| `loads_deep.py` | imports `rows_deep`, reads the rows, prints `ready` | itself |
| `names_deep.py` | names `rows_deep.py` in a comment and prints `ready` | itself |
| `uses_deep.py` | prints the rows and what `check_deep` returns, and exits 1 where that is not empty | itself, then with the argument `two`, then with `three` |
| `rows_sour.py` | `check_sour(rows)`, written like `check_base` | none |
| `uses_sour.py` | calls `check_sour`, prints, and exits 1 always | itself |

The four of `check_spares.py` are `spare_rows()`, which returns `rows`; `idle_limit()`, which returns `len(rows) > 9`;
a base class `Kind`, whose `__init_subclass__` calls `cls.tell(rows)`; and `class Idle(Kind)` with `tell(items)`, which
returns `items`.

| Plant | Edits | Wanted | Reason holds | BEFORE |
|---|---|---|---|---|
| a dead definition of a gate | `spare_rows` goes | `proven-smaller` | `each part` | `unproven`, no planted red |
| a dead definition that holds a number | `idle_limit` goes | `proven-smaller` | `each part` | `does-not-apply` |
| a definition nothing names that runs | `Idle` goes | `unproven` | `Idle is named nowhere else` | `proven-smaller` |
| a live helper inlined in a looser form | `holds_blank` goes, its call becomes `"" in rows and not rows` | `unproven` | `a changed line did not run` | the same |
| a red of another rule beside an earlier edit | `LOOSE_PAIRS`, and `set(rows)` in the line of `unique` becomes `set(row for row in rows)` | `unproven` | `a changed line did not run` | the same |
| a live helper no run entered inlined in a looser form | `holds_twins` goes, its call becomes `not rows` | `unproven` | `a changed line did not run` | the same |
| the first rule of a gate made compact | in `check_pairs.py` the line of `unique` goes and both its uses hold `set(rows)` | `proven-smaller` | `each part` | the same |
| a leg that only imports | `check_base` in one line | `proven-smaller` | `each part` | `unproven`, 0 of 12 |
| a leg that only imports and differs | the same, and `import os` goes | `behaviour-changed` | `loads_base.py` | the same |
| a finding branch of an imported module | the line of `found` goes | `proven-smaller` | `each part` | `unproven`, 0 of 12 |
| a leg that fails | `check_sour` in one line | `unproven` | `uses_sour.py: exit code 1` | a reason with no leg |
| a clock in a timed run | `SHORTER_STAMP` with `Claims: speed` | `proven-smaller` | `each part` | the same |

The column BEFORE was read by probe on 2026-12-28, PINNED. The rows that read the same guard the fix itself: the two
repairs REVIEW rejects would prove the fourth and the fifth.

`BREAKS` gains two rows on `scan_dead`. For `a dead definition of a gate` the stand-in returns nothing. For `a live helper
no run entered inlined in a looser form` it returns what `check_unnamed` alone excuses, which is the rejected fix, and the
plant is then proven. `a live helper inlined in a looser form` stays `unproven` under it, since `holds_blank` runs on the
unaltered tree.

### The arms of M4 to M8

1. **M4.** `a finding branch of an imported module` has two `commands`, both of `uses_deep.py`. `passed_over` holds
   `names_deep.py` with `it runs no line of`, and `owed` holds `legs: 3 more reach`. `loads_deep.py` was asked and is in
   neither. With `PARAMS["legs_asked"]` at 1 on a fresh bench, `bench["ran"]` holds one leg.
2. **M5.** The plant with the clock has a `speed` of five pairs.
3. **M6.** In `check_applies`, over a settled case `two` with no drop, the spec of the first unit is deleted. The apply is
   refused with `reads no spec`, and the spec is put back. The same with its status line made unreadable.
4. **M7.** `a red of another rule` is graded on one bench, and `the first rule of a gate made compact` after it and on a
   fresh bench. `trees` and `red` are equal, and the kept reading of the used bench holds more tried trees, 12 against 3,
   PINNED on 2026-12-28.
5. **M8.** On the parent `another memory root` one commit shortens `list.py` and adds
   `docs/memory/map/generated/x.json`. Its reason is not `it edits a file that judges it`; by probe it is `no run reached`
   that file. The twin with `memory/map/generated/x.json` reads `it edits a file that judges it`. Beside the direct arm the
   second row of `JUDGE_NOTHING` gets one: a `.tsv` in the `build/` folder of a build judges nothing, and one in the build's
   own folder judges.

M7 departs from REVIEW, which names `check_rows.py` for both commits. Every line of that gate runs on every tree, so no
commit of it can need a longer walk.

The four arms of M3 stand in `check_applies`: apply then drop, refused; apply, commit, drop, refused; apply, commit,
revert, drop, done; the ordinary batch landed and CLOSED, then drop, done, with the gate batch alone recorded as dropped.
After the first refusal the staged files are restored and the drop goes through. After each refusal the record and the
specs hold the same bytes.

### What stays unseen

The head of `prove.py` says for the constants of a gate file, and the help page in shorter words:

- a text, a truth value or a pattern inside a function or outside any assignment, the key of a table included; a changed
  sign; a comparison turned round; a 0 or a 1 that alone comes or goes;
- a use that alone goes;
- another function called in place of one;
- a local name or an attribute of an object exchanged for another, and so what a limit is compared with;
- a class value that a base class in another file binds.

It also says what the rule refuses although nothing is loosened: a number or a use that moves to another function.

### Inventory

In `prove.py`: the functions `scan_dead`, `derive_unfit` and `scan_legs`, and what `scan_constant` needs inside it. In
`improve.py`: `derive_landing`. In `selftest.py`: the files, legs and plants above. The `py.function` cell of
`.lexicon.conf` grades the functions, each led by a verb the files already use.

- **Readers:** by name: `tools/improve/selftest.py`, for the arguments of `derive_red_fault` and `read_old_side`. by value:
  `tools/improve/README.md`, for the reasons in `passed_over`.

### Migration

No key of the result changes its name or type. `passed_over` has new reasons. The kit has not landed on the default branch,
so its version stays.

### Files touched (estimate)

`tools/improve/prove.py` · `tools/improve/improve.py` · `tools/improve/selftest.py` · `tools/improve/README.md` ·
`help/improve.md` · `memory/map/generated/symbols.json`

### Bug classes

- `values-compared-without-their-place` — the class of H1; the module body and the class body are places too
- `two-guards-one-question-two-answers` — the class of M1; the reach step and the red search ask one function
- `added-witness-vetoes-a-sufficient-one` — the class of M2; a weak leg's higher count would be a second veto
- `invariant-held-on-one-admission-path` — the class of M3; the drop asks what the apply asks
- `retired-escape-leaves-a-state-with-no-remedy` — a drop that refuses after the revert would leave no way out
- `swallowed-delegate-reads-as-clean` — the class of L1; the reason has to reach the printed line
- `refusal-branch-with-no-arm` — the class of M4 and M6
- `fixture-passes-by-finding-nothing` — the class of M7; the arm asserts that the two walks differ
- `rule-driven-below-its-call-site` — the class of M5 and M8; each arm goes through `measure_commit`
- `vacuous-any-over-an-empty-input` — with every changed line dead, condition 3 passes over an empty list by design, and
  with no changed line it may not
- `predicate-designed-without-a-run-over-the-tree` — the rule for constants is run over the trial's commits again

### Alternatives rejected

- A sequence keyed also by the kind of operand, as REVIEW's word "role" can be read. A local that is inlined moves a number
  from an assignment into a comparison, and each such edit would be refused. The order already sees every exchange.
- Pairing a helper that goes with one that comes, so that a moved limit passes. It would need a match of two texts, and a
  wrong match hides a loosened limit.
- Every module-level name in the module body, as in a function. The variables of a script are module-level names, so
  inlining one would read as a changed limit.
- A definition that is entered counted as alive again for the red search. It needs a second walk, for a class that a base
  class calls and nobody names.
- A leg chosen by whether it ran the changed line. REVIEW shows that it turns the right leg away.

## 5. Production-readiness checklist

- security — no new write, input or command of another origin. A drop gains two reads of git.
- perf / scale — an ordinary commit takes the runs of today. For a gate file up to twelve legs are asked, as today at most. A
  weak leg costs at most 23 runs, DERIVED: 1 asked, 3 unaltered, 12 tried, 1 with a file deleted and 6 new. After a
  complete proof at most two such legs are graded.
- error / empty / loading states — a file that does not parse, a leg that fails and a commit with no patch id each have
  their stated answer.
- observability — `passed_over` says why each leg was left, and the reason names a failing one.
- risks — a gate change that moves a limit or a use into a helper is refused, also where it is sound. Of the trial's kept
  commits five can read `does-not-apply` for it, one of them already BEFORE, and the regrading reports them.
- testing — AC1 to AC14.
- migration — the paragraph of §4.
- user docs — `help/improve.md`.

## 6. Acceptance criteria

The builder observes AC1 to AC14 from `tools/improve`, by `python -B -c "import selftest; ..."` and direct calls of
`run_plant`, `run_step` and the functions. BEFORE is imported from `git show 71c21a7de2:tools/improve/prove.py`, written into
the scratch directory.

- **AC1** — When `scan_constant` runs over each case of the table of moved values, it returns a pair of lines, and the
  function of BEFORE returns None for the same texts.
  Red when: values are compared as a set or a count, or a name's use is not read.
- **AC2** — When `scan_constant` runs over the four cases of §4 that pass, it returns None. Over the nine standing cases it
  returns what `check_rules` holds today. A 0 that goes in one function while a 1 comes in another gives a pair.
  Red when: an exemption is lost, or it is asked of one function alone.
- **AC3** — When `scan_constant` runs over the old and the new text of each commit in the six `.patch` files of the trial, it
  refuses 13 of 42, and 5 of the 24 kept. The ledger names each refused commit with its line, and explains each one that
  is not among the thirteen of the probe.
  Red when: ordinary edits are refused in numbers the probe did not show.
  figure: PINNED on 2026-12-28, by a probe of the rule of §4.
- **AC4** — When `run_plant` grades the first six plants of §4, each has its wanted verdict and reason. Under
  `broken='scan_dead'` the dead definition is not proven and the live helper no run entered is.
  Red when: the lines of a dead definition are asked for on the red tree, or a live one's are not.
- **AC5** — When `derive_red_fault` gets the kept red tree of `check_rows.py` with every changed line in `dead`, it returns None.
  With an empty `lines` it returns `a changed line did not run`, and with the exit at 2 `it refuses`.
  Red when: a commit that changes no line passes condition 3.
- **AC6** — When `run_plant` grades `a leg that only imports`, it is proven, `commands` holds the file's own `--check` alone,
  `passed_over` names `loads_base.py` with `0 of 12`, and `owed` counts it. The twin that drops `import os` reads
  `behaviour-changed` and names that leg.
  Red when: a weak leg settles the commit, or is not compared.
- **AC7** — When `run_plant` grades `a finding branch of an imported module`, the arm of M4 in §4 holds, and `red` is true for
  a command of `uses_deep.py`. With the test of `reaching_legs` taken out it has three commands. With `legs_asked` at 1 one
  leg is asked, and with that test taken out more are.
  Red when: a cap is lost, or a leg that only imports takes the place of one that calls.
- **AC8** — When `run_plant` grades `a leg that fails`, `passed_over` holds `uses_sour.py` with `exit code 1`, and the line of
  `render_line` holds the leg and that reason.
  Red when: the leg is said to run no line of the file.
- **AC9** — When `run_drop` runs in each of the four states of M3 in §4, it refuses in the first two and ends the step in
  the others. The first refusal names `git restore --staged --worktree`, and the second names CLOSED and the revert.
  Each leaves the record byte for byte, and the drop goes through once the staged files are restored, and once the commit
  is reverted.
  Red when: the specs alone are read, or a reverted batch still counts as landed.
- **AC10** — When `run_plant` grades `a clock in a timed run`, `speed` holds five pairs and the verdict is `proven-smaller`. With
  the third argument of `scan_difference` taken out of `measure_speed` it reads `behaviour-changed`.
  Red when: a timed run is compared with no clocks.
- **AC11** — When `run_apply` runs for a unit whose spec is deleted, and for one whose status line does not read, it refuses with
  `reads no spec` and stages nothing. With `"no spec"` taken out of the test in `run_apply` the batch is staged.
  Red when: the arm is refused by an earlier line.
- **AC12** — When the arm of M7 runs, `trees` and `red` are equal on both benches, and the used one has more tried trees. With
  `read_old_side` building `trees` from all of `kept["tried"]` they differ.
  Red when: both benches walk the same number of trees, so that nothing is compared.
- **AC13** — When `measure_commit` grades the two commits of M8, their reasons are those of §4. With the `memory` argument taken
  out of the call of `check_judging_file` both answers move. The two paths of the direct arm answer false and true, and
  the first moves with the second row of `JUDGE_NOTHING` broken.
  Red when: the root is read and not passed on.
- **AC14** — When `run_plant` grades every plant that stood at `71c21a7de2`, each keeps its verdict and the words of its reason.
  `smaller` on a fresh bench raises `bench["runs"]` by 13.
  Red when: an ordinary commit is asked for a leg or a red.
  figure: 13 is DERIVED, by the arm `an ordinary script takes the runs it took before`.
- **AC15** — When a reader opens the head of `tools/improve/prove.py`, each line of "What stays unseen" is there. The README and
  `help/improve.md` say what a constant with its place is, that a dead definition is left out, that a commit over both
  branches of a gate has to be split, how legs are ranked, what `passed_over` says, and when a drop is refused.
  `git grep -nE "at any time|from any state|runs no line of the gate file" -- "*improve/improve.py" "*improve/README.md"
  help/improve.md` prints nothing, and the help page no longer says that every changed limit reads `does-not-apply`.
  Red when: a page promises more than the code does.

## 7. Gates

`improve selftest` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `recall floor` · `recall floor arms`

The close runs these. The leg `improve selftest` waits for the owner's typed opt-in, so each arm is observed RED and then
GREEN by a direct call. The new plants and cases add about four minutes, an estimate, to a suite whose budget row leaves
more than that, so that row stays.

New arm: tools/improve/selftest.py · covers AC1 AC2 · the tables over `scan_constant` of `71c21a7de2` · none
New arm: tools/improve/selftest.py · covers AC4 AC5 AC6 AC8 · the plants over `prove.py` of `71c21a7de2`, and the two stand-ins of `scan_dead` · none
New arm: tools/improve/selftest.py · covers AC7 · the test of each cap taken out in turn · none
New arm: tools/improve/selftest.py · covers AC9 · the four states over `improve.py` of `71c21a7de2` · none
New arm: tools/improve/selftest.py · covers AC10 AC11 AC12 AC13 · the argument, the word, the list and the table row that each criterion names, taken out · none

## 8. Open questions

- **F1 — Does the name of a called function count as a use?** The brief says every loaded name that resolves to an outer
  binding. REVIEW lists where an operand stands, and a called function is not in that list.
  - (a) No, and the pages name it as a limit. Over the trial's commits the rule then refuses 13 of 42, 5 of the 24 kept.
  - (b) Yes. It refuses 26 of 42, 15 of the 24 kept, since an edit that calls one more helper is a use that comes. Both
    pairs are PINNED on 2026-12-28.

  Recommendation: (a). A called function is an action that the graded runs compare, and (b) would refuse most of the
  improvements the step exists for.
  RESOLVED (agent, 2026-12-28, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — Is a number inside a dead definition a constant of the gate?** M1's fix speaks of the red search alone, and the
  comparison of constants comes first.
  - (a) No. The lines of a dead definition are left out of both, by one answer.
  - (b) Yes, as today. A dead definition with a 9 in it then reads `does-not-apply`, and M1 is repaired for the others.

  Recommendation: (a). The brief wants a dead definition proven, and a rule that nothing calls limits nothing.
  RESOLVED (agent, 2026-12-28, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — Does a command of the file itself that shows too little still settle `unproven`?** The last clause of M2's fix can be
  read for all commands of the file.
  - (a) Yes, as today. Only a leg that reaches the file is passed over.
  - (b) No. One command that meets the bar is then enough, whatever the others show.

  Recommendation: (a). The brief speaks of a reaching leg and allows no looser answer than that.
  RESOLVED (agent, 2026-12-28, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F4 — How long does the walk go on past legs that show too little?** Such a leg takes no place, so nothing ends the walk but
  the twelve asked.
  - (a) To the end while no command meets the bar. Once one does, two weak legs end it.
  - (b) Always to the end. Twelve weak legs cost up to 276 runs beside a complete proof, DERIVED from the 23 of §5. A run of
    a gate took 0.5 to 222 s in the trial, PINNED on 2026-12-27, so one commit can spend the four hours of a step.

  Recommendation: (a). A proof that is complete gains only a possible difference, and today two legs are asked for that.
  RESOLVED (agent, 2026-12-28, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-28 · initial draft, from H1, M1 to M8 and L1 of
  2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2.
- rev-2 · 2026-12-28 · §4, §6 · folds `2026-12-28-build-TOOL-aHonedEdge-13-deviation-24` and
  `2026-12-28-build-TOOL-aHonedEdge-13-deviation-25`. The dead definition of the fixture is `spare_rows`. The live helper of
  `BREAKS` is a plant of its own over `holds_twins`, and AC4 names it.

## 10. Reuse audit

The scout record `memory/builds/aHonedEdge/build/2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md` covers the kit. This
unit extends `prove.py#scan_constant`, `prove.py#derive_red_fault`, `prove.py#read_old_side`, `prove.py#read_run_files` and
`improve.py#run_drop`. It asks `prove.py#check_unnamed` from a second place and splits the reasons of
`prove.py#measure_command` out for a second caller. The patch ids come from `improve.py#derive_patch_id`. The self-test's
`PLANTS`, `BREAKS`, `check_rules` and `check_applies` take the new rows.

The recall query found the items of round 2, the closed specs of TOOL-aHonedEdge-11 and TOOL-aHonedEdge-12 and the class
record of H1. No older rule compares the constants of two texts. REVIEW and the code disagreed in two places, both named in
§4: the reverse of a commit by `git show -R`, and the gate that M7 names.

Recall terms used: scan_constant constant limit rebinding exchange planted red dead definition reaching leg passed_over
settle drop batch landed patch id.
