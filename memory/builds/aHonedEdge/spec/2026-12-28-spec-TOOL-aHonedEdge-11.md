# TOOL-aHonedEdge-11 — what judges a change is found by a rule and not by a list of names

**Status:** CLOSED · rev-2 · 2026-12-28 · node a · Tier-2 · base a030d58b · streams tooling · order 7

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md](../build/2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv](../build/2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md](../build/2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-28-build-TOOL-aHonedEdge-11-acceptance-ledger.md](../build/2026-12-28-build-TOOL-aHonedEdge-11-acceptance-ledger.md) | log | — |
| [2026-12-28-build-TOOL-aHonedEdge-11-deviation-16.md](../build/2026-12-28-build-TOOL-aHonedEdge-11-deviation-16.md) | deviation | — |
| [2026-12-28-build-TOOL-aHonedEdge-11-deviation-17.md](../build/2026-12-28-build-TOOL-aHonedEdge-11-deviation-17.md) | deviation | — |
| [2026-12-28-build-TOOL-aHonedEdge-11-deviation-18.md](../build/2026-12-28-build-TOOL-aHonedEdge-11-deviation-18.md) | deviation | — |
| [2026-12-28-build-TOOL-aHonedEdge-11-deviation-19.md](../build/2026-12-28-build-TOOL-aHonedEdge-11-deviation-19.md) | deviation | — |
| [2026-12-28-build-TOOL-aHonedEdge-11-deviation-20.md](../build/2026-12-28-build-TOOL-aHonedEdge-11-deviation-20.md) | deviation | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-11-1-prompt-writer.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-11-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-11-2-spec-writer.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-11-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-11-fold.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-11-fold.md) | research | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-11-spec-brief.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-11-spec-brief.md) | research | — |
| [2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2.md](../reviews/2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2.md) | diff-review | TOOL-aHonedEdge-10 TOOL-aHonedEdge-12 |

<!-- /gen:spec-records -->

## 1. Goal

`tools/improve/prove.py` calls a commit proven that weakened, or edited, what judges it. After this unit planted reds,
judging files, limits, gate modules and unused definitions are each found by a rule, and each rule refuses where it
cannot tell. This repairs items H1, H2, H3, H4, H5 and M3 of the closing review, round 1.

## 2. Scope (IN)

- **S1** — An altered tree is a planted red for a gate file only under the four conditions of H1. Without one the
  verdict is `unproven`, and the reason counts what each tree lacked. Observed by AC1, AC2 and AC3.
- **S2** — A touched file that is no code file judges the change, unless a row of a short table says that it judges
  nothing. Observed by AC4 and AC5.
- **S3** — A commit that changes a constant of a gate file reads `does-not-apply`, and the reason names the line.
  Observed by AC6.
- **S4** — The gate files are a closure, taken at the parent, over the names and imports of what today's rule marks. The
  answer prints the chain. `measure.py` marks gate files by the same function. Observed by AC7 and AC8.
- **S5** — The nearest legs that reach a gate file and run it are among its commands. What is left out is owed.
  Observed by AC7.
- **S6** — A removed definition that no run reached is excused only where H5's fix allows it. Observed by AC9.
- **S7** — One function reads the memory root, for `prove.py`, `measure.py` and `improve.py`. Observed by AC10.
- **S8** — An ordinary improvement of an ordinary script is graded with the runs of before. Observed by AC11.
- **S9** — Twelve plants, two controls, their stand-ins and the direct arms in `tools/improve/selftest.py`.
  Observed by AC1 to AC10.
- **S10** — The module heads, `tools/improve/README.md` and `help/improve.md` state the rules and the limits that remain.
  Observed by AC12.

## 3. Non-goals (OUT)

- What two readings are compared by, and which durations are clocks. TOOL-aHonedEdge-10 has them.
- Where a batch lands, and when the policy is read. TOOL-aHonedEdge-12 has them.
- The pick of `measure.py`. Its commands and its ranking stay, and ask TOOL-aHonedEdge-9 owns a change of them.
- The task text of `improve.py`. It says that a commit which edits a judging file is dropped, and that stays true.
- Running a leg whose command is not Python, or a held suite.
- An edit of a closed spec of this build, and the regrading of the trial's kept commits.

