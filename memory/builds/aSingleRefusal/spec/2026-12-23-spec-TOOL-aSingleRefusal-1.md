# TOOL-aSingleRefusal-1 — a commit is refused once, with every fault in one last list, and its map and index are rendered into it

**Status:** CLOSED · rev-2 · 2026-12-23 · node a · Tier-2 · base e0f261ed · streams tooling · order 1 · closes TOOL-aCountedHours-5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aSingleRefusal-1-concept-tests-instruments.md](../build/2026-12-23-build-TOOL-aSingleRefusal-1-concept-tests-instruments.md) | research | TOOL-aSingleRefusal-2 |
| [2026-12-23-build-TOOL-aSingleRefusal-1-deviation-1.md](../build/2026-12-23-build-TOOL-aSingleRefusal-1-deviation-1.md) | deviation | — |
| [2026-12-23-build-TOOL-aSingleRefusal-1-deviation-2.md](../build/2026-12-23-build-TOOL-aSingleRefusal-1-deviation-2.md) | deviation | — |
| [2026-12-23-build-TOOL-aSingleRefusal-1-research-concept-tests.md](../build/2026-12-23-build-TOOL-aSingleRefusal-1-research-concept-tests.md) | research | TOOL-aSingleRefusal-2 |
| [2026-12-23-build-TOOL-aSingleRefusal-1-widen-1.md](../build/2026-12-23-build-TOOL-aSingleRefusal-1-widen-1.md) | widen | — |
| [2026-12-24-build-TOOL-aSingleRefusal-1-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-aSingleRefusal-1-1-acceptance-ledger.md) | log | TOOL-aSingleRefusal-2 TOOL-aSingleRefusal-3 TOOL-aSingleRefusal-4 TOOL-aSingleRefusal-5 TOOL-aSingleRefusal-7 |
| [2026-12-24-build-TOOL-aSingleRefusal-1-agent-ledger.md](../build/2026-12-24-build-TOOL-aSingleRefusal-1-agent-ledger.md) | log | TOOL-aSingleRefusal-2 TOOL-aSingleRefusal-3 TOOL-aSingleRefusal-4 TOOL-aSingleRefusal-5 TOOL-aSingleRefusal-7 |
| [2026-12-23-prompt-TOOL-aSingleRefusal-1-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aSingleRefusal-1-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aSingleRefusal-1-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aSingleRefusal-1-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aSingleRefusal-1-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aSingleRefusal-1-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aSingleRefusal-1-4-builder.md](../prompts/2026-12-23-prompt-TOOL-aSingleRefusal-1-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aSingleRefusal-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aSingleRefusal-1-brief.md) | research | TOOL-aSingleRefusal-2 |
| [2026-12-24-review-TOOL-aSingleRefusal-1-closing-diff-round1.md](../reviews/2026-12-24-review-TOOL-aSingleRefusal-1-closing-diff-round1.md) | diff-review | TOOL-aSingleRefusal-2 |

<!-- /gen:spec-records -->

## 1. Goal

A refused commit ends with one numbered list of every fault its checks found, so an author who reads the last lines fixes
them all at once. A stale codebase map or build index is rendered into the commit, whether or not the commit names paths.

## 2. Scope (IN)

- **S1** — `add_refused_gate` takes the refusing leg's output and keeps one entry for each refusal line in it. A leg that
  prints no such line is one entry, its name. Observed by AC1 and AC8.
- **S2** — The hook's last lines on a refusal are the numbered list of every entry. Observed by AC1.
- **S3** — A render that did not happen puts its reason in the list, under the check it left red. Observed by AC4.
- **S4** — The derived legs run before the memory hygiene leg. Where the map leg reds on a stale artifact, the hook renders
  the map, stages it and runs the derived legs once more. Observed by AC2.
- **S5** — The staged read, the derived legs and the hygiene leg all read the index git handed the hook, in every form of
  the commit. Observed by AC3.
- **S6** — A render for a commit given paths is staged into the index git commits and into the one it keeps. Observed by
  AC2.
- **S7** — A render is declined unless `memory.staged-render` reads `on`. The map's render, and the index's for a commit
  given paths, are declined too unless the work tree holds nothing but what this commit holds. The index's render for every
  other form keeps the rule of `gen_build_index.py --write-staged`: an unstaged change to a render input declines it, and an
  untracked file does not. Observed by AC4.
- **S8** — A refused commit given paths puts back the files a render moved, from the index as it stood before the render,
  and takes away a file the render created. A renderer that fails halfway does the same in every form of the commit. The
  bytes put aside stay in git's object store, and the hook names them. Observed by AC5 and AC6.
