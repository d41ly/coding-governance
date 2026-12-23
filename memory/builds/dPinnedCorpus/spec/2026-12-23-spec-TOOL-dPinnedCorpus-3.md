# TOOL-dPinnedCorpus-3 — the memory-recall selftest declares the three arms it runs, and its pin moves 81 -> 83

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-1 · base e0f261ed · streams tooling · advances TOOL-dCalibratedLens-50

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dPinnedCorpus-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-1-agent-ledger.md) | log | TOOL-dPinnedCorpus-1 TOOL-dPinnedCorpus-2 TOOL-dPinnedCorpus-4 |
| [2026-12-23-build-TOOL-dPinnedCorpus-3-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-3-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dPinnedCorpus-3-deviation-5.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-3-deviation-5.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-1-brief.md) | research | TOOL-dPinnedCorpus-1 TOOL-dPinnedCorpus-2 |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-3-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-3-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-3-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-3-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-3-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-3-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-3-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-3-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-3-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-3-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-3-6-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-3-6-spec-writer.md) | log | — |
| [2026-12-23-review-TOOL-dPinnedCorpus-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dPinnedCorpus-1-diff-review-round1.md) | diff-review | TOOL-dPinnedCorpus-1 TOOL-dPinnedCorpus-2 |

<!-- /gen:spec-records -->

## 1. Goal

The held memory-recall selftest dies in `main()` on `80 arms declared, 83 ran`, as daily held job run
51049694464 did, because three decorated arms never joined `main()`'s `order` list. This unit adds them
to that list and moves `SELFTEST_ARMS` from 81 to 83 with its provenance line, so the declared, ran and
pinned counts agree.

## 2. Scope (IN)

- **S1** — `main()`'s `order` list in `tools/memory-recall/selftest.py` gains `test_unborn_head_refuses`,
  `test_conf_change_frees_the_old_copy` and `test_query_without_playbook_kit_refuses`, each once, at the
  places §4 names. Observed by AC1.
- **S2** — `SELFTEST_ARMS` moves from 81 to 83, and one `81 -> 83 on <date>` comment line is appended
  after the `88 -> 81` line, naming TOOL-dTotalRecall-21 and TOOL-dTotalRecall-43 as the units that
  added the arms. Observed by AC1, AC2.
- **S3** — The unit's build commit touches `tools/memory-recall/selftest.py` alone, and its diff
  carries no `@check` decorator line, so the arm set is the one BASE defines. Observed by AC3.

## 3. Non-goals (OUT)

- No new, removed or edited arm. The three functions keep their bodies and decorators.
- No change to `check_provenance_chain`, to the declared-versus-ran assert in `main()` or to the pin row
  it appends.
- No kit version bump. `selftest.py` is claimed `project-owned` at
  `tools/memory-recall/kit.toml@962a3034e:36`, and `tools/govkit/govkit.py#EPOCH_ROLES` holds `engine`,
  `seed`, `rendered` and `merged` only, so the kit epoch leg does not count this file's bytes. The
  version move the build owes is TOOL-dPinnedCorpus-1's, for the shipped `extract.py`.
- No change to `extract.py`, `test_recall_floor.py` or any other file the brief's items 1 and 2 own.
- No guard against the next arm that skips the list. `main()`'s assert already reds that case at run
  time; a static gate over the list is another unit's mechanism (M2).

## 4. Design

### The fault

Every `@check` arm runs at decoration time and appends one row to `_checks`
(`tools/memory-recall/selftest.py#check`). `main()` then asserts `len(order) == len(_checks)` before it
prints any row (`tools/memory-recall/selftest.py#main`). An AST count over the three blobs below gives
the history (PINNED 2026-12-23, by parsing each blob):

| Commit | Decorated arms | `len(order)` | `SELFTEST_ARMS` |
|---|---|---|---|
| `bd6fe04f88` TOOL-dTotalRecall-21 | 81 | 80 | 81 |
| `b9b6e584a4` TOOL-dTotalRecall-43 | 83 | 80 | 81 |
| BASE `e0f261ed`, blob `c05728ba4` | 83 | 80 | 81 |

