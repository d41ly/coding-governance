# Fix brief — aFullMint: the seven findings of the closing review, round 1

**Serves:** research KICK-aFullMint-2 TOOL-aFullMint-1
**Caused-by:** KICK-aFullMint-2

## The brief

### Goal
Repair every finding of `memory/builds/aFullMint/reviews/2026-12-29-review-KICK-aFullMint-2-diff-review-round1.md` in one pass of KICK-aFullMint-2. Read that report whole first: each item
there holds its proof and the fix the skeptic judged sound.

### Items
1. **H1, finding 7** — in `read_version_only_parent` of `skills/session-kickoff/manifest-check.sh`, replace the test on the parent's ancestry with the class-level
   one. A parent `p` of a merge is accepted only where no other parent `q` lost watched content: the watched paths are equal
   between `git merge-base p q` and `q`, or `check_version_only_diff diff-tree <that base> q` succeeds. No merge base, more than one, or a git call that
   fails counts as content. The old skip of a parent that the stamp's commit contains goes, if the new rule covers its arm `vo-dropped`; say so if it does
   not. Three red arms: the stale side with one unwatched commit of its own; a bundled stamp with the stale side at the fork; a bundled
   stamp with the stale side one commit past it. One green arm: a merge whose other side moved version markers alone.
2. **M1, finding 1** — the failing-git arm prints a valid version-only patch and then exits 128. The arm with empty output stays beside it.
3. **M4, finding 4** — a watched fixture line with two markers at different numbers, one green arm and one red.
4. **L1, finding 5** — an arm where `rev-list` exits 128 over a real watched change.
5. **M2, finding 2** — in `check_mint_verb` of `tools/govkit/selftest.py`, `vk`'s marker in `side.py`, `dk`'s unshipped delegate, listed in `vk`'s `marker_carriers`; `dk` is raised by the closure on a line
   naming that file. A separate untouched kit is the one that prints `clean` last.
6. **M3, finding 3** — in the same function, a `[[regenerate]]` that succeeds and rewrites a marker-free file another kit ships; that kit is raised once, on a line
   naming the file.
7. **L2, finding 6** — time the version-only block and `check_mint_verb` alone, before and after, and write both rows of `tools/run-gates/selftest-budgets.txt` in that
   file's PINNED proxy form, or say in the record why a row stands.

### Acceptance
- Each new or changed arm is seen RED under the break its finding names, and GREEN on the code of this pass. The return lists each pair.
- The accepted parents of 161cf5a378 and c22cc94d86 are still accepted, and 1c1da64da2 still reads version-only.
- `FLOOR_ASSERTIONS` rises by the number of `run` calls added.
- No line of `tools/govkit/govkit.py` or `tools/push-main.sh` changes. The skeptics judged that code correct.
- Where the code departs from section 4 or AC4 of the spec, one deviation record says so; the spec is not edited in this pass.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, at the push boundary. The arms are run alone, by the routes the two specs' section 7 name. The build's brief allows a direct
call of `check_mint_verb` for that: it is one function, not the suite.

### Non-goals
- A new gotcha record. The arms are the gate for each finding.
- Any other change to check 5, to the mint or to the texts.

### Limitations
- A fixture folder in the suite must not carry a kit folder's name: `lib` turned `install-prefix (shipped surface)` red once already.
- `skills/session-kickoff/manifest-check.sh` is on the manifest's watch line, so this commit re-stamps `memory/guides/SESSION-KICKOFF.md` after the claims drawn from the checker are read again.
- `memory/project/shell-role.txt` holds both shell files at a measured count, so a growth needs a widen record, as the unit's first pass wrote one.
- The checker ships to adopters: bash 3.2 and any awk.