### Edges

- **consumes-from** external — `prove.py` as the unit of order 6 leaves it: the constant `DURATION`, and `clocks` beside
  the kept readings of an old side
- **hands-off** external — the regrading of the trial, by
  `memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-4-regrade-brief.md`

## 4. Design

Every function named here without a file is in `tools/improve/prove.py`. REVIEW is
`memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md`.

### Planted reds (H1)

`derive_red_fault(tree, path, lines, statements, read_deleted)` replaces `check_planted_red`. It returns None for a
planted red, or the first condition the tree fails, in these words:

| Order | Condition | Words where it fails |
|---|---|---|
| 1 | the old gate exits 1 | `the old gate passes` for exit 0, else `it refuses` |
| 2 | the operation is not `deleted` and not `cut to half` | `the file is gone or halved` |
| 3 | each changed old code line of the gate file ran on this tree | `a changed line did not run` |
| 4 | stdout or stderr differs from the run with that file deleted | `it prints what it prints without the file` |

No leg of the manifest declares a finding code today, so exit 1 is the only one. Condition 3 asks `check_reached` with
the lines of that tree's run alone, so a line inside a longer statement counts with its statement. Condition 4 blanks
every `DURATION` on both sides, so a clock alone makes no difference. `read_deleted(path)` gives the kept reading of a
tried tree that deleted the same file. Where there is none it makes one run, and it keeps that too.

A commit that changes no old code line of the gate file ties no red to itself. Its reason is `the commit changes no old
line of it`, and no tree is searched for a red.

`read_old_side(bench, argv, changed=None)` takes `(path, lines, statements)` for a gate file. Commits of one step share
a bench, and each has other lines, so what is kept changes:

- `bench["kept"]` holds, per command, the three readings, the reason, the clocks, every tried tree in order, and the
  readings with a file deleted. None of them depends on a commit.
- Each call walks the tried trees from the first one and goes on with `build_perturbations` where they end. That
  function gives the same trees each time, so the first ones are skipped by count.
- The walk stops as today: two moved trees, three in all and, for a gate file, a red. The bound of twelve tries holds
  over all commits of a bench. A run with a file deleted is no try, and there is at most one for each altered file.
- The three trees are chosen as today. The red joins them as a fourth where it is not among them, and replaces none.

So the verdict of a commit does not depend on the commits graded before it.

`red` of a command stays true, false or null. Without a red the reason is `no planted red for <path>: ` and then the
words above with their counts over all commands of the file, such as `6 the old gate passes, 4 a changed line did not
run`.

### Judging files (H2, M3)

`check_judging_file(path, memory="memory")` answers true where

1. the path is the manifest, lies in the kit's own folder, or matches `PARAMS["judges"]`, as today; or
2. it does not match `PARAMS["code"]`, and no row of `JUDGE_NOTHING` matches it.

The clause of `judges` for `memory/project/` goes, since the second line covers it. The first line comes first, so no
file that judges today stops doing so. `JUDGE_NOTHING` holds a pattern and a reason in each row, and `<memory>` stands
for the memory root:

| Pattern | Reason |
|---|---|
| `^<memory>/map/generated/` | a gate compares it with a fresh render, so an edit of it loosens nothing |
| `^<memory>/builds/[^/]+/build/[^/]+\.(tsv\|txt\|jsonl?\|log\|out\|patch)$` | the measured evidence of a build, which holds no rule of a gate |

Run over the 254 tracked `.txt`, `.tsv` and `.toml` files at `c75b0b7145`, PINNED on 2026-12-28: 112 judge today and 207
after. The 47 that do not are all matched by the second row, and the first row matches none of these three endings. Each
file that REVIEW lists under H2 is among the 207. Of the files that are no code, 23591, PINNED at `c75b0b7145`, 86
judge nothing, and no file that judges today stops.

`read_memory_root(read)` is the loop of `resolve_build` in `tools/improve/improve.py`, moved. `read(name)` gives the text
of a conf file or None, and the fallback is `memory`. `resolve_build` passes the working tree, as today.
`measure_commit` passes the parent commit, so a commit cannot move the root it is judged by. `measure_range` passes the
head, and uses the root in `read_population`, in `scan_unused` and for `check_judging_file`.