TOOL-dTotalRecall-21's `88 -> 81` line already counts `test_unborn_head_refuses` among its five index
arms, but the arm never joined the list. TOOL-dTotalRecall-43 added the other two arms with no pin bump
and no list entry. So the suite has died on the assert since `bd6fe04f88`. Because the assert raises
before the print loop, no arm row has reached the job log since then.

### The population

| Arm | Defined in | Added by | Where it joins `order` |
|---|---|---|---|
| `test_unborn_head_refuses` | `tools/memory-recall/selftest.py#test_unborn_head_refuses` | TOOL-dTotalRecall-21 | between `test_corrupt_index_refuses_and_survives` and `test_two_resets_over_recall_tables`, under the existing `# TOOL-dTotalRecall-21` comment |
| `test_conf_change_frees_the_old_copy` | `tools/memory-recall/selftest.py#test_conf_change_frees_the_old_copy` | TOOL-dTotalRecall-43 | a new group at the list's end, after the `test_split_census_and_the_flip_probe_census_check` group |
| `test_query_without_playbook_kit_refuses` | `tools/memory-recall/selftest.py#test_query_without_playbook_kit_refuses` | TOOL-dTotalRecall-43 | the same new group, second |

The new group carries the comment `# TOOL-dTotalRecall-43: the freed corpus copy and the absent playbook
kit`, the shape every other group in the list uses. List position decides nothing at run time, since
the arms run at decoration. The placement follows the definition order for the first arm and the house
habit of appending a unit's group for the other two.

### The pin and its line

`SELFTEST_ARMS = 81` at `tools/memory-recall/selftest.py@c05728ba4:397` becomes `SELFTEST_ARMS = 83`.
The chain reader matches `^#\s*(\d+) -> (\d+) on 20\d\d-` over the whole file and requires each step to
start where the previous one ended, and the last to end at the pin
(`tools/memory-recall/selftest.py#check_provenance_chain`). The last line at BASE is `88 -> 81`, so the
new line goes directly after that entry's last continuation line, reading:

```
# 81 -> 83 on 2026-12-23 (TOOL-dPinnedCorpus-3): no arm is new. TOOL-dTotalRecall-43 added TWO arms,
#   `test_conf_change_frees_the_old_copy` and `test_query_without_playbook_kit_refuses`, with no bump,
#   and neither they nor TOOL-dTotalRecall-21's `test_unborn_head_refuses`, which the 88 -> 81 line
#   counts, joined `main()`'s order list, so the suite died on `80 arms declared, 83 ran`.
```

The date is the build commit's date. Only the first line is read by the chain reader, so the
continuation lines must not start with a digit run followed by ` -> `.

### What this does not prove

The unit cures the assert. It does not show the 83 arm rows are green, because none has been printed
since `bd6fe04f88`. The ask's accept line, the suite green on the daily held job at the default branch's
tip, is observed after landing, and an arm red then is a new finding against its own unit.

### Files touched (estimate)

- `tools/memory-recall/selftest.py`

The path is in no `watch:` pathspec of `memory/guides/SESSION-KICKOFF.md`, so no manifest re-stamp is
owed.

## 5. Acceptance criteria

- **AC1** — When the probe below runs at the unit's head, it prints `83 83 83 []`: the decorated count,
  `len(order)`, `SELFTEST_ARMS`, and the decorated names `order` lacks.
  Red when: any of the three arms is missing from `order`, an arm appears twice, or the pin stays at 81.
  At BASE the probe prints `83 80 81` and names the three arms.
  figure: 83 is PINNED, measured 2026-12-23 at BASE `e0f261ed` as the decorated count; the probe
  re-derives the decorated count, so a moved definition count shows in its first field.

  ```sh
  python -c "import ast,re; s=open('tools/memory-recall/selftest.py',encoding='utf-8').read(); t=ast.parse(s); d=[n.name for n in ast.walk(t) if isinstance(n,ast.FunctionDef) and any(isinstance(x,ast.Call) and getattr(x.func,'id',None)=='check' for x in n.decorator_list)]; m=[n for n in t.body if isinstance(n,ast.FunctionDef) and n.name=='main'][0]; o=[e.id for a in ast.walk(m) if isinstance(a,ast.Assign) and getattr(a.targets[0],'id',None)=='order' for e in a.value.elts]; print(len(d), len(set(o)) if len(set(o))==len(o) else -len(o), re.search(r'^SELFTEST_ARMS = (\d+)',s,re.M).group(1), sorted(set(d)-set(o)))"
  ```

