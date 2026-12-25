# TOOL-aProvenMerge-1 — the carry check credits a named merge only when its content is this build's

**Status:** CLOSED · rev-2 · 2026-12-24 · node a · Tier-1 · base 152374bd · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-aProvenMerge-1-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-aProvenMerge-1-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-aProvenMerge-1-concept-test-instruments.md](../build/2026-12-24-build-TOOL-aProvenMerge-1-concept-test-instruments.md) | research | — |
| [2026-12-24-build-TOOL-aProvenMerge-1-deviation-1.md](../build/2026-12-24-build-TOOL-aProvenMerge-1-deviation-1.md) | deviation | — |
| [2026-12-24-build-TOOL-aProvenMerge-1-deviation-2.md](../build/2026-12-24-build-TOOL-aProvenMerge-1-deviation-2.md) | deviation | — |
| [2026-12-24-build-TOOL-aProvenMerge-1-deviation-3.md](../build/2026-12-24-build-TOOL-aProvenMerge-1-deviation-3.md) | deviation | — |
| [2026-12-24-build-TOOL-aProvenMerge-1-deviation-4.md](../build/2026-12-24-build-TOOL-aProvenMerge-1-deviation-4.md) | deviation | — |
| [2026-12-24-build-TOOL-aProvenMerge-1-deviation-5.md](../build/2026-12-24-build-TOOL-aProvenMerge-1-deviation-5.md) | deviation | — |
| [2026-12-24-build-TOOL-aProvenMerge-1-deviation-6.md](../build/2026-12-24-build-TOOL-aProvenMerge-1-deviation-6.md) | deviation | — |
| [2026-12-24-build-TOOL-aProvenMerge-1-research-concept-test.md](../build/2026-12-24-build-TOOL-aProvenMerge-1-research-concept-test.md) | research | — |
| [2026-12-24-build-TOOL-aProvenMerge-1-widen-1.md](../build/2026-12-24-build-TOOL-aProvenMerge-1-widen-1.md) | widen | — |
| [2026-12-24-build-TOOL-aProvenMerge-1-widen-2.md](../build/2026-12-24-build-TOOL-aProvenMerge-1-widen-2.md) | widen | — |
| [2026-12-24-prompt-TOOL-aProvenMerge-1-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aProvenMerge-1-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aProvenMerge-1-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aProvenMerge-1-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aProvenMerge-1-3-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aProvenMerge-1-3-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aProvenMerge-1-4-builder.md](../prompts/2026-12-24-prompt-TOOL-aProvenMerge-1-4-builder.md) | log | — |
| [2026-12-24-prompt-TOOL-aProvenMerge-1-5-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aProvenMerge-1-5-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aProvenMerge-1-6-builder.md](../prompts/2026-12-24-prompt-TOOL-aProvenMerge-1-6-builder.md) | log | — |
| [2026-12-24-prompt-TOOL-aProvenMerge-1-7-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aProvenMerge-1-7-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aProvenMerge-1-8-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aProvenMerge-1-8-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aProvenMerge-1-brief.md](../prompts/2026-12-24-prompt-TOOL-aProvenMerge-1-brief.md) | research | — |
| [2026-12-24-prompt-TOOL-aProvenMerge-1-fold.md](../prompts/2026-12-24-prompt-TOOL-aProvenMerge-1-fold.md) | research | — |
| [2026-12-24-review-TOOL-aProvenMerge-1-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-aProvenMerge-1-diff-review-round1.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

`push-main.sh --carry` and `--land` credit a merge to this build only when its content is what git itself makes
of its two parents, apart from the hand edits the owner allows. Any other merge that a subject or a build folder
credits to this build is FOREIGN, so a merge can no longer carry or undo another build's work under this build's name.

## 2. Scope (IN)

- **S1** — A new function `check_merge_content` in `tools/push-main.sh` grades one merge by the rule of §4.
  Observed by AC1, AC2, AC3, AC5, AC6, AC7, AC8, AC9, AC10 and AC14.
- **S2** — `tools/push-main.sh#resolve_commit_build` calls it at one place, where a folder or a claim would answer
  with this build. A merge that fails answers `unknown`. Observed by AC3, AC4 and AC11.
- **S3** — The comment above `resolve_commit_build` states the rule and its limits. Its present last sentence says the
  tree of a merge that a folder or a claim answered for is not checked, and that goes. NOT OBSERVED: a comment changes
  no behaviour, and the diff review reads it.
- **S4** — `help/landing.md` states the rule, the three limits, and what to do with a refused merge. Observed by AC12.
- **S5** — The gotcha `a-combined-diff-read-as-what-a-merge-changed` no longer says that a claimed merge is answered by
  the claim alone. Observed by AC13.

## 3. Non-goals (OUT)

- No change to the rule for a merge that names no build, but for the attributes its reference merge is made with. The
  `git merge-tree` call in that block of `resolve_commit_build` takes `--attr-source` at the advertised tip, and nothing
  else in the block changes.
- No change to `derive_carry_set`, `check_carry_set`, the printed line, the refusal text or any exit code.
- No flag, no switch and no waiver for a refused merge.
- No check over every merge of the pushed range. That is the ask `TOOL-dUnstuckLanding-26`, which stays open.
- No change to how the folder read lists paths, nor to a merge credited to another build: it keeps that build's name.

### Edges

none

## 4. Design

### The rule

A merge that a subject claim or a build folder credits to this build keeps that credit only when all three hold:

1. It has exactly two parents.
2. Every commit its second parent brings is this build's. "Brings" means reachable from the second parent, and from
   neither the first parent nor the advertised tip. Merges among them are skipped.
3. Its tree equals the one `git merge-tree --write-tree` makes of the two parents, apart from these paths:
   - paths in this build's own folder;
   - generated files: those with the attribute `merge=ours` at the advertised tip, and all under
     `<memory-root>/map/generated/`;
   - paths git reported a conflict in, unless they are in another build's folder.

A commit with one parent or none is not touched by the rule. The owner chose the third exception, "Conflicted files
too", over a narrower one. The quote is in the build's brief.

Skipping merges in condition 2 loses nothing. A commit the merge brings is reachable from the merge and is not on the
remote, so it is in the carry set too, and a merge there is graded on its own line.

### The code

`check_merge_content` sits directly above `resolve_commit_build`:

```bash
check_merge_content() {  # sha · memory-root · advertised tip -> 1 when a merge carries what is not this build's
  local parents out paths gen one lf=$'\n'
  parents=$(git rev-parse "$1^@" 2>/dev/null) || return 1
  set -- "$1" "$2" "$3" $parents   # $4 the first parent, $5 the second
  [ "$#" -gt 4 ] || return 0
  [ "$#" = 5 ] || return 1
  out=$(git rev-list --no-merges "$5" --not "$4" "$3" 2>/dev/null) || return 1
  for one in $out; do [ "$(resolve_commit_build "$one" "$2" "$3")" = "$SLUG" ] || return 1; done
  out=$(git --attr-source="$3" -c core.quotePath=false merge-tree --write-tree --name-only --no-messages "$4" "$5" 2>/dev/null)
  [ "$?" -le 1 ] || return 1
  paths=$(git -c core.quotePath=false diff --no-renames --ignore-submodules=none --name-only "${out%%$lf*}" "$1" -- 2>/dev/null) || return 1
  [ -n "$paths" ] || return 0
  gen=$(printf '%s\n' "$paths" | git -c core.quotePath=false check-attr --source="$3" --stdin merge 2>/dev/null | sed -n 's/: merge: ours$//p')
  # Split on newlines alone, with no globbing. Every caller reads this function in a `$( )`, so `set -f` does not leak.
  set -f; local IFS=$lf
  for one in $paths; do
    case "$one" in "$2/builds/$SLUG/"* | "$2/map/generated/"*) continue ;; esac
    case "$lf$gen$lf" in *"$lf$one$lf"*) continue ;; esac
    case "$one" in '"'* | "$2/builds/"*/*) return 1 ;; esac
    case "$lf${out#*$lf}$lf" in *"$lf$one$lf"*) ;; *) return 1 ;; esac
  done
}
```

In `resolve_commit_build`, the end of the folder branch and the claim's own return become one return:

```bash
  if [ -n "$folders" ]; then
    for one in $folders; do
      [ "$one" = "$SLUG" ] || { printf '%s\n' "$one"; return 0; }
    done
    # Every folder is this build's, and a head claim naming another build still contradicts them.
    claim=${claim:-$SLUG}
  fi
  if [ -n "$claim" ]; then
    [ "$claim" != "$SLUG" ] || check_merge_content "$1" "$2" "$3" || claim=unknown
    printf '%s\n' "$claim"
    return 0
  fi
```

In the block below that return, for a merge that names no build, one line changes:

```bash
    && clean=$(git --attr-source="$3" merge-tree --write-tree "$4" "$5" 2>/dev/null) \
```

Why each part is there:

- `[ "$?" -le 1 ]`: `git merge-tree` exits 0 for a clean merge, 1 for a conflict and higher for a failure. A failed
  read refuses, in every step.
- `git --attr-source=<tip>` makes both reference merges with the attributes that have landed. Without it git reads the
  worktree's `.gitattributes`. A build's own unlanded `merge=ours` line would then drop a landed edit from the reference
  merge just as it did from the merge, and the two trees would be equal. A git without that option fails, so every
  credited merge is refused, and so is every merge that names no build.
- `--name-only` prints the tree first, then one conflicted path per line. `${out%%$lf*}` is the tree and
  `${out#*$lf}` the paths.
- `core.quotePath=false`, and a path that still starts with a quote refuses. A quoted name would slip past the test for
  another build's folder.
- `--no-renames` lists a moved file at both its places.
- `--ignore-submodules=none` lists every moved submodule pointer. `ignore = all` in `.gitmodules`, or
  `diff.ignoreSubmodules`, would leave it out.
- `check-attr --source=<tip>` reads the rules that have landed, so a build cannot widen its own allowance in the landing
  that uses it. If this call fails, no file counts as generated, which only refuses more.
- `set -f` and `IFS=$lf` split the paths on newlines alone, with no globbing, so a name with a space or a `*` stays whole.
  A `while` loop over a here-string is refused by the leg `shell hygiene (a loop fed by a command substitution)`. The
  function is only called inside a `$( )`, so `set -f` does not leak.

The two functions call each other, and the calls end. `check_merge_content` asks only about commits that are not
merges, and for those it returns at its parent count. The existing rule for unnamed merges asks about the first parent,
so an unnamed merge on top of a refused merge is now `unknown` too.

### Cost

Each commit that is not a merge is read once more for every credited merge that brings it. That is the bound, and there
is no fan-out. The answer for the merge of AC11 took 3.5 s with the code of rev-1 and 1.0 s without (PINNED, 2026-12-24,
node a, one run each).

### Known limits

The comment and `help/landing.md` both state these:

- A conflict resolved wrongly in shared code passes unnoticed.
- A bad edit inside a generated file passes unnoticed. A generated file in another build's folder can
  pass the same way.
- Who typed the merge is not checked.

### What an honest merge pays

A merge that also carries a fix outside the three exceptions is refused, honest or not. So is one that resolves a conflict
in another build's folder, whichever side it keeps. Over the merges already on local main that a subject or a folder credits
to a build, the content test refuses 63 of 382 with the generated-file rules of the measuring day (PINNED,
2026-12-24, from section 4 of `2026-12-24-build-TOOL-aProvenMerge-1-research-concept-test.md`). The
code of rev-1 and of rev-2 give the same figure. The remedy is to make the merge again and put the extra edit in a commit of
its own.

### Help and gotcha

`help/landing.md`, section "Whose commit a merge is", gains the rule for a merge that its subject or its folders give to
your build: the three conditions, the exceptions, the three limits and the remedy. The closing sentence on who made
the merge moves into the limits. The four conditions for a merge that names nothing stay.

One more paragraph there says that both kinds of merge are checked with the `.gitattributes` of the remote's default
branch. A branch with other merge rules can therefore have its own clean merge refused, and the paragraph gives the two
remedies: land the rule change first, or name the unit in the merge's subject. It also says that a git without
`--attr-source` refuses every merge of either kind.

The gotcha's last sentence under "Where it bit" says instead that `TOOL-aProvenMerge-1` closed the claimed case, and its
"Gate" section adds the arms F7s to F7z.

A new class, `verdict-reads-unpinned-git-settings`, records what the closing review found: a git call that decides a
verdict read settings the graded build can write. It has its row in the gotcha index and its entry in the lander's map
dossier.

### Files touched (estimate)

- `tools/push-main.sh`
- `tools/push-main.test.sh`
- `help/landing.md`
- `memory/gotchas/a-combined-diff-read-as-what-a-merge-changed.md`
- `memory/gotchas/verdict-reads-unpinned-git-settings.md`, new, with its row in `memory/gotchas/INDEX.md`
- `memory/map/features/push-main.md`, whose list of gotcha classes gains the new one
- `memory/project/shell-role.txt`, the rows of the lander and its suite, with this unit's widen records
- `memory/map/generated/symbols.json`, which the new function moves, and the rest of the regenerated codebase map

The commits also hold the build's regenerated index, this unit's records and its prompts.

### Alternatives rejected

- **No hand edit at all, or none in a conflicted file.** The owner was asked and chose to allow conflicted files.
- **Reading the generated-file rules from the merge itself.** A build could then mark any file as generated in the
  landing that rewrites it.

## 5. Acceptance criteria

**The fixture** is `repro.sh` of the record `2026-12-24-build-TOOL-aProvenMerge-1-concept-test-instruments.md`, copied to a
scratch directory. It builds a scratch repository with a scratch bare remote and runs
`bash <lander> --carry --slug tFix` once per merge. `<lander>` is this worktree's `tools/push-main.sh`, or the one at
152374bd13 for the base. "Named" means the subject `merge: TOOL-tFix-2 the default branch`. `z.txt` and the folder of
build `zOther` hold that build's landed work, and `gen.txt` is marked `merge=ours` at the tip. Each criterion reads the
merge's own `carry` line. "Refused" means that line says `unknown` and `FOREIGN` and the exit is 1. "Credited" means it says
`tFix` without `FOREIGN` and the exit is 0. A case the script does not hold is added to the scratch copy.

- **AC1** — When `repro.sh` runs a named clean merge of the default branch onto this build's commit, it is credited.
  Red when: the check refuses every merge, or condition 2 also counts the commits the tip already holds.
  cost: the 15 cases of the script take about 3 minutes on node a, PINNED 2026-12-24.
- **AC2** — When `repro.sh` merges this build's unit into local `main` under `merge: TOOL-tFix-2 the unit`, it is credited.
  Red when: condition 2 refuses this build's own commits.
- **AC3** — When `repro.sh` runs a named merge that puts `z.txt` back to the version before the landed one, it is refused.
  So are a named merge made with `-s ours` and one that adds a file no parent holds. At the base all three are credited.
  Red when: the tree is not compared, as at the base.
- **AC4** — When `repro.sh` runs a merge with the subject `records` that edits this build's folder and puts `zOther`'s
  folder back, it is refused. At the base it is credited.
  Red when: only the claim's answer is checked and not the folder's.
- **AC5** — When `repro.sh` runs a named clean merge of an unlanded `TOOL-zOther-2:` commit, it is refused. At the base its
  own line says `tFix`.
  Red when: condition 2 is removed.
- **AC6** — When the scratch script runs one named merge that resolves a conflict in `z.txt` by hand, edits this build's
  folder, re-renders `gen.txt` and adds a file under `memory/map/generated/`, it is credited.
  Red when: any one of the exceptions is missing.
- **AC7** — When `repro.sh` runs a named merge that resolves a conflict in `z.txt` by hand and also adds a file that did
  not conflict, it is refused. At the base it is credited.
  Red when: one conflict excuses every path of the merge.
- **AC8** — When a commit of this build marks `z.txt` as `merge=ours`, and a named merge then rewrites `z.txt` where git
  found no conflict, the merge is refused. At the base it is credited.
  Red when: the attribute is read from the merge and not from the advertised tip.
- **AC9** — When a named merge resolves a conflict in `zOther`'s folder by keeping the first parent's copy whole, its line
  says `unknown` and `FOREIGN`. At the base it says `tFix`, since `git show` does not list the path. The exit is 1 on both,
  because the commit that edited that folder is FOREIGN itself.
  The same conflict in a file whose name holds a double quote also answers `unknown`. That half is observed by calling
  `resolve_commit_build` on commits made with `git commit-tree`, since Windows cannot check such a name out.
  Red when: the line that refuses another build's folder, or its quote pattern, is removed.
- **AC10** — When `repro.sh` runs a named octopus merge of the tip and then the unlanded `zOther` commit, its line says
  `unknown` and `FOREIGN`. At the base it says `tFix`.
  Red when: the test for exactly two parents is removed.
- **AC11** — When the command below runs in this repository, it prints `unknown`. At the base it prints `aCountedHours`.
  That merge brought the unlanded work of build `aSharpLatch` into local main, and its folders credited it to another build.
  Red when: the check misses a real merge of this kind.

  ```bash
  bash -c 'SLUG=aCountedHours; load_slug_class(){ SLUG_CLASS="[a-z][A-Za-z]+"; }
    eval "$(sed -n "/^check_merge_content()/,/^}/p;/^resolve_commit_build()/,/^}/p" tools/push-main.sh)"
    resolve_commit_build 48d9696959 memory 444da5f154'
  ```

- **AC12** — When `grep -n -i -e 'conflict' -e 'generated' -e 'who made' help/landing.md` runs, the section "Whose commit
  a merge is" shows the exceptions and all three limits of §4.
  Red when: the behaviour lands and the page does not describe it.
- **AC13** — When `grep -c 'answered by the claim alone' memory/gotchas/a-combined-diff-read-as-what-a-merge-changed.md`
  runs, it prints 0. At the base it prints 1.
  Red when: the gotcha still describes the old behaviour.
- **AC14** — When the merge of AC1 is read while one git read of `check_merge_content` fails, it is refused. That holds for
  each of four reads in turn: the parents, `rev-list --no-merges`, `merge-tree` and `diff --no-renames`. With none of them
  failing it is credited.
  Red when: the test of that read's exit is removed.
  fixture: a `git` put first on `PATH` in the scratch copy. For the chosen read it prints the real answer and then exits
  128, because an empty answer from `merge-tree` is refused by the `diff` after it.

## 6. Gates

`push-main self-test` · `record door fixtures` · `lexicon naming predicates` · `portability (shell lines only shrink)` · `docs` · `help page commands` · `recall floor` · `recall floor arms`

The builder runs no suite. `push-main self-test` is owed, and starts only on the owner's typed `slow suites:` opt-in.

The new arms sit after F7r and use that block's fixture, where another build has landed two versions of a file in its
folder and of `src-zother.txt`. F7w also needs a file marked `merge=ours` on the scratch remote. The helper
`check_foreign_merge` reads the subject from the merge in place of its fixed text, and `write_loose_merge` takes an
optional subject, so the arms F7j to F7r keep their meaning. F7s and F7w pass on the base lander, because they show
what must stay credited. Their red is a staged break. Every other arm from F7t to F7z is red on the base lander.

The arms F7aa to F7af come from the closing review and follow F7z. "The first build" below is the lander at f5aabdbc4b, which
that review read. F7ad is a credit arm, and it passes there. So do F7ae and F7af, which hold behaviour that was right but
that no arm could turn red. The red of these three is a staged break. F7af is one site that a loop runs four times, once
for each read of AC14. F7ab and F7ae hold rules of §4 that no criterion names.

`FLOOR_ASSERTIONS` rises by 17, from 155 to 172: eight rows for F7s to F7z and nine for F7aa to F7af. The leg's ceiling is not
changed here. The arms add 14 prepared merges to the suite, and its time is read at its first owed run.

The quoted name of AC9 has no arm, for the reason AC9 gives.

New arm: tools/push-main.test.sh · covers AC1 · F7s, a named clean merge of the default branch, with the check refusing every merge · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC3 · F7t, a named merge that puts a landed file back, on the base lander · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC4 · F7u, this build's folder answers and another build's folder is put back, on the base lander · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC5 · F7v, a named merge of another build's unlanded commit, on the base lander · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC6 · F7w, one merge using every exception, with each exception removed in turn · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC7 AC8 · F7x, a hand-resolved conflict beside a rewritten file that this build's own commit marks generated, on the base lander · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC9 · F7y, a conflict in another build's folder kept at the first parent's copy, on the base lander · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC10 · F7z, a named octopus, on the base lander · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC8 · F7aa, a named merge from which this build's own unlanded `merge=ours` dropped a landed edit, on the first build · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers none · F7ab, the same merge under a subject naming nothing, on the first build · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC3 · F7ac, a named `-s ours` merge that keeps the old pointer of a submodule set to `ignore = all`, on the first build · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC2 · F7ad, a named merge of this build's own unlanded unit, with the check refusing every merge that brings a commit · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers none · F7ae, a named merge that moves a landed file into this build's folder, with `--no-renames` removed · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC14 · F7af, F7s's merge with each of the four reads failing in turn, with that read's guard removed · FLOOR_ASSERTIONS +4

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-24 · S1 · §3 · §4 · AC14 · §6 · fold: both reference merges read the landed attributes, the path list
  names every submodule pointer, the path loop splits on newlines, the arms F7aa to F7af and the new bug class are named,
  and a failed read has a criterion, per
  2026-12-24-build-TOOL-aProvenMerge-1-deviation-1,
  2026-12-24-build-TOOL-aProvenMerge-1-deviation-2,
  2026-12-24-build-TOOL-aProvenMerge-1-deviation-3,
  2026-12-24-build-TOOL-aProvenMerge-1-deviation-4,
  2026-12-24-build-TOOL-aProvenMerge-1-deviation-5,
  2026-12-24-build-TOOL-aProvenMerge-1-deviation-6.

## 9. Reuse audit

The seam is `tools/push-main.sh#resolve_commit_build`, extended in place. `check_carry_set` is its one caller, and `--carry`
and `--land` both reach it there. The comparison with `git merge-tree --write-tree` is the one `TOOL-aQueuedLanding-3` put
in that function. It cannot be shared as it stands: that rule wants an equal tree and a clean exit, and this one needs the
list of differing paths and of conflicts. No reuse scout record of this build names the unit.

Recall terms used: `resolve_commit_build`, `check_carry_set`, `FOREIGN`, `carry`, `merge-tree`