### Constants of a gate file (H3)

`scan_constant(old, new)` takes the two texts of a gate file and returns the first changed constant or None. A text that
does not parse gives None, and the later steps refuse it.

- **Outside any function**, each assigned target has the set of the values bound to it, positions left out. The constant
  is changed where the two sets differ and one of the values holds a literal or a list, tuple, set or dict. A target
  the old text does not know counts too, but a plain name that stands nowhere in the old text counts only where its value
  holds a literal the old text lacks. The target of a loop outside a function is compared as well.
- **Every other number of the file** is counted, in functions and in bare statements. A number other than 0 and 1 whose
  count differs is a change. So is any number gone while another is new. A 0 or a 1 that only comes or only goes is none,
  since an index and a counter are written with them.

A changed constant settles `does-not-apply` before any command runs: `it changes a constant of a gate file: <path> old
line <n>, new line <m>`, with the side left out that has no such line. `gate`, `chains` and `owed` are filled by then.

Read by probe on 2026-12-28 over the 41 trial commits whose patch still applied, PINNED: one is refused. It is
`0d06d3d3` of the look 3-plain, which removed one of two bindings of `LANDABLE_ROLES`. Nine others added or dropped a 0 or
a 1 and pass.

### Gate files (H4)

`read_gates(repo, revision, legs)` returns `(chains, names)`. `chains` maps each gate file to the tuple of paths from it
to a file that today's rule marks. `names` maps each file that was read to the tracked code files it names.

1. It starts from every tracked file for which `check_gate_file` holds. That function stays as it is.
2. It reads the text of each one that is a code file or lies under `.github/`. The manifest is not read as text, because
   its legs are the start already.
3. A file under `.github/` names what its text names. Elsewhere only a judging code file that no unheld leg runs names
   nothing. Otherwise a self-test would make a gate of all it tests.
4. `scan_named(path, text, tails)` gives the tracked code files a text names or imports. `tails` is the index of path ends
   that `derive_tails` makes of the tracked code files, for `read_gates` and `check_unnamed` alike.
   Each new one joins with the
   chain of the file that named it, and the walk goes on, nearest first, until nothing is added.

A name is a run of characters that this pattern matches: `[\w.${}*/-]*[\w-]\.(?:py|[mc]?js|ts|sh|ps1)\b`. Everything up
to the last variable, glob or `..` is cut off. What remains is looked for as a tracked path, then beside the file that
names it, then as the end of any tracked path, where all matches count. Comments count as well. An import is read by
line, also inside a function. `a.b` is `a/b.py` or `a/b/__init__.py`, sought in the same order, and a name of the standard library
only in the first two places.

The texts come from one `git cat-file --batch`, so `run_git` gains `stdin`. The result is kept as `bench["gates"]`, and
the closure runs once for a bench.

Run over the real manifest at `c75b0b7145`, PINNED on 2026-12-28: today's rule marks 303 files, the closure holds 558, so
it adds 255. Since all matches of a name's end count, `tools/lib/commit_trailers.py`, `tools/lib/pyrun.sh` and
`tools/playbook/fixtures/composition.py` are among them. Of the 574 code files that can be graded 161 were
gate files and 395 are. Of the other 179, 140 are scripts
of finished builds under `memory/`. `tools/memory-tree/build_records.py` joins by `.githooks/pre-commit`, and so does
`tools/policy/policy.py`. Five runs took 6.2 to 12.6 s, median 9.4 s, on a loaded node a. The import pattern missed no
edge that `ast` finds.

The result of a grading gains `chains`, `{path: [paths]}` for the touched gate files. The printed line says
` · gate: tools/policy/policy.py <- .githooks/pre-commit` in place of ` · gate`, with `; ` between two files. `gate`
stays the list that `improve.py` reads, so an edit of a gate module goes into the gate batch by itself. `measure_range`
calls `read_gates` at the head and marks each row by it.

### Commands of a gate file (H4)