- **AC2** — When the probe below runs at the unit's head, it prints `chain ok`. The probe execs the
  file's own `check_provenance_chain` source, without importing the suite, over the live file and the
  live pin.
  Red when: the pin moves without its `81 -> 83` line, or the line is written so the reader does not
  match it.

  ```sh
  python -c "import ast,re,pathlib; s=open('tools/memory-recall/selftest.py',encoding='utf-8').read(); t=ast.parse(s); f=[n for n in t.body if isinstance(n,ast.FunctionDef) and n.name=='check_provenance_chain'][0]; g={'re':re,'pathlib':pathlib}; exec(ast.get_source_segment(s,f),g); r=g['check_provenance_chain'](s, int(re.search(r'^SELFTEST_ARMS = (\d+)',s,re.M).group(1))); print('chain ok' if not r else r)"
  ```

- **AC3** — When `git show --name-only --format= <unit commit>` runs on the unit's build commit, it
  prints the one path §4's Files touched names, and nothing else. When
  `git show <unit commit> | grep -c '^[-+]@check'` runs, it prints 0.
  Red when: the commit edits another file, or adds or removes an arm instead of declaring one.

## 6. Gates

`memory-recall kit selftest` · `recall floor arms` · `recall floor`

`memory-recall kit selftest` is held: its run is owed to the owner's `slow suites:` opt-in, and AC1 and
AC2 observe the counts and the chain statically in its place. `python tools/check-spec-tokens.py
--legs-for tools/memory-recall/selftest.py` printed every guarded leg of the path as broad at
`782171f8c1` (PINNED 2026-12-23), so the guard join owes no further leg. `recall floor arms` and
`recall floor` are the build's legs and their guards hold the kit directory; neither reads
`selftest.py`, so neither checks AC1 to AC3. None of the three checks whether an arm row is green.

New arm: tools/memory-recall/selftest.py · covers AC1 AC2 · the BASE run, which raises AssertionError `80 arms declared, 83 ran` in main() before any row prints · none

## 7. Open questions

none. The population, the pin value and the line's form are fixed by the brief's item 3 and by the code
(§4). The list positions are a placement the run does not read, chosen in §4 by the list's own habit.

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · the status header above §1 · folds
  `2026-12-23-build-TOOL-dPinnedCorpus-3-deviation-5`: the tail advances TOOL-dCalibratedLens-50
  rather than closing it, by the owner's ruling, so the ask stays open until its accept line is
  observed after landing.

## 9. Reuse audit

No existing seam fits beyond the two this unit edits in place: `main()`'s `order` list and the
`SELFTEST_ARMS` provenance chain in `tools/memory-recall/selftest.py`. The unit adds no helper, no gate
and no arm; the declared-versus-ran assert and `check_provenance_chain` are the checks it satisfies, and
no other file pins this suite's count (`grep -rln SELFTEST_ARMS tools` named `selftest.py` alone at
`782171f8c1`, PINNED 2026-12-23).

Recall terms used: `grep -n "SELFTEST_ARMS\|order = \[\|arms declared" tools/memory-recall/selftest.py`,
`git log --oneline -S test_conf_change_frees_the_old_copy -- tools/memory-recall/selftest.py`,
`git log --oneline -S test_unborn_head_refuses -- tools/memory-recall/selftest.py`,
`grep -rln SELFTEST_ARMS tools`
