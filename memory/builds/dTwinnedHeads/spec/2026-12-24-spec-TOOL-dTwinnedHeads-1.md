# TOOL-dTwinnedHeads-1 — the roles catalogue checker joins the brief skeleton's sub-heads with the `brief` read family

**Status:** CLOSED · rev-3 · 2026-12-24 · node d · Tier-2 · base 45493d9c · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dTwinnedHeads-1-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dTwinnedHeads-1-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dTwinnedHeads-1-agent-ledger.md](../build/2026-12-24-build-TOOL-dTwinnedHeads-1-agent-ledger.md) | log | TOOL-dTwinnedHeads-2 |
| [2026-12-24-build-TOOL-dTwinnedHeads-1-deviation-1.md](../build/2026-12-24-build-TOOL-dTwinnedHeads-1-deviation-1.md) | deviation | — |
| [2026-12-24-build-TOOL-dTwinnedHeads-1-deviation-2.md](../build/2026-12-24-build-TOOL-dTwinnedHeads-1-deviation-2.md) | deviation | — |
| [2026-12-24-build-TOOL-dTwinnedHeads-1-seen-red.md](../build/2026-12-24-build-TOOL-dTwinnedHeads-1-seen-red.md) | log | — |
| [2026-12-24-prompt-TOOL-dTwinnedHeads-1-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dTwinnedHeads-1-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dTwinnedHeads-1-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dTwinnedHeads-1-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dTwinnedHeads-1-3-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dTwinnedHeads-1-3-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dTwinnedHeads-1-4-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dTwinnedHeads-1-4-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dTwinnedHeads-1-brief.md](../prompts/2026-12-24-prompt-TOOL-dTwinnedHeads-1-brief.md) | research | — |
| [2026-12-24-prompt-TOOL-dTwinnedHeads-1-fold.md](../prompts/2026-12-24-prompt-TOOL-dTwinnedHeads-1-fold.md) | research | — |
| [2026-12-24-review-TOOL-dTwinnedHeads-1-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dTwinnedHeads-1-diff-review-round1.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

The kickoff kit writes a brief's sub-heads and the roles kit lists the ones a role can be handed, and
nothing compares the two. After this unit the `roles catalogue` leg reds, naming the sub-head or the key,
when the two differ and the difference is not declared.

## 2. Scope (IN)

- **S1** — Rule R18 in `tools/roles/check_roles.py`, a function `check_brief_heads`, joins the sub-heads
  the kickoff checker's `--brief-skeleton` prints with `READ_FAMILIES["brief"]`, both ways. A sub-head
  with no key and no declaration is a defect naming the sub-head, and a key with no sub-head is one
  naming the key. `prompt` is joined with the `## The prompt` section. Observed by AC1 and AC3.
- **S2** — `UNHANDED_BRIEF_HEADS` in `tools/roles/roles_lib.py`, directly after `READ_KEYS`, declares each
  sub-head no role is handed, with its reason. It holds one entry, `Reuse`. An empty reason, a sub-head
  the skeleton does not write and a key the family holds are each a defect. Observed by AC2 and AC3.
- **S3** — A `brief` key no role file gov ships names in its `reads` is a defect naming the key.
  Observed by AC1 and AC3.
- **S4** — With no kickoff checker or no bash, one `roles: note: R18 unarmed` line prints and nothing is
  graded. A checker that exits non-zero, does not answer in its bound or prints no sub-head is one
  defect. The summary line counts what R18 graded. Observed by AC1, AC2 and AC3.
- **S5** — `resolve_kickoff_checker` in `tools/roles/handoff.py` takes an optional kit directory, so R18
  resolves the checker of the kit it grades. Observed by AC3, whose fixture kit holds its own checker.
- **S6** — Arm 28 of `tools/roles/render_agents.py --selftest`, one function `check_brief_heads_arm`,
  holds the fifteen cases of §4 over the real skeleton text. Observed by AC3.
- **S7** — The header of `check_roles.py`, the kit's `README.md` and `help/roles.md` state the rule, what
  it does not check, and how to clear it. Observed by AC4.

## 3. Non-goals (OUT)

- No change to the brief skeleton, to any role's `reads`, or to `extract_brief_section`.
- No like join for the `task` or `card` family, and no new leg.
- No place for an adopter to declare a sub-head of its own. Both files are engine, which an update
  overwrites.
- No sharing with `read_brief_subheads` of `tools/unattended/unattended.sh`, which reads the checker's
  blob at a pinned BASE for a different check.
- No kit version bump: the lander mints it. No merge and no push without the owner's explicit ask.

### Edges

- **consumes-from** external — build dUncutBrief, merged into this branch at ab31937ab6 and not landed.
  It added the `limitations` key and its six readers. Without it R18 reds on the shipped tree.

## 4. Design

Code facts below were read at the branch's head, d00886f7, since `base` does not hold dUncutBrief.

### The rule

R18 is the next free id: the header's list ends at R17, and no branch in this clone holds an R18 in this
file. The function has the shape of `tools/roles/check_roles.py#check_work_orders`:

```python
def check_brief_heads(root, kit_dir, reads):
    """`(defects, notes, summary)` of R18 ..."""
```

`check_roles` calls it after R17 and adds its three parts as it adds R16's. The summary fragment goes
between `r17_summary` and the defect count.

1. Import `handoff` inside the function, as the arms of `render_agents.py` do. `handoff` imports
   `check_roles` lazily too, so there is no cycle.
2. Resolve the checker with `handoff.resolve_kickoff_checker(root, kit_dir)`, then bash with
   `handoff.resolve_bash()`. Either one None is the unarmed note.
3. Run `[bash, checker, "--brief-skeleton"]` with the arguments `render_handoff` gives its
   `--task-skeleton` run: `cwd=root`, stdin closed, UTF-8 with `errors="replace"`,
   `timeout=handoff.CHECKER_BOUND_S`. Read the bound at call time, so an arm can lower it.
4. Walk the output once. `## The brief` opens the brief and any other `## ` line closes it, compared
   after `rstrip()`, as `extract_brief_section` compares them. A `### ` line inside it is a sub-head,
   its text `line[4:].strip()`. Note whether a `## The prompt` line was seen.
5. Join on `.lower()` of the sub-head, the match `extract_brief_section` uses. A message prints the
   sub-head as the skeleton spells it.

Both tables, `lib.READ_FAMILIES` and `lib.UNHANDED_BRIEF_HEADS`, are read at call time.

### What each outcome prints

`<checker>` and `<lib>` are paths from `resolve_display_path`, never spelled. A defect line opens with the
file holding the item that has no partner, and its text names the other file. That is R17's convention: a
bad member of its tuple is reported on `roles_lib.py`, a harness's miss on the harness.

| Case | Line opens | The text names |
|---|---|---|
| a sub-head with no key and no declaration | `roles: <checker>: R18 — ` | the sub-head, `READ_FAMILIES` and `UNHANDED_BRIEF_HEADS` in `<lib>` as the two remedies |
| a key with no sub-head, or `prompt` with no `## The prompt` | `roles: <lib>: R18 — ` | the key and `<checker>` |
| a key no gov role file reads | `roles: <lib>: R18 — ` | the key, and that it reaches no role |
| a declaration with a blank reason | `roles: <lib>: R18 — ` | the declared sub-head |
| a declaration of a sub-head the skeleton lacks | `roles: <lib>: R18 — ` | the declared sub-head and `<checker>` |
| a declaration of a key the family holds | `roles: <lib>: R18 — ` | the declared sub-head |
| the checker exits non-zero | `roles: <checker>: R18 — ` | the exit code and the verb |
| the checker does not answer, or cannot start | `roles: <checker>: R18 — ` | the verb and the error |
| no sub-head printed | `roles: <checker>: R18 — ` | that nothing was graded |

The last three return at once, so a checker that fails prints one line, not one per key.

The summary fragment is `R18 <n> sub-head(s), <n> key(s), <n> declared`; it is `R18 unarmed` with the
note, and `R18 graded nothing` when the checker failed. The note reads
`roles: note: R18 unarmed — <why>, so no brief sub-head is graded`. For a checker, the reason says that
none resolves or that the index tracks more than one, since the resolver answers None for both.

### The declaration

```python
#: The brief sub-heads no role is handed, each with its reason: `check_roles.py`'s R18 refuses a sub-head
#: that is neither here nor a `brief` key above (TOOL-dTwinnedHeads-1).
UNHANDED_BRIEF_HEADS = {"Reuse": "the reuse slot hands the same matter to every role given a unit, as `task:reuse`"}
```

It is a second assignment. `READ_FAMILIES` stays one literal, untouched, because the tag index reads that
assignment from the committed blob (`tools/roles/roles_lib.py@f46cad38:48`).

### The questions the brief left to the spec

**The roles gov ships, where an overlay excludes one.** `reads` is the set of native keys, each through
`lib.parse_read_key`, over `parsed` and not over `roles`. `parsed` is every role file under the kit's
`agents/`; `roles` is the composition, which drops an excluded role. R17 reads `parsed` for its cited keys
for the same reason. So an exclusion never reds R18, and an adopter's own role that reads a key does not
hide that gov's roles stopped reading it. A role file that does not parse is absent from `parsed`; its own
defect has already redded the leg.

**An adopter's tree.** The kickoff entry installs the checker as `{prefix}/manifest-check.sh`, directly
under the tool root (`tools/govkit/entries/kickoff-manifest.kit.toml`). `resolve_kickoff_checker` finds
that copy by its receipt row, whose `source` ends in the kit's home and the file name. R18 grades it as it
grades gov's own, and the defect names the adopter's path. The roles kit's descriptor requires
`kickoff-manifest`, so an update brings both files from one commit and a shipped pair always agrees. A red
there means one of the two engine files was edited or left behind; the help page says to restore it.

**Which runs skip the leg on a diff that touches the kickoff kit alone.** Its manifest row was read at
`tools/gate-legs.json@9e75c603`, on 2026-12-24.

| Mechanism | Skips it? | Why |
|---|---|---|
| a scoped bar | no | the row carries no `guard` and no `scope_of` |
| the docs mode of a push | no | `skills/` is in no `GATE_DOC_PATHS` entry of `.githooks/gate-env.sh`, and only a leg declaring `doc_reads` can be skipped; this row declares none |
| a reused verdict, cache or lineage | no | the row has no `guard` and no `reads.paths`, so its key takes the fingerprint of the whole tree, which any edit moves; its one class, `base`, only adds to the key |
| the pass legs after a unit pass | yes, on every diff, as the brief's item 5 allows | the row has no `pass_leg`: `pass_legs.py --report` calls it `unevidenced`, with one recorded red and no row in `ceiling-evidence.txt` |

So no kickoff change lands without R18 running: every bar runs the leg, the push boundary's included. That
is what the brief's item 5 requires, that every bar that can land a change runs it. The same item lets the
pass legs leave the leg to the bar, since they land nothing and give no verdict. This unit changes neither.

### The checker of the kit being graded

`resolve_kickoff_checker(root)` starts from `handoff.py`'s own `KIT_DIR`. `check_roles` is also called over
a fixture kit in process, arm 25 of `render_agents.py` among the callers. In an install with a receipt,
that call would find the real checker and grade it against the fixture's roles. The signature becomes
`resolve_kickoff_checker(root, kit_dir=None)`, where None means `KIT_DIR` read at call time, since arms
rebind it. No existing caller changes.

### Arm 28

The number is the next free one: the last arm is 27. `run_selftest` calls `check_brief_heads_arm(state)`
after `check_frame_arm(state)`. The arm builds one `build_fixture` kit, whose one role reads every key of
`READ_FAMILIES["brief"]`. Its checker is `session-kickoff/manifest-check.sh` under the fixture's tool root,
found by the resolver's probe, so the fixture needs no git repository. The checker's text is the real one,
copied from what `handoff.resolve_kickoff_checker` answers for this repository; when it answers None the
arm fails, naming that, and does not skip.

Each case calls `check_roles.check_roles(root, kit)`, keeps the lines holding `: R18 — ` and the `R18`
note, and makes one assertion. A defect case asserts exactly one such line, its opening file and the name.

| Case | What it stages | Expected |
|---|---|---|
| clean | the real checker | no R18 line, and the counts read off the two tables |
| extra | `### Deadline` inserted under `## The brief` | names `Deadline`, on the checker |
| dropped | the `### Limitations` line removed | names `limitations`, on the library |
| no-prompt | the `## The prompt` line removed | names `prompt` |
| undeclared | `UNHANDED_BRIEF_HEADS` bound to `{}` | names `Reuse`, on the checker |
| reasonless | the `Reuse` reason bound to a space | names `Reuse`, on the library |
| stale | a declaration of `Retired` added | names `Retired` |
| held | a declaration of `goal` added | names `goal` |
| unread | `limitations` out of the fixture role's `reads` | names `limitations` |
| excluded | `lib.build_roles` bound to answer an empty composition | no R18 line |
| no-checker | the checker file absent | no R18 line, one unarmed note, `R18 unarmed` |
| no-bash | `handoff.resolve_bash` bound to answer None | the same |
| exits | a checker holding `exit 1` | names the exit code |
| silent | a checker holding `:` | one line, that no sub-head was printed |
| hang | a checker holding `exec sleep 3`, the bound set to 1 | one line, that it did not answer |

`clean` compares its counts with the tables and not with typed numbers, so a sub-head added on both sides
later does not red it. Every binding is restored in a `finally`. The arm uses a plain
`tempfile.TemporaryDirectory()`, because `memory/project/cleanup-sites.txt` counts the
`ignore_cleanup_errors` form and only shrinks. Nested functions carry a docstring, since
`memory/project/code-purpose-pending.txt` only shrinks too.

A read-only probe on 2026-12-24 ran this join from a scratch script for `clean` and for
twelve more of these cases, all but `excluded` and `no-bash`. Each printed what the table expects, and the real skeleton gave seven sub-heads, seven keys
and one declared. Another ran today's checker over the fixture with an empty composition: it returned.

### What R18 does not check

The header states each of these:

- a new `## ` section of the skeleton, since only sub-heads and `## The prompt` are joined;
- a second sub-head of the same name, which `extract_brief_section` never reads;
- whether a declared reason is true;
- whether the right roles read a key, only that one does;
- a filled brief, which the unattended kit's own check grades;
- anything at all where it printed the unarmed note.

### Documents

- The `check_roles.py` header gains an `R18` entry after `R17`, and the list above in its
  `WHAT THIS DOES NOT CHECK` paragraph.
- `tools/roles/README.md`, "The checker", gains R18 after R17's sentences.
- `help/roles.md` gains one bullet under "In a repository that adopts the kit": what an R18 line means, the
  two remedies in this repository, and that an adopter restores the kit file that was edited.

### Files touched (estimate)

- `tools/roles/check_roles.py`
- `tools/roles/roles_lib.py`
- `tools/roles/handoff.py`
- `tools/roles/render_agents.py`
- `tools/roles/README.md`
- `help/roles.md`
- `memory/builds/dTwinnedHeads/README.md`
- `memory/LIVE.md`
- `memory/map/generated/symbols.json`

The unit's acceptance ledger and any widen record land in the build's `build/` folder. No path here is in
the kickoff manifest's `watch:` line, so no re-stamp is owed.

### Alternatives rejected

- **Rebind `handoff.KIT_DIR` in the arm, with no new argument.** Arms 25 and 26 do that. It would leave the
  rule reading another kit's checker for any other in-process caller.
- **Read `BRIEF_SKELETON` out of the script's text.** The verb is the kit's interface; the constant's name
  and quoting are not.
- **Declare the unhanded sub-heads in the kickoff kit.** Which sections roles are handed is the roles
  kit's fact, and `READ_FAMILIES` already lives there.

## 5. Production-readiness checklist

- security — No write path and no new input. R18 runs one script the repository already tracks and the kit
  already runs, with stdin closed.
- perf / scale — The skeleton run is one process under a 30 s bound (PINNED, `CHECKER_BOUND_S`), and took
  under 0.2 s on 2026-12-24. `resolve_bash` also probes each bash on PATH, 0.4 s that day. The leg takes
  about 8 s of its 120 s ceiling (PINNED, the brief's run and the manifest row).
- error / empty / loading states — Absent, failing, silent and hanging checkers each have a line (§4).
- observability — The summary counts sub-heads, keys and declarations on every run.
- risks — The leg becomes sensitive to the kickoff kit. That is the purpose. The remote branch of build
  dFurnishedOrders rewrites much of this kit, so each edit is an addition.
- testing — Arm 28, seen red then green by calling its one function, and four breaks in a scratch clone.
- migration — N/A: no stored data. An adopter gets both files in one update.
- user docs — `help/roles.md` (S7).

## 6. Acceptance criteria

- **AC1** — When the block below runs from the repository root at the unit's commit, the leg's own script
  prints for each staged break: `extra` exit 1 and one R18 line naming `Deadline`; `dropped` exit 1 and
  one naming `limitations`; `unread` exit 1 and one naming `limitations`; `unarmed` exit 0, no R18
  defect and the `R18 unarmed` note.
  Red when: R18 is absent, joins one direction only, or treats an absent checker as a defect. Before the
  unit `extra` exits 0, as the brief records at ab31937ab6.
  permission: the main loop's. A role agent runs no gate leg, and the write guard refuses its edits.

  ```sh
  CLONE=<a short path outside the worktree>; git clone -q --shared . "$CLONE" && cd "$CLONE" || exit
  K=skills/session-kickoff/manifest-check.sh
  run_break() { python -B tools/roles/check_roles.py > ../leg.out 2>&1; echo "$1 exit $?"
                grep R18 ../leg.out; git reset -q --hard; }
  sed -i 's/^### Reuse$/### Deadline\n<a date>\n\n&/' "$K"; run_break extra
  sed -i '/^### Limitations$/d' "$K"; run_break dropped
  sed -i 's/, field\.brief\.limitations?//' tools/roles/agents/*.agent.md; run_break unread
  git rm -q "$K"; run_break unarmed
  ```

- **AC2** — When `python tools/roles/check_roles.py` runs over the shipped tree, it exits 0 and its summary
  holds `R18 7 sub-head(s), 7 key(s), 1 declared`.
  Red when: the two lists differ, `Reuse` is undeclared, or the rule printed the unarmed note instead.
  permission: the main loop's, as AC1.
  figure: PINNED at 2026-12-24, from the skeleton and `READ_FAMILIES`; a later sub-head moves it.

- **AC3** — When the command below calls `check_brief_heads_arm` alone, it prints `15 []`: fifteen
  assertions, none failed.
  Red when: any one branch of R18 is removed, since each branch has a case that expects its line; or a case
  is dropped, which lowers the count.
  figure: PINNED, one assertion per case of §4's table.

  ```sh
  python -B -c "import sys; sys.path.insert(0, 'tools/roles'); import render_agents as r; s = {'n': 0, 'fail': []}; r.check_brief_heads_arm(s); print(s['n'], s['fail'])"
  ```

- **AC4** — When `grep -c 'R18' tools/roles/check_roles.py tools/roles/README.md help/roles.md` runs, each
  file prints at least 1, and the help bullet names both remedies.
  Red when: a page is left without the rule.

## 7. Gates

`roles catalogue` · `roles render wiring` · `roles render selftest` · `spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · `memory hygiene` · `lexicon naming predicates` · `docs` · `spawn-guard self-test` · `unattended-build self-test` · `policy fixtures` · `recall floor` · `recall floor arms`

The full bar runs once, at the push boundary. `roles render selftest` is held, and so is
`roles adopter self-test`: each runs only on the owner's typed `slow suites:`, else it is named owed. No
arm of the adopter suite reads R18. Its fixtures hold no kickoff checker, so R18 prints its note there.
The last five legs are named because their guards hold `roles_lib.py`, `check_roles.py` or `memory/`; none
of them reads the new rule.

New arm: tools/roles/render_agents.py · covers AC3 · the call to `check_brief_heads` taken out of `check_roles`, so every case that expects a line, a note or a count fails; then one branch at a time · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-24 · §4 the pass-leg row and the paragraph after it · §8 · folded the brief's correction of
  its item 5 in `2026-12-24-prompt-TOOL-dTwinnedHeads-1-brief`: every bar that can land a change must run
  the leg, and the pass legs may leave it to the bar. F1, which asked that, is closed.
- rev-3 · 2026-12-24 · §4 Files touched · folds `2026-12-24-build-TOOL-dTwinnedHeads-1-deviation-1` and
  `2026-12-24-build-TOOL-dTwinnedHeads-1-deviation-2` (both additive), as
  `2026-12-24-prompt-TOOL-dTwinnedHeads-1-fold` asks: the list gains the two generated files the pass
  re-rendered. No criterion, scope item or design clause moves.

## 10. Reuse audit

No reuse scout record names this unit; the brief's own probe named the seams, and each was read at source.
The seam extended is the bounded skeleton run in `tools/roles/handoff.py#render_handoff`, with
`tools/roles/handoff.py#resolve_kickoff_checker`, `tools/roles/handoff.py#resolve_bash` and
`CHECKER_BOUND_S`. The rule's shape is `tools/roles/check_roles.py#check_work_orders`, and the arm's is
`tools/roles/render_agents.py#check_frame_arm`. No existing seam fits the walk that lists the sub-heads:
`extract_brief_section` answers for one name it is given, and the unattended kit's reader is shell.

The recall query returned TOOL-aRoutedQuill-7, the shell reader's unit, and TOOL-dUncutBrief-1, whose
non-goals name this check as not built. The brief adds KICK-aRoutedQuill-1 for the skeleton and
TOOL-aOrientedCast-1 for the checker. The four asks over the two files name other matters:
TOOL-aProbedUnit-17, TOOL-aProbedToolkit-13, TOOL-aProbedToolkit-14 and TOOL-dSpentCeiling-6.

Recall terms used: `python tools/memory-recall/query.py "which check holds a brief's sub-heads and the roles kit's reads vocabulary together, and why is a sub-head a role is never handed not named" --terms "brief sub-head READ_FAMILIES reads roles catalogue check_roles handoff extract_brief_section brief-skeleton manifest-check kickoff unarmed vocabulary" --k 10`