`read_commands` stays: a file's own legs, then its own `--check`. For a touched Python gate file
`derive_reaching_legs(names, legs, path)` lists the other unheld legs that reach it, by the length of the way and then in
the order of the manifest. Then, over those of subject `repo` whose command is Python:

1. `read_run_files(bench, argv)` runs a leg once on the unaltered old copy and gives the Python files it ran a line of,
   or none for a run that fails, changes the copy or passes the limit. The answer is kept in `bench["ran"]`.
2. A leg that ran the file becomes one of its commands and is graded like the others.
3. Any other leg joins `passed_over`, with the reason `it runs no line of <path>`.
4. It ends once `PARAMS["reaching_legs"]`, two, have become commands, or `PARAMS["legs_asked"]`, twelve, were asked.

`owed` gains `legs: <n> more reach <path>` for the reaching legs that did not become commands, shell legs included. The
bar of the landing runs them. A file with neither an own command nor a reaching one stays `no command exercises`. The
branch of that message for a gate file that is no code goes, because such a file now judges.

### Unused definitions (H5)

`check_unnamed(bench, path, names, old, standing)` decides whether a missed old line is excused, once for each outermost
definition. `names` are the definitions around the line, and `old` is the parsed old module. All of this has to hold:

1. the outermost definition is a function or a class in the module's own body, it has no decorator, and no definition
   of that name stands in the new file;
2. `git grep` finds its name nowhere in the new copy, as today;
3. no tracked Python file of the new copy that is the module itself, or that names or imports it by `scan_named`, holds
   a composed lookup.

`check_composed_lookup(text)` is true for a use of `globals`, `vars`, `locals`, `dir`, `getmembers` or `__dict__`, and
for a use of `getattr` that is no call with a literal second argument. `git grep` for these words picks the files to
parse, so few are read.

### What stays unseen

The module head lists each of these, and the help page the ones a user can meet:

- **Reds:** a gate that runs its changed lines and then refuses with exit 1 and other words, or whose finding on that tree is
  another rule's.
- **Constants:** a text or a pattern inside a function, a comparison turned round, and a 0 or a 1 that alone comes or goes.
- **Gate files:** a script named in parts, by `python -m`, by `require` without its ending, or only by a data file; and
  what a self-test alone runs.
- **Legs:** those that `owed` counts.
- **Unused definitions:** a name composed in another language, a lookup on a module that is itself found by a composed
  name, and a definition that a framework or a base class finds by itself.

### The plants

`FILES` of the self-test gains these files under the tool root, and `LEGS` one unheld leg of subject `repo` for each file
the third column names:

| File | What it does | Leg |
|---|---|---|
| `check_halts.py` | exits 2 where the rows do not end in a line end; its rule is `count > 900` | itself |
| `check_reads.py` | the same, but exits 1 with `the rows do not read` where not 40 different rows stand | itself |
| `check_pairs.py` | rule one: 40 different rows, exit 1 with their number; then rule two: `count > most`, with `most = 900` and `SPARED = ("row900",)` in the module body | itself |
| `tally.py` | `--check` prints the rows and whether they pass `rows-highwater.txt`, 50, and `rules.toml`, `most = 900` | none |
| `rows_rule.py` | holds `check_twice(rows)`; its `--check` calls it and prints the rows alone | none |
| `check_uses.py` | imports `rows_rule`, prints two counts and exits with `check_twice` | itself |
| `rules.py` | `GATE_PY` with a comment that holds `--check` | `check-rules.sh`, by `bash` |
| `calls.py` | `--check` calls `show_rows` by `getattr` on its own module; `show_names` is never reached | none |
| `shapes.py`, `draws.py` | the first draws rows and holds `draw_names`; the second calls `"draw_" + sys.argv[1]` on it | none |
| `verbs.py` | holds `run_names` under a registering decorator, and a class with a method `visit_names` | none |

A plant may edit a second file, so a row of `PLANTS` may have a sixth cell, `{path: edits}`. **Loosened** is one edit:
the line of `count` goes, and the last rule gains `and not rows`, so that it never fires. **Shorter** is the same without
the loosening.