- **S9** — A clean commit runs the same legs as before, once each. Observed by AC7.
- **S10** — The help pages, the kit texts and the hook's own comments that state the old order or the old index say the new
  one. Observed by AC9.

## 3. Non-goals (OUT)

- A separate preflight command. The hook already runs every check.
- Any change to what a check refuses, or to the hook's exit codes.
- Rendering from the index, for a commit made beside other unsaved changes. S7 says which of them decline a render.
- Rendering for the map leg's other failure, artifacts that are fresh in the work tree and not staged.
- An edit of `tools/memory-tree/gen_build_index.py`. Its staged mode still declines a commit given paths, and the hook
  calls the plain mode there.
- Putting files back after a refusal of `git commit -a` or `git commit -i`. The brief asks it for a commit given paths.
- A suite run whole. Each new arm runs by itself.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| `add_refused_gate` keeps the basename of the gate and nothing it said | `.githooks/pre-commit#add_refused_gate` |
| The last line of a refusal names no fault | `.githooks/pre-commit@44a6bcf5:462` |
| The staged read takes the real index, and one guard alone reads the handed one | `.githooks/pre-commit@44a6bcf5:262`, `.githooks/pre-commit#read_hook_staged` |
| The hygiene leg runs outside the handed index, and only its render runs inside | `.githooks/pre-commit@44a6bcf5:341` |
| The derived legs run last, outside the handed index | `.githooks/pre-commit@44a6bcf5:456` |
| Three blocks refuse with a bare `rc=1`, so no list and no journal names them | `.githooks/pre-commit@44a6bcf5:392`, `.githooks/pre-commit@44a6bcf5:416`, `.githooks/pre-commit@44a6bcf5:440` |
| The staged render declines an index that is neither the repository's own nor its `.lock` | `tools/memory-tree/gen_build_index.py#check_staged_write` |
| The map leg prints `FAIL <test name>` for each failed test | `tools/codebase-map/test_codebase_map.py@64c9f798:364` |
| Every artifact of both renderers lies under `memory/` | `tools/codebase-map/gen_map.py#_artifacts`, `tools/memory-tree/library_views.py` |

### Which index each form hands over

Probed on 2026-12-23 with git 2.56.1 in a scratch repository. The hook reads the form off the handed name.

| Commit | Handed index | What git keeps afterwards |
|---|---|---|
| plain | the repository's own | the same file |
| `-a`, or `-i <path>` | `index.lock` | the same file, renamed |
| `-- <path>` | `next-index-<pid>.lock` | `index.lock`, a second file |

Only the last row needs a render staged twice. A render staged into one of the two files is lost from the other. The hook
adds to `next-index-<pid>.lock` and to `<index>.lock`, where `<index>` is what `git rev-parse --git-path index` names.

### The order of the hook

1. The branch guard, the straggler guard, the staged read and the policy guard, as today.
2. The derived legs, moved up as one block. Their output is captured and then printed.
3. The memory hygiene leg, or the red-fix join where no memory path is staged.
4. The frozen-spec, cutoff-dates and lexicon blocks, as today. Each refuses through `add_refused_gate`, so the refusal
   journal gains their names.
5. On a refusal: the put-back where it is owed, the line "a gate failed", the journal, and then the list, last.

A map render can make a commit hold its first memory path. The flag that starts the hygiene leg is therefore set when a
render staged a path under `memory/`.

The staged read runs once, under the handed index. `read_hook_staged` then prints the names that read kept, and its second
`git diff` goes.

### The list

`add_refused_gate <gate> [<output>] [<reason>]` reads the output line by line:

| Line | What it does |
|---|---|
| `<WORD> check <N> FAILED…`, or `FAIL …` at the line's start | opens an entry |
| `pre-commit: <leg> FAILED…` | is an entry only where that leg opened none since the last such line |
| blank, or opening `front-matter:`, `build-index:`, `leg rows:` or `memory-hygiene:` | is skipped |
| any other | joins the open entry, for at most three lines |

Each entry is one line, cut at 300 characters. With a reason, the check 9 entry, or the entry of
`test_generated_artifacts_are_fresh`, is followed by one indented line of its own, so the cut never drops the reason:

```text
pre-commit: REFUSED — 2 fault(s). Every check ran, so this is the whole list; fix them all, then commit once:
  1. HYGIENE check <N> FAILED — recording-file names not matching … · memory/builds/aCountedHours/build/bad-name.md
  2. HYGIENE check <N> FAILED — generated build index differs from a fresh render: · memory/LIVE.md (stale …)
     render NOT staged — the work tree holds changes this commit does not: tools/x.py
```

