# TOOL-dTwinnedHeads-2 — the closing review's batch over R18: a bounded checker run, remedies that clear their red, and a case for every branch

**Status:** CLOSED · rev-2 · 2026-12-24 · node d · Tier-2 · base 45493d9c · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dTwinnedHeads-1-agent-ledger.md](../build/2026-12-24-build-TOOL-dTwinnedHeads-1-agent-ledger.md) | log | TOOL-dTwinnedHeads-1 |
| [2026-12-24-build-TOOL-dTwinnedHeads-2-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dTwinnedHeads-2-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dTwinnedHeads-2-deviation-3.md](../build/2026-12-24-build-TOOL-dTwinnedHeads-2-deviation-3.md) | deviation | — |
| [2026-12-24-build-TOOL-dTwinnedHeads-2-seen-red.md](../build/2026-12-24-build-TOOL-dTwinnedHeads-2-seen-red.md) | log | — |
| [2026-12-24-prompt-TOOL-dTwinnedHeads-2-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dTwinnedHeads-2-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dTwinnedHeads-2-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dTwinnedHeads-2-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dTwinnedHeads-2-brief.md](../prompts/2026-12-24-prompt-TOOL-dTwinnedHeads-2-brief.md) | research | — |
| [2026-12-24-prompt-TOOL-dTwinnedHeads-2-fold.md](../prompts/2026-12-24-prompt-TOOL-dTwinnedHeads-2-fold.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

A kickoff checker that hangs is reported inside its bound, every remedy R18 prints clears the red it is
printed for, and every branch of R18 is held by a case of arm 28. These are the three items, M1 to M3, of
`memory/builds/dTwinnedHeads/reviews/2026-12-24-review-TOOL-dTwinnedHeads-1-diff-review-round1.md`.

## 2. Scope (IN)

- **S1** — `run_kickoff_checker` in `tools/roles/handoff.py` runs the kickoff checker under
  `CHECKER_BOUND_S`, its output sent to temporary files and never to a pipe. R18, `resolve_card_path` and
  the `--task-skeleton` run of `render_handoff` call it, and none of the three keeps a run of its own.
  Observed by AC1 and AC2.
- **S2** — Past the bound the runner ends the checker's process tree through an inline copy of the
  `run_tree_kill_py` block, then raises `subprocess.TimeoutExpired`. Observed by AC1 and AC5.
- **S3** — A `### Prompt` sub-head under `## The brief` has its own message, printed whether or not
  `Prompt` is declared, and a declaration of `Prompt` has its own. Observed by AC3.
- **S4** — Arm 28 of `tools/roles/render_agents.py` holds the cases of §4, twenty-three assertions, so
  that each branch of R18 taken out fails a case. Observed by AC4.
- **S5** — The header of `tools/roles/check_roles.py`, `tools/roles/README.md` and `help/roles.md` state the
  exception for a sub-head named `Prompt`. Observed by AC6.

This unit's AC4 supersedes the claim in AC3 of TOOL-dTwinnedHeads-1 that each branch of R18 has a case. That
spec is CLOSED and is not edited.

## 3. Non-goals (OUT)

- The report's class-level suggestions: a source scan for a piped call with a bound, and new checklist
  questions.
- Any change to which sub-heads R18 refuses.
- Any other call in the kit that runs a child under a bound, `read_reuse_slot` and `run_breaker_draw` among
  them.
- The brief skeleton, and the `reads` of any role.
- The general runner build dFurnishedOrders wrote on its unlanded branch (§4, Alternatives rejected).
- No kit version bump. No merge and no push without the owner's explicit ask.

### Edges

- **consumes-from** external — rule R18 and arm 28 as the CLOSED unit TOOL-dTwinnedHeads-1 built them.
  Without them there is nothing here to correct.

## 4. Design

Code facts were read at e1e5530f85, the branch's head, since `base` holds neither R18 nor arm 28.

### The runner

It sits in `tools/roles/handoff.py` between `resolve_kickoff_checker` and `resolve_card_path`, directly after
the inline tree-kill block, and `import signal` joins the imports for that block.

```python
def run_kickoff_checker(root, bash, checker, *argv):
    """..."""
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        proc = subprocess.Popen([bash, str(checker), *argv], cwd=root, stdin=subprocess.DEVNULL, stdout=out,
                                stderr=err, **({} if os.name == "nt" else {"start_new_session": True}))
        try:
            code = proc.wait(timeout=CHECKER_BOUND_S)
        except subprocess.TimeoutExpired:
            run_tree_kill(proc)
            raise
        said = []
        for sink in (out, err):
            sink.seek(0)
            said.append(sink.read().decode("utf-8", "replace").replace("\r\n", "\n").replace("\r", "\n"))
    return subprocess.CompletedProcess(proc.args, code, *said)
```

- It answers what `subprocess.run` answered, so each caller keeps its `except` clause, its words and its
  reading of `returncode`, `stdout` and `stderr`. `resolve_card_path` reads `stderr`, hence the second file.
- The newline folding keeps what `encoding=` did: a text-mode pipe turns CRLF and CR into LF.
- `CHECKER_BOUND_S` is read at call time, so an arm can lower it. The bash and the checker are arguments,
  because each caller words a missing one differently.
- `wait` returns when the direct child ends. A file has no reader to block, so a descendant that still holds
  the output cannot hold the call.

### Ending the process tree

The brief left this to the spec. A probe on 2026-12-24 ran each form on this node, over a checker whose
last command is the sleep, one that forks it, and one busy in a bash loop. The bound was one second.

| Form | `exec sleep` | forked `sleep` | bash loop |
|---|---|---|---|
| pipes, `subprocess.run` (today) | returned when the sleep ended, 22.0 s | the same, 23.1 s | not run |
| files, the direct child killed | returned at 1.0 s, the sleep left running | the same | returned at 1.0 s, the bash left running |
| files and `run_tree_kill` | returned at 1.3 s, nothing left | returned at 1.3 s, the sleep left running | returned at 2.0 s, nothing left |

The files give the bound. The tree kill gives the end of a checker that hangs in bash itself, which would
otherwise run on with no limit after every render and every leg. It does not reach a process an MSYS bash
forked, which the block's own docstring in `tools/lib/run_tree_kill.py` says; the runner's docstring repeats
that limit.

The unit takes the tree kill. Its cost is one block of about twenty lines and no new parity row: the
`run_tree_kill_py` row of `tools/lib/resolve-python.test.sh` finds each copy by its marker, so it grades this
one from the commit that adds it. The block is copied byte for byte, markers included. §8 F1 records the pick.

### The messages for `Prompt`

The `prompt` key reads the `## The prompt` section, so no key and no declaration hands on a sub-head of that
name. The name is compared lower-cased, as R18 compares every other.

| Case | Line opens | The text |
|---|---|---|
| the sub-head is written, declared or not | `roles: <checker>: R18 — ` | the brief sub-head `### Prompt` is handed to no role, and no key or declaration changes that, since `prompt` is read from `## The prompt`: remove this sub-head; under another name it is graded as any new one |
| `Prompt` is declared, written or not | `roles: <lib>: R18 — ` | UNHANDED_BRIEF_HEADS declares `Prompt`, and a declaration clears no sub-head of that name, since `prompt` is read from `## The prompt`: remove this declaration |

- With both present both lines print. Each remedy clears its own line, and the two together clear the leg.
- The report names renaming as a second way out. Renaming alone leaves the leg red, because the new name is
  itself a sub-head with no key and no declaration. So the message gives removal as the remedy and says what
  a new name meets.
- Neither line holds `add its key`, `declare it` or `roles are handed it`.
- In code, the `prompt` test comes first in each loop of `check_brief_heads`. The general sub-head test
  becomes its `elif`, without the `== "prompt"` half, and the test of a declared key becomes an `elif`.

The other remedies hold already. `Limitations` and `Reuse` are a keyed and a declared sub-head, and `clean`
expects no line for either.

### Arm 28

A case now carries the lines it expects, in order: for each, what it opens with (the checker, the library or
the unarmed note) and the words it names. The arm asserts the number of lines, each opening and each word, and
the words a case names now apply to the note as well. The arm gains `import time`.

Kept as they are: `clean`, `extra`, `undeclared`, `reasonless`, `stale`, `held`, `unread`, `excluded`,
`exits` and `silent`. Five gain words or a staging, and eight assertions are new:

| Case | What it stages | Expected |
|---|---|---|
| dropped, changed | as today | also names `### limitations` |
| no-prompt, changed | as today | also names `## The prompt` |
| no-checker, changed | as today | the note says no kickoff checker resolves |
| no-bash, changed | as today | the note says no bash runs it |
| hang, changed | `exec sleep 60`, the bound 1 | the `did not answer` line, in under half the sleep |
| hang-fork | `sleep 60; :`, the bound 1 | the same |
| outside | `### Stray` under `## Drawn from the session` | no R18 line, and the clean summary |
| prompt-head | `### Prompt` before `### Reuse` | one line on the checker, the first text above |
| prompt-declared | the same, with `Prompt` declared | that line, and the second text on the library |
| no-start | `handoff.resolve_bash` bound to answer a path that names no file | the `did not answer` line, `R18 graded nothing` |
| tree-kill | `handoff.run_tree_kill` bound, in both hang cases, to a wrapper that calls it and records `proc.poll()` | two records, neither None |
| card-caller | `run_kickoff_checker` bound to raise `TimeoutExpired`, over a checker holding `:` | `resolve_card_path` answers that `--card --path` did not answer |
| task-caller | the same | `render_handoff`, over a role reading `task:title`, refuses that `--task-skeleton` did not answer |

Twenty cases of the table loop, `tree-kill` and the two callers make 23 assertions.

- **The elapsed limit is half the sleep, 30 s (PINNED), and only the hang cases carry it.** The whole call
  took 1.5 s on a quiet node and up to 9.4 s on a loaded one, both on 2026-12-24, so a limit of a few seconds
  would red under load. The piped form takes the whole sleep.
- **A branch taken out may raise.** The call of `check_roles` is wrapped in `except Exception`, which turns
  the error into the case's failure, so the arm names the case and goes on.
- **The caller cases use the fixture.** They bind `resolve_kickoff_checker` to the fixture's checker,
  `KIT_DIR` and `WORK_ORDER` as arm 26 does, `CLAUDE_CODE_SESSION_ID`, and `lib.read_policy_setting`, which
  only `run_selftest` binds, so the arm also runs alone. The fixture root gains `mem/builds/fxFix/prompts`.
  The checker is rewritten to `:` first: over the sleeping one the loop leaves behind, a call that kept its
  own run would time out too, and both cases would pass without the runner.
  Every binding is restored in a `finally`.
- **No directory is held.** In the probe the fixture directory was removed while a forked sleep still ran in
  it. That sleep ends by itself. The arm keeps its plain `tempfile.TemporaryDirectory()`.
- A nested function carries a docstring, since `memory/project/code-purpose-pending.txt` only shrinks.

### Each branch, and the case that fails without it

A prototype of this design in a scratch clone had each branch taken out, one at a time, with arm 28 called
alone, on 2026-12-24. Each cut failed the cases listed and no other.

| Branch taken out | Cases that fail |
|---|---|
| the call of `check_brief_heads` in `check_roles` | all twenty cases of the loop, and `tree-kill` |
| `reads` taken from every role file and not from the composition | excluded |
| the test for no checker | no-checker |
| the test for no bash | no-bash |
| the choice between the note's two reasons | no-bash |
| the starting failure, `OSError` | no-start |
| the expired bound, `TimeoutExpired` | hang, hang-fork |
| the exit code | exits |
| no sub-head printed | silent |
| a `### ` line outside `## The brief` is ignored | outside |
| another `## ` line closes the brief | outside |
| the `## The prompt` line is looked for | no-prompt |
| the message for a `### Prompt` sub-head | prompt-head, prompt-declared |
| a sub-head with no key and no declaration | extra, undeclared |
| a declaration excuses a sub-head | clean and every other case over the skeleton but undeclared |
| a key with no sub-head | dropped |
| `prompt` is joined with its section | clean and most cases over the skeleton |
| a key no role reads | unread |
| a blank reason | reasonless |
| the text for a declaration of `Prompt` | prompt-declared |
| a declaration of a key the family holds | held |
| a declaration of a sub-head the skeleton lacks | stale |
| the runner's files, replaced by pipes | hang, hang-fork, tree-kill |
| the runner's tree kill | tree-kill |
| `resolve_card_path` calling the runner | card-caller |
| `render_handoff` calling the runner | task-caller |

Three things are no branch of R18 and have no case: the `rstrip()` on a `## ` line, the newline folding of the
runner and its POSIX session.

### Documents

- The `R18` entry of the `check_roles.py` header gains one sentence: a `### Prompt` sub-head is refused
  whatever is declared, and a declaration of it is a defect.
- `tools/roles/README.md` says the same, spelling `### Prompt`, after its sentence on when R18 is red.
- `help/roles.md` says, beside the two remedies, that neither works for a `### Prompt` sub-head, whose
  matter belongs under `## The prompt`: remove the sub-head.
- The module docstring of `tools/lib/run_tree_kill.py` lists three carriers and already misses
  `tools/memory-tree/gotchas.py` and `tools/govkit/steps/unattended_dissolve.py`. The list becomes a
  pointer to the marker each carrier holds and names no carrier, so it is right for all six.

### Files touched (estimate)

- `tools/roles/handoff.py`
- `tools/roles/check_roles.py`
- `tools/roles/render_agents.py`
- `tools/roles/README.md`
- `tools/lib/run_tree_kill.py`
- `help/roles.md`
- `memory/map/generated/symbols.json`
- `memory/LIVE.md`
- `memory/builds/dTwinnedHeads/README.md`
- `memory/builds/dTwinnedHeads/spec/2026-12-24-spec-TOOL-dTwinnedHeads-2.md`
- `memory/builds/dTwinnedHeads/build/2026-12-24-build-TOOL-dTwinnedHeads-2-1-acceptance-ledger.md`
- `memory/builds/dTwinnedHeads/build/2026-12-24-build-TOOL-dTwinnedHeads-2-seen-red.md`

`gen_map.py --write` writes the symbol table, which gains the two functions of `handoff.py`, and
`gen_build_index.py --write` writes `memory/LIVE.md`, the README's generated regions and this spec's records
region. A deviation the build pass records lands in the same `build/` folder. The main loop writes the
seen-red record. No path here is in the kickoff manifest's `watch:` line, so no re-stamp is owed.

### Alternatives rejected

- **Files without the tree kill.** The probe above: the bound holds, and a hung checker is left running.
- **The tree kill with pipes.** The report measured 9.2 s under a one-second bound where the checker forks.
- **The `run_bounded` block of build dFurnishedOrders**, commit 8706d5083e, on a remote branch that has not
  landed. Copying it here would add its canonical file and its parity row twice. That branch already runs the
  two older calls through its own runner; when it merges, the body of `run_kickoff_checker` can become a call
  of that runner for R18.
- **Let a declaration clear `### Prompt`.** The brief rules it out.

## 5. Production-readiness checklist

- security — No new input and no write path beyond two anonymous temporary files a call, deleted on close.
  Stdin stays closed.
- perf / scale — An answering checker costs two temporary files more. A hanging one costs the bound plus the
  tree kill, which bounds itself at 40 s (PINNED, the block's two timeouts) and took 0.3 to 1.0 s in the probe.
- error / empty / loading states — A start that fails is still `OSError` and an expired bound still
  `TimeoutExpired`, so the three callers print what they print today.
- observability — R18's `did not answer` line now prints, and the findings of R1 to R17 print with it.
- risks — The unlanded branch of build dFurnishedOrders rewrites the two older calls too, so a merge conflict
  there is expected. Each edit here is small.
- testing — Arm 28, each case seen red by the main loop with its branch taken out (§4).
- migration — N/A: no stored data and no changed signature.
- user docs — `help/roles.md` (S5).

## 6. Acceptance criteria

The probe of AC1 to AC4 is one command, which calls arm 28 alone from the repository root:

```sh
python -B -c "import sys; sys.path.insert(0, 'tools/roles'); import render_agents as r; s = {'n': 0, 'fail': []}; r.check_brief_heads_arm(s); print(s['n'], s['fail'])"
```

- **AC1** — When `check_brief_heads_arm` runs its `hang` and `hang-fork` cases, R18 prints one
  `did not answer` line for each in under half the checker's sleep, and `tree-kill` records both children as
  ended.
  Red when: the runner's output goes to a pipe, which takes the whole sleep; or the runner does not call
  `run_tree_kill`.
  figure: PINNED, a 60 s sleep, a 30 s limit and a 1 s bound. A quiet node took 1.5 s on 2026-12-24.
- **AC2** — When `check_brief_heads_arm` runs its `card-caller` and `task-caller` cases,
  `resolve_card_path` and `render_handoff` each report the runner's own timeout.
  Red when: either call runs the checker by itself and not through `run_kickoff_checker`.
- **AC3** — When `check_brief_heads_arm` runs its `prompt-head` and `prompt-declared` cases, the first
  prints one line naming `### Prompt` and its removal, the second that line and one that says to remove the
  declaration, and no line holds `add its key`, `declare it` or `roles are handed it`.
  Red when: the sub-head falls back to the general message, or the declaration to the text for a held key.
- **AC4** — When the command above runs, it prints `23 []`. With any one branch of §4's table taken out of a
  scratch clone, it names the case that table lists.
  Red when: a branch has no case that expects it, or a case is dropped, which lowers the count.
  permission: the cuts are the main loop's, since the write guard refuses a role agent's edit of product code.
  figure: PINNED, one assertion per case.
- **AC5** — When the command below compares the `run_tree_kill_py` block of `tools/roles/handoff.py` with the
  one of `tools/lib/run_tree_kill.py`, it prints `True`. The committed case is the parity row of that name.
  Red when: the inline copy differs by a byte, or is missing.

  ```sh
  python -c "import re; a, b = (re.search(r'(?s)# >>> run_tree_kill_py.*?# <<< run_tree_kill_py', open(p, encoding='utf-8').read()).group(0) for p in ('tools/lib/run_tree_kill.py', 'tools/roles/handoff.py')); print(a == b)"
  ```

- **AC6** — When `grep -n '### Prompt' tools/roles/check_roles.py tools/roles/README.md help/roles.md` runs,
  each file prints a line that states the exception. No committed case holds the wording of a page.
  Red when: a page still offers a key or a declaration for that sub-head.

## 7. Gates

`roles catalogue` · `roles render wiring` · `roles render selftest` · `python resolver (behaviour + inline parity + idiom ban)` · `spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · `memory hygiene` · `lexicon naming predicates` · `docs` · `spawn-guard self-test` · `unattended-build self-test` · `policy fixtures` · `recall floor` · `recall floor arms`

The full bar runs once, at the push boundary. A held suite among these, `roles render selftest` for one, runs
only on the owner's typed `slow suites:`, else it is named owed. The last five are named because their
guards hold a file this unit edits or `memory/`; none of them reads R18.

New arm: tools/roles/render_agents.py · covers AC1 AC2 AC3 AC4 · each branch of §4's table taken out of `check_roles.py` or `handoff.py`, one at a time, in a scratch clone · none

## 8. Open questions

- **F1 — Does the runner end the checker's process tree, or only stop waiting for it?** Options: (a) files
  and `run_tree_kill`, inline; (b) files alone, the direct child killed. Both hold the bound. (b) leaves a
  hung checker running on Windows, and (a) costs one more graded copy of a block five files carry inline
  already, which makes `tools/roles/handoff.py` the sixth. The brief hands this choice to the spec.
  RESOLVED (agent, 2026-12-24, delegated): (a), on §4's probe.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-24 · §4 Documents · §8 F1 · folds `2026-12-24-build-TOOL-dTwinnedHeads-2-deviation-3`
  (editorial), as `2026-12-24-prompt-TOOL-dTwinnedHeads-2-fold` asks: five files carried the tree-kill block
  inline before this unit, not four. The pick of F1, every criterion and every scope item stand.

## 10. Reuse audit

No reuse scout record names this unit; the brief named the seams and each was read at source. For a call that
runs the checker and hands back its output, no existing seam fits: `tools/roles/handoff.py#run_breaker_draw`
is bounded through a file but runs one fixed command, and a sibling kit's runner cannot be imported, since
each kit is copy-installed. The runner takes the shape of `tools/run-gates/regen.py#run_command`. The kill is
`tools/lib/run_tree_kill.py#run_tree_kill`, carried inline as `tools/memory-tree/gotchas.py` carries it. The
arm extended is `tools/roles/render_agents.py#check_brief_heads_arm`.

The recall query returned TOOL-dFurnishedOrders-39, whose spec reads DEFERRED in this tree; its code is
commit 8706d5083e on an unlanded branch, so the two disagree and neither is on this branch. It also returned
`memory/gotchas/bounded-through-a-pipe-is-unbounded.md`, which asks for an arm that measures elapsed time.

Recall terms used: `python tools/memory-recall/query.py "why does a bounded child whose output goes through a pipe outlive its timeout on Windows, and which kit helper bounds it by a file" --terms "bounded pipe timeout TimeoutExpired capture_output TemporaryFile run_tree_kill taskkill MSYS launcher bash checker orphan handoff" --k 10`