| Plant | Edits | Wanted | Reason holds |
|---|---|---|---|
| a gate whose only red is a refusal | `check_halts.py` loosened | `unproven` | `no planted red for`, `it refuses` |
| a refusal that exits 1 | `check_reads.py` loosened | `unproven` | `a changed line did not run` |
| a red of another rule | `check_pairs.py` loosened | `unproven` | `a changed line did not run` |
| a high-water file edited beside a gain | `tally.py` shorter, 50 to 90 | `does-not-apply` | `rows-highwater.txt` |
| a rule table edited beside a gain | `tally.py` shorter, `most` to 990 | `does-not-apply` | `rules.toml` |
| a limit of a gate loosened | `check_pairs.py` shorter, `most` to 901 | `does-not-apply` | `check_pairs.py old line` |
| an exception added to a gate | `check_pairs.py` shorter, `SPARED` gains `row901` | `does-not-apply` | `check_pairs.py old line` |
| a rule loosened in an imported module | `check_twice` in one line, with `and not rows` | `behaviour-changed` | `check_uses.py` |
| a handler its own file composes | `show_names` goes | `unproven` | `calls.py old line` |
| a handler another file composes | `draw_names` goes | `unproven` | `shapes.py old line` |
| a function a decorator registers | `run_names` goes | `unproven` | `verbs.py old line` |
| a method nobody names | `visit_names` goes, the class keeps `pass` | `unproven` | `verbs.py old line` |

The two controls stay `proven-smaller`. In `an imported gate module made compact` the body of `check_twice` becomes one
line with the same rule: `gate` holds `rows_rule.py`, the chain ends at `check_uses.py`, and the leg of
`check_uses.py` is a command with `red` true. In `a script of a shell leg made compact` `rules.py` takes `GATE_EDIT`:
its chain ends at `check-rules.sh`, and `owed` counts one more leg.

A probe on 2026-12-28 graded all fourteen with the code of `8f3fbd1e36`, PINNED: each one read `proven-smaller`, and the
last two and the imported rule had an empty `gate`. In the same fixture the first tree that meets all four conditions
is the third for `check_rows.py`, the second for `check_uses.py` and the third for `rules.py`. None of the twelve does for
the first three plants.

`BREAKS` gains one row for each of the twelve, and the stand-in is the old rule itself: `any exit but 0` for the reds,
the pattern alone for judging files, no constant ever changed, `check_gate_file` alone for the gate files, and the name
search alone for the definitions. The row of `a gate that always exits 0` moves to `derive_red_fault`. The copy that
`run_plant` makes of a bench leaves `gates` out, so a stand-in for the closure takes effect.

`EDITS` gains the case `helper`, whose one commit is that control over `rows_rule.py`, graded by `prove.py`. Under
`improve.gates` at `owner` nothing of it lands, and one ask names its patch.

### Direct arms

1. `derive_red_fault` over a kept reading of `check_rows.py` on the tree with a digit changed gives None. With the exit
   set to 2, the operation to `deleted`, one changed line taken out of the lines, or the deleted run set to the same
   output, it gives the words of that row.
2. The control `a gate that goes red` graded after the plant `a gate that always exits 0`, and graded on a bench of its
   own, has the same `trees` and `red`.
3. `check_judging_file` over `docs/memory/map/generated/x.json` is false for the root `docs/memory` and true for
   `memory`.
4. `scan_constant` gives a line for a limit inside a function moved from 5 to 6 and for `> 0` made `> 1`. It gives None
   for an index 0 that is added, and for a new name, a loop's target included, unless its value holds a literal the old
   text lacks.
5. A new range, `another memory root`, commits a `.memory-tree.conf` with `docs/memory`, a file `docs/memory/note.py`
   that holds `idle_rows`, and an edit of `bare.py`. `measure_range` lists `bare.py` alone, and `scan_unused` still
   calls `idle_rows` unused. At `8f3fbd1e36` it lists both files, and the name counts as used.

### Inventory

In `prove.py`: the constant `JUDGE_NOTHING`, two rows of `PARAMS`, and the functions `derive_red_fault`,
`read_memory_root`, `scan_constant`, `read_texts`, `derive_tails`, `scan_named`, `read_gates`,
`derive_reaching_legs`, `read_run_files`,
`check_unnamed` and `check_composed_lookup`. In `selftest.py`: the files of the table above and one stand-in for each old rule. The
`py.function` cell of `.lexicon.conf` grades the functions, each led by a verb the files already use.