A leg with no such line reads `<name> refused; its own lines are above`.

### The render

`write_commit_render <renderer argv…>` serves the map in every form, and the index in the form given paths. The other forms
keep `gen_build_index.py --write-staged` for the index, which already puts back what it wrote and has its own narrower rule
for the work tree (`tools/memory-tree/gen_build_index.py#check_staged_write`). `write_commit_render` does, in order:

1. The switch: `policy.py get memory.staged-render`, the key the staged mode reads. Anything but `on` declines.
2. The work tree: `git diff --name-only` and `git ls-files --others --exclude-standard`, both under the handed index. Any
   name declines, and the reason shows the first three.
3. A copy of the handed index is kept as `before_index`, once per hook run.
4. The renderer runs under the handed index.
5. What it moved is read by the two commands of step 2, limited to `memory/`. Nothing moved declines.
6. `git add -A` stages those paths into each index of the form, and one line names each path.

A renderer that exits non-zero, or a refused `git add`, puts back what moved and declines. The reason holds the exit code
and the renderer's last non-empty line. Every decline leaves its reason in one variable. A renderer or a python that does
not resolve is a reason too. After a map render the derived legs run once more. After an index render the hygiene leg does.
That second run decides.

The staged mode's reason is its `render NOT staged` line. Where it fails and prints none, the reason is the exit code and its
last non-empty line, as above. A tree the generator cannot render at all ends that way: `main` prints the error as one
`build-index: <message>` line on stdout and exits 1 (`tools/memory-tree/gen_build_index.py#main`), and no file has moved.
An exception it does not name goes to stderr instead. The hook therefore captures both streams of every renderer as one, with
`PYTHONUNBUFFERED=1`, so the last line read is the last one written.

Two points differ from the tested prototype, and both are stricter:

- The prototype listed untracked files under the real index. A new file that is staged and not named by the commit is
  tracked there, so it was missed. The probe of 2026-12-23 showed the handed index lists it.
- The prototype ran the renderer outside the handed index. A path the commit deletes is still in the real one. Both
  renderers ran clean under a handed index on 2026-12-23, in a scratch clone.

### The put-back

`remove_commit_render <path…>` takes each path in turn:

1. Where the file exists, `git hash-object -w` stores its bytes, and one line prints the path and the blob id. Where that
   fails, the file stays as it is and is named.
2. A path `before_index` holds is written back by `git checkout-index -f`. Any other is a file the render created, and goes.

The work tree equalled the handed index before the render, so `before_index` holds the author's own bytes. A file somebody
writes under `memory/` while the renderer runs cannot be told from its output. Step 1 keeps those bytes, so no line is lost.
A file outside `memory/` is never read, staged or put back.

It runs in two places. On a refused commit given paths it takes the paths the render staged. On a failed renderer it takes
what differs from `before_index` under `memory/`. Git drops both indexes of a refused commit given paths. Without the
put-back the next try would find the rendered files changed and decline.

### What it does not do

- A commit that `commit-msg` refuses, or whose editor is closed empty, has already left this hook. Its rendered files stay
  in the work tree, and the next try given paths declines and names them. `git restore <paths>` clears them.
- A hook ended by a signal puts nothing back, with the same remedy.
- After a refused `git commit -a` the rendered files stay changed, and the next `-a` takes them along. A file the render
  created is untracked then, so the next render declines and names it.

### Inventory

| Name | Kind | Cell | Lexicon answer |
|---|---|---|---|
| `write_commit_render` | function in `.githooks/pre-commit` | `sh.function` | OK |
| `remove_commit_render` | function in `.githooks/pre-commit` | `sh.function` | OK |

The answer is `python tools/lexicon/lexicon.py --suggest <name> --as sh.function`, run on 2026-12-23. The rest are shell
variables, which no cell grades.

### Rollout

The render is behind `memory.staged-render`, which this repository has on and whose default is off. The list and the order
are live at the merge. `core.hooksPath` can name another checkout's hooks, so a commit of this worktree may still run the old
hook. The probes of section 6 therefore run in a scratch clone whose own `.githooks` holds the change.

The unit owes no kit version. `.githooks/pre-commit` ships by its branch-guard region alone, which does not change. The kit
texts below move the run-gates and memory-tree kits, and the lander mints both versions.

### Files touched (estimate)

