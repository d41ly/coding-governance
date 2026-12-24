# TOOL-aProvenMerge-2 — a commit that takes another build's file away is that build's

**Status:** SPECCED · rev-1 · 2026-12-24 · node a · Tier-1 · base ba7db1a0 · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-aProvenMerge-2-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-aProvenMerge-2-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-aProvenMerge-2-research-concept-test.md](../build/2026-12-24-build-TOOL-aProvenMerge-2-research-concept-test.md) | research | — |
| [2026-12-24-build-TOOL-aProvenMerge-2-widen-3.md](../build/2026-12-24-build-TOOL-aProvenMerge-2-widen-3.md) | widen | — |
| [2026-12-24-prompt-TOOL-aProvenMerge-2-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aProvenMerge-2-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aProvenMerge-2-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aProvenMerge-2-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aProvenMerge-2-3-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aProvenMerge-2-3-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aProvenMerge-2-4-builder.md](../prompts/2026-12-24-prompt-TOOL-aProvenMerge-2-4-builder.md) | log | — |
| [2026-12-24-prompt-TOOL-aProvenMerge-2-brief.md](../prompts/2026-12-24-prompt-TOOL-aProvenMerge-2-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

`push-main.sh --carry` and `--land` read which build folders a commit touches from a list that hides two kinds of path:
the old place of a moved file, and a name that git quotes. This unit makes the list show both, so a commit that moves a
file out of another build's folder, or edits a file there with a non-ASCII name, is FOREIGN.

## 2. Scope (IN)

- **S1** — The folder read of `tools/push-main.sh#resolve_commit_build` lists both places of a moved file, and every name
  unquoted. Observed by AC1, AC2, AC3 and AC4.
- **S2** — The comment above `resolve_commit_build` says so, in one sentence where it says that the build folders decide
  first. NOT OBSERVED: a comment changes no behaviour, and the diff review reads it.
- **S3** — Four arms in `tools/push-main.test.sh`, F7ag to F7aj, and its floor. NOT OBSERVED by a criterion: the main loop
  observes each arm red and then green, from the `New arm:` lines of §6.
- **S4** — `help/landing.md` says that a moved file counts in both folders. Observed by AC5.
- **S5** — The gotcha `verdict-reads-unpinned-git-settings` no longer calls the case open. Observed by AC6.

## 3. Non-goals (OUT)

- No change to the subject claims, to `check_merge_content`, to any flag, printed line or exit code.
- No change to another script that reads `git show --name-only`.
- No waiver for a commit that moves another build's file on purpose.
- No pin for submodules. A submodule pointer in another build's folder stays unlisted where `.gitmodules` or the user's
  settings say `ignore = all`. The brief names two hidden paths and asks for the smallest change, and this repository has
  no submodule. The gotcha names this case as not held.
- No test of whether `git show` failed. A failed read still lists no folder, as before.

### Edges

none

## 4. Design

### The cause

`resolve_commit_build` lists a commit's paths with `git show --pretty=format: --name-only`. Two of git's defaults hide a
folder there:

- Git follows renames, so a moved file is listed only at its new place.
- Git quotes a name that holds a non-ASCII byte, a double quote or a control character. The line then starts with `"`, and
  the `awk` filter, which wants the memory root at the start of the line, drops it.

### The change

The first line of the `folders=` assignment becomes the line below. The `awk` and `sort` lines under it stay.

```bash
  folders=$(git show --no-renames --pretty=format: --name-only -z "$1" 2>/dev/null | tr '\0' '\n' \
```

- `--no-renames` lists the old place of a moved file as a deletion and the new place as an addition. It also overrides
  `diff.renames` from the user's settings.
- `-z` turns off all quoting. `core.quotePath=false` would not do: it still quotes a name with a double quote or a tab.
- `tr` gives `awk` its lines back. A name that holds a newline can only add a folder to the list, which refuses more.

The change adds no line of code to the lander, so its row in `memory/project/shell-role.txt` stays as it is.

### What else moves

- **Merges.** The same read serves merges. A merge that itself moves a file out of another build's folder was `unknown` when
  a subject or a folder gave it to this build, and also when nothing named a build. It now gets that other build's name.
  It is FOREIGN before and after, with exit 1.
- **Commits a merge brings.** `check_merge_content` asks `resolve_commit_build` about each of them, so a merge of a unit that
  holds such a commit is refused too.

### What an honest commit pays

A commit of this build that moves another build's file for a good reason is refused, whatever its subject says. Real
history holds no such refusal. The replay in section 4 of `2026-12-24-build-TOOL-aProvenMerge-2-research-concept-test.md`
read every commit on local main that is no merge, 14470 commits (PINNED, 2026-12-24). `--no-renames` changed the folder set
of none, and no path under a build folder was quoted.

### Help and gotcha

In `help/landing.md`, section "Whose commit a merge is", the sentence "The build folders a commit touches decide first" is
followed by one more: a file moved from one folder to another counts in both.

In the gotcha:

- "Where it bit" gains `resolve_commit_build`: its `git show --name-only` followed renames and quoted names, so a commit that
  took a file out of another build's folder was credited to this build.
- The table's row for any list of paths gains `-z` as the pin that turns off all quoting.
- "Gate" names the arms F7ag to F7ai for these two.
- In the list of what is not held, the submodule case of §3 replaces the point about `resolve_commit_build` and renames.

### Files touched (estimate)

- `tools/push-main.sh`
- `tools/push-main.test.sh`
- `help/landing.md`
- `memory/gotchas/verdict-reads-unpinned-git-settings.md`
- `memory/project/shell-role.txt`, the row of the suite, with a widen record of this unit under the build's `build/` folder

The commits also hold the build's regenerated index, this unit's records and its prompts.

### Alternatives rejected

- **`--no-renames` alone.** The commit of AC2 is still credited to this build.
- **`-c core.quotePath=false` in place of `-z`.** The name with a double quote in AC2 is still quoted.

## 5. Acceptance criteria

**The fixture** is a scratch copy of `repro.sh` from the record
`2026-12-24-build-TOOL-aProvenMerge-1-concept-test-instruments.md`, cut before its first case, the line that starts with
`own $V1; git merge`. The block below takes the place of the cut cases. `<lander>` is this worktree's `tools/push-main.sh`, or
the one at ba7db1a011 for the base. Each case prints one line, with `ok` where the lander gave the wanted answer and `GAP`
where it did not. `B` is the folder of build `zOther`, `A` is the folder of this build, `tFix`.

```bash
E8=$'\303\251.md'   # é.md
git reset -q --hard "$R"; put "$B/$E8" v1; git commit -qm "TOOL-zOther-1: a non-ASCII name"
git push -q origin main 2>/dev/null; R=$(git rev-parse HEAD)
own $R; git mv $B/B.md $A/; git commit -qm "records(tFix): moves it"; run "moved out, claimed" FOREIGN
own $R; git mv $B/B.md $A/; git commit -qm "records: moves it"; run "moved out, no claim" FOREIGN
own $R; put "$B/$E8" v2; git commit -qm "records(tFix): edits it"; run "a non-ASCII name edited" FOREIGN
own $R; git mv "$B/$E8" $A/; git commit -qm "records(tFix): moves it"; run "a non-ASCII name moved out" FOREIGN
own $R; git mv $A/N.md $A/N2.md; git commit -qm "records(tFix): moves it"; run "moved inside, claimed" OWN
own $R; git mv $A/N.md $A/N2.md; git commit -qm "records: moves it"; run "moved inside, no claim" OWN
# A name with a double quote, which Windows cannot check out: the commit is made without a worktree.
tree=$(printf '100644 blob %s\tq"q.md\0' "$(git rev-parse "$R:z.txt")" | git mktree -z)
for d in zOther builds memory; do tree=$(printf '040000 tree %s\t%s\n' "$tree" "$d" | git mktree); done
root=$(git commit-tree -m root "$(git mktree </dev/null)")
q=$(git commit-tree -p "$root" -m "records(tFix): adds it" "$tree")
SLUG=tFix; load_slug_class(){ SLUG_CLASS="[a-z][A-Za-z]+"; }
eval "$(sed -n '/^check_merge_content()/,/^}/p;/^resolve_commit_build()/,/^}/p' "$lander")"
echo "a double quote in the name · want zOther · $(resolve_commit_build "$q" memory "$R")"
```

- **AC1** — When the fixture runs `--carry` on a commit that moves a file from the folder of `zOther` into this build's, the
  commit's line says `zOther` and `FOREIGN`, and the exit is 1. That holds with the subject `records(tFix): moves it` and
  with `records: moves it`. At the base both lines say `tFix` with exit 0.
  Red when: `--no-renames` is removed.
- **AC2** — When the fixture runs `--carry` on a commit `records(tFix):` that edits `é.md` in the folder of `zOther`, its line
  says `zOther` and `FOREIGN`, and the exit is 1. The same holds for one that moves `é.md` out of that folder. For the name
  with a double quote, `resolve_commit_build` prints `zOther`. At the base all three answer `tFix`.
  Red when: `-z` is removed. With `core.quotePath=false` in its place, only the double quote is red.
- **AC3** — When the fixture runs `--carry` on a commit that moves a file inside the folder of `tFix`, its line says `tFix`
  without `FOREIGN`, and the exit is 0. That holds with and without a claim in the subject, and at the base too.
  Red when: any move is refused, or the list comes back empty, which reds the case with no claim.
- **AC4** — When the uncut `repro.sh` runs with this worktree's `tools/push-main.sh`, each of its cases prints a line that
  starts with `ok`, and none says `GAP`.
  Red when: the new list names a folder that a merge did not change, or misses one that it did.
  cost: 4 minutes 26 seconds on node a beside other work, PINNED 2026-12-24.
- **AC5** — When `grep -n 'counts in both' help/landing.md` runs, it prints one line, in the section "Whose commit a merge is".
  Red when: the behaviour lands and the page does not describe it.
- **AC6** — When `grep -c 'shows only the new place' memory/gotchas/verdict-reads-unpinned-git-settings.md` runs, it prints 0.
  At the base it prints 1.
  Red when: the gotcha still calls the case open.

## 6. Gates

`push-main self-test` · `record door fixtures` · `lexicon naming predicates` · `portability (shell lines only shrink)` · `docs` · `help page commands` · `recall floor` · `recall floor arms`

The builder runs no suite. `push-main self-test` is owed, and starts only on the owner's typed `slow suites:` opt-in.

The new arms follow F7af. Each starts with `build_main`, so local main is at the remote tip, which holds
`memory/builds/zOther/BACKLOG.md` and `memory/builds/tFix/NOTE.md`. Each makes one commit there. F7ag to F7ai end in
`check_foreign_merge` with the build `zOther`. That helper reads the line of whatever commit is at HEAD, so it serves a
commit that is no merge. F7aj cannot use `check_own_merge`, which wants a second parent. It reads its line as F7e does.
F7ai adds a new file `é.md`, its name spelled as `$'\303\251.md'`, so nothing else has to land first. Git lists an added and an
edited file the same way, and AC2 observes the edit.

F7ag to F7ai are red on the lander at ba7db1a011. F7aj is the control and passes there, so its red is a staged break.

F7af keeps its meaning. Its shim now also fails the folder read, which holds ` --no-renames ` too. But the shim prints the real
answer first and the folder read does not test the exit, so only the guard on `git diff` can refuse. With that guard removed
the row is still red on the changed lander.

`FLOOR_ASSERTIONS` rises by 4, from 172 to 176, with its comment line. The leg's ceiling is not changed here. The arms add 4
prepared merges to the suite, and its time is read at its first owed run.

New arm: tools/push-main.test.sh · covers AC1 · F7ag, a commit claiming this build that moves another build's file into this build's folder, on the base lander · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC1 · F7ah, the same move under a subject that claims nothing, on the base lander · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC2 · F7ai, a commit claiming this build that writes a file with a non-ASCII name in another build's folder, on the base lander · FLOOR_ASSERTIONS +1
New arm: tools/push-main.test.sh · covers AC3 · F7aj, a move inside this build's own folder, with the lander staged to answer `unknown` for any commit that moves a file · FLOOR_ASSERTIONS +1

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-24 · initial draft.

## 9. Reuse audit

The seam is the folder read of `tools/push-main.sh#resolve_commit_build`, changed in place. `check_carry_set` and
`check_merge_content` are its callers, and `--carry` and `--land` both reach it through the first. `--no-renames` is what
`check_merge_content` already passes to its own path list. The arms reuse `build_main` and `check_foreign_merge` of
`tools/push-main.test.sh`. No reuse scout record of this build names the unit.

Recall terms used: `resolve_commit_build`, `check_foreign_merge`, `FOREIGN`, `carry`, `no-renames`, `quotePath`