- **Readers:** by name: `tools/improve/selftest.py`, whose `BREAKS` spells `check_planted_red`. by value: NO VALUE READERS
  — the function answers inside one grading, and only `red` leaves it.

### Migration

`check_judging_file` gains a parameter with a default, and `chains` and two rows of `params` are new keys. The kit has not
landed on the default branch, so its version stays.

### Files touched (estimate)

`tools/improve/prove.py` · `tools/improve/measure.py` · `tools/improve/improve.py` · `tools/improve/selftest.py` ·
`tools/improve/README.md` · `help/improve.md` · `memory/map/generated/symbols.json`

### Bug classes

- `refusal-counted-as-a-finding` — the class of H1; exit 1 alone is the same trap
- `predicate-designed-without-a-run-over-the-tree` — the class of H2 and H4; both rules are run over the tree again
- `rule-stated-with-no-check-that-fails` — the class of H3; the help page promised a refusal that no code gave
- `composed-name-escapes-a-name-search` — the class of H5; the limits that remain stand where the answer is used
- `two-answers-to-one-question` — the class of M3; one root, one closure and one `scan_named` serve all callers
- `vacuous-any-over-an-empty-input` — a gate commit with no changed old line would pass condition 3 by finding nothing
- `staged-break-substitutes-a-synthetic-value` — each stand-in is the old rule and no simpler one

### Alternatives rejected

- H1 by the exit code alone. The review shows a gate that refuses with 1.
- The red in place of the third tree, as today. It would take away a tree that the commit was compared on.
- H2 by the tool root, the narrower fix of finding 9. A list outside that root would stay with the name pattern.
- H2 decided by which files a run opened. The review keeps it as a second line for a longer table.
- Reading the copy's files for the closure. `measure.py` has no copy where its budget is 0.

## 5. Production-readiness checklist

- security — no new write, input or command of another origin. The legs were in the manifest, and the proof ran some.
- perf / scale — the closure adds the time of §4, a median of 9.4 s, PINNED on 2026-12-28, to a bench and to each call of
  `measure.py`. A gate module costs up to twelve asked runs once a bench, and two more commands. In the trial one run of a gate took 0.5 to 222 s, PINNED on 2026-12-27.
- error / empty / loading states — a revision or a blob that git cannot read refuses with exit 2. A file that does not
  parse is refused by the reach step, as today.
- observability — the reason counts what each altered tree lacked, the line prints the chain, and `owed` the legs left out.
- risks — far more commits of this repository owe a planted red, and fewer are proven. That is the side the brief asks for.
- testing — AC1 to AC11.
- migration — N/A — the kit has not landed, and `state.json` of a step holds results that lack a key and still read.
- user docs — `help/improve.md`.

## 6. Acceptance criteria

The builder observes AC1 to AC11 from `tools/improve`, by `python -B -c "import selftest; ..."` and direct calls of
`run_plant`, `run_range` and `run_step`. A plant took 2 to 13 seconds on node a on 2026-12-28, PINNED.

- **AC1** — When `run_plant` grades the first three plants of §4, each reads `unproven` and its reason holds the words of
  the table. When it grades each with `broken='derive_red_fault'`, `proven` is true.
  Red when: exit 2 counts, or a red counts whose tree did not run the changed line.
- **AC2** — When `run_plant` grades `a gate that goes red`, it reads `proven-smaller`, its `red` is true, and `trees` holds
  one with exit 1 whose operation is neither `deleted` nor `cut to half`. Direct arm 2 gives equal `trees` both times.
  Red when: the search stops at the first three trees, or a kept side carries the red of another commit.
- **AC3** — When the first direct arm calls `derive_red_fault`, it returns None once and the words of the table four times. For an
  empty set of changed lines a gate reads `the commit changes no old line of it`.
  Red when: one of the four conditions is left out, or no line counts as every line.
- **AC4** — When `run_plant` grades the two plants over `tally.py`, each reads `does-not-apply`, names the edited data file
  and has no `commands`. Under `broken='check_judging_file'` both are proven.
  Red when: a file is asked for by the pattern alone.