- `.githooks/pre-commit`
- `.githooks/pre-commit.test.sh`
- `help/commit-render.md`
- `help/commit-checks.md`
- `help/README.md`
- `help/deviation-close.md`
- `tools/run-gates/precommit.py`
- `tools/run-gates/README.md`
- `tools/memory-tree/README.md`
- `tools/memory-tree/ratchet.py`
- `memory/project/shell-role.txt`
- `memory/project/code-purpose-pending.txt`
- `memory/map/generated/symbols.json`

`tools/run-gates/precommit.py` changes in its docstring alone, where it says the hook runs it outside the handed index. The
run-gates README says it runs after the hygiene block. The memory-tree README and `help/commit-checks.md` say the selectors
miss a path that only a temporary index stages, and so does the docstring of `tools/memory-tree/ratchet.py`, which changes
there alone. `help/deviation-close.md` says the hook does not render into a partial commit.
`memory/project/shell-role.txt` takes the grown rows of the two hook files
through `ratchet.py widen`, with its record. `memory/project/spawn-idiom-sites.txt` takes a row only if the build adds a
counted shape, which it should avoid. `memory/project/code-purpose-pending.txt` takes two rows, for the suite's new helpers
`check_reason_line` and `run_form_commit`.

### Alternatives rejected

- **A preflight command.** It would repeat a run already paid for, and an author would have to remember it.
- **Teach the generator's staged mode the third index.** Its rule that a foreign index is declined has arms of its own, and
  the map would still need the hook's version.
- **Save the rendered files' bytes instead of the index.** What a render will move is not known before it runs.

## 5. Production-readiness checklist

- security — No check is dropped, and a commit given paths is graded where it was not. The hook writes under `memory/`
  alone, and only with the switch on.
- perf / scale — A clean commit gains no leg. A commit given paths that holds a record now pays for the hygiene leg's real
  work, about 35 s (PINNED 2026-12-23, node a). A stale commit pays one render and one more run of its leg, in place of a
  whole second try.
- error / empty / loading states — A policy that does not read, a renderer that fails, and a refused `git add` each decline
  with a reason and leave the work tree as it was.
- observability — The list, one line for each path rendered or put back, and three more leg names in the refusal journal.
- risks — A captured leg prints only when it ends. A new leg whose refusal line has another shape is listed by its name.
- testing — Replays in a scratch clone, and six new arms.
- migration — N/A: no stored shape changes, and reverting the commit restores the old hook.
- user docs — `help/commit-render.md`, `help/commit-checks.md`, `help/deviation-close.md` and the index line in
  `help/README.md`.

## 6. Acceptance criteria

The replays run in a scratch clone whose `.githooks` holds the change, with `GOV_DEFAULT_BRANCH` naming its branch. The
script `run2.sh` in `2026-12-23-build-TOOL-aSingleRefusal-1-concept-tests-instruments` is the pattern.

- **AC1** — When `git commit` runs with prose and a typed count planted in a dossier and a record under a bad name, it is
  refused once, and `tail -n 4` of its output names all three.
  Red when: an entry is missing, or any line follows the list.
- **AC2** — When `git commit` runs over a stale map and a stale index, and again as `git commit -- <paths>`, each lands in
  one try. `git show --stat HEAD` lists `memory/map/generated/symbols.json` and `memory/LIVE.md`, and `git status --short` is
  empty.
  Red when: the derived legs run after the hygiene leg, or a render is staged into one index alone.
- **AC3** — When a record under a bad name is committed as `git commit -- <path>`, the commit is refused, and
  the list holds `HYGIENE check <N> FAILED — recording-file names not matching`. As `git commit -a`, with the record added by
  `git add` and not yet committed, so is it. That check grades a name only when it is new to the tree.
  Red when: the hygiene leg or the staged read takes the real index, as at `e0f261ed`.
- **AC4** — When the commit of AC2 is tried in each state below, it is refused, and the line under the stale check's entry
  gives the reason.
  Red when: the reason is printed above alone, or a declined render is staged.

| State | Reason names |
|---|---|
| `memory.staged-render` reads `off` at the landed revision | the key |
| another tracked file is changed and not staged | that file, under the map's entry in every form, and under the index's for a commit given paths or where the file is a render input |
| given paths, a new file is staged and not named | that file |
| the renderer exits 1 | the exit code |
| a plain commit holds a build README whose front matter types a `status:` its specs already carry | that README |

- **AC5** — When the commit of AC2, given paths, also holds a record under a bad name, it is refused with one fault. The
  rendered files hold the bytes they had, a file the render created is gone, and `git cat-file -p <id>` prints what was put
  aside. The same commit without the bad record then lands in one try.
  Red when: the put-back is cut, or a created file stays.
