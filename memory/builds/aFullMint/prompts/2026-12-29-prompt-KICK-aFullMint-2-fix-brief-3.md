# Fix brief 3 — KICK-aFullMint-2: check 5 compares HEAD with the commit that made its stamp

**Serves:** research KICK-aFullMint-2
**Caused-by:** KICK-aFullMint-2

## The brief

### Goal
Repair the findings of `memory/builds/aFullMint/reviews/2026-12-29-review-KICK-aFullMint-2-diff-review-round2.md` at their one cause: check 5 picks the commit that vouches for the watched files by date. The rule below was
chosen by `memory/builds/aFullMint/build/2026-12-29-build-KICK-aFullMint-2-stamp-by-value.md`. Read both whole first. It replaces the report's own fix, two conditions on a candidate list.

### Items
1. **The rule.** `V` is the commit that introduced the `last-audit` value the manifest at `HEAD` carries: the last line of
   `git log --topo-order --ancestry-path -m --no-patch --format=%H -S"$LA" "$LA_SHA..HEAD"`. Check 5 is green exactly where the watched files at `HEAD` equal those of `V`, or differ from them by `check_version_only_diff diff-tree "$V" HEAD`. No `V`, or a
   git call that fails, is red. `W`, `S`, the candidate loop and the ancestor test go. The staged form keeps `blockstamp`.
2. **The message.** It lists `git diff --name-only "$V" HEAD` over the watch list and names `V`, and says that a merge may have dropped an audited change. With no `V` it lists the range from `$LA_SHA`, as today. Its first line stays: arms match it.
3. **Comments** at check 5 and at the function say the rule, why the value finds one commit, and what is not seen: a stamp written over files nobody read.
4. **New arms**, in the version-only block:
   - `old` re-stamps later than `main` by commit date; the merge takes `main`'s manifest and `old`'s watched files with the markers raised: red.
   - The same merge with no marker moved, and one with no stamp on `old`: red. These two are `KICK-aFullMint-4`.
   - `old` cherry-picks the stamp commit without the change it names, then the merge keeps `old`'s files: red. `--ancestry-path` decides it.
   - A stamp, a pure `git mv` of the manifest, then a marker-only commit: green.
   - A merge that joins a watched change of each side and re-stamps in the merge commit itself: green, and green again with a marker-only commit on top.
   - A watched change undone by a later commit, no marker moved: green, since the files are those that were stamped.
   - A watched file with no marker, dropped by a merge under a bundled stamp: red, and the output names that file and `V`.
   - The `rev-list` stub arm becomes a `log` that exits 128 over a tree where markers alone moved: red. The failing call is then the only thing that decides it.
5. **The budget row** of `manifest-check self-test` is priced once, after the arms are in, in the file's PINNED proxy form.

### Acceptance
- Each new arm is seen wrong on the checker of 45004d3835, or under a staged break of its own where that checker already answers right, and right on this pass's. The return lists each pair.
- Arms 10 to 18 and 27 to 30 of the suite, run alone from a scratch script beside the version-only block, keep their answers. So does every version-only arm but the `rev-list` one. An arm whose answer would change is a divergence: return it.
- In scratch clones, 1c1da64da2, 161cf5a378, c22cc94d86, ac9f680d01 and 4738e7a561 print no `check 5 FAILED`; one changed word of a watched file on top of each brings it.
- The return gives the time check 5 takes on this tree before and after.
- `FLOOR_ASSERTIONS` rises by the number of `run` calls added.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, at the push boundary.

### Non-goals
- `tools/govkit/`, `tools/push-main.sh`, check 3, check 9, check 12.
- An edit of the spec: one deviation record states the rule, its three git flags and what each is for, and the closed ask.

### Limitations
- This commit re-stamps `memory/guides/SESSION-KICKOFF.md`, since the checker is on the manifest's watch line. The rows of `memory/project/shell-role.txt` move by that ledger's own route.
- `-m` alone prints patches in newer gits, so `--no-patch` follows it. The checker ships to adopters: bash 3.2, any awk, and gits older than this node's.