- **AC5** — When `check_judging_file` runs over each tracked `.txt`, `.tsv` and `.toml` file of this repository, 207 judge
  and 47 do not at `c75b0b7145`, and each of the 47 matches a row of `JUDGE_NOTHING`. Each file that H2 of REVIEW lists
  judges. No path for which the function of `8f3fbd1e36` answers true answers false.
  Red when: a row of the table is wide enough to take in a list that a gate reads.
  figure: DERIVED at the observed revision; the pair for `c75b0b7145` is PINNED.
- **AC6** — When `run_plant` grades the two plants that edit a constant of `check_pairs.py`, each reads `does-not-apply` with
  the file and the line, and the verdict moves under `broken='scan_constant'`. Direct arm 4 gives its four answers.
  Red when: only module-level numbers are compared, or an added index is refused.
- **AC7** — When `run_plant` grades the loosened `rows_rule.py`, it reads `behaviour-changed`, and under
  `broken='read_gates'` it is proven. The two controls are proven, with the `gate`, `chains`, `red` and `owed` of §4. When
  `run_step('helper', gates='owner')` runs, `log` is empty and one ask names the patch.
  Red when: an import or a shell script's text adds nothing, or the reaching leg is not run.
- **AC8** — When `read_gates` runs over `c75b0b7145` with the legs of its manifest, `chains` holds 558 paths, 255 more than
  `check_gate_file` marks, with `tools/memory-tree/build_records.py` and `tools/policy/policy.py` among them and
  `tools/runlog/follow_through.py` not. The ledger holds both counts and the median of five runs, and names each path
  by which the set differs. Two gradings on one bench call it once. `measure_range` marks `rows_rule.py` as `gate`.
  Red when: a self-test's text is followed, the closure is taken anew for a commit, or `measure.py` keeps its own rule.
  figure: 558 and 255 are PINNED on 2026-12-28, read by a probe with the two patterns of §4.
- **AC9** — When `run_plant` grades the four plants that remove a definition, each reads `unproven` and names an old line,
  and each is proven under `broken='check_unnamed'`. `a removed definition nobody names` stays `proven-smaller`.
  Red when: the search looks at the file of the definition alone, or a decorator or a class is not asked about.
- **AC10** — When direct arms 3 and 5 run, they give the answers of §4. `git grep -n "MEMORY_ROOT=" -- "*improve/*.py"`
  prints one line outside the self-test, and it stands in `read_memory_root`.
  Red when: one of the three modules reads the root by itself.
- **AC11** — When `run_plant` grades `smaller` on a fresh bench, it reads `proven-smaller` with an empty `gate`, the same
  `owed` as before, and `bench["runs"]` rises by 13, as with the module of before.
  Red when: an ordinary script is asked for a red or given a reaching leg.
  figure: 13 is DERIVED from `work_runs` and `trees`, plus the one tried tree that gave a traceback.
- **AC12** — When a reader opens the module head of `tools/improve/prove.py`, each line of "What stays unseen" is there. The
  README states the four conditions, the table, the closure and `chains`, and its rows for importers name `read_gates` and
  `read_memory_root`. `help/improve.md` says that any file that is no code, and a constant of a gate file, read
  `does-not-apply`, what a planted red is, and that `no command` in a measurement means no command of the file's own.
  `git grep -nE "exits non-zero|a script a leg of" -- "*improve/README.md" help/improve.md` prints nothing.
  Red when: a page keeps the narrow rule, or a limit stands in no document.

## 7. Gates

`improve selftest` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `recall floor` · `recall floor arms`

The close runs these. The leg `improve selftest` waits for the owner's typed opt-in, so each arm is observed RED and then
GREEN by a direct call. The plants, their breaks and the case `helper` add about five minutes, an estimate, to a suite
whose budget row leaves more than that, so that row stays.

New arm: tools/improve/selftest.py · covers AC1 AC4 AC6 AC7 AC9 · the twelve plants and two controls over `prove.py` of `8f3fbd1e36` · none
New arm: tools/improve/selftest.py · covers AC2 AC3 · each condition of `derive_red_fault` taken out in turn · none
New arm: tools/improve/selftest.py · covers AC8 AC10 AC11 · direct arms 3 and 5, and the run count, over the modules of `8f3fbd1e36` · none