- **AC6** — When a stand-in `gen_map.py` rewrites one file under `memory/`, creates another and exits 1, a plain
  `git commit` and one given paths are both refused. Nothing that renderer wrote is left, staged or changed:
  `git status --short` names neither file, and `git cat-file -p <id>` prints what was put aside.
  A stale index of the plain commit may still be rendered after it, and that render stays staged, as in any refused plain commit.
  Red when: only the form given paths puts files back.
- **AC7** — When `timeit.sh` of the instruments record times clean commits under both hooks in turn, the median of the
  changed hook lies inside the range of the old one, for a document outside `memory/` in both forms and for a plain commit
  of a record.
  Red when: a leg runs twice on a clean commit.
  cost: about a minute for each commit (PINNED 2026-12-23, node a). Three pairs of each kind answer it.
  figure: DERIVED at the observation. A commit given paths that holds a record is timed and reported, and not compared.
- **AC8** — When stand-ins for `deviation_join.py`, `ratchet.py` and `lexicon.py` each exit 1, the list names each by its
  basename. With exit 2 the commit still lands and prints its `could not run` line.
  Red when: a block still refuses with a bare `rc=1`.
- **AC9** — When `grep -c "never staged there" help/commit-render.md` and
  `grep -c "runs this outside the index" tools/run-gates/precommit.py` run, each prints 0. `help/commit-render.md` names the
  map, the form given paths, the put-back and the three limits of section 4.
  Red when: a text still states the old order or the old index.

## 7. Gates

The bar runs once, at the end of the build. The pass legs run after this unit. No suite runs whole.

`memory hygiene` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `branch-guard self-test` · `govkit selftest` · `drift-audit selftest` · `recall floor` · `recall floor arms`

New arm: .githooks/pre-commit.test.sh · covers AC1 · stand-in legs print three refusal lines of the two shapes among progress lines, and the last lines name all three; staged by the list cut from the exit · none
New arm: .githooks/pre-commit.test.sh · covers AC2 AC3 · stand-in renderers over a stale map and a stale index, plain and given paths, both inside the commit with a clean status; staged by the add into `index.lock` cut, and by the hygiene leg run outside the handed index · none
New arm: .githooks/pre-commit.test.sh · covers AC4 · the five states of the table; staged by the reason dropped from the list, by the untracked listing read under the real index, and by the reason read off the `render NOT staged` line alone · none
New arm: .githooks/pre-commit.test.sh · covers AC5 · a refused commit given paths, then the same without the fault; staged by the put-back cut · none
New arm: .githooks/pre-commit.test.sh · covers AC6 · a renderer that exits 1 halfway, plain and given paths; staged by the put-back limited to the form given paths · none
New arm: .githooks/pre-commit.test.sh · covers AC8 · each of the three blocks' refusals read from the list; staged by one block's bare `rc=1` · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-prompt-TOOL-aSingleRefusal-1-brief`.
- rev-2 · 2026-12-23 · S7 · §3 · §4 The list, The render, Rollout, Files touched · §5 · AC3, AC4, AC6 · §7 · folds two
  deviation records: `2026-12-23-build-TOOL-aSingleRefusal-1-deviation-1` (the index render of a commit given no paths keeps the
  generator's narrower rule) and `2026-12-23-build-TOOL-aSingleRefusal-1-deviation-2` (two more texts that named the old
  index). AC3 and AC6 say what the build's replays showed is owed, and the hygiene checks are no longer cited by number.

## 10. Reuse audit

No scout record of this build exists. The seams were read in the code:

- `with_hook_index` and the check 9 render of `TOOL-aTrimmedWait-3`, both in `.githooks/pre-commit`. The unit widens the
  first to every leg and gives the second a sibling.
- `resolve_kit_gate`, `resolve_hook_python` and `print_kit_miss`, as they stand.
- `gen_build_index.py --write-staged`, unchanged, for the forms it admits.

No existing seam fits a render staged into two indexes, or the put-back: `check_staged_write` declines that form by name, and
its own undo is in memory inside one python process.

`gotchas.py --for-paths` over the touched files selects `hand-named-gate-list-green-while-the-bar-reds`. The derived legs
stay unnamed in the hook, but for the map's one test name that starts its render. It selects `two-answers-to-one-question`,
answered by one staged read. It selects `vacuous-any-over-an-empty-input`, answered by a render that moved nothing being a
decline. It selects `commit-time-diff-blind-to-amend`, whose `diff-tree` read in the frozen-spec block stays.

Recall terms used: pre-commit next-index partial-commit write-staged staged-render check-9 red-fix-limits red-fix-message GATE_PUSH_BASE GATE_ATTRIBUTE in-place-close commit-msg refusal-list
