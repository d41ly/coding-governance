# TOOL-dLightToll-6 — acceptance ledger, and the hook's timings

**Serves:** log TOOL-dLightToll-6
**Caused-by:** TOOL-dLightToll-6

No merge bar, self-test suite or gate ran in the pass but the naming lexicon's `--suggest`, which
answered OK for the name of each new top-level function. Every observation below is a throwaway probe of
the hook on node d, 2026-12-20, over fixture repositories under `%TEMP%`. "The base's hook" is
`annotations-read.js` at `5de5f342` beside that commit's kits. The three `New arm:` lines of section 7
are owed their red and green observation at the close, and the suite itself was not run.

## Timings

One Read call under `voluntary`, ten rounds, the three commands run in turn:

| Command | Median | The ten readings, ms |
|---|---|---|
| `node -e 0` | 31 ms | 29 28 28 29 36 43 34 30 37 31 |
| the new hook, answer kept | 49 ms | 46 83 41 50 48 51 49 42 57 51 |
| the base's hook | 1192 ms | 984 1163 1168 1161 1201 1369 1184 1216 1471 1417 |

**Evidences:** TOOL-dLightToll-6
- AC1 — `pushed-at-read` and `voluntary` — for a Read, a Grep, a Bash and a PowerShell payload over each, the output of the base's hook, the new hook with no kept file and the new hook with one was the same string; the `pushed-at-read` ones held the note row and the `voluntary` ones were empty. The probe compared strings in node, not with `cmp`.
- AC2 — `spawnSync` — the spy logged processes on the first `voluntary` call and none on the second; a kept `pushed-at-read` value rewritten in place to `voluntary` made the next call silent.
- AC3 — `grammar-<id>.json` — an item with another key, one with no key and the first half of a sound one each gave a push and left the sound item behind; so did `null`, an empty file, and a `files` that is a string or holds a number.
- AC4 — `git update-ref` — for each of the nine moves, and for a remote ref moved as a fetch moves it, the new hook printed what the base's hook printed and the item's `key` differed. The answer itself changed in all but `git pack-refs --all` and the byte appended to `catalogue.toml`, which do not change the value.
- AC5 — `ls .git/annotations` — no `grammar-` file in the `trunk` fixture, in the one whose `refs/heads/main` is a symbolic ref, or beside the kits with no policy kit; both hooks printed the same in each, a push in the second.
- AC6 — `.git/annotations` — two linked worktrees called in turn twice left two `grammar-` files, and the spy logged no process in the second round.
- AC7 — `node -e 0` — median 31 ms against 49 ms for a kept call, 18 ms above it and under the 100 ms limit; the base's hook read 1192 ms. The table above holds every reading.
- AC8 — `annotations/grammar-` — `grep -n` prints a line of the read hook section of `help/annotations.md`; the staged diff names no file under `tools/` but the hook and its suite, and the `resolve_bash_js` block is byte-identical to the base's.
- AC9 — `.git/gov` — the rev-3 fix pass, 2026-12-21, by a throwaway probe over fixtures under `%TEMP%`: one Read under `voluntary` left `.git/gov/annotations-grammar-<id>.json` and `ls -a .git` listed no `annotations` entry; under `pushed-at-read` the call pushed, `annotations/` held only `pushed-<session>.txt`, and the kept value rewritten in place to `voluntary` made the next call silent. The hook at `5f8249fcae`, beside copies of `scratch-guard.js`, the policy kit and `tools/lib`, made the same `voluntary` call and created `.git/annotations/grammar-<id>.json` and no `gov` folder, the red case. `grep -n 'gov/annotations-grammar-' help/annotations.md` printed line 198, inside `## The read hook`. The suite's new AC9 arm and its re-pathed AC2 to AC6 finders were not run: their red and green are owed at the close.
- seen-red — `annotations-read self-test` — red `43921b223` — green `43921b223` — the 22 kept-answer assertions, by direct check over copies of the three kits: all passed clean; 7 failed with the key comparison cut, and 12 with the parse moved out of its `try`
- seen-red — `annotations-read self-test` — red `43921b223` — green `43921b223` — the same assertions with one part of the key left out: one failed for `refs/heads`, for `refs/remotes`, for the git config files, and for `GOV_DEFAULT_BRANCH` in both the places the key reads it
- seen-red — `annotations-read self-test` — red `43921b223` — green `43921b223` — the same assertions with the value check dropped: the refused read was kept and one failed; with one file name for every worktree, three failed
- seen-red — `annotations-read self-test` — red `3cf28eb21` — green `972208f67` — the AC9 arm of the fix pass, by direct check of the suite's helpers and the arm alone: under the hook at 3cf28eb21, whose answer is kept in `annotations/`, 2 of its 3 assertions failed; under the hook at 972208f67 all 3 passed
- seen-red — `annotations-read self-test` — red `3cf28eb21` — green `972208f67` — the kept-answer arms with their finders re-pathed to `gov/`, by the same direct check: 8 of 25 assertions failed under the hook at 3cf28eb21 and all 25 passed under the hook at 972208f67