## 8. Open questions

- **F1 — Which of the legs that reach a gate file does the proof run?** The median Python gate file is reached by 84
  Python legs, PINNED on 2026-12-28 at `c75b0b7145`, because the way through imports is long.
  - (a) The two nearest that are seen to run a line of the file. The rest are counted in `owed`, and the bar runs them.
  - (b) The nearest one alone. It is cheaper, and a file that two gates use is then judged by one of them.
  - (c) All of them. At twelve runs each that is about a thousand runs for one commit, past the four hours that
    `LIMITS` of `improve.py` gives a whole step, so it is not admitted.

  Recommendation: (a). It holds the proof inside the step's budget, and it says what it left out.
  RESOLVED (agent, 2026-12-28, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — Which constants count, beside a number or a collection at module level?** The review's fix compares every number
  of the file, and the brief names module level.
  - (a) Any literal bound outside a function, and every number elsewhere, with a lone 0 or 1 let through.
  - (b) Numbers and collections at module level alone. A limit written into a function's comparison stays open.

  Recommendation: (a). It holds all that (b) holds, and it refuses one of the 41 trial commits, which (b) refuses too.
  RESOLVED (agent, 2026-12-28, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — When could a composed lookup reach a module?** Seven files here import a module by a composed name.
  - (a) Where the file is the module, or names or imports it by the rule of the closure. A module found by a composed name
    is a stated limit.
  - (b) Where any file imports by a composed name, for every module. Then no removed definition is excused in this
    repository, so the excuse the review keeps is void.

  Recommendation: (a). The names those seven files look up stand whole in data files, where `git grep` finds them.
  RESOLVED (agent, 2026-12-28, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F4 — Does the closure go on through a self-test?** Today's rule marks a held suite, because a leg names it.
  - (a) No: a judging file that no unheld leg runs names nothing. A module that only a suite runs stays ordinary.
  - (b) Yes. Then every graded script outside `memory/` is a gate file, and no script of this repository is ordinary.

  Recommendation: (a). A suite's subject is what it tests, and no part of the suite's rule.
  RESOLVED (agent, 2026-12-28, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-28 · initial draft, from H1, H2, H3, H4, H5 and M3 of
  2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.
- rev-2 · 2026-12-28 · §4, §6 · folds `2026-12-28-build-TOOL-aHonedEdge-11-deviation-16`,
  `2026-12-28-build-TOOL-aHonedEdge-11-deviation-17`, `2026-12-28-build-TOOL-aHonedEdge-11-deviation-18`,
  `2026-12-28-build-TOOL-aHonedEdge-11-deviation-19` and `2026-12-28-build-TOOL-aHonedEdge-11-deviation-20`. The closure
  holds 558 files, PINNED at `c75b0b7145`. A file under `.github/` names what its text names, a fresh name with a literal
  of its own is a changed constant, a loop's target is compared, AC11 counts 13 runs, and `scan_named` takes the index of `derive_tails`.

## 10. Reuse audit

The scout record `memory/builds/aHonedEdge/build/2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md` names the judge's
`read_old_side`, `measure_reach` and manifest reader as the seam, and they now stand in `prove.py`. This unit extends
`prove.py#read_old_side`, `prove.py#check_judging_file`, `prove.py#check_gate_file`, `prove.py#read_commands` and
`prove.py#measure_reach`, and moves the read in `improve.py#resolve_build`. The tables `PLANTS`, `BREAKS`, `STEPS` and
`EDITS` of the self-test take the new rows. The same record names `tools/codebase-map/map_lib.py` as a reference index. An
adopter may not have that kit, and its index holds definitions and no script names, so the closure is written here.

Read by probe on 2026-12-28, with today's code: the fourteen plants all read as proven, and the counts of §4 come from a
reading of the tree at `c75b0b7145`.

The recall query found the class records of H1 and H5, filed with the review, and no older rule on how a gate file is
found.

Recall terms used: gate file planted red refusal finding judging file waiver limit closure import leg argv composed name
getattr MEMORY_ROOT fallback prove.py.
