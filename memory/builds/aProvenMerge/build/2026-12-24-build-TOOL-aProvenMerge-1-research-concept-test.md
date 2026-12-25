**Serves:** research TOOL-aProvenMerge-1
**Caused-by:** TOOL-aProvenMerge-1

# Concept test and design — the content check on a merge that names its build

kind: research-return

Node `a`, 2026-12-24. The scripts are in the sibling record `-1-concept-test-instruments.md`. The lander before the change
is the one at 152374bd13.

## 1. The rule the owner chose

A merge that a subject claim or a build folder credits to this build keeps that credit only when all of these hold:

1. It has exactly two parents.
2. Every commit its second parent brings is this build's. "Brings" means reachable from the second parent, and from neither
   the first parent nor the advertised tip. Merges among them are skipped, since each is graded on its own carry line.
3. Its tree equals the one `git merge-tree --write-tree` makes of the two parents, apart from these paths:
   - paths in this build's own folder;
   - generated files: the ones with the attribute `merge=ours` at the advertised tip, and everything under `<memory-root>/map/generated/`;
   - paths git reported a conflict in, unless they are in another build's folder.

Otherwise the answer is `unknown`, which is FOREIGN. A commit with one parent or none is not touched by the rule, and a
merge credited to another build keeps that build's name. The rule for merges that name nothing stays as it is.

The owner was asked "When a merge names a build, how much hand-editing may it contain?" and answered "Conflicted files too".

## 2. The prototype

`check_merge_content`, called once from `resolve_commit_build` where the answer would be this build. The folder branch and
the claim branch now meet in one return, so there is one place to check. Its text is in the instruments record.

Why each part is there:

- `[ "$?" -le 1 ]`: `git merge-tree` exits 0 for a clean merge, 1 for a conflict, and higher for a failure. A failure refuses.
- `core.quotePath=false`, and a path that still starts with a quote refuses: git quotes odd names, and a quoted name would
  slip past the test for another build's folder.
- `--no-renames`: a moved file is listed at both its places.
- `check-attr --source=<tip>`: the rules that have landed decide what is generated, so a build cannot widen its own
  allowance in the landing that uses it. A git without `--source` finds no generated file, which only refuses more.

## 3. The merges, in a scratch repository with a scratch remote

Each row is one merge in local `main` and that merge's own carry line. "Before" is the lander at 152374bd13.

| Merge | Before | Prototype |
|---|---|---|
| own clean merge of the default branch, named | tFix, exit 0 | tFix, exit 0 |
| own unit merged into local main, clean | tFix, exit 0 | tFix, exit 0 |
| bad 1: puts another build's landed file back | tFix, exit 0 | unknown FOREIGN, exit 1 |
| bad 2: `-s ours` | tFix, exit 0 | unknown FOREIGN, exit 1 |
| bad 3: adds content no parent holds | tFix, exit 0 | unknown FOREIGN, exit 1 |
| bad 4: own folder answers, another build's folder put back | tFix, exit 0 | unknown FOREIGN, exit 1 |
| bad 5: clean merge of another build's unlanded commit | tFix, exit 1 | unknown FOREIGN, exit 1 |
| 3a edits its own build's folder | tFix, exit 0 | tFix, exit 0 |
| 3b re-renders a generated file | tFix, exit 0 | tFix, exit 0 |
| 3c a conflict in a shared file resolved by hand | tFix, exit 0 | tFix, exit 0 |
| 3d as 3c, and a file that did not conflict | tFix, exit 0 | unknown FOREIGN, exit 1 |
| 3e a conflict in another build's folder resolved by hand | zOther FOREIGN, exit 1 | zOther FOREIGN, exit 1 |
| 3f limit: a shared conflict resolved by dropping the landed side | tFix, exit 0 | tFix, exit 0 |
| 3g limit: a bad edit in a generated file | tFix, exit 0 | tFix, exit 0 |
| 3h an octopus with that unlanded commit | tFix, exit 1 | unknown FOREIGN, exit 1 |

Bad 5 already exited 1 before, because the unlanded commit has a FOREIGN line of its own. What changes is the merge's own
line. The parent check never refuses a landing by itself: a commit the merge brings is reachable from the merge and not on
the remote, so it is in the carry set and graded there too.

## 4. Real history

The prototype ran over every merge on local main at 6b65989eba that a subject or a folder credits to a build, with that build
as `--slug` and the default branch before that landing as the tip.

| Merges | Credited | Refused by content, today's generated-file rules | Refused by content, the rules landed at the time |
|---|---|---|---|
| all | 382 | 63 | 101 |
| since 2026-12-01 | 122 | 24 | 36 |

The figures under today's rules are the ones the owner chose from. All 38 merges between the two columns pass once today's rules
are read, so the difference is only files that gained `merge=ours` later. With the parent check the columns "at the time"
read 200 and 40.

**After the closing review** both reference merges read their attributes at the advertised tip, and the same replay ran again
with that code. By the rules landed at the time, content refuses 78 of 382, and 36 of 122 since 2026-12-01. With the parent
check the figures are 187 and 40. No merge is refused that the first version credited, and 23 are credited that it refused.
Under today's rules, those at 0e9701f27e, it refuses the same 63 of 382 and 24 of 122 the owner chose from.

Not known: whether each refused merge was honest. Today's merge drivers were used throughout.

## 5. Known limits, to state in the spec and in `help/landing.md`

- A conflict resolved wrongly in shared code passes unnoticed.
- A bad edit inside a generated file passes unnoticed.
- Who typed the merge is not checked.
